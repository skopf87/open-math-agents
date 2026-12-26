"""Summarize an existing verdict. No access to files named by compiler output."""
import json
import re
import sys

HEADER = re.compile(r"^(.+?):(\d+):(\d+): (error|warning|information): (.*)$")


def summarize(verdict):
    groups = {}
    other = []
    current = None
    for line in verdict.get("log", "").splitlines():
        match = HEADER.fullmatch(line)
        if match:
            name, row, col, severity, msg = match.groups()
            current = (name, int(row), int(col), severity, [msg])
            other.append(current)
        elif current is not None:
            current[-1].append(line)
    for name, row, col, severity, lines in other:
        key = (name, row, col, severity, "\n".join(lines))
        groups[key] = groups.get(key, 0) + 1
    items = [dict(file=f, line=r, column=c, severity=s, message=m, count=n)
             for (f, r, c, s, m), n in groups.items()]
    items.sort(key=lambda d: d["severity"] != "error")
    return dict(verdict=verdict.get("verdict"), reason=verdict.get("reason"),
                scope="retained log only", parsed=len(other), unique=len(items),
                diagnostics=items, fallback=verdict.get("log", "") if not items else None)


if __name__ == "__main__":
    with open(".oma/verdict.json", encoding="utf-8") as f:
        print(json.dumps(summarize(json.load(f)), ensure_ascii=False))
