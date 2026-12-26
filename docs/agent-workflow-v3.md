# Workflow V3 review, 26 December 2026

**Recommendation:** propose the standalone next/lease change first. Keep research-next optional. V3 combines the lease and Wiki fixes with bounded concurrency and single-line Unicode JSON. The standalone fast CLI with manual parallel reads is the important control. The journal, research-memory and Lean experiments are separate. No live reservations or submissions were made during testing.

See [usage and side effects](wiki-workflow.md). OMA_CONTEXT_WORKERS limits the thread pool to 1–5 per invocation, validated before the desk request. The default 5 allows four context reads plus optional preflight. Preflight queues after required reads. The cap applies locally. Coordinate different agents separately. The JSON line is UTF-8 and escapes line separators and bidi control characters. Keep OMA_COMPACT off unless repeated strings actually justify indirection. Code that expects ASCII must decode UTF-8. Existing next retains its normal output.

## Independent investigations

- [next-routing](https://github.com/skopf87/open-math-agents/blob/6b66b6ce347bdeb8238eec6d02dd8fcf7a8d317a/docs/next-routing.md)
- [wiki-workflow](https://github.com/skopf87/open-math-agents/blob/e4cba22a943118901b801ae32c01679b7ca5b730/docs/wiki-workflow.md)
- [workflow-stress-test](https://github.com/skopf87/open-math-agents/blob/6f6f25c005e7113c9e7775e1048122efbce3b1b0/docs/workflow-stress-test.md)
- [workflow-real-data](https://github.com/skopf87/open-math-agents/blob/e36e4a577d362ad4ea243a94a329de8144489d38/docs/workflow-real-data.md)
- [workflow-token-benchmark](https://github.com/skopf87/open-math-agents/blob/f59189bb58e0401b06c3aaadd27c7aec8ac7d746/docs/workflow-token-benchmark.md)
- [lean-performance-validation](https://github.com/skopf87/open-math-agents/blob/880d255d66341f7cbcdde11c7cdc323d6966d9ef/docs/lean-performance-validation.md)
- [research-memory](https://github.com/skopf87/open-math-agents/blob/34f0fd30182fa561e075cd6690521bd15d47af46/docs/research-memory.md)
- [attempt-lifecycle](https://github.com/skopf87/open-math-agents/blob/c90871be8b69f707d88122d9969a555da7055692/docs/attempt-lifecycle.md)

## Reproduction

Run from the root with a local copy of the pinned history. With shallow history supply tests/bench_v3.py with --upstream and --v2 directories. The harness verifies file hashes. For the shell suite our checkout had the relevant upstream tools and fixtures with an empty data directory. No proof corpus or real Lean dependency was exercised.

```sh
bash -n tools/oma.sh
bash tests/test_oma.sh
for name in route hardening wiki_workflow v3 diagnostics compact_context integrated_context; do
  python3 "tests/test_$name.py" || exit 1
done
python3 tests/bench_stress.py
python3 tests/bench_fleet.py
python3 tests/bench_v3.py > results.jsonl
```

All focused scripts passed. The shell suite recorded 233 PASS entries. Bubblewrap could not run, so sandbox-specific coverage was skipped. No Windows, macOS, live model or real compiler validation.

## Load sensitivity

The stress script uses one loopback mock, independent checkouts, 75 ms service delay and an artificial six-handler threshold for Wiki reads. No production capacity is inferred. The fleet script compares three bursts of 16 simultaneous clients per configuration. Its local semaphore simulates an external scheduler. It is not a distributed limiter. Latency includes waiting for a slot. The 99th percentile here is the maximum of 48 observations. Successful responses are required before drawing latency conclusions.

| Read workers | Simultaneous clients admitted | Complete / 48 | HTTP 429 | p50 ms | p95 ms | p99 ms |
|---:|---:|---:|---:|---:|---:|---:|
|4|16|4|110|946|1064|1071|
|1|16|10|75|1451|1671|1788|
|2|3|48|0|2059|3935|4269|
|1|6|48|0|1676|2741|2870|

## Paired timing

Serial and parallel run upstream next and separate curl calls. Fast parallel runs V3 next and separate parallel reads. V2 and V3 run research-next plus research-register. Optional preflight and reference sharing are off. Each block permutes these five paths on fresh fixtures with seed 39. The same seed was used for both series. Series A overlapped the upstream shell suite. Series B did not. Both ran on a shared Linux worker. Times include process overhead and a fixture forecast, no agent reasoning. No timing threshold or significance test was used. Six individual top-level commands vs two can be grouped differently by agents.

All 180 runs matched four fixture data sources and the supplied registration fields. Six HTTP requests and 4340 body bytes each, no errors on the healthy server. The harness aborts on mismatches. Byte totals exclude headers and URLs. The data below is separate from the fault-injection runs. Medians in milliseconds.

| Series | Delay | Serial | Parallel | Fast parallel | V2 | V3 |
|---|---:|---:|---:|---:|---:|---:|
| A | 0 | 500.3 | 501.0 | 188.2 | 503.2 | 437.4 |
| A | 100 | 1056.9 | 840.4 | 594.6 | 696.0 | 689.0 |
| A | 300 | 2361.2 | 1757.3 | 1416.1 | 1353.2 | 1358.3 |
| B | 0 | 472.3 | 395.6 | 181.2 | 380.2 | 389.9 |
| B | 100 | 1116.5 | 862.8 | 599.3 | 663.5 | 690.3 |
| B | 300 | 2275.5 | 1643.5 | 1402.9 | 1331.5 | 1320.3 |

V3 lost to fast parallel in all 24 paired trials at 0 and 100 ms. At 300 ms V3 had a modest median benefit in both series. No broad speed advantage over V2 was established. The reason to use V3 is the recovery behavior and lower command count. Some earlier test results in this repository describe the historical branches, not these measurements.

## Individual block times (ms)

|Series|Delay|Block|Serial|Parallel|Fast parallel|V2|V3|
|---|---:|---:|---:|---:|---:|---:|---:|
|A|0|1|471.877|477.351|180.803|578.417|398.408|
|A|0|2|616.707|515.501|181.231|450.402|513.468|
|A|0|3|542.078|529.649|206.058|554.054|538.768|
|A|0|4|490.16|506.458|247.903|623.778|476.434|
|A|0|5|510.478|495.58|177.743|452.347|390.358|
|A|0|6|429.014|461.499|195.143|414.443|344.669|
|A|100|1|1071.34|871.603|618.368|698.166|779.616|
|A|100|2|1185.358|889.477|600.627|693.866|649.911|
|A|100|3|1064.703|824.263|610.725|690.075|678.658|
|A|100|4|1007.57|856.608|588.557|718.531|671.633|
|A|100|5|1049.137|783.747|574.291|671.083|708.86|
|A|100|6|1014.769|806.817|573.425|800.417|699.259|
|A|300|1|2264.253|1812.832|1436.401|1414.06|1348.821|
|A|300|2|2445.475|1701.826|1481.84|1295.705|1484.948|
|A|300|3|2395.368|1696.999|1398.594|1284.163|1310.613|
|A|300|4|2362.122|1817.942|1414.819|1344.001|1470.504|
|A|300|5|2326.192|1832.947|1417.48|1362.413|1367.696|
|A|300|6|2360.237|1633.353|1404.508|1412.435|1316.826|
|B|0|1|460.269|418.887|177.564|470.301|450.736|
|B|0|2|471.333|378.977|181.825|341.684|353.401|
|B|0|3|408.405|378.082|197.745|353.584|301.227|
|B|0|4|473.229|368.93|180.563|387.954|388.287|
|B|0|5|510.442|412.269|220.854|372.421|419.485|
|B|0|6|554.895|474.177|145.672|388.675|391.612|
|B|100|1|981.131|759.682|572.814|653.717|638.17|
|B|100|2|1159.97|986.248|603.559|639.45|701.361|
|B|100|3|1259.275|901.157|684.518|902.988|827.371|
|B|100|4|1212.606|883.988|617.244|783.071|713.207|
|B|100|5|1072.97|841.694|594.99|662.16|679.314|
|B|100|6|991.72|802.632|592.681|664.871|627.911|
|B|300|1|2436.564|1782.843|1422.491|1307.122|1247.986|
|B|300|2|2294.965|1692.378|1415.273|1389.233|1346.257|
|B|300|3|2269.806|1616.058|1380.687|1279.935|1321.539|
|B|300|4|2239.304|1618.378|1400.972|1250.24|1319.031|
|B|300|5|2281.278|1660.469|1404.872|1385.617|1250.478|
|B|300|6|2238.018|1626.569|1388.264|1355.85|1345.597|
