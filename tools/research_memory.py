"""Local lexical retrieval from a Wiki context. Reports remain untrusted evidence."""
import argparse
from collections import Counter
import json
import math
import re
import sys


def terms(text):
    return set(re.findall(r"[^\W_]+|[∀∃∈≤≥≠∑∏]", text.casefold()))


def symbols(text):
    # Conservative match for queries containing mathematical operators.
    # Preserve case, operands, order, nesting and operators. No equivalence claims.
    return re.findall(r"[\ẁ-ͯ]+|[^\s]", text)


def rank(packet, query):
    data = packet["data"]
    rows = data.get("failures")
    more = None
    if isinstance(rows, dict):
        more = rows.get("hasMore")
        rows = rows.get("failures", rows.get("items"))
    if not isinstance(rows, list):
        raise ValueError("failure history unavailable or unsupported")
    formula = bool(re.search(r"[<>≤≥≠=+*/^∈∀∃∑∏→↔×÷≡∧∨¬∉⊆∩∪−]|(?<=\w)-(?=\w)|\s-\s", query))
    pattern = symbols(query) if formula else []
    wanted = terms(query)
    if not wanted:
        raise ValueError("supply a strategy or obstacle")
    docs = []
    skipped = []
    freq = Counter()
    groups = {}
    for index, row in enumerate(rows):
        if not isinstance(row, dict) or row.get("target", packet["target"]) != packet["target"]:
            skipped.append(index)
            continue
        strategy = row.get("strategy")
        if not isinstance(strategy, str) or not strategy.strip():
            skipped.append(index)
            continue
        fields = [terms(row[k]) if isinstance(row.get(k), str) else set()
                  for k in ("strategy", "breaks_at", "salvage", "lean_error", "kind")]
        freq.update(set.union(*fields))
        docs.append((index, row, fields))
        groups.setdefault(strategy, []).append(index)

    def score(tokens):
        return sum(1 + math.log((len(docs) + 1) / (freq[t] + 1)) for t in sorted(wanted & tokens))

    hits = []
    for index, row, fields in docs:
        if formula:
            found = False
            for key in ("strategy", "breaks_at", "salvage", "lean_error"):
                if not isinstance(row.get(key), str):
                    continue
                tokens = symbols(row[key])
                if any(tokens[i:i+len(pattern)] == pattern for i in range(len(tokens)-len(pattern)+1)):
                    found = True
                    break
            if not found:
                continue
        weight = sum(w * score(f) for w, f in zip((3, 2, 1, 1, 1), fields))
        if weight and 2 * len(wanted & set.union(*fields)) > len(wanted):
            hits.append(dict(index=index, score=round(weight, 5), report=row))
    hits.sort(key=lambda hit: -hit["score"])
    # No lexical evidence is not evidence that the strategy is new.
    fallback = [] if hits else [dict(index=i, report=row) for i, row, _ in docs]
    return dict(literal_formula=formula, recent_fallback=fallback, target=packet["target"], total=len(rows), skipped=skipped, hasMore=more,
                repeated=[ids for ids in groups.values() if len(ids) > 1], matches=hits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("limit must be positive")
    try:
        result = rank(json.load(sys.stdin), args.query)
        result["matches_total"] = len(result["matches"])
        result["matches"] = result["matches"][:args.limit]
        result["recent_fallback"] = result["recent_fallback"][:args.limit]
        print(json.dumps(result, ensure_ascii=False))
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))
