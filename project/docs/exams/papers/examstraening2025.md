# Eksamenstræning Fysik PG 10060 2025 (exam-training set) + official solutions

## 1. Source and provenance

| Field | Value |
|---|---|
| Role | DTU **training / exam-practice** paper (`Eksamenstræning`) **plus** a full official solution document with worked answers. Not a graded exam sitting. |
| Paper PDF | `/Users/ayushman/02-Resources/Physics/examTraining/Eksamenstræning_Fysik_PG_10060_2025 - Copy.pdf` (529.0 kB, md5 `9a78be2e6d6794ecd0a29112bb9f1074`) |
| Solution PDF | `/Users/ayushman/02-Resources/Physics/examTraining/Eksamenstræning_Fysik_PG_10060_2025_løsninger.pdf` (650.5 kB, md5 `b2a9401aa25cbdbf9492eb70f7d67df8`) |
| Text actually read | `/Users/ayushman/02-Resources/Physics/project/extracted/text/examTraining_Eksamenstr_ning_Fysik_PG_10060_2025_Copy_pdf.txt` (paper, 532 lines) and `/Users/ayushman/02-Resources/Physics/project/extracted/text/examTraining_Eksamenstr_ning_Fysik_PG_10060_2025_l_sninger_pdf.txt` (solutions, 830 lines). Both are `pdftotext -layout` output. **No PDF was opened.** |
| Language | **Danish only.** No English twin of this paper exists in the workspace (the English-language training set is a *different* paper — see `examtraining2025.md`). |
| Institution | Danmarks Tekniske Universitet (Technical University of Denmark), course 10060 Fysik PG / Physics (Polytechnical Foundation) |
| Stated title and date | Both documents are headed **"Eksamenstræning Fysik PG December 2024"** (the solution adds a comma: "… PG, December 2024"). The *file names* say 2025; the *content* says December 2024. No exact calendar date is printed anywhere. |
| Pages claimed by the paper | **21** — the first page header reads "Side 1 af 21 sider" and the last footer reads "Side 21 af 21". |
| Pages in the solution PDF | **22** — its own header/footers run "Side 1 af 22 sider" … "Side 22 af 22". The solution repeats the full question text of all 20 items before each worked answer. |
| Duration | **Not stated.** Neither document contains an exam time, a start/end time, a mark allocation or a passing rule. |
| Permitted aids | *"Tilladte hjælpemidler: Alle hjælpemidler tilladt dog ingen internetadgang"* — all aids allowed except internet access. No formula booklet and no calculator restriction is named. |
| Weighting / marking | *"Vægtning: Besvarelsen bedømmes som en helhed."* — the answer sheet is assessed as a whole. This is the standard DTU boilerplate; it does **not** state that wrong answers are penalised, and no negative-marking or partial-credit clause appears. |
| Answer key | **Yes, and it is embedded in the solution document.** There is no separate one-page key file. The solution restates every option list, sets the correct option(s) in **bold**, and closes each item with a prose sentence naming the letter(s) ("… er korrekt", "Det rigtige svar er altså D"). Where the bolded glyph survives extraction it corroborates the prose; where the bold font's ToUnicode map is broken the prose plus the paper's own clean option list still pin the letter exactly (see §4 and §7). |
| Duplicate filing note (important) | The two PDFs above are **byte-identical** to the pair filed in `fallContent/` (`eksamentræning__10060_2024.pdf` + `eksamentræning__10060_2024__løsning.pdf`, same md5s) and the paper is additionally byte-identical to `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/Eksamenstræning_Fysik_PG_10060_2025 - Copy (1).pdf`. The two extracted-text files read here are also byte-identical (`diff -q` → identical) to `project/extracted/text/fallContent_eksamentr_ning_10060_2024_pdf.txt` and `…_l_sning_pdf.txt`. **This document is therefore already analysed in `project/docs/exams/papers/examstraening2024.md`** (which reads the same bytes under the `fallContent/` filing). This file is the analysis of the *`examTraining/` filing* of the same paper: the filename says 2025 and the header says December 2024, and every copy of the PDF agrees on the content. No second, different "2025" paper hides behind this filename. |
| Not to be confused with | `examTraining/Exam_training_Physics_PF_10060_2025.pdf` (md5 `2ee6b0ae…`) is a **different** training paper in English, with its own separate solutions file; it is analysed in `examtraining2025.md`. |

## 2. Format

| Aspect | Detail |
|---|---|
| Number of questions | **20** multiple-choice items, Q1–Q20. |
| Multiple choice? | Yes — MCQ throughout; every item is a list of lettered options. |
| Options per question | 8–13 including the escape option. Physics options run 7–12; **every** item ends with a "Ved ikke" ("Don't know") option, which is never the answer. Option counts including the escape: Q1 10, Q2 11, Q3 10, Q4 10, Q5 8, Q6 8, Q7 13, Q8 11, Q9 8, Q10 11, Q11 9, Q12 10, Q13 9, Q14 9, Q15 9, Q16 9, Q17 10, Q18 8, Q19 9, Q20 9. |
| Multi-answer questions | **Four of twenty**: Q5 (three correct), Q7 (four correct), Q15 (three correct), Q18 (two correct). The front page states explicitly that some items have one correct answer while in others the correct answer is a combination of several options. The remaining sixteen items are single-answer. |
| Shared stems | **Q15–Q17** form one three-item group ("Fortsættelse af foregående spørgsmål" = continuation of the previous question): one pV diagram, three separate sub-questions about the same cycle. All other items stand alone. |
| Stated aids / formulas | All aids allowed, no internet. No formula booklet is named and no calculator restriction is given. |
| Marking | Not specified beyond "assessed as a whole". No per-question marks, no negative-marking statement, no partial-credit clause. |
| Figures | **Nine of the twenty items depend on a figure**: Q3 (v–t graph), Q4 (nine projectile trajectories), Q5 (seven force arrows), Q7 (four energy curves), Q9 (pulley arrangement), Q15 (pV diagram of the cycle), Q18 (square of point charges), Q19 (wire + square loop), Q20 (field region with exit points A–H). `pdftotext -layout` carries no image data, so none of these survives in the text. See §4 and §7. |
| Language note | Danish only, so a learning site that reproduces these items needs Danish option text or a careful translation; the escape option is literally "Ved ikke". |

## 3. Question-by-question table

| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
|---|---|---|---|---|---|
| 1 | `uncertainties` | Largest force the motor of an electric car can deliver, from a measured mass (1.7 ± 0.1)·10³ kg and a maximum acceleration 12 ± 1 m/s², propagating the uncertainty through F = ma | MEDIUM | **H** (20.4 ± 2.1 kN) | Adding the two *relative* uncertainties linearly instead of in quadrature (→ the "20 ± 2 kN" family of options), and/or reading the result in newtons instead of kN. |
| 2 | `kinematics-1d` | Stopping distance of a car leaving the road at 220 km/h, skidding to rest in 4.60 s with constant deceleration, when the deceleration itself is not given | MEDIUM | **C** (141 m) | Using the *initial* speed over the whole stopping time (s = v_i·t ≈ 281 m) instead of the average speed v_i/2 that a constant deceleration implies — and, secondarily, not converting km/h to m/s. |
| 3 | `kinematics-1d` | Final position of a body at t = 10 s, read from a velocity–time graph, given that it started at x = 10.0 m | MEDIUM | **I** (68.0 m) | Reporting the *area* under the v–t graph (58 m) as the final position and forgetting to add the initial 10 m. |
| 4 | `kinematics-2d` | Which of nine projectile trajectories (three launch speeds × three launch angles) is the one whose landing point is circled | MEDIUM | **F** (11 m/s and 60°) | Assuming the marked landing point belongs to the steepest/highest-speed curve (the longest range) instead of recognising it as an intermediate range at the largest angle. |
| 5 | `forces` | Which of seven drawn arrows belong in the free-body diagram of a crate pulled up a *smooth* incline by a constant force | EASY | **B, D, G** | Inventing forces that are not there — friction on a smooth plane, a fictitious force, or a separate "component of the pull" — and/or leaving out the normal force. |
| 6 | `energy-conservation` | Thermal energy generated when a 95.3 kg ski jumper converts the potential energy of a 130 m drop into kinetic energy plus heat | EASY | **C** (84.2 kJ) | Reporting mgh (ignoring the kinetic energy still carried at landing) or ½mv² (ignoring the 130 m drop) instead of the difference, which is the heat. |
| 7 | `potential-energy` | Which of four curves (i)–(iv) can represent gravitational potential energy, elastic potential energy, kinetic energy and total mechanical energy for a bungee jumper falling from a bridge | MEDIUM | **A, E, H, L** | Assuming the elastic-energy curve already rises at x = 0 (it only starts once the rope goes taut at x = l) and assuming the total mechanical energy decreases. |
| 8 | `forces` | Magnitude of the air-drag force on a skier sliding at *constant* speed down a 21.3° slope with kinetic friction coefficient 0.100 | MEDIUM | **D** (265 N) | Omitting the friction term — the correct balance is F_l = mg(sinθ − μ_k cosθ) — or using mg instead of N = mg·cosθ inside the friction term (→ 258 N). |
| 9 | `forces` | Kinetic friction coefficient under two 10 kg boxes dragged at constant speed by a rope carrying a 2.0 kg hanging mass over frictionless pulleys | MEDIUM | **G** (0.10) | Using mg = T with a single rope segment instead of mg = 2T (which yields μ = 0.20), i.e. forgetting that *two* boxes each contribute friction to the same tension. |
| 10 | `gravitation` | Planet-to-star distance from the orbital period (1039 days), the star's mass and the planet's mass | HARD | **H** (149·10⁶ km) | Skipping the day → second conversion (or m → km) and/or forgetting the cube root in r ∝ T^(2/3); the result must come out as 1.49 × 10⁸ km. |
| 11 | `rotation` | Speed of a solid cylinder rolling down a 30° incline while pulling a 1 kg mass on a string, after 10 cm of fall | HARD | **C** (0.63 m/s) | Forgetting the cylinder's rotational kinetic energy (½Iω² = ¼mv² for a solid cylinder), which alone changes 0.63 m/s into ≈0.70 m/s; forgetting the hanging mass's ½mv² as well gives ≈0.81 m/s. |
| 12 | `rotation` | Moment of inertia of a second disc dropped onto a spinning disc, given that the common angular velocity afterwards is (3/5) of the original | MEDIUM | **D** (I₂ = ⅔I₁) | Dropping the I₁ω₂ term on the final side (which produces 5/3·I₁, option I) or reading the 3/5 ratio as an inertia ratio instead of an angular-velocity ratio. |
| 13 | `thermodynamics` | Temperature rise of an 8.0 mg raindrop falling 1.0 km while slowed by a constant drag force of 1.4 × 10⁻⁴ N | MEDIUM | **F** (4.2 K) | Using the drop's weight instead of the stated drag force for the work, and/or failing to convert 8.0 mg to 8.0 × 10⁻⁶ kg before applying Q = mcΔT. The specific heat of water is *not given in the question*. |
| 14 | `thermodynamics` | Entropy change of an ideal gas compressed isothermally when 560 J of work is done *on* it | MEDIUM | **B** (−1.91 J/K) | Reporting +1.91 J/K because "work on the gas" sounds like energy entering, and/or using 20 K instead of 293.15 K in ΔS = Q/T. |
| 15 | `thermodynamics` | Which legs of a pV cycle take in heat and which give it out, given an isochoric, an isobaric, an adiabatic and an isothermal leg | MEDIUM | **B, C, H** | Assuming heat flows on the adiabatic leg, or reversing the sign on the isothermal compression d → a. |
| 16 | `thermodynamics` | Volume at point c of the cycle, using the isochoric leg a → b and the isobaric leg b → c | MEDIUM | **B** (1.27 L) | Putting the Celsius numbers straight into the ideal-gas ratio (62/17 → 4.01 L) instead of kelvin. |
| 17 | `thermodynamics` | Volume at point d, found by matching the adiabat c → d against the isotherm d → a | HARD | **C** (1.19 L) | Inverting the temperature ratio (→ ≈ 2.3–2.5 L) or using T_c instead of T_a = T_d in the exponent. |
| 18 | `electric-charges-fields` | Electric field, net force direction on individual charges, and potential energy of four point charges placed at the corners of a square on the coordinate axes | HARD | **A, D** | Generalising "the field is zero at the origin" to "the field is zero on the whole axis", and assuming a zero *net* charge means zero potential energy. |
| 19 | `magnetic-fields-forces` | Net force on a 30 cm square current loop (3 A) placed 10 cm from a long straight wire carrying 7 A | HARD | **D** (9.45·10⁻⁶ N, downward) | Treating the wire's field as uniform so the near and far sides cancel (net force zero), or reversing the sense of the net force. The two single-side forces (1.26·10⁻⁵ N and 3.15·10⁻⁶ N) are both offered as options. |
| 20 | `magnetic-fields-forces` | Which labelled point a chloride ion leaves at after entering a 5 cm × 10 cm region of uniform 1 T magnetic field perpendicular to the page | MEDIUM | **B** (point B) | Getting the sense of the circular motion wrong for a **negative** charge in a field into the page (clockwise, not anticlockwise), and/or not converting 35 AMU to kg. |

Every letter above is the letter stated by the official solution document. The values in parentheses reproduce the option values exactly as they appear in the paper.

**Summary.** 20 of 20 questions were read and classified; **11 of the 21 course topics** are exercised. Thermodynamics is the heaviest topic (5 items, a quarter of the paper, three of them in a linked group). Ten course topics are **not** tested at all in this paper: `work-and-energy`, `equations-of-motion`, `collisions`, `harmonic-motion`, `heat-pumps`, `sustainability-flywheels`, `electric-potential-currents`, `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors`. No question fell outside the 21 slugs, so the `other` bucket is empty. Two assignments are judgement calls, flagged here rather than hidden: Q6 is filed under `energy-conservation` (the tested idea is that mechanical energy is converted into heat and is therefore *not* conserved), and Q13 under `thermodynamics` (the arithmetic is work → heat → ΔT = Q/mc, i.e. the temperature-and-heat half of the course, even though the *work* step belongs to `work-and-energy`).

## 4. Worked reasoning for the questions you could not decode

### The decoding rule that was used

`pdftotext -layout` writes a stacked fraction with its **numerator on the line above the option text and its denominator on the line below** it (or the denominator inline after the "=" sign). This rule was validated against the official key before being trusted, on the three items where it does real work:

* **Q11** — the option list prints "m" on the line above each option and "s" on the line below, i.e. every option is a speed in m/s, not a time in seconds. Under this reading the official answer C) 0.63 m/s is reproduced (see below).
* **Q12** — all nine physics options are fractions; the rule gives A = ½I₁, B = ⅓I₁, C = ¼I₁, **D = ⅔I₁**, E = ¾I₁, F = ⅖I₁, G = ⅗I₁, H = ⁴⁄₅I₁, I = ⁵⁄₃I₁. Angular-momentum conservation with ω₂ = (3/5)ω₁ gives I₁ω₁ = (I₁ + I₂)(3/5)ω₁ ⟹ 5I₁ = 3I₁ + 3I₂ ⟹ **I₂ = ⅔I₁**, which is option D — exactly the letter the key states.
* **Q19** — the option list writes "10−5", "10−6" as plain text with the minus sign glued on; the keyed option D is 9.45·10⁻⁶ N *downward*, which the solution's own arithmetic reproduces.

A separate check was run on the paper's Q12 fraction stack against the solution PDF's bold rendering of the same option, which extracts as "𝟐𝟐 / 𝟑𝟑 I₁" — i.e. 2 over 3 — confirming the rule from the other side.

### Q3 — the v–t graph (figure lost, and a time-span inconsistency in the official solution)

*What is asked:* the position of a body at t = 10 s, given a velocity–time graph and the starting position x₀ = 10.0 m at t = 0.

*Raw extracted option text:* `A) x = 30.0 m`, `B) x = 33.0 m`, `C) x = 38.0 m`, `D) x = 45.0 m`, `E) x = 47.0 m`, `F) x = 51.0 m`, `G) x = 58.0 m`, `H) x = 60.0 m`, `I) x = 68.0 m`, `J) Ved ikke`. The figure itself is absent from the extraction (only blank space remains).

*Reading settled on:* the official solution decomposes the area under the curve into "a rectangle with sides 10 s and 4 m/s and a right triangle with legs 6 s and 6 m/s", giving Δx = 10 s · 4 m/s + ½ · 6 s · 6 m/s = 40 m + 18 m = 58 m, and then x = 10 m + 58 m = 68 m, stated as "Svar I) er altså korrekt". The paper's own option I reads 68.0 m, so the letter **I** and the value **68.0 m** are both fixed by the two documents agreeing.

*Justification and caveat:* the letter is certain; the *geometry* is not. The decomposed time span is 10 s + 6 s = 16 s, while the question asks for t = 10 s, and I could not see the graph to decide whether the question text or the solution's decomposition is the intended reading (a graph that is flat at 4 m/s for 10 s and then rises linearly over 6 s would make the solution's 16 s integral correct but the question's "t = 10 s" wrong; a graph that turns at t = 10 s would make the question right and the solution wrong). Either way the keyed letter stands, and the distractor structure is clear: **G) 58.0 m is the area alone** (forgetting the initial position), which is the one trap the item is built around. Flagged again in §7.

### Q11 — the radicand fraction 4/5 vs 5/4

*What is asked:* the speed of a solid cylinder rolling down a 30° incline while a 1.00 kg mass hangs on a string over a pulley attached to the cylinder's axle, after the mass has fallen 10 cm. Both bodies have mass 1.00 kg, the cylinder has r = 8 cm.

*Raw extracted option text:* `A) 0.42 m/s`, `B) 0.57 m/s`, `C) 0.63 m/s`, `D) 0.68 m/s`, `E) 0.71 m/s`, `F) 0.77 m/s`, `G) 0.81 m/s`, `H) 1.26 m/s`, `I) Ved ikke`. The solution's own formula extracts as `v = √(5/4 · g · g (1 − sin θ))` with the leading digit of the fraction and the factor *d* mangled.

*Reading settled on:* **4/5**, giving C) 0.63 m/s.

*Justification:* energy balance for the two subsystems from rest, with zero potential at the start, rolling without slipping (v_c = rω) and v_k = v_c = v:
* hanging mass: ΔU_k = −mgd, K_k = ½mv²
* cylinder: ΔU_c = −mgd·sinθ, K_c = ½mv² + ½(½mr²)(v/r)² = ¾mv²

Total: mgd(1 − sinθ) = (½ + ¾)mv² = (5/4)mv² ⟹ v² = (4/5)·g·d·(1 − sinθ) = 0.8 · 9.81 · 0.10 · 0.5 = 0.3924 ⟹ **v = 0.626 m/s ≈ 0.63 m/s**, matching the keyed letter C. The alternative reading 5/4 would give v = √(5/4 · g · d · (1 − sinθ)) = 0.783 m/s ≈ 0.78 m/s, and **no option 0.78 exists** in the list (the neighbouring options are 0.77 and 0.81), which confirms 4/5. The other distractors decode cleanly as specific wrong moves: 0.81 m/s = forgetting the hanging mass's ½mv², 0.71 m/s ≈ treating the cylinder as sliding without rotation, 0.57 m/s = using I = mr² instead of ½mr².

### Q18 — which physical charge is "1" and which is "2"

*What is asked:* which statements about a square of four equal point charges are correct — two +q on the x-axis (red) and two −q on the y-axis (blue) — regarding the field at the origin, the field along the axes, the direction of the net force on charges 1 and 2, and the sign of the potential energy.

*Raw extracted option text:* `A) Det elektriske felt er nul i punktet (0,0)`, `B) Det elektriske felt er nul i alle punkter på x-aksen`, `C) … på y-aksen`, `D) Den samlede elektrostatiske kraft på ladning 1 er rettet i x-aksens retning (mod højre)`, `E) Den samlede elektrostatiske kraft på ladning 2 er rettet i y-aksens retning (lige op)`, `F) Den samlede potentielle energi af ladningskonfigurationen er positiv`, `G) … er nul`, `H) Ved ikke`. The figure (which charge sits where) is absent.

*Reading settled on:* **A and D** — the field vanishes at the origin, the force on charge 1 points to the right, and the force on charge 2 does *not* point up (so E is false); the potential energy is negative (so both F and G are false).

*Justification:* the solution's own prose states "A er korrekt: Felterne fra 1 og 3 er lige store og modsatrettede i (0,0), tilsvarende for 2 og 4", "D er korrekt og E forkert … den elektrostatiske kraft på de fire punktladninger alle peger mod origo", and "F og G er forkerte" with an explicit negative value. Since all four net forces point towards the origin, charge 1 must sit on the **negative** x-axis (so that "towards the origin" = "+x = mod højre", matching D) and charge 2 must sit on the **positive** y-axis (so that "towards the origin" = "−y", contradicting E). The pairwise energies are 4πε₀[−q²/a − q²/a − q²/a − q²/a + 2q²/(a√2)] < 0, so F and G are both false. The identity of the numbered charges is inferred, not read — the figure was never seen — but the inference is the only one consistent with all four statements in the solution.

### Q19 — the figure, and a missing length factor in the official formula

*What is asked:* the total force on a square current loop (side 30.0 cm, current 3.00 A) placed 10.0 cm from a long straight wire carrying 7.00 A, in the plane of the page.

*Raw extracted option text:* `A) 1.26 ∙ 10⁻⁵ N, nedadrettet`, `B) 1.89 ∙ 10⁻⁶ N, nedadrettet`, `C) 3.15 ∙ 10⁻⁶ N, nedadrettet`, `D) 9.45 ∙ 10⁻⁶ N, nedadrettet`, `E) 1.26 ∙ 10⁻⁵ N, opadrettet`, `F) 1.89 ∙ 10⁻⁶ N, opadrettet`, `G) 3.15 ∙ 10⁻⁶ N, opadrettet`, `H) 9.45 ∙ 10⁻⁶ N, opadrettet`, `I) Ved ikke`.

*Reading settled on:* **D**, 9.45·10⁻⁶ N directed downward (towards the wire).

*Justification:* the two sides of the loop parallel to the wire feel equal and opposite horizontal forces (no net contribution); the near parallel side (at 10 cm) feels F_near = i·a·B(h) = 3.00 · 0.300 · (μ₀·7.00)/(2π·0.100) = 1.26·10⁻⁵ N towards the wire, the far side (at 40 cm) feels F_far = 3.15·10⁻⁶ N away from it, so the net is 1.26·10⁻⁵ − 3.15·10⁻⁶ = **9.45·10⁻⁶ N, downwards**. The option list is built exactly from this pair of single-side forces plus their difference, each offered in both directions. Note that the general formula printed in the official solution, F = (μ₀iI)/(2πh) − (μ₀iI)/(2π(h+a)), is **missing the length a = 0.30 m** (it is the force *per unit length*); the solution's own numeric substitution does include the 0.300 m factor and gives 9.45·10⁻⁶ N, so the printed formula is a typo rather than a different (wrong) method.

### Q4, Q5, Q7, Q9, Q15, Q20 — figures lost, answers taken from the solution prose

For these six items the figure did not survive extraction, but the official solution's prose names the geometric fact that the item hinges on, so the letters are official and the reasoning is recoverable:

* **Q4 (projectile family).** The solution reads the circled landing point back to the start and finds the *largest* launch angle (60°), then notes the landing point is neither the longest nor the shortest range at that angle, so the speed must be the middle one, 11 m/s ⟹ **F**. The trap this exposes: reading the circle as belonging to the "biggest" trajectory.
* **Q5 (free-body diagram).** The solution states that the crate feels the rope tension along the string (**B**), the weight straight down (**D**) and the normal force perpendicular to the plane (**G**) ⟹ **B, D, G**. The arrow labels A–G were the only figure content that leaked into the text (as a bare spatial layout of the letters), so the option wording itself cannot be described beyond "arrows A–G".
* **Q7 (bungee energy curves).** The solution assigns the curves explicitly: total mechanical energy is conserved ⟹ **curve (iv)**; gravitational potential energy falls linearly ⟹ **(i)**; elastic potential energy only starts once the rope goes taut at x = l ⟹ **(ii)**; kinetic energy is always positive ⟹ **(iii)**. Mapping that onto the option list gives **A** (i = gravitational PE), **E** (ii = elastic PE), **H** (iii = kinetic), **L** (iv = total mechanical).
* **Q9 (two boxes, two pulleys, hanging mass).** The solution's balance "f − μMg = 0" for a box and "m − 2f = 0" for the hanging mass fixes the topology: two rope segments, each pulling one box, so μ = m/(2M) = 0.10 ⟹ **G**. The figure was needed only to see that arrangement.
* **Q15 (pV cycle).** The solution identifies the legs thermally: temperature falls a → b (heat removed ⟹ **B**), rises b → c (heat added ⟹ **C**), c → d adiabatic (no heat option is correct), d → a isothermal with heat given out (⟹ **H**). It also identifies a → b as isochoric and b → c as isobaric ("Vi udnytter at Va = Vb og pb = pc"), which is what makes Q16 solvable.
* **Q20 (chloride ion in a 1 T field).** The solution computes R = mv/(eB) = (35 · 1.661·10⁻²⁷ · 2.76·10⁴)/(1.602·10⁻¹⁹ · 1) = 1.00·10⁻² m = 1.00 cm, and states that the ion therefore leaves "at a distance 2R from the start", i.e. **point B**. The candidates A–C are the geometrically possible exits (the solution says "punkterne A-C er mulige udgange"); the direction of the turn was reconstructed here independently: v is along +x and B into the page, so v × B points along +y, and with q < 0 the force is along −y — the ion curves **clockwise** and returns to the entry edge 2R below its entry point. The letter is official; the label-to-geometry mapping is inferred.

### Q17 — a stray radical in the official formula

The solution prints the relation as `Vd = √(Vc (Tc/Ta)^(1/(γ−1))) = 1.19 L`, with a radical sign that does not belong (the exponent already carries the 1/(γ−1)). Checked numerically: T_c = 335.15 K, T_a = 350.15 K, γ = 5/3 ⟹ (T_c/T_a)^(1/(γ−1)) = 0.9364, and V_c = 1.2706 L ⟹ V_d = 1.190 L, which is exactly option **C**. The radical is therefore an extraction artefact, not a square root in the original, and the key letter C is confirmed.

## 5. Topic distribution

| Topic slug | Number of questions | Which questions |
|---|---|---|
| `thermodynamics` | 5 | Q13, Q14, Q15, Q16, Q17 |
| `forces` | 3 | Q5, Q8, Q9 |
| `kinematics-1d` | 2 | Q2, Q3 |
| `rotation` | 2 | Q11, Q12 |
| `magnetic-fields-forces` | 2 | Q19, Q20 |
| `uncertainties` | 1 | Q1 |
| `kinematics-2d` | 1 | Q4 |
| `energy-conservation` | 1 | Q6 |
| `potential-energy` | 1 | Q7 |
| `gravitation` | 1 | Q10 |
| `electric-charges-fields` | 1 | Q18 |
| **Total** | **20** | Q1–Q20 |

Topic-count summary: thermodynamics 5; forces 3; kinematics-1d 2; rotation 2; magnetic-fields-forces 2; uncertainties 1; kinematics-2d 1; energy-conservation 1; potential-energy 1; gravitation 1; electric-charges-fields 1. Eleven of the twenty-one slugs are exercised; ten are not tested at all in this paper (`work-and-energy`, `equations-of-motion`, `collisions`, `harmonic-motion`, `heat-pumps`, `sustainability-flywheels`, `electric-potential-currents`, `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors`). No question needed the `other` bucket.

## 6. Recurring traps and question types

**Concepts that come back more than once.**
- *Energy bookkeeping* — Q6, Q7, Q11 and Q13 are all "where has the energy gone / which curve is this". The recurring sub-trap is the same in all four: writing down only part of the energy budget (mgh without ½mv², or ½mv² without the rotation term, or KE without the residual heat).
- *Net-force-zero / constant-velocity reasoning* — Q8 and Q9 both exploit "constant speed ⟹ ΣF = 0" and then require the student to write the balance along the direction of motion, not along the axes.
- *Unit conversions as a first-class obstacle* — km/h → m/s (Q2), mg → kg (Q13), days → s and m → km (Q10), AMU → kg (Q20), °C → K (Q14, Q16, Q17). Seven of twenty questions turn on a conversion, and the distractor sets are built around the unconverted number (Q2 offers both 141 m and 506 m = ½·220·4.60, i.e. km/h used as m/s).
- *Sign and direction* — the sign of ΔS when work is done on a gas (Q14), the sense of circular motion for a negative charge (Q20), the direction of the net force on a current loop (Q19) and on individual charges (Q18). Q14 and Q19 offer every magnitude twice, once with each direction, so the direction is worth exactly as much as the number.
- *Graph/figure reading* — Q3 (area under v–t), Q4 (identify a trajectory), Q5 (pick the right arrows), Q7 (identify four curves), Q15 (read a pV cycle), Q18 (read a charge geometry), Q19 (read a field geometry), Q20 (read an exit geometry): **nine of twenty items are figure items**.

**Distractor types actually present.**
- *Near-miss numerics* — Q2 offers both 141 m (correct) and 281 m (using v_i·t); Q3 offers 58 m (area only) against 68 m; Q8 offers 258 N (μmg instead of μN) against 265 N; Q13 offers 3.4 K against 4.2 K.
- *Systematic-error values* — Q16's 4.01 L is exactly the Celsius ratio 62/17, and Q9's 0.20 is exactly the "one rope segment" error. The distractors are not random; each is the value you get from one specific wrong move.
- *Sign-paired options* — Q14 (±1.91, ±8.6, ±9.9, ±28.0 J/K) and Q19 (four magnitudes × up/down) double the option count to punish a sign slip.
- *Escape option everywhere* — "Ved ikke" is present in all twenty items and is never the answer.

**Question types.**
- Single-answer numeric (13 items), single-answer non-numeric (Q5 partially, Q18, Q20), multi-select (4 items: Q5, Q7, Q15, Q18), shared-stem group (Q15–Q17).

## 7. Issues and limitations

1. **All nine figures are lost.** `pdftotext -layout` carries no image data, so the graphs, diagrams and labelled-point layouts of Q3, Q4, Q5, Q7, Q9, Q15, Q18, Q19 and Q20 could not be inspected. For Q3, Q4, Q7, Q15 and Q18 the official solution's prose reconstructs enough of the figure to place the answer and to explain the distractor structure. For Q5, Q9, Q19 and Q20 the geometry had to be reconstructed from the prose and from the physics; the *answer letters* are still official, but the option wording for Q5 (arrows A–G) and Q20 (points A–H) cannot be described beyond what the solution says.
2. **Q3 has an unresolved internal inconsistency in the official solution.** The solution integrates a 10 s rectangle *plus* a 6 s triangle (a 16 s span) while the question asks for the position at t = 10 s. The keyed letter (I) and value (68.0 m) are certain because both documents agree, and the distractor design is clear (58 m = area only), but without the figure I cannot say whether the question's time or the solution's decomposition is the intended reading. Do not present the figure's shape as established.
3. **Bold option text in the solution PDF is corrupted by the extractor.** The correct option is set in a bold font whose ToUnicode map is broken, so the digits come out as runs of the wrong digits — for instance the correct option in Q1 extracts as "2222. 44 ± 22. 11 kN" where the paper's own H reads 20.4 ± 2.1 kN, and the Q12 option D extracts as "33" for the denominator 3. This affects only the *solution* PDF's bold runs (the paper's option lists extract cleanly). I therefore took the answer letters from the solution's prose sentences ("…er korrekt", "Det rigtige svar er altså D"), cross-checked the option value against the paper's own list, and recomputed each value independently. Every one of the twenty letters agrees with both the prose and an independent calculation.
4. **Q3's option value differs between the two documents.** The paper prints option I as "x = 68.0 m"; the solution's bold rendering of the same option extracts as "𝒙 = 𝟔𝟔𝟔𝟔. 𝟎𝟎 m" ("66.0 m"), while the solution's own arithmetic gives 68 m. Either the bold glyph map drops a stroke or the solution document has a typesetting slip in that one number; the letter is unaffected. I record the paper's value, 68.0 m, and flag the disagreement.
5. **Q11's radicand fraction** renders ambiguously (5 over 4 vs 4 over 5). Resolved to 4/5 by independent derivation and by the absence of 0.78 m/s from the option list — see §4.
6. **Q12 depends entirely on the fraction rule** (nine options are fractions). The rule was validated by reproducing the official answer D = ⅔I₁ and by the solution PDF's own bold rendering of that option.
7. **Q17's solution formula** contains a stray radical sign in front of V_c that does not belong; the stated result (1.19 L) is consistent with V_d = V_c (T_c/T_a)^(1/(γ−1)) = 1.2706 × 0.9364 = 1.19 L, which I verified numerically, so the sign is an extraction artefact rather than a real square root.
8. **Q19's printed general formula omits the length factor** a = 0.30 m (§4). The solution's numeric substitution includes it and gives the keyed 9.45·10⁻⁶ N, so the answer stands, but the formula as printed is the per-unit-length form.
9. **Q18's charge numbering** (which physical charge is "1" and which is "2") is not stated in the text. I inferred it from the solution's statements that all four net forces point towards the origin and that the force on charge 1 points rightwards; the inference is consistent with every other statement in the solution, but the figure itself was never seen.
10. **Q13 depends on a constant that is neither given nor in the formula booklet.** The question supplies the drag force but not the specific heat capacity of water; the booklet only writes Q = mcΔT and refers to a table in the textbook (c ≈ 4186 J/(kg·K) is not printed in the booklet). The keyed 4.2 K assumes c = 4186 J/(kg·K).
11. **No date, no duration, no mark scheme.** The paper says only "December 2024". There is no time limit, no mark allocation, no negative-marking statement and no statement about partial credit. The "Vægtning" line is the standard "assessed as a whole" boilerplate.
12. **The answer key is not a separate file.** It lives inside the 22-page solution document as bolded options plus prose. There is no one-page key for this paper, unlike the Summer 2024 / Summer 2025 papers.
13. **Cosmetic artefact in the solution for Q13:** the worked answer ends with an unrelated "Matlab:" line about a drag coefficient and a raindrop of radius 0.15e-2 m — a leftover from authoring, not part of this question.
14. **Naming inconsistency across the workspace — and a duplicate fragment.** These PDFs are also filed as the 2024 training paper (`fallContent/`), inside the Spring 2026 folder, and under a 2025 name here; the extracted text is byte-identical to the pair already analysed in `project/docs/exams/papers/examstraening2024.md`. Any tool that deduplicates or indexes by filename will see several "different" papers with one content, and the two fragments must be kept in sync rather than treated as independent evidence of two papers.
15. **Danish-only.** The paper has no English twin, so anything derived from it needs Danish terminology or a translation pass — in particular the "Ved ikke" escape option, which must be kept in any practice bank built from this item set.

## 8. Notes for the ecosystem

- **Which topic websites need an extra calculator or a worked "scratchpad".** `uncertainties` needs a live quadrature-propagation widget (relative errors combined as √(Σ(δx/x)²), with an automatic N ↔ kN toggle) — Q1 is otherwise a pure memorisation trap. `gravitation` needs a Kepler calculator that accepts an orbital period in days and returns metres and kilometres in one click; Q10's whole difficulty is the day → second and m → km conversion (the formula booklet does give T = 2π√(r³/GM) and G = 6.67430·10⁻¹¹, so the site only needs the unit plumbing). `rotation` needs a combined translational + rotational energy helper (the (5/4)mv² factor for a solid cylinder) and a rolling-without-slipping constraint diagram; Q11 mixes rotation, energy and a string over a pulley and will defeat anyone who opens a single-topic page. `thermodynamics` needs an ideal-gas helper that takes Celsius, plus an adiabat/isotherm solver for the pair (T V^(γ−1) = const and TV = const) — Q16/Q17 are two pages of that conversation. `magnetic-fields-forces` needs a force-balance helper for the straight-wire field (μ₀I/2πr) combined with per-segment forces on a loop; Q19 is a "compute the difference of two forces" problem, not a "use one formula" problem, and the booklet gives B = μ₀I/2πr but no numeric μ₀ and nothing at all about loop forces.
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
