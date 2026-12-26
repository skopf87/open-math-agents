"""Fair CLI control and pinned V2. Same fresh mock, same registration body."""
from bench_integration import original
from test_wiki_workflow import Sandbox, measure, BASE, ROOT
import argparse
import json
from pathlib import Path
import random
import statistics
import sys

V2 = "99b21bef673eb6ed7dbeba00799b95b228047bca"
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--upstream", type=Path)
    parser.add_argument("--v2", type=Path)
    parser.add_argument("--runs", type=int, default=6)
    args = parser.parse_args()
    base = original(BASE, "tools/oma.sh", "27e485b86519bb5d07d68ff3cff638859bf2c86b", args.upstream)
    v2 = {p: original(V2, p, sha, args.v2) for p, sha in [
        ("tools/oma.sh", "c5f16f49aa62fd7bec9ec85c3ced9c6ebf329490"),
        ("tools/wiki_workflow.py", "c240440ee1fe60e7d24fbb53922d4330cdfe9ee1"),
        ("tools/lease_files.py", "9de53667dba3b294d126c8762a14f6c4dd445825")]}
    fast = (ROOT / "tools/oma.sh").read_bytes()
    rng = random.Random(39)
    for delay in (0, 100, 300):
        times = {key: [] for key in ["serial", "parallel", "fast_parallel", "v2", "v3"]}
        for pair in range(args.runs):
            order = list(times)
            rng.shuffle(order)
            for name in order:
                s = Sandbox(fast if name == "fast_parallel" else base)
                try:
                    if name in ("serial", "parallel", "v2"):
                        (s.root / "tools/lease_files.py").write_bytes(v2["tools/lease_files.py"])
                    if name == "v2":
                        for path, content in v2.items():
                            (s.root / path).write_bytes(content)
                    s.server.delay = delay / 1000
                    mode = {"fast_parallel": "parallel", "v2": "optimized", "v3": "optimized"}.get(name, name)
                    row = measure(s, mode)
                    times[name].append(row["ms"])
                    row.update(mode=name, pair=pair, delay=delay)
                    print(json.dumps(row), flush=True)
                finally:
                    s.close()
        print(delay, {k: round(statistics.median(v), 1) for k, v in times.items()}, file=sys.stderr)
