"""Unix-only bounded validation. No setup downloads. Use an existing trusted Lake project."""
import argparse
import concurrent.futures
import json
import os
from pathlib import Path
import resource
import shutil
import signal
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lean_worker import run

def series(root, count, real, fresh):
    messages = []
    cmd = ["lake", "env", "lean", "--server"] if real else [
        sys.executable, "-B", str(Path(__file__).with_name("bench_lean_worker.py")), "--mock"]
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        scratch = Path(tmp) / "Scratch.lean"
        edits = ["import Mathlib\nexample : Nat := " + ("True" if i % 2 else str(i)) + "\n" for i in range(count)]
        scratch.write_text(edits[0])
        if fresh:
            for i, edit in enumerate(edits):
                scratch.write_text(edit)
                result = subprocess.run(["lake", "env", "lean", "--json", str(scratch)],
                                        capture_output=True, cwd=root, timeout=180, text=True)
                diagnostics = [json.loads(x) for x in result.stdout.splitlines() if x.startswith("{")]
                error = any(x.get("severity") == "error" for x in diagnostics)
                if result.returncode != i % 2 or error != bool(i % 2):
                    raise RuntimeError("fresh compiler did not match the known valid/invalid revision")
                messages.append(error)
        else:
            for i, record in enumerate(run(root, scratch, edits, cmd)):
                diagnostics = record["diagnostics"]
                if diagnostics is None:
                    raise RuntimeError("missing versioned diagnostics")
                if real:
                    error = any(x.get("severity") == 1 for x in diagnostics)
                    if error != bool(i % 2):
                        raise RuntimeError("server disagrees with expected revision")
                elif [x["message"] for x in diagnostics] != [str(i + 1)] * 2:
                    raise RuntimeError("stale or missing mock diagnostics")
                messages.append(True)
        if len(messages) != count:
            raise RuntimeError("missing edits")
    return len(messages)


def batch(args):
    with tempfile.TemporaryDirectory(dir=args.project) as tmp:
        root = str(args.project or Path(tmp).resolve())
        cmd = [sys.executable, "-B", str(Path(__file__).resolve()), "--child",
               "--workers", str(args.workers[0]), "--edits", str(args.edits[0])]
        if args.project:
            cmd += ["--project", root]
        if args.fresh:
            cmd.append("--fresh")
        proc = subprocess.Popen(cmd, start_new_session=True, cwd=tmp, stdout=subprocess.PIPE, text=True)
        try:
            out, _ = proc.communicate(timeout=args.timeout)
            if proc.returncode:
                raise RuntimeError("validation child failed")
            return json.loads(out)
        finally:
            # Also clean up descendants if a server outlived its parent.
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", type=Path)
    parser.add_argument("--workers", nargs="+", type=int, default=[1, 2, 4, 8])
    parser.add_argument("--edits", nargs="+", type=int, default=[100, 1000])
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--child", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--fresh", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if min(args.workers + args.edits + [args.timeout]) < 1:
        parser.error("positive sizes required")
    if args.project:
        args.project = args.project.resolve()
        if not (shutil.which("lean") and shutil.which("lake") and args.project.is_dir()):
            parser.error("real mode requires Lean, Lake and a prepared project")
    if args.child:
        n, edits = args.workers[0], args.edits[0]
        start = time.monotonic()
        with concurrent.futures.ThreadPoolExecutor(n) as pool:
            total = sum(pool.map(lambda _: series(args.project or Path.cwd(), edits, bool(args.project), args.fresh),
                                 range(n)))
        usage = resource.getrusage(resource.RUSAGE_CHILDREN)
        print(json.dumps(dict(mode=("fresh" if args.fresh else "LSP") if args.project else "mock",
            workers=n, edits=total, seconds=round(time.monotonic()-start,3),
            cpu_s=round(usage.ru_utime+usage.ru_stime,3), max_child_rss=usage.ru_maxrss)))
    else:
        for i, n in enumerate(args.workers):
            for j, edits in enumerate(args.edits):
                modes = [False, True] if args.project else [False]
                if (i+j) % 2:
                    modes.reverse()
                for fresh in modes:
                    cell = argparse.Namespace(project=args.project, workers=[n], edits=[edits],
                                              timeout=args.timeout, fresh=fresh)
                    print(json.dumps(batch(cell)), flush=True)
