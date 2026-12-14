#!/usr/bin/env python3
"""Close the live global defects found by the completeness review (P2, P6, P7, P8).

WHY A SCRIPT AND NOT A HAND EDIT
--------------------------------
Every replacement below is a *number or a formula* on a student-facing page, and
every one of them is checked against a source that is fixed and auditable:

  * the December 2024 paper text (project/extracted/text/..._202412_Exam_pdf.txt)
    prints Question 24's options as

        A) I = mg/(Bl)      B) I = 2mg/(Bl)     C) I = mg/(2Bl)
        D) I = mg/(Bl^2)    E) I = mg/(2Bl^2)   F) I = 2mg/B

    and the official key (..._202412_Answers_pdf.txt) reads "Question 24.   B".
    So the current `I = 2Bl/mg` is option C's reciprocal, printed as if it were
    the key, and `2mg/(Bl)` is the answer.

  * the corpus sizes come from project/docs/exams/exam-analysis.md section 3.3:
    146 graded items, 144 graded physics questions, +20 training questions,
    164 distinct physics questions, 166 items including administrative ones.
    The per-topic tallies come from its section 4.1: thermodynamics 29
    (24 graded + 5 training), electromagnetic-induction 3 in 2 papers,
    electric-potential-currents 2 in 2 papers.

  * the June 2025 course-10062 paper belongs to a different course and is
    excluded from every corpus total, so a per-topic statistic must never
    include it.

Each edit is guarded: the old text must occur EXACTLY ONCE in the file, and the
script aborts (writing nothing) if any guard fails.  Every file is written once,
atomically, with os.replace().

Run with:
    .venv/bin/python -I project/tools/fix_global_defects.py
    .venv/bin/python -I project/tools/fix_global_defects.py --dry-run
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

WEB = "project/web/topics"
DOCS = "project/docs/topics"

# (path, label, old, new)
EDITS: list[tuple[str, str, str, str]] = [
    # ---------------------------------------------------------------- P2 ----
    # sources-magnetic-field page: the December 2024 Q24 answer was its own
    # inverse.  Two places on the page print it.
    (
        f"{WEB}/sources-magnetic-field/index.html",
        "P2 sources-magnetic-field: official-answer sentence",
        "official answer <strong>B) \\(I = 2Bl/mg\\)</strong>",
        "official answer <strong>B) \\(I = 2mg/(Bl)\\)</strong>; the balance is "
        "$F = BIl = 2mg$, because the lower pulley carries two strands",
    ),
    (
        f"{WEB}/sources-magnetic-field/index.html",
        "P2 sources-magnetic-field: worked-examples table row",
        "<strong>B)</strong> $I = 2Bl/mg$",
        "<strong>B)</strong> $I = 2mg/(Bl)$",
    ),
    (
        f"{DOCS}/sources-magnetic-field.md",
        "P2 sources-magnetic-field brief: exam-relevance sentence",
        "official answer **B) $I = 2Bl/mg$**",
        "official answer **B) $I = 2mg/(Bl)$** (balance $BIl = 2mg$, because the "
        "lower pulley carries two strands)",
    ),
    (
        f"{DOCS}/sources-magnetic-field.md",
        "P2 sources-magnetic-field brief: exam table row",
        "**B** ($I = 2Bl/mg$)",
        "**B** ($I = 2mg/(Bl)$)",
    ),
    (
        "project/web/exercises/index.html",
        "P2 central exercise index: DEC2024-Q24 answer cell",
        "B ($I = 2Bl/mg$)",
        "B ($I = 2mg/(Bl)$)",
    ),
    # ---------------------------------------------------------------- P8 ----
    # magnetic-fields-forces: a current was labelled as a force.
    (
        f"{WEB}/magnetic-fields-forces/index.html",
        "P8 magnetic-fields-forces: worked-examples table row",
        "<strong>B</strong> — $F = 2mg/(Bl)$; the lower pulley carries two strands",
        "<strong>B</strong> — $I = 2mg/(Bl)$; the lower pulley carries two strands, "
        "so the magnetic force $F = BIl$ must balance $2mg$",
    ),
    # ---------------------------------------------------------------- P6 ----
    # electromagnetic-induction: the badge counted the excluded course-10062
    # paper, and the parenthetical made a false statement about the document it
    # cited.
    (
        f"{WEB}/electromagnetic-induction/index.html",
        "P6 electromagnetic-induction: exam badge",
        '<span class="badge badge-info">Exams: 5 questions in 3 papers '
        "(incl. the June 2025 course-10062 paper)</span>",
        '<span class="badge badge-info">Exams: 3 questions in 2 papers</span>',
    ),
    (
        f"{WEB}/electromagnetic-induction/index.html",
        "P6 electromagnetic-induction: exam table caption",
        "<caption>Induction questions counted in the course exam papers</caption>",
        "<caption>Induction questions per course exam paper (the two December "
        "sittings are counted in the canonical corpus; the course-10062 paper is "
        "cited but not counted)</caption>",
    ),
    (
        f"{WEB}/electromagnetic-induction/index.html",
        "P6 electromagnetic-induction: course-10062 table row",
        '<tr><td>June 2025, course 10062 version (2 Jun 2025)</td><td>25</td><td>2</td>',
        '<tr><td>June 2025, course 10062 version (2 Jun 2025)</td><td>25</td>'
        "<td>2 <em>(not counted)</em></td>",
    ),
    (
        f"{WEB}/electromagnetic-induction/index.html",
        "P6 electromagnetic-induction: exam-total paragraph",
        "<p><strong>Total: 5 induction questions across 3 of the course papers examined\n"
        "             (December 2024, December 2025 and the June 2025 course-10062 paper).</strong> No\n"
        "             frequency beyond this count is claimed. (The machine tagging in\n"
        "             <code>project/docs/exams/exams-2024-2025.md</code> files the December 2024 and\n"
        "             December 2025 induction questions under <code>sources-magnetic-field</code>; the\n"
        "             per-topic tally in <code>project/docs/exams/exam-analysis.md</code> counts them as\n"
        "             <code>electromagnetic-induction</code> — that tally reads 3 because its fragment set\n"
        "             has no June 2025 course-10062 paper; the two June 2025 questions are counted here\n"
        "             from the paper text and the official answer key. The counts above come from reading\n"
        "             the paper texts themselves, and the answers given here are checked against the\n"
        "             printed options.)</p>",
        "<p><strong>Total: 3 induction questions across 2 of the course papers examined\n"
        "             (December 2024 and December 2025), which is the canonical per-topic tally in\n"
        "             <code>project/docs/exams/exam-analysis.md</code> section 4.1 and the count carried\n"
        "             by the badge at the top of this page.</strong> No frequency beyond this count is\n"
        "             claimed. (<code>project/docs/exams/exams-2024-2025.md</code> covers <em>only the two\n"
        "             summer papers</em> of May and June 2025 and lists\n"
        "             <code>electromagnetic-induction</code> among the topics with no direct evidence in\n"
        "             them, so it contains no December induction item to tag at all; the December 2024 and\n"
        "             December 2025 induction questions are tagged\n"
        "             <code>electromagnetic-induction</code> in the per-paper fragments under\n"
        "             <code>project/docs/exams/papers/</code> and are counted as such in\n"
        "             <code>exam-analysis.md</code> section 4.1. The two June 2025 course-10062 questions in\n"
        "             the table above are cited for completeness only: that paper belongs to a different\n"
        "             course and is excluded from every corpus total on this site. The counts above come\n"
        "             from reading the paper texts themselves, and the answers given here are checked\n"
        "             against the printed options.)</p>",
    ),
    # ---------------------------------------------------------------- P7 ----
    # Two pages quoted a denominator that silently included the excluded
    # course-10062 paper.
    (
        f"{WEB}/thermodynamics/index.html",
        "P7 thermodynamics: exam-count paragraph",
        "<p>Across the nine full papers in the repository there are <strong>30 thermodynamics\n"
        "             questions out of the 168 physics questions in them (171 items in all, three of them\n"
        "             administrative language selectors), about 18 %</strong>. The canonical corpus of\n"
        "             <em>exam-analysis.md</em> covers the eight graded sittings plus the 20-question\n"
        "             training set and holds 164 distinct physics questions (166 items including\n"
        "             administrative ones), of which this topic accounts for 29 — 24 in the graded papers\n"
        "             and 5 in the training set; the June 2025 course-10062 paper has no row in that\n"
        "             analysis. The counts below were produced by reading every question in every paper,\n"
        "             not by keyword matching.</p>",
        "<p>In the canonical corpus of <em>exam-analysis.md</em> — the eight graded sittings plus the\n"
        "             20-question training set, 164 distinct physics questions in all (166 items including\n"
        "             administrative ones) — this topic accounts for <strong>29 questions: 24 in the eight\n"
        "             graded papers, 5 in the training set</strong>. In the graded papers that is 24 of the\n"
        "             144 physics questions (146 items in all, two of them administrative language\n"
        "             selectors), about 17 %. The June 2025 course-10062 paper belongs to a different\n"
        "             course and is deliberately excluded from those totals; its six thermodynamics items\n"
        "             are real exam material and are cited by course number where they are worked through\n"
        "             below, but they are not counted in any of the figures above. The counts below were\n"
        "             produced by reading every question in every paper, not by keyword matching.</p>",
    ),
    (
        f"{WEB}/thermodynamics/index.html",
        "P7 thermodynamics: exam table caption",
        "<caption>Thermodynamics questions per paper (all nine full papers in the "
        "repository; counts read from the papers themselves)</caption>",
        "<caption>Thermodynamics questions per paper (a census of the papers in the "
        "repository; the course-10062 row is cited but not counted in any corpus total "
        "— counts read from the papers themselves)</caption>",
    ),
    (
        f"{WEB}/thermodynamics/index.html",
        "P7 thermodynamics: course-10062 table row",
        '<tr><td>10062 exam</td><td>2 Jun 2025</td><td>4 h</td><td>25</td>'
        "<td><strong>6</strong></td>",
        '<tr><td>10062 exam</td><td>2 Jun 2025</td><td>4 h</td><td>25</td>'
        "<td><strong>6</strong> <em>(not counted)</em></td>",
    ),
    (
        f"{DOCS}/thermodynamics.md",
        "P7 thermodynamics brief: totals sentence",
        "**Totals over the eight full papers: 30 thermodynamics questions out of 156 "
        "questions (19 %).** Five further items in these papers (Aug 2017 Q15, Dec 2024 "
        "Q13 and Q17, Dec 2025 Q10 and Q14) are tagged `heat-pumps` in the authoritative "
        "per-paper fragments (`project/docs/exams/papers/`) and are counted under that "
        "topic instead, which is why the `thermodynamics` row of "
        "`project/docs/exams/exam-analysis.md` reads 29 for the seven papers it covers "
        "plus 5 for the training set.",
        "**Totals over the eight graded sittings: 24 thermodynamics questions out of the "
        "144 physics questions there (146 items in all, two of them administrative language "
        "selectors), about 17 %.** The table above is a census of eight *papers*, not of the "
        "eight graded sittings: it omits the 2-hour course-10060 summer test of 2 June 2025 "
        "(no thermodynamics item) and includes the 4-hour course-10062 paper of the same "
        "date, which belongs to a **different course** and is deliberately excluded from "
        "every corpus total in `project/docs/exams/exam-analysis.md` §3.3 — its six items "
        "are listed there as a census of what that paper contains, and are not counted in "
        "the total above. Five further items in the graded papers (Aug 2017 Q15, Dec 2024 "
        "Q13 and Q17, Dec 2025 Q10 and Q14) are tagged `heat-pumps` in the authoritative "
        "per-paper fragments (`project/docs/exams/papers/`) and are counted under that "
        "topic instead, which is why the `thermodynamics` row of "
        "`project/docs/exams/exam-analysis.md` §4.1 reads 29 — 24 in the graded papers plus "
        "5 in the training set.",
    ),
    (
        f"{WEB}/electric-potential-currents/index.html",
        "P7 electric-potential-currents: exam-count paragraph",
        "Counting it, the topic accounts for <strong>3 questions in 3 of the 9 graded\n"
        "             papers</strong> — 3 of the 168 physics questions in them (171 items in all, three of\n"
        "             them administrative language selectors), about 1.8 %. The corpus of\n"
        "             <em>exam-analysis.md</em> covers the eight graded sittings plus the 20-question\n"
        "             training set and holds 164 distinct physics questions (166 items including\n"
        "             administrative ones), of which this slug accounts for 2; the June 2025\n"
        "             course-10062 Q22 has no row in that analysis. The topic is",
        "In the canonical corpus of <em>exam-analysis.md</em> — the eight graded sittings plus the\n"
        "             20-question training set, 164 distinct physics questions in all (166 items including\n"
        "             administrative ones) — this slug accounts for <strong>2 questions, in 2 of the 8\n"
        "             graded papers</strong>: 2 of the 144 physics questions there (146 items in all, two of\n"
        "             them administrative language selectors), about 1.4 %, and none in the training set.\n"
        "             The June 2025 course-10062 Q22 belongs to a different course, has no row in that\n"
        "             analysis and is not counted in these totals; it is cited above as a boundary item.\n"
        "             The topic is",
    ),
    (
        f"{DOCS}/electric-potential-currents.md",
        "P7 electric-potential-currents brief: totals sentence",
        "**Total: 3 questions in 3 of the 9 graded papers, out of 171 questions "
        "(≈ 1.8 %).** The topic is therefore **not** absent from the exams — it appears once "
        "in each of the three most recent graded papers — but it is thin, and in the summer "
        "sittings it does not appear at all.",
        "**Total: 2 questions in 2 of the 8 graded papers — 2 of the 144 physics questions "
        "there (146 items in all, two of them administrative language selectors), about 1.4 %; "
        "and 0 in the training set.** The June 2025 course-10062 Q22, described above, belongs "
        "to a different course, is excluded from every corpus total in "
        "`project/docs/exams/exam-analysis.md` §3.3, and is not counted here. The topic is "
        "therefore **not** absent from the exams — it appears once in each of the two December "
        "papers, 2024 and 2025 — but it is thin, and in the summer sittings it does not appear "
        "at all.",
    ),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    # 1. check every guard first: nothing is written until every edit is known
    #    to match exactly once.
    staged: list[tuple[Path, str, str, str]] = []
    for rel, label, old, new in EDITS:
        path = ROOT / rel
        if not path.exists():
            print("ABORT  %-56s file missing: %s" % (label, rel))
            return 1
        text = path.read_text(encoding="utf-8")
        n = text.count(old)
        if n != 1:
            print("ABORT  %-56s expected 1 match, found %d in %s" % (label, n, rel))
            print("       old text: %r" % (old[:160],))
            return 1
        staged.append((path, label, old, new))

    # 2. apply, one file at a time, atomically.
    by_file: dict[Path, list[tuple[str, str, str]]] = {}
    for path, label, old, new in staged:
        by_file.setdefault(path, []).append((label, old, new))

    for path, edits in by_file.items():
        text = path.read_text(encoding="utf-8")
        for label, old, new in edits:
            assert text.count(old) == 1, label
            text = text.replace(old, new, 1)
        rel = path.relative_to(ROOT)
        if args.dry_run:
            print("dry    %-56s %s" % ("(ok)", rel))
        else:
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(text, encoding="utf-8")
            os.replace(tmp, path)
            print("fixed  %-56s %s" % (rel, path.name))
        for label, _, _ in edits:
            print("         - %s" % label)

    print("\n%d edit(s) %s" % (len(staged), "checked" if args.dry_run else "applied"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
