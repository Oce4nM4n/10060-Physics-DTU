# Heat Pumps and Refrigerators - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `heat-pumps` |
| **Title** | Heat Pumps and Refrigerators |
| **Notebook directory** | `Thermodynamics` (shared with `thermodynamics`) |
| **Website directory** | `project/web/topics/heat-pumps/` |
| **Priority** | HIGH |
| **Lectures** | **Lecture 5 — "Thermo, Sustainable Theme"** (deck `Slides/Lecture5_Thermo_Sustainable_Theme.pdf`; every slide footer reads `Tuesday 29/09-2026 DTU Physics (PF)`; heat-pump material is slides 9–27). Same lecture also appears as `fallContent/Lecture5_Thermo_Sustainable_Theme_Copy_1.pdf`. **Course note 5 of 12** — `noter-05-varmepumper.html` ("Termodynamik 5 · Varmepumper og kølemaskiner", Efterår 2026). **Repetition** — `E26__13` (slide 33, "Termodynamikkens Anden Lov", heat-pump/refrigerator COP recap). **Exercise set** `Problems_Lecture5_heatpump.pdf` + `Problems_Lecture5.pdf` (with official solutions), slide footers read `Tuesday 01/10-2024` — the sheet is the 2024 edition re-used in 2026. **Lecturer:** the Lecture 5 deck carries no lecturer name; the note is signed `polyfysik@bjarke.com`; the `E26__13` repetition deck credits **Alexander Simon Thrysøe**. |
| **Textbook chapters** | **OpenStax *University Physics* vol. 2, Chapter 4** ("The Second Law of Thermodynamics") — §4.3 *Refrigerators and Heat Pumps* and §4.5 *Carnot Cycle* are the assigned reading; the note states "Pensum er OpenStax University Physics vol. 2, kapitel 1 til 4" (chapters 1–4 are the whole thermodynamics block). The course's own exercise sheets `Problems_Lecture5*.pdf` are OpenStax-derived, as are `Thermodynamics 1..4 Problems/Solutions` (chapter 4 → this topic). Halliday *Fundamentals of Physics* is the spring-half chapter set only (ch. 20 entropy, ch. 22 heat engines) and is not used for this topic's sheets. |
| **Formula-booklet chapter** | Course `FormulaBooklet.pdf` **ch. 10 "Thermodynamics", §10.3 "The second law of thermodynamics"** (contains `e = W/Q_H = 1 − Q_C/Q_H`, `K_R = Q_C/W = Q_C/(Q_H−Q_C)`, `K_P = Q_H/W = Q_H/(Q_H−Q_C)`, and the Carnot formulas `Q_H/Q_C = −T_H/T_C`, `e = 1 − T_C/T_H`). §10.2 (first law) supplies the enthalpy line `H = E_int + pV`. |
| **Block** | Thermal physics |
| **Prerequisites** | `thermodynamics` (first law, entropy, Carnot engine, phase changes), `work-and-energy` (energy bookkeeping, power, efficiency), `equations-of-motion` only for the steady-flow/ideal-gas algebra used in the Carnot derivation. |
| **Leads to** | `sustainability-flywheels` (the gas → power plant → grid → heat pump efficiency chain), `generators-motors` (the work input is electrical shaft work delivered to a compressor). |
| **Source files (read)** | `project/extracted/text/allSlides_noter_05_varmepumper_html.txt` (the 406-line Danish course note — primary source); `project/extracted/text/Slides_Lecture5_Thermo_Sustainable_Theme_pdf.txt` (lecture deck, slides 8–27); `project/extracted/text/allSlides_E25_05b_b_redygtig_termodynamik_10060_alec_pptx.txt` (the **previous year's** week-5 heat-pump lecture, read out of its OOXML — 39 slides, 22 with speaker notes; see the note below); `project/extracted/text/allSlides_E26_13_repetition_10060_alec_pdf.txt` (slide 32–34, second-law recap); `project/extracted/text/Exercises_and_Solutions_Problems_Lecture5_heatpump_pdf.txt` (the sheet without solutions); `project/extracted/text/Exercises_and_Solutions_Problems_Lecture5_pdf.txt` (the sheet **with** official solutions — the numerical authority); `project/extracted/text/Exercises_and_Solutions_Thermodynamics_4_Solutions_Copy_pdf.txt` (OpenStax ch. 4 problems, incl. Problem 30 on a refrigerator); `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt` (§10.2–10.3); `project/extracted/text/allSlides_dex_04b_carnot_html.txt` (Carnot interactive, Vevox 4–6); `project/extracted/text/allSlides_Reading_guide_fall_2026_pdf.txt` (reading guide, Thermodynamics 4 entry); `project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202412_Exam_pdf.txt` + `..._202412_Answers_pdf.txt`; `..._202506_Exam_Copy_pdf.txt` + `..._202506_Answers_pdf.txt`; `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt`; `project/extracted/text/opgave-transcripts/*.md` (all 35 weekly sheets grepped for heat-pump content — none found, see §12); `project/docs/CONVENTIONS.md`, `project/docs/CURRICULUM.md`, `project/docs/opgave-transcription-notes.md`, `project/docs/topics/forces.md` (style reference). |

**The previous year's week-5 heat-pump lecture (E25, PowerPoint).** `allSlides/E25__05b__bæredygtig_termodynamik__10060__alec.pptx` is the course's *Bæredygtig Termodynamik* ("Sustainable Thermodynamics") lecture from the **E25** course run — 39 slides, 22 of them carrying speaker notes, all read out of the deck's OOXML. Its file name says *sustainable*, but its content is the **heat-pump** lecture; the sustainability framing is the bridge from the second law to energy systems. It is the closest thing to the current week-5 lecture that exists in the workspace: the current `E26` series has **no** week-5 deck (`E26__01`–`E26__04` are the four thermodynamics weeks and the series resumes at `E26__06`, gravitation), so this E25 deck is the only week-5 slide material available and is cited as such. What it contributes:

- **Slide 8 (learning objectives, verbatim):** *"Forstå hvordan kølemidlet i en varmepumpe adskiller sig fra en ideal gas / Kende til de overordnede trin i en typisk varmepumpes kredsproces / Definere begrebet enthalpi og analytisk og grafisk forstå relationen mellem enthalpiændringen og varmeudvekslingen for isobare processer / Analysere en varmepumpes ph-diagram for at finde varmepumpens COP og kølemidlets masseflow."* That is the course's own four objectives for this topic, and they confirm the order used here: refrigerant vs. ideal gas → the cycle → enthalpy → p–h diagram → COP and mass flow.
- **Slide 16** lists the four thermodynamic potentials the course names (internal energy, enthalpy, Helmholtz free energy, Gibbs free energy); slides 17–20 introduce **enthalpy** and settle what $\Delta H$ means at constant pressure.
- **Slide 18/19** is the course's own poll of that point, with the results slide showing *"den absorberede varme ved konstant tryk"* (the heat absorbed at constant pressure) at **46.67 %** against 33.33 % for *"ændringen i systemets indre energi"* and 20 % for the Helmholtz answer, and 0 % for the Gibbs answer. This is the course's own assessment of which statement students pick — worth keeping as the misconception this topic has to clear.
- **Slides 12/13** ask where the isotherm behaves unusually on the real-refrigerant diagram (it does not behave like the ideal-gas hyperbola), which is the one place where the p–h diagram departs from the p–V intuition.
- **Slides 23–27, 31** work the COP and the mass flow of a vapour-compression cycle, naming the four processes (adiabatic compression → isothermal condensation → adiabatic expansion → isothermal evaporation) and stressing that only the two isothermal sub-processes exchange heat. **Slide 29/30** is the mass-flow poll (*35.1 g*, *47.6 g*, *118 g*, *181 g*; the results slide marks 50 / 25 / 25 / 0 %). The numeric values are *not* recoverable from the text extraction — the equations on those slides are pictures — so **no number from this deck is used as a worked answer in this brief**; only the structure and the course's own wording are.
- **Slide 22** carries a bare *"Bemærk:"* whose content is a picture, and the Vevox session ID on slides 3, 12, 13, 18, 19 and 29 is a live-session artefact of that lecture, not course content.

Everything above is from the **E25** deck. Where the current E26 deck and this deck differ, the current deck wins; this deck is never cited for exam statistics.

---

## 1. Topic identity and scope

**What the topic is.** A heat pump and a refrigerator are the *same machine* run for different purposes. Lecture 5 of the autumn half (deck: *Thermo, Sustainable Theme*, slides 9–27; note 5 of 12) is the course's single lecture on the subject. It asks one question — *how much heat can you deliver per kilowatt-hour of electricity?* — and answers it in five steps: the two-reservoir energy balance; the coefficient of performance (COP); the Carnot ceiling and the "temperature lift" \(T_h - T_c\); what is physically inside the machine (evaporator, compressor, condenser, expansion valve) and how the vapour–compression cycle shows up on a pressure–enthalpy diagram; and finally the seasonal version (SCOP) and the honest comparison against a gas boiler.

**Why it exists in the course.** The autumn half is built around the second law of thermodynamics (`E26__01`–`E26__04`), and heat pumps are its most visible application: the "sustainable theme" lecture that carries the heat-pump material is the course's bridge from pure theory to energy-system questions. The reading guide (`Reading_guide_fall_2026.pdf`, Thermodynamics 4 entry) says: *"Vi repeterer termodynamik og gennemgår varmepumpen i detaljer. I den forbindelse introduceres konceptet enthalpi."* — the heat pump is the vehicle for introducing **enthalpy**, which is why the p–h diagram is mandatory even though it is not in the textbook. The topic also feeds the sustainability block (`sustainability-flywheels`).

**What the course's own lecture deck says.** Slide 11 ("Basic principles of refrigeration") states the governing idea: *"We must expend work, to pump heat against its spontaneous direction of flow."* Slide 12 derives the reversible limit from \(\Delta S = 0\). Slide 13 ("Heating in the house is the same thing!") makes the deck's central pedagogical point: only the *useful product* differs — \(Q_c\) for a refrigerator, \(Q_h\) for a heat pump. Slide 14 gives the ideal-COP table against outdoor temperature for floor heating (35 °C) and hot running water (55 °C). Slide 23 shows that COP is a ratio of two *horizontal* distances on a log p–h diagram, and slide 24 works the numerical example (COP = 3.8). Slide 26 gives a real machine's data sheet (R410A, 3 kg charge, 4150 m³/h max airflow, −25 °C minimum air temperature, COP ≈ 3.3 at −10 °C outdoor / 35 °C delivery) and slide 27 uses it to attack the textbook's claim that heat pumps do not work in cold climates: *"Any COP > 1 is better than a resistive heater, and we see that COP > 2 all the way down to −18 °C, even if the delivered water is 55 °C."* The note adds the exercise-sheet correction that the gas-boiler comparison must go through the *whole* chain — power plant, grid losses, then the pump.

**What is NOT covered (so the website agent does not drift).**

- **No refrigerant property tables.** All R410a numbers are *read off a diagram*; the brief must never present them as tabulated properties. The note is explicit: *"Aflæs så præcist diagrammet tillader; nogle få kJ/kg i aflæsningsforskel kan ændre den sidste decimal i K."*
- **No vapour-cycle thermodynamics.** The course does not teach the Rankine cycle, entropy tables, or real-gas properties for this topic. The ideal-gas / adiabat algebra belongs to `thermodynamics` and `dex_04b`, and appears here only as a check.
- **No heat-transfer modelling.** Superficial area, U-values, condenser sizing, fan power, heat-exchanger effectiveness — out of scope. The only heat-transfer statement is the latent-heat formula \(Q = mL\) used to explain *why* phase change is used.
- **No building physics.** Heat-loss calculation, thermostat set-points, room temperatures, hydronic vs. air delivery — out of scope. The "house" in the exercises is a heat *sink at a given temperature*.
- **No electrical/compressor modelling.** The compressor is a black box that consumes work \(W\) and raises the pressure; motor efficiency, variable-speed drives, and start-up are not treated.
- **No policy or refrigerant-regulatory content** beyond the note's single footnote that R410a is a strong greenhouse gas and that newer machines use R290 (propane) or CO₂ — the *physics* is identical, only pressures and latent heats change.
- **No district heating, no thermal storage, no heat pumps in refrigeration cycles other than fridge/freezer/AC/dehumidifier** (the deck's slide 17 lists the applications; only their COP arithmetic is in scope).

**Notation used throughout.** \(Q_h\) heat delivered to the hot reservoir, \(Q_c\) heat extracted from the cold reservoir, \(W>0\) work supplied to the machine, all three taken as **positive magnitudes**; \(T_h, T_c\) reservoir temperatures **always in kelvin** in every Carnot formula; \(K_R\) refrigerator coefficient of performance, \(K_P\) heat-pump coefficient of performance (= COP), \(K_C\) the Carnot value of either; \(h_i\) specific enthalpy at state \(i\) in kJ/kg; \(\dot m\) refrigerant mass flow; \(P\) power. The course uses two symbols for the same thing: the textbook writes \(K_R, K_P\), the note writes \(K_{\text{kølemaskine}}, K_{\text{varmepumpe}}\) and uses **COP** on data sheets. **COP is not a percentage and not an efficiency** — this is stated three times in the note and must be stated on the website.

---

## 2. Concepts

### 2.1 (Bridge) Two-reservoir energy balance of a cyclic machine — \(Q_h = Q_c + W\)

**Principle.** A heat pump is a device that takes in work \(W\) and moves heat from a cold reservoir at \(T_c\) to a hot reservoir at \(T_h\). Because the working substance returns to its initial state after every cycle, its internal energy is unchanged over the cycle, so the first law reduces to a pure energy balance (deck slide 33: *"Cyklisk proces med varmeudveksling … \(\Delta E = 0\) så \(W = Q = Q_H + Q_C\)"*). Heat is not "produced": the heat delivered at the hot end is exactly the heat removed at the cold end **plus** the work that was paid in. This is the *only* thing that distinguishes a heat pump from an electric radiator, which delivers \(W\) and nothing else.

**Governing equations.**

$$Q_h = Q_c + W \qquad \text{(FUNDAMENTAL LAW: first law over a closed cycle)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| \(Q_h\) | heat delivered to the hot reservoir per cycle | \(\mathrm{J}\) | \(ML^2T^{-2}\) |
| \(Q_c\) | heat extracted from the cold reservoir per cycle | \(\mathrm{J}\) | \(ML^2T^{-2}\) |
| \(W\) | net work supplied *to* the machine per cycle | \(\mathrm{J}\) | \(ML^2T^{-2}\) |

Dividing by the cycle time gives the same balance in **powers** (W), which is how every heat-pump data sheet is written.

**Assumptions and validity.** The working substance is returned to its initial state each cycle (cyclic process); the reservoirs are large enough that their temperatures do not change during the cycle; there is no other energy store in the machine (no kinetic-energy or potential-energy accumulation over a cycle); \(W>0\) is supplied *to* the machine. The balance itself is a first-law identity and holds for *any* device — reversible or not. What the second law constrains is *how large* \(K\) may be, not whether the balance holds.

**Common misconception.** "The heat pump makes heat." It moves heat; the extra heat delivered at the hot end is the electrical work that ended up as heat.

**Exam note.** December 2025 exam Q14 asks exactly this: *"En varmepumpe tilføres arbejdet \(W>0\), mens den modtager varmen \(Q_C>0\) og afleverer varmen \(Q_H>0\). Hvilke af følgende udsagn kan være korrekte?"* The correct set is **A, C, E, F, G** (\(Q_H>Q_C\); \(Q_H>W\); and \(Q_C\) may be \(>\), \(<\) or \(=W\)). The trap is reading *"kan være korrekte"* ("can be correct") as *"must be correct"*, which wrongly eliminates \(Q_C<W\) and \(Q_C=W\).

---

### 2.2 Coefficient of performance (COP) and the duality \(K_P = K_R + 1\)

**Principle.** The performance of a refrigerator or heat pump is measured by the ratio of the **useful product** to the **price paid** (deck slide 11: *"The coefficient of performance \(K_R\) is the ratio of how much heat we pump out of the cold reservoir to how much work we must pay to do so"*). For a refrigerator the useful product is \(Q_c\); for a heat pump it is \(Q_h\). Both are dimensionless. COP is **not** an efficiency: it can exceed 1, and it does not violate energy conservation, because the extra heat is taken from the environment, not created.

**Governing equations.**

$$K_R = \frac{Q_c}{W} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: cyclic device, } W>0\text{)}$$
$$K_P = \frac{Q_h}{W} = K_R + 1 \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: same)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| \(K_R\) | refrigerator coefficient of performance (COP of a refrigerator) | \(1\) (dimensionless) | \(1\) |
| \(K_P\) | heat-pump coefficient of performance (COP of a heat pump) | \(1\) (dimensionless) | \(1\) |
| \(W\) | work input per cycle (or power input) | \(\mathrm{J}\) or \(\mathrm{W}\) | \(ML^2T^{-2}\) / \(ML^2T^{-3}\) |
| — | electric resistance heater, for comparison | \(1\) | \(1\) |

**Assumptions and validity.** Energies must be consistent: either both numerator and denominator are energies (J, kWh) or both are powers (W, kW). Mixing "10 kW of heat" with "1 kWh of electricity" is a unit error that produces nonsense. \(K>0\) always; \(K_R>0\) and \(K_P>1\) for a real machine (since \(Q_h = Q_c + W > W\)). \(K_P > 1\) is exactly why a heat pump beats a resistive heater; \(K_R\) can be below 1 for a badly designed device and still be legal.

**Common misconception.** "COP 4 means 400 % efficiency." No — COP 4 means **4 units of heat delivered per unit of electricity**, i.e. 3 units come from the outdoor air and 1 unit is the electricity itself. The note's wording: *"COP har ingen enhed og er ikke en virkningsgrad."*

**Exam note.** December 2024 exam Q17 (single answer, key **E**) is a pure duality question: *"If your heat pump has a coefficient of performance \(K_P\) of 4.3, what can you expect the coefficient of performance \(K_R\) to be for your Do-It-Yourself refrigerator?"* Answer \(K_R = 4.3 - 1 = 3.3\). The trap is copying 4.3 across unchanged.

---

### 2.3 The Carnot limit and the temperature lift

**Principle.** The second law caps how much heat can be moved per unit of work. The best possible machine between two reservoirs at \(T_h\) and \(T_c\) is the *reversible* (Carnot) machine, and the cap depends only on the **difference** \(T_h - T_c\), not on the absolute temperatures. The note names this difference the **temperature lift** (*løftet*), a term that appears on real data sheets but not in the textbook. A small lift means a large COP; this is the whole reason heat pumps go with underfloor heating and mild winters.

**Governing equations.**

$$K_{P,C} = \frac{T_h}{T_h - T_c} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: reversible Carnot machine)}$$
$$K_{R,C} = \frac{T_c}{T_h - T_c} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: reversible Carnot machine)}$$
$$\Delta T_{\text{lift}} = T_h - T_c \qquad \text{(MATHEMATICAL IDENTITY / definition)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| \(T_h\) | hot-reservoir temperature (delivery / supply temperature) | \(\mathrm{K}\) | \(\Theta\) |
| \(T_c\) | cold-reservoir temperature (outdoor temperature) | \(\mathrm{K}\) | \(\Theta\) |
| \(\Delta T_{\text{lift}}\) | temperature lift the machine must pump across | \(\mathrm{K}\) | \(\Theta\) |
| \(K_{P,C}, K_{R,C}\) | Carnot (ideal) COP values | \(1\) | \(1\) |

**Assumptions and validity.** **Temperatures must be in kelvin.** The note flags this as the single most frequent error: *"Den hyppigste fejl: celsius i (5.3). Nævneren er den samme i begge enheder, men tælleren skal være i kelvin."* The formula also assumes the machine works directly between the two reservoir temperatures with no extra temperature differences at the heat exchangers. **A real machine must work across a larger lift than the reservoirs do** (the refrigerant must be colder than the outdoor air and hotter than the delivery water), so the Carnot value computed from the reservoir temperatures is an upper bound, never an achievable value. Conversely, the note's Figure 5.1 uses the *supply* temperature as \(T_h\) when comparing a real machine to the Carnot bound, which flatters the real machine slightly.

**Common misconception.** "The Carnot COP is what the machine achieves." It is the ceiling. The note's rule of thumb: *"En god varmepumpe når omkring halvdelen af (5.3), regnet med fremløbstemperaturen som \(T_h\)"* — a good heat pump reaches about **50 %** of the Carnot bound when the delivery temperature is used as \(T_h\). Small appliances do worse: the note's freezer example reaches 28 %.

**Exam note.** December 2024 exam Q13 (single answer, key **G = 51 %**) asks a *ratio-to-Carnot* question: *"A typical freezer cools to −18 °C from room temperature, 23 °C. The freezer uses 60 W and cools at 192 W. How efficient is it compared to a Carnot refrigerator?"* Actual \(K_R = 192/60 = 3.2\); Carnot \(K_{R,C} = 255.15/(296.15-255.15) = 6.22\); ratio \(3.2/6.22 = 0.514 \to 51\%\). The traps are plugging °C into the Carnot formula (negative COP) and quoting the raw COP 3.2 instead of the ratio 0.51.

---
### 2.4 Inside the machine: the vapour-compression cycle

**Principle.** A real heat pump moves heat with a **phase-changing working fluid** (the *refrident*), not with "ideal gas" thermodynamics (deck slide 17: *"ALL these are based on heat pumps – but none work using 'ideal gasses'"*). The fluid runs in a closed pipe through four components (deck slides 18 and 21–22; note §3):

1. **Evaporator** (outdoors). A cold liquid–vapour mixture at low pressure boils at a temperature *below* the outdoor air; the latent heat \(Q = mL\) is taken from the outdoor air. This is \(Q_c\).
2. **Compressor** (the only place electricity is used). Sucks in vapour and compresses it; the vapour becomes hot and the pressure rises. This is where \(W\) enters.
3. **Condenser** (indoors). At high pressure the boiling point is high, so the vapour is first cooled and then condensed to liquid at a temperature *above* the delivery water. The total heat released is \(Q_h\).
4. **Expansion valve** (a throttle). The liquid is let through to low pressure; the pressure drops, part of the liquid flashes to vapour, the rest gets cold. No work, no heat exchange.

**The organising idea: the boiling point follows the pressure.** Raising the pressure raises the boiling temperature, so the compressor can "lift" the working fluid from below the outdoor temperature to above the delivery temperature. The note gives R410a reference points: it boils at **−51 °C at atmospheric pressure, 0 °C at 8 bar and 40 °C at 24 bar**.

**Governing equations.**

$$Q = m L \qquad \text{(FUNDAMENTAL LAW: latent heat of a phase change at constant } T, p\text{)}$$
$$T_{\text{sat}}(p) = \text{monotonically increasing function of } p \qquad \text{(FUNDAMENTAL LAW: phase-boundary property)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| \(m\) | mass of refrigerant phase-changed | \(\mathrm{kg}\) | \(M\) |
| \(L\) | specific latent heat of vaporisation | \(\mathrm{J/kg}\) | \(L^2T^{-2}\) |
| \(p\) | refrigerant pressure | \(\mathrm{Pa}\) | \(ML^{-1}T^{-2}\) |
| \(T_{\text{sat}}\) | saturation (boiling) temperature at pressure \(p\) | \(\mathrm{K}\) | \(\Theta\) |

**Assumptions and validity.** \(Q = mL\) requires a *complete* phase change at (approximately) constant temperature and pressure. The latent heat depends strongly on the fluid and the pressure: the note compares water (2256 kJ/kg) with R410a (about 220 kJ/kg) and explains that water is unusable as a refrigerant near 0 °C because it would need a pressure of about 6 mbar (far too low for a compressor), and that the vapour's huge volume imposes special demands on the machine. Refrigerants are therefore *chosen* so they boil at usable pressures over the required temperature range.

**Common misconception.** "The refrigerant is heated by the compressor." The compressor's work goes into raising the pressure and temperature of the vapour; the *heat* that ends up in the house is mostly latent heat released when the refrigerant condenses. That latent heat was taken from the outdoor air in the first place.

**Exam note.** The course never asks for refrigerant properties. What it asks for is the **energy balance per kilogram** read off a p–h diagram (§2.5) and the resulting mass flow (§4.6). The exam trap is confusing the *useful* flow (evaporator, \(Q_c\)) with the *delivered* flow (condenser, \(Q_h\)); the refrigerant that must circulate is set by \(Q_h\), not by \(Q_c\), because the machine's output is the condenser load.

---

### 2.5 Enthalpy and the pressure–enthalpy (p–h) diagram

**Principle.** Enthalpy is the quantity that makes the energy balance of a *flowing* fluid easy. For a fluid heated at constant pressure with only pressure–volume work, the first law gives \(Q = \Delta E_{\text{int}} + p\Delta V\), and collecting \(E_{\text{int}} + pV\) into \(H\) gives \(Q = \Delta H\). In a heat pump the fluid is flowing, and the pressures at inlet and outlet differ, so the two \(pV\) terms do **not** cancel — but each side's \(pV\) term travels with that side's internal energy into the enthalpy, and what remains is again a difference of \(h\) between inlet and outlet. That is why the p–h diagram is drawn with **enthalpy horizontally** and **pressure vertically on a logarithmic axis**, and why the heat and work of each component are simply **horizontal distances** on it.

**Governing equations.**

$$h = \frac{H}{m} = e_{\text{int}} + p\,v \qquad \text{(DEFINITION / derived state function)}$$
$$Q_c = h_1 - h_4, \qquad W = h_2 - h_1, \qquad Q_h = h_2 - h_3, \qquad h_4 = h_3 \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: steady flow)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| \(H\) | enthalpy of the refrigerant | \(\mathrm{J}\) | \(ML^2T^{-2}\) |
| \(h\) | specific enthalpy | \(\mathrm{J/kg}\) (kJ/kg in the exercises) | \(L^2T^{-2}\) |
| \(e_{\text{int}}\) | specific internal energy | \(\mathrm{J/kg}\) | \(L^2T^{-2}\) |
| \(v\) | specific volume | \(\mathrm{m^3/kg}\) | \(L^3M^{-1}\) |
| \(p\) | pressure | \(\mathrm{Pa}\) | \(ML^{-1}T^{-2}\) |
| \(h_1\) | specific enthalpy after the **evaporator** (saturated vapour) | \(\mathrm{kJ/kg}\) | \(L^2T^{-2}\) |
| \(h_2\) | specific enthalpy after the **compressor** (superheated vapour) | \(\mathrm{kJ/kg}\) | \(L^2T^{-2}\) |
| \(h_3\) | specific enthalpy after the **condenser** (saturated liquid) | \(\mathrm{kJ/kg}\) | \(L^2T^{-2}\) |
| \(h_4\) | specific enthalpy after the **expansion valve** | \(\mathrm{kJ/kg}\) | \(L^2T^{-2}\) |

**Assumptions and validity.** Steady flow; negligible change of kinetic and potential energy of the refrigerant; the evaporator and condenser exchange heat but do no shaft work; the compressor receives shaft work and exchanges no heat; the expansion valve is adiabatic and does no shaft work (**isenthalpic**). The note's explicit clarification for the exercise sheet: *"Opgaveteksten kalder både kompressionen og ekspansionen isentropiske. Den viste løsning bruger imidlændig en drøvleventil … kompressoren er ideelt isentropisk (konstant \(s\)), mens ventilen er isenthalpisk (konstant \(h\)), så \(h_4 = h_3\)."* **Constant enthalpy is neither constant entropy nor constant temperature.** The cycle on the diagram: 4→1 evaporation (horizontal, low pressure), 1→2 compression (steep, constant \(s\), ideal case), 2→3 condensation (horizontal, high pressure), 3→4 throttling (vertical, constant \(h\)). Under the dome the fluid is a liquid–vapour mixture at a temperature locked to the pressure, exactly as water boils at 100 °C at 1 atm.

**Common misconception.** "Expansion is adiabatic, so it is also isentropic." For the *idealised* reversible expansion yes, but the actual throttling valve is **irreversible**: the flash evaporation cools the refrigerant itself without taking heat from the outdoor air, so \(h\) is constant but \(s\) increases. This is precisely why the p–h cycle of a real machine lies **below** the Carnot limit even with a perfect compressor — the note: *"Selv med ideel kompressor ligger K under Carnot, fordi ventilen er irreversibel."*

**Exam note.** The official solution for Exercise-5 Problem 2 reads \(Q_c = (415-265) = 150\ \mathrm{kJ/kg}\), \(W = (465-415) = 50\ \mathrm{kJ/kg}\), \(Q_h = 200\ \mathrm{kJ/kg}\). The lecture deck's own version of the same diagram reads \(W \approx (470-415) = 55\), \(Q_h \approx (260-470) = -210\ \mathrm{kJ/kg}\) and therefore COP = 3.8 — the sign on \(Q_h\) there is because the deck measures heat *into* the fluid. Both conventions give the same physics; the sign convention must be stated in every answer.

---

### 2.6 COP versus SCOP — one operating point versus a whole season

**Principle.** COP is a *point* quantity: it describes one pair of operating conditions (one outdoor temperature, one supply temperature). It therefore cannot answer a homeowner's question, which is about a whole heating season. **SCOP** (seasonal coefficient of performance) is the energy-weighted seasonal figure: total heat delivered over the season divided by total electricity used over the season. Because the periods have different lengths *and* different heat demands, SCOP is **not** the arithmetic mean of the period COPs — it is a mean weighted by each period's electricity consumption.

**Governing equations.**

$$\text{SCOP} = \frac{\sum_i E_{\text{heat},i}}{\sum_i E_{\text{el},i}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: one heating season)}$$
$$E_{\text{heat},i} = P_i t_i, \qquad E_{\text{el},i} = \frac{E_{\text{heat},i}}{K_i} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: constant power within each period)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| SCOP | seasonal coefficient of performance | \(1\) | \(1\) |
| \(P_i\) | heating power delivered in period \(i\) | \(\mathrm{kW}\) | \(ML^2T^{-3}\) |
| \(t_i\) | hours in period \(i\) | \(\mathrm{h}\) | \(T\) |
| \(E_{\text{heat},i}\) | heat delivered in period \(i\) | \(\mathrm{kWh}\) | \(ML^2T^{-2}\) |
| \(E_{\text{el},i}\) | electricity used in period \(i\) | \(\mathrm{kWh}\) | \(ML^2T^{-2}\) |
| \(K_i\) | COP read from the manufacturer's curve for period \(i\) | \(1\) | \(1\) |

**Assumptions and validity.** Constant power and constant COP within each period; the season's periods tile the year without overlap; only space heating is counted (the note's Figure 5.3 explicitly excludes domestic hot water). The manufacturer's SCOP on a data sheet is computed under *standardised* season conditions so that products are comparable; a particular building's measured seasonal value is usually called **SPF** (årsvarmefaktor in Danish) and can differ. For an **ideal Carnot** machine the period COP comes from the Carnot formula; for a **real** machine it must be read from the manufacturer's COP curve (the note is explicit: *"Brug grafen i opgave 3. Carnot-formlen giver en øvre grænse, ikke fabrikantens COP."*).

**Common misconception.** "SCOP is the average of the daily COPs." No. The note's counter-example: 6000 kWh of heat at COP 2 and 6000 kWh at COP 4 give electricity \(3000 + 1500 = 4500\) kWh and SCOP \(=12000/4500 = 2.67\), **not** \((2+4)/2 = 3\). The correct weighted average uses the *electricity* as the weight.

**Exam note.** The official solution for Exercise-5 Problem 3 gives the seasonal accounting as a table (total heat 20 000 kWh, total electricity 5800 kWh, SCOP = 3.44) and the note warns that the two graph readings and the electricity figures are all rounded, so keeping extra digits until the last division matters: *"Bruger du COP = 2,6; 3,6; 4,6 uden at afrunde hver række tidligt, får du SCOP ≈ 3,43. Et svar omkring 3,4 er derfor i overensstemmelse med løsningsarket."*

---

### 2.7 The energy chain: gas → power plant → grid → heat pump versus gas boiler

**Principle.** A heat pump can still be powered by natural gas — through a power plant, then the grid, then the machine. The honest comparison follows one kilowatt-hour of gas along both paths. On the boiler path the gas becomes heat directly (the exercise assumes 100 % efficient). On the heat-pump path the gas becomes electricity (with efficiency \(\eta\)), the grid loses a fraction \(f\), and the heat pump multiplies what arrives by its SCOP. The product \(\eta(1-f)\cdot\text{SCOP}\) is compared with 1.

**Governing equations.**

$$Q_{\text{heat pump}} = \eta\,(1-f)\,\text{SCOP} \quad \text{per unit of gas energy} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\eta_{\text{break-even}} = \frac{1}{(1-f)\,\text{SCOP}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: boiler 100 \% efficient)}$$
$$\eta_{C} = 1 - \frac{T_c}{T_h} \qquad \text{(Carnot limit for the power plant)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| \(\eta\) | power-plant efficiency (gas energy → electricity) | \(1\) | \(1\) |
| \(f\) | grid loss fraction | \(1\) | \(1\) |
| \(\text{SCOP}\) | seasonal COP of the heat pump | \(1\) | \(1\) |
| \(\eta_C\) | Carnot efficiency of the power plant | \(1\) | \(1\) |
| \(T_h, T_c\) | steam and cooling-water temperatures of the plant | \(\mathrm{K}\) | \(\Theta\) |

**Assumptions and validity.** The boiler is taken as 100 % efficient *only in the official Problem 4*; the note's own Exercise 5 uses a 95 %-efficient boiler, which *lowers* the required SCOP to \(0.95/(0.50\times0.94) = 2.02\) (a 100 %-efficient boiler would demand \(1/(0.50\times0.94) = 2.13\)). Grid losses of 5–10 % are typical. The Carnot limit quoted for a plant is **specific to that plant's steam and cooling-water temperatures**, not a universal bound on all gas plants — the note says so twice, and the official solution makes the same point with the corrosion limit on "ultrasupercritical" steam (ca 600 °C), giving \(\eta \approx 1 - 350/870 = 60\%\) and a real efficiency of about 50 %. A power plant **must** reject heat to a colder reservoir to complete a cycle (second law), and that rejected heat is exactly what district heating collects — which is why the note's conclusion is conditional on the assumptions.

**Common misconception.** "A heat pump is always better than a gas boiler." The note's own wording is conditional: *"Konklusionen afhænger af disse antagelser."* The rigorous statement is: the heat-pump path beats the boiler path whenever \(\eta(1-f)\cdot\text{SCOP} > 1\).

**Exam note.** Exercise-5 Problem 4 is exactly this question and its official answer is the break-even efficiency \(\eta = 1/(0.9\times3.5) = 0.32\), with the conclusion that real gas plants (about 50 %) beat that threshold comfortably.

---

## 3. Equation catalogue

| Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|
| \(Q_h, Q_c, W\) | \(Q_h = Q_c + W\) | energy balance of a cyclic machine | J (or W) | \(ML^2T^{-2}\) | closed cycle; working fluid returns to its initial state | §4.1 |
| \(K_R\) | \(K_R = Q_c/W\) | refrigerator COP = useful product ÷ price paid | 1 | 1 | \(W>0\); energies or powers, both consistent | §4.1 |
| \(K_P\) | \(K_P = Q_h/W\) | heat-pump COP | 1 | 1 | same | §4.1 |
| duality | \(K_P = K_R + 1\) | the two COPs of the same machine differ by exactly 1 | 1 | 1 | same machine, same conditions | §4.1 |
| \(K_{P,C}\) | \(K_{P,C} = T_h/(T_h-T_c)\) | Carnot heat-pump COP | 1 | 1 | reversible machine; \(T\) in **kelvin**; reservoir temperatures | §4.2 |
| \(K_{R,C}\) | \(K_{R,C} = T_c/(T_h-T_c)\) | Carnot refrigerator COP | 1 | 1 | same | §4.2 |
| lift | \(\Delta T_{\text{lift}} = T_h - T_c\) | temperature rise the machine must pump across | K | \(\Theta\) | definition | §2.3 |
| \(T_h\) from \(K_P\) | \(T_h = K_P T_c/(K_P-1)\) | highest supply temperature with a given heat-pump COP | K | \(\Theta\) | \(K_P>1\); Carnot-reversible assumption | §4.3 |
| \(T_c\) from \(K_R\) | \(T_c = K_R T_h/(1+K_R)\) | coldest outdoor temperature a given refrigerator COP can serve | K | \(\Theta\) | Carnot-reversible assumption | §4.3 |
| \(T_c\) from \(K_P\) | \(T_c = T_h(K_P-1)/K_P\) | outdoor temperature for a given heat-pump COP | K | \(\Theta\) | Carnot-reversible assumption | §4.3 |
| \(Q_c\) (Carnot) | \(Q_c/Q_h = T_c/T_h\) | reversible heat ratio | 1 | 1 | reversible cycle only | §4.2 |
| \(\eta_C\) | \(\eta_C = 1 - T_c/T_h\) | Carnot efficiency of a heat engine / power plant | 1 | 1 | reversible engine; \(T\) in kelvin | §4.4 |
| \(\eta_{\text{break-even}}\) | \(\eta_{\text{break-even}} = 1/[(1-f)\cdot\text{SCOP}]\) | plant efficiency at which the heat-pump path equals a 100 % boiler | 1 | 1 | boiler 100 % efficient | §4.4 |
| chain | \(Q_{\text{heat pump}} = \eta(1-f)\cdot\text{SCOP}\) | heat delivered per unit of gas energy via the HP path | kWh | \(ML^2T^{-2}\) | assumptions of §2.7 | §4.4 |
| \(h\) | \(h = e_{\text{int}} + pv\) | specific enthalpy | J/kg (kJ/kg) | \(L^2T^{-2}\) | definition; single phase or two-phase with quality | §4.5 |
| cycle balance | \(Q_c = h_1-h_4\) | heat absorbed in the evaporator per kg | kJ/kg | \(L^2T^{-2}\) | steady flow, negligible KE/PE | §4.5 |
| cycle balance | \(W = h_2-h_1\) | compressor work per kg | kJ/kg | \(L^2T^{-2}\) | steady flow; no heat transfer in the compressor | §4.5 |
| cycle balance | \(Q_h = h_2-h_3\) | heat rejected in the condenser per kg | kJ/kg | \(L^2T^{-2}\) | steady flow | §4.5 |
| valve | \(h_4 = h_3\) | throttling is isenthalpic | kJ/kg | \(L^2T^{-2}\) | adiabatic throttle, no shaft work; **not** isentropic | §4.5 |
| \(Q_h = Q_c + W\) (per kg) | \(h_2-h_3 = (h_1-h_4)+(h_2-h_1)\) | the p–h cycle automatically satisfies the first law | kJ/kg | \(L^2T^{-2}\) | identity given \(h_4=h_3\) | §4.5 |
| \(\dot m\) | \(\dot m = P/Q_h\) | refrigerant mass flow needed for a delivered power | kg/s | \(MT^{-1}\) | \(P\) in kJ/s, \(Q_h\) in kJ/kg | §4.6 |
| \(P_{\text{comp}}\) | \(P_{\text{comp}} = \dot m\,W\) | compressor power draw | W | \(ML^2T^{-3}\) | steady flow | §4.6 |
| \(P_{\text{heat}}\) | \(P_{\text{heat}} = \dot m\,Q_h\) | delivered heating power | W | \(ML^2T^{-3}\) | steady flow | §4.6 |
| SCOP | \(\text{SCOP} = \sum_i E_{\text{heat},i}/\sum_i E_{\text{el},i}\) | seasonal COP | 1 | 1 | one season; constant power and COP per period | §4.7 |
| period heat | \(E_{\text{heat},i} = P_i t_i\) | heat delivered in period \(i\) | kWh | \(ML^2T^{-2}\) | constant power in the period | §4.7 |
| period electricity | \(E_{\text{el},i} = E_{\text{heat},i}/K_i\) | electricity used in period \(i\) | kWh | \(ML^2T^{-2}\) | COP from the manufacturer's curve | §4.7 |
| fraction of Carnot | \(K = \varphi\,K_C\) | real-machine model, \(\varphi\) fixed fraction of the bound | 1 | 1 | **model**, not a law; typical \(\varphi \approx 0.45\)–0.5 | §4.8 |
| \(Q\) latent | \(Q = mL\) | heat absorbed/released in a phase change | J | \(ML^2T^{-2}\) | complete phase change at constant \(T,p\) | §2.4 (bridge) |
| \(P_{\text{el}}\) | \(P_{\text{el}} = P_{\text{heat}}/K_P\) | electricity needed for a delivered heating power | W | \(ML^2T^{-3}\) | any machine | §5.1 |
| \(P_{\text{cold}}\) | \(P_{\text{cold}} = P_{\text{heat}} - P_{\text{el}}\) | heat taken from the cold reservoir | W | \(ML^2T^{-3}\) | energy balance | §5.1 |

**Dimensional check (one line).** Every ratio above is dimensionless because numerator and denominator share dimensions (\(ML^2T^{-2}/ML^2T^{-2}\) for energies, \(ML^2T^{-3}/ML^2T^{-3}\) for powers); every Kelvin-only formula carries the unit 1 because a temperature *difference* is the only place a temperature appears; \(\dot m = P/Q_h\) has dimensions \((ML^2T^{-3})/(L^2T^{-2}) = MT^{-1}\) as required for a mass flow.

---

## 4. Derivations

### 4.1 The COP duality \(K_P = K_R + 1\)

**Starting point.** First law over a closed cycle (Fundamental Law, §2.1): \(Q_h = Q_c + W\).

**Mathematical assumptions.** All three quantities are positive magnitudes; the machine operates in a steady cycle.

**Step-by-step algebra.**

1. Divide the energy balance by \(W\) (the price paid), with \(W>0\):
   $$\frac{Q_h}{W} = \frac{Q_c}{W} + \frac{W}{W}$$
2. Identify the left side as the heat-pump COP and the first term on the right as the refrigerator COP:
   $$\frac{Q_h}{W} = \frac{Q_c}{W} + 1$$
3. Read off:
   $$K_P = K_R + 1 \qquad\text{and, equivalently,}\qquad K_R = K_P - 1$$

**Final expression.** \(K_P = K_R + 1\).

**Physical interpretation.** The heat pump gets the whole \(Q_c\) *plus* the work it was given, and the work ends up as heat in the house. The two COPs are the *same machine* seen from the two reservoirs, so their difference is exactly the one unit of work.

**Where it breaks down.** Nowhere — it is an algebraic identity given the first law. It does break down if you mix conventions: if one source defines COP for a refrigerator with the sign convention \(Q_c<0\) (heat *into* the fluid), the "minus one" becomes "plus one". The Danish second-law deck (E26__13, slide 33) uses exactly that signed convention:
$$K_R = \frac{-Q_C}{-Q_H-Q_C},\qquad K_P = \frac{-Q_H}{-Q_H-Q_C},\qquad K_P = K_R+1$$
The course's problem sets and the note use the all-positive convention; the exam questions use all-positive too (\(W>0\), \(Q_C>0\), \(Q_H>0\)). **Always state your sign convention.**

---

### 4.2 The Carnot COP from the entropy balance of a reversible cycle

**Starting point.** Second law, entropy balance over a reversible cycle: \(\Delta S_{\text{rev}} = 0\), i.e. the total entropy change of the machine plus the two reservoirs is zero. This is exactly the argument on deck slide 12.

**Mathematical assumptions.** The cycle is **reversible** (so the machine's own entropy returns to its start and no entropy is generated); heat is exchanged with the hot reservoir at the single temperature \(T_h\) and with the cold reservoir at \(T_c\); the reservoirs are ideal (infinite, constant temperature).

**Step-by-step algebra.**

1. Entropy change of the machine over a reversible cycle is zero: \(\Delta S_{\text{machine}} = 0\).
2. The machine takes heat \(Q_c\) *out of* the cold reservoir, so the cold reservoir's entropy change is \(-Q_c/T_c\).
3. The machine delivers heat \(Q_h\) *to* the hot reservoir, so the hot reservoir's entropy change is \(+Q_h/T_h\).
4. Reversibility means the total entropy change of machine + reservoirs is zero:
   $$0 = \Delta S_{\text{total}} = \Delta S_{\text{machine}} - \frac{Q_c}{T_c} + \frac{Q_h}{T_h} = -\frac{Q_c}{T_c} + \frac{Q_h}{T_h}$$
5. Therefore the heat ratio of a reversible machine is:
   $$\frac{Q_h}{Q_c} = \frac{T_h}{T_c}$$
6. The work is \(W = Q_h - Q_c\), so
   $$K_R = \frac{Q_c}{W} = \frac{Q_c}{Q_h-Q_c} = \frac{1}{Q_h/Q_c - 1} = \frac{1}{T_h/T_c - 1} = \frac{T_c}{T_h-T_c}$$
7. And the heat-pump COP is
   $$K_P = \frac{Q_h}{W} = \frac{Q_h}{Q_h-Q_c} = \frac{1}{1-Q_c/Q_h} = \frac{1}{1-T_c/T_h} = \frac{T_h}{T_h-T_c}$$
8. Consistency check with §4.1:
   $$K_P - K_R = \frac{T_h}{T_h-T_c} - \frac{T_c}{T_h-T_c} = \frac{T_h-T_c}{T_h-T_c} = 1 \quad\checkmark$$

**Final expression.** \(K_{R,C} = T_c/(T_h-T_c)\), \(K_{P,C} = T_h/(T_h-T_c)\), \(Q_h/Q_c = T_h/T_c\).

**Physical interpretation.** Entropy must balance in a reversible process, and entropy is "heat divided by temperature". A machine that moves heat from \(T_c\) to \(T_h\) can only move \(T_h/T_c\) times as much heat as the heat needed to pay for the work. Because the *difference* \(T_h-T_c\) appears in the denominator, a small temperature lift allows a large COP.

**Where it breaks down.** Any irreversibility — compressor friction, throttling, heat transfer across a finite temperature difference — generates entropy, so the machine's own entropy changes over the cycle and step 4 becomes \(\Delta S_{\text{total}}>0\). The real COP is then strictly **less** than the Carnot value. The derivation also assumes the machine sees only two reservoir temperatures; a real machine works between the refrigerant temperatures, which are *wider* apart than the reservoirs, so the Carnot bound computed from reservoir temperatures is an upper bound, not an achievable value.

---

### 4.3 Inverting the Carnot COP — the highest supply temperature and the coldest outdoor day

**Starting point.** \(K_{P,C} = T_h/(T_h-T_c)\) (§4.2).

**Mathematical assumptions.** Carnot-reversible machine; both temperatures in kelvin; \(K_P>1\) for a finite \(T_h\).

**Step-by-step algebra (solving for the supply temperature \(T_h\)).**

1. \(K_{P,C} = \dfrac{T_h}{T_h-T_c}\)
2. Multiply through: \(K_{P,C}(T_h-T_c) = T_h\)
3. Expand: \(K_{P,C}T_h - K_{P,C}T_c = T_h\)
4. Collect the \(T_h\) terms: \(K_{P,C}T_h - T_h = K_{P,C}T_c\)
5. Factor: \(T_h(K_{P,C}-1) = K_{P,C}T_c\)
6. Divide: \(\boxed{T_h = \dfrac{K_{P,C}\,T_c}{K_{P,C}-1}}\)

**The inverse forms** (needed by the exam and by the calculators):

- Solving \(K_{R,C} = T_c/(T_h-T_c)\) for \(T_c\): \(K_{R,C}(T_h-T_c)=T_c \Rightarrow K_{R,C}T_h = T_c(1+K_{R,C}) \Rightarrow \boxed{T_c = \dfrac{K_{R,C}T_h}{1+K_{R,C}}}\)
- Solving \(K_{P,C} = T_h/(T_h-T_c)\) for \(T_c\): \(K_{P,C}T_h - K_{P,C}T_c = T_h \Rightarrow K_{P,C}T_c = T_h(K_{P,C}-1) \Rightarrow \boxed{T_c = \dfrac{T_h(K_{P,C}-1)}{K_{P,C}}}\)

**Worked application (note Exercise 1(b)).** A heat pump uses 2.0 kW and delivers 8.0 kW, so \(K_P = 4.0\); outside it is \(-5\,{}^\circ\mathrm{C} \Rightarrow T_c = 268\ \mathrm{K}\).
$$\frac{T_h}{T_h-268} = 4.0 \;\Rightarrow\; T_h = 4.0T_h - 1072\ \mathrm{K} \;\Rightarrow\; 3.0T_h = 1072\ \mathrm{K} \;\Rightarrow\; T_h = 357.3\ \mathrm{K} = 84.2\,{}^\circ\mathrm{C}$$
A Carnot machine could lift the heat by 89 K and still have \(K_P = 4.0\).

**Physical interpretation.** The lower the outdoor temperature, the higher the delivery temperature must be for the same COP — or, equivalently, for a fixed supply temperature the COP collapses on cold days. This is the quantitative form of "heat pumps want low-temperature delivery".

**Where it breaks down.** The algebra is exact, but the premise (reversible machine) is not: a real machine with COP 4.0 at \(T_c=268\ \mathrm{K}\) **cannot** deliver 35 °C water at all; it can only manage a supply temperature of at most 84 °C in the Carnot limit, and much less in practice. Also, \(T_h\to\infty\) as \(K_P\to 1^+\), so a COP of exactly 1 corresponds to an infinite lift.

---

### 4.4 The gas-to-heat chain and the break-even power-plant efficiency

**Starting point.** The Carnot efficiency of a heat engine, \(\eta_C = 1 - T_c/T_h\), and the definition of SCOP.

**Mathematical assumptions.** One unit of gas energy enters each path; the boiler is 100 % efficient (official Problem 4) unless stated otherwise; the grid loses a fraction \(f\); the power plant is a cyclic heat engine so it must reject heat \(Q_c\) to a colder reservoir.

**Step-by-step algebra.**

*Path A — the gas boiler.* One unit of gas energy becomes one unit of heat in the house:
$$Q_{\text{boiler}} = 1 \quad (\text{per unit of gas energy})$$

*Path B — gas → power plant → grid → heat pump.*
1. The power plant converts a fraction \(\eta\) of the gas energy into electricity: \(E_{\text{el,plant}} = \eta\).
2. The grid loses a fraction \(f\), so the heat pump receives \((1-f)\eta\).
3. The heat pump multiplies this by its seasonal COP: \(Q_{\text{heat pump}} = (1-f)\eta\cdot\text{SCOP}\).
4. Break-even: set the two paths equal:
   $$(1-f)\eta\,\text{SCOP} = 1 \;\Rightarrow\; \boxed{\eta = \frac{1}{(1-f)\,\text{SCOP}}}$$
5. With a boiler of efficiency \(\eta_b\) instead of 1: \((1-f)\eta\,\text{SCOP} = \eta_b \Rightarrow \eta = \dfrac{\eta_b}{(1-f)\,\text{SCOP}}\).

*Why the plant cannot be 100 % efficient.* A cyclic heat engine must give back heat to a colder reservoir, so from step 5 of §4.2, \(Q_c/Q_h = T_c/T_h\), and
$$\eta = \frac{W}{Q_h} = 1-\frac{Q_c}{Q_h} = 1-\frac{T_c}{T_h}$$
A plant with 600 °C steam and 20 °C cooling water has \(\eta_C = 1-293/873 = 0.66\); the official solution uses 870 K / 350 K and quotes \(\eta \approx 1-350/870 = 60\%\), with a real efficiency of about 50 %. The rejected \(Q_c\) is not waste — it is the district-heating supply.

**Worked application (official Problem 4).** \(f = 0.10\), SCOP = 3.5, boiler 100 %:
$$\eta = \frac{1}{0.9\times3.5} = \frac{1}{3.15} = 0.317 \approx 0.32$$
The official answer: **\(\eta = 0.32\)**, i.e. *"heat pumps outperform natural gas stoves as long as power plant efficiency is above 32 % (which is very low)"*.

**Physical interpretation.** Three multiplicative penalties (plant efficiency, grid loss, and the pump's own COP < 1) must still leave a product above 1. The break-even plant efficiency is *very* low, which is the whole point of the comparison.

**Where it breaks down.** The conclusion is entirely conditional on \(\eta\), \(f\), SCOP and the boiler efficiency, all of which are assumptions; the note says so explicitly. It also assumes the gas path and the electricity path deliver *the same* useful heat (same delivery temperature) — a real comparison must also include the fact that a boiler can deliver 80 °C radiator water whereas the heat pump cannot.

---

### 4.5 Steady-flow energy balance for the vapour-compression cycle

**Starting point.** First law for a flowing fluid: \(Q = \Delta E_{\text{int}} + \Delta(pV) + W_{\text{shaft}} + \Delta E_{\text{kin}} + \Delta E_{\text{pot}}\), and the definition of enthalpy \(H = E_{\text{int}} + pV\).

**Mathematical assumptions.** Steady flow; negligible change of kinetic and potential energy of the refrigerant; the evaporator and condenser exchange heat but do no shaft work; the compressor receives shaft work and exchanges no heat; the expansion valve is adiabatic and does no shaft work.

**Step-by-step algebra.**

1. With \(\Delta E_{\text{kin}} = \Delta E_{\text{pot}} = 0\), the steady-flow first law is
   $$Q = \Delta H + W_{\text{shaft}}$$
2. **Evaporator 4→1.** Adiabatic to the outside except for the heat absorbed from the outdoor air; no shaft work:
   $$Q_c = h_1 - h_4$$
3. **Compressor 1→2.** No heat transfer, shaft work \(W\) supplied to the fluid:
   $$0 = (h_2-h_1) - W \;\Rightarrow\; W = h_2 - h_1$$
4. **Condenser 2→3.** Heat rejected to the house, no shaft work:
   $$0 = (h_3-h_2) + Q_h \;\Rightarrow\; Q_h = h_2 - h_3$$
5. **Valve 3→4.** Adiabatic, no shaft work:
   $$0 = h_4 - h_3 \;\Rightarrow\; h_4 = h_3$$
6. **Automatic first-law check.** Substitute steps 2, 3 and 5 into step 4:
   $$h_2-h_3 = (h_1-h_4) + (h_2-h_1) \;\Rightarrow\; h_2-h_3 = h_1-h_3+h_2-h_1 = h_2-h_3 \quad\checkmark$$
   i.e. \(Q_h = Q_c + W\) holds identically, exactly as in §2.1.
7. **COP as a ratio of horizontal distances on the diagram:**
   $$K_P = \frac{Q_h}{W} = \frac{h_2-h_3}{h_2-h_1}, \qquad K_R = \frac{Q_c}{W} = \frac{h_1-h_4}{h_2-h_1}$$
8. Why enthalpy (not internal energy) is the useful quantity: at the inlet the surroundings do work \(p_{\text{in}}v_{\text{in}}\) per kg on the fluid; at the outlet the fluid does work \(p_{\text{out}}v_{\text{out}}\) on the surroundings. These two contributions are generally different, but each is bundled with the internal energy of the *same* state, so the net balance becomes a difference of \(h\) between inlet and outlet. The first law has not been abandoned — it has only been re-grouped.

**Final expression.** \(Q_c = h_1-h_4\), \(W = h_2-h_1\), \(Q_h = h_2-h_3\), \(h_4 = h_3\), all per kg of refrigerant.

**Physical interpretation.** Every heat and every work in the machine is a *horizontal* distance on the p–h diagram, and the cycle closes automatically.

**Where it breaks down.** If the refrigerant's velocity or height changes appreciably, add \(\Delta E_{\text{kin}}\) and \(\Delta E_{\text{pot}}\) to steps 2–5. If the compressor is not ideal, step 3 becomes \(W = h_2-h_1\) with point 2 displaced to the right (same pressure, higher enthalpy), and the COP drops. If the valve were a reversible adiabatic expander instead of a throttle, the process would be *isentropic* (constant \(s\)) and \(h_4 < h_3\), which would *increase* the COP — the note makes this point: *"kompressoren er ideelt isentropisk (konstant \(s\)), mens ventilen er isenthalpisk (konstant \(h\))"*.

---

### 4.6 Refrigerant mass flow and compressor power

**Starting point.** The delivered heating power is the product of mass flow and the specific heat rejected in the condenser.

**Mathematical assumptions.** Steady flow; constant mass flow around the loop.

**Step-by-step algebra.**

1. In one second, a mass \(\dot m\) (kg/s) passes through the condenser and rejects \(Q_h\) (kJ/kg) each kilogram:
   $$P_{\text{heat}} = \dot m\,Q_h \qquad [(\mathrm{kg/s})(\mathrm{kJ/kg}) = \mathrm{kJ/s} = \mathrm{kW}]$$
2. Solve for the mass flow:
   $$\dot m = \frac{P_{\text{heat}}}{Q_h}$$
3. The compressor handles the same mass and needs \(W\) (kJ/kg) per kilogram:
   $$P_{\text{comp}} = \dot m\,W$$
4. Substitute step 2 into step 3:
   $$P_{\text{comp}} = \frac{P_{\text{heat}}\,W}{Q_h} = \frac{P_{\text{heat}}}{Q_h/W} = \frac{P_{\text{heat}}}{K_P}$$
   which is the familiar \(P_{\text{el}} = P_{\text{heat}}/K_P\).
5. Unit conversion to g/s: \(\dot m\ [\mathrm{g/s}] = 1000\,\dot m\ [\mathrm{kg/s}]\).

**Worked application (note Exercise 3(c)).** \(h_1 = 405\), \(h_2 = 450\), \(h_3 = 250\ \mathrm{kJ/kg}\):
$$Q_c = 405-250 = 155,\quad W = 450-405 = 45,\quad Q_h = 450-250 = 200\ \mathrm{kJ/kg}$$
$$\dot m = \frac{8.0\ \mathrm{kJ/s}}{200\ \mathrm{kJ/kg}} = 0.040\ \mathrm{kg/s} = 40\ \mathrm{g/s}$$
$$P_{\text{comp}} = 0.040\ \mathrm{kg/s}\times45\ \mathrm{kJ/kg} = 1.8\ \mathrm{kW}$$
Check: \(8.0/1.8 = 4.4 = K_P\) ✓.

**Physical interpretation.** The COP is a property of the *process*, not of the machine size: changing the mass flow scales the delivered power and the compressor power by the same factor and leaves the COP unchanged. The note states it: *"Effektfaktoren afhænger ikke af, hvor meget kølemiddel der løber rundt; det gør kun størrelsen af maskinen."*

**Where it breaks down.** At part load the machine's actual COP differs from the rating point; at very low mass flow the compressor efficiency drops and the machine cycles on and off, which the seasonal model of §4.7 does not capture.

---

### 4.7 SCOP as an electricity-weighted mean of COP

**Starting point.** The definition \(\text{SCOP} = \sum_i E_{\text{heat},i}/\sum_i E_{\text{el},i}\) with \(E_{\text{heat},i} = P_i t_i\) and \(E_{\text{el},i} = E_{\text{heat},i}/K_i\).

**Mathematical assumptions.** Constant power and COP within each period; periods tile the season.

**Step-by-step algebra.**

1. Total heat over the season:
   $$E_{\text{heat,total}} = \sum_i P_i t_i$$
2. Total electricity over the season:
   $$E_{\text{el,total}} = \sum_i \frac{E_{\text{heat},i}}{K_i} = \sum_i \frac{P_i t_i}{K_i}$$
3. SCOP:
   $$\text{SCOP} = \frac{\sum_i P_i t_i}{\sum_i P_i t_i / K_i}$$
4. Divide numerator and denominator by \(E_{\text{el,total}}\):
   $$\text{SCOP} = \frac{\sum_i \left(\dfrac{E_{\text{el},i}}{E_{\text{el,total}}}\right)\dfrac{E_{\text{heat},i}}{E_{\text{el},i}}}{\sum_i \dfrac{E_{\text{el},i}}{E_{\text{el,total}}}} = \sum_i w_i K_i, \qquad w_i = \frac{E_{\text{el},i}}{E_{\text{el,total}}}$$
   So SCOP **is** a weighted arithmetic mean of the period COPs — but the weights are the **electricity shares**, not the hours and not the heat shares.
5. Counter-example (note §5): 6000 kWh of heat at \(K=2\) and 6000 kWh at \(K=4\):
   $$E_{\text{el}} = \frac{6000}{2}+\frac{6000}{4} = 3000+1500 = 4500\ \mathrm{kWh},\qquad \text{SCOP} = \frac{12000}{4500} = 2.67$$
   whereas the plain mean is \((2+4)/2 = 3\). The weights are \(3000/4500 = 2/3\) and \(1500/4500 = 1/3\), giving \(\tfrac23\cdot2 + \tfrac13\cdot4 = 1.333+1.333 = 2.67\) ✓.

**Final expression.** \(\text{SCOP} = \sum_i w_i K_i\) with \(w_i = E_{\text{el},i}/\sum_j E_{\text{el},j}\).

**Physical interpretation.** A cold period with a low COP is short but *expensive*: it dominates the electricity bill even though it delivers little heat. That is exactly why the note's Figure 5.3 shows the SCOP sitting **below** the arithmetic mean when the cold period is short, and why the arithmetic mean can also come out **above** SCOP (note Exercise 4(c): SCOP 3.4 vs mean 3.25) when the high-COP period carries most of the heat.

**Where it breaks down.** It breaks if the periods are not representative (e.g. a single cold snap not captured by three bins), if the power varies within a period, or if the COP curve is read too coarsely. It also says nothing about *standby* losses or warm-up.

---

### 4.8 The fraction-of-Carnot model and the cold-day comparison

**Starting point.** The Carnot bound \(K_C = T_h/(T_h-T_c)\) (§4.2) together with the empirical observation that a real machine reaches a roughly fixed fraction of it.

**Mathematical assumptions.** The model \(K = \varphi K_C\) with a *constant* \(\varphi\) for a given machine and supply temperature. This is a **model of the note's figures**, explicitly labelled *"Illustrativ model, ikke en fabrikantkurve"*.

**Step-by-step algebra.**

1. Mild day: \(T_c = 5+273 = 278\ \mathrm{K}\), \(T_h = 35+273 = 308\ \mathrm{K}\), \(\varphi = 0.45\):
   $$K_C = \frac{308}{308-278} = \frac{308}{30} = 10.3, \qquad K = 0.45\times10.3 = 4.6$$
   $$W = \frac{P_{\text{heat}}}{K} = \frac{4.0}{4.6} = 0.87\ \mathrm{kW}$$
2. Cold day: \(T_c = -10+273 = 263\ \mathrm{K}\), \(T_h = 45+273 = 318\ \mathrm{K}\):
   $$K_C = \frac{318}{318-263} = \frac{318}{55} = 5.8, \qquad K = 0.45\times5.8 = 2.6$$
   $$W = \frac{7.0}{2.6} = 2.7\ \mathrm{kW}$$
3. Ratios: power \(2.7/0.87 = 3.1\) times larger; heat demand \(7.0/4.0 = 1.75\) times larger.
4. Counterfactual (same cold day, but the supply temperature left at 35 °C): lift \(= 308-263 = 45\ \mathrm{K}\), so \(K_C = 308/45 = 6.8\), \(K = 0.45\times6.8 = 3.1\), and \(W = 7.0/3.1 = 2.3\ \mathrm{kW}\) — about **15 % less** than with the 45 °C supply.

**Final expression.** \(K = \varphi\,\dfrac{T_h}{T_h-T_c}\), \(\varphi \approx 0.45\)–0.5 typical.

**Physical interpretation.** Both the *bigger heat demand* and the *lower COP* push the electricity bill the same way, so cold days cost roughly the cube of the severity rather than linearly. And the supply temperature is a lever the owner controls: a weather-compensated controller that keeps the flow temperature low is worth real money.

**Where it breaks down.** \(\varphi\) is not constant in reality: it falls as the lift grows (the note's Figure 5.3 uses 45 % for the season model and Figure 5.1 uses 50 %), and real machines have defrost cycles, fan power and off-state losses. The model is a *pedagogical* device for the note's figures, not a data-sheet substitute — which is why Exercise-5 Problem 3 insists on reading the manufacturer's curve instead of using Carnot.

---

## 5. Problem categories

Nine distinct types were found across the two course exercise sheets, the course note's six worked exercises, the OpenStax thermodynamics problem set, and the December 2024 / June 2025 / December 2025 exam papers.

### 5.1 Carnot heat pump between two given temperatures

**Recognition.** The statement contains the words *ideal*, *Carnot*, or *reversible* and gives two temperatures \(T_c, T_h\). Asked for: the COP, the work needed for a given delivered heat, the heat extracted from the cold reservoir. **Nothing about a diagram.**

**Method.** Equation (5.3) of the note: \(K_{P,C} = T_h/(T_h-T_c)\). Then \(W = Q_h/K\) and \(Q_c = Q_h - W\). Fully analytic; no diagram needed. The 10 kW in the problem is the **heat delivered to the house**, not the electricity.

**Solution steps (official Exercise-5 Problem 1, \(T_c = 263\ \mathrm{K}\), \(T_h = 308\ \mathrm{K}\)).**
1. Convert to kelvin (already given): \(T_c = 263\ \mathrm{K}\), \(T_h = 308\ \mathrm{K}\); lift \(= 45\ \mathrm{K}\).
2. \(K_{P,C} = 308/(308-263) = 308/45 = 6.84 \approx \mathbf{6.8}\) (official answer: 6.8).
3. Work for 10 kW delivered: \(W = Q_h/K = 10\ \mathrm{kW}/6.8 = \mathbf{1.47\ \mathrm{kW}}\) (official answer).
4. Heat extracted: \(Q_c = Q_h - W = 10 - 1.47 = \mathbf{8.53\ \mathrm{kW}}\) (official answer).
5. Sanity: 8.53 + 1.47 = 10.00 ✓; and 3/4 of the heat comes from the cold reservoir.

**Verification.** Dimensionless COP ✓. Limiting case: if \(T_c \to T_h\), the lift \(\to 0\), the COP \(\to \infty\) and \(W \to 0\) — a machine with no temperature difference to overcome. Plausibility: an *ideal* machine with a 45 K lift at COP 6.8 is far above any real machine (real: ~3–4), which is the expected order-of-magnitude gap.

**Common mistakes.** Using °C (gives a nonsense negative or wrong value); treating the 10 kW as the electrical input; forgetting that \(Q_c\) is the *complement*, not \(Q_h/W\).

**Exam link.** December 2024 Q13 is the same method with a *real* machine compared against the Carnot value (ratio-to-Carnot). June 2025 Q19 uses the same Carnot formulas for a device given \(T_h = 500\ \mathrm{K}\), \(T_c = 300\ \mathrm{K}\).

---

### 5.2 Reading a p–h diagram: per-kilogram energies, COP and refrigerant flow

**Recognition.** The statement mentions a refrigerant (R410a), gives two temperatures, says the machine runs on 1 kg of working medium, and refers to "the figure" — a **log p–h diagram** with the saturation dome, isotherms and isentropes. Asked for: COP, heat per cycle, grams of refrigerant per second.

**Method.** Read \(h_1\) (saturated vapour, right leg of the dome), \(h_2\) (after the compressor, out in the vapour region on the constant-\(s\) line), \(h_3\) (saturated liquid, left leg) and set \(h_4 = h_3\) (isenthalpic valve). Then \(Q_c = h_1-h_4\), \(W = h_2-h_1\), \(Q_h = h_2-h_3\), \(K = Q_h/W\), and \(\dot m = P/Q_h\) in kg/s. Reading, not computing: the numbers come off the diagram.

**Solution steps (official Exercise-5 Problem 2, \(T_c = 253\ \mathrm{K}\), \(T_h = 313\ \mathrm{K}\)).**
1. From the diagram: \(h_1 = 415\), \(h_2 = 465\), \(h_3 = 265\ \mathrm{kJ/kg}\) (official solution).
2. \(Q_c = h_1 - h_4 = 415 - 265 = \mathbf{150\ \mathrm{kJ/kg}}\).
3. \(W = h_2 - h_1 = 465 - 415 = \mathbf{50\ \mathrm{kJ/kg}}\).
4. \(Q_h = Q_c + W = \mathbf{200\ \mathrm{kJ/kg}}\) (equivalently \(h_2-h_3 = 465-265 = 200\) ✓).
5. \(K = Q_h/W = 200/50 = \mathbf{4.0}\) from the rounded values; the official sheet reports **3.9** (it was computed from unrounded diagram readings). The note flags exactly this: *"Hvis dine tal afviger lidt fra det gamle løsningsark i opgave 2 giver de viste, afrundede tal 200/50 = 4,0. Løsningsarkets 3,9 kan ikke fås fra netop de afrundede tal."* Both are acceptable; the official answer is **3.9**.
6. Mass flow for 10 kW: \(\dot m = 10\ \mathrm{kJ/s}/200\ \mathrm{kJ/kg} = 0.050\ \mathrm{kg/s} = \mathbf{50\ \mathrm{g/s}}\) (official answer). The note insists the unit is **g/s**, not just g.

**Verification.** First-law check \(Q_c+W = Q_h\): \(150+50 = 200\) ✓. Plausibility: 50 g/s ≈ 3 kg/min, a realistic circulation rate for a 10 kW machine (deck slide 26 lists a 3 kg charge). Carnot comparison: with this problem's boiling and condensing temperatures (253 K and 313 K) the limit is \(K_{P,C} = 313/(313-253) = 5.22\), so a COP of 4.0 is about 77 % of Carnot — high for a real machine but consistent with the note's statement that the diagram's compressor is drawn *ideal* (isentropic); the throttle is what pulls the cycle below the Carnot bound.

**Common mistakes.** Using the condenser load \(Q_c\) instead of \(Q_h\) in the mass-flow formula; taking \(h_4\) from the saturated-vapour line instead of enforcing \(h_4 = h_3\); treating the valve as isentropic (the note's explicit correction); reporting "50 g" instead of "50 g/s".

**Exam link.** Not directly in an exam paper, but it is the centrepiece of Exercise-5 Problem 2 and is the model for the note's Exercises 3 and 4.

---

### 5.3 SCOP from a table of heating periods and a COP curve

**Recognition.** A table with one row per outside-temperature band, giving \(T_h\), \(T_c\), heating power, hours per year, plus a COP-versus-outdoor-temperature graph with one curve per supply temperature. Asked for: the SCOP of a year.

**Method.** Period by period: heat \(= P\times t\) (kWh), electricity \(= \text{heat}/\text{COP}\) (with the COP *read off the graph* for that row's \(T_c\) and \(T_h\)). Then SCOP = sum of heats ÷ sum of electricity. Keep extra digits until the last division.

**Solution steps (official Exercise-5 Problem 3).**
1. Row 1 (\(T<0\ {}^\circ\mathrm{C}\), \(T_h = 55\ {}^\circ\mathrm{C}\), \(T_c = -3\ {}^\circ\mathrm{C}\), \(P = 6\ \mathrm{kW}\), 1000 h): heat \(= 6\times1000 = 6000\ \mathrm{kWh}\); COP from the graph \(= 2.6\); electricity \(= 6000/2.6 \approx \mathbf{2300\ \mathrm{kWh}}\).
2. Row 2 (\(5<T<0\), \(T_h = 45\), \(T_c = 2\), \(P = 4\ \mathrm{kW}\), 2000 h): heat \(= 4\times2000 = 8000\ \mathrm{kWh}\); COP \(= 3.6\); electricity \(= 8000/3.6 \approx \mathbf{2200\ \mathrm{kWh}}\).
3. Row 3 (\(10<T<5\), \(T_h = 35\), \(T_c = 7\), \(P = 2\ \mathrm{kW}\), 3000 h): heat \(= 2\times3000 = 6000\ \mathrm{kWh}\); COP \(= 4.6\); electricity \(= 6000/4.6 \approx \mathbf{1300\ \mathrm{kWh}}\).
4. Totals: heat \(= 6000+8000+6000 = \mathbf{20000\ \mathrm{kWh}}\); electricity \(\approx 2300+2200+1300 = \mathbf{5800\ \mathrm{kWh}}\).
5. \(\text{SCOP} = 20000/5800 = \mathbf{3.44}\) (official answer). The note confirms: using COP = 2.6, 3.6, 4.6 without early rounding gives SCOP ≈ 3.43, so "about 3.4" is consistent with the official sheet.

**Verification.** Arithmetic mean of the three COPs would be (2.6+3.6+4.6)/3 = 3.60, which is **not** the answer — the correct SCOP is lower because the cold period eats electricity (weighted mean with weights 2300, 2200, 1300: (2300·2.6+2200·3.6+1300·4.6)/5800 = (5980+7920+5980)/5800 = 19880/5800 = 3.43 ✓). Also check the total hours 1000+2000+3000 = 6000 h — the note's model season.

**Common mistakes.** Averaging the COPs; reading the COP at the wrong \(T_c\) (the note: *"Find \(T_c\) på grafens vandrette akse, og gå op til kurven for rækken's \(T_h\)"*); forgetting to convert kW·h into kWh; forgetting that the last two bands are \(0<T<5\) and \(5<T<10\ \mathrm{C}\) (the note: *"Tabellen har også to omvendte ulighedstegn"*).

**Exam link.** The December 2025 exam's *type* (energy balance over a season with a COP) does not appear, but the exam-tested **energy-accounting** discipline is the same; the December 2025 Q10 uses a COP to convert a power into a heat rate and then into a time.

---

### 5.4 Heat pump versus gas boiler: break-even power-plant efficiency

**Recognition.** The statement asks which of two heating routes is better, and supplies the SCOP, the grid-loss fraction and the boiler efficiency. Sometimes it also asks to "look up" a typical power-plant efficiency and to explain the Carnot limit.

**Method.** Compare the heat delivered per unit of gas energy on the two paths (§4.4). Solve for the plant efficiency at which they are equal, then compare with a real value.

**Solution steps (official Exercise-5 Problem 4, SCOP = 3.5, grid loss 10 %, boiler 100 %).**
1. Boiler path: 1 unit of gas → 1 unit of heat.
2. Heat-pump path: 1 unit of gas → \(\eta\) units of electricity → \(0.9\eta\) at the consumer → \(3.5\times0.9\eta\) units of heat.
3. Break-even: \(3.5\times0.9\eta = 1 \Rightarrow \eta = 1/(0.9\times3.5) = \mathbf{0.32}\) (official answer).
4. Part (2), typical efficiency: the official answer cites Fraunhofer ISE (2015) and says the real efficiency is about **50 %**; the Carnot limit for a plant with ca 600 °C steam and cooling water is \(\eta \approx 1 - 350/870 = 60\%\), so a real plant at 50 % is about 83 % of its Carnot bound.
5. Part (3), why no plant approaches 100 %: a thermal power plant is a heat engine, so the Carnot limit applies; "ultrasupercritical" steam is limited to about 600 °C by steel corrosion, and the plant must dump \(Q_c\) into cooling water (or district heating).

**Verification.** \(0.32 < 0.5\), so the heat-pump path wins for any realistic plant — consistent with the official conclusion *"heat pumps are always better than natural gas stoves"* under these assumptions. Dimensional check: all factors dimensionless ✓. Cross-check with the note's variant (Example 5): \(\eta = 0.55\), tab = 8 %, SCOP 3.4 → \(0.55\times0.92\times3.4 = 1.72\) kWh heat per kWh gas, i.e. \(1/1.72 = 0.58\) kWh gas per kWh heat, **42 % less gas**.

**Common mistakes.** Comparing the heat pump against the *electricity price* rather than the gas energy; forgetting the grid loss; comparing with a boiler of efficiency 1 when the real one is 0.95 (the note's Exercise 5 uses a 95 %-efficient boiler, which *lowers* the required SCOP to \(0.95/(0.50\times0.94) = 2.02\), where a 100 %-efficient boiler would demand \(1/(0.50\times0.94) = 2.13\) — a less efficient boiler is easier to beat); treating the plant's Carnot limit as a universal bound on all gas plants.

**Exam link.** Exercise-5 Problem 4 (no direct exam item found; the closest exam relatives are the *efficiency-versus-Carnot* questions of December 2024 Q13 and June 2025 Q19).

---

### 5.5 Efficiency of a real machine measured against the Carnot limit

**Recognition.** A real device is described (power in W, cooling or heating rate in W, two reservoir temperatures in °C) and the question asks "how efficient is it compared to a Carnot refrigerator?" — i.e. the **ratio** of the actual COP to the Carnot COP, expressed as a percentage.

**Method.** Compute the actual COP from the given power and cooling rate, compute the Carnot COP from the two temperatures *in kelvin*, and divide.

**Solution steps (December 2024 exam Q13, key **G = 51 %**).**
1. Actual COP: \(K_R = Q_c/W = 192\ \mathrm{W}/60\ \mathrm{W} = 3.20\).
2. Temperatures in kelvin: \(T_c = -18 + 273.15 = 255.15\ \mathrm{K}\), \(T_h = 23 + 273.15 = 296.15\ \mathrm{K}\); lift \(= 41.00\ \mathrm{K}\).
3. Carnot COP: \(K_{R,C} = 255.15/41.00 = 6.223\).
4. Ratio: \(3.20/6.223 = 0.514 \Rightarrow \mathbf{51\ \%}\), option **G** (official key: G).

**Verification.** The ratio must lie in (0, 1] — 0.51 does. The note's rule of thumb for *good heat pumps* is about 50 % of Carnot, so a small domestic freezer at 51 % is consistent. Note the sign asymmetry: the note's freezer example (note Exercise 2) gets 28 % because small compressors are cheap and lossy.

**Common mistakes.** Plugging °C into the Carnot formula (gives a negative number); quoting the raw COP 3.2 instead of the ratio 0.51; using the wrong reservoir (comparing with a Carnot *heat pump* when the device is a *refrigerator*); forgetting that the "cooling rate" is \(Q_c\), not \(Q_h\).

**Exam link.** December 2024 exam Q13 (single answer, key G). This is the canonical "ratio to Carnot" question type.

---

### 5.6 COP duality between a heat pump and a refrigerator

**Recognition.** A single answer question giving \(K_P\) (or \(K_R\)) and asking for the other coefficient of performance of the same machine. Almost trivial, but the distractor options are the raw numbers.

**Method.** \(K_R = K_P - 1\) or \(K_P = K_R + 1\) (§4.1).

**Solution steps (December 2024 exam Q17, key **E**).**
1. Given \(K_P = 4.3\).
2. \(K_R = K_P - 1 = 4.3 - 1 = 3.3\).
3. Answer **E) \(K_R = 3.3\)** (official key: E).

**Verification.** \(K_R < K_P\) always, so options A (4.3), D (5.3) and H (4.0) are immediately excluded on magnitude alone. The full option list is A 4.3, B 3.5, C 2.0, D 5.3, E 3.3, F 1.3, G 2.3, H 4.0 — every option except E is either the given number or a wrong offset (B, C, F, G are \(K_P\) minus 0.8, 2.3, 3.0 and 2.0). The answer must also satisfy \(K_R < K_P\) and, for a real machine, \(K_P > 1\).

**Common mistakes.** Copying \(K_P\) across unchanged; adding 1 instead of subtracting; forgetting which machine has the larger COP.

**Exam link.** December 2024 exam Q17 (single answer, key E). Also underlies the note's warning that the *same* appliance run backwards as an air conditioner has \(K_R = K_P - 1\) (note Example 1: 3.0 → 2.0).

---

### 5.7 Using a refrigerator COP to convert a power into a process rate (freezing a body)

**Recognition.** A refrigerator (or freezer) is given a power and a COP; a body of known mass, specific heat and latent heat must be brought to a state change; the question asks for a **time**.

**Method.** (i) The useful cooling rate is \(Q_c = K_R\times P\). (ii) The heat that must be removed is the sensible heat to the transition temperature plus the latent heat. (iii) \(t = Q/P_{\text{el}}\) or equivalently \(t = Q/(K_R P)\).

**Solution steps (December 2025 exam Q10; **no official key** — the answer is derived and is option **C) 18.6 min**).**
1. Cooling rate: \(Q_c = K_R P = 2.50 \times 150\ \mathrm{W} = 375\ \mathrm{W} = 0.375\ \mathrm{kW}\).
2. Heat to remove from 1.00 kg of water, \(T = 20.0\,{}^\circ\mathrm{C} \to 0\,{}^\circ\mathrm{C} \to\) frozen:
   - sensible: \(Q_{\text{sens}} = mc\Delta T = 1.00\ \mathrm{kg}\times4.186\ \mathrm{kJ/(kg\cdot K)}\times20.0\ \mathrm{K} = 83.72\ \mathrm{kJ}\)
   - latent: \(Q_{\text{lat}} = mL_f = 1.00\ \mathrm{kg}\times334\ \mathrm{kJ/kg} = 334\ \mathrm{kJ}\)
   - total \(Q = 417.72\ \mathrm{kJ}\).
3. Time: \(t = Q/Q_c = 417.72\ \mathrm{kJ}/0.375\ \mathrm{kW} = 1113.9\ \mathrm{s} = \mathbf{18.6\ \mathrm{min}}\).
   Equivalently, work needed \(= 417.72/2.50 = 167.09\ \mathrm{kJ}\), and \(t = 167.09\ \mathrm{kJ}/0.150\ \mathrm{kW} = 1113.9\ \mathrm{s}\).
4. Cross-check against the options: A) 14.8 min = latent only (334/0.375 = 890.7 s = 14.8 min); H) 3.7 min = sensible only (83.72/0.375 = 223.3 s = 3.7 min); G) 46.4 min = forgetting to divide by the COP (417.72/0.150 = 2784.8 s = 46.4 min). The three classic near-misses are all present as distractors.

**Verification.** Dimensional check: kJ ÷ kW = s ✓. Plausibility: freezing 1 L of water takes ~19 min with a 150 W freezer — realistic. The distractor analysis confirms the intended decomposition.

**Common mistakes.** Omitting the sensible heat (the option-A trap); omitting the latent heat (option-H trap); dividing by the *electrical* power instead of the cooling rate (option-G trap); forgetting to include the cooling of the water from 20 °C down to 0 °C before freezing.

**Exam link.** December 2025 exam Q10 (single answer; no answer key exists for this paper, so the value 18.6 min / option C was derived and cross-checked against the distractor structure).

---

### 5.8 Which relations between \(Q_C\), \(Q_H\) and \(W\) can hold

**Recognition.** A multiple-answer question that *states* the three quantities are positive and asks which inequalities can be true. No numbers at all.

**Method.** Start from \(Q_H = Q_C + W\) with \(Q_C>0\), \(Q_H>0\), \(W>0\) and check each option for *existence* (can it be true?), not for necessity.

**Solution steps (December 2025 exam Q14; derived answer **A, C, E, F, G**).**
1. \(Q_H = Q_C + W\) with \(Q_C>0\) ⇒ \(Q_H > Q_C\). So **A true**, B false.
2. \(Q_H = Q_C + W > W\) since \(Q_C>0\). So **C true**, D false.
3. \(Q_H = W\) would force \(Q_C = 0\), contradicting \(Q_C>0\). So I false.
4. \(Q_C = Q_H\) would force \(W = 0\), contradicting \(W>0\). So H false.
5. \(Q_C + Q_H = W\) is impossible: the left side is positive and \(Q_H > W\) already. So J false.
6. \(Q_C\) versus \(W\): from \(Q_C = Q_H - W\), and since \(Q_H>0\) can be any size, \(Q_C\) may exceed, equal or fall below \(W\). Equivalently \(K_R = Q_C/W = K_P - 1\) can be \(>1\), \(=1\) or \(<1\). So **E, F and G are all possible**.

**Verification.** Construct explicit examples: \(Q_C = 30\), \(W = 20\), \(Q_H = 50\) (E: \(Q_C>W\)); \(Q_C = 20\), \(W = 20\), \(Q_H = 40\) (G: \(Q_C = W\)); \(Q_C = 10\), \(W = 20\), \(Q_H = 30\) (F: \(Q_C<W\)). All satisfy the stated signs.

**Common mistakes.** Reading *"kan være korrekte"* ("can be correct") as *"must be correct"*, which wrongly eliminates E, F and G. Forgetting that the second law bounds the COP from above but places **no lower bound** on it, so \(K_R<1\) is not forbidden.

**Exam link.** December 2025 exam Q14 (multiple answer; no key for this paper, the set A, C, E, F, G was derived from \(Q_H=Q_C+W\) with all three positive).

---

### 5.9 Identifying a heat engine versus a refrigerator from a cycle diagram

**Recognition.** A p–V or p–h diagram of a closed cycle, with options "the device is a heat engine" / "the device is a refrigerator" and sign conventions for \(W\) and \(Q\) on each leg.

**Method.** The cycle's sense of traversal decides the sign of the net work. A **clockwise** cycle in a p–V diagram does net work *on* the surroundings (heat engine). A **counter-clockwise** cycle consumes net work (refrigerator / heat pump). Only the net work differs between the two; the heat and work on each individual leg are identical, and the state-function changes are identical.

**Solution steps (June 2025 exam Q16 and December 2025 exam Q15 option G/H).**
1. Over a complete cycle the internal energy returns to its start: \(\Delta E = 0\) — but that does **not** make \(Q\) and \(W\) zero; \(Q_{\text{tot}} = W_{\text{tot}} \ne 0\).
2. The net work is the signed area enclosed by the cycle. In the June 2025 Q16 figure the cycle is traversed in the direction that makes the enclosed area negative for work done *by* the gas, i.e. the gas is compressed overall and the device consumes work ⇒ it is a **refrigerator** (option B, which the official key confirms: *"Question 16: B,C,F,H,I"*).
3. The same argument decides December 2025 Q15 options G and H: exactly one of "could be used in a refrigerator" / "could be used in a heat engine" is correct, depending on the sense of the drawn cycle; the internal-energy answer (A) is correct in both cases.

**Verification.** \(\oint dE = 0\) for a cycle; \(\oint \delta Q = \oint \delta W\); the sign of the enclosed area fixes which device it is. The exam-analysis file for December 2025 records the same conclusion.

**Common mistakes.** Believing that \(\Delta E = 0\) over a cycle makes \(Q = 0\) and \(W = 0\) as well (only the *state function* returns to its start; the cycle still encloses an area). Reading the p–V diagram's sense wrong. Forgetting that a heat engine and a refrigerator are the *same* cycle run in opposite directions.

**Exam link.** June 2025 exam Q16 (key B,C,F,H,I) and December 2025 exam Q15 (options G/H). These sit formally in `thermodynamics` but the engine/refrigerator distinction is the reason the topic exists.

---

## 6. Common misconceptions and traps

1. **"A heat pump produces heat / is 300 % efficient."** Wrong: the machine *moves* heat; \(Q_H = Q_C + W\). The heat beyond \(W\) is taken from the outdoor air. COP is a ratio of heat to work, not an efficiency, and it is not bounded by 1 (the note repeats *"COP har ingen enhed og er ikke en virkningsgrad"*). The correct statement: **COP = useful heat delivered per unit of electricity; the extra heat comes from the environment.**

2. **"You can plug °C into the Carnot formula."** Wrong: \(K_C = T_h/(T_h-T_c)\) needs absolute temperatures. With −18 °C and 23 °C you get a nonsense negative denominator. The correct statement: **the numerator of the Carnot COP must be in kelvin; the denominator (a temperature *difference*) may be written in °C or K.**

3. **"The Carnot COP is what the machine achieves."** Wrong: Carnot is an upper bound that requires a reversible machine. The note's rule of thumb is that a good heat pump reaches about **half** of the Carnot value (measured against the *supply* temperature), and a small freezer only ~28 %. The correct statement: **Carnot gives the ceiling; the fraction-of-Carnot \(\varphi\) is a model of how far a real machine falls short.**

4. **"A heat pump and a refrigerator have different COPs."** Wrong: they are the same machine with different useful products, so \(K_P = K_R + 1\) exactly (December 2024 Q17: \(K_P = 4.3 \Rightarrow K_R = 3.3\)). The correct statement: **the heat pump's COP is always exactly one greater than the refrigerator's COP of the same machine.**

5. **"The 10 kW in the problem is the power the machine consumes."** Wrong: it is the *heat delivered to the house*. The correct statement: **the electrical input is \(P_{\text{el}} = P_{\text{heat}}/K_P\); in Exercise-5 Problem 1 that is 10 kW/6.8 = 1.47 kW.**

6. **"The refrigerant is heated by the compressor."** Wrong: the compressor raises the pressure and temperature of the vapour; the heat that reaches the house is mostly the **latent heat released on condensation**, and that latent heat was taken from the outdoor air in the evaporator. The correct statement: **a heat pump mostly "recycles" cold outdoor air, and the compressor's job is to make the boiling point high enough to condense above the delivery temperature.**

7. **"The expansion valve is adiabatic, so it is also isentropic."** Wrong: the throttle is *irreversible*. It is isenthalpic (\(h_4 = h_3\)) but not isentropic and not isothermal. The correct statement: **the flash evaporation in the valve cools the refrigerant itself without taking heat from outside — which is exactly why the real p–h cycle lies below the Carnot limit even with a perfect compressor.**

8. **"SCOP is the average of the seasonal COPs."** Wrong: SCOP is a *ratio of sums*, and the correct weighted mean uses **electricity shares** as weights (note counter-example: SCOP = 2.67, not 3). The correct statement: **compute the seasonal heat and the seasonal electricity separately, then divide; never average the COPs.**

9. **"A heat pump is always better than a gas boiler."** Too strong: the correct statement is conditional — **the heat-pump path wins whenever \(\eta(1-f)\cdot\text{SCOP} > 1\)**, and the note itself says *"Konklusionen afhænger af disse antagelser."* It also requires the heat pump to deliver at a temperature the house can use.

10. **"A power plant could be 100 % efficient if we just made it bigger/better."** Wrong: a cyclic heat engine must reject heat to a colder reservoir, so the Carnot limit applies (for 600 °C steam and cooling water it is ~0.66; with the official sheet's 870 K / 350 K it is ~0.60). The correct statement: **a thermal plant's efficiency is capped by \(1 - T_c/T_h\), and the rejected heat is not waste — it is the district-heating supply.**

11. **"The COP of a machine depends on how big it is."** Wrong: the COP is a property of the *process*; changing the mass flow scales the delivered power and the compressor power together and leaves the COP unchanged (note Exercise 3: *"Effektfaktoren afhænger ikke af, hvor meget kølemiddel der løber rundt"*). The correct statement: **size sets the power; the cycle sets the COP.**

12. **"If the freezer's COP is 3.2 it is 320 % efficient."** Wrong on two counts: COP is not a percentage, and 3.2 is not comparable to Carnot. The correct statement: **the meaningful figure is the ratio to the Carnot bound, which for December 2024 Q13 is 3.2/6.22 = 51 %.**

13. **"More heat in the house means a bigger COP."** Wrong: if you add heat by adding electricity you *lower* the COP. The correct statement: **the heat that raises the COP is the one taken from the cold reservoir (\(Q_C\)); the electricity you add raises \(Q_H\) but lowers \(K_P = Q_H/W\).**

14. **"The heat removed from the cold reservoir is \(Q_H - W\)."** Wrong (sign slip): it is \(Q_C = Q_H - W\), and the *delivered* heat is \(Q_H = Q_C + W\). The correct statement: **the cold side is the complement of the hot side; get the label right before substituting.**

---

## 7. Calculator specifications

Five calculators. All implement `Phys.calculator(spec)` exactly as in `CONVENTIONS.md` §6: `solve(v)` validates first and returns `{error: "..."}` for bad input, otherwise `{result, steps, method, warning}`. **Every numeric field carries a stated range; the validation is repeated inside `solve()` because the headless harness bypasses the browser's `min`/`max` attributes.** The first field of each calculator is `pHeat` (7.1), `tOutC` (7.2), `h1` (7.3), `p1` (7.4) and `scop` (7.5) — all of them strictly positive except `tOutC`, whose legal range is −60 … 60 °C, so the harness probe value `-123456789` must be rejected by the range check for **every** calculator (a temperature of −123 456 789 °C is physically impossible). The negative-sign probe therefore always produces an `error` object rather than a plausible-looking result.

### 7.1 `heat-pump-cop-balance`

| Item | Value |
|---|---|
| **Title** | Heat-pump energy balance and COP |
| **Governing equation** | \(Q_h = Q_c + W\); \(K_P = Q_h/W\); \(K_R = Q_c/W = K_P - 1\) |
| **Solves for** | Any one of \(Q_h, Q_c, W\) (energies or powers), given the other two; and both COPs |

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `pHeat` | Heat delivered to the hot reservoir | kW | 10 | 0.1 | 0 … 5000 (must be ≥ 0; > 0 for a COP) |
| `pElec` | Electrical power input | kW | 2 | 0.1 | 0 … 5000 (≥ 0; > 0 for a COP) |
| `unknown` | Quantity to solve for | — | `pCold` | — | one of `pCold`, `copHeat`, `copFridge` |

**Solve algorithm.**
1. If `pElec <= 0` return `{error: "Electrical power input must be greater than zero to define a COP."}`; if `pHeat < 0` return `{error: "Heat delivered cannot be negative."}`; if `pElec > pHeat` return `{error: "The heat pump cannot deliver less heat than the electricity it consumes — check the inputs (Q_h must exceed W)."}`.
2. `pCold = pHeat - pElec`.
3. `copHeat = pHeat / pElec`; `copFridge = pCold / pElec = copHeat - 1`.
4. If `unknown === 'pCold'` return `pCold`; `'copHeat'` → `copHeat`; `'copFridge'` → `copFridge`.
5. Return the chosen result plus all four derived quantities in `steps`.

**Intermediate steps displayed.** (i) energy balance \(Q_h = Q_c + W\) written out with the numbers; (ii) \(Q_c = Q_h - W\) with the substitution; (iii) \(K_P = Q_h/W\) with the substitution; (iv) \(K_R = K_P - 1\); (v) the split of the delivered heat into "from the environment" and "from the electricity" as percentages.

**Method explanation.** "First law over a complete cycle: the working fluid returns to its initial state, so the internal energy change is zero and the heat delivered equals the heat removed plus the work supplied. The COP is the useful product divided by the price paid. Note that COP is not a percentage and may exceed 1."

**Verification (built into `steps`).** Dimensional check: kW/kW = dimensionless ✓. Limiting case: if `pElec` equals `pHeat`, then `pCold = 0` and `copFridge = 0` (a machine that moves no heat at all); if `pElec → 0`, `copHeat → ∞` and `pCold → pHeat`. Independent re-check: `copHeat - copFridge` must equal 1.

**Worked test case.** `pHeat = 7.5`, `pElec = 2.5`, `unknown = 'copFridge'` → \(Q_c = 5.0\ \mathrm{kW}\), \(K_P = 3.0\), \(K_R = 2.0\) (note Example 1: the machine delivers 7.5 kW, draws 2.5 kW, so two thirds of the heat in the house comes from the outdoor air). Second test: `pHeat = 8.0`, `pElec = 2.0` → \(Q_c = 6.0\ \mathrm{kW}\), \(K_P = 4.0\), \(K_R = 3.0\) (note Exercise 1(a)). Third test with the official sheet's numbers: `pHeat = 10`, `pElec = 1.47` (Carnot machine, \(K_P = 6.8\)) → \(Q_c = 8.53\ \mathrm{kW}\), \(K_P = 6.80\), \(K_R = 5.80\) (official Exercise-5 Problem 1).

---

### 7.2 `heat-pump-carnot-limit`

| Item | Value |
|---|---|
| **Title** | Carnot limit, temperature lift and the COP of a real machine |
| **Governing equation** | \(K_{P,C} = T_h/(T_h-T_c)\), \(K_{R,C} = T_c/(T_h-T_c)\), \(\Delta T_{\text{lift}} = T_h - T_c\), \(K = \varphi K_C\) |
| **Solves for** | Carnot COP for either device; the maximum supply temperature \(T_h\) for a given \(K_P\); the coldest outdoor temperature \(T_c\) for a given \(K_P\); the fraction of Carnot reached by a real machine |

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `tOutC` | Outdoor (cold-reservoir) temperature | °C | 0 | 0.5 | −60 … 60 |
| `tSupplyC` | Supply / hot-reservoir temperature | °C | 35 | 0.5 | 5 … 95 |
| `mode` | Device | — | `heatPump` | — | `heatPump` \| `fridge` |
| `realCop` | Actual COP of the real machine | — | 4.0 | 0.1 | 0.1 … 50 (only used for the fraction-of-Carnot output) |

**Solve algorithm.**
1. Convert: `tH = tSupplyC + 273.15`, `tC = tOutC + 273.15`. If `tH <= tC` return `{error: "The supply temperature must be higher than the outdoor temperature — there is no temperature lift to work against."}`.
2. `lift = tH - tC`.
3. `copCarnotHeat = tH / lift`; `copCarnotFridge = tC / lift`.
4. `fraction = realCop / copCarnotHeat` (and `/ copCarnotFridge` in fridge mode); if `fraction > 1.0001` return a `warning`: *"The stated COP exceeds the Carnot limit for these two temperatures — a real machine cannot do this."* (do not error out; the calculation is still meaningful for the "what would be needed" reading).
5. Additional outputs: the maximum supply temperature for the given `realCop`: `tHmax = realCop * tC / (realCop - 1)` (guard `realCop > 1`, else error *"A heat-pump COP of 1 or less corresponds to an infinite temperature lift."`); and the coldest outdoor temperature that the given supply temperature can serve at `realCop`: `tColdest = tH * (realCop - 1) / realCop`.
6. Return the Carnot COP of the selected device as the primary result, with the rest in `steps`.

**Intermediate steps displayed.** (i) the two kelvin conversions, shown explicitly; (ii) the lift; (iii) the Carnot formula with the numbers substituted; (iv) the fraction of Carnot as a percentage; (v) the derived \(T_{h,\max}\) and \(T_{c,\min}\); (vi) the equivalent degrees-Celsius versions of those derived temperatures.

**Method explanation.** "The Carnot machine is the reversible machine between two reservoirs; it is the ceiling for the COP. The formulas depend only on the temperature *lift* \(T_h-T_c\), which is why low-temperature delivery and mild winters suit heat pumps. All temperatures entering the formulas are absolute (kelvin)."

**Verification.** Limiting case: `tSupplyC` → `tOutC` (lift → 0) makes the COP diverge — flag this rather than print ∞. Dimensional check: a temperature ratio is dimensionless ✓. Independent check: `copCarnotHeat - copCarnotFridge = 1` exactly (within rounding).

**Worked test case.** `tOutC = -10`, `tSupplyC = 35`, `mode = heatPump`, `realCop = 4.0` → \(T_h = 308.15\), \(T_c = 263.15\), lift \(= 45.00\ \mathrm{K}\), \(K_{P,C} = 308.15/45.00 = 6.85\) (deck slide 14 gives 6.8 at −10 °C for 35 °C delivery ✓), fraction of Carnot \(= 4.0/6.85 = 58.4\%\), and \(T_{h,\max} = 4.0\times263.15/3.0 = 350.9\ \mathrm{K} = 77.7\,{}^\circ\mathrm{C}\) — i.e. with COP 4.0 on a −10 °C day the machine cannot deliver above about 78 °C.

---

### 7.3 `heat-pump-ph-diagram`

| Item | Value |
|---|---|
| **Title** | p–h diagram: per-kilogram energies, COP and refrigerant flow |
| **Governing equation** | \(Q_c = h_1-h_4\), \(W = h_2-h_1\), \(Q_h = h_2-h_3\), \(h_4 = h_3\); \(K_P = Q_h/W\); \(\dot m = P/Q_h\) |
| **Solves for** | Per-kg \(Q_c, W, Q_h\), both COPs, refrigerant mass flow in kg/s and g/s, compressor power, and the fraction of the Carnot limit |

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `h1` | Specific enthalpy after the evaporator (saturated vapour) | kJ/kg | 415 | 1 | 50 … 600 |
| `h2` | Specific enthalpy after the compressor | kJ/kg | 465 | 1 | 50 … 800 |
| `h3` | Specific enthalpy after the condenser (saturated liquid) | kJ/kg | 265 | 1 | 20 … 600 |
| `pHeat` | Heat delivered to the house | kW | 10 | 0.5 | 0.1 … 5000 |
| `tEvapC` | Evaporator temperature | °C | −20 | 1 | −60 … 40 |
| `tCondC` | Condenser temperature | °C | 40 | 1 | 0 … 90 |

**Solve algorithm.**
1. `h4 = h3` (isenthalpic valve). If `h1 <= h3` return `{error: "h1 must exceed h3: the refrigerant must absorb heat in the evaporator."}`; if `h2 <= h1` return `{error: "h2 must exceed h1: the compressor must supply work to the refrigerant."}`.
2. `qCold = h1 - h4`; `wComp = h2 - h1`; `qHot = h2 - h3`.
3. Check `qCold + wComp - qHot` ≈ 0 and surface a `warning` if the tolerance is exceeded (it should never be, given `h4 = h3`).
4. `copHeat = qHot / wComp`; `copFridge = qCold / wComp`.
5. `massFlow = pHeat / qHot` (kg/s, with pHeat in kW = kJ/s and qHot in kJ/kg); `massFlowGs = 1000 * massFlow`.
6. `pComp = massFlow * wComp` (kW).
7. Carnot check with `tH = tCondC + 273.15`, `tC = tEvapC + 273.15`: `copCarnot = tH / (tH - tC)`; `fraction = copHeat / copCarnot`; warn if `fraction > 1`.
8. Return the refrigerant mass flow as the primary result (that is what the exercise asks for), with everything else in `steps`.

**Intermediate steps displayed.** The four state enthalpies with their labels (1 after evaporator, 2 after compressor, 3 after condenser, 4 after valve); each of \(Q_c, W, Q_h\) with its subtraction written out; the first-law check \(Q_c+W=Q_h\) with the numbers; both COPs; the mass-flow division with units; the compressor power; the Carnot limit and the fraction of it.

**Method explanation.** "On a pressure–enthalpy diagram the horizontal distance between two states is an energy per kilogram. Evaporation (4→1) and condensation (2→3) are horizontal lines at constant pressure (isotherms); compression (1→2) follows a constant-entropy line; the expansion valve (3→4) is vertical because throttling is isenthalpic, so \(h_4 = h_3\). The refrigerant that must circulate is set by the condenser load \(Q_h\), because the machine's output is the heat rejected in the condenser."

**Verification.** First-law identity ✓. Dimensional check: kW ÷ (kJ/kg) = kg/s ✓. Limiting case: if `h2` is increased (a less efficient compressor), \(W\) grows, the COP falls and the compressor power rises — the COP is independent of mass flow. Independent re-check: `pHeat / pComp` must equal `copHeat`.

**Worked test case.** `h1 = 415`, `h2 = 465`, `h3 = 265`, `pHeat = 10`, `tEvapC = -20`, `tCondC = 40` → \(Q_c = 150\), \(W = 50\), \(Q_h = 200\ \mathrm{kJ/kg}\); \(K_P = 4.0\) (official sheet reports 3.9 from unrounded readings — see §12); \(K_R = 3.0\); \(\dot m = 10/200 = 0.050\ \mathrm{kg/s} = 50\ \mathrm{g/s}\) (official answer: 50 g/s); \(P_{\text{comp}} = 0.050\times50 = 2.5\ \mathrm{kW}\); Carnot limit \(313.15/(313.15-253.15) = 5.22\), fraction \(4.0/5.22 = 77\%\).

---

### 7.4 `heat-pump-scop-season`

| Item | Value |
|---|---|
| **Title** | SCOP for a heating season |
| **Governing equation** | \(\text{SCOP} = \dfrac{\sum_i E_{\text{heat},i}}{\sum_i E_{\text{el},i}}\), \(E_{\text{heat},i}=P_i t_i\), \(E_{\text{el},i}=E_{\text{heat},i}/K_i\) |
| **Solves for** | Seasonal heat, seasonal electricity, SCOP, and the arithmetic mean of the COPs (for comparison) |

**Input fields.** The calculator takes **three periods** (the course's table always has three bands) plus a Carnot/fraction option:

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `p1` | Heating power, period 1 (coldest) | kW | 6 | 0.1 | 0.1 … 500 |
| `h1` | Hours in period 1 per year | h | 1000 | 10 | 1 … 8760 |
| `c1` | COP in period 1 | — | 2.6 | 0.1 | 0.1 … 30 |
| `p2` | Heating power, period 2 | kW | 4 | 0.1 | 0.1 … 500 |
| `h2` | Hours in period 2 per year | h | 2000 | 10 | 1 … 8760 |
| `c2` | COP in period 2 | — | 3.6 | 0.1 | 0.1 … 30 |
| `p3` | Heating power, period 3 (mildest) | kW | 2 | 0.1 | 0.1 … 500 |
| `h3` | Hours in period 3 per year | h | 3000 | 10 | 1 … 8760 |
| `c3` | COP in period 3 | — | 4.6 | 0.1 | 0.1 … 30 |

**Solve algorithm.**
1. Validate every power, hour count and COP as above; also require `h1 + h2 + h3 <= 8760` (a year has 8760 h) and return `{error: "The three periods together exceed 8760 hours in a year."}` if not.
2. For each period: `heat_i = p_i * h_i` (kWh); `elec_i = heat_i / c_i` (kWh).
3. `heatTotal = Σ heat_i`; `elecTotal = Σ elec_i`; `scop = heatTotal / elecTotal`.
4. `meanCop = (c1+c2+c3)/3` — reported only as a *contrast*, with the warning *"The arithmetic mean of the COPs is NOT the SCOP: SCOP is a ratio of sums (equivalently an electricity-weighted mean)."* whenever `|scop - meanCop| / meanCop > 0.005`.
5. Also report the electricity share of each period, which is the correct weight.

**Intermediate steps displayed.** A per-period table (heat, COP, electricity, electricity share); the two totals; the SCOP division; the arithmetic mean for contrast; the limiting statement "if the electricity shares were equal, SCOP would equal the arithmetic mean".

**Method explanation.** "SCOP is the seasonal energy balance: total heat delivered divided by total electricity used. Compute each period's heat as power × hours, its electricity as heat ÷ COP, then sum both columns and divide. The COPs come from the manufacturer's curve; the Carnot formula gives only an upper bound and must not be substituted."

**Verification.** Dimensional check: kW·h = kWh ✓; the ratio is dimensionless. Limiting case: all three COPs equal ⇒ SCOP equals that value exactly. Independent re-check: SCOP must lie between the minimum and maximum COP ✓ (it does in every case), whereas the arithmetic mean does not have to.

**Worked test case.** The defaults above reproduce the official Exercise-5 Problem 3 solution: heat \(6000 + 8000 + 6000 = 20000\ \mathrm{kWh}\); electricity \(2308 + 2222 + 1304 = 5834\ \mathrm{kWh}\) (the official sheet rounds to 2300, 2200, 1300 giving 5800 kWh); SCOP \(= 20000/5834 = \mathbf{3.43}\), consistent with the official **3.44** and with the note's statement *"Et svar omkring 3,4 er derfor i overensstemmelse med løsningsarket."* The arithmetic mean would be 3.60 — visibly different, which is the point.

---

### 7.5 `heat-pump-gas-comparison`

| Item | Value |
|---|---|
| **Title** | Heat pump versus gas boiler: break-even efficiency and gas saved |
| **Governing equation** | \(Q_{\text{heat pump}} = \eta(1-f)\cdot\text{SCOP}\); \(\eta_{\text{break-even}} = \eta_b/[(1-f)\cdot\text{SCOP}]\) |
| **Solves for** | Break-even power-plant efficiency, heat delivered per kWh of gas, gas saved per kWh of heat, and the minimum SCOP for the heat-pump path to win |

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `scop` | Seasonal COP of the heat pump | — | 3.5 | 0.1 | 0.1 … 30 |
| `gridLoss` | Grid loss fraction | — | 0.10 | 0.01 | 0 … 0.95 |
| `plantEff` | Power-plant efficiency | — | 0.50 | 0.01 | 0.01 … 1 |
| `boilerEff` | Gas-boiler efficiency | — | 1.00 | 0.01 | 0.01 … 1 |
| `plantThC` | Plant steam temperature (for the Carnot limit) | °C | 600 | 5 | 100 … 900 |
| `plantTcC` | Plant cooling-water temperature | °C | 20 | 5 | 0 … 100 |

**Solve algorithm.**
1. Validate: `scop > 0`, `0 <= gridLoss < 1`, `0 < plantEff <= 1`, `0 < boilerEff <= 1`; each violation returns `{error: "..."}` with a specific message.
2. `heatPerKwhGas = plantEff * (1 - gridLoss) * scop` (kWh of heat delivered per kWh of gas).
3. `etaBreakEven = boilerEff / ((1 - gridLoss) * scop)`.
4. `minScopForWin = boilerEff / (plantEff * (1 - gridLoss))`.
5. `gasPerKwhHeat_HP = 1 / heatPerKwhGas`; `gasPerKwhHeat_boiler = 1 / boilerEff`; `saving = 1 - gasPerKwhHeat_HP / gasPerKwhHeat_boiler`.
6. Carnot limit of the plant: `etaCarnot = 1 - (plantTcC + 273.15) / (plantThC + 273.15)`; `plantFraction = plantEff / etaCarnot`; warn if `plantFraction > 1`.
7. Return `heatPerKwhGas` as the primary result; include the break-even efficiency and the saving.

**Intermediate steps displayed.** The chain written out as energy bars: gas → \( \eta \) electricity → \(\times(1-f)\) at the consumer → \(\times\text{SCOP}\) heat; the comparison with the boiler path; the break-even algebra \(\eta = \eta_b/[(1-f)\text{SCOP}]\); the minimum SCOP; the gas-per-kWh-heat numbers; the Carnot limit of the plant and the plant's fraction of it.

**Method explanation.** "Follow one kilowatt-hour of gas along both paths. On the boiler path the gas becomes heat directly. On the heat-pump path the gas becomes electricity in a thermal power plant (which is itself a heat engine and therefore Carnot-limited), the grid loses a fraction on the way, and the heat pump multiplies what arrives by its seasonal COP. The heat-pump path is better whenever the product exceeds the boiler's efficiency."

**Verification.** Limiting case: `scop = 1` (the heat pump degenerates to an electric radiator) ⇒ `heatPerKwhGas = plantEff*(1-gridLoss) < boilerEff` for any realistic plant, so the boiler wins — the calculation correctly says the heat pump is pointless. Another limit: `gridLoss = 0` and `plantEff = 1` ⇒ the heat-pump path delivers exactly SCOP times the boiler path. Independent re-check: `etaBreakEven * (1-gridLoss) * scop` must equal `boilerEff` exactly.

**Worked test case.** Defaults (SCOP 3.5, 10 % loss, plant 50 %, boiler 100 %): break-even \(\eta = 1/(0.9\times3.5) = \mathbf{0.32}\) (official Problem 4 answer ✓); heat per kWh gas \(= 0.5\times0.9\times3.5 = 1.575\) kWh; gas per kWh heat \(= 1/1.575 = 0.635\) kWh, i.e. **36.5 % less gas** than the boiler's 1.0; minimum SCOP for the heat-pump path to win at \(\eta = 0.50\) is \(1/(0.5\times0.9) = 2.22\). Second test (note Example 5): SCOP 3.4, \(\eta = 0.55\), 8 % loss ⇒ \(0.55\times0.92\times3.4 = 1.72\) kWh heat per kWh gas and 42 % less gas ✓ (the note's figure).

---

## 8. Simulation specifications

Three `Phys.canvasStage` simulations. Each must render on a `<canvas height="360">` inside `.sim-canvas-wrap`, draw its own legend, expose `.sim-controls` sliders/inputs and a live `.sim-readout`, and animate with `Phys.animate` where motion helps (the p–h cycle). All plots must carry axis labels with units.

### 8.1 `heat-pump-cop-vs-lift`

**Purpose.** Show *why* a heat pump likes a small temperature lift, and let the student see the electricity bill of a cold day. This is the note's Figure 5.1 turned into an interactive model.

**Governing equations.**

$$K_{P,C} = \frac{T_h}{T_h - T_c}, \qquad K = \varphi\,K_{P,C}, \qquad P_{\text{el}} = \frac{P_{\text{heat}}}{K}, \qquad P_{\text{cold}} = P_{\text{heat}} - P_{\text{el}}$$

**Model assumptions.** (i) The real machine is modelled as a fixed fraction \(\varphi\) of the Carnot bound, with the *supply* temperature used as \(T_h\) — exactly the note's stated convention. (ii) The Carnot bound itself uses the *reservoir* temperatures, so the real curve is deliberately below the bound for the stated reason (larger real lift + irreversibilities). (iii) Heating power is prescribed, not solved; (iv) the model is illustrative, **not** a manufacturer curve — the note labels its own figure *"Illustrativ model, ikke en fabrikantkurve"*.

**Adjustable parameters (with ranges).**

| parameter | range | default |
|---|---|---|
| outdoor temperature \(T_c\) | −30 … +20 °C (slider) | 0 °C |
| supply temperature \(T_h\) (35 °C floor heating / 45 °C / 55 °C) | discrete 35 / 45 / 55 °C | 35 °C |
| heating power \(P_{\text{heat}}\) | 1 … 30 kW | 6 kW |
| fraction of Carnot \(\varphi\) | 0.20 … 0.70 | 0.50 |
| show Carnot bound | toggle | on |

**Canvas content.** X-axis: outdoor temperature (°C), from −30 to +20, labelled *"Outdoor temperature (°C)"*. Y-axis: COP, 0 to 14, labelled *"Coefficient of performance K (−)"*. Three curves drawn in world space: the Carnot bound for the selected supply temperature (dashed, accent colour), the modelled real curve (solid), and, if the 55 °C option is available, the second bound as a dotted line (as in deck slide 14). A filled marker at the current outdoor temperature with a vertical drop-line to the x-axis. A legend box in the upper-right corner with the three entries. Live `.sim-readout` showing \(T_c\), \(T_h\), lift in K, \(K_{P,C}\), \(K\), \(P_{\text{el}}\) in kW and \(P_{\text{cold}}\) in kW, plus the percentage of the heat that comes from the outside air.

**What is graphed.** COP against outdoor temperature for the selected supply temperature; optionally a second small plot of electricity power \(P_{\text{el}}\) against outdoor temperature for a fixed heat demand (this is the curve that shows the "cold days are expensive" effect).

**Analytic comparison that must be shown.** The Carnot curve must be computed from the formula at every point and drawn, and the gap between it and the real curve must be visible and quantified in the readout as a percentage. The implementation may be verified by comparing the drawn curve against the closed-form value at the slider position (assert \(|K_{\text{drawn}} - \varphi T_h/(T_h-T_c)| < 10^{-9}\)).

**Interpretation text (to be shown on the page).** "The Carnot bound depends only on the temperature lift, so the curves rise as the weather gets milder. A real machine reaches about half of the bound. When the outdoor temperature falls, the COP falls *and* the house needs more heat, so the electricity demand rises faster than linearly — the cold-day effect the note discusses in section 6. Supply temperature is the lever the owner controls: keeping the flow temperature at 35 °C instead of 55 °C is worth far more than any other single change."

**Exercises/exam questions illustrated.** Note Examples 2 and 6; note Exercise 6 (the cold day); deck slide 14 (the ideal-COP table); December 2024 Q13 (ratio to Carnot); calculator `heat-pump-carnot-limit`.

---

### 8.2 `heat-pump-ph-cycle`

**Purpose.** Make the p–h diagram legible and interactive: draw the four states of the vapour-compression cycle, let the student move the states and watch \(Q_c\), \(W\), \(Q_h\), the COP and the refrigerant flow change. This is the note's Figure 5.2 and the exercise sheet's diagram.

**Governing equations.**

$$Q_c = h_1-h_4, \qquad W = h_2-h_1, \qquad Q_h = h_2-h_3, \qquad h_4 = h_3$$
$$K_P = \frac{h_2-h_3}{h_2-h_1}, \qquad \dot m = \frac{P_{\text{heat}}}{Q_h}, \qquad P_{\text{comp}} = \dot m\,W$$
$$K_{P,C} = \frac{T_h}{T_h-T_c}$$

**Model assumptions.** Steady flow; negligible kinetic- and potential-energy changes; the evaporator and condenser are isotherms (horizontal in p–h); the compression is isentropic (vertical-ish steep line at constant \(s\)); the expansion valve is isenthalpic (vertical line, constant \(h\)). The diagram is schematic — it is **not** R410a data, and must be labelled as such.

**Adjustable parameters (with ranges).**

| parameter | range | default |
|---|---|---|
| evaporator temperature \(T_{\text{evap}}\) | −40 … +10 °C | −20 °C |
| condenser temperature \(T_{\text{cond}}\) | 20 … 70 °C | 40 °C |
| \(h_1\) (saturated vapour, right leg) | 150 … 550 kJ/kg | 415 |
| \(h_2\) (after compressor) | 200 … 650 kJ/kg | 465 |
| \(h_3\) (saturated liquid, left leg) | 50 … 400 kJ/kg | 265 |
| delivered heat \(P_{\text{heat}}\) | 1 … 40 kW | 10 |
| animate the cycle | toggle | on |

**Canvas content.** X-axis: specific enthalpy \(h\) (kJ/kg), horizontal, labelled *"Specific enthalpy h (kJ/kg)"*. Y-axis: pressure \(p\) (bar) **on a logarithmic scale**, labelled *"Pressure p (bar, log scale)"*. The saturation dome drawn as a filled region (a schematised R410a-like curve), with the left leg labelled "saturated liquid" and the right leg "saturated vapour". Four state markers 1, 2, 3, 4 with the point labels \(h_1, h_2, h_3, h_4\); the four process lines coloured as in the note (evaporation blue, compression green, condensation red, valve grey) with arrowheads showing the direction 4→1→2→3→4. Horizontal dimension arrows annotating the three widths \(h_1-h_4\), \(h_2-h_1\), \(h_2-h_3\). A legend naming the four processes. The Carnot limit for the chosen evaporator/condenser temperatures printed in the readout.

**What is graphed.** The p–h cycle itself, plus a small companion plot of the *energy diagram* of the cycle (three horizontal bars for \(Q_c\), \(W\), \(Q_h\) drawn to scale) so the "COP is a ratio of horizontal distances" idea is visible. If the cycle is animated, a marker travels 4→1→2→3→4 and the corresponding bar highlights.

**Analytic comparison that must be shown.** The Carnot COP computed from \(T_{\text{evap}}\) and \(T_{\text{cond}}\) must be displayed next to the cycle COP, with the ratio (fraction of Carnot). An implementation self-check: the code must verify \(Q_c + W = Q_h\) to within \(10^{-9}\) for the current state, and the energy-bar lengths must be proportional to \(h_1-h_4\), \(h_2-h_1\), \(h_2-h_3\).

**Interpretation text.** "Every horizontal distance on this diagram is an energy per kilogram. The heat taken from the outdoor air is \(h_1-h_4\); the compressor's work is \(h_2-h_1\); the heat delivered indoors is \(h_2-h_3\). The valve is vertical because throttling is isenthalpic — the flash evaporation cools the refrigerant itself without taking heat from outside, which is why the cycle lies below Carnot even with a perfect compressor. The refrigerant that must circulate is set by the condenser load \(Q_h\), so a machine delivering 10 kW with \(Q_h = 200\ \mathrm{kJ/kg}\) must move 50 g of refrigerant per second."

**Exercises/exam questions illustrated.** Exercise-5 Problem 2 (official: \(Q_c = 150\), \(W = 50\), \(Q_h = 200\ \mathrm{kJ/kg}\), COP 3.9, 50 g/s); note Examples 3 and 6 (Exercises 3 and 4 of the note); deck slides 22–24 (the deck's own numbers: \(W = 55\), \(Q_h = 210\), COP 3.8, 47.6 g/s, 2.65 kW); calculator `heat-pump-ph-diagram`.

---

### 8.3 `heat-pump-season-scop`

**Purpose.** Show why SCOP is **not** the average of the COPs, and make the seasonal energy balance visible as bars. This is the note's Figure 5.3.

**Governing equations.**

$$E_{\text{heat},i} = P_i t_i, \qquad E_{\text{el},i} = \frac{E_{\text{heat},i}}{K_i}, \qquad \text{SCOP} = \frac{\sum_i E_{\text{heat},i}}{\sum_i E_{\text{el},i}}$$
$$\text{SCOP} = \sum_i w_i K_i, \qquad w_i = \frac{E_{\text{el},i}}{\sum_j E_{\text{el},j}}$$

**Model assumptions.** Constant power and COP within each period; three periods (cold, cool, mild) as in the course table; only space heating counted; the period COPs are supplied by the student (read from the manufacturer's curve) rather than computed.

**Adjustable parameters (with ranges).**

| parameter | range | default |
|---|---|---|
| \(P_1, P_2, P_3\) (heating power per period) | 0.5 … 30 kW | 6, 4, 2 |
| \(t_1, t_2, t_3\) (hours per year) | 0 … 8760 | 1000, 2000, 3000 |
| \(K_1, K_2, K_3\) (COP per period) | 0.5 … 15 | 2.6, 3.6, 4.6 |
| show arithmetic mean of the COPs | toggle | on |

**Canvas content.** Left panel: grouped bar chart, three period groups on the x-axis (labelled with the outside-temperature band, e.g. "T < 0 °C"), light bars for heat (kWh) and dark bars for electricity (kWh), each bar labelled with its value and the period's COP above it; a legend distinguishing heat from electricity. Right panel: a comparison bar or marker showing SCOP versus the arithmetic mean of the three COPs, with the gap annotated in percent and the electricity-share weights \(w_i\) listed. Axes labelled with units; a legend.

**What is graphed.** Seasonal heat and electricity per period (bars), and the SCOP-vs-mean comparison.

**Analytic comparison that must be shown.** The arithmetic mean of the COPs must be drawn next to the SCOP, and the implementation must assert that the weighted mean with weights \(w_i = E_{\text{el},i}/\sum_j E_{\text{el},j}\) reproduces the SCOP to \(10^{-9}\). A self-check must also confirm that the SCOP lies between the minimum and maximum COP.

**Interpretation text.** "The cold period is short but expensive: it takes 40 % of the electricity for a third of the heat, so the seasonal figure is pulled below the simple average of the COPs. SCOP is a ratio of sums — total heat over total electricity — which is equivalent to a mean of the COPs weighted by their electricity shares. A mild period is where the heat pump is cheapest; the reason heat pumps are cheap to run in autumn is visible in the tall light bars and short dark ones."

**Exercises/exam questions illustrated.** Exercise-5 Problem 3 (official: 20 000 kWh heat, 5800 kWh electricity, SCOP 3.44); note Example 4 (15 500 kWh, 5000 kWh, SCOP 3.1 vs mean 3.3); note Exercise 4 (radiators vs floor heating: 4350 → 3450 kWh, SCOP 3.4 → 4.3); calculator `heat-pump-scop-season`.

---

## 9. Exercise index

Every exercise and exam item in the course that touches this topic. The **official answer** column quotes the official solution sheet or the answer key where one exists; where the course gives no key, the derived answer is marked *(derived)* and cross-checked against the distractor structure.

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| HP-1 | Ideal Carnot heat pump pumps heat from 263 K to 308 K: COP, work for 10 kW delivered, heat extracted | §2.1–2.3 | \(K_{P,C}=T_h/(T_h-T_c)\), \(W=Q_h/K\), \(Q_c=Q_h-W\) | analytic, Carnot | COP = **6.8**; work = **1.47 kW**; extracted = **8.53 kW** | `Exercises_and_Solutions_Problems_Lecture5_pdf.txt` (Problem 1 + solutions) |
| HP-2 | R410a machine on a p–h diagram, 253 K → 313 K, 1 kg working medium: COP, heat per cycle, grams per second | §2.4–2.5, §4.5–4.6 | \(Q_c=h_1-h_4\), \(W=h_2-h_1\), \(Q_h=h_2-h_3\), \(h_4=h_3\), \(K=Q_h/W\), \(\dot m=P/Q_h\) | diagram reading + arithmetic | \(Q_c=\mathbf{150}\), \(W=\mathbf{50}\), \(Q_h=\mathbf{200}\ \mathrm{kJ/kg}\); COP = **3.9** (4.0 from the rounded values); **50 g/s** | `Exercises_and_Solutions_Problems_Lecture5_pdf.txt` (Problem 2 + solutions); sheet-only copy in `..._Problems_Lecture5_heatpump_pdf.txt` |
| HP-3 | Fill the seasonal table for three outside-temperature bands and compute SCOP | §2.6, §4.7 | \(E=P t\), \(E_{\text{el}}=E_{\text{heat}}/K\), \(\text{SCOP}=\sum E_{\text{heat}}/\sum E_{\text{el}}\) | table + graph reading | 6000/8000/6000 kWh heat; COP 2.6/3.6/4.6; 2300/2200/1300 kWh electricity; totals 20000 kWh and 5800 kWh; **SCOP = 3.44** | `Exercises_and_Solutions_Problems_Lecture5_pdf.txt` (Problem 3 + solutions) |
| HP-4 | Heat pump versus gas stove: break-even power-plant efficiency, typical plant efficiency, why no plant is 100 % | §2.7, §4.4 | \(\eta(1-f)\text{SCOP}\) vs 1, \(\eta=1/[(1-f)\text{SCOP}]\), \(\eta_C=1-T_c/T_h\) | analytic + lookup | **η = 0.32**; Carnot limit ≈ **60 %** (\(1-350/870\)), real ≈ **50 %** (Fraunhofer ISE 2015) | `Exercises_and_Solutions_Problems_Lecture5_pdf.txt` (Problem 4 + solutions) |
| HP-5 | Heat pump delivering 8.0 kW with 2.0 kW at −5 °C: COP, maximum Carnot supply temperature, fraction of Carnot | §2.3, §4.3, §4.8 | \(K_P=Q_h/W\), \(T_h=K_P T_c/(K_P-1)\), \(K/K_C\) | analytic | \(K_P=\mathbf{4.0}\), \(Q_c=\mathbf{6.0\ kW}\), \(T_{h,\max}=\mathbf{357\ K}\approx84\,{}^\circ\mathrm{C}\), fraction = **0.52** | `allSlides_noter_05_varmepumper_html.txt` (§8, Opgave 1) |
| HP-6 | Freezer at −18 °C in a 22 °C kitchen, 90 W, \(K_R=1.8\): cooling rate, heat to the kitchen, Carnot limit and fraction | §2.2–2.3 | \(K_R=Q_c/W\), \(Q_h=Q_c+W\), \(K_{R,C}=T_c/(T_h-T_c)\) | analytic | \(Q_c=\mathbf{162\ W}\), \(Q_h=\mathbf{252\ W}\), \(K_{R,C}=\mathbf{6.4}\), fraction = **0.28**; \(K_P=\mathbf{2.8}\), \(K_{P,C}=\mathbf{7.4}\) | `allSlides_noter_05_varmepumper_html.txt` (§8, Opgave 2) |
| HP-7 | Compressor power from a p–h diagram (\(h_1=405, h_2=450, h_3=250\)): per-kg energies, both COPs, grams per second, compressor power | §2.5, §4.5–4.6 | as HP-2 plus \(P_{\text{comp}}=\dot m W\) | diagram reading | \(Q_c=\mathbf{155}\), \(W=\mathbf{45}\), \(Q_h=\mathbf{200}\ \mathrm{kJ/kg}\); \(K_P=\mathbf{4.4}\), \(K_R=\mathbf{3.4}\); **40 g/s**; **1.8 kW** | `allSlides_noter_05_varmepumper_html.txt` (§8, Opgave 3) |
| HP-8 | Floor heating instead of radiators over a season: electricity, SCOP, savings | §2.6, §4.7 | as HP-3 | table | 4350 kWh, SCOP **3.4**; with floor heating 3450 kWh, **900 kWh saved (21 %)**, SCOP **4.3** | `allSlides_noter_05_varmepumper_html.txt` (§8, Opgave 4) |
| HP-9 | Gas two ways: minimum SCOP, gas needed for 10 000 kWh of heat by each route, plant Carnot limit and fraction | §2.7, §4.4 | \(\eta(1-f)\text{SCOP}\) vs \(\eta_b\), \(\eta_C=1-T_c/T_h\) | analytic | SCOP_min = **2.0**; 10 500 kWh gas (boiler) vs **7100 kWh** (heat pump); \(\eta_C=\mathbf{0.65}\), fraction = **0.76** | `allSlides_noter_05_varmepumper_html.txt` (§8, Opgave 5) |
| HP-10 | A mild day versus a cold day at 45 % of Carnot: COP, electricity, ratios, and the benefit of keeping 35 °C flow | §2.3, §4.8 | \(K=\varphi K_C\), \(W=P/K\) | analytic | mild: \(K=\mathbf{4.6}\), \(W=\mathbf{0.87\ kW}\); cold: \(K=\mathbf{2.6}\), \(W=\mathbf{2.7\ kW}\); **3.1×** power, **1.75×** heat; with 35 °C flow \(W=\mathbf{2.3\ kW}\) (**15 % less**) | `allSlides_noter_05_varmepumper_html.txt` (§8, Opgave 6) |
| HP-11 | The heat pump in a house: Carnot electricity and heat from the air, the real machine's electricity, and the cost of 55 °C radiators | §2.3, §2.7 | \(K_{P,C}\), \(W=Q_h/K\), \(Q_c=Q_h-W\) | analytic | (a) \(K_C=\mathbf{8.8}\), \(W=\mathbf{0.68\ kW}\), \(Q_c=\mathbf{5.3\ kW}\); (b) \(K=4.0\Rightarrow W=\mathbf{1.5\ kW}\), \(Q_c=\mathbf{4.5\ kW}\); (c) \(K_C=\mathbf{6.0}\), \(K=\mathbf{2.7}\), \(W=\mathbf{2.2\ kW}\) | `allSlides_noter_05_varmepumper_html.txt` (§2, Eksempel 2) |
| HP-12 | Heat pump on a diagram (\(h_1=420, h_2=470, h_3=260\)): per-kg energies, COP, grams per second, fraction of Carnot | §2.5, §4.5–4.6 | as HP-2 | diagram reading | \(Q_c=\mathbf{160}\), \(W=\mathbf{50}\), \(Q_h=\mathbf{210}\ \mathrm{kJ/kg}\); \(K_P=\mathbf{4.2}\); **29 g/s**; compressor **1.4 kW**; Carnot 5.7, fraction **0.74** | `allSlides_noter_05_varmepumper_html.txt` (§4, Eksempel 3) |
| HP-13 | Three heating periods: annual heat, annual electricity, SCOP versus the mean of the three COPs | §2.6, §4.7 | as HP-3 | table | 15 500 kWh heat, 5000 kWh electricity, **SCOP = 3.1**; arithmetic mean 3.3 | `allSlides_noter_05_varmepumper_html.txt` (§5, Eksempel 4) |
| HP-14 | How good must the power plant be: minimum SCOP and gas saved per kWh of heat | §2.7, §4.4 | \(\eta(1-f)\text{SCOP}\), break-even | analytic | SCOP_min = **2.0**; 1.72 kWh heat per kWh gas ⇒ 0.58 kWh gas per kWh heat, **42 % less gas** | `allSlides_noter_05_varmepumper_html.txt` (§6, Eksempel 5) |
| HP-15 | The same machine in summer: heat-pump COP versus air-conditioner COP | §2.1–2.2 | \(K_P=Q_h/W\), \(K_R=K_P-1\) | analytic | \(K_P=\mathbf{3.0}\), \(Q_c=\mathbf{5.0\ kW}\), \(K_R=\mathbf{2.0}\) | `allSlides_noter_05_varmepumper_html.txt` (§1, Eksempel 1) |
| HP-16 | Interactive Carnot machine: how many joules of heat inside per joule of work when pumping between 273 K outside and 293 K inside, and what happens when it gets 20 K colder | §2.3 | \(K_{P,C}=T_h/(T_h-T_c)\) | analytic | \(K_P = 293/20 = \mathbf{14.65}\) J heat per J work; a 20 K colder outside drops the COP sharply (the lift grows to 40 K, \(K_P = 293/40 = 7.3\)) | `allSlides_dex_04b_carnot_html.txt` (Vevox 6) |
| HP-17 | OpenStax University Physics vol. 2 ch. 4: a refrigerator removes 500 J from a cold reservoir and discharges 800 J to a hot one — COP and work per cycle | §2.1–2.2 | \(K_R=Q_c/W\), \(W=Q_H-Q_C\) | analytic | **COP = 1.67**; **W = 300 J** | `Exercises_and_Solutions_Thermodynamics_4_Solutions_Copy_pdf.txt` (Problem 30) |
| HP-18 | Lecture-deck COP example on the diagram (\(h_1=415, h_2=470, h_3=260\)): COP, grams of R410a per second, compressor power, Carnot COP | §2.5, §4.5–4.6 | as HP-2, plus \(K_{P,C}\) | diagram reading | \(W=\mathbf{55}\), \(Q_h=\mathbf{210}\ \mathrm{kJ/kg}\), **COP = 3.8**, **47.6 g/s**, **2.65 kW**, Carnot **6.8** | `Slides_Lecture5_Thermo_Sustainable_Theme_pdf.txt` (slides 23–25) |
| HP-19 | Real heat-pump data sheet: R410A, 3 kg charge, 4150 m³/h airflow, −25 °C limit, COP ≈ 3.3 at −10 °C outdoor / 35 °C delivery | §2.3 | \(K=\varphi K_C\) | comparison | COP > 2 all the way down to −18 °C even at 55 °C delivery | `Slides_Lecture5_Thermo_Sustainable_Theme_pdf.txt` (slides 26–27) |
| HP-20 | December 2024 exam Q13: a freezer at −18 °C in a 23 °C room uses 60 W and cools at 192 W — efficiency compared with a Carnot refrigerator | §2.3, §5.5 | \(K_R=Q_c/W\), \(K_{R,C}=T_c/(T_h-T_c)\), ratio | analytic | **51 %** — option **G** (official key) | `..._202412_Exam_pdf.txt` + `..._202412_Answers_pdf.txt` |
| HP-21 | December 2024 exam Q17: heat pump with \(K_P = 4.3\) — what is the refrigerator COP of the same machine? | §2.2 | \(K_R=K_P-1\) | analytic | **3.3** — option **E** (official key) | `..._202412_Exam_pdf.txt` + `..._202412_Answers_pdf.txt` |
| HP-22 | June 2025 exam Q19: a device with \(T_h=500\ \mathrm{K}\), \(T_c=300\ \mathrm{K}\), \(Q_h=100\ \mathrm{kJ}\), \(W=20\ \mathrm{kJ}\) — engine or refrigerator, and \(|Q_c|\) | §2.3, §2.7, §5.9 | \(Q_c=Q_h-W\), \(\eta_C=1-T_c/T_h\), \(K_{R,C}=T_c/(T_h-T_c)\) | analytic | **B** (\(\eta_C = 0.4\)) and **H** (\(|Q_c| = 80\ \mathrm{kJ}\)) (official key "B,H") | `..._202506_Exam_Copy_pdf.txt` + `..._202506_Answers_pdf.txt` |
| HP-23 | December 2025 exam Q10: a freezer with \(P=150\ \mathrm{W}\), \(K_R=2.50\) — time to freeze 1.00 L of water from 20.0 °C | §2.2, §5.7 | \(Q_c=K_R P\), \(Q=mc\Delta T+mL_f\), \(t=Q/Q_c\) | analytic | **18.6 min** — option **C** *(derived; no answer key exists for this paper)* | `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` |
| HP-24 | December 2025 exam Q14: a heat pump with \(W>0\), \(Q_C>0\), \(Q_H>0\) — which relations can be correct? | §2.1, §5.8 | \(Q_H=Q_C+W\) | analytic | **A, C, E, F, G** *(derived; no answer key exists for this paper)* | `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` |
| HP-25 | August 2017 exam Q15: the Carnot efficiency between the minimum and the maximum temperature of a four-leg p–V cycle for a monatomic ideal gas | §2.3, §5.9 | \(\eta_C=1-T_{\min}/T_{\max}\), \(TV^{\gamma-1}=\mathrm{const}\) with \(\gamma=5/3\), \(T\propto V\) along an isobar | analytic — the isobaric leg \(a\to b\) gives \(T_a=T_b V_a/V_b=393.15\cdot(1.0/1.5)=262.10\ \mathrm{K}\); the isothermal leg \(b\to c\) holds \(T_b=T_c=393.15\ \mathrm{K}\) (the maximum); the isochoric leg \(c\to d\) drops the temperature at \(V_d=V_c=2.50\ \mathrm{L}\); the adiabatic leg \(d\to a\) (\(Q=0\)) gives \(T_d=T_a(V_a/V_d)^{2/3}=262.10\cdot(1.0/2.50)^{2/3}=142.29\ \mathrm{K}\) (the minimum) | **0.64** — option **D** (official key) | `Exams_201708_English_Exam_pdf.txt` (Q15) with `Exams_201708_English_Answers_extra_pdf.txt`; summarised in `project/docs/exams/papers/201708.md` |

**Weekly problem sets.** All 35 transcribed pages in `project/extracted/text/opgave-transcripts/` were searched for heat-pump content (`varmepump`, `kølemaskine`, `COP`, `Carnot`, `refrigerator`). The only keyword hit was `20261028__Opgaver_fra_forelsningen-2.md`, which is *Conduction in metals* (drift velocity in a copper wire) and has nothing to do with heat pumps. **No weekly problem set in the autumn course covers heat pumps directly** — the topic is exercised only through the Lecture-5 sheet and the exam papers. (The transcript set does, however, confirm that the second law and entropy are heavily exercised: `20260930__Opgaver_fra_forelsningen-3.md` is an entropy calculation and `20261111`/`20261118`/`20261126` are induction problems.)

### Worked solution guide — BASIC: HP-1 (Carnot heat pump between 263 K and 308 K)

**Concept tested.** §2.3, the Carnot limit, and the energy balance of §2.1.
**Required equations.** \(K_{P,C}=T_h/(T_h-T_c)\); \(W=Q_h/K_{P,C}\); \(Q_c=Q_h-W\).
**Method.** Analytic; no diagram.
**Source.** `Exercises_and_Solutions_Problems_Lecture5_pdf.txt` (Problem 1 with the official solution).

1. The two temperatures are already in kelvin — this is the point of the exercise. Lift: \(308-263 = 45\ \mathrm{K}\).
2. COP: \(K_{P,C} = 308/(308-263) = 308/45 = 6.84\), quoted as **6.8** by the official solution.
3. The 10 kW is the heat delivered to the hot reservoir, so the work is the delivered heat divided by the COP:
   \(W = Q_h/K = 10\ \mathrm{kW}/6.8 = \mathbf{1.47\ \mathrm{kW}}\).
4. The heat taken from the cold reservoir is whatever is left after paying the work:
   \(Q_c = Q_h - W = 10 - 1.47 = \mathbf{8.53\ \mathrm{kW}}\).
5. Interpretation: **85 % of the heat delivered to the house is heat taken out of the cold reservoir**; the other 15 % is the electricity. The machine moves 8.53 kW of heat for 1.47 kW of work — six times more heat than energy.
6. Verification: \(8.53 + 1.47 = 10.00\) ✓ (first law). Dimensionless COP ✓. Limiting case: if the lift were zero, the COP would diverge and no work would be needed.
7. **Link to the calculator:** `heat-pump-carnot-limit` (enter −10 °C / 35 °C and compare) and `heat-pump-cop-balance` (enter 10 kW and 1.47 kW to recover \(Q_c = 8.53\ \mathrm{kW}\) and \(K_R = 5.80\)).

### Worked solution guide — STANDARD: HP-2 (R410a machine on the p–h diagram)

**Concept tested.** §2.4–2.5, the vapour-compression cycle and the p–h diagram.
**Required equations.** \(Q_c=h_1-h_4\), \(W=h_2-h_1\), \(Q_h=h_2-h_3\), \(h_4=h_3\); \(K=Q_h/W\); \(\dot m=P/Q_h\).
**Method.** Read four enthalpies off the diagram, then arithmetic. The whole task is *reading*, and the official answer depends on the reading.
**Source.** `Exercises_and_Solutions_Problems_Lecture5_pdf.txt` (Problem 2 with the official solution); the note's §4 and §7 add the correction and the worked alternative.

1. **Locate the states.** 253 K (−20 °C) is the evaporator temperature → the low-pressure horizontal line through the right (saturated-vapour) leg gives point 1. 313 K (40 °C) is the condenser temperature → the high-pressure horizontal line through the left (saturated-liquid) leg gives point 3. Point 2 is where the constant-entropy line from point 1 reaches the high pressure; point 4 is directly below point 3, because the valve is isenthalpic.
2. **Read the enthalpies.** The official solution reads \(h_1 = 415\), \(h_2 = 465\), \(h_3 = 265\ \mathrm{kJ/kg}\).
3. **Per-kilogram energies.**
   \(Q_c = h_1-h_4 = 415-265 = \mathbf{150\ \mathrm{kJ/kg}}\) (the heat taken from the outdoor air);
   \(W = h_2-h_1 = 465-415 = \mathbf{50\ \mathrm{kJ/kg}}\) (the compressor work);
   \(Q_h = h_2-h_3 = 465-265 = \mathbf{200\ \mathrm{kJ/kg}}\) (the heat delivered indoors).
4. **Check.** \(Q_c + W = 150 + 50 = 200 = Q_h\) ✓ — the first law is automatically satisfied, which is the sanity test that the points were read consistently.
5. **COP.** \(K = Q_h/W = 200/50 = 4.0\) from the rounded numbers; the official sheet reports **3.9**, computed before rounding. The note explicitly flags this: *"Løsningsarkets 3,9 kan ikke fås fra netop de afrundede tal."* Both are acceptable — quote 4.0 with the reading, or 3.9 with the official sheet.
6. **Refrigerant flow.** To deliver 10 kW = 10 kJ/s with \(Q_h = 200\ \mathrm{kJ/kg}\), the machine must move
   \(\dot m = 10/200 = 0.050\ \mathrm{kg/s} = \mathbf{50\ g/s}\) (official answer). The note insists on the unit **g/s**.
7. **Optional extras.** Compressor power \(= 0.050\ \mathrm{kg/s}\times50\ \mathrm{kJ/kg} = 2.5\ \mathrm{kW}\); refrigerator COP \(= 150/50 = 3.0\); Carnot limit for 253 K → 313 K is \(313/(313-253) = 5.22\), so the cycle reaches about \(4.0/5.22 = 77\%\) of Carnot.
8. **Common mistake to avoid.** Using \(Q_c\) (150) instead of \(Q_h\) (200) in the mass-flow formula would give 67 g/s, which is wrong: the machine's *output* is the condenser load.
9. **Link to the calculator:** `heat-pump-ph-diagram` with \(h_1=415, h_2=465, h_3=265, P=10\ \mathrm{kW}\). **Link to the simulation:** `heat-pump-ph-cycle`.

### Worked solution guide — HARD: HP-9 / HP-14 (heat pump against a gas boiler) and HP-10 (the cold day)

**Concept tested.** §2.7 and §4.4 (the energy chain) combined with §4.8 (the fraction-of-Carnot model). This is the course's hardest synthesis: it requires the student to chain three multiplicative factors and to interpret the result conditionally.
**Required equations.** \(\eta(1-f)\cdot\text{SCOP}\) versus the boiler efficiency; \(\eta_{\text{break-even}}=\eta_b/[(1-f)\text{SCOP}]\); \(\eta_C=1-T_c/T_h\); \(K=\varphi K_C\); \(W=P/K\).
**Method.** Analytic throughout; one "look it up" component in the official Problem 4 (typical gas-plant efficiency).
**Source.** `allSlides_noter_05_varmepumper_html.txt` (§8 Opgave 5 and §6 Eksempel 5) and `Exercises_and_Solutions_Problems_Lecture5_pdf.txt` (Problem 4 + official solution).

*Part A — the gas chain (official Problem 4: SCOP 3.5, 10 % grid loss, boiler 100 %).*
1. Boiler path: 1 kWh of gas → 1 kWh of heat.
2. Heat-pump path: 1 kWh of gas → \(\eta\) kWh of electricity → \(0.9\eta\) kWh at the consumer → \(3.5\times0.9\eta\) kWh of heat over the season.
3. Break-even: \(3.15\eta = 1\Rightarrow \eta = \mathbf{0.32}\) (official answer).
4. Compare with reality: a gas plant is about **50 %** efficient (the official solution cites Fraunhofer ISE 2015; the note cites EIA heat rate 6960 Btu/kWh → 3412/6960 ≈ 0.49 for US combined plants built 2010–2022). Since 0.50 ≫ 0.32, the heat-pump path wins even with **zero** renewable electricity in the mix.
5. Why no plant is near 100 %: a thermal power plant is a heat engine, so the Carnot limit applies. "Ultrasupercritical" steam is limited to about 600 °C by corrosion of the steel, giving \(\eta_C \approx 1-350/870 = 60\%\), and real plants reach about 50 %. The rejected heat is not lost — it is the district-heating supply.
6. The note's own variant (Opgave 5) makes the comparison more honest by including a boiler of 95 %: then \(\text{SCOP}_{\min} = 0.95/(0.50\times0.94) = \mathbf{2.0}\), and with SCOP 3.0 one kWh of gas delivers \(0.50\times0.94\times3.0 = 1.41\) kWh of heat, so 10 000 kWh of heat needs \(10000/1.41 = \mathbf{7100}\) kWh of gas against the boiler's \(10000/0.95 = 10500\) kWh — **a third less gas**. The plant's Carnot limit for 560 °C steam and 15 °C cooling water is \(1-288/833 = 0.65\), and the 0.50 plant reaches \(0.50/0.65 = \mathbf{0.76}\) of it.
7. Verification: every factor is dimensionless, the product must exceed the boiler efficiency for the heat pump to win, and the break-even SCOP \(= \eta_b/[\eta(1-f)]\) must equal the SCOP at which the product equals 1.
8. **Common mistake:** concluding "heat pumps are always better". The note's own wording is conditional: *"Konklusionen afhænger af disse antagelser."*

*Part B — the cold day (note Opgave 6, machine at 45 % of Carnot).*
1. Mild day: \(T_c = 278\ \mathrm{K}\), \(T_h = 308\ \mathrm{K}\), lift 30 K, \(K_C = 308/30 = 10.3\), \(K = 0.45\times10.3 = \mathbf{4.6}\), \(W = 4.0/4.6 = \mathbf{0.87\ kW}\).
2. Cold day: \(T_c = 263\ \mathrm{K}\), \(T_h = 318\ \mathrm{K}\), lift 55 K, \(K_C = 318/55 = 5.8\), \(K = 0.45\times5.8 = \mathbf{2.6}\), \(W = 7.0/2.6 = \mathbf{2.7\ kW}\).
3. Ratios: power \(2.7/0.87 = \mathbf{3.1\times}\) for \(\mathbf{1.75\times}\) the heat — the cold day costs far more than proportionally.
4. The remedy: keeping the supply at 35 °C on the cold day gives lift 45 K, \(K_C = 6.8\), \(K = 3.1\), \(W = 7.0/3.1 = \mathbf{2.3\ kW}\), about **15 % less**. This is the quantitative argument for weather-compensated flow-temperature control.
5. Verification: the model ratio 0.45 must lie between 0 and 1; the COP must fall when the lift grows; the electricity must rise when the heat demand rises.
6. **Link to the calculator:** `heat-pump-gas-comparison` for Part A, `heat-pump-carnot-limit` for Part B. **Link to the simulation:** `heat-pump-cop-vs-lift`.

---

## 10. Notebook plan

**Primary notebook:** `project/notebooks/Thermodynamics/heat-pumps_main.ipynb` (the exact name required by `CONVENTIONS.md` §8; the `Thermodynamics` directory is shared with the `thermodynamics` topic, so no other agent can collide). Optional second notebook: `heat-pumps_season_and_cycles.ipynb` for the seasonal and p–h material if the main one gets long.

**Existing notebooks to reuse.** `topic-sources.json` lists **no** existing notebook for this topic — the course has no heat-pump notebook, so this must be written from scratch. Reuse the following *patterns* (all present in `project/extracted/notebooks/`):

| notebook to reuse | what to take from it |
|---|---|
| `content/Work_and_Energy/Work and Energy.ipynb` | the course's own idiom for an energy-bookkeeping notebook: markdown theory → code → `print` of intermediate results → plots with axis labels and legends → interpretation → exercises. Copy its plot styling and its "print the intermediate quantity" habit. |
| `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` | the multi-topic helper-function layout — a "helper functions" cell near the top that other topics can import mentally. |
| `Notebooks/physics_python_cheatsheet.ipynb` | the numpy/matplotlib idiom reference (`plt.subplots`, `constrained_layout`, grid on, units in labels). |
| `Exercises and Solutions/Problems in Gravitation.ipynb` + `Solutions in Gravitation.ipynb` | the **exercise-driven notebook with a separate solutions notebook** pattern; here a single main notebook must carry both, so mirror the "problem → method → check" structure inside the exercise section. |
| `content/Uncertainainties/Problems in uncertainty Solutions.ipynb` | the "self-check with PASS/FAIL" pattern required by `CONVENTIONS.md` §8. |

**Required notebook sections (in the order of `CONVENTIONS.md` §8).**

1. **Title + Introduction** — what a heat pump is, the learning objectives (compute COPs, apply the Carnot limit, read a p–h diagram, build a seasonal energy balance, compare with a gas boiler), the key equations, links to the lecture (Lecture 5, 29/09/2026) and note 5, and a link to `../../web/topics/heat-pumps/index.html`.
2. **Theory and mathematical background** — the two-reservoir picture, \(Q_h = Q_c + W\), \(K_R = Q_c/W\), \(K_P = Q_h/W\), the duality \(K_P = K_R+1\), the Carnot limit, the temperature lift, the four components, enthalpy and the p–h diagram, COP vs SCOP, the gas chain. Assumptions stated for each.
3. **Imports and configuration** — `import matplotlib; matplotlib.use("Agg")` **before** `import matplotlib.pyplot as pyplot`; `numpy`; `sympy` (used at least once, see below); `math`; constants `T0 = 273.15`, `R_GAS = 8.314`.
4. **USER INPUTS** — a clearly delimited block in the exact style required by the conventions, containing at minimum: `t_outdoor_C`, `t_supply_C`, `p_heat_kW`, `scop_years` (list of `(P_kW, hours, COP)` triples), `h1`, `h2`, `h3`, `grid_loss`, `plant_eff`, `boiler_eff`, `t_plant_hot_C`, `t_plant_cold_C`, `phi_carnot`.
5. **Calculations and solution** — implement every equation of §3; print intermediate values (lift, Carnot COP, actual COP, per-kg energies, mass flow, seasonal totals); handle invalid input with `assert` and a clear message (e.g. supply temperature ≤ outdoor temperature → raise with an explanatory message).
6. **Visualisations** — four figures: (a) COP against outdoor temperature, Carnot bound and fraction-of-Carnot curve, with the three supply-temperature options; (b) the p–h cycle drawn with `pyplot` (dome schematic, four states, arrows, annotated horizontal widths \(h_1-h_4\), \(h_2-h_1\), \(h_2-h_3\)); (c) the seasonal bars (heat light, electricity dark) with the period COPs annotated and the SCOP-vs-arithmetic-mean comparison; (d) the energy-chain bars for 1 kWh of gas along both paths. All with axis labels including units, legends, grids and `constrained_layout`.
7. **Interpretation** — markdown explaining the numbers: what the lift does, why the cold period dominates the electricity bill, why SCOP ≠ mean COP, when the gas path wins.
8. **Additional experiments** — markdown + code: vary \(\varphi\) and see the COP curve move; run the p–h cycle with a non-ideal compressor (raise \(h_2\)); compute the SCOP for a house with floor heating versus radiators; compute the minimum SCOP for the heat-pump path to beat a gas boiler; plot the *fraction of Carnot* against lift for several \(\varphi\).
9. **Exercise applications** — worked versions of HP-1, HP-2, HP-3 and HP-9 (with the official answers quoted), each linked to the topic website section and the matching calculator id.

**Reusable helper functions (define once, use everywhere).**

```python
def kelvin(t_celsius):        # °C -> K
def carnot_cop(t_cold_C, t_hot_C, device="heat_pump"):   # K_P,C or K_R,C
def cop_from_enthalpies(h1, h2, h3):   # -> (Qc, W, Qh, KP, KR) per kg
def mass_flow_kgs(p_heat_kW, q_hot_kJ_per_kg):            # kg/s
def compressor_power_kW(mdot, w_kJ_per_kg)
def season_totals(periods):   # [(P_kW, hours, COP), ...] -> (heat_kWh, elec_kWh, SCOP, mean_cop)
def gas_chain(plant_eff, grid_loss, scop, boiler_eff):    # -> heat per kWh gas, break-even eta, gas saved
def fraction_of_carnot(cop, t_cold_C, t_hot_C)
```

**Symbolic derivation with `sympy` (required at least once).** Use `sympy` to derive and verify §4.2 symbolically: define symbols `T_c, T_h, Q_c, Q_h` positive, write the entropy balance \(-Q_c/T_c + Q_h/T_h = 0\), solve for `Q_h/Q_c`, substitute into \(K_R = Q_c/(Q_h-Q_c)\) and simplify to \(T_c/(T_h-T_c)\). Also use `sympy.solve` to invert \(K_{P,C} = T_h/(T_h-T_c)\) for \(T_h\) and confirm \(T_h = K_P T_c/(K_P-1)\).

**Specific self-check assertions (with expected values).**

| # | assertion | expected |
|---|---|---|
| 1 | `assert abs(cop_from_enthalpies(415, 465, 265)[3] - 4.0) < 1e-12` | COP = 4.0 from the official sheet's rounded readings (official sheet: 3.9 from unrounded readings — see §12) |
| 2 | `assert abs(qc + w - qh) < 1e-12` for any (h1, h2, h3) | the p–h cycle satisfies the first law identically |
| 3 | `assert abs(mass_flow_kgs(10, 200) - 0.050) < 1e-12` | 0.050 kg/s = **50 g/s** (official Exercise-5 Problem 2 answer) |
| 4 | `assert abs(carnot_cop(-10, 35) - 6.848) < 1e-3` | \(308.15/45.00 = 6.8478\) (deck slide 14 quotes 6.8) |
| 5 | `assert abs(carnot_cop(-10, 35) - 6.8) < 0.05` | matches the deck's tabulated ideal COP |
| 6 | `assert abs(carnot_cop(-20, 40, "fridge") - 4.219) < 0.01` | \(253.15/60.00 = 4.2192\) — a **fridge** COP, always 1 below the corresponding heat-pump COP |
| 7 | `assert abs(kp - kr - 1.0) < 1e-12` | the duality of §4.1 |
| 8 | `assert abs(carnot_cop(-10, 35) - carnot_cop(-10, 35, "fridge") - 1.0) < 1e-9` | Carnot COPs also differ by exactly 1 |
| 9 | `heat, elec, scop, mean = season_totals([(6,1000,2.6),(4,2000,3.6),(2,3000,4.6)])`; `assert abs(heat - 20000) < 1e-9` | 20 000 kWh (official Problem 3 total) |
| 10 | `assert abs(elec - 5834) < 5` | 5834 kWh (official sheet rounds to 5800 kWh) |
| 11 | `assert abs(scop - 3.43) < 0.01` | SCOP ≈ 3.43 (official sheet: 3.44) |
| 12 | `assert abs(scop - mean) > 0.1` | SCOP ≠ arithmetic mean (3.43 vs 3.60) — the central warning of §2.6 |
| 13 | `assert min(2.6,3.6,4.6) < scop < max(2.6,3.6,4.6)` | SCOP lies between the extreme COPs |
| 14 | `assert abs(gas_chain(0.5, 0.10, 3.5, 1.0).break_even_eta - 0.3175) < 1e-3` | break-even \(\eta = 1/(0.9\times3.5) = 0.3175 \approx 0.32\) (official Problem 4 answer) |
| 15 | `assert kelvin(0) - 273.15 == 0` and `assert kelvin(-10) > 260` | the kelvin conversion used everywhere |
| 16 | `assert abs(293/(293-273) - 14.65) < 0.01` | the DEX 4b Vevox 6 value, 14.65 J heat per J work |
| 17 | `assert abs(1113.9 - 417.72/0.375) < 0.1` | the December 2025 Q10 freezing time, 1113.9 s = 18.6 min |

Print a clear `PASS`/`FAIL` summary table at the end of the self-check cell.

**Execution.** The notebook must run headlessly with `.venv/bin/python -m jupyter nbconvert --to notebook --execute --stdout --ExecutePreprocessor.timeout=300`; no cell may exceed ~60 lines; no dependency beyond the pre-installed numpy / scipy / matplotlib / sympy / pandas / uncertainties.

---

## 11. Examination relevance

**Course exam format (from the course overview deck `E26__00`, via `CURRICULUM.md` §5):** *"4 timers eksamen, multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)"* — **4 hours, multiple-choice questions, material from the whole course, both spring and autumn**. Negative marking applies; "Do not know" is neutral; several papers use a shared stem for two consecutive questions. Because the exam covers the whole course, **an autumn-only topic such as heat pumps is as examinable as a spring topic**.

**Counting method.** Every extracted exam text in the workspace was searched with the keyword set *varmepump, varmepumpe, kølemaskine, køleskab, heat pump, refrigerator, freezer, Carnot, COP, K_P, K_R*. Files examined: `Exams_201705_English_Exam_pdf.txt`, `Exams_201708_English_Exam_pdf.txt`, `Exams_201905_English_Exam_pdf.txt`, `Exams_202005_English_Exam_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2024_pdf.txt`, `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`, `..._202412_Exam_pdf.txt`, `..._202506_Exam_Copy_pdf.txt`, `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt`, `Exams_all_quizzes_pdf.txt`, `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt`, `examTraining_Eksamenstr_ning_Fysik_PG_10060_2025_Copy_pdf.txt`, `allSlides_Lecture_13_exam_prep_011226_pdf.txt`.

**Result: 5 questions directly on heat pumps/refrigerators, across 3 papers.**

| paper | question | what it tests | answer |
|---|---|---|---|
| **December 2024** (`202412 - Exam.pdf`, key `202412 - Answers.pdf`) | **Q13** | efficiency of a real freezer measured against the Carnot limit (255.15 K / 296.15 K, 192 W cooling, 60 W input) | **G** (51 %) |
| **December 2024** | **Q17** | the COP duality \(K_R = K_P - 1\) for \(K_P = 4.3\) | **E** (3.3) |
| **June 2025** (`202506 - Exam - Copy.pdf`, key `202506 - Answers.pdf`) | **Q19** | a schematic device with \(T_h = 500\ \mathrm{K}\), \(T_c = 300\ \mathrm{K}\), \(Q_h = 100\ \mathrm{kJ}\), \(W = 20\ \mathrm{kJ}\): Carnot limits for engine and refrigerator, and \(|Q_c|\) | **B, H** (\(\eta_C = 0.4\), \(|Q_c| = 80\ \mathrm{kJ}\)) |
| **December 2025** (`10060 Fysik (PG) Physics (PF) 20251222.pdf`, **no key exists**) | **Q10** | refrigerator COP applied to a process load: time to freeze 1.00 L of water from 20.0 °C with \(P = 150\ \mathrm{W}\), \(K_R = 2.50\) | **C** (18.6 min) *(derived)* |
| **December 2025** | **Q14** | which relations among \(Q_C\), \(Q_H\), \(W\) can hold for a heat pump | **A, C, E, F, G** *(derived)* |

**Adjacent questions (counted in `thermodynamics`, but the engine-vs-refrigerator discrimination is this topic's):** June 2025 **Q16** (cycle \(A\to B\to C\to D\to A\): "the device is a heat engine" / "the device is a refrigerator" — key B,C,F,H,I) and December 2025 **Q15** options **G/H** ("the cyclic process could be used in a refrigerator" / "in a heat engine").

**Papers with no heat-pump item** (searched, nothing found): May 2017, August 2017, May 2019, May 2020, Summer 2024, the quiz collection, the 2025 exam-training paper, the Danish exam-training paper, and the Lecture 13 exam-prep deck.

**Recurring question types.**
1. *Ratio to Carnot* (December 2024 Q13) — the most characteristic heat-pump question: compute the actual COP, compute the Carnot COP in kelvin, divide, express as a percentage.
2. *COP duality* (December 2024 Q17) — one-line, but a favourite because the distractors are plausible.
3. *Carnot bounds for an unspecified device* (June 2025 Q19) — decide from the signs and the magnitudes whether the device can be an engine or a refrigerator.
4. *COP as a rate converter* (December 2025 Q10) — turn a COP and a power into a heat rate and then into a time, splitting sensible and latent heat.
5. *Qualitative energy balance* (December 2025 Q14) — which inequalities can hold.
6. *Cycle direction* (June 2025 Q16, December 2025 Q15) — clockwise is an engine, counter-clockwise is a refrigerator.

**The traps, ranked.**
1. **Kelvin in the Carnot formula** (December 2024 Q13) — plugging °C gives a negative COP.
2. **Quoting the raw COP instead of the ratio to Carnot** (December 2024 Q13) — 3.2 instead of 51 %.
3. **Treating COP as a percentage or an efficiency** (everywhere).
4. **Confusing \(K_P\) and \(K_R\)** (December 2024 Q17) — forgetting that they differ by exactly 1, in either direction.
5. **Averaging the COPs** to get a seasonal figure (the SCOP trap; the December 2025 Q10 question is the sibling trap of splitting the heat wrongly).
6. **Reading "can be correct" as "must be correct"** (December 2025 Q14).
7. **Wrong reservoir** — using \(Q_H\) where \(Q_C\) is meant (a refrigerator's cooling rate is \(Q_C\), not \(Q_H\)).
8. **Sign conventions** — the December 2025 Q14 stem carefully states \(W>0\), \(Q_C>0\), \(Q_H>0\); a student carrying over the signed convention of the E26__13 deck (\(K_R = -Q_C/(-Q_H-Q_C)\)) will get confused.

**What to revise first.**
1. The three formulas \(Q_h = Q_c + W\), \(K_R = Q_c/W\), \(K_P = Q_h/W\) — including the duality.
2. The Carnot formulas in **kelvin**, and the habit of computing the *ratio to Carnot* rather than the raw COP.
3. The p–h diagram reading rules (four states, isenthalpic valve, the three horizontal widths) — the exam has not yet asked it, but it is the topic's most calculation-heavy skill and it will appear in a written exercise or an open part.
4. The seasonal energy balance (heat = power × hours; electricity = heat ÷ COP; SCOP = ratio of sums; never the arithmetic mean).
5. The gas chain \(\eta(1-f)\text{SCOP}\) and the break-even efficiency.
6. The conceptual discrimination between engine and refrigerator from a cycle diagram.

**Practical note.** Because the exam covers the whole course in one paper, a student revising only the autumn half loses the mechanics questions and vice versa. The heat-pump material is worth roughly one to two questions per paper (five questions in three of the seven fully-searched papers), so it should be revised as part of a whole-course plan rather than as a standalone block.

---

## 12. Uncertainties and open questions

1. **The p–h diagram readings differ across the course material, and this is not a typo.** Three different sets of enthalpies appear for what is nominally the same R410a machine:
   - the official solution for Exercise-5 Problem 2: \(h_1 = 415\), \(h_2 = 465\), \(h_3 = 265\ \mathrm{kJ/kg}\) ⇒ \(Q_c = 150\), \(W = 50\), \(Q_h = 200\), COP **3.9**;
   - the lecture deck's example (slides 23–24): \(h_1 = 415\), \(h_2 = 470\), \(h_3 = 260\) ⇒ \(W = 55\), \(Q_h = 210\), COP **3.8**, 47.6 g/s, 2.65 kW;
   - the note's Example 3: \(h_1 = 420\), \(h_2 = 470\), \(h_3 = 260\) ⇒ \(Q_c = 160\), \(W = 50\), \(Q_h = 210\), COP **4.2**, 29 g/s.
   Each is internally consistent; they are **different readings of a schematic figure**, and the note itself says the diagram reading precision limits the last digit (*"nogle få kJ/kg i aflæsningsforskel kan ændre den sidste decimal i K"*). **The official sheet's COP of 3.9 cannot be reproduced from its own rounded values (200/50 = 4.0)** — the note flags this explicitly. Website and notebook must therefore quote **4.0 (or 3.9 with the note's caveat)**, never silently pick one and hide the other.
2. **The exercise sheet's date.** The sheet footers read `Tuesday 01/10-2024` while the lecture deck footers read `Tuesday 29/09-2026`; the note is signed "Efterår 2026". The sheet is very probably the 2024 edition re-used unchanged in 2026, but I could not confirm this from the material — the official solution file carries the same 2024 date.
3. **Lecturer attribution.** The Lecture 5 deck carries no lecturer name (only "DTU · Physics (PF)"). The Danish note is signed `polyfysik@bjarke.com`; the `E26__13` repetition deck is credited to **Alexander Simon Thrysøe**. It is not certain that the same person gave both. The brief therefore names the deck but attributes the note and the repetition deck separately.
4. **December 2025 exam has no answer key.** Q10, Q14 and Q15 were analysed by me, not by the course. The derived answers (18.6 min / option C; A, C, E, F, G; and A plus one of G/H for Q15) are supported by the structure of the distractors and by the course's own physics, but they are **not** officially confirmed. The December 2024 and June 2025 answers **are** official (from `202412 - Answers.pdf` and `202506 - Answers.pdf`).
5. **June 2025 Q19 wording is ambiguous.** The options read "the device can be a heat engine with theoretical maximum efficiency \(e = 0.2\)" and "… with theoretical maximum efficiency \(e = 0.4\)". Physically the *actual* efficiency is \(W/Q_h = 20/100 = 0.2\) and the Carnot *maximum* is \(1-300/500 = 0.4\); the official key selects **B** (0.4) and **H** (\(|Q_c| = 80\ \mathrm{kJ}\)), so the intended reading is that the device *can* be a heat engine and the theoretical maximum is 0.4. The wording of option A is poor, and students could reasonably read it differently.
6. **The two published plant Carnot limits differ.** The official Problem 4 solution uses \(1-350/870 = 60\%\) (i.e. \(T_c = 350\ \mathrm{K}\), \(T_h = 870\ \mathrm{K}\)); the note's Example 5(c) uses \(1-288/833 = 0.65\) (560 °C steam, 15 °C cooling water) and the note's §6 uses \(1-293/873 = 0.66\) (600 °C steam, 20 °C cooling water). These are **different assumed plants**, not a contradiction — the note says explicitly that the Carnot limit "is a limit for exactly these temperatures, not a general limit for all power plants". Both figures are quoted in this brief with their assumptions attached.
7. **Typical gas-plant efficiency: two sources, two scopes.** The official solution cites Fraunhofer ISE (2015) and says "about 50 %"; the note cites U.S. EIA heat rate 6960 Btu/kWh (2022) for US combined plants built 2010–2022, giving \(3412/6960 \approx 0.49\). Neither is a universal value; the note says so. A student who writes "50 %" without a source is quoting an approximation.
8. **No weekly problem set covers heat pumps.** All 35 transcribed pages were searched; the only keyword hit was a conduction-in-metals sheet. This is a **negative finding**, stated explicitly rather than papered over with a fabricated frequency.
9. **The deck's ideal-COP table** (slide 14) gives 12.3 / 8.8 / 6.8 / 5.6 for 35 °C delivery and 7.3 / 6.0 / 5.0 / 4.4 for 55 °C delivery at outdoor temperatures 10 / 0 / −10 / −20 °C. These reproduce exactly from \(T_h/(T_h-T_c)\) with \(T_h = 308\) K and 328 K and \(T_c = 283, 273, 263, 253\) K, so the table is *consistent* with the Carnot formula — I checked all eight entries. (The note's §2 quotes 5.0 for −15 °C / 55 °C; that is a different outdoor temperature and is also consistent: \(328/(328-258) = 4.7 \approx 5\).)
10. **The "50 % of Carnot" rule of thumb is a rule of thumb.** The note uses 50 % in Figure 5.1, 45 % in Figure 5.3 and 45 % in Exercise 6, and the deck quotes a real machine reaching COP 3.3 against a Carnot 6.8 at −10 °C/35 °C, i.e. 48 %. The figure is therefore a *model*, not a law, and the exercise sheet insists on reading the manufacturer's curve instead.
11. **Whether the p–h diagram's saturation dome is R410a or schematic.** The note says "tegnet efter R410a" (drawn after R410a) but also that "ph-diagrammet er tegnet efter R410a og er ikke et datablad" — i.e. it is R410a-*shaped*, not a real R410a chart. Any website rendering must label it as schematic.
12. **The note's own correction to the exercise sheet** — that the sheet calls both the compression *and* the expansion isentropic while the shown solution uses a throttling valve — is a genuine ambiguity in the printed problem. The brief adopts the note's resolution (isentropic compressor, isenthalpic valve) and says so in §2.5 and §4.5.
13. **The open-stax Problem 30** (refrigerator, 500 J / 800 J) appears in `Thermodynamics_4_Solutions_Copy_pdf.txt`, which is a solutions file for a *set* of OpenStax chapter-4 problems rather than a heat-pump-specific sheet. It is listed in the exercise index as HP-17 because it is the only other refrigerator exercise in the workspace, but it formally belongs to the `thermodynamics` topic's sheet.
