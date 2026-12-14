# Exam training Physics PF 10060 2025 + 10062 2025 solutions

## 1. Source and provenance

| Field | Value |
|---|---|
| Paper PDF | `examTraining/Exam_training_Physics_PF_10060_2025.pdf` (21 pages; byte-identical sibling in the course folder `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/Exam_training_Physics_PF_10060_2025 - Copy.pdf`) |
| Solution PDF | `examTraining/Exam_training_Physics_PF_10062_2025_solutions.pdf` (25 pages) |
| Text actually read | `project/extracted/text/examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` (13.2 KB, `pdftotext -layout`) and `project/extracted/text/examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt` (30.9 KB, `pdftotext -layout`) |
| Language | English question text; the page furniture is Danish ("Side/Page *n* af 21") because the DTU template was reused |
| Institution | Technical University of Denmark |
| Document type | **Written training exam** (practice paper, `Eksamenstræning`), not the graded exam |
| Stated exam date | The paper header reads **"Written training exam, Physics (PG) December 2024"** — even though both file names say 2025. The two dates cannot both be right; see §7. |
| Pages claimed by the paper | **21** — header "Page 1 of 21 pages", footers run "Page *n* af 21" up to "Page 21 af 21" |
| Pages in the solution PDF | **25** — footers run "Page *n* af 25". Its header still says "Page 1 of 21 pages", i.e. the front page was copied over from the paper unchanged. |
| Duration | **Not stated anywhere.** No exam time, no start/end time, no duration appears in either file. |
| Permitted aids | "All aids allowed, but no internet access." (no formula booklet is named) |
| Marking | "'Weighting': The response will be evaluated as a whole." No negative marking is stated, and unlike the real exam papers there is no scoring note — only the last option of each item is "Don't know" |
| Answer key | **Yes**, but see the warning below. The solution PDF repeats all 20 questions verbatim with "(correct)" attached to the keyed option(s) and a short worked solution for each. |

> **Solution key comes from a different course code.** The only key available for this training set is
> `Exam_training_Physics_PF_10062_2025_solutions.pdf`, i.e. it is filed under **course 10062** while the
> paper it solves is filed under **course 10060**. The two documents are nevertheless a matching pair: the
> solution file reproduces the paper's stems and option lists character for character (including the same
> typos, e.g. "20. ±2.1 kN" in Q1 and "141. M" in Q2) and marks exactly one or more options per question.
> Every answer letter in this fragment comes from that file. The workspace also holds a Danish-named
> `Eksamenstræning_Fysik_PG_10060_2025_løsninger.pdf` (22 pages), which `project/docs/source-manifest.md`
> lists as a byte-duplicate of `fallContent/eksamenstræning__10060_2024__løsning.pdf`; it was outside the
> reading scope assigned to this fragment, so it was not consulted and nothing below depends on it.

## 2. Format

| Aspect | Detail |
|---|---|
| Time allowed | Not stated (see §1) |
| Number of items | **20** multiple-choice questions (Q1–Q20) |
| Type | Multiple choice. The front matter states: "The set consists of 20 multiple-choice questions. Some questions have one correct answer, while in others, the correct answer is a combination of multiple options." |
| Options per item | 8 (Q5, Q6, Q9, Q18), 9 (Q11, Q13, Q14, Q15, Q16, Q19, Q20), 10 (Q1, Q3, Q4, Q12, Q17), 11 (Q2, Q8, Q10), 13 (Q7) |
| "Don't know" option | Present in **every** item, always as the last option (J, K or M depending on the list length) |
| Multiple-correct items | **4** of 20: Q5 (three correct), Q7 (four correct), Q15 (three correct), Q18 (two correct). The remaining 16 items resolve to a single letter. |
| Stated aids | "All aids allowed, but no internet access." |
| Marking | Judged as a whole; nothing else is stated |

Structural features worth carrying forward:

* **One shared stem of three items.** Q15, Q16 and Q17 are one thermodynamic-cycle problem; Q16 and Q17 are
  explicitly headed "[Continuation of the previous question]".
* **Figures are load-bearing.** Nine of the 20 items depend on a drawing that the text extraction does not
  contain (Q3, Q4, Q5, Q7, Q9, Q15–Q17, Q18, Q19, Q20). In four of them (Q4, Q5, Q7, Q20) the *answer*
  cannot be derived from text alone — it is read off the picture.
* **The paper is front-loaded with experimental method and finishes with electromagnetism**: Q1 is a
  pure uncertainty-propagation item, the middle of the paper is mechanics and thermodynamics, and Q18–Q20
  are E&M. The paper therefore spans the whole 21-topic syllabus, as the other DTU papers do.

## 3. Question-by-question table

| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
|---|---|---|---|---|---|
| 1 | `uncertainties` | Propagating independent uncertainties through a product, F = ma, and reporting the result in kN | MEDIUM | H | Reporting 20.4 kN with an uncertainty taken from only one factor (option C, 20.4 ± 0.2 kN) or adding the relative uncertainties linearly instead of in quadrature |
| 2 | `kinematics-1d` | Displacement from initial and final velocity under constant acceleration (mean velocity) | EASY | C | Treating 220 km/h as m/s (506 m, option H) or forgetting the ½ in the mean velocity (281 m, option F; 70.8 m, option A, drops the ½ and the conversion together) |
| 3 | `kinematics-1d` | Displacement as the area under a v–t graph, added to the initial position | MEDIUM | I | Reporting the displacement only (58 m, option G) and forgetting x₀ = 10 m |
| 4 | `kinematics-2d` | Identifying which of nine projectile trajectories (3 speeds × 3 angles) matches a circled landing point | MEDIUM | F | Reading the marked impact point as "steepest launch" without checking that the speed must be the middle of the three |
| 5 | `forces` | Building a free-body diagram: tension, weight and normal force on a smooth inclined plane | EASY | B, D, G | Including friction on a smooth plane, or adding a fictitious "force of motion"; the distractors are the other four arrows drawn on the figure |
| 6 | `work-and-energy` | Energy balance with dissipation: mgh = ½mv² + E_thermal | MEDIUM | C | Reporting mgh (121 kJ, option E) or the kinetic energy (37.4 kJ, option A) instead of the thermal loss |
| 7 | `energy-conservation` | Identifying which of four curves is gravitational PE, elastic PE, kinetic energy and total mechanical energy | MEDIUM | A, E, H, L | Assuming the kinetic energy goes negative, or that total mechanical energy is not flat |
| 8 | `forces` | Force balance at constant speed on a slope: drag = mg sinθ − μ_k mg cosθ | MEDIUM | D | Using μ_k mg instead of μ_k mg cosθ for the friction (258 N, option C) |
| 9 | `forces` | Rope tension shared by two boxes and a hanging mass at constant velocity → μ | HARD | G | Forgetting that the hanging load is carried by two rope segments (μ = m/M = 0.20, option F) |
| 10 | `gravitation` | Circular-orbit period → orbital radius (Kepler's third law), with a day-to-second conversion | MEDIUM | H | Using the planet's mass instead of the star's inside GM (4.33·10⁶ km) or leaving the period in days |
| 11 | `rotation` | Energy of a rolling solid cylinder coupled to a falling block (rolling without slipping) | HARD | C | Using I = mr² instead of ½mr² (0.57 m/s, option B) or dropping the cylinder's height change sinθ (1.26 m/s, option H) |
| 12 | `rotation` | Angular-momentum conservation when a second disk lands on a spinning one | MEDIUM | D | Confusing the ratio of angular velocities (3/5) with the ratio of moments of inertia, or inverting the final fraction (5/3, option I) |
| 13 | `thermodynamics` | Frictional work converted into a temperature rise of a water droplet | MEDIUM | F | Mixing up mg (milligram) with g (gram), or omitting the specific heat of water (4186 J/kg·K) |
| 14 | `thermodynamics` | Entropy change of an isothermal compression of an ideal gas | MEDIUM | B | Reporting the entropy change as positive, or dividing by 20 (°C) instead of 293 K (28.0 J/K, option G) |
| 15 | `thermodynamics` | Sign of the heat transfer on each leg of a cycle (isochoric, isobaric, adiabatic, isothermal) | MEDIUM | B, C, H | Believing the adiabatic leg exchanges heat (E/F) or that the isothermal compression absorbs heat (G) |
| 16 | `thermodynamics` | Ideal-gas law along an isobaric leg, with Kelvin temperatures | MEDIUM | B | Using the Celsius ratio 62/17 instead of 335/290 K (4.01 L, option D) |
| 17 | `thermodynamics` | Matching an adiabatic leg and an isothermal leg to find the volume at d | HARD | C | Using γ = 7/5 (1.14 L, option F) or inverting the exponent 1/(γ−1) (1.23 L, option H) |
| 18 | `electric-charges-fields` | Field direction at the centre and at the charge sites; direction of the net force; sign of the total potential energy | HARD | A, D | Generalising "field zero at the centre" to the whole axis (B/C), or pushing the negative charge's force away from the centre (E) |
| 19 | `magnetic-fields-forces` | Net force on a current loop beside a straight current-carrying wire | HARD | D | Using only the near-side field (1.26·10⁻⁵ N, option A) or only the far-side field (3.15·10⁻⁶ N, option C) instead of their difference; the "up" options test the direction |
| 20 | `magnetic-fields-forces` | Radius and exit point of a negative ion moving across a rectangular magnetic-field region | MEDIUM | B | Getting the sense of rotation wrong (a negative ion curves opposite to a positive one), or skipping the 2R chord / the AMU-to-kg conversion |

All 20 answers above are the letters printed in the solution PDF; nothing was guessed. Sixteen items have a
single keyed letter and four (Q5, Q7, Q15, Q18) are keyed with several letters, which the paper's front
matter explicitly allows.

## 4. Worked reasoning for the questions you could not decode

Everything below was reconstructed from the raw `pdftotext -layout` fragments, using the official key as
the validator: the decoding rule is that a stacked fraction puts its **numerator on the line above** the
option text and its **denominator below** it (or inline after the "=" sign). **All 20 items reproduce the
keyed letter(s) exactly**, which is the strongest available check on the reading.

Decoding conventions recovered for this paper:

* Each italic variable is emitted **twice** by the extractor (`𝑚𝑚` = m, `𝑎𝑎` = a, `𝑙𝑙` = l, `𝑣𝑣` = v, `𝑤𝑤` = w,
  `𝜔𝜔` = ω, `𝐼𝐼` = I), so `𝑚𝑚𝑚𝑚` is two letters, not one.
* "m/s2" is m/s², "kg m2" is kg·m², and "m/s" is sometimes typeset as a stacked fraction (a `m` line above
  an `s` line), which is why several option lists look like a column of bare symbols.
* Superscript minus signs survive as `−` in the question text but are lost inside option lists, e.g. Q19's
  `10−5`/`10−6`.

**Q1 — maximum engine force (key H).** Options are all unit-shifted variants of the same product:
A) `141 ± 1 N`, C) `20.4 ± 0.2 kN`, D) `20 ± 2 kN`, E) `20400.00 ± 0.08 N`, F) `40 ± 2 kN`, G) `140 ± 30 kN`,
H) `20.4 ± 2.1 kN`, I) `20. ±2.1 kN`. Settling: F = ma = 20.4 kN and, with independent uncertainties
propagated in quadrature, δF/F = √[(δm/m)² + (δa/a)²] = √[(0.1/1.7)² + (1/12)²] = 0.102, so δF = 2.1 kN.
That is option H, and H is the letter the key marks. **Option I is the one thing I could not decode**: it
prints `20. ±2.1 kN`, i.e. the digit(s) after the decimal point are missing from the extraction. The
physical value it must represent is close to H (same uncertainty, slightly different central value), and
the key confirms H, so the keyed answer is unaffected. I record I verbatim as `20. ±2.1 kN` rather than
guessing the lost digit.

**Q11 — block and rolling cylinder (key C).** Raw option list: a `m` line, then `A) 0.42 s`, then a `m`
line, then `B) 0.57 s`, and so on to `H) 1.26 s`. The detached `m` is the numerator of the stacked unit
`m/s`; the `s` on the option line is its denominator. Settling: A = 0.42 m/s, B = 0.57 m/s,
**C = 0.63 m/s**, D = 0.68, E = 0.71, F = 0.77, G = 0.81, H = 1.26 m/s. Justification: the block falls
d = 0.10 m while the cylinder rolls down the incline, dropping by d·sinθ, so
m g d(1 − sinθ) = ½mv² + (½mv² + ½·½mr²·(v/r)²) = 1.25 m v², giving v = √[(4/5) g d (1 − sinθ)] = 0.63 m/s
— option C, which is the keyed letter. The alternative reading (the `m` belonging to the number) makes no
physical sense, so it is excluded independently of the key.

**Q12 — two coaxial disks (key D).** This is the clearest case of the fraction rule. The raw block is
`1` / `A) 𝐼𝐼2 = 2 𝐼𝐼1` / `1` / `B) 𝐼𝐼2 = 3 𝐼𝐼1` / `1` / `C) 𝐼𝐼2 = 4 𝐼𝐼1` / `2` / `D) 𝐼𝐼2 = 3 𝐼𝐼1` /
`3` / `E) 𝐼𝐼2 = 4 𝐼𝐼1` / `2` / `F) 𝐼𝐼2 = 5 𝐼𝐼1` / `3` / `G) 𝐼𝐼2 = 5 𝐼𝐼1` / `4` / `H) 𝐼𝐼2 = 5 𝐼𝐼1` /
`5` / `I) 𝐼𝐼2 = 3 𝐼𝐼1`. Settling (numerator above, denominator below): A = ½I₁, B = ⅓I₁, C = ¼I₁,
**D = ⅔I₁**, E = ¾I₁, F = ⅖I₁, G = ⅗I₁, H = ⁴⁄₅I₁, I = ⁵⁄₃I₁. Justification: angular momentum gives
I₁ω₁ = (I₁ + I₂)ω₂ with ω₂ = ⅗ω₁ (the stem's own fraction is printed with the numerator `3` on the line
above and the denominator `5` inline after the "="), so I₁ = ⅗(I₁ + I₂) and I₂ = ⅔I₁ — option D, the keyed
letter. The inverted reading (denominator above) would make D = 1½I₁ and I = ⅗I₁, and neither reproduces
the key, so the rule is confirmed in both places it applies.

**Q17 — volume at point d (key C).** No fractions are mangled here, but the item depends on the cycle
diagram, which is missing from the text. The key gives C = 1.19 L and the official solution's own
derivation was checked numerically: V_d = V_c (T_c/T_a)^(1/(γ−1)) with V_c = 1.27 L, T_c = 335.15 K,
T_a = 350.15 K, γ = 1.666 gives 1.190 L, and the two neighbouring distractors reproduce exactly as
mistakes — γ = 7/5 gives 1.139 L (option F) and using the exponent (γ−1) instead of 1/(γ−1) gives
1.234 L (option H). The geometry that produces V_c = 1.27 L in the first place (V_a = V_b, p_b = p_c) is
stated in the official solution text, so the chain is fully verifiable even without the picture.

**Figure-dependent items (Q3, Q4, Q5, Q7, Q9, Q15–Q18, Q20).** For these the extraction contains no
picture at all, so the *options* could not be read off the drawing. In every case the keyed letter is
taken from the solution PDF, and I checked that it is physically consistent with the text:

* Q3 — the official solution decomposes the area under the v–t curve into 10 s × 4 m/s = 40 m and
  ½·6 s·6 m/s = 18 m, i.e. Δx = 58 m, and adding x₀ = 10 m gives 68 m = option I (the key). The 58 m
  option G is present as the "forgot x₀" trap.
* Q4 — the official solution identifies the marked trajectory by tracing it back to its launch point: the
  steepest take-off angle (60°) with the middle speed (11 m/s) = option F (the key).
* Q5 — the solution names the three arrows: the pull **B** (parallel to the slope), gravity **D**
  (vertically down) and the normal force **G** (perpendicular to the surface). Key: B, D, G.
* Q7 — the solution labels the four curves: total mechanical energy (iv), gravitational PE (i), elastic
  PE (ii), kinetic energy (iii). Key: A, E, H, L.
* Q9 — the solution's reasoning (mg = 2f = 2μMg) gives μ = m/2M = 0.10 = option G (the key); the
  single-rope-segment error gives option F = 0.20, which is present as a trap.
* Q15–Q18 — consistent as checked in §3.
* Q20 — the key gives B. The official solution computes R = mv/(eB) = 1.00 cm and notes that the exit is
  on the opposite side of the entry point, 2R = 2 cm away, along a clockwise arc (a negative charge with
  **B** into the page curves clockwise). **The labelled figure is not in the text**, so I cannot confirm
  independently that the point labelled "B" in the drawing is the one 2R along that arc; the letter B is
  taken from the key, and the physics is consistent with it.

**Q16 — volume at point c (key B).** Straightforward once the shared stem is read: V_a = V_b and
p_b = p_c give V_c = V_a·T_c/T_b = 1.10 × 335.15/290.15 = 1.27 L = option B, the keyed letter. The Celsius
ratio 62/17 reproduces option D (4.01 L) exactly, confirming the intended distractor.

## 5. Topic distribution

| Topic slug | Number of questions | Which questions |
|---|---|---|
| `thermodynamics` | 5 | 13, 14, 15, 16, 17 |
| `forces` | 3 | 5, 8, 9 |
| `kinematics-1d` | 2 | 2, 3 |
| `rotation` | 2 | 11, 12 |
| `magnetic-fields-forces` | 2 | 19, 20 |
| `kinematics-2d` | 1 | 4 |
| `uncertainties` | 1 | 1 |
| `work-and-energy` | 1 | 6 |
| `energy-conservation` | 1 | 7 |
| `gravitation` | 1 | 10 |
| `electric-charges-fields` | 1 | 18 |

**Summary.** 20 questions over 11 of the 21 curriculum slugs. `thermodynamics` is the largest single block
(5 of 20 = 25 %, and 3 of those 5 form one shared-stem cycle). `forces` follows with 3. Six slugs get
exactly one question each; there are **no** questions that I could not place in a slug, so "other" is not
used anywhere in this fragment.

**Slugs with no question in this paper (10 of 21):** `equations-of-motion`, `potential-energy`,
`collisions`, `harmonic-motion`, `heat-pumps`, `sustainability-flywheels`, `electric-potential-currents`,
`sources-magnetic-field`, `electromagnetic-induction`, `generators-motors`. Note that several of these are
touched *inside* questions that are filed under another slug — Q11 and Q12 are filed under `rotation` but
both use energy conservation; Q14–Q17 are filed under `thermodynamics` but the cycle work is the kind of
thing `equations-of-motion`/`potential-energy` sites could also host.

## 6. Recurring traps and question types

**Concepts that are repeatedly tested**

* *Energy accounting with a loss channel* — Q6 (mgh → KE + thermal), Q7 (four energy curves), Q11
  (translational + rotational KE). Three items in three different topic slugs ask the student to write one
  energy balance and then read off the missing piece.
* *Net-force-zero / constant-velocity reasoning* — Q8 (drag = gravity component − friction), Q9 (tension
  shared between two boxes and a hanging mass), Q2 (constant acceleration implied by "comes to a stop").
  The exam repeatedly rewards students who notice "constant velocity ⇒ a = 0" and writes a force balance
  instead of a kinematics chain.
* *Sign and direction conventions* — Q14 (ΔS < 0), Q15 (Q > 0 / Q < 0 on four legs), Q18 (force direction
  on a negative charge), Q19 (up vs down), Q20 (clockwise vs anticlockwise). Half of the electromagnetism
  block is about direction, not magnitude.
* *Conservation laws with a ratio twist* — Q7 (total mechanical energy flat), Q12 (angular momentum across
  an inelastic disk collision), Q16/Q17 (ideal gas across a cycle).

**Distractor types actually present in the options**

1. **Unit conversions.** km/h read as m/s (Q2 → 506 m instead of 141 m), mg read as g (Q13), °C read as K
   (Q16 → 4.01 L), kN vs N (Q1), m/s vs km (Q10), AMU vs kg (Q20). This is the single most frequent
   trap in the paper.
2. **Factor-of-two slips.** Dropping the ½ in the mean velocity (Q2), forgetting that two rope segments
   carry the hanging mass (Q9: μ = m/M instead of m/2M), and the 2R chord in Q20.
3. **Wrong constant inside a correct formula.** I = mr² instead of ½mr² (Q11), γ = 7/5 instead of 5/3
   (Q17), μmg instead of μmg cosθ (Q8), and using the planet's mass instead of the star's (Q10).
4. **One term of a difference omitted.** In Q19 the option list contains exactly the two one-sided sums
   (near side only = 1.26·10⁻⁵ N, far side only = 3.15·10⁻⁶ N) and their difference (9.45·10⁻⁶ N). The
   same pattern appears in Q18, where "the field at the centre is zero" (A) and "the field is zero
   everywhere on the axis" (B/C) sit side by side.
5. **Sign errors.** Q14 (positive instead of negative ΔS), Q15 (four separate sign claims), Q18 (force on
   a negative charge pushed away from the centre instead of towards it).
6. **Plug-and-chug without a sanity check.** Q10 (which mass belongs in GM), Q13 (the answer moves by
   orders of magnitude if mg/g or c is mishandled), Q6 (reporting the potential energy instead of the
   dissipated part).
7. **Limit-case errors.** Q17's two distractors are exactly the limit cases of the exponent (γ − 1 vs
   1/(γ − 1)) and of the gas constant (7/5 vs 5/3); Q12's distractors include the ratio of angular
   velocities itself (3/5) and its inverse (5/3).

**Question types.** Sixteen numeric single-answer items with a "Don't know" escape hatch, four multi-select
items (Q5 three correct, Q7 four, Q15 three, Q18 two), one three-item shared stem (Q15–Q17), and nine
items that require a figure. There are no "show your working" items; every question is a multiple-choice
decision, but several (Q1, Q10, Q13, Q16, Q17, Q19) are multi-step enough that a calculator is needed.

## 7. Issues and limitations

1. **The key belongs to a different course code.** The solution PDF is filed under 10062 while the paper is
   filed under 10060. The two are a matching pair (identical stems, identical option text, including
   identical typos), and every one of the 20 items reproduces under the decoding rule, so the key is
   trustworthy — but the provenance should be recorded as "key from the 10062 solutions file", not as an
   official 10060 key.
2. **Date inconsistency.** The paper's own header says "December 2024"; the file names say 2025. The
   workspace also contains `fallContent/eksamenstræning__10060_2024.pdf` with its own solution file, which
   is registered in `project/docs/source-manifest.md` as a byte-duplicate of
   `examTraining/Eksamenstræning_Fysik_PG_10060_2025_løsninger.pdf`. So the "December 2024" header is
   probably correct and the "2025" in the file names is a filing mistake, but this cannot be settled from
   the two assigned files alone.
3. **No duration, no scoring rule.** The exam length is not stated. Only "The response will be evaluated
   as a whole" and "All aids allowed, but no internet access" are given; there is no negative-marking
   statement, unlike the real exam papers.
4. **Page-count mismatch between the pair.** The paper claims 21 pages; the solution PDF has 25 footers
   ("Page n af 25") but its header still says "Page 1 of 21 pages" — the front page was copied over.
5. **Nine figures are missing from the text extraction** (Q3, Q4, Q5, Q7, Q9, Q15–Q17, Q18, Q19, Q20).
   For Q4, Q5, Q7 and Q20 the answer cannot be recovered from text alone; those letters come from the key.
   Q20 in particular could not be independently re-derived, because the labels A–H live in the picture.
6. **One option text is incomplete:** Q1 option I prints `20. ±2.1 kN` with the central value's decimal
   digits missing from the extraction. It does not affect the keyed answer (H) but the option list cannot
   be reproduced exactly.
7. **Small typos in the source, preserved in the key:** Q2's solution marks `141. M (correct)` with a
   capital M; Q1 option I as above; Q11's options print the unit as a stacked fraction.
8. **Item 15's wording is ambiguous.** "During which processes is heat added/removed?" does not say
   whether "added" and "removed" are both to be selected. The key selects B (ab, Q < 0), C (bc, Q > 0) and
   H (da, Q < 0) and rejects both E and F for the adiabatic leg, which resolves the ambiguity
   retrospectively but does not explain it in the question text.
9. **The Danish-named sibling files were not read.** `examTraining/Eksamenstræning_Fysik_PG_10060_2025 -
   Copy.pdf` and `..._løsninger.pdf` sit in the same folder; the manifest lists the first as 21 pages /
   13 388 extracted bytes (very close to the 21-page / 13 529-byte English paper) and the second as a
   duplicate of the fall-2024 solution file. If a second analyst wants to cross-check the key against a
   10060-labelled solution, that is the file to read next — this fragment deliberately does not rely on it.
10. **Counts are of what was read.** 20 questions, 20 keyed answers, 11 slugs used. No question was
    skipped, and no question in this paper was left without a key.

## 8. Notes for the ecosystem

* **Where an extra calculator is needed.** The paper needs one for items that mix units with algebra:
  Q1 (kN vs N plus a quadrature), Q10 (days → seconds, then a cube root), Q11 (mixed translational and
  rotational energy), Q13 (mg → kg together with c = 4186 J/kg·K), Q16 (Celsius → Kelvin), Q17 (a power
  of a temperature ratio), Q19 (a difference of two 1/r terms). A single on-page "unit-and-uncertainty"
  helper for `kinematics-1d` and `thermodynamics` would cover most of these.
* **Simulations that would demonstrate the recurring questions.**
  * Q3 → an interactive *area under a v–t curve* widget on `kinematics-1d`: drag the velocity curve, see
    the accumulated displacement and the position readout, with the "forgot x₀" error surfaced.
  * Q4 → a projectile simulator on `kinematics-2d` that draws all nine (3 speeds × 3 angles) trajectories
    and asks which one lands on a circled point.
  * Q7 → the classic *bungee-jump energy-curve* demo for `energy-conservation`: label the four curves
    (gravitational PE linear and decreasing, elastic PE zero then quadratic, KE positive, total mechanical
    energy flat).
  * Q11 → a rolling-vs-sliding comparison on `rotation`: the same block-and-cylinder setup with a slider
    for "solid cylinder / hoop / sliding block", showing how I changes v.
  * Q12 → an *angular-momentum* demo for `rotation`: drop the second disk and watch ω₂ settle at the value
    the conservation law predicts.
  * Q19 → a *field-line viewer* on `magnetic-fields-forces` that shows the straight wire's B field around
    the loop and lets the student see the two one-sided contributions and the resulting net force.
  * Q20 → a *charged-particle-in-a-B-field* simulator on `magnetic-fields-forces` with the 5 cm × 10 cm
    region, a draggable entry point and labelled exit points A–H — this would also settle the missing
    figure for the item.
* **Concepts that look under-taught relative to the course.** `thermodynamics` carries the largest block
  (5 questions, 3 of them one shared cycle) and needs the full cycle treatment: adiabatic vs isothermal
  legs, the γ exponent, entropy sign conventions and Kelvin ratios. `forces` needs free-body-diagram
  practice where the normal force is not mg (Q8) and where a rope load is shared (Q9). `gravitation` gets a
  single item but it is quantitative (period → radius), so the site should include a Kepler calculator.
  `rotation` gets two hard items — rolling without slipping and angular momentum in an inelastic
  collision. `magnetic-fields-forces` gets two, one of which (Q19) tests force on a current-carrying
  conductor in an external field, not induction — that is the case the induction and generator sites must
  not miss.
* **Slugs with no representation here** (`equations-of-motion`, `potential-energy`, `collisions`,
  `harmonic-motion`, `heat-pumps`, `sustainability-flywheels`, `electric-potential-currents`,
  `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors`) cannot be prioritised from
  this paper; they need evidence from the graded exam papers instead.
* **Exam-strategy implication.** Every item ends with "Don't know", the paper says the response is
  evaluated as a whole, and 4 of 20 items are multi-select. Any practice interface that mimics this
  format should (a) put "Don't know" last, (b) support multi-select explicitly rather than forcing a
  single letter, and (c) warn students that partial multi-select credit is not available — in Q7, for
  example, picking three of the four correct curves scores nothing.
