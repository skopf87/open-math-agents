# Agent workflow v2 experiment

This integration is based on Wiki commit 65ea085138a78f6a364e28b7d5524eda3f418d25. It combines the startup changes, read-only diagnostics and two optional features (lossless compact context and advisory preflight). They are independent at runtime. No cached checker verdicts, persistent verifier, autonomous delivery or automatic reporting. For the original operating instructions and side effects see [Wiki workflow](wiki-workflow.md). All research and compiler output is untrusted data.

## Reproduce

From the repository root with Python 3.9+, Bash, Git, curl, jq and test prerequisites, run:

```sh
bash -n tools/oma.sh
bash tests/test_oma.sh
python3 tests/test_wiki_workflow.py
python3 tests/test_diagnostics.py
python3 tests/test_compact_context.py
python3 tests/test_integrated_context.py
python3 tests/bench_preflight.py
python3 tests/bench_next.py
python3 tests/bench_integration.py > runs.jsonl
```

The timing harness reads pinned blobs for the unchanged upstream client and the first Wiki experiment. With shallow history, give bench_integration.py --upstream and --wiki paths to local trees containing the two matching tools directories. bench_next.py accepts the upstream shell file as its first argument. The stand-alone CLI experiment uses upstream 273afe9236b16ca08a64a53e5ffcf12327224fd2, with identical oma.sh and lease helper blobs to the original Wiki benchmark. All tests are local, including simulated desk reservations and POSTs.

## Design

For each injected delay, eight randomized blocks each run four paths on fresh fixtures. The timer covers process startup, assignment, four context inputs and the opening POST using a fixed forecast. Serial and parallel use the same upstream client and differ in whether the agent runs the Wiki queries independently or concurrently after next. Wiki v1 and v2 have two agent commands. V2 uses the faster dispatch. Additional preflight and compact mode are off for this comparison to keep the workload identical. Test them separately. The test scripts use isolated roots so only files used by each workflow are needed locally.

Medians below are milliseconds, measured on a shared Linux worker with overlapping tests. Treat small deltas cautiously. No agent inference, external latency distribution, new mathematics, Lean compilation or token measurements are included.

| Delay | Serial | Parallel | Wiki v1 | Integrated | Saved vs serial | Saved vs parallel | Saved vs v1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 417.8 | 402.1 | 551.8 | 357.7 | 14.4% | 11.1% | 35.2% |
| 100 | 1058.1 | 822.1 | 886.5 | 682.4 | 35.5% | 17.0% | 23.0% |
| 300 | 2251.3 | 1612.1 | 1480.2 | 1277.9 | 43.2% | 20.7% | 13.7% |

All 96 trials preserved the four requested payloads, with matching registration fields. Six HTTP requests and 4340 request plus response body bytes per trial, excluding headers. Zero HTTP errors in 576 healthy mock requests. Counting individual shell commands, six invocations became two. Commands can already be grouped manually. These timings do not substantiate 50–150 seconds saved per attempt.

Shell syntax, 233 shell PASS entries, seven Wiki tests and focused scripts passed. The sandbox-specific shell case was skipped because bubblewrap could not run here. The test checkout used the relevant files retrieved by commit from GitHub with an empty data directory for the mock suite. No full proof corpus was fetched.

## Additional results

* The integrated CLI replay reduced median local startup from 365 to 155 ms (14 to 5 Python starts). This timing uses a separate shell mock.
* Additional preflight vs sequential index and local checks: 347 → 319 ms with zero added delay and 784 → 593 ms at 150 ms. This can add network load when an agent previously skipped that lookup. A failed index read explicitly reports unknown even on a research cache hit.
* The combined cold and warm test exercised compact context with preflight. It recovered identical data, refreshed the advisory and never registered an attempt. Synthetic repetition tests show context reduction when long strings recur. No corpus-wide token savings are established.
* Keep guarded submission, LSP, journals and failure ranking separate. The existing submit already performs a full check. LSP has only mock protocol coverage. Journals contain private data and require review. Lexical retrieval did not solve paraphrase matching.

## Independent branches and evidence

- [oma-cli-performance](https://github.com/skopf87/open-math-agents/blob/3abca03980a13cb73d5629df6c1476f3a3b6eb03/docs/oma-cli-performance.md)
- [smart-lean-diagnostics](https://github.com/skopf87/open-math-agents/blob/80c1a3a1b769eda47bda66a1c979a63c6769fa31/docs/smart-lean-diagnostics.md)
- [research-context-compression](https://github.com/skopf87/open-math-agents/blob/95d3639a9fb410342f1a538b0b840c401d0e43cf/docs/research-context-compression.md)
- [lean-check-reuse](https://github.com/skopf87/open-math-agents/blob/f37f13ff5149a18592dfef5aa58917e9b8ac40d4/docs/lean-check-reuse.md)
- [persistent-lean-worker](https://github.com/skopf87/open-math-agents/blob/bcc0e2f15f890b9bd6ac7ecabe3f38e16af3adec/docs/persistent-lean-worker.md)
- [parallel-preflight](https://github.com/skopf87/open-math-agents/blob/e7952e31f6276d89448d3b95baf5ba7b20c5928a/docs/parallel-preflight.md)
- [attempt-lifecycle](https://github.com/skopf87/open-math-agents/blob/7a6252c6b4b918e2f3e5930a8ffc3adfd26b32f4/docs/attempt-lifecycle.md)
- [research-memory](https://github.com/skopf87/open-math-agents/blob/c7b9cecacb4fdfb572651de40e5dd8cfad217d6f/docs/research-memory.md)

## Proposed change for maintainers

Start with the standalone startup patch. It has a small surface, an identical-output benchmark and no additional requests. Review the Wiki commands separately with maintainers before changing live agent guidance. For an infrastructure PR use the repository's [infra] convention and a real tracking issue. Maintainer merge required.

## Individual trial times in ms

| Delay | Block | Serial | Parallel | Wiki v1 | Integrated |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 455.265 | 346.311 | 553.507 | 420.561 |
| 0 | 2 | 405.25 | 382.16 | 517.947 | 359.275 |
| 0 | 3 | 399.457 | 403.126 | 524.232 | 337.767 |
| 0 | 4 | 430.298 | 372.237 | 629.518 | 413.1 |
| 0 | 5 | 383.528 | 428.563 | 538.729 | 360.089 |
| 0 | 6 | 401.872 | 401.156 | 577.94 | 356.094 |
| 0 | 7 | 484.036 | 433.233 | 563.99 | 349.654 |
| 0 | 8 | 493.274 | 426.159 | 550.053 | 344.091 |
| 100 | 1 | 1004.145 | 776.889 | 867.26 | 665.634 |
| 100 | 2 | 1109.502 | 857.864 | 851.932 | 921.401 |
| 100 | 3 | 1083.094 | 847.96 | 885.312 | 722.475 |
| 100 | 4 | 1052.589 | 853.364 | 818.477 | 662.132 |
| 100 | 5 | 1063.621 | 799.394 | 950.375 | 667.013 |
| 100 | 6 | 1021.421 | 831.061 | 999.943 | 686.65 |
| 100 | 7 | 1090.76 | 807.608 | 887.639 | 694.976 |
| 100 | 8 | 1036.723 | 813.094 | 1102.931 | 678.176 |
| 300 | 1 | 2346.354 | 1651.651 | 1483.696 | 1275.101 |
| 300 | 2 | 2260.738 | 1611.451 | 1602.97 | 1293.385 |
| 300 | 3 | 2243.095 | 1613.267 | 1492.422 | 1359.614 |
| 300 | 4 | 2259.494 | 1585.06 | 1476.677 | 1279.652 |
| 300 | 5 | 2264.633 | 1612.714 | 1660.196 | 1333.791 |
| 300 | 6 | 2221.914 | 1620.718 | 1467.206 | 1269.453 |
| 300 | 7 | 2203.154 | 1582.936 | 1415.946 | 1276.145 |
| 300 | 8 | 2229.7 | 1580.208 | 1408.653 | 1262.92 |
