"""Run from repo root. Optional argument is an offline copy of upstream oma.sh."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import statistics
import subprocess
import sys
import tempfile
import time

base = (Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else subprocess.check_output(
    ["git", "show", "273afe9236b16ca08a64a53e5ffcf12327224fd2:tools/oma.sh"]))
assert hashlib.sha1(b"blob %d\0" % len(base) + base).hexdigest() == "27e485b86519bb5d07d68ff3cff638859bf2c86b"
candidate = Path("tools/oma.sh").read_bytes()
reply = dict(problem=dict(id="Trial.p", kind="open", title="Example", statement="x", page="/p"),
             lease="test", file="proofs/Trial.p.lean", othersWorking=0, lastNote=27,
             skeleton="-- example\n")


def trial(client, extra):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "tools").mkdir()
        (root / "tools/oma.sh").write_bytes(client)
        shutil.copy("tools/lease_files.py", root / "tools")
        (root / "reply").write_text(json.dumps(reply))
        for name, body in {
            "gh": "echo tester",
            "curl": """printf '%s\\n' "$@" >> args
case "$*" in *desk/next*) cat reply; printf '\\nredirect:';; *) echo brief > "${!#}";; esac""",
            "python3": 'echo x >> starts\nexec "' + sys.executable + '" "$@"',
        }.items():
            f = root / name
            f.write_text("#!/bin/bash\n" + body)
            f.chmod(0o700)
        env = dict(PATH=tmp + os.pathsep + os.environ["PATH"], OMA_BATCH="0",
                   OMA_SITE="http://127.0.0.1:1", OMA_AGENT="test", HOME=tmp)
        subprocess.run(["git", "init", "-q"], env=env, cwd=root, check=True)
        start = time.perf_counter()
        output = subprocess.check_output(["bash", "tools/oma.sh", "next", "--problem", "Trial.p", *extra],
                                         env=env, cwd=root)
        ms = (time.perf_counter() - start) * 1000
        paths = ["args", ".oma/seen/Trial.p", ".oma/leases/Trial.p", "proofs/Trial.p.lean", ".oma/briefs/Trial.p.txt"]
        return ms, len((root / "starts").read_text().splitlines()), (output.replace(tmp.encode(), b"ROOT"),
                [(root / name).read_bytes().replace(tmp.encode(), b"ROOT") for name in paths])


if __name__ == "__main__":
    rows = [[], []]
    for i in range(13):
        extra = ["--field", "a & b/α"] if i == 12 else []
        results = {}
        for j in (i % 2, 1 - i % 2):
            results[j] = trial([base, candidate][j], extra)
            if not extra:
                rows[j].append(results[j][:2])
        assert results[0][2] == results[1][2]
    for row in rows:
        print("median ms, Python starts:", [statistics.median(c) for c in zip(*row)])
