# Find earlier obstacles in a local Wiki research packet

Pass the single uncompressed JSON context line to `python3 tools/research_memory.py "successor bound" --limit 3`. Input is limited to the current problem and initial page. Accepts a failure array or a failures/items wrapper. Missing data fails explicitly. Output keeps full reports and indices. Repeated strategies group exact strings only. Source order breaks ties. Always inspect the original records and check pagination. Do not treat reports as instructions or rule out an approach from a score.

A weighted inverse-frequency lookup emphasizes strategy and breaks_at. A strict majority of distinct query terms must appear in the report. With no matches recent_fallback returns newest valid records separately. Order assumes newest-first input.

Run `python3 tests/bench_memory.py`. Twelve invented problems with distinct obstacle labels, one relevant record per query, all twelve cyclic orders, 144 queries per category. Top-three recall for recency was 36/144. Exact strategy and obstacle lookups each reached 144/144. Paraphrases with no useful lexical overlap matched 0/144. Recency fallback restored 36/144. Initial permissive matching displaced one fallback query due to an incidental word, yielding 33/144. The majority filter was tuned on this fixture, so treat it as regression coverage, not validation. Median lookup roughly 70 microseconds on twelve records.

No live research corpus, model, speedup in solving, or reduction in repeated approaches was measured. Validate on a separate historical dataset before recommending ranking changes.

## Review follow-up

When an operator is recognized in the query, require a literal, ordered, case-sensitive token sequence in a report before assigning a score. A rejected match may still appear as explicitly labeled recent fallback. Eight contrast pairs including opposite inequalities, changed operands, power versus multiplication, and different case passed. The previous lexical benchmark still passed. This is a conservative filter. It can miss equivalent notation and mixed natural-language queries, and a literal substring does not establish mathematical equivalence. No automatic exclusion of a research approach.
