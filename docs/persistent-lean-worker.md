# Advisory Lean edit worker

From a trusted prepared Lake project use `timeout 600 python3 /path/to/tools/lean_worker.py PROJECT SCRATCH.lean`. Supply full revisions as one JSON string per line to stdin. One Lean LSP session serves successive edits. The worker does not write revisions to disk. Null diagnostics mean no matching version was observed. Never count them as a pass. Reopen after dependency changes. Use only trusted scratch code, since Lean can run code. Keep the final independent oma check, sandbox and all delivery checks.

Protocol reference: Lean.Data.Lsp.Ipc.collectDiagnostics and Lean.Data.Lsp.Extra.WaitForDiagnosticsParams. Versioned notifications are accumulated until textDocument/waitForDiagnostics completes.

Run `timeout 30 python3 tests/bench_lean_worker.py` from the repository. Local fake LSP passed 5, 10 and 25 edits with one process each. Each response injected a stale version, a replacement and an incremental update. Only two current messages survived per edit.

To benchmark real Lean run `timeout 1800 python3 tests/bench_lean_worker.py /absolute/prepared/lake/root` with Mathlib prebuilt. The harness compares repeated lake env lean --json with the persistent path for alternating valid and invalid edits. Check error presence, include startup and repeat with cold and warm caches. The fresh path runs first, so filesystem warming can favor the server. No local Lean, Lake or Mathlib was available in this environment. No claim of compiler compatibility, speedup, resource savings or verification equivalence. Requests rely on an external timeout.
