# Examination Analysis — DTU 10060 Physics (PG)

**Course:** DTU 10060 Physics (PG) / 10018 Physics 1 (Polytechnical Foundation) — also listed under 10022 (Danish
editions 2017–2018), 10062 (English training key) and 10063 (December 2024 cover).

**What this document is.** The single examination reference for the course: what the papers look like, what they
cover, which traps they set, where the answer keys live, and how the 21 topic websites should be revised against
them. It synthesises the per-paper analyses in `project/docs/exams/papers/` into one place and adds the
cross-paper arithmetic.

**Evidence rule.** Every number in this file is a count of something that was actually read in the extracted
text. Where a count could not be established from what was read, the cell says so ("not found in the examined
papers", "no key", "figure not extractable") rather than carrying a plausible-sounding number. **No exam
statistic in this document is invented, extrapolated or estimated** — including the ones that would be natural to
want (how often a concept appears across the course, how many marks a topic is worth, how hard a paper is). Where
a quantity is an inference rather than an observation, the sentence says so.

---

## 1. Scope and method

### 1.1 Sources analysed

Thirteen per-source fragments in `project/docs/exams/papers/` were read, one at a time, in full, together with
the two authority documents that set the house style and the topic list. All of them are secondary analyses of
the primary sources; the primary sources themselves were read only through their `pdftotext -layout` extractions
in `project/extracted/text/`, per RULE 0 in `project/docs/CONVENTIONS.md`. **No PDF was opened for this
document.**

| Role | File | What it contributes |
|---|---|---|
| Authority / style | `project/docs/exams/exams-2024-2025.md` | The careful analysis of Summer 2024 + Summer 2025; establishes the fraction-decoding rule and the counting convention used here |
| Authority / topic list | `project/docs/CURRICULUM.md` | The 21 topic slugs, titles, priorities and blocks; the course-overview quote `E26__00`; the exam-file manifest |
| Shared contract | `project/docs/CONVENTIONS.md` | Physics-accuracy rules, "no invented statistics", RULE 0 |
| Paper fragment | `papers/201705.md` | May 2017 sitting (15 questions) |
| Paper fragment | `papers/201708.md` | August 2017 retake (15 questions) |
| Paper fragment | `papers/201905.md` | May 2019 sitting (19 questions) |
| Paper fragment | `papers/202005.md` | May 2020 sitting (18 questions) |
| Paper fragment | `papers/summer2024.md` | Summer 2024 sitting (14 questions) |
| Paper fragment (not counted) | `papers/course-10062-june2025.md` | The **course-10062** paper sat on 2 June 2025 (4 h, 25 items = 24 physics questions) with a full key in the sibling `_202506_Answers_pdf.txt`; the fragment analyses all 24, working item by item against the key. Not one of the nine counted sources in §4; see §2.2. Its Q2–Q13 are identical to the course-10060 paper, Q14–Q19 are thermodynamics and Q20–Q25 electromagnetism. |
| Paper fragment | `papers/dec2024.md` | December 2024 sitting (26 questions) |
| Paper fragment | `papers/dec2025.md` | December 2025 sitting (24 items) |
| Paper fragment | `papers/examprep.md` | Lecture 13 exam-prep deck (not a paper) |
| Paper fragment | `papers/examstraening2024.md` | December-2024 training set, Danish edition (20 questions) |
| Paper fragment | `papers/examstraening2025.md` | The same training set, second filing |
| Paper fragment | `papers/examtraining2025.md` | The same training set, English edition + its key (20 questions) |
| Paper fragment | `papers/combined.md` | Student-made "Combined exams and solutions" handout (6 papers re-presented) |
| Paper fragment | `papers/quizzes-glossary.md` | The nine course quizzes and the 65-term `ordliste_fysik` glossary |

### 1.2 How the questions were read and decoded

`pdftotext -layout` output is the only readable form of these papers, and it damages them in predictable ways.
The decoding rules below were recovered from the fragments, cross-checked against the official answer keys, and
are reused verbatim.

**The stacked-fraction rule.** A stacked fraction puts its **numerator on the line above** the option line and
its **denominator on the line below** it — or, for some options, the denominator sits **inline after the `=`**.
The rule was validated by re-deriving the official answers it touches: Summer 2024 Q13 (key **D**, `I₂ = ⅔I₁`),
Summer 2025 Q5 (key **B**), the training paper's Q12 (key **D**, `I₂ = ⅔I₁`), and May 2020 Q14 (derived **D**).
In every case the numerator-above reading reproduces the key and the inverted reading does not.

**Doubled italic glyphs.** Italic maths variables are emitted twice by the extractor, so `𝑚𝑚` is one *m*, `𝑚𝑚𝑚𝑚`
is `mm`, `𝜆𝜆` is λ, `𝑣𝑣` is v, `𝐿𝐿` is L, `𝑊𝑊` is W, `𝜏𝜏` is τ, `𝐹𝐹` is F, `𝐼𝐼` is I, `𝜔𝜔` is ω and `𝑔𝑔` is g. A
doubled token that looks like one quantity is two quantities.

**Other extraction damage.** Superscript minus signs survive in stems but vanish inside option lists; unit
fractions such as m/s sometimes extract as a bare `m` line above a bare `s`; `√` is sometimes lost entirely,
leaving only the radicand; some bold option text has a destroyed ToUnicode map and extracts as `U+FFFD`; several
papers have near-duplicate options or typographical errors that make an option ladder ambiguous.

**Figures.** Vector art and scanned drawings never extract. The figure-dependent share of each paper is: Summer
2024, 6 of 14; Summer 2025, 5 of 15; May 2017, 7 of 15; August 2017, 6 of 15; May 2019, 8 of 19; May 2020, 4 of
18; December 2024, 12 of 26; December 2025, 8 of 24; training set, 9 of 20. May 2019's eight are the two blocks
built on the only two figures in that paper (the GPS-tracked wolf's speed–time graph, Q1–Q4, and the
temperature–volume path, Q16–Q19). The December 2024 figure count is disputed inside its own fragment — 11, 12
and 9 all appear there — and is resolved to **12** in §11.3, row 16. **A figure-dependent question can usually be
reasoned about but not always scored to a letter from text alone**, and the fragments flag every such case.

### 1.3 Counting rules used in this document

1. **One question = one count.** A question with six correct options still counts as one question; options are
   never counted.
2. **Exactly one primary topic slug per question.** The slug whose learning objective the question primarily
   assesses. Where two topics are equally at home, the physical context decides *unless the generic skill is the
   point of the question*. Secondary topics are noted in the fragments but never counted.
3. **Administrative items are reported separately.** The Danish/English language selector that opens the Summer
   2025 and December 2025 papers is counted as an item but is not a physics question, and it is excluded from the
   topic totals in §4.
4. **Shared stems are counted per item.** A stem reused across two, three or four questions (May 2017 Q8–Q9 and
   Q10–Q12; August 2017 Q10–Q11 and Q12–Q15; Summer 2024 Q1–Q2 and Q8–Q10; May 2019 Q1–Q4 and Q16–Q19; May 2020
   Q5–Q6, Q7–Q10, Q11–Q12 and Q15–Q18; December 2025 Q16–Q18, Q21–Q22 and Q23–Q24; training set Q15–Q17) yields
   several counts, because each is a distinct item with its own answer.
5. **A document that re-presents another document adds no new questions.** The combined handout and the second
   filing of the training set are handled this way; see §3.2.
6. **`other` is used only where no curriculum slug fits** (off-curriculum fluid mechanics and administrative
   items). It is not a dumping ground for judgement calls — every borderline assignment is flagged in §11.

### 1.4 What could not be inspected

* Every figure in every paper (the drawings that several questions are *about*).
* Two of the nine quiz pages carry no text layer at all; the entire body of the quiz collection is raster, so no
  quiz item could be read.
* The May 2020 and December 2025 papers have **no answer key anywhere in the workspace**, so every letter for
  those 42 items (41 of them physics questions) is derived rather than official.
* The 14 of 33 pages of the combined handout that have no text layer.
* The single complete quiz sentence in the corpus is the pure-rolling relation on page 7 of `all quizzes.pdf`;
  everything else in that document is a heading.

---

## 2. Exam format

### 2.1 What the papers themselves state

Quoted from the front matter of the papers, as read in the fragments.

**Summer 2024 (14 questions):**

> "The set consists of 14 multiple-choice questions. Incorrect answers lower the assessment.
> The answer "Do not know" is neutral. Some questions have one correct answer, in others the
> correct answer is a combination of several options."

**Summer 2025 (15 items):**

> "The set consists of 15 multiple choice questions. Wrong answers do not count negatively in
> the assessment. Some questions have a single correct answer, and in others the correct reply
> is a combination of several answers. Partially correct answers may contribute positively in
> the assessment."

**December 2024 (26 questions):** "The set consists of 26 multiple-choice questions"; "Some questions have one
correct answer, while others require a combination of multiple correct options"; wrong answers are not penalised
and partially correct answers contribute positively.

**December 2025 (24 items):** "Sættet består af 24 multiple choice spørgsmål"; "Nogle spørgsmål har ét korrekt
svar, i andre er det rigtige svar en kombination af flere svarmuligheder"; "Forkerte svar trækker ikke ned i
bedømmelsen"; partially correct option combinations may add credit.

**May 2017 and August 2017 (15 questions each):** "In some questions a single option is the correct answer, in
other questions the correct answer is a combination of several options"; "Wrong answers deduct in the
evaluation"; "Aids allowed: All aids allowed"; "Exam duration: 4 hours".

**May 2019 and May 2020:** 4 hours; "All aids allowed"; all items must be answered and an unanswered item is
scored as "Do not know"; wrong answers carry a negative impact; the boilerplate warns that in some questions the
right answer is a combination of several answers. May 2020 additionally required **an uploaded file with short
arguments/equations supporting the answers**.

**Course overview (`E26__00`, quoted in `CURRICULUM.md` §5):**

> "4 timer eksamen, multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)"

— 4 hours, multiple choice, material from the **whole course, both spring and autumn**.

### 2.2 Format comparison across the graded papers

| Feature | May 2017 | Aug 2017 | May 2019 | May 2020 | Summer 2024 | Summer 2025 | Dec 2024 | Dec 2025 |
|---|---|---|---|---|---|---|---|---|
| Items | 15 | 15 | 19 | 18 | 14 | 15 | 26 | 24 |
| Physics questions | 15 | 15 | 19 | 18 | 14 | 14 | 26 | 23 |
| Duration | 4 h | 4 h | 4 h | 4 h | **2 h** | **2 h** | 4 h | 4 h |
| Negative marking | yes | yes | yes | yes | yes | **no** | **no** | **no** |
| Partial credit | not stated | not stated | not stated | not stated | key note | yes | yes | yes |
| "Do not know" option | every item | every item | every item | every item | every item | **none** | **none** | **none** |
| Multi-correct items | 3 | 4 | 0 as keyed | 0 | 4 | 1 | 8 | 11 |
| Options per item | 4–9 | 5–13 | 5–9 | 3–7, plus "Don't know" | 4–9, plus escape | 2–10 (A–J), no escape | 5–12 | 2–10 |
| Language | EN + DK editions | EN + DK editions | EN only | EN only | EN only | DK + EN side by side | EN only | DK + EN side by side |
| Shared stems | 2 groups | 2 groups | 2 groups of 4 | 4 groups | 2 groups | none | **none** | 3 groups |
| Uploaded argument file | no | no | no | **yes** | no | no | no | no |
| Answer key | yes, worked | yes, worked | yes, letters | **none** | yes, letters | yes, letters (Q1 missing) | yes, letters | **none** |

**A second paper was sat on the same day.** The "Summer 2025" column above is the **course-10060**
paper, `Exams/10060 Fysik (PG) Physics (PF) 20250602 - Copy.pdf` — 2 hours, 15 questions, and the
only June-2025 paper in the `Exams/` folder. The workspace also holds a **course-10062** paper for the
same date, `.../202506_Exam_Copy_pdf.txt` (26 pages) — **4 hours, 25 questions**, with a complete
answer key for Q2–Q25. The two papers share their front matter and their questions **Q2–Q13 verbatim**
(the `Question 8` heading is lost in both extractions) and then diverge: the 10060 paper ends with two
mechanics items (Q14 the work-scaling question — a box pushed across a frictionless floor, `W₁` for
distance `d` in time `t`, what work `W₂` for the same `d` in time `3t`; Q15 a disc dropped onto a
rotating disc, asking which graph of the total mechanical energy is possible), while the 10062 paper
continues with Q14–Q19 (six thermodynamics items), Q20–Q25 (six electromagnetism items) and
therefore contains **no** mechanics item after Q13.

**Counting convention.** The per-topic counts in §4.1 and §4.2 cover the **nine sources listed in
§1.1** — the eight graded papers above plus the training set — and the course-10062 paper is **not**
one of them, so no figure in this document changes. Its items are nevertheless real exam material and
are cited directly, with the course number, in the topic briefs that they concern (`thermodynamics`
§11.2 counts six of them; `generators-motors` §12 cites Q24–Q25). Any citation of "2025-06 Q16" or
higher therefore means the **course-10062** paper.

**The course-10062 paper now has a fragment.** `papers/course-10062-june2025.md` analyses all 24 of
its physics questions item by item against the answer key: the format (4 h, 25 blocks with Q1 a
language selector, **no negative marking**, 7 multi-answer items carrying 40 keyed letters in
total), the topic distribution (thermodynamics 6, electric-charges-fields 3, kinematics-1d 3, then
two each for kinematics-2d, collisions, forces and electromagnetic-induction, and one each for
uncertainties, harmonic-motion, rotation and magnetic-fields-forces), and the six items whose
figures the text extraction drops (Q6, Q9, Q10, Q21, Q22, Q24). Every independently derivable answer
was reproduced from the stem text and checked against the key; the fragment also records the two
honest discrepancies — the key's header says "10060" although the paper is course 10062, and Q20's
surface charge density is printed with the wrong unit prefix (mC where nC is meant) — and states
plainly that Q15's printed values are self-consistent. The fragment is **not** counted in §4.

Notes on the two rows that changed most:

* **Shared stems.** May 2017 has two stem groups (Q8 continues into Q9 on the same two-rod pendulum; Q11 and Q12
  each continue Q10 on the same bullet-and-cylinder system). August 2017 has two as well: a two-item group (Q11
  continues Q10) and a four-item group (Q12–Q15 all continue each other on **one** p–V diagram). December 2024
  has **no** shared stems and no continuation headers anywhere in the extracted text — every one of its 26 items
  is self-contained.
* **Options.** Summer 2025's ceiling is **ten options (A–J)**: Q3 and Q4 both run A–J, and Q7, Q9, Q11 and Q13
  run A–I. There is no escape option in that paper. Its smallest item is the two-option language selector at Q1.
  December 2025 has the same 2–10 span, and eleven of its items are labelled MULTIPLE ANSWER — one of which, Q16,
  asks for two letters (one acceleration and one speed) inside a shared stem.
* **Multi-correct items.** The counts are the number of *items* with a combination answer, not the number of
  correct letters: May 2017 (Q6, Q14, Q15), August 2017 (Q2, Q6, Q7, Q14), Summer 2024 (Q2, Q4, Q6, Q7), Summer
  2025 (Q13), December 2024 (Q3, Q7, Q10, Q14, Q18, Q21, Q25, Q26), December 2025 (11 items), and the training
  set (Q5, Q7, Q15, Q18). May 2019 and May 2020 have no combination answer **as keyed**, although May 2020's
  front matter warns that one may exist.

### 2.3 Where the sources disagree — stated, not resolved silently

* **Duration: 2 h or 4 h.** The two summer sittings (May 2024, June 2025) ran for two hours; every other graded
  sitting ran for four, and the course overview says four. The most defensible reading is that the summer
  sittings were shortened, and that the **four-hour December sitting is the format to plan for**. The workspace
  does not contain an explicit statement of which format the next sitting will use; `E26__00` and the two
  December papers are the best evidence available, and the exam plan (`eksamensplan.dtu.dk`, linked from the
  exam-prep deck) is the authoritative source that is not in the workspace.
* **Negative marking: present or absent.** Present in 2017 (both), 2019, 2020 and Summer 2024. Absent from
  Summer 2025, December 2024 and December 2025, where partially correct multi-select answers can score
  *positively*. This is a genuine change of
  regime, not a transcription difference: the Summer 2025 front matter says so in plain words. **A student who
  trains on the Summer 2024 decision rule (penalise every uncertain guess) will misplay a December paper.**
* **"Do not know":** present in every item of the 2017, 2019, 2020 and Summer 2024 papers; removed entirely from
  Summer 2025, December 2024 and December 2025. Verified by searching the extracted text of all three later
  papers: zero occurrences.
* **Question count.** `CONVENTIONS.md` §3, `CURRICULUM.md` §4 and the `CURRICULUM.md` header paragraph used to
  summarise the format as "14–15 multiple-choice questions … negative marking … 'Do not know' is neutral … 2–4
  hours". That summary was **stale**: December 2024 has 26 items and December 2025 has 24, both without negative
  marking and without a "Do not know" option. **All three summaries have since been corrected** — `CONVENTIONS.md`
  §3 now gives "The item count varies from 14 to 26 across the eight graded sittings" and the full regime change,
  `CURRICULUM.md` §4 repeats the corrected rule and notes that the old description "was corrected in
  `project/docs/CONVENTIONS.md` §3", and the `CURRICULUM.md` header now states the same rule. §2.2 of this
  document is the authority.
* **Course number.** The English 2017/2018/2019/2020 papers print **10018**; the Danish 2017 and 2018 papers and
  their keys print **10022**; the 2024 and 2025 papers print **10060**; the December 2024 cover prints **10063**;
  the English training key is filed under **10062**. These are the same course under different administrative
  codes, not different examinations.

### 2.4 Does the exam cover both semesters?

**Yes.** The course overview says the material is "fra hele kurset (både forår og efterår)". The evidence in the
papers agrees, and the strongest evidence is the two December sittings, which are not half-papers:

* **December 2024:** questions 1–10 are mechanics and experimental method, 11–18 are thermal physics, 19–26 are
  electromagnetism. Sixteen of 26 questions are from the autumn half.
* **December 2025:** the paper's own block statement puts mechanics and experimental method at Q2–Q9 (8 items),
  thermal physics at Q10–Q15 (6 items) and electromagnetism at Q16–Q24 (9 items), with one administrative item at
  Q1. Counted by curriculum slug, the last block is **eight** electromagnetism items, not nine: Q16 opens the
  shared stem Q16–Q18, but its physics is one-dimensional kinematics (a charged ball released in a uniform
  electric field). The paper's own block count and the slug count are both reported, and are not merged.

Conversely, the two summer sittings (2024, 2025) contain **no electromagnetism at all**, and May 2017, August
2017, May 2019 and May 2020 are almost entirely mechanics with a small thermal block. The practical consequence
is in §8: the autumn topics must be revised because the December sittings test them heavily, not because the
summer sittings do.

---

## 3. Master paper inventory

### 3.1 The sources

| Source | Date | Language | Questions | Physics questions | Answer key | Coverage |
|---|---|---|---|---|---|---|
| **Past paper** — `201705.md`, May 2017 | Sat 20 May 2017 | EN + separate DK edition | 15 | 15 | Yes — "Answers extra", 4 pp, summary letters **and** worked derivations, both languages | kinematics-1d ×2, forces ×2, gravitation, collisions ×2, rotation ×4, harmonic-motion, thermodynamics ×3 |
| **Past paper** — `201708.md`, August 2017 retake | Sat 26 Aug 2017 | EN + separate DK edition | 15 | 15 | Yes — "Answers extra", 3 pp, summary letters + worked derivations | kinematics-1d ×2, kinematics-2d, forces ×2, collisions ×2, rotation ×3, thermodynamics ×3, heat-pumps, 1 off-curriculum fluids item |
| **Past paper** — `201905.md`, May 2019 | Sat 25 May 2019 | EN only | 19 | 19 | Yes — 1 p, **letters only**, no workings | kinematics-1d ×4, kinematics-2d, forces ×2, collisions ×3, rotation ×2, work-and-energy, energy-conservation, thermodynamics ×4, 1 off-curriculum fluids item |
| **Past paper** — `202005.md`, May 2020 | Sat 16 May 2020 | EN only | 18 | 18 | **None in the workspace** — every answer is derived | kinematics-1d, kinematics-2d ×5, forces ×6, collisions, rotation, thermodynamics ×4 |
| **Past paper** — `summer2024.md` + `exams-2024-2025.md`, Summer 2024 | Thu 23 May 2024 | EN only | 14 | 14 | Yes — 1 p, letters + "Other answers can be partially correct" | uncertainties ×3, kinematics-1d ×2, kinematics-2d, forces ×4, collisions, rotation ×3 |
| **Past paper** — `exams-2024-2025.md`, Summer 2025 | Mon 2 Jun 2025 | DK + EN side by side | 15 | 14 (Q1 = language selector) | Yes — 1 p, letters; **no entry for Q1** | uncertainties, kinematics-1d ×3, kinematics-2d, forces ×2, collisions ×2, rotation ×2, harmonic-motion ×2, work-and-energy |
| **Past paper** — `dec2024.md`, December 2024 | Sat 14 Dec 2024 | EN only | 26 | 26 | Yes — 1 p, letters; 8 multi-answer items, 41 letters keyed | uncertainties ×2, kinematics-1d, forces ×3, collisions, gravitation, rotation, harmonic-motion, thermodynamics ×6, heat-pumps ×2, and all **five** EM topics examined (×1, ×1, ×4, ×1, ×1) |
| **Past paper** — `dec2025.md`, December 2025 | Mon 22 Dec 2025 | DK + EN side by side | 24 | 23 (Q1 = language selector) | **None anywhere in the workspace** — every letter derived | kinematics-1d ×2, kinematics-2d, uncertainties ×2, forces ×2, work-and-energy, rotation, thermodynamics ×4, heat-pumps ×2, electric-charges-fields ×2, electric-potential-currents, magnetic-fields-forces ×2, sources-magnetic-field, electromagnetic-induction ×2 |
| **Training set** — `examstraening2024.md`, Danish edition | header says December 2024; no calendar date | DK only | 20 | 20 | Yes — embedded in a 22 pp official solution document (bold marks + a prose sentence per question) | uncertainties, kinematics-1d ×2, kinematics-2d, forces ×3, energy-conservation, potential-energy, gravitation, rotation ×2, thermodynamics ×5, electric-charges-fields, magnetic-fields-forces ×2 |
| **Training set** — `examstraening2025.md`, second filing | as above | DK only | (20) | (20) | (same solution document) | (same) — **duplicate, byte-identical PDF** |
| **Training set** — `examtraining2025.md`, English edition + key | header says December 2024; filenames say 2025 | EN (Danish page furniture) | (20) | (20) | Yes — from `Exam_training_Physics_PF_10062_2025_solutions.pdf` (25 pp), filed under **course 10062** | (same 20 questions) — **same paper, different language edition** |
| **Training material** — `examprep.md`, Lecture 13 exam-prep deck | lecture dated 1 Dec 2026 | EN | 0 | 0 | None | 12 readable content items: thermodynamics ×5, rotation ×4, uncertainties ×2, kinematics-1d ×1 — a revision deck, not a paper |
| **Training material** — `combined.md`, "Combined exams and solutions" handout | prepared for the summer test 2026 | exam content EN, contents page in Russian | 0 new | 0 new | No key of its own; it points at the official keys | 21 recoverable re-presentations of items from the 2019, 2020, 2024 and 2025 papers |
| **Course self-test** — `quizzes-glossary.md`, quiz collection + glossary | no date in either document | quiz titles EN; glossary DK/EN bilingual | 0 | 0 | None extractable (claimed "with solutions" in `CURRICULUM.md` §3.3, but the solutions are raster) | 9 course quizzes (8 of the 21 topics); 65 glossary terms (10 of the 21 topics + 7 off-curriculum) |

### 3.2 Three documents that must not be double-counted

**(a) The three training-set fragments are one 20-question paper.** `examstraening2024.md`,
`examstraening2025.md` and `examtraining2025.md` describe the *same* training set. The first two are
byte-identical PDFs under two filenames (`md5 9a78be2e…` for the paper, `b2a9401a…` for the solution). The third
reads the English edition, which the first fragment mistakenly reported as non-existent. That claim is wrong, and
it is settled by direct inspection of the two extractions: the Danish paper
(`fallContent_eksamentræning__10060_2024.pdf`) and the English paper
(`examTraining/Exam_training_Physics_PF_10060_2025.pdf`) carry the same front matter, the same "20
multiple-choice questions" statement and the **same option lists, letter for letter, value for value** — e.g. Q1
options A–J run `141 ± 1 N`, `20 ± 2 N`, `20.4 ± 0.2 kN`, `20 ± 2 kN`, `20400.00 ± 0.08 N`, `40 ± 2 kN`, `140 ±
30 kN`, `20.4 ± 2.1 kN`, `20. ±2.1 kN`, and then "Don't know" in the English edition against "Ved ikke" in the
Danish one. **Resolution: the training set counts once, as 20 questions.** Its two language editions and its two
solution documents are listed as separate sources in §3.1 but contribute a single column to §4.

**(b) The combined handout re-presents six papers.** Its 21 recoverable items are all re-appearances of questions
that are counted in rows 3, 4, 5 and 6 above (May 2019, May 2020, Summer 2024, Summer 2025). It is a revision
pointer, not a new sitting, and **adds zero questions** to the totals.

**(c) The exam-prep deck is a lecture.** `Lecture 13 exam prep 011226.pdf` contains no question numbers, no
option lists and no answer key. Its 12 readable content items are worked examples, not exam items, and are also
excluded from the totals.

### 3.3 Master totals

| Population | Count |
|---|---|
| Graded past-paper items (8 distinct sittings) | 15 + 15 + 19 + 18 + 14 + 15 + 26 + 24 = **146** |
| — of which administrative language-selector items | **2** (Summer 2025 Q1, December 2025 Q1) |
| — **physics questions in the graded papers** | **144** |
| Training set, counted once | **20** |
| **Total distinct physics questions in the corpus** | **144 + 20 = 164** |
| Total distinct items incl. administrative | **166** |
| Items that carry no curriculum slug (2 off-curriculum fluid-mechanics questions + 2 administrative) | **4** |
| Physics questions mapped onto the 21 slugs | **162** |

The three questions the workspace cannot answer to a letter at all are May 2020 Q1–Q3 (pure figure options);
every other item in the corpus has a keyed letter or a derived letter recorded in its fragment.

---

## 4. Topic coverage across all papers

### 4.1 The master table

"Papers" names the sources in which the topic appears, using the short labels of §3.1. Counts are sums of the
per-paper tables in the fragments, with the two documented resolutions applied (Summer 2024 Q6 → `uncertainties`;
the three training fragments counted once). Every count below is reproducible from the matrix in §4.2.

| Topic slug | Title | Priority | Papers appearing in | Total questions | Representative questions |
|---|---|---|---|---|---|
| `thermodynamics` | Thermodynamics | HIGH | May 2017, Aug 2017, May 2019, May 2020, Dec 2024, Dec 2025, Training | **29** | Aug 2017 Q15 (Carnot limit from a cycle), May 2019 Q17 (adiabatic leg), Dec 2024 Q15 (heat into a diatomic gas), Dec 2025 Q13 (sign of ΔE on three legs), Training Q16 (volume at a point on a cycle) |
| `forces` | Forces and Newton's Laws | HIGH | May 2017, Aug 2017, May 2019, May 2020, Summer 2024, Summer 2025, Dec 2024, Dec 2025, Training | **26** | Summer 2024 Q7–Q10 (four-item free-body block), May 2020 Q11–Q12 (lamp on two strings), Dec 2024 Q5 (friction flips when the block reverses), Training Q9 (rope load shared by two boxes) |
| `kinematics-1d` | Kinematics in One Dimension | HIGH | May 2017, Aug 2017, May 2019, May 2020, Summer 2024, Summer 2025, Dec 2024, Dec 2025, Training | **19** | May 2019 Q1–Q4 (one speed–time graph, four questions), Summer 2025 Q5 (boat in a current), Dec 2024 Q1 (velocity from an acceleration–time graph), Training Q3 (position from area under v–t) |
| `rotation` | Rotation, Torque and Angular Momentum | HIGH | May 2017, Aug 2017, May 2019, May 2020, Summer 2024, Summer 2025, Dec 2024, Dec 2025, Training | **19** | May 2017 Q10–Q12 (bullet into a cylinder), Summer 2024 Q13 (I₂ from a common ω), Summer 2025 Q13 (torque sign on a sliding ball), Dec 2024 Q10 (angular momentum about a fixed origin), Training Q12 (second disc dropped on a spinning disc) |
| `collisions` | Collisions and Momentum | HIGH | May 2017, Aug 2017, May 2019, May 2020, Summer 2024, Summer 2025, Dec 2024 | **12** | May 2019 Q11 (bob completes a vertical circle after an elastic hit), Summer 2025 Q11 (spring-separated unequal masses), Summer 2025 Q12 (energy split in fusion), Dec 2024 Q8 (spacecraft docking) |
| `kinematics-2d` | Kinematics in Two Dimensions | HIGH | Aug 2017, May 2019, May 2020, Summer 2024, Summer 2025, Dec 2025, Training | **11** | Aug 2017 Q3 (ball dropped from a flying plane), Summer 2024 Q5 (nine projectile trajectories), Summer 2025 Q7 (centrifuge rotor radius), May 2020 Q2 (Δv/Δt for the Moon) |
| `uncertainties` | Uncertainties and Experimental Method | HIGH | Summer 2024, Summer 2025, Dec 2024, Dec 2025, Training | **9** | Summer 2024 Q1–Q2 (uncertainty of a fall time + a shared stem), Dec 2024 Q2 (correlated errors in two velocities), Dec 2025 Q4 (quadrature through R = ρl/A), Training Q1 (F = ma with a quoted uncertainty) |
| `magnetic-fields-forces` | Magnetic Fields and Forces | HIGH | Dec 2024, Dec 2025, Training | **8** | Dec 2024 Q21 (what field can hold a negative charge in orbit), Dec 2024 Q23 (velocity selector), Dec 2024 Q24 (magnetic force balancing a pulley load), Training Q19 (net force on a loop beside a wire) |
| `heat-pumps` | Heat Pumps and Refrigerators | HIGH | Aug 2017, Dec 2024, Dec 2025 | **5** | Aug 2017 Q15 (Carnot efficiency of a cycle's reservoir pair), Dec 2024 Q13 (freezer efficiency against the Carnot limit), Dec 2024 Q17 (COP of a refrigerator = COP of a heat pump − 1), Dec 2025 Q10 (time to freeze a litre of water) |
| `harmonic-motion` | Harmonic Motion and Oscillations | HIGH | May 2017, Summer 2025, Dec 2024 | **4** | May 2017 Q9 (period of a compound pendulum from I and r_CM), Summer 2025 Q3 (T ∝ k^α from a log–log fit), Summer 2025 Q10 (pendulum tension at the horizontal), Dec 2024 Q4 (finite-amplitude pendulum period) |
| `electric-charges-fields` | Electric Charges and Fields | HIGH | Dec 2024, Dec 2025, Training | **4** | Dec 2024 Q20 (string tension of a block in a uniform field), Dec 2025 Q17–Q18 (field direction and magnitude from a falling ball), Training Q18 (field at the centre of a square of charges) |
| `gravitation` | Gravitation | MEDIUM | May 2017, Dec 2024, Training | **3** | May 2017 Q3 (planet radius from a drop timing), Dec 2024 Q9 (Earth at a focus of an ellipse), Training Q10 (orbital radius from a period) |
| `work-and-energy` | Work, Energy and Power | HIGH | May 2019, Summer 2025, Dec 2025 | **3** | May 2019 Q7 (work done while lowering a box), Summer 2025 Q14 (work scaling with time), Dec 2025 Q8 (work–energy for a cyclist) |
| `electromagnetic-induction` | Electromagnetic Induction | HIGH | Dec 2024, Dec 2025 | **3** | Dec 2024 Q26 (induced current at three marked times), Dec 2025 Q23 (emf scaling with side length), Dec 2025 Q24 (emf = A·dB/dt over the loop resistance) |
| `energy-conservation` | Energy Conservation | MEDIUM | May 2019, Training | **2** | May 2019 Q10 (speed between two springs), Training Q6 (thermal energy generated by a ski jumper) |
| `electric-potential-currents` | Electric Potential and Currents | HIGH | Dec 2024, Dec 2025 | **2** | Dec 2024 Q19 (resistance ratio from R = ρL/A), Dec 2025 Q19 (potential and potential gradient at the centre of a charged triangle) |
| `sources-magnetic-field` | Sources of Magnetic Fields | HIGH | Dec 2024, Dec 2025 | **2** | Dec 2024 Q22 (two coaxial solenoids, fields at the midpoint), Dec 2025 Q20 (four straight wires at the centre of a square) |
| `potential-energy` | Potential Energy and Conservative Forces | HIGH | Training | **1** | Training Q7 (which curve is gravitational PE, which is elastic PE, for a bungee jumper) |
| `equations-of-motion` | Equations of Motion and Numerical Simulation | HIGH | — | **not found in the examined papers** | — (the only course-quiz evidence is Quiz 9, which is not an exam; see §9) |
| `sustainability-flywheels` | Sustainability and Flywheel Energy Storage | MEDIUM | — | **not found in the examined papers** | — |
| `generators-motors` | Generators and Electric Motors | HIGH | — | **not found in the examined papers** | — |
| *administrative / off-curriculum* | — | — | Aug 2017, May 2019, Summer 2025, Dec 2025 | **4** | Aug 2017 Q5 (fluid continuity + Torricelli), May 2019 Q12 (Bernoulli in a narrowing pipe), Summer 2025 Q1 and Dec 2025 Q1 (language selector) |
| **Total** | — | — | — | **166 items** | 164 physics questions + 2 administrative |

### 4.2 The arithmetic, shown

Every cell is the count from that paper's own fragment table. The nine source columns are the eight graded
sittings plus the training set (counted once); the three training-set fragments and the combined handout
contribute no column, for the reasons in §3.2.

| Topic slug | May 17 | Aug 17 | May 19 | May 20 | Sum 24 | Sum 25 | Dec 24 | Dec 25 | Train 24 | **Total** |
|---|---|---|---|---|---|---|---|---|---|---|
| `thermodynamics` | 3 | 3 | 4 | 4 | 0 | 0 | 6 | 4 | 5 | **29** |
| `forces` | 2 | 2 | 2 | 6 | 4 | 2 | 3 | 2 | 3 | **26** |
| `kinematics-1d` | 2 | 2 | 4 | 1 | 2 | 3 | 1 | 2 | 2 | **19** |
| `rotation` | 4 | 3 | 2 | 1 | 3 | 2 | 1 | 1 | 2 | **19** |
| `collisions` | 2 | 2 | 3 | 1 | 1 | 2 | 1 | 0 | 0 | **12** |
| `kinematics-2d` | 0 | 1 | 1 | 5 | 1 | 1 | 0 | 1 | 1 | **11** |
| `uncertainties` | 0 | 0 | 0 | 0 | 3 | 1 | 2 | 2 | 1 | **9** |
| `magnetic-fields-forces` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 2 | 2 | **8** |
| `heat-pumps` | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | **5** |
| `harmonic-motion` | 1 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | **4** |
| `electric-charges-fields` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 1 | **4** |
| `gravitation` | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | **3** |
| `work-and-energy` | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | **3** |
| `electromagnetic-induction` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | **3** |
| `energy-conservation` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | **2** |
| `electric-potential-currents` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | **2** |
| `sources-magnetic-field` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | **2** |
| `potential-energy` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| `equations-of-motion` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **not found** |
| `sustainability-flywheels` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **not found** |
| `generators-motors` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **not found** |
| *other (admin / off-curriculum)* | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | **4** |
| **Column total** | **15** | **15** | **19** | **18** | **14** | **15** | **26** | **24** | **20** | **166** |

Worked checks on the column totals, so that the matrix can be re-derived by hand:

* **May 2017** — 2 (kinematics-1d) + 2 (forces) + 2 (collisions) + 4 (rotation) + 3 (thermodynamics) = 13 across
  the mechanics and thermal blocks, plus 1 gravitation and 1 harmonic-motion item = **15**.
* **Aug 2017** — 2 + 1 + 2 + 2 + 3 + 3 + 1 (heat-pumps) = 14 curriculum items, plus 1 off-curriculum fluids item
  = **15**.
* **May 2019** — 4 + 1 + 2 + 3 + 2 + 1 + 1 + 4 = 18 curriculum items, plus 1 off-curriculum fluids item = **19**.
* **May 2020** — 1 + 5 + 6 + 1 + 1 + 4 = **18**, with nothing outside the six slugs.
* **Summer 2024** — 3 + 2 + 1 + 4 + 1 + 3 = **14**; `other` is empty because Q6 is resolved to `uncertainties`
  (§4.3).
* **Summer 2025** — 1 + 3 + 1 + 2 + 2 + 2 + 2 + 1 = 14 physics questions, plus 1 administrative language selector
  = **15**.
* **Dec 2024** — 1 (k-1d) + 2 (unc) + 3 (forces) + 1 (coll) + 1 (grav) + 1 (rot) + 1 (harm) + 6 (thermo) + 2 (hp)
  = 18 mechanics-and-thermal items, plus 8 electromagnetism items (1 potential-currents, 1 charges-fields, 4
  magnetic-forces, 1 sources, 1 induction) = **26**.
* **Dec 2025** — 2 + 1 + 2 + 2 + 1 + 1 + 4 + 2 = 15 mechanics-and-thermal items, plus 8 electromagnetism items,
  plus 1 administrative item = **24**.
* **Training set** — 1 + 2 + 1 + 3 + 1 + 1 + 2 + 5 = 16 mechanics-and-thermal, plus 1 gravitation = 17, plus 1
  charges-fields and 2 magnetic-forces = **20**.

Row totals are printed in the last column and sum to 166.

An independent cross-check: the two papers analysed together in `exams-2024-2025.md` §4.2 give `forces` 6,
`kinematics-1d` 5, `rotation` 5, `uncertainties` 4, `collisions` 3, `kinematics-2d` 2, `harmonic-motion` 2 and
`work-and-energy` 1 across 28 physics questions. The Summer-2024 and Summer-2025 columns of the matrix above
reproduce those numbers exactly (4 + 2, 2 + 3, 3 + 2, 3 + 1, 1 + 2, 1 + 1, 0 + 2, 0 + 1), plus one administrative
item.

### 4.3 Two resolutions that change the numbers

* **Summer 2024 Q6 (dimensional analysis).** `papers/summer2024.md` files it under `other`; `exams-2024-2025.md`
  files the same question under `uncertainties`, with `equations-of-motion` as an alternative. **Resolution:
  `uncertainties`** — the cluster file is the stated authority for these two papers, and its §7.4 gives the
  reason (dimensional analysis is taught with the experimental-method material; the skill tested is "check that a
  proposed scale has the right dimensions"). This raises `uncertainties` from 8 to 9 and empties `other` for that
  paper. Had it stayed in `other`, `uncertainties` would read 8 and `other` 5.
* **Training set Q6 and Q7.** `papers/examstraening2024.md` files Q6 under `energy-conservation` and Q7 under
  `potential-energy`; `papers/examtraining2025.md` files Q6 under `work-and-energy` and Q7 under
  `energy-conservation`. **Resolution: the `examstraening2024.md` assignment is used**, because that fragment
  read the option lists of the paper in the language the paper itself is printed in, and because its reading is
  the one that keeps `potential-energy` from having zero exam evidence across the whole corpus (§4.4). The
  alternative reading would give `work-and-energy` 4, `energy-conservation` 2 and `potential-energy` 0 instead of
  3 / 2 / 1. Both readings agree on every other topic.

Both resolutions were re-checked against the fragments for this document and both stand.

### 4.4 Topics with no exam evidence in the examined papers

Three of the 21 topics have **no** question in any of the nine distinct question-bearing sources:
`equations-of-motion`, `sustainability-flywheels` and `generators-motors`. This is stated as an absence of
evidence, not as evidence of absence. Three things are known about them, and all three point the same way: the
course overview `E26__00` says the exam covers the whole course, both halves; `generators-motors` and
`sustainability-flywheels` are HIGH- and MEDIUM-priority topics in `CURRICULUM.md`, each with its own lecture
deck, note and exercise set; and the autumn lecture sequence includes them (`E26__12` generators and motors,
`E26__13` repetition). They are also among the topics with **no course quiz** (§9) and — for `generators-motors`
and `sustainability-flywheels` — **no glossary term** (§10). The ecosystem's self-test instruments do not cover
them and the past papers do not cover them; only the lectures do. That is a gap to be filled by authored
material, not by further mining of the papers. Three further topics are thin but not empty: `potential-energy` (1
question, in the training set), `energy-conservation` (2) and `gravitation` (3) — and `gravitation` is the only
MEDIUM-priority topic in the course with any paper evidence at all.

---

## 5. Recurring question types

These are the question *shapes* that recur across the corpus. This is the section students revise from: each type
appears in at least two papers unless the Papers column says otherwise, and every entry is a paraphrase written
here rather than a quotation from the paper.

| # | Question type | How it is phrased | Physics tested | Standard trap | Papers showing it |
|---|---|---|---|---|---|
| 1 | **Free-body diagram: which arrows, and how many** | "Which of the drawn arrows belong in the free-body diagram of …?" / "How many forces act on the … box?" | Which interactions actually exist, and the direction of each | Inventing a force the situation forbids (friction on a *smooth* plane, a "force of motion", a separate "component of the pull"), or omitting a contact force needed for the motion (the top box of an accelerating stack needs friction) | Summer 2024 Q7 (seven arrows, key B/D/G) and Q8–Q10 (the same three-box stack, three answers: three, six, five forces); Aug 2017 Q4 (Atwood machine — the tension is the same on both sides) and Q6 (bead in a rotating cone); Training Q5 (the same seven-arrow figure as Summer 2024 Q7 — the course reuses the item); Dec 2025 Q6 (box on a rough slope); May 2020 Q3 (wedge between smooth walls) and Q8 (which assumptions a net-force model needs) |
| 2 | **The system versus the part** | "Find the acceleration of the **centre of mass** of …"; "find the force on the … bearing of the whole system" | Choosing the system boundary before writing Newton's law | Answering for one member of the system, or counting an internal friction force twice | Summer 2025 Q8 (answer 10 m/s² = F/(m₁+m₂); the distractors 20, 15 and 12 m/s² are the per-block accelerations); Aug 2017 Q9 (the force on a swing bearing — the M·a_cm term is the whole point) and Aug 2017 Q7 (the runner and the Earth as one system) |
| 3 | **Conservation law with a ratio twist** | "Two bodies … find the other one's speed"; "a second disc is placed on a spinning disc, find I₂"; "how is the energy split" | Momentum, energy and angular-momentum conservation with a ratio to unpick | Copying the *given* ratio straight into the answer (the angular-velocity ratio 3/5 read as the inertia ratio), or importing the equal-mass intuition into an unequal-mass problem | Summer 2024 Q13 and Training Q12 (the same disc problem, key D = ⅔I₁; ⅗I₁ and 5/3I₁ are both in the option list); Summer 2025 Q11 (2 kg and 6 kg → 3 m/s, with "1 m/s" as the equal-mass distractor) and Q12 (fusion, 20 %/80 %, with the 50/50 split as the symmetry trap); May 2017 Q6 and Aug 2017 Q7 (equal momenta, wildly unequal energies); May 2019 Q11 (√(5gl) rather than √(4gl)) |
| 4 | **Graph reading: which graph, which curve, which shape** | "Which of the graphs A–H could describe …?"; "which curve of ω against y is correct?" | Turning a formula into a *shape* before recognising it | Assuming linearity where the physics gives a square root (ω ∝ √y, not ω ∝ y), or reading a curve's value where its slope or area was wanted | Summer 2024 Q3 (area under v–t), Q5 (nine projectile trajectories), Q12 (ω against y, ∝ √y); Summer 2025 Q6 (a_y against t for a bird), Q15 (E_m against t for two spinning discs); May 2017 Q1 (a–t graph from a v–t graph) and Q15 (a T–S cycle diagram); May 2019 Q1–Q4 (one speed–time graph of a wolf, four questions — one of the five four-item shared stems in the corpus); Aug 2017 Q2 (an x–t graph) and Q11 (α against θ for a physical pendulum); Dec 2024 Q1 (velocity from an acceleration–time graph); Dec 2025 Q3 (direction of the average acceleration from two velocity vectors) |
| 5 | **Read the data and infer a parameter** | "The measurements give … find the friction coefficient"; "T depends on k; find the exponent"; "may we assume the new sample has the same mass?" | Turning a data set into a number — fitting, comparing a mean against a scatter, reading values off a figure | Guessing a physically plausible constant instead of reading the data ("ice is slippery, so μ ≈ 0.05" — the key says ≈0.01), or using a Celsius ratio where a Kelvin ratio is meant | Summer 2025 Q2 (statistical consistency), Q3 (log–log fit of T against k) and Q9 (friction coefficient from a measured curve); Dec 2024 Q2 (a repeat measurement against earlier ones), Q3 (dimensional analysis to find the model's scales) and Q4 (compound-pendulum period at 45°); Dec 2025 Q4 (quadrature through R = ρl/A) and Q5 (separating a systematic offset from random scatter); Training Q1 (F = ma with a quoted uncertainty), Q3 and Q4 |
| 6 | **Sign and direction conventions** | "Is ΔS positive or negative?", "on which leg is heat added?", "which way does the angular acceleration point?", "in which direction is the force?" | Getting a sign right *and* naming the convention it depends on | Sign errors, and assuming the direction of a field is the direction of the force on a positive charge without checking the sign of the charge | Training Q14 (ΔS for an isothermal compression, key B = −1.91 J/K, with +1.91 J/K as the distractor) and Q15 (the heat sign on four legs of a cycle); Dec 2024 Q18 (a reversible isothermal compression gives ΔS_universe = 0, not > 0), Q21 (sense of rotation for a negative charge) and Q25 (field direction and growth from a spiral trajectory); Dec 2025 Q13 (sign of ΔE on isobaric, isothermal and adiabatic expansions), Q17 (electric-field direction from a ball that falls slower than free fall) and Q21 (charge sign from the curvature of a path); Summer 2025 Q13 (sign of α, which depends on the convention for ω fixed in a figure that did not extract) |
| 7 | **The ideal-gas cycle: name the legs, then sign Q and W** | "Which processes are a→b, b→c, …?", "on which legs is heat added or removed?", "find the volume at point c/d" | Identifying the four thermodynamic legs from a p–V diagram and applying the first law leg by leg | Reading the entropy or temperature axis to decide which leg is adiabatic; counting the isochoric leg as a heat input; using a Celsius ratio inside the ideal-gas law; using γ = 7/5 (diatomic) where the gas is monatomic (γ = 5/3), or inverting the exponent 1/(γ−1) | Aug 2017 Q12–Q15 (four questions on **one** p–V diagram — 4 of 15 items); May 2017 Q14–Q15 (p–V and T–S diagrams); May 2019 Q16–Q19 (one T–V path, four questions); May 2020 Q15–Q18 (one p–V cycle, four questions); Dec 2024 Q14 (work and heat per leg), Q16 (cascade efficiency) and Q18 (entropy of a reversible compression); Dec 2025 Q15 (state function vs enclosed area); Training Q15–Q17 (one p–V cycle, three questions) |
| 8 | **Dimensional analysis and natural scales** | "Which expressions are natural length scales and time scales of this model?" | Checking dimensions before trusting a formula | Declaring an expression a scale because its letters look right (g²/v contains v and g but is neither a time nor a length) | Summer 2024 Q6 (key B/D/F/H; the option text is mangled and the cluster file flags one unreconcilable candidate scale) and Dec 2024 Q3 (key D/H). Only two occurrences, but this is the *explicit* content of the course's "Natural scales" lecture, so it is under-taught relative to the course rather than over-tested |
| 9 | **Uncertainty handling: quadrature, and shared inputs** | "Find the result and quote its uncertainty"; "which of the three contributions to the uncertainty is largest?"; "which two velocities share an input?" | Propagating independent uncertainties in quadrature, and recognising that two outputs computed from a shared input have **correlated** errors | Adding absolute uncertainties instead of adding them in quadrature; treating a shared length error as two independent errors | Summer 2024 Q1 (a fall time with three independent inputs) and Q2 (the same stem — compare the three contributions; the one place where a shared stem pays off twice); Dec 2024 Q2 (two velocities from the same distance: the correlated errors add linearly to 0.035, not the 0.027 an independence assumption gives); Dec 2025 Q4 (three relative uncertainties through R = ρl/A: quadrature gives 3 %, the linear sum 5 %); Training Q1 (δF/F = 0.102 → δF = 2.1 kN, against distractors 20.4 ± 0.2 kN and 20 ± 2 kN) |
| 10 | **Energy accounting with a loss channel** | "How much thermal energy was generated?", "which of these four curves is the total mechanical energy?" | Writing one energy balance, then isolating the dissipated part | Reporting mgh or ½mv² instead of the difference; assuming the kinetic-energy curve goes negative; assuming the total mechanical energy decreases | Training Q6 (the ski jumper's thermal loss) and Q7 (the four bungee curves); May 2020 Q18 (work and heat along a partial path); Dec 2025 Q8 (a cyclist into a tailwind — the kinetic-energy loss and the potential-energy gain must be *subtracted*); May 2019 Q10 (a mass between two springs) |
| 11 | **Constrained dynamics: the normal force is not mg** | "A block slides down a rough incline at constant speed — find the drag force"; "a cylinder rolls down an incline while pulling a mass — find the speed"; "a string is taut / a rod constrains the path" | Using the right contact force, the right friction regime (static vs kinetic) and the right constraint | Using mg where N is required (μmg instead of μmg cosθ); assuming friction keeps pointing the same way when the body reverses; dropping the rotational kinetic energy of a rolling body | Training Q8 (drag = mg sinθ − μ_k mg cosθ) and Q11 (a rolling cylinder: the ½ in ½mv² + ½Iω² turns the answer from 0.63 to ≈1 m/s); Dec 2024 Q5 (the block reverses, so the friction arrow and the acceleration step change); May 2020 Q6 (the string snaps and the ball launches vertically); Aug 2017 Q10 (moment arms for a stick on a finger); Dec 2025 Q6 |
| 12 | **Magnetism: force on a conductor and force on a charge** | "What is the net force on the loop?", "which field can hold the charge in orbit?", "at which labelled point does the ion leave the region?" | Magnitude **and** sense of the Lorentz force, and superposition of the field of a source | Using only the near-side (or only the far-side) contribution instead of their difference; getting the sense of rotation wrong for a negative charge; forgetting that a magnetic field does no work, so the speed is constant and a tighter curve means a stronger field | Training Q19 (loop beside a straight wire — the option list contains exactly the two one-sided sums and their difference) and Q20 (a chloride ion in a 1 T region); Dec 2024 Q21 (what field can hold a negative charge), Q23 (velocity selector), Q24 (the lower pulley carries two strands, so the magnetic force must balance 2mg) and Q25 (spiral trajectory); Dec 2025 Q20 (four wires at the centre of a square), Q21 and Q22 |
| 13 | **Induction: Faraday and Lenz** | "Find the induced current in the loop at these marked times"; "how does the emf scale with the side length?" | ε = −dΦ/dt, and the direction of the induced current | Getting Lenz's law backwards (opposing the *change*, not the field), differentiating B(t) instead of dB/dt, forgetting that A = a² hides a square, and thinking the loop's resistance can change the emf | Dec 2024 Q26 (three marked times, one of which has dB/dt = 0 and therefore no current at all); Dec 2025 Q23 (emf scaling) and Q24 (emf = A·dB/dt over the resistance) |
| 14 | **"Which statements are true" (multi-select)** | A list of statements, several of which hold | Discrimination rather than calculation | Reading "which can be correct" as "which must be correct" — Dec 2025 Q14 sets exactly that trap with Q_C < W and Q_C = W, both possible at COP < 2 and COP = 2 | May 2017 Q6, Q14, Q15; Aug 2017 Q2, Q6, Q7, Q14; Summer 2024 Q2, Q4, Q6, Q7; Summer 2025 Q13; Dec 2024 Q3, Q7, Q10, Q14, Q18, Q21, Q25, Q26; Dec 2025's eleven MULTIPLE-ANSWER items; Training Q5, Q7, Q15, Q18 |
| 15 | **Scaling and ratio questions** | "If the time is tripled, how does the work change?" | Reasoning with ratios instead of numbers | Assuming the quantity scales like the square, or the inverse, of the obvious power | Summer 2025 Q14 (W ∝ t⁻², so W₂ = W₁/9, with W₂ = 81W₁ and W₂ = 9W₁ sitting in the option list as the distractors); Summer 2024 Q12 (ω ∝ √y) |

Three cross-cutting observations about the corpus as a whole:

* **A shared stem is the cheapest way to score well.** Aug 2017 Q12–Q15 (one p–V diagram), May 2017 Q8–Q9 and
  Q10–Q12, Aug 2017 Q10–Q11, May 2019 Q1–Q4 and Q16–Q19, May 2020 Q5–Q6, Q7–Q10, Q11–Q12 and Q15–Q18, Dec 2025
  Q16–Q18, Q21–Q22 and Q23–Q24, Summer 2024 Q1–Q2 and Q8–Q10, Training Q15–Q17. Decode the stem once and you have
  answered three or four items.
* **The multi-answer items cluster in the December papers.** Every paper family states the combination rule, but
  the *use* of it is recent and rising: 3 multi-answer items in May 2017, 4 in Aug 2017, none as keyed in May
  2019 and May 2020, 4 in Summer 2024, 1 in Summer 2025, 8 in Dec 2024 and 11 by the paper's own labelling in Dec
  2025 (4 in the training set). So "pick the best one" habits are now a liability on a December paper.
* **The corpus is bilingual in a specific way.** Danish appears only in the 2017 papers and the training set,
  English everywhere else, and Dec 2025 is bilingual within one document — so the physics vocabulary is an
  English-paper skill, not a translation exercise.

---

## 6. The traps that cost marks

Each trap below is a *specific wrong belief* that an option in an actual paper encodes. The "caught at" citation
is the paper and question number. Where a trap was reproduced numerically from the stem data, that is said; where
the option's origin could not be reconstructed from the extracted text, that is said too.

1. **"A stacked fraction reads the other way up."** *Wrong:* the extractor puts the **numerator on the line
   above** the option and the denominator below (or inline after `=`), so an inverted read swaps every fraction
   in the list. *Right:* decode with the numerator-above rule and confirm against the official key, which the
   rule reproduces wherever the two overlap. *Caught at:* Summer 2024 Q13 (nine inertia ratios; numerator-above
   gives the keyed **D**, ⅔I₁, while the inverted read gives 3/2 I₁ or 3/5 I₁); also Training Q12 and May 2020
   Q14.
2. **"The result is the right number in the wrong unit."** *Wrong:* the option list usually spans several decades
   or several units, so the discriminator is often a prefix rather than the physics. *Right:* carry the unit
   through every step and check the option's unit before accepting a value. *Caught at:* Summer 2024 Q14 (the
   correct 2.0 cm also appears as 2.0 mm); Summer 2025 Q7 (the correct 7.6 cm also appears as 15.2 cm — the
   diameter — 0.021 mm if 10 000 rpm is read as rev/s, and 0.27 km if the /60 is applied at the wrong stage); Dec
   2024 Q12 (atm and L not converted); Training Q2 (220 km/h read as m/s).
3. **"Uncertainties add up in quadrature."** *Wrong:* they do — but only for **independent** inputs; when two
   outputs are computed from the same measured length their errors are correlated and add linearly. *Right:*
   square and add independent contributions, add correlated ones with their signs. *Caught at:* Dec 2024 Q2
   (0.035 linear vs 0.027 in quadrature — the keyed answer uses the correlated treatment); Summer 2024 Q1 (the
   distractor "1.14 ± 0.01 s" has the right central value with a one-significant-figure uncertainty); Dec 2025 Q4
   (5 % linear vs 3 % in quadrature).
4. **"A body needs friction to move."** *Wrong:* friction is a *response*, not a cause. A box on a smooth plane
   has no friction force, and a box in an accelerating stack needs friction *because* it is being accelerated,
   with the reaction friction on the box below pointing backwards. *Right:* draw the diagram from the
   interactions present, then let Newton's third law supply the reactions. *Caught at:* Summer 2024 Q7 (the
   friction arrow must be excluded) and Q8–Q10 (three forces on the top box, six on the middle, five on the
   bottom); Training Q5 (the same seven-arrow figure).
5. **"The normal force equals mg."** *Wrong:* N is set by the perpendicular balance, which on a slope is mg cosθ
   and not mg, and it changes whenever an applied force has a perpendicular component. *Right:* resolve
   perpendicular to the surface first, then use N in the friction term. *Caught at:* Training Q8 (the keyed
   answer uses μ_k mg cosθ, not μ_k mg); May 2017 Q4 (the upward component of an angled pull lightens only the
   first box); May 2020 Q13 (the conveyor belt's largest acceleration before slipping).
6. **"The system is the body I am thinking about."** *Wrong:* the answer for a part of a system is not the answer
   for the system, and internal forces cancel only when you take the whole system. *Right:* choose the system
   boundary first, then write one equation. *Caught at:* Summer 2025 Q8 (the centre of mass accelerates at 10
   m/s², not 20 or 15); Aug 2017 Q9 (the force on a swing bearing needs the M·a_cm term); Dec 2025 Q15 (only the
   *state function* returns to its start over a cycle — the work and heat do not).
7. **"The given ratio is the answer."** *Wrong:* the ratio supplied is usually the *output* of one conservation
   law, and the question asks for a *different* quantity that follows from it. *Right:* write the conservation
   law with the given ratio and solve for the unknown; check the answer against the physical bound. *Caught at:*
   Summer 2024 Q13 (the angular-velocity ratio 3/5 is not the inertia ratio; ⅗I₁ and 5/3I₁ are both in the option
   list); Summer 2025 Q12 (the 50/50 split is the symmetry trap; the correct split is 20 %/80 %, because kinetic
   energy at fixed momentum goes as 1/m).
8. **"Equal masses behave the same way."** *Wrong:* the equal-mass results (velocity exchange, equal energy
   split) are a special case, and the papers use unequal masses deliberately. *Right:* apply momentum
   conservation with the actual masses and derive the rest. *Caught at:* Summer 2025 Q11 (2 kg and 6 kg → 3 m/s,
   with "1 m/s" as the equal-mass distractor); Summer 2025 Q12 (helium 4× the neutron's mass → the *lighter*
   particle gets the larger share).
9. **"Work done on the gas means energy goes in."** *Wrong:* the sign of ΔS follows the sign of Q (heat into the
   gas), not the sign of the work, and the two can differ. *Right:* put the work sign convention on the gas
   explicitly, then apply ΔS = Q_rev/T. *Caught at:* Training Q14 (ΔS = −1.91 J/K, with +1.91 J/K as the keyed
   distractor, and 20 °C used instead of 293.15 K); Dec 2025 Q13 (an isobaric expansion is not isothermal, and an
   adiabatic expansion does change ΔE).
10. **"The universe's entropy always increases."** *Wrong:* it increases for an **irreversible** process; a
    quasi-static isothermal compression is reversible, and then ΔS_universe = 0. *Right:* check reversibility
    before invoking the second law. *Caught at:* Dec 2024 Q18 (the keyed answers include ΔS_universe = 0).
11. **"The adiabatic leg exchanges heat."** *Wrong:* by definition Q = 0 on an adiabatic leg; and an isochoric
    leg does no work, so its heat equals its ΔU. *Right:* label each leg before applying the first law. *Caught
    at:* Training Q15 (the four legs of the p–V cycle; the options include "heat added" and "heat removed" claims
    for the adiabatic leg, both wrong); Aug 2017 Q14 (the isochoric leg releases heat and the adiabatic leg takes
    none); May 2017 Q14.
12. **"ω grows linearly with the distance fallen."** *Wrong:* the box accelerates under gravity, so v ∝ √y and ω
    = v/R ∝ √y; constant angular acceleration does **not** mean constant angular velocity. *Right:* derive the
    shape from v² = 2ay before comparing with the curves. *Caught at:* Summer 2024 Q12 (key C, the √y curve);
    Training Q11 (the same trap in numbers — the answer changes from 0.63 to ≈1 m/s if the rotational term is
    dropped).
13. **"A frictionless bearing means the energy is conserved."** *Wrong:* the bearing can be frictionless while
    the *contact between the two discs* is not; the spin-up dissipates mechanical energy into heat. *Right:*
    identify which contact dissipates, not which surface is smooth. *Caught at:* Summer 2025 Q15 (the keyed graph
    shows E_m stepping down and then decaying).
14. **"A negative charge is pushed away from the negative charge."** *Wrong:* like charges repel, so the force on
    the negative charge points *away* from the negative source, i.e. towards the centre in that geometry; and a
    zero field at the centre does not make the field zero on the whole axis. *Right:* write the vector sum and
    check each contribution's direction. *Caught at:* Training Q18 (field at the centre vs field on the axis; the
    direction of the force on the negative charge); Dec 2024 Q21 (a negative point charge cannot hold a negative
    charge in orbit, and a uniform electric field cannot produce a centripetal force).
15. **"A magnetic field speeds the particle up."** *Wrong:* the magnetic force is perpendicular to the velocity
    and does no work, so the speed is constant and only the radius of curvature changes. *Right:* R = mv/(qB); a
    tighter curve means a stronger field, not a faster particle. *Caught at:* Dec 2025 Q22 (comparing two field
    strengths from the radius of curvature); Dec 2024 Q25 (a shrinking spiral means the field is growing, not
    shrinking).
16. **"The loop's resistance affects the induced emf."** *Wrong:* ε = A·dB/dt depends on the area and on dB/dt
    only; the resistance determines the current, not the emf. *Right:* separate ε from I = ε/R. *Caught at:* Dec
    2025 Q23 (the option that doubles the emf when the resistance doubles); Dec 2025 Q24.
17. **"Induction opposes the field."** *Wrong:* Lenz's law says the induced current opposes the **change** in
    flux, not the field itself; and where dB/dt = 0 there is no induced current at all. *Right:* find dΦ/dt
    first, then fix the direction. *Caught at:* Dec 2024 Q26 (three marked times, one with dB/dt = 0).
18. **"A negative root is just another answer."** *Wrong:* the discarded root of a quadratic is unphysical for
    the stated situation, and both roots usually appear in the option list. *Right:* list all algebraic roots,
    then state which one the physics admits. *Caught at:* Summer 2024 Q1 (the option "t = −0.286 ± 0.007 s" is
    the discarded root).
19. **"g = 10 m/s² is close enough."** *Wrong:* the option ladder is often tighter than the difference between
    9.81 and 10. *Right:* use the value the paper states, and quote the uncertainty if the paper gives one.
    *Caught at:* Summer 2025 Q4 ("80.0 m" instead of "80.4 m" is exactly the g = 10 answer); Summer 2024 Q1 (g =
    9.82 ± 0.01 m/s² is given, and δg is one of the three propagated contributions).
20. **"The best answer is the most familiar one."** *Wrong:* the papers set near-miss distractors that come from
    a plausible one-line slip, so familiarity is not evidence. *Right:* check the answer by a limiting case or a
    back-substitution before committing. *Caught at:* Summer 2024 Q12 (the linear-in-y curve is the familiar
    one); Summer 2024 Q14 (the halving ladder 2.0 → 1.0 → 0.5 cm encodes A ∝ d²); Dec 2025 Q15 (believing ΔE = 0
    over a cycle makes Q = W = 0).
21. **"An angle is the answer because the question is about angles."** *Wrong:* the trap option and the correct
    option are often the *same kind of quantity* with a different value — the new angle rather than the change.
    *Right:* read what is asked for, not what you can compute. *Caught at:* May 2019 Q9 (the new amplitude 38.9°
    rather than the change from 60°; the combined handout's own note falls into exactly this trap).
22. **"A shared stem means one question."** *Wrong:* a shared stem is two, three or four separate items with
    separate answers and separate keys — it is the cheapest way to score well, not a trap. *Right:* decode the
    stem once, then read each question's own ask. *Caught at:* Summer 2024 Q8–Q10 (one stack, three answers:
    three, six, five forces); Aug 2017 Q12–Q15 (one p–V diagram, four answers); May 2017 Q8–Q9 and Q10–Q12; May
    2019 Q1–Q4 and Q16–Q19; May 2020 Q5–Q6, Q7–Q10, Q11–Q12 and Q15–Q18; Dec 2025 Q16–Q18, Q21–Q22, Q23–Q24;
    Training Q15–Q17.

---

## 7. Answers and solution keys — where to find them

### 7.1 Availability, source by source

| Source | Key present? | Form of the key | Where it lives | Caveats worth knowing before you trust it |
|---|---|---|---|---|
| May 2017 (English) | **Yes** | 15-line summary key **plus a worked derivation for every question** | `Exams/201705 English - Answers extra.pdf` | The key's own Q8 derivation sums to 3/2 mL² but prints 17/12 mL²; Q9 inherits that value. The official answers C and B are internally consistent with the option set, not with the key's arithmetic. |
| May 2017 (Danish) | **Yes** | The same key in Danish | `…/10060 Physics (Polytechnical Foundation) …/201705 Dansk - Løsningsforslag.pdf` | A **translation** of the English key — same prose, same intermediate arithmetic, same answer letters. It corroborates transcription; it does not verify the physics independently. |
| Aug 2017 (English) | **Yes** | 15-line key + worked solutions for every question | `Exams/201708 English - Answers extra.pdf` | The key contradicts itself on Q7: the summary line says A+D+H+K, the prose says "A+D+H+L". The physics supports A+D+H+K; "L" is a typo. |
| Aug 2017 (Danish) | **Yes** | The Danish key | `…/201708 Dansk - Løsningsforslag.pdf` | Repeats the same Q7 typo. Its intermediate factors (6/5 where 7/6 is meant) are typographic slips; the *answer letters* are unaffected. |
| May 2019 | **Yes** | **Letters only** — 19 letters, no derivations | `Exams/201905 English - Answers.pdf` | No worked solutions exist. Every "why" in the corpus for this paper is derived, not read. |
| May 2020 | **No** | — | — | No answer file for this paper exists anywhere in the workspace. Q1–Q3 are pure-figure items and **cannot be answered to a letter at all**; the remaining 15 are derived answers, not official ones. |
| Summer 2024 | **Yes** | One page: a letter or letter-set per question, plus "Other answers can be partially correct." | `…/Exam_Physics_(PF) Summer 2024 Answers.pdf` | The key states it serves both 10060 and 10063. No worked solutions. |
| Summer 2025 | **Yes, except the selector** | Letters for every physics item; the language-selector item Q1 carries no key (both its options are correct by construction) | `project/docs/exams/exams-2024-2025.md` §3 | No worked solutions. |
| Dec 2024 | **Yes** | One page, **41 letters for 26 questions** (8 multi-answer items) | `…/202412 - Answers.pdf` | No worked solutions. Letter counts, not marks: a multi-answer item is not worth five times a single-answer one unless the paper says so, and it does not. |
| Dec 2025 | **No** | — | — | **No answer key exists anywhere in the workspace.** 23 physics items are unkeyed, 8 of them figure-dependent. Every answer recorded for this paper is derived. |
| Training set, Danish edition | **Yes** | A 22-page official solution document: the correct option in **bold** plus a prose derivation for every question | `fallContent/eksamenstræning__10060_2024.pdf` with `fallContent/eksamenstræning__10060_2024_løsning.pdf` | The richest key in the corpus — and it carries its own defects: the Q3 solution integrates 10 s + 6 s = 16 s while the question says t = 10 s; Q3's option I prints 68.0 m but the solution's bold extracts as "66.0 m"; Q19's printed general formula omits its length factor a = 0.30 m. |
| Training set, English edition | **Yes** | A 25-page key for the same paper | `examTraining/Exam_training_Physics_PF_10062_2025_solutions.pdf` | Same paper, different language edition; see §3.2 for why the three fragments are counted once. |
| Combined student handout | **No key of its own** | — | `…/EXAMS AND ANSWERS / COMBINED` | Carries three unattributable 2017-a annotations ("Answer: c", "Answer: b", "Answer: b") that cannot be tied to a question number. |
| Course quizzes | **No** | — | `Exams/all quizzes.pdf` | The text layer holds 407 bytes over 9 pages; pages 8–9 have no text layer at all. `CURRICULUM.md` §3.3 calls the file a "quiz collection with solutions", but **no key is extractable** — so that description is not verifiable from the workspace. |
| Exam-prep deck | **No** | — | `…/exam-prep` slides (Lecture 13, 1 Dec 2026) | It is a lecture, not a paper; it states no format and carries no key. |

### 7.2 The protocol when there is no key

May 2020, Dec 2025, the quizzes and the exam-prep deck are the keyless cases, and they are also the *most recent*
papers — so the protocol matters more than the key does. In order:

1. **Derive the answer yourself, on paper, before looking at any option.** Write the law, the diagram, and the
   algebra. The options are a checking device, not a source.
2. **Verify by dimensional analysis.** Every candidate must have the units of the requested quantity. This one
   test killed two of the Summer 2024 Q13 options on its own (a torque-per-time and a frequency against a moment
   of inertia) and eliminated two of the Aug 2017 Q3 options; it is the fastest way to cut a 6- to 12-option list
   down to two.
3. **Verify by a limiting case.** Does the answer tend to the known result when a parameter goes to its limit? A
   rolling cylinder's speed must reduce to the frictionless-sliding value when I → 0; an efficiency must reduce
   to the Carnot value when the reservoirs are equal; an uncertainty must go to zero when the inputs have no
   uncertainty.
4. **Re-derive by a second route.** Solve the same question by a different method (energy instead of Newton,
   momentum instead of kinematics, angular momentum instead of energy). A disagreement means one of them has an
   unstated assumption, not that the paper is wrong.
5. **Match the option ladder, not just the value.** The distractors are systematic: a missing factor of ½, a
   radius used where a diameter belongs, an SI-prefix slip. If your answer is not on the list, your number is
   wrong, not the paper.
6. **Check the sign convention against the paper's own wording.** "Work done *on* the gas" and "work done *by*
   the gas" are opposite; "the efficiency of the cycle" and "the COP of the refrigerator" differ by one. Write
   the convention down before you read the options.
7. **Then check the units, the significant figures and the stated constants.** g = 9.81 or 9.82, not 10; Kelvin,
   not Celsius; and a result should carry no more digits than the inputs support.

If a derived answer still cannot be pinned down, say so in the margin and move on. Dec 2025's Q3 and Q9 are
examples in this corpus: the text supports the physics but not a unique letter, and the fragment records "no key"
rather than a guess. That is the correct behaviour, and it is what `CONVENTIONS.md` §9.10 requires.

---

## 8. Cross-reference to the topic websites

Each of the 21 topics owns a website directory `project/web/topics/<slug>/` and links to a notebook directory
`project/notebooks/<notebook-dir>/`; both names are given below so a student (or a content author) can find the
material without a second lookup.

**How the recommendation band was set.** `revise-first` = 12 or more exam questions; `standard` = 4 to 11;
`light` = 1 to 3. These are thresholds on the counts of §4.2, not opinions about importance. Three caveats apply
and are stated where they bite:

* The electromagnetism counts are **dominated by two December sittings** (Dec 2024 and Dec 2025). Every EM
  topic's evidence comes from those two papers plus the training set; no EM question appears before December
  2024. A low EM count means "the paper evidence is thin", not "the topic is not taught" — the whole EM block is
        8 lectures.
* Three topics have **no** count at all. For those no band can be derived from the papers, and the band shown is
  a syllabus-weight band, flagged as such.
* The training set is a **December 2024** paper in substance, so it belongs with the December papers, not with
  the spring sequence.

| Topic slug | Website dir | Notebook dir | Priority | Exam questions to revise against | Recommendation | Justification from the counts |
|---|---|---|---|---|---|---|
| `thermodynamics` | `thermodynamics` | `Thermodynamics` | HIGH | May 2017 Q13–Q15; Aug 2017 Q12–Q14; May 2019 Q16–Q19; May 2020 Q15–Q18; Dec 2024 Q11, Q12, Q14–Q16, Q18; Dec 2025 Q11–Q13, Q15; Training Q13–Q17 | **revise-first** | 29 questions, the largest total in the corpus, and present in 7 of the 9 distinct sources. Three of the five four-item shared stems in the corpus are p–V or T–V cycles. |
| `forces` | `forces` | `Forces` | HIGH | May 2017 Q4, Q5; Aug 2017 Q4, Q6; May 2019 Q6, Q8; May 2020 Q3, Q8, Q9, Q11–Q13; Summer 2024 Q7–Q10; Summer 2025 Q8, Q9; Dec 2024 Q5–Q7; Dec 2025 Q6, Q7; Training Q5, Q8, Q9 | **revise-first** | 26 questions in every single source. Free-body-diagram items alone account for at least 12 of them. |
| `kinematics-1d` | `kinematics-1d` | `Kinematics` (shared) | HIGH | May 2017 Q1, Q2; Aug 2017 Q1, Q2; May 2019 Q1–Q4; May 2020 Q1; Summer 2024 Q3, Q4; Summer 2025 Q4, Q5, Q6; Dec 2024 Q1; Dec 2025 Q2, Q16; Training Q2, Q3 | **revise-first** | 19 questions in all nine sources — one of only three topics with perfect coverage, the others being `forces` and `rotation`. May 2019 Q1–Q4 is a four-question shared stem. |
| `rotation` | `rotation` | `Rotation` | HIGH | May 2017 Q8, Q10–Q12; Aug 2017 Q9–Q11; May 2019 Q13, Q15; May 2020 Q14; Summer 2024 Q12–Q14; Summer 2025 Q13, Q15; Dec 2024 Q10; Dec 2025 Q9; Training Q11, Q12 | **revise-first** | 19 questions in all nine sources. The two-disc inertia problem is reused verbatim in Summer 2024 Q13 and Training Q12, one of only two items in the corpus that a paper reuses as-is (the other is the three-box free-body figure, in `forces`). |
| `collisions` | `collisions` | `Collisions` | HIGH | May 2017 Q6, Q7; Aug 2017 Q7, Q8; May 2019 Q9, Q11, Q14; May 2020 Q4; Summer 2024 Q11; Summer 2025 Q11, Q12; Dec 2024 Q8 | **revise-first** | 12 questions in seven sources. Elastic-versus-inelastic discrimination recurs in May 2017 Q6, Aug 2017 Q7 and Summer 2025 Q12. |
| `kinematics-2d` | `kinematics-2d` | `Kinematics` (shared) | HIGH | Aug 2017 Q3; May 2019 Q5; May 2020 Q2, Q5, Q6, Q7, Q10; Summer 2024 Q5; Summer 2025 Q7; Dec 2025 Q3; Training Q4 | **standard** | 11 questions, but **five of them are in one paper** (May 2020) and one of those cannot be answered from the text. The paper evidence is concentrated, not broad. |
| `uncertainties` | `uncertainties` | `Uncertainties` | HIGH | Summer 2024 Q1, Q2, Q6; Summer 2025 Q2; Dec 2024 Q2, Q3; Dec 2025 Q4, Q5; Training Q1 | **standard** | 9 questions, but **none before 2024**. The two sittings that carry them are also the two that changed the marking scheme (no negative marking, partial credit). |
| `magnetic-fields-forces` | `magnetic-fields-forces` | `Electromagnetism` | HIGH | Dec 2024 Q21, Q23–Q25; Dec 2025 Q21, Q22; Training Q19, Q20 | **standard** | 8 questions, all from December 2024 onwards, plus the training set. The three one-sided-field traps in Training Q19–Q20 are the densest trap cluster in the corpus. |
| `heat-pumps` | `heat-pumps` | `Thermodynamics` (shared) | HIGH | Aug 2017 Q15; Dec 2024 Q13, Q17; Dec 2025 Q10, Q14 | **standard** | 5 questions, but they carry the COP-vs-efficiency distinction and the Carnot bound, which are also the traps in the Dec 2025 Q14 multi-answer item. |
| `harmonic-motion` | `harmonic-motion` | `Harmonic Motion` | HIGH | May 2017 Q9; Summer 2025 Q3, Q10; Dec 2024 Q4 | **standard** | 4 questions in three papers. The topic is taught inside Lecture 7 rather than as its own lecture, so the paper evidence is naturally sparse. |
| `electric-charges-fields` | `electric-charges-fields` | `Electromagnetism` | HIGH | Dec 2024 Q20; Dec 2025 Q17, Q18; Training Q18 | **standard** | 4 questions, all in the most recent three sources. |
| `gravitation` | `gravitation` | `Gravitation` | MEDIUM | May 2017 Q3; Dec 2024 Q9; Training Q10 | **light** | 3 questions, and it is the only MEDIUM-priority topic with any paper evidence at all. |
| `work-and-energy` | `work-and-energy` | `Work and Energy` | HIGH | May 2019 Q7; Summer 2025 Q14; Dec 2025 Q8 | **light** | 3 questions. The topic is examinable in principle — it is a HIGH priority, and the English-language fragment files the training set's Q6 under `work-and-energy` — but under the resolution used in §4.3 that question is counted as `energy-conservation`, and the papers rarely ask the topic head-on. |
| `electromagnetic-induction` | `electromagnetic-induction` | `Electromagnetism` | HIGH | Dec 2024 Q26; Dec 2025 Q23, Q24 | **light** | 3 questions, all in the two most recent sittings. Read the Lenz trap in §6.17 before anything else here. |
| `energy-conservation` | `energy-conservation` | `Energy Conservation` | MEDIUM | May 2019 Q10; Training Q6 | **light** | 2 questions. The count depends on the training-set slug resolution in §4.3. |
| `electric-potential-currents` | `electric-potential-currents` | `Electromagnetism` | HIGH | Dec 2024 Q19; Dec 2025 Q19 | **light** | 2 questions, both about R = ρL/A — the diameter-squared trap of §6 and the uncertainty propagation of §5.9. |
| `sources-magnetic-field` | `sources-magnetic-field` | `Electromagnetism` | HIGH | Dec 2024 Q22; Dec 2025 Q20 | **light** | 2 questions, both superposition problems. |
| `potential-energy` | `potential-energy` | `Work and Energy` (shared) | HIGH | Training Q7 | **light** | 1 question, and that single question exists only because of the slug resolution in §4.3. On the alternative reading of the training set this topic would have no exam evidence at all. |
| `equations-of-motion` | `equations-of-motion` | `Equations of Motion` | HIGH | **not found in the examined papers** | **standard (syllabus weight, no exam evidence)** | 0 questions. It is a HIGH-priority topic with its own lecture (Lecture 7) and four simulation notebooks, and it is the subject of course Quiz 9 (§9) — the only place in the whole ecosystem where it is tested. Treat it as unassessed, not as low priority. |
| `sustainability-flywheels` | `sustainability-flywheels` | `Sustainability` | MEDIUM | **not found in the examined papers** | **standard (syllabus weight, no exam evidence)** | 0 questions, 0 quiz, 0 glossary terms. The course's only flywheel notebook is a one-cell stub that `CURRICULUM.md` §3.5 marks "rewrite from scratch". |
| `generators-motors` | `generators-motors` | `Electromagnetism` | HIGH | **not found in the examined papers** | **standard (syllabus weight, no exam evidence)** | 0 questions, 0 quiz, 0 glossary terms — but a whole lecture (E26__12) and its own website, and it is the natural culmination of the EM block. |

**Three structural consequences for the website build.**

1. The **spring mechanics spine** is over-served by exam material (forces, kinematics-1d, rotation and collisions
   carry 76 of the 164 physics questions) while the **autumn half** is under-served: thermodynamics, heat pumps,
   gravitation and the five electromagnetism topics with any evidence carry 56, and only 19 of the 164 questions
   are electromagnetism at all — 16 from the two December sittings and 3 from the training set. The autumn
   websites should lean on their lecture decks and notebooks rather than on exam evidence, and should say so.
2. The three topics with **no** paper, quiz or glossary evidence (`equations-of-motion`,
   `sustainability-flywheels`, `generators-motors`) need **authored** material; nothing in the workspace can be
   mined for them.
3. The topics that are "light" on counts but HIGH on priority (`work-and-energy`, `potential-energy`,
   `electric-potential-currents`, `electromagnetic-induction`, `sources-magnetic-field`, `generators-motors`) are
   precisely the ones where a student with a thin exam-memory has no self-test instrument at all. Their websites
   should carry explicitly authored practice items, labelled as such rather than as "from past exams".

---

## 9. The course quizzes

### 9.1 The nine quizzes, in order

Source: `Exams/all quizzes.pdf` (9 pages) — a course self-test collection, **not** an exam paper: no date, no
session number, no duration, no format statement. The quiz bodies are raster images, so only the nine headings
survive extraction; no option text, no stems, no solutions. The "covers" column below is reconstructed from the
heading plus the lecture and exercise mapping in `CURRICULUM.md` §3.1–3.2, and the difficulty column follows the
fragment's rule (EASY = one narrow concept; MEDIUM = one lecture with a multi-concept exercise set; HARD = two or
more lectures, two exercise sheets, or a simulation notebook as well). Under that rule **no quiz lands in the
EASY band** — each is a whole-lecture self-test.

| Quiz | Topic slug | What it covers | Difficulty | Key | Topic website | Notebook dir | Curriculum block |
|---|---|---|---|---|---|---|---|
| Q1 | `kinematics-1d` | Position, displacement, velocity, acceleration; the constant-acceleration relations; reading position–time and velocity–time graphs | MEDIUM | none extractable | `project/web/topics/kinematics-1d/` | `project/notebooks/Kinematics/` | Mechanics |
| Q2 | `kinematics-2d` | Vector components, relative motion, projectile motion, uniform circular motion | MEDIUM | none extractable | `project/web/topics/kinematics-2d/` | `project/notebooks/Kinematics/` | Mechanics |
| Q3 | `uncertainties` | Measurement uncertainty, propagation through a calculation, significant figures, graphical uncertainty — the whole experimental-method block | **HARD** (two lectures) | none extractable | `project/web/topics/uncertainties/` | `project/notebooks/Uncertainties/` | Mechanics |
| Q4 | `forces` | Newton's three laws, free-body diagrams, gravitational and contact forces, equilibrium | MEDIUM | none extractable | `project/web/topics/forces/` | `project/notebooks/Forces/` | Mechanics |
| Q5 | `forces` | Newton applied to concrete situations: friction, inclined planes, pulleys, circular motion, non-inertial frames | MEDIUM | none extractable | `project/web/topics/forces/` | `project/notebooks/Forces/` | Mechanics |
| Q6 | `work-and-energy` | Work done by each force, the work–kinetic-energy theorem, power, and choosing between the energy and the Newton route | MEDIUM | none extractable | `project/web/topics/work-and-energy/` | `project/notebooks/Work and Energy/` | Mechanics |
| Q7 | `collisions` | Linear momentum, impulse, the three collision types, centre-of-mass reasoning | MEDIUM | none extractable | `project/web/topics/collisions/` | `project/notebooks/Collisions/` | Mechanics |
| Q8 | `rotation` | Angular position, velocity and acceleration; moment of inertia; torque; angular momentum; pure rolling | **HARD** (two lectures) | none extractable | `project/web/topics/rotation/` | `project/notebooks/Rotation/` | Mechanics |
| Q9 | `equations-of-motion` | Setting up and integrating the equations of motion; numerical simulation of a dynamical system rather than a closed-form solution | **HARD** | none extractable | `project/web/topics/equations-of-motion/` | `project/notebooks/Equations of Motion/` | Mechanics |

The one complete sentence anywhere in the quiz text layer belongs to Q8: *"For a wheel rolling without slipping,
the velocity of any point is the vector sum of its forward translation and its rotation around the centre."* That
is the pure-rolling misconception the collection is built to defeat: it is exactly the point of the Summer 2025
Q13 item (a ball released with no rotation — does v = ±rω hold?), of the Training Q11 rolling-cylinder trap
(§6.12) and of the May 2019 Q13 coin-on-a-rotating-disc item.

### 9.2 How the quiz list maps onto the curriculum blocks

* **Mechanics: 9 of 9 quizzes.** The quiz collection is the spring half of the course and nothing else: the
  thermal block (`thermodynamics`, `heat-pumps`, `sustainability-flywheels`) and the whole electromagnetism block
  (`electric-charges-fields`, `electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`,
  `electromagnetic-induction`, `generators-motors`) have **zero** quizzes.
* **Eight distinct topic slugs carry a quiz**; seven carry exactly one and `forces` carries two (Q4 = the laws,
  Q5 = their application). **Thirteen of the 21 topics have no quiz**: `potential-energy`, `energy-conservation`,
  `harmonic-motion`, `gravitation`, `thermodynamics`, `heat-pumps`, `sustainability-flywheels`,
  `electric-charges-fields`, `electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`,
  `electromagnetic-induction`, `generators-motors`.
* **The quiz order is the lecture order** of the spring block: 1-D kinematics → 2-D kinematics → uncertainties
  (Lectures 3–4) → Forces 1 (Lecture 5) → Application of Newton's laws (Lecture 6) → Work and energy (Lecture 8)
  → Momentum and collisions (Lecture 10) → Rotation (Lectures 11–12) → Equations of motion and simulation
  (Lecture 7, placed last as the synthesis topic).
* **One topic is covered by a quiz but has no exam question at all**: `equations-of-motion` (Q9 — §4.4 records
  that it has no exam evidence). The other two quiz-covered topics that are thin in the papers do have some:
  `work-and-energy` has 3 questions, `potential-energy` 1 and `energy-conservation` 2, the last two coming only
  from the training set under the slug resolution of §4.3. Conversely `thermodynamics` and `heat-pumps` are
  heavily examined and not quizbed at all.
* **Notebook cross-links worth using** (`CURRICULUM.md` §3.5): Q1/Q2 with the two `content/Kinematics_*/`
  notebooks; Q3 with the six under `content/Uncertainities/` and `content/Experiments2/` (including the two
  "Problems … Solutions" notebooks); Q4/Q5 with `content/Forces/Newtons laws notebook.ipynb`; Q6 with
  `content/Work_and_Energy/Work and Energy.ipynb`; Q7 with `content/Collisions/Collisions_and_Momentum_Copy.pdf`
  (exercise set only — no collision notebook exists); Q8 with the rotation material; Q9 with the three
  `content/SimulatingMotion/` notebooks.
* **The quiz file is not usable as a self-test in its current state** — 407 bytes of text over nine pages, pages
  8–9 with no text layer, and no extractable key. The websites should link the *topics* the quizzes cover, but
  should not present the quizzes as practice material until their bodies are re-authored from the lecture and
  exercise sources.

---

## 10. Glossary and exam vocabulary

### 10.1 What `ordliste_fysik` is

`examTraining/ordliste_fysik.pdf` is a **two-page bilingual vocabulary list**, not an assessment. Its column
headings are Danish (*Engelsk udtryk*, *Dansk udtryk*, *Type*), the content is 65 entries in English, Danish and
a "Type" annotation written by the instructor. Byte-identical copies sit in `examTraining/`, `Unfilled
Notebooks/` and the `10060 Physics (Polytechnical Foundation) …` folder, so any of them may be cited as
canonical. The "Type" column is what students underestimate: **43 of the 65 entries carry a type annotation and
22 do not**, and 36 of the 43 are quantitative tags (`Vektor` 16, `Vektor (kraft)` 1, `Skalar` 10, `Positiv
skalar` 5, `Ikke-negativ skalar` 4; the remaining 7 are semantic). The vector/scalar distinction the exam tests
is written into the instructor's own vocabulary list.

### 10.2 The 65 terms, grouped by the topic each belongs to

Danish first (as the list prints it), then the English the exam uses.

| Topic | # | Terms (Danish — English) |
|---|---|---|
| `rotation` | 11 | Vinkelacceleration — angular acceleration; Impulsmoment / angulært moment / bevægelsesmændemoment — angular momentum; Vinkel — angular position; Vinkelhastighed — angular velocity; Arm / momentarm — lever arm; Inertimoment — moment of inertia; Parallelakseteoremet / Steiners sætning — parallel-axis theorem; Rulning / ren rulning — pure rolling; Stift legeme — rigid object; Kraftmoment — torque; Krydsprodukt / ydre produkt — vector product |
| `thermodynamics` | 12 | Ligefordelingsloven — equipartition; Mål — gauge; Isentrop (konstant entropi) — isentropic process; Isobar (konstant tryk) — isobaric process; Isocor (konstant volumen) — isochoric process; Isoterm (konstant temperatur) — isothermal process; Latent varme — latent heat; Middelfri vejlængde — mean free path; Faststof — solid; Specifik varmekapacitet — specific heat; Termisk energi — thermal energy; Fordampning — vaporization |
| `forces` | 9 | Ligevægt — equilibrium; Fiktiv kraft — fictitious force; Kraft (kræfter) — force(s); Inertialsystem — inertial frame; Kinematisk friktion — kinetic friction; Resulterende kraft / summen af kræfter — net, total or resultant force; Statisk ligevægt — static equilibrium; Spænding — tension; Tyngdekraft — weight |
| `kinematics-1d` | 6 | Acceleration — acceleration; Forskydning — displacement; Afstand — distance; Position / sted — position; Fart — speed; Hastighed — velocity |
| `collisions` | 6 | Massemidtpunkt / tyngdepunkt — centre of mass; Elastisk stød — elastic collision; Kraftens impuls — impulse; Uelastisk stød — inelastic collision; Impuls / bevægelsesmængde — linear momentum; Fuldstændig uelastisk stød — perfectly inelastic collision |
| `harmonic-motion` | 4 | Dæmpning — damping; Svingning — oscillation; Harmonisk svingning — simple harmonic motion; Fjeder — spring |
| `work-and-energy` | 4 | Effekt — power; Prikprodukt / skalarprodukt / indre produkt — scalar product; Arbejde — work; Arbejdssætningen / den levende krafts princip — work–kinetic-energy theorem |
| `gravitation` | 3 | Undvigelsesfart — escape speed; Tyngdekraft — gravity; Planetbevægelse — planetary motion |
| `kinematics-2d` | 2 | Komposant — component; Jævn cirkelbevægelse — uniform circular motion |
| `heat-pumps` | 1 | Virkningsgrad — coefficient of performance |
| *off-curriculum* | 7 | Kosmisk mikrobølgebaggrundsstråling — cosmic microwave background radiation; Mørkt stof — dark matter; Reynolds tal — Reynolds number; Forskydningsspænding — shear stress; Tøjning — strain; Mekanisk spænding — stress; Viskositet — viscosity |
| **Total** | **65** | 65 entries over 10 of the 21 course topics, plus 7 that fit no course topic |

### 10.3 The five vocabulary traps the list is built around

1. **The kinematics four-way.** `Fart` (speed) is a non-negative scalar, `Hastighed` (velocity) is a vector,
   `Afstand` (distance) is a non-negative scalar, `Forskydning` (displacement) is a vector. All four are on the
   list, all four appear in exams, and May 2019 Q1–Q4 is built on exactly this distinction.
2. **`Tyngdekraft` appears three times** — once for *weight* (`forces`), once for *gravity* (`gravitation`), and
   the instructor's tag on the first is "Vektor (kraft)" while the second carries no tag. A student who knows one
   Danish word for three English entries will lose the distinction the exam tests.
3. **`Impuls` appears twice** — *impulse* (force's impulse, a vector, `collisions`) and *linear momentum* (also
   `Impuls` or *bevægelsesmængde*, also a vector). The English papers use "impulse" and "momentum"; the Danish
   papers use the same Danish word for both — the clearest case in the corpus where the paper's language matters.
4. **Scalar product versus vector product.** `Prikprodukt` (scalar, `work-and-energy`) and `Krydsprodukt`
   (vector, `rotation`) are both on the list and are both tested — the work in May 2019 Q7 and the torque in
   Summer 2025 Q13.
5. **The three collision adjectives.** `Elastisk stød` (kinetic energy conserved), `Uelastisk stød` (kinetic
   energy lost) and `Fuldstændig uelastisk stød` (bodies stick together) are three entries with three semantic
   tags, and the papers test the distinction in May 2017 Q6, Aug 2017 Q7, May 2020 Q4 and Summer 2025 Q12.

### 10.4 What the glossary does not cover, and why it matters

The list stops before electricity and magnetism entirely: **none** of the five electromagnetism topics,
`potential-energy`, `energy-conservation`, `equations-of-motion`, `sustainability-flywheels` or `uncertainties`
carries a single term. The two December papers carry 16 electromagnetism questions between them, and the December
2024 paper alone uses vocabulary — "induced current", "solenoid", "velocity selector", "coefficient of
performance" — that a student cannot look up in this list. The glossary therefore has to be **extended** for the
autumn half before it can serve as an exam-vocabulary reference, and the websites for the EM topics should not
point at it as if it were complete.

---

## 11. Gaps, limitations and open questions

### 11.1 What could not be read at all

* **Every figure in every paper.** The drawings that several questions are *about* survive only as empty frames;
  the figure-dependent item count per paper is in §1.2 (Summer 2024 6 of 14, Summer 2025 5 of 15, May 2017 7 of
  15, Aug 2017 6 of 15, May 2019 8 of 19, May 2020 4 of 18, Dec 2024 12 of 26, Dec 2025 8 of 24, training set 9
  of 20). Every conclusion about those questions comes from the official key plus the key's prose, not from the
  image. **May 2020 Q1–Q3 have no option text whatsoever** and cannot be answered to a letter at all.
* **The quiz bodies.** 407 bytes over nine pages; pages 8–9 have no text layer; the only complete sentence in the
  whole file is the pure-rolling relation.
* **The combined handout.** 14 of its 33 pages have no text layer; the entire **2017 b section** is unreadable;
  three orphan fragments cannot be attributed to a question; and the three "Answer: c / b / b" annotations carry
  no question number.
* **Bold option text in the modern papers** lost its ToUnicode map, so the option letters inside bold runs are
  not recoverable from the extraction in Summer 2024 and Dec 2024.
* **Doubled italic glyphs** (`𝑚𝑚` for m, `𝑚𝑚𝑚𝑚` for mg, `𝑔𝑔` for g and so on) are a local artefact of the
  extraction, not a corruption of the papers. They are recoverable, but they are why several option lists in the
  fragments need a re-read before quoting.

### 11.2 Sources with no answer key

May 2020 (18 items), Dec 2025 (23 physics items), the nine course quizzes, the exam-prep deck, and the combined
handout. That is **41 exam items plus all nine quizzes** for which the workspace offers no official answer. This
is the single largest practical gap in the ecosystem, and it falls on the two most recent sittings.

### 11.3 Every disagreement between sources, and how it was resolved

| # | Disagreement | The two sides | Resolution used here |
|---|---|---|---|
| 1 | Which topic Summer 2024 Q6 belongs to | `papers/summer2024.md` files it under `other`; `exams-2024-2025.md` files it under `uncertainties` (with `equations-of-motion` as an alternative) | `uncertainties` — the cluster file is the stated authority for these two papers, and its §7.4 gives the reason. §4.1 uses 9 for `uncertainties` and 0 for `other`; the alternative gives 8 and 5. |
| 2 | Which topic the training set's Q6 and Q7 belong to | `examstraening2024.md`: Q6 → `energy-conservation`, Q7 → `potential-energy`; `examtraining2025.md`: Q6 → `work-and-energy`, Q7 → `energy-conservation` | The `examstraening2024.md` assignment, because that fragment read the option lists in the paper's own printed language and because it is the only evidence that `potential-energy` has any exam question at all. The alternative gives `work-and-energy` 4, `energy-conservation` 2, `potential-energy` 0. |
| 3 | Whether the training set exists in English | `examstraening2024.md` states "No English version of this paper exists in the workspace" | **That statement is wrong.** The two extracted texts were compared: the front matter and the Q1 option lists match letter-for-letter and value-for-value, differing only in "Don't know" against "Ved ikke". The three fragments describe **one** paper in two language editions, and it is counted once. |
| 4 | Which legs the training set's cycle has | `examstraening2024.md`: isobaric a→b, isothermal b→c; `examstraening2025.md`: isochoric a→b, isobaric b→c, citing "Vi udnytter at Va = Vb og pb = pc" | a→b **isochoric**, b→c **isobaric** — two of the three fragments agree, and this is the reading that makes Q16 solvable at all. |
| 5 | Exam duration | 2 hours for Summer 2024 and Summer 2025; 4 hours for both 2017 sittings, May 2019, May 2020, Dec 2024 and Dec 2025; the course overview says "4 timer eksamen" | Reported per paper in §2.2. The 2 h sittings are the two most recent **summer** papers; the 4 h sittings are every other paper, including both December sittings. Not reconciled, because the papers are the authority and they disagree. |
| 6 | Negative marking | Present in May 2017, Aug 2017, May 2019, May 2020, Summer 2024; absent from Summer 2025, Dec 2024, Dec 2025 (partial credit instead) | Reported per paper. The change coincides with the paper's growth from 14–15 items to 24–26 items. |
| 7 | The "Do not know" escape option | Present in every 2017, 2019, 2020 and Summer 2024 item; absent from Summer 2025, Dec 2024 and Dec 2025 | Verified by grep of the three extracted texts: zero occurrences of "do not know" in any of them. |
| 8 | Course numbers | English 2017/2018/2019/2020 papers print **10018**; the Danish editions and their keys print **10022**; the 2024 papers print **10060** and **10063**; the English training key is filed under **10062** | Recorded per source in §3.1. The English and Danish 2017 papers are the same paper with inconsistent numbering in the source material. |
| 9 | The course's own summaries of the format | `CONVENTIONS.md` §3, `CURRICULUM.md` §4 and the `CURRICULUM.md` header paragraph used to say "14–15 multiple-choice questions … negative marking … 'Do not know' is neutral … 2–4 hours" | **RESOLVED.** Dec 2024 has 26 items and Dec 2025 has 24, neither with negative marking. All three summaries now carry the corrected rule (item count 14–26; negative marking and the neutral "Do not know" option up to and including Summer 2024 only; Summer 2025, December 2024 and December 2025 unpenalised, with no "Do not know" option but partial credit possible); §2.2 of this document is the authority. |
| 10 | May 2017 Q8's moment of inertia | The key's four terms sum to 3/2 mL² but it prints 17/12 mL²; Q9 inherits the printed value | The **official answers** C (Q8) and B (Q9) are reported unchanged, because the option set was built around 17/12. The discrepancy is flagged so that a student who computes 3/2 mL² does not think they are wrong. |
| 11 | Aug 2017 Q7's key | The summary line says A+D+H+K; the prose says "A+D+H+L is correct" | **A+D+H+K** — the physics supports it (the runner receives far more kinetic energy than the Earth). The prose is a typo, repeated in the Danish key. |
| 12 | May 2017 Q14's option list | English: A–H plus "Don't know", where H = "Heat is added to the gas in the linear process"; Danish: A–G plus "Ved ikke". The key reads A+B+D+G in both languages | The key's letter set **A+B+D+G** is reported. On the key's own numbers the extra English statement H is physically true, so the English key looks not to have been updated when H was added. Flagged, not silently corrected. |
| 13 | The training set's Q3 option value | The paper prints **68.0 m**; the solution document's bold run extracts as "66.0 m" | The paper's printed value is reported; the extraction discrepancy is flagged. The related defect — the solution integrating 10 s + 6 s = 16 s when the question says t = 10 s — is also recorded in §7.1. |
| 14 | The combined handout's 2024 Q13 | The handout's typed fragment says I₂ = ½I₁ (option A); the official key and angular-momentum conservation give I₂ = ⅔I₁ (option D) | The handout's note is a **wrong working**, not a different reading of the question. The key's D is used. |
| 15 | What `CURRICULUM.md` §3.3 calls the quiz file | "quiz collection with solutions" | **Not verifiable.** No solution text is present in the extraction. Treated as no key in §7.1 and §9. |
| 16 | How many Dec 2024 questions depend on a figure | The fragment's format row says "11 of the 26" but then lists **twelve** numbers (Q1, Q3, Q5, Q9, Q10, Q11, Q14, Q16, Q20, Q22, Q25, Q26); its §6 says "nine questions"; its §7 says "**Twelve** questions" and lists the same twelve | **Twelve.** The numeral "11" and the "9" are the outliers; the two explicit lists agree with each other and with §7's spelled-out "Twelve", so §1.2 and §11.1 use 12. |
| 17 | Whether Dec 2024 has shared stems | The fragment's format row lists shared stems as "several", but no item in the paper carries a "[Continuation of previous question]" header and the per-question table links no item to another | **None.** Every Dec 2024 item is self-contained; §2.2 records "none". |
| 18 | How many electromagnetism items Dec 2025 contains | The paper's own block statement puts 9 items in the closing electromagnetism block (Q16–Q24); counted by curriculum slug, only 8 of them are EM, because Q16 is one-dimensional kinematics | **Both numbers are reported and are not merged**: 9 by the paper's own block structure, 8 by slug. §2.4 keeps them apart. |
| 19 | The number of shared-stem groups in three papers | May 2017's format row says "3 groups" while the item descriptions give two; Aug 2017's says "1 group of 5" while the description gives a two-item group and a four-item group; May 2020's says "Three stem groups" and then lists four | **May 2017: 2 groups; Aug 2017: 2 groups; May 2020: 4 groups.** The item-level descriptions are used, because they name the continuing items and therefore can be checked against the extracted text; the format-row tallies are not. |
| 20 | How many papers were sat on 2 June 2025 | The `Exams/` folder holds the course-**10060** paper (2 h, 15 questions) and its key for Q2–Q15; the Spring-2026 folder holds a course-**10062** paper (4 h, 25 questions) for the same date with a key for Q2–Q25 | **Two papers.** They share Q2–Q13 verbatim and then diverge. "Summer 2025" in §2.2, §4.1 and §4.2 means the course-10060 paper, which is the one a 10060 student sat; the course-10062 paper is a **different course** and is not counted in §4, so no statistic here changes. Its items are cited by course number in the topic briefs that they concern (`thermodynamics`, `generators-motors`). See the note under §2.2. |

### 11.4 Open questions that need a human or a new file

1. **Is the current exam 2 hours or 4?** The two most recent *summer* papers are 2 h and the course overview says
   4 h; a current paper would settle it.
2. **Does the Summer 2024 Q6 option list contain a fourth natural scale?** The cluster file flags one candidate
   it could not reconcile against the key.
3. **Can the Dec 2025 figures be recovered?** Eight items are figure-dependent and the paper has no key; with the
   figures, at least some of them could be answered properly.
4. **What is the May 2017 Q8 geometry?** The figure is unreadable and the key's arithmetic contradicts its own
   printed value: either the rods are not both attached at A, or the key is wrong.
5. **Are the training set's two solution documents consistent with each other?** The Danish `løsning` (22 pages)
   and the English `10062` solutions (25 pages) solve the same paper, and this analysis did not diff them line by
   line.
6. **Do the quiz PDFs really contain solutions?** The text layer says no; the pages say (maybe) yes. Only opening
   the pages settles it.

### 11.5 What this document does not claim

No count in this document is estimated, extrapolated or taken from a general impression of "what the exam usually
asks". Every number is a sum of the per-paper tables in the fragments, and §4.2 shows the arithmetic. Where a
question could not be answered from the text, the fragments record "no key" and so does this document; where two
sources contradict each other, §11.3 states both sides rather than picking one silently. The three topics with no
exam evidence (§4.4) are reported as "not found in the examined papers" rather than as zero, and the two keyless
papers (§11.2) are reported as derived answers rather than as keys.
