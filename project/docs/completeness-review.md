# Completeness review — DTU 10060 Physics (PG) learning ecosystem

**Reviewer role:** COMPLETENESS CRITIC.
**Reviewed tree:** `/Users/ayushman/02-Resources/Physics/project`
**Review timestamp:** 2026-12-14 03:53 CET.
**Method:** every claim below was re-derived from the files on disk at the
timestamp above, not from the build's own reports. Where a report claimed a
defect was fixed, I re-read the source and checked it. Several "fixed" items
were found to be still live; those are called out explicitly.

**Caveat that matters:** this tree was being edited by other agents while I
reviewed it (`docs/CURRICULUM.md` was rewritten at 01:05, `docs/qa-report.md`
at 00:28). Every line reference below was re-confirmed immediately before this
file was written, but a concurrent editor may have moved them since. Treat the
file:line pointers as "the location at 03:53", not as permanently stable.

---

> **Status addendum (2026-12-14, later the same day).** This review is a
> point-in-time document: every finding below was true at 03:53 CET, and the
> file has been left exactly as it was written so that the review's own
> evidence is not rewritten. The findings were then worked through by the
> repair waves. For what was changed and what was re-verified afterwards, see
> **§7 of `project/docs/qa-report.md`** (the resolution log) and
> **`project/docs/verify/_open-defects.md`** (the live defect ledger, whose
> entries carry their current status). A finding that is not mentioned as
> closed in the resolution log is still open.

---

## Part 1 — Specification walkthrough, point by point

| # | Specification item | Verdict | Evidence |
|---|---|---|---|
| 1 | One website per major topic | **DONE** | 21 pages at `project/web/topics/<slug>/index.html`; `tools/check_topic_structure.py` → *"21/21 topic page(s) satisfy the structural contract"*. Slug list matches `docs/CURRICULUM.md` §2. |
| 2 | A central homepage | **DONE** | `project/web/index.html` (26,469 B), links to all 21 topics, notebooks, exercises, exams. `tools/check_links.py` → *"25 pages checked, 0 errors, 0 warnings"*. |
| 3 | Every website has an overview | **DONE** | `<section id="overview">` in 21/21 pages; 9,662–14,307 characters of prose each. |
| 4 | Every website has a theory section with derivations | **DONE** | `<section id="theory">` in 21/21; 28,512–54,551 characters. Worked derivations with boxed results, not just statements. |
| 5 | Every website has a formula cheatsheet | **PARTIAL** | `<section id="formulas">` in 21/21; 427 `class="formula"` cards inside the cheatsheet sections. **But 30 of those 427 carry no status label**, which `docs/CONVENTIONS.md` §5 requires. `tools/check_status_labels.py` → *"427 equation cards, 30 without a status label"*; concentrated in `harmonic-motion` (16) and `potential-energy` (8), plus `magnetic-fields-forces` (2) and one each in `energy-conservation`, `forces`, `generators-motors`, `sources-magnetic-field`. |
| 6 | Every website has a problem-solving guide | **DONE** | `<section id="problems">` in 21/21; 20,728–58,953 characters. Every page has worked examples at basic / standard / hard, as `CONVENTIONS.md` §7 requires (checked per page: all 21 carry all three level words). |
| 7 | Calculators solve for unknowns, with validation and steps | **DONE** | 105 calculators (5 per topic). `tools/calc_harness.js` over all 21 pages: **105/105 return a result with no error, 105/105 reject the invalid probe** (the harness sets the first numeric field to `-123456789` and requires `{error: …}`). Every calculator returns a `steps[]` array; `tools/check_script_errors.py` → *"74/74 page(s) run clean, 105 calculator(s) captured"*. |
| 8 | Simulations with governing equations, adjustable parameters, real-time feedback, graphs, interpretation | **PARTIAL** | 21 × 3 = 63 simulations; every page has 3 `<div class="sim">` blocks, each with a control host (sliders built either as static `type="range"` inputs or dynamically via `addSlider()`), 1–4 `<canvas>` graphs, a live `.sim-readout`, a legend, and a "What to look for" interpretation callout. **But one simulation is inert** — see defect P3 below: `electric-charges-fields` simulation 3 ("Energy landscape") stops on its first frame, so it delivers no real-time feedback at all. |
| 9 | Comprehensive Python notebook ecosystem | **DONE** | 48 `.ipynb` (29 built + 19 `Course Originals/`). `tools/check_notebooks.py` → *"no structural errors"*, every built notebook **9/9 sections**. |
| 10 | Consistent nine-section structure | **DONE** | `tools/check_notebooks.py` reports `sections=9/9 ok` for all 29 built notebooks (Title+Intro, Theory, Imports, USER INPUTS, Calculations, Visualisations, Interpretation, Additional experiments, Exercise applications) plus a self-check section. |
| 11 | Clearly labelled USER INPUTS block | **DONE** | Present in all 29 built notebooks, with the em-dash banner required by `CONVENTIONS.md` §8 (validated by `tools/check_notebooks.py` and `tools/fix_user_inputs_banner.py`). |
| 12 | Visualisations | **DONE** | Every built notebook renders to `project/web/notebooks/<dir>/<name>.html` with embedded figures (1–13 base64 PNG/SVG payloads per page; e.g. `Work and Energy/work-and-energy_main.html`, 1,489,804 B, 13 PNG). |
| 13 | Self-checks | **DONE** | Every built notebook has a `check_true(...)` self-check section that ends in `assert not failed_checks`. |
| 14 | Exercise and solution integration with a central exercise index | **DONE** | 525 exercises in `project/docs/exercise-data.json`, every one with an `answer` and a `source`/`sourceRef`. `tools/check_exercise_index.py` → *"525 page row(s), 525 JSON record(s), 525 compared, 0 difference(s)"*. `tools/check_topic_exercises.py` → *"21 topic page(s), 525 exercise(s), 0 missing, 0 unknown id(s) on a page"*. `project/web/exercises/index.html` (671 KB) is the index. |
| 15 | A central knowledge graph | **PARTIAL** | Present on the homepage (`web/index.html` §`graph`, lines 198–216). **But it does not show the curriculum's prerequisite structure**: the table header at line 211 says *"Prerequisites"* while line 512 renders `Phys.esc(t.chapters || "")` — i.e. the column actually lists *textbook chapters*. The six flow chains are hard-coded at lines 483–490 and have drifted from `CURRICULUM.md` §2. See P4. |
| 16 | Independent verification (scientific accuracy, computational correctness, notebook execution, curriculum traceability) | **PARTIAL** | 24 reports under `project/docs/verify/` (~219 recorded findings) plus `project/docs/qa-report.md`. Coverage of *science* and *structure* is good; **coverage of *notebook execution* is incomplete** and the reports have gone stale in both directions. See P10. |
| 17 | A project manifest | **PARTIAL** | `project/docs/MANIFEST.md` exists (10,288 B) but was generated `2026-12-12 23:41` and is out of date on several rows. See P11. |
| 18 | No invented exam statistics | **PARTIAL** | The canonical corpus is 166 distinct items / 164 physics questions / 146 graded items (`web/exams/index.html`; `docs/exams/exam-analysis.md` §3.3), and the June 2025 course-10062 paper is deliberately excluded. Three topic pages nonetheless quote a wider denominator (168 physics questions / 171 items) that silently includes it, one page carries a stale exam-format rule, and one badge and one citation are wrong. See P5–P7. |
| 19 | Every original file inspected, or its problem documented | **PARTIAL** | `docs/source-manifest.md` has **410 data rows** (407 `extracted` + 3 `reference_partial`) matching `CURRICULUM.md` §3.0's total of 410. All 63 course `.ipynb` are dispositioned in `CURRICULUM.md` §3.5 ("63 files, 27 distinct, all inspected"); the 17 image-only PDFs are dispositioned in §3.6 and `source-manifest.md`'s "Known inspection limits". **But three original lecture decks are in neither list.** See P12. |

**Score: 12 DONE, 7 PARTIAL, 0 MISSING.** The build is structurally complete
against every clause of the specification. The failures are all *accuracy,
fidelity and freshness* failures — the ecosystem is finished in shape and
unfinished in truth.

---

## Part 2 — Priority-ordered list of what to fix

### P1 — The rotating-spring formula on the `forces` page drops the factor *R*

**What.** The page derives the spring-mass on a rotating platform and boxes
`x_0 = R - 4π²m/(kT²)`. The correct result is
`x_0 = R - 4π²mR/(kT²) = R(1 - 4π²m/(kT²))`. The page's own step 4
(line 1120) writes the correct intermediate `4π²mR/T² = k(R-x_0)`, so line
1121 contradicts the line above it.

**Why it matters to a student.** The official answer 0.84 m is reproduced
*only* because the example uses R = 1.0 m, where the dropped factor is
invisible. Change R to 2 m and the page tells the student 1.840 m where the
correct answer is 1.680 m — a 9 % error that a student has no way to catch.
Worse, the page's own "Dimensional check" at line 1895 claims
`[4π²m/(kT²)] = M/(MT⁻²·T²) = L ✓`. That expression is *dimensionless*;
the check as written is false, and it is the only check the student is given.

**Exact file and location.**
- `project/web/topics/forces/index.html` — lines **1121** (boxed formula),
  **1124** (numeric line, `= 7.8957/49.298 = 0.1602 m`),
  **1875** (formula card), **1895** (false dimensional check),
  **2039** (formula table row), **3123** (quick-reference row),
  **3362** ("Required equations"), **3383** (boxed formula in the guide).
- `project/notebooks/Forces/forces_main.ipynb` — cell **20** (markdown:
  `x_0 = R - 4\pi^2 m/(kT^2)`), cell **41** (formula list row), and cell
  **39** (the self-check assertion
  `abs(1.0 - 4*np.pi**2*0.200/(5.0*3.14**2) - 0.840) < 5e-4`, which is blind
  to the error at R = 1.0 m).
- Note: `project/docs/topics/forces.md` line **750** is already **correct**
  (`x_0 = R - 4π²mR/(kT²)`). The website has drifted away from the brief;
  the brief is the one to propagate from.

**Exact change.** In every one of the eight page locations, replace
`\frac{4\pi^2 m}{kT^2}` with `\frac{4\pi^2 mR}{kT^2}` (and the inline
variants `4\pi^2 m/(kT^2)` → `4\pi^2 mR/(kT^2)`). Rewrite line 1895 as
`Dimensional check: $[4\pi^2 m R/(kT^2)] = (M \cdot L)/(MT^{-2}\cdot T^2) = L$ ✓`.
In the notebook, change cells 20 and 41 identically and replace the cell-39
assertion with one that is not blind, e.g.
`abs(2.0 - 4*np.pi**2*0.200*2.0/(5.0*3.14**2) - 1.680) < 5e-4`
(i.e. re-run at R = 2 m), or add a second assertion at R = 2 m alongside the
existing R = 1.0 m one.

### P2 — `sources-magnetic-field` prints the December 2024 Q24 answer as its own inverse

**What.** Line 2019 reads `official answer <strong>B) \(I = 2Bl/mg\)</strong>`
and line 4398 reads `<strong>B)</strong> $I = 2Bl/mg$`. `2Bl/mg` has units of
A⁻¹ (T·m / (kg·m·s⁻²)), so it is not a current. The official key is
`I = 2mg/(Bl)` (balance `B·I·l = 2mg`; the lower pulley carries two strands).
The extracted paper text confirms option B = `2mg/Bl` and option C =
`2Bl/mg` — the page has printed the distractor as the key. The same item is
correct on `magnetic-fields-forces` (lines 174, 2025, 2955), so the two pages
contradict each other.

**Why it matters to a student.** This is the single most heavily analysed
magnetic-force item in the December 2024 paper, and a student who trusts
`sources-magnetic-field` will write a dimensionally meaningless current into
the exam.

**Exact file and location.** `project/web/topics/sources-magnetic-field/index.html`
lines **2019** and **4398**.

**Exact change.** Replace `I = 2Bl/mg` with `I = 2mg/(Bl)` at both locations.
Add the balance `BIl = 2mg` beside it so the reason is visible, matching the
wording already used at `magnetic-fields-forces` line 2035.

### P3 — `electric-charges-fields` simulation 3 is inert: it never moves

**What.** The "Energy landscape" simulation computes the particle's speed from
its own conserved energy and then stops the run when that speed is small:

```js
const v = Math.sqrt(Math.max(0, 2 * (E_TOT - U) / M_TEST));   // line 4375
…
else if (v < 1e-5) S.running = false;                          // line 4382
```

and the release handler sets `E_TOT = U` at the release point (line 4523,
with the same at line 4351). At the first step `U == E_TOT` exactly, so
`v = 0`, the particle does not move, and `v < 1e-5` sets `S.running = false`.
The simulation dies on frame one and can never show the trajectory the
surrounding prose describes. The speed-from-energy formulation is also
self-fulfilling: it makes the energy read-out a consequence of the motion
rather than a check on it.

**Why it matters to a student.** This is the one simulation in the course
that is supposed to show a charge rolling in a potential well, and it shows a
stationary dot. The prose ("watch the particle roll down the slope") and the
picture disagree.

**Exact file and location.** `project/web/topics/electric-charges-fields/index.html`,
simulation 3 (`<canvas id="canvas-energy-landscape">`, control host, release
button `#s3-release` at line 2652, read-out `#readout-energy-landscape`).
Integrator: lines **4370–4384**; energy initialisation: line **4351**;
release handler: lines **4519–4524**.

**Exact change.** Replace the speed-from-energy step with a genuine
integration of the equation of motion, `m·a = F = -∇U`, using the same
fixed-timestep velocity-Verlet accumulator the other simulations use
(`gradU()` at line 4344 already returns the force). Keep `E_TOT` as the
*initial* energy and report `K + U` against it as the read-out, so the energy
drift becomes a diagnostic of the integrator instead of the input to the
velocity. Delete the `v < 1e-5` stop condition; stop only when the particle
leaves the box (the existing bounds test at line 4381 already does that).

### P4 — The homepage knowledge graph is not the curriculum's prerequisite structure

**What.** Three separate problems.
1. The table at `web/index.html` line 211 has the column header
   **"Prerequisites"**, but line 512 renders `Phys.esc(t.chapters || "")`.
   `chapters` is textbook chapter references ("University Physics Vol. 1,
   Ch. 5-6"), not prerequisites. The header is simply wrong about its own
   contents.
2. `tools/build_index.py` line 168 emits only `"related": RELATED.get(...)`.
   There is **no `prerequisites` field anywhere** in
   `web/assets/js/ecosystem-data.js` — every one of the 21 topic records
   carries `related` and no prerequisite data. So the graph cannot show the
   real structure even if the page wanted to.
3. The six flow chains (lines 483–490) are hard-coded and have drifted from
   `CURRICULUM.md` §2. Comparing edge by edge, the homepage is **missing**
   `rotation → thermodynamics`, `rotation → sustainability-flywheels`, and
   `energy-conservation → rotation` (it shows `collisions → rotation`
   instead); it shows `uncertainties → kinematics-1d` where the curriculum
   has `uncertainties → kinematics-2d`; and it never represents
   uncertainties' stated role as *"methods for every topic"*.

**Why it matters to a student.** The knowledge graph is the one page element
that answers "what should I revise first?". Right now it shows six tidy
linear chains that happen to be plausible, under a table whose "Prerequisites"
column contains textbook page numbers. A student using it to plan revision
will be told that rotation is not needed for thermodynamics and that
sustainability sits after heat pumps only — which the curriculum contradicts.

**Exact file and location.**
- `project/web/index.html` line **512** (the wrong binding) and lines
  **483–490** (the hard-coded `flows`).
- `project/tools/build_index.py` line **168** (where a `prerequisites` array
  would have to be emitted).
- `project/docs/CURRICULUM.md` §2 ("Cross-topic prerequisite edges") — the
  edge list to encode.

**Exact change.** Add a `PREREQ` table to `tools/build_index.py` transcribed
verbatim from `CURRICULUM.md` §2, emit `"prerequisites": PREREQ.get(slug, [])`
alongside `"related"`, and re-run `build_index.py`. In `web/index.html`,
change line 512 to render `t.prerequisites` (resolving each slug to a link via
`bySlug`, as `related` already is) and change the column header at line 211
to **"Textbook chapters"**, then add a fourth column **"Prerequisites"**
carrying the real edges. Replace the `flows` array with a generated list built
from the same edge list, so the chains are derived rather than transcribed
and cannot drift again.

### P5 — `heat-pumps` states the old exam-format rule

**What.** Lines 223–226 tell the reader the exam has "14–15 items",
"negative marking, 'Do not know' neutral". Both halves are wrong for the
current papers. The canonical rule (CONVENTIONS §3, `web/exams/index.html`,
`docs/exams/exam-analysis.md` §2.2) is: item count varies **14–26** across
eight graded sittings; negative marking and the neutral "Do not know" option
exist only up to and including Summer 2024; Summer 2025, December 2024 and
December 2025 have **no** negative marking and **no** "Do not know", but can
award partial credit; summer sittings are 2 h, all others 4 h. The page
contradicts its own table twenty lines below.

**Why it matters to a student.** A student who believes "Do not know" is
neutral will pick it on the December 2024/2025 papers, where leaving a
question blank is strictly better.

**Exact file and location.** `project/web/topics/heat-pumps/index.html`
lines **223–226** (the paragraph ending in `negative marking, &ldquo;Do not know&rdquo; neutral).`).

**Exact change.** Replace the rule text with the canonical statement above
and name the split explicitly ("through Summer 2024 … from December 2024
onward …"), matching the wording used on `web/exams/index.html`.

### P6 — `electromagnetic-induction`: wrong badge and a false statement about the document it cites

**What.** Line 79: `<span class="badge badge-info">Exams: 5 questions in 3 papers</span>`
— the canonical count for this topic is **3 questions in 2 papers**.
Lines 205–212: the parenthetical says
`project/docs/exams/exams-2024-2025.md` "files the December 2024 and …" items,
but that file covers **only the two summer papers**, so it cannot have tagged
any December induction item. The page makes a false statement about the very
document it cites.

**Why it matters to a student.** The badge is the first number a student
reads to decide how much time this topic deserves.

**Exact file and location.** `project/web/topics/electromagnetic-induction/index.html`
line **79** and lines **205–212**.

**Exact change.** Badge → `Exams: 3 questions in 2 papers`. In the
parenthetical, cite the file that actually contains the December 2024 items —
`project/docs/exams/exam-analysis.md` §3.3 (the master inventory) — and
restrict the `exams-2024-2025.md` citation to the summer items only. There is
an existing tool for the badge: `tools/apply_exam_badges.py`.

### P7 — Two pages quote a denominator that includes the excluded course-10062 paper

**What.**
- `thermodynamics` lines 231–232: *"there are **30 thermodynamics questions** out of the **168 physics questions** in them (**171 items in all**, three of them …)"*.
- `electric-potential-currents` line 212: *"3 of the **168 physics questions** in them (**171 items in all**, three of …)"*.

The canonical corpus is 166 distinct items / 164 physics questions. The
168/171 figures count the June 2025 paper from **course 10062**, a *different
course* that `docs/exams/exam-analysis.md` §3.3 and §11 row 20 deliberately
exclude. The badges on both pages have already been corrected (thermodynamics
now reads "24 questions in 6 papers (+5 in the training set)"); only the prose
still carries the old numbers.

**Why it matters to a student.** Two different denominators for the same
corpus, on pages that a student compares against each other, destroys the
credibility of every per-topic count on the site.

**Exact file and location.** `project/web/topics/thermodynamics/index.html`
lines **231–232**; `project/web/topics/electric-potential-currents/index.html`
line **212**.

**Exact change.** Replace `168` with `164` and `171` with `166`, and replace
the thermodynamics count `30` with the canonical `24` (the badge's figure,
which already counts the training set separately). Where the sentence needs
the wider set, say so explicitly rather than silently.

### P8 — `magnetic-fields-forces` labels a current as a force

**What.** Line 2035: `<strong>B</strong> — $F = 2mg/(Bl)$; the lower pulley
carries two strands`. `2mg/(Bl)` is a current (A); the force in the balance
is `F = BIl = 2mg`. As written the row teaches a student that a force equals
`2mg/(Bl)`. The other two places on the page that quote this answer already
have it right.

**Why it matters to a student.** Same item as P2 — a dimensionally wrong
quantity labelled with the wrong symbol.

**Exact file and location.** `project/web/topics/magnetic-fields-forces/index.html`
line **2035**.

**Exact change.** Replace `$F = 2mg/(Bl)$` with `$I = 2mg/(Bl)$` (and, if the
row is meant to show the force, add `$F = BIl = 2mg$`).

### P9 — Thirty formula cards carry no status label

**What.** `CONVENTIONS.md` §5 requires every equation to be identifiable as a
fundamental law, a derived formula under stated assumptions, an approximation
valid only in a regime, a mathematical identity used in a derivation, or a
definition. `tools/check_status_labels.py` reports 30 of 427 unlabelled cards:
`harmonic-motion` 16, `potential-energy` 8, `magnetic-fields-forces` 2, and
one each in `energy-conservation`, `forces`, `generators-motors`,
`sources-magnetic-field`.

**Why it matters to a student.** This is the distinction the course is
teaching: a law holds always, a derived formula holds under stated
assumptions, an approximation holds in a regime. A card with no label is a
card a student will treat as a law.

**Exact file and location.** The specific cards are printed by
`python -I project/tools/check_status_labels.py` (it writes nothing and lists
each offending card's number and content).

**Exact change.** Add a `<span class="eq-label">…</span>` (whatever markup
`tools/wave8-status.js` emits) to each of the 30 cards, choosing the label
from the five allowed values. Then make `check_status_labels.py` part of
`tools/final_pass.py` so the gate cannot regress.

### P10 — The verification corpus is stale in both directions

**What.** Two distinct problems.
1. `project/docs/verify/_open-defects.md` §2 marks items **2.1, 2.2, 2.3 and
   2.4** "Fixed by wave 8; see `project/docs/verify/dtu-10060-physics-pg.md`".
   Re-checking the source: **2.1 is not fixed** (P2), **2.2 is not fixed**
   (P8), **2.3 is only partly fixed** — the `electromagnetic-induction` badge
   and the false citation are still wrong (P6) and the two denominators are
   still wrong (P7) — and **2.4 is not fixed** (P9, 30 cards still unlabelled).
   A student or a reviewer reading that file would believe all four are closed.
2. Notebook execution is only partially evidenced. The aggregate
   `project/docs/notebook-test-report.json` contains **one** result
   (`energy-conservation_main`, PASS). The other 13 executions live in ten
   slug-specific files (`notebook-test-report.<slug>.json`). 13 of the 29
   built notebooks have no execution record anywhere. This is the "shared
   report JSON overwritten by partial runs" defect already logged as D5 in
   `docs/qa-report.md`, and it is still open.

**Why it matters to a student.** Indirectly but seriously: this is the
mechanism that is supposed to guarantee the notebooks actually run and the
claims actually hold. Right now it reports "fixed" for three live defects and
"not executed" for 13 notebooks.

**Exact file and location.**
- `project/docs/verify/_open-defects.md` §2.1–2.4 (the four "Fixed by wave 8"
  annotations).
- `project/docs/notebook-test-report.json` (aggregate, 1 record).
- `project/docs/notebook-test-report.*.json` (ten slug-specific files).
- `project/tools/run_notebooks.py` (the runner that writes the report).

**Exact change.** Fix P2, P6, P7, P8 and P9 first, then change the
annotations in `_open-defects.md` §2.1–2.4 to state the *current* status
rather than a wave label. Change `run_notebooks.py` to append to (or merge
into) one aggregate report rather than overwrite it, and re-run it over all
29 built notebooks so `docs/notebook-test-report.json` holds 29 results.

### P11 — `docs/MANIFEST.md` is stale

**What.** The manifest was generated `2026-12-12 23:41` and several rows no
longer match disk:
- `CURRICULUM.md` listed as **28.2 KB** — actual **33.3 KB** (34,111 B).
- `exam-analysis.md` listed as **99.1 KB** — actual **102.5 KB** (104,964 B).
- `kinematics-1d` website listed as **288.3 KB** in one table and
  **293,986** bytes in another — actual **290.8 KB** (297,772 B), so the two
  tables disagree with each other as well as with disk.

**Why it matters to a student.** The manifest is the map of the ecosystem; a
student or contributor who trusts the byte counts will be looking for files
that are not where the manifest says.

**Exact file and location.** `project/docs/MANIFEST.md` (the "Docs" bullet
list and the per-topic table rows).

**Exact change.** Re-run `python -I project/tools/build_manifest.py` and
regenerate. Then make the generator idempotent-safe: it should be re-run at
the end of every build wave, or `final_pass.py` should refuse to pass if the
manifest's mtime is older than the newest file it describes.

### P12 — Three original lecture decks are unaccounted for

**What.** The workspace contains three PowerPoint decks:

- `allSlides/E25__05a__repetition_af_termodynamik__10060__alec.pptx`
- `allSlides/E25__05b__bæredygtig_termodynamik__10060__alec.pptx`
- `springContent/Lecture on Rotation after.pptx`

They appear in **neither** `project/docs/source-manifest.md` (which has **zero**
`.pptx` rows) **nor** `project/docs/CURRICULUM.md`, and they are **not** in
the manifest's "Known inspection limits" list. Every other original file in
the workspace is accounted for: 410 manifest rows for the PDFs/HTML/MW/CSV,
63 `.ipynb` dispositioned in `CURRICULUM.md` §3.5, 17 image-only PDFs in §3.6.

Two of the three are also the *only* copies of their content — the E25
"repetition of thermodynamics" and "sustainable thermodynamics" decks are the
2025 autumn revision material, and the manifest contains no E25 `.pptx`
equivalent (only the E26 PDF series).

**Why it matters to a student.** The specification required every original
file to be inspected or its problem documented. These three are silently
absent, and two of them are the sole copy of material a student revising for
the exam would want.

**Exact file and location.** `project/docs/source-manifest.md` — the main
table (410 rows) and the "Known inspection limits" section.

**Exact change.** Add three rows to the manifest table with a status. If the
decks are extracted to text like everything else, use `extracted` and add the
extraction to `project/extracted/text/`; if `pdftotext`-style extraction
cannot read `.pptx`, add a status such as `not_inspectable_pptx` and list them
in "Known inspection limits" with the reason — that alone satisfies the
specification. Do it for all three, not only the two that look unique.

### P13 — Two fully worked exam solutions live in a repository the site never mentions

**What.** `/Users/ayushman/02-Resources/Physics/DTU-10060-Physics-Tools/`
is a separate git repository (SFSteffensen/DTU-10060-Physics-Tools) containing
`E24.ipynb` (37 cells, the Summer 2024 exam fully worked), `E25.ipynb`
(42 cells, the Summer 2025 exam fully worked), `physics_cheatsheet.typ`, and
`physics_tools.py` (56,702 B) with `figures/E24/*.png` and `figures/E25/*.png`.
**No file under `project/web/` references any of it.** The notebooks hub, the
exam index, the exercise index and all 21 topic pages are silent about it.
(The only mention of "E24"/"E25" anywhere in `web/` is the substrings
`EX-…` exercise ids and `PAGE 24`-style text — not a link to these files.)

**Why it matters to a student.** These are the only two *fully worked* exam
papers in the workspace, and they are invisible. `web/exams/index.html` gives
the student a training cockpit with paraphrased questions and traps; a
student who opens `E24.ipynb` gets the actual Summer 2024 paper, solved
question by question with figures. That is the single highest-value unused
asset in the tree.

**Exact file and location.**
- `project/web/notebooks/index.html` — the notebook groups; it currently
  lists 48 notebooks and needs two more (or an "External worked solutions" group).
- `project/web/exams/index.html` — the per-paper section, where a link to
  the worked solution belongs next to each of the Summer 2024 and Summer 2025
  papers.
- The empty directory `project/notebooks/Shared Utilities/` is the natural
  home for `physics_tools.py` (and `project/notebooks/Reference Material/`
  for `physics_cheatsheet.typ`) — both directories currently exist and are
  **empty**.

**Exact change.** Copy `E24.ipynb` and `E25.ipynb` into
`project/notebooks/Course Originals/` (or a new `project/notebooks/Exam Solutions/`
directory), render them with `tools/build_notebook_html.py` so they become
browsable, add them to the notebooks hub, and link each from its paper's
entry in `web/exams/index.html`. Copy `physics_tools.py` into
`project/notebooks/Shared Utilities/` so the notebook directory stops
containing two dead empty folders.

### P14 — The homepage "formulas: 665" statistic is not the size of the cheatsheet

**What.** `web/assets/js/ecosystem-data.js` reports `formulas: 665`. That is
the count of `class="formula"` elements **anywhere on the page**
(`tools/build_index.py` line 120, `count_formulas`). Only **427** of them are
inside the `<section id="formulas">` cheatsheet; the other 238 are formula
cards that live in the theory and problems sections. Of the 427 cheatsheet
cards, 30 have no status label (P9). The verifier in
`docs/verify/dtu-10060-physics-pg.md` reports the same figure as
"formulas 662/665", i.e. the two counting rules already disagree by 3.

**Why it matters to a student.** The number on the homepage is the first
quantitative claim the student meets. "665 formulas" is defensible as a
count of formula cards, but it is not the size of the cheatsheet, and the
reader has no way to tell which.

**Exact file and location.** `project/tools/build_index.py` lines **120–121**
and **166/230**; `project/web/assets/js/ecosystem-data.js` (`stats.formulas`);
`project/web/index.html` (where the stat is rendered).

**Exact change.** Count cheatsheet cards specifically (parse the
`<section id="formulas">` block) and report both numbers with distinct
labels — e.g. `formulas: 427` (cheatsheet) and `formulaCards: 665`
(all sections) — so the homepage cannot overstate the cheatsheet. Reconcile
with the verifier's 662/665 by having both use the same helper.

### P15 — `thermodynamics` is the weakest topic page in the ecosystem

**What.** Three separate weaknesses on the one page that carries the highest
exam weight in the Thermal block.
1. Its `#problems` section uses a `Level | Problem | Answer` table per
   subsection. Across its 10 subsections there are **10 Standard rows and 10
   Hard rows but only 1 Basic row** (added to 5.5 alone). The other nine
   subsections have no Basic entry, so a student who needs a starting point
   has nowhere to start in 9 of 10 categories.
2. Its `#exercises` section (16,358 characters, the shortest on the site —
   every other topic runs 21,435–54,827) links to **nothing**: zero links to
   a calculator, zero links to a notebook, and its only `href` is `#problems`.
   Every other topic page cross-links its exercises to the tools that solve
   them.
3. The `#calculators` section text is only 1,397 characters — the second
   smallest after `work-and-energy` (589) and `electric-charges-fields` (580).

**Why it matters to a student.** Thermodynamics is a HIGH-priority topic with
51 exercises, the largest single-topic count in the corpus. The page that
should be the most navigable is the least.

**Exact file and location.** `project/web/topics/thermodynamics/index.html` —
the `#problems` subsections 5.1–5.10 (Basic rows missing from 5.1–5.4 and
5.6–5.10), the `#exercises` section, and the `#calculators` section.

**Exact change.** Add one `Basic` row to each of the nine subsections that
lacks one, following the 5.5 row's format. In `#exercises`, add the same
calculator deep links (`href="#calc-<id>"`) and notebook links
(`href="../notebooks/Thermodynamics/thermodynamics_main.html"`) that the
other 20 pages already carry. Expand the `#calculators` intro with one
sentence per calculator saying what problem it is for and what to do when the
answer comes out unphysical.

### P16 — Fifteen of twenty-one topics have exactly one built notebook

**What.** Per-topic built-notebook inventory (code lines in parentheses):

| topic | built notebooks | topic | built notebooks |
|---|---|---|---|
| kinematics-1d | 3 (1016, 404, 394) | energy-conservation | 1 (794) |
| sources-magnetic-field | 3 (855, 384, 344) | collisions | 1 (1193) |
| harmonic-motion | 2 (838, 849) | rotation | 1 (1306) |
| gravitation | 2 (605, 326) | thermodynamics | 1 (1257) |
| electric-charges-fields | 2 (1051, 482) | heat-pumps | 1 (1021) |
| generators-motors | 2 (928, 466) | sustainability-flywheels | 1 (868) |
| kinematics-2d | 1 (970) | electric-potential-currents | 1 (857) |
| uncertainties | 1 (622) | magnetic-fields-forces | 1 (880) |
| forces | 1 (1119) | electromagnetic-induction | 1 (857) |
| equations-of-motion | 1 (1435) | work-and-energy | 1 (1023) |
| potential-energy | 1 (971) | | |

The thinnest single notebooks are `gravitation_orbits.ipynb` (326 code
lines), `sources-magnetic-field_hall-effect.ipynb` (344),
`sources-magnetic-field_biot-savart.ipynb` (384),
`kinematics-1d_numpy_primer.ipynb` (394) and `kinematics-1d_exercises.ipynb`
(404). `uncertainties` (622) and `gravitation` (605 + 326) are the thinnest
topics in total.

Separately, the course's own best notebooks — `Course Originals/Graphs-notebook.ipynb`
(38 cells, 25 code cells, 25 stored plots), `Data-analysis-notebook.ipynb`
(37 cells, 23 code, 17 plots), `Simulation-notebook.ipynb` (36 cells, 19 code,
14 plots), `physics_toolkit_kinematics_forces_uncertainty.ipynb` (27 cells,
14 code) and `physics_python_cheatsheet.ipynb` (39 cells, 30 code) — are
filed under "Course Originals" and are **not attached to any topic**. They
are on the notebooks hub, but no topic page points a student at them.

**Why it matters to a student.** Fifteen topics have one notebook, so a
student who finishes it has nowhere further to go inside that topic. And the
one topic where the course itself supplied a rich multi-plot notebook —
`uncertainties` (Graphs, Data analysis, Problems in experiments) — has the
thinnest single built notebook in the tree, because the course originals were
never folded into the topic.

**Exact file and location.**
- `project/notebooks/` — the per-topic directories listed above.
- `project/web/notebooks/index.html` — the grouping.
- `project/web/topics/uncertainties/index.html` and
  `project/web/topics/equations-of-motion/index.html` — the two topics whose
  course originals are most obviously not yet integrated
  (`Simulation notebook.ipynb` → `equations-of-motion`;
  `Graphs`/`Data analysis`/`Problems in experiments` → `uncertainties`).

**Exact change.** In the notebooks hub, tag each notebook with the topic it
belongs to and let a topic page link to its own course originals. Then bring
the two mappings above into the nine-section contract (add the missing
sections and a USER INPUTS block to the adopted originals, or write the
derived nine-section notebook that supersedes them). If more notebooks per
topic is not affordable, at minimum say on the topic page which original
notebook covers the topic's exercise work.

---

## Part 3 — The four specific gaps the brief asked about

**(a) Are there topics whose notebooks are thinner than others?**
Yes, and the spread is large: from 1,435 code lines
(`equations-of-motion_main.ipynb`) down to 326 (`gravitation_orbits.ipynb`).
Per topic, `gravitation` (931 lines across 2 notebooks) and `uncertainties`
(622, one notebook) are the thinnest; `equations-of-motion` (1435) and
`rotation` (1306) the thickest. **Fifteen of 21 topics have exactly one
notebook** (table in P16). The original course notebooks that would have
enriched the thin topics sit unadopted under `project/notebooks/Course Originals/`.

**(b) Is any topic's exercise index empty?**
**No.** `project/docs/exercise-data.json` holds 525 exercises across all 21
slugs; the minimum is `sustainability-flywheels` with 8 (matching its 5-point
Theme Day 1 sheet), then `rotation` 13, `forces` 15, `electromagnetic-induction`
19, `uncertainties` 20. `tools/check_topic_exercises.py` confirms *"525
exercise(s), 0 missing, 0 unknown id(s) on a page"* and
`tools/check_exercise_index.py` confirms *"525 page row(s), 525 JSON
record(s), 525 compared, 0 difference(s)"*. Every exercise carries an answer
and a source reference, so the index is genuinely complete — the weakness is
in the topic pages' *linking* to it (P15), not in the index.

**(c) Is the knowledge graph on the homepage, and does it show the real
prerequisite structure from `CURRICULUM.md`?**
It is on the homepage (`web/index.html` lines 198–216) and it renders
correctly — but it does **not** show the curriculum's structure, for the
three reasons in P4: the "Prerequisites" column is bound to `t.chapters`
(line 512), the data layer emits no prerequisite field at all
(`tools/build_index.py` line 168), and the flow chains are hard-coded
(lines 483–490) and missing three curriculum edges. It is a good-looking
approximation of the prerequisite structure, not the structure itself.

**(d) Are there any original source files that were never inspected and are
not documented as un-inspectable?**
**Yes — three.** `allSlides/E25__05a__repetition_af_termodynamik__10060__alec.pptx`,
`allSlides/E25__05b__bæredygtig_termodynamik__10060__alec.pptx` and
`springContent/Lecture on Rotation after.pptx` (P12). The manifest has zero
`.pptx` rows and mentions `.pptx` zero times; `CURRICULUM.md` never names
them. Every other original file is accounted for — 410 manifest rows for the
PDFs/HTML/MW/CSV, the 63 `.ipynb` in `CURRICULUM.md` §3.5, the 17 image-only
PDFs in §3.6. Separately, the whole `DTU-10060-Physics-Tools/` repository
(2 fully worked exam notebooks, a LaTeX cheatsheet, a 56.7 KB Python tools
module) is un-referenced by the site (P13) — it is documented in
`CURRICULUM.md`, but a student cannot reach it from the web.

**(e) Does any website lack the self-check or validation behaviour the
specification required?**
**No calculator does.** 105/105 reject invalid input and 105/105 return a
step-by-step solution, verified by the headless harness. **One simulation
does:** `electric-charges-fields` simulation 3 is inert (P3), so it fails the
"real-time feedback" requirement — the one place in the ecosystem where a
numerical self-check would have caught the defect silently, because nothing
was moving to check. The one calculator that is thin on the "steps" contract
is `force-on-current-wire` (2 steps, no dimensional or limiting check) and,
more weakly, `velocity-selector-and-hall` (3 steps) — `CONVENTIONS.md` §6
asks for a verification step "where natural", so this is a low-priority
polish item, not a contract breach.

---

## Part 4 — What is genuinely finished

Stated factually, not as praise:

- All 21 topic websites exist, all carry the seven required sections, all
  carry 5 calculators and 3 simulations, and none has a stub section (the
  smallest section on any page is 580 characters; the median is ~11,000).
- 105 calculators, 63 simulations, 425 formula cards in the cheatsheets,
  665 formula cards in total, 525 exercises with answers and sources, 48
  notebooks, 0 broken links across 25 pages, 0 page-script errors across 74
  pages.
- The nine-section notebook contract holds for all 29 built notebooks, with
  USER INPUTS blocks, self-checks that `assert`, and rendered HTML with
  embedded figures for all of them.
- The exercise index and the JSON are in exact agreement (0 differences).
- The source manifest's 410 rows and `CURRICULUM.md` §3.0's total agree, and
  §3.5 now dispositions all 63 course notebooks individually.
- The link checker, structure checker, script-error checker, notebook checker,
  brief checker, exercise checkers and status-label checker all exist, run
  deterministically, and report.

The build is complete in structure. What is missing is **truthfulness**:
a formula that drops a factor, a key printed as its own inverse, a current
labelled as a force, a simulation that never moves, three exam-count
denominators that disagree with each other and with the canonical corpus, a
status-label gate that has been switched off, a defect ledger that says
"fixed" for three live defects, and three lecture decks that nobody looked at.

---

## Part 5 — Commands used, for reproducibility

Run from `/Users/ayushman/02-Resources/Physics/project` with
`/Users/ayushman/02-Resources/Physics/.venv/bin/python -I` (absolute path,
isolated mode):

```
python -I tools/check_topic_structure.py      # 21/21 structural contract
python -I tools/check_script_errors.py        # 74/74 pages clean, 105 calculators
python -I tools/check_calculator_defaults.py  # 105/105 meaningful defaults
python -I tools/check_topic_exercises.py      # 525 exercises, 0 missing
python -I tools/check_exercise_index.py       # 525 == 525, 0 differences
python -I tools/check_notebooks.py            # 9/9 sections, no errors
python -I tools/check_briefs.py               # 21/21 briefs complete
python -I tools/check_status_labels.py        # 427 cards, 30 without a label
python -I tools/check_links.py                # 25 pages, 0 errors, 0 warnings
python -I tools/count_interactives.py         # 105 calculators, 63 simulations
node tools/calc_harness.js web/topics/<slug>/index.html [--json]   # per topic
```

---

*Prepared by the COMPLETENESS CRITIC. Every verdict in this document was
re-derived from the files on disk at 2026-12-14 03:53 CET, and every
"fixed" claim in the build's own verification reports was re-checked against
source rather than trusted.*
