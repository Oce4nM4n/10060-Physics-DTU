#!/usr/bin/env python3
"""Give every topic page a link to that topic's hard questions.

WHY
---
The hard-question set is the hardest thing on the site, and it is the thing
a student is most likely to want when they have finished a topic page.  It
was reachable from the homepage and from the exercise index, but from **no
topic page at all** - so a student working through "Forces" had no pointer
to the five hardest questions on that topic.

This script inserts one callout at the top of the exercises section of every
topic page, linking to the topic's own anchor on the hard-question page
(``#topic-<slug>``).  The anchor exists because ``build_hard_questions.py``
writes one section per topic with exactly that id, so the link lands on the
topic's own questions rather than at the top of the page.

The number of questions and the topic title are read from the hard-question
JSON, so the sentence cannot drift away from the set it describes.

WHAT IT DOES NOT TOUCH
----------------------
Only the topic pages are written.  The hard-question page, the topic
briefs, the notebooks and the shared assets are read-only here.

The script is idempotent: a page that already carries the marker is left
alone, so running it twice changes nothing.

Run with:
    .venv/bin/python -I project/tools/add_hard_question_links.py          # report
    .venv/bin/python -I project/tools/add_hard_question_links.py --apply  # write

Exit code 0 when every page ends up carrying the link, 1 otherwise.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
HQ = ROOT / "project" / "docs" / "hard-questions"

MARKER = "data-hq-link"

# The exercises section, then the first heading inside it.  The heading text
# differs from page to page ("Exercises", "Exercises and exam links",
# "Exercise index", "Course exercises"), so the heading is matched by
# position rather than by its words.
SECTION_RE = re.compile(
    r'(<section id="exercises">\s*(?:<!--.*?-->\s*)*<h2>.*?</h2>)',
    re.S)

TEMPLATE = """
        <div class="callout note" {marker}="{slug}">
          <div class="co-title">Want the hardest version of this topic?</div>
          <p>The <a href="../../hard-questions/index.html#topic-{slug}">hard-question set</a>
             holds the {n} hardest questions for <em>{title}</em>. They are written for this
             course: multi-part problems with a real trap, a full worked solution, and a
             pointer to the exam item each one is closest to. They are not in the chapter
             problem sets above.</p>
        </div>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true",
                    help="write the pages (without it the script only reports)")
    args = ap.parse_args()

    problems: list[str] = []
    changed = 0

    for page in sorted((WEB / "topics").glob("*/index.html")):
        slug = page.parent.name
        data_path = HQ / f"{slug}.json"
        if not data_path.exists():
            problems.append(f"{slug}: no hard-question file at {data_path}")
            continue
        data = json.loads(data_path.read_text(encoding="utf-8"))
        n = len(data.get("questions") or [])
        title = html.escape(str(data.get("title") or slug), quote=False)

        raw = page.read_text(encoding="utf-8")
        if MARKER in raw:
            print(f"  ok      {slug:<30} (already linked)")
            continue

        block = TEMPLATE.format(marker=MARKER, slug=slug, n=n, title=title)
        new, count = SECTION_RE.subn(lambda m: m.group(1) + block, raw, count=1)
        if count != 1:
            problems.append(f"{slug}: could not find the exercises section")
            continue

        if args.apply:
            page.write_text(new, encoding="utf-8")
        changed += 1
        print(f"  {'linked' if args.apply else 'would link'} {slug:<30} "
              f"-> #{slug} ({n} questions)")

    print(f"\n{changed} page(s) {'updated' if args.apply else 'would change'}")
    for p in problems:
        print(f"  PROBLEM: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
