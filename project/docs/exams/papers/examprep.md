# Lecture 13 — exam preparation (011226)

## 1. Source and provenance

| Field | Value |
|---|---|
| Original PDF | `Slides/Lecture 13 exam prep 011226.pdf` (22 pages; byte-identical duplicate at `allSlides/Lecture 13 exam prep 011226.pdf`) |
| Text actually read | `project/extracted/text/Slides_Lecture_13_exam_prep_011226_pdf.txt` (132 lines, 4 593 bytes, `pdftotext -layout` output). The file `project/extracted/text/allSlides_Lecture_13_exam_prep_011226_pdf.txt` is byte-identical to it. |
| Language | English (the deck is the English lecture version; the only Danish is the URL `eksamensplan.dtu.dk` on slide 2 and the Danish date format `1.-12.-2026` in the footer) |
| Document type | **Lecture slides — a revision/exam-preparation lecture, NOT an examination paper.** There is no question paper here: no question numbers, no option lists, no stem text, no marks. |
| Author / department | Luise Theil Kuhn, DTU Energy |
| Course | 10060 Physics (PG) — footer on every slide reads "10060 Physics (PG) Exam Prep." |
| Date on the slides | **1 December 2026** (footer reads "1.-12.-2026"). The file name `011226` matches 01-12-26. The deck is therefore a revision lecture delivered at the end of the autumn half, *after* the spring-half material it reviews. |
| Stated exam date | **Not stated in this source.** Slide 2 only says "When and where – eksamensplan.dtu.dk", i.e. the deck deliberately points the student at the DTU exam plan rather than printing a date. The 1 December 2026 date is the *lecture* date, not the exam date. |
| Pages claimed by the paper | **22** (the manifest records 22 pages; the footer page counter runs to 22 — 20 footers are readable as "Exam Prep. *n*", while slides 8 and 11 have a mangled footer of the form "…DTU Energy  Rotation  8/11" instead) |
| Exam duration | **Not stated in this source.** Nothing in the deck gives a time limit, a number of questions, an aid allowance or a marking scheme. (For the course as a whole, `project/docs/CURRICULUM.md` §5 records the course overview deck `E26__00` stating "4 timers eksamen, multiple choice … fra hele kurset (både forår og efterår)" — 4 hours, multiple choice, material from the whole course, both halves. That fact comes from `E26__00`, **not** from this lecture.) |
| Answer key | **None.** A lecture deck has no answer key, and no answer key for this file exists anywhere in the workspace. Every "answer" in §3 is therefore either *derived* by me from the physics or explicitly flagged as unreadable. |

Provenance notes on the extraction itself:

* The deck is **figure-heavy and text-sparse**. Of 22 slides, only 7 carry any real prose (1, 2, 3, 6, 12, 14
  and 22). Six slides carry a heading and no body text at all (slides 4, 5 and 18 are bare topic headings such
  as "Uncertainties" and "Thermodynamics"; slides 19, 20 and 21 are bare "Example" headings); slides 8 and 11
  carry a heading plus nothing but stray date strings; and 7 slides (7, 9, 10, 13, 15, 16, 17) carry neither
  heading nor text. All the actual problem content lives in images that `pdftotext` cannot carry.
* `project/extracted/figures/` is **empty** and no vision/OCR transcript of this deck exists
  (`project/docs/opgave-transcription-notes.md` covers only the 14 weekly handwritten problem sets). The
  figures of this deck have therefore never been read by any pass in this project — by me or by anyone else.
* Two slides (8 and 11) carry a **re-dated footer from an older deck**: the text "21 April", "18 January2026"
  and "2021  DTU Energy  Rotation  8" on slide 8, and the same three strings with "11" on slide 11. These are
  slides lifted from an earlier Rotation lecture (a 21 April 2021 deck) and re-used in the 2026 revision deck,
  which is why the extracted footer does not match the "10060 Physics (PG) Exam Prep." footer of the other
  slides. The "21 April" / "18 January2026" strings are two different dates interleaved by `pdftotext`; the
  slides are used as-is, so the *content* dates are ambiguous.
* Section 2 of `project/docs/exams/exams-2024-2025.md` (§1.3, §5.7) already cross-references this deck; the
  analysis here is the full question-by-question pass that file could not provide.

## 2. Format

**This source does not state the exam format.** It is a lecture, and the only formatting information it
contains is where to look and how to prepare. What it *does* say:

| Aspect | What the deck says |
|---|---|
| Exam time / location | Not printed. Slide 2 points to `eksamensplan.dtu.dk` for "When and where" — the DTU exam plan is the authoritative source for the December 2026 sitting. |
| Number of questions | Not stated anywhere. No count may be inferred from this deck. |
| Multiple choice? | Not stated in the deck. (Course-wide, per `E26__00` via `CURRICULUM.md` §5: multiple choice over the whole course, both halves.) |
| Options per question | Not applicable — no options exist in this source. |
| Multiple correct answers | Not stated. |
| Permitted aids / formulas | Not stated as an exam rule. The closest statement is preparation advice: "Use the 'interactive' learning in the textbook" and "Use your lab journals for a recap of some of the topics, including error analysis" — i.e. the course's own formula booklet and textbook are treated as working resources throughout the course, not as an exam-day ruling. The aid rule for the graded papers ("All aids allowed", "no internet access" on the 2025 paper) is **not** in this deck. |
| Marking | Not stated. |
| Question style (the real signal in this deck) | The lecturer's own bullet list on slide 3, "Suggested strategy for preparation", names the study materials that mirror the exam: the textbook's **"Check your understanding"** and **"Conceptual questions"** boxes (single-answer and multi-select conceptual items), the textbook's **"interactive"** worked material, the **lab journals** including **error analysis**, **the old exam sets** (with their suggested solutions), and **the exercises from the entire course**, which the lecturer says are *mostly problems from previous exams*. The final bullet is "Use your study group for discussions". |

The pedagogical message of slide 3, in order: (1) work through "Check your understanding" and "Conceptual
questions" in the relevant textbook chapters; (2) if a point is unclear, go back to the theory and the worked
examples; (3) use the interactive learning material; (4) recap topics via the lab journals, **including error
analysis**; (5) work through the old exam sets, looking up the suggested solution only when truly stuck;
(6) work through the exercises from the whole course — mostly previous-exam problems — and again consult the
solution only as a last resort, after trying to find the topic in the textbook; (7) use the study group.

**What this implies about the exam's shape**, read off the worked examples rather than stated outright: the
revision examples are *not* MCQ items. They are free-response physics problems with multi-part stems, and the
lecturer's teaching move on every one of them is to ask **which conservation law applies, and what does not**.
That is the exam-style skill the deck drills: a conceptual conservation-law judgement dressed around a
quantitative calculation.

## 3. Question-by-question table

This table has **one row per examinable item I could actually read**, i.e. per worked example and per
explicitly signposted topic heading — not per exam question, because this deck contains no exam questions.
Rows are numbered by slide number (1–22). Slides that carry only a footer are omitted from the table and
listed in §7.

| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
|---|---|---|---|---|---|
| 4 | `uncertainties` | Section heading: "Uncertainties" — the uncertainty/error-analysis block opens the revision lecture. No text body; the content is a figure. | EASY | no key | Not a question; a topic flag. The risk is mistaking "flagged as a topic" for "read as a topic". |
| 5 | `uncertainties` | Second "Uncertainties" heading — a second uncertainty figure, again with no text body. | EASY | no key | Not a question; a topic flag. |
| 6 | `rotation` | Inelastic impact of a particle on a rod pivoted about an axis: identify which conservation laws survive. Angular momentum **about the pivot axis** is conserved; mechanical energy is **not** (it is lost in the collision); linear momentum is **not** (the bearing force is external to the particle+rod system). | HARD | no key - derived | Assuming momentum is conserved because the pivot "holds the rod still" — the bearing force is an external force on the chosen system, so the momentum balance breaks; and simultaneously assuming the elastic-collision energy equation because the pivot "does no work". |
| 8 | `rotation` | Rotational energy: the same energy budget as linear mechanics but with the moment of inertia replacing the mass (E = ½ I ω²) — flagged by the heading "Energy in rotation". | MEDIUM | no key - figure not extractable | Sliding between the linear and the rotational form of the kinetic-energy expression, or using ½ m v² for a body whose mass is distributed. |
| 11 | `rotation` | Moment of inertia as the mass-distribution analogue of mass: I = ∫ r² dm, and how it changes with geometry and with the choice of axis. | MEDIUM | no key - figure not extractable | Treating I as a single number rather than an axis-dependent one; computing it from total mass without the r² weighting. |
| 12 | `rotation` | A spinning grinding wheel brought into contact with a work surface: why does it stop? The friction arising from the normal contact force produces a **torque** about the axis, so the rotational kinetic energy is dissipated as heat. | MEDIUM | no key - derived | Blaming the normal force (which does no work through the contact) instead of the **friction** it generates; and forgetting that friction here is a *dissipative* force doing negative work, not a conservative one. |
| 14 | `thermodynamics` | Heat engine between two reservoirs at 20 °C and 200 °C taking in 1000 J per cycle from the hot reservoir. (a) Maximum possible work per cycle. (b) For that maximum work, the heat dumped into the cold reservoir per cycle. | MEDIUM | no key - derived → **W_max ≈ 380 J per cycle, Q_cold ≈ 620 J per cycle** (Carnot: η = 1 − T_c/T_h = 1 − 293.15/473.15 = 0.380, so W = 380 J and Q_c = 1000 − 380 = 620 J) | Using **Celsius instead of kelvin** in the Carnot formula: 1 − 20/200 = 0.90, which gives a "90 % efficient" engine and 900 J of work — a physically impossible answer for a 180 K lift. |
| 18 | `thermodynamics` | Section heading: thermodynamics is explicitly re-flagged as examinable material. | EASY | no key | Not a question; a topic flag. |
| 19 | `thermodynamics` | Worked example whose entire content is a figure (a bare "Example" heading with no text layer). | HARD | no key - figure not extractable | Not recoverable from the text layer; see §4 and §7. |
| 20 | `thermodynamics` | Worked example whose entire content is a figure (a bare "Example" heading with no text layer). | HARD | no key - figure not extractable | Not recoverable from the text layer; see §4 and §7. |
| 21 | `thermodynamics` | Worked example whose entire content is a figure (a bare "Example" heading with no text layer). | HARD | no key - figure not extractable | Not recoverable from the text layer; see §4 and §7. |
| 22 | `kinematics-1d` | Reading a piecewise acceleration profile for a vehicle that drives at constant velocity, brakes instantly (a = −a₁), then crashes (a = −a₂) and stops. The deceleration is **not** one constant a: the braking phase and the crash phase have different magnitudes, and after the stop a returns to 0. | MEDIUM | no key - derived (as a statement of the correct profile: a = 0 → −a₁ → −a₂ → 0) | Treating the whole stop as a single constant deceleration (so the braking distance and the crash distance come out wrong), or keeping −a₂ after the body has already stopped, which would make the velocity negative and the body "drive backwards". |

Note on difficulty: EASY/MEDIUM/HARD here is a judgement of how demanding each item is *as a concept*, not a
measurement from a mark scheme — the deck has none.

Note on the answer column: the deck has no answer key of any kind. Rows marked "derived" are my own
derivation of the physics the slide is asserting; row 14 is the only one where a *numeric* answer can be
computed at all, because it is the only worked example whose data survive in the text layer. No answer here
should be read as coming from an official source.

## 4. Worked reasoning for the questions you could not decode

### The deck as a whole

The central limitation is structural rather than a decoding problem. `pdftotext -layout` extracted
**4 593 bytes from 22 slides**, and that text is almost entirely slide headings, footers and the lecturer's
own "Observe:" commentary. Six slides carry nothing but a heading, two more carry only stray date strings, and
seven carry nothing at all. The figures — which hold the actual setups, the numeric values, the graphs and
the option-relevant geometry — are images and were never OCR'd for this deck (`project/extracted/figures/` is
empty; the transcription pass in `opgave-transcription-notes.md` covered only the handwritten weekly sets). So
for this source there is no fraction-stacking, radical or superscript decoding to do: there is simply no
option text to decode, because this is a lecture and not a multiple-choice paper.

### Slides 19, 20 and 21 — the three bare "Example" slides

*What is asked:* each of these slides is titled only "Example". The teaching content is a picture (a
diagram, a graph or a photograph of a setup) that carries no text layer.

*Raw extracted option text:* there is none. The complete extracted content of each of these slides is its
heading and its footer:

```
              Example
1.-12.-2026   Luise Theil Kuhn, DTU Energy   10060 Physics (PG) Exam Prep.   19
```
```
              Example
1.-12.-2026   Luise Theil Kuhn, DTU Energy   10060 Physics (PG) Exam Prep.   20
```
```
              Example
1.-12.-2026   Luise Theil Kuhn, DTU Energy   10060 Physics (PG) Exam Prep.   21
```

*Reading settled on:* the only defensible reading is that these are **worked examples in the thermodynamics
block**, because they sit immediately after slide 18 ("Thermodynamics") and immediately before slide 22
(the braking/crash example, which follows them). The heading "Thermodynamics" on slide 18 is the last
section heading in the deck before this run of examples, and the deck's other topic sections are each
followed by their own "Example" slides in exactly this pattern (slides 4–5 "Uncertainties" → slide 6
"Example"; slides 8 "Energy in rotation" and 11 "Moment of inertia" → slide 12 "Example"; slide 14 "Example"
→ slides 15–17 blank). That pattern is a **structural inference, not a reading of the content**, and the
subject matter of each example cannot be recovered: whether it is an ideal-gas question, a cycle diagram, a
p–V plot or an entropy calculation is simply not in the file. I have therefore assigned them the
`thermodynamics` slug for grouping only, marked their answers "figure not extractable", and recorded the
inference in §7. **No answer has been invented for them.**

### Slides 8 and 11 — the re-used rotation slides

*What is asked:* two topic headings from the earlier Rotation lecture: "Energy in rotation" (slide 8) and
"Moment of inertia" (slide 11).

*Raw extracted text:* the headings, plus the odd footer of a re-dated slide —

```
                  Energy in rotation
 21 April
18 January2026
           2021   DTU Energy           Rotation   8
```
```
                  Moment of inertia
 21 April
18 January2026
           2021   DTU Energy          Rotation   11
```

*Reading settled on:* the three strings "21 April", "18 January2026" and "2021  DTU Energy … Rotation" are
**not** body text. The first two are dates belonging to the older source slide(s) (an "21 April 2021"
deck re-used in a "18 January 2026" context, with the two dates interleaved by `pdftotext` because they sit
in different text boxes), and the third is the original slide's footer, whose "Rotation" label replaces the
"10060 Physics (PG) Exam Prep." label used on every other slide. That the *content* of these slides is
therefore inherited from the 2021 Rotation lecture and was never re-dated. The figures themselves — the
rotational-energy diagram and the moment-of-inertia diagram — are not in the text layer, so **what exactly
each figure shows is unknown**, and any claim about the specific body, geometry or numbers on them would be
invented. What *can* be said with certainty is the topic heading and, from the physics of the surrounding
slides, that the deck treats rotational energy, moment of inertia and torque as examinable.

### Slides 4 and 5 — the two "Uncertainties" headings

*What is asked:* nothing is asked; both slides are the single heading "Uncertainties" with no text body.
The uncertainty content (presumably error propagation, significant figures or a worked error-analysis
problem) is entirely in the figure.

*Raw extracted option text:*

```
              Uncertainties
1.-12.-2026   Luise Theil Kuhn, DTU Energy   10060 Physics (PG) Exam Prep.   4
```
```
              Uncertainties
1.-12.-2026   Luise Theil Kuhn, DTU Energy   10060 Physics (PG) Exam Prep.   5
```

*Reading settled on:* the two headings sit at the very front of the exam-prep block, immediately before the
first worked example (slide 6), so the uncertainties recap is the *first* thing the revision lecture tackles.
The connection to the strategy slide is explicit and quotable: "Use your lab journals for a recap of some of
the topics, **including error analysis**." So error analysis and uncertainty propagation are on the
lecturer's own revision list, even though no numerical content survives extraction. No specific error-analysis
question can be reconstructed.

### Slide 14 — the heat-engine example (the one example that *is* fully readable)

*What is asked:* an engine works between a hot reservoir at 200 °C and a cold reservoir at 20 °C and takes in
1000 J per cycle from the hot reservoir. (a) What is the maximum possible work the engine can do per cycle?
(b) For that maximum work, how much heat is exhausted to the cold reservoir per cycle?

*Raw extracted option text* (the whole slide):

```
              Example
              An engine operating between heat reservoirs at 20 C° and 200 C° extracts 1000 J per cycle from the
              hot reservoir.
              (a) What is the maximum possible work that engine can do per cycle?
              (b) For this maximum work, how much heat is exhausted to the cold reservoir per cycle
```

*Reading settled on:* "maximum possible work" means a **reversible (Carnot) engine**, so the temperatures
must go to kelvin: T_h = 200 + 273.15 = 473.15 K, T_c = 20 + 273.15 = 293.15 K.
η_Carnot = 1 − T_c/T_h = 1 − 293.15/473.15 = 0.3804 (38.0 %).
(a) W_max = 0.3804 × 1000 J = **380 J per cycle**.
(b) First law per cycle: Q_h = W + Q_c ⇒ Q_c = 1000 − 380 = **620 J per cycle** (equivalently Q_c = Q_h·T_c/T_h = 619.6 J).
With the cruder 273 shift the numbers are 380.6 J and 619.4 J — the same to the precision the slide's data
support. The **derivation check** is the Celsius trap: using the printed 20 °C and 200 °C directly gives
η = 0.90 and W = 900 J, which would imply a 90 %-efficient engine between reservoirs only 180 K apart —
impossible, and the standard way students lose the mark. The examiner's version of this item would very
plausibly offer 900 J as a distractor. This is a **derived** answer: the lecture deck contains no solution
slide for it (slides 15–17 are blank in the text layer), and no official key exists.

### Slide 22 — the braking/crash example

*What is asked:* the slide is a bare "Example" with a figure, but the lecturer's commentary survives and
states the acceleration profile to read off it.

*Raw extracted text* (the whole slide):

```
              Example
                Observe:
                Constant velocity: a=0 m/s2
                Brakes instantly: a= -a1
                Crashes instantly: a= -a2, full stop, a=0 m/s2
```

*Reading settled on:* "m/s2" is m/s² and "a1"/"a2" are a₁ and a₂ (the subscripts lost their formatting).
The physics the slide asserts is a **three-phase acceleration profile**: cruise (a = 0, constant velocity),
braking (a = −a₁, constant deceleration), crash (a = −a₂, a *different, larger* deceleration), and then a
stopped state (a = 0 again). The two decel magnitudes differ, so the braking phase and the crash phase must
be integrated separately to get the stopping distance, and a = 0 must be restored after the stop. The
figure itself — which vehicle, what a₁ and a₂ are, what the axes are — is not in the text layer, so no
numerical answer is possible; only the *structure* of the correct answer is. The related exam-style item in
the **Summer 2025** paper (`Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`, Q6 — a bird's vertical
acceleration a_y(t), official answer **C**) tests exactly this graph-shape reasoning, which is why the topic
slug assigned here is `kinematics-1d` (motion graphs), with `equations-of-motion` as a close secondary.

## 5. Topic distribution

Counted only over the items actually read from the text layer (the 12 rows of §3). The deck contains **no
exam questions**, so this is a distribution over *revision examples and topic flags*, not over exam questions.

| topic slug | number of items | which slides |
|---|---|---|
| `thermodynamics` | 5 | 14 (heat engine, Carnot), 18 (heading), 19, 20, 21 (unreadable examples) |
| `rotation` | 4 | 6 (collision with a pivoted rod), 8 (energy in rotation), 11 (moment of inertia), 12 (grinding wheel) |
| `uncertainties` | 2 | 4 and 5 (the two "Uncertainties" headings) |
| `kinematics-1d` | 1 | 22 (piecewise acceleration profile, braking/crash) |
| **total** | **12** | all 12 rows of §3 |

(Slide 6 is a single item that carries both a `rotation` content and a `collisions` content — it is a
collision — and is counted once, under `rotation`, because the conservation law it tests is angular momentum
about the axis. It is the one item in the deck that genuinely straddles two slugs.)

Topic-count summary:

* `thermodynamics` — 5 items, but only **1 of the 5** (slide 14) is recoverable in text; 3 of the 5
  (19, 20, 21) are undecodable figure-only examples and 1 (18) is a bare heading.
* `rotation` — 4 items, of which 2 are recoverable in text (6 and 12) and 2 are re-used slides whose figures
  were never read (8, 11).
* `uncertainties` — 2 items, neither recoverable in text; only the headings survive.
* `kinematics-1d` — 1 item, recoverable as a qualitative profile but not numerically.
* `other` — none. Every item I read maps onto one of the 21 curriculum slugs.

**Topics the lecturer flags that are NOT in the extracted text.** The deck reviews the *spring* mechanics
half plus thermodynamics. Nothing in the text layer mentions electricity, magnetism, gravitation, harmonic
motion, potential energy or sustainability, even though the course overview (`E26__00`, quoted in
`CURRICULUM.md` §5) states the exam covers the whole course, both halves. So the **absence** of EM from this
deck is not evidence that EM is unexaminable — it is evidence that this particular revision lecture was built
from the spring-half slides, with thermodynamics added. Per-topic websites for the EM topics should not read
this deck as a statement about their own priority.

## 6. Recurring traps and question types

**The repeated concept.** One idea is tested four separate times in this deck: *decide which conservation law
applies to the system you have chosen.* Slide 6 asks it directly (angular momentum survives, mechanical energy
does not, linear momentum does not, and the reason in each case is stated); slide 12 asks the mirror-image
question for a spinning wheel (rotational energy is destroyed by friction; a torque, not a force, does it);
slide 14 asks it for a heat engine (the second law caps the work at the Carnot limit); slide 22 asks it in
kinematic form (which phase has which acceleration). Every one of the four is a *judgement about the
structure of the problem* rather than a substitution exercise. This is the single most important thing a
revision learner can take from this deck.

**Distractor types visible here.**

* *Unit-conversion distractors* — the strongest single trap in the deck. Slide 14 is destroyed by using
  Celsius in the Carnot formula (η = 0.90 instead of 0.38). This is the classic Carnot item trap and it is
  worth teaching explicitly wherever the heat-pump / thermodynamics material is presented.
* *Mis-assigning the system* — slide 6's trap: adding the pivot force into the momentum balance, or
  excluding it, depending on how the "system" is drawn. The lecture's phrasing is precise: the bearing force
  is external *as seen from the system of particle and rod*.
* *Conflating a force with a torque* — slide 12: attributing the wheel's stop to the normal force (which
  does no work) rather than to the friction the normal force produces.
* *Collapsing a piecewise profile into one constant* — slide 22: one deceleration instead of two, or failing
  to restore a = 0 after the stop.
* *Plug-and-chug without checking* — slide 14: no check that the resulting efficiency is physically possible;
  a 90 % engine across a 180 K lift is the giveaway.

**Question types the deck implies for the exam.** Free-response physics problems with **multi-part stems**
((a) and (b) on slide 14), a substantial **conceptual** component (textbook "Conceptual questions" and
"Check your understanding" are named first in the revision list), and **error analysis / uncertainty
treatment** (slide 4–5 plus the explicit "including error analysis" instruction). The "old exam sets" and
"the exercises from the entire course (most are problems from previous exams)" tell the student plainly that
the graded questions are drawn from this pool — so the paper can be drilled against, not just read.

**What the deck does not show.** No electromagnetism example at all; no gravitation, harmonic-motion or
sustainability example; no question in the actual MCQ format used by the graded papers. The revision lecture
therefore revises *physics reasoning*, not *answer-sheet technique*.

## 7. Issues and limitations

1. **The deck is not a paper and has no questions.** No question numbers, no options, no marks, no
   per-question answer. §3 is therefore a table of revision examples and topic flags. No question count,
   option count or topic frequency for a graded paper may be read out of this file.
2. **No answer key exists**, and no exam date, duration, aid rule or marking scheme is printed. The only
   format statement in the deck is "When and where – eksamensplan.dtu.dk" on slide 2. Everything said in §2
   about 4 hours / multiple choice / whole-course scope is quoted from `E26__00` via `CURRICULUM.md` §5 and
   is explicitly **not** from this lecture.
3. **The figures were never read by anyone.** `project/extracted/figures/` is empty and there is no
   vision-transcript of this deck. Only 7 of the 22 slides carry any real prose (1, 2, 3, 6, 12, 14, 22);
   slides 4, 5, 18, 19, 20 and 21 carry a heading with no body, slides 8 and 11 carry a heading plus stray
   date strings only, and slides 7, 9, 10, 13, 15, 16 and 17 are entirely figure-only with no heading
   either. **What the uncertainty examples, the rotational-energy diagram, the moment-of-inertia diagram and
   the three bare thermodynamics examples actually contain is unknown.** I have not opened the PDF, per the
   task rules, and no other extraction exists in the project.
4. **Slides 19, 20, 21 assigned to `thermodynamics` on a structural inference only** — they follow the
   "Thermodynamics" heading of slide 18 and follow the deck's pattern of heading-then-examples. Their actual
   subject is not recoverable. If the figures were ever rendered and read, this assignment could change.
5. **Slides 8 and 11 carry a re-dated footer from an older (21 April 2021) Rotation deck.** The two date
   strings "21 April" and "18 January2026" are interleaved by `pdftotext` and their exact pairing is
   uncertain. This affects the *provenance* of the content (it was authored in 2021, not 2026), not the
   physics, but it means these two slides may use notation or terminology that differs from the rest of the
   course.
6. **Only one numeric answer is derivable in the whole deck** (slide 14: W_max ≈ 380 J, Q_cold ≈ 620 J per
   cycle). It is *derived*, not keyed, and the lecture contains no solution slide for it — slides 15–17 are
   blank.
7. **Slide 6's system boundary is described only in prose.** "The system of particle and rod" is the
   lecturer's own wording; whether the intended system in the figure also includes the bearing is a
   figure-level detail that could not be checked. My reading (bearing external ⇒ linear momentum not
   conserved) follows the slide's own sentence rather than the figure.
8. **Slide 22's magnitudes a₁ and a₂ are never given in the text**, so only the qualitative profile of the
   correct answer is recoverable, not any number.
9. **Slide 3's bullet list is quoted selectively.** It is summarised above in my own words; the parenthetical
   quoted fragments are the short phrases that carry the signal ("Check your understanding", "Conceptual
   questions", "interactive", "including error analysis", "old exam sets", "most are problems from previous
   exams"). The full original wording of a 22-slide lecture deck is not reproduced.
10. **Slide numbering is inferred from the footers.** The footer counter is present on 20 of the 22 slides
    (slides 8 and 11 have the mangled "Rotation  8/11" footer), so the slide numbers used in §3 and §5 are
    read off those footers, which is unambiguous for the text-bearing slides.

## 8. Notes for the ecosystem

* **Where an extra calculator helps.** `thermodynamics` needs a **kelvin-conversion-aware** Carnot/efficiency
  calculator that also refuses a Celsius input silently — the slide-14 trap is a calculator problem as much
  as a physics one, and a tool that prints "did you mean 473.15 K?" is worth more than another formula.
  `kinematics-1d` needs a **piecewise-constant-acceleration integrator** (given a(t) in phases, return v(t),
  x(t), stopping distance), because slide 22's profile has two different deceleration magnitudes and the
  common error is using one. `rotation` needs a **moment-of-inertia calculator** for the standard shapes
  (rod, disc, sphere, hollow cylinder) plus the parallel-axis shift, and a **rotational-energy** toggle
  (½mv² ↔ ½Iω²) since slides 8 and 11 are exactly that pair.
* **Which simulation would demonstrate the recurring question.** The recurring question is *which conservation
  law applies to this system*, so the best simulation is one where **the same collision can be replayed with
  different system boundaries**: a particle striking a rod on a frictionless pivot, run once with the pivot
  included in the system (angular momentum conserved about the axis, linear momentum not) and once without it
  (both conserved) — the slide-6 point made visible. A close second is a **braking-then-crash a(t) strip**
  (slide 22) run through the existing equations-of-motion numerical machinery, so the two deceleration
  magnitudes visibly produce two different distance contributions.
* **Concepts that are under-taught.** (i) *System choice as a deliberate act* — the deck's repeated move is
  naming the system and then deciding what is external. Every site that teaches conservation should include
  a worked "which system?" prompt, not just the law. (ii) *Energy dissipation via friction in rotation*
  (slide 12): the wheel stops because of a **torque**, and students routinely blame the normal force or
  assume the kinetic energy "disappeared into rotation". (iii) *Kelvin discipline in Carnot-type problems*
  (slide 14). (iv) *Error analysis* — the lecturer calls it out twice (slides 4–5 and the strategy list),
  yet no uncertainty example survives extraction, which suggests the topic is worth more explicit teaching
  and simulation than it currently gets.
* **Exam relevance for the EM topics.** This deck contains no electromagnetism. The EM sites must not treat
  this as a scope signal: `E26__00` states the exam covers the whole course, both halves, so
  `electric-charges-fields` through `generators-motors` are as examinable as anything here. What this deck
  *does* contribute to them is the **question style** — a conservation-law judgement wrapped around a
  calculation, with multi-part stems and a distractor built on a unit or sign error.
* **Priority signal for the sites.** Of the 21 topic websites, this deck bears directly on four:
  `thermodynamics` (most items), `rotation` (four, two of them re-used slides), `uncertainties` (two, both
  unreadable) and `kinematics-1d` (one). It is a **spring-half** revision deck that tacks on thermodynamics.
  It gives no evidence about `heat-pumps` specifically, even though slide 14 is exactly the Carnot-limit
  skill the heat-pump site teaches — that cross-link is worth making from the heat-pump side.
