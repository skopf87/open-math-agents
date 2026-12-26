# Proposed PR — [infra] reduce next startup and preserve leases on partial replies

This standalone candidate changes the common next path and the lease helper only. It adds no requests or Wiki dependencies. The route operation saves the lease through the existing atomic replacement before parsing optional routing metadata. A malformed note cursor restarts from zero, which can replay notes. Malformed routing fields fail with a retained lease. The ASCII fast path falls back to urllib for escaping. Coordinate deployment of the shell and Python files.

Run bash -n tools/oma.sh, bash tests/test_oma.sh, python3 tests/test_route.py and python3 tests/bench_next.py. For shallow checkouts pass an offline upstream oma.sh to the benchmark. On a shared Linux worker 12 paired shell-mock trials gave medians of 389.0 ms upstream vs 138.1 ms here (14 vs 4 Python starts). One additional escaping pair passed. These measure client cost, not model latency or production throughput. Four routing tests and 233 shell PASS entries. Bubblewrap could not run, so sandbox-specific coverage was skipped. No Windows, macOS or fleet validation. Test checkout held the relevant upstream tools and mock fixtures only.

Before filing, check actual response compatibility in other disciplines and link a real tracking issue per AGENTS.md. Maintainer merge required.
