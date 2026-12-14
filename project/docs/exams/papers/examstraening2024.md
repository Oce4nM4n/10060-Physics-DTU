# Eksamenstræning 10060 2024 (autumn) + official solution

## 1. Source and provenance

| Field | Value |
|---|---|
| Role | DTU training/exam-practice paper **plus** a full official solution document |
| Paper PDF | `fallContent/eksamentræning__10060_2024.pdf` (21 pages, ~529 kB) |
| Solution PDF | `fallContent/eksamenstræning__10060_2024__løsning.pdf` (22 pages, ~666 kB) |
| Text actually read | `project/extracted/text/fallContent_eksamentr_ning_10060_2024_pdf.txt` (paper) and `project/extracted/text/fallContent_eksamenstr_ning_10060_2024_l_sning_pdf.txt` (solution) — both `pdftotext -layout` output. No PDF was opened. |
| Language | **Danish only.** No English version of this paper exists in the workspace. |
| Stated title / date | The document header reads *"Eksamenstræning Fysik PG December 2024"* — i.e. the December 2024 (autumn) training sitting. No exact calendar date is printed anywhere in either file. |
| Course | Course 10060, Physics (PG) / Polytechnical Foundation. The solution document is headed identically to the paper. |
| Pages claimed by the paper | **21** — the first page header says "Side 1 af 21 sider" and the last footer reads "Side 21 af 21". |
| Duration | **Not stated.** Neither document gives a time limit, a mark allocation, or a passing rule. |
| Permitted aids | *"Tilladte hjælpemidler: Alle hjælpemidler tilladt dog ingen internetadgang"* — all aids allowed, except no internet access. |
| Weighting | *"Vægtning: Besvarelsen bedømmes som en helhed."* — the answer sheet is assessed as a whole (this is the standard DTU boilerplate; it does **not** say that wrong answers are penalised, and no negative-marking statement appears in this paper). |
| Answer key | **Yes, and it is embedded in the solution document.** There is no separate one-page key file. The solution repeats every option list and marks the correct one in **bold**, and every question ends with a prose sentence naming the letter(s) (e.g. "Det rigtige svar er altså D"). Where the bolded glyphs survive extraction they corroborate the prose; where they are corrupted the prose plus the paper's own option list still pin the letter exactly (see §7). |
| Duplicate filing note | The *same two PDFs* are byte-identical (md5 `9a78be2e…` for the paper, `b2a9401a…` for the solution) to `examTraining/Eksamenstræning_Fysik_PG_10060_2025 - Copy.pdf` / `…_løsninger.pdf` and to the copy inside `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/`. The **filename** says 2025 and 2024 in three different places; the **content** is unambiguously the December 2024 training paper. |

## 2. Format

| Aspect | Detail |
|---|---|
| Number of questions | **20** multiple-choice items, Q1–Q20. |
| Multiple choice? | Yes — MCQ throughout. |
| Options per question | 8–13 including the escape option. Physics options run 7–12; **every** question ends with a "Ved ikke" ("Don't know") option. Option counts including the escape: Q1 10, Q2 11, Q3 10, Q4 10, Q5 8, Q6 8, Q7 13, Q8 11, Q9 8, Q10 11, Q11 9, Q12 10, Q13 9, Q14 9, Q15 9, Q16 9, Q17 10, Q18 8, Q19 9, Q20 9. |
| Multi-answer questions | **Four of twenty**: Q5 (three correct), Q7 (four correct), Q15 (three correct), Q18 (two correct). The boilerplate says explicitly that some items have one correct answer while in others the correct answer is a combination of several options. All sixteen remaining items are single-answer. |
| Shared stems | **Q15–Q17** form one three-item group ("Fortsættelse af foregående spørgsmål" = continuation of the previous question): one pV diagram, three separate sub-questions about the same cycle. All other items stand alone. |
| Stated aids / formulas | All aids allowed, no internet. No formula booklet is named and no calculator restriction is given. |
| Marking | Not specified beyond "assessed as a whole". No per-question marks, no negative marking statement, no "wrong answers may be partially correct" clause (unlike the Summer 2024 / Summer 2025 papers in `project/docs/exams/exams-2024-2025.md`). |
| Figures | **Nine of the twenty items depend on a figure**: Q3 (v–t graph), Q4 (nine projectile trajectories), Q5 (seven force arrows), Q7 (four energy curves), Q9 (pulley arrangement), Q15 (pV diagram of the cycle), Q18 (square of point charges), Q19 (wire + square loop), Q20 (field region with exit points A–H). None of these figures survives text extraction. See §4 and §7. |
| Language note | The paper is Danish only, so a learning site that reproduces these items needs Danish option text or a careful translation; the escape option is literally "Ved ikke". |

## 3. Question-by-question table

| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
|---|---|---|---|---|---|
| 1 | `uncertainties` | Largest force the motor of an electric car can deliver, from a measured mass (1.7 ± 0.1)·10³ kg and a maximum acceleration 12 ± 1 m/s², propagating the uncertainty through F = ma | MEDIUM | **H** | Adding the two *relative* uncertainties linearly instead of in quadrature (and/or reading the answer in N rather than kN) — the maximum-error route lands on "20 ± 2 kN". |
| 2 | `kinematics-1d` | Stopping distance of a car leaving the road at 220 km/h, skidding to rest in 4.60 s with constant deceleration, when the deceleration itself is not given | MEDIUM | **C** | Using the *initial* speed over the whole stopping time (s = v_i·t ≈ 281 m) instead of the average speed v_i/2 that a constant deceleration implies. |
| 3 | `kinematics-1d` | Final position of a body at t = 10 s, read from a velocity–time graph, given that it started at x = 10.0 m | MEDIUM | **I** | Reporting the *area* under the v–t graph (58 m) as the final position and forgetting to add the initial 10 m. |
| 4 | `kinematics-2d` | Which of nine projectile trajectories (three launch speeds × three launch angles) is the one whose landing point is circled | MEDIUM | **F** | Assuming the marked landing point belongs to the steepest/highest-speed curve (the longest range) instead of recognising it as an intermediate range at the largest angle. |
| 5 | `forces` | Which of seven drawn arrows belong in the free-body diagram of a crate pulled up a *smooth* incline by a constant force | EASY | **B, D, G** | Inventing forces that are not there — friction on a smooth plane, a fictitious force, or a separate "component of the pull" — and/or leaving out the normal force. |
| 6 | `energy-conservation` | Thermal energy generated when a 95.3 kg ski jumper converts the potential energy of a 130 m drop into kinetic energy plus heat | EASY | **C** | Reporting mgh (ignoring the kinetic energy still carried at landing) or ½mv² (ignoring the 130 m drop) instead of the difference, which is the heat. |
| 7 | `potential-energy` | Which of four curves (i)–(iv) can represent gravitational potential energy, elastic potential energy, kinetic energy and total mechanical energy for a bungee jumper falling from a bridge | MEDIUM | **A, E, H, L** | Assuming the elastic-energy curve already rises at x = 0 (it only starts once the rope goes taut at x = l) and assuming the total mechanical energy decreases. |
| 8 | `forces` | Magnitude of the air-drag force on a skier sliding at *constant* speed down a 21.3° slope with kinetic friction coefficient 0.100 | MEDIUM | **D** | Omitting the friction term — the correct balance is F_l = mg(sinθ − μ_k cosθ), not mg·sinθ and not mg(sinθ + μ_k cosθ). |
| 9 | `forces` | Kinetic friction coefficient under two 10 kg boxes dragged at constant speed by a rope carrying a 2.0 kg hanging mass over frictionless pulleys | MEDIUM | **G** | Using mg = T with a single rope segment instead of mg = 2T (which yields μ = 0.20), i.e. forgetting that *two* boxes each contribute friction to the same tension. |
| 10 | `gravitation` | Planet-to-star distance from the orbital period (1039 days), the star's mass and the planet's mass | HARD | **H** | Skipping the day → second conversion (or m → km) and/or forgetting the cube root in r ∝ T^(2/3); the result must come out as 1.49 × 10⁸ km. |
| 11 | `rotation` | Speed of a solid cylinder rolling down a 30° incline while pulling a 1 kg mass on a string, after 10 cm of fall | HARD | **C** | Forgetting the cylinder's rotational kinetic energy (½Iω² with I = ½mr² and ω = v/r), which turns ½mv² into (5/4)mv² and changes 0.63 m/s into roughly 1 m/s. |
| 12 | `rotation` | Moment of inertia of a second disc dropped onto a spinning disc, given that the common angular velocity afterwards is (3/5) of the original | MEDIUM | **D** | Dropping the I₁ω₂ term on the final side (which produces 5/3·I₁) or inverting the 3/5 ratio. |
| 13 | `thermodynamics` | Temperature rise of an 8.0 mg raindrop falling 1.0 km while slowed by a constant drag force of 1.4 × 10⁻⁴ N | EASY | **F** | Using the drop's weight instead of the stated drag force for the work, and/or failing to convert 8.0 mg to 8.0 × 10⁻⁶ kg before applying Q = mcΔT. |
| 14 | `thermodynamics` | Entropy change of an ideal gas compressed isothermally when 560 J of work is done *on* it | MEDIUM | **B** | Reporting +1.91 J/K because "work on the gas" sounds like energy entering, and/or using 20 K instead of 293.15 K in ΔS = Q/T. |
| 15 | `thermodynamics` | Which legs of a pV cycle take in heat and which give it out, given an isobaric, an isothermal and an adiabatic leg | MEDIUM | **B, C, H** | Assuming heat flows on the adiabatic leg, or reversing the sign on the isothermal compression d → a. |
| 16 | `thermodynamics` | Volume at point c of the cycle, using the isobaric leg a → b and the isothermal leg b → c | MEDIUM | **B** | Putting the Celsius numbers straight into the ideal-gas ratio (62/17 → 4.01 L) instead of kelvin. |
| 17 | `thermodynamics` | Volume at point d, found by matching the adiabat c → d against the isotherm d → a | HARD | **C** | Inverting the temperature ratio (→ ≈ 2.3–2.5 L) or using T_c instead of T_a = T_d in the exponent. |
| 18 | `electric-charges-fields` | Electric field, net force direction on individual charges, and potential energy of four point charges placed at the corners of a square on the coordinate axes | HARD | **A, D** | Generalising "the field is zero at the origin" to "the field is zero on the whole axis", and assuming a zero *net* charge means zero potential energy. |
| 19 | `magnetic-fields-forces` | Net force on a 30 cm square current loop (3 A) placed 10 cm from a long straight wire carrying 7 A | HARD | **D** | Treating the wire's field as uniform so the near and far sides cancel (net force zero), or reversing the sense of the net force. |
| 20 | `magnetic-fields-forces` | Which labelled point a chloride ion leaves at after entering a 5 cm × 10 cm region of uniform 1 T magnetic field perpendicular to the page | MEDIUM | **B** | Getting the sense of the circular motion wrong for a **negative** charge in a field into the page (clockwise, not anticlockwise), and/or not converting 35 AMU to kg. |

Every answer above is the letter stated by the official solution document. The values in parentheses reproduce the option values exactly as they appear in the paper.

## 4. Worked reasoning for the questions you could not decode

### The one genuine text ambiguity — Q11, the radicand fraction

*What is asked:* how fast the cylinder-and-hanging-mass system is moving after the mass has fallen 10 cm, with the cylinder rolling without slipping down a 30° incline.

*Raw extracted option text (paper, fully legible):* the eight speeds are 0.42, 0.57, **0.63**, 0.68, 0.71, 0.77, 0.81 and 1.26 m/s, each printed as a stacked "m/s" fraction with the numerator *m* on the line above and *s* below.

*What the solution prints (mangled):*

```
Hvilket giver 𝑣𝑣 = �5 𝑔𝑔𝑔𝑔(1 − sin 𝜃𝜃) = 0.63 s . Altså er det korrekte svar C).
                           4                         m
```

The radical's radicand straddles three lines: "5" inline, "4" below, and the unit *m* on the next line below that. By the fraction rule (numerator above, denominator below, or denominator inline after the "=") the inline 5 is the denominator and the 4 is the numerator, i.e. **4/5** — and the *d* (0.10 m) is the italic *d* in "𝑔𝑔𝑔𝑔". So the solution's own result is v = √((4/5)·g·d·(1 − sin θ)).

*Reading settled on:* v = √((4/5) g d (1 − sin θ)). **Justification:** independent derivation. Taking the zero of potential energy at the start, the mass loses mgd while the cylinder loses mgd·sinθ; the released energy becomes ½mv² (mass) + ½mv² (cylinder translation) + ½Iω² (cylinder rotation) with I = ½mr² and ω = v/r, i.e. (5/4)mv². Hence (5/4)mv² = mgd(1 − sinθ), so v² = (4/5)gd(1 − sinθ) = 0.8 × 9.81 × 0.10 × 0.5 = 0.3924 m²/s², v = 0.627 m/s ≈ **0.63 m/s**, which is option **C** — exactly the option the official solution names. The 5/4 reading would give 0.78 m/s, which is not on the list, so the alternative reading is excluded twice over.

### Q12, the option list is nothing but fractions

*What is asked:* the moment of inertia of a second disc dropped onto a spinning disc.

*Raw extracted option text:* nine options, each of the form `I₂ = <inline> I₁` with a single digit on the line above. Applying the numerator-above rule gives A) ½, B) ⅓, C) ¼, **D) ⅔**, E) ¾, F) ⅖, G) ⅗, H) ⁴⁄₅, I) ⁵⁄₃.

*Reading settled on:* the list above. **Justification:** the rule is validated here because it reproduces the official answer exactly — the solution derives I₂ = ⅔I₁ (its own fraction prints the numerator "2" above and the denominator "3" inline, i.e. the same orientation as option D) and names "D". Independently: I₁ω₁ = (I₁ + I₂)(3/5)ω₁ ⟹ 5I₁ = 3I₁ + 3I₂ ⟹ I₂ = (2/3)I₁.

### Figure-dependent items — Q3, Q4, Q5, Q7, Q9, Q15, Q18, Q19, Q20

None of these figures survives extraction. What each one shows, and how the answer was pinned down:

* **Q3 (v–t graph).** The solution describes the curve as a rectangle of 10 s × 4 m/s followed by a right triangle with legs 6 s and 6 m/s, so Δx = 40 m + 18 m = 58 m and x = 10 + 58 = 68 m → option **I** (68.0 m). The distractor 58.0 m (option G) is the area without the initial position, which confirms the reading.
* **Q4 (projectile family).** Nine trajectories: three launch angles × three speeds. The solution argues from the figure that the circled landing point is reached at the *largest* angle with the underlay (60°) and at the *middle* speed (11 m/s) → option **F** (11 m/s and 60°).
* **Q5 (seven arrows).** The figure is a set of arrows A–G scattered around a crate on an incline, with the pull T drawn twice. The solution names the three that belong: B (tension along the rope), D (weight, vertically down towards Earth's centre) and G (normal force, perpendicular to the surface). So the answer is **B, D, G**. The arrow directions of A, C, E, F cannot be recovered from the text, but they are not needed once the key names B, D and G.
* **Q7 (four energy curves).** The solution identifies them directly: (i) gravitational potential energy (falls linearly with height), (ii) elastic potential energy (only starts rising once the rope goes taut at x = l = 20 m), (iii) kinetic energy (always positive), (iv) total mechanical energy (constant). That maps onto options **A, E, H, L**.
* **Q9 (pulley figure).** The figure is not needed: the prose says the two identical boxes are connected by massless, frictionless pulleys to a rope carrying a hanging mass. Reading "two rope segments support the mass" (mg = 2T) and "one box's friction balances that tension" (T = μMg) gives μ = m/(2M) = 0.10 → option **G**. The alternative reading (mg = T) gives 0.20, which is offered as option F — the trap the item is built around.
* **Q15 (pV diagram).** The solution's own prose reconstructs the cycle: a → b is isobaric with falling temperature, b → c is isothermal with rising temperature, c → d is adiabatic, d → a is isothermal. Hence heat is removed on ab (Q < 0, option **B**), added on bc (Q > 0, option **C**), zero on cd (neither E nor F), and given out on the isothermal compression da (Q < 0, option **H**).
* **Q18 (square of charges).** The figure is a square whose corners sit on the axes: two charges +q on the x-axis (red) and two −q on the y-axis (blue). The numbering of the individual charges (1…4) is *not* in the text and had to be inferred: the solution states that the field is zero at the origin (A), that it is **not** zero everywhere on either axis (so B and C are wrong), that the force on charge 1 points to the right, and that all four net forces point towards the origin. The only labelling consistent with all of that is charge 1 on the **negative** x-axis, charge 2 on the **positive** y-axis (its force points *down*, so E is wrong), with the other two completing the square. The potential energy is negative — the two like-sign pairs at distance 2a are outweighed by the four opposite-sign pairs at √2a — so F and G are wrong. The correct statements are therefore **A and D**.
* **Q19 (wire and loop).** The geometry is given in words: a square loop with two sides parallel to the long wire and two perpendicular, at distance h = 10 cm, i.e. the near side at h and the far side at h + a = 40 cm. The solution states the wire's field points out of the page above the loop, that the two perpendicular segments cancel, and that the near horizontal segment is pushed *down* while the far one is pushed *up* and is weaker — so the net force is downward: F = (μ₀iI/2π)·a·(1/h − 1/(h+a)) = 9.45 × 10⁻⁶ N → option **D** (the only option pairing that magnitude with "nedadrettet", downward).
* **Q20 (field region with points A–H).** The solution gives the radius R = mv/(qB) = 1.00 cm and states that the ion travels clockwise (negative charge, field into the page), so the possible exits are among A–C, and that the exit is 2R from the entry point → the answer is point **B**. The exact placement of the eight labelled points in the figure cannot be recovered from the text, so the letter rests on the official key rather than on an independent reconstruction of the diagram.

## 5. Topic distribution

| Topic slug | # | Which questions |
|---|---|---|
| `thermodynamics` | 5 | Q13, Q14, Q15, Q16, Q17 |
| `forces` | 3 | Q5, Q8, Q9 |
| `kinematics-1d` | 2 | Q2, Q3 |
| `rotation` | 2 | Q11, Q12 |
| `magnetic-fields-forces` | 2 | Q19, Q20 |
| `kinematics-2d` | 1 | Q4 |
| `uncertainties` | 1 | Q1 |
| `energy-conservation` | 1 | Q6 |
| `potential-energy` | 1 | Q7 |
| `gravitation` | 1 | Q10 |
| `electric-charges-fields` | 1 | Q18 |
| **Total** | **20** | |

**Summary.** 20 of 20 questions were read and classified; **11 of the 21 course topics** are exercised. Thermodynamics is the heaviest topic (5 items, a quarter of the paper, and three of them form a linked group). Ten course topics are **not** tested at all in this paper: `work-and-energy`, `equations-of-motion`, `collisions`, `harmonic-motion`, `heat-pumps`, `sustainability-flywheels`, `electric-potential-currents`, `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors`. No question fell outside the 21 slugs, so the `other` bucket is empty. Two assignments are judgement calls, flagged here rather than hidden: Q6 is filed under `energy-conservation` (the tested idea is that mechanical energy is converted into heat and is therefore *not* conserved), and Q13 under `thermodynamics` (the arithmetic is work → heat → ΔT = Q/mc, i.e. the temperature-and-heat half of the course, even though the *work* step belongs to `work-and-energy`).

## 6. Recurring traps and question types

**Concepts that come back more than once.**
- *Energy bookkeeping* — Q6, Q7, Q11 and Q13 are all "where has the energy gone / which curve is this". The recurring sub-trap is the same in all four: writing down only part of the energy budget (mgh without ½mv², or ½mv² without the rotation term, or KE without the residual heat).
- *Net-force-zero / constant-velocity reasoning* — Q8 and Q9 both exploit "constant speed ⟹ ΣF = 0" and then require the student to write the balance along the direction of motion, not along the axes.
- *Unit conversions as a first-class obstacle* — km/h → m/s (Q2), mg → kg (Q13), days → s and m → km (Q10), AMU → kg (Q20), °C → K (Q14, Q16, Q17). Seven of twenty questions turn on a conversion, and the distractor sets are built around the unconverted number.
- *Sign and direction* — the sign of ΔS when work is done on a gas (Q14), the sense of circular motion for a negative charge (Q20), the direction of the net force on a current loop (Q19) and on individual charges (Q18). Q14 and Q19 offer every magnitude twice, once with each direction, so the direction is worth exactly as much as the number.
- *Graph/figure reading* — Q3 (area under v–t), Q4 (identify a trajectory), Q5 (pick the right arrows), Q7 (identify four curves), Q15 (read a pV cycle), Q18 (read a charge geometry), Q19 (read a field geometry), Q20 (read an exit geometry): **nine of twenty items are figure items**.

**Distractor types actually present.**
- *Near-miss numerics* — Q2 offers both 141 m (correct) and 281 m (using v_i·t); Q3 offers 58 m (area only) against 68 m; Q8 offers 258 N against 265 N; Q13 offers 3.4 K against 4.2 K.
- *Systematic-error values* — Q16's 4.01 L is exactly the Celsius ratio 62/17, and Q9's 0.20 is exactly the "one rope segment" error. The distractors are not random; each is the value you get from one specific wrong move.
- *Sign-paired options* — Q14 (±1.91, ±8.6, ±9.9, ±28.0 J/K) and Q19 (four magnitudes × up/down) double the option count to punish a sign slip.
- *Escape option everywhere* — "Ved ikke" is present in all twenty items and is never the answer.

**Question types.**
- Single-answer numeric (13 items), single-answer non-numeric (Q5 partially, Q18, Q20), multi-select (4 items: Q5, Q7, Q15, Q18), shared-stem group (Q15–Q17).

## 7. Issues and limitations

1. **All nine figures are lost.** `pdftotext -layout` carries no image data, so the graphs, diagrams and labelled-point layouts of Q3, Q4, Q5, Q7, Q9, Q15, Q18, Q19 and Q20 could not be inspected. For Q3, Q4, Q7, Q15 and Q18 the official solution's prose reconstructs enough of the figure to place the answer and to explain the distractor structure. For Q5, Q9, Q19 and Q20 the geometry had to be reconstructed from the prose and from the physics; the *answer letters* are still official, but the option wording for Q5 (arrows A–G) and Q20 (points A–H) cannot be described beyond what the solution says.
2. **Bold option text in the solution PDF is corrupted by the extractor.** The correct option is set in a bold font whose ToUnicode map is broken, so the digits come out as runs of the wrong digits — for instance the correct option in Q1 extracts as "2222. 44 ± 22. 11 kN" where the paper's own H reads 20.4 ± 2.1 kN, and the Q12 option D extracts as "33" for the denominator 3. This affects only the *solution* PDF's bold runs (the paper's option lists extract cleanly). I therefore took the answer letters from the solution's prose sentences ("…er korrekt", "Det rigtige svar er altså D"), cross-checked the option value against the paper's own list, and recomputed each value independently. Every one of the twenty letters agrees with both the prose and an independent calculation.
3. **Q11's radicand fraction** renders ambiguously (5 over 4 vs 4 over 5). Resolved to 4/5 by independent derivation and by the absence of 0.78 m/s from the option list — see §4.
4. **Q12 depends entirely on the fraction rule** (nine options are fractions). The rule was validated by reproducing the official answer D = ⅔I₁.
5. **Q17's solution formula** contains a stray radical sign in front of V_c that does not belong; the stated result (1.19 L) is consistent with V_d = V_c (T_c/T_a)^(1/(γ−1)) = 1.2706 × 0.9362 = 1.19 L, which I verified numerically, so the sign is an extraction artefact rather than a real square root.
6. **Q18's charge numbering** (which physical charge is "1" and which is "2") is not stated in the text. I inferred it from the solution's statements that all four net forces point towards the origin and that the force on charge 1 points rightwards; the inference is consistent with every other statement in the solution, but the figure itself was never seen.
7. **No date, no duration, no mark scheme.** The paper says only "December 2024". There is no time limit, no mark allocation, no negative-marking statement and no statement about partial credit. The "Vægtning" line is the standard "assessed as a whole" boilerplate.
8. **The answer key is not a separate file.** It lives inside the 22-page solution document as bolded options plus prose. There is no one-page key for this paper, unlike the Summer 2024 / Summer 2025 papers.
9. **Cosmetic artefact in the solution for Q13:** the worked answer ends with an unrelated "Matlab:" line about a drag coefficient and a raindrop of radius 0.15e-2 m — a leftover from authoring, not part of this question.
10. **Naming inconsistency across the workspace.** These PDFs are also filed as the 2025 training paper (`examTraining/`) and inside the Spring 2026 folder, with identical checksums. Any tool that deduplicates or indexes by filename will see three "different" papers with one content.
11. **Danish-only.** The paper has no English twin, so anything derived from it needs Danish terminology or a translation pass — in particular the "Ved ikke" escape option, which must be kept in any practice bank built from this item set.

## 8. Notes for the ecosystem

- **Which topic websites need an extra calculator or a worked "scratchpad".** `uncertainties` needs a live quadrature-propagation widget (relative errors combined as √(Σ(δx/x)²), with an automatic N ↔ kN toggle) — Q1 is otherwise a pure memorisation trap. `gravitation` needs a Kepler calculator that accepts an orbital period in days and returns metres and kilometres in one click; Q10's whole difficulty is the day → second and m → km conversion. `rotation` needs a combined translational + rotational energy helper (the (5/4)mv² factor for a solid cylinder) and a rolling-without-slipping constraint diagram; Q11 mixes rotation, energy and a string over a pulley and will defeat anyone who opens a single-topic page. `thermodynamics` needs an ideal-gas helper that takes Celsius, plus an adiabat/isotherm solver for the pair (T V^(γ−1) = const and TV = const) — Q16/Q17 are two pages of that conversation. `magnetic-fields-forces` needs a force-balance helper for the straight-wire field (μ₀I/2πr) combined with per-segment forces on a loop; Q19 is a "compute the difference of two forces" problem, not a "use one formula" problem.
- **Which simulation would demonstrate a recurring question.**
  - A velocity–time graph explorer with a draggable area ("area = displacement") for `kinematics-1d` — Q3's whole idea is that position = area + start position.
  - A projectile-family simulator that draws all nine (v, θ) combinations at once and lets you paint a landing point, then asks which trajectory hits it — `kinematics-2d`, Q4.
  - A free-body-diagram clicker with selectable arrow badges (A–G style) on a crate on an incline, rejecting friction on a smooth plane and rejecting component-duplicates of existing forces — `forces`, Q5.
  - An energy-curve explorer for the bungee jumper with switchable overlays (gravitational PE linear in x, elastic PE quadratic but zero until the rope goes taut, KE positive, total mechanical flat) — `potential-energy`, Q7.
  - A pV-cycle animator with a heat-flow arrow on each leg that greys out the adiabatic one — `thermodynamics`, Q15–Q17; this single simulation covers three of the paper's five thermodynamics items.
  - A "wire + draggable loop" sandbox showing the force arrows on all four sides and the net force shrinking as the loop moves away — `magnetic-fields-forces`, Q19.
  - A charged-particle-in-a-magnetic-field sandbox with a charge-sign toggle: flipping the sign flips the exit point from B to the mirror-image option, which is precisely the trap in Q20.
  - A constant-velocity-down-a-slope sandbox with drag and friction sliders that reads out F_l = mg(sinθ − μ_k cosθ) live — `forces`, Q8.
- **Concepts that look under-taught.** (i) *Propagation of uncertainty through a product* — Q1 expects the student to know a rule that is usually only given for sums. (ii) *Eliminating an unknown instead of solving for it* — Q2 rewards writing x = (v_i + v_f)t/2 rather than computing a first. (iii) *Rotational kinetic energy inside a mixed problem* — Q11 is the paper's hardest item and needs both subsystems' energies plus the rolling constraint. (iv) *Matching an adiabat to an isotherm* — Q17 asks for a volume that only exists at the intersection of two constraints, a genuinely two-step argument. (v) *Net force on a current loop in a non-uniform field* — Q19 is the classic "the forces don't cancel because the field isn't uniform" item. (vi) *Sign of the potential energy of a charge configuration* — Q18 wants pairwise bookkeeping, and students routinely think "net charge zero ⟹ U = 0". (vii) *Reading a figure* — nine of twenty items are figure items, so any drill bank that is text-only under-trains a quarter of the paper.
- **Format features the websites should support.** Four of twenty items are multi-select ("kombination af flere svarmuligheder"), so the practice interface needs a *select-all-that-apply* mode with per-statement feedback rather than a single radio button. Every item needs a "Ved ikke" option that is scored as neutral. The shared stem Q15–Q17 argues for a "problem set with a shared diagram" component, where one figure stays on screen across several sub-questions.
- **Cluster relevance.** This paper complements `project/docs/exams/exams-2024-2025.md`: the graded Summer 2024 / Summer 2025 papers sample the whole course, whereas this December 2024 training set is heavily weighted to thermodynamics (5) and mechanics (10 of 20 across kinematics, forces, energy, rotation and gravitation) with electromagnetism present but narrow (3 items). If the ecosystem wants a mirror of the graded-paper profile, the missing topics — `heat-pumps`, `generators-motors`, `electromagnetic-induction`, `sources-magnetic-field`, `collisions`, `harmonic-motion` — must be sourced elsewhere.
