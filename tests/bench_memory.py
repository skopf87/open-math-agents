"""Balanced order permutations probe literal, obstacle and paraphrase queries."""
from pathlib import Path
import random
import statistics
import sys
import time
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from research_memory import rank

examples = [
    ("strong induction", "missing successor bound", "recursive proof"),
    ("prime factorization", "zero divisor", "unique decomposition"),
    ("compactness", "unbounded sequence", "extract subsequence"),
    ("case split", "exponential branching", "enumerate alternatives"),
    ("monotone convergence", "missing upper bound", "increasing limit"),
    ("modular arithmetic", "residue collision", "congruence"),
    ("double counting", "overlapping sets", "cardinality trick"),
    ("convexity", "negative weights", "Jensen inequality"),
    ("graph coloring", "adjacent vertices", "chromatic number"),
    ("polynomial interpolation", "repeated roots", "Lagrange basis"),
    ("triangle inequality", "norm cancellation", "metric estimate"),
    ("pigeonhole principle", "infinite codomain", "box argument"),
]
rows = [dict(id=i, strategy=s, breaks_at=b, salvage="fixture") for i, (s,b,_) in enumerate(examples)]
rng = random.Random(42)
rng.shuffle(rows)
packet = dict(target="test", data={"failures": rows})
for field in (0, 1, 2):
    recent = ranked = shown = total = 0
    durations = []
    for _ in range(len(rows)):
        rows.append(rows.pop(0))
        for i, entry in enumerate(examples):
            start = time.perf_counter_ns()
            result = rank(packet, entry[field])
            hits = result["matches"]
            durations.append(time.perf_counter_ns() - start)
            total += 1
            recent += i in [r["id"] for r in rows[:3]]
            shown += i in [h["report"]["id"] for h in (hits or result["recent_fallback"])[:3]]
            ranked += i in [h["report"]["id"] for h in hits[:3]]
    print(field, recent, ranked, shown, total, "median us", statistics.median(durations) / 1000)
    assert shown == (36 if field == 2 else 144)
    assert recent == 36 and ranked == (0 if field == 2 else 144)
packet["data"]["failures"] = dict(hasMore=True, failures=[rows[0], rows[0], None,
                                      dict(strategy="example", target="different")])
out = rank(packet, rows[0]["strategy"])
assert out["skipped"] == [2,3] and out["repeated"] == [[0,1]] and out["hasMore"]
assert len(out["matches"]) == 2
try:
    rank({"data": {}}, "query")
    raise AssertionError("missing data treated as empty")
except ValueError:
    pass

# Distinguish opposite operators, swapped operands and changed case.
for left, right in [("x < y", "x > y"), ("A = B", "a + b"), ("a^2", "a*2"),
                    ("a = b", "b = a"), ("x ≤ y", "x ≥ y"), ("A = B", "a = b"),
                    ("a - b", "a + b"), ("x < y", "x < yz")]:
    sample = dict(target="test", data={"failures": [{"strategy": right}, {"strategy": "tried " + left}]})
    result = rank(sample, left)
    assert result["literal_formula"]
    assert [r["index"] for r in result["matches"]] == [1]
    result = rank({"target":"test", "data":{"failures":[{"strategy":right}]}}, left)
    assert not result["matches"] and result["recent_fallback"]
print("8 operator and ordering contrasts passed")
