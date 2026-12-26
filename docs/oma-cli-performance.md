# Reduce next startup overhead

Run `python3 tests/bench_next.py` from the root with upstream 273afe9236b16ca08a64a53e5ffcf12327224fd2 available or pass its tools/oma.sh as the first argument. Also run `bash tests/test_oma.sh`.

On Linux, 12 alternating fresh-checkout pairs with mocked curl/gh and Python start counting took 433.29 ms median upstream vs 182.36 ms here (57.9% lower). Python starts fell from 14 to 5. One extra pair exercises escaping. The harness compares normalized output, arguments, lease, seen cursor, brief and skeleton. Shared machine with other tests running, no HTTP or model latency included.

The fast path handles unreserved ASCII plus slash exactly like urllib.quote. Other input falls back. Parse routing fields once. Reject malformed multiline routing fields. Lease locking, board formatting, delivery and note logic are unchanged. Recheck non-math workflows before adoption. The Wiki branch touches the same dispatch area and will need manual integration.
