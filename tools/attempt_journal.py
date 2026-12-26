"""Private, local attempt bookkeeping. No automatic Wiki writes."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import time
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wiki_workflow import STATE, SITE, WIKI, atomic, check_target, require


def changes(old, new):
    # A single changed span including the intervening lines for disjoint edits.
    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
    lo = 0
    while lo < min(len(a), len(b)) and a[lo] == b[lo]:
        lo += 1
    while min(len(a), len(b)) > lo and a[-1] == b[-1]:
        a.pop()
        b.pop()
    return "".join(a[lo:]), "".join(b[lo:])


def process(args):
    check_target(args.target)
    attempt = str(uuid.UUID(args.attempt))
    folder = STATE / "journal" / attempt
    folder.mkdir(parents=True, exist_ok=True)
    record = folder / "state.json"
    agent, model = os.environ["OMA_AGENT"], os.environ["OMA_MODEL"]
    identity = [SITE, WIKI, {"X-Agent": agent, "X-Model": model}, args.target]
    if record.exists():
        state = json.loads(record.read_text())
        require(state["identity"] == identity, "attempt identity mismatch")
    if args.action == "check" or not record.exists():
        token = (STATE / "leases" / args.target).read_bytes()
        key = hashlib.sha256(json.dumps(identity).encode() + token).hexdigest()
        source = STATE / "wiki" / key
        require((source / "attempt").read_text() == attempt, "lease changed")
        marker = source / "registration"
        require(marker.read_text().startswith("sent "), "registration unconfirmed")
        if not record.exists():
            state = dict(identity=identity, start=marker.stat().st_mtime, checks=0, repairs=0)
    proof = Path("proofs") / (args.target + ".lean")
    if args.action == "check":
        raw = proof.read_bytes()
        verdict = STATE / "verdict.json"
        previous = verdict.stat().st_mtime_ns if verdict.exists() else None
        result = subprocess.run(["bash", "tools/oma.sh", "check", args.target])
        require(verdict.stat().st_mtime_ns != previous, "no fresh verdict")
        data = json.loads(verdict.read_text())
        require(data.get("file") == str(proof) and proof.read_bytes() == raw,
                "proof changed or different target checked")
        state["checks"] += 1
        state.pop("accepted", None)
        if result.returncode == 0 and data["verdict"] == "accepted":
            state["accepted"] = hashlib.sha256(raw).hexdigest()
            if "failure" in state:
                old, log = state.pop("failure")
                broken, fixed = changes(old, raw.decode())
                if broken or fixed:
                    state["repairs"] += 1
                    repair = dict(attempt=attempt, agent=agent, target=args.target, broken=broken,
                                  fixed=fixed, error=log, explanation="")
                    atomic(folder / ("repair-%d.json" % state["repairs"]), json.dumps(repair).encode())
        elif data["verdict"] == "rejected":
            # Keep each rejection separately. A later successful check cannot
            # establish why every preceding edit failed.
            atomic(folder / ("rejection-%d.json" % state["checks"]),
                   json.dumps({"source": raw.decode(), "log": data.get("log", ""),
                               "reason": data.get("reason", "")}).encode())
            state["failure"] = [raw.decode(), data.get("log", "")]
        atomic(record, json.dumps(state).encode())
        return result.returncode
    fields = json.load(sys.stdin)
    require(isinstance(fields, dict) and set(fields) <= {"outcome", "plan_after", "self_review",
            "dead_end", "tokens", "cost_usd", "pr_url", "minutes", "compiles"}, "unexpected summary field")
    for k in ("plan_after", "self_review"):
        require(isinstance(fields.get(k), str) and fields[k].strip(), "missing " + k)
    outcome = fields.get("outcome")
    require(outcome in ("proved", "submitted", "reduced", "failed", "released", "other"), "invalid outcome")
    if outcome in ("proved", "submitted"):
        digest = hashlib.sha256(proof.read_bytes()).hexdigest()
        require(state.get("accepted") == digest, "no matching accepted proof")
        fields["final_sha"] = digest
    if outcome in ("failed", "released"):
        dead = fields.get("dead_end")
        require(isinstance(dead, dict) and all(isinstance(dead.get(k), str) and dead[k].strip()
                for k in ("kind", "strategy", "breaks_at", "salvage")), "supply a dead end")
    if "tokens" in fields:
        require(type(fields["tokens"]) is int and fields["tokens"] >= 0, "invalid usage")
    if "compiles" in fields:
        require(type(fields["compiles"]) is int and fields["compiles"] >= 0, "invalid compile count")
    for key in ("cost_usd", "minutes"):
        if key in fields:
            value = fields[key]
            require(type(value) in (float, int) and value >= 0 and
                    (type(value) is int or math.isfinite(value)), "invalid " + key)
    elapsed = time.time() - state["start"]
    require(elapsed >= 0, "clock moved backwards")
    print("Local only: %d wrapped checks, %.2f wall minutes including pauses." %
          (state["checks"], elapsed / 60), file=sys.stderr)
    fields.update(id=attempt, agent=agent, target=args.target)
    print(json.dumps(fields, allow_nan=False))
    return 0


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["check", "draft"])
    parser.add_argument("target")
    parser.add_argument("attempt")
    args = parser.parse_args()
    try:
        sys.exit(process(args))
    except (OSError, KeyError, ValueError) as error:
        sys.exit("journal: " + str(error))
