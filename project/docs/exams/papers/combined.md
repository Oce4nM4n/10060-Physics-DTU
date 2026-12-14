# Combined exams and solutions (course handout)

## 1. Source and provenance

| Field | Value |
|---|---|
| Original PDF | `Exercises and Solutions/Combined exams and solutions.pdf` (workspace root) — 33 pages, 7 198 447 bytes, sha1 `ad9d9237cdf2` (values from `project/extracted/text/_manifest.json`) |
| Text actually read | `project/extracted/text/Exercises_and_Solutions_Combined_exams_and_solutions_pdf.txt` — `pdftotext -layout` output, 3 391 characters over 33 form-feed pages (34 split segments; the trailing segment after the last form feed is empty). No PDF was opened. |
| What the document is | A student-made revision handout that concatenates six past DTU exams with the author's own worked answers, prepared for the 2026 summer test. The cover page reads "EXAMS AND ANSWERS / COMBINED", "For the Physics summer test 2026, by Sofiia", "DTU LYNGBY CAMPUS". |
| Sections (in order) | Exam 2017 a, Exam 2017 b, Exam 2019, EXAM 2024, EXAM 2020, EXAM 2025 — in that order, which is *not* chronological |
| Language | Mixed: the exam content is in English; the table-of-contents heading is the Russian word "Оглавление" ("Table of Contents"), so the handout was assembled in a Russian-language word processor. |
| Answer key | **Partial / indirect.** The handout carries no machine-readable key of its own. It embeds typed answer annotations for individual questions, but the authoritative letters come from the official standalone answer files for the same papers, which were read for cross-validation (see below). One of the six embedded exams (2020) has **no answer file anywhere in the workspace**. |
| Cross-validation sources read | `Exams_201905_English_Answers_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`, `Exams_201705_English_Answers_extra_pdf.txt`, `Exams_201708_English_Answers_extra_pdf.txt`, and the five standalone exam texts `Exams_201905_English_Exam_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2024_pdf.txt`, `Exams_202005_English_Exam_pdf.txt`, `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`, `Exams_201705_English_Exam_pdf.txt`, `Exams_201708_English_Exam_pdf.txt` — all extracted `.txt`, never the PDFs. |

**The single most important provenance fact: this PDF is image-based.** `pdftotext -layout` recovers
text from only **19 of its 33 pages**; the other **14 pages carry no text layer at all** — they are
pictures of exam pages and handwritten or typed annotations that were flattened into the page
bitmap before the PDF was written. Everything reported below is therefore either (a) the author's
own typed captions, which survived as live text, or (b) the handful of pages where the exam text
was re-typed rather than screenshotted. The 2019 wolf questions and the 2024 stacked-box questions
are re-typed (their wording differs slightly from the official papers, and the official page footers
are gone), which is why they alone have full stems in the extraction.

**Page mapping.** The table of contents is on PDF page 2 and its dot-leader numbers are one less
than the PDF page index, because the cover is unnumbered and the contents page is internal page 1.
The mapping is exact and consistent for all six headings: contents "2/6/10/18/22/28" ↔ PDF pages
3/7/11/19/23/29, giving section lengths of 4 + 4 + 8 + 4 + 6 + 5 = 31 pages plus cover and
contents = 33. This is a numbering convention, not an error in the contents.

**Individual papers embedded** (formats taken from each paper's own front matter):

| Section | Paper | Course | Date | Items | Duration | Aids | Key |
|---|---|---|---|---|---|---|---|
| Exam 2017 a | `Exams_201705_English_Exam_pdf.txt` (16 pp.) | 10018 Physics 1 | Sat 20 May 2017 | 15 MCQ | 4 h | All aids | Yes — `Exams_201705_English_Answers_extra_pdf.txt` (with worked solutions) |
| Exam 2017 b | `Exams_201708_English_Exam_pdf.txt` (14 pp.) | 10018 Physics 1 | Sat 26 Aug 2017 | 15 MCQ | 4 h | All aids | Yes — `Exams_201708_English_Answers_extra_pdf.txt` |
| Exam 2019 | `Exams_201905_English_Exam_pdf.txt` | 10018 Physics 1 | Sat 25 May 2019 | 19 MCQ | 4 h | All aids | Yes — bare letters only |
| EXAM 2024 | `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` | 10060 (also 10063) | Thu 23 May 2024 | 14 MCQ | 2 h | All aids, no internet | Yes — multi-answer key |
| EXAM 2020 | `Exams_202005_English_Exam_pdf.txt` | 10018 Physics 1 | May 2020 | 18 MCQ | — | All aids | **No answer file exists** |
| EXAM 2025 | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` | 10060 | Mon 2 Jun 2025 | 15 MCQ (Q1 is a language selector, not physics) | 2 h | All aids, no internet | Yes — Q1 missing from the key |

The handout's own 2025 key fragment (`Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`)
begins at Q2, so the language-selector item is unkeyed in the workspace.

## 2. Format

**The handout itself** is a six-section compilation with no numbering of its own, no answer table
and no exam instructions: cover page, contents page, then six exam sections in which the exam
material is reproduced as images and the author's solution notes are overlaid as text. The
handout carries **no usable question bank** — it is a pointer to the individual papers plus a
handful of worked answers.

**The embedded papers** are all multiple-choice with a "Do not know" escape option, and the exam
conventions differ in three ways that matter for practice:

| Aspect | Detail |
|---|---|
| Answer submission | CampusNet / DTU Inside task module for all papers; every item must be answered, and an unanswered item is scored as "Do not know" |
| Scoring | 2019 and 2024 carry negative marking (wrong answers lower the assessment; "Do not know" is neutral). **2025 is the exception**: its front matter states that wrong answers do *not* count negatively, and that some partially-correct options may contribute *positively*. 2017 a/b follow the negative-marking convention. |
| Multi-answer items | 2019's front matter allows combined answers but the official key resolves all 19 items to a single letter. 2024's key has four combination items (Q2, Q4, Q6, Q7) plus the note "Other answers can be partially correct." 2025 Q13 is a four-letter combination (B, C, F, I). 2017 a has two combination items (Q6 = A+E, Q14 = A+B+D+G, Q15 = A+B+E+H) and 2017 b has four (Q2 = C+E, Q6 = C+G, Q7 = A+D+H+K, Q14 = A+B). |
| Shared stems | 2019 Q1–Q4 share one speed–time graph; 2024 Q8–Q10 share one three-box stack; 2024 Q1–Q2 share a thrown stone; 2025 Q12 is a standalone two-body problem; 2020 Q14 is standalone. |
| Figure dependence | Heavy. 2019's wolf graph, 2024's seven force arrows / five ω–y curves / four velocity panels, 2025's centrifuge and curling-stone data and the pendulum figure, and 2020's wheel are all images that the text layer cannot carry. This is the dominant constraint on the handout as well, since the handout reproduces those figures as images too. |
| Extraction quality | Where text survives, `pdftotext -layout` mangles fractions, radicals, subscripts and superscripts, doubles italic math glyphs (𝜔𝜔 = ω, 𝐼𝐼 = I, 𝑚𝑚 = m) and renders "√" as a bare radical or loses it entirely. The recovery rule used here — a stacked fraction puts its numerator on the line *above* and its denominator on the line *below* — was validated against the official keys before being used, and every reading that survived was re-checked against a key. |

## 3. Question-by-question table

Only questions that are **actually recoverable from this handout** are listed: seven have a readable
stem and options in the extraction (2019 Q1–Q4, 2024 Q8–Q10), and fourteen are identifiable from the
author's typed solution fragments. Nothing has been inferred about questions whose text exists only
inside the handout's images.

| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
|---|---|---|---|---|---|
| 2019 Q1 | `kinematics-1d` | From a speed-versus-time graph of a GPS-tracked wolf, pick the marked points at which the animal is stationary | EASY | **B** | Reading the curve's height as if it were acceleration, or picking the flat (constant-speed) point instead of the zero-speed point |
| 2019 Q2 | `kinematics-1d` | Same graph: pick the marked points where the speed–time tangent is horizontal, i.e. the wolf is not accelerating | EASY | **C** | Reusing the Q1 answer — "at rest" and "not accelerating" are different readings of the same graph |
| 2019 Q3 | `kinematics-1d` | Identify the intervals of the speed–time graph over which the acceleration is approximately constant | MEDIUM | **C** | Calling a horizontal segment (constant speed) "constant acceleration" |
| 2019 Q4 | `kinematics-1d` | Find the instant at which the wolf is furthest from its start point | MEDIUM | **B** | Picking the point of largest speed instead of the point of largest accumulated area under the curve |
| 2019 Q5 | `kinematics-2d` | Range of a cannonball fired horizontally from a 5 m height: impulse to muzzle speed, then projectile range | MEDIUM | **A** | Treating the 60 kN as a steady long-duration force, or dropping the 5 m fall from the range |
| 2019 Q6 | `forces` | Tension in the cord while the box is lowered with constant downward acceleration a = g/4 | MEDIUM | **F** | Writing S = ma instead of mg − S = ma, forgetting that the cord still carries most of the weight |
| 2019 Q9 | `collisions` | Change of the pendulum's amplitude angle after a 50 kg child lands on the bob (inelastic) | HARD | **F** | Reporting the *new* swing angle (38.9°) instead of the change from the original 60° |
| 2019 Q11 | `collisions` | Minimum incoming speed for an equal-mass elastic collision that lets the bob complete a vertical circle | HARD | **D** | Stopping at the speed that just reaches the top (√(4gl)) instead of the speed that keeps the string taut all the way (√(5gl)) |
| 2024 Q7 | `forces` | Choose which of seven drawn arrows belong in the free-body diagram of a box pulled up a *smooth* inclined plane by a constant force | MEDIUM | **B, D, G** | Adding a friction force to a smooth plane, or adding the plane's reaction to the pull instead of the pull on the box |
| 2024 Q8 | `forces` | Count the forces acting on the top box of a three-box stack that is pulled from the middle and accelerates as one body | MEDIUM | **C** | Forgetting that the top box needs a friction force to be accelerated at all, or drawing that friction pointing the wrong way |
| 2024 Q9 | `forces` | Count the forces acting on the middle box of the same accelerating stack | HARD | **F** | Missing the reaction friction from the box above (which points backwards) or the normal force from above, and counting five |
| 2024 Q10 | `forces` | Count the forces acting on the bottom box of the same stack | HARD | **E** | Confusing the ground's normal force with a friction force, or forgetting the friction from the middle box needed to drag the bottom one along |
| 2024 Q12 | `rotation` | Shape of ω(y) for a falling box that spins a massive pulley by a non-slipping string, y measured downwards | HARD | **C** | Assuming ω grows linearly with y (constant angular acceleration is right, but ω itself goes as √y), or getting the sign wrong from the downwards y-axis |
| 2024 Q13 | `rotation` | Moment of inertia of a second disc placed on a spinning disc, given the common final angular speed | MEDIUM | **D** (I₂ = ⅔I₁) | Inverting the ratio (getting 3/2) or conserving angular momentum as ω₁ = ω₂ instead of I₁ω₁ = (I₁ + I₂)ω₂ |
| 2020 Q14 | `rotation` | Angular acceleration from θ(t) = a t³ − b t², and the instant at which the torque vanishes | MEDIUM | no key - derived → **D** (t = 2/9 s) | Setting the angular velocity to zero instead of the angular acceleration, or forgetting the second derivative of t³ |
| 2025 Q7 | `kinematics-2d` | A centrifuge running at 10 000 rpm with 8500 g at the tip: find the rotor radius | MEDIUM | **C** (7.6 cm) | Keeping the 2π but forgetting the /60 (or converting to rad/min), or reporting the diameter instead of the radius |
| 2025 Q8 | `forces` | Acceleration of the common centre of mass of two identical 1.0 kg blocks, one pulled by 20 N with friction between them | MEDIUM | **D** (10 m/s²) | Answering for a single block instead of the centre of mass, or double-counting the internal friction |
| 2025 Q9 | `forces` | Kinetic friction coefficient between a curling stone and ice, from measured release speed, distance and stopping time | MEDIUM | **A** (≈0.01) | Guessing a "typical" ice coefficient (0.05) instead of reading the data; the option span is a dimensionless 0.01–0.09 |
| 2025 Q10 | `harmonic-motion` | String tension on a pendulum when the string is horizontal, given the bob's initial horizontal speed | MEDIUM | **F** (80.4 N) | Answering with a gravitational quantity, or with "no tension because the string is horizontal" |
| 2025 Q11 | `collisions` | Speed of the 2 kg block after a spring-driven separation leaves the 6 kg block moving at 1.00 m/s | MEDIUM | **D** (3 m/s) | The equal-speed intuition from equal-mass collisions: the two blocks leave with equal and opposite velocities, ignoring the mass ratio |
| 2025 Q12 | `collisions` | How the released energy of a deuterium–tritium fusion splits between the helium ion and the neutron when the helium is 4× as massive | MEDIUM | **D** (helium 20 %, neutron 80 %) | Splitting the energy 50/50 by symmetry, or assigning the larger share to the heavier particle |

## 4. Worked reasoning for the items that could not be decoded from the handout itself

For these items the handout gives only a short typed fragment of the author's solution; the options
live in the paper's images. Each entry states what is asked, the raw recovered text, the reading
settled on, and the justification. In every case the reading was fixed by the official key, and
where the raw text is ambiguous both readings were tried before choosing.

### 4.1 2019 Q5 — cannonball range (handout page 12)

* **Asked:** the horizontal range of a 15 kg cannonball fired horizontally with a 60 kN force over
  50 ms from a 5.0 m height.
* **Raw text:** a fragment ending `, so t = 1,019` (the preceding numerator and the sentence are in
  the page bitmap).
* **Reading settled on:** **A** (≈ 200 m).
* **Justification:** the fragment is a fall time of about 1.01 s, which matches √(2·5.0/9.82) =
  1.009 s, i.e. the vertical drop from the 5.0 m lip. With muzzle speed v = Ft/m = 60 000·0.05/15 =
  200 m/s, the range is 200 × 1.009 ≈ 202 m, which is option A in the paper. The official key gives
  5. A. The written value "1,019" is the author's transcription (or a digit transposition of
  1,009); the option ladder is far too coarse for the third digit to matter — A is the only
  option in the 10² m decade.

### 4.2 2019 Q6 — cord tension during a g/4 descent (handout page 12)

* **Asked:** the tension in the cord while a box is lowered with constant downward acceleration
  a = g/4.
* **Raw text:** `, know that f net = ma = m * g/4`.
* **Reading settled on:** **F**.
* **Justification:** the fragment states the acceleration directly. Newton's second law for the
  descending box gives mg − S = m(g/4), so S = ¾mg, which is option F in the paper, and the official
  key gives 6. F. The alternative reading "f_net = ma" without the ¼ (i.e. S = 0) is not an option
  at all, which confirms the ¼ survives in the image.

### 4.3 2019 Q9 — pendulum amplitude change after a child lands (handout page 14)

* **Asked:** by how much does the amplitude angle of a 2.0 m pendulum change when a 50 kg child
  lands on the 100 kg bob at its lowest point.
* **Raw text:** `, and find v2` and `, from here it is 38, 9 degrees apx.`
* **Reading settled on:** **F** (a 21° change).
* **Justification:** the two fragments reconstruct the whole solution. The bob is first swung 1.0 m
  above its lowest point, giving v₁ = √(2g·1.0) = 4.43 m/s at the bottom and an initial angle
  θ₀ = arccos(1 − 1.0/2.0) = 60°. After the child lands, momentum gives 100·4.43 = 150·v₂, so
  v₂ = 2.95 m/s; the new height is v₂²/(2g) = 0.444 m, hence θ_new = arccos(1 − 0.444/2.0) =
  38.9° — exactly the number in the fragment. The question asks for the *change*, 60° − 38.9° ≈
  21°, which is option F; the official key gives 9. F. The trap is precisely the number written in
  the handout: reporting 38.9° (the new angle) instead of the 21° change.

### 4.4 2019 Q11 — speed for a vertical circle after an elastic collision (handout page 16)

* **Asked:** the minimum incoming speed needed so that, after an elastic collision with an equal
  mass, the pendulum bob can complete a vertical circle.
* **Raw text:** `and then solve for v bottom having v top = lg`.
* **Reading settled on:** **D** (√(5gl)).
* **Justification:** "v top = lg" is the mangled form of v_top = √(gl) — the radical sign is lost and
  the radicand "gl" survives inline; this is exactly option A of the paper, and the fragment is the
  statement that the string must stay taut at the top, where the minimum top speed is √(gl). The
  speed at the bottom then follows from energy, v_bottom = √(5gl), which is option D and matches
  the official key (11. D). The distractor √(4gl) is the speed that merely *reaches* the top with
  zero speed there, where the string would go slack.

### 4.5 2024 Q7 — free-body diagram on a smooth incline (handout page 21)

* **Asked:** which of seven drawn force arrows must be included in the free-body diagram of a box
  pulled up a smooth inclined plane by a constant applied force.
* **Raw text:** a right-aligned annotation `B,D and G; E is not included because` / `the plane is smooth`.
* **Reading settled on:** **B, D, G**.
* **Justification:** the annotation is the answer itself, complete with its own distractor
  explanation. E is the friction arrow, excluded because the plane is smooth; B, D and G are the
  applied pull, the weight and the normal reaction. The official 2024 key gives 7. B,D,G, so the
  reading reproduces the key exactly and needs no alternative.

### 4.6 2024 Q12 — ω(y) for a falling box spinning a pulley (handout page 22)

* **Asked:** which of five candidate curves shows the pulley's angular velocity against the
  vertical position y of a falling box, with y measured downwards.
* **Raw text:** `The correct diagram is C`.
* **Reading settled on:** **C**.
* **Justification:** the paper's five options are literally five curve panels labelled A–E, so
  "the correct diagram is C" refers to panel C, and the official key gives 12. C. This reading is
  independently confirmed by the physics: the box accelerates under gravity, so the string
  accelerates the pulley at constant angular acceleration and ω grows as √y, which is the shape of
  panel C. Note that the annotation cannot refer to 2024 Q11, whose answer is the figure B — so the
  fragment is uniquely pinned to Q12 by the key.

### 4.7 2024 Q13 — moment of inertia of the second disc (handout page 22)

* **Asked:** the moment of inertia of a second, initially stationary disc placed on top of a
  spinning disc, given the common final angular speed ω₂ = (3/5)ω₁.
* **Raw text:** `, then solve for I, I2 = ½ I1`.
* **Reading settled on:** **D** (I₂ = ⅔I₁) — **the fragment's own numeric value is wrong.**
* **Justification:** angular momentum gives I₁ω₁ = (I₁ + I₂)ω₂ = (I₁ + I₂)(3/5)ω₁, so
  I₁ = (3/5)(I₁ + I₂) and I₂ = (2/3)I₁ = option D. The official key also gives 13. D. The
  handout's typed value "½ I₁" corresponds to option A and contradicts the key and the derivation;
  the most likely cause is the author having reasoned "the second disc gets half the inertia" from
  the two-discs-versus-one-disc picture rather than from the ω ratio. **The letter D is the correct
  answer and the handout's note is a wrong working, not a different reading of the options.**
  Flagged in §7.

### 4.8 2020 Q14 — torque on a wheel with θ(t) = a t³ − b t² (handout page 28)

* **Asked:** the time at which the torque on a wheel vanishes, given θ(t) = a t³ − b t² with
  a = 3 s⁻³ and b = 2 s⁻².
* **Raw text:** `Find` and `= 2/9 t.`
* **Reading settled on:** **D** (t = 2/9 s) — recorded as *no key - derived*.
* **Justification:** torque is zero when the angular acceleration is zero, α = d²θ/dt² = 6at − 2b,
  so t = b/(3a) = 2/(3·3) = 2/9 s, which is option D of the paper. **No official answer file for
  the 2020 paper exists anywhere in the workspace**, so this letter is derived, not keyed; it agrees
  with the independent derivation already recorded in `papers/202005.md`. The fragment's own
  "2/9" is the author's value, and it matches the derivation.

### 4.9 2025 Q7 — centrifuge radius (handout page 29)

* **Asked:** the rotor radius of a centrifuge running at 10 000 rpm with a tip centripetal
  acceleration of 8500 g.
* **Raw text:** `Write in terms of rad/s:`
* **Reading settled on:** **C** (7.6 cm).
* **Justification:** the fragment is the author's first step, converting rpm to rad/s:
  ω = 2π·10 000/60 = 1047 rad/s, then r = a_c/ω² = 8500·9.81/1047² = 0.076 m = 7.6 cm, which is
  option C. The official 2025 key gives 7. C. The two classic wrong readings of this item — treating
  10 000 as rev/s (0.021 mm, option A) and converting to rad/min (0.27 km, option H) — are what the
  fragment is guarding against.

### 4.10 2025 Q8 — centre-of-mass acceleration of two stacked blocks (handout page 29)

* **Asked:** the acceleration of the common centre of mass of two identical 1.0 kg blocks, the top
  one pulled by 20 N, with friction between them.
* **Raw text:** `Two masses act as one: M = 2 times m = 2m.` and `Then the acceleration becomes
  basically a = F/ 2m = 20/ 2 = 10 (m/s)`.
* **Reading settled on:** **D** (10 m/s²).
* **Justification:** the fragment is the system-level step: for the pair, F = (m₁+m₂)a_CoM gives
  a = 20/2 = 10 m/s², option D, and the official key gives 8. D. The note writes the unit as
  "(m/s)" where m/s² is meant — a slip in the annotation, not in the reasoning. The distractors are
  the per-block accelerations (20, 15.09 and 12.14 m/s²), i.e. answering for a part of the system
  instead of the system.

### 4.11 2025 Q9 — kinetic friction coefficient of a curling stone (handout page 30)

* **Asked:** the kinetic friction coefficient between a curling stone and the ice, from measured
  release speed, distance and stopping time.
* **Raw text:** `, and find mu to be 0.01 approximately.`
* **Reading settled on:** **A** (≈0.01).
* **Justification:** the fragment gives the author's derived value, ≈0.01, and the official key
  gives 9. A. The measurement data live in an unextracted figure in the official paper, so the
  value cannot be recomputed from text; the option ladder spans μk ≈ 0.01 to 0.09, and the handout's
  value is the bottom of that ladder.

### 4.12 2025 Q10 — pendulum string tension at the horizontal position (handout page 31)

* **Asked:** the string tension on a pendulum at the instant the string is horizontal.
* **Raw text:** `, plug the values and get 80.4 N.`
* **Reading settled on:** **F** (80.4 N).
* **Justification:** the number in the fragment is the answer; 80.4 N is option F and the official
  key gives 10. F. The competing options are gravitational quantities (0.0 N and 9.82 N) and the
  "no tension when the string is horizontal" intuition, which is the conceptual trap this item
  tests — the radial equation T = mv²/R still applies at the horizontal position.

### 4.13 2025 Q11 — spring-separated pair (handout page 31)

* **Asked:** the speed of the 2.00 kg block after a compressed spring has expanded and fallen away,
  leaving the 6.00 kg block moving at 1.00 m/s.
* **Raw text:** `Since conservation, it will be 3 m/s.`
* **Reading settled on:** **D** (3 m/s).
* **Justification:** momentum conservation on the pair gives 2.00·v_A = 6.00·1.00, so v_A = 3 m/s,
  option D, and the official key gives 11. D. The trap is the equal-mass intuition imported from
  ordinary head-on collisions, which would give the two blocks equal and opposite speeds.

### 4.14 2025 Q12 — energy split in D–T fusion (handout page 31)

* **Asked:** how the 17.6 MeV released by a deuterium–tritium fusion is split between the helium
  ion and the free neutron, when the helium ion is four times as massive as the neutron.
* **Raw text:** `, a lighter particle gets more kinetic energy.`
* **Reading settled on:** **D** (helium 20 %, neutron 80 %).
* **Justification:** the fragment states the principle: the two products leave with equal and
  opposite momenta, and kinetic energy at fixed momentum goes as 1/m, so the lighter neutron gets
  the larger share. With m_He = 4m_n, the energies are in the ratio 1:4, i.e. 20 % / 80 %, which is
  option D and the official key gives 12. D. The symmetry trap is the 50/50 option.

### 4.15 The unattributable 2017 a annotations (handout pages 3–4) — **not decoded, no row written**

* **What survives:** the heading "Exam 2017 a" on PDF page 3 followed by `Answer: c`; PDF page 4
  carries `Answer: b` and `Answer: b` again, plus a stray comma. Pages 5 and 6 have no text at all.
* **Why no rows were written:** these are three typed answer captions with **no recoverable question
  number, stem or option list**. The 2017 a official key (1.B, 2.B, 3.B, 4.D, 5.C, 6.A+E, 7.B,
  8.C, 9.B, 10.B, 11.C, 12.A, 13.D, 14.A+B+D+G, 15.A+B+E+H) contains three C's (Q5, Q8, Q11) and
  seven B's, so the C-B-B sequence is consistent with several different question numbers — for
  example Q5/Q7/Q9, Q8/Q9/Q10 (consecutive) or Q5/Q10/Q11. Nothing in the extraction breaks the tie,
  and the working-solution text that would have identified the questions is in the images.
  **Per the rule that an answer is never guessed, no table row was created.** The three letters are
  recorded here and in §7 as unattributed annotations.

### 4.16 The 2017 b section (handout pages 7–10) — **nothing recoverable**

The heading "Exam 2017 b" on PDF page 7 is the only text in the section; pages 8–10 have none.
The paper has 15 items and the official key exists (`Exams_201708_English_Answers_extra_pdf.txt`:
1.B, 2.C+E, 3.D, 4.C, 5.A, 6.C+G, 7.A+D+H+K, 8.A, 9.D, 10.D, 11.A, 12.A, 13.A, 14.A+B, 15.D),
but **no part of it is readable in this handout**, so none of it appears in the table.

### 4.17 Orphan fragments

Three fragments carry no physics content and are attributed to nothing: a bare `,` on 2017 a page 4,
a bare `,` on 2020 page 32 and the bare word `, gives` on 2019 page 15. The last of these is very
likely the tail of the 2019 Q10/Q11 solution, since it sits between the Q9 fragment (page 14) and
the Q11 fragment (page 16), but the surrounding expression is in the bitmap and no answer can be
read from it. They are excluded from the table and from the topic counts.

## 5. Topic distribution

Counting rule: one question = one row of §3, each assigned to exactly one primary topic slug
(slugs are the 21 from `project/docs/CURRICULUM.md` §2). Questions that are equally at home in two
topics are filed under the one whose learning objective they primarily assess, matching the
convention already used in `papers/summer2024.md` and `exams/exams-2024-2025.md`. The population is
the 21 recoverable questions only — this is **not** the full question count of the six embedded
papers (15 + 15 + 19 + 14 + 18 + 15 = 96 items), most of which live only in the handout's images.

| Topic slug | Count | Which questions |
|---|---|---|
| `forces` | 7 | 2019 Q6; 2024 Q7, Q8, Q9, Q10; 2025 Q8, Q9 |
| `kinematics-1d` | 4 | 2019 Q1, Q2, Q3, Q4 |
| `collisions` | 4 | 2019 Q9, Q11; 2025 Q11, Q12 |
| `rotation` | 3 | 2024 Q12, Q13; 2020 Q14 |
| `kinematics-2d` | 2 | 2019 Q5; 2025 Q7 |
| `harmonic-motion` | 1 | 2025 Q10 |
| **Total** | **21** | — |

**Topic-count summary.** `forces` is the largest single cluster (7 of 21), driven by the 2024
free-body-diagram block (Q7–Q10) and the two 2025 friction items. `kinematics-1d` (4) is entirely
the 2019 wolf graph. `collisions` (4) is spread over three papers. `rotation` (3) collects the
pulley/disc/wheel items. `kinematics-2d` (2) and `harmonic-motion` (1) are singletons.

**Fifteen of the 21 course topics have no representation at all in the recoverable material:**
`uncertainties`, `equations-of-motion`, `work-and-energy`, `potential-energy`, `energy-conservation`,
`gravitation`, `thermodynamics`, `heat-pumps`, `sustainability-flywheels`, `electric-charges-fields`,
`electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`,
`electromagnetic-induction` and `generators-motors` — 6 slugs used, 15 empty. This is a property of
the handout (a mechanics-and-rotation revision pack), not of the syllabus, and the same gap is
visible in the individual papers: the six embedded exams are overwhelmingly mechanics. Only
`thermodynamics` has a claim on anything here, through the fusion context of 2025 Q12, whose tested
physics is two-body momentum and energy splitting.

## 6. Recurring traps and question types

**Question types present in the recoverable material**

1. **Graph reading against a physical quantity** (2019 Q1–Q4, 2024 Q12, 2025 Q7 in part). The
   discriminator is rarely the calculation; it is knowing which visual feature encodes the quantity
   being asked for — the *height* of a speed–time curve, its *slope*, or the *area* under it.
2. **Free-body-diagram selection** (2024 Q7–Q10, 2019 Q6). Four consecutive items on the same
   stack: the same physical situation, scored on how many arrows you draw.
3. **The system-versus-the-part test** (2025 Q8, and the 2024 Q8–Q10 block). The whole point is
   whether you analyse the system or one member of it.
4. **Two-body conservation with a ratio** (2019 Q9, Q11; 2025 Q11, Q12). Always the same three
   steps — momentum first, then energy or geometry — and always one option that is the result of
   doing step two alone.
5. **A conversion step in front of the physics** (2025 Q7 rpm → rad/s). The option ladder spans
   mm → cm → m → km, so the unit conversion *is* the discriminator.
6. **Value-elicitation from a figure** (2025 Q9, Q10). The stem carries no numbers at all; the data
   live in the picture.

**Traps that recur across papers**

* *Angle vs. change of angle* (2019 Q9): the handout's own note computes 38.9°, which is the new
  angle, while the question asks for the change from 60°. The distractor and the correct answer are
  both "an angle in degrees".
* *Equal-mass intuition* (2025 Q11, 2025 Q12): applying the equal-mass swap rule to unequal masses.
* *A valid formula aimed at the wrong target* (2019 Q6: S = ma instead of mg − S = ma; 2024 Q13:
  the ratio inverted; 2025 Q8: per-block instead of per-system; 2020 Q14: ω = 0 instead of α = 0).
* *A missing contact force* (2024 Q9, Q10): a body that is being accelerated needs friction, and the
  reaction friction on the middle box points backwards.
* *A force that the problem's wording forbids* (2024 Q7: friction on a *smooth* plane). The
  handout's own annotation is built around this trap.
* *Unit and prefix slips* (2025 Q7: mm/cm/km and radius-vs-diameter; 2019 Q5: dropping the fall
  height).
* *The "Do not know" escape is a real option.* Every 2019 and 2024 item ends with one, and it is
  scored neutrally while a wrong answer is penalised. In 2019 an unanswered item is scored as
  "Do not know" as well. On the 2025 paper, by contrast, wrong answers are not penalised and some
  partially-correct options score positively — so the optimal guessing strategy differs between
  papers, and a candidate who trains on the handout's 2019/2024 habits will over-penalise
  themselves on 2025.

**Difficulty profile.** Of the 21 recoverable questions, 2 are EASY (2019 Q1, Q2), 14 are MEDIUM and
5 are HARD (2019 Q9, 2019 Q11, 2024 Q9, 2024 Q10, 2024 Q12). The HARD items share a feature: each
needs a correctly-ordered multi-step chain (geometry then momentum then energy) or a careful count
of interaction forces, and each has a distractor that is the result of dropping exactly one step.

## 7. Issues and limitations

1. **The document is effectively an image scan.** 14 of its 33 pages have no text layer at all.
   Every question statement, every option list and every figure in those pages is unreachable from
   the extracted text, and no PDF was opened to reach them. The 21 questions in §3 are therefore an
   upper bound on what this source can support, not a statement about the handout's content.
2. **Three 2017 a answer annotations cannot be attributed.** The captions "Answer: c", "Answer: b"
   and "Answer: b" on pages 3–4 carry no question number or stem. The 2017 a key admits several
   consistent placements, so no rows were written for them. They are the only content of the 2017 a
   section that survived extraction, which means the 2017 a section contributes **zero** questions
   to this analysis despite being the first section of the handout.
3. **The 2017 b section is entirely unreadable** (heading only). The paper and its key exist in the
   workspace, but the handout's copy of them is entirely image-based.
4. **The 2024 Q13 note contradicts the official key.** The handout's typed fragment states
   I₂ = ½I₁ (option A); angular momentum conservation and the official key both give
   I₂ = ⅔I₁ (option D). The key is right and the note is wrong. Anyone using this handout as an
   answer source should not trust its working on this item.
5. **The 2020 paper has no answer key at all** in the workspace, so 2020 Q14's answer letter is
   derived, not keyed. It happens to agree with the independent derivation in `papers/202005.md`,
   but it is not an official letter.
6. **The 2025 key is missing its Q1**, and Q1 of that paper is the Danish/English language selector
   rather than a physics question, so it is correctly outside the physics population — but it does
   mean the 2025 key cannot be described as complete.
7. **Option lists for 17 of the 21 questions are not recoverable from this handout**; they were read
   from the standalone papers in order to check the letters. Every letter reported here was
   validated against an official key, but a reader who wants the *option text* for those 17 items
   must go to the individual papers.
8. **The contents page is in Russian** ("Оглавление"), while the exam material is in English. The
   handout was therefore assembled in a Russian-language environment; this matters if the handout is
   ever reused in the course website, where a Russian heading would be out of place.
9. **The section order is not chronological** (2017 a, 2017 b, 2019, 2024, 2020, 2025), and the
   contents page's numbers are one less than the PDF page index because the cover is unnumbered.
   Both are cosmetic, but a reader jumping by contents page number will land one page early.
10. **Provenance metadata disagrees with itself.** `project/docs/source-manifest.md` and
    `_manifest.json` record this PDF at 33 pages and 7 198 447 bytes, while `CURRICULUM.md` §4.1
    describes it as 4.1 MB. The manifest values were used here.
11. **`CURRICULUM.md` already warns against using this file** — it is a concatenation and the
    individual files should be preferred. This fragment is consistent with that: the individual
    papers are strictly more useful, and the handout's unique value is the author's own solution
    annotations, several of which are wrong (see item 4) or unattributable (see item 2).
12. **The handout's answer annotations are sparse and uneven.** Of the six sections, only 2019,
    2024 and 2025 carry any recoverable solution text at all, and even there the fragments are
    one-line captions ("plug the values and get 80.4 N") rather than derivations. The handout is
    therefore an *index* of the six exams with a few highlighted results, not a worked-solutions
    document, despite its title.

## 8. Notes for the ecosystem

* **Do not register this file as a question bank.** It has 33 pages of images and 3.4 kB of text.
  Any pipeline that ingests it for search, topic tagging or question generation will produce
  almost nothing. The six individual papers, already analysed in `papers/201705.md`,
  `papers/201708.md`, `papers/201905.md`, `papers/202005.md`, `papers/summer2024.md` and
  `exams/exams-2024-2025.md`, are the usable assets.
* **Useful as a "what a student actually misremembers" artefact.** The typed notes are
  unpolished, and two of them are wrong or unattributable: the 2024 Q13 moment-of-inertia value
  (½ instead of ⅔) and the three 2017 a answer captions. That makes the handout a good source for
  *misconception* material in the `rotation` and `forces` topics — particularly the Q13 case, where
  a plausible-looking "half the inertia" intuition is written down and would have been marked
  wrong.
* **Coverage warning for the course homepage.** The six bundled exams touch a small slice of the
  syllabus: the recoverable material maps onto 6 of the 21 topic slugs and leaves 15 empty —
  no electromagnetism, no thermal physics, no gravitation, no uncertainty analysis, and nothing
  from the energy or potential-energy chapters. A learner who practised only from this handout
  would be blind to most of the autumn half of 10060.
* **Re-examining the 2020 paper is worthwhile.** It is the only embedded exam with no key, so it
  is the one place where this ecosystem can add value by deriving and recording answers
  (2020 Q14 → D, t = 2/9 s is already done in `papers/202005.md`; the remaining 17 items are not).
* **Cross-links worth adding to the topic sites.** `forces`: the 2024 stack (Q7–Q10) needs a
  dedicated "force chains in a stack" section, since the discriminating skill is counting
  interaction forces, not drawing one diagram. `rotation`: the ω-versus-displacement √y law
  (2024 Q12) and the two-disc angular-momentum result (2024 Q13) are both standard exam results
  and both common blind spots. `collisions`: the "lighter particle gets more kinetic energy"
  principle (2025 Q12) and the unequal-mass momentum split (2025 Q11) recur in both 2019 and 2025
  and deserve a worked pair.
* **A structural hint for the extract pipeline.** When a document's pages are flat images, the
  segments that *do* carry text are worth as much as a text layer in any other file: here they
  supplied 21 question identifications that the images could not. A future extractor should flag
  "this PDF has 14 text-free pages" rather than reporting a 3.4 kB file as a thin document.
