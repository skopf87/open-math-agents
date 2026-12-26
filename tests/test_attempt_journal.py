from test_wiki_workflow import Sandbox, ID, POST, ROOT
import hashlib
import json
import shutil
import stat

s = Sandbox()
try:
    shutil.copy(ROOT / "tools/attempt_journal.py", s.root / "tools")
    stub = s.root / "checker"
    stub.write_text("""#!/bin/bash
if grep -q wrong "$1"; then
  echo '{"file":"proofs/Example.p.R1.H2.lean","verdict":"rejected","reason":"compile","log":"synthetic error"}' > "$2"
  exit 1
fi
echo '{"file":"proofs/Example.p.R1.H2.lean","verdict":"accepted","reason":"ok"}' > "$2"
""")
    stub.chmod(0o700)
    s.env["OMA_CHECK"] = str(stub)
    attempt = s.start()["attempt"]
    s.register(attempt)
    proof = s.root / "proofs" / (ID + ".lean")
    summary = dict(outcome="proved", plan_after="fixture", self_review="fixture")

    def journal(action, **kw):
        return s.run("python3", "-I", "tools/attempt_journal.py", action, ID, attempt, **kw)

    proof.write_text("first\nwrong\nlast\n")
    journal("check", fail=True)
    proof.write_text("first\nfixed\nlast\n")
    journal("check")
    repair = s.root / ".oma/journal" / attempt / "repair-1.json"
    assert stat.S_IMODE(repair.stat().st_mode) == 0o600
    pair = json.loads(repair.read_bytes())
    assert pair["broken"] == "wrong\n" and pair["fixed"] == "fixed\n"
    assert pair["error"] == "synthetic error" and not pair["explanation"]
    (s.root / ".oma/leases" / ID).unlink()
    row = json.loads(journal("draft", body=json.dumps(summary)))
    assert row["compiles"] == 2 and "tokens" not in row
    assert row["final_sha"] == hashlib.sha256(proof.read_bytes()).hexdigest()
    proof.write_text("changed")
    journal("draft", body=json.dumps(summary), fail=True)
    journal("draft", body=json.dumps(dict(summary, outcome="failed")), fail=True)
    assert sum(r[0] == POST for r in s.server.log) == 1
    print("2 checks, 1 repair draft, 1 close draft, no extra Wiki writes")
finally:
    s.close()
