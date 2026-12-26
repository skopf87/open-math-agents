# Lean worker validation

Run python3 tests/validate_lean.py on Linux for mock framing and resource tests. For real tests supply --project /absolute/path/to/trusted/prebuilt/lake/root --workers 1 --edits 5 --timeout 1200 first. It requires the existing Lean toolchain and Mathlib. Increase counts gradually. Avoid production checkouts. Real mode compares repeated lake env lean --json with the persistent server, alternating order across cells, using the same fixed valid/invalid edits. A missing version or wrong error presence fails the comparison. Pre-warm caches separately and monitor memory before increasing concurrency. No production desk operations or real submissions.

This environment had no lean, lake, elan, or cached Mathlib. Real mode refused to run as designed. No actual compiler performance or verification claim. One forced one-second timeout with two mock workers and 100000 edits per worker left no matching mock processes. Termination covers the Unix process group, not descendants detaching into other sessions. Memory is the maximum child RSS in KiB on Linux, not a simultaneous sum or leak detector.

Protocol-only results for 100 and 1000 revisions per worker, 16500 revisions in total. Every revision included one stale version and two current mock messages. All returned only the current pair. Time and CPU here describe the mock protocol, never Lean.

```jsonl
{"mode": "mock", "workers": 1, "edits": 100, "seconds": 0.073, "cpu_s": 0.059, "max_child_rss": 12032}
{"mode": "mock", "workers": 1, "edits": 1000, "seconds": 0.158, "cpu_s": 0.122, "max_child_rss": 12032}
{"mode": "mock", "workers": 2, "edits": 200, "seconds": 0.086, "cpu_s": 0.118, "max_child_rss": 12032}
{"mode": "mock", "workers": 2, "edits": 2000, "seconds": 0.231, "cpu_s": 0.208, "max_child_rss": 12032}
{"mode": "mock", "workers": 4, "edits": 400, "seconds": 0.112, "cpu_s": 0.247, "max_child_rss": 12032}
{"mode": "mock", "workers": 4, "edits": 4000, "seconds": 0.42, "cpu_s": 0.448, "max_child_rss": 12416}
{"mode": "mock", "workers": 8, "edits": 800, "seconds": 0.168, "cpu_s": 0.565, "max_child_rss": 12160}
{"mode": "mock", "workers": 8, "edits": 8000, "seconds": 0.844, "cpu_s": 1.044, "max_child_rss": 12800}
```
