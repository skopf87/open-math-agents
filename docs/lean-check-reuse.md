# Single-pass submission of a reviewed proof

Upstream submit already checks the proof. A persisted verdict would introduce invalidation risks. This experiment provides an explicit path for agents already authorized to submit a specific reviewed Git blob. It makes no unguarded submission faster than submit alone.

Live use has delivery side effects. Run `tools/oma.sh check-and-submit ID REVIEWED_BLOB` only with prior authorization for that exact proof. Use the Git blob ID from review (git hash-object -- proofs/ID.lean). Git clean filters apply. Require a stable checkout with no concurrent edits. The alias refuses mismatches and non-proof paths, then follows standard submit including full fresh checking, change detection, upstream checks and batch behavior. Keep the original protocol if separate review after check is required. No lease, verifier or approval is cached.

Run `bash tests/test_oma.sh` in the repository. Added loopback tests observed 2 stub checks for check followed by submit, 1 for the guarded path, 0 for a pre-check edit. Rejected proof retained the lease. No real Lean compilation or submission. Results describe checker counts only. Sandbox-specific tests require bubblewrap.
