"""Repair the relative depth of shared-asset and homepage references in HTML pages.

WHY THIS EXISTS
---------------
Shared assets live at ``project/web/assets/...`` and the homepage at
``project/web/index.html``.  A page's reference must climb exactly as many
levels as the page sits below ``project/web/``:

  * ``project/web/index.html`` (depth 0)          ->  ``assets/...``, ``index.html``
  * ``project/web/cheatsheets/x.html`` (depth 1)  ->  ``../assets/...``, ``../index.html``
  * ``project/web/topics/<slug>/index.html`` (depth 2) -> ``../../assets/...``, ``../../index.html``

Wrong-depth references point at directories that do not exist, so the page
renders with no stylesheet, no KaTeX and no physics.js.  The first topic
template used ``../assets/`` at depth 2; the cheatsheet / quick-recap / glossary
pages used bare ``assets/`` at depth 1.  This tool computes the required depth
for every page under the web root and rewrites any ``href``/``src`` whose
leading ``../`` count does not match.

It deliberately leaves alone:

  * ``../<other-slug>/index.html``  - sibling links (the path does not start
                                       with ``assets/`` or ``index.html``)
  * ``../../notebooks/...``         - notebook links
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

def _fix_refs(text: str, depth: int) -> tuple[str, int]:
    """Rewrite href/src assets/ and index.html refs to the right depth."""
    prefix = "../" * depth
    n = 0

    def repl(m: re.Match) -> str:
        nonlocal n
        quote, value = m.group("q"), m.group("value")
        target = re.match(r"((?:\.\./)*)(assets/|index\.html(?:$|[#?]))", value)
        if not target:
            return m.group(0)
        fixed = prefix + target.group(2) + value[target.end():]
        if fixed != value:
            n += 1
        return f"{m.group('attr')}={quote}{fixed}{quote}"

    out = re.sub(
        r'(?P<attr>href|src)\s*=\s*(?P<q>["\'])(?P<value>[^"\']*)(?P=q)',
        repl, text)
    return out, n


def fix_text(text: str, depth: int = 2) -> tuple[str, int]:
    """Apply the depth rule for a page ``depth`` levels below the web root."""
    return _fix_refs(text, depth)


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
    for p in sorted(web.rglob("*.html")):
        try:
            rel_p = p.relative_to(web)
        except ValueError:            # pragma: no cover
            continue
        depth = len(rel_p.parts) - 1
        raw = p.read_text(encoding="utf-8", errors="replace")
        new, k = fix_text(raw, depth)
        rel = p.relative_to(ROOT) if p.is_relative_to(ROOT) else p
        if k:
            total += k
            rows.append({"file": str(rel), "replacements": k})
            print(f"{'fixed' if args.apply else 'NEEDS FIX':<9s} {k:>3d}  {rel}")
            if args.apply:
                p.write_text(new, encoding="utf-8")

    # Any leftover wrong form anywhere under the web root is a hard failure.
    leftovers = []
    for p in sorted(web.rglob("*.html")):
        try:
            rel_p = p.relative_to(web)
        except ValueError:            # pragma: no cover
            continue
        depth = len(rel_p.parts) - 1
        txt = p.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(
                r'(?:href|src)\s*=\s*(["\'])([^"\']+)\1', txt):
            value = m.group(2)
            if value.startswith(("http://", "https://", "mailto:", "data:", "javascript:", "//")):
                continue
            target = re.match(r"((?:\.\./)*)(assets/|index\.html(?:$|[#?]))", value)
            if not target:
                continue
            ups = target.group(1).count("../")
            if ups != depth:
                leftovers.append(
                    f"{p.relative_to(ROOT)}: {value} "
                    f"(this page is {depth} level(s) below the web root)")

    out = Path(args.report) if args.report else ROOT / "project" / "docs" / "asset-path-fix-report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({
        "web_root": str(web.relative_to(ROOT)) if web.is_relative_to(ROOT) else str(web),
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
