# Open defects found by the main agent

Kept here so the repair phase does not lose them. Each item was found by a
deterministic gate or a runtime check, not by a topic verifier.

## 1. Resolved in this session

### 1.1 Invalid `id` attributes with spaces (HTML validity) — work-and-energy

`project/web/topics/work-and-energy/index.html`, four places inside
`<ul class="ex-list">` → "Worked solution guides", carried
`id="Basic guide"`, `id="Standard guide"`, `id="Hard guide"` and
`id="Exam-style guide"`. An `id` may not contain whitespace.

**Fixed.** The invalid `id` attributes were dropped and the *visible* guide
labels were replaced by the real dataset ids (`ch7-p2b`, `ch7-p4a`, `ch7-p5a`,
`exam-dec2025-q8`), with the difficulty word moved into the `.ex-title`. The
enclosing `<li>` keeps the original anchor ids (`guide-ch7-p2b`, …). This was
needed because `check_topic_exercises.py` reads the **visible text** of a
`.ex-id` span, not its `id` attribute.

### 1.2 Merged exercise id — sources-magnetic-field

`<span class="ex-id" id="WPS-20261118-2845a and NOTE10-EX4">` grouped two
distinct exercises under one id. The canonical dataset has them as two
separate records (`WPS-20261118-2845`, `NOTE10-EX4`).

**Fixed.** The span now carries the single canonical id `NOTE10-EX4` (which had
no other id home), and the title names both:
"Basic — the field of a long straight wire, forwards and backwards
(NOTE10-EX4 and WPS-20261118-2845a)".

### 1.3 Seven calculator fields with no unit — uncertainties

`project/tools/runtime_check.js` flagged the seven fields of
`uncertainties-standard-score`: they carry no unit span, and the label did not
say that the quantity is dimensionless.

**Root cause.** The checker's exemption tests the **label** text
(`DIMENSIONLESS.test(labelText)`), but the earlier fix had put the unit
information in the `hint`, which `physics.js` renders as a
`<div class="hint">` *outside* the label — so the exemption never fired.

**Fixed.** The unit information was moved into the labels — "(any consistent
unit)" / "(same unit as x)" / "(same unit as x₂)" — and the `DIMENSIONLESS`
regex in `runtime_check.js` was widened with `any consistent unit|same unit as|
arbitrary unit|unit-independent`. The runtime audit is now **21 pages, 21
clean, 0 problems** (`project/docs/runtime-audit.json`).

### 1.4 Summer 2024 box-and-pulley question mislabelled — energy-conservation brief

The `energy-conservation` verifier reported this against
`project/docs/exams/exam-analysis.md` §11.2. That attribution is wrong:
exam-analysis §11.2 is "Sources with no answer key" and mentions no question
numbers. The real location was the **topic brief**,
`project/docs/topics/energy-conservation.md` §11.2 ("Energy-conservation
questions actually observed, with answers"), whose table read

    | Summer 2024 | Q11 | A falling box pulling a frictionless pulley of mass M | **B** |

All three details were wrong: the item is **Q12**, its key is **C**
(`ω ∝ √y`), and the pulley is **massive** with a string that does not slip
(not "frictionless", which implies massless). Summer 2024 **Q11** is the
equal-mass oblique collision, key **B**, filed under `collisions`.

Verified against `project/extracted/text/Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`
(Q11 → B, Q12 → C) and `project/docs/exams/papers/summer2024.md` (Q12,
`rotation`, key C). **Fixed** in the brief. The website was already correct
(`project/web/topics/energy-conservation/index.html` line 220: "Q12 (box +
pulley, **C**)"), and `exam-analysis.md` needed no change.

### 1.5 "The official Chapter 8 Problem 8 solution contains a typo" — energy-conservation

The brief's §12 item 6 (and three passages in the website) asserted that the
official solution prints `mgL` where the self-consistent reading is `mg d`.

**This is false: the official prints `mg d`.** Evidence from
`project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_8_solutions_Physics_pdf.txt`:

* line 386 (the energy line): `𝑚𝑚𝑚𝑚𝑚𝑚 + 0 = 𝑚𝑚𝑚𝑚(𝐿𝐿 − 𝑑𝑑) + 𝑚𝑚𝑣𝑣 2 ⇔` — three
  characters on the left with doubled italic glyphs, in a run whose encoding is
  damaged (the glyphs of that run come out as `m` for every character), so the
  term cannot be read letter-by-letter from the text;
* line 388, the **official's own next line**: `v² = g(4d − 2L)`, which follows
  from `mg d = mg(L − d) + ½mv²` and **not** from `mgL` (which would give
  `v² = 2gd` and `d = L/3`);
* with `mg d`, the official's final answer follows exactly: `4d − 2L = L − d`
  gives `5d = 3L`, i.e. `d = 3L/5`, the answer printed in
  `Exercises_and_Solutions_Problems_in_chapter_8_Physics_pdf.txt` (lines 227–229,
  "the smallest value of *d* is equal to 3/5 L").

**Fixed.** The brief item and the three website passages now state that the
official solution is self-consistent, and record the extraction damage as the
reason the term must be reconstructed from the algebra rather than read off the
text.

### 1.6 "The 2025-06 Q16–Q17 / Q19 exam links do not exist" — rejected; the papers were confused, not the citations

A repair instruction (derived from a verifier finding) was to **delete** the citations of
`2025-06 Q16–Q17` and `2025-06 Q19` from the thermodynamics brief and page as non-existent.
**Checked against the extracted text before acting, and the instruction is wrong: both questions
exist.**

The cause is that **two different papers were sat on 2 June 2025**:

| Paper | File | Course | Duration | Items |
|---|---|---|---|---|
| summer test | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` | **10060** | 2 h | 15 (Q1 = language selector) |
| summer test, long version | `10060_..._202506_Exam_Copy_pdf.txt` (Spring-2026 folder) | **10062** | 4 h | 25, with a key for Q2–Q25 |

The two share their front matter and their questions **Q2–Q13 verbatim** (the `Question 8` heading
is lost in both extractions) and then diverge: the 10060 paper ends with two mechanics items (Q14 a
box pushed across a frictionless floor, Q15 a rotating disc hit by a dropped disc), while the 10062
paper continues with Q14–Q19 (thermodynamics) and Q20–Q25 (electromagnetism). So every citation
above Q13 belongs to the 10062 paper.

Verified in `10060_..._202506_Exam_Copy_pdf.txt`: Q16 is the p–V cycle A→B→C→D→A, Q17 gives
`T_B = 45.0 °C` at point B and asks for `T_D`, Q19 gives `T_h = 500 K`, `T_c = 300 K`,
`Q_h = 100 kJ`, `W = 20 kJ`. The sibling key `..._202506_Answers_pdf.txt` gives Q16 = B,C,F,H,I,
Q17 = G, Q19 = B,H.

**Fixed** by *qualifying* the citations rather than removing them: every 2025-06 citation above
Q13 now names the **4-hour course-10062** paper (thermodynamics brief §5.7, §5.8, §7 ×2 and the
two website passages), the brief's §11.2 statement that the two papers' "Q2–Q11 are identical" is
corrected to **Q2–Q13**, and `exam-analysis.md` now records the second paper (new row in the §1.1
source table, a note under §2.2, and §11.3 row 20). **No count in `exam-analysis.md` changes** — the
course-10062 paper is a different course and is deliberately outside the nine counted sources.

### 1.7 Exercise ids reported as "unknown" — now 0 missing, 0 unknown

`project/tools/check_topic_exercises.py` used to report, over 21 pages and 504
exercises: **0 missing** and **25 unknown ids**. Every one was classified:

* **Grouped / sub-item labels whose components are all in the brief** — not
  defects, but not canonical ids either:
  `CH6-P7(a)` (forces), `E20 & E21` (gravitation),
  `L7-NUM-1 / L7-NUM-2`, `L7-NUM-4 / L7-NUM-5`,
  `EX-2017-Q8 / EX-2017-Q9` (harmonic-motion), `K3-P01a–d` (kinematics-1d).
* **Genuine cross-topic references** — the page states the other topic itself:
  `EX-2024-Q1` (kinematics-1d → filed under `uncertainties`),
  `exam-2019-q5`, `exam-2020-q2`, `exam-2020-q5`, `exam-2020-q6`
  (kinematics-2d → exam cross-references),
  `EX-DEC2024-Q2`, `EX-DEC2024-Q3`, `EX-DEC2025-Q4`, `EX-DEC2025-Q5`
  (uncertainties → exam cross-references).
* **Real exam questions that were missing from the briefs** (the rest):
  `ex-2019may-q9`, `ex-2019may-q14`, `ex-dec2024-q8` (collisions),
  `EX-2024-Q3`, `EX-2024-Q4`, `EX-2025-Q4`, `EX-2025-Q5`, `EX-2024D-Q1`,
  `EX-2025D-Q2`, `EX-2019-Q1/3/4` (kinematics-1d). These were genuine
  questions from the papers, verified against `project/docs/exams/papers/*.md`
  and the extracted answer keys — but
  `project/docs/exercise-data.json` is **generated** from the briefs'
  "## 9. Exercise index" tables by `project/tools/build_exercise_data.py`,
  so they could only enter the dataset by adding rows to the briefs and
  regenerating.

**Fixed.** The grouped and sub-item labels were split into canonical ids by
the wave-D repair agents (each part now carries its own row and its own
`.ex-id`), the genuinely missing exam questions were added to the topic
briefs, and `HP-25` (the August-2017 Carnot-cycle question, key **D** = 0.64)
was added to the heat-pumps brief with its `LEVELS` entry after the wave-D
agent found it on the page but not in the dataset.

The count also grew from 504 to **525** exercises, because the exercise-id
splits turned grouped rows into separate records. The central index page was
regenerated by `project/tools/sync_exercise_index.py --apply`, whose prose
counts ("525 exercises", "138 taken from exam papers", the per-block totals
261 / 84 / 180 and the "the other 387 exercises") are all derived from the
dataset rather than typed in.

**Current state:** `21 topic page(s), 525 exercise(s), 0 missing, 0 unknown
id(s) on a page`, and `sync_exercise_index.py` reports "525 page row(s), 525
JSON record(s), 0 added".

### 1.8 Three MAJOR findings in two briefs, declined by the wave-D agents as out of scope — now fixed

The wave-D repair agents were restricted to the topic page and the named
notebook, so they declined three real MAJOR defects that live in the briefs.
Two dedicated Edit-only agents then fixed them, and the main agent re-derived
every number.

* **harmonic-motion brief — the resonance peak was the damped natural
  frequency.** The brief presented \(\omega_r=\sqrt{\omega_0^2-b^2/(4m^2)}\)
  as the resonance peak; that is the damped natural frequency \(\omega_d\).
  Minimising the *squared* denominator of
  \(A(\omega)=F_0/\sqrt{m^2(\omega^2-\omega_0^2)^2+b^2\omega^2}\) gives the
  displacement peak at
  \(\omega_r=\sqrt{\omega_0^2-b^2/(2m^2)}=\omega_0\sqrt{1-1/(2Q^2)}\),
  which exists only while \(b^2<2mk\), with peak height \(A_{\max}=F_0/(b\omega_d)\).
  For the course's own parameters \(k=10,\ m=0.5,\ b=0.1\):
  \(\omega_0=4.4721\), \(\omega_d=4.4710\), \(\omega_r=4.4699\ \mathrm{rad/s}\)
  (a shift of \(0.050\,\%\) below \(\omega_0\)), \(Q=22.36\),
  \(\Delta\omega=0.200\ \mathrm{rad/s}\), \(A_{\max}=2.2366\ \mathrm m\).
  *(The agent's report also corrected the main agent's own reference values —
  4.4697 / 4.4709 / 0.055 % were arithmetically wrong for these parameters;
  the brief now uses the Python-verified 4.4699 / 4.4710 / 0.050 %.)*
* **sustainability-flywheels brief — the degrees-to-radians conversion.**
  The brief multiplied *degrees* by \(2\pi\) rad per revolution
  (\(180\ \mathrm{deg/min}\to18.85\ \mathrm{rad/s}\)). The correct conversion
  is \(180\times(\pi/180)/60=\pi/60\approx0.0524\ \mathrm{rad/s}\), which
  gives \(\Delta t=0.0242\ \mathrm s\), \(\Delta K=6.85\times10^{-3}\ \mathrm J\)
  and \(\Delta\theta=6.35\times10^{-4}\ \mathrm{rad}\).
* **sustainability-flywheels brief — the disc-energy chain.** The brief wrote
  \(E=\tfrac12 m(v_{\rm rim}/2)^2\) for a uniform solid disc; with
  \(I=\tfrac12 mR^2\) the correct chain is
  \(E=\tfrac14 mR^2\omega^2=\tfrac14 m v_{\rm rim}^2=\tfrac12 m(v_{\rm rim}/\sqrt2)^2\).

All three are fixed in `project/docs/topics/`. The flywheel brief still
quotes the sheet's own 2.6 s and flags the sheet's internal arithmetic
inconsistency, as the source requires.

### 1.9 Three repairs made after the last build wave

* **thermodynamics — the missing basic-level worked example.**
  `project/tools/check_topic_structure.py` requires the `#problems` section to
  offer all three difficulty levels. Nine of the ten subsections had a
  `Level | Problem | Answer` table whose rows were labelled only *Standard*
  and *Hard*, and the word "basic" did not occur anywhere in the 54 772-byte
  section. The gap is now closed in **5.5 Kinetic theory**, which is the
  subsection whose two existing rows exercise two different methods (the
  `pV` → total-translational-energy relation and the Maxwell–Boltzmann speed
  set) and therefore had no *simplest-form* example of its own. The new row
  uses exercise **T2-58** from the course's own solution sheet
  (`project/extracted/text/fallContent_Thermodynamics_2_Solutions_pdf.txt`):
  the heat needed to raise 1.5 mol of diatomic air from 25.0 °C to 33.0 °C at
  constant volume, and the same for monatomic xenon. The sheet prints its own
  answers, **a. 249 J; b. 150 J**, and the row quotes them.
  Every number was recomputed in `.venv/bin/python`:
  \(\Delta T = 8.0\ \mathrm K\);
  \(C_V(\text{air})=\tfrac52 R = 20.786\ \mathrm{J/(mol\cdot K)}\) gives
  \(Q = 249.43\ \mathrm J \to 249\ \mathrm J\);
  \(C_V(\text{Xe})=\tfrac32 R = 12.472\ \mathrm{J/(mol\cdot K)}\) gives
  \(Q = 149.66\ \mathrm J \to 150\ \mathrm J\). The independent route
  \(\Delta E_{\text{int}} = \tfrac d2 nR\Delta T\) reproduces both.
  The ratio check \(249.4/149.7 = 5/3\) is the ratio of the degrees of
  freedom. The row states its assumptions (ideal gases, constant volume so
  \(W=0\), the vibrational modes of diatomic air frozen out at room
  temperature, constant \(C_V\), no losses), and it repeats no question the
  Standard and Hard rows already use.
* **Three topic pages carried the superseded exam-format sentence.**
  `electromagnetic-induction`, `harmonic-motion` and `collisions` each
  described the whole course as "14–15 multiple-choice questions … negative
  marking … a neutral 'Do not know' option". That description is true only of
  the papers up to and including Summer 2024. All three now say what
  `project/docs/exams/exam-analysis.md` §4 and `project/docs/CONVENTIONS.md` §3
  say: the item count **varies from 14 to 26** across the eight graded
  sittings; the duration is 2 h for the two summer sittings and 4 h for every
  other one; the papers up to and including Summer 2024 penalise wrong answers
  and give every item a neutral "Do not know", while Summer 2025, December 2024
  and December 2025 do **not** penalise wrong answers and have **no** "Do not
  know" option, though a partially correct combination of options can score
  positively. The two callouts that give *strategy* advice about negative
  marking were rewritten to say the same thing, and the traps list no longer
  tells the student to leave "Do not know" blank as though every paper were
  negatively marked.
* **harmonic-motion — three numeric residuals and the half-power centring.**
  The page still carried `ω_d = 4.4709 rad/s` and `T_d = 1.4054 s` from
  before §1.8, and repeated `4.4709` in the worked solution list, where it
  contradicted the correct `4.4710` two lines further down. For
  \(k=10,\ m=0.5,\ b=0.1\):
  \(\omega_d=\sqrt{20-0.01}=4.4710177812\to4.4710\ \mathrm{rad/s}\) and
  \(T_d=2\pi/\omega_d=1.4053143187\to1.4053\ \mathrm s\). The half-power
  points were also written as \(\omega_\pm\approx\omega_r\pm b/(2m)\);
  minimising the squared denominator shows they are symmetric about
  \(\omega_0\) to first order, so the page now says
  \(\omega_\pm\approx\omega_0\pm b/(2m)\), matching
  `project/docs/topics/harmonic-motion.md` §4.8 and its variable table.
  Checked numerically: the exact half-power points for these parameters are
  4.36873 and 4.56883 rad/s, i.e. \(\omega_0 \pm b/(2m)\) to within
  3.4×10⁻³ rad/s, which is the first-order accuracy the claim claims.

### 1.10 The static structure checker — fixed, and now passing

`project/tools/check_topic_structure.py` reported 16/21 false-positive
failures on its first run: it checked the static source for calculator *fields*,
but the panels are **generated at run time** by `Phys.calculator()`, so the
fields never appear in the markup. The checker now counts the
`<div id="calc…">` placeholders instead, checks that a `Phys.calculator(` call
exists, and accepts the spec keys in either form (object literal or
`solve(values) { … }` method shorthand). With that fixed it reported exactly
one genuine gap — the missing basic level in thermodynamics, closed in §1.9 —
and now reports **21/21 topic pages satisfy the structural contract**.
`project/tools/runtime_check.js` remains the stronger check, because it audits
the *rendered* page: it mounts every calculator, solves it on its defaults and
on an out-of-range input, perturbs every simulation control, samples every
canvas for painted pixels, and counts the rendered KaTeX and the exercise ids.

### 1.11 The USER INPUTS banner used an ASCII hyphen — 19 notebooks

`CONVENTIONS.md` §8 prescribes one exact style for the editable-inputs block
of every built notebook:

```python
# ============================================================
# USER INPUTS  — edit these values and re-run this cell
# ============================================================
```

The separator is an **em dash**. An independent verifier found the deviation
in `work-and-energy_main.ipynb` and reported it; checking the whole tree
showed it was **systemic**, not a one-off: of the 29 built notebooks, **19**
carried an ASCII hyphen (`# USER INPUTS  - …`) or a double hyphen
(`# USER INPUTS  -- …`), and only 10 used the prescribed em dash. The nine
sections, the delimiter rules, the position and the per-variable unit
comments were all correct everywhere — only the dash was wrong.

The 19 preserved *Course Originals* notebooks were checked as well and are
**exempt**: they are the course's own files, kept as the course wrote them
(`project/docs/original-notebooks.json` records that decision), and they
carry no `USER INPUTS` block at all.

**Fixed.** `project/tools/fix_user_inputs_banner.py` rewrites the separator
and nothing else — it touches one comment line per notebook and leaves the
variables, the delimiters and the section numbering alone. The 19 notebooks
were rewritten and the served mirror `project/web/notebooks/` was updated to
match, so the rendered notebook pages show the same banner as the source.
A byte-for-byte round-trip check (`json.dumps(nb, indent=1,
ensure_ascii=False) + "\n"`) confirmed that the rewrite introduces no
formatting churn: each diff is the single banner line.

**The gate now enforces it.** `project/tools/check_notebooks.py` previously
checked the presence, the position, the delimiters and the unit comments of
the block, but not the separator, so the deviation could not be caught
mechanically. It now also requires the em dash and reports
`the USER INPUTS banner uses an ASCII hyphen; CONVENTIONS.md section 8
prescribes the em dash` when it is missing. Before the repair the gate
reported exactly **19 errors** and no false positives; after it, **29/29
built notebooks pass** and the 19 originals are still exempt.

### 1.12 The stale exam rule survived in four places

The course's own summaries of the exam format said "14-15 multiple-choice
questions, negative marking, 'Do not know' is neutral, 2-4 hours".  That was
true only of the earlier papers.  `project/docs/exams/exam-analysis.md` §2.3
and §11 row 9 had already flagged it, but the flag itself had gone stale in
the other direction: it pointed a future agent at `CONVENTIONS.md` §3 and
`CURRICULUM.md` §4, both of which had since been corrected, and still said
"both are stale" — which invited an agent to "fix" correct paragraphs back to
the stale wording.  Worse, December 2024 sits chronologically BETWEEN Summer
2024 and Summer 2025, so the phrase "from Summer 2025 on" left the 26-item
December 2024 paper unclassified: a reader would assume it penalises wrong
answers and carries "Do not know", which the analysis states is false.

Four places still carried the wrong rule or the wrong wording.  All four are
now fixed:

| Place | Was | Now |
|---|---|---|
| `CURRICULUM.md` lines 4-5 (header) | "Exam format: 14-15 multiple-choice questions, negative marking, whole-course coverage." | the item count 14-26, the regime change, the durations |
| `exam-analysis.md` §2.3 "Question count" | "`CONVENTIONS.md` §3 **still** summarises ... **Both are stale**" | records that all three summaries have since been corrected |
| `exam-analysis.md` §11 row 9 | "**Both are stale.** ... The summaries should be updated" | "**RESOLVED.**", with the corrected rule |
| `web/index.html`, "Solve like the exam" | "The papers up to Summer 2024 ... from Summer 2025 on ..." | "up to and **including** Summer 2024 ... Summer 2025, December 2024 and December 2025 ..." |

The corrected rule, which now appears in all four places, is the one in
`CONVENTIONS.md` §3 and `exam-analysis.md` §2.2: the item count varies from 14
to 26 across the eight graded sittings; the papers up to and including Summer
2024 penalise wrong answers and give every item a neutral "Do not know"
option; Summer 2025, December 2024 and December 2025 do not penalise wrong
answers and carry no "Do not know" option, though a partially correct
combination of options can score positively; the two summer sittings ran for
2 h and every other graded sitting for 4 h.

### 1.13 The declared notebook architecture did not match the tree

`CURRICULUM.md` §6 listed fifteen directories under `project/notebooks/` and
said `Shared Utilities/` held "numpy primer, physics python cheatsheet,
plotting toolkit" and `Reference Material/` held "formula booklet walkthrough,
glossary".  The tree holds sixteen directories: the two declared shared
directories are **empty**, and an undeclared `Course Originals/` holds the 19
course-archive notebooks.  §6 now declares all three accurately, and records
that the originals are reproduced verbatim, carry no `USER INPUTS` block, and
are exempt from the nine-section contract — the decision
`project/docs/original-notebooks.json` had already recorded.

## 2. Closed since the section above was written

All four items are now fixed on disk and re-measured.  Each entry states the
evidence that closed it.  The gates that protect them are wired into
`project/tools/final_pass.py`, so none of them can silently regress.

### 2.1 The December 2024 answer is printed as its own inverse — sources-magnetic-field — RESOLVED

`project/web/topics/sources-magnetic-field/index.html` now gives the official
answer as **B) $I = 2mg/(Bl)$** in both places — the theory block and the
exercise-table row `DEC2024-Q24` — and states the balance explicitly as
$F = BIl = 2mg$, because the lower pulley carries two strands and so the
tension is $2mg$.  The inverted distractor `2Bl/mg` (units of A^-1) is no
longer printed as an answer anywhere on the page.

### 2.2 A current is labelled as a force — magnetic-fields-forces — RESOLVED

The Category 5.4 "Hard" row now reads `<strong>B</strong> — $I = 2mg/(Bl)$;
the lower pulley carries two strands, so the magnetic force $F = BIl$ must
balance $2mg$`.  The current is the quantity being solved for and the force is
the term in the balance, so the row no longer labels a current as a force.
The exercise-table row for `DEC2024-Q24` and the exam table on the same page
agree with it.

### 2.3 Two populations for the exam counts — three pages and one badge — RESOLVED

All three pages now count against the canonical corpus of the eight graded
course-10060 sittings (plus the training set where it is named):

* `thermodynamics` — "Exams: 24 questions in 6 papers (+5 in the training set)";
* `electric-potential-currents` — "Exams: 2 questions in 2 papers";
* `electromagnetic-induction` — "Exams: 3 questions in 2 papers" (was "5
  questions in 3 papers").

The `electromagnetic-induction` page states the reason explicitly:
`project/docs/exams/exams-2024-2025.md` covers **only the two summer papers**
of May and June 2025 and lists `electromagnetic-induction` among the topics
with no direct evidence in them, so it contains no December induction item to
tag at all; the December 2024 and December 2025 induction questions are tagged
in the per-paper fragments under `project/docs/exams/papers/`.  The June 2025
course-10062 paper is still cited *by course number* where it illustrates an
idea, but it is excluded from every corpus total on the site.

### 2.4 Thirty equation cards carry no status classification — RESOLVED

Re-measured with `project/tools/check_status_labels.py`:

```
427 equation cards, 0 without a status label
```

Every card is classified — as a `<p><strong>Status:</strong> LABEL — reason</p>`
paragraph, the first child of the card's `.f-meta` block, or inline in the
equation as `\qquad \text{(FUNDAMENTAL LAW — ...)}` — with the labels drawn
from `FUNDAMENTAL LAW`, `DERIVED FORMULA (UNDER ASSUMPTIONS)`,
`MATHEMATICAL IDENTITY`, `APPROXIMATION` and `DEFINITION`.  The "30 of the
427" figure quoted in the entry above was the pre-repair measurement; the gap
is now **0**, and the gate runs as part of `final_pass.py`.

### 2.5 Notebook execution was only partially evidenced — RESOLVED

`project/docs/notebook-test-report.json` used to hold a single result, because
a `--slug` run overwrote the aggregate report.  Two things changed.

* `project/tools/run_notebooks.py` now writes a **full** run to the aggregate
  report and a `--slug` run to its own `notebook-test-report.<slug>.json`, so a
  partial run can never clobber the aggregate again.  The per-slug files were
  by-products of one debugging pass; they have been deleted, because the
  aggregate report supersedes them.
* The full run was re-executed from scratch:

```
29/29 notebooks passed
report -> project/docs/notebook-test-report.json
```

  with `"scope": "all"` and 29 PASS results, 0 FAIL.  The 19 preserved
  `Course Originals/` notebooks are excluded from that run by design; they were
  audited separately by the new
  `project/tools/check_course_originals.py`, which now reports **18 of 19
  passing** — see §5.8 of `project/docs/qa-report.md` for the one remaining
  failure (a wheel measurement CSV that is not in the repository) and for the
  two repairs that got the other three notebooks running.
