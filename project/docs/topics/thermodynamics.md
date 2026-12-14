# Thermodynamics - Topic Brief

| Field | Value |
|---|---|
| Slug | `thermodynamics` |
| Title | Thermodynamics |
| Notebook directory | `project/notebooks/Thermodynamics/` (shared with `heat-pumps`; currently empty — fresh build) |
| Website directory | `project/web/topics/thermodynamics/` |
| Priority | HIGH |
| Block | Thermal physics (autumn half of 10060 Fysik (PG), weeks 1–4) |
| Lectures | L1 *Temperature and Heat* — Tue 1 Sep 2026; L2 *The Kinetic Theory of Gases* — Tue 8 Sep 2026; L3 *The First Law of Thermodynamics* — Tue 15 Sep 2026; L4 *The Second Law of Thermodynamics* — Tue 22 Sep 2026. Teachers: Mayank Jain, Luise Theil Kuhn, Juan Maria Garcia Lastra; course administrator Carsten Knudsen; TAs Pauline Schütt, Luisa Hübner, Sam Herz. Lectures 8–10 in Hall 42 (303A); problem sessions 10–12 in 0NØ/0NV/0SØ/0SV/1NØ/1NV (302). Danish E26 decks by Alexander Simon Thrysøe: E26_01 Temperatur og Varme, E26_02 Kinetisk Gasteori, E26_03 Termodynamikkens Første Hovedsætning, E26_04 Termodynamikkens Anden Hovedsætning. |
| Textbook chapters | Official pensum: OpenStax *University Physics Volume 2*, ch. 1 Temperature and Heat, ch. 2 Kinetic Theory of Gases, ch. 3 The First Law of Thermodynamics, ch. 4 The Second Law of Thermodynamics (ch. 4 ends with heat pumps in detail, introducing enthalpy — that part belongs to the separate `heat-pumps` topic). Weekly problem sets and the formula booklet use the Halliday/Walker numbering: T1 → ch. 17, T2 → ch. 18, T3 → ch. 19, T4 → ch. 20. |
| Formula-booklet chapter | *Physics formula booklet* (Ioannis Karras): "Temperature and Heat (Chapter 17)", "Thermal properties of matter (Chapter 18)", "First law of thermodynamics (Chapter 19)", "Second law of thermodynamics (Chapter 20)". |
| Prerequisites | work-and-energy, energy-conservation, particle model (kinematics-1d), uncertainties, ideal-gas literacy |
| Leads to | heat-pumps, sustainability-flywheels |
| Source files | see "Source files read" at the end of section 1 |

---

## 1. Topic identity and scope

**What the topic is.** Thermodynamics is the four-week autumn block (E26 weeks 1–4) that links the microscopic particle model of matter to bulk energy transfers. It runs in a fixed order: *temperature and heat* (thermal equilibrium, expansion, phase changes, heat transport) → *kinetic gas theory* (ideal gas, molecular speeds, equipartition) → *first law* (energy accounting, p–V diagrams, the four standard processes) → *second law* (engines, Carnot, entropy). The Danish notes explicitly state that the notes follow the OpenStax material but that **the book, not the notes, is the pensum for the exam** (note 4, closing line).

**What is in scope.** Thermal equilibrium and the zeroth law; Celsius/Kelvin/Fahrenheit conversions; linear and volumetric thermal expansion; thermal stress and bimetal strips; heat capacity, specific and molar; latent heat and phase changes; conduction, convection, radiation and insulation (R-value/U-value); kinetic theory, the ideal gas law and van der Waals corrections; Maxwell–Boltzmann speed distribution; equipartition and heat capacities of solids/gases; mean free path; the first law `ΔE_int = Q − W`; work as the area under a p–V path; isochoric/isobaric/isothermal/adiabatic processes; heat engines, refrigerators and heat pumps; Carnot efficiency and COP bounds; entropy as a state variable, entropy balance and the second law; Boltzmann `S = k ln Ω`.

**What is deliberately out of scope (and where it goes).** Real-gas phase diagrams and the critical point beyond the van der Waals correction; radiation spectra (Planck's law is deferred to the next semester, note 1, fig. 1.6 caption); entropy as a Boltzmann phase-space count beyond the single line `S = k ln Ω`; relativistic thermodynamics; the detailed heat-pump/enthalpy treatment (own topic `heat-pumps`); chemical reactions and fuel cells.

**Sign convention used throughout this brief and the website** (OpenStax / note 3 convention):
`ΔE_int = Q − W` with `W` the work done **by** the system. `Q > 0` = heat into the system, `W > 0` = expansion work done by the system, `W < 0` = work done **on** the system. Work is `W = ∫ p dV` and is positive for expansion. This is the convention used in the official solution files and in the exam papers, so it must be stated on every diagram.

**Constants used.** `g = 9.81 m/s²` (course default) unless the source says otherwise — note 1's Joule's-waterfall example explicitly uses `g = 9.82 m/s²` and is labelled as such there. `R = 8.314 J/(mol·K)` (`8.3144` on one weekly sheet), `k_B = 1.381×10⁻²³ J/K`, `N_A = 6.022×10²³ mol⁻¹`, `σ_SB = 5.67×10⁻⁸ W/(m²·K⁴)`, `1 atm = 101325 Pa = 1.013 bar`.

**Source files read** (all under `project/extracted/text/`; no PDF was opened):
`allSlides_noter_01_temperatur_og_varme_Copy_html.txt`, `allSlides_noter_02_kinetisk_gasteori_Copy_html.txt`, `allSlides_noter_03_foerste_hovedsaetning_Copy_1_html.txt`, `allSlides_noter_04_anden_hovedsaetning_Copy_html.txt` (the four Danish HTML notes, LaTeX intact — preferred over the mangled PDF decks), `Slides_Thermodynamics_1_pdf.txt`, `Slides_Lecture2_Thermo_10060_final_pdf.txt`, `Slides_Lecture3_Thermo_10060_After_pdf.txt`, `Slides_Lecture4_Thermo_10060_final_pdf.txt`, `allSlides_E26_01..04_*.txt`, `allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt`, `allSlides_E25_05a_repetition_af_termodynamik_10060_alec_pptx.txt` and `allSlides_E25_05b_b_redygtig_termodynamik_10060_alec_pptx.txt` (the two PowerPoint decks of the previous autumn — see the note below), `allSlides_Reading_guide_fall_2026_pdf.txt`, `Formula_Booklets_Unknown_5_pdf.txt`, `Formula_Booklets_Unknown_6_pdf.txt`, `Exercises_and_Solutions_Thermodynamics_{1,2}_*_pdf.txt`, `Exercises_and_Solutions_Thermodynamics_3_{Problems,Solutions}_pdf.txt`, `Exercises_and_Solutions_Thermodynamics_4_{Problems,Solutions_Copy}_pdf.txt`, the twelve `opgave-transcripts/202609*__Opgaver_fra_forelsningen-*.md` weekly sheets, `Formula_Booklets_Unknown_7_pdf.txt`, `10060_..._Physics_PF_Formula_Booklet_docx.txt`, `project/docs/opgave-transcription-notes.md`, `project/docs/CONVENTIONS.md`, and the exam texts `Exams_201705_English_Exam_pdf.txt`, `Exams_201708_English_Exam_pdf.txt`, `Exams_201905_English_Exam_pdf.txt`, `Exams_202005_English_Exam_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2024_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`, `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`, `10060_..._202412_Exam_pdf.txt`, `10060_..._202506_Exam_Copy_pdf.txt`, `10060_..._20251222_pdf.txt`, plus the training papers `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt`, `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt` and `examTraining_Eksamenstræning_Fysik_PG_10060_2025_Copy_pdf.txt`. The two existing course notebooks at the repo root (`Notebooks/physics_python_cheatsheet.ipynb`, `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb`) were inspected through their dumps in `project/extracted/notebooks/`.

**Two PowerPoint decks of the previous autumn (E25), read out of their OOXML.** `allSlides/E25__05a__repetition_af_termodynamik__10060__alec.pptx` is the week-5 *Repetition af Termodynamik* deck (14 slides). It is the course's own end-of-block summary of exactly the four chapters this topic covers, and it states them in the order used here: temperature and heat (zeroth law, thermal expansion, the three heat-transfer modes — slides 7–8), kinetic gas theory (ideal-gas law, Maxwell–Boltzmann, heat capacity from the degrees of freedom — slide 9), the first law (the four processes isobaric / isochoric / isothermal / adiabatic, the heat-capacity ratio $\gamma$, and the statement that the internal energy of an ideal gas depends only on the start and end temperature, not on the path — slides 10–12) and the second law (cyclic process, heat-engine efficiency, COP for refrigerators and heat pumps, the Carnot machine and the entropy balance for reversible processes — slides 13–14). `allSlides/E25__05b__bæredygtig_termodynamik__10060__alec.pptx` is the same week's *Bæredygtig Termodynamik* deck (39 slides, 22 of them carrying speaker notes); its slides 34–35 are the course's own one-page equation sheet for the first law, the second law, the Carnot machine and the entropy difference, and slide 2's speaker note holds the worked $\Delta E = Q - W$ table for the cycle AB / BC / CA ($Q = 700, 700, -100$ J; $W = 700, 400, -500$ J; $\Delta E = 0, -400, +400$ J — a closed cycle, so $\sum \Delta E = 0$). Both decks are **course material from the previous course run**, not from the current E26 series; they are used here for the course's own phrasing and its own worked numbers, never for the current exam format.

---

## 2. Concepts

Ordered so that each concept uses only earlier ones. "(Bridge)" marks a concept that imports a result from another topic.

### 2.1 Thermal equilibrium and temperature

**Principle.** Zeroth law of thermodynamics: if A and B are each in thermal equilibrium with C, then A and B are in thermal equilibrium with each other. This makes "temperature" a transitive state variable and licenses thermometers.

**Governing equations.**

$$T[\mathrm{K}] = t[^\circ\mathrm{C}] + 273{,}15 \qquad \text{(MATHEMATICAL IDENTITY)}$$
$$\Delta T[\mathrm{K}] = \Delta t[^\circ\mathrm{C}], \qquad t_F = 1{,}8\,t_C + 32 \qquad \text{(MATHEMATICAL IDENTITY)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `T` | absolute temperature | K | Θ |
| `t` | Celsius temperature | °C | Θ (offset scale) |
| `ΔT` | temperature difference | K | Θ |

**Assumptions and validity.** Only *differences* are physically meaningful on the Celsius scale; any formula with an absolute temperature (ideal gas law, radiation `T⁴`, Carnot efficiency) requires Kelvin. The 273.15 offset is exact by definition; 273 is not.

**Common misconception.** "Celsius and Kelvin are the same, just relabelled." They differ by a fixed offset and only Kelvin is an absolute scale; 0 K is unattainable.

**Exam note.** Temperature conversions are usually the first sub-question of a calorimetry item and the grader expects Kelvin in every gas-law substitution.

### 2.2 Heat, heat capacity and phase changes

**Principle.** Heat is energy in transit caused by a temperature difference, not a substance contained in a body. A body at rest can still contain internal energy; it cannot "contain heat".

**Governing equations.**

$$Q = m\,c\,\Delta T \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$Q = n\,C\,\Delta T, \qquad C = M\,c \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\sum_i Q_i = 0 \quad\text{(no losses, thermal equilibrium reached)} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$Q = m\,L \quad\text{(phase change at fixed temperature)} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `Q` | heat transferred | J | M L²T⁻² |
| `c` | specific heat capacity | J/(kg·K) | L²T⁻²Θ⁻¹ |
| `C` | molar heat capacity | J/(mol·K) | L²T⁻²Θ⁻¹ mol⁻¹ |
| `L` | specific latent heat (fuse `L_f`, vapourise `L_v`) | J/kg | L²T⁻² |
| `m`, `n`, `M` | mass, amount, molar mass | kg, mol, kg/mol | M, N, M mol⁻¹ |

**Assumptions and validity.** `Q = mcΔT` needs: constant `c` over the interval (true for liquids and solids, approximate for gases), no phase change inside the interval, no heat loss to the surroundings. `Q = mL` needs the temperature to stay at the phase-transition temperature. `Σ Q_i = 0` is the calorimetry balance and is only valid when the container is thermally isolated and no work is done.

**Common misconception.** "The temperature rise is the same in K and °C, so I can use °C in `Q/T`." The *difference* is the same; the *absolute* value is not, and `Q/T` for entropy needs K.

**Exam note.** Water data to memorise: `c = 4186 J/(kg·K)` (use 4190 where the sheet says 4190), `L_f = 334 kJ/kg`, `L_v = 2256 kJ/kg` (note 1 table); `1 cal = 4.186 J`.

### 2.3 Thermal expansion and thermal stress

**Principle.** Solids, liquids and gases change size with temperature. Constrained expansion generates mechanical stress.

**Governing equations.**

$$\Delta L = \alpha\,L_0\,\Delta T \qquad \text{(APPROXIMATION: linear, isotropic, small } \Delta T\text{)}$$
$$\Delta V = \beta\,V_0\,\Delta T, \qquad \beta = 3\alpha \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\sigma = E\,\alpha\,\Delta T \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: fully restrained)}$$
$$\frac{1}{R} = \frac{3(\alpha_2-\alpha_1)\Delta T}{2h}, \qquad \delta \approx \frac{L^2}{2R} \qquad \text{(bimetal strip, note 1)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `α` | linear expansion coefficient | K⁻¹ | Θ⁻¹ |
| `β` | volumetric expansion coefficient | K⁻¹ | Θ⁻¹ |
| `E` | Young's modulus | Pa | M L⁻¹T⁻² |
| `σ` | thermal stress | Pa | M L⁻¹T⁻² |
| `h` | bimetal layer thickness | m | L |

**Assumptions and validity.** `ΔL = αL₀ΔT` is first order in `ΔT` and assumes isotropic expansion and constant `α`. `β = 3α` holds exactly only in the isotropic small-strain limit. `σ = EαΔT` requires the rod to be **fully** restrained; a free rod develops no stress. Note 1's steel values: `α = 12×10⁻⁶ K⁻¹`, `E = 200 GPa` → `ΔT = 30 K` gives `σ = 72 MPa`.

**Common misconception.** "Heat makes the metal 'want' to expand, so it always pushes." A free rod expands with no force; only a constrained rod develops stress, and the sign depends on which side is fixed.

**Exam note.** Table values (note 1): `α` in 10⁻⁶ K⁻¹ — Pb 29, Al 24, brass 19, Cu 17, steel/concrete 12, glass 9, pyrex 3, invar 1.2. `β` for liquids in 10⁻⁶ K⁻¹ — ethanol 1100, gasoline 950, glycerin 500, water (20 °C) 210, mercury 180. Water's `β` is the anomaly (ice is less dense than water); the sea-level exam question uses `β_water = 2.1×10⁻⁴ K⁻¹`.

### 2.4 Heat transport

**Principle.** Energy moves from hot to cold by conduction (through a medium, no bulk motion), convection (with a moving fluid) and radiation (electromagnetic waves, no medium needed). A vacuum flask defeats all three.

**Governing equations.**

$$P = k\,A\,\frac{T_1 - T_2}{d} \qquad \text{(conduction, steady state, 1-D)}$$
$$P = \frac{A\,(T_1-T_2)}{\sum_i d_i/k_i} \qquad \text{(layers in series; } R = d/k\text{)}$$
$$P = h\,A\,(T_1 - T_2) \qquad \text{(convection; } h \text{ empirical, no closed-form law)}$$
$$P_{\text{net}} = \sigma\,\varepsilon\,A\,(T^4 - T_s^4) \qquad \text{(radiation)}$$
$$\lambda_{\max} = \frac{2898\ \mu\mathrm{m\cdot K}}{T} \qquad \text{(Wien, note 1)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `k` | thermal conductivity | W/(m·K) | M L T⁻³Θ⁻¹ |
| `h` | convection coefficient | W/(m²·K) | M T⁻³Θ⁻¹ |
| `ε` | emissivity (0–1) | – | dimensionless |
| `R` | thermal resistance (building R-value) | m²K/W | L²ΘM⁻¹T⁻² |
| `U` | U-value, `U = 1/R` | W/(m²·K) | M T⁻³Θ⁻¹ |

**Assumptions and validity.** Fourier's conduction law needs steady state and 1-D flow through a homogeneous slab; the transient "time to feel the frost" scales as `d²/α`. Radiative net power needs **both** temperatures in kelvin and the same `ε` for emission and absorption (Kirchhoff). Convection has no elementary formula — `h` is measured for the geometry.

**Common misconception.** "Metal conducts well so a metal pot is a good cooler." Metal conducts *heat* from the food to the outside — it cannot keep food cold; a cooler needs insulation (low `k`) and low `ε` (shiny).

**Exam note.** `k` values (W/(m·K)): Cu 400, Al 240, steel 50, ice 2.2, concrete/glass 0.8, brick 0.6, water 0.6, wood 0.12, neoprene foam 0.05, mineral wool 0.04, still air 0.026. Typical `h`: still air 5–10, forced 25–100, water 500–10 000 W/(m²·K).

### 2.5 Kinetic theory of gases and the ideal gas law (Bridge)

**Principle.** A gas is a large number of molecules in random motion, with negligible intermolecular forces and negligible volume. Pressure is the momentum flux of molecular impacts on a wall.

**Governing equations.**

$$pV = N k_B T \qquad \text{(FUNDAMENTAL LAW: ideal gas)}$$
$$pV = n R T, \qquad R = N_A k_B = 8{,}314\ \mathrm{J/(mol\cdot K)} \qquad \text{(FUNDAMENTAL LAW)}$$
$$\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2} \qquad \text{(combined gas law, constant } n\text{)}$$
$$\left(p + a\frac{n^2}{V^2}\right)(V - nb) = nRT \qquad \text{(van der Waals: } a\text{ attractions, } b\text{ excluded volume)}$$
$$\frac{1}{2}m\langle v^2\rangle = \frac{3}{2}k_B T \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$f(v) = 4\pi\left(\frac{m}{2\pi k_B T}\right)^{3/2} v^2 e^{-m v^2/(2k_B T)} \qquad \text{(Maxwell–Boltzmann, } \int f\,dv = 1\text{)}$$
$$v_p = \sqrt{\frac{2k_B T}{m}}, \quad v_{\text{mean}} = \sqrt{\frac{8k_B T}{\pi m}}, \quad v_{\text{rms}} = \sqrt{\frac{3k_B T}{m}} \qquad \text{(MATHEMATICAL IDENTITY)}$$
$$\lambda_{\text{mfp}} = \frac{1}{\sqrt{2}\,\pi d^2 N/V} = \frac{k_B T}{\sqrt{2}\,\pi d^2 p} \qquad \text{(mean free path)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `p` | pressure | Pa | M L⁻¹T⁻² |
| `V` | volume | m³ | L³ |
| `n` | amount of substance | mol | N |
| `N` | number of molecules | – | dimensionless |
| `T` | absolute temperature | K | Θ |
| `k_B` | Boltzmann constant | J/K | M L²T⁻²Θ⁻¹ |
| `f(v)` | speed distribution (normalised) | (m/s)⁻¹ | T L⁻¹ |
| `λ` | mean free path | m | L |

**Assumptions and validity.** The ideal gas law needs dilute gas, negligible interaction energy, elastic collisions, classical regime. `M` must be entered in **kg/mol** when used with `R` (note 2's warning). `½m⟨v²⟩ = 3/2 k_B T` holds for translational degrees of freedom only. The MB distribution ignores quantum statistics and interactions.

**Common misconception.** "The most probable speed is the average speed." They differ: `v_p : v_mean : v_rms = 1 : 1.13 : 1.22`.

**Exam note.** Molar masses: He 4.0, N₂ 28.0, O₂ 32.0, air 29.0, CO₂ 44.0, H₂O 18.0 g/mol. Air at 1 atm, 20 °C: `λ = 66 nm`, collision time `τ = 0.14 ns`.

### 2.6 First law of thermodynamics and thermodynamic processes

**Principle.** Energy conservation for a system with heat and work as the only energy transfer modes. Internal energy is a state function; heat and work are path quantities.

**Governing equations.**

$$\Delta E_{\text{int}} = Q - W \qquad \text{(FUNDAMENTAL LAW)}$$
$$W = \int_{V_1}^{V_2} p\,dV \qquad \text{(quasi-static, path integral)}$$
$$E_{\text{int}} = \frac{d}{2}nRT, \qquad \Delta E_{\text{int}} = nC_V\Delta T \qquad \text{(DERIVED: } d \text{ quadratic degrees of freedom)}$$
$$Q_p = nC_p\Delta T, \qquad C_p = C_V + R, \qquad \gamma = \frac{C_p}{C_V} = \frac{d+2}{d} \qquad \text{(DERIVED)}$$
$$W = nRT\ln\frac{V_2}{V_1} \quad\text{(isothermal ideal gas)} \qquad \text{(DERIVED)}$$
$$pV^\gamma = \text{const}, \qquad TV^{\gamma-1} = \text{const} \quad\text{(adiabatic, reversible/quasi-static)} \qquad \text{(DERIVED)}$$
$$W = -nC_V\Delta T = \frac{p_1V_1 - p_2V_2}{\gamma-1} \quad\text{(adiabatic)} \qquad \text{(DERIVED)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `E_int` | internal energy | J | M L²T⁻² |
| `Q` | heat into the system | J | M L²T⁻² |
| `W` | work done by the system | J | M L²T⁻² |
| `C_V`, `C_p` | heat capacities at constant V / p | J/(mol·K) | L²T⁻²Θ⁻¹ mol⁻¹ |
| `γ` | ratio of heat capacities | – | dimensionless |

**Assumptions and validity.** `ΔE_int = Q − W` requires that no mass crosses the boundary and that kinetic and potential energy of the system are unchanged. The work integral `∫p dV` requires a **quasi-static** (internally balanced, slow) path so the gas pressure equals the external pressure plus a vanishing difference. `pV^γ = const` requires a **reversible** (quasi-static and frictionless) adiabatic path — it fails for free expansion, for which `Q = W = 0` yet `pV^γ` changes.

**Common misconception.** "Heat is stored in the gas." Heat is transfer, not content; over a full cycle `ΔE_int = 0` so `Q_net = W_net`, and the heat that was absorbed is exactly what leaves, less the work.

**Exam note.** Process table to memorise (note 3 and note 4):

| Process | Constraint | `W` | `Q` | `ΔE_int` | Relation |
|---|---|---|---|---|---|
| Isochoric | `dV = 0` | 0 | `nC_V dT` | `nC_V dT` | `p/T = const` |
| Isobaric | `dp = 0` | `p dV` | `nC_p dT` | `nC_V dT` | `V/T = const` |
| Isothermal | `dT = 0` | `nRT ln(V₂/V₁)` | `= W` | 0 | `pV = const` |
| Adiabatic | `dQ = 0` | `−nC_V dT` | 0 | `nC_V dT` | `pV^γ = const` |

`γ`: monatomic 5/3, diatomic 7/5, triatomic 4/3.

### 2.7 Second law, engines, Carnot and entropy

**Principle.** Heat flows spontaneously from hot to cold and no cyclic device can convert heat entirely into work. Entropy is a state function whose total never decreases.

**Governing equations.**

$$W = Q_h - Q_c \qquad\text{(energy balance of a cycle)}$$
$$e = \frac{W}{Q_h} = 1 - \frac{Q_c}{Q_h} \qquad\text{(efficiency)}$$
$$K_{\text{ref}} = \frac{Q_c}{W}, \qquad K_{\text{HP}} = \frac{Q_h}{W} = K_{\text{ref}} + 1 = \frac{1}{e} \qquad\text{(same cycle run backwards)}$$
$$e_C = 1 - \frac{T_c}{T_h} \qquad\text{(Carnot bound)}$$
$$K_{\text{ref},C} = \frac{T_c}{T_h - T_c}, \qquad K_{\text{HP},C} = \frac{T_h}{T_h - T_c}$$
$$\Delta S = \int \frac{dQ_{\text{rev}}}{T}, \qquad \Delta S = \frac{Q}{T} \;\text{(isothermal reversible)} \qquad\text{(FUNDAMENTAL LAW for entropy)}$$
$$\Delta S = mc\ln\frac{T_2}{T_1}, \qquad \Delta S = \frac{mL}{T}, \qquad \Delta S = nR\ln\frac{V_2}{V_1}$$
$$\Delta S_{\text{univ}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} \ge 0 \qquad\text{(FUNDAMENTAL LAW: second law)}$$
$$S = k_B\ln\Omega \qquad\text{(Boltzmann)}$$
$$\Delta S_{\text{univ}} = Q\left(\frac{1}{T_c} - \frac{1}{T_h}\right) \quad\text{(heat } Q \text{ transferred across } \Delta T\text{)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `Q_h`, `Q_c` | heat taken from / rejected to the hot and cold reservoirs | J | M L²T⁻² |
| `e` | thermal efficiency | – | dimensionless |
| `K` | coefficient of performance | – | dimensionless |
| `S` | entropy | J/K | M L²T⁻²Θ⁻¹ |
| `Ω` | number of microstates | – | dimensionless |

**Assumptions and validity.** `ΔS = Q/T` holds only for a **reversible isothermal** transfer; for an irreversible process `ΔS ≥ Q/T`. `ΔS = ∫dQ_rev/T` requires a reversible path between the same two states; for an irreversible path, compute the state-function change along any *reversible* path. `e_C` is an upper bound, attained only by a reversible Carnot engine operating between two fixed reservoirs. `K_{HP} = 1/e` holds for the *same* cycle run in reverse.

**Common misconception.** "Entropy always decreases, that's the second law." The system's entropy can decrease (freezing, isothermal compression); only the *total* entropy of system + surroundings is non-decreasing. Equality holds only for a reversible process.

**Exam note.** Exam papers repeatedly ask for `ΔS_univers` signs and for the COP of refrigerators; `K_{HP} = K_{ref} + 1` is the single most-tested relation in this block.

---

## 3. Equation catalogue

| Symbol | Equation | Physical meaning | SI unit | Dimension | Validity condition | Where derived |
|---|---|---|---|---|---|---|
| `T` | `T[K] = t[°C] + 273.15` | absolute temperature | K | Θ | exact by definition | convention |
| `ΔT` | `ΔT[K] = Δt[°C]` | temperature difference | K | Θ | exact | convention |
| `t_F` | `t_F = 1.8 t_C + 32` | Fahrenheit scale | °F | Θ | exact | convention |
| `ΔL` | `ΔL = α L₀ ΔT` | linear expansion | m | L | isotropic solid, small ΔT, α constant | note 1 (1.2) |
| `ΔV` | `ΔV = β V₀ ΔT` | volume expansion | m³ | L³ | isotropic, small ΔT | note 1 (1.3) |
| `β` | `β = 3α` | volumetric vs linear coefficient | K⁻¹ | Θ⁻¹ | isotropic limit only | note 1 |
| `σ` | `σ = E α ΔT` | thermal stress in a restrained rod | Pa | M L⁻¹T⁻² | full restraint, elastic | note 1 (1.4) |
| `R_bimetal` | `1/R = 3(α₂−α₁)ΔT/(2h)`, `δ ≈ L²/(2R)` | bimetal deflection | m⁻¹, m | L⁻¹, L | thin layers, small ΔT | note 1 (1.5) |
| `Q` | `Q = m c ΔT` | heat to change temperature | J | M L²T⁻² | constant c, no phase change, no losses | note 1 (1.6) |
| `Q` | `Q = n C ΔT`, `C = M c` | molar form | J | M L²T⁻² | as above | note 1 (1.7) |
| `ΣQ` | `Σᵢ Qᵢ = 0` | calorimetry balance | J | M L²T⁻² | isolated system, equilibrium reached | note 1 (1.7) |
| `Q` | `Q = m L` | latent heat | J | M L²T⁻² | isothermal phase change | note 1 (1.8) |
| `P` | `P = k A (T₁−T₂)/d` | conductive power | W | M L²T⁻³ | steady state, 1-D slab | note 1 (1.9) |
| `R` | `R = d/k`, `U = 1/R` | insulation value | m²K/W | L²ΘM⁻¹T⁻² | per area, per layer | note 1 (1.10) |
| `P` | `P = A(T₁−T₂)/Σ(dᵢ/kᵢ)` | layers in series | W | M L²T⁻³ | steady state, no contact resistance | note 1 (1.10) |
| `P` | `P = h A (T₁−T₂)` | convective power | W | M L²T⁻³ | empirical `h` for the geometry | note 1 |
| `P` | `P = σ ε A (T⁴ − T_s⁴)` | net radiative power | W | M L²T⁻³ | T in K, same ε in/out | note 1 (1.11),(1.12) |
| `λ_max` | `λ_max = 2898 µm·K / T` | peak wavelength | m | L | Wien's displacement law | note 1 |
| `pV` | `pV = N k_B T` | ideal gas, microscopic | Pa·m³ | M L²T⁻² | dilute, classical | note 2 (2.1) |
| `pV` | `pV = nRT` | ideal gas, macroscopic | Pa·m³ | M L²T⁻² | same | note 2 (2.2) |
| `p₁V₁/T₁` | `= p₂V₂/T₂` | combined gas law | Pa·m³/K | M L²T⁻³Θ⁻¹ | n constant | note 2 (2.3) |
| `p,V` | `(p + a n²/V²)(V − nb) = nRT` | van der Waals | Pa·m³ | M L²T⁻² | dilute real gas, first correction | note 2 (2.4) |
| `⟨v²⟩` | `½m⟨v²⟩ = 3/2 k_B T` | translational KE per molecule | J | M L²T⁻² | classical, monatomic translational | note 2 (2.6) |
| `f(v)` | `4π(m/2πk_BT)^{3/2} v² e^{−mv²/(2k_BT)}` | speed distribution | (m/s)⁻¹ | T L⁻¹ | classical, non-degenerate | note 2 (2.8) |
| `v_p` | `√(2k_BT/m)` | most probable speed | m/s | L T⁻¹ | MB distribution | note 2 (2.9) |
| `v_mean` | `√(8k_BT/(πm))` | mean speed | m/s | L T⁻¹ | MB distribution | note 2 (2.9) |
| `v_rms` | `√(3k_BT/m)` | root-mean-square speed | m/s | L T⁻¹ | MB distribution | note 2 (2.9) |
| `C_V` | `C_V = (d/2) R` | molar heat capacity | J/(mol·K) | L²T⁻²Θ⁻¹mol⁻¹ | d quadratic degrees of freedom | note 2 (2.11) |
| `C_V` | `C_V = 3R/2 = 12.5` (mono), `5R/2 = 20.8` (dia) | special cases | J/(mol·K) | as above | monatomic/diatomic at room T | note 2 (2.10) |
| `λ` | `λ = 1/(√2 π d² N/V) = k_BT/(√2 π d² p)` | mean free path | m | L | hard spheres, dilute | note 2 (2.12) |
| `τ` | `τ = λ / v_mean` | mean collision time | s | T | — | note 2 (2.12) |
| `W` | `W = ∫ p dV` | work by the system | J | M L²T⁻² | quasi-static | note 3 (3.1) |
| `E_int` | `E_int = (d/2) nRT` | internal energy | J | M L²T⁻² | ideal gas | note 3 (3.2) |
| `ΔE_int` | `ΔE_int = n C_V ΔT` | internal energy change | J | M L²T⁻² | ideal gas | note 3 (3.2) |
| `ΔE_int` | `ΔE_int = Q − W` | first law | J | M L²T⁻² | closed system, no mass flow | note 3 (3.3) |
| `Q_p` | `Q_p = n C_p ΔT`, `C_p = C_V + R` | isobaric heat | J | M L²T⁻² | ideal gas | note 3 (3.4) |
| `γ` | `γ = C_p/C_V = (d+2)/d` | heat-capacity ratio | – | – | ideal gas | note 3 (3.4) |
| `W_iso` | `W = nRT ln(V₂/V₁)` | isothermal work | J | M L²T⁻² | ideal gas, reversible | note 3 (3.5) |
| `pV^γ` | `pV^γ = const`, `TV^{γ−1} = const` | adiabatic relations | Pa·m^γ | — | reversible adiabatic ideal gas | note 3 (3.6) |
| `W_ad` | `W = −nC_VΔT = (p₁V₁ − p₂V₂)/(γ−1)` | adiabatic work | J | M L²T⁻² | reversible adiabatic | note 3 (3.7) |
| `W_cycle` | `W = ∮ p dV` = enclosed area | cycle work | J | M L²T⁻² | closed path in p–V | note 3 (3.1) |
| `W_cycle` | `W = (T_h − T_c) ΔS` | cycle work in T–S diagram | J | M L²T⁻² | reversible cycle | note 4 (fig. 4.2) |
| `e` | `e = W/Q_h = 1 − Q_c/Q_h` | efficiency | – | – | cyclic engine | note 4 (4.2) |
| `K` | `K_ref = Q_c/W`, `K_HP = Q_h/W = K_ref + 1 = 1/e` | COP | – | – | same cycle reversed | note 4 (4.3) |
| `e_C` | `e_C = 1 − T_c/T_h` | Carnot efficiency | – | – | reversible Carnot engine | note 4 (4.4) |
| `K_C` | `K_ref,C = T_c/(T_h−T_c)`, `K_HP,C = T_h/(T_h−T_c)` | Carnot COP | – | – | reversible Carnot device | note 4 (4.5) |
| `ΔS` | `ΔS = ∫ dQ_rev/T` | entropy change | J/K | M L²T⁻²Θ⁻¹ | reversible path | note 4 (4.6) |
| `ΔS` | `ΔS = Q/T` | isothermal entropy | J/K | as above | reversible isothermal only | note 4 (4.6) |
| `ΔS` | `ΔS = mc ln(T₂/T₁)` | heating a body | J/K | as above | constant c | note 4 (4.7) |
| `ΔS` | `ΔS = mL/T` | phase change | J/K | as above | isothermal | note 4 (4.7) |
| `ΔS` | `ΔS = nR ln(V₂/V₁)` | free expansion of ideal gas | J/K | as above | isothermal, ideal gas | note 4 (4.7) |
| `ΔS_univ` | `ΔS_univ = ΔS_sys + ΔS_surr ≥ 0` | second law | J/K | as above | isolated universe | note 4 (4.8) |
| `ΔS_univ` | `Q(1/T_c − 1/T_h)` | entropy from heat across ΔT | J/K | as above | two reservoirs | note 4 |
| `S` | `S = k_B ln Ω` | Boltzmann entropy | J/K | as above | isoenergetic ensemble | note 4 (4.9) |
| `m` | `m = Q_C/(c ΔT)` | cooling-water mass flow | kg | M | steady flow, c constant | weekly sheet 20260923-1 d) |
| `p̄` | `p̄ = (p_A + p_B)/2` on a straight p–V segment | mean pressure | Pa | M L⁻¹T⁻² | linear p(V) | note 3, Opg 1 |

---
## 4. Derivations

### D1. Ideal gas law from the kinetic model — `pV = Nk_B T`

**Starting point.** A gas of `N` molecules of mass `m` in a box of volume `V`, area `A` on the wall, colliding elastically and isotropically.

**Mathematical assumptions.** Molecular chaos (uncorrelated directions), elastic collisions (`v → v` in magnitude), negligible molecular volume, `T` uniform.

**Step-by-step algebra.**

1. Pressure from momentum flux. In time `Δt` a molecule with speed component `v_x` travels `v_x Δt` and makes `v_x Δt/(2L)` collisions with a wall of length `L`; each collision transfers momentum `2m v_x`. Momentum transferred per molecule per `Δt`:
   `Δp = (v_x Δt/(2L)) · 2m v_x = m v_x² Δt / L`.
2. With `N/2` molecules moving in the `+x` direction (and the same number in `−x`), the total force on the wall of area `A = L²`:
   `F = (N/2)·(m v_x² Δt/L)/Δt = N m v_x²/(2L)`.
3. Pressure `p = F/A = N m v_x²/(2L³) = N m ⟨v_x²⟩/(2V)`.
4. By isotropy `⟨v_x²⟩ = ⟨v_y²⟩ = ⟨v_z²⟩ = (1/3)⟨v²⟩`, so
   `p = N m ⟨v²⟩/(6V)`.
5. From equipartition-in-one-line (`½m⟨v²⟩ = 3/2 k_B T`, itself derived in D2) `m⟨v²⟩ = 3k_B T`, hence
   `p = N·3k_B T/(6V) = N k_B T/V`.

**Final expression.** `pV = N k_B T = nRT` with `R = N_A k_B = 8.314 J/(mol·K)`.

**Physical interpretation.** Pressure is not a "push of the gas"; it is the steady flux of molecular momentum to the wall. Temperature appears because the *typical* kinetic energy fixes the typical momentum flux.

**Where it breaks down.** Dense gases (excluded volume, `b`), strongly interacting gases (`a` in van der Waals), quantum degenerate gases (Bose/Fermi statistics), and any state where the wall is not in equilibrium with the gas (non-equilibrium pressure, effusion).

### D2. Equipartition and the heat capacity `C_V = (d/2)R`

**Starting point.** A molecule with `d` quadratic degrees of freedom (3 translational; +2 rotational if `T` is high enough; +1 vibrational kinetic and +1 vibrational potential when `T ≫ T_vib`).

**Mathematical assumptions.** Classical (`k_B T` ≫ quantisation spacing), equipartition holds per quadratic term, no interactions.

**Step-by-step algebra.**

1. Each independent quadratic term `½a x²` has average energy `½k_B T` (equipartition theorem).
2. Total energy per molecule `⟨E⟩ = (d/2) k_B T`.
3. For `N` molecules, `E_int = (d/2) N k_B T = (d/2) nRT`.
4. Definition of the molar heat capacity at constant volume: `C_V = (∂E_int/∂T)_V = (d/2)R`.
5. Therefore `ΔE_int = nC_V ΔT` — the path does not appear, because `E_int` is a state function.

**Final expression.** `C_V = (d/2)R`; monatomic `3R/2 = 12.5 J/(mol·K)`, diatomic `5R/2 = 20.8 J/(mol·K)`, nonlinear triatomic `3R = 24.9 J/(mol·K)` (`d = 6`: 3 translational + 3 rotational degrees of freedom, vibrations frozen out). Note that `4R/3` is the **ratio** `γ = C_p/C_V` for the triatomic gas, not a heat capacity — `C_V = (d/2)R = 3R` and `C_p = C_V + R = 4R`, so `γ = 4R/3R = 4/3`. Solids: `d = 6` (3 translational + 3 vibrational) → `C_V = 3R = 25 J/(mol·K)` (Dulong–Petit).

**Physical interpretation.** Every independent quadratic degree of freedom stores `½k_B T`; raising the temperature by `ΔT` adds `½k_B ΔT` per term, regardless of what the molecule is doing on average.

**Where it breaks down.** At low `T` rotational and vibrational modes freeze out (`C_V` drops below `d/2 R`); at very high `T` vibration contributes `R` per vibrational mode and `C_V` rises. Real molecules are not point masses with perfect quadratic potentials. This is why the exam always tells you the gas type.

### D3. `C_p = C_V + R` from the first law

**Starting point.** First law `ΔE_int = Q − W`; ideal gas `ΔE_int = nC_V ΔT`; isobaric path `W = p ΔV`.

**Mathematical assumptions.** Ideal gas, quasi-static isobaric process, constant heat capacities.

**Step-by-step algebra.**

1. At constant `p`, `ΔV = nR ΔT/p` (from `pV = nRT`), so
   `W = p ΔV = p·(nR ΔT/p) = nR ΔT`.
2. First law: `nC_V ΔT = Q_p − nR ΔT`.
3. Solve for `Q_p`: `Q_p = nC_V ΔT + nR ΔT = n(C_V + R)ΔT`.
4. Compare with the definition `Q_p = nC_p ΔT` → `C_p = C_V + R`.
5. Hence `γ = C_p/C_V = (C_V+R)/C_V = (d+2)/d`.

**Final expression.** `C_p = C_V + R`; `γ = 5/3` monatomic, `7/5` diatomic, `4/3` triatomic.

**Physical interpretation.** At constant pressure the gas must push the surroundings outward as it expands, so part of the supplied heat does work instead of raising the internal energy. `C_p > C_V` always, by exactly `R`.

**Where it breaks down.** For a real gas, `C_p − C_V` is not `R` but `V(∂p/∂T)_V` (generalised). For a condensed body, `C_p − C_V ≈ Vα²T/κ_T`, small but not zero.

### D4. Adiabatic relation `pV^γ = const`

**Starting point.** First law `dQ = 0`; `dE_int = nC_V dT`; work `W = ∫p dV`.

**Mathematical assumptions.** Ideal gas, constant `C_V` (hence constant `γ`), **reversible** (quasi-static and frictionless) adiabatic path.

**Step-by-step algebra.**

1. Adiabatic: `Q = 0` so `dE_int = −W`, i.e. `nC_V dT = −p dV`.
2. Ideal gas, differentiate: `p dV + V dp = nR dT` → `dT = (p dV + V dp)/(nR)`.
3. Substitute into (1): `C_V (p dV + V dp)/R = −p dV`.
4. Divide by `p` and use `C_V/R = 1/(γ−1)`:
   `dV/V + (1/(γ−1)) dp/p = 0`.
5. Integrate: `ln V + (1/(γ−1)) ln p = const` → `ln(pV^γ) = const` → `pV^γ = const`.
6. Combining with `pV = nRT`: `T V^{γ−1} = const` and `T^γ p^{1−γ} = const`.
7. Work along the path: `W = −nC_V ΔT = (p₁V₁ − p₂V₂)/(γ−1)`.

**Final expression.** `pV^γ = const`, `TV^{γ−1} = const`, `W = −nC_V ΔT`.

**Physical interpretation.** With no heat allowed in, the only way the internal energy can change is by work; compression raises `T`. Because `γ > 1`, the adiabat falls more steeply than the isotherm on a p–V diagram.

**Where it breaks down.** Free expansion: `Q = W = 0` and `ΔE_int = 0`, so `T` is constant, yet `pV` changes and `pV^γ` is violated — because the path is irreversible and `p` (gas) ≠ `p` (surroundings) during it. It also fails for real gases, for temperature-dependent `C_V`, and for a process with internal friction.

### D5. Carnot efficiency `e_C = 1 − T_c/T_h`

**Starting point.** A reversible engine between two reservoirs at `T_h` and `T_c`; the second law `ΔS_univers ≥ 0`, equality for reversible cycles.

**Mathematical assumptions.** Two reservoirs, quasi-static reversible isothermal branches at `T_h` and `T_c`, reversible adiabatic (isentropic) branches connecting them, no friction.

**Step-by-step algebra.**

1. Over one complete cycle the working substance returns to its initial state, so `ΔS_working = 0`.
2. Reversibility means the working substance receives `Q_h` at `T_h` and rejects `Q_c` at `T_c` with no entropy generation:
   `ΔS_working = −Q_h/T_h + Q_c/T_c = 0` → `Q_c/Q_h = T_c/T_h`.
3. Energy balance over the cycle: `W = Q_h − Q_c`.
4. Efficiency: `e = W/Q_h = (Q_h − Q_c)/Q_h = 1 − Q_c/Q_h = 1 − T_c/T_h`.

**Final expression.** `e_C = 1 − T_c/T_h`; running the cycle backwards gives `K_ref,C = T_c/(T_h − T_c)` and `K_HP,C = T_h/(T_h − T_c)`.

**Physical interpretation.** The Carnot efficiency is fixed by the two temperatures alone — no engine, however clever, can beat it. It is the reason a power plant is more efficient at high `T_h` and low `T_c`, and why the 2021-12 exam's "combined engine" question can only be answered once you know which sub-engine is the Carnot one.

**Where it breaks down.** For real (irreversible) engines `e < e_C`, always; the lost work is `T_c ΔS_univers`. `e_C` also says nothing about power — a Carnot engine running infinitesimally slowly produces no power at all.

### D6. Entropy of a heated body `ΔS = mc ln(T₂/T₁)`

**Starting point.** `dS = dQ_rev/T`; for a body of constant specific heat `dQ_rev = m c dT`.

**Mathematical assumptions.** Constant `c`; the body is internally equilibrated at each step; the heat is supplied reversibly (a sequence of reservoirs at `T − dT/2`).

**Step-by-step algebra.**

1. `dS = m c dT/T`.
2. Integrate: `ΔS = ∫_{T₁}^{T₂} m c dT/T = m c ln(T₂/T₁)`.
3. For a phase change at fixed `T`: `dS = dQ/T = mL/T` (constant `L`).
4. For a mixture (e.g. ice melting then warming): `ΔS = mL/T_melt + mc ln(T₂/T_melt)`.

**Final expression.** `ΔS = mc ln(T₂/T₁)`; `ΔS = mL/T`; combined `ΔS = mL/T_sm + mc ln(T₂/T_sm)`.

**Physical interpretation.** Entropy is not `Q/T` for a finite temperature change; the effective temperature is the logarithmic mean, and using `Q/T̄` with an arithmetic mean is wrong (it over- or under-estimates depending on the direction of heating).

**Where it breaks down.** `c` varying with `T` (real requirement: `ΔS = ∫ m c(T) dT/T`); phase transitions over a range of temperature; irreversible heating, where the *actual* `Q/T` is smaller than the state-function change.

### D7. Entropy generation from heat transfer across a finite `ΔT`

**Starting point.** Heat `Q` flows from a hot reservoir at `T_h` to a cold reservoir at `T_c`.

**Mathematical assumptions.** Two reservoirs large enough to hold their temperatures; no heat absorbed by the conductor; transfer is the only irreversible step.

**Step-by-step algebra.**

1. Hot reservoir loses `Q` at constant `T_h`: `ΔS_hot = −Q/T_h`.
2. Cold reservoir gains `Q` at constant `T_c`: `ΔS_cold = +Q/T_c`.
3. Conductor in steady state: `ΔS_conductor = 0` (same `Q` in and out, no state change).
4. `ΔS_univers = ΔS_hot + ΔS_cold = Q(1/T_c − 1/T_h)`.

**Final expression.** `ΔS_univers = Q(1/T_c − 1/T_h) = Q (T_h − T_c)/(T_h T_c) ≥ 0`.

**Physical interpretation.** The smaller the temperature difference, the smaller the entropy generated — heat transfer across a small `ΔT` is nearly reversible. This is exactly the mechanism the Carnot engine exploits (its isothermal branches are at the reservoir temperatures, so there is no finite-`ΔT` loss).

**Where it breaks down.** Adds irreversible contributions: friction in the working fluid, throttling, mixing of different gases, diffusion, Joule heating in a resistor.

### D8. Work in the T–S diagram: `W = (T_h − T_c) ΔS`

**Starting point.** A reversible cycle drawn as a rectangle in a T–S diagram (Carnot cycle): isotherms at `T_h` and `T_c` are horizontal, adiabats (isentropes, `Q = 0` → `dS = 0`) are vertical.

**Mathematical assumptions.** Reversible cycle; entropy is a state variable so the horizontal width `ΔS` is the same on both isotherms.

**Step-by-step algebra.**

1. Heat absorbed on the upper isotherm: `Q_h = T_h ΔS` (from `ΔS = Q/T` at constant `T`).
2. Heat rejected on the lower isotherm: `Q_c = T_c ΔS`.
3. Net work: `W = Q_h − Q_c = (T_h − T_c) ΔS`.
4. Efficiency: `e = W/Q_h = (T_h − T_c)/T_h = 1 − T_c/T_h` — the same result as D5, obtained geometrically.
5. The area of the T–S rectangle *is* the work; the area under the upper isotherm is `Q_h`, under the lower is `Q_c`. The upper isotherm cannot be lowered to `T = 0`, so `Q_c` can never be eliminated.

**Final expression.** `W = (T_h − T_c) ΔS`, `Q_h = T_h ΔS`, `Q_c = T_c ΔS`, `e = ΔT/ΔT_h`.

**Physical interpretation.** The T–S diagram makes the second law geometric: a cycle must enclose a non-negative area, and the efficiency is the ratio of two rectangles.

**Where it breaks down.** For an irreversible cycle the enclosed T–S area is the *total* heat `∮ δQ` and the area of the "reversible equivalent" (the same ΔS endpoints) is the maximum possible work — real work is strictly smaller.

---

## 5. Problem categories

Ten categories cover the whole block. Each gives the recognition cues, a method, the solution skeleton, a verification, the mistakes that actually lose marks, and one fully worked numerical example with its official answer.

### 5.1 Thermal expansion and thermal stress

- **Recognition.** "How much taller/longer does X become when the temperature changes", "will the rail crack", "find the stress in a constrained rod". Look for `α`, `β`, `E`, `L₀`.
- **Method.** Decide geometry: length → `ΔL = αL₀ΔT`; volume → `ΔV = βV₀ΔT`; constrained → `σ = EαΔT`. Always convert `ΔT` in K (equal to `Δt` in °C) and keep `α` in K⁻¹.
- **Solution steps.** (1) identify `L₀` and `ΔT`; (2) look up `α` for the material; (3) multiply; (4) if the problem asks about a *column of liquid*, use `β` and note that the height change follows `ΔL = βL₀ΔT` for a fixed cross-section, because `ΔV = AΔL`.
- **Verification.** For a 15 °C rise in steel (`α = 1.2×10⁻⁵ K⁻¹`) the fractional change is `1.8×10⁻⁴` — order-of-magnitude sanity: metals expand by roughly 0.01 % per 10 K.
- **Common mistakes.** Using `°C` in a formula that needs absolute temperature (none here, but `ΔT` must be a *difference*); using `α` where `β` is meant; forgetting `L₀` vs `L` (the law is linear in the *original* length); assuming a free rod develops stress.
- **Exam link.** 2017-05 Q13 (composite rod, conduction + expansion), 2024-12 Q11 (heating curve with a phase plateau, expansion of the substance).
- **Worked example (official answer).** *OpenStax ch. 1, Problem 50: how much taller does the 321 m Eiffel Tower become for `ΔT = 15 °C`, steel?* `ΔL = αL₀ΔT = (1.2×10⁻⁵ K⁻¹)(321 m)(15 K) = 0.058 m`. **Official answer: 0.058 m** (≈ 6 cm). A second official example, ch. 1 Problem 54: a 1.00 km column of water warmed by 1.00 °C with `β = 2.1×10⁻⁴ K⁻¹`. The official sheet writes `ΔL = βL₀ΔT = (2.1×10⁻⁴ /°C)(1×10³ m)(1.00 °C) = 2.1×10⁻² m` — **official answer 2.1×10⁻² m** — but that printed value contradicts the sheet's own substitution, which evaluates to `2.1×10⁻¹ m = 0.21 m` (see §12 item 12). Quote the sheet's `2.1×10⁻² m` as the official answer; the notebook's self-check asserts the substitution-consistent `0.21 m` and prints both.

### 5.2 Calorimetry, phase changes and mixing

- **Recognition.** "How much heat", "final temperature when two bodies are mixed", "how long to boil", "how much must evaporate".
- **Method.** Write `Σ Q_i = 0` (no losses), one term per body, `Q = mcΔT` with `ΔT` signed (`T_f − T_i`). Phase changes contribute `Q = ±mL` at the transition temperature.
- **Solution steps.** (1) list every body with `m`, `c`, `T_i`; (2) write the balance `Σ m c (T_f − T_i) = 0`; (3) solve for `T_f`; (4) check `T_f` lies between the initial temperatures and that no body crossed a phase point in the interval (if it did, split the calculation).
- **Verification.** The heat gained by the cold body equals the heat lost by the hot one, to the digits given. `T_f` must lie between `T_i` values; if it does not, a sign is wrong.
- **Common mistakes.** Mixing °C and K in `Q = mcΔT` (harmless for a difference, fatal elsewhere); forgetting the container's own heat capacity; using `c` of the solid phase for liquid water; treating evaporation as `mcΔT` instead of `mL_v`.
- **Exam link.** 2025-06 Q14 (boil 2.3 L of water on a 1.5 kW stove) and Q15 (conduction through a steel pan base) — both from the **4-hour course-10062** version of the 2 June 2025 test; 2025-12 Q10 (refrigerator cooling and freezing a mass of water).
- **Worked example (official answer).** *OpenStax ch. 1, Problem 74: a 0.750 kg aluminium pot holding 2.50 kg of water goes from 30.0 °C to boiling, then 0.750 kg of water boils away; rate of heat transfer 500 W.* Heat water `2.50·4186·70 = 732 550 J`; heat aluminium `0.750·900·70 = 47 250 J`; evaporate `0.750·2 256 000 = 1 692 000 J`; total `2 471 800 J`. Time `= 2 471 800/500 = 4943.6 s`. **Official answers: (a) 2.47 MJ; (b) 4.94×10³ s.**
  A second official example with a "false-friend" twist: ch. 1 Problem 80 (coffee evaporating to cool itself) — **official answer 33.0 g of coffee must evaporate**, and the official note is that neglecting the other heat losses and the mass change makes your answer *too high*.

### 5.3 Heat transport, insulation and radiation

- **Recognition.** "How fast does heat flow", "how thick must the insulation be", "how much is lost by radiation".
- **Method.** Choose the mechanism first: conduction (`k`, `d`), convection (`h`), radiation (`σ ε A (T⁴ − T_s⁴)`). For walls use resistances in series: `R = d/k`, `P = AΔT/R_total`.
- **Solution steps.** (1) convert all temperatures to K for radiation; (2) compute the per-layer resistance `d_i/k_i` and sum; (3) `P = A(T_in − T_out)/ΣR`; (4) for the required thickness, invert: `d = k R P/(A ΔT)`.
- **Verification.** Dimension check: `kAΔT/d` has units `W/(m·K)·m²·K/m = W`. Limiting check: `d → 0` gives `P → ∞`; `d → ∞` gives `P → 0`; doubling `d` halves `P` but quadruples the settling time (`d²`).
- **Common mistakes.** Using °C in `T⁴`; using the U-value where the R-value belongs (`U = 1/R`, not `U = R`); forgetting that the transient time scales with `d²`; assuming a metal vessel is a good insulator.
- **Exam link.** 2017-05 Q13 (copper + aluminium rod, series conduction); 2025-06 Q15 (heat through a steel pan base — the 4-hour course-10062 paper); 2025-06 Q12-adjacent items on power and rates.
- **Worked example (official answer).** *OpenStax ch. 1, Problem 96: a walrus conducts 150 W through its blubber, core at 37.0 °C, water at −1.00 °C, surface area 2.00 m², `k` = 0.2 W/(m·K).* `d = kA(T₂−T₁)/(Q/t) = (0.2)(2.00)(38.0)/150 = 0.101 m`. **Official answer: 0.101 m = 10.1 cm.**
  Course-internal example (Danish note 4, Opg 6, official numbers): a copper rod between 400 K and 300 K carrying 120 J gives `ΔS_h = −0.30 J/K`, `ΔS_c = +0.40 J/K`, `ΔS_rod = 0`, `ΔS_univers = +0.10 J/K`.

### 5.4 Ideal-gas state changes (the combined gas law)

- **Recognition.** Two of `p`, `V`, `T` given, find the third; "a bag puffs up", "a bottle is stoppered and cooled"; anything with `pV = nRT`.
- **Method.** Write `p₁V₁/T₁ = p₂V₂/T₂` for a fixed amount of gas; use `pV = nRT` when `n` or `m` is involved. `T` must be in K.
- **Solution steps.** (1) list the two states; (2) identify the constant (usually `n`); (3) substitute; (4) solve the linear equation; (5) sanity-check the direction — cooling a fixed volume lowers the pressure, expanding at fixed `T` lowers the pressure.
- **Verification.** Dimensional analysis of `pV/T` (J/K per mole); check the sign of the change against the mechanism.
- **Common mistakes.** °C used as K (the classic exam trap — e.g. `T = 273.15 + t`); gauge vs absolute pressure (a gauge pressure of 0 is not 0 absolute); molar mass in g/mol inserted into a formula that needs kg/mol; `n` confused with the number of molecules `N`.
- **Exam link.** 2024-12 Q12 (ideal gas with `n`, `p`, `V` → `T`); 2025-12 Q11 (sealed snack bag at altitude); 2025-12 Q12 (5 mol H₂ vs 10 mol O₂ at equal `T` in identical containers).
- **Worked example (official answer).** *OpenStax ch. 2, Problem 20: a bag packed at 1.00 atm and 293 K (20 °C) opens at 303 K (30 °C) with 1.38 times the original volume.* `p₂ = p₁ (V₁/V₂)(T₂/T₁) = 1.00·(1/1.38)·(303/293) = 0.7494 atm`. **Official answer: 0.749 atm.** (The extracted statement has both temperatures blank and the working line garbled; only `293 K → 303 K` reproduces the official answer — see §12 item 13.)
  A course-internal example (weekly sheet 20260909-3, official numbers): `Opg. 18.58` at constant volume, `P₁ = 1.01×10⁵ Pa`, `T₁ = 550 K`, `T₂ = 300 K` → `P₂ = P₁T₂/T₁ = 5.53×10⁴ Pa`; with `M = 30.1 g/mol` the mass is **1.00 g** (the sheet also shows a superseded `1.83 g`).

### 5.5 Kinetic theory: speeds, kinetic energy and heat capacity

- **Recognition.** "rms speed", "average kinetic energy of the molecules in a room", "heat needed to warm a gas at constant volume", "fraction of molecules with speeds in a range".
- **Method.** Decide which of the three speeds is asked (`v_p`, `v_mean`, `v_rms`); use `m = M/N_A` with `M` in kg/mol; use `C_V = d/2 R` with the number of degrees of freedom of the gas; integrate the MB distribution numerically for fraction-of-molecules questions.
- **Solution steps.** (1) convert `M` to kg/mol and `T` to K; (2) `m = M/N_A`; (3) apply the speed formula; (4) for energy questions use `E = (3/2)Nk_BT = (3/2)pV` (note: the volume and pressure alone fix the energy — the temperature is redundant); (5) for heat capacity use `Q = nC_VΔT` at constant volume.
- **Verification.** `v_rms/v_p = √(3/2) = 1.22`; `v_mean/v_p = √(4/π) = 1.13`. For `E_trans = (3/2)pV` check the dimension: `Pa·m³ = J`. Sanity: a room's air contains `≈ 3×10⁻³ · pV/k_BT` molecules — a fraction of a mole, but `≈ 10⁵ J` of kinetic energy, which is why the temperature is irrelevant.
- **Common mistakes.** Using `M` in g/mol; picking `v_p` when `v_rms` was asked; applying `C_V = 3R/2` to a diatomic gas (air is diatomic at room temperature); forgetting that `v_rms` is the *quadratic mean*.
- **Exam link.** 2025-12 Q12 (H₂ vs O₂: same `T`, different molar mass → different speeds and different pressures); 2019-05 Q16 and 2020-05 Q15 (monoatomic ideal gas, `T`–`V` and `p`–`V` paths).
- **Worked example (official answer).** *OpenStax ch. 2, Problem 42: total translational kinetic energy of the air in a 23 m³ room at `p = 9.5×10⁴ Pa`, `T = 21 °C`.* `E = (3/2)pV = (3/2)(9.5×10⁴)(23) = 3.28×10⁶ J`. **Official answer: 3.28×10⁶ J, and the official note that the temperature is unnecessary.**
  Second official example, ch. 2 Problem 39: `v_rms` of helium at 5.00 K, `M = 4.003×10⁻³ kg/mol` → `v_rms = √(3RT/M) = 177 m/s`. **Official answer: 177 m/s.** Third, ch. 2 Problem 58: 1.5 mol air from 25 °C to 33 °C at constant volume → **249 J** (diatomic); the same for xenon → **150 J** (monatomic).

### 5.6 First law on p–V diagrams: work, heat, internal energy

- **Recognition.** "Work done along the path", "heat transferred", "change in internal energy", a p–V diagram with a cycle.
- **Method.** `W = ∫p dV` = signed area under the path; `ΔE_int = Q − W`; `ΔE_int` is the same for every path between the same two states; over a closed cycle `ΔE_int = 0`, hence `Q_net = W_net`.
- **Solution steps.** (1) write the first law for each leg separately; (2) compute `W` from the geometry (rectangle `pΔV`, triangle `½(p₁+p₂)ΔV`, logarithm `nRT ln(V₂/V₁)` for an isotherm); (3) use `ΔE_int` path-independence to close the loop; (4) check the cycle identity `Q_net = W_net`.
- **Verification.** Around a closed loop the sum of `ΔE_int` must be exactly zero — that is the strongest single check in the topic. For a cycle, `W_net` equals the enclosed area (positive for clockwise engines).
- **Common mistakes.** Sign of `W` (book convention: `W > 0` = work **by** the gas, so expansion is positive); treating `Q` as a state function; forgetting that `ΔE_int` is path-independent while `Q` and `W` are not; mis-reading which leg of a diagram is isobaric/isochoric.
- **Exam link.** 2020-05 Q15–Q18 (one p–V stem with three continuations: identify the processes, `T` at a point, total `ΔS`, work and heat); 2017-08 Q12–Q14 (p–V cycle for a monatomic gas; the Carnot-comparison item Q15 is a heat-pumps question).
- **Worked example (official answer).** *OpenStax ch. 3, Problem 45: gas expands along AB doing 20 J of work and absorbing 30 J of heat; along AC it does 40 J and absorbs 70 J; along BC (`V` constant) `W = 0`; from C to D 60 J of work is done on the gas.* Setting up `E = Q − W` for AB, AC, BC with `E_AB + E_BC = E_AC` gives `E_AB = 10`, `E_AC = 30`, `E_BC = 20 J`, so `Q_BC = 20 J`. For CDA, `E_CDA = −E_AC = −30 J` and `W_CDA = −60 J`, so `Q_CDA = E_CDA + W_CDA = −90 J`. **Official answers: (a) 20 J; (b) 90 J.**
  Second official example, ch. 3 Problem 28: work along the four paths of a p–V figure with `p₁ = 1.013×10⁵ Pa` → **a. 200 J; b. 400 J; c. 400 J; d. 600 J.** Third, ch. 3 Problem 57: isothermal AB doing 700 J → `Q_AB = 700 J`; adiabatic BC doing 400 J; CA rejecting 100 J → work done **on** the gas along CA is **500 J**.

### 5.7 Classifying processes and using the four-process table

- **Recognition.** "Is this path isobaric, isochoric, isothermal or adiabatic?", "which processes add heat?", "find `γ` from a log-log plot".
- **Method.** Identify the constraint from the shape of the path in the given diagram (`p–V` or `T–V`), then apply the row of the process table in section 2.6. For `γ` from data: `ln p` vs `ln V` has slope `−1` (isothermal) or `−γ` (adiabatic).
- **Solution steps.** (1) read off what is constant; (2) write the constraint (`dV = 0`, `dp = 0`, `dT = 0`, `dQ = 0`); (3) pull `W`, `Q`, `ΔE_int` from the table; (4) for `γ` from a table of `(p, V)`, take logs and fit a straight line.
- **Verification.** Consistency checks: isothermal ⇒ `ΔE_int = 0` and `Q = W`; adiabatic ⇒ `Q = 0` and `ΔE_int = −W`; isochoric ⇒ `W = 0`; isobaric ⇒ `Q = nC_pΔT`. On a `T–V` diagram an isobar is a straight line through the origin and an isotherm a hyperbola.
- **Common mistakes.** Reading a `p–V` diagram's *curvature* as "isothermal" when the axis is `T–V`; confusing "adiabatic" with "isochoric"; forgetting that an isothermal process of an ideal gas has `Q = W`, not `Q = 0`.
- **Exam link.** 2019-05 Q16–Q19 (a `T–V` diagram with an isobar, an isochore and an adiabatic return), 2025-06 Q16–Q17 (a p–V cycle with `T_B` given — the **4-hour course-10062** version of the 2 June 2025 test, see §11.2), 2025-12 Q13 (isobaric vs isothermal vs adiabatic expansion of the same ideal gas).
- **Worked example (official answer).** *OpenStax ch. 3, Problem 65: 400 J of heat added slowly to 10 mol of an ideal monatomic gas whose temperature rises by 10 °C — find the work done on the gas.* `ΔE_int = nC_VΔT = 10·(3/2)·8.314·10 = 1247 J`; `W = Q − ΔE_int = 400 − 1247 = −846.5 J`. **Official answer: 850 J** (i.e. 850 J of work is done **on** the gas; the official sheet prints `W = −846.5 J` with `W` defined as work by the gas — quote the official number, but state the sign convention).
  Second official example, ch. 3 Problem 69: fit `p(V)` for a quasi-static adiabatic expansion with `curve_fit` → **γ = 1.39 ± 0.04**, which the official solution identifies as a **diatomic** gas (`γ ≈ 7/5`).

### 5.8 Engines, Carnot efficiency and the second law

- **Recognition.** "Efficiency", "maximum possible work", "combined engine", "power plant", "how much heat is rejected".
- **Method.** Write the cycle energy balance `W = Q_h − Q_c`, the efficiency `e = W/Q_h`, and — when the device is Carnot or the question asks for a *maximum* — `e_C = 1 − T_c/T_h`. Use `T` in kelvin.
- **Solution steps.** (1) identify `T_h`, `T_c`, `Q_h`; (2) if a maximum is asked, compute `e_C` first and multiply: `W_max = Q_h e_C`, then `Q_c = Q_h − W`; (3) if a real engine's `e` is given, `Q_h = W/e` and `Q_c = Q_h − W`; (4) for a combined engine, find the efficiency of the *cascade* from the total heat in and total work out, then check it against the Carnot limit of the extreme temperatures.
- **Verification.** `e < 1`; `0 < e < e_C` for any real engine; `Q_c ≥ 0`; for a combined engine the overall efficiency lies between the efficiencies of its parts and below `e_C(T_h, T_c)`.
- **Common mistakes.** Using °C in `1 − T_c/T_h` (fatal: `T_c/T_h` must use kelvin); confusing `Q_h` and `Q_c`; assuming "efficiency" means Carnot efficiency when the question just says "an engine"; forgetting that `Q_c` is a magnitude, not a signed quantity.
- **Exam link.** 2024-12 Q13 (freezer compared with a Carnot refrigerator), 2024-12 Q16 (combined engine), 2025-06 Q19 (device with `T_h`, `T_c`, `Q_h`, `W` given — the **4-hour course-10062** version of the 2 June 2025 test), 2017-08 Q15 (Carnot limit between the min and max temperatures of a cycle).
- **Worked example (official answer).** *OpenStax ch. 4, Problem 39: an engine between 20 °C and 200 °C extracts 1000 J per cycle from the hot reservoir — maximum work, and heat exhausted to the cold reservoir.* `e_C = 1 − 293.15/473.15 = 0.3804`; `W = 1000·0.3804 = 380.4 J`; `Q_c = 1000 − 380.4 = 619.6 J`. **Official answers: (a) 381 J; (b) 619 J.**
  Second official example, ch. 4 Problem 23: 100.0 J of work, 50.0 J discharged → `Q_h = 150 J`, `e = 100/150 = 2/3`. **Official answer: 0.667.**
  Course-internal official example (Danish note 4, Opg 4): a Carnot machine delivering 500 J while taking at most 1500 J from a 400 °C reservoir requires the cold reservoir to be at most `T_c = 673·(1−1/3) = 449 K = 176 °C`; with 20 °C cooling water instead, `Q_h = 886 J` and `Q_c = 386 J`.

### 5.9 Refrigerators and heat pumps

- **Recognition.** "Coefficient of performance", "how much heat is removed", "open fridge door", "does the kitchen warm up".
- **Method.** `K_ref = Q_c/W` (heat removed per unit work), `K_HP = Q_h/W` (heat delivered per unit work), `Q_h = Q_c + W`, and `K_HP = K_ref + 1 = 1/e` for the same cycle run backwards. For the Carnot bounds use `K_ref,C = T_c/(T_h − T_c)` and `K_HP,C = T_h/(T_h − T_c)`.
- **Solution steps.** (1) decide which `K` is wanted from the wording ("cools" → `K_ref`; "heats" → `K_HP`); (2) write `Q_h = Q_c + W`; (3) solve; (4) for a Carnot comparison compute the ideal `K` and quote the ratio as a percentage (the 2024-12 Q13 format).
- **Verification.** `K_HP > 1` always; `K_ref` may be below 1 for a badly designed device; a real device's `K` must be below the Carnot `K`; energy check `Q_h = Q_c + W` must close.
- **Common mistakes.** Using `K_ref` where `K_HP` is wanted (they differ by exactly 1); forgetting that `K` is dimensionless but the COP of a real fridge is usually 2–4, not 10⁴; mixing up "efficiency" and "COP" (a COP may exceed 1 legitimately, an efficiency may not).
- **Exam link.** 2024-12 Q13 (freezer vs Carnot refrigerator, 60 W vs 192 W), 2024-12 Q17 (heat pump with `K_HP = 4.3` used as a refrigerator), 2025-12 Q10 (fridge with `P = 150 W`, `K_ref = 2.50`) and Q14 (heat pump statement question).
- **Worked example (official answer).** *OpenStax ch. 4, Problem 30: a refrigerator removes 500 J from the cold reservoir and discharges 800 J to the hot reservoir per cycle.* `W = 800 − 500 = 300 J`; `K_ref = 500/300`. **Official answers: (a) 1.67; (b) 300 J.**
  Course-internal official example (Danish note 4, Opg 2–3): an engine giving 450 J per cycle at `e = 0.25` has `Q_h = 600 J`, `W = 150 J`; run backwards, `K_HP = 600/150 = 4.0` and `K_ref = 450/150 = 3.0`. A 150 W compressor with `K_ref = 3.2` removes **480 W** and delivers **630 W** to the kitchen — so an open fridge door net-heats the kitchen by exactly the 150 W of compressor power.

### 5.10 Entropy and the second law

- **Recognition.** "Entropy change", "total entropy", "is this process allowed", "which process generates entropy".
- **Method.** `ΔS` of the system is a state function: pick a convenient **reversible** path and integrate `dQ_rev/T`. Then compute `ΔS_surroundings` (usually `∓Q/T_reservoir`) and add. `ΔS_univers ≥ 0` is the verdict.
- **Solution steps.** (1) identify the two states; (2) choose a reversible path (constant `T`, constant `p`, isothermal ideal-gas expansion, or a phase change plus warming); (3) `ΔS_sys`; (4) `ΔS_surr = −Q_out/T_res` (or `+Q_in/T_res`); (5) add, check the sign; (6) for a cycle, `ΔS_sys = 0` and any `ΔS_univers > 0` is generated entropy.
- **Verification.** `ΔS_univers ≥ 0` must hold; a reversible idealisation gives exactly 0; recompute `ΔS` by a second path when in doubt (e.g. `mc ln(T₂/T₁)` vs `nC_V ln(T₂/T₁) + nR ln(V₂/V₁)` for an ideal gas).
- **Common mistakes.** Using `Q/T` with the *final* or *initial* temperature for a finite `ΔT` (use the integral); applying `Q/T` to an irreversible transfer; forgetting that `ΔS` of the system can be negative while `ΔS_univers` is positive; treating entropy as "disorder".
- **Exam link.** 2020-05 Q17 (total `ΔS` over a four-leg path), 2019-05 Q19 (entropy generated per leg of a cycle), 2024-12 Q18 (isothermal compression of a gas: gas vs surroundings vs universe), 2024-12 Q11 (heating curve with a phase change).
- **Worked example (official answer).** *OpenStax ch. 4, Problem 57: 200 g of water at 0 °C brought into contact with an 80 °C reservoir.* Equilibrium: **80 °C for both**; heat transferred **6.70×10⁴ J**; `ΔS_water = +215 J/K`, `ΔS_reservoir = −190 J/K`, `ΔS_universe = +25 J/K`. **Official answers: 80 °C, 80 °C, 6.70×10⁴ J, 215 J/K, −190 J/K, 25 J/K.**
  Second official example, ch. 4 Problem 45: an ideal gas at 300 K compressed isothermally to one-fifth its volume: `Q = W = nRT ln(1/5) = −4014 J/mol`, so `ΔS/n = −4014/300 = −13.38 J/(K·mol)`. **Official answer: −13 J/(K·mol)** (the sheet's own working line prints `−13.38 J/K/mol`; its box rounds to `−13` — see §12 item 14). Third, ch. 4 Problem 44: isothermal reversible expansion at 27 °C doing 20 J of work → `ΔS = Q/T = 20/300.15`. **Official answer: 0.067 J/K.** Fourth, ch. 4 Problem 47: the rod in steady state has `ΔS = 0`, `ΔS_hot = −Q/T_h`, `ΔS_cold = +Q/T_c`, `ΔS_universe = Q(1/T_c − 1/T_h)`.
  Course-internal official example (weekly sheet 20260923-2): 1 kg of water heated from 0 °C to 100 °C, `c = 4190 J/(kg·K)` → `ΔS = 1.00·4190·ln(373.15/273.15) = 1.31×10³ J/K`.

---
## 6. Common misconceptions and traps

1. **"Heat is a substance stored in the body."** Heat is energy *in transit* caused by a temperature difference; a body at rest contains *internal energy*, never heat. Correct statement: `Q` is a process quantity that only exists across a boundary; `E_int` is a state quantity.
2. **"Adding heat always raises the temperature."** False at a phase change: the energy goes into breaking intermolecular bonds (`Q = mL` at constant `T`), and during a temperature rise the split between `ΔE_int` and `W` depends on the path. Correct statement: heat raises `T` only if the substance's phase does not change and the path allows it.
3. **"Celsius and Kelvin differ by a factor."** They differ by a fixed offset of 273.15; only *differences* are equal. Correct statement: `ΔT` in K equals `Δt` in °C, but an absolute temperature in any formula with `T⁴`, `T_h/T_c` or `pV/T` must be in kelvin.
4. **"A free rod heats up and therefore pushes against the walls."** A free rod expands with **zero** force. Correct statement: thermal stress `σ = EαΔT` appears only in a fully restrained body, and its sign depends on which end is fixed.
5. **"The pressure of a gas is the force the molecules exert because they are pushed by the walls."** Pressure is the *rate of momentum transfer* at a wall. Correct statement: `p = N m⟨v_x²⟩/(2V)`; it is a dynamical quantity, not a static push.
6. **"The most probable speed is the average speed."** They differ by a factor `√(4/π) ≈ 1.13`; `v_rms` exceeds both by `√(3/2) ≈ 1.22`. Correct statement: for N₂ at 300 K they are 422, 476 and 517 m/s.
7. **"`C_V` is a property of the gas."** It is a property of the gas *at a given temperature and in a given range of modes*. Correct statement: `C_V = (d/2)R` counts quadratic degrees of freedom; vibrational modes freeze out at low temperature.
8. **"Work done on the gas is positive."** In this course the convention is `ΔE_int = Q − W` with `W` the work done **by** the gas, so expansion is positive and compression negative. Correct statement: quote the convention with every answer — the 2017 and 2019 exam papers are full of "work done on the gas" phrasing that flips the sign.
9. **"Work is a state function."** It is not: it depends on the path (three paths between the same two states give 300, 500 and 700 J in note 3's first example). Only `ΔE_int` is path-independent. Correct statement: `W = ∫p dV` along the actual path.
10. **"Heat is a state function."** It is not, either. Correct statement: over a cycle `ΔE_int = 0`, hence `Q_net = W_net`, and the heat absorbed equals the heat rejected plus the work done.
11. **"An adiabatic process is an isochoric process."** They are unrelated constraints (`dQ = 0` versus `dV = 0`); an adiabatic process has `W = −ΔE_int` and `pV^γ = const`, an isochoric one has `W = 0`. Correct statement: identify the constraint from the diagram before writing anything.
12. **"`pV^γ = const` holds for every adiabatic process."** It requires a *reversible* adiabatic path. Correct statement: in a free expansion `Q = W = 0` and `T` is unchanged, yet `pV` changes, so `pV^γ` is violated — because the process is irreversible.
13. **"Entropy always increases."** The *system's* entropy can decrease (isothermal compression of a gas: `ΔS = −13.4 J/(mol·K)` in the official solution to ch. 4 Problem 45). Correct statement: `ΔS_univers = ΔS_sys + ΔS_surr ≥ 0`; equality only for a reversible process.
14. **"Entropy change of a heated body is `Q/T`."** Only for an isothermal reversible transfer. Correct statement: for a finite temperature change `ΔS = mc ln(T₂/T₁)`; using `Q/T̄` with an arithmetic mean `T̄` is wrong.
15. **"A refrigerator with an open door cools the kitchen."** It heats the kitchen. Correct statement: with the door open the cold reservoir is the room, so the net heat delivered is exactly the compressor power (150 W in note 4's example) — the room warms.
16. **"Carnot efficiency is the efficiency of a well-designed engine."** It is the *upper bound*, attained only by a reversible engine operating between two fixed reservoirs. Correct statement: `e ≤ e_C = 1 − T_c/T_h`; a real engine is strictly below it.
17. **"A COP greater than 1 means the device is better than 100 % efficient."** A COP is not an efficiency and is not bounded by 1. Correct statement: `K_HP = Q_h/W` may be 4, while the corresponding "efficiency" `1/K_HP` is 0.25.
18. **"A COP of a heat pump and a COP of a refrigerator are the same."** They differ by exactly 1: `K_HP = K_ref + 1 = 1/e`. Correct statement: read the wording — "cools" means `K_ref`, "heats" means `K_HP`.
19. **"Heat flows spontaneously from cold to hot sometimes."** It does not without work input. Correct statement: the second law forbids it; the price of moving heat uphill is the work `W = Q_h − Q_c`.
20. **"Metals make good coolers because they conduct heat well."** A metal vessel conducts heat from the contents to the surroundings. Correct statement: insulation means *low* `k` and *low* `ε`; that is why a vacuum flask is shiny inside.
21. **"Doubling the thickness of a wall halves the heat loss and the wall feels warm just as fast."** The heat loss halves, but the settling time scales as `d²` and quadruples. Correct statement: `τ ∝ d²`; a 20 cm wall takes roughly 16 times as long as a 5 cm wall to "feel the frost".
22. **"Doubling the absolute temperature doubles the radiation."** It multiplies it by 16 (and by 256 for `T⁴` at four times the temperature). Correct statement: `P ∝ T⁴`, and `T` must be in kelvin.
23. **"Water expands like every other liquid when it freezes."** Water is the exception: it *contracts* on freezing, which is why ice floats and why pipes burst. Correct statement: `β_water = 2.1×10⁻⁴ K⁻¹` above 4 °C, and the density anomaly below it is a separate fact.
24. **"The molar mass in `R = 8.314` must be in g/mol."** It must be in **kg/mol**. Correct statement: `v_rms = √(3RT/M)` requires `M` in kg/mol; mixing units gives a factor-1000 error.
25. **"The temperature is needed to find the kinetic energy of the air in a room."** It is not: `E = (3/2)pV` (official answer to ch. 2 Problem 42). Correct statement: the temperature is redundant because `pV` already fixes `N` and `T` together.

---

## 7. Calculator specifications

All five follow the `Phys.calculator(spec)` contract in `project/docs/CONVENTIONS.md` §6: `solve(v)` returns `{ result, steps, method, warning }` on success and `{ error, steps }` on failure; every numeric field declares `min`/`max` *and* the `solve()` body re-validates independently (the headless harness calls `solve()` directly with the first numeric field set to `-123456789`); the physically-significant quantity is always the **first numeric field**; every result is recomputed from the entered values, never hard-coded; `steps` carry the intermediates and a verification; Enter is bound to Solve.

### 7.1 `thermo-ideal-gas-state`

- **Title.** Ideal-gas state solver (p, V, n, T) with gas-type heat capacities.
- **Governing equation.** `pV = nRT`, `R = 8.314 J/(mol·K)`, with `C_V = (d/2)R`, `C_p = C_V + R`, `γ = (d+2)/d` and `v_rms = √(3RT/M)`.
- **Input fields.**
  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `n` | Amount of substance | mol | 1.00 | 0.01 | 1×10⁻⁶ … 1×10⁴ |
  | `p` | Pressure | Pa | 1.013×10⁵ | 1 | 1×10⁻³ … 1×10⁸ |
  | `V` | Volume | m³ | 2.242×10⁻² | 0.001 | 1×10⁻⁹ … 1×10⁶ |
  | `T` | Temperature | K | 273.15 | 0.1 | 1 … 1×10⁵ |
  | `M` | Molar mass | kg/mol | 0.0280 | 0.0001 | 1×10⁻⁶ … 1 |
  | `gas` | Gas model (select) | – | diatomic | – | monatomic / diatomic / triatomic / air |
  | `solveFor` | Unknown to solve for (select) | – | T | – | p / V / n / T |
- **Unknown solved for.** The quantity named by `solveFor`; the other three are inputs.
- **Solve algorithm.** (1) Validate every numeric field against its range and reject `n ≤ 0`, `V ≤ 0`, `T ≤ 0`, `p ≤ 0`, `M ≤ 0` with a specific message. (2) Look up `d` from `gas`: monatomic 3, diatomic 5, triatomic 6, air 5. (3) Compute `C_V = (d/2)R`, `C_p = C_V + R`, `γ = C_p/C_V`. (4) Rearrange the ideal gas law for the requested unknown: `T = pV/(nR)`, `p = nRT/V`, `V = nRT/p`, `n = pV/(RT)`. (5) Compute the derived read-outs `v_rms = √(3RT/M)`, `v_mean = √(8RT/(πM))`, `v_p = √(2RT/M)`.
- **Validation rules.** Out-of-range message: `"Value for <label> must lie between <min> and <max> <unit>."` A non-positive `n`, `p`, `V`, `T` or `M` returns `"<label> must be strictly positive (an ideal-gas state needs a positive amount, pressure, volume, temperature and molar mass)."` A `solveFor` value that would make the unknown non-positive returns an error naming the offending input rather than returning a negative state.
- **Intermediate steps displayed.** `nRT`; the rearrangement used; the resulting value; `C_V`, `C_p`, `γ`; the three speeds; the molar-mass conversion reminder when `M` is entered in g/mol-sized numbers.
- **Explanation of method.** "Solve the ideal gas law `pV = nRT` for the requested unknown, then report the heat capacities of the chosen gas model. Temperatures must be in kelvin."
- **Verification.** (a) *Dimensional*: `pV` has units Pa·m³ = J and `nRT` has units mol·J/(mol·K)·K = J. (b) *Limiting*: for fixed `p`, `T` scales linearly with `V`; for fixed `V`, `p` scales linearly with `T`; `v_rms ∝ √T`. (c) *Consistency*: recompute `pV/(nRT)` from the solved state and display it as `1.000000` (a ratio printed next to the result).
- **Worked test case.** `n = 1.00 mol`, `p = 1.013×10⁵ Pa`, `V = 2.242×10⁻² m³`, `M = 0.0280 kg/mol`, gas = diatomic, solve for `T`. Expected: `T = 273.1 K`; `C_V = 20.8 J/(mol·K)`, `C_p = 29.1 J/(mol·K)`, `γ = 1.40`; `v_rms = 493 m/s`, `v_mean = 446 m/s`, `v_p = 422 m/s`; consistency ratio `pV/(nRT) = 1.000000`.

### 7.2 `thermo-heat-transfer`

- **Title.** Heat transport through a wall: conduction, radiation, or both.
- **Governing equations.** `P_cond = A(T_h − T_c)/Σ_i(d_i/k_i)`, `P_rad = σ ε A (T_h⁴ − T_c⁴)`, `σ = 5.67×10⁻⁸ W/(m²·K⁴)`, `R = d/k`, `U = 1/R`.
- **Input fields.**
  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `A` | Wall area | m² | 10.0 | 0.1 | 1×10⁻⁴ … 1×10⁴ |
  | `d1` | Layer 1 thickness | m | 0.20 | 0.001 | 1×10⁻⁵ … 10 |
  | `k1` | Layer 1 conductivity | W/(m·K) | 0.6 | 0.01 | 1×10⁻⁴ … 5000 |
  | `d2` | Layer 2 thickness | m | 0.10 | 0.001 | 1×10⁻⁵ … 10 (0 disables layer 2) |
  | `k2` | Layer 2 conductivity | W/(m·K) | 0.04 | 0.01 | 1×10⁻⁴ … 5000 |
  | `Th` | Hot-side temperature | K | 293.15 | 0.1 | 1 … 5000 |
  | `Tc` | Cold-side temperature | K | 268.15 | 0.1 | 1 … 5000 |
  | `eps` | Emissivity (radiation mode) | – | 0.90 | 0.01 | 0 … 1 |
  | `mode` | Transport mode (select) | – | conduction | – | conduction / radiation / both |
- **Unknown solved for.** The heat-transfer power `P` in W, plus the per-layer temperature drops in the conduction mode and the two individual powers in "both" mode.
- **Solve algorithm.** (1) Validate ranges; require `Th > Tc` (else error "Hot-side temperature must exceed the cold-side temperature."); require `A > 0`, `d1 > 0`, `k1 > 0`, `k2 > 0` whenever the corresponding layer is used. (2) Conduction: `R1 = d1/k1`, `R2 = d2/k2` (skip layer 2 if `d2 = 0`), `R_tot = R1 + R2`, `P = A(Th − Tc)/R_tot`; the drop across layer *i* is `ΔT_i = P R_i/A`. (3) Radiation: `P = σ ε A (Th⁴ − Tc⁴)`, computed only with kelvin. (4) "Both": `P = P_cond + P_rad`.
- **Validation rules.** `eps` outside 0–1 → `"Emissivity must lie between 0 and 1."`; `Th ≤ Tc` → the specific message above; any numeric field outside its declared range → `"Value for <label> must lie between <min> and <max> <unit>."`; a non-positive `A`, `d1` or `k1` → `"<label> must be strictly positive."`
- **Intermediate steps displayed.** `R1`, `R2`, `R_tot`, `P_cond`; the per-layer `ΔT_i` and the layer that dominates the loss; for radiation the two fourth powers `Th⁴` and `Tc⁴`; the separate `P_rad`; the summed `P`.
- **Explanation of method.** "Steady-state conduction through layers in series: the same power passes through every layer, so the thermal resistances add. Radiation is computed from the fourth powers of the absolute temperatures and added in parallel."
- **Verification.** (a) *Dimensional*: `kAΔT/d` → `W/(m·K)·m²·K/m = W`; `σεAT⁴` → `W/(m²·K⁴)·m²·K⁴ = W`. (b) *Limiting*: doubling `d1` halves `P_cond`; setting `eps = 0` kills `P_rad`; `Th = Tc` gives `P = 0` in both modes; `d2 → 0` leaves layer 1 alone. (c) *Internal*: the per-layer temperature drops must sum to `Th − Tc` — the calculator prints `ΣΔT_i` next to `Th − Tc` so the equality is visible.
- **Worked test case.** `A = 10.0 m²`, `d1 = 0.20 m`, `k1 = 0.6 W/(m·K)` (brick), `d2 = 0.10 m`, `k2 = 0.04 W/(m·K)` (mineral wool), `Th = 293.15 K`, `Tc = 268.15 K`, mode = conduction. Expected: `R1 = 0.333 m²K/W`, `R2 = 2.500 m²K/W`, `R_tot = 2.833 m²K/W`, `P = 10.0·25.0/2.833 = 88.2 W`; layer drops `ΔT1 = 2.94 K`, `ΔT2 = 22.06 K` (the insulation dominates), `ΣΔT_i = 25.00 K`.

### 7.3 `thermo-pv-cycle-work`

- **Title.** Work along a p–V path and the first-law closure of a cycle.
- **Governing equations.** `W = ∫p dV`; for a straight line `W = ½(p₁ + p₂)(V₂ − V₁)`; `ΔE_int = Q − W`; `ΔE_int = nC_VΔT`; over a cycle `ΣQ = ΣW`.
- **Input fields.**
  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `p1` | Initial pressure | Pa | 1.013×10⁵ | 100 | 1 … 1×10⁸ |
  | `V1` | Initial volume | m³ | 1.00×10⁻³ | 0.01×10⁻³ | 1×10⁻⁹ … 1 |
  | `p2` | Final pressure | Pa | 2.026×10⁵ | 100 | 1 … 1×10⁸ |
  | `V2` | Final volume | m³ | 3.00×10⁻³ | 0.01×10⁻³ | 1×10⁻⁹ … 1 |
  | `n` | Amount of gas | mol | 1.00 | 0.01 | 1×10⁻⁶ … 1×10⁴ |
  | `path` | Path shape (select) | – | straight | – | straight / isobaric-then-isochoric / isochoric-then-isobaric |
  | `process` | Process label (select) | – | isothermal | – | isothermal / adiabatic |
- **Unknown solved for.** The work `W` done **by** the gas along the path, the work done **on** the gas (`−W`), and — for the isothermal/adiabatic labels — the corresponding heat `Q` and `ΔE_int`; for the "isobaric-then-isochoric" and "isochoric-then-isobaric" shapes, the work of each leg.
- **Solve algorithm.** (1) Validate ranges; require `V2 > 0`, `V1 > 0`, `n > 0`. (2) Compute `T1 = p1V1/(nR)`, `T2 = p2V2/(nR)`. (3) Work: *straight* → `W = ½(p1+p2)(V2−V1)`; *isobaric-then-isochoric* → `W = p1(V2−V1)`; *isochoric-then-isobaric* → `W = p2(V2−V1)`. (4) `ΔE_int = nC_V(T2−T1)` with `C_V = 3R/2` for a monatomic gas (stated in the method text). (5) `Q = ΔE_int + W` (from `ΔE_int = Q − W`). (6) For the *isothermal* label, additionally report the log form `W = nRT₁ ln(V2/V1)` and warn if the two states have different temperatures; for the *adiabatic* label, report `W = (p1V1 − p2V2)/(γ−1)` with `γ = 5/3` and warn if `p1V1^γ ≠ p2V2^γ`.
- **Validation rules.** Out-of-range numeric fields → `"Value for <label> must lie between <min> and <max> <unit>."`; `n ≤ 0` → `"Amount of gas must be strictly positive."`; the *isothermal* label with `T2 ≠ T1` inside 1 % → **warning** (not an error): `"The two states differ in temperature by more than 1 %; the isothermal label and the straight-line work integral are then inconsistent."`; the *adiabatic* label with `|p1V1^γ − p2V2^γ| / (p1V1^γ) > 0.02` → **warning**: `"These two states do not lie on a common adiabat (pV^γ = const) for γ = 5/3."`
- **Intermediate steps displayed.** `T1`, `T2`, the mean pressure for the straight path (`(p1+p2)/2`), the work of each leg when there are two, `ΔE_int`, `Q`, and the second expression for `W` (log form or adiabatic form) next to the geometric one so the two can be compared.
- **Explanation of method.** "The work done by the gas is the signed area under the path in the p–V diagram. Draw the path, compute the area geometrically, then close the books with the first law `ΔE_int = Q − W`."
- **Verification.** (a) *Dimensional*: `pΔV` → Pa·m³ = J. (b) *Limiting*: `V2 → V1` gives `W → 0`; `p2 → p1` with a straight path gives the isobaric result. (c) *Cross-check*: for the straight path the calculator also evaluates `W` by the trapezoid rule on 1000 sample points and prints the relative difference, which must be below 10⁻⁶.
- **Worked test case.** `p1 = 1.013×10⁵ Pa`, `V1 = 1.00×10⁻³ m³`, `p2 = 2.026×10⁵ Pa`, `V2 = 3.00×10⁻³ m³`, `n = 1.00 mol`, path = straight, process = isothermal. Expected: `W = ½(1.013×10⁵ + 2.026×10⁵)(2.00×10⁻³) = 303.9 J`; `T1 = 121.4 K`, `T2 = 725.3 K`; `ΔE_int = 1·(3R/2)(725.3 − 121.4) = 7528 J`; `Q = 7832 J`; the isothermal cross-check `nRT₁ ln(V₂/V₁) = 131.6 J` is printed as a **mismatch warning** because the states are not at the same temperature.

### 7.4 `thermo-carnot-efficiency`

- **Title.** Carnot engine, refrigerator and heat-pump performance.
- **Governing equations.** `e_C = 1 − T_c/T_h`; `W = Q_h − Q_c`; `K_ref = Q_c/W`; `K_HP = Q_h/W = K_ref + 1 = 1/e`; `K_ref,C = T_c/(T_h − T_c)`; `K_HP,C = T_h/(T_h − T_c)`.
- **Input fields.**
  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `Th` | Hot-reservoir temperature | K | 600.0 | 1 | 1 … 1×10⁵ |
  | `Tc` | Cold-reservoir temperature | K | 300.0 | 1 | 1 … 1×10⁵ |
  | `Qh` | Heat absorbed per cycle | J | 1000.0 | 10 | 1×10⁻⁶ … 1×10¹² |
  | `mode` | Device (select) | – | engine | – | engine / refrigerator / heat-pump |
- **Unknown solved for.** For *engine*: `e_C`, `W_max = Q_h e_C`, `Q_c,min`. For *refrigerator*: `K_ref,C`, `W_min = Q_c(1/K_ref,C − 1)` given `Q_c = Q_h` is not applicable — so for the two COP modes the input `Qh` is reinterpreted as the heat moved per cycle (`Q_c` for a refrigerator, `Q_h` for a heat pump) and the label of the field changes accordingly.
- **Solve algorithm.** (1) Validate ranges; require `Th > Tc` else `"The hot reservoir must be warmer than the cold reservoir (Th > Tc)."`; require `Qh > 0`. (2) `e_C = 1 − Tc/Th`. (3) Engine: `W = Qh·e_C`, `Qc = Qh − W`. (4) Refrigerator: `K_C = Tc/(Th − Tc)`, `W = Q·(1/K_C − 1)` with `Q = Qc`; `Qh = Q + W`. (5) Heat pump: `K_C = Th/(Th − Tc)`, `W = Q·(1/K_C − 1)` with `Q = Qh`; `Qc = Q − W`. (6) Always report the *other* COP as well (`K_HP = K_ref + 1`) and the corresponding efficiency `e = 1/K_HP`.
- **Validation rules.** `Th ≤ Tc` → the message above; `Th − Tc < 1 K` → **warning**: `"The temperature difference is below 1 K; the Carnot COP becomes extremely large and is only a formal limit."`; `Qh ≤ 0` → `"Heat per cycle must be strictly positive."`; out-of-range numeric fields → `"Value for <label> must lie between <min> and <max> <unit>."`
- **Intermediate steps displayed.** `Tc/Th`, `e_C`, `W`, `Q_c` (engine) or `W`, `Q_h`/`Q_c` (refrigerator/heat pump), `K_C`, the companion `K`, and `e = 1/K_HP`.
- **Explanation of method.** "A Carnot device operating between two reservoirs has a performance fixed entirely by the two temperatures: the engine's efficiency is `1 − T_c/T_h`, and the refrigerator's and heat pump's coefficients of performance are `T_c/(T_h − T_c)` and `T_h/(T_h − T_c)`. Real devices do worse."
- **Verification.** (a) *Limiting*: `Tc → 0` gives `e_C → 1`, `K_ref,C → 0`, `K_HP,C → 1`; `Tc → Th` gives `e_C → 0` and `K → ∞` (the calculator prints the explicit limit). (b) *Internal*: `Qh = Qc + W` must close to within 10⁻⁹ relative; the calculator prints the residual `Qh − (Qc + W)`. (c) *Cross-check*: `K_HP − K_ref` must equal exactly 1 for the same cycle — displayed.
- **Worked test case.** `Th = 600 K`, `Tc = 300 K`, `Qh = 1000 J`, mode = engine. Expected: `e_C = 0.500`, `W = 500 J`, `Qc = 500 J`; the companion read-outs `K_ref,C = 1.000`, `K_HP,C = 2.000`, `K_HP − K_ref = 1`, residual `Qh − (Qc + W) = 0`.

### 7.5 `thermo-entropy-balance`

- **Title.** Entropy change of a system, its surroundings and the universe.
- **Governing equations.** `ΔS_sys = mc ln(T₂/T₁)` (constant `c`), `ΔS_sys = mL/T` (phase change), `ΔS_surr = −Q_out/T_res` (or `+Q_in/T_res`), `ΔS_univ = ΔS_sys + ΔS_surr ≥ 0`, and for an ideal gas `ΔS = nC_V ln(T₂/T₁) + nR ln(V₂/V₁)`.
- **Input fields.**
  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `m` | Mass of the substance | kg | 1.000 | 0.001 | 1×10⁻⁶ … 1×10⁶ |
  | `c` | Specific heat capacity | J/(kg·K) | 4186 | 1 | 1 … 1×10⁶ |
  | `T1` | Initial temperature | K | 273.15 | 0.01 | 1 … 1×10⁵ |
  | `T2` | Final temperature | K | 373.15 | 0.01 | 1 … 1×10⁵ |
  | `Tres` | Surrounding (reservoir) temperature | K | 293.15 | 0.01 | 1 … 1×10⁵ |
  | `L` | Latent heat of the phase change | J/kg | 0 | 1000 | 0 … 1×10⁷ |
  | `Tphase` | Temperature of the phase change | K | 0 | 0.01 | 0 (none) … 1×10⁵ |
  | `mode` | Heat-exchange mode (select) | – | heating | – | heating / cooling / reversible-isothermal |
- **Unknown solved for.** `ΔS_sys`, `ΔS_surr`, `ΔS_univ`, and the verdict (`reversible` when `ΔS_univ = 0`, `irreversible` when `ΔS_univ > 0`).
- **Solve algorithm.** (1) Validate ranges; `m ≤ 0` or `c ≤ 0` → `"Mass and specific heat capacity must be strictly positive."`; `T1, T2, Tres ≤ 0` → `"All temperatures must be strictly positive and in kelvin."`; `Tphase > 0` requires `Tphase` to lie between `T1` and `T2` (inclusive) else `"The phase-change temperature must lie between the initial and final temperatures."`; a phase change with `L > 0` but `Tphase = 0` → `"A non-zero latent heat needs a phase-change temperature."` (2) *Heating* (T2 > T1): `Q = m c (T2 − T1)`; if a phase change is present split the heat into `mL` at `Tphase` and `mc` for the two sensible legs, and integrate each leg. (3) *Cooling* (T2 < T1): `Q = −mc(T1 − T2)` is the heat leaving the system; `ΔS_surr = +|Q|/Tres`. (4) *Reversible-isothermal*: `Q = mc(T2 − T1)` with `T2 = T1` is impossible; instead the mode uses `ΔS_sys = mc ln(T2/T1)` and requires `Tres = T1 = T2`, else error `"Reversible isothermal transfer requires the reservoir and the system to be at the same temperature."` (5) *Free-expansion* of an ideal gas is **not** offered here, because it needs `n`, `V1` and `V2` rather than `m` and `c`; it is handled by the `thermo-pv-cycle-work` calculator and by exercise `T4-45`. (6) `ΔS_univ = ΔS_sys + ΔS_surr`; report the sign and the verdict.
- **Validation rules.** As listed in step (1); out-of-range numeric fields → `"Value for <label> must lie between <min> and <max> <unit>."`; `ΔS_univ < −1×10⁻⁹ J/K` → **error**: `"The computed total entropy change is negative, which violates the second law — check the signs of the heat and the reservoir temperature."`
- **Intermediate steps displayed.** The heat `Q` (with the phase-change split when relevant), `ln(T2/T1)`, `mL/Tphase` when a phase change is present, `ΔS_sys`, `ΔS_surr`, `ΔS_univ`, and the verdict line.
- **Explanation of method.** "The entropy of the system is a state function: evaluate it along a convenient reversible path. The surroundings are treated as a reservoir at `T_res`, so their entropy change is `∓Q/T_res`. The total change must not be negative."
- **Verification.** (a) *Limiting*: `T2 → T1` gives `ΔS_sys → 0`; `T_res → ∞` gives `ΔS_surr → 0`; `T_res = T1 = T2` gives `ΔS_univ = 0`. (b) *Sign*: heating a body in contact with a colder reservoir must give `ΔS_univ > 0` — the calculator prints the sign and a one-line verdict. (c) *Cross-check*: for a heating run the calculator also evaluates `ΔS_sys` with a 1000-step trapezoid integral of `mc dT/T` and prints the relative difference (must be below 10⁻⁶).
- **Worked test case.** `m = 1.000 kg`, `c = 4190 J/(kg·K)`, `T1 = 273.15 K`, `T2 = 373.15 K`, `Tres = 293.15 K`, `L = 0`, mode = heating. Expected: `Q = 1.000·4190·100.0 = 419 000 J`; `ΔS_sys = 1.000·4190·ln(373.15/273.15) = 1311.0 J/K`; `ΔS_surr = −419 000/293.15 = −1429.5 J/K`; `ΔS_univ = −118.5 J/K` — which is **negative**, so the calculator returns the **second-law error**: a single reservoir at 293.15 K cannot heat 1 kg of water from 0 °C to 100 °C spontaneously; the reservoir must be at least as hot as the water throughout (or the process must be driven). This is the intended teaching moment, and it is checked by a second test case with `Tres = 373.15 K`, which gives `ΔS_univ = 0` (reversible).

---
## 8. Simulation specifications

Three `Phys.canvasStage(canvas, opts)` stages. Each follows the CONVENTIONS §7 rules: axes labelled with units, a legend, live read-out in `.sim-readout`, a proper integrator where one exists, and an explicit analytic comparison drawn alongside the numerical result.

### 8.1 `thermo-pv-processes`

- **Purpose.** Let the student *draw* a thermodynamic process on a p–V diagram and see, simultaneously, the work as an area, the heat, the internal-energy change and the entropy change. This is the single most exam-productive picture in the course: it is the visual form of the process table in section 2.6.
- **Governing equations.**
  $$pV = nRT,\quad W = \int p\,dV,\quad \Delta E_{\text{int}} = Q - W,\quad \Delta E_{\text{int}} = nC_V\Delta T$$
  $$pV^\gamma = \text{const}\ (\text{adiabatic}),\quad pV = \text{const}\ (\text{isothermal}),\quad \Delta S = nC_V\ln\frac{T_2}{T_1} + nR\ln\frac{V_2}{V_1}$$
- **Model assumptions.** One mole (or a user-set `n`) of an ideal gas with `C_V` chosen by gas type; the gas is always in internal equilibrium so `p` and `T` are uniform; paths are quasi-static, so the gas pressure equals the plotted path pressure (the *reversible* idealisation); no friction; the surroundings are a reservoir whose temperature is set by the gas temperature unless a heat flow is drawn.
- **Adjustable parameters.** `n` (0.1–10 mol, default 1), gas-model selector setting `C_V` (monatomic `3R/2`, diatomic `5R/2`, triatomic non-linear `3R` — **not** `4R/3`, which is the triatomic *ratio* `γ = C_p/C_V`), start temperature `T_0` (100–1000 K, default 300), start volume `V_0` (0.5–50 L, default 5), diagram pressure reference `p_0` (0.1–10 bar, default 1; it only sets the pressure scale of the drawn diagram — the initial pressure is computed from `n`, `T_0` and `V_0`), process selector (isothermal / isobaric / isochoric / adiabatic / free expansion), `γ` (1.0–1.8, default 1.40, only used when the adiabatic relation is drawn), and a mouse-draggable end state `(p_end, V_end)` that is clamped to `p ∈ [0.05, 20] bar` and `V ∈ [0.2, 60] L`.
- **What is drawn on the canvas.** A p–V frame with `V (L)` on the horizontal axis and `p (bar)` on the vertical axis. The chosen path is a coloured curve (isotherm: hyperbola; isobar: horizontal line; isochor: vertical line; adiabat: steeper curve; free expansion: straight jump at constant `T` with a dashed marker). The **work area under the path is filled** with a translucent colour whose area equals `W`; the shaded area is annotated with its value in joules. State markers A and B are drawn as filled circles labelled "A" and "B"; the chord AB is drawn dashed. Arrows show the direction of travel. A second, smaller inset panel shows the same path in a T–S diagram with the entropy change annotated, so the area-identity `W = ∮T dS` becomes visible.
- **What is graphed.** A second canvas plots `T(V)` along the path with the three special cases (isotherm, adiabat) drawn as reference curves, and a third readout lists `W`, `Q`, `ΔE_int`, `ΔS_sys`, `ΔS_surr`, `ΔS_univ` with live numbers.
- **Analytic comparison shown.** The work computed by the analytic integral (`nRT ln(V₂/V₁)` for the isotherm, `pΔV` for the isobar, `0` for the isochor, `(p₁V₁−p₂V₂)/(γ−1)` for the adiabat) is compared with the work obtained by **numerically integrating the plotted curve** with the trapezoid rule on 2000 points; the two values and their relative difference are printed. For the free-expansion case the numeric integral over the drawn jump is shown to be zero while `ΔS_sys = nR ln(V₂/V₁) > 0` — the clearest possible demonstration that work is a path quantity and entropy is not.
- **Interpretation text (written, next to the stage).** "Compression raises the temperature of an ideal gas when no heat can leave; an isobaric expansion does the opposite. The filled area is the work; the difference between the heat and the work is the change of internal energy. The same two end states can be joined by paths with different work — but always the same `ΔE_int`."
- **Exercises and exam questions illustrated.** `T3-28`, `T3-42`, `T3-45`, `T3-57`, `T3-69`, `T3-77` (official solutions, chapter 3); weekly `20260916-1`/`20260916-2` (`Opg. 19.38` isobar→isochor→isotherm cycle); weekly `20260930-2` (`Question 16` adiabatic→isochor→isobar); exam 2017-08 Q12–Q14 (p–V cycle of a monatomic gas), exam 2020-05 Q15–Q18 (four standard processes on a p–V diagram), exam 2025-06 Q16–Q17 (the 4-hour course-10062 paper), exam 2025-12 Q13 and Q15.

### 8.2 `thermo-carnot-cycle`

- **Purpose.** Show a Carnot engine as a rectangle in the T–S diagram and a "lens" in the p–V diagram, and let the student see that the efficiency is the ratio of two rectangles and is bounded by `1 − T_c/T_h`.
- **Governing equations.**
  $$e_C = 1 - \frac{T_c}{T_h},\quad W = (T_h - T_c)\Delta S,\quad Q_h = T_h\Delta S,\quad Q_c = T_c\Delta S$$
  $$pV^\gamma = \text{const}\ (\text{adiabats}),\quad pV = \text{const}\ (\text{isotherms})$$
- **Model assumptions.** The working substance is an ideal gas; the two isotherms and two adiabats are reversible; the reservoirs are infinite so their temperatures do not change; `γ` is constant.
- **Adjustable parameters.** `T_h` (200–1200 K, default 500), `T_c` (50–`T_h`−1 K, default 300), `n` (0.05–5 mol, default 1), `V_min` (0.5–20 L, default 1), `γ` (1.05–1.8, default 5/3), and a "device" selector (engine / refrigerator / heat pump) that flips the direction of the cycle and swaps `e` for `K_ref` and `K_HP`.
- **What is drawn on the canvas.** Left panel: a T–S diagram with `S (J/K)` horizontal and `T (K)` vertical; the Carnot cycle is a rectangle with the upper isotherm at `T_h`, the lower at `T_c`, and vertical isentropic sides; the rectangle is filled with a translucent colour and the **area is labelled with the work in joules**; the horizontal width is labelled `ΔS`. Right panel: the same cycle in a p–V diagram with the two hyperbolae and the two adiabats, with the enclosed area again labelled with the work, plus arrows for the direction of travel and state labels 1–4. A legend distinguishes isotherms, adiabats, the work area, the heat areas and the current state.
- **What is graphed.** The p–V panel overlays the two isotherms and two adiabats numerically computed from the ideal gas law; the readout gives `e_C`, `Q_h`, `Q_c`, `W`, `ΔS`, `K_ref,C`, `K_HP,C` live, and shows `W` from the T–S rectangle area and from the p–V enclosed area side by side as a consistency check.
- **Analytic comparison shown.** The work from the T–S rectangle (`(T_h−T_c)ΔS`) is compared with the work from the p–V enclosed area, computed by numerical integration of the four path segments (trapezoid rule, 4000 points); the relative difference must be below 10⁻⁶ and is printed. A second comparison is `e` computed from `1 − Q_c/Q_h` versus `1 − T_c/T_h`.
- **Interpretation text.** "The Carnot efficiency depends only on the two reservoir temperatures. No engine can do better; a real engine does worse, and the lost work is `T_c ΔS_univers`. Running the same rectangle backwards turns the engine into a refrigerator or a heat pump, with `K_HP = K_ref + 1`."
- **Exercises and exam questions illustrated.** `T4-19`, `T4-22`, `T4-23`, `T4-30`, `T4-39`, `T4-61` (official solutions, chapter 4, including the T–S diagram of `Problem 61`); Danish note 4, Opg 8 ("Carnot i TS-diagrammet": `ΔS = 4.0 J/K`, `Q_h = 2000 J`, `Q_c = 1200 J`, `e = 0.40`); exam 2024-12 Q13 (freezer vs Carnot refrigerator), exam 2024-12 Q16 (combined engines), exam 2024-12 Q17 (heat pump used as a refrigerator), exam 2025-06 Q19 (device with `T_h`, `T_c`, `Q_h`, `W` given — the 4-hour course-10062 paper), exam 2017-08 Q15 (Carnot limit between the extremes of a cycle).

### 8.3 `thermo-maxwell-boltzmann`

- **Purpose.** Connect the microscopic speed distribution to the macroscopic quantities the exam asks for: the three characteristic speeds, the mean kinetic energy per molecule, the fraction of molecules above a threshold, and the pressure of the gas.
- **Governing equations.**
  $$f(v) = 4\pi\left(\frac{m}{2\pi k_B T}\right)^{3/2}v^2 e^{-mv^2/(2k_B T)},\qquad \int_0^\infty f(v)\,dv = 1$$
  $$v_p = \sqrt{\frac{2k_B T}{m}},\quad v_{\text{mean}} = \sqrt{\frac{8k_B T}{\pi m}},\quad v_{\text{rms}} = \sqrt{\frac{3k_B T}{m}}$$
  $$\tfrac{1}{2}m\langle v^2\rangle = \tfrac{3}{2}k_B T,\qquad p = \frac{N m \langle v^2\rangle}{3V}$$
- **Model assumptions.** Classical, non-degenerate, ideal gas; point molecules with no internal structure in the speed distribution (internal modes affect only the heat capacity, not the speed spread); isotropic distribution; the MB distribution is sampled by Monte Carlo particle drawing rather than by a real time integration (the *distribution* is analytic, the *particles* are stochastic, and the sample mean converges to `v_mean`).
- **Adjustable parameters.** Gas selector (He 4.0, N₂ 28.0, O₂ 32.0, air 29.0, CO₂ 44.0 g/mol), `T` (1–2000 K, default 300), particle count `N_drawn` (100–20000, default 2000), and a "highlight band" with lower and upper speed bounds (0–3000 m/s, default 0–600 m/s) whose enclosed probability is displayed.
- **What is drawn on the canvas.** Left panel: the speed distribution `f(v)` as a filled curve against `v (m/s)`, with the three characteristic speeds marked by vertical lines (labelled `v_p`, `v_mean`, `v_rms`) and the highlighted band shaded and labelled with the enclosed probability as a percentage. Right panel: a "molecule parade" — up to 200 small dots drawn at random speed/angle positions, animated with `Phys.animate` so they drift, with the three characteristic speeds drawn as three coloured bands whose relative widths match the 1 : 1.13 : 1.22 ratio. A legend labels the curve, the three speeds and the band.
- **What is graphed.** The analytic `f(v)` curve is compared with the **histogram of the Monte Carlo sample** (120 bins over `[0, 5 v_rms]`, so that the 2000 drawn molecules fill the bins); the readout prints the sample mean speed, the sample rms speed, and their relative deviations from `v_mean` and `v_rms`, which shrink as `N_drawn` grows — a direct, visible demonstration of the Monte Carlo convergence. The readout also gives `½m⟨v²⟩` per molecule, the total translational energy `E = (3/2)Nk_BT = (3/2)pV` for the chosen `p` and `V`, and the pressure `p = N m⟨v²⟩/(3V)`.
- **Analytic comparison shown.** Numerically integrated `f(v)` versus the analytic normalisation `∫f dv = 1` (the calculator prints the numeric integral, which must be 1.000 within 10⁻³); sample versus analytic `v_mean` and `v_rms`; and the equipartition identity `½m⟨v²⟩ = (3/2)k_BT` recomputed from the sampled `⟨v²⟩`.
- **Interpretation text.** "Most molecules are near the most probable speed, but the tail is what sets `v_rms`, and the rms speed is what enters the pressure and the internal energy. Raising the temperature shifts the whole distribution to the right and flattens it; the mean kinetic energy rises linearly with `T`."
- **Exercises and exam questions illustrated.** `T2-39` (official: `v_rms = 177 m/s` for He at 5 K), `T2-42` (official: `E = 3.28×10⁶ J`, temperature unnecessary), `T2-58` (official: 249 J for diatomic air, 150 J for monatomic Xe at constant volume), `T2-70` (official: fraction 0.034 of O₂ molecules between 100 and 150 m/s at 250 K, obtained by numerical integration of `f(v)`); weekly `20260909-2` (`Exercise 19.45`: interstellar hydrogen at 2.73 K, `p = 3.7×10⁻¹⁷ Pa`, `v_rms = 260 m/s`); exam 2025-12 Q12 (5 mol H₂ versus 10 mol O₂ at equal temperature).

---

---

## 9. Exercise index

### 9.1 Index table

Source-key (all paths relative to `project/extracted/text/`):

| Key | File | Role |
| --- | --- | --- |
| `T1-Sol` | `Exercises_and_Solutions_Thermodynamics_1_Solutions_pdf.txt` | official solutions, OpenStax *UP Vol. 2* ch. 1 (T = 17) |
| `T2-Sol` | `Exercises_and_Solutions_Thermodynamics_2_Solutions_pdf.txt` | official solutions, ch. 2 (T = 18) |
| `T3-Sol` | `Exercises_and_Solutions_Thermodynamics_3_Solutions_pdf.txt` | official solutions, ch. 3 (T = 19) |
| `T4-Sol` | `Exercises_and_Solutions_Thermodynamics_4_Solutions_Copy_pdf.txt` | official solutions, ch. 4 (T = 20) |
| `T*-Prob` | `Exercises_and_Solutions_Thermodynamics_{1,2,3,4}_Problems_pdf.txt` | the problem lists the solutions answer |
| `wk-YYYYMMDD-N` | `opgave-transcripts/YYYYMMDD__Opgaver_fra_forelsningen-N.md` | weekly problem set (handwritten sheet, transcribed) |

Every "official answer" below was read from the solution file, never inferred.

#### Textbook exercises with official solutions (30)

| id | one-line description | concept | required equations | method | official answer | source file |
| --- | --- | --- | --- | --- | --- | --- |
| `T1-50` | Eiffel Tower (steel, L = 321 m) grows by ΔT = 15 °C — find ΔL | 2.3 | `ΔL = αL₀ΔT` | linear expansion | `ΔL = 0.058 m` | `T1-Sol` P50 |
| `T1-54` | 1.00 km deep water column warms 1.00 °C — find its length change | 2.3 | `ΔV = βV₀ΔT` → `ΔL = βL₀ΔT` | volumetric → linear via constant area | `ΔL = 2.1×10⁻² m` (sheet's boxed value; its own substitution gives `2.1×10⁻¹ m` — §12 item 12) | `T1-Sol` P54 |
| `T1-64` | 20 hand rubs, 40.0 N, 7.50 cm each warm 0.100 kg of tissue — find ΔT | 2.2, 2.6 | `W = F·d_total`; `ΔE_int = Q`; `Q = mcΔT` | work → heat → temperature rise | `W = 60 J`; the solution's own ΔT figure was lost by pdftotext (see §12) | `T1-Sol` P64 |
| `T1-74` | Heat 0.750 kg Al pot + 2.50 kg water from 30 °C to boil, then vaporise 0.750 kg of it | 2.2 | `Q = mcΔT + mL_v` | calorimetry + latent heat | a. `Q = 2.47 MJ`; b. `t = 4.94×10³ s` at 500 W | `T1-Sol` P74 |
| `T1-80` | Grams of coffee that must evaporate to cool 350 g coffee + 100 g glass from 95 °C to 45 °C | 2.2 | `ML_v = (m c_coffee + m_glass c_glass)ΔT` | evaporation cooling | `M = 33.0 g` (answer is **too high** if other losses neglected) | `T1-Sol` P80 |
| `T1-96` | Walrus blubber thickness from 150 W conduction, core 37.0 °C, water −1.00 °C, A = 2.00 m² | 2.4 | `P = kA(T₂−T₁)/d` | Fourier conduction | `d = 0.101 m = 10.1 cm` | `T1-Sol` P96 |
| `T2-20` | Sealed pretzel bag (1.00 atm, packed at 293 K) opened in Santa Fe at 303 K, gas volume 1.38× — new pressure | 2.5 | `p₁V₁/T₁ = p₂V₂/T₂` | combined gas law | `p₂ = 0.749 atm` | `T2-Sol` P20 |
| `T2-22` | Net force of 0.500 mol N₂ in a 2.00 L cubic container on one wall, vs the sample's weight | 2.5 | `p = nRT/V`; `F = pA` | kinetic-theory pressure | `F = 9830 N` vs `W = 0.137 N` | `T2-Sol` P22 |
| `T2-30` | Egg-in-bottle demo: moles at 80.0 °C, then gauge pressure after cooling to 25 °C | 2.5 | `pV = nRT`; `p_gauge = p − p_atm` | fixed-`V` cooling, gauge vs absolute | a. `n = 0.0172 mol`; b. `p_gauge = −15.8×10³ Pa` | `T2-Sol` P30 |
| `T2-39` | `v_rms` of helium atoms at 5.00 K | 2.5 | `v_rms = √(3RT/M)` | kinetic theory | `v_rms = 177 m/s` | `T2-Sol` P39 |
| `T2-42` | Total translational kinetic energy of the air in a 23 m³ room at `p = 9.5×10⁴ Pa` | 2.5 | `E = (3/2)pV` | ideal-gas internal energy | `E = 3.28×10⁶ J`; temperature is **unnecessary** | `T2-Sol` P42 |
| `T2-58` | Heat to raise 1.5 mol of air (diatomic) and 1.5 mol of Xe (monatomic) from 25.0 to 33.0 °C at constant `V` | 2.5 | `Q = nC_VΔT`; `C_V = (d/2)R` | equipartition, degrees of freedom | a. air `Q = 249 J`; b. Xe `Q = 150 J` | `T2-Sol` P58 |
| `T2-70` | Fraction of O₂ molecules (250 K) with speeds between 100 and 150 m/s | 2.5 | `f(v)` Maxwell–Boltzmann; `∫f(v)dv` | numerical integration (trapezoid, as in the sheet's scipy code) | fraction `= 0.034` | `T2-Sol` P70 |
| `T3-28` | Work done by the gas along paths AB, ADB, ACB, ADCB of a p–V diagram | 2.6 | `W = ∫p dV` | area under the curve, path by path | a. `200 J`; b. `400 J`; c. `400 J`; d. `600 J` | `T3-Sol` P28 |
| `T3-42` | Isobaric expansion A→B with 3100 J of heat added — find `ΔE_int` | 2.6 | `ΔE_int = Q − W`; `W = pΔV` | first law | `ΔE_int = 1600 J` | `T3-Sol` P42 |
| `T3-45` | Gas along AB (W = 20 J, Q = 30 J) and AC (W = 40 J, Q = 70 J): find `Q_BC` and `Q_CDA` | 2.6 | `ΔE_int` path-independent; `ΔE_int = Q − W` | first law + state-function argument | a. `Q_BC = 20 J`; b. `Q_CDA = 90 J` | `T3-Sol` P45 |
| `T3-57` | Isothermal AB (700 J of work) → adiabatic BC (400 J of work) → CA returns 100 J of heat | 2.6 | `ΔE_int = 0` on an isotherm; `ΣΔE_int = 0` over a cycle | first law leg by leg | a. `Q_AB = 700 J`; b. `W_CA = 500 J` (on the gas) | `T3-Sol` P57 |
| `T3-65` | 400 J added to 10 mol of monatomic ideal gas, ΔT = 10 °C — work done **on** the gas | 2.6 | `ΔE_int = nC_VΔT = Q − W` | first law + equipartition | `W_on = 850 J` | `T3-Sol` P65 |
| `T3-69` | Determine `γ` from a quasi-static adiabatic expansion (table of `p` vs `V`) | 2.6 | `ln p = const − γ ln V` | log–log straight-line fit (sheet uses `scipy.optimize.curve_fit`) | `γ = 1.39 ± 0.04` → **diatomic** gas | `T3-Sol` P69 |
| `T3-77` | Plot two isotherms and two adiabats for 1 mol of helium | 2.6 | `pV = const`; `pV^γ = const` | numerical plot (`pV^γ` and `pV` families) | plot only — no scalar answer on the sheet | `T3-Sol` P77 |
| `T4-19` | 1 mol monatomic ideal gas at 0 °C, 1.00 atm, expanded isobarically to 3× its volume — heat transferred | 2.6 | `Q = nC_pΔT` | isobaric heating | `Q = 11.0×10³ J` (sheet's boxed value; its own sympy output line is `Q12 = 11354.8455` — §12 item 14) | `T4-Sol` P19 |
| `T4-22` | Engine with `e = 0.40` doing 200 J of work per cycle — heat absorbed and discharged | 2.7 | `e = W/Q_h`; `Q_h = W + Q_c` | efficiency | `Q_h = 500 J` absorbed, `Q_c = 300 J` discharged | `T4-Sol` P22 |
| `T4-23` | Engine discharging 50.0 J while doing 100.0 J of work — efficiency | 2.7 | `e = W/Q_h`; `Q_h = W + Q_c` | efficiency | `e = 0.667` | `T4-Sol` P23 |
| `T4-30` | Refrigerator takes 500 J from the cold reservoir and rejects 800 J to the hot one | 2.7 | `COP = Q_c/W`; `W = Q_h − Q_c` | refrigerator COP | a. `COP = 1.67`; b. `W = 300 J` | `T4-Sol` P30 |
| `T4-39` | Engine between 20 °C and 200 °C draws 1000 J per cycle from the hot reservoir | 2.7 | `e_C = 1 − T_c/T_h` | Carnot limit | a. `W_max = 381 J`; b. `Q_c = 619 J` | `T4-Sol` P39 |
| `T4-44` | Isothermal **reversible** expansion at 27 °C does 20 J of work — entropy change of the gas | 2.7 | `ΔE_int = 0`; `ΔS = Q_rev/T` | reversible isothermal entropy | `ΔS = 0.067 J/K` | `T4-Sol` P44 |
| `T4-45` | Ideal gas at 300 K compressed isothermally to one-fifth its volume — entropy change per mole | 2.7 | `ΔS = nR ln(V_f/V_i)` | isothermal entropy of an ideal gas | `ΔS/n = −13 J/(K·mol)` (boxed; the working line gives `−13.38 J/K/mol` — §12 item 14) | `T4-Sol` P45 |
| `T4-47` | Metal rod conducts heat `Q` from a hot to a cold reservoir — entropy change of rod, hot reservoir, cold reservoir, universe | 2.7 | `ΔS = Q/T`; `ΔS_univ = Q(1/T_c − 1/T_h)` | entropy balance | `ΔS_rod = 0`; `ΔS_hot = −Q/T_h`; `ΔS_cold = +Q/T_c`; `ΔS_univ = Q(1/T_c − 1/T_h)` | `T4-Sol` P47 |
| `T4-57` | 200 g of water at 0 °C in contact with an 80 °C reservoir — final temperatures, heat, and the three entropy changes | 2.7 | `Q = mcΔT`; `ΔS_water = mc ln(T₂/T₁)`; `ΔS_res = −Q/T_res` | entropy of an irreversible mixing | `80 °C`; `80 °C`; `Q = 6.70×10⁴ J`; `ΔS_water = 215 J/K`; `ΔS_res = −190 J/K`; `ΔS_univ = 25 J/K` | `T4-Sol` P57 |
| `T4-61` | Carnot cycle drawn as a **T–S** diagram — heat in, heat out, work, efficiency | 2.7 | `Q_h = T_hΔS`; `Q_c = T_cΔS`; `W = Q_h − Q_c` | area in a T–S diagram | a. `1200 J`; b. `600 J`; c. `600 J`; d. `e = 0.50` | `T4-Sol` P61 |

#### Weekly problem sets (handwritten sheets, transcribed) (21)

| id | one-line description | concept | required equations | method | answer as written on the sheet | source file |
| --- | --- | --- | --- | --- | --- | --- |
| `W-20260902-1a` | Establish the relation between `ΔL` and `ΔT` for a solid (linear expansion), with the bar-and-gap figure | 2.3 | `ΔL = αL₀ΔT` | proportionality + measurement | `ΔL = α·L₀·ΔT`, `α` in 1/K | `wk-20260902-1` (statement present) |
| `W-20260902-1b` | Steel bridge, L = 1158 m, from −50 °C to +50 °C, `α = 12×10⁻⁶ /K` — length change | 2.3 | `ΔL = αL₀ΔT` | linear expansion | `ΔL = 1.4 m` | `wk-20260902-1` (statement present) |
| `W-20260902-2` | Opg. 17.39 — heat balance for 0.5 kg Cu (387 J/kgK) and 0.17 kg water (4186 J/kgK) at 20 °C plus 0.25 kg Fe (452 J/kgK) at 85 °C | 2.2 | `ΣQ = 0` → `Σ mc ΔT = 0` | calorimetry | `T = 27.2 °C` (27 707.4 / 1018.12) | `wk-20260902-2` — **weekly problem set (statement reconstructed)** |
| `W-20260909-1a` | Opg. 18.2a — `T₁ = 310 K`, `P₂/P₁ = 2`, `V₂/V₁ = 2` — find `T₂` | 2.5 | `pV/T = const` | combined gas law | `T₂ = 1240 K = 967 °C` | `wk-20260909-1` — **weekly problem set (statement reconstructed)** |
| `W-20260909-1b` | Opg. 18.2b — ideal gas with `M = 4.00 g/mol` — find `n` and `m` | 2.5 | `pV = nRT` | ideal gas | `n = 0.01038 mol`, `m = 0.04335 g` — **sheet internally inconsistent, see §12** | `wk-20260909-1` — **weekly problem set (statement reconstructed)** |
| `W-20260909-2a` | Exercise 19.45a — pressure of atomic H in interstellar space, `ρ = 1 atom/cm³`, `T = 2.73 K` | 2.5 | `pV = Nk_B T` | microscopic ideal gas | `p = 3.7×10⁻¹⁷ Pa` | `wk-20260909-2` (given data on the sheet; sub-question wording reconstructed) |
| `W-20260909-2b` | Exercise 19.45b — `v_rms` of an H atom at 2.73 K (`m = 1.67×10⁻²⁷ kg`) | 2.5 | `(1/2)mv_rms² = (3/2)k_B T` | kinetic theory | `v_rms = 260 m/s` | `wk-20260909-2` (as above) |
| `W-20260909-2c` | Exercise 19.45c — energy per atom, atoms per joule, and the side `L` of a cube holding 1 J | 2.5 | `(3/2)k_B T`; `L = V^{1/3}` | scaling argument | `k_ave = 5.65×10⁻²³ J`; `N = 1.77×10²² atoms`; `L = 260 589 m = 260 km` | `wk-20260909-2` (as above) |
| `W-20260909-3` | Opg. 18.58 — constant-volume cooling (`P₁ = 1.01×10⁵ Pa`, `T₁ = 550 K`, `T₂ = 300 K`, `V₂ = 1.5×10⁻³ m³`, `M = 30.1 g/mol`) — find `P₂` and `m` | 2.5 | `pV = nRT`; `n = m/M` | ideal gas | `P₂ = 5.53×10⁴ Pa`; `m = 1.00 g` (an earlier value 1.83 g is struck through); `M = 30.1 g/mol` | `wk-20260909-3` — **weekly problem set (statement reconstructed)** |
| `W-20260916-1` | Opg. 19.38 a,b — isobar/isochor/isotherm cycle with `P_c = 2.0×10⁵ Pa`, `V_a = 0.01 m³`, `V_c = 0.04 m³`, `n = 3.25 mol`, monatomic He | 2.5 | `pV = nRT`; `P_aV_a = P_cV_c` | ideal gas on a labelled p–V figure | `P_a = 8.0×10⁵ Pa`; `T_a = 296 K`; `T_b = 1184 K`; `T_c = 296 K` | `wk-20260916-1` (statement present) |
| `W-20260916-2` | Opg. 19.38 c,d — heat in each leg (`ab` isobar, `bc` isochor, `ca` isotherm) and the total `ΔU` | 2.6 | `Q_ab = nC_pΔT`; `Q_bc = nC_VΔT`; `Q_ca = −W_ca` | first law leg by leg | `Q_ab = 6×10⁴ J`; `Q_bc = −3.6×10⁴ J`; `Q_ca = −1.11×10⁴ J`; `ΔU_ab = 3.6×10⁴ J`, `ΔU_bc = −3.6×10⁴ J`, `ΔU_ca = 0`, `ΣΔU = 0` | `wk-20260916-2` — **continuation page** (parts c, d only); the `ab` line lacks its `R` factor — see §12 |
| `W-20260923-1a` | Exercise 20.44a — power plant, `P_W = 1000 MW`, `e = 0.37` — express `Q_H`, then `P_H` | 2.7 | `e = W/Q_H` | efficiency | `P_H = 2.70×10³ MW` | `wk-20260923-1` — **weekly problem set (statement reconstructed)** |
| `W-20260923-1b` | Exercise 20.44b — energy needed per day and the coal mass that supplies it (`q = 2.65×10⁷ J/kg`) | 2.7 | `E = m q` | energy balance | `Q_H = 2.34×10¹⁴ J`; `m_coal = Q_H/q = 8.81×10⁶ kg` | `wk-20260923-1` — **weekly problem set (statement reconstructed)** |
| `W-20260923-1c` | Exercise 20.44c — heat rejected to the condenser | 2.7 | `P_C = P_H − P_W` | power balance | `P_C = 1.70×10³ MW` | `wk-20260923-1` — **weekly problem set (statement reconstructed)** |
| `W-20260923-1d` | Exercise 20.44d — mass of cooling water | 2.7 | `Q = mcΔT` | calorimetry | `m = 1.01×10⁶ kg` — **sheet internally inconsistent, see §12** | `wk-20260923-1` — **weekly problem set (statement reconstructed)** |
| `W-20260923-2a` | Method question — how to get `ΔS` for an **irreversible** process | 2.7 | entropy as a state variable; `ΔS = ∫δQ_rev/T` | choose a reversible path with the same end states | "Pick a reversible path between the same two states" (no numbers) | `wk-20260923-2` (statement present) |
| `W-20260923-2b` | Worked example — 1 kg of water heated 273.15 K → 373.15 K, `c = 4190 J/(kg·K)` | 2.7 | `ΔS = mc ln(T₂/T₁)` | entropy of heating | `ΔS = 1.31×10³ J/K` | `wk-20260923-2` (statement present) |
| `W-20260930-1a` | Question 14 — `P₁ = 1.5 atm`, `V₁ = 5 L` — find `T` from the ideal-gas law | 2.5 | `T = pV/(nR)` | ideal gas | `T = 277 K` (the sheet never states `n` — see §12) | `wk-20260930-1` — **weekly problem set (statement reconstructed)** |
| `W-20260930-1b` | Question 15 — adiabatic relation with `P₂ = P₁/2` — find `V₂` and `T₂` | 2.6 | `V₂ = 2^{1/γ}V₁`; `T₂ = T₁·2^{(1−γ)/γ}` | adiabatic relations | `V₂ = 2^{1/γ}V₁`; `T₂ = T₁·2^{(1−γ)/γ}` | `wk-20260930-1` — **weekly problem set (statement reconstructed)** |
| `W-20260930-2` | Question 16 — three-leg cycle `1→2` adiabatic, `2→3` isochoric, `3→1` isobaric — heat and work per leg | 2.6 | `Q₁₂ = 0`; `W₁₂ = −ΔU`; `Q₂₃ = nC_VΔT`; `Q₃₁ = nC_pΔT` | first law per leg | `Q₁₂ = 0` (`W₁₂ > 0`); `Q₂₃ = nC_VΔT > 0` (`W₂₃ = 0`); `Q₃₁ = nC_pΔT < 0` (`W₃₁ < 0`); the role of point 4 in the figure is ambiguous | `wk-20260930-2` — **weekly problem set (statement reconstructed)** |
| `W-20260930-3` | Question 17 — entropy change of an ideal gas between states 1 and 3, using `V₂ = V₁·2^{1/6}` | 2.7 | `ΔS₂₁ = n c_p ln(T₁/T₃)` | entropy of an isobaric leg | `ΔS = −(1/8) n c_p ln 2` — **the sheet contradicts its own `2^{−1/6}`, see §12** | `wk-20260930-3` — **continuation page** (solution only) |

### 9.2 Worked solution guide (original prose)

The four walk-throughs below are re-derived, not copied. They cover one basic, one standard and two hard items and set the pattern for the answer text in the website and notebook.

#### Basic — `T1-54`, the 1 km water column (source: `T1-Sol`)

Start from the volume statement, not the length statement, because the given coefficient for water is the volumetric one, `β = 2.1×10⁻⁴ /°C`. A column of constant cross-section `A` and length `L₀` has `V₀ = AL₀`, and its fractional volume increase `ΔV/V₀ = βΔT` becomes `AΔL/(AL₀) = ΔL/L₀`. The area cancels, so the column behaves like a solid with an effective linear coefficient equal to `β`, and

`ΔL = βL₀ΔT = (2.1×10⁻⁴ /°C)(1.00×10³ m)(1.00 °C)`.

The substitution itself evaluates to `2.1×10⁻¹ m = 0.21 m`, but the official sheet prints `2.1×10⁻² m` beside it — the sheet is internally inconsistent by a factor of ten (see §12 item 12). The brief quotes the sheet's `2.1×10⁻² m` as the official answer and the self-check asserts the substitution-consistent `0.21 m`, printing both.

The sanity check that distinguishes this from the linear-expansion trap: the change is 21 cm per kelvin for the whole 1 km column, which is why a deep ocean column contributes measurably to sea-level rise. Note that the column is assumed not to expand sideways and that the warming is uniform with depth — both stated in the exercise.

#### Standard — `T3-65`, work done on 10 mol of monatomic gas (source: `T3-Sol`)

This one needs two ideas in sequence: the first law with the book's sign convention (`ΔE_int = Q − W`, where `W` is work done *by* the gas), and equipartition to get `C_V` for a monatomic gas (`C_V = (3/2)R`). The internal-energy change is `ΔE_int = nC_VΔT = 10 × (3/2) × 8.314 × 10 = 1247 J`. Rearranging the first law gives `W = Q − ΔE_int = 400 − 1247 = −847 J`. The work done **by** the gas is therefore negative (the gas is compressed), so the work done **on** the gas is `+850 J` to the precision of the given data. The trap is answering `−850 J` because the question says "work done on the gas" and the algebra produces a negative number for work *by* the gas; the sign must be flipped before reporting. A secondary trap is using `C_p` instead of `C_V` (which would give a completely different number) — `C_V` applies because the internal energy of an ideal gas depends only on temperature.

#### Hard — `T4-57`, 200 g of water at 0 °C against an 80 °C reservoir (source: `T4-Sol`)

The final temperature is 80 °C for both bodies, because the reservoir is assumed to be an ideal heat reservoir of unlimited heat capacity: it ends at 80 °C and supplies `Q = mcΔT = 0.200 kg × 4186 J/(kg·K) × 80.0 K = 6.70×10⁴ J`. The entropy of the water uses a **reversible** path even though the actual process is irreversible: `ΔS_water = mc ln(T₂/T₁) = 0.200 × 4186 × ln(353.15/273.15) = 215 J/K`. The reservoir is also treated as reversible at its own constant temperature, so `ΔS_res = −Q/T_res = −6.70×10⁴/353.15 = −190 J/K`. The universe gains `ΔS_univ = 215 − 190 = 25 J/K > 0`, which is the second law's sign check: heat flowed spontaneously from hot to cold, so the universe's entropy must increase. Note the asymmetry that the exam loves: the water's entropy change uses `ln(T₂/T₁)` while the reservoir's uses `−Q/T` with the reservoir's own (constant) temperature; mixing the two forms is the standard mistake.

#### Hard — `W-20260923-1`, the thermal power plant (source: `wk-20260923-1`, solution-only sheet)

Four linked sub-questions, all on efficiency and energy balances. (a) With `P_W = 1000 MW` and `e = 0.37`, the heat drawn from the boiler is `P_H = P_W/e = 1000/0.37 = 2.70×10³ MW`, and the corresponding energy per unit time is `Q_H`; the sheet phrases this as "the power is the rate of the energy/heat, i.e. divided by the time". (b) Over one day, `Q_H = P_H × 86400 s = 2.70×10³ MW × 86400 s = 2.34×10¹⁴ J`. The sheet states the coal's energy per unit mass as `q = 2.65×10⁷ J/kg` and applies **no** mass-fraction factor, so `m_coal = Q_H/q = 2.34×10¹⁴ / 2.65×10⁷ = 8.81×10⁶ kg` per day. The `4190 J/(kg·K)` and `ΔT = 0.14 K` that appear elsewhere on the same sheet belong to part d (the cooling water) and must not be mixed into this energy balance. (c) The condenser rejects `P_C = P_H − P_W = 1.70×10³ MW`. (d) The cooling water picks up that heat: `m = P_C·t/(c ΔT)`, which the sheet evaluates as `1.01×10⁶ kg`. **That last figure does not follow from the sheet's own numbers** (`1.70×10⁹ W / (4190 J/(kg·K) × 0.14 K)` gives `2.90×10⁶ kg`), and the sheet also carries a struck-through `8.75×10⁵ kg`. Quote the sheet's `1.01×10⁶ kg` as written and flag the inconsistency in §12; do not present a "corrected" value as the official answer.

#### Hard — `W-20260916-2`, the three-leg cycle (source: `wk-20260916-2`, continuation page)

Work each leg separately with `ΔE_int = Q − W`, then check that `ΣΔE_int = 0` because the cycle returns to its starting state. Leg `ab` is isobaric, so `W_ab = P_a(V_b − V_a) = 8.0×10⁵ × 0.03 = 2.4×10⁴ J` and `Q_ab = nC_pΔT = 3.25 × (5/2)R × (1184 − 296) ≈ 6.0×10⁴ J`; the sheet's `ΔU_ab = 3.6×10⁴ J` is `Q_ab − W_ab`, consistent with that. Leg `bc` is isochoric, so `W_bc = 0` and `Q_bc = ΔU_bc = nC_VΔT = 3.25 × (3/2)R × (296 − 1184) ≈ −3.6×10⁴ J`. Leg `ca` is isothermal, so `ΔU_ca = 0` and `Q_ca = −W_ca ≈ −1.11×10⁴ J`. The net `ΔU` over the cycle is zero, which is the sheet's own closing statement. The sheet's `ab` line in part d is written as `3.25 · (3/2)(T_b − T_a)` **without the `R` factor**, whereas its `bc` line does carry `R`; the transcription preserves this exactly and the discrepancy is recorded in §12.

---

## 10. Notebook plan

**Directory:** `project/notebooks/Thermodynamics/` (already created; currently empty).
**Primary file (mandatory name):** `thermodynamics_main.ipynb`.
**Optional second file:** `thermodynamics_entropy_and_engines.ipynb` — only if the entropy/second-law material is split out; if it is, `thermodynamics_main.ipynb` must still link to it and the topic website must link to `thermodynamics_main.ipynb`.

Because `project/notebooks/Thermodynamics/` is shared with the `heat-pumps` topic (which owns Carnot/refrigerator COP content), the primary notebook must contain the thermodynamics core (temperature, expansion, calorimetry, kinetic theory, first law, processes, entropy) and **must not** duplicate the heat-pump website's COP/heat-pump worked material. The one exception is `T4-30` and `T4-61`, which live in the official thermodynamics solution set; they are used here only as the exercise applications that close the entropy section, not as a heat-pump treatment.

### 10.1 Section-by-section plan for `thermodynamics_main.ipynb`

| # | Notebook section (markdown heading) | Content | Key code |
| --- | --- | --- | --- |
| 1 | Title + Introduction | What thermodynamics is for; learning objectives (predict the state of a gas from `p, V, T`; compute `W`, `Q`, `ΔE_int` for the four processes; decide whether a proposed engine is legal); links to `../../web/topics/thermodynamics/index.html`, lectures L1–L4, and the formula-booklet chapters 17–20 | — |
| 2 | Theory and mathematical background | The seven concepts of §2 in order, each with its governing equation, the four-process table, and the sign convention box (`ΔE_int = Q − W`, `W` = work **by** the gas) | — |
| 3 | Imports and configuration | `matplotlib.use("Agg")` before `pyplot`; `numpy`, `scipy.integrate`/`optimize`, `sympy`, `matplotlib`; constants `R = 8.314`, `k_B = 1.380649e-23`, `N_A = 6.02214076e23`, `atm = 101325 Pa`, `sigma_SB = 5.670374e-8`; note that `g = 9.81 m/s²` is not used in this topic (no mechanics) but is set for the shared `weight()` helper | code |
| 4 | USER INPUTS | One clearly delimited block with gas selector, `n`, `p1`, `V1`, `T1`, process mode, `m`, `c`, `T_hot`, `T_cold` — every variable with a name, unit in brackets and a comment | code |
| 5 | Thermal expansion and thermal stress | `ΔL = αL₀ΔT`, `ΔV = βV₀ΔT`, the bimetal strip and the rod-in-slot stress case `σ = EαΔT`; worked values from `T1-50` and `W-20260902-1b` | code |
| 6 | Calorimetry and phase changes | `Q = mcΔT`, `Q = mL_f`, `Q = mL_v`, heat balance `ΣQ = 0`; reproduce `T1-74`, `T1-80`, `W-20260902-2` | code |
| 7 | Heat transport | conduction `P = kAΔT/d`, convection, radiation `P = εσA(T₁⁴ − T₂⁴)`; reproduce `T1-96` | code |
| 8 | Kinetic theory of gases | Maxwell–Boltzmann speed distribution, `v_p`, `v_mean`, `v_rms`, equipartition `C_V = (d/2)R`; reproduce `T2-39`, `T2-58`, `T2-70` (numerical integral with `scipy.integrate.trapezoid`) | code |
| 9 | The ideal gas law and state changes | `pV = nRT`, combined gas law, the `p–V`/`T–V` state table; reproduce `T2-20`, `T2-30`, `W-20260916-1` | code |
| 10 | First law and the four processes | `ΔE_int = Q − W`; explicit `W`, `Q`, `ΔE_int` formulas for isochoric, isobaric, isothermal and adiabatic legs; reproduce `T3-28`, `T3-42`, `T3-65` | code |
| 11 | Cycles and work from diagrams | trapezoidal integration of `W = ∫p dV` on a p–V path; reproduce `T3-28` and the exam-style cycle `W-20260916-2` | code |
| 12 | Adiabatic relations | `pV^γ = const`, `T V^{γ−1} = const`, `γ = C_p/C_V`; reproduce `T3-69` (log–log fit of the official data table) and `W-20260930-1b` | code |
| 13 | Entropy and the second law | `ΔS = mc ln(T₂/T₁)`, `ΔS = nR ln(V_f/V_i)`, `ΔS_univ = Q(1/T_c − 1/T_h)`, `e_C = 1 − T_c/T_h`; reproduce `T4-44`, `T4-45`, `T4-57`, `T4-61` | code |
| 14 | Visualisations | 5–6 figures (see §10.3) | code |
| 15 | Interpretation | What the numbers mean; how the answer changes with `n`, `γ`, `T`; limiting cases | — |
| 16 | Additional experiments | Variations the reader can try (change `γ` from 1.67 to 1.40 and watch the adiabatic curve steepen; set `T_c → T_h` and watch `e_C → 0`; switch the cycle to a rectangle and watch the T–S and p–V areas agree) | code |
| 17 | Exercise applications | The representative exercises of §9.2 with their official answers, cross-linked to the calculators `thermo-ideal-gas-state`, `thermo-pv-cycle-work`, `thermo-carnot-efficiency`, `thermo-entropy-balance` | code |
| 18 | Self-check | The assertion block of §10.4, printing a PASS/FAIL table | code |

Every cell stays under ~60 lines. The notebook must run headlessly with `matplotlib.use("Agg")` and must execute with the default USER INPUTS values.

### 10.2 Reuse of existing course notebooks

No course notebook in the repository is a thermodynamics notebook: `project/extracted/notebooks/` contains kinematics, forces, gravitation, energy, experiments, uncertainties and exam notebooks only. Two existing notebooks are therefore reused as **style and helper sources**, not copied:

- **`Notebooks/physics_python_cheatsheet.ipynb`** (repo root; dumped at `project/extracted/notebooks/Notebooks_physics_python_cheatsheet_ipynb.txt`) — reuse its section layout (NumPy → SymPy → SciPy → Uncertainties → Pandas → Matplotlib → full workflow → quick-reference card), its `matplotlib` rcParams style, and its helper functions `driven_oscillator`, `projectile_drag`, `hit_ground`, `exponential_decay`, `T_model`. For this topic only `T_model` (a fitting helper) and the general plotting/units style are directly relevant; the mechanics helpers are not.
- **`Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb`** (repo root; dumped at `project/extracted/notebooks/Notebooks_physics_toolkit_kinematics_forces_uncertainty_ipynb.txt`) — reuse `as_array` (input coercion that also handles a single scalar), `sample_mean` (mean with uncertainty propagation), `nondimensionalize` (non-dimensional grouping for the free-scaling demonstration) and `euler_step` (only if a discretised gas simulation is attempted). `weight` is imported for the shared-utility consistency check even though gravity is not part of this topic.

**Decision (recorded here because it departs from the first draft of this brief).** The helpers are defined **locally in the notebook**, not imported from `project/notebooks/Shared Utilities/`. The reason is a delivery constraint that overrides the reuse preference: every built notebook is published as a standalone download (`project/web/notebooks/<topic>/<name>.ipynb` next to its rendered HTML), so a student who saves one file must still be able to run it. A cross-notebook import would make the downloaded file fail with `ModuleNotFoundError` unless the student also fetched a sibling directory that the site does not publish next to it. `project/notebooks/Shared Utilities/` therefore stays a **reserved, currently empty** location for helpers that are genuinely shared *and* whose consumers are in-repo only; the same trade-off is taken in the other built notebooks (each of them defines `show_figure`, `check`, `record` and `as_array` locally for the same reason). The helpers this topic needs, in priority order, are:

1. `ideal_gas_state(n, p, V, T)` → returns `p`, `V`, `T`, `n` consistency-checked, raising `ValueError` with a clear message on mismatch. Basis for the `thermo-ideal-gas-state` calculator.
2. `process_work_heat(mode, state1, state2, n, gamma)` → returns `(W, Q, dU_int)` for the four processes from a single state-change description. Basis for `thermo-pv-cycle-work`.
3. `entropy_change(m, c, T1, T2)` and `entropy_universe(Q, T_hot, T_cold)` → the two entropy routes used by `thermo-entropy-balance`.
4. `maxwell_speed_distribution(v, m, T)` → normalised `f(v)`; also used by the `thermo-maxwell-boltzmann` canvas stage, so the notebook and the website must agree numerically.
5. `shaded_area_under_curve(x, y)` → trapezoidal area, reused for `W = ∫p dV` and for the `T2-70` speed-band probability.

### 10.3 Plots

1. **The four processes on one p–V diagram** — isochoric, isobaric, isothermal and adiabatic legs from a common start state, coloured and labelled, with the enclosed work area shaded for the isothermal leg. Demonstrates concept 2.6 and the T–S/p–V comparison of §8.
2. **Adiabatic vs isothermal family** — `pV^γ = const` against `pV = const` for 1 mol of He (`γ = 5/3`), reproducing `T3-77`. Log–log inset or a second panel with `ln p` vs `ln V`, whose slope is `−γ`, reproducing `T3-69`.
3. **Entropy vs temperature for a heating body** — `ΔS(T)` for 1 kg of water between 273.15 K and 373.15 K, marking the area under the curve as `mc ln(T₂/T₁)`; reproduces `W-20260923-2b`.
4. **Entropy balance bar chart for `T4-57`** — the three bars `+215 J/K` (water), `−190 J/K` (reservoir), `+25 J/K` (universe) with the universe bar highlighted.
5. **Maxwell–Boltzmann speed distribution** — `f(v)` for O₂ at 250 K with the 100–150 m/s band shaded, plus the three characteristic speeds marked; the shaded area is `0.034`, reproducing `T2-70`.
6. **Thermal expansion family** — `L(T)` for steel, aluminium and copper over −50…+50 °C, and the same for a 1 km water column, showing why the water column's `2.1 cm/K` is the relevant number for sea level.

Every plot: title, axis labels **with units**, legend, grid, `constrained_layout`.

### 10.4 Self-check assertions (expected values)

These must run as `assert` statements and print a PASS/FAIL summary; each expected value is taken from the official solution files quoted in §9.1.

| # | Assertion | Expected value | Source |
| --- | --- | --- | --- |
| 1 | `abs(dL_eiffel - 0.058) < 5e-4` for `α = 1.2e-5 /K`, `L = 321 m`, `ΔT = 15 K` | `ΔL = 0.058 m` | `T1-Sol` P50 |
| 2 | `abs(dL_water_col - 0.21) < 5e-3` for `β = 2.1e-4 /K`, `L₀ = 1.0e3 m`, `ΔT = 1 K` — the value implied by the sheet's own substitution; the sheet prints `2.1e-2 m` (§12 item 12) | `ΔL = 0.21 m` (sheet prints `2.1e-2 m`) | `T1-Sol` P54 |
| 3 | `abs(Q_pot - 2.4718e6) / 2.4718e6 < 1e-3` (0.750 kg Al pot + 2.50 kg water to boiling, then vaporise 0.750 kg) | `Q = 2.47 MJ` | `T1-Sol` P74 |
| 4 | `abs(t_pot - 4943.6) / 4943.6 < 1e-3` at `P = 500 W` | `t = 4.94e3 s` | `T1-Sol` P74 |
| 5 | `abs(M_coffee - 33.0) < 0.5` | `M = 33.0 g` | `T1-Sol` P80 |
| 6 | `abs(d_blubber - 0.101) / 0.101 < 5e-3` with `k = 0.2 J/(s·m·K)`, `A = 2.00 m²`, `ΔT = 38.0 K`, `P = 150 W` | `d = 0.101 m` | `T1-Sol` P96 |
| 7 | `abs(p_santa_fe - 0.749) / 0.749 < 2e-3` for the 1.38× expansion from 1.00 atm, packed at `T₁ = 293 K` and opened at `T₂ = 303 K` | `p₂ = 0.749 atm` | `T2-Sol` P20 |
| 8 | `abs(v_rms_he - 177) < 1` at `T = 5.00 K`, `M = 4.003 g/mol` | `177 m/s` | `T2-Sol` P39 |
| 9 | `abs(E_room - 3.28e6) / 3.28e6 < 5e-3` for `p = 9.5e4 Pa`, `V = 23 m³` | `3.28e6 J` | `T2-Sol` P42 |
| 10 | `abs(Q_air - 249) < 1` and `abs(Q_xe - 150) < 1` for 1.5 mol, 25.0 → 33.0 °C at constant `V` | `249 J` / `150 J` | `T2-Sol` P58 |
| 11 | `abs(frac_O2 - 0.034) < 2e-3` for 100–150 m/s at 250 K (`scipy.integrate.trapezoid` over `f(v)`) | `0.034` | `T2-Sol` P70 |
| 12 | `abs(W_AB - 200) < 10` and `abs(W_ADCB - 600) < 15` for the four paths of the official p–V figure | `200 J` / `600 J` | `T3-Sol` P28 |
| 13 | `abs(dU_AB - 1600) < 10` for 3100 J of heat in an isobaric expansion | `1600 J` | `T3-Sol` P42 |
| 14 | `abs(W_on - 850) < 10` for 400 J added to 10 mol monatomic gas, `ΔT = 10 K` | `850 J` | `T3-Sol` P65 |
| 15 | `abs(gamma_fit - 1.39) < 0.05` from a power-law fit `p = k V^{−γ}` on the official table (the sheet's `scipy.optimize.curve_fit` gives `1.389 ± 0.037`; a straight-line fit of `ln p` vs `ln V` gives `1.401`) | `γ = 1.39 ± 0.04` (diatomic) | `T3-Sol` P69 |
| 16 | `abs(Q_mono - 1.1355e4) / 1.1355e4 < 5e-3` for 1 mol monatomic gas expanded isobarically to 3× its volume (the sheet's own script prints `11355 J`; its box says `11.0e3 J` — §12 item 14) | `1.14e4 J` (sheet box: `11.0e3 J`) | `T4-Sol` P19 |
| 17 | `abs(e_engine - 0.667) / 0.667 < 5e-3` for `W = 100.0 J`, `Q_c = 50.0 J` | `0.667` | `T4-Sol` P23 |
| 18 | `abs(COP_ref - 1.67) / 1.67 < 5e-3` for `Q_c = 500 J`, `Q_h = 800 J` | `1.67` | `T4-Sol` P30 |
| 19 | `abs(W_carnot - 381) / 381 < 5e-3` for `Q_h = 1000 J` between 20 °C and 200 °C | `381 J` | `T4-Sol` P39 |
| 20 | `abs(dS_isothermal - 0.0667) / 0.0667 < 2e-2` for 20 J of reversible work at 27 °C | `0.067 J/K` | `T4-Sol` P44 |
| 21 | `abs(dS_per_mol + 13.38) / 13.38 < 5e-3` for isothermal compression from `V` to `V/5` at 300 K (the sheet's own working line gives `−13.38`; its box rounds to `−13` — §12 item 14) | `−13.38 J/(K·mol)` (sheet box: `−13 J/(K·mol)`) | `T4-Sol` P45 |
| 22 | `abs(dS_univ - 25.0) / 25.0 < 5e-2` for 200 g water at 0 °C against an 80 °C reservoir | `25 J/K` (> 0 always) | `T4-Sol` P57 |
| 23 | `abs(T_final - 353.15) < 0.01` (same setup as 22) | `80 °C` | `T4-Sol` P57 |
| 24 | `abs(W_tS - 600) < 20` for the Carnot cycle drawn in T–S (`W = Q_h − Q_c = 1200 − 600`) | `600 J`, `e = 0.50` | `T4-Sol` P61 |
| 25 | `abs(T_bridge - 1.4) / 1.4 < 5e-2` for `L = 1158 m`, `ΔT = 100 K`, `α = 12e-6 /K` | `1.4 m` | `wk-20260902-1` |
| 26 | `abs(T_mix - 27.2) / 27.2 < 5e-3` for the Opg. 17.39 balance (Cu 0.5 kg and water 0.17 kg at 20 °C, Fe 0.25 kg at 85 °C; `c = 387, 4186, 452 J/(kg·K)`) | `27.2 °C` | `wk-20260902-2` |
| 27 | `abs(p_interstellar - 3.77e-17) / 3.77e-17 < 1e-2` for `ρ = 1 atom/cm³`, `T = 2.73 K`, `k_B = 1.381e-23` (the sheet's `3.7e-17 Pa` is the 2-s.f. truncation of this) | `3.77e-17 Pa` (sheet: `3.7e-17 Pa`) | `wk-20260909-2` |
| 28 | `abs(T_state - 296) < 1` for the `T_a = T_c` state of the 19.38 cycle | `296 K` | `wk-20260916-1` |
| 29 | `abs(dS_water_1kg - 1.31e3) / 1.31e3 < 2e-2` for 1 kg water, 273.15 → 373.15 K, `c = 4190` | `1.31e3 J/K` | `wk-20260923-2` |

Two structural checks are added on top: `assert abs(integral_f_v - 1.0) < 1e-3` (the Maxwell–Boltzmann distribution is normalised), and `assert abs(W_TS - W_pV) / W_pV < 1e-6` (the work computed as an area in T–S equals the work computed as an area in p–V for the same Carnot cycle — the statement that motivates `thermo-carnot-cycle`).

**Not asserted:** `T1-64`'s temperature rise (the official solution's numeric value was lost in PDF extraction, see §12) and `W-20260923-1d`'s cooling-water mass (the sheet contradicts its own numbers). The notebook computes both but reports them as "not checked against an official value".

---

## 11. Examination relevance

### 11.1 What the course itself says about the exam

The E26 course-overview deck (`allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt`, slides 9–10) states:

> Eksamen
> • 4 timers eksamen
> • Multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)
> • Alle hjælpemidler tilladt, dog ingen internetadgang eller lokal LLM

So: a 4-hour multiple-choice exam drawing on the whole course (autumn **and** spring material), all aids allowed except internet and local LLMs. Because the exam covers both halves of the year, the thermodynamics block (autumn weeks 1–4) is examinable in every paper, and the spring half is not a separate exam.

The individual papers add the operational detail:

- `Exams_201705_English_Exam_pdf.txt`, `Exams_201708_English_Exam_pdf.txt` (2017) and `Exams_201905_English_Exam_pdf.txt`, `Exams_202005_English_Exam_pdf.txt` (2019, 2020) all say: answered in the task module at DTU Inside / CampusNet; **all questions must be answered**; an unanswered question is treated as the chosen answer "Don't know"; **wrong answers deduct** in the assessment; some questions have one correct option, others a combination of several. The 2017 papers and the 2020 paper use "Don't know" as an explicit option (16 occurrences in each 2017 paper, 18 in 2020); the 2019 paper uses "Do not know" (20 occurrences).
- The two most recent papers drop negative marking. `..._202412_Exam_pdf.txt` (Dec 2024): "Incorrect answers do not count negatively in the assessment. ... Partially correct answers will contribute positively to the evaluation." `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` (Dec 2025, Danish/English): "Forkerte svar trækker ikke ned i bedømmelsen ... Nogle, ikke helt rigtige, svarmuligheder trækker op i bedømmelsen." The Dec-2025 paper labels each item **SINGLE ANSWER** (12 items) or **MULTIPLE ANSWER** (11 items), plus one language-choice item (Q1).
- The `Exams/10060 Fysik (PG) Physics (PF) 20250602 - Copy.pdf` summer test is 2 hours with 15 questions; the Dec papers are 4 hours.

`project/docs/CONVENTIONS.md` §3 states "negative marking" for *all* available papers. That is contradicted by the Dec-2024 and Dec-2025 papers, which explicitly say wrong answers are **not** penalised and partly-correct answers score positively. **Follow the paper you are preparing for** — the safest strategy under the newer marking scheme is still to answer everything, since "Don't know" and a wrong answer now carry the same cost, but an unforced guess is free rather than negative.

### 11.2 Thermodynamics question counts, derived from the exam texts

Counts below were produced by splitting each paper's text on its `Question N.` headings and then reading **every** matched question to classify it as thermodynamics or not (keyword hits were manually checked; false positives such as 2017-05 Q6 (friction), 2019-05 Q12/Q13/Q15 (pipe flow, grinding wheel), 2020-05 Q13 (conveyor belt), 2024-05 Q12/Q13 (friction, fusion reactor), 2025-06 Q12 (fusion reactor — nuclear physics, not thermodynamics), 2025-12 Q7 (Airbus, matched "engine") and the June-2025 summer test Q12 (fusion reactor) were excluded).

| Paper (file in `project/extracted/text/`) | Date | Duration | Course no. | Questions | **Thermo questions** | Which ones |
| --- | --- | --- | --- | --- | --- | --- |
| `Exams_201705_English_Exam_pdf.txt` | Sat 20 May 2017 | 4 h | 10018 | 15 | **3** | Q13 composite-rod conduction, Q14 diatomic ideal gas isobaric→linear, Q15 heat engine on a T–S diagram |
| `Exams_201708_English_Exam_pdf.txt` | Sat 26 Aug 2017 | 4 h | 10018 | 15 † | **3** | Q12–Q14, one shared p–V stem + 2 continuations (Q15 is a heat-pumps question) |
| `Exams_201905_English_Exam_pdf.txt` | Sat 25 May 2019 | 4 h | 10018 | 19 | **4** | Q16–Q19, one shared T–V stem + 3 continuations (identify the processes, T at c for an adiabatic return, work in the cycle, entropy generated) |
| `Exams_202005_English_Exam_pdf.txt` | Sat 16 May 2020 | 4 h | 10018 | 18 | **4** | Q15–Q18, one shared p–V stem + 3 continuations (T at c, total ΔS, work and heat) |
| `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` | Thu 23 May 2024 | 2 h | 10060 | 14 | **0** | none — the paper covers uncertainties, kinematics, forces, collisions and rotation, and contains no thermodynamics |
| `..._202412_Exam_pdf.txt` | Sat 14 Dec 2024 | 4 h | 10063 | 26 | **6** | Q11 heating curve with phase change, Q12 ideal-gas temperature, Q14 p–V statements, Q15 isobaric cooling, Q16 combined engine, Q18 isothermal compression entropy (Q13 and Q17 are heat-pumps questions) |
| `..._202506_Exam_Copy_pdf.txt` | Mon 2 Jun 2025 | 4 h | 10062 | 25 | **6** | Q14 boiling water, Q15 conduction through a pot base, Q16 p–V cycle, Q17 temperature at point D, Q18 adiabatic ball compression, Q19 Carnot-device efficiency |
| `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` | Mon 22 Dec 2025 | 4 h | 10060 | 24 | **4** | Q11 sealed bag in the airport, Q12 H₂ vs O₂ containers, Q13 isobaric/isothermal/adiabatic expansion, Q15 p–V cycle (Q10 and Q14 are heat-pumps questions) |

† The 2017-08 header says 15 questions; the extraction contains only 14 `Question N.` headings (numbered 1, 3–15 — the "Question 2" heading is lost in the text layer). The count of 15 is taken from the paper's own header, and the loss of a Question 2 heading does not affect the thermo count, since the thermo items are Q12–Q14.

**Totals over the eight graded sittings: 24 thermodynamics questions out of the 144 physics questions there (146 items in all, two of them administrative language selectors), about 17 %.** The table above is a census of eight *papers*, not of the eight graded sittings: it omits the 2-hour course-10060 summer test of 2 June 2025 (no thermodynamics item) and includes the 4-hour course-10062 paper of the same date, which belongs to a **different course** and is deliberately excluded from every corpus total in `project/docs/exams/exam-analysis.md` §3.3 — its six items are listed there as a census of what that paper contains, and are not counted in the total above. Five further items in the graded papers (Aug 2017 Q15, Dec 2024 Q13 and Q17, Dec 2025 Q10 and Q14) are tagged `heat-pumps` in the authoritative per-paper fragments (`project/docs/exams/papers/`) and are counted under that topic instead, which is why the `thermodynamics` row of `project/docs/exams/exam-analysis.md` §4.1 reads 29 — 24 in the graded papers plus 5 in the training set.

Two further papers in the repository are relevant:

- `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` — the **2-hour summer test** for course 10060 on the same date (2 June 2025), 15 questions. Its questions Q2–Q13 are **identical** to the 4-hour course-10062 paper (the `Question 8` heading is lost in both extractions, so the two sets are compared from Q2–Q7 and Q9–Q13). The two papers then diverge: the 10060 paper's Q14 is the work-scaling question (a box pushed across a frictionless floor: work `W₁` to cover `d` in time `t`, what work `W₂` for the same `d` in time `3t`?) and its Q15 the two-disc energy question (a disc dropped onto a rotating disc; which graph of the total mechanical energy is possible?) — both mechanics — whereas the 10062 paper's Q14–Q19 are the six thermodynamics items. The 10060 paper therefore contains **no** thermodynamics question (only Q12, a fusion-reactor item, matched the keywords, and that is nuclear physics). The answer key for it is `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt` (answers for Q2–Q15). **Any citation of a 2025-06 question number above Q13 therefore refers to the course-10062 paper**, and is marked as such.
- The **written training exam** (`examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt`, Danish twin `examTraining_Eksamenstræning_Fysik_PG_10060_2025_Copy_pdf.txt`, solutions `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt`), 20 questions, "Written training exam, Physics (PG) December 2024". It contains **5** thermodynamics items: Q13 (raindrop warmed by air friction), Q14 (isothermal compression, entropy change of the gas), Q15 (which processes of a p–V cycle add or remove heat), Q16 (volume at point c) and Q17 (volume at point d) — Q16/Q17 are continuations of the Q15 stem. (The authoritative fragment `project/docs/exams/papers/examstraening2024.md:107` records `thermodynamics | 5 | Q13, Q14, Q15, Q16, Q17`, and `exam-analysis.md:334` counts Train 24 = 5; that fragment files Q13 under thermodynamics as the temperature-and-heat half of the course.)

### 11.3 Recurring question types

1. **A shared diagram stem followed by three or four separate numbered questions.** This is the single most frequent pattern: 2017-08 Q12–Q14, 2019-05 Q16–Q19, 2020-05 Q15–Q18, Dec-2025 Q15 (with Q13 in the same paper), and training Q15–Q17. The stem gives a p–V (or T–V) diagram of a monatomic ideal gas; the continuations ask (a) which leg is which process, (b) a temperature at a labelled point, (c) the work and/or heat in a sub-process, (d) the total entropy change. **Revising by learning the stem once and the four continuations separately is the highest-yield thing a student can do.**
2. **Ideal-gas state calculation.** Given `p`, `V`, `n`, find `T` (Dec-2024 Q12: 0.0200 mol, 1.35 atm, 3.20 L; Dec-2025 Q12: 5 mol H₂ vs 10 mol O₂ at equal temperature). Two-minute items; they anchor the longer cycle questions.
3. **Sign questions on a p–V diagram** — "during AB the gas does work `W_AB > 0`", "during BC heat `Q_BC > 0` is added" (Dec-2024 Q14), "which processes add heat to the system?" (2017-08 Q14; training Q15). These are multiple-answer items, so the student must tick *every* correct leg.
4. **Entropy.** "How much entropy is generated in the various processes during the cycle?" (2019-05 Q19); "how does the entropy of the universe change?" for an isothermal compression (Dec-2024 Q18; training Q14). The expected answer always has `ΔS_univ ≥ 0`.
5. **Efficiency and COP versus Carnot.** "How effective could an optimal theoretical process be?" (2017-08 Q15); "how efficient is the freezer compared to a Carnot refrigerator?" (Dec-2024 Q13); "the combined engine of two heat engines" (Dec-2024 Q16); heat-pump COP used as a refrigerator (Dec-2024 Q17); "a schematic thermodynamic device with `T_h`, `T_c`, `Q_h`" (Jun-2025 Q19).
6. **Calorimetry and phase change.** Heating curve with a plateau (Dec-2024 Q11); boiling 2.3 L of water on a 1.5 kW gas burner (Jun-2025 Q14); the coffee-cup evaporation problem is the same family.
7. **Thermal transport.** A composite copper/aluminium rod between liquid nitrogen and boiling water (May-2017 Q13); heat through the steel base of a pot (Jun-2025 Q15).
8. **Kinetic theory.** `v_rms`, internal energy of a gas, equipartition (Dec-2025 Q12 compares H₂ and O₂ containers).

### 11.4 Traps that decide marks

- **Gauge versus absolute pressure.** `T2-30` and the Dec-2025 Q11 bag question both require distinguishing them; a gauge pressure can legitimately be negative.
- **`ΔE_int = Q − W` with `W` = work done *by* the gas.** The sign of every answer flips if this is inverted. The book convention (used in all four official solution sets) is `Q` in, `W` out.
- **Isothermal ⇒ `ΔE_int = 0`, but `Q ≠ 0` and `W ≠ 0`.** A frequent wrong option is "isothermal ⇒ no heat".
- **Adiabatic ⇒ `Q = 0`, but `W ≠ 0` and `ΔE_int ≠ 0`.**
- **Area in p–V is work; area in T–S is heat.** Dec-2024 Q14 and the 2017-05 Q15 heat-engine question are built on exactly this distinction.
- **Carnot efficiency needs kelvin**, `e_C = 1 − T_c/T_h`; using Celsius gives a nonsense number (and for `T_c = 20 °C` it even gives a negative efficiency).
- **`COP ≠ 1/e`** — for a refrigerator, `COP = Q_c/W = T_c/(T_h − T_c)`, which can exceed 1.
- **Entropy is a state function**: you may integrate `Q/T` along any *reversible* path between the same two states, even when the actual process is irreversible; `ΔS_univ` for an irreversible process is strictly positive, and zero only for an ideal reversible one.
- **Celsius vs kelvin inside `ln(T₂/T₁)`** — `ΔS = mc ln(T₂/T₁)` needs absolute temperature.

### 11.5 Revision order

1. **Ideal-gas law and the combined gas law** — cheapest, fastest, needed by every other item.
2. **Reading a p–V diagram**: the four standard processes, sign of `W`, sign of `Q`, sign of `ΔE_int` on each leg, and which areas are work. This single skill unlocks the largest share of the marks.
3. **First law and the sign convention**; `ΔE_int = Q − W`; `C_V`, `C_p`, `γ`, `Q = nCΔT` for each process.
4. **Entropy**: `ΔS = mc ln(T₂/T₁)`, `nR ln(V₂/V₁)`, `ΔS_univ`, and the "choose a reversible path" method for irreversible processes.
5. **Engines, Carnot, efficiency and COP** (jointly with the `heat-pumps` topic).
6. **Calorimetry, phase changes, evaporation cooling.**
7. **Conduction, convection, radiation; thermal expansion and thermal stress.**
8. **Kinetic theory**: `v_rms`, `E = (3/2)pV`, equipartition, Maxwell–Boltzmann.

Then, for every diagram-style question, practise the four-question continuation pattern (identify the legs → a temperature → work/heat → entropy) until it is automatic.

---

## 12. Uncertainties and open questions

1. **Four weekly sheets are internally inconsistent; their own values are quoted, not "corrected".**
   - `wk-20260909-1`, part b: the sheet writes `n = 0.01038 mol` and `m = 0.04335 g` with `M = 4.00 g/mol`. Those two cannot both hold: `0.01038 mol × 4.00 g/mol = 0.04152 g`. The brief quotes the sheet's `0.04335 g` and flags the inconsistency; the notebook does not assert either value in a self-check.
   - `wk-20260916-2`, part d: the `ab` line of the internal-energy table is written as `3.25 · (3/2)(T_b − T_a)` — **no `R` factor** — whereas the `bc` line reads `3.25 · (3/2) R (T_c − T_b)`. The transcription preserves both exactly and notes the underlined "altså" under `3.25 · 3/2`.
   - `wk-20260923-1`, part d: the sheet's cooling-water mass is `1.01×10⁶ kg`, and a crossed-out `8.75×10⁵ kg` sits next to it. Using the sheet's own `P_C = 1.70×10³ MW` with `c = 4190 J/(kg·K)` and `ΔT = 0.14 K` gives `2.90×10⁶ kg`, which matches neither value. The crossed-out number's status (wrong answer being corrected, or an abandoned alternative) cannot be determined from the image.
   - `wk-20260930-3`: the sheet's own preceding line gives `T₁/T₃ = 2^{−1/6}`, but the boxed result is written `ΔS = −(1/8) n c_p ln 2`. The `(1/8)` denominator does not follow from the sheet's `2^{−1/6}`, which would give `−(1/6)`. The transcriber read the denominator as 8 and noted it may be a handwriting/authoring inconsistency.
   Also note `wk-20260930-1`, Question 14: the sheet asks for `T` from `p = 1.5 atm` and `V = 5 L` and answers `T = 277 K`, but **never states `n`** on the sheet — the number cannot be reproduced without assuming a value for the amount of substance.
2. **`T1-64` has no recoverable official answer.** The official solution file loses every inline number ("the total work done is . We can take Then we have , or ."), so only the statement's own arithmetic survives: `W = 20 rubs × 40.0 N × 0.075 m = 60 J`. The temperature rise needs the specific heat of tissue, which the extracted text does not give. It is therefore excluded from the notebook's self-check list.
3. **`g = 9.81 m/s²` versus `9.82 m/s²`.** The Danish note 1 (temperature and heat) uses `g = 9.82 m/s²` in its waterfall example (`h = c ΔT g = 4186 J/(kg·K) · 1.0 K · 9.82 m/s² = 430 m`; and `ΔT = g h / c = 9.82 · 51 / 4186 K = 0.12 K`). The course default used throughout this brief is `g = 9.81 m/s²`; the two differ in the third significant figure and only affect the note's worked example, not any official answer in the exercise sets.
4. **Negative marking is described inconsistently across the corpus.** `project/docs/CONVENTIONS.md` §3 asserts negative marking for all papers; the Dec-2024 and Dec-2025 papers explicitly say wrong answers are not penalised and partly-correct answers score positively. The most recent paper should be treated as authoritative for the current exam.
5. **The 2017-08 paper's question count survives only in its header.** The text layer has 14 `Question N.` headings (1, 3–15). The "15" used in §11.2 comes from the paper's own header sentence; the missing heading is for Question 2, which is not a thermodynamics item.
6. **The course number changed and the paper family is mixed.** The 2017–2020 papers are course **10018 "Physics 1"**; the Dec-2024 paper is course **10063**; the 4-hour June-2025 paper is course **10062**; the summer test, the Dec-2025 paper and the 2024 summer exam are course **10060**. Course numbers therefore cannot be used to identify "the" exam; only the date and duration can.
7. **There are three different formula booklets in the repository, with three different numbering schemes.**
   - `Formula Booklets/Unknown-5.pdf` (identical to `Notebooks/FormulaBookletOrganized.pdf`) is Ioannis Karras's *Physics formula booklet*; it is organised by Halliday chapter: "Temperature and Heat (Chapter 17)", "Thermal properties of matter (Chapter 18)", "First law of thermodynamics (Chapter 19)", "Second law of thermodynamics (Chapter 20)".
   - `Formula Booklets/Unknown-6.pdf` (identical to `Notebooks/FormulaBooklet.pdf`) is a student booklet with its own numbering (10.1–10.3 for the thermodynamics block) and the correct sign convention `ΔU = Q − W`.
   - `Formula Booklets/Unknown-7.pdf` is a student study summary (compiled by Afonso Rodrigues de Brito and Marta Delgado Ordiales) with sections 11.9 and 11.14.
   The Karras booklet is the one referenced in the header table; the others are useful cross-checks but their numbering does not match the official chapter numbers. The `Physics (PF) Formula Booklet.docx` in the 2026 folder uses the same *section titles* as the Karras booklet but refers to "table 1.2 in chapter 1.3 in the book", so it cannot be cross-referenced by chapter number either.
8. **Lecture-date attribution.** The dates in the header table (Tue 1, 8, 15 and 22 Sep 2026) come from the E26 course overview and the weekly problem-set sheets dated 2, 9, 16, 23 and 30 September 2026 (all Wednesdays, i.e. the day after each Tuesday lecture). The rooms and the 8.00–10.00 lecture slot come from the same overview. The `Slides_Lecture{2,3,4}_Thermo_10060_*` decks and the `allSlides_E26_*` decks are in a mixture of Danish and English; the Danish `noter-01`…`noter-05` HTML notes are the authoritative source for the formulas, as their LaTeX survives extraction intact.
9. **The weekly sheets do not carry the course's own exercise numbering** (except where a textbook problem number is written, e.g. "Opg. 17.39", "Opgave 18.2", "Exercise 19.45", "Opgave 18.58", "Opgave 19.38", "Exercise 20.44"). The exercise ids in §9.1 are therefore keyed on the transcript file name, not on a course-wide number. The 2026-09-02 sheet contains a *derivation* (Problem 1) and a *worked example* (Problem 2) rather than posed exercises; both are indexed because they are the students' actual revision material.
10. **The 2025 summer test's question text is only partly available.** The 2-hour 15-question paper `Exams/10060 Fysik (PG) Physics (PF) 20250602 - Copy.pdf` is present and its Q2–Q11 are identical to the 4-hour paper; the answer key `Exams/Exam_Physics_(PF) Summer 2025 Answers - Copy (1).pdf` covers Q2–Q15. What cannot be established is whether the 2-hour version is a shortened re-use of the same paper or a separate sitting; the identical Q2–Q11 text suggests the former.
11. **Open item for the website builder.** The `heat-pumps` topic shares `project/notebooks/Thermodynamics/` and covers COP, heat pumps and the Carnot refrigerator. The split used here is: thermodynamics keeps the *engine* side (Carnot efficiency, `e = W/Q_h`, cycle work, `ΔS_univ`), `heat-pumps` keeps the *device* side (COP, heating/cooling performance, heat-pump cycles). Exercise `T4-30` and `T4-61` sit in the official thermodynamics solution set but are device questions; they are referenced here only as entropy/cycle applications. If the `heat-pumps` brief chose a different split, these two cross-references need to be reconciled so the two pages do not contradict each other.
12. **The official `T1-Sol` P54 sheet is internally inconsistent by a factor of ten.** The sheet prints `ΔL = βL₀ΔT = (2.1×10⁻⁴/°C)(1×10³ m)(1.00 °C) = 2.1×10⁻² m`; the substitution it writes evaluates to `2.1×10⁻¹ m = 0.21 m`, which is also the value implied by the physics (21 cm of expansion per kelvin for a 1 km column of water). Following the "quote the sheet, do not fix it" rule, §5.1, §9.1 and §9.2 quote the sheet's boxed `2.1×10⁻² m` as the official answer, while the notebook self-check asserts the substitution-consistent `0.21 m` and prints both values side by side. Which value the grader expects cannot be determined from the repository.
13. **The `T2-Sol` P20 statement loses both temperatures in extraction.** The official solution file shows blanks where the two temperatures belong ("packed at a pressure of 1.00 atm and a temperature of [blank] … at a temperature of [blank]") and its working line is garbled to `1.0 1.38 273.15+20 = 0.749 atm`, with the numerator row reading `273.15+32`. Only the pair `T₁ = 293 K → T₂ = 303 K` (packed at 20 °C, opened at 30 °C) reproduces the official `0.749 atm`; the printed `273.15 + 20` and `273.15 + 32` give `0.777 atm` and `0.754 atm` instead. The brief and the self-check use 293 K / 303 K.
14. **Two official `T4-Sol` boxes round away their own body values.** P19 boxes `Q = 11.0×10³ J` while the sheet's own sympy output line is `Q12 = 11354.8455` (and it prints "Q = 11355 J"); P45 boxes `ΔS = −13 J/(K·mol)` while its own working line computes `−13.38 J/K/mol`. The self-checks assert the body's numbers (`1.1355×10⁴ J` and `−13.38 J/(K·mol)`) because those are what a notebook computes from the stated inputs; the exercise index quotes the boxed values, and both are printed in the notebook output.
15. **The interstellar pressure on `wk-20260909-2` is a 2-significant-figure truncation.** `p = k_BT/V` with `k_B = 1.381×10⁻²³ J/K`, `T = 2.73 K` and `V = 1 cm³ = 10⁻⁶ m³` gives `3.77×10⁻¹⁷ Pa`; the sheet writes `3.7×10⁻¹⁷ Pa`. The self-check asserts `3.77×10⁻¹⁷ Pa` and prints the sheet's `3.7×10⁻¹⁷ Pa` beside it.
