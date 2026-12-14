# Curriculum Map & Source-Material Manifest — DTU 10060 Physics (PG)

Course: **DTU 10060 Physics (PG)** (also listed as 10018 Physics 1).
Polytechnical foundation, first-year, calculus-based. Exam format: multiple-choice
questions covering the whole course — 14 to 26 items depending on the paper, 2 h for the
two summer sittings and 4 h for every other graded sitting. The papers up to and including
Summer 2024 penalise wrong answers and give every item a neutral "Do not know" option;
Summer 2025, December 2024 and December 2025 do not penalise wrong answers and carry no
"Do not know" option, though a partially correct combination of options can score
positively. Authority: project/docs/exams/exam-analysis.md §2.2.

This file is the **source of truth for the curriculum**. All topic briefs,
websites, notebooks and the homepage must agree with it.

---

## 1. How the curriculum was determined

The 17-chapter structure comes from the course's own **Formula Booklet**
(`Notebooks/FormulaBooklet.pdf` and `Notebooks/FormulaBookletOrganized.pdf`),
whose table of contents is:

| # | Chapter | Mapped topic slug |
|---|---|---|
| 1 | Kinematics (uniform circular motion, relative motion) | `kinematics-1d`, `kinematics-2d` |
| 2 | Uncertainties | `uncertainties` |
| 3 | Forces | `forces` |
| 4 | Work and energy | `work-and-energy`, `energy-conservation` |
| 5 | Power | `work-and-energy` |
| 6 | Collisions | `collisions` |
| 7 | Fixed-axis rotation (moment of inertia, torque) | `rotation` |
| 8 | Angular momentum | `rotation` |
| 9 | Harmonic motion (SHM, pendulums, oscillations) | `harmonic-motion` |
| 10 | Thermodynamics (kinetic theory, 1st law, 2nd law) | `thermodynamics` |
| 11 | Gravitation | `gravitation` |
| 12 | Electric charges and fields | `electric-charges-fields` |
| 13 | Electric potential and current | `electric-potential-currents` |
| 14 | Magnetic forces and fields | `magnetic-fields-forces` |
| 15 | Application of magnetic field and forces | `magnetic-fields-forces` |
| 16 | Sources of magnetic field | `sources-magnetic-field` |
| 17 | Electromagnetic induction | `electromagnetic-induction` |

Cross-checked against the lecture slides in `Slides/`, the exercise sheets in
`Exercises and Solutions/` and `content/`, the EM week exercises, and the exam
papers in `Exams/`.

---

## 2. Topic list (21 websites)

`slug` is the directory name under `project/web/topics/`.
`notebook-dir` is the directory name under `project/notebooks/`.
Priority is assigned from actual evidence in the exam papers (see §4).

The exact source file for every topic is listed in
**`project/docs/topic-sources.json`** (key = slug). Read that file — it is
generated from the workspace by `project/tools/build_manifest.py` and always
matches the files actually on disk.

| # | slug | notebook-dir | Title | Priority | Block |
|---|---|---|---|---|---|
| 1 | `kinematics-1d` | Kinematics | Kinematics in One Dimension | HIGH | Mechanics |
| 2 | `kinematics-2d` | Kinematics | Kinematics in Two Dimensions | HIGH | Mechanics |
| 3 | `uncertainties` | Uncertainties | Uncertainties and Experimental Method | HIGH | Mechanics |
| 4 | `forces` | Forces | Forces and Newton's Laws | HIGH | Mechanics |
| 5 | `equations-of-motion` | Equations of Motion | Equations of Motion and Numerical Simulation | HIGH | Mechanics |
| 6 | `work-and-energy` | Work and Energy | Work, Energy and Power | HIGH | Mechanics |
| 7 | `potential-energy` | Work and Energy | Potential Energy and Conservative Forces | HIGH | Mechanics |
| 8 | `energy-conservation` | Energy Conservation | Energy Conservation | MEDIUM | Mechanics |
| 9 | `collisions` | Collisions | Collisions and Momentum | HIGH | Mechanics |
| 10 | `rotation` | Rotation | Rotation, Torque and Angular Momentum | HIGH | Mechanics |
| 11 | `harmonic-motion` | Harmonic Motion | Harmonic Motion and Oscillations | HIGH | Mechanics |
| 12 | `gravitation` | Gravitation | Gravitation | MEDIUM | Mechanics |
| 13 | `thermodynamics` | Thermodynamics | Thermodynamics | HIGH | Thermal physics |
| 14 | `heat-pumps` | Thermodynamics | Heat Pumps and Refrigerators | HIGH | Thermal physics |
| 15 | `sustainability-flywheels` | Sustainability | Sustainability and Flywheel Energy Storage | MEDIUM | Thermal physics |
| 16 | `electric-charges-fields` | Electromagnetism | Electric Charges and Fields | HIGH | Electromagnetism |
| 17 | `electric-potential-currents` | Electromagnetism | Electric Potential and Currents | HIGH | Electromagnetism |
| 18 | `magnetic-fields-forces` | Electromagnetism | Magnetic Fields and Forces | HIGH | Electromagnetism |
| 19 | `sources-magnetic-field` | Electromagnetism | Sources of Magnetic Fields | HIGH | Electromagnetism |
| 20 | `electromagnetic-induction` | Electromagnetism | Electromagnetic Induction | HIGH | Electromagnetism |
| 21 | `generators-motors` | Electromagnetism | Generators and Electric Motors | HIGH | Electromagnetism |

**Why these 21.** The division follows the *actual* lectures of the two
semesters that make up the course:

- **Spring half (mechanics + experimental method).** Lecture 1 *1D kinematics* →
  Lecture 2 *2D kinematics* → Lecture 3 *Usikkerheder* → Lecture 4 *Experiments* →
  Lecture 5 *Forces 1* → Lecture 6 *Application of Newton's laws* → Lecture 7
  *Equations of Motion (numerical simulation)* → Lecture 8 *Work and Energy* →
  *Potential Energy* (`Efter_10060_PotentielEnergi_F2026_2.pdf`) → Lecture 9
  *Energibevarelse* → Lecture 10 *Impacts and Conservation of Momentum* →
  Lecture 11 *Rotation 1* → Lecture 12 *Rotation 2*.
- **Autumn half (thermal physics + electromagnetism).** The `E26__01`–`E26__13`
  deck series: Thermodynamics 1 *Temperature and heat* → 2 *Kinetic gas theory* →
  3 *First law* → 4 *Second law* → *Heat pumps* (`noter-05`) → Gravity
  (`E26__06`) → Electromagnetism 7 *Charge and field* → 8 *Potential, current,
  resistance* → 9 *Magnetic forces and fields* → 10 *Field from a current* →
  11 *Electromagnets and induction* → 12 *Generators and motors* → 13 *Repetition*.

Topics that the course genuinely teaches as one lecture (potential energy,
heat pumps, generators/motors) get their own website because each has its own
deck, its own note and its own exercise set. Closely related material that
the course teaches *together* (rotation 1 + 2, the EM week exercises) is kept
together. Harmonic motion has no standalone lecture — it is taught inside
Lecture 7 — so it is documented as a synthesis topic and tied to the ODE work.

**Notebook directory note.** `kinematics-1d`/`kinematics-2d` share `Kinematics`;
`work-and-energy`/`potential-energy` share `Work and Energy`;
`thermodynamics`/`heat-pumps` share `Thermodynamics`; the five EM topics plus
`generators-motors` share `Electromagnetism`. The orchestrator creates these
directories; agents write only files whose name starts with `<slug>_` inside
them, so no two agents can collide.

### Cross-topic prerequisite edges

```
kinematics-1d ──► kinematics-2d ──► forces ──► gravitation
                    ▲                │  └──► work-and-energy ──► potential-energy
                    │                │                              │
uncertainties ─────┤                │                        energy-conservation
   (methods for every topic)         │                              │
                    │                └──────────► collisions        │
                    │                                 │             │
                    └──► equations-of-motion ──► harmonic-motion   │
                                        │                          │
                    rotation ◄───────────┴──────────────────────────┘
                        │
    thermodynamics ◄────┘   (via work-and-energy, rotation, gravitation)
    heat-pumps ◄── thermodynamics
    sustainability-flywheels ◄── work-and-energy, rotation, thermodynamics
                    electric-charges-fields ──► electric-potential-currents
                                              └──► magnetic-fields-forces
                                                     └──► sources-magnetic-field
                                                     └──► electromagnetic-induction
                                                            └──► generators-motors
```

---


<!-- BEGIN GENERATED prerequisite table -->

The table below is **generated** from `project/docs/prerequisites.json` by `project/tools/check_prerequisites.py --apply`; it is the authoritative list. The diagram above is kept for readability.

| prerequisite | → | topic |
|---|---|---|
| `kinematics-1d` | → | `kinematics-2d` |
| `kinematics-2d` | → | `forces` |
| `uncertainties` | → | `kinematics-2d` |
| `uncertainties` | → | `equations-of-motion` |
| `forces` | → | `gravitation` |
| `forces` | → | `work-and-energy` |
| `forces` | → | `collisions` |
| `work-and-energy` | → | `potential-energy` |
| `potential-energy` | → | `energy-conservation` |
| `energy-conservation` | → | `rotation` |
| `equations-of-motion` | → | `harmonic-motion` |
| `equations-of-motion` | → | `rotation` |
| `work-and-energy` | → | `thermodynamics` |
| `rotation` | → | `thermodynamics` |
| `gravitation` | → | `thermodynamics` |
| `thermodynamics` | → | `heat-pumps` |
| `work-and-energy` | → | `sustainability-flywheels` |
| `rotation` | → | `sustainability-flywheels` |
| `thermodynamics` | → | `sustainability-flywheels` |
| `electric-charges-fields` | → | `electric-potential-currents` |
| `electric-charges-fields` | → | `magnetic-fields-forces` |
| `magnetic-fields-forces` | → | `sources-magnetic-field` |
| `magnetic-fields-forces` | → | `electromagnetic-induction` |
| `electromagnetic-induction` | → | `generators-motors` |

<!-- END GENERATED prerequisite table -->

## 3. Source-material manifest

**Full machine-generated inventory: `project/docs/source-manifest.md`**
(413 files, one row per source file, with page count, extracted byte count,
extraction status and duplicate-of link; regenerated by
`project/tools/build_source_manifest.py` from `project/extracted/text/_manifest.json`,
so it cannot drift). Machine-readable per-topic lists:
`project/docs/topic-sources.json`.

### 3.0 Coverage summary

| Category | Files | Notes |
|---|---|---|
| Lecture decks — PDF slides (`Slides/`, `allSlides/`) | 153 | 22 in `Slides/`, 131 in `allSlides/`; includes the complete `E26__00`–`E26__13` Fall-2026 series, the spring "with notes" decks and the `Lecture_1..13` numbering |
| Danish HTML notes (`noter-*.html`) | 12 | self-contained course notes with LaTeX: Thermodynamics 1–5, Gravitation, EM 7–10, Generators/motors — 11 in `allSlides/` plus one copy at the workspace root |
| Danish HTML worked examples (`dex*.html`) | 19 | *dex* = worked example; deep-dive explanations, several are exam-style |
| Chapter notes (`content/`) | 32 | one PDF note per mechanics chapter |
| Exercise sheets + official solutions (`Exercises and Solutions/`, `springContent/`, `fallContent/`) | 119 | every course sheet has a matching official solution |
| Examination papers + answer keys (`Exams/`, the three `10060 Physics …` folders, `examTraining/`) | 62 | incl. `202412`, `202506`, `20251222`, `examTraining/` with worked solutions |
| Formula booklets / reference (`Formula Booklets/`, `Notebooks/`, `Unfilled Notebooks/`) | 7 | incl. the course's own `FormulaBooklet.pdf` and a `.docx` variant |
| Slide-archive index (`allSlides/Table of Contents.html`) | 1 | the HTML table of contents for the slide archive |
| Lecture decks — **PowerPoint** (`allSlides/E25__05*.pptx`, `springContent/Lecture on Rotation after.pptx`) | 3 | OOXML decks, read directly from the DrawingML; 2 are the previous autumn's (E25) week-5 thermodynamics decks, 1 is a DTU Energy rotation lecture (see §3.1) |
| Other (2 textbook scans, the Halliday–Resnick sample, the Maple cheat sheet, `kinematics.mw`) | 5 | the textbooks are reference material, for cross-checking conventions, not for mining new exercises |
| **Total (source documents)** | **413** | every row counts each file exactly once |

**Extraction status: 410 of 413 files fully extracted.** The only 3 partials
are the three large reference textbooks, which are reference material and were
deliberately limited to front matter + a sample.

**Course Python notebooks are counted separately, because they are not part of
the 413-row manifest.** They are dumped to a different store,
`project/extracted/notebooks/<slug>.txt` (44 files, indexed in `_index.json`).
65 `.ipynb` files exist in the workspace: **63 course
notebooks** in `content/`, `springContent/`, `fallContent/`,
`Exercises and Solutions/`, `Notebooks/` and `Unfilled Notebooks/`, plus
**2** in the separate `DTU-10060-Physics-Tools/` repository.  The
63 course files are **27 distinct notebooks** — 55
of them are byte-identical copies of another notebook (sha1), which is why
`content/`, `springContent/`, `Exercises and Solutions/` and
`Unfilled Notebooks/` hold the same notebook under several names.  **44
of the 63** (all of `content/`, `Exercises and Solutions/`,
`Notebooks/` and `Unfilled Notebooks/`) were dumped to text with their code
and stored outputs; the 19 in `springContent/` and `fallContent/`
were not, because each is a copy of a notebook that was already dumped.

### 3.1 Lecture decks — the two semesters

**Spring 2026 (mechanics and experimental method)**

| Deck | Topic |
|---|---|
| `Lecture 1 - Copy.pdf`, `10060_1D_kinematics_F2026_efter.pdf`, `10060_F2026_Lecture1_Kinematik_1D_prior_lecture - Copy.pdf` | kinematics-1d |
| `Lecture_Kinematics 2D - Copy.pdf`, `10060 2D kinematics_F2026_efter.pdf`, `10060_F2026_Lecture2_Kinematik_2D_with_notes.pdf`, `Lectures2_Kinematics2D_Wednesday - Copy.pdf` | kinematics-2d |
| `Lecture3_experiment 1 - Copy.pdf`, `Lecture 4_Experiments_after.pdf`, `10060 Usikkerheder_F2026_efter.pdf`, `10060 PG Lecture 4 (Natural scales) Efter.pdf`, plus the "with notes" variants | uncertainties |
| `Lecture  5_Forces 1_after.pdf`, `Lecture6_Force2_After.pdf`, `Forelæsning 6 - Anvendelse af Newtons love.pdf`, `Application of Newtons laws_after.pdf`, `10060_Newtons love_F2026_efter.pdf` | forces |
| `Lecture7_Eq of Motion_after.pdf`, `Thermo2 - Kinematic derivation.pdf`, `10060_Numerisk simulering_F2026_efter.pdf` | equations-of-motion, harmonic-motion |
| `content/Work_and_Energy/Lecture.pdf`, `Lecture 8 - Work and Energy - with notes - Copy.pdf`, `Forelæsning 8 - Arbejde og kinetisk energi.pdf`, `10060_Arbejde og Energi_Lecture 8_2_efter.pdf` | work-and-energy |
| `Efter_10060_PotentielEnergi_F2026_2.pdf` | potential-energy |
| `Lecture 9 -  energibevarelse - Copy.pdf` | energy-conservation |
| `Lecture 10 - Impacts and Conservation of Momentum - with notes - Copy.pdf`, `Forelæsning 10 - Impuls og impulsbevarelse - Copy.pdf`, `Efter_10060_Impuls_F10.pdf` | collisions |
| `Lecture 11- Rotation 1 - with notes2026.pdf`, `Lecture 12 - Rotation 2 - with notes - Copy.pdf`, `Forelæsning 11/12 Rotation og inertimomenter(2)`, `Efter_10060_Rotation1_F11.pdf`, `Efter_Rotation2_10060_F12.pdf` | rotation |
| `Physics (PF) video experiments / video data analysis / video units and dimensions.pdf` | uncertainties |

**Autumn 2026 (thermal physics and electromagnetism)**

| Deck | Topic |
|---|---|
| `E26__00__kursusoversigt` | course overview — confirms the 4-hour MCQ exam covering the whole course |
| `E26__01__temperatur_og_varme`, `E26__02__kinetisk_gasteori`, `E26__03__termodynamikkens_første_hovedsætning`, `E26__04__termodynamikkens_anden_hovedsætning` | thermodynamics |
| `noter-05-varmepumper.html`, `Lecture5_Thermo_Sustainable Theme.pdf`, `Problems_Lecture5_heatpump.pdf` | heat-pumps |
| `E26__06__gravitation`, `noter-06-gravitation`, `Lecture6_Gravity_10060` | gravitation |
| `E26__07__elektriske_ladninger_felter` / `E26__07__electric_charge_fields`, `noter-07-ladning-og-felt` | electric-charges-fields |
| `E26__08__potential_strøm_modstand`, `noter-08-potential-stroem-og-resistans`, `Lecture 8 Electric potential and Currents` | electric-potential-currents |
| `E26__09__magnetiske_kræfter_og_felter`, `noter-09-magnetiske-kraefter-og-felter`, `Lecture 9 Magnetic fields and forces` | magnetic-fields-forces |
| `E26__10__magnetfeler_fra_elektriske_strømme` / `E26__10__magnetic_fields_from_electric_currents`, `noter-10-magnetfeltet-fra-en-stroem`, `Lecture 11 Sources of Magnetic Fields` | sources-magnetic-field |
| `E26__11__elektromagneter_og_induktion`, `Lecture 12 Electromagnetic induction` | electromagnetic-induction |
| `E26__12__generatorer_og_elektromotorer`, `noter-12-generatorer-og-elektromotorer-v10` | generators-motors |
| `E26__13__repetition`, `Lecture 13 exam prep 011226` | revision across all topics |

### 3.1a The three PowerPoint decks (not PDF slides)

Three lecture decks are stored as `.pptx` rather than PDF. A PPTX is a zip of
DrawingML, so `project/tools/extract_sources.py` reads the slide text straight
out of `ppt/slides/slideN.xml` and the speaker notes out of
`ppt/notesSlides/notesSlideN.xml` — the note is matched to its slide through
the `_rels` relationship files, because `notesSlideN.xml` is *not* slide N. No
PDF is involved and no PowerPoint-compatible tool is needed.

| Deck | Slides | Notes | Topic | What it is |
|---|---|---|---|---|
| `allSlides/E25__05a__repetition_af_termodynamik__10060__alec.pptx` | 14 | 1 | thermodynamics | the **E25** week-5 *Repetition af Termodynamik* deck: the course's own end-of-block summary of its four thermodynamics chapters (zeroth law and heat transport → kinetic gas theory → first law and the four processes → second law, Carnot, entropy) |
| `allSlides/E25__05b__bæredygtig_termodynamik__10060__alec.pptx` | 39 | 22 | heat-pumps, thermodynamics, sustainability-flywheels | the **E25** week-5 *Bæredygtig Termodynamik* deck. Despite the name it is the **heat-pump** lecture (refrigerant vs. ideal gas, the vapour-compression cycle, enthalpy, the p–h diagram, COP and mass flow), with the course's learning objectives and its own poll results. The current `E26` series has **no** week-5 deck, so this is the only week-5 slide material in the workspace |
| `springContent/Lecture on Rotation after.pptx` | 106 | 0 | rotation (supplementary) | a **21 April 2026 DTU Energy** lecture on rotation — *not* a 10060 course deck. Adds the 2D-kinematics recap, rolling without slipping and the parallel-axis theorem. Its *"Example: Exam May 2022"* slides belong to that other course and are **not** counted as 10060 exam questions |

All three are cited in the corresponding briefs and in
`project/docs/topic-sources.json`. Their text extractions live in
`project/extracted/text/` with the usual `.txt` extension.

The `Reading_guide_fall_2026.pdf` states the autumn course's required reading
and which worked examples ("eksempel 5.2", "eksempel 12.9", "eksempel 13.1"…)
must be understood — it is a direct exam-relevance signal for the EM and
thermodynamics briefs.

### 3.2 Exercise sheets + official solutions

Chapter numbers refer to the course textbook (*Fundamentals of Physics*).
Every sheet below has a matching official solution — use them to verify.

| Sheet | Solution | Chapter topic | Chapter |
|---|---|---|---|
| `Problems_in_chapter_3_Physics.pdf` (13p) | `..._chapter_3_solutions_Physics.pdf` (13p) | kinematics-1d | 3 |
| `Problems_in_chapter_4_Physics.pdf` (11p) | `..._chapter_4_solutions_Physics.pdf` (14p) | kinematics-2d | 4 |
| `Problems_in_chapter_5_Physics.pdf` (7p) | `..._chapter_5_solutions_Physics.pdf` (7p) | forces | 5 |
| `Problems_in_chapter_6_Physics - Copy.pdf` (9p) | `..._chapter_6_solutions_Physics.pdf` (9p) | forces | 6 |
| `Problems_in_chapter_7_Physics.pdf` (8p) | `..._chapter_7_solutions_Physics.pdf` (13p) | work-and-energy | 7 |
| `Problems_in_chapter_8_Physics.pdf` (7p) | `..._chapter_8_solutions_Physics.pdf` (8p) | energy-conservation | 8 |
| `Problems_in_chapter_9_Physics.pdf` (9p) | `..._chapter_9_solution_Physics.pdf` (11p) | collisions | 9 |
| `Problems_in_chapter_10_Physics.pdf` (6p) | `..._chapter_10_solutions_Physics.pdf` (6p) | rotation | 10 |
| `Problems_in_chapter_11_Physics.pdf` (7p) | `..._chapter_11_solutions_Physics.pdf` (7p) | rotation | 11 |
| `Problems_Lecture5.pdf`, `Problems_Lecture5_heatpump.pdf` | — | heat-pumps | L5 |
| `Thermodynamics 1..4 Problems.pdf` | `Thermodynamics 1..4 Solutions.pdf` (+ `_Answers` variants) | thermodynamics | T1–T4 |
| `Theme Day 1 problems.pdf` (5p) | — | sustainability-flywheels | — |
| `Exercises-EM-week1..6.pdf` | `...-solutions.pdf` (w6 = `-w-solutions.pdf`) | EM block | weeks 1–6 |
| `Problems in uncertainty.ipynb` | `Problems in uncertainty Solutions.ipynb` | uncertainties | — |
| `Problems in experiments.ipynb` | `Problems in experiments Solutions.ipynb` | uncertainties | — |
| `Simulation Problems.ipynb` | `Simulation Problems Solutions.ipynb` | equations-of-motion | — |
| `Problems in Gravitation.ipynb` | `Solutions in Gravitation.ipynb` | gravitation | — |

Also present (duplicate copies of the above, verified identical content):
`Exercises and Solutions/Combined exams and solutions.pdf` (4.1 MB) — a
concatenation; use the individual files instead. `springContent/` holds a
second full copy of every chapter sheet, including three different official
solution files per chapter (`_answers_`, `_solutions_`, `_solution_`) — useful
when one rendering is illegible.

### 3.3 Examination papers and training material

| File | Pages | Content |
|---|---|---|
| `201705 English - Exam.pdf` | 16 | 15 MCQ, Physics 1 (10018), 4 h, 20 May 2017 |
| `201705 English - Answers extra.pdf` | 4 | worked answers / extra notes |
| `201705 Dansk - Eksamen.pdf` / `- Løsningsforslag.pdf` | — | Danish versions of the same paper |
| `201708 English - Exam.pdf` | 14 | retake, Aug 2017 (+ Danish version and answers) |
| `201708 English - Answers extra.pdf` | 3 | worked answers |
| `201905 English - Exam.pdf` | 12 | May 2019 (+ `Answers.pdf`, image-only) |
| `202005 English - Exam.pdf` | 14 | May 2020 (no answer file) |
| `Exam_Physics_(PF)_Summer_2024.pdf` | 16 | 14 MCQ, 10060, 2 h, 23 May 2024 (+ answer key) |
| `Exam_Physics_(PF)_Summer_2025 Answers - Copy (1).pdf` | 1 | answer key (2025) |
| `10060 Fysik (PG) Physics (PF) 20250602 - Copy.pdf` | 16 | 2025 exam |
| `202412 - Exam.pdf` / `202412 - Answers.pdf` | — | December 2024 exam + answer key |
| `202506 - Exam - Copy.pdf` / `202506 - Answers.pdf` | — | June 2025 exam + answer key |
| `10060 Fysik (PG) Physics (PF) 20251222.pdf` | — | December 2025 exam |
| `all quizzes.pdf` | 9 | quiz collection with solutions |
| `examTraining/Exam_training_Physics_PF_10060_2025.pdf` + solutions | — | full exam-training paper **with worked solutions** |
| `examTraining/Exam_training_Physics_PF_10062_2025_solutions.pdf` | — | another training paper with solutions |
| `examTraining/Eksamenstræning_Fysik_PG_10060_2025 - Copy.pdf` + `_løsninger.pdf` | — | Danish training paper with solutions |
| `fallContent/eksamenstræning__10060_2024.pdf` + `__løsning.pdf` | — | 2024 training paper with solutions |
| `allSlides/Lecture 13 exam prep 011226.pdf` | 22 | exam-prep lecture with worked examples |

### 3.4 Formula booklets and reference

| File | Pages | Use |
|---|---|---|
| `Notebooks/FormulaBooklet.pdf` | 15 | **the course's own formula summary** — primary recall aid, defines the 17-chapter structure |
| `Notebooks/FormulaBookletOrganized.pdf` | 17 | organised variant |
| `Physics (PF) Formula Booklet.docx` | — | Word version, independently typeset — useful to confirm formulas that `pdftotext` mangles |
| `Formula Booklets/Unknown-4..7.pdf` | — | more formula sheets (filenames meaningless) |
| `DTU Physics 1 Maple Cheat Sheet.pdf` | — | Maple syntax reference (course used Maple; we use Python) |
| `ordliste_fysik.pdf` | 2 | Danish–English physics glossary |
| `University_Physics_Volume_1.pdf` | 957 | textbook, Vol 1 (Young & Freedman) |
| `University_Physics_Volume_2.pdf` | 781 | textbook, Vol 2 |
| `fundamentals-of-physics-textbook.pdf` | 1450 | textbook (Halliday/Resnick/Walker) — the one the exercises reference |

The three large textbooks were only partially text-extracted (front matter +
sample) because they are reference material, not course content. Agents should
rely on the course slides, the formula booklet and the official solutions; the
textbooks are for cross-checking conventions, not for mining new exercises.

### 3.5 Existing Python notebooks — 63 course files (27 distinct), all inspected

Extracted text: `project/extracted/notebooks/<slug>.txt`; index in `_index.json`.

| Notebook | Cells | Topic | Disposition |
|---|---|---|---|
| `content/Kinematics_1d/Kinematics1D notebook.ipynb` | 16 (12c) | kinematics-1d | **reuse** — extend and rewrite |
| `content/Kinematics_1d/Numpy notebook.ipynb` | 21 (11c) | kinematics-1d / numpy basics | **reuse** — keep as shared numpy primer |
| `content/Kinematics_2d/Kinematics 2D notebook.ipynb` | 10 (5c) | kinematics-2d | **reuse** — thin, needs expansion |
| `content/Forces/Newtons laws notebook.ipynb` | 22 (13c) | forces | **reuse** — good structure, extend |
| `content/Uncertainities/Uncertainties notebook.ipynb` | 40 (17c) | uncertainties | **reuse** — strong, keep + extend |
| `content/Uncertainities/Problems in uncertainty.ipynb` | 13 (6c) | uncertainties | **reuse** — exercise-driven |
| `content/Uncertainities/Problems in uncertainty Solutions.ipynb` | 24 (8c) | uncertainties | **reuse** — official solutions |
| `content/Experiments2/Experiments notebook.ipynb` | 12 (4c) | uncertainties | **reuse** |
| `content/Experiments2/Graphs notebook.ipynb` | 38 (25c) | uncertainties | **reuse** — 32 plots |
| `content/Experiments2/Data analysis notebook.ipynb` | 37 (23c) | uncertainties | **reuse** — 20 plots |
| `content/Experiments2/Problems in experiments.ipynb` | 20 (12c) | uncertainties | **reuse** |
| `content/Experiments2/Problems in experiments Solutions.ipynb` | 59 (29c) | uncertainties | **reuse** — official solutions |
| `content/SimulatingMotion/Simulation notebook.ipynb` | 36 (19c) | equations-of-motion | **reuse** — 27 plots |
| `content/SimulatingMotion/Simulation Problems.ipynb` | 9 (4c) | equations-of-motion | **reuse — has a stored error** |
| `content/SimulatingMotion/Simulation Problems Solutions.ipynb` | 44 (20c) | equations-of-motion | **reuse — has a stored error** |
| `content/Work_and_Energy/Work and Energy.ipynb` | 40 (21c) | work-and-energy | **reuse** — 7 plots |
| `content/Sustainability/flywheels.ipynb` | 1 (1c) | sustainability | **stub — rewrite from scratch** |
| `Exercises and Solutions/Problems in Gravitation.ipynb` | 8 | gravitation | reuse |
| `Exercises and Solutions/Solutions in Gravitation.ipynb` | 23 (10c) | gravitation | reuse |
| `Exercises and Solutions/Simulation notebook.ipynb` | 36 (19c) | equations-of-motion | reuse — same notebook as `content/SimulatingMotion/Simulation notebook.ipynb` |
| `Exercises and Solutions/Simulation Problems.ipynb` | 9 (4c) | equations-of-motion | reuse — same notebook as the `content/` copy |
| `Exercises and Solutions/Simulation Problems Solutions.ipynb` | 44 (20c) | equations-of-motion | reuse — same notebook as the `content/` copy |
| `Exercises and Solutions/Problems in experiments.ipynb` | 20 (12c) | uncertainties | reuse — same notebook as the `content/` copy |
| `Exercises and Solutions/Problems in experiments Solutions.ipynb` | 59 (29c) | uncertainties | reuse — same notebook as the `content/` copy |
| `Exercises and Solutions/Problems in uncertainty.ipynb` | 13 (6c) | uncertainties | reuse — same notebook as the `content/` copy |
| `Exercises and Solutions/Problems in uncertainty Solutions.ipynb` | 24 (8c) | uncertainties | reuse — same notebook as the `content/` copy |
| `Notebooks/physics_python_cheatsheet.ipynb` | 39 (30c) | cross-topic | **reuse** — general Python/numpy/physics idiom reference |
| `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` | 27 (14c) | multi-topic | **reuse** — already a mini-toolkit; good model to follow |
| `Notebooks/Physics_Winter_Exam_2024-a-Carl_Johan.ipynb` | 4 (2c) | exam drill | review |
| `Notebooks/exam.ipynb`, `Notebooks/mynotebook.ipynb`, `Notebooks/new.ipynb` | 2 / 4 / 3 | scratch | **no content value** — ignore |
| `Unfilled Notebooks/*` (13 files) | — | all | student copies of the `content/` notebooks — use as a second source of course expectations, do not duplicate |
| `springContent/*` (16 files) | — | all | second copies of the `content/` notebooks (14 byte-identical, 2 that differ); already dumped to text through the `content/` originals, so not dumped again |
| `fallContent/*` (3 files) | — | gravitation | copies of the two gravitation notebooks in `Exercises and Solutions/` (byte-identical) |
| **Total** | **63 files, 27 distinct** | | every `.ipynb` in the course workspace |

**Known defects to fix:** `content/SimulatingMotion/Simulation Problems.ipynb`
and `.../Simulation Problems Solutions.ipynb` each contain a stored error
output. `content/Sustainability/flywheels.ipynb` is a single empty cell.

### 3.6 Image-only scans — transcribed by the vision pass

17 PDFs have **no text layer** (400 dpi scans). 14 of them are the weekly
handwritten problem sets `allSlides/2026XXXX - Opgaver fra forelæsningen.pdf`
(dated 2026-09-02 → 2026-12-02) — one set per week of the autumn course.
`pdftotext` returns nothing and Tesseract OCR fails on the handwriting and
sketches. All 35 scanned pages were therefore rendered to JPEG at 2000 px and
transcribed by a dedicated vision pass into
`project/extracted/text/opgave-transcripts/<page>.md` — 35 transcripts, 7 500+
words, each problem carrying its **Given**, **Find** and the **solution as
written on the sheet**, with every numeric value preserved exactly.

The transcripts reproduce the sheets faithfully; where the handwriting is
ambiguous the transcriber wrote `[illegible]` rather than guessing, and where
the sheet's own arithmetic is internally inconsistent it was transcribed as
written and flagged. Every legibility problem the transcribers raised is
listed in `project/docs/opgave-transcription-notes.md`.

The three remaining image-only PDFs are `Exams/201905 English - Answers.pdf`
(1p, the answer key IS in its text layer), `allSlides/Kaspers slide.pdf` (1p)
and `fallContent/Exercises-EM-week1-correct-answers.pdf` (1p). The last two
are not course content and are documented as such.

---

## 4. Examination cross-reference

Full analysis: `project/docs/exams/exam-analysis.md` (written by the
exam-analysis agents). Summary of what is known from direct inspection:

- **Format** across all papers: multiple-choice questions answered in an online
  task module and judged as a whole — CampusNet in the two 2017 papers, the DTU
  Inside task module in 2019 and 2020; the 2024 and 2025 papers do not state a
  submission mechanism in their extracted text. The **item count varies from 14
  to 26**: 15 (May 2017), 15 (August 2017), 19 (May 2019), 18 (May 2020), 14
  (Summer 2024), 15 (Summer 2025), 26 (December 2024), 24 (December 2025). The
  **marking rule changed regime in Summer 2025**: the papers up to and
  including Summer 2024 penalise wrong answers and give every item a neutral
  "Do not know" option, while Summer 2025, December 2024 and December 2025 do
  not penalise wrong answers and carry no "Do not know" option — but a
  partially correct option combination can score positively. Some questions
  have several correct options; several papers use a **shared stem** for two or
  more consecutive questions. (Authority: `project/docs/exams/exam-analysis.md`
  §4 and the per-paper fragments in `project/docs/exams/papers/`. The earlier
  description of the course format as "14–15 multiple-choice questions with
  negative marking" was true only of the earlier papers, and was corrected in
  `project/docs/CONVENTIONS.md` §3.)
- **Question types observed:** read a graph and deduce a derivative (2017 Q1);
  multi-part uncertainty propagation with a shared stem (2024 Q1–Q2);
  superposition of electric fields (EM week 1–2); ranking potentials at four
  points; charged-particle motion in a magnetic field; velocity selector;
  magnetic field of a circular loop on its axis; motional emf / generator.
- **The exam covers the whole course.** Mechanics and thermodynamics questions
  coexist with electromagnetism questions in the same paper, so the homepage
  must expose cross-topic navigation prominently.

---

## 5. Priority assignment (final)

**HIGH** — `kinematics-1d`, `kinematics-2d`, `uncertainties`, `forces`,
`equations-of-motion`, `work-and-energy`, `potential-energy`, `collisions`,
`rotation`, `harmonic-motion`, `thermodynamics`, `heat-pumps`,
`electric-charges-fields`, `electric-potential-currents`,
`magnetic-fields-forces`, `sources-magnetic-field`,
`electromagnetic-induction`, `generators-motors`

**MEDIUM** — `energy-conservation`, `gravitation`, `sustainability-flywheels`

**LOW** — none at topic level. (Sub-content within topics is graded
HIGH/MEDIUM/LOW in each topic brief.)

Rationale: every HIGH topic has either a dedicated exercise sheet with official
solutions or direct evidence in at least one exam paper. The MEDIUM topics have
exercise sheets but thinner exam evidence.

**Important cross-cutting fact.** The course overview deck `E26__00` states that
the exam is *"4 timers eksamen, multiple choice spørgsmål i stof fra hele
kurset (både forår og efterår)"* — 4 hours, multiple choice, material from the
**whole course, both spring and autumn**. So an autumn-only topic such as
`heat-pumps` or `generators-motors` is as examinable as a spring topic, and a
student who prepares only one half of the year will lose most of the paper.
Every topic website must therefore state its exam relevance in terms of
*concepts and methods*, not merely "how many questions in which paper".

---

## 6. Notebook architecture

```
project/notebooks/
  Kinematics/            # kinematics-1d, kinematics-2d
  Uncertainties/
  Forces/
  Equations of Motion/
  Work and Energy/       # work-and-energy, potential-energy
  Energy Conservation/
  Collisions/
  Rotation/
  Harmonic Motion/
  Gravitation/
  Thermodynamics/        # thermodynamics, heat-pumps
  Sustainability/
  Electromagnetism/      # 6 EM topics
  Shared Utilities/      # (empty placeholder) numpy primer, plotting toolkit
  Reference Material/    # (empty placeholder) formula booklet walkthrough, glossary
  Course Originals/      # 19 course-archive notebooks, reproduced verbatim as the
                         # course wrote them (no USER INPUTS block) - see
                         # project/docs/original-notebooks.json
```

Each topic owns `<slug>_main.ipynb` (the file the website links to) plus any
additional `<slug>_*.ipynb` files it needs. Agents only ever create files whose
name starts with their own slug, so shared directories never collide.

`Shared Utilities/` and `Reference Material/` are **empty placeholders** — no
notebook has been written into them yet. `Course Originals/` is different in kind:
it holds the 19 notebooks preserved from the original course archive, reproduced
exactly as the course wrote them, with no `USER INPUTS` block and exempt from the
nine-section structure required of the built notebooks. The decision to preserve
them is recorded in `project/docs/original-notebooks.json`.

---

## 7. Known gaps and uncertainties

1. **Lecture 13 (exam prep) and `E26__13` (repetition)** are largely recap
   decks built from figures rather than text. Their worked examples
   (uncertainty, angular momentum in a collision, grinding wheel, heat-engine
   efficiency, braking/crash) must be read from the rendered pages if their text
   is not extractable — describe them in words in the brief rather than
   inventing content.
2. **No lecture slides exist for harmonic motion** as a standalone lecture; the
   topic is taught inside the Equations-of-Motion lecture and the textbook
   chapter 9. The brief must say this explicitly and tie SHM to the ODE work.
3. **The large textbooks were not fully extracted** (deliberate). Do not mine
   them for new exercises; use them only to confirm conventions.
4. **`pdftotext` mangles subscripts, superscripts and stacked fractions.** Every
   formula taken from an extracted file must be reconstructed from context and
   cross-checked against the official solutions before publishing. The
   `.docx` formula booklet is an independent typesetting of the same content
   and is the best tie-breaker when the PDF text is ambiguous.
5. **Figures carry meaning in the EM exercises** (charge arrangements, field
   directions, circuit layouts) and in the handwritten weekly problem sets
   (sketches of charge configurations, field lines, circuit layouts). Agents
   must describe the arrangement in words and note that the original figure is
   in the source file.
6. **The 2020 and December-2025 exams have no full worked solutions** — only the
   2024/2025 answer keys and the 2017/2018 "Answers extra" files. Numerical
   answers for those years cannot be independently verified from the workspace.
7. **14 weekly problem sets (38 pages) are handwritten scans** and are handled
   by the vision-transcription pass described in §3.6.
8. **The Danish HTML notes are the best-typed source for the autumn half.**
   Their LaTeX survives extraction intact (unlike the PDFs), so whenever a
   formula is ambiguous in a deck, check the corresponding `noter-*.html`.
