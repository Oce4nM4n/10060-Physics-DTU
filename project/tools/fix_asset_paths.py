"""Repair the relative depth of shared-asset and homepage references in topic pages.

WHY THIS EXISTS
---------------
A topic page lives at ``project/web/topics/<slug>/index.html`` - TWO levels below
``project/web/``.  The shared assets live at ``project/web/assets/...`` and the
homepage at ``project/web/index.html``.  The correct references are therefore::

    ../../assets/css/physics.css
    ../../assets/js/physics.js
    ../../assets/vendor/katex/katex.min.css
    ../../index.html

The first draft of the topic template (and of the build prompt) used ``../assets/``
and ``../index.html``, which resolve to ``project/web/topics/assets/...`` and
``project/web/topics/index.html`` - neither of which exists.  Every page built
from that template therefore rendered with no stylesheet, no KaTeX and no
physics.js, so no calculator or simulation worked.

This tool rewrites ONLY the exact wrong forms, in ``href``/``src`` attributes:

    href="../assets/...   ->  href="../../assets/...
    src="../assets/...    ->  src="../../assets/...
    href="../index.html  ->  href="../../index.html
    src="../index.html   ->  src="../../index.html"

It deliberately leaves alone:

  * ``../<other-slug>/index.html``  - sibling topic links (one level up is right)
  * ``../../notebooks/...``          - notebook links (already correct)
  * ``#anchor`` and absolute URLs

Run with:
    .venv/bin/python -I project/tools/fix_asset_paths.py           # report only
    .venv/bin/python -I project/tools/fix_asset_paths.py --apply   # rewrite
    .venv/bin/python -I project/tools/fix_asset_paths.py --apply --web-root project/web

Exit code 0 when nothing is left to fix, 1 when --apply still finds leftovers.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# (wrong, right) pairs - anchored on the attribute name so sibling links such
# as href="../kinematics-1d/index.html" can never match.
RULES = [
    (re.compile(r'(?P<q>["\'])(\.\./)(assets/)'), r'\g<q>../../\g<3>'),
    (re.compile(r'(?P<q>["\'])(\.\./)(index\.html)'), r'\g<q>../../\g<3>'),
]


def fix_text(text: str) -> tuple[str, int]:
    """Apply every rule; return the new text and the number of replacements."""
    n = 0
    for pat, repl in RULES:
        text, k = pat.subn(repl, text)
        n += k
    return text, n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true",
                    help="rewrite the files (default: report only)")
    ap.add_argument("--web-root", default=None,
                    help="the directory that contains topics/ (default: project/web)")
    ap.add_argument("--report", default=None,
                    help="where to write the JSON report")
    args = ap.parse_args()

    web = Path(args.web_root) if args.web_root else ROOT / "project" / "web"
    if not web.is_absolute():
        web = (ROOT / web).resolve()
    topics = web / "topics"
    if not topics.is_dir():
        print(f"no topics directory at {topics}")
        return 1

    rows = []
    total = 0
    for idx in sorted(topics.glob("*/index.html")):
        raw = idx.read_text(encoding="utf-8", errors="replace")
        new, k = fix_text(raw)
        rel = idx.relative_to(ROOT) if idx.is_relative_to(ROOT) else idx
        if k:
            total += k
            rows.append({"file": str(rel), "replacements": k})
            print(f"{'fixed' if args.apply else 'NEEDS FIX':<9s} {k:>3d}  {rel}")
            if args.apply:
                idx.write_text(new, encoding="utf-8")
        else:
            print(f"{'ok':<9s}   0  {rel}")

    # Any leftover wrong form anywhere under the web root is a hard failure.
    #
    # DEPTH MATTERS.  A topic page lives TWO levels below the web root
    # (web/topics/<slug>/index.html) and therefore needs "../../assets/...".
    # The central pages live ONE level below it (web/exams/index.html,
    # web/exercises/index.html, web/notebooks/index.html) and need
    # "../assets/...".  The homepage itself sits AT the root and needs
    # "assets/...".  Flagging a correct one-level reference as a leftover
    # would make this tool report the very pages it must not touch, so the
    # expected depth is computed per file.
    leftovers = []
    for p in sorted(web.rglob("*.html")):
        try:
            rel = p.relative_to(web)
        except ValueError:            # pragma: no cover
            continue
        depth = len(rel.parts) - 1      # directories between the file and web/
        txt = p.read_text(encoding="utf-8", errors="replace")
        # any "../"*k + "assets/" or "../"*k + "index.html" whose k does not
        # equal the file's depth points at the wrong directory
        for m in re.finditer(r'(["\'])((\.\./)+)(assets/|index\.html)', txt):
            ups = len(m.group(2)) // 3
            if ups != depth:
                leftovers.append(
                    f"{p.relative_to(ROOT)}: {m.group(0)} "
                    f"(this page is {depth} level(s) below the web root)")

    out = Path(args.report) if args.report else ROOT / "project" / "docs" / "asset-path-fix-report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({
        "web_root": str(web),
        "applied": bool(args.apply),
        "files_changed": rows,
        "total_replacements": total,
        "leftovers": leftovers,
    }, indent=2), encoding="utf-8")

    print(f"\n{'rewrote' if args.apply else 'would rewrite'} {total} reference(s) "
          f"in {len(rows)} file(s)")
    if leftovers:
        print(f"LEFTOVERS ({len(leftovers)}):")
        for l in leftovers[:40]:
            print("  " + l)
        if len(leftovers) > 40:
            print(f"  ... and {len(leftovers) - 40} more")
    else:
        print("no leftover wrong-depth references")
    print("report -> " + str(out.relative_to(ROOT)))
    return 1 if leftovers else 0


if __name__ == "__main__":
    sys.exit(main())
