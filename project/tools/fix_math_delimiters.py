#!/usr/bin/env python3
"""Repair inline-math delimiters that the page builder will not recognise.

THE RULE
--------
The hard-questions page is rendered by ``build_hard_questions.py``, which
scans a field for inline maths the way Markdown and KaTeX do: a span opens
with ``$`` followed immediately by a non-space character and closes with a
``$`` that is *also* immediately preceded by a non-space character.  A span
written as ``$x = 1.5\\,\\mathrm{V} $`` therefore does not close: the space
before the final ``$`` makes the delimiter invalid, the builder treats the
text as prose, and the student sees the raw LaTeX source instead of a
formula.

WHAT IT DOES
------------
For every string field of every question, the script walks the ``$``
delimiters in order.  When a candidate span is invalid only because of
whitespace immediately before its closing ``$`` (or immediately after its
opening ``$``), that whitespace is moved out of the span:

    ``$x = 1.5 $``   ->   ``$x = 1.5$ ``
    ``$ x = 1.5$``   ->   ``$x = 1.5$ ``

Nothing else is touched: the maths itself, the prose, the numbers and the
JSON structure are left exactly as they were.  A span that is broken in any
other way (an odd number of ``$``, a newline inside the span) is reported
and NOT changed, because that is a question for the author, not for this
tool.

Run with:

    .venv/bin/python -I project/tools/fix_math_delimiters.py [--check]

``--check`` only reports what would change and writes nothing.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HQ = ROOT / "project" / "docs" / "hard-questions"

TEXT_FIELDS = ("title", "problem", "solution", "answer", "commonTrap", "examLink")


def repair(text: str) -> tuple[str, int, list[str]]:
    """Return (fixed text, number of spans repaired, list of unrepairable notes)."""
    out: list[str] = []
    notes: list[str] = []
    i = 0
    n = len(text)
    repaired = 0
    while i < n:
        ch = text[i]
        if ch != "$":
            out.append(ch)
            i += 1
            continue
        # A "$$" block is left alone: the builder handles it separately.
        if text.startswith("$$", i):
            j = text.find("$$", i + 2)
            if j > 0:
                out.append(text[i:j + 2])
                i = j + 2
                continue
            notes.append("a '$$' block is never closed")
            out.append(text[i:])
            break
        j = text.find("$", i + 1)
        if j < 0:
            notes.append("a '$' is never closed")
            out.append(text[i:])
            break
        span = text[i:j]
        if "\n" in span:
            notes.append("a '$' pair spans a line break")
            out.append(text[i:j + 1])
            i = j + 1
            continue
        opens_ok = j > i + 1 and not text[i + 1].isspace()
        closes_ok = not text[j - 1].isspace()
        if opens_ok and closes_ok:
            out.append(text[i:j + 1])
            i = j + 1
            continue
        # Only whitespace next to the delimiters is wrong.
        core = span[1:]
        lead = len(core) - len(core.lstrip())
        trail = len(core.rstrip())
        core = core[lead:trail]
        if not core:
            notes.append("an empty '$..$' span")
            out.append(text[i:j + 1])
            i = j + 1
            continue
        before = text[:i]  # not used, kept for clarity
        del before
        # Rebuild the span without the offending whitespace.
        fixed = "$" + core + "$"
        # Whitespace that was dropped goes back into the surrounding text.
        prefix = text[i + 1:i + 1 + lead]
        suffix = text[i + 1 + lead + len(core):j]
        out.append(prefix + fixed + suffix)
        repaired += 1
        i = j + 1
    return "".join(out), repaired, notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="report what would change and write nothing")
    args = ap.parse_args()

    files = sorted(HQ.glob("*.json"))
    if not files:
        print("no question files in %s" % HQ, file=sys.stderr)
        return 1

    total = 0
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        changed = 0
        notes: list[str] = []
        for q in data.get("questions", []):
            for field in TEXT_FIELDS:
                value = q.get(field)
                if not isinstance(value, str):
                    continue
                fixed, n, why = repair(value)
                if why:
                    notes.append("%s/%s: %s" % (q.get("id"), field, "; ".join(why)))
                if n:
                    q[field] = fixed
                    changed += n
        if changed:
            total += changed
            print("%-34s %d delimiter(s) repaired" % (path.name, changed))
        for note in notes:
            print("  NOTE %s: %s" % (path.name, note))
        if changed and not args.check:
            text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(text, encoding="utf-8")
            os.replace(tmp, path)

    print("\n%d delimiter(s) %s" % (total, "would be repaired" if args.check else "repaired"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
