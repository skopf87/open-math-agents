"""Interleave upstream, first Wiki branch and integrated client. Cold loopback trials."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import statistics
import subprocess
import sys
from test_wiki_workflow import Sandbox, measure, BASE, ROOT

WIKI = "65ea085138a78f6a364e28b7d5524eda3f418d25"


def original(ref, path, sha, directory):
    content = (directory / path).read_bytes() if directory else subprocess.check_output(
        ["git", "show", ref + ":" + path], cwd=ROOT)
    if hashlib.sha1(b"blob %d\0" % len(content) + content).hexdigest() != sha:
        raise ValueError("unexpected baseline for " + path)
    return content


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--upstream", type=Path)
    parser.add_argument("--wiki", type=Path)
    parser.add_argument("--runs", type=int, default=8)
    args = parser.parse_args()
    base = original(BASE, "tools/oma.sh", "27e485b86519bb5d07d68ff3cff638859bf2c86b", args.upstream)
    first = {p: original(WIKI, p, sha, args.wiki) for p, sha in [
        ("tools/oma.sh", "9d4cbb04518a67b364f43ee2da62c5b1dbf04032"),
        ("tools/wiki_workflow.py", "e5e659dfafb0c95681e90c144362968f355b19a8")]}
    rng = random.Random(42)
    for delay in (0, 100, 300):
        times = {key: [] for key in ["serial", "parallel", "wiki", "integrated"]}
        for pair in range(args.runs):
            order = list(times)
            rng.shuffle(order)
            for name in order:
                s = Sandbox(base)
                try:
                    if name == "wiki":
                        for path, content in first.items():
                            (s.root / path).write_bytes(content)
                    s.server.delay = delay / 1000
                    row = measure(s, name if name in ("serial", "parallel") else "optimized")
                    times[name].append(row["ms"])
                    row.update(mode=name, pair=pair, delay=delay)
                    print(json.dumps(row), flush=True)
                finally:
                    s.close()
        print(delay, {k: round(statistics.median(v), 1) for k, v in times.items()}, file=sys.stderr)
