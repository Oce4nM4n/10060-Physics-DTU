#!/usr/bin/env python3
"""Repair superscripts that KaTeX cannot attach to a spacing command.

THE DEFECT
----------
A superscript needs a base.  When the base is a spacing command the LaTeX
compiler copes, but KaTeX does not:

    ``84\\,^\\circ\\mathrm{C}``      -> KaTeX parse error
    ``84\\,{}^\\circ\\mathrm{C}``     -> renders

The empty group in front of the ``^`` gives the superscript a base of zero
width, so the degree sign is drawn exactly where it was before, with the
thin space still in front of it.  The rendered result is identical to
``84^{\\circ}\\mathrm{C}`` plus the thin space.

WHAT IT TOUCHES
---------------
  * ``project/docs/hard-questions/*.json`` — the question set.
  * ``project/docs/topics/*.md`` — the topic briefs, which are the source the
    exercise index is built from, so a defect here reaches
    ``project/docs/exercise-data.json``.
  * the hand-built pages under ``project/web``.

The generated pages (``project/web/hard-questions/index.html`` and
``project/web/notebooks/``) are rebuilt from their sources by
``build_hard_questions.py`` and ``build_notebook_html.py``; this tool never
edits them, because an edit there would be lost on the next build.

Run with:

    .venv/bin/python -I project/tools/fix_katex_superscript.py [--check]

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
HQ = ROOT / "project" / "docs" / "hard-questions"
BRIEFS = ROOT / "project" / "docs" / "topics"
WEB = ROOT / "project" / "web"

# A spacing command (thin space, negative thin space, thick space, medium
# space, or an escaped space) immediately followed by a superscript.
PATTERN = re.compile(r"(\\[,;:! ])(\^)")

# The generated pages are rebuilt from their sources, so they are not edited.
SKIP_DIRS = ("hard-questions", "notebooks")


def fix_text(text: str) -> tuple[str, int]:
    return PATTERN.subn(r"\1{}\2", text)


def html_targets() -> list[Path]:
    out = []
    for page in sorted(WEB.rglob("*.html")):
        rel = page.relative_to(WEB)
        if rel.parts and rel.parts[0] in SKIP_DIRS:
            continue
        out.append(page)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="report what would change and write nothing")
    args = ap.parse_args()

    total = 0

    for path in sorted(HQ.glob("*.json")):
        raw = path.read_text(encoding="utf-8")
        fixed, n = fix_text(raw)
        if n:
            total += n
            print("%-34s %d superscript(s) repaired" % (path.name, n))
            if not args.check:
                data = json.loads(fixed)
                text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
                tmp = path.with_suffix(path.suffix + ".tmp")
                tmp.write_text(text, encoding="utf-8")
                os.replace(tmp, path)

    for path in sorted(BRIEFS.glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        fixed, n = fix_text(raw)
        if not n:
            continue
        total += n
        print("%-34s %d superscript(s) repaired"
              % (path.relative_to(ROOT), n))
        if not args.check:
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(fixed, encoding="utf-8")
            os.replace(tmp, path)

    for path in html_targets():
        raw = path.read_text(encoding="utf-8")
        fixed, n = fix_text(raw)
        if not n:
            continue
        total += n
        print("%-34s %d superscript(s) repaired"
              % (path.relative_to(ROOT), n))
        if not args.check:
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(fixed, encoding="utf-8")
            os.replace(tmp, path)

    print("\n%d superscript(s) %s"
          % (total, "would be repaired" if args.check else "repaired"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
