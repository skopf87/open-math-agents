"""Offline paired replay. See docs/wiki-json.md for inputs and commands."""
import io
import json
import re
import subprocess
import sys
from pathlib import Path
from statistics import median
from timeit import repeat
from unittest.mock import patch, Mock

candidate = Path(__file__).resolve().parents[1] / "tools/wiki_goal.py"
baseline, corpus = map(Path, sys.argv[1:3])
scripts = [compile(p.read_bytes(), str(p), "exec") for p in (baseline, candidate)]


def replay(script, goal, page):
    response = Mock(status=200)
    response.read.return_value = json.dumps(page, ensure_ascii=False).encode()
    with patch("http.client.HTTPSConnection") as client, patch("sys.argv", ["wiki_goal.py", "sample"]), \
            patch("sys.stdin", io.TextIOWrapper(io.BytesIO(goal.encode()))), \
            patch("sys.stdout", io.TextIOWrapper(io.BytesIO())) as stdout:
        client.return_value.getresponse.return_value = response
        exec(script, {"__name__": "__main__"})
        request = client.return_value.request
        request.assert_called_once()
        body, output = request.call_args.args[2], stdout.buffer.getvalue()
    assert json.loads(body) == {"goal": goal, "problem": "sample"}
    assert output.endswith(b"\n") and output.count(b"\n") == 1
    return body, output


def compare(goal, page):
    old, new = (replay(s, goal, page) for s in scripts)
    for i in range(2):
        assert json.loads(old[i]) == json.loads(new[i])
        if i == changed:
            assert new[i] == compact(json.loads(old[i])) + b"\n" * i
        else:
            assert old[i] == new[i]
    return [old[changed], new[changed]]


def compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode()


def original(obj):
    return json.dumps(obj, ensure_ascii=not changed).encode()


changed = {"request": 0, "output": 1}[sys.argv[3]]
hits = []
for topic in ("Finset", "List", "Option", "Set"):
    lines = (corpus / (topic + ".lean")).read_text(encoding="utf-8").splitlines()
    for line in lines:
        match = re.match(r"^(?:theorem|lemma) ((\S+) .*?) :=", line)
        if match:
            hits.append(dict(name=match[2], signature=match[1], source="mathlib"))
assert len(hits) == 406
for value in ['a  b, "c": d\\e\nf', "漢字 ∀ α → ℕ 𝔸 é", "a\t\x00b", "a\u202eb\u200b", "α"*4096]:
    compare(value, {"results": [{"signature": value, "extra": "omit", "proof": None}]})
for size in ([0, 1, 3, 15] if changed else [3]):
    rows = []
    for i, hit in enumerate(hits):
        window = (hits + hits)[i:i+size]
        page = {"results": window[:3], "subgoals": [
            {"goal": window[j]["signature"], "reason": "sample", "results": window[j:j+3]}
            for j in range(3, size, 3)]}
        rows.append(compare(hit["signature"], page))
    print("hits", size, "pairs", len(rows), "bytes", [sum(map(len, col)) for col in zip(*rows)])
    if changed and len(sys.argv) == 6:
        raw = json.dumps([[x.decode() for x in row] for row in rows]).encode()
        counts = json.loads(subprocess.check_output(["node", *sys.argv[4:]], input=raw))
        print("tokens", list(map(sum, zip(*counts))), "increases", sum(b>a for a,b in counts))
    objects = [json.loads(row[0]) for row in rows]
    if changed:
        # A wrapper that parses and serializes again erases formatting differences.
        assert all(original(json.loads(a)) == original(json.loads(b)) for a, b in rows)
    else:
        for ascii_only in (True, False):
            for separators in (None, (",", ":")):
                print("ASCII", ascii_only, "separators", separators,
                      sum(len(json.dumps(o, ensure_ascii=ascii_only, separators=separators).encode())
                          for o in objects))
    times = [[], []]
    for turn in range(10):
        for k in (turn % 2, 1 - turn % 2):
            encode = (original, compact)[k]
            t = repeat(lambda: [encode(obj) for obj in objects], number=3, repeat=1)[0]
            times[k].append(t * 1e6 / (3 * len(objects)))
    print("median us per serialization", [round(median(t), 2) for t in times])
