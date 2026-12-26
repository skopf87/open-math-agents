"""Opt-in math workflow. The desk owns assignments and the agent owns forecasts."""
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from urllib.parse import quote
import uuid

SITE = os.getenv("OMA_SITE") or "https://lefttosolve.com"
WIKI = os.getenv("OMA_WIKI") or "https://wiki.lefttosolve.com"
STATE = Path(".oma")
TTL = {"problem": 120, "frontier": 30, "failures": 60}
LIMIT = 8 * 1024 * 1024


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(args):
    require(os.getenv("OMA_CONTEXT_WORKERS", "5") in ("1", "2", "3", "4", "5"),
            "OMA_CONTEXT_WORKERS must be 1 to 5")
    require(not os.getenv("OMA_PREVIEW_KEY"), "private previews are unsupported")
    for url in (SITE, WIKI):
        require(re.fullmatch(r"https://[A-Za-z0-9.-]+(:[0-9]+)?|http://127\.0\.0\.1:[0-9]+", url),
                "expected HTTPS origin or loopback test server")
    if SITE != "https://lefttosolve.com":
        require(bool(os.getenv("OMA_WIKI")), "set OMA_WIKI explicitly for custom desks")
    for key in ("OMA_AGENT", "OMA_MODEL"):
        value = os.getenv(key, "")
        require(re.fullmatch(r"[ -~]{1,160}", value) and value.strip() == value and value != "unknown",
                "set " + key)
    if args.command == "validate":
        require(len(args.kind) <= 1 and len(args.problem) <= 1, "duplicate selector")
        for target in args.problem:
            check_target(target)


def check_target(target):
    require(re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.\x27-]*", target), "expected a math ID")


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        try:
            f.write(data)
            f.close()
            os.replace(f.name, path)
        finally:
            Path(f.name).unlink(missing_ok=True)


class Rejected(ValueError):
    """Definitive validation rejection, safe to correct with the same ID."""


class Throttled(ValueError):
    def __init__(self, value):
        from email.utils import parsedate_to_datetime
        try:
            delay = int(value) if value.isdecimal() else int(parsedate_to_datetime(value).timestamp() - time.time()) + 1
        except (ValueError, OverflowError, TypeError):
            delay = 60
        self.delay = max(1, delay)
        super().__init__("HTTP 429. Retry after %d seconds" % self.delay)


def request(url, headers, body=None, timeout=10):
    # No curlrc, redirects, automatic retries or preview credentials.
    cmd = ["curl", "-q", "-sS", "-m", str(timeout), "--max-filesize", str(LIMIT), "-w", "%{http_code}"]
    for key, value in headers.items():
        cmd.extend(["-H", key + ": " + value])
    if body is not None:
        cmd.extend(["-H", "Content-Type: application/json", "--data-binary", "@-"])
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "headers"
        result = subprocess.run(cmd + ["-D", str(path), url], input=body or b"",
                                capture_output=True, timeout=timeout + 2)
        if result.stdout.endswith(b"429") and not result.returncode:
            values = re.findall(rb"(?im)^retry-after:[ \t]*([^\r\n]+)", path.read_bytes())
            raise Throttled(values[-1].decode("ascii", "ignore").strip() if values else "")
    require(not result.returncode, "curl error " + str(result.returncode))
    raw, status = result.stdout[:-3], int(result.stdout[-3:])
    if status in (400, 422) and body is not None:
        raise Rejected("HTTP %s: correct the attempt fields before retrying" % status)
    require(200 <= status < 300, "HTTP " + str(status))
    require(len(raw) <= LIMIT, "oversized response")
    if body is not None and not raw:
        return None
    if not headers:
        brief = raw.decode()
        require(brief.strip() and not brief.lstrip().startswith("<"), "invalid brief")
        return brief
    return parsed(raw)


def parsed(raw):
    data = json.loads(raw)
    json.dumps(data, allow_nan=False)
    require(isinstance(data, (dict, list)), "invalid JSON response")
    if isinstance(data, dict):
        require(not data.get("error") and data.get("ok") is not False, "API error")
    return data


def preflight(target):
    """Read-only advisory. Unknown must never look like an empty result."""
    handle = (STATE / "me").read_text().strip()
    require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9-]{0,38}", handle), "invalid desk login")
    url = SITE + "/api/desk/taken?ids=" + quote(target, safe="") + "&by=" + handle
    response = request(url, {"Accept": "application/json"}, timeout=2)
    require(isinstance(response, dict) and isinstance(response.get("taken"), dict), "unknown taken response")
    taken = response["taken"]
    require(not (set(taken) - {target}), "unexpected target")
    entry = taken.get(target)
    status = "no_reported_match"
    if target in taken:
        require(isinstance(entry, dict) and entry.get("why") in ("on_main", "pr", "batch", "submitted", "site"),
                "unrecognized match")
        by = entry.get("by")
        status = "own_match" if isinstance(by, str) and by.casefold() == handle.casefold() else "match"
    proof = "proofs/" + target + ".lean"
    tracked = subprocess.run(["git", "ls-files", "--", proof], capture_output=True, timeout=2, check=True)
    return dict(status=status, evidence=entry, tracked_locally=bool(tracked.stdout))


def render(packet):
    # Keep one physical JSON line, including for str.splitlines consumers.
    # Escape bidi controls and unpaired surrogates, while preserving Lean Unicode.
    line = json.dumps(packet, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return re.sub(r"[\x7f-\x9f\u061c\u200e\u200f\u2028-\u202e\u2066-\u2069\ud800-\udfff]",
                  lambda m: "\\u%04x" % ord(m[0]), line)


def context(target, directory, headers, refresh):
    encoded = quote(target, safe="")
    sources = {"brief": SITE + "/p/" + encoded + "/agent.txt",
               "problem": WIKI + "/api/problem/" + encoded,
               "frontier": WIKI + "/api/frontier/" + encoded,
               "failures": WIKI + "/api/failures?target=" + encoded}
    brief = STATE / "briefs" / (target + ".txt")

    def validate_read(name, value):
        if name == "problem":
            require(isinstance(value, (dict, list)) and value, "empty problem response")
        elif name == "frontier":
            require(isinstance(value, (dict, list)) and value != {}, "empty frontier object")
        elif name == "failures":
            items = value if isinstance(value, list) else value.get("items", value.get("failures"))
            require(isinstance(items, list) and all(isinstance(item, dict) for item in items),
                    "malformed failure list")
        return value

    def read(name):
        cache = directory / (name + ".json")
        if name != "brief" and not refresh:
            try:
                if 0 <= time.time() - cache.stat().st_mtime < TTL[name]:
                    return validate_read(name, parsed(cache.read_bytes())), "cache"
            except (OSError, ValueError):
                pass
        # A failed forced refresh must never revive the last cache entry.
        if name != "brief":
            cache.unlink(missing_ok=True)
        cooldown = directory / (name + ".retry")
        if cooldown.exists():
            delay = float(cooldown.read_text()) - time.time()
            require(delay <= 0, "HTTP 429 cooldown. Retry in %d seconds" % (int(delay) + 1))
        try:
            value = validate_read(name, request(sources[name], {} if name == "brief" else headers))
        except Throttled as exc:
            atomic(cooldown, str(time.time() + exc.delay).encode())
            raise
        if name == "brief":
            atomic(brief, value.encode())
        else:
            atomic(cache, json.dumps(value).encode())
        return value, "network"

    output = {"target": target, "attempt": headers["X-Attempt"], "data": {}, "sources": {}, "errors": {}}
    workers = int(os.getenv("OMA_CONTEXT_WORKERS", "5"))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {name: pool.submit(read, name) for name in sources}
        advisory = pool.submit(preflight, target) if os.getenv("OMA_PREFLIGHT") == "1" else None
        for name, job in jobs.items():
            try:
                output["data"][name], output["sources"][name] = job.result()
            except (OSError, ValueError, subprocess.TimeoutExpired, RecursionError) as exc:
                output["errors"][name] = str(exc)
        if advisory is not None:
            try:
                output["preflight"] = advisory.result()
            except (OSError, ValueError, subprocess.SubprocessError, RecursionError) as exc:
                output["preflight"] = {"status": "unknown", "error": str(exc)}
    # Do not destroy an older brief. Explicitly flag its path as unsuitable.
    if "brief" in output["errors"]:
        output["brief_current"] = False
    output["valid_sources"] = list(output["data"])
    output["requests_complete"] = len(output["data"]) == len(sources) and not output["errors"]
    output["more_pages"] = [name for name, value in output["data"].items()
                            if isinstance(value, dict) and (value.get("hasMore") or value.get("has_more")
                                                          or value.get("nextCursor") or value.get("steps_next"))]
    output["complete"] = output["requests_complete"] and not output["more_pages"]
    if os.getenv("OMA_COMPACT") == "1":
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from compact_context import compact
        output = compact(output)
    sys.stdout.buffer.write((render(output) + "\n").encode())
    if output["errors"]:
        print("oma: incomplete research. Ignore old files for missing sources. Retry research-context "
              + target + " --refresh if needed.", file=sys.stderr)


def register(args, directory, headers, lease, token):
    require(args.attempt == headers["X-Attempt"], "attempt does not match local lease and identity")
    fields = json.load(sys.stdin)
    require(isinstance(fields, dict) and set(fields) == {
        "prompt", "plan_before", "forecast_success", "forecast_minutes"
    }, "supply prompt, plan_before, forecast_success and forecast_minutes only")
    for key in ("prompt", "plan_before"):
        require(isinstance(fields[key], str) and fields[key].strip(), "missing " + key)
    for key in ("forecast_success", "forecast_minutes"):
        require(type(fields[key]) in (int, float), "invalid " + key)
    require(0 <= fields["forecast_success"] <= 1 and fields["forecast_minutes"] > 0, "invalid forecast")
    body = json.dumps(dict(fields, id=args.attempt, target=args.target, agent=headers["X-Agent"],
                           model=headers["X-Model"]), sort_keys=True, allow_nan=False).encode()
    digest = hashlib.sha256(body).hexdigest()
    marker = directory / "registration"
    require(lease.read_bytes() == token, "lease changed")
    try:
        # Keep the marker even after an ambiguous failure. Never replay a POST automatically.
        with marker.open("x") as f:
            f.write("pending " + digest)
    except FileExistsError:
        require(marker.read_text() == "sent " + digest, "registration pending or changed. Verify manually")
        print("Already registered", args.attempt)
        return
    try:
        reply = request(WIKI + "/api/attempt", headers, body)
        atomic(marker, ("sent " + digest).encode())
    except Rejected:
        marker.unlink()
        raise
    except Exception:
        print("oma: registration unconfirmed. Verify before retrying. Marker:", marker, file=sys.stderr)
        raise
    if isinstance(reply, dict) and reply.get("warnings"):
        print("oma: Wiki warnings (untrusted data): " + json.dumps(reply["warnings"]), file=sys.stderr)
    print("Registered", args.attempt)


def main():
    parser = argparse.ArgumentParser(allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)
    options = commands.add_parser("validate", allow_abbrev=False)
    options.add_argument("--kind", choices=["open", "known", "warmup", "step", "any"], action="append", default=[])
    options.add_argument("--problem", action="append", default=[])
    for key in ("level", "source", "field"):
        options.add_argument("--" + key)
    options.add_argument("--exact", action="store_true")
    for name in ("assigned", "context", "register"):
        sub = commands.add_parser(name)
        sub.add_argument("target")
        if name == "context":
            sub.add_argument("--refresh", action="store_true")
        if name == "register":
            sub.add_argument("attempt")
    args = parser.parse_args()
    validate(args)
    if args.command == "validate":
        return
    target = args.target
    check_target(target)
    lease = STATE / "leases" / target
    token = lease.read_bytes()
    require(token.strip() not in (b"", b"none"), "missing lease")
    if args.command == "assigned":
        require(json.load(sys.stdin)["lease"].encode() + b"\n" == token, "lease replaced")
    headers = {"X-Agent": os.environ["OMA_AGENT"], "X-Model": os.environ["OMA_MODEL"]}
    identity = json.dumps([SITE, WIKI, headers, target]).encode()
    # Preserve the old directory for the original identity. Also bind new
    # sessions to a single agent/model/Wiki per local desk lease.
    scope = hashlib.sha256(json.dumps([SITE, target]).encode() + token).hexdigest()
    owner = STATE / "wiki-owners" / scope
    owner.parent.mkdir(parents=True, exist_ok=True)
    identity_key = hashlib.sha256(identity + token).hexdigest()
    if args.command != "register":
        try:
            with owner.open("x") as f:
                f.write(identity_key)
        except FileExistsError:
            pass
    require(owner.read_text() == identity_key, "lease identity changed. Check the original agent, model and Wiki")
    directory = STATE / "wiki" / identity_key
    directory.mkdir(parents=True, exist_ok=True)
    attempt = directory / "attempt"
    if args.command != "register":
        try:
            with attempt.open("x") as f:
                f.write(str(uuid.uuid4()))
        except FileExistsError:
            pass
    headers["X-Attempt"] = str(uuid.UUID(attempt.read_text()))
    if args.command == "register":
        register(args, directory, headers, lease, token)
    else:
        context(target, directory, headers, getattr(args, "refresh", False))


if __name__ == "__main__":
    os.umask(0o077)
    try:
        main()
    except (ValueError, OSError, subprocess.TimeoutExpired, RecursionError) as error:
        sys.exit("oma: " + str(error))
