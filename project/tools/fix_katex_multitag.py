#!/usr/bin/env python3
"""Split display blocks that carry more than one ``\\tag`` into one block per tag.

THE DEFECT
----------
KaTeX allows exactly one ``\\tag`` per display equation.  A block such as

    ``$$U_g = mgh \\tag{G1} \\qquad \\Delta U_g = ... \\tag{G2}$$``

is refused with *"Multiple \\tag"*, and because the site renders maths with
``throwOnError: false`` the student is shown the KaTeX error message in
place of the formulas.

THE FIX
-------
Each tagged equation becomes its own display block with its own tag:

    ``$$U_g = mgh \\tag{G1}$$``
    ``$$\\Delta U_g = ... \\tag{G2}$$``

The labels stay exactly where they were — a numbered formula sheet — and
the prose that refers to "G2" still finds it.  A trailing equation without
a tag (the third formula of the L1/L4 block) becomes its own untagged
display block.

Only blocks that really carry more than one tag are touched, and the tool
refuses to touch a ``f-eq`` div whose content is not exactly the maths
block, so nothing else in the page can be damaged.

Run with:

    .venv/bin/python -I project/tools/fix_katex_multitag.py [--check]

``--check`` only reports what would change and writes nothing.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"

SKIP_DIRS = ("hard-questions", "notebooks")

BLOCK = re.compile(r"\$\$(.*?)\$\$", re.S)
TAG = re.compile(r"(\\[tT]ag\{[^}]*\})")
DIV = re.compile(r'(<div class="f-eq"[^>]*>)(.*?)(</div>)', re.S)


def split_body(body: str) -> list[str] | None:
    """Split one maths block into one display block per tagged equation."""
    parts = TAG.split(body)
    if len(parts) < 3:
        return None
    out = []
    for i in range(1, len(parts), 2):
        content = parts[i - 1].strip()
        tag = parts[i]
        # The separator that joined the equations belongs to the line break.
        content = re.sub(r"^\\(qquad|quad)\s*", "", content).strip()
        if not content:
            return None
        out.append("$$%s %s$$" % (content, tag))
    tail = parts[-1].strip()
    if tail:
        tail = re.sub(r"^\\(qquad|quad)\s*", "", tail).strip()
        if tail:
            out.append("$$%s$$" % tail)
    return out or None


def fix_html(raw: str) -> tuple[str, int]:
    count = 0

    def repl(m: re.Match) -> str:
        nonlocal count
        open_tag, inner, close_tag = m.group(1), m.group(2), m.group(3)
        blocks = BLOCK.findall(inner)
        if len(blocks) != 1:
            return m.group(0)
        if len(TAG.findall(blocks[0])) < 2:
            return m.group(0)
        # Only a maths block on its own may be split.
        if BLOCK.sub("", inner).strip():
            return m.group(0)
        parts = split_body(blocks[0])
        if not parts:
            return m.group(0)
        count += 1
        # Keep the indentation of the block that was replaced.
        indent = ""
        line_start = raw.rfind("\n", 0, m.start()) + 1
        head = raw[line_start:m.start()]
        if head.strip() == "":
            indent = head
        return ("\n" + indent).join(
            "%s%s%s" % (open_tag, p, close_tag) for p in parts)

    return DIV.sub(repl, raw), count


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="report what would change and write nothing")
    args = ap.parse_args()

    total = 0
    for page in sorted(WEB.rglob("*.html")):
        rel = page.relative_to(WEB)
        if rel.parts and rel.parts[0] in SKIP_DIRS:
            continue
        raw = page.read_text(encoding="utf-8")
        fixed, n = fix_html(raw)
        if not n:
            continue
        total += n
        print("%-44s %d block(s) split" % (rel, n))
        if not args.check:
            tmp = page.with_suffix(page.suffix + ".tmp")
            tmp.write_text(fixed, encoding="utf-8")
            os.replace(tmp, page)

    print("\n%d block(s) %s"
          % (total, "would be split" if args.check else "split"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
