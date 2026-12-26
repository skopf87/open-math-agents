# Compact Wiki request experiment

The request uses compact UTF-8 JSON. An encoding error falls back to upstream escaped JSON for lone surrogates. The fallback endpoint receives the same body as the initial request. All 406 paired checks preserved decoded requests and byte-identical stdout. One mocked call per run.

| Encoding | Total body bytes |
|---|---:|
| Escaped, default separators | 46498 |
| Escaped, compact | 45280 |
| UTF-8, default separators | 40960 |
| UTF-8, compact | 39742 |

The combined change saved 16.64 bytes per request (14.53%). Median encoding time increased from 1.92 to 3.19 µs. No agent token savings. Leave experimental. Raw byte consumers and non-UTF-8 intermediaries could be affected. Production server acceptance remains untested. Headers and transport overhead are excluded.

## Reproduction

Run in a full checkout of this branch with Python 3.12.16. The download steps only read public source and assets. Inspect downloaded code before execution. The benchmark itself is offline.

```bash
set -eu
tmp=$(mktemp -d)
git show 050d4cc40dd69b748ac87dd79357b1cd3cd579ba:tools/wiki_goal.py > "$tmp/base.py"
for topic in Finset List Option Set; do
  curl -fsSL "https://raw.githubusercontent.com/leanprover-community/mathlib4/8c9d7de22f7653b6ab8274b95194b1455e78b241/Mathlib/Data/$topic/Basic.lean" -o "$tmp/$topic.lean"
done
python3 -I tests/test_wiki_goal.py
python3 -I tests/bench_wiki_json.py "$tmp/base.py" "$tmp" request
```

Each scenario uses 406 single-line declaration fragments from Mathlib as goal text with a constant problem ID. A rolling window supplies adjacent signatures as mock hits, up to three per group. These are overlapping synthetic responses, without proofs or reference lists. They do not measure real hit frequencies or retrieval quality. Empty output repeats the same case. Five additional paired checks cover escapes, controls, Unicode, bidirectional markers and maximum length. The upstream filters remain in effect. Timing isolates JSON serialization and UTF-8 encoding over ten alternating batches of three passes. Microsecond differences vary with machine load. No live lookup, task reservation, model run or end-to-end speed measurement.
