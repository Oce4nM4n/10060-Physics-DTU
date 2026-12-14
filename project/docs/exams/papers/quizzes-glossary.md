# Course quiz index + physics glossary (ordliste)

**Course:** DTU 10060 Physics (PG) / 10018 Physics 1 (Polytechnical Foundation)
**Fragment:** `project/docs/exams/papers/quizzes-glossary.md`
**Source type:** one quiz-collection PDF + one bilingual glossary PDF. **Neither is an examination
paper.** No exam paper, no exam date, no session number.

---

## 1. Source and provenance

| Field | `Exams/all quizzes.pdf` | `examTraining/ordliste_fysik.pdf` |
|---|---|---|
| Original file | `/Users/ayushman/02-Resources/Physics/Exams/all quizzes.pdf` | `/Users/ayushman/02-Resources/Physics/examTraining/ordliste_fysik.pdf` |
| Extracted text read | `/Users/ayushman/02-Resources/Physics/project/extracted/text/Exams_all_quizzes_pdf.txt` (407 bytes) | `/Users/ayushman/02-Resources/Physics/project/extracted/text/examTraining_ordliste_fysik_pdf.txt` (5 461 bytes) |
| Language | English (quiz titles) | Danish–English bilingual; column headers are Danish (*Engelsk udtryk* / *Dansk udtryk* / *Type*) |
| Pages | 9 (from `project/extracted/text/_manifest.json`, i.e. `pdfinfo` page count) | 2 |
| Pages claimed by the document itself | none — the extract contains no running header, footer or page-number string | none |
| Stated exam date | none | none |
| Exam duration | none — not an exam paper | none |
| Answer key | **None in the extractable text.** `project/docs/CURRICULUM.md` §3.3 describes the file as a *"quiz collection with solutions"*, so solutions are claimed to exist inside the PDF, but **no solution text, no option text and no question stem is present in the text layer** (see §7) | none — it is a vocabulary list, not an assessment |
| Context | lives in the workspace `Exams/` folder next to the 2017/2019/2020/2024/2025 papers | listed as item **5** of `examTraining/Table of Contents.html`, whose page title is *"10060 Physics (Polytechnical Foundation), Spring 2026 - Exam preparation"* |

**Duplicate copies of the glossary.** `ordliste_fysik.pdf` is byte-identical (sha1 `d80949191f4c`,
264 545 bytes) in three places in the workspace:

* `examTraining/ordliste_fysik.pdf` (the copy analysed here),
* `Unfilled Notebooks/ordliste_fysik.pdf`,
* `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/ordliste_fysik - Copy.pdf`.

All three carry the same extracted text file, so a website glossary page can cite any one of them
as canonical.

**Dates cannot be established.** Every PDF in `Exams/` has a filesystem mtime of 2 June 2026
(a bulk workspace import: the neighbouring exam papers carry mtimes 2 hours earlier on the same
day). `ordliste_fysik.pdf` carries an mtime of 30 November 2025, which is also an import
artefact. **No date in this fragment is derived from a timestamp.**

**The third file read.** `project/extracted/text/examTraining_Table_of_Contents_html.txt` is the
index page of the `examTraining/` folder. It lists five items — two Danish training papers with
solution files, two English training papers with solution files, and `ordliste_fysik`. It supplies
the folder context ("Spring 2026 – Exam preparation") and nothing else; it contains no questions.

**Reading conventions.** `pdftotext -layout` output. In the glossary the extractor wraps long
cells across lines and sometimes puts the *continuation of the Danish cell on the line above the
headword* (e.g. lines 4–6 for *Angular momentum*). The glossary was therefore re-joined by hand,
row by row, and the resulting 65 entries were re-verified against the raw file. In the quiz file
the extractor emits 9 form feeds, one per page, which fixes the page boundaries used below.

---

## 2. Format

| Aspect | `all quizzes.pdf` | `ordliste_fysik.pdf` |
|---|---|---|
| Time allowed | not stated anywhere in the extract | n/a |
| Number of items | **9 quiz units** (the index of the collection). The number of individual questions inside each quiz is **not recoverable** from the text layer | 65 glossary entries |
| Type | online self-test quizzes, one per course topic. Whether the items are multiple choice, numeric, or true/false is **not stated in the extract** | a three-column definition table: English headword / Danish equivalent / type of quantity |
| Options per item | unknown — no option text is extractable | n/a |
| Multiple-correct items | unknown. The course's *exam* papers (a different family of documents) do sometimes allow combined answers — see the front-matter warning quoted in `docs/exams/papers/201905.md` §1 — so quiz items of the "select all that apply" kind cannot be ruled out | n/a |
| Stated aids / formulas | none stated. The course's own formula booklet (`Notebooks/FormulaBooklet.pdf`) is the de-facto recall aid for the whole course | none |
| Marking | not stated. No pass mark, no negative marking, no attempt limit is recoverable | n/a |

**Page-by-page layout of the quiz collection** (reconstructed from the nine form feeds):

| PDF page | Extractable text |
|---|---|
| 1 | `1. Kinematics 1d` |
| 2 | `2. Kinematics 2d` |
| 3 | `3. Uncertainties` |
| 4 | `4. Newton's laws`, then `5. Application of Newton's laws`, then a lone `,` artefact |
| 5 | `6. Energy and work`, then `7. Momentum and collisions` |
| 6 | `8. Rotation of rigid bodies` |
| 7 | the pure-rolling sentence (see below), then `9. Equations of motion` |
| 8 | nothing (no text layer) |
| 9 | nothing (no text layer) |

The blank-line runs between headings are vertical whitespace, and the headings themselves are the only
text on their pages. The diagnosis is therefore that **the quiz bodies are raster images**
(a 9-page, 1.5 MB PDF whose text layer is 407 bytes). Each quiz page carries a typed heading and,
in one case, one sentence of body text; everything else is content that `pdftotext` cannot reach.

**The single complete body sentence in the whole extraction**, on page 7, immediately before the
`9. Equations of motion` heading:

> "For a wheel rolling without slipping, the velocity of any point is the vector sum of its
> forward translation and its rotation around the center."

This is the only complete explanatory sentence anywhere in the quiz collection, and it is the only
piece of quiz *content* that survives extraction. It is a statement of the pure-rolling kinematic
relation, and it is attributed to the rotation material in §3 and §4.

---

## 3. Question-by-question table

### 3.1 The nine course quizzes

The unit of analysis is the **quiz**, because the quiz is the only question-level object the
source exposes. Every row below is one quiz, in the order the collection presents them.

**Difficulty rule (stated, because the items are not in the text layer).** The quiz items could
not be read, so difficulty is estimated from the breadth of the course material the quiz has to
cover, using the lecture/exercise mapping in `project/docs/CURRICULUM.md` §3.1–3.2:

* **EASY** — the quiz would test one narrow concept or pure definition recall.
* **MEDIUM** — one lecture with a multi-concept exercise set behind it.
* **HARD** — the topic spans two or more lectures, or two exercise sheets, or a numerical
  simulation notebook in addition to an exercise sheet.

Under this rule **no quiz in the collection lands in the EASY band** — every one of them is a
whole-lecture self-test — so the column reads MEDIUM or HARD only.

**Trap rule (stated).** The option lists are not extractable, so the trap column is a
*topic-level* statement about the misconception the course's own lecture and exercise material for
that topic is built to defeat. It is **not** read off a printed distractor.

| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
|---|---|---|---|---|---|
| 1 | `kinematics-1d` | The whole of 1-D kinematics: position, displacement, velocity, acceleration and the constant-acceleration kinematics; reading position-time and velocity-time graphs | MEDIUM | no key | Sign and direction confusion: treating displacement and distance as the same quantity, and reading a graph's slope without checking its axis |
| 2 | `kinematics-2d` | 2-D kinematics: vector components, relative motion, projectile motion and uniform circular motion | MEDIUM | no key | Component resolution done in the wrong order, or treating projectile motion as two independent 1-D problems with no shared clock |
| 3 | `uncertainties` | Experimental method: measurement uncertainty, propagation through a calculation, significant figures and graphical uncertainty | HARD | no key | Adding absolute uncertainties instead of adding them in quadrature, or quoting a result to more digits than the input supports |
| 4 | `forces` | Newton's three laws, free-body diagrams, gravitational and contact forces, equilibrium | MEDIUM | no key | Drawing only the forces that "matter" and forgetting the balancing reaction, or omitting weight from the free-body diagram |
| 5 | `forces` | Applying Newton's laws to concrete situations: friction, inclined planes, pulleys, circular motion and fictitious forces | MEDIUM | no key | Using the wrong normal force (e.g. mg on an incline) and therefore the wrong friction, or applying F = ma in a non-inertial frame without the pseudo-force |
| 6 | `work-and-energy` | Work done by each force, the work–kinetic-energy theorem, power, and the choice between the energy and the Newton route | MEDIUM | no key | Sign error on work (force opposing the displacement), or failing to notice that "work" is a scalar and must be summed algebraically |
| 7 | `collisions` | Linear momentum, impulse, the three collision types (elastic, inelastic, perfectly inelastic) and centre-of-mass reasoning | MEDIUM | no key | Treating momentum as a scalar, or assuming kinetic energy is conserved in every collision because momentum is |
| 8 | `rotation` | Rotation of rigid bodies: angular position/velocity/acceleration, moment of inertia, torque and angular momentum, pure rolling | HARD | no key | The pure-rolling misconception the collection states outright: treating a rim point's velocity as pure translation and forgetting the rotational contribution ω × r |
| 9 | `equations-of-motion` | Setting up and integrating the equations of motion; numerical simulation of a dynamical system rather than a closed-form solution | HARD | no key | Setting up the model wrong (wrong force term, wrong initial condition) and getting a numerically stable-looking but physically wrong trajectory |

### 3.2 Glossary terms a student must be able to define

All **65** entries of `ordliste_fysik.pdf`, in source order. The "Type" column is reproduced
verbatim from the source (it is the instructor's own annotation and is exam-relevant in its own
right — it encodes the vector/scalar distinction the exam tests). "—" means the source leaves the
cell blank. The topic slug is this analysis's assignment of where the term is examinable.

| # | English term | Danish equivalent | Type (source) | Topic (slug) |
|---|---|---|---|---|
| 1 | Acceleration | Acceleration | Vektor | `kinematics-1d` |
| 2 | Angular acceleration | Vinkelacceleration | Vektor | `rotation` |
| 3 | Angular momentum | Impulsmoment, angulært moment, bevægelsesmændemoment | Vektor | `rotation` |
| 4 | Angular position | Vinkel | Skalar | `rotation` |
| 5 | Angular velocity | Vinkelhastighed | Vektor | `rotation` |
| 6 | Center of mass | Massemidtpunkt, tyngdepunkt | Vektor | `collisions` |
| 7 | Coefficient of performance | Virkningsgrad | Skalar | `heat-pumps` |
| 8 | Component | Komposant | Skalar | `kinematics-2d` |
| 9 | Cosmic Microwave Background Radiation | Kosmisk mikrobølgebaggrundsstråling | — | `other` |
| 10 | Damping | Dæmpning | — | `harmonic-motion` |
| 11 | Dark matter | Mørkt stof | — | `other` |
| 12 | Displacement | Forskydning | Vektor | `kinematics-1d` |
| 13 | Distance | Afstand | Ikke-negativ skalar | `kinematics-1d` |
| 14 | Elastic collision | Elastisk stød | Kinetisk energi er bevaret | `collisions` |
| 15 | Equilibrium | Ligevægt | — | `forces` |
| 16 | Equipartition | Ligefordelingsloven | — | `thermodynamics` |
| 17 | Escape speed | Undvigelsesfart | Skalar | `gravitation` |
| 18 | Fictitious force | Fiktiv kraft | Vektor | `forces` |
| 19 | Force(s) | Kraft (kræfter) | Vektor | `forces` |
| 20 | Gauge | Mål | — | `thermodynamics` |
| 21 | Gravity | Tyngdekraft | Vektor | `gravitation` |
| 22 | Impulse | Kraftens impuls | Vektor | `collisions` |
| 23 | Inelastic collision | Uelastisk stød | Kinetisk energi går tabt | `collisions` |
| 24 | Inertial frame | Inertialsystem | Koordinatsystem | `forces` |
| 25 | Isentropic process | Isentrop, dvs. konstant entropi | — | `thermodynamics` |
| 26 | Isobaric process | Isobar, dvs. konstant tryk | — | `thermodynamics` |
| 27 | Isochoric process | Isocor, dvs. konstant volumen | — | `thermodynamics` |
| 28 | Isothermal process | Isoterm, dvs. konstant temperatur | — | `thermodynamics` |
| 29 | Kinetic friction | Kinematisk friktion | Ved relativ bevægelse | `forces` |
| 30 | Latent heat | Latent varme | Positiv skalar | `thermodynamics` |
| 31 | Lever arm | Arm, momentarm | Skalar | `rotation` |
| 32 | Linear momentum, momentum | Impuls, bevægelsesmængde | Vektor | `collisions` |
| 33 | Mean free path | Middelfri vejlængde | Skalar | `thermodynamics` |
| 34 | Moment of inertia | Inertimoment | Ikke-negativ skalar | `rotation` |
| 35 | Net force, total force, resultant force, sum of forces | Resulterende kraft, summen af kræfter | Vektor | `forces` |
| 36 | Oscillation | Svingning | — | `harmonic-motion` |
| 37 | Parallel-Axis Theorem | Parallelakseteoremet, Steiners sætning | — | `rotation` |
| 38 | Perfectly inelastic collision | Fuldstændig uelastisk stød | Legemer hænger sammen | `collisions` |
| 39 | Planetary motion | Planetbevægelse | — | `gravitation` |
| 40 | Position | Position, sted | Vektor | `kinematics-1d` |
| 41 | Power | Effekt | Skalar | `work-and-energy` |
| 42 | Pure rolling | Rulning, ren rulning | — | `rotation` |
| 43 | Reynolds number | Reynolds tal | Positiv skalar | `other` |
| 44 | Rigid object | Stift legeme | — | `rotation` |
| 45 | Scalar product | Prikprodukt, skalarprodukt, indre produkt | Skalar | `work-and-energy` |
| 46 | Shear stress | Forskydningsspænding | Skalar | `other` |
| 47 | Simple harmonic motion | Harmonisk svingning | — | `harmonic-motion` |
| 48 | Solid | Faststof | — | `thermodynamics` |
| 49 | Specific heat | Specifik varmekapacitet | Positiv skalar | `thermodynamics` |
| 50 | Speed | Fart | Ikke-negativ skalar | `kinematics-1d` |
| 51 | Spring | Fjeder | — | `harmonic-motion` |
| 52 | Static equilibrium | Statisk ligevægt | — | `forces` |
| 53 | Strain | Tøjning | Normal en skalar, men er en tensor generelt | `other` |
| 54 | Stress | Mekanisk spænding | Normalt en skalar, men er en tensor generelt | `other` |
| 55 | Tension | Spænding | Ikke-negativ skalar | `forces` |
| 56 | Thermal energy | Termisk energi | Positiv skalar | `thermodynamics` |
| 57 | Torque | Kraftmoment | Vektor | `rotation` |
| 58 | Uniform circular motion | Jævn cirkelbevægelse | — | `kinematics-2d` |
| 59 | Vaporization | Fordampning | — | `thermodynamics` |
| 60 | Vector product | Krydsprodukt, ydre produkt | Vektor | `rotation` |
| 61 | Velocity | Hastighed | Vektor | `kinematics-1d` |
| 62 | Viscosity | Viskositet | Positiv skalar | `other` |
| 63 | Weight | Tyngdekraft | Vektor (kraft) | `forces` |
| 64 | Work | Arbejde | Skalar | `work-and-energy` |
| 65 | Work-kinetic energy theorem | Arbejdssætningen, den levende krafts princip | — | `work-and-energy` |

**Type-column distribution (65 entries, exactly as extracted):**

| Type tag | Count |
|---|---|
| Vektor | 16 |
| Vektor (kraft) | 1 |
| Skalar | 10 |
| Positiv skalar | 5 |
| Ikke-negativ skalar | 4 |
| Kinetisk energi er bevaret | 1 |
| Kinetisk energi går tabt | 1 |
| Koordinatsystem | 1 |
| Ved relativ bevægelse | 1 |
| Legemer hænger sammen | 1 |
| Normal en skalar, men er en tensor generelt | 1 |
| Normalt en skalar, men er en tensor generelt | 1 |
| *(cell left blank)* | 22 |
| **Total** | **65** |

So 43 of 65 entries carry a type annotation; 22 do not. 36 of the 43 are quantitative type tags
(vector / scalar / positive scalar / non-negative scalar) and 7 are semantic ones.

---

## 4. Worked reasoning for the questions you could not decode

**Every quiz item in this source is undecodable**, so this section covers all nine quizzes. For
each one: what the quiz asks, the raw extracted option text, and the reading settled on with its
justification.

**Raw option text available for all nine quizzes: none.** The extraction contains no option
strings, no question stems and no solution text. The only item-level text in the entire 9-page
PDF is the pure-rolling sentence reproduced in §2. So there is no fraction, radical, subscript or
superscript to decode here, and the usual numerator/denominator validation rule has nothing to
apply to. **No answer letter is claimed anywhere in this fragment.**

**Q1 — Kinematics 1d.** *Asks:* a self-test of one-dimensional kinematics: the meaning and
sign of position, displacement, velocity and acceleration, the constant-acceleration relations,
and how to read a position-time or velocity-time graph. *Raw extract:* `1. Kinematics 1d` and
nothing else on page 1. *Reading settled on:* the quiz covers the whole of Lecture 1
(`content/Kinematics_1d/`, `10060_1D_kinematics_F2026_efter.pdf`) plus the chapter-3 exercise
sheet. *Justification:* the heading names the topic in the course's own lecture-title form
("Kinematik 1D"), and the collection is topic-scoped, one quiz per lecture block, in lecture
order. *Confidence:* the topic mapping is high; the internal item count is unknowable.

**Q2 — Kinematics 2d.** *Asks:* two-dimensional kinematics — components, relative motion,
projectile motion, uniform circular motion. *Raw extract:* `2. Kinematics 2d`, page 2, no body
text. *Reading settled on:* the quiz belongs to Lecture 2 *Kinematik 2D*
(`allSlides/allSlides_10060_2D_kinematics_F2026_efter.pdf`). *Justification:* the collection's
ordering (1-D kinematics → 2-D kinematics → uncertainties → Newton → …) reproduces the spring
lecture order recorded in `CURRICULUM.md` §3.1. *Confidence:* topic mapping high.

**Q3 — Uncertainties.** *Asks:* measurement uncertainty and its propagation, significant figures,
graphical uncertainty. *Raw extract:* `3. Uncertainties`, page 3, no body text. *Reading settled
on:* this is the only quiz in the collection covering the experimental-method block (Lectures 3
and 4, `content/Uncertainities/` and `content/Experiments2/`). *Justification:* the heading uses
the course's own Danish topic name (Usikkerheder) in English form, and no later quiz covers
uncertainties or experimental method. *Confidence:* topic mapping high; note that this quiz
covers **two** lectures, which is why it is rated HARD.

**Q4 — Newton's laws.** *Asks:* the three laws, free-body diagrams, force types, equilibrium.
*Raw extract:* `4. Newton's laws`, page 4. *Reading settled on:* Lecture 5 *Forces 1*
(`allSlides/allSlides_10060_F2026_Lecture5_Forces_1_after.pdf`, `allSlides_10060_Newtons
love_F2026_efter.pdf`). *Justification:* the following quiz is explicitly "Application of
Newton's laws", which is the course's Lecture 6 title, so quiz 4 must be the Lecture 5 material.
*Confidence:* topic mapping high.

**Q5 — Application of Newton's laws.** *Asks:* Newton's laws applied to concrete situations —
friction, inclines, pulleys, circular motion, non-inertial frames. *Raw extract:*
`5. Application of Newton's laws` on page 4, followed only by whitespace and a lone `,`
artefact. *Reading settled on:* `forces`, specifically the Lecture 6 / chapter-6 material
(`content/Forces/Lecture6_Force2_After.pdf`,
`Exercises and Solutions/Problems_in_chapter_6_Physics_Copy.pdf`). *Justification:* the title is
verbatim the course's own lecture title *Anvendelse af Newtons love*
(`allSlides_Forel_sning_6_Anvendelse_af_Newtons_love_pdf.txt`). The stray comma is a
rendering artefact of an image label, not a fragment of an option. *Confidence:* topic mapping
high.

**Q6 — Energy and work.** *Asks:* work done by forces, the work–kinetic-energy theorem, power.
*Raw extract:* `6. Energy and work`, page 5, no body text. *Reading settled on:*
`work-and-energy` (Lecture 8 / chapter 7). *Justification:* the course's Lecture 8 is titled
*Arbejde og kinetisk energi* and `CURRICULUM.md` maps Lecture 8 to `work-and-energy` and
Lecture 9 to `energy-conservation`; this quiz is labelled with the Lecture 8 concept, not the
Lecture 9 one, so the slug is `work-and-energy` and not `energy-conservation`. *Confidence:*
topic mapping high; see §7 for the caveat that the quiz may also touch
`energy-conservation`/`potential-energy`.

**Q7 — Momentum and collisions.** *Asks:* linear momentum, impulse, elastic / inelastic /
perfectly inelastic collisions. *Raw extract:* `7. Momentum and collisions`, page 5, no body
text. *Reading settled on:* `collisions` (Lecture 10 / chapter 9,
`content/Collisions/Collisions_and_Momentum_Copy.pdf`). *Justification:* the title is verbatim
the course lecture title *Impacts and Conservation of Momentum*; `CURRICULUM.md` maps that
lecture to `collisions`. *Confidence:* topic mapping high.

**Q8 — Rotation of rigid bodies.** *Asks:* rigid-body rotation — moment of inertia, torque,
angular momentum, and the kinematics of rolling. *Raw extract:* `8. Rotation of rigid bodies` on
page 6, and on page 7 the sentence *"For a wheel rolling without slipping, the velocity of any
point is the vector sum of its forward translation and its rotation around the center."*
*Reading settled on:* `rotation` (Lectures 11 and 12 / chapters 10 and 11). *Justification:* the
heading is the course's own topic name; the extracted sentence is pure-rolling kinematics, which
belongs to the rotation block, and it sits immediately after the quiz-8 heading in the reading
order. *Confidence:* topic mapping high; **attribution of the sentence to quiz 8 rather than to
quiz 9 is an inference from subject matter and position**, and it is flagged in §7.

**Q9 — Equations of motion.** *Asks:* building and solving the equations of motion, including
numerical simulation. *Raw extract:* `9. Equations of motion` on page 7, no body text; pages 8
and 9 have **no text layer at all** — they may hold the tail of quiz 9's content or additional
image-only material that cannot be identified. *Reading settled on:* `equations-of-motion`
(Lecture 7 *Equations of Motion*, the numerical-simulation block). *Justification:* the title is
verbatim the course's Lecture 7 title; `CURRICULUM.md` maps it to `equations-of-motion`, and
notes that harmonic motion is taught inside this same lecture. *Confidence:* topic mapping high;
whether pages 8–9 belong to quiz 9 is unknowable.

**Glossary decoding.** The glossary has no fractions, radicals or exponents, so the decoding rule
does not apply. The only real decoding problem was **cell wrapping**: `pdftotext -layout` broke
long cells over two or three lines, and in four rows the Danish continuation is printed on the
line **above** the headword rather than below it (*Angular momentum*, lines 4–6;
*Parallel-Axis Theorem*, 45–47; *Scalar product*, 55–57; *Work-kinetic energy theorem*, 81–83),
while *Isothermal process* (32–34) starts above the headword and ends below it. In two more rows
it is the **English** headword that wraps (*Cosmic Microwave Background Radiation*, 12–13;
*Net force, total force, resultant force, sum of forces*, 41–43). Each of these was re-joined by
hand and then checked back against the raw file. Two entries carry a type tag split across the
row break (*Strain* at lines 65–67 and *Stress* at 68–70) and were re-joined as
"Normal en skalar, men er en tensor generelt" and "Normalt en skalar, men er en tensor
generelt" respectively, preserving the instructor's own difference in wording.

---

## 5. Topic distribution

### 5.1 Quiz units by topic

| Topic slug | Number of quizzes | Which quizzes |
|---|---|---|
| `kinematics-1d` | 1 | Q1 |
| `kinematics-2d` | 1 | Q2 |
| `uncertainties` | 1 | Q3 |
| `forces` | 2 | Q4, Q5 |
| `work-and-energy` | 1 | Q6 |
| `collisions` | 1 | Q7 |
| `rotation` | 1 | Q8 |
| `equations-of-motion` | 1 | Q9 |
| **Total** | **9** | |

**Summary of the quiz-count distribution:** 8 distinct topic slugs carry a quiz. Seven slugs
carry exactly one quiz; `forces` carries two. **No quiz was found for 13 of the course's 21
topics:** `potential-energy`, `energy-conservation`, `harmonic-motion`, `gravitation`,
`thermodynamics`, `heat-pumps`, `sustainability-flywheels`, `electric-charges-fields`,
`electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`,
`electromagnetic-induction`, `generators-motors`. **The entire autumn half of the course
(10 of the 21 topics — thermodynamics, heat pumps, gravitation, sustainability/flywheels and the
six electromagnetism topics) has no course quiz at all.** The nine quizzes cover only the spring
mechanics spine.

### 5.2 Glossary terms by topic

| Topic slug | Number of terms | Terms |
|---|---|---|
| `rotation` | 11 | Angular acceleration, Angular momentum, Angular position, Angular velocity, Lever arm, Moment of inertia, Parallel-Axis Theorem, Pure rolling, Rigid object, Torque, Vector product |
| `thermodynamics` | 12 | Equipartition, Gauge, Isentropic process, Isobaric process, Isochoric process, Isothermal process, Latent heat, Mean free path, Solid, Specific heat, Thermal energy, Vaporization |
| `forces` | 9 | Equilibrium, Fictitious force, Force(s), Inertial frame, Kinetic friction, Net force/total force/resultant force/sum of forces, Static equilibrium, Tension, Weight |
| `kinematics-1d` | 6 | Acceleration, Displacement, Distance, Position, Speed, Velocity |
| `collisions` | 6 | Center of mass, Elastic collision, Impulse, Inelastic collision, Linear momentum/momentum, Perfectly inelastic collision |
| `harmonic-motion` | 4 | Damping, Oscillation, Simple harmonic motion, Spring |
| `work-and-energy` | 4 | Power, Scalar product, Work, Work-kinetic energy theorem |
| `gravitation` | 3 | Escape speed, Gravity, Planetary motion |
| `kinematics-2d` | 2 | Component, Uniform circular motion |
| `heat-pumps` | 1 | Coefficient of performance |
| `other` | 7 | Cosmic Microwave Background Radiation, Dark matter, Reynolds number, Shear stress, Strain, Stress, Viscosity |
| **Total** | **65** | |

**Summary of the glossary distribution:** 65 terms over 10 of the 21 course topics, plus 7 terms
that fit no course topic. The five electromagnetism topics, `potential-energy`,
`energy-conservation`, `equations-of-motion`, `sustainability-flywheels` and `uncertainties` carry
**no** glossary term. The glossary is therefore a *mechanics-and-thermodynamics* vocabulary list:
it covers the spring half plus the autumn thermal block, and stops short of electricity and
magnetism entirely.

---

## 6. Recurring traps and question types

**The vector/scalar distinction is the single most repeated idea in the source.** 36 of the 65
glossary entries carry a quantitative type tag, and those tags are chosen to separate pairs that
students habitually conflate:

* `Speed` (non-negative scalar) vs `Velocity` (vector) vs `Displacement` (vector) vs `Distance`
  (non-negative scalar) — the classic kinematics four-way trap.
* `Work` (scalar) vs `Torque` (vector) vs `Impulse` (vector) vs `Force(s)` (vector).
* `Moment of inertia` and `Tension` are **non-negative** scalars, not merely scalars — the source
  insists on the stronger constraint, which is the kind of precision a multiple-choice option
  exploits.
* `Scalar product` vs `Vector product` — both are products of two vectors but differ in type and
  in the physics they unlock (work vs torque and angular momentum).
* `Stress` and `Strain` are annotated as "normally a scalar, but generally a tensor" — a
  deliberate two-level answer that a one-line MCQ option can exploit.

**Definitional traps that are set up as contrast pairs.** The three collision types are given as
type tags rather than prose: *elastic* = kinetic energy conserved, *inelastic* = kinetic energy
lost, *perfectly inelastic* = the bodies stick together. A student who knows that momentum is
always conserved but cannot separate the three energy cases will get exactly one of these right.
`Kinetic friction` is tagged "at relative motion", which separates it from static friction.

**The naming trap.** *Gravity* and *Weight* are two separate entries with the **same** Danish
word (*Tyngdekraft*), yet they are given different type tags ("Vektor" and "Vektor (kraft)").
A student preparing from the Danish side alone cannot distinguish the two rows; the English
column is the only thing that separates them. This is the clearest single argument for publishing
the glossary bilingually.

**The one explicit conceptual statement in the quizzes** is the pure-rolling sentence: the
velocity of any point of a wheel rolling without slipping is the vector sum of the forward
translation and the rotation about the centre. That is exactly the misconception the rotation
block exists to kill — treating a rim point as if it only translates — and it is also the most
commonly mis-set-up "which point is momentarily at rest" question. The collection therefore
indicates that **pure rolling is a live exam topic inside the rotation quiz**.

**Question types inferable from the collection's design.** The collection is topic-scoped and
sequential, i.e. it is a *syllabus checklist* rather than a mixed paper: the exam papers (a
different family) mix the whole course, but the quizzes do not. That makes the quizzes the best
available instrument for *coverage* auditing and a poor instrument for *timing*.

**Distractor types.** None could be read. What can be said from the course material behind each
quiz is that the four error families the course's mechanics blocks most often target are also the
ones the glossary's type column is designed to catch: **sign errors** (work, torque, impulse),
**vector/scalar category errors** (treating a dot product as a vector, a scalar product as a
vector), **unit and factor-of-two slips** (radians vs revolutions, kg vs N, a factor ½ in the
moment of inertia of standard bodies), and **wrong-model errors** (ignoring a force, using the
wrong normal force, integrating the wrong equation of motion).

---

## 7. Issues and limitations

1. **The quiz bodies are not in the text layer — this is the dominant limitation of the source.**
   `Exams/all quizzes.pdf` yields 407 bytes across 9 pages: nine headings, one complete
   sentence, one stray comma, and whitespace. Every question stem, every option list and every
   solution is raster content inside the PDF. **No question-level analysis of the quizzes is
   possible from the extract**, and none is offered. The project rule ("never open a PDF") was
   respected: nothing was opened.
2. **No answer key is available for the quizzes.** `CURRICULUM.md` §3.3 calls the file a
   *"quiz collection with solutions"*, so a key is claimed to exist inside the PDF, but it is not
   reachable in the text layer. All nine rows in §3.1 therefore read **"no key"**, and no answer
   letter is derived anywhere. The fraction-decoding rule supplied for the other fragments could
   not be exercised at all, because there is no option text to apply it to.
3. **The item count per quiz is unknown.** The nine headings are the only countable objects.
   Whether "Kinematics 1d" is 5 items or 25 cannot be recovered, so **no question-frequency or
   exam-weight statistic can be derived from this source** — only the quiz-to-topic mapping.
4. **Pages 8 and 9 of the quiz PDF have no text layer at all.** They may hold the tail of quiz 9,
   further quizzes, or image-only material. They are counted in the page total (9) but contribute
   nothing readable.
5. **Attribution of the pure-rolling sentence is an inference.** It sits on page 7, above the
   `9. Equations of motion` heading, which is technically ambiguous. It is attributed to the
   rotation quiz (Q8) because it is pure-rolling kinematics and because it immediately follows the
   `8. Rotation of rigid bodies` heading in reading order. This could be wrong.
6. **The difficulty ratings in §3.1 are estimates, not observations.** The rule used is stated
   above the table. They are a reasonable proxy for topic breadth but they are **not** the
   difficulty of the actual quiz items, which were not read.
7. **The trap column in §3.1 is inferred, not transcribed.** No distractor was read; each entry
   names the misconception the owning lecture is built around. It should not be cited as
   "the distractor used in quiz N".
8. **Two glossary cells look damaged or unusual in the source itself** and are reproduced as
   found, not corrected: *Angular position* has the Danish cell **"Vinkel"** with no
   *-position* (it may be truncated, or the instructor may use the short form), and
   *Isochoric process* has the Danish **"Isocor"** where Danish usage would normally be *isokor*
   / *isochor* — a probable typo in the course's own file. Both are flagged rather than
   silently repaired.
9. **The glossary's type column is incomplete by design.** 22 of 65 entries have no type at all:
   *Cosmic Microwave Background Radiation*, *Damping*, *Dark matter*, *Equilibrium*,
   *Equipartition*, *Gauge*, the four iso-processes, *Oscillation*, *Parallel-Axis Theorem*,
   *Planetary motion*, *Pure rolling*, *Rigid object*, *Simple harmonic motion*, *Solid*,
   *Spring*, *Static equilibrium*, *Uniform circular motion*, *Vaporization* and the
   *Work-kinetic energy theorem*. This is the instructor's own annotation density, not an
   extraction loss — the cells are genuinely blank in the text.
10. **The "Type" column is not a physics-type column in every row.** Four entries use the column
    for a *property* instead (*Kinetisk energi er bevaret*, *Kinetisk energi går tabt*,
    *Ved relativ bevægelse*, *Legemer hænger sammen*), one for a *coordinate-system category*
    (*Koordinatsystem* for *Inertial frame*), and two for a scalar/tensor caveat. Any tool that
    parses the column as an enum must handle these.
11. **No date, duration, aid list or marking scheme exists for either document.** The quizzes are
    online self-tests and the glossary is a reference list; neither carries exam front matter.
    Filesystem timestamps are workspace-import artefacts (§1) and were not used as evidence.
12. **The `Table of Contents.html` contributes context only.** It was read for the folder
    structure and confirms the glossary's placement in Spring-2026 exam-preparation material; it
    contains no questions and no dates.
13. **The glossary's three identical copies** mean a future reader could find a "different"
    version. They are byte-identical (sha1 `d80949191f4c`), so any divergence in future extractions
    would be a tooling change, not a content change.

---

## 8. Notes for the ecosystem

**The quizzes are a coverage instrument, not a practice paper.** They cover 8 of the 21 topics
and only the spring mechanics spine. Their real value is as a **syllabus checklist**: the nine
headings are the course's own statement of what it self-tests, in lecture order. The learning
websites should use them as a "you have met the course's own self-test here" badge on the eight
covered topics, and should **not** present quiz 1–9 as a course-wide practice set.

**The biggest ecosystem gap this source exposes: the autumn half has no quiz.** Ten topics —
`thermodynamics`, `heat-pumps`, `gravitation`, `sustainability-flywheels`,
`electric-charges-fields`, `electric-potential-currents`, `magnetic-fields-forces`,
`sources-magnetic-field`, `electromagnetic-induction`, `generators-motors` — are examinable but
have **no course quiz**. Seven of them (the six electromagnetism topics plus
`sustainability-flywheels`) have neither a course quiz nor a glossary term, so they are covered by
neither of the course's own two self-check instruments. The course overview states the exam
covers the whole course, both halves. Every autumn topic website therefore has to **generate its
own self-test from the material it owns**; the course supplies none. These are the websites most
in need of authored practice items.

**Which topic websites need an extra calculator or tool:**

* `uncertainties` — an uncertainty-propagation calculator (rule-of-thumb, worst case and
  quadrature) plus a significant-figures readout. This is the one quiz whose topic is a
  *method* rather than a formula set, so the tool does the bookkeeping.
* `equations-of-motion` — a small ODE/numerical integrator widget (the course's own block is
  "Equations of Motion and Numerical Simulation"); let the student enter a force model and read
  the trajectory.
* `collisions` — a 1-D collision solver with an elastic / inelastic / perfectly-inelastic switch
  that prints momentum before-and-after and kinetic-energy loss; the glossary's three collision
  type tags become the switch labels.
* `rotation` — a moment-of-inertia table calculator for the standard bodies (disc, ring, rod,
  solid sphere, hollow sphere) plus the parallel-axis shift, and a rad/s ↔ rev/min converter.
* `work-and-energy` — a unit-consistent work/power calculator and a "force × displacement
  along the path" schematic, because the sign convention is where this topic's errors live.
* `kinematics-2d` — a projectile solver with a launch-angle sweep; useful for the component
  intuition that the 2-D quiz is built around.

**Which simulation would demonstrate the recurring question.** The single extractable quiz
sentence is the pure-rolling relation, so the highest-value simulation in this whole source is a
**rolling-wheel animation**: a wheel rolling without slipping with visible translation and
rotation vectors, a marked point on the rim, and a live readout of v_point = v_cm + ω × r. It
instantly shows why the top of the wheel moves at 2v and the contact point is momentarily at rest.
Pair it with a toggle for "slipping", so the same widget can demonstrate the friction condition.
A second, cheap win is a **vector/scalar sorter widget** for the glossary's 36 quantitatively
typed terms — drag a term into "vector" or "scalar", with the non-negative and positive
sub-categories — because that is the pair of distinctions the glossary exists to drill.

**Concepts that look under-taught relative to the evidence in this source:**

* **Pure rolling** — the only concept this source states in full sentences, yet it lives in the
  rotation lecture and is easy to skip; it is the highest-confidence under-taught item here.
* **The scalar/vector boundary** — 36 typed glossary entries, and the distinction that most of the
  course's mechanics vocabulary turns on. It should be a first-class, separately-assessed block
  rather than an aside in each topic.
* **Energy conservation vs work-and-energy** — the quiz collection separates them (quiz 6 is the
  work/energy theorem; the conservation lecture has no quiz), but the glossary merges them
  ("Arbejdssætningen, den levende krafts princip"). The websites should keep the two slugs
  distinct and cross-link them.
* **Uncertainties** — a full two-lecture block with two dedicated notebooks and one quiz. A
  topic that is both heavily taught and thinly self-tested should carry the strongest
  calculator and the most worked examples of the spring half.
* **The three collision cases and the four iso-processes** — the glossary gives each of these a
  one-line definition (the collision cases with a type tag, the iso-processes with a defining
  phrase such as "dvs. konstant tryk"). That is a strong hint that the exam tests the
  *distinction* rather than the derivation: a small multi-column comparison widget (four iso-
  processes × {constant quantity, first law, work done, heat}) would cover both the quiz and the
  glossary need.

**The glossary should be published bilingually, as a shared widget, on every topic page.** The
Danish column is what a Danish-reading student is tested on, the English column is what the exam
papers are written in, and the type column is a free, instructor-authored answer key for the
scalar/vector question. One canonical source (`examTraining/ordliste_fysik.pdf`, identical to the
two other copies) should back a single shared page under `Reference Material/`, with each of the
ten course topics that the glossary covers deep-linking to its own rows.
