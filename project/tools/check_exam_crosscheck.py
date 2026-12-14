#!/usr/bin/env python3
"""Cross-check the exam keys against the independent solution notebooks.

WHY
---
The separate repository ``DTU-10060-Physics-Tools/`` contains two notebooks
that solve two of the eight graded exam papers end to end:

  * ``E24.ipynb`` - the Summer 2024 paper (23 May 2024), 14 items;
  * ``E25.ipynb`` - the Summer 2025 paper (2 June 2025), 15 items of which
    item 1 is the Danish/English language selector, so 14 physics items.

They were written independently of this project, by a different author, using
a different method (numerically, through the ``physics_tools`` library).  That
makes them an *independent* check on the answer keys recorded in

  * ``project/docs/exams/papers/summer2024.md`` (section 3), and
  * ``project/docs/exams/exams-2024-2025.md`` (section 3.2).

Run with:
    .venv/bin/python -I project/tools/check_exam_crosscheck.py

Exit code 0 when every answer agrees, 1 otherwise.  A machine-readable report
is written to project/docs/verify/exam-crosscheck.json.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS_REPO = ROOT / "DTU-10060-Physics-Tools"
PAPER2024 = ROOT / "project" / "docs" / "exams" / "papers" / "summer2024.md"
PAPER2025 = ROOT / "project" / "docs" / "exams" / "exams-2024-2025.md"
REPORT = ROOT / "project" / "docs" / "verify" / "exam-crosscheck.json"

# Which markdown table holds the key: the section heading to search from, the
# table's header row, and the 1-based column the key sits in.
#
# exams-2024-2025.md carries BOTH papers as tables with the SAME header row
# (section 3.1 is Summer 2024, section 3.2 is Summer 2025), so the search has
# to start after the section heading - otherwise the first table wins and every
# answer is compared against the wrong paper.
TABLE_2024 = ("## 3. Question-by-question table",
              "| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |", 5)
TABLE_2025 = ("### 3.2 Summer 2025 paper",
              "| # | Topic | Stem (own words) | Options (brief) | Skills tested | Key | Shares stem | Confidence |", 6)

ANSWER_RE = re.compile(r"\*\*Answer:\s*([^*\n]+?)\*\*")
HEADING_RE = re.compile(r"^##\s*(Q\d+)", re.M)
LETTERS_RE = re.compile(r"\b([A-Z])\b")


def letters(text: str) -> list[str]:
    """The option letters asserted in an answer string.

    ``Answer: I - t = 1.141 s``  ->  ["I"]
    ``Answer: B, C, E``          ->  ["B", "C", "E"]
    ``Answer: B, C, F, I``       ->  ["B", "C", "F", "I"]
    """
    head = text.split("—")[0].split("–")[0].split("-")[0]
    head = head.strip().rstrip(":")
    if re.fullmatch(r"[A-Z](?:\s*,\s*[A-Z])*", head):
        return [c.strip() for c in head.split(",")]
    return LETTERS_RE.findall(head)


def notebook_answers(path: Path) -> dict[str, str]:
    """Map ``Q1`` -> the answer line of that question in a solution notebook."""
    nb = json.loads(path.read_text(encoding="utf-8"))
    out: dict[str, str] = {}
    current: str | None = None
    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "markdown":
            continue
        src = "".join(cell.get("source", []))
        m = HEADING_RE.search(src)
        if m:
            current = m.group(1)
        hits = ANSWER_RE.findall(src)
        if hits and current:
            out[current] = hits[-1].strip()
            current = None
    return out


def table_keys(path: Path, anchor: str, header: str, key_col: int) -> dict[str, str]:
    """Map the question number -> the key cell of the table under ``header``.

    The search starts at ``anchor`` (the section heading), because the same
    header row can occur more than once in one file.
    """
    text = path.read_text(encoding="utf-8")
    a = text.find(anchor)
    if a < 0:
        raise SystemExit(f"section {anchor!r} not found in {path.name}")
    i = text.find(header, a)
    if i < 0:
        raise SystemExit(f"table header not found in {path.name} after {anchor!r}")
    rows: dict[str, str] = {}
    for line in text[i:].splitlines()[1:]:
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) <= key_col:
            continue
        num = cells[0].strip("`")
        if not re.fullmatch(r"\d+", num):
            continue
        rows[num] = cells[key_col - 1]
    return rows


def key_letters(cell: str) -> list[str]:
    """The option letters asserted in a table's key cell."""
    bold = re.findall(r"\*\*([A-Z](?:\s*,\s*[A-Z])*)\*\*", cell)
    if bold:
        return [c.strip() for c in bold[0].split(",")]
    plain = re.findall(r"\b([A-Z])\b", cell)
    return plain


def compare(name: str, nb_answers: dict[str, str], table: dict[str, str],
            offset: int) -> dict:
    """Compare the notebook answers with the table keys.

    ``offset`` is the number the paper's question number exceeds the
    notebook's (1 for Summer 2025, whose item 1 is the language selector).
    """
    rows = []
    for qn, ans in sorted(nb_answers.items(), key=lambda kv: int(kv[0][1:])):
        n = int(qn[1:])
        paper_q = str(n + offset)
        cell = table.get(paper_q)
        nb_l = letters(ans)
        tb_l = key_letters(cell) if cell else []
        rows.append({
            "notebook_question": qn,
            "paper_question": paper_q,
            "notebook_answer": ans,
            "notebook_letters": nb_l,
            "paper_key": cell,
            "paper_letters": tb_l,
            "agree": bool(nb_l) and nb_l == tb_l,
        })
    return {
        "paper": name,
        "notebook_questions": len(nb_answers),
        "compared": len(rows),
        "agreements": sum(1 for r in rows if r["agree"]),
        "disagreements": [r for r in rows if not r["agree"]],
        "rows": rows,
    }


def main() -> int:
    if not TOOLS_REPO.exists():
        print(f"missing {TOOLS_REPO}; nothing to cross-check")
        return 0

    nb24 = notebook_answers(TOOLS_REPO / "E24.ipynb")
    nb25 = notebook_answers(TOOLS_REPO / "E25.ipynb")
    t24 = table_keys(PAPER2024, *TABLE_2024)
    t25 = table_keys(PAPER2025, *TABLE_2025)

    results = [
        compare("Summer 2024 (23 May 2024)", nb24, t24, offset=0),
        compare("Summer 2025 (2 June 2025)", nb25, t25, offset=1),
    ]

    total = sum(r["compared"] for r in results)
    ok = sum(r["agreements"] for r in results)
    bad = [r for r in results for d in r["disagreements"]]

    report = {
        "description": "Independent cross-check of the exam answer keys against "
                       "the solution notebooks in DTU-10060-Physics-Tools/",
        "sources": {
            "E24.ipynb": "Summer 2024 paper, 14 items, offset 0",
            "E25.ipynb": "Summer 2025 paper, notebook Q1..Q14 = paper Q2..Q15 "
                         "(paper item 1 is the language selector), offset 1",
        },
        "total_compared": total,
        "agreements": ok,
        "disagreements": bad,
        "ok": not bad,
        "results": results,
    }
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    for r in results:
        print(f"{r['paper']}: {r['agreements']}/{r['compared']} answers agree")
        for d in r["disagreements"]:
            print(f"  MISMATCH paper Q{d['paper_question']} / notebook "
                  f"{d['notebook_question']}: notebook {d['notebook_letters']} "
                  f"vs table {d['paper_letters']}")
    print(f"\ntotal: {ok}/{total}")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
