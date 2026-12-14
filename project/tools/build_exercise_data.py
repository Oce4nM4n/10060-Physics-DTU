#!/usr/bin/env python3
"""Extract the exercise index from every topic brief into one machine-readable file.

Each brief has a "## 9. Exercise index" section holding a Markdown table whose
columns are:

    | id | one-line description | concept | required equations | method | official answer | source file |

This script parses that table out of every brief and writes

    project/docs/exercise-data.json

with one record per exercise. The central exercise-index page is built from that
JSON, so the page does not have to re-parse 21 Markdown briefs (and the counts on
the page are guaranteed to match the briefs).

Run with:
    .venv/bin/python -I project/tools/build_exercise_data.py [--verbose]

Exit code 0 when every brief that has an exercise table was parsed, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOCS = os.path.join(ROOT, "project", "docs")
TOPICS = os.path.join(DOCS, "topics")
OUT = os.path.join(DOCS, "exercise-data.json")

SLUGS = [
    "kinematics-1d", "kinematics-2d", "uncertainties", "forces", "equations-of-motion",
    "work-and-energy", "potential-energy", "energy-conservation", "collisions", "rotation",
    "harmonic-motion", "gravitation", "thermodynamics", "heat-pumps",
    "sustainability-flywheels", "electric-charges-fields", "electric-potential-currents",
    "magnetic-fields-forces", "sources-magnetic-field", "electromagnetic-induction",
    "generators-motors",
]

BLOCKS = {
    "Mechanics": [
        "kinematics-1d", "kinematics-2d", "uncertainties", "forces", "equations-of-motion",
        "work-and-energy", "potential-energy", "energy-conservation", "collisions",
        "rotation", "harmonic-motion", "gravitation",
    ],
    "Thermal physics and sustainability": [
        "thermodynamics", "heat-pumps", "sustainability-flywheels",
    ],
    "Electromagnetism": [
        "electric-charges-fields", "electric-potential-currents", "magnetic-fields-forces",
        "sources-magnetic-field", "electromagnetic-induction", "generators-motors",
    ],
}

COLUMNS = ["id", "description", "concept", "equations", "method", "answer", "source"]

HEAD_RE = re.compile(r"^##\s+9\.\s*Exercise index\s*$", re.M)


def split_row(line: str) -> list[str]:
    """Split a Markdown table row on |, ignoring pipes inside math or code.

    A cell may contain a pipe inside any of these, and every one of them has
    to be swallowed as a unit or the row is torn apart:

        $a | b$        inline math, dollar delimiters
        $$a | b$$      display math, dollar delimiters
        \\(a | b\\)      inline math, LaTeX delimiters
        \\[a | b\\]      display math, LaTeX delimiters
        `a | b`        inline code
        a \\| b         an escaped pipe (the real character)

    The earlier version of this function only tracked the LaTeX display
    delimiters, so a row like "n = IB/(qA), $t = ...$" was cut in the wrong
    place and the exercise index showed fragments such as "q" and "A)".
    """
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]

    cells: list[str] = []
    buf: list[str] = []
    i = 0
    n = len(s)

    def take_unit(start: int, end_marker: str) -> int:
        """Return the index just past `end_marker`, or -1 when it is absent."""
        j = s.find(end_marker, start)
        return -1 if j == -1 else j + len(end_marker)

    while i < n:
        ch = s[i]

        # The math and code delimiters must be recognised BEFORE the escape
        # branch below: "\(" starts with a backslash, so a scanner that
        # handles backslash escapes first never sees the math delimiter and
        # cuts the cell at the first pipe inside it.

        # inline code
        if ch == "`":
            j = take_unit(i + 1, "`")
            if j != -1:
                buf.append(s[i:j])
                i = j
                continue

        # display math, LaTeX delimiters
        if s.startswith("\\[", i):
            j = take_unit(i + 2, "\\]")
            if j != -1:
                buf.append(s[i:j])
                i = j
                continue

        # inline math, LaTeX delimiters
        if s.startswith("\\(", i):
            j = take_unit(i + 2, "\\)")
            if j != -1:
                buf.append(s[i:j])
                i = j
                continue

        # display math, dollar delimiters
        if s.startswith("$$", i):
            j = take_unit(i + 2, "$$")
            if j != -1:
                buf.append(s[i:j])
                i = j
                continue

        # inline math, dollar delimiters
        if ch == "$":
            j = take_unit(i + 1, "$")
            if j != -1:
                buf.append(s[i:j])
                i = j
                continue

        # an escaped pipe is a literal pipe in the cell
        if ch == "\\" and i + 1 < n:
            nxt = s[i + 1]
            if nxt == "|":
                buf.append("|")
            else:
                buf.append(ch)
                buf.append(nxt)
            i += 2
            continue

        if ch == "|":
            cells.append("".join(buf).strip())
            buf = []
            i += 1
            continue

        buf.append(ch)
        i += 1

    cells.append("".join(buf).strip())
    return cells


def clean(cell: str) -> str:
    """Turn a Markdown cell into a single line of plain text (inline math kept)."""
    c = cell.replace("<br>", " ").replace("<br/>", " ")
    c = re.sub(r"\*\*(.+?)\*\*", r"\1", c)      # bold
    c = re.sub(r"`(.+?)`", r"\1", c)            # code
    c = re.sub(r"\\\(", "$", c)                 # \(...\)  -> $...$
    c = re.sub(r"\\\)", "$", c)
    c = re.sub(r"\\\[", "$$", c)                # \[...\]  -> $$...$$
    c = re.sub(r"\\\]", "$$", c)
    c = c.replace("\\\\", "\\")
    # A pipe inside a Markdown table cell is escaped as \|.  The escape exists
    # only to keep the cell from splitting - the content itself is a single
    # bar, which is also how the exercise index writes it.
    c = c.replace("\\|", "|")
    c = re.sub(r"\s+", " ", c).strip()
    return c


def section_body(text: str) -> str:
    m = HEAD_RE.search(text)
    if not m:
        return ""
    start = m.end()
    nxt = re.search(r"^##\s+\d+\.\s+", text[start:], re.M)
    return text[start:start + nxt.start()] if nxt else text[start:]


def split_tables(body: str) -> list[list[str]]:
    """Group the consecutive '|'-lines of a Markdown body into tables."""
    tables: list[list[str]] = []
    current: list[str] = []
    for line in body.splitlines():
        if line.strip().startswith("|"):
            current.append(line)
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def is_exercise_table(header: list[str]) -> bool:
    """True when a table header is the exercise table's header.

    Section 9 of a brief holds SEVERAL tables: the exercise tables, but also
    dimension tables, linearisation tables and a table of the source files.
    Only a table whose first column is called "id" is an exercise table, so
    the others must not be read as exercise rows - otherwise their cells
    arrive in the index as junk entries with ids like "L", "T" or "id".
    """
    if not header:
        return False
    return header[0].strip().strip("`").lower() == "id" and len(header) >= 5


SAME_AS_RE = re.compile(r"^same\s+(?:two\s+files\s+)?as\s+([A-Za-z0-9_.\-]+)\s*$", re.I)

# A file reference is recognised by its extension.  Everything after it in the
# cell is the qualifier - the page, the question number, the exercise label.
KNOWN_EXTS = (".pdf", ".txt", ".ipynb", ".md", ".html", ".json", ".csv",
              ".png", ".js", ".tex")


def split_citation(text: str) -> tuple[str, str]:
    """Split a citation into (file reference, qualifier).

    "Exercises_and_Solutions/Problems_in_chapter_8_Physics.pdf p.1" splits into
    the file and "p.1"; "answers file (Problem 2a)" has no file reference at
    all, so the whole cell is the qualifier.  The file part is the shortest
    run of words that contains a known extension - that is exactly where the
    file name ends, whatever the words around it are.
    """
    tokens = text.strip().split()
    for i in range(1, len(tokens) + 1):
        candidate = " ".join(tokens[:i])
        if any(ext in candidate.lower() for ext in KNOWN_EXTS):
            return candidate, " ".join(tokens[i:])
    return "", text.strip()


def resolve_sources(rows: list[dict]) -> list[str]:
    """Resolve the briefs' "same ..." source cells into real citations.

    A brief writes the source of a run of exercises once and then says
    "same", "same as above", "same, p.4", "same as E1" for the rest.  The
    exercise index resolves those to the actual citation; without this the
    JSON would carry the word "same" for 177 of its 504 rows, and no reader
    of the data file could tell which file a question came from.

    The rule, which the exercise index follows:

    * "same as <id>" / "same two files as <id>" take the citation of that
      exercise, including every file it names;
    * every other "same ..." cell takes the FILE of the group it belongs to
      (the last row above that named a file itself) and its own qualifier -
      the text after the first comma, e.g. "p.2" or "question 96".

    The raw cell is kept in "sourceRef" so the resolution stays auditable.
    """
    resolved: dict[str, str] = {}
    anchor_raw = ""             # last row that named its source itself
    anchor_file = ""            # that row's file reference
    prev = ""                   # previous row's resolved citation
    for row in rows:
        raw = row["source"].strip()
        if not raw.lower().startswith("same"):
            value = raw
            anchor_raw = raw
            anchor_file = split_citation(raw)[0]
        else:
            m = SAME_AS_RE.match(raw)
            value = resolved.get(m.group(1), "") if m else ""
            if not value:
                if "," in raw:
                    # "same, p.2" - the file of the group, this row's qualifier
                    qualifier = raw.split(",", 1)[1].strip()
                    base = anchor_file or anchor_raw or split_citation(prev)[0]
                    value = f"{base} {qualifier}".strip() if base else qualifier
                else:
                    # "same", "same pair", "same as above" - the whole citation
                    value = anchor_raw or prev or raw
            if not value:
                value = raw
        row["sourceRef"] = raw
        row["source"] = value
        resolved.setdefault(row["id"], value)
        prev = value
    return [r["source"] for r in rows]


def parse_topic(slug: str) -> tuple[list[dict], list[str]]:
    path = os.path.join(TOPICS, f"{slug}.md")
    problems: list[str] = []
    if not os.path.exists(path):
        return [], [f"{slug}: brief file missing"]

    text = open(path, encoding="utf-8").read()
    body = section_body(text)
    if not body:
        return [], [f"{slug}: no '## 9. Exercise index' section"]

    rows: list[dict] = []
    for table in split_tables(body):
        header: list[str] | None = None
        for line in table:
            cells = split_row(line)
            if not cells or all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue                                # separator row
            cleaned = [clean(c).lower() for c in cells]
            if header is None:
                header = cleaned
                continue                                # first row is the header
            # A brief may repeat the column header in the middle of a table.
            if cleaned == header or (cleaned and header
                                     and cleaned[0].strip("`").lower()
                                     == header[0].strip("`").lower()
                                     and len(cleaned) == len(header)):
                header = cleaned
                continue
            if not is_exercise_table(header):
                break                                   # not an exercise table
            if len(cells) < 2:
                continue
            # A row whose "id" cell is empty or looks like prose is not an
            # exercise row.
            rec = {}
            for i, col in enumerate(COLUMNS):
                rec[col] = clean(cells[i]) if i < len(cells) else ""
            # A row that splits into MORE cells than the table has columns was
            # cut in the wrong place - a pipe inside math or code that the
            # scanner did not recognise.  The extra cells are silently dropped
            # above, so the row would lose its answer and its source.  Report
            # it instead of writing a mangled row into the index.
            if len(cells) > len(COLUMNS):
                problems.append(
                    f"{slug}: row {rec['id']!r} splits into {len(cells)} cells "
                    f"but the table has {len(COLUMNS)} columns - a pipe inside "
                    f"math or code was not recognised: {cells[len(COLUMNS)][:60]!r}")
                continue
            if not rec["id"]:
                continue
            if len(rec["id"]) > 24 and " " in rec["id"]:
                continue
            rec["topic"] = slug
            rows.append(rec)

    if not rows:
        problems.append(f"{slug}: exercise table parsed to 0 rows")

    # Resolve the briefs' "same ..." source cells into real citations and give
    # every exercise a key that is unique across the whole course.
    resolve_sources(rows)
    seen_ids: dict[str, int] = {}
    for rec in rows:
        seen_ids[rec["id"]] = seen_ids.get(rec["id"], 0) + 1
        rec["uid"] = f"{slug}/{rec['id']}"
    for rid, n in seen_ids.items():
        if n > 1:
            problems.append(f"{slug}: exercise id {rid!r} appears {n} times - "
                            f"the uid {slug}/{rid} is not unique")

    return rows, problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    all_rows: list[dict] = []
    problems: list[str] = []
    per_topic: dict[str, int] = {}

    for slug in SLUGS:
        rows, probs = parse_topic(slug)
        problems.extend(probs)
        per_topic[slug] = len(rows)
        all_rows.extend(rows)

    block_of = {s: b for b, slugs in BLOCKS.items() for s in slugs}
    for r in all_rows:
        r["block"] = block_of.get(r["topic"], "Other")

    payload = {
        "generatedBy": "project/tools/build_exercise_data.py",
        "columnOrder": COLUMNS,
        "blocks": [{"name": b, "topics": slugs} for b, slugs in BLOCKS.items()],
        "perTopicCount": per_topic,
        "total": len(all_rows),
        "exercises": all_rows,
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=1, ensure_ascii=False)

    width = max(len(s) for s in SLUGS)
    for slug in SLUGS:
        n = per_topic[slug]
        mark = " " if n else "!"
        print(f" {mark} {slug.ljust(width)}  {n:4d} exercise(s)")
    print(f"\nTOTAL: {len(all_rows)} exercises -> {os.path.relpath(OUT, ROOT)}")

    if problems:
        print(f"\n{len(problems)} PROBLEM(S):")
        for p in problems:
            print("  -", p)
        return 1
    print("no problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
