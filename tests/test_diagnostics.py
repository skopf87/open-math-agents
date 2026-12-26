"""Compare retained diagnostic coverage with the upstream tail."""
import json
import pathlib
import shutil
import subprocess
import tempfile

root = pathlib.Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    path = pathlib.Path(tmp)
    (path / ".oma").mkdir()
    (path / "tools").mkdir()
    for name in ("oma.sh", "lean_diagnostics.py"):
        shutil.copy(root / "tools" / name, path / "tools")

    def read(log):
        raw = json.dumps(dict(verdict="rejected", reason="compile", log=log))
        verdict = path / ".oma/verdict.json"
        verdict.write_text(raw)
        out = subprocess.check_output(["bash", "tools/oma.sh", "diagnostics"], cwd=path)
        assert verdict.read_text() == raw
        return json.loads(out), len(out)

    msg = "C:/proof.lean:5:4: error: type mismatch\n  expected Nat\n  got Int\n"
    log = msg + "proof.lean:12:8: warning: unused binder α\n" * 100
    assert len(log) <= 6000 and b"type mismatch" not in (log + "\n").encode()[-3000:]
    summary, size = read(log)
    assert summary["parsed"] == 101 and summary["unique"] == 2
    assert summary["diagnostics"][0]["message"].endswith("got Int")
    assert summary["diagnostics"][1]["count"] == 100
    assert read("timeout")[0]["fallback"] == "timeout"
    assert read(msg + msg.replace("5:4", "5:6"))[0]["unique"] == 2
    print(len(log.encode()), size, "bytes, 101 diagnostics, 2 unique")

    for raw in ("leading failure\np.lean:5:4: warning: unused binder", msg * 50,
                "".join("f:%d:1: error: x\n" % i for i in range(90))):
        result, _ = read(raw)
        if raw.startswith("leading"):
            assert result["fallback"] == "leading failure"
        cmd = ["bash", "tools/oma.sh", "diagnostics"]
        assert subprocess.check_output(cmd + ["--raw"], cwd=path) == raw.encode()
        small = subprocess.check_output(cmd + ["--compact"], cwd=path)
        assert len(small) <= len(raw.encode())
        if raw.startswith("leading"):
            assert small.startswith(b"leading")
