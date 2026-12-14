"""Give every exercise entry an anchor id so in-page links resolve.

WHY
---
A topic page lists the course exercises for its topic.  Each entry carries its
exercise number in a marker:

    <span class="ex-id">ch9-p3</span>

and other parts of the same page (the "worked item" list, the cross-references
in the prose, the worked-example boxes) link to that exercise:

    <a href="#ch9-p3">ch9-p3</a>

The marker span carries no ``id``, so those links are dangling: the browser
scrolls nowhere and the link checker reports them as errors.  The fix is to
make the marker the anchor target:

    <span class="ex-id" id="ch9-p3">ch9-p3</span>

The id is only added when the page does not already contain that id, so the
tool can never create a duplicate-id page.

Run with:
    .venv/bin/python -I project/tools/fix_exercise_anchors.py            # report only
    .venv/bin/python -I project/tools/fix_exercise_anchors.py --apply
    .venv/bin/python -I project/tools/fix_exercise_anchors.py --apply --exclude topics/forces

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
REPORT = ROOT / "project" / "docs" / "exercise-anchor-fix-report.json"

EX_SPAN_RE = re.compile(r'<span class="ex-id"(?P<attrs>[^>]*)>(?P<id>[^<]+)</span>')
ID_ATTR_RE = re.compile(r'\bid\s*=')


def fix(raw: str) -> tuple[str, int]:
    """Add id="..." to every ex-id span that does not have one yet."""
    existing = set(re.findall(r'id="([^"]+)"', raw))
    added = 0

    def repl(m: re.Match) -> str:
        nonlocal added
        ex_id = m.group("id").strip()
        attrs = m.group("attrs")
        if not ex_id or ID_ATTR_RE.search(attrs) or ex_id in existing:
            return m.group(0)
        existing.add(ex_id)
        added += 1
        return f'<span class="ex-id"{attrs} id="{ex_id}">{ex_id}</span>'

    return EX_SPAN_RE.sub(repl, raw), added


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="rewrite the pages")
    ap.add_argument("--exclude", action="append", default=[],
                    help="substring of a path to skip; repeatable")
    args = ap.parse_args()

    files = sorted((WEB / "topics").glob("*/index.html"))
    if args.exclude:
        files = [p for p in files if not any(x in p.as_posix() for x in args.exclude)]

    total = 0
    changed = 0
    details = []
    for path in files:
        raw = path.read_text(encoding="utf-8")
        new, added = fix(raw)
        if not added:
            continue
        total += added
        rel = path.relative_to(ROOT)
        details.append({"file": str(rel), "idsAdded": added})
        if args.apply:
            path.write_text(new, encoding="utf-8")
            changed += 1
        print(f"  {'fixed' if args.apply else 'NEEDS':<6s} {rel}: "
              f"{added} exercise anchor id(s)")

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({
        "filesScanned": len(files),
        "filesChanged": changed,
        "idsAdded": total,
        "details": details,
    }, indent=2), encoding="utf-8")

    print(f"\n{total} exercise anchor id(s) in {changed} page(s)"
          f"{' added' if args.apply else ' need adding'}")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 1 if total and not args.apply else 0


if __name__ == "__main__":
    sys.exit(main())
