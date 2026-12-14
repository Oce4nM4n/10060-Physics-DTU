# DTU 10060 Physics (PG) — learning ecosystem

A complete, self-contained study resource for the first-year **DTU 10060 Physics
(PG)** course (Polytechnical Foundation, calculus-based), built from the
course material in this workspace: the lecture decks, the note files, the
exercise sheets and their official solutions, the exam papers and their answer
keys, and the course's own notebooks.

Everything is **static HTML, CSS and vanilla JavaScript**. There is no build
step, no framework and no npm dependency, and every page works when opened
directly from the file system.

---

## Where to start

| | |
|---|---|
| **Landing page** | [`project/web/index.html`](project/web/index.html) — the topic map, the exam analysis, the notebook hub and the curriculum knowledge graph |
| **One website per topic** | `project/web/topics/<slug>/index.html` — 21 topics |
| **Central exercise index** | [`project/web/exercises/index.html`](project/web/exercises/index.html) — 525 course exercises with answers, methods and sources |
| **Exam training** | [`project/web/exams/index.html`](project/web/exams/index.html) — the papers, the topic frequency matrix and the marking-regime rules |
| **Notebook hub** | [`project/web/notebooks/index.html`](project/web/notebooks/index.html) — 48 notebooks, executed and rendered |
| **Curriculum knowledge graph** | [`project/web/knowledge-graph.html`](project/web/knowledge-graph.html) — the prerequisite DAG |
| **The independent physics toolbox** | [`project/web/tools/index.html`](project/web/tools/index.html) — generated from the `DTU-10060-Physics-Tools` repository |

### Viewing it

```bash
# simplest: open the file directly
open project/web/index.html

# or serve it (needed for the runtime audit page, which uses same-origin iframes)
.venv/bin/python -I project/tools/serve.py
```

---

## What is in it

| | |
|---|---|
| Topic websites | **21** — every topic with all seven required sections |
| Interactive calculators | **105** — every one solves for unknowns, validates its input, prints its steps and names its method |
| Interactive simulations | **63** — adjustable parameters, live read-out, a graph, and an interpretation |
| Formula cards | **665** total, of which 425 are in the cheatsheets — each classified as a fundamental law, a derived formula, an approximation, a mathematical identity or a definition |
| Course exercises | **525** — extracted mechanically from the briefs, each with its concept, equations, method, official answer and source file |
| Notebooks | **48** — 29 written for this ecosystem (nine-section contract, `USER INPUTS` block, plots, interpretation, self-checks) plus 19 preserved verbatim from the course archive |
| Exam papers analysed | 8 graded sittings + 1 training set; 146 graded items → 144 physics questions, +20 training = **164 distinct physics questions**, 166 items in all, 162 of them mapped onto the 21 topic slugs |

### The 21 topics

**Mechanics (12)** — `kinematics-1d`, `kinematics-2d`, `uncertainties`,
`forces`, `equations-of-motion`, `work-and-energy`, `potential-energy`,
`energy-conservation`, `collisions`, `rotation`, `harmonic-motion`,
`gravitation`

**Thermal physics and sustainability (3)** — `thermodynamics`, `heat-pumps`,
`sustainability-flywheels`

**Electromagnetism (6)** — `electric-charges-fields`,
`electric-potential-currents`, `magnetic-fields-forces`,
`sources-magnetic-field`, `electromagnetic-induction`, `generators-motors`

---

## The documents

| File | What it is |
|---|---|
| [`project/docs/CURRICULUM.md`](project/docs/CURRICULUM.md) | the source of truth for the curriculum: how it was determined, the source-material manifest, the examination cross-reference, the prerequisite edges and the notebook architecture |
| [`project/docs/CONVENTIONS.md`](project/docs/CONVENTIONS.md) | the house rules — physics accuracy, signs, units, `g = 9.81` vs `9.82`, status labelling, the notebook contract |
| [`project/docs/exams/exam-analysis.md`](project/docs/exams/exam-analysis.md) | the full analysis of all eight graded papers and the training set, including the marking-regime change and a table of every documented disagreement |
| [`project/docs/exams/exams-2024-2025.md`](project/docs/exams/exams-2024-2025.md) | item-by-item transcripts of the Summer 2024 and Summer 2025 papers with keys, traps and confidences |
| [`project/docs/source-manifest.md`](project/docs/source-manifest.md) | what each of the 413 extracted source files contains and which topic it serves |
| [`project/docs/completeness-review.md`](project/docs/completeness-review.md) | an honest, point-by-point walk through the specification, with the priority-ordered list of what was found and fixed |
| [`project/docs/qa-report.md`](project/docs/qa-report.md) | the independent audit, its findings, and a dated resolution log of what was changed since |
| [`project/docs/MANIFEST.md`](project/docs/MANIFEST.md) | the generated inventory of every file in the project |

---

## Rebuilding and verifying

The build is a fixed sequence of deterministic scripts. Nothing is edited by
hand after a rebuild.

```bash
cd /Users/ayushman/02-Resources/Physics
.venv/bin/python -I project/tools/final_pass.py            # everything
.venv/bin/python -I project/tools/final_pass.py --no-exec  # skip the notebook runs
```

`final_pass.py` repairs the HTML, rebuilds the data files (ecosystem index,
exercise index, exam coverage, source manifest, tools page, manifest,
knowledge graph), then runs every gate: link check, script-error check,
calculator-defaults check, notebook structure check, exercise-index check,
topic-exercise check, topic-structure check, status-label check, notebook
execution and notebook HTML render. Its result is written to
`project/docs/final-pass-report.json`.

Individual gates:

```bash
.venv/bin/python -I project/tools/check_links.py
.venv/bin/python -I project/tools/check_script_errors.py
.venv/bin/python -I project/tools/check_notebooks.py
.venv/bin/python -I project/tools/check_topic_structure.py
.venv/bin/python -I project/tools/check_status_labels.py --slug thermodynamics
.venv/bin/python -I project/tools/check_exam_crosscheck.py
node project/tools/calc_harness.js project/web/topics/thermodynamics/index.html
```

---

## What is **not** in this repository

The course material itself is **not redistributed here**. It stays on the
author's disk and is listed in `.gitignore`:

| Excluded | What it is |
|---|---|
| `*.pdf` | every PDF original — the reference textbooks, the past papers, the official answer keys, the exercise sheets, the formula booklets and the slide decks (which are themselves PDFs) |
| `Slides/`, `allSlides/` | the lecture decks, and a flattened copy of them |
| `Formula Booklets/`, `Exams/`, `examTraining/` | the formula booklets, the past papers with their answer keys, and the exam-training set |
| `Exercises and Solutions/` | the exercise sheets with their official solutions |
| `content/`, `fallContent/`, `springContent/` | the lecture-note corpora (PPTX / HTML / PDF exports of the course slides) |
| `Notebooks/`, `Unfilled Notebooks/`, `10060 Physics (…)/` | the student's own fill-in notebooks and the lecture recordings |
| `project/extracted/` | **verbatim text extracted from the PDFs above** — the working corpus the generator agents read. Regenerate locally with `pdftotext -layout` (see `project/tools/extract_sources.py`) |
| `DTU-10060-Physics-Tools/` | the separate toolbox repository, which has its own git history |

Everything in this repository is **original work**: the prose, the worked
examples, the analyses, the code, the plots and the notebooks. Where an
original answer rests on a course number, the answer cites the source file by
name so the reader can check it against their own copy of the material.

The two independent projects that *do* live outside this repository —
`DTU-10060-Physics-Tools/` and the course material itself — are referenced by
path, not copied.

---

## The independent toolbox

`DTU-10060-Physics-Tools/` is a separate repository in this workspace: a
`physics_tools` library (81 public functions with units), a Typst solution
collection, and two notebooks that solve the Summer 2024 and Summer 2025
papers end to end. It is used here as an **independent check** on this
project's own answer keys: `project/tools/check_exam_crosscheck.py` compares
the option letters those notebooks reach with the keys recorded here, and
reports **28 of 28 in agreement** (14 per paper, multi-option items compared
as whole letter sets).

---

## Rules the project works to

* **No PDF is ever opened.** Every source is read from
  `project/extracted/text/*.txt`, which is produced by
  `project/tools/extract_sources.py` (PDF, HTML, DOCX and PPTX alike).
* **No invented exam statistics.** Every exam number is traceable to
  `project/docs/exams/`.
* **Every formula states its validity conditions**, and every equation card
  states what kind of equation it is.
* **Signs, units and `g`.** `g = 9.81 m/s²` is the course-slide value;
  `9.82 m/s²` appears in some problems. The page says which is in use.
* **Every answer is checked against the official solutions**, and the
  methodology is re-derived independently before it is published.
