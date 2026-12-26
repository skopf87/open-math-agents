# Compact Wiki output experiment

The CLI already emits UTF-8. This change only removes JSON separator whitespace on stdout. All 1,624 paired checks preserved decoded JSON and identical request bytes. One mocked call per CLI run. No token increases in the sample.

| Hits | Total stdout bytes before / after | Total estimated tokens before / after | Tokens saved per lookup | Median encoding µs before / after |
|---:|---:|---:|---:|---:|
| 0 | 34916 / 31262 | 10150 / 8120 | 5.0 | 3.94 / 4.25 |
| 1 | 89381 / 83697 | 29974 / 26009 | 9.8 | 5.08 / 4.42 |
| 3 | 199935 / 189379 | 69622 / 60975 | 21.3 | 7.02 / 6.46 |
| 15 | 1049023 / 1001521 | 376934 / 335623 | 101.8 | 24.92 / 23.77 |

Use only if raw stdout reaches the agent. Parsing and re-encoding with a common formatter erased the difference in every pair. Exact snapshots and whitespace-dependent readers may break. Check an actual tool transcript before proposing adoption. No HTTP traffic savings. Token counts use the pinned ordinary-text o200k_base approximation including the final newline. Actual billing and model latency remain unknown.

## Reproduction

Run in a full checkout of this branch with Python 3.12.16 and Node 24.24.0. The download steps only read public source and assets. Inspect downloaded code before execution. The benchmark itself is offline.

```bash
set -eu
tmp=$(mktemp -d)
git show 050d4cc40dd69b748ac87dd79357b1cd3cd579ba:tools/wiki_goal.py > "$tmp/base.py"
for topic in Finset List Option Set; do
  curl -fsSL "https://raw.githubusercontent.com/leanprover-community/mathlib4/8c9d7de22f7653b6ab8274b95194b1455e78b241/Mathlib/Data/$topic/Basic.lean" -o "$tmp/$topic.lean"
done
curl -fsSL https://raw.githubusercontent.com/skopf87/open-math-agents/f59189bb58e0401b06c3aaadd27c7aec8ac7d746/tests/o200k_count.mjs -o "$tmp/count.mjs"
curl -fsSL https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken -o "$tmp/ranks"
python3 -I tests/test_wiki_goal.py
python3 -I tests/bench_wiki_json.py "$tmp/base.py" "$tmp" output "$tmp/count.mjs" "$tmp/ranks"
```

Each scenario uses 406 single-line declaration fragments from Mathlib as goal text with a constant problem ID. A rolling window supplies adjacent signatures as mock hits, up to three per group. These are overlapping synthetic responses, without proofs or reference lists. They do not measure real hit frequencies or retrieval quality. Empty output repeats the same case. Five additional paired checks cover escapes, controls, Unicode, bidirectional markers and maximum length. The upstream filters remain in effect. Timing isolates JSON serialization and UTF-8 encoding over ten alternating batches of three passes. Microsecond differences vary with machine load. No live lookup, task reservation, model run or end-to-end speed measurement.
