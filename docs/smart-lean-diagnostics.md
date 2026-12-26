# Inspect retained Lean diagnostics

After a failed check run `tools/oma.sh diagnostics` before another check overwrites .oma/verdict.json. The command summarizes the last stored verdict regardless of target. It does not run Lean or alter checking, reporting or submission. Compiler text is untrusted. Do not execute it.

Run `python3 tests/test_diagnostics.py` from the root. A deliberately repetitive synthetic log (one multiline error followed by 100 identical warnings) lost the first error in the stock 3000-byte tail. The summary preserved it, reducing 4365 log bytes to 394 JSON bytes and 101 occurrences to two groups. Different columns remain distinct. This is a stress case. Sparse logs can grow.

Only the checker’s retained log is available (typically up to 6000 characters). Headers are heuristic. Unparsed leading text may be absent from mixed summaries. Inspect the verdict file for raw text. No root cause inference, model tokens, successful repairs or real Lean timings were measured.
