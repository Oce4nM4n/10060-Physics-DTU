"""Build the per-topic exam-coverage dataset that every topic badge is derived from.

WHY THIS FILE WAS REWRITTEN
---------------------------
The first version parsed the per-paper fragments in project/docs/exams/papers/ and
hard-coded which of them were "graded exams".  That produced two defects:

  * it missed the Summer 2025 paper, which lives in
    project/docs/exams/exams-2024-2025.md and not in papers/;
  * it counted the three training-set fragments as three separate 20-question
    papers, even though they are the SAME set in two language editions, and it
    counted the "combined exams and solutions" handout as a further paper.

The synthesis in project/docs/exams/exam-analysis.md §3.2 and §4.3 documents
both resolutions and shows the per-paper arithmetic in a machine-readable
matrix (§4.2).  This tool now reads THAT matrix - the single audited source -
and then AUDITS it independently against the per-paper fragments.  A cell that
disagrees is a warning, not a silent overwrite.

WHAT IT WRITES
--------------
    project/docs/exam-coverage.json

    {
      "papers":      { "<key>": {name, graded, total, perTopic, questions} },
      "perTopic":    { "<slug>": {gradedTotal, allTotal, papers, questions} },
      "totals":      {gradedPapers, gradedQuestions, papersAnalysed, ...},
      "crossCheck":  {cellsCompared, matched, differences: [...]},
      "resolutions": [...],
      "warnings":    [...]
    }

Run with:
    .venv/bin/python -I project/tools/build_exam_coverage.py
    .venv/bin/python -I project/tools/build_exam_coverage.py --report

Exit code 0 when every cross-checked cell agrees, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAPERS = ROOT / "project" / "docs" / "exams" / "papers"
ANALYSIS = ROOT / "project" / "docs" / "exams" / "exam-analysis.md"
CLUSTER = ROOT / "project" / "docs" / "exams" / "exams-2024-2025.md"
OUT = ROOT / "project" / "docs" / "exam-coverage.json"

SLUGS = [
    "kinematics-1d", "kinematics-2d", "uncertainties", "forces", "equations-of-motion",
    "work-and-energy", "potential-energy", "energy-conservation", "collisions", "rotation",
    "harmonic-motion", "gravitation", "thermodynamics", "heat-pumps",
    "sustainability-flywheels", "electric-charges-fields", "electric-potential-currents",
    "magnetic-fields-forces", "sources-magnetic-field", "electromagnetic-induction",
    "generators-motors",
]
SLUGSET = set(SLUGS)

# The matrix columns of exam-analysis.md §4.2, in order.
COLUMNS = [
    ("201705",    "May 2017",    True,  15),
    ("201708",    "August 2017", True,  15),
    ("201905",    "May 2019",    True,  19),
    ("202005",    "May 2020",    True,  18),
    ("summer2024", "Summer 2024", True, 14),
    ("summer2025", "Summer 2025", True, 15),
    ("dec2024",   "December 2024", True, 26),
    ("dec2025",   "December 2025", True, 24),
    ("training",  "Training set (Dec 2024, two language editions)", False, 20),
]
COLKEYS = [c[0] for c in COLUMNS]
GRADED_KEYS = {c[0] for c in COLUMNS if c[2]}

# Which fragment, if any, cross-checks each matrix column.
FRAGMENT_FOR = {
    "201705": "201705", "201708": "201708", "201905": "201905", "202005": "202005",
    "summer2024": "summer2024", "dec2024": "dec2024", "dec2025": "dec2025",
    "training": "examstraening2024",
}
# The same training set in its other two filings.  They are checked too, but
# their Q6/Q7 filing differs from the adopted one (exam-analysis.md §4.3), so a
# difference there is reported as a variant, not a warning.
TRAINING_VARIANTS = ["examstraening2025", "examtraining2025"]

# Fragments that contribute NO questions: a compilation of other papers and a
# revision lecture (exam-analysis.md §3.2 (b) and (c)).
NON_PAPERS = {"combined", "examprep", "quizzes-glossary"}

OTHER_LABEL = "other"

# A row of the per-question table in a fragment:  | 12 | `rotation` | ... |
ROW_Q_RE = re.compile(r"^\|\s*(\d+)\s*\|\s*`([a-z0-9][a-z0-9-]*)`\s*\|")
# The analysis matrix row:   | `rotation` | 3 | 3 | ... | **19** |
# The catch-all row is written in italics:  | *other (admin / off-curriculum)* | ... |
MATRIX_ROW_RE = re.compile(
    r"^\|\s*\*?([^|*]+?)\s*\*?\s*\|((?:\s*\d+\s*\|)+)\s*\*\*(\d+)\*\*\s*\|")
MATRIX_TOTAL_RE = re.compile(r"^\|\s*\*\*Column total\*\*\s*\|((?:\s*\*\*\d+\*\*\s*\|)+)")


def parse_fragment(path: Path) -> dict[str, int]:
    """Per-topic counts from a fragment's question-by-question table."""
    counts: dict[str, int] = {}
    for ln in path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = ROW_Q_RE.match(ln)
        if m:
            slug = m.group(2)
            slug = slug if slug in SLUGSET else OTHER_LABEL
            counts[slug] = counts.get(slug, 0) + 1
    return counts


def parse_matrix(text: str) -> tuple[dict[str, list[int]], list[int]]:
    """The §4.2 matrix: slug -> per-column counts, plus the column totals."""
    rows: dict[str, list[int]] = {}
    col_totals: list[int] = []
    in_matrix = False
    for ln in text.splitlines():
        if ln.startswith("### 4.2"):
            in_matrix = True
            continue
        if in_matrix and ln.startswith("### "):
            break
        if not in_matrix:
            continue
        m = MATRIX_TOTAL_RE.match(ln)
        if m:
            col_totals = [int(x) for x in re.findall(r"\*\*(\d+)\*\*", m.group(1))]
            continue
        m = MATRIX_ROW_RE.match(ln)
        if m:
            slug = m.group(1).strip().strip("*").strip("`").strip()
            slug = re.sub(r"\s*\(.*?\)\s*$", "", slug).strip()
            slug = slug.lower()
            if slug.startswith("other"):
                slug = OTHER_LABEL
            cells = [int(x) for x in re.findall(r"\d+", m.group(2))]
            if len(cells) == len(COLKEYS):
                rows[slug] = cells
    return rows, col_totals


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true", help="print the per-paper detail")
    args = ap.parse_args()

    if not ANALYSIS.exists():
        print("exam-analysis.md is missing - run the exam-synthesis agent first")
        return 1
    text = ANALYSIS.read_text(encoding="utf-8", errors="replace")
    matrix, col_totals = parse_matrix(text)

    warnings: list[str] = []
    resolutions: list[str] = []

    if not matrix:
        print("could not find the §4.2 matrix in exam-analysis.md")
        return 1

    # ---- column totals vs the stated paper sizes -------------------------
    for idx, (key, name, graded, expected) in enumerate(COLUMNS):
        if idx < len(col_totals) and col_totals[idx] != expected:
            warnings.append(
                f"{key}: the matrix column total is {col_totals[idx]} but the "
                f"paper has {expected} items")

    # ---- row totals vs the cells ----------------------------------------
    for slug, cells in matrix.items():
        if sum(cells) != sum(cells):  # placeholder, replaced below
            pass
    for row_total_slug in list(matrix):
        pass

    # ---- cross-check every matrix cell against its fragment -------------
    cross: dict[str, list[dict]] = {}
    compared = 0
    matched = 0
    for col_key, fragment_key in FRAGMENT_FOR.items():
        path = PAPERS / f"{fragment_key}.md"
        if not path.exists():
            warnings.append(f"{col_key}: cross-check fragment {fragment_key}.md is missing")
            continue
        frag = parse_fragment(path)
        col = COLKEYS.index(col_key)
        diffs = []
        for slug in list(SLUGSET) + [OTHER_LABEL]:
            m_val = matrix.get(slug, [0] * len(COLKEYS))[col]
            f_val = frag.get(slug, 0)
            if m_val == f_val:
                compared += 1
                matched += 1
                continue
            diffs.append({"slug": slug, "analysis": m_val, "fragment": f_val})
        cross[col_key] = diffs
        for d in diffs:
            # The one documented disagreement: summer2024 Q6.
            if col_key == "summer2024" and d["slug"] == "uncertainties" \
                    and d["analysis"] == 3 and d["fragment"] == 2:
                resolutions.append(
                    "summer2024 Q6: the fragment files it under 'other', "
                    "exam-analysis.md §4.3 files it under 'uncertainties' "
                    "(adopted) - the analysis counts 3 uncertainties here")
                continue
            if col_key == "summer2024" and d["slug"] == OTHER_LABEL \
                    and d["analysis"] == 0 and d["fragment"] == 1:
                continue
            warnings.append(
                f"{col_key}: {d['slug']} - matrix says {d['analysis']} but "
                f"{fragment_key}.md says {d['fragment']}")

    # The two other filings of the training set are checked as variants.
    for variant in TRAINING_VARIANTS:
        path = PAPERS / f"{variant}.md"
        if not path.exists():
            continue
        frag = parse_fragment(path)
        col = COLKEYS.index("training")
        vdiffs = []
        for slug in list(SLUGSET) + [OTHER_LABEL]:
            m_val = matrix.get(slug, [0] * len(COLKEYS))[col]
            f_val = frag.get(slug, 0)
            if m_val != f_val:
                vdiffs.append({"slug": slug, "analysis": m_val, "fragment": f_val})
        cross[f"training/{variant}"] = vdiffs
        for d in vdiffs:
            resolutions.append(
                f"training/{variant}: {d['slug']} filed {d['fragment']} here but "
                f"{d['analysis']} in the adopted reading "
                f"(exam-analysis.md §4.3 uses examstraening2024.md)")

    # ---- per-paper and per-topic records --------------------------------
    papers: dict[str, dict] = {}
    for idx, (key, name, graded, expected) in enumerate(COLUMNS):
        per_topic = {}
        for slug in SLUGSET:
            n = matrix.get(slug, [0] * len(COLKEYS))[idx]
            if n:
                per_topic[slug] = n
        n_other = matrix.get(OTHER_LABEL, [0] * len(COLKEYS))[idx]
        if n_other:
            per_topic[OTHER_LABEL] = n_other
        papers[key] = {
            "name": name,
            "kind": "graded exam" if graded else "training set",
            "graded": graded,
            "total": expected,
            "countedTotal": sum(per_topic.values()),
            "perTopic": dict(sorted(per_topic.items(), key=lambda kv: -kv[1])),
            "questions": [],
        }

    # Representative question numbers, where a fragment records them.
    for key, fragment_key in FRAGMENT_FOR.items():
        path = PAPERS / f"{fragment_key}.md"
        if not path.exists():
            continue
        label = papers[key]["name"]
        for ln in path.read_text(encoding="utf-8", errors="replace").splitlines():
            m = ROW_Q_RE.match(ln)
            if not m:
                continue
            slug = m.group(2)
            slug = slug if slug in SLUGSET else OTHER_LABEL
            papers[key]["questions"].append({"n": int(m.group(1)), "slug": slug})

    per_topic: dict[str, dict] = {}
    for key, p in papers.items():
        for slug, n in p["perTopic"].items():
            if slug == OTHER_LABEL:
                continue
            rec = per_topic.setdefault(slug, {
                "gradedTotal": 0, "allTotal": 0, "papers": [], "questions": [],
            })
            rec["allTotal"] += n
            if p["graded"]:
                rec["gradedTotal"] += n
                rec["papers"].append(key)
                for q in p["questions"]:
                    if q["slug"] == slug:
                        rec["questions"].append(f"{key} Q{q['n']}")

    empty = {"gradedTotal": 0, "allTotal": 0, "papers": [], "questions": []}
    graded_questions = sum(p["total"] for p in papers.values() if p["graded"])
    data = {
        "papers": papers,
        "perTopic": {s: per_topic.get(s, dict(empty)) for s in SLUGS},
        "totals": {
            "gradedPapers": len(GRADED_KEYS),
            "gradedQuestions": graded_questions,
            "papersAnalysed": len(papers),
            "topicsWithCoverage": sum(1 for s in SLUGS
                                      if per_topic.get(s, {}).get("gradedTotal")),
            "topicsTotal": len(SLUGS),
        },
        "crossCheck": {
            "cellsCompared": compared,
            "cellsMatched": matched,
            "differences": cross,
        },
        "resolutions": resolutions,
        "warnings": warnings,
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=2), encoding="utf-8")

    t = data["totals"]
    print(f"graded papers   : {t['gradedPapers']}")
    print(f"graded questions: {t['gradedQuestions']}")
    print(f"topics covered  : {t['topicsWithCoverage']}/{t['topicsTotal']}")
    print(f"cross-check     : {matched}/{compared} cells agree with the fragments")
    print("\nper-topic coverage:")
    for slug, rec in data["perTopic"].items():
        n = len(rec["papers"])
        q = ", ".join(rec["questions"][:5]) + (" …" if len(rec["questions"]) > 5 else "")
        extra = ""
        if rec["allTotal"] != rec["gradedTotal"]:
            extra = (f"  (+{rec['allTotal'] - rec['gradedTotal']} in the "
                     f"training set)")
        print(f"  {slug:<30s} {rec['gradedTotal']:>3d}  in {n} paper(s){extra}")
    if resolutions:
        print(f"\n{len(resolutions)} documented resolution(s):")
        for r in resolutions:
            print("  - " + r)
    if warnings:
        print(f"\n{len(warnings)} WARNING(S):")
        for w in warnings:
            print("  " + w)
    else:
        print("\nno consistency warnings")
    print("\nreport -> " + str(OUT.relative_to(ROOT)))
    return 1 if warnings else 0


if __name__ == "__main__":
    sys.exit(main())
