#!/usr/bin/env python3
"""Write project/docs/chapter-threads.md - the index of every chapter tutor thread.

Reads the driver's ledger (which holds the thread id, title, status and link for
every chapter) plus the live thread list, and writes a markdown index grouped by
book so the student can find and open a chapter's thread.

Usage:  python -I /tmp/gen_thread_index.py
"""
import json
import os
import subprocess
from pathlib import Path

T3 = str(Path.home() / ".t3" / "bin" / "t3")
ROOT = Path(__file__).resolve().parents[2]
PROJECT = os.environ.get("PHYSICS_ROOT", str(ROOT))
STATE = Path(os.environ.get("CHAPTER_TUTOR_STATE", "/tmp"))
LEDGER = STATE / "chapter_tutor_ledger.json"
SPECS = STATE / "thread_specs.json"
OUT = ROOT / "project/docs/chapter-threads.md"

BOOK_TITLES = {
    "university-physics-vol1": "University Physics Volume 1 (OpenStax)",
    "university-physics-vol2": "University Physics Volume 2 (OpenStax)",
    "fundamentals-of-physics": "Fundamentals of Physics (Halliday)",
    "physics-10060-summary": "10060 Physics Summary",
    "formula-booklet-4": "Physics Formula Booklet 4",
    "formula-booklet-5": "Physics Formula Booklet 5",
    "formula-booklet-6": "Physics Formula Booklet 6",
    "course-notes": "10060 Physics Course Notes (noter)",
}
BOOK_ORDER = list(BOOK_TITLES)


def live_threads():
    try:
        out = subprocess.run([T3, "thread", "list", "--project", PROJECT, "--json"],
                             capture_output=True, text=True, timeout=180)
        data = json.loads(out.stdout)
    except Exception:
        return {}
    if isinstance(data, dict):
        data = data.get("threads", [])
    return {t.get("title"): t for t in data if isinstance(t, dict)}


def main():
    ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
    specs = json.loads(SPECS.read_text(encoding="utf-8"))
    live = live_threads()

    by_book = {}
    for s in specs:
        by_book.setdefault(s["book"], []).append(s)

    lines = [
        "# Chapter Tutor Threads",
        "",
        "Every chapter of every book has its own thread. The thread's first turn is a",
        "complete, structured explanation of that chapter; the thread then stays open so",
        "you can ask follow-up questions in it.",
        "",
        "**Ask in the thread, not here.** Each thread has already read its chapter, the",
        "course topic briefs and the official hard-question solutions, and it answers from",
        "that material with the conventions it fixed in its first explanation.",
        "",
    ]

    total = 0
    live_count = 0
    for book in BOOK_ORDER:
        items = by_book.get(book, [])
        if not items:
            continue
        lines.append(f"## {BOOK_TITLES[book]}")
        lines.append("")
        lines.append("| # | Chapter | Thread | Status |")
        lines.append("|---|---|---|---|")
        for s in items:
            title = s["thread_title"]
            rec = ledger["threads"].get(title, {})
            lt = live.get(title, {})
            tid = rec.get("threadId") or lt.get("threadId")
            link = rec.get("link") or lt.get("link")
            status = lt.get("status") or rec.get("status") or "not started"
            total += 1
            if status in ("running", "starting", "queued", "preparing"):
                live_count += 1
            if link:
                cell = f"[open]({link})"
            elif tid:
                cell = f"`{tid}`"
            else:
                cell = "-"
            lines.append(f"| {s['chapter']} | {s['chapter_title']} | {cell} | {status} |")
        lines.append("")

    failed = ledger.get("failed") or []
    lines.append("---")
    lines.append("")
    lines.append(f"**{total} chapter threads** across {len(by_book)} books "
                 f"({live_count} still writing their first explanation).")
    if failed:
        lines.append("")
        lines.append("### Chapters that need a retry")
        lines.append("")
        for f in failed:
            lines.append(f"- **{f['title']}** - {f['error']}")
    lines.append("")
    lines.append("The shared rules every thread follows are in "
                 "[`chapter-tutors.md`](chapter-tutors.md).")
    lines.append("")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {OUT}  ({total} threads, {live_count} in flight, {len(failed)} failed)")


if __name__ == "__main__":
    main()
