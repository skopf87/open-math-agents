"""Ensure compression and fresh preflight coexist on both cold and warm reads."""
import json
import shutil
import sys
from test_wiki_workflow import Sandbox, ID, ROOT, READS, DATA, POST
sys.path.insert(0, str(ROOT / "tools"))
from compact_context import expand

s = Sandbox()
try:
    shutil.copy(ROOT / "tools/compact_context.py", s.root / "tools")
    s.env.update(OMA_COMPACT="1", OMA_PREFLIGHT="1")
    path = "/api/desk/taken?ids=" + ID + "&by=tester"
    s.server.overrides[path] = (200, {"taken": {}})
    problem = ["lemma " * 120] * 4
    s.server.overrides[READS["problem"]] = (200, problem)
    cold = s.start()
    assert cold["encoding"] == "shared-strings-v1"
    assert cold["preflight"]["status"] == "no_reported_match"
    assert expand(cold)["data"] == dict(DATA, problem=problem)
    s.server.overrides[path] = (503, {})
    warm = json.loads(s.oma("research-context", ID))
    assert warm["sources"]["problem"] == "cache"
    assert warm["preflight"]["status"] == "unknown"
    assert expand(warm)["data"] == expand(cold)["data"]
    assert warm["attempt"] == cold["attempt"]
    assert len(s.server.log) == 8 and all(x[0] != POST for x in s.server.log)
    print("Combined cold and warm paths passed")
finally:
    s.close()
