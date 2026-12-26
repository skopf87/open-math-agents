import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compact_context import compact, encode, expand
from test_wiki_workflow import Sandbox, READS, DATA

text = "∀ n : Nat, example repeated lemma " * 12
for copies in (0, 1, 2, 5, 20):
    data = {"brief": "brief", "problem": [{"credit": str(i), "lemma": text} for i in range(copies)],
            "failures": [{"$text": 42}, {"$$": "x"}]}
    packet = dict(data=data, errors={}, complete=True)
    packed = compact(packet)
    assert expand(packed) == packet
    before, after = [len(encode(x).encode()) for x in (packet, packed)]
    assert after <= before
    print(copies, before, after)

s = Sandbox()
try:
    from shutil import copy
    copy(Path(__file__).resolve().parents[1] / "tools/compact_context.py", s.root / "tools")
    s.env["OMA_COMPACT"] = "1"
    s.server.overrides[READS["problem"]] = (200, [text, text])
    packet = s.start()
    assert packet["encoding"] == "shared-strings-v1"
    assert expand(packet)["data"] == dict(DATA, problem=[text, text])
    assert len(s.server.log) == 5
finally:
    s.close()
