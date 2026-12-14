#!/usr/bin/env python3
"""Check that the central exercise index and exercise-data.json agree.

WHY
---
The exercise index (project/web/exercises/index.html) and the data file
(project/docs/exercise-data.json) hold the same 504 exercises in two
different shapes: the page is hand-built HTML, the JSON is machine-readable.
Nothing kept them in step, so a row that the extractor mis-split could show
up correctly in the page while the JSON - which every other tool reads -
carried fragments.  That is exactly what happened: eight rows were cut in
the wrong place, because a pipe inside $...$, `...` or \\(...\\) was treated
as a column separator.

This tool closes the loop.  For every row it compares the page's cells with
the JSON record, cell by cell, and reports any difference.  It also checks
the counts: the number of rows in the page, the number of records in the
JSON, and the per-topic counts.

Run with:
    .venv/bin/python -I project/tools/check_exercise_index.py
    .venv/bin/python -I project/tools/check_exercise_index.py --json

Exit code 0 when the two agree, 1 otherwise.  The report is written to
project/docs/exercise-index-report.json.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "project" / "web" / "exercises" / "index.html"
DATA = ROOT / "project" / "docs" / "exercise-data.json"
REPORT = ROOT / "project" / "docs" / "exercise-index-report.json"

WHITESPACE = re.compile(r"\s+")
NON_ALNUM = re.compile(r"[^a-z0-9]+")
# A file reference is recognised by its extension; the index writes the
# original file name where the brief wrote a path, and the extracted-text
# name where the brief wrote the .pdf, so the extension itself is not
# compared - only the stem around it.
EXTS = ("pdf", "txt", "ipynb", "md", "html", "json", "csv", "png", "js", "tex")


def norm(text: str) -> str:
    """Normalise a cell for comparison: entities decoded, whitespace collapsed."""
    t = html.unescape(text or "")
    t = t.replace(" ", " ")
    return WHITESPACE.sub(" ", t).strip()


def loose(text: str) -> str:
    """Normalise a cell to its words: whitespace collapsed, case folded."""
    return norm(text).lower()


def stem(text: str) -> str:
    """Reduce a citation to the letters and digits of its file stem.

    The index and the briefs name the same file in different ways - one
    writes "Exercises_and_Solutions/Problems_in_chapter_8_Physics.pdf", the
    other writes the extracted text file "..._Physics_pdf.txt" - so the
    extension words are dropped before the comparison.
    """
    t = (text or "").lower()
    for ext in EXTS:
        t = t.replace(ext, " ")
    return NON_ALNUM.sub("", t)


def split_citation(text: str) -> tuple[str, str]:
    """Split a citation into (file reference, qualifier)."""
    tokens = text.strip().split()
    for i in range(1, len(tokens) + 1):
        candidate = " ".join(tokens[:i])
        if any("." + ext in candidate.lower() for ext in EXTS):
            return candidate, " ".join(tokens[i:])
    return "", text.strip()


def words(text: str) -> list[str]:
    """Split a qualifier into comparable words."""
    return [w for w in NON_ALNUM.split((text or "").lower()) if w]


def is_subsequence(small: list[str], big: list[str]) -> bool:
    """True when every word of `small` appears in `big`, in order.

    The index sometimes writes more than the brief does - "Q7 + solutions"
    becomes "Q7 (Physics (PG) December 2024 training exam, 20 MCQ) + solutions"
    - so the qualifier is matched word by word rather than as one string.
    """
    it = iter(big)
    return all(word in it for word in small)


class RowParser(HTMLParser):
    """Collect the cells of every <tr class="ex-row"> in the index page."""

    VOID = {"br", "img", "hr", "input", "meta", "link"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[dict] = []
        self._row: dict | None = None
        self._cell: dict | None = None
        self._span: str | None = None
        self._span_buf = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "tr":
            cls = (a.get("class") or "")
            if "ex-row" in cls.split():
                self._row = {"attrs": a, "cells": []}
            return
        if self._row is None:
            return
        if tag in ("td", "th"):
            self._cell = {"class": a.get("class") or "", "text": "",
                          "id": "", "family": ""}
            return
        if tag == "span":
            cls = (a.get("class") or "").split()
            if "ex-idx-id" in cls:
                self._span = "id"
                self._span_buf = ""
                return
            if "ex-fam" in cls:
                self._span = "family"
                self._span_buf = ""
                return
        if tag in self.VOID and self._cell is not None:
            self._cell["text"] += " "

    def handle_startendtag(self, tag, attrs):
        if tag in self.VOID and self._cell is not None:
            self._cell["text"] += " "

    def handle_endtag(self, tag):
        if tag == "span":
            if self._span == "id":
                if self._row is not None:
                    self._row["id"] = norm(self._span_buf)
            elif self._span == "family":
                if self._cell is not None:
                    self._cell["family"] = norm(self._span_buf)
            self._span = None
            return
        if tag in ("td", "th") and self._cell is not None:
            self._row["cells"].append(self._cell)
            self._cell = None
            return
        if tag == "tr" and self._row is not None:
            self.rows.append(self._row)
            self._row = None

    def handle_data(self, data):
        if self._span is not None:
            self._span_buf += data
            return
        if self._cell is None:
            return
        self._cell["text"] += data


def page_rows() -> list[dict]:
    parser = RowParser()
    parser.feed(PAGE.read_text(encoding="utf-8"))
    out = []
    for row in parser.rows:
        cells = row["cells"]
        desc = [c for c in cells if "ex-desc" in c["class"]]
        meta = [c for c in cells if "ex-meta" in c["class"]]
        src = [c for c in cells if "ex-src" in c["class"]]
        if not row.get("id") or not desc:
            continue
        out.append({
            "id": row["id"],
            "description": norm(desc[0]["text"]),
            # meta[0] holds the topic link and the category; the JSON keeps
            # them apart, so only meta[1..4] line up with the JSON columns.
            "concept": norm(meta[1]["text"]) if len(meta) > 1 else "",
            "equations": norm(meta[2]["text"]) if len(meta) > 2 else "",
            "method": norm(meta[3]["text"]) if len(meta) > 3 else "",
            "answer": norm(meta[4]["text"]) if len(meta) > 4 else "",
            "source": norm(src[0]["text"]) if src else "",
            "familyLabel": src[0]["family"] if src else "",
            "topic": (row["attrs"].get("data-topic") or "").strip(),
            "family": (row["attrs"].get("data-family") or "").strip(),
            "level": (row["attrs"].get("data-level") or "").strip(),
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    problems: list[str] = []

    if not PAGE.exists():
        print(f"missing page: {PAGE}", file=sys.stderr)
        return 1
    if not DATA.exists():
        print(f"missing data: {DATA}", file=sys.stderr)
        return 1

    payload = json.loads(DATA.read_text(encoding="utf-8"))
    records = payload.get("exercises") or []
    # Exercise ids are only unique inside a topic - 35 of them appear in two
    # or three topics - so the key is the pair, which is also the "uid" the
    # extractor writes into every record.
    by_key: dict[tuple[str, str], dict] = {}
    for r in records:
        key = (r.get("topic", ""), r.get("id", ""))
        if key in by_key:
            problems.append(f"{r.get('uid') or key}: duplicated in the JSON")
        by_key[key] = r

    rows = page_rows()

    if len(rows) != len(records):
        problems.append(f"row count differs: page {len(rows)} vs JSON {len(records)}")

    page_keys = {(r["topic"], r["id"]) for r in rows}
    for key in sorted(set(by_key) - page_keys):
        problems.append(f"{key[0]}/{key[1]}: in the JSON but not on the page")
    for key in sorted(page_keys - set(by_key)):
        problems.append(f"{key[0]}/{key[1]}: on the page but not in the JSON")

    compared = 0
    mismatches: list[dict] = []
    for row in rows:
        rec = by_key.get((row["topic"], row["id"]))
        if not rec:
            continue
        compared += 1
        for field in ("description", "concept", "equations", "method", "answer"):
            a, b = loose(row[field]), loose(rec.get(field, ""))
            if a != b:
                mismatches.append({"id": f"{row['topic']}/{row['id']}", "field": field,
                                   "page": a[:200], "json": b[:200]})
        if row["topic"] and rec.get("topic") and row["topic"] != rec["topic"]:
            mismatches.append({"id": f"{row['topic']}/{row['id']}", "field": "topic",
                               "page": row["topic"], "json": rec["topic"]})

        # The source cell carries the family badge and the citation.  The
        # badge is a label for the index; the citation is the part that has
        # to agree with the JSON.  Both sides are split into a file
        # reference and a qualifier, because the index sometimes appends the
        # row's own qualifier to a file the brief named only once.
        label = row["familyLabel"]
        pcell = row["source"]
        if label and pcell.startswith(label):
            pcell = pcell[len(label):].strip()
        pfile, pqual = split_citation(pcell)
        jfile, jqual = split_citation(rec.get("source", ""))
        if stem(jfile) and stem(pfile) and stem(jfile) != stem(pfile):
            mismatches.append({"id": f"{row['topic']}/{row['id']}", "field": "source-file",
                               "page": pfile[:160], "json": jfile[:160]})
        elif words(jqual) and not is_subsequence(words(jqual), words(pqual)):
            mismatches.append({"id": f"{row['topic']}/{row['id']}", "field": "source-qualifier",
                               "page": pqual[:160], "json": jqual[:160]})

    if mismatches:
        problems.append(f"{len(mismatches)} cell(s) differ between the page and the JSON")

    # per-topic counts
    page_topics: dict[str, int] = {}
    for row in rows:
        page_topics[row["topic"]] = page_topics.get(row["topic"], 0) + 1
    for topic, n in (payload.get("perTopicCount") or {}).items():
        if page_topics.get(topic, 0) != n:
            problems.append(f"{topic}: page {page_topics.get(topic, 0)} rows vs "
                            f"JSON {n}")

    report = {
        "pageRows": len(rows),
        "jsonRecords": len(records),
        "compared": compared,
        "mismatches": mismatches,
        "problems": problems,
        "ok": not problems,
    }
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")

    if args.json:
        print(json.dumps(report, indent=1, ensure_ascii=False))
    else:
        for p in problems:
            print("PROBLEM  " + p)
        for m in mismatches[:20]:
            print(f"  DIFF  {m['id']} [{m['field']}]")
            print(f"        page: {m['page']}")
            print(f"        json: {m['json']}")
        if len(mismatches) > 20:
            print(f"  ... and {len(mismatches) - 20} more (see the JSON report)")
        print(f"\n{len(rows)} page row(s), {len(records)} JSON record(s), "
              f"{compared} compared, {len(mismatches)} difference(s)")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
