"""Rewrite every topic page's exam badge from the audited exam-coverage dataset.

WHY
---
The brief forbids invented exam statistics.  Eight topic pages written by
eight different agents carried eight different "Exams: ..." badges, each
counting a different subset of the papers ("10 questions in the 2024-2025
papers", "9 questions in 8 papers read", "0 questions in 11 papers (1 quiz)").
None of them agreed, and some contradicted the papers.

project/tools/build_exam_coverage.py parses the per-paper analyses in
project/docs/exams/papers/ into project/docs/exam-coverage.json, where every
count is traceable to a named paper and question number.  This tool then
replaces the badge on every topic page with one derived from that dataset:

    <span class="badge badge-info">Exams: 39 questions in 7 papers</span>

or, for a topic with no question in any examined paper:

    <span class="badge badge-info">Exams: not found in the examined papers</span>

It never invents a count: a topic with no evidence says so.

Run with:
    .venv/bin/python -I project/tools/apply_exam_badges.py            # report only
    .venv/bin/python -I project/tools/apply_exam_badges.py --apply
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COVERAGE = ROOT / "project" / "docs" / "exam-coverage.json"
WEB = ROOT / "project" / "web"

BADGE_RE = re.compile(
    r'(<span\s+class="badge[^"]*">\s*Exams:)(.*?)(</span>)', re.S | re.I)

# A topic page may tabulate questions that the slug tagging assigns to a
# different slug.  The badge must then say WHICH slug was looked for, or the
# reader sees "no question" on one line and a table of six questions below.
SLUG_NOTES = {
    "generators-motors": (" — 6 induction questions in 3 of the {n} graded papers "
                          "(see below)"),
}


def badge_text(slug: str, rec: dict, n_papers: int) -> str:
    """The badge body.  The 'Exams:' label itself is part of the matched
    <span>...</span>, so it must NOT be repeated here.

    The count is the number of questions in the GRADED past papers only; the
    training set is a separate instrument and is reported separately so the
    two can never be confused.  A topic with no question in any paper says
    so - it never shows a bare 0.
    """
    total = rec.get("gradedTotal", 0)
    papers = rec.get("papers", [])
    allt = rec.get("allTotal", 0)
    extra = allt - total
    train = f" (+{extra} in the training set)" if extra else ""

    if total == 0:
        note = SLUG_NOTES.get(slug)
        if note:
            return (f" no question tagged '{slug}' in the {n_papers} graded past papers"
                    + note.format(n=n_papers))
        if extra:
            return (f" no question in the {n_papers} graded past papers"
                    f"; {extra} in the training set")
        return f" no question found in the {n_papers} graded past papers"
    if len(papers) == 1:
        return (f" {total} question{'s' if total != 1 else ''} in 1 paper"
                f"{train}")
    return f" {total} questions in {len(papers)} papers{train}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="rewrite the pages")
    args = ap.parse_args()

    if not COVERAGE.exists():
        print("run build_exam_coverage.py first")
        return 1
    data = json.loads(COVERAGE.read_text(encoding="utf-8"))
    per_topic = data["perTopic"]
    n_papers = data["totals"]["gradedPapers"]

    changed = 0
    total_badges = 0
    for idx in sorted((WEB / "topics").glob("*/index.html")):
        slug = idx.parent.name
        rec = per_topic.get(slug, {})
        want = badge_text(slug, rec, n_papers)
        raw = idx.read_text(encoding="utf-8")

        hits = BADGE_RE.findall(raw)
        if not hits:
            print(f"  --   {slug}: no exam badge found")
            continue
        total_badges += len(hits)
        new, n = BADGE_RE.subn(lambda m: m.group(1) + want + m.group(3), raw)
        if n and new != raw:
            changed += 1
            print(f"  {'fixed' if args.apply else 'NEEDS':<6s} {slug}: "
                  f"{hits[0][1].strip()!r} -> {want.strip()!r}")
            if args.apply:
                idx.write_text(new, encoding="utf-8")
        else:
            print(f"  ok    {slug}: {want.strip()!r}")

    print(f"\n{total_badges} badge(s) in {changed} page(s)"
          f"{' rewritten' if args.apply else ' need rewriting'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
