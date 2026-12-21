"""Escape stray '<' characters in HTML text as '<'.

WHY
---
Physics prose and, above all, LaTeX formulas are full of '<':  v_2 < v_3,
f_s < mu_s n, 0 < e < 1.  In HTML text content a '<' that is followed by a
letter starts a TAG, not a comparison:

    $v_2<v_3<v_1$      -> the browser reads <v_3<v_1$</td> as one unknown
                           start tag and swallows the rest of the line,
                           including the closing '$' of the formula.

A '<' followed by a space, a digit or punctuation is ordinary text, so
"$v_2 < v_3 < v_1$" happens to be safe while "$v_2<v_3<v_1$" is not.  That
inconsistency is invisible in the source and silently breaks the rendering.

WHAT THIS TOOL DOES
-------------------
It walks each HTML file the way an HTML tokenizer does, skipping
<script>/<style> blocks and comments, stepping over real tags, and reports
every '<' that starts an unknown tag.  Those are escaped to '<', which the
browser decodes back to '<' in the text node - so KaTeX still sees the
comparison operator and renders it correctly.

Run with:
    .venv/bin/python -I project/tools/fix_lt_entities.py           # report only
    .venv/bin/python -I project/tools/fix_lt_entities.py --apply

Exit code 0 when nothing needs fixing, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
REPORT = ROOT / "project" / "docs" / "lt-entity-fix-report.json"

# Every element name the HTML5 parser knows.  A '<' followed by one of these
# is a real tag; anything else is text that must be escaped.
KNOWN_TAGS = set("""
a abbr address area article aside audio b base bdi bdo blockquote body br
button canvas caption cite code col colgroup data datalist dd del details
dfn dialog div dl dt em embed fieldset figcaption figure footer form h1 h2 h3
h4 h5 h6 head header hgroup hr html i iframe img input ins kbd label legend
li link main map mark menu meta meter nav noscript object ol optgroup option
output p param picture pre progress q rp rt ruby s samp script search section
select slot small source span strong style sub summary sup table tbody td
template textarea tfoot th thead time title tr track u ul var video wbr
svg desc clippath lineargradient radialgradient mask pattern image tspan
path circle rect line polygon polyline text g defs symbol use marker ellipse
stop
""".split())

NAME_RE = re.compile(r"</?([A-Za-z][A-Za-z0-9]*)")
# Built from pieces so that the entity can never be decoded away by a tool or
# a transport that re-interprets "<" before the file is written.
LT_ENTITY = "&" + "lt;"
SKIP_RE = re.compile(r"<(script|style)\b[^>]*>.*?</\1\s*>", re.S | re.I)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)


def skip_regions(raw: str) -> list[tuple[int, int]]:
    regions = [(m.start(), m.end()) for m in SKIP_RE.finditer(raw)]
    regions += [(m.start(), m.end()) for m in COMMENT_RE.finditer(raw)]
    return regions


def find_stray_lt(raw: str) -> list[int]:
    """Offsets of every '<' that a browser would parse as an unknown tag."""
    skip = skip_regions(raw)

    def in_skip(i: int) -> bool:
        return any(a <= i < b for a, b in skip)

    out: list[int] = []
    i = 0
    n = len(raw)
    while i < n:
        j = raw.find("<", i)
        if j < 0:
            break
        if in_skip(j):
            i = j + 1
            continue
        if raw.startswith("<!", j):
            k = raw.find(">", j)
            i = (k + 1) if k >= 0 else n
            continue
        m = NAME_RE.match(raw, j)
        if m and m.group(1).lower() in KNOWN_TAGS:
            k = raw.find(">", m.end())
            i = (k + 1) if k >= 0 else n
            continue
        out.append(j)
        i = j + 1
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="rewrite the files")
    ap.add_argument("--exclude", action="append", default=[],
                    help="substring of a path to skip; repeatable.  Use it for "
                         "pages another agent is still editing, so this tool "
                         "cannot race with that agent's own Edit calls.")
    args = ap.parse_args()

    files = sorted(WEB.rglob("*.html"))
    if args.exclude:
        files = [p for p in files
                 if not any(x in p.as_posix() for x in args.exclude)]
    changed = 0
    total = 0
    details = []
    for path in files:
        raw = path.read_text(encoding="utf-8", errors="replace")
        hits = find_stray_lt(raw)
        if not hits:
            continue
        total += len(hits)
        rel = path.relative_to(ROOT)
        samples = []
        for off in hits[:5]:
            samples.append(raw[max(0, off - 45):off + 45].replace("\n", " "))
        details.append({"file": str(rel), "count": len(hits), "samples": samples})
        if args.apply:
            pieces = []
            prev = 0
            for off in hits:
                pieces.append(raw[prev:off])
                pieces.append(LT_ENTITY)
                prev = off + 1
            pieces.append(raw[prev:])
            path.write_text("".join(pieces), encoding="utf-8")
            changed += 1
        print(f"  {'fixed' if args.apply else 'NEEDS':<6s} {rel}: {len(hits)} stray '<'")
        for s in samples:
            print(f"         {s!r}")

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({
        "filesScanned": len(files),
        "filesChanged": changed,
        "occurrences": total,
        "details": details,
    }, indent=2), encoding="utf-8")

    print(f"\n{total} stray '<' in {changed} file(s)"
          f"{' rewritten' if args.apply else ' need rewriting'}")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 1 if total and not args.apply else 0


if __name__ == "__main__":
    sys.exit(main())
