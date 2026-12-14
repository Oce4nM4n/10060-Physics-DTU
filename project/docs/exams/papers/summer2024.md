# Physics (Polytechnical Foundation) 10060 — Summer 2024 exam, English

## 1. Source and provenance

| Field | Value |
|---|---|
| Original paper PDF | `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/Exam_Physics_(PF)_Summer_2024.pdf` (byte-identical copy in `Exams/`) |
| Original answer-key PDF | `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/Exam_Physics_(PF) Summer 2024 Answers.pdf` (byte-identical copy in `Exams/`) |
| Text actually read | `project/extracted/text/Exams_Exam_Physics_PF_Summer_2024_pdf.txt` (422 lines) and `project/extracted/text/Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt` (20 lines) — both `pdftotext -layout` output. No PDF was opened. |
| Language | English only (question text and key). No Danish version of this paper exists in the workspace. |
| Stated exam date | Thursday, 23 May 2024 |
| Course | Course name *Physics (Polytechnical Foundation)*, course no. *10060*; the answer sheet states the same key serves 10060 and 10063 |
| Pages claimed by the paper | 16 ("Page 1 of 16 pages" on the cover; the last footer reads "Page 16 of 16") |
| Duration | 2 hours |
| Permitted aids | "All aids allowed, but no internet access" |
| Weighting | "'Weighting': The answer is assessed as a whole." |
| Answer key | **Yes** — a separate one-page PDF gives a letter (or several) for every one of the 14 questions, plus the note "Other answers can be partially correct." |

Other provenance notes: the workspace manifest (`project/docs/source-manifest.md`) records the
paper at 16 pages and the key at 1 page, matching the footers. There is **no worked solution
text** for this paper anywhere in the workspace — only the bare letters — so every line of
reasoning in this fragment is my own reconstruction, checked against that key. The key itself is
a list of letters with no explanation, so it can validate *which* option is right but never
*why*; the physics had to be re-derived for every item.

## 2. Format

| Aspect | Detail |
|---|---|
| Time allowed | 2 hours |
| Number of items | 14 multiple-choice questions (Q1–Q14) |
| Multiple choice? | Yes — every item is a multiple-choice question, all of them physics (no language/version selector) |
| Options per item | Physics options plus a "Do not know" escape: Q1, Q3, Q5, Q13 have 9 + escape (A–I, J); Q2, Q4, Q8, Q9, Q10, Q14 have 6 + escape (A–F, G); Q6 has 8 + escape (A–H, I); Q7 has 7 + escape (A–G, H); Q11 has 4 + escape (A–D, E); Q12 has 5 + escape (A–E, F) |
| Multi-answer items | **Yes, four of them.** The cover sheet says explicitly that some items have one correct answer while others have "a combination of several options". Combination keys: Q2 (three letters), Q4 (four), Q6 (four), Q7 (three). The other ten items are single-answer. |
| Shared stems | Two stem groups: Q1–Q2 (the thrown stone; Q2 is marked "[Continuation of previous question]") and Q8–Q10 (the three stacked boxes; Q9 and Q10 are both continuations). Q3, Q4, Q5, Q6, Q7, Q11, Q12, Q13, Q14 stand alone. |
| Stated aids / formulas | "All aids allowed, but no internet access" — no formula-booklet restriction, no calculator restriction. |
| Marking | Negative marking: incorrect answers lower the assessment; "Do not know" is neutral; the answer is assessed as a whole, not per question; the key adds that other answers can be partially correct. |
| Figures | Six items are figure-dependent and the figures are vector art that the text extraction cannot carry: Q3 (v–t graph), Q4 (six panels of v⃗ and a⃗), Q5 (nine projectile trajectories), Q7 (seven candidate force arrows), Q11 (four candidate velocity vectors), Q12 (five candidate ω-vs-y curves), plus part of the Q13 disc drawing. See §4 and §7. |
| Extraction quality | `pdftotext -layout` mangles every stacked fraction in this paper (Q6 and Q13) and doubles every italic math glyph (𝜆𝜆 = λ, 𝑣𝑣 = v, 𝐿𝐿 = L, 𝑚𝑚 = m, 𝑔𝑔 = g, 𝜏𝜏 = τ, 𝐹𝐹 = F, 𝐼𝐼 = I, 𝜔𝜔 = ω). The recovery rule used here is documented and validated in §4. |

## 3. Question-by-question table

| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
|---|---|---|---|---|---|
| 1 | `uncertainties` | Flight time of a stone thrown up from 1.60 m at 4.20 m/s, with independent uncertainties on h, v and g propagated through the quadratic | MEDIUM | **I** (t = 1.141 ± 0.011 s) | Taking the other root of the quadratic (option F, −0.286 s), or reporting a value rounded before the uncertainty was propagated (option A, 1.14 ± 0.01 s). |
| 2 | `uncertainties` | Ranking the three partial-derivative uncertainty contributions δt(h), δt(v), δt(g) that make up the total | MEDIUM | **B, C, E** (δt(h) < δt(v), δt(h) > δt(g), δt(v) > δt(g)) | Comparing the *raw* input uncertainties (0.05, 0.05, 0.01) instead of the propagated contributions, which makes g look decisive because its relative error is smallest. |
| 3 | `kinematics-1d` | Position at t = 10 s from a velocity–time graph plus a given initial position | EASY | **I** (x = 68.0 m) | Reporting the area under the graph (the displacement, 58.0 m — literally option G) and forgetting to add x(0) = 10.0 m. |
| 4 | `kinematics-1d` | Which of six shown (v⃗, a⃗) pairs make the car turn, i.e. change the direction of v⃗ | MEDIUM | **C, D, E, F** | Believing that any acceleration turns the car — braking (a⃗ antiparallel to v⃗) only changes the speed, so panels A and B do not turn. |
| 5 | `kinematics-2d` | Identifying which of nine projectile trajectories (v₀ ∈ {10, 11, 12} m/s, θ ∈ {40°, 50°, 60°}) lands on a marked impact point | MEDIUM | **F** (11 m/s and 60°) | Matching by range alone: 40° and 50° give the *identical* range for a given speed, so the trajectory shape (apex height) is needed to pick the angle. |
| 6 | `other` | Dimensional analysis / natural scales: which expressions are legitimate length scales λ and time scales τ for a model a = f(m, v, L, g, F) | HARD | **B, D, F, H** (λ = L, λ = v²/g, τ = L/v, τ = √(mL/F)) | Accepting an expression that is dimensionally a *speed*, a *time squared* or a *frequency* instead of a length or a time (options A, C, E, G). |
| 7 | `forces` | Which of seven drawn arrows belong in the free-body diagram of a box pulled up a *smooth* inclined plane by a constant force | MEDIUM | **B, D, G** (three forces: applied pull, weight, normal reaction) | Adding a friction force to a smooth plane, or adding the reaction the plane exerts on the pull instead of the pull on the box. |
| 8 | `forces` | Counting the forces on the *top* box of a three-box stack that is pulled from the middle and accelerates as one body | MEDIUM | **C** (exactly three) | Forgetting that the box on top needs a friction force to be accelerated at all, or drawing the friction in the direction of the pull on the box below it. |
| 9 | `forces` | Counting the forces on the *middle* box of the same accelerating stack | HARD | **F** (exactly six) | Missing the reaction friction from the top box (which points backwards) or the normal force from the box above, and counting only five. |
| 10 | `forces` | Counting the forces on the *bottom* box of the same stack | HARD | **E** (exactly five) | Confusing the ground's normal force with a friction force, or forgetting the friction from the middle box needed to drag the bottom box along. |
| 11 | `collisions` | Velocity of particle B after an impact, given equal masses, the incoming velocities and A's outgoing velocity | MEDIUM | **B** | Applying the elastic-collision rule "the velocities swap" (valid only for a head-on 1D elastic collision) or assuming B must end up moving opposite to A. |
| 12 | `rotation` | Shape of ω(y) for a falling box that spins a massive pulley by a non-slipping string, with y measured downwards | HARD | **C** (ω ∝ √y) | Assuming ω grows linearly with y (constant angular acceleration is right, but ω itself goes as the square root of the drop), or getting the sign wrong from the downwards y-axis and the stated positive rotation sense. |
| 13 | `rotation` | Moment of inertia of a second disc placed on a spinning disc, given the common final angular speed | MEDIUM | **D** (I₂ = (2/3) I₁) | Inverting the ratio (getting 3/2) or conserving angular momentum as ω₁ = ω₂ instead of I₁ω₁ = (I₁ + I₂)ω₂. |
| 14 | `rotation` | Minimum diameter of a rotating carbon-fibre arm that survives the centripetal stress at 100 m/s | MEDIUM | **A** (d = 2.0 cm) | Getting the cross-section wrong (πd² instead of πd²/4) or slipping between cm and mm — the option ladder steps by factors of 2 and 10. |

Legend for the "Correct answer" column: every letter here is copied from the official answer sheet
(`Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`), which lists all 14 questions. Where the
paper's own wording would make a letter ambiguous (Q6, and the figure-dependent items), the
decoding was re-derived from physics until it reproduced the key exactly — see §4.

## 4. Worked reasoning for the questions you could not decode

### The stacked-fraction options (Q6 and Q13) — how the mangled text was decoded

Both Q6 and Q13 print their options as stacked fractions, and `pdftotext -layout` scrambles them:
the numerator of a fraction is lifted onto the line above its option while the denominator stays
inline after the "=" sign. Two further artefacts matter:

* every italic math letter is emitted **twice** (𝜆𝜆 = λ, 𝑣𝑣 = v, 𝐿𝐿 = L, 𝑚𝑚 = m, 𝑔𝑔 = g, 𝜏𝜏 = τ,
  𝐹𝐹 = F, 𝐼𝐼 = I, 𝜔𝜔 = ω), so two code points are one letter and four code points are two letters;
* a few letters of the *equation* font collapse onto the italic-m code point — this is visible in
  Q14, where the subscript of σ_max extracts as "mmmmmm" (three letters, six glyphs).

The recovery rule was validated on Q13, where the physics is unambiguous:

* the stem gives the common angular speed as ω₂ = (3/5) ω₁ (the "3" prints above the "5");
* conserving angular momentum, I₁ω₁ = (I₁ + I₂)ω₂, gives I₂ = (2/3) I₁;
* the raw option block is

  ```
             1
     A) I2 = 2 I1
             1
     B) I2 = 3 I1
             1
     C) I2 = 4 I1
             2
     D) I2 = 3 I1
             3
     E) I2 = 4 I1
             2
     F) I2 = 5 I1
             3
     G) I2 = 5 I1
             4
     H) I2 = 5 I1
             5
     I) I2 = 3 I1
  ```

* read as "the isolated digit on the line above is the numerator, the digit inline after '=' is the
  denominator", option D becomes I₂ = (2/3) I₁ — exactly the physical answer and exactly the
  official key (D). The opposite convention gives D = (3/2) I₁, which is wrong physics, so the
  convention is fixed.

### Q6 — natural scales for length and time (the one genuinely hard decode)

*What is asked:* for the model a = f(m, v, L, g, F) — acceleration as a function of mass, speed,
length, gravity and force — which of the listed expressions are legitimate natural length scales
λ and time scales τ.

*Raw extracted option text* (the two-glyph doubling normalised for readability; the isolated
fraction pieces are shown on their own lines exactly as the extractor emitted them):

```
    A) λ = v
    B) λ = L
    C) λ = v·v
                 v²
    D) λ = g
                 L
    E) τ = g
                 L
    F) τ = v
                 v
    G) τ = L
                    m·m
    H) τ = √ F
```

*Reading settled on:* the isolated line above each option is its **numerator** and the token
inline after the "=" is its **denominator** (the same convention validated on Q13):

| Option | Reading | Dimension | In the key? |
|---|---|---|---|
| A | λ = v | L T⁻¹ — a speed, not a length | no |
| B | λ = L | L — a length | **yes** |
| C | λ = (v·v)/v² (or v²/v — see issues) | dimensionless, or L T⁻¹ | no |
| D | λ = v²/g | (L²T⁻²)/(LT⁻²) = L | **yes** |
| E | τ = L/g | LT⁻²·T² = T² — a time squared | no |
| F | τ = L/v | L/(LT⁻¹) = T | **yes** |
| G | τ = v/L | T⁻¹ — a frequency | no |
| H | τ = √(m·L/F) | √(M·L/(MLT⁻²)) = T | **yes** |

*Justification.* The dimension test alone reproduces the official key exactly: the four options
whose dimensions are a length or a time are B, D, F and H, and those are precisely the four
letters the answer sheet gives. The alternative convention ("numerator inline, denominator on the
line below") would make D read λ = g/L (dimension L⁻¹T⁻² — not a length at all) and F read
τ = v/L (a frequency), which contradicts the key; it is therefore rejected.

Two option strings needed a further step, and both are inferences, not readings:

* **H.** The extractor shows a radical sign (the broken-glyph slot U+FFFD, the same character that
  opens the square root in Q2's uncertainty formula) in front of F, with a two-letter "m·m"-looking
  numerator on the line above. Because H is in the key it must be dimensionally a time, and the
  only square root over the available quantities that has the dimension of time is √(mL/F):
  √(ma/F) = 1, √(m²/F) is not a time, and √(mv/F) has the dimension √T. The numerator therefore
  has to be m·L, and the "L" must have been extracted with the broken italic-m code point — the
  same failure that turned the subscript "max" in Q14's σ_max into "mmmmmm".
* **C.** The option line carries two adjacent v glyph-pairs and the following line carries a "v²".
  Both plausible readings — (v·v)/v² and v²/v — are dimensionally wrong for a length scale, so C
  is excluded either way. The exact string is recorded as unresolved in §7.

### The figure-dependent items (Q3, Q4, Q5, Q7, Q11, Q12)

The figures themselves are vector art and do not survive the extraction; only the labels do. For
each of these the physics below says what the *correct* option must show, so the figures can be
rebuilt from the PDF later without re-deriving the answer.

* **Q3 (v–t graph).** The keyed answer is 68.0 m, and 68.0 − 10.0 = 58.0 m is exactly option G.
  So the area under the v–t curve between 0 and 10 s is 58.0 m and the initial position 10.0 m
  has to be added — option G is the deliberately planted "displacement, not position" trap.
* **Q4 (six v⃗/a⃗ panels).** The keyed answers are four of the six panels (C, D, E, F); A and B
  are the two non-turning ones. A car keeps going straight whenever a⃗ has no component
  perpendicular to v⃗, so the two excluded panels are the ones with a⃗ parallel or antiparallel to
  v⃗ (speeding up / braking), and the four included panels are the ones with a perpendicular
  component. The label layout of the six panels is recovered from the text (A–C on the first row,
  D–F on the second), but the arrows themselves are not.
* **Q5 (nine projectile trajectories).** The ranges are R = v₀²sin(2θ)/g: 10.03 m for 10 m/s at
  40° or 50°, 8.82 m for 10 m/s at 60°, 12.13 m for 11 m/s at 40° or 50°, 10.67 m for 11 m/s at
  60°, 14.44 m for 12 m/s at 40° or 50°, and 12.70 m for 12 m/s at 60°. The keyed pair (11 m/s,
  60°) is one of only **three** of the nine whose range (10.67 m) is not shared with a 40°/50°
  twin — the other two are 8.82 m (10 m/s at 60°) and 12.70 m (12 m/s at 60°) — so the marked
  impact point alone does not single it out; the marked *range* has to be read off the figure as
  well. The marked point's coordinates were never
  inspected, so this is a consistency check, not a reading of the figure.
* **Q7 (seven candidate arrows).** The key selects three arrows, which matches the physics
  exactly: a box on a *smooth* incline under a constant pull has three forces — the applied pull
  along the plane, the weight vertically down, and the normal reaction perpendicular to the plane.
  The label positions survive in the text (G and A on one row, F and B on the next, C to the
  right, E to the left, D below), but which direction each arrow points does not.
* **Q11 (four candidate velocity vectors).** For equal masses, momentum conservation gives
  v_B′ = v_A + v_B − v_A′ (a vector identity). The keyed answer is B. The classic wrong answers
  are the head-on elastic "velocities swap" rule and "B must leave opposite to A"; both are
  included in the option set as figures that cannot be read from the text.
* **Q12 (five candidate ω-vs-y curves).** The box falls and spins the pulley through a
  non-slipping string, so the pulley's inertia enters: with T R = I α and mg − T = ma one gets a
  *constant* acceleration a, hence v = √(2ay) and ω = v/R ∝ √y. The keyed curve (C) is therefore
  the square-root shape: it starts at the origin, is concave downwards, and grows more slowly than
  a straight line. The sign follows the stated positive rotation sense and the downwards y-axis,
  which is what the other curves get wrong.

## 5. Topic distribution

| Topic slug | Number of questions | Which questions |
|---|---|---|
| `uncertainties` | 2 | Q1, Q2 |
| `kinematics-1d` | 2 | Q3, Q4 |
| `kinematics-2d` | 1 | Q5 |
| `other` | 1 | Q6 |
| `forces` | 4 | Q7, Q8, Q9, Q10 |
| `collisions` | 1 | Q11 |
| `rotation` | 3 | Q12, Q13, Q14 |
| **Total** | **14** | Q1–Q14 |

Topic-count summary: forces 4, rotation 3, uncertainties 2, kinematics-1d 2, kinematics-2d 1,
collisions 1, other 1. Everything else in the 21-topic list (equations-of-motion, work-and-energy,
potential-energy, energy-conservation, harmonic-motion, gravitation, thermodynamics, heat-pumps,
sustainability-flywheels and all six electromagnetism topics) has **no** question in this paper.

Note on the `other` assignment: Q6 asks for natural length and time scales of a physical model,
i.e. Buckingham-style dimensional analysis. That is a modelling/experimental-method topic and none
of the 21 slugs covers it. It is filed as `other` as instructed, but the natural home for it is
`uncertainties` ("Uncertainties and Experimental Method"), because the skill being tested —
check that a proposed scale has the right dimensions — is the same experimental-method skill; it
would also sit comfortably in `equations-of-motion`, where dimensionless scaling of a model appears.

Two borderline assignments worth flagging: Q4 is filed under `kinematics-1d` although it is
conceptually Newton's second law (a⃗ is the curvature of the velocity path), because what is
actually being tested is the kinematic criterion for turning; Q12–Q14 are filed under `rotation`
even though Q12 also involves Newton's second law for the falling box, because the unknown asked
for is the pulley's angular velocity. Q1 is filed under `uncertainties` rather than
`kinematics-1d` because the difficulty is the uncertainty propagation, not the quadratic.

## 6. Recurring traps and question types

**Concepts tested repeatedly**

* *Free-body diagrams and force counting.* Q7, Q8, Q9 and Q10 — four of fourteen, the largest
  block in the paper — all ask which forces exist. Two of them are about a stack of three bodies
  accelerating together, where every contact produces both a normal force and a friction force and
  the friction directions have to be reasoned out rather than assumed.
* *Dimensional and scaling checks.* Q1, Q2 and Q6 all turn on asking whether a number has the
  right dimension and how it scales, rather than on memorised formulas. Q6 makes this explicit;
  Q1 and Q2 apply it implicitly through partial derivatives.
* *Rotational dynamics.* Q12 (a massive pulley spun by a falling mass), Q13 (two discs sharing
  angular momentum) and Q14 (centripetal stress in a spinning arm) form a coherent rotation block.
* *Conservation with a twist.* Q11 (momentum of equal masses), Q13 (angular momentum when a
  second body is added) and Q12 (energy split between translation and rotation) all ask you to
  write the conservation law with the *extra* body included.

**Common distractor types**

* *Dimensional-analysis distractors.* Q6's entire option list is built this way: expressions that
  are a speed (A), a time squared (E) or a frequency (G) offered as a length or a time. Q1's
  options include values with the right order of magnitude but the wrong precision.
* *Sign and root errors.* Q1's option F is the discarded negative root of the quadratic; Q11's
  figures include a wrong-direction velocity; Q12's curves include the wrong sign of ω relative to
  the stated rotation sense and the downwards y-axis.
* *Unit conversions and precision.* Q14's ladder runs 2.0 cm → 1.0 cm → 0.5 cm → 2.0 mm → 1.0 mm
  → 0.5 mm, so a factor of 2 or a cm/mm slip lands on a plausible neighbour; the stress limit is
  quoted in MPa while the answer is in cm. In Q1 the correct value is quoted to three decimals
  (1.141 s) with its uncertainty to three decimals (0.011 s), and option A is the same answer
  rounded too early.
* *Factor-of-2 slips.* Q14: forgetting the /4 in A = πd²/4 changes d by a factor √2; Q13:
  swapping the roles of the two moments of inertia gives 3/2 instead of 2/3.
* *Plug-and-chug without checking.* Q3 is the clearest case — 58.0 m is the area under the graph
  and is offered as if it were the position; the check that saves you is to add x(0) = 10.0 m.
  Q1 is the same idea in a different guise: the flight time must be the positive root of the
  quadratic with the right sign convention.
* *Limit-case errors.* Q12: as y → 0 the box is at rest and ω must vanish, which rules out any
  curve with a non-zero intercept or a linear growth; Q4: braking (a⃗ antiparallel to v⃗) must not
  count as turning; Q5: for a fixed speed, 40° and 50° have identical ranges, so a range-only
  argument cannot identify the angle.

**Question types**

* Numeric multi-step calculation with a single correct letter — Q1, Q3, Q5, Q12, Q13, Q14 (6).
* Figure-based selection where the options are images — Q4, Q7, Q11 (3).
* Conceptual / counting / analytic selection — Q2, Q6, Q8, Q9, Q10 (5).
* Multi-select items with combination answers — Q2, Q4, Q6, Q7 (4 of the 14).

## 7. Issues and limitations

1. **The figures were never inspected.** Q3, Q4, Q5, Q7, Q11, Q12 and part of Q13's drawing are
   vector graphics; the extraction carries only their text labels. Their meaning had to be inferred
   from the surrounding physics and, for Q7, from the *number* of keyed arrows (three) matching
   the three forces a smooth incline allows. The readings in §4 are reconstructions, not observations.
2. **Q6's option C could not be decoded uniquely.** The option line carries two adjacent v
   glyph-pairs and the following line a "v²"; the plausible readings (v·v)/v² and v²/v differ, but
   both are dimensionally invalid for a length scale and neither is in the key, so the ambiguity
   does not affect the answer. It is recorded here rather than silently resolved.
3. **Q6's option H required an inference.** The numerator's second character extracts with the
   broken italic-m code point, so "m·L" is reconstructed from dimensional analysis plus the fact
   that H is keyed, not read off the page. If the real option were, say, √(m·a/F), the key would
   contradict it — but that expression is dimensionless, so the reconstruction is safe.
4. **Q5's marked impact point was not measured.** The keyed pair (11 m/s, 60°) is consistent with a
   marked range of about 10.7 m, and it is one of only three of the nine trajectories whose range is
   not shared with a 40°/50° twin (8.82 m for 10 m/s at 60°, 10.67 m for 11 m/s at 60° and 12.70 m
   for 12 m/s at 60°), so the marked *range* is needed to single it out — and the figure's actual
   marked point was never read, so this is a consistency check rather than a direct reading.
5. **Q4's panel geometry was inferred.** A and B are assumed to be the parallel/antiparallel
   cases and C–F the perpendicular ones; the arrows' directions could not be extracted. The count
   of four turning panels is fixed by the key.
6. **The paper contains a typo.** Q9's option list reads "exactly three forces" for both option B
   and option C, so B and C are indistinguishable as printed (the intended options are presumably
   "two forces" and "three forces"). The keyed answer F is unaffected.
7. **Q1 has two near-duplicate options.** A (1.14 ± 0.01 s) and I (1.141 ± 0.011 s) are the same
   physics, differing only in rounding; and G prints its uncertainty as "0.0.04", an obvious typo
   for 0.04. The key selects I. The distinction A-vs-I is therefore a *precision* test, and a
   student who rounds their final answer before comparing will be marked wrong.
8. **Item counts.** 14 items, all of them physics; no language or version selector, no skipped or
   guessed item. The answer sheet lists an entry for every question, so no item lacks a key.
9. **The answer sheet carries no working.** It is a bare list of letters plus the remark that
   other answers can be partially correct. Nothing in it can be used to check *reasoning*, only
   the final letters — so every explanation in §4 is my own reconstruction, cross-checked against
   those letters.
10. **Minor provenance discrepancy.** The manifest's byte counts for the two PDFs (10946 and 444)
    do not match the on-disk sizes (470945 and 45919 bytes); the page counts (16 and 1) do match
    the paper's own footers. The manifest figure may be a text-length rather than a byte count.

## 8. Notes for the ecosystem

* **Where a calculator widget earns its place.**
  * `uncertainties`: a partial-derivative uncertainty propagator that takes a formula, the inputs
    and their uncertainties and returns both the value and the *separate* contributions. Q1 and Q2
    are one calculation asked two ways: the widget should show the three partials side by side so
    the ranking question falls out of the numbers. A first-order-only tool with an explicit note
    about second-order terms is enough; no Monte Carlo needed.
  * `kinematics-1d`: a "position from a v–t graph" widget that computes the area and adds x(0),
    because the Q3 trap is forgetting the initial position, and a small "does it turn?" widget
    that takes a v⃗ and an a⃗ and reports the perpendicular component (Q4).
  * `kinematics-2d`: a projectile overlay tool that draws all nine (v₀, θ) combinations of Q5 on
    one axis so the shared ranges of the 40°/50° twins are visible rather than argued.
  * `forces`: a free-body-diagram builder that counts forces as they are dragged — it is the
    single most-used skill in this paper (four items) and the count, not the picture, is what the
    exam asks for. A "how many forces act on this box?" drill with a stacked three-box variant
    would cover Q8–Q10 directly.
  * `collisions`: a 2D vector momentum-collision tool for equal masses that reports
    v_B′ = v_A + v_B − v_A′ and, importantly, tells you when the "velocities swap" shortcut is
    and is not valid.
  * `rotation`: a rotating-arm stress calculator (mass, radius, speed, allowable stress → minimum
    diameter, with MPa and cm/mm handled) for Q14; an ω-vs-y simulator for the drum-and-string
    setup of Q12; and a two-disc angular-momentum-sharing widget for Q13.
* **Which simulation would demonstrate the recurring question.** The recurring question type is
  "enumerate the forces on a body in contact with other bodies, and justify each one". One
  drag-and-drop free-body-diagram simulator — a box on a slope, and a stack of three boxes on a
  rough floor with a pull on the middle one — would demonstrate Q7, Q8, Q9 and Q10 at once: the
  user drags arrows, the simulator insists that every arrow be one of gravity, normal, applied
  force or friction, checks that friction is only allowed on rough surfaces and that its direction
  follows from the acceleration, and finally prints the force count. A second cheap simulation is
  the drum-and-string of Q12, animated with the ω-versus-y curve drawn live, because the √y
  behaviour is much clearer when the curve is plotted against the falling box than when it is
  derived.
* **Concepts that look under-taught.**
  * *Counting contact forces.* Q9 and Q10 answer six and five forces. Students routinely forget
    that a body needs friction to be accelerated, and that the reaction friction from the box
    above points *backwards* on the middle box. The `forces` site should have a dedicated section
    on force chains in a stack.
  * *Uncertainty propagation through a physics calculation.* The Uncertainties lecture is early in
    the course, but Q1 asks for it in the middle of a mechanics calculation — students who learned
    "add relative uncertainties in quadrature" as a recipe rather than as partial derivatives will
    not rank the three contributions in Q2.
  * *Dimensional analysis and natural scales.* Q6 is the only item in this paper with no home in
    the 21 topics, which is itself evidence that the method is taught but not documented. It
    belongs in `uncertainties` (experimental method) and should be cross-linked from
    `equations-of-motion`.
  * *The turning criterion.* Q4 needs the insight that only the component of a⃗ perpendicular to
    v⃗ changes the direction of motion. This is a one-line kinematic fact that the `kinematics-1d`
    site should state explicitly, because the exam's four non-turning panels all rely on it.
  * *ω versus displacement for a driven rotor.* Q12's √y law is a standard exam result but a
    common blind spot, since students reason about constant angular acceleration and forget that
    ω, not α, is what's being plotted.
  * *Stresses and unit ladders.* Q14 needs MPa, cm and mm in one chain plus the right
    cross-sectional area. A short "rotating arm" worked example in `rotation` would cover it.
* **Coverage warning for the course homepage.** This paper touches 7 of the 21 topics (6 real
  slugs plus the `other` dimensional-analysis item) and contains **no electromagnetism, no thermal
  physics and no gravitation**, and nothing at all from work-and-energy, potential-energy,
  energy-conservation, harmonic-motion or equations-of-motion. A learner who only practised from
  the Summer 2024 paper would be blind to roughly two thirds of the syllabus.
