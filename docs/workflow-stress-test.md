# Mock load and throttling

Run python3 tests/bench_stress.py. Three synchronized bursts per cell, independent temporary checkout per client. Five HTTP calls per cold assignment including the simulated reservation, no real endpoints. All clients see the same synthetic assignment in separate workspaces. This tests arrival pressure, not server assignment uniqueness. A single threaded HTTP service with concurrent handlers delays accepted requests 75 ms. The optional overload model rejects only Wiki reads when more than six requests are in flight. All rejected reads return HTTP 429 with Retry-After 90. Assert retained leases, correct complete or partial responses, cooldown recording, and no extra attempts. No fault injection in writes.

87/87 complete without a cap. 12/87 complete under the artificial cap, 188 rejected reads. A fast partial response can look faster than success. Compare completeness before latency. The cap is invented for this simulation. It says nothing about actual server capacity. Small cells, nearest-rank tails often equal the maximum. Times in ms, includes client startup.

```jsonl
{"clients": 1, "capped": false, "trials": 3, "complete": 3, "throttled": 0, "peak": 4, "p50": 563, "p95": 684, "p99": 684}
{"clients": 1, "capped": true, "trials": 3, "complete": 3, "throttled": 0, "peak": 4, "p50": 581, "p95": 609, "p99": 609}
{"clients": 4, "capped": false, "trials": 12, "complete": 12, "throttled": 0, "peak": 16, "p50": 551, "p95": 655, "p99": 655}
{"clients": 4, "capped": true, "trials": 12, "complete": 3, "throttled": 23, "peak": 10, "p50": 504, "p95": 525, "p99": 525}
{"clients": 8, "capped": false, "trials": 24, "complete": 24, "throttled": 0, "peak": 28, "p50": 542, "p95": 626, "p99": 639}
{"clients": 8, "capped": true, "trials": 24, "complete": 1, "throttled": 57, "peak": 15, "p50": 522, "p95": 576, "p99": 595}
{"clients": 16, "capped": false, "trials": 48, "complete": 48, "throttled": 0, "peak": 40, "p50": 921, "p95": 1159, "p99": 1178}
{"clients": 16, "capped": true, "trials": 48, "complete": 5, "throttled": 108, "peak": 15, "p50": 865, "p95": 981, "p99": 1003}
```
