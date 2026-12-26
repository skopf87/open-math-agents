"""Summarize an existing verdict. No access to files named by compiler output."""
import argparse
import json
import re
import sys

HEADER = re.compile(r"^(.+?):(\d+):(\d+): (error|warning|information): (.*)$")


def summarize(verdict):
    groups = {}
    other = []
    prefix = []
    current = None
    for line in verdict.get("log", "").splitlines():
        match = HEADER.fullmatch(line)
        if match:
            name, row, col, severity, msg = match.groups()
            current = (name, int(row), int(col), severity, [msg])
            other.append(current)
        elif current is not None:
            current[-1].append(line)
        else:
            prefix.append(line)
    for name, row, col, severity, lines in other:
        key = (name, row, col, severity, "\n".join(lines))
        groups[key] = groups.get(key, 0) + 1
    items = [dict(file=f, line=r, column=c, severity=s, message=m, count=n)
             for (f, r, c, s, m), n in groups.items()]
    items.sort(key=lambda d: d["severity"] != "error")
    return dict(verdict=verdict.get("verdict"), reason=verdict.get("reason"),
                scope="retained log only", parsed=len(other), unique=len(items),
                diagnostics=items, fallback=verdict.get("log", "") if not items else ("\n".join(prefix) or None))


def compact_log(raw):
    # Only collapse adjacent identical diagnostics, preserving order and prefix.
    blocks = []
    for line in raw.splitlines(keepends=True):
        if HEADER.fullmatch(line) or not blocks:
            blocks.append([line])
        else:
            blocks[-1].append(line)
    from itertools import groupby
    chunks = []
    for block, group in groupby(blocks):
        copies = sum(1 for _ in group)
        chunks.append("".join(block))
        if copies > 1:
            chunks.append("[repeated %d times in total]\n" % copies)
    compact = "".join(chunks)
    return compact if len(compact.encode()) < len(raw.encode()) else raw


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    flags = parser.add_mutually_exclusive_group()
    for flag in ("raw", "compact", "json"):
        flags.add_argument("--" + flag, action="store_true")
    args = parser.parse_args()
    with open(".oma/verdict.json", encoding="utf-8") as f:
        verdict = json.load(f)
    raw = verdict.get("log", "")
    if args.raw or args.compact:
        sys.stdout.write(raw if args.raw else compact_log(raw))
    else:
        print(json.dumps(summarize(verdict), ensure_ascii=False))
