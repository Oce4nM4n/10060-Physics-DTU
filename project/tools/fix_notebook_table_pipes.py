#!/usr/bin/env python3
"""Repair the markdown tables in the notebooks whose maths contains a pipe.

THE DEFECT
----------
A GitHub-flavoured markdown table is delimited by pipes, so a literal ``|``
inside a table cell splits the cell in two.  A pipe inside a maths span is
no exception: the markdown parser has already decided where the cells are by
the time the maths is rendered.

    | E1 | $\\Delta x = x_2-x_1$, $d = |\\Delta x|$ | any 1-D motion |

has four cells in that row, not three, so the whole table is malformed.
GitHub-flavoured markdown does not repair a malformed table - it falls back
to a paragraph, and the student sees this:

    | # | Equation | Validity condition |
    |---|---|---|
    | E1 | ... | any 1-D motion |

as one long run of pipe characters, with the formulas as raw source.

THE REPAIR
----------
Replace the pipe inside the maths with the LaTeX delimiter commands, which
are the correct idiom anyway and render identically:

    |x|      ->  \\lvert{}x\\rvert{}
    \\|x\\|   ->  \\lVert{}x\\rVert{}
    \\left|x\\right|  ->  \\lvert{}x\\rvert{}

The empty group ``{}`` after the command is not decoration: KaTeX's
tokeniser reads a command name greedily, so ``\\lvert q`` (with a space) and
``\\lvert{}q`` are two different tokens, and ``\\lvertq`` is not a command
at all.  Writing ``\\lvertq`` therefore fails with

    KaTeX parse error: Undefined control sequence: \\lvertq

which is exactly the defect an earlier version of this script introduced.
The empty group makes the spelling safe whether or not the next character
is a letter.

Every bar count in the affected notebooks is even, so every pair is
well-defined.  The script aborts if it meets an odd count rather than
guessing.

WHAT IT TOUCHES
---------------
Only markdown cells of the notebooks this project wrote.  The preserved
``Course Originals/`` notebooks are left exactly as they are: they are the
student's own archive, and none of their tables is malformed in this way
anyway.

Run with:

    .venv/bin/python -I project/tools/fix_notebook_table_pipes.py [--check]

``--check`` only reports what would change and writes nothing.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NBDIR = ROOT / "project" / "notebooks"
ORIGINAL_DIR = NBDIR / "Course Originals"

SPAN = re.compile(r"\$\$?[^$]*\$\$?")
DELIM = re.compile(r"^\s*\|?[\s:-]*\|[\s:|-]*$")

# A delimiter command glued to the next letter becomes part of the command
# name, so the group is compulsory.
GLUED = re.compile(r"\\(lvert|rvert|lVert|rVert)(?=[A-Za-z0-9])")


def table_rows(lines: list[str]) -> set[int]:
    """The indices of the lines that belong to a markdown table.

    A table is a header row followed by a ``|---|---|`` delimiter row.  The
    rows above and below it belong to the table as long as they contain a
    pipe; the block ends at the first line that does not.
    """
    rows: set[int] = set()
    for i in range(len(lines) - 1):
        sep = lines[i + 1].strip()
        if "-" not in sep or "|" not in sep or not DELIM.match(sep):
            continue
        rows.add(i)
        rows.add(i + 1)
        j = i - 1
        while j >= 0 and "|" in lines[j] and lines[j].strip():
            rows.add(j)
            j -= 1
        j = i + 2
        while j < len(lines) and "|" in lines[j] and lines[j].strip():
            rows.add(j)
            j += 1
    return rows


def unglue(tex: str) -> str:
    """Put the compulsory empty group back after a delimiter command.

    ``\\lvertq`` -> ``\\lvert{}q``.  This is a no-op on text that is already
    correct, which is what makes the whole repair idempotent.
    """
    return GLUED.sub(r"\\\1{}", tex)


def fix_span(tex: str) -> str:
    """Turn the pipes inside one maths span into LaTeX delimiter commands."""
    body = tex.strip("$")
    if not (re.search(r"(?<!\\)\|", body) or r"\|" in body):
        return unglue(tex)

    # The explicit sizing commands first.
    body = body.replace(r"\left|", r"\lvert{}").replace(r"\right|", r"\rvert{}")

    # Then whatever is left.  A doubled bar is a norm, a single bar is an
    # absolute value; both come in pairs, and the script has already
    # established that the count is even.
    double = body.count(r"\|")
    single = len(re.findall(r"(?<!\\)\|", body))
    if (double + single) % 2 != 0:
        raise ValueError("odd number of bars in %r" % tex)

    out = []
    d = 0
    s = 0
    i = 0
    while i < len(body):
        if body.startswith(r"\|", i):
            out.append(r"\lVert{}" if d % 2 == 0 else r"\rVert{}")
            d += 1
            i += 2
            continue
        if body[i] == "|":
            out.append(r"\lvert{}" if s % 2 == 0 else r"\rvert{}")
            s += 1
            i += 1
            continue
        out.append(body[i])
        i += 1
    return "$" + "".join(out) + "$"


def fix_source(source: list[str]) -> tuple[list[str], int]:
    """Repair one markdown cell.  Returns the new source and the change count."""
    text = "".join(source)
    lines = text.splitlines(keepends=True)
    rows = table_rows([ln.rstrip("\n") for ln in lines])

    changed = 0
    for idx in sorted(rows):
        line = lines[idx]
        newline = line
        for m in SPAN.finditer(line):
            new = fix_span(m.group(0))
            if new != m.group(0):
                newline = newline.replace(m.group(0), new, 1)
                changed += 1
        lines[idx] = newline

    # The glued-command repair applies to the whole cell, not only to the
    # table rows: it is a LaTeX fault wherever it appears.
    joined = "".join(lines)
    unglued = unglue(joined)
    if unglued != joined:
        changed += len(GLUED.findall(joined))
        lines = unglued.splitlines(keepends=True)

    if not changed:
        return source, 0

    # Put the source back into the list-of-lines shape nbformat uses: every
    # element ends with a newline except the last.
    parts = "".join(lines).splitlines(keepends=True)
    return parts, changed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="report what would change and write nothing")
    args = ap.parse_args()

    total = 0
    files = 0
    for path in sorted(NBDIR.rglob("*.ipynb")):
        if ORIGINAL_DIR in path.parents:
            continue
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
        touched = 0
        for cell in data.get("cells", []):
            if cell.get("cell_type") != "markdown":
                continue
            new_source, n = fix_source(cell.get("source") or [])
            if n:
                cell["source"] = new_source
                touched += n
        if not touched:
            continue
        total += touched
        files += 1
        print("%-58s %d span(s)" % (path.relative_to(ROOT), touched))
        if not args.check:
            text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(text, encoding="utf-8")
            os.replace(tmp, path)

    print("\n%d span(s) in %d file(s) %s"
          % (total, files, "would be repaired" if args.check else "repaired"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
