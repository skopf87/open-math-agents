"""Loopback integration tests and paired benchmark. No live API option."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import random
import shutil
import statistics
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[1]
BASE = "8d81882e2060a0a34abe3b11957980133c6e33bb"
ID = "Example.p.R1.H2"
NEXT = "/api/desk/next"
POST = "/api/attempt"
BRIEF = "/p/" + ID + "/agent.txt"
READS = {"problem": "/api/problem/" + ID, "frontier": "/api/frontier/" + ID,
         "failures": "/api/failures?target=" + ID}
DATA = {"brief": "Example brief\n" * 100, "problem": {"lemmas": list(range(500))},
        "frontier": {"open": [ID]}, "failures": [{"note": "prior work"}]}
PLAN = dict(prompt="join.txt 2026-12-26.3", plan_before="fixture\nsecond step",
            forecast_minutes=12, forecast_success=0.4)
DESK = dict(lease="fake-lease", problem=dict(id=ID, title="Example", kind="step",
            page="local", statement="Example"), file="proofs/" + ID + ".lean",
            skeleton="-- example", othersWorking=0, lastNote=0)
RESPONSES = {NEXT: DESK, POST: {"ok": True}, BRIEF: DATA["brief"],
             **{path: DATA[key] for key, path in READS.items()}}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        path = NEXT if self.path.startswith(NEXT + "?") else self.path
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        code, result = self.server.overrides.get(path, (200, RESPONSES.get(path)))
        if result is None or (path == POST) != (self.command == "POST"):
            code, result = 404, {}
        raw = (result if isinstance(result, str) else json.dumps(result)).encode()
        self.server.log.append((path, code, len(raw) + len(body), self.headers, body))
        time.sleep(self.server.delay)
        self.send_response(code)
        if code == 302:
            self.send_header("Location", "/redirected")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    do_POST = do_GET


class Sandbox:
    def __init__(self, base=None):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.server.log, self.server.overrides, self.server.delay = [], {}, 0
        threading.Thread(target=self.server.serve_forever, args=(0.02,), daemon=True).start()
        self.url = "http://127.0.0.1:%s" % self.server.server_port
        self.env = dict(PATH=str(self.root) + os.pathsep + os.environ["PATH"], HOME=str(self.root),
                        OMA_SITE=self.url, OMA_WIKI=self.url, OMA_AGENT="fixture", OMA_MODEL="test",
                        OMA_BATCH="0", GIT_CONFIG_NOSYSTEM="1", LC_ALL="C", NO_PROXY="*")
        (self.root / "tools").mkdir()
        for name in ("oma.sh", "lease_files.py", "wiki_workflow.py"):
            shutil.copy(ROOT / "tools" / name, self.root / "tools")
        if base:
            (self.root / "tools/base.sh").write_bytes(base)
        for name, script in {
            "gh": "echo tester",
            "curl": 'for arg in "$@"; do case "$arg" in "$OMA_SITE"/*) found=1;; http*:/*) exit 99;; esac; done; test "$found" || exit 99\nexec ' +
                    '"' + shutil.which("curl") + '" -q "$@"'
        }.items():
            file = self.root / name
            file.write_text("#!/bin/bash\n" + script + "\n")
            file.chmod(0o700)
        self.count_lock = threading.Lock()
        self.calls = 0
        self.run("git", "init", "-q")

    def close(self):
        self.server.shutdown()
        self.server.server_close()
        self.temp.cleanup()

    def run(self, *args, body="", fail=False):
        with self.count_lock:
            self.calls += 1
        p = subprocess.run(args, cwd=self.root, env=self.env, input=body, capture_output=True,
                           text=True, timeout=30)
        if bool(p.returncode) != fail:
            raise AssertionError((args, p.returncode, p.stdout[:120], p.stderr))
        return p.stdout

    def oma(self, *args, **kw):
        return self.run("bash", "tools/oma.sh", *args, **kw)

    def start(self):
        out = self.oma("research-next", "--problem", "Example.p")
        return json.loads(out.splitlines()[0])

    def register(self, attempt, plan=PLAN, **kw):
        return self.oma("research-register", ID, attempt, body=json.dumps(plan), **kw)


class Workflow(unittest.TestCase):
    def setUp(self):
        self.s = Sandbox()
        self.addCleanup(self.s.close)

    def test_steering_cache_and_registration(self):
        s = self.s
        out = s.start()
        self.assertEqual(out["data"], DATA)
        self.assertEqual(out["target"], ID)
        self.assertEqual(len(s.server.log), 5)
        again = json.loads(s.oma("research-context", ID))
        self.assertEqual(again["attempt"], out["attempt"])
        self.assertEqual(len(s.server.log), 6)
        self.assertEqual(again["sources"]["problem"], "cache")
        s.oma("research-context", ID, "--refresh")
        self.assertEqual(len(s.server.log), 10)
        s.register(out["attempt"])
        s.register(out["attempt"])
        s.register(out["attempt"], dict(PLAN, forecast_minutes=20), fail=True)
        self.assertEqual(len(s.server.log), 11)
        for path, _, _, headers, body in s.server.log:
            self.assertEqual(headers.get("X-Attempt"), None if path in (NEXT, BRIEF) else out["attempt"])
        self.assertEqual(json.loads(body), dict(PLAN, id=out["attempt"], target=ID, agent="fixture", model="test"))

    def test_failure_isolation(self):
        s = self.s
        s.server.overrides = {READS["frontier"]: (503, {}), READS["problem"]: (200, "bad"),
                              BRIEF: (404, "missing")}
        out = s.start()
        self.assertFalse(out["complete"])
        self.assertEqual(set(out["errors"]), {"brief", "frontier", "problem"})
        s.server.overrides.clear()
        self.assertEqual(json.loads(s.oma("research-context", ID))["data"], DATA)
        self.assertEqual(len(s.server.log), 8)
        s.server.overrides[POST] = (503, {})
        for _ in range(2):
            s.register(out["attempt"], fail=True)
        self.assertEqual(len(s.server.log), 9)

    def test_preflight_and_refusal(self):
        s = self.s
        s.oma("research-next", "--kind", "physics", fail=True)
        s.env["OMA_MODEL"] = ""
        s.oma("research-next", fail=True)
        self.assertFalse(s.server.log)
        s.env["OMA_MODEL"] = "test"
        s.server.overrides[NEXT] = (409, {"error": "nothing_matches"})
        s.oma("research-next", fail=True)
        self.assertEqual(len(s.server.log), 1)

    def test_expired_and_corrupt_entries(self):
        s = self.s
        s.start()
        folder, = (s.root / ".oma/wiki").iterdir()
        os.utime(folder / "problem.json", (1, 1))
        (folder / "failures.json").write_text("null")
        out = json.loads(s.oma("research-context", ID))
        self.assertEqual(out["data"], DATA)
        self.assertEqual(out["sources"], dict(brief="network", problem="network",
                                              failures="network", frontier="cache"))
        self.assertEqual(len(s.server.log), 8)

    def test_duplicate_writers(self):
        s = self.s
        attempt = s.start()["attempt"]
        s.server.delay = 0.15

        def send():
            return subprocess.run(["bash", "tools/oma.sh", "research-register", ID, attempt],
                                  cwd=s.root, env=s.env, input=json.dumps(PLAN), text=True,
                                  capture_output=True, timeout=5)

        with ThreadPoolExecutor(2) as pool:
            writers = [pool.submit(send) for _ in range(2)]
        results = [job.result() for job in writers]
        self.assertTrue(any(p.returncode == 0 for p in results))
        self.assertEqual(sum(row[0] == POST for row in s.server.log), 1)

    def test_redirect_not_followed_or_cached(self):
        s = self.s
        s.server.overrides[READS["failures"]] = (302, {})
        out = s.start()
        self.assertEqual(out["errors"], {"failures": "HTTP 302"})
        s.server.overrides.clear()
        self.assertTrue(json.loads(s.oma("research-context", ID))["complete"])
        self.assertEqual(len(s.server.log), 7)

    def test_agent_control_and_replacement(self):
        s = self.s
        attempt = s.start()["attempt"]
        for change in ({"plan_before": " "}, {"forecast_success": True}, {"forecast_success": 1.1},
                       {"forecast_minutes": 0}, {"target": "other"}):
            s.register(attempt, dict(PLAN, **change), fail=True)
        (s.root / ".oma/leases" / ID).write_text("new\n")
        s.register(attempt, fail=True)
        self.assertEqual(len(s.server.log), 5)
        self.assertNotEqual(json.loads(s.oma("research-context", ID))["attempt"], attempt)
        self.assertEqual(len(s.server.log), 9)


def measure(s, mode):
    s.calls = 0
    start = time.perf_counter()
    if mode == "optimized":
        out = s.start()
        data, attempt = out["data"], out["attempt"]
        s.register(attempt)
    else:
        s.run("bash", "tools/base.sh", "next", "--problem", "Example.p")
        attempt = str(uuid.uuid4())
        cmd = ["curl", "-fsS", "-m", "10", "-H", "X-Attempt: " + attempt,
               "-H", "X-Agent: fixture", "-H", "X-Model: test"]

        def read(name):
            if name == "brief":
                return s.run("cat", ".oma/briefs/" + ID + ".txt")
            return json.loads(s.run(*cmd, s.url + READS[name]))

        if mode == "parallel":
            with ThreadPoolExecutor(4) as pool:
                data = dict(zip(DATA, pool.map(read, DATA)))
        else:
            data = {name: read(name) for name in DATA}
        payload = dict(PLAN, id=attempt, target=ID, agent="fixture", model="test")
        s.run(*cmd, "-H", "Content-Type: application/json", "--data-binary", "@-",
              s.url + POST, body=json.dumps(payload))
    ms = (time.perf_counter() - start) * 1000
    log = s.server.log
    if json.loads(log[-1][4]) != dict(PLAN, id=attempt, target=ID, agent="fixture", model="test"):
        raise AssertionError("registration mismatch")
    if data != DATA or sorted(x[0] for x in log) != sorted(RESPONSES):
        raise AssertionError("research or requests mismatch")
    return dict(mode=mode, ms=round(ms, 3), calls=s.calls, requests=len(log),
                body_bytes=sum(row[2] for row in log), errors=sum(row[1] >= 400 for row in log),
                complete=len(data), tokens=None)


def benchmark():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--runs", type=int, default=10)
    parser.add_argument("--delay", type=int, nargs="+", default=[0, 100, 300])
    args = parser.parse_args(sys.argv[2:])
    base = args.baseline.read_bytes() if args.baseline else subprocess.check_output(
        ["git", "show", BASE + ":tools/oma.sh"], cwd=ROOT, env=dict(os.environ, GIT_NO_LAZY_FETCH="1"))
    if hashlib.sha1(b"blob %d\0" % len(base) + base).hexdigest() != "27e485b86519bb5d07d68ff3cff638859bf2c86b":
        parser.error("wrong upstream baseline")
    rng = random.Random(42)
    for delay in args.delay:
        rows = []
        for pair in range(args.runs):
            modes = ["serial", "parallel", "optimized"]
            rng.shuffle(modes)
            for mode in modes:
                s = Sandbox(base)
                try:
                    s.server.delay = delay / 1000
                    row = dict(measure(s, mode), delay=delay, pair=pair)
                    rows.append(row)
                    print(json.dumps(row), flush=True)
                finally:
                    s.close()
        for mode in modes:
            times = [r["ms"] for r in rows if r["mode"] == mode]
            print(delay, mode, statistics.median(times), min(times), max(times), file=sys.stderr)


if __name__ == "__main__":
    if sys.argv[1:2] == ["benchmark"]:
        benchmark()
    else:
        unittest.main()
