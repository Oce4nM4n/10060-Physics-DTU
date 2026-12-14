#!/usr/bin/env python3
"""Check that every exercise of a topic actually appears on that topic's page.

WHY
---
project/tools/check_exercise_index.py compares the CENTRAL index page
(project/web/exercises/index.html) with project/docs/exercise-data.json.  That
leaves one hole: the twenty-one topic pages carry their own exercise tables,
and nothing checked them.  A topic page could drop an exercise - the brief's
rare, difficult ones are exactly the ones that get dropped - and the whole
pipeline would still report green.

The topic pages deliberately do NOT use one table shape: the mechanics pages
use a seven-column table (id | problem | concept | equations | method | answer
| source), the energy page uses a four-column table (id | what it tests |
level | official answer), and the electrostatics and collision pages use lists
with a ``<span class="ex-id">``.  They also reword the prose, because the
original documents must not be reproduced.  So the strings cannot be compared
verbatim - but the IDS can.

The check is therefore:
  * every exercise id of the topic in exercise-data.json must appear in the
    topic page's exercise section, as a whole token.  A missing id is a
    FAILURE: an exercise from the brief is missing from the page.
  * every exercise id that the page shows in an id position (the first cell of
    a table row, or an ``ex-id`` span) must be one of the topic's exercises.
    An unknown id is reported as a WARNING, because a page may legitimately
    show a sub-item id that the brief does not list.

ID FORMS THE PAGES LEGITIMATELY USE
-----------------------------------
The ids above are not always written one per exercise.  Three forms occur,
and all three are recognised here so that they are reported as INFO instead
of as a defect:

  1. a SUB-ITEM marker: ``CH6-P7(a)`` is the exercise CH6-P7, part (a).
  2. a GROUPED id: ``E20 & E21``, ``L7-NUM-1 / L7-NUM-2`` list two
     exercises, and ``K3-P01a-d`` is the a-to-d range of K3-P01.
  3. a CROSS-LISTED id: an exam question filed under another topic may be
     shown here as context.  ``EX-2024-Q1`` belongs to ``uncertainties`` and
     is shown on the kinematics-1d page because it is solved there with the
     vertical-throw calculator.  That is a deliberate cross-reference, not a
     stray id, so it is reported as INFO.

An id that matches none of these is still a WARNING, and an exercise of the
brief that appears nowhere on the page is still a FAILURE - including when it
is hidden inside a grouped id, because a grouped id does not give the reader
the per-exercise answer.

Run with:
    .venv/bin/python -I project/tools/check_topic_exercises.py
    .venv/bin/python -I project/tools/check_topic_exercises.py --json

Exit code 0 when no exercise is missing, 1 otherwise.  The report is written to
project/docs/topic-exercise-report.json.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOPICS_DIR = ROOT / "project" / "web" / "topics"
DATA = ROOT / "project" / "docs" / "exercise-data.json"
REPORT = ROOT / "project" / "docs" / "topic-exercise-report.json"

SCRIPT_STYLE = re.compile(r"<(script|style)\b[^>]*>.*?</\1\s*>", re.S | re.I)
TAG = re.compile(r"<[^>]+>")
EX_ID_SPAN = re.compile(r"<span[^>]*class=[\"'][^\"']*\bex-id\b[^\"']*[\"'][^>]*>"
                        r"(.*?)</span\s*>", re.S | re.I)
ROW_FIRST_CELL = re.compile(r"<tr[^>]*>\s*<td[^>]*>(.*?)</td\s*>", re.S | re.I)

# A grouped id separates several ids with &, a comma, a slash or a dash.
GROUP_SPLIT = re.compile(r"\s*(?:&|,|/)\s*|\s*[–—]\s*")
# A trailing sub-item marker, e.g. "CH6-P7(a)".
SUB_ITEM = re.compile(r"\s*\(([a-z]|[a-z]\s*[-,]\s*[a-z])\)\s*$", re.I)
# The trailing index of an id: "EX-2019-Q1" -> ("EX-2019-Q", 1, "").
ID_INDEX = re.compile(r"^(.*?)(\d+)([A-Za-z]*)$")


def section_html(page: str, section_id: str) -> str:
    """Return the inner HTML of <section id="section_id">, nested sections included."""
    start = page.find(f'<section id="{section_id}"')
    if start < 0:
        return ""
    depth = 0
    pos = start
    tag_re = re.compile(r"<(/?)section\b[^>]*>", re.I)
    while True:
        m = tag_re.search(page, pos)
        if not m:
            return page[start:]
        depth += -1 if m.group(1) else 1
        pos = m.end()
        if depth == 0:
            return page[start:pos]


def visible_text(markup: str) -> str:
    """The text a reader sees: no script, no style, no tags, entities decoded."""
    markup = SCRIPT_STYLE.sub(" ", markup)
    text = TAG.sub(" ", markup)
    return html.unescape(text)


def norm_id(text: str) -> str:
    """Normalise an exercise id for comparison: case folded, no separators."""
    return re.sub(r"[^a-z0-9]+", "", (text or "").lower())


def id_present(identifier: str, text: str) -> bool:
    """True when the id appears in the text as a whole token.

    "W1-1" must not be found inside "W1-10", and "CH5-P1" must not be found
    inside "CH5-P10", so the surrounding characters are restricted.
    """
    pattern = re.compile(
        r"(?<![A-Za-z0-9_-])" + re.escape(identifier) + r"(?![A-Za-z0-9_-])",
        re.I)
    return bool(pattern.search(text))


def _index_of(identifier: str) -> tuple[str, str, str] | None:
    """Split an id into (prefix, number, letter-suffix)."""
    m = ID_INDEX.match(identifier.strip())
    if not m:
        return None
    return m.group(1), m.group(2), m.group(3)


def expand_id(displayed: str) -> list[str]:
    """The exercise ids a displayed id can stand for.

    "CH6-P7(a)"           -> ["CH6-P7"]
    "E20 & E21"           -> ["E20", "E21"]
    "L7-NUM-1 / L7-NUM-2" -> ["L7-NUM-1", "L7-NUM-2"]
    "K3-P01a-d"           -> ["K3-P01a", "K3-P01b", "K3-P01c", "K3-P01d"]
    "EX-2019-Q1/3/4"      -> ["EX-2019-Q1", "EX-2019-Q3", "EX-2019-Q4"]
    """
    text = displayed.strip()
    if not text:
        return []
    # 1. a sub-item marker: "CH6-P7(a)" is the exercise CH6-P7.
    base = SUB_ITEM.sub("", text).strip()
    if base and base != text:
        text = base

    parts = [p.strip() for p in GROUP_SPLIT.split(text) if p.strip()]
    if not parts:
        return [text]

    anchor = parts[0]
    out: list[str] = [anchor]
    anchor_index = _index_of(anchor)
    for part in parts[1:]:
        part_index = _index_of(part)
        # A part with its own number is a complete id in its own right.
        if part_index and not (len(part_index[1]) == len(part) and not part_index[0]):
            out.append(part)
            continue
        # A shorthand part ("3", "d") is resolved against the anchor.
        if anchor_index is None:
            out.append(part)
            continue
        prefix, number, suffix = anchor_index
        if part.isdigit():
            out.append(f"{prefix}{part}{suffix}")
        elif len(part) == 1 and part.isalpha() and suffix:
            # A letter range: K3-P01a-d covers a, b, c and d.
            first, last = ord(suffix.lower()), ord(part.lower())
            if first <= last:
                for code in range(first, last + 1):
                    out.append(f"{prefix}{number}{chr(code)}")
            else:
                out.append(f"{prefix}{number}{part}")
        else:
            out.append(part)
    # Keep the order, drop duplicates.
    seen: set[str] = set()
    result = []
    for item in out:
        key = norm_id(item)
        if key and key not in seen:
            seen.add(key)
            result.append(item)
    return result


def page_ids(markup: str) -> list[str]:
    """The ids the page shows in an id position, in order of appearance."""
    found: list[str] = []
    for m in EX_ID_SPAN.finditer(markup):
        found.append(re.sub(r"<[^>]+>", "", m.group(1)).strip())
    for m in ROW_FIRST_CELL.finditer(markup):
        cell = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        # A table cell that holds a whole sentence is not an id.
        if cell and len(cell) <= 24 and not cell.endswith((".", "?", "!")):
            found.append(cell)
    out = []
    for value in found:
        norm = norm_id(value)
        if norm and norm not in {norm_id(x) for x in out}:
            out.append(value)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if not DATA.exists():
        print(f"missing data: {DATA}", file=sys.stderr)
        return 1
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    records = payload.get("exercises") or []

    by_topic: dict[str, list[dict]] = {}
    global_known: dict[str, set[str]] = {}
    for r in records:
        by_topic.setdefault(r.get("topic", ""), []).append(r)
        global_known.setdefault(norm_id(r["id"]), set()).add(r.get("topic", ""))

    problems: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []
    per_topic: dict[str, dict] = {}

    for slug in sorted(by_topic):
        page_path = TOPICS_DIR / slug / "index.html"
        if not page_path.exists():
            problems.append(f"{slug}: page {page_path.relative_to(ROOT)} is missing")
            continue
        page = page_path.read_text(encoding="utf-8", errors="replace")
        markup = section_html(page, "exercises")
        if not markup:
            problems.append(f"{slug}: no <section id=\"exercises\"> on the page")
            continue
        text = visible_text(markup)

        wanted = [r["id"] for r in by_topic[slug]]
        own = {norm_id(i): i for i in wanted}
        # A brief may itself group several ids ("EX-2512-Q16/17/18"); the
        # grouped form and the individual ids are the same exercise set.
        own_keys = set(own)
        for i in wanted:
            for c in expand_id(i):
                own_keys.add(norm_id(c))

        # What the page shows, and which exercise ids each display stands for.
        displayed = page_ids(markup)
        expansions: dict[str, list[str]] = {}
        covered: set[str] = set()
        unknown: list[str] = []
        for shown in displayed:
            candidates = expand_id(shown)
            expansions[shown] = candidates
            if norm_id(shown) in own_keys or any(norm_id(c) in own_keys for c in candidates):
                if norm_id(shown) in own:
                    covered.add(norm_id(shown))
                if len(candidates) > 1 or candidates[0] != shown:
                    notes.append(f"{slug}: the page shows {shown!r}, which stands for "
                                 + ", ".join(repr(c) for c in candidates))
            elif any(norm_id(c) in global_known for c in candidates):
                other = sorted({t for c in candidates
                                for t in global_known.get(norm_id(c), set())
                                if t != slug})
                notes.append(f"{slug}: the page shows {shown!r}, which is cross-listed "
                             f"from {'/'.join(other)}")
            else:
                unknown.append(shown)

        # A brief id is satisfied by a literal token on the page.  A grouped
        # display does NOT count: "EX-2019-Q1/3/4" on the page does not give
        # the reader the answer to EX-2019-Q3, which is what the brief asks
        # for, so the page must show that id in its own right.
        missing = [i for i in wanted
                   if not id_present(i, text) and norm_id(i) not in covered]

        for i in missing:
            problems.append(f"{slug}: exercise {i!r} from the brief is not on the page")
        for i in unknown:
            warnings.append(f"{slug}: the page shows the id {i!r}, which is not in the brief")

        per_topic[slug] = {
            "expected": len(wanted),
            "missing": missing,
            "unknownOnPage": unknown,
            "crossListed": [s for s in displayed
                            if s in unknown or any(norm_id(c) in global_known
                                                   and norm_id(c) not in own
                                                   for c in expansions[s])],
        }

    report = {
        "topics": len(per_topic),
        "exercises": len(records),
        "missingTotal": sum(len(v["missing"]) for v in per_topic.values()),
        "unknownTotal": sum(len(v["unknownOnPage"]) for v in per_topic.values()),
        "perTopic": per_topic,
        "problems": problems,
        "warnings": warnings,
        "notes": notes,
        "ok": not problems,
    }
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")

    if args.json:
        print(json.dumps(report, indent=1, ensure_ascii=False))
    else:
        for p in problems:
            print("MISSING  " + p)
        for w in warnings:
            print("UNKNOWN  " + w)
        for n in notes:
            print("NOTE     " + n)
        print(f"\n{len(per_topic)} topic page(s), {len(records)} exercise(s), "
              f"{report['missingTotal']} missing, {report['unknownTotal']} unknown id(s) on a page")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
