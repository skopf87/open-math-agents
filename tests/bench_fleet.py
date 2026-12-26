"""Artificial six-handler cap. Include time waiting for a fleet slot."""
from bench_stress import trial
import statistics
import math
import random

configs = [(4,16), (1,16), (2,3), (1,6)]
results = {c: [] for c in configs}
rng = random.Random(38)
for _ in range(3):
    rng.shuffle(configs)
    for c in configs:
        results[c].append(trial(16, True, *c))
for config, blocks in results.items():
    samples = [sample for block, _, _ in blocks for sample in block]
    ms = sorted(t for t, _, _ in samples)
    print(config, "complete", sum(ok for _,ok,_ in samples), "429", sum(e for _,_,e in blocks),
          "p50/p95/p99", round(statistics.median(ms)), round(ms[math.ceil(.95*len(ms))-1]), round(ms[-1]))
