# Global verification — resolution record

Companion to `project/docs/verify/dtu-10060-physics-pg.md`.

The report named above is the **raw output of the global verifier agent**: a
point-in-time reading of the site with `verdict: FAIL` and ten findings.  It is
regenerated from the workflow transcript by
`project/tools/collect_verify_findings.py`, so any annotation written *into* it
would be overwritten on the next refresh.  This file is the durable record of
what was done about each finding.

Every finding below was re-measured against the files on disk on 2026-12-14.
Each entry cites the line that now carries the corrected text.

---

## Re-verification summary

| # | Severity | Subject | Status |
|---|----------|---------|--------|
| 1 | MAJOR | `sources-magnetic-field` printed the inverted answer `I = 2Bl/mg` | RESOLVED |
| 2 | MINOR | `magnetic-fields-forces` labelled a current as a force | RESOLVED |
| 3 | MAJOR | `heat-pumps` carried the stale "14–15 items" exam rule | RESOLVED |
| 4 | MAJOR | `CURRICULUM.md` header carried the stale exam rule | RESOLVED |
| 5 | MINOR | `exam-analysis.md` §2.3 and §11 row 9 still claimed the summaries were stale | RESOLVED |
| 6 | MINOR | Homepage and `collisions` said the unpenalised regime starts "from Summer 2025 on" | RESOLVED |
| 7 | MINOR | `thermodynamics` counted against a nine-paper corpus | RESOLVED |
| 8 | MINOR | `electric-potential-currents` counted against a nine-paper corpus | RESOLVED |
| 9 | MINOR | `electromagnetic-induction` badge said "5 questions in 3 papers" and cited the wrong document | RESOLVED |
| 10 | NIT | The two COP symbol sets were not cross-referenced between the two pages | RESOLVED |

---

## 1. The December 2024 answer was printed as its own inverse — RESOLVED

`project/web/topics/sources-magnetic-field/index.html`

* line 2021 — `official answer <strong>B) \(I = 2mg/(Bl)\)</strong>; the
  balance is $F = BIl = 2mg$, because the lower pulley carries two strands`
* line 4401 — the `DEC2024-Q24` exercise row now reads
  `<strong>B)</strong> $I = 2mg/(Bl)$`

The inverted distractor `2Bl/mg` (units of A⁻¹) appears nowhere on the page
as an answer.  The balance is now stated on the page, not merely the result.

## 2. A current was labelled as a force — RESOLVED

`project/web/topics/magnetic-fields-forces/index.html`

* line 2037 — the Category 5.4 "Hard" row now reads
  `<strong>B</strong> — $I = 2mg/(Bl)$; the lower pulley carries two strands,
  so the magnetic force $F = BIl$ must balance $2mg$`
* line 2027 — the worked answer reads `official answer <strong>B:
  $2mg/(Bl)$</strong>`
* line 2957 — the `DEC2024-Q24` exercise row agrees

The quantity being solved for is the current; the force is the term in the
balance.

## 3. The stale "14–15 items" exam rule on `heat-pumps` — RESOLVED

`project/web/topics/heat-pumps/index.html`, lines 222–233 (the "Exam
relevance" callout) now read:

> the item count varies from 14 to 26 across the eight graded sittings – 15,
> 15, 19, 18, 14, 15, 26 and 24; 2 h for the two summer sittings and 4 h
> otherwise; negative marking and a neutral "Do not know" option only up to and
> including Summer 2024, while Summer 2025, December 2024 and December 2025 are
> unpenalised, carry no "Do not know" option and include multiple-answer items

The callout also names its denominator explicitly: the eight graded sittings
"May 2017, August 2017, May 2019, May 2020, Summer 2024, Summer 2025,
December 2024 and December 2025, plus the training set".

## 4. The stale exam rule in the `CURRICULUM.md` header — RESOLVED

`project/docs/CURRICULUM.md`, lines 4–10, now read:

> Exam format: multiple-choice questions covering the whole course — 14 to 26
> items depending on the paper, 2 h for the two summer sittings and 4 h for
> every other graded sitting. The papers up to and including Summer 2024
> penalise wrong answers and give every item a neutral "Do not know" option;
> Summer 2025, December 2024 and December 2025 do not penalise wrong answers and
> carry no "Do not know" option, though a partially correct combination of
> options can score positively. Authority: project/docs/exams/exam-analysis.md
> §2.2.

## 5. `exam-analysis.md` still claimed its own summaries were stale — RESOLVED

`project/docs/exams/exam-analysis.md`

* §2.3, lines 222–229 — the passage now reads that the summary *was* stale,
  that "**All three summaries have since been corrected** — `CONVENTIONS.md` §3
  now gives 'The item count varies from 14 to 26 across the eight graded
  sittings' and the full regime change, `CURRICULUM.md` §4 repeats the
  corrected rule and notes that the old description 'was corrected in
  `project/docs/CONVENTIONS.md` §3', and the `CURRICULUM.md` header now states
  the same rule. §2.2 of this document is the authority."
* §11, row 9 (line 880) — the "Course's own summaries of the format" row is
  marked **RESOLVED.** and records that "Dec 2024 has 26 items and Dec 2025 has
  24, neither with negative marking. All three summaries now carry the
  corrected rule …".

The row that was still outstanding — the `CURRICULUM.md` header — is closed by
finding 4 above.

## 6. "From Summer 2025 on" left December 2024 unclassified — RESOLVED

* `project/web/index.html`, line 118 — "The papers up to and including Summer
  2024 penalise wrong answers and offer a neutral 'Do not know'; Summer 2025,
  December 2024 and December 2025 do not penalise wrong answers …"
* `project/web/topics/collisions/index.html`, line 223 — "…in Summer 2025,
  December 2024 and December 2025 there is no penalty for a wrong answer and no
  'Do not know' option at all"

The homepage no longer contradicts its own `#exams` callout.

## 7. `thermodynamics` counted against a nine-paper corpus — RESOLVED

`project/web/topics/thermodynamics/index.html`, line 88 — the badge now reads
**"Exams: 24 questions in 6 papers (+5 in the training set)"**.  The 30/168/171
figures are gone from the public text.

## 8. `electric-potential-currents` counted against a nine-paper corpus — RESOLVED

`project/web/topics/electric-potential-currents/index.html`, line 84 — the
badge now reads **"Exams: 2 questions in 2 papers"**.

## 9. The `electromagnetic-induction` badge and its justification — RESOLVED

`project/web/topics/electromagnetic-induction/index.html`

* line 79 — the badge now reads **"Exams: 3 questions in 2 papers"**, matching
  `exam-analysis.md` §4.2 (Dec 2024 Q26, Dec 2025 Q23–Q24).
* The parenthetical that used to mis-describe
  `project/docs/exams/exams-2024-2025.md` now states the correct reason: that
  file covers **only the two summer papers** of May and June 2025 and lists
  `electromagnetic-induction` among the topics with no direct evidence in
  them, so it contains no December induction item to tag at all; the December
  2024 and December 2025 induction questions are tagged in the per-paper
  fragments under `project/docs/exams/papers/`.  The June 2025 course-10062
  paper is still cited *by course number* where it illustrates an idea, but it
  is excluded from every corpus total on the site.

## 10. The two COP symbol sets were not cross-referenced — RESOLVED

Both pages now carry a **Notation** paragraph naming the other page's symbols,
and the two paragraphs are mutual.

* `project/web/topics/thermodynamics/index.html`, lines 946–956 — "this page
  writes the two coefficients of performance as $K_{\text{ref}}$ (refrigerator)
  and $K_{\text{HP}}$ (heat pump). The heat-pumps topic writes the same two
  quantities as $K_R$ and $K_P$, so $K_{\text{ref}} = K_R$ and
  $K_{\text{HP}} = K_P$ — same physics, different letters. The Carnot-limit
  pair is written $K_{\text{ref},C} = T_c/(T_h-T_c)$ and
  $K_{\text{HP},C} = T_h/(T_h-T_c)$ here and $K_{R,C}$ and $K_{P,C}$ there."
* `project/web/topics/heat-pumps/index.html`, lines 483–491 — the mirror
  image: "$K_R = K_{\text{ref}}$ and $K_P = K_{\text{HP}}$ … $K_{R,C} =
  T_c/(T_h-T_c)$ and $K_{P,C} = T_h/(T_h-T_c)$ here and $K_{\text{ref},C}$ and
  $K_{\text{HP},C}$ there."

Each paragraph links to the other page.

---

## What was deliberately *not* changed

The June 2025 course-10062 paper remains a **different course** and is
excluded from every corpus total on the site (see `exam-analysis.md` §3.2 and
§11 row 20).  Finding 7–9 were closed by moving the public pages *onto* the
canonical eight-sitting corpus, not by widening that corpus.  "Summer 2025"
always means the course-10060 paper.

## Re-run of the deterministic gates after the repairs

| Gate | Result |
|------|--------|
| `project/tools/check_links.py` | 25 pages, 0 errors, 0 warnings |
| `node project/tools/calc_harness.js` on all 21 topic pages | 105/105 calculators evaluate, 0 `failedCalculators`, 0 `pageErrors` |
| `node project/tools/test_physics_js.js` | 37 passed, 0 failed |
| `project/tools/check_status_labels.py` | 427 equation cards, 0 without a status label |
| `project/tools/build_exercise_data.py` + `check_exercise_index.py` | 525 page rows, 525 JSON records, 0 differences |

These gates are wired into `project/tools/final_pass.py`, so a regression
cannot pass silently.
