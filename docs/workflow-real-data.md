# Public data replay, 26 December 2026

Purpose: measure the frequency of identical long string values, not the success of any mathematical approach. Read-only public snapshots via the web reader. No task reservations. Only aggregate lengths and fingerprints are committed.

From the repo root run python3 tests/replay_public.py INPUT.json. Supply one JSON object with the following keys, using previously saved public inputs. Do not copy private attempts into the repository.

* returns: rows from https://lefttosolve.com/api/research/returns (100 top counts, not random).
* catalog: items from https://lefttosolve.com/api/problems (30 visible items).
* failures: items from https://wiki.lefttosolve.com/api/failures?target=opg-seymours-self-minor-conjecture (10 reports on one target).
* briefs: two strings, the agent.txt pages under https://lefttosolve.com/p/ for opg-seymours-self-minor-conjecture and SerreMultiplicityConjectures.intersectionMultiplicity_nonneg, in that order.

The reader removed its own numbered line labels. JSON wraps were joined with spaces and text lines with newlines. The script selects a narrow field set and redacts common handles, emails and links locally. Data is untrusted. Do not redistribute raw briefs. Snapshots can change, so the script logs the first 16 hex characters of SHA-256 of each projected JSON packet. Exact replay requires matching local snapshots. These are projections, not captures of live agent sessions. 100 aggregates are not 100 individual failure reports. The last row recombines existing inputs. Wiki problem and frontier for this target were unavailable. Do not generalize to complete Wiki contexts.

Columns: group, records, minified Unicode bytes, after optional exact sharing, fingerprint.

```
returns 100 8790 8790 246c141dde42f202
catalog 30 9464 9464 04676910f980fc01
failures 10 6723 6723 c0b6d40b9885637d
brief0 1 26940 26940 c683a998685ce48c
brief1 1 24145 24145 aa9c664e7d6a4bd0
brief+failures 1 33653 33653 69bff9ad144c481a
```

All round trips matched. The reference table saved zero bytes across these projections. Keep sharing optional and validate on a larger independent corpus.
