#!/usr/bin/env python3
"""Repair the maths defects found in the topic briefs.

WHAT WAS WRONG
--------------
``project/tools/check_math_render.py`` renders every maths span on the site
with the vendored KaTeX.  Extending it to the topic briefs
(``project/docs/topics/*.md``) found five defects that the built pages had
already been repaired for, but the briefs had not:

  1. ``collisions.md``   - a ``\\text{...}`` closed too early, so the rest of
     the annotation was parsed as maths and the block failed.
  2. ``rotation.md``     - the same defect in the precession formula.
  3. ``heat-pumps.md``   - a ``\\boxed{...}`` was never closed.
  4. ``work-and-energy.md`` - ``\\to`` inside ``\\text{...}``; KaTeX runs the
     contents of ``\\text`` in TEXT mode, where ``\\to`` does not exist.
  5. ``uncertainties.md`` - a stray ``$`` where the closing ``\\)`` was meant:
     ``\\(a$`` instead of ``\\(a\\)``.  That left the inline maths open and
     swallowed the whole next display equation.

The fifth one is the dangerous kind: a single mistyped delimiter made the
following equation unreadable, which is exactly what the KaTeX gate exists
to catch.

Run with:

    .venv/bin/python -I project/tools/fix_brief_maths.py [--check]

``--check`` only reports what would change and writes nothing.  Every
replacement is guarded: the script aborts if the expected text is not found
exactly once, so it can never half-repair a file.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOPICS = ROOT / "project" / "docs" / "topics"

# (file, unique marker on the line, old fragment, new fragment)
#
# The marker identifies the LINE and must stay valid after the repair, so
# that the script can be run twice: the second run finds the new fragment
# already in place and reports the line as already repaired.
FIXES = [
    ("collisions.md",
     "used to contrast",
     r" \Delta\vec p \text{ with } \Delta K\text{)}}$$",
     r" \Delta\vec p \text{ with } \Delta K\text{)}$$"),
    ("rotation.md",
     "steady slow precession",
     r" \tau \perp L]}$$",
     r" \tau \perp L\text{]}$$"),
    ("heat-pumps.md",
     r"\boxed{\eta = \frac{1}{(1-f)\,\text{SCOP}}",
     r"\boxed{\eta = \frac{1}{(1-f)\,\text{SCOP}}$$",
     r"\boxed{\eta = \frac{1}{(1-f)\,\text{SCOP}}}$$"),
    ("work-and-energy.md",
     r"1\to2",
     r"\text{fric,1\to2}",
     r"\text{fric,}\,1\to2"),
    ("uncertainties.md",
     "with respect to the candidate value",
     r"\(a$:",
     r"\(a\):"),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="report what would change and write nothing")
    args = ap.parse_args()

    total = 0
    for name, marker, old, new in FIXES:
        path = TOPICS / name
        raw = path.read_text(encoding="utf-8")
        lines = raw.splitlines(keepends=True)

        hits = [i for i, line in enumerate(lines) if marker in line]
        if len(hits) != 1:
            print("ABORT: %s: the marker %r matches %d line(s), expected 1"
                  % (name, marker, len(hits)), file=sys.stderr)
            return 1
        i = hits[0]
        if new in lines[i]:
            # already repaired by an earlier run: the script is idempotent
            print("%-24s line %d  already repaired" % (name, i + 1))
            continue
        if old not in lines[i]:
            print("ABORT: %s line %d: %r not found" % (name, i + 1, old),
                  file=sys.stderr)
            return 1

        lines[i] = lines[i].replace(old, new, 1)
        total += 1
        print("%-24s line %d  repaired" % (name, i + 1))
        if not args.check:
            fixed = "".join(lines)
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(fixed, encoding="utf-8")
            os.replace(tmp, path)

    print("\n%d defect(s) %s"
          % (total, "would be repaired" if args.check else "repaired"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
