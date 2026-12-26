"""Protocol test by default. Pass a trusted, prepared Lake root to time actual Lean."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lean_worker import run, receive, send


def mock():
    version = 0
    while True:
        msg = receive(sys.stdin.buffer)
        method = msg["method"]
        if method == "exit":
            return
        if method == "textDocument/didOpen":
            assert version == 0
            version = 1
        if method == "textDocument/didChange":
            version += 1
        if method == "textDocument/waitForDiagnostics":
            p = msg["params"]
            assert p["version"] == version
            for v, inc in [(version - 1, False), (version, False), (version, True)]:
                send(sys.stdout.buffer, dict(method="textDocument/publishDiagnostics",
                    params=dict(uri=p["uri"], version=v, diagnostics=[dict(message=str(v))], isIncremental=inc)))
        if "id" in msg:
            send(sys.stdout.buffer, dict(id=msg["id"], result={}))


if __name__ == "__main__":
    if sys.argv[1:] == ["--mock"]:
        mock()
        sys.exit()
    real = len(sys.argv) > 1
    root = Path(sys.argv[1]).resolve() if real else Path.cwd()
    for n in (5, 10, 25):
        edits = ["import Mathlib\nexample : Nat := " + ("True" if i % 2 else str(i)) + "\n" for i in range(n)]
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            file = Path(tmp) / "Scratch.lean"
            cmd = ["lake", "env", "lean", "--server"] if real else [sys.executable, str(Path(__file__).resolve()), "--mock"]
            if real:
                start = time.monotonic()
                for i, edit in enumerate(edits):
                    file.write_text(edit)
                    p = subprocess.run(["lake", "env", "lean", "--json", str(file)], cwd=root,
                                       capture_output=True, timeout=180)
                    assert p.returncode == i % 2, p.stderr
                print("fresh seconds", time.monotonic() - start)
            file.write_text(edits[0])
            start = time.monotonic()
            rows = list(run(root, file, edits, cmd))
            assert len(rows) == n
            for i, row in enumerate(rows):
                if real:
                    assert row["diagnostics"] is not None
                    assert any(m.get("severity") == 1 for m in row["diagnostics"]) == bool(i % 2)
                else:
                    assert row["diagnostics"] == [dict(message=str(i + 1))] * 2
            print(n, "edits, one server", time.monotonic() - start if real else "mock protocol OK")
