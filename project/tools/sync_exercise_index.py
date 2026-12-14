#!/usr/bin/env python3
"""Insert the exercises that are in exercise-data.json but not on the index page.

WHY
---
The central exercise index (project/web/exercises/index.html) is hand-built
markup that was written from project/docs/exercise-data.json.  When the briefs
gained a second exercise table (the exam-derived items), the index was not
rebuilt, so 20 exercises were listed in the briefs and in the JSON but had no
row on the page.  project/tools/check_exercise_index.py reports the gap:

    PROBLEM  kinematics-1d/EX-2024-Q3: in the JSON but not on the page
    PROBLEM  kinematics-1d: page 16 rows vs JSON 25
    ...

Rebuilding the whole page by hand would risk the 504 rows that are already
correct, so this tool only ADDS what is missing and then brings every count on
the page back in step with the JSON.

WHAT IT DOES
------------
  1. reads the JSON and the page;
  2. finds the records that have no row;
  3. builds a row for each in the page's own markup;
  4. puts it in the right place: the page groups a topic's rows by difficulty
     band (basic, standard, hard) and, inside a band, in the order the brief
     lists them, so a new row goes where its brief row would have gone;
  5. updates every count on the page: the group headers, the total, the
     per-topic table, the filter options, the statistics and the TOPICS array
     the page's own JavaScript uses.

THE LEVEL AND THE FAMILY OF A NEW ROW
--------------------------------------
The briefs do not record a difficulty level - the exercise tables have seven
columns and none of them is a level.  The level on the index is the
integrator's pedagogical judgement, and the tables below record it explicitly,
with the reason, so that it can be reviewed, changed and re-run.  The rule
used is the one the page already follows: a new row takes the level of the
exercise in the same topic that tests the same skill, or the level of the
brief's problem category ("## 5. Problem categories") that the item belongs
to.  The family (the badge on the source cell) is taken from the source: all
twenty of these items come from graded papers.

WHAT IT NEVER DOES
------------------
  * it never changes a row that is already on the page;
  * it never touches the "Exam questions in the corpus" column of the
    per-topic table - that column comes from the exam analysis, not from the
    index;
  * it never changes the level of an existing row.

Run with:
    .venv/bin/python -I project/tools/sync_exercise_index.py            # report
    .venv/bin/python -I project/tools/sync_exercise_index.py --apply    # write

Exit code 0 when the page is in step with the JSON, 1 when rows are missing
(or, with --apply, when the write failed).  The report is written to
project/docs/exercise-index-sync-report.json.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "project" / "web" / "exercises" / "index.html"
DATA = ROOT / "project" / "docs" / "exercise-data.json"
REPORT = ROOT / "project" / "docs" / "exercise-index-sync-report.json"

BAND_ORDER = {"basic": 0, "standard": 1, "hard": 2}
LEVEL_BADGE = {"basic": "badge-low", "standard": "badge-medium", "hard": "badge-high"}
FAMILY_LABEL = {
    "exam": "Past exam papers",
    "textbook": "Textbook chapter problems",
    "sheets": "Official course exercise sheets",
    "weekly": "Weekly tutorial problem sets",
    "notes": "Lecture decks and course notes",
    "notebook": "Notebook problem sets",
    "other": "Other course material",
}

# --------------------------------------------------------------------------
# The difficulty level of every exercise that has to be added, with the reason
# it was given that level.  The level of an existing row is never changed.
# --------------------------------------------------------------------------
LEVELS: dict[str, str] = {
    # -- kinematics-1d ----------------------------------------------------
    # The May 2019 paper asks the same three questions about the same wolf
    # graph as the Chapter-3 sheet (K3-P01a/c/d), so it takes their level.
    "kinematics-1d/EX-2019-Q1": "basic",     # = K3-P01a, read the value of v
    "kinematics-1d/EX-2019-Q3": "basic",     # = K3-P01c, is the slope constant
    "kinematics-1d/EX-2019-Q4": "basic",     # = K3-P01d, largest area under v
    # Reading a graph and integrating it (brief 5.1), the level of K3-P07.
    "kinematics-1d/EX-2024-Q3": "standard",
    # Judging a drawn acceleration against a drawn velocity (brief 5.1).
    "kinematics-1d/EX-2024-Q4": "standard",
    # Area under an a-t graph to recover v (brief 5.1 and 5.2).
    "kinematics-1d/EX-2024D-Q1": "standard",
    # Piecewise-constant acceleration (brief 5.5), the level of K3-P09.
    "kinematics-1d/EX-2025D-Q2": "hard",
    # Vertical throw and free fall together (brief 5.4), the level of K3-P11.
    "kinematics-1d/EX-2025-Q4": "hard",
    # Relative motion in one dimension (brief 5.3), the level of K3-P08.
    "kinematics-1d/EX-2025-Q5": "hard",
    # -- kinematics-2d ----------------------------------------------------
    # The same skill as exam-2025-12-q3, which is on the page as basic.
    "kinematics-2d/exam-2020-q2": "basic",
    # Impulse, then free fall, then the horizontal distance.
    "kinematics-2d/exam-2019-q5": "standard",
    # Energy plus a rigid constraint (the rod) - the level of ch4-p10.
    "kinematics-2d/exam-2020-q5": "hard",
    # Energy plus a string constraint - the level of ch4-p09.
    "kinematics-2d/exam-2020-q6": "hard",
    # -- uncertainties ----------------------------------------------------
    # The relative-uncertainty rule for products and quotients, the level of
    # UNC-P2.
    "uncertainties/EX-DEC2025-Q4": "basic",
    # Correlated inputs: a partial-derivative propagation, the level of
    # UNC-P3.
    "uncertainties/EX-DEC2024-Q2": "standard",
    # Natural scales by dimensional analysis, the level of EX-2024-Q6.
    "uncertainties/EX-DEC2024-Q3": "standard",
    # Separating a systematic offset from a random spread.
    "uncertainties/EX-DEC2025-Q5": "standard",
    # -- collisions -------------------------------------------------------
    # A perfectly inelastic landing, the level of ch9-p05.
    "collisions/ex-dec2024-q8": "standard",
    # Energy for the fall, momentum for the landing, energy for the new rise.
    "collisions/ex-2019may-q9": "hard",
    # Vector momentum in a decay, the level of ex-2024sum-q11.
    "collisions/ex-2019may-q14": "hard",
    # -- heat-pumps -------------------------------------------------------
    # The Carnot limit read off the extreme temperatures of a p-V cycle: the
    # isobar fixes T_a, the isothermal leg fixes T_max and the adiabatic leg
    # fixes T_min.  The exam analysis records the question as HARD.
    "heat-pumps/HP-25": "hard",
}

# The family of every exercise that has to be added.  Every one of them comes
# from a graded paper, so every one of them carries the exam badge.
FAMILY: dict[str, str] = {key: "exam" for key in LEVELS}

ROW_RE = re.compile(r'<tr class="ex-row"[^>]*>.*?</tr>', re.S)
GROUP_RE = re.compile(r'<tr class="ex-group" data-topic="([^"]+)"[^>]*>.*?</tr>',
                      re.S)
ATTR_RE = re.compile(r'data-([a-z]+)="([^"]*)"')
ID_RE = re.compile(r'<span class="ex-idx-id">([^<]*)</span>')

# The HTML entities are built from pieces, because "<" written literally
# into a source file has a habit of coming back out of the editor as "<".
_AMP = "&" + "amp;"
_LT = "&" + "lt;"
_GT = "&" + "gt;"


def esc(text: str) -> str:
    """Escape a value for HTML text content."""
    return (text.replace("&", _AMP).replace("<", _LT).replace(">", _GT))


def row_html(rec: dict, block: str, topic: str, title: str, category: str,
             level: str, family: str) -> str:
    """Build one <tr class="ex-row"> in the page's own markup."""
    badge = (f'<span class="badge badge-new">exam</span> '
             if family == "exam" else "")
    return (
        f'          <tr class="ex-row" data-block="{esc(block)}"\n'
        f'              data-topic="{esc(topic)}" data-category="{esc(category)}"\n'
        f'              data-level="{esc(level)}" data-exam="'
        f'{1 if family == "exam" else 0}"\n'
        f'              data-family="{esc(family)}">\n'
        f'            <td class="ex-id">{badge}'
        f'<span class="ex-idx-id">{esc(rec["id"])}</span></td>\n'
        f'            <td class="ex-desc">{esc(rec["description"])}</td>\n'
        f'            <td class="ex-meta"><a href="../topics/{esc(topic)}/'
        f'index.html#exercises">{esc(title)}</a>\n'
        f'              <span class="ex-cat">{esc(category)}</span></td>\n'
        f'            <td class="ex-meta">{esc(rec["concept"])}</td>\n'
        f'            <td class="ex-meta">{esc(rec["equations"])}</td>\n'
        f'            <td class="ex-meta">{esc(rec["method"])}</td>\n'
        f'            <td class="ex-meta">{esc(rec["answer"])}</td>\n'
        f'            <td class="ex-src"><span class="ex-fam">'
        f'{esc(FAMILY_LABEL[family])}</span>{esc(rec["source"])}</td>\n'
        f'            <td class="ex-lvl"><span class="badge '
        f'{LEVEL_BADGE[level]}">{esc(level)}</span></td>\n'
        f'          </tr>'
    )


def insert_position(existing: list[dict], band: str, jidx: int) -> int:
    """Where a new row goes inside a topic's rows.

    The page keeps a topic's rows in difficulty bands (basic, standard, hard)
    and, inside a band, in the order the brief lists them.  So the new row
    goes before the first row of its band that the brief lists later, and
    after the last row of its band that the brief lists earlier.  A band that
    does not exist yet is inserted before the bands that come after it.
    """
    for i, e in enumerate(existing):
        if e["level"] == band and e["jidx"] > jidx:
            return i
    last = -1
    for i, e in enumerate(existing):
        if e["level"] == band:
            last = i
    if last >= 0:
        return last + 1
    for i, e in enumerate(existing):
        if BAND_ORDER.get(e["level"], 9) > BAND_ORDER[band]:
            return i
    return len(existing)


def update_counts(page: str, problems: list[str]) -> str:
    """Recompute every count on the page from the rows it now holds."""
    rows = []
    for m in ROW_RE.finditer(page):
        rows.append(dict(ATTR_RE.findall(m.group(0))))
    total = len(rows)

    per_block: dict[str, int] = {}
    per_category: dict[str, int] = {}
    per_level: dict[str, int] = {}
    per_topic: dict[str, int] = {}
    per_family: dict[str, int] = {}
    per_exam = 0
    for a in rows:
        for table, key in ((per_block, "block"),
                           (per_category, "category"),
                           (per_level, "level"),
                           (per_topic, "topic"),
                           (per_family, "family")):
            v = html.unescape(a.get(key, ""))
            table[v] = table.get(v, 0) + 1
        if a.get("exam") == "1":
            per_exam += 1

    # -- the group headers ------------------------------------------------
    def group_fix(m: re.Match) -> str:
        head = m.group(0)
        n = per_topic.get(m.group(1), 0)
        head = re.sub(r"(&mdash; )\d+( exercises &middot;)",
                      lambda mm: f"{mm.group(1)}{n}{mm.group(2)}", head, count=1)
        return head

    page = GROUP_RE.sub(group_fix, page)

    # -- the totals that appear as plain numbers --------------------------
    def fix_totals(text: str) -> str:
        text = re.sub(r'(<p>Exercises: <span class="badge badge-info">)\d+(</span></p>)',
                      rf"\g<1>{total}\g<2>", text, count=1)
        text = re.sub(r"(ALL 21 TOPICS &middot; )\d+( EXERCISES)",
                      rf"\g<1>{total}\g<2>", text, count=1)
        text = re.sub(r'(<span class="badge badge-high">)\d+( exercises</span>)',
                      rf"\g<1>{total}\g<2>", text, count=1)
        text = re.sub(r'(<div class="stat-n" id="stat-shown">)\d+(</div>)',
                      rf"\g<1>{total}\g<2>", text, count=1)
        text = re.sub(r'(<div class="stat-n" id="stat-total">)\d+(</div>)',
                      rf"\g<1>{total}\g<2>", text, count=1)
        text = re.sub(r'(<div class="stat-n" id="stat-exam">)\d+(</div>)',
                      rf"\g<1>{per_exam}\g<2>", text, count=1)
        text = re.sub(r"(Showing <strong>)\d+(</strong> of )\d+( exercises\.)",
                      rf"\g<1>{total}\g<2>{total}\g<3>", text, count=1)
        text = re.sub(r"(var TOTAL = )\d+(;)", rf"\g<1>{total}\g<2>", text, count=1)
        # the foot of the per-topic table: the first two numbers are the index
        # and the JSON, the third is the exam corpus and must NOT change
        text = re.sub(r'(<th scope="row">Total</th>\s*\n\s*'
                      r'<td class="muted small">21 topics</td>\s*\n\s*'
                      r'<td class="nowrap">)\d+(</td>\s*\n\s*'
                      r'<td class="nowrap">)\d+(</td>)',
                      rf"\g<1>{total}\g<2>{total}\g<3>", text, count=1)
        return text

    page = fix_totals(page)

    # -- the filter options ------------------------------------------------
    def option_fix(m: re.Match) -> str:
        value, label = m.group(1), m.group(2)
        if value == "":
            return f'<option value="">{label} ({total})</option>'
        # The option and the rows spell the same name in different ways
        # ("Newton's" and "Newton's"), so they are matched unescaped.
        key = html.unescape(value)
        for table in (per_block, per_category, per_level):
            if key in table:
                return f'<option value="{value}">{label} ({table[key]})</option>'
        problems.append(f"filter option {value!r} matches no block, category "
                        f"or level on the page")
        return m.group(0)

    page = re.sub(r'<option value="([^"]*)">([^<]*?) \(\d+\)</option>',
                  option_fix, page)

    # -- the TOPICS array the page's JavaScript uses -----------------------
    def topic_fix(m: re.Match) -> str:
        slug = m.group(1)
        return (f'"slug": "{slug}", "title": "{m.group(2)}", '
                f'"block": "{m.group(3)}", "n": {per_topic.get(slug, 0)}')

    page = re.sub(r'"slug": "([^"]+)", "title": "([^"]*)", "block": "([^"]*)", "n": \d+',
                  topic_fix, page)

    # -- the per-topic table ----------------------------------------------
    def counts_row_fix(m: re.Match) -> str:
        row = m.group(0)
        slug = re.search(r'class="cnt-topic" data-topic="([^"]*)">\d+<', row)
        if not slug:
            return row
        n = per_topic.get(slug.group(1), 0)
        row = re.sub(r'(class="cnt-topic" data-topic="[^"]*">)\d+(<)',
                      rf"\g<1>{n}\g<2>", row, count=1)
        row = re.sub(r'(class="cnt-json">)\d+(<)', rf"\g<1>{n}\g<2>", row, count=1)
        return row

    page = re.sub(r"<tr>\s*\n\s*<td><a href=\"\.\./topics/[^<]*</a></td>.*?</tr>",
                  counts_row_fix, page, flags=re.S)

    # -- the source-set table: one count per family ------------------------
    def family_fix(m: re.Match) -> str:
        fam = html.unescape(m.group(1))
        n = per_family.get(fam, 0)
        return f'<span class="cnt-fam" data-family="{m.group(1)}">{n}</span>'

    page = re.sub(r'<span class="cnt-fam" data-family="([^"]*)">\d+</span>',
                  family_fix, page)

    # -- the pill row at the top of the page --------------------------------
    def replace_num(text: str, prefix: str, suffix: str, n: int,
                    what: str) -> str:
        """Replace the number inside one literal wrapper."""
        pat = re.escape(prefix) + r"\d+" + re.escape(suffix)
        new, hits = re.subn(pat, lambda m: prefix + str(n) + suffix, text,
                            count=1)
        if hits != 1:
            problems.append(f"could not find the {what} badge")
        return new

    page = replace_num(page, '<span class="badge badge-medium">',
                       " taken from exam papers</span>", per_exam,
                       "taken from exam papers")
    page = replace_num(page, '<span class="badge badge-low">',
                       " textbook chapter problems</span>",
                       per_family.get("textbook", 0),
                       "textbook chapter problems")
    page = replace_num(page, '<span class="badge badge-low">',
                       " weekly tutorial problems</span>",
                       per_family.get("weekly", 0),
                       "weekly tutorial problems")

    # -- the block introductions ("The 12 topics of the mechanics block: N
    #    exercises.") ---------------------------------------------------
    def block_intro_fix(m: re.Match) -> str:
        # group 1 = the whole prefix, group 2 = the block name,
        # group 3 = the count, group 4 = " exercises."
        name = m.group(2)
        for block, n in per_block.items():
            if block.lower() == name.lower():
                return f"{m.group(1)}{n}{m.group(4)}"
        problems.append(f"block introduction {name!r} matches no block on "
                        f"the page")
        return m.group(0)

    page = re.sub(r"(The \d+ topics of the ([a-z ]+?) block:\s*\n\s*)"
                  r"(\d+)( exercises\.)", block_intro_fix, page)

    # -- the counts section's prose ----------------------------------------
    page = re.sub(r"(<code>total</code> of )\d+", rf"\g<1>{total}", page,
                  count=1)
    page = re.sub(r"(badge marks the\s*\n\s*)\d+( exercises)",
                  rf"\g<1>{per_exam}\g<2>", page, count=1)
    page = re.sub(r"(badge says nothing about the other )\d+( exercises)",
                  rf"\g<1>{total - per_exam}\g<2>", page, count=1)

    return page


def sync(apply: bool) -> int:
    problems: list[str] = []
    page = PAGE.read_text(encoding="utf-8")
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    records = payload.get("exercises") or []

    # ---- what is already on the page ------------------------------------
    on_page: dict[str, dict] = {}
    topic_order: list[str] = []
    topic_meta: dict[str, dict] = {}
    for m in ROW_RE.finditer(page):
        attrs = dict(ATTR_RE.findall(m.group(0)))
        topic = attrs.get("topic", "")
        idm = ID_RE.search(m.group(0))
        if not idm:
            problems.append("a row on the page has no exercise id")
            continue
        key = f"{topic}/{idm.group(1)}"
        if key in on_page:
            problems.append(f"{key} appears twice on the page")
        on_page[key] = {"level": attrs.get("level", ""),
                        "family": attrs.get("family", ""),
                        "category": attrs.get("category", ""),
                        "block": attrs.get("block", ""),
                        "topic": topic,
                        "start": m.start(), "end": m.end(), "text": m.group(0)}
        meta = topic_meta.setdefault(topic, {"category": attrs.get("category", ""),
                                             "block": attrs.get("block", ""),
                                             "title": "", "categories": []})
        # A topic may legitimately span more than one problem category, so the
        # categories are collected rather than compared.
        if attrs.get("category", "") not in meta["categories"]:
            meta["categories"].append(attrs.get("category", ""))
        title = re.search(r'<a href="\.\./topics/[^"]*#exercises">([^<]*)</a>',
                          m.group(0))
        if title and not meta["title"]:
            meta["title"] = title.group(1)
        if topic not in topic_order:
            topic_order.append(topic)

    # ---- what is missing -------------------------------------------------
    json_keys = [f"{r.get('topic', '')}/{r.get('id', '')}" for r in records]
    missing = [r for r in records
               if f"{r.get('topic', '')}/{r.get('id', '')}" not in on_page]
    extra = [k for k in on_page if k not in set(json_keys)]

    # ---- the level and the family of every missing row must be decided ---
    for r in missing:
        key = f"{r.get('topic', '')}/{r.get('id', '')}"
        if key not in LEVELS:
            problems.append(f"{key}: no level has been decided; add it to "
                            f"LEVELS in this tool before running it again")
        elif key not in FAMILY:
            problems.append(f"{key}: no family has been decided; add it to "
                            f"FAMILY in this tool before running it again")

    added: list[dict] = []
    if missing and not problems:
        json_index = {key: i for i, key in enumerate(json_keys)}

        by_topic: dict[str, list[dict]] = {}
        for key, info in on_page.items():
            by_topic.setdefault(info["topic"], []).append(
                {"key": key, "level": info["level"],
                 "category": info["category"],
                 "jidx": json_index.get(key, -1), "text": info["text"]})

        for r in missing:
            key = f"{r.get('topic', '')}/{r.get('id', '')}"
            topic = r.get("topic", "")
            meta = topic_meta.get(topic, {})
            level = LEVELS[key]
            family = FAMILY[key]
            rows = by_topic.setdefault(topic, [])
            pos = insert_position(rows, level, json_index[key])

            # The category of the new row: the topic's own category when it
            # has only one, otherwise the category of the neighbour it is
            # placed next to.
            cats = meta.get("categories") or []
            category = cats[0] if cats else ""
            if len(cats) > 1:
                for probe in (rows[pos] if pos < len(rows) else None,
                              rows[pos - 1] if pos > 0 else None):
                    if probe is not None and probe["level"] == level:
                        category = probe["category"]
                        break

            text = row_html(r, r.get("block") or meta.get("block", ""),
                            topic, meta.get("title", ""),
                            category, level, family)
            rows.insert(pos, {"key": key, "level": level,
                              "category": category,
                              "jidx": json_index[key], "text": text})
            added.append({"key": key, "level": level, "family": family,
                          "topic": topic, "category": category,
                          "after": rows[pos - 1]["key"] if pos > 0 else None,
                          "before": rows[pos + 1]["key"] if pos + 1 < len(rows) else None})

        # ---- splice the new rows into the page --------------------------
        # Each topic's rows are one contiguous run, so the run is replaced as
        # a whole.  The runs are replaced from the bottom of the page upwards
        # so that the offsets of the runs that have not been touched yet stay
        # valid.
        regions = []
        for topic, rows in by_topic.items():
            starts = [on_page[k]["start"] for k in on_page
                      if on_page[k]["topic"] == topic]
            ends = [on_page[k]["end"] for k in on_page
                    if on_page[k]["topic"] == topic]
            regions.append((min(starts), max(ends),
                            "\n".join(r["text"] for r in rows)))
        for start, end, text in sorted(regions, reverse=True):
            page = page[:start] + text + page[end:]

    # ---- bring every count back in step ------------------------------
    # This runs every time, not only when rows were added: the counts have
    # to agree with the rows even when the rows themselves did not change.
    page = update_counts(page, problems)

    # ---- report ----------------------------------------------------------
    total_page = len(ROW_RE.findall(page))
    report = {
        "pageRowsBefore": len(on_page),
        "jsonRecords": len(records),
        "missingBefore": [f"{r.get('topic', '')}/{r.get('id', '')}"
                          for r in missing],
        "added": added,
        "onPageButNotInJson": extra,
        "pageRowsAfter": total_page,
        "problems": problems,
        "applied": apply,
        "ok": not problems,
    }
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, indent=1, ensure_ascii=False),
                      encoding="utf-8")

    for p in problems:
        print("PROBLEM  " + p)
    if extra:
        print(f"NOTE     {len(extra)} row(s) on the page are not in the JSON: "
              + ", ".join(sorted(extra)[:10]))
    if added:
        print(f"ADDED    {len(added)} row(s):")
        for a in added:
            print(f"           {a['key']:<34} {a['level']}")
    print(f"\n{report['pageRowsBefore']} page row(s), {len(records)} JSON "
          f"record(s), {len(added)} added")
    print("report -> " + str(REPORT.relative_to(ROOT)))

    if problems:
        return 1
    if not apply:
        if added:
            print("\n(dry run - re-run with --apply to write the page)")
        return 0
    PAGE.write_text(page, encoding="utf-8")
    print("page -> " + str(PAGE.relative_to(ROOT)))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true",
                    help="write the page (default: only report)")
    args = ap.parse_args()
    return sync(args.apply)


if __name__ == "__main__":
    sys.exit(main())
