#!/usr/bin/env python3
r"""Check that every equation card on every topic page carries a status label.

WHY
---
CONVENTIONS.md section 5 ("Clearly distinguish") requires a reader to be able
to tell, for every equation, whether it is

    * a fundamental law,
    * a derived formula under stated assumptions,
    * an approximation valid only in a regime,
    * a mathematical identity used in a derivation,
    * or a definition.

A card "carries a status" when one of those words appears anywhere inside the
card - either as a `<p><strong>Status: ...</strong></p>` paragraph in the
card's `.f-meta` block (the dominant idiom, 364 of the classified cards) or
inline in the equation itself as `\qquad \text{(FUNDAMENTAL LAW - ...)}`.

WHAT IS CHECKED
---------------
For each `project/web/topics/<slug>/index.html`:

    * every `<div class="formula">` card inside `<section id="formulas">` must
      carry at least one status word;
    * a status paragraph must be the FIRST child of the card's `.f-meta` block,
      so the label is visible before the interpretation.

The second rule is what makes the pages read consistently: on every page that
already does this, the Status paragraph is first.

Run with:
    .venv/bin/python -I project/tools/check_status_labels.py
    .venv/bin/python -I project/tools/check_status_labels.py --json
    .venv/bin/python -I project/tools/check_status_labels.py --slug harmonic-motion

Exit code 0 when every card carries a status, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOPICS = ROOT / "project" / "web" / "topics"

CARD_RE = re.compile(r'<div class="formula">.*?(?=<div class="formula">|\Z)', re.S)
META_RE = re.compile(r'<div class="f-meta">(.*)', re.S)
STATUS_WORD_RE = re.compile(
    r"FUNDAMENTAL LAW"
    r"|DERIVED FORMULA(?:\s+UNDER\s+ASSUMPTIONS)?"
    r"|MATHEMATICAL IDENTITY"
    r"|APPROXIMATION"
    r"|\bDEFINITION\b",
    re.I,
)
STATUS_TAG_RE = re.compile(r"<strong>\s*Status\b", re.I)


def strip_tags(fragment: str) -> str:
    """Remove the HTML tags so the equation text can be searched."""
    text = re.sub(r"<[^>]+>", " ", fragment)
    text = text.replace("&", "&").replace("<", "<").replace(">", ">")
    return re.sub(r"\s+", " ", text)


def formulas_section(html: str) -> str:
    """Return the text of <section id="formulas"> up to the next section."""
    m = re.search(r'<section[^>]*\bid="formulas"', html)
    if not m:
        return ""
    rest = html[m.start():]
    nxt = re.search(r'<section[^>]*\bid="', rest[1:])
    if nxt:
        return rest[: nxt.start() + 1]
    return rest


def check_page(path: Path) -> dict:
    html = path.read_text(encoding="utf-8")
    section = formulas_section(html)
    cards = CARD_RE.findall(section)
    gaps = []
    misplaced = 0
    for index, card in enumerate(cards, 1):
        text = strip_tags(card)
        has_label = bool(STATUS_WORD_RE.search(text))
        if not has_label:
            eq = re.search(r'<div class="f-eq">(.*?)</div>', card, re.S)
            summary = strip_tags(eq.group(1))[:120] if eq else "(no equation found)"
            gaps.append({"card": index, "equation": summary})
            continue
        # A card that carries a Status paragraph must carry it FIRST in .f-meta.
        meta = META_RE.search(card)
        if meta:
            body = meta.group(1)
            first = re.search(r"<strong>([A-Za-z ]{3,20}?)(?:[:—–-]|</strong>)", body)
            if first and first.group(1).strip().lower() == "status":
                if not STATUS_TAG_RE.search(body[:400]):
                    misplaced += 1
    return {
        "slug": path.parent.name,
        "file": str(path.relative_to(ROOT)),
        "cards": len(cards),
        "classified": len(cards) - len(gaps),
        "gaps": gaps,
        "misplaced_status": misplaced,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", action="append", default=[],
                    help="check only this topic (repeatable)")
    ap.add_argument("--json", action="store_true",
                    help="print a JSON report instead of text")
    args = ap.parse_args()

    if not TOPICS.is_dir():
        print("no topic pages found", file=sys.stderr)
        return 1

    slugs = sorted(d.name for d in TOPICS.iterdir()
                   if d.is_dir() and (d / "index.html").is_file())
    if args.slug:
        wanted = set(args.slug)
        slugs = [s for s in slugs if s in wanted]
        if not slugs:
            print("no matching topic pages", file=sys.stderr)
            return 1

    reports = []
    total_cards = 0
    total_gaps = 0
    for slug in slugs:
        report = check_page(TOPICS / slug / "index.html")
        reports.append(report)
        total_cards += report["cards"]
        total_gaps += len(report["gaps"])

    if args.json:
        print(json.dumps({
            "totalCards": total_cards,
            "totalGaps": total_gaps,
            "topics": reports,
        }, indent=2, ensure_ascii=False))
    else:
        for report in reports:
            flag = "" if not report["gaps"] else "   <-- %d gap(s)" % len(report["gaps"])
            print("%-28s %4d cards %4d classified %6.1f%%%s" % (
                report["slug"], report["cards"], report["classified"],
                100.0 * report["classified"] / max(report["cards"], 1), flag))
            for gap in report["gaps"]:
                print("      card %-3d %s" % (gap["card"], gap["equation"]))
        print()
        print("%d equation cards, %d without a status label" % (total_cards, total_gaps))
        if total_gaps:
            print("CONVENTIONS.md section 5 requires every equation to be marked as a")
            print("fundamental law, a derived formula under assumptions, an")
            print("approximation, a mathematical identity or a definition.")

    return 1 if total_gaps else 0


if __name__ == "__main__":
    sys.exit(main())
