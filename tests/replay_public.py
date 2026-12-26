"""Offline public data replay. No production calls, text or identifiers printed."""
from pathlib import Path
import json
import re
import sys
import hashlib

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compact_context import encode, compact, expand


def clean(text):
    text = re.sub(r"https?://\S+", "[link]", text)
    text = re.sub(r"[\w.+-]+@[\w.-]+", "[email]", text)
    return re.sub(r"(?<!\w)@[\w-]+", "[handle]", text)


def packets(data):
    fields = {
        "returns": ("total", "seems_false", "missing_lemma", "too_hard", "broken", "other"),
        "catalog": ("title", "kind", "difficulty", "excerpt", "fields"),
        "failures": ("kind", "strategy", "breaks_at", "salvage"),
    }
    for name in fields:
        rows = []
        for record in data[name]:
            row = {k: clean(v) if isinstance(v, str) else v for k, v in record.items() if k in fields[name]}
            if name == "returns":
                assert row["total"] == sum(row[k] for k in fields[name][1:])
            if name == "failures":
                assert row.get("strategy") and row.get("breaks_at")
            rows.append(row)
        yield name, len(rows), dict(data={name: rows})
    for i, brief in enumerate(data["briefs"]):
        yield "brief" + str(i), 1, dict(data={"brief": clean(brief)})
    # Same public problem. No invented frontier or problem API replies.
    yield "brief+failures", 1, dict(data=dict(brief=clean(data["briefs"][0]),
        failures=[{k: clean(v) for k,v in row.items() if k in fields["failures"] and isinstance(v,str)}
                  for row in data["failures"]]))


if __name__ == "__main__":
    for key, n, packet in packets(json.loads(Path(sys.argv[1]).read_bytes())):
        reduced = compact(packet)
        assert expand(reduced) == packet
        original = encode(packet).encode()
        other = encode(reduced).encode()
        assert len(other) <= len(original)
        print(key, n, len(original), len(other), hashlib.sha256(original).hexdigest()[:16])
