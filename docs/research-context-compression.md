# Compact research context

Based on the Wiki experiment. Opt in with OMA_COMPACT=1 on research-next or research-context. The single JSON line may now contain encoding shared-strings-v1. Read data.sources with {"$text": n} referencing data.strings[n]. Leading $ in original object keys is doubled. To recover the normal JSON pipe only that line through `python3 tools/compact_context.py`. No changes to HTTP, caches or registration.

Run `python3 tests/test_compact_context.py` and `python3 tests/test_wiki_workflow.py`. All passed, including a round trip through research-next. Five synthetic packets with 0, 1, 2, 5 and 20 occurrences of a repeated Unicode lemma measured 104→104, 561→561, 1019→665, 2393→770 and 9273→1305 UTF-8 bytes against minified Unicode JSON. The encoder falls back when sharing would not shrink output. No approximation or deletion of references or credit.

This measures exact repetition and excludes legacy ASCII escaping benefits. Cross-paragraph similarities yield no savings. Index lookups may cost agent attention. Synthetic data only. Model token usage and live repetition rates are unknown.
