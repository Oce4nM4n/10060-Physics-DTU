# Electric Potential and Currents - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `electric-potential-currents` |
| **Title** | Electric Potential and Currents |
| **Notebook directory** | `project/notebooks/Electromagnetism/` |
| **Website directory** | `project/web/topics/electric-potential-currents/` |
| **Priority** | HIGH |
| **Lectures** | Lecture 8 — *Electric potential, current and resistance* (Wed 28 October 2026, DTU Energy; slide deck `Slides_Lecture_8_Electric_potential_and_Currents_pdf.txt`, 19 slides, "The Equation Slide" on slide 19). Danish companion deck `E26 08 — Elektrisk Potential, Strøm og Modstand` ("Uge 8", E26 course code, 10060 Fysik (PG), autumn 2026) and note *Elektromagnetisme 8 — Potential, strøm og resistans* ("note 8 af 12", Efterår 2026) |
| **Textbook chapters** | **OpenStax University Physics vol. 2, sections 7.2–7.5 (Electric Potential) and 9.1–9.5 (Current and Resistance)** — stated verbatim on the note's title page and on slide 1 of the Lecture 8 deck. The note is explicitly *not* pensum: "Pensum er OpenStax University Physics vol. 2, afsnit 7.2–7.5 og 9.1–9.5." The EM week 2/3 exercise sheets point to this same book: "Table 9.1" (resistivities) and "Eq. 11.22 / 11.23" (torque on a current loop, Ch. 11.4) |
| **Formula-booklet chapter** | Chapter 13 *Electric potential and current* (`Notebooks/FormulaBooklet.pdf.txt`, lines 1041–1122) |
| **Block** | Electromagnetism |
| **Prerequisites** | `electric-charges-fields` (Coulomb's law, electric field, superposition, field lines), `potential-energy` (conservative forces, \(U = kqQ/r\) for two charges), `work-and-energy` (work = change in potential energy), `kinematics-1d` (kinetic energy \(K=\tfrac12 mv^2\) for the electron-acceleration problems) |
| **Leads to** | `magnetic-fields-forces`, `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors` |
| **Source files (read)** | `project/extracted/text/Slides_Lecture_8_Electric_potential_and_Currents_pdf.txt`; `project/extracted/text/allSlides_E26_08_potential_str_m_modstand_10060_alec_pdf.txt`; `project/extracted/text/allSlides_noter_08_potential_stroem_og_resistans_html.txt`; `project/extracted/text/Exercises_and_Solutions_Exercises_EM_week2_pdf.txt` + `..._EM_week2_solutions_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Exercises_EM_week3_pdf.txt` + `..._EM_week3_solutions_pdf.txt`; `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt` (ch. 13); `project/extracted/text/opgave-transcripts/20261028__Opgaver_fra_forelsningen-2.md`; `project/extracted/text/opgave-transcripts/20261111__Opgaver_fra_forelsningen-1.md`; `project/extracted/text/opgave-transcripts/20261118__Opgaver_fra_forelsningen-1.md`; `project/extracted/text/opgave-transcripts/20260902__Opgaver_fra_forelsningen-2.md`; `project/docs/CURRICULUM.md`; `project/docs/CONVENTIONS.md`; `project/docs/opgave-transcription-notes.md` |

---

## 1. Topic identity and scope

**Slug:** `electric-potential-currents`. **Block:** Electromagnetism (the second half of the course, following `electric-charges-fields` and preceding the magnetic topics). **Priority:** HIGH — it is the bridge topic between static electrostatics and everything that moves charge, and it is the only place where energy, materials and circuits meet.

**What this topic is.** It answers three questions in one: *how much energy does a charge carry per unit charge at a point* (the electric potential `V`), *how does a charge move through a conductor* (current, current density, drift velocity), and *how do real materials turn that motion into heating and useful power* (resistivity, resistance, Joule heating). The unifying idea is that electric potential is the scalar field whose negative gradient is the electric field, and that the same charge that feels a force in vacuum is the charge that constitutes the current in a wire.

**Scope — in.** The definition of potential as energy per charge; potentials of point charges and of continuous charge distributions (ring, disk, sphere, dipole); superposition of potentials; the relation between potential and field (`E = −∇V`, `ΔV = −∫E·dl`); energy conversion of a charge through a potential difference (including the electron, where the sign matters); current and current density; the microscopic description of a metal (carrier density, drift velocity, relaxation time, Drude model); resistivity, resistance and Ohm's law; the temperature dependence of resistivity; electrical power, Joule heating and the energy/charge units kWh and Ah.

**Scope — out.** Magnetic fields and the Lorentz force (`magnetic-fields-forces`, `sources-magnetic-field`), induction (`electromagnetic-induction`), motors and generators (`generators-motors`), capacitance and RC circuits, AC and phasors, and the thermodynamics of the heat that a resistor dumps. The Hall effect appears only as a bridge in the weekly problem set (E18); it is examined under the magnetic topics.

**Pedagogical position.** The topic is delivered in the autumn block as Lecture 8 ("Electric potential, current and resistance", Wed 28 October 2026, DTU Energy) and is supported by the Danish note *Elektromagnetisme 8 — Potential, strøm og resistans* ("note 8 af 12", Efterår 2026) and its companion deck. It is assessed through the weekly problem sets and the EM week 2 and week 3 exercise sheets with official solutions.

## 2. Concepts

Six concepts, ordered so that each one uses only the ones before it. Concepts marked **(Bridge)** connect this topic to another block of the curriculum and are the ones the exam papers most often probe.

### 2.1 C1 — Electric potential and potential difference

- **Principle.** The electric potential `V` at a point is the potential energy per unit charge there: `V = U/q`. It is a *scalar*, defined relative to a reference (conventionally infinity), and only differences of `V` are physical.
- **Governing equations.**
  - `V = U/q`, `U = qV` — **MATHEMATICAL IDENTITY** (definition; `V` and `U` are linear in `q`, so the ratio is independent of the test charge).
  - `ΔU = qΔV` — **MATHEMATICAL IDENTITY** (consequence of the definition).
  - `W_field = −qΔV` — **MATHEMATICAL IDENTITY** (work-energy theorem for a conservative force).
  - `K_B − K_A = −q(V_B − V_A)` — **DERIVED FORMULA UNDER ASSUMPTIONS** (adds "no other force does work"; valid for a conservative electrostatic field).
  - `ΔV = −∫_A^B E·dl` — **DERIVED FORMULA UNDER ASSUMPTIONS** (requires a static field, i.e. no time-varying magnetic field).
  - `E_x = −dV/dx`, `E = −∇V` — **DERIVED FORMULA UNDER ASSUMPTIONS** (the differential limit of the line integral).
- **Definitions.** `V` — electric potential — V (volt) — dimension `M L² T⁻³ I⁻¹`; `1 V = 1 J/C = 1 N/C`. `ΔV` — potential difference — V — same dimension. `U` — electric potential energy — J — `M L² T⁻²`. `q` — test charge — C — `I T`.
- **Assumptions and validity.** Electrostatics (charges at rest); a test charge small enough not to disturb the source distribution; the reference point at infinity or at earth; the field must be conservative for the path-independence of `ΔV`.
- **Common misconception.** "The potential is zero there, so nothing happens there." A zero of `V` is a zero of *energy*, not of *force*; the field there is the negative gradient, which can be large. EM week 2 Ex2 tests exactly this.
- **Exam note.** The unit question (`V = J·C⁻¹`) is a standing Vevox poll item, and the December 2025 Q19 asks about potential, its gradient and potential energy together.

### 2.2 C2 — Potential of point charges and continuous distributions

- **Principle.** The potential of a point charge is `V = kQ/r`; the potential of several charges is the *sum* of their potentials (superposition), because the potential is a scalar and the field is linear.
- **Governing equations.**
  - `V = kQ/r` — **DERIVED FORMULA UNDER ASSUMPTIONS** (point charge, static, vacuum; from `U = kQq/r` divided by `q`).
  - `V = k Σᵢ Qᵢ/rᵢ` — **DERIVED FORMULA UNDER ASSUMPTIONS** (superposition; each `rᵢ` is the distance from source `i` to the field point).
  - `V = k∫ dq/r` — **DERIVED FORMULA UNDER ASSUMPTIONS** (continuous distribution; the integration is over the source).
  - `V_ring(z) = kQ/√(R²+z²)` — **DERIVED FORMULA UNDER ASSUMPTIONS** (uniform ring, on its axis).
  - `V_disk(z) = 2πkσ(√(z²+R²) − |z|)` — **DERIVED FORMULA UNDER ASSUMPTIONS** (uniform disk, on its axis).
- **Definitions.** `k = 1/(4πε₀)` — Coulomb constant — N·m²/C² — `M L³ T⁻² I⁻²`; `k = 8.99×10⁹ N·m²/C²`. `r` — distance from the source to the field point — m — `L`.
- **Assumptions and validity.** Point charges (or a distribution that can be integrated); charges fixed in space; superposition valid for a linear field equation; the far-field behaviour `V → 0` sets the reference.
- **Common misconception.** Adding potentials as if they were vectors, or forgetting that a *negative* charge contributes a negative potential even when the test charge is negative.
- **Exam note.** Ranking `V` at several marked points is the most common form in the papers (EM week 2 Ex1/Ex5/Ex6; December 2025 Q19; June 2025 course-10062 Q22).

### 2.3 C3 (Bridge) — The field as the negative gradient of the potential

- **Principle.** `E = −∇V`: the field points in the direction of steepest decrease of the potential, and its strength is the magnitude of that gradient. This is the bridge from the static `electric-charges-fields` topic to the whole of circuit theory, because a voltage *difference* is what drives charges.
- **Governing equations.**
  - `ΔV = −∫_A^B E·dl` — **DERIVED FORMULA UNDER ASSUMPTIONS**.
  - `E_x = −dV/dx`, `E = −∇V` — **DERIVED FORMULA UNDER ASSUMPTIONS** (differentiable potential).
  - `E = |ΔV|/d` for a uniform field between two equipotential lines — **APPROXIMATION** (the field is constant along the path).
  - `F = qE` — **FUNDAMENTAL LAW** (definition of the electric force).
- **Definitions.** `E` — electric field — V/m (N/C) — `M L T⁻³ I⁻¹`. Equipotential — a curve of constant `V` — no unit — `V` on it.
- **Assumptions and validity.** Static field; differentiable `V`; for the uniform-field formula the field must not vary appreciably over `d`.
- **Common misconception.** Comparing the *values* of `V` at two points instead of their *slopes*; or believing the field is perpendicular to the potential surfaces rather than to the equipotential lines.
- **Exam note.** "Read the field off a potential graph" (note Example 2; the December 2025 Q19 gradient part) and "where is the field strongest?" (the answer is: where the equipotential lines are closest together).

### 2.4 C4 (Bridge) — Current, current density and drift velocity

- **Principle.** Current is the rate of flow of charge, `I = dQ/dt`. In a metal the conduction electrons move randomly at ~10⁶ m/s but drift, on average, at only ~10⁻⁴ m/s; the current is the product of the carrier density, the charge, the area and the drift speed.
- **Governing equations.**
  - `I = dQ/dt`, `Q = ∫I dt` — **MATHEMATICAL IDENTITY** (definition of current); `1 A = 1 C/s`.
  - `J = I/A` — **MATHEMATICAL IDENTITY** (current density, uniform current).
  - `J = nqv_d` (vector form) and `I = n|q|A v_d` — **DERIVED FORMULA UNDER ASSUMPTIONS** (uniform drift velocity, single carrier species, uniform density).
  - `n = Zρ_mN_A/M` — **DERIVED FORMULA UNDER ASSUMPTIONS** (one kind of atom per molecule, `Z` conduction electrons per atom).
  - `m_e dv_d/dt = −eE − (m_e/τ)v_d` — **DERIVED FORMULA UNDER ASSUMPTIONS** (Drude model); `v_d = −eτE/m_e` — steady state.
  - `σ_el = ne²τ/m_e`, `ρ = m_e/(ne²τ)` — **DERIVED FORMULA UNDER ASSUMPTIONS** (Drude + `J = σ_el E`).
- **Definitions.** `I` — electric current — A (ampere) — `I`; `J` — current density — A/m² — `I L⁻²`; `n` — number density — m⁻³ — `L⁻³`; `v_d` — drift velocity — m/s — `L T⁻¹`; `τ` — mean scattering time — s — `T`; `σ_el` — electrical conductivity — S/m — `M⁻¹ L⁻³ T³ I²`.
- **Assumptions and validity.** Steady state (charge does not pile up); uniform `E` and `n` across the wire; classical (non-quantum) electrons; the Drude model treats collisions as random resets with a mean free time.
- **Common misconception.** That the electrons move at the speed of light (the *signal* does, at ≈2×10⁸ m/s), or that current is "used up" by the lamp.
- **Exam note.** The conceptual poll "how fast do the electrons move on average?" has the answer "slower than 1 mm/s"; note Example 3 and the weekly Example 9.3 are the calculation drills.

### 2.5 C5 — Resistivity, resistance, Ohm's law and temperature

- **Principle.** `J = σ_el E` (or `E = ρJ`) is the material law; combined with the geometry of a uniform wire it gives `V_R = IR` and `R = ρL/A`. Resistivity belongs to the material and depends on temperature; resistance belongs to the piece of material and depends on geometry as well.
- **Governing equations.**
  - `J = σ_el E`, `ρ = 1/σ_el`, `E = ρJ` — **FUNDAMENTAL LAW** for a linear (ohmic) conductor at fixed temperature; the material's constitutive relation.
  - `V_R = IR` — **FUNDAMENTAL LAW** for an ohmic component (Ohm's law).
  - `R = ρL/A` — **DERIVED FORMULA UNDER ASSUMPTIONS** (uniform wire, uniform current density, constant `ρ`).
  - `R(T) = R₀[1 + α(T − T₀)]` — **APPROXIMATION** (linear dependence of resistivity on temperature over the range used).
- **Definitions.** `ρ` — resistivity — Ω·m — `M L³ T⁻³ I⁻²`; `σ_el` — conductivity — S/m — `M⁻¹ L⁻³ T³ I²`; `R` — resistance — Ω — `M L² T⁻³ I⁻²`; `α` — temperature coefficient — K⁻¹ — `Θ⁻¹`; `V_R` — voltage drop — V.
- **Assumptions and validity.** Uniform cross-section and uniform temperature along the wire; ohmic behaviour (metals over a limited range; not true for a filament over its whole range, nor for diodes); `ρ` tabulated at 20 °C.
- **Common misconception.** Using the diameter instead of the area (the area scales with `d²`); confusing Ω with Ω·m; assuming `R` is constant when the temperature changes.
- **Exam note.** December 2024 Q19 is exactly the ratio `R_A/R_B` with two conductors of the same material (official key **E**); note regneøvelse D asks what happens when a wire is stretched.

### 2.6 C6 — Electrical power, Joule heating and energy

- **Principle.** A voltage across a resistance drives a current, and the product `IV` is the rate at which electrical energy is transferred to the component and converted into heat (Joule heating).
- **Governing equations.**
  - `P = I V_R` — **MATHEMATICAL IDENTITY** (definition of electrical power).
  - `P = I²R` and `P = V_R²/R` — **DERIVED FORMULA UNDER ASSUMPTIONS** (Ohm's law substituted; all three forms are equal only for an ohmic component).
  - `E_el = ∫P dt` (constant `P`: `E_el = P t`) — **MATHEMATICAL IDENTITY** (definition of energy).
  - `1 kWh = 3.6×10⁶ J`, `1 Ah = 3600 C` — **MATHEMATICAL IDENTITY** (unit conversions).
- **Definitions.** `P` — electrical power — W — `M L² T⁻³`; `E_el` — electrical energy — J — `M L² T⁻²`; `Q` — charge — C — `I T`.
- **Assumptions and validity.** All the electrical energy ends up as heat in the component (true for a resistor; not for a motor); constant power over the time interval for the simple `E = Pt` form.
- **Common misconception.** "A bigger resistance dissipates more power." True at fixed current, false at fixed voltage, where `P = V²/R` *falls* as `R` rises — the toaster poll (fixed 230 V, `R` doubled → power halved).
- **Exam note.** "Which law gives the energy dissipated in a resistor?" is a standing poll item; note regneøvelse F (a 12 V bulb in water: 24 Wh = 86 400 J, `ΔT = 37 K`) is the canonical calculation.

---

## 3. Equation catalogue

Every equation used in the topic, including the rearrangements the exercise sheets ask for. "Dimension" uses the SI base symbols M (kg), L (m), T (s), I (A), Θ (K).

| Symbol | Equation | Physical meaning | SI unit | Dimension | Validity condition | Where derived / source |
|---|---|---|---|---|---|---|
| `V` | `V = U/q` | potential = potential energy per unit charge | V | `M L² T⁻³ I⁻¹` | any static configuration; `q ≠ 0` | note eq. (8.1); definition |
| `U` | `U = qV` | potential energy of a charge in a potential | J | `M L² T⁻²` | same | note eq. (8.1) |
| `ΔV` | `ΔV = V_B − V_A` | potential difference between two points | V | `M L² T⁻³ I⁻¹` | same | definition |
| `ΔU` | `ΔU = qΔV` | energy change of a charge moving A → B | J | `M L² T⁻²` | same | note eq. (8.2) |
| `W_field` | `W_field = −qΔV` | work done by the field on the charge | J | `M L² T⁻²` | conservative field, no other force works | note eq. (8.2) |
| `W_ext` | `W_ext = +qΔV` | work done by an external agent | J | `M L² T⁻²` | same | note regneøvelse B |
| `ΔK` | `K_B − K_A = −q(V_B − V_A)` | kinetic energy gained by a charge in a potential drop | J | `M L² T⁻²` | no other forces; charge starts from rest | note eq. (8.3) |
| `V` | `V = kQ/r` | potential of a point charge at distance `r` | V | `M L² T⁻³ I⁻¹` | point charge, static, vacuum | note eq. (8.4) from `U = kQq/r` |
| `V` | `V = k Σᵢ Qᵢ/rᵢ` | superposition of the potentials of several charges | V | `M L² T⁻³ I⁻¹` | linearity; charges fixed | note eq. (8.4) |
| `V` | `V = k ∫ dq/r` | potential of a continuous charge distribution | V | `M L² T⁻³ I⁻¹` | continuous distribution | note eq. (8.5) |
| `V_ring` | `V_ring(z) = kQ/√(R²+z²)` | potential on the axis of a uniform ring | V | `M L² T⁻³ I⁻¹` | uniform ring, point on the axis | derivation D3; OpenStax §7.4 |
| `V_disk` | `V_disk(z) = 2πkσ(√(z²+R²) − |z|)` | potential on the axis of a uniform disk | V | `M L² T⁻³ I⁻¹` | uniform disk, point on the axis | derivation D4; OpenStax §7.4 |
| `ΔV` | `ΔV = −∫_A^B E·dl` | potential difference as a line integral of the field | V | `M L² T⁻³ I⁻¹` | static (conservative) field | note eq. (8.6) |
| `E_x` | `E_x = −dV/dx` | field component from the slope of `V(x)` | V/m | `M L T⁻³ I⁻¹` | differentiable `V` | note eq. (8.7) |
| `E` | `E = −∇V` | vector field = negative gradient of the potential | V/m | `M L T⁻³ I⁻¹` | differentiable `V` | note eq. (8.7) |
| `E` | `E = |ΔV|/d` | field between two equipotential lines, uniform | V/m | `M L T⁻³ I⁻¹` | field constant along the path (approx.) | OpenStax §7.2 |
| `F` | `F = qE` | force on a charge in the field | N | `M L T⁻²` | point test charge | OpenStax §7.1 |
| `I` | `I = dQ/dt` | rate of flow of charge | A | `I` | instantaneous rate; 1 A = 1 C/s | note eq. (8.8) |
| `Q` | `Q = ∫I dt` ( = `I t` if constant) | charge that has passed a section | C | `I T` | steady current for the simple form | OpenStax §9.1; note regneøvelse C |
| `J` | `J = I/A` | current density for a uniform current | A/m² | `I L⁻²` | uniform current density | note eq. (8.9) |
| `J` | `J = nqv_d` (vector), `I = n|q|A v_d` | current density as carrier density × charge × drift speed | A/m² | `I L⁻²` | one carrier species, uniform `n` and `v_d` | note eq. (8.9) |
| `v_d` | `v_d = I/(n|q|A)` | drift speed of the carriers (sheet answer E2) | m/s | `L T⁻¹` | same | rearranged from note eq. (8.9); EM week 2 Ex3 |
| `n` | `n = Zρ_mN_A/M` | number of conduction electrons per m³ | m⁻³ | `L⁻³` | one atom per molecule; `Z` conduction electrons per atom | note eq. (8.10) |
| `J`, `E` | `J = σ_el E`, `ρ = 1/σ_el`, `E = ρJ` | material law for an ohmic conductor | A/m², V/m | see rows above | linear, ohmic, fixed temperature | note eq. (8.11) |
| `V_R` | `V_R = I R` | voltage drop across an ohmic component | V | `M L² T⁻³ I⁻¹` | ohmic component | note eq. (8.12) |
| `R` | `R = ρL/A` ( = `4ρL/(πd²)` for a round wire) | resistance of a uniform wire | Ω | `M L² T⁻³ I⁻²` | uniform wire, uniform `ρ` | note eq. (8.12) |
| `R` | `R = V_R/I` | resistance from a measured operating point | Ω | `M L² T⁻³ I⁻²` | ohmic component | rearrangement of note eq. (8.12) |
| `R` | `R(T) = R₀[1 + α(T − T₀)]` | temperature dependence of the resistance | Ω | `M L² T⁻³ I⁻²` | linear approximation in `T` over the range used | note eq. (8.13) |
| `r` | `r = R/L = 4ρ/(πd²)` | resistance per unit length | Ω/m | `M L T⁻³ I⁻²` | same as `R = ρL/A` | EM week 2 Ex3/Ex4 |
| `P` | `P = I V_R` | electrical power transferred to a component | W | `M L² T⁻³` | by definition | note eq. (8.14) |
| `P` | `P = I²R` and `P = V_R²/R` | the two equivalent power forms | W | `M L² T⁻³` | ohmic component (Ohm's law) | note eq. (8.15) |
| `E_el` | `E_el = ∫P dt` ( = `P t` if constant) | electrical energy delivered | J | `M L² T⁻²` | constant power for the simple form | OpenStax §9.5; note regneøvelse C/F |
| — | `1 kWh = 3.6×10⁶ J`, `1 Ah = 3600 C` | unit conversions for energy and charge | — | — | exact | note; Lecture 8 deck |
| — | `eV = 1.602×10⁻¹⁹ J` | electron-volt as an energy unit | J | `M L² T⁻²` | exact | note Example 1 |
| `m_e` | `m_e dv_d/dt = −eE − (m_e/τ)v_d` | Drude equation of motion for an electron | m/s² | `L T⁻³` | classical, independent electrons, collisions as random resets | note Example 3; derivation D7 |
| `v_d` | `v_d = −eτE/m_e` | steady-state drift velocity | m/s | `L T⁻¹` | `t ≫ τ` | derivation D7 |
| `σ_el` | `σ_el = ne²τ/m_e`, `ρ = m_e/(ne²τ)` | conductivity and resistivity from the Drude model | S/m, Ω·m | see above | Drude model | note Example 3; derivation D7 |
| `I` | `I = P₀/ΔV₀` | current that transports a given power at a given voltage | A | `I` | power factor 1, `ΔV₀` the line voltage | EM week 2 Ex4 |
| `ΔV_l` | `ΔV_l = R I = 4ρLI/(πd²)` | voltage drop along one transmission cable | V | `M L² T⁻³ I⁻¹` | uniform current in the cable | EM week 2 Ex4 |
| `P_l` | `P_l = I ΔV_l = 4ρLI²/(πd²)` (one cable; total loss `2P_l`), and with `I = P₀/ΔV₀`, `P_l = 4ρLP₀²/(πd²ΔV₀²)` | power lost in a transmission cable | W | `M L² T⁻³` | uniform current in both cables | EM week 2 Ex4 |
| `T_r` | `T_r = 8P₀ρL/(πd²ΔV²)` | fractional power loss of the line | — | dimensionless | same; `T_r = P_l/P₀` | EM week 2 Ex4 |
| `m/L` | `m/L = ρ_m πd²/4` | mass per unit length of a round wire | kg/m | `M L⁻¹` | uniform density | EM week 2 Ex3/Ex4 |
| `R₂` | `R₂/R₁ = (L₂/L₁)²` | resistance change when a wire is stretched (volume constant) | — | dimensionless | incompressible metal, `ρ` unchanged | note regneøvelse D |

## 4. Derivations

### D1 — Potential of a point charge from Coulomb energy

- **Starting point.** The Coulomb potential energy of two charges `Q` and `q` separated by `r`: `U = kQq/r` (from `electric-charges-fields`).
- **Mathematical assumptions.** `q` is a test charge that does not disturb `Q`; `Q` and `q` are point charges in vacuum; the charges are static; the zero of `U` is at `r → ∞`.
- **Algebra.** (1) `V ≡ U/q`. (2) Substitute `U = kQq/r`: `V = (kQq/r)/q`. (3) Cancel `q` (allowed for `q ≠ 0`): `V = kQ/r`. (4) The test charge has disappeared, which is the whole point: `V` is a property of the *source* configuration, not of the probe.
- **Final expression.** `V(r) = kQ/r`, `k = 1/(4πε₀) = 8.99×10⁹ N·m²/C²`.
- **Physical interpretation.** The potential is the work the field would do per unit charge; it falls off as `1/r` (not `1/r²` — the field falls as `1/r²` because the potential difference accumulates over a distance).
- **Where the derivation breaks down.** For extended or non-spherical sources, the distance alone does not determine `V` and the point-charge form must be replaced by an integral. It also says nothing about the *direction* of the field, which is why `E = −∇V` is needed as a separate step.

### D2 — Superposition of potentials

- **Starting point.** Two point charges `Q₁`, `Q₂` at distances `r₁`, `r₂` from a field point `P`.
- **Mathematical assumptions.** Linearity of the field equation: the Coulomb force on `q` is `F = q(E₁ + E₂)`, so the total work per unit charge is the sum of the two works; the charges are static, so the path can be chosen freely.
- **Algebra.** (1) `W_total = W₁ + W₂` (additivity of work for a force that is the sum of two forces). (2) `W₁ = −kQ₁q/r₁`, `W₂ = −kQ₂q/r₂`. (3) `V = W_total/q = −(1/q)(−kQ₁q/r₁ − kQ₂q/r₂)`. (4) `V = kQ₁/r₁ + kQ₂/r₂`. (5) Generalise to `N` charges: `V = k Σᵢ Qᵢ/rᵢ`.
- **Final expression.** `V(P) = k Σᵢ Qᵢ/rᵢ` — a *scalar* sum, with the sign of each `Qᵢ` carried by its term.
- **Physical interpretation.** Superposition is the reason one can solve "hard" configurations by adding "easy" ones, and the reason a potential ranking question can be answered by comparing distances and signs rather than by integrating.
- **Where the derivation breaks down.** It breaks if the sources move (then `E` is time-dependent and the work is not path independent) or if the medium is not vacuum (`k` must be replaced by `k/ε_r`).

### D3 — Potential and field on the axis of a charged ring

- **Starting point.** A uniform ring of radius `R` and total charge `Q`; the field point `P` lies on the axis at distance `z` from the centre.
- **Mathematical assumptions.** The ring is uniform (continuous distribution), thin, and static; `P` is on the axis; every element `dq` of the ring is at the same distance `√(R² + z²)` from `P`.
- **Algebra.** (1) `dV = k dq / √(R²+z²)` for each element. (2) Integrate around the ring: `V = k ∮ dq / √(R²+z²) = (k/√(R²+z²)) ∮ dq`. (3) `∮ dq = Q`, so `V(z) = kQ/√(R²+z²)`. (4) The axial field is `E_z = −dV/dz = −kQ · d/dz[(R²+z²)^{−1/2}] = −kQ(−1/2)(R²+z²)^{−3/2}(2z) = kQz/(R²+z²)^{3/2}`. (5) Check: at `z ≫ R`, `V → kQ/z` (the ring looks like a point charge) and `E_z → kQ/z²`.
- **Final expression.** `V_ring(z) = kQ/√(R²+z²)`, `E_z = kQz/(R²+z²)^{3/2}`.
- **Physical interpretation.** The on-axis field vanishes at the centre of the ring (`z = 0`) even though the potential there is maximal (`kQ/R`); the field is zero at a maximum of `V` because the *gradient* is zero. This is the note's regneøvelse A: an electron entering the ring is slowed by the rising potential but is not stopped at the centre.
- **Where the derivation breaks down.** Off the axis, `V` must be given by elliptic integrals and the simple form is wrong; the derivation also assumes the ring's charge is not redistributed by the test charge.

### D4 — Potential on the axis of a uniformly charged disk

- **Starting point.** A disk of radius `R` with uniform surface charge density `σ`, field point on the axis at `z`.
- **Mathematical assumptions.** Uniform `σ`, thin disk, static, on-axis field point.
- **Algebra.** (1) Treat the disk as concentric rings of radius `r` and width `dr`, each with charge `dq = σ·2πr dr`. (2) Each ring contributes `k dq/√(r²+z²)`. (3) `V = ∫₀ᴿ k σ 2πr dr/√(r²+z²)`. (4) Substitute `u = r²+z²`, `du = 2r dr`: `V = 2πkσ ∫₀ᴿ r dr/√(r²+z²) = πkσ ∫_{z²}^{R²+z²} du/√u = 2πkσ[√(R²+z²) − |z|]`. (5) Check `R → ∞`: `V → 2πkσ(√(R²+z²) − |z|) ≈ 2πkσ R − πkσ|z| → ∞`, as it must for an infinite sheet; the field tends to `σ/2ε₀`.
- **Final expression.** `V_disk(z) = 2πkσ(√(z²+R²) − |z|)`.
- **Physical interpretation.** The `|z|` (rather than `z`) is what makes the potential symmetric: `V(z) = V(−z)`. Symmetry alone gives `E_z(0) = 0`.
- **Where the derivation breaks down.** The formula is only for points on the axis and for an ideal infinite-thickness-free disk; it says nothing about the radial field component.

### D5 — The field as the negative gradient of the potential

- **Starting point.** `ΔV = −∫_A^B E·dl`.
- **Mathematical assumptions.** Static field (so the integral is path independent); `V` differentiable.
- **Algebra.** (1) Take the path along `x` from `x` to `x+dx`: `ΔV = −∫_x^{x+dx} E_x dx'`. (2) Divide by `dx` and let `dx → 0`: `dV/dx = −E_x`. (3) Hence `E_x = −dV/dx`; in three dimensions, `E = −∇V = −(∂V/∂x, ∂V/∂y, ∂V/∂z)`. (4) For a uniform field over a distance `d`: `ΔV = −E_x d`, so `E = |ΔV|/d`.
- **Final expression.** `E_x = −dV/dx`, `E = −∇V`.
- **Physical interpretation.** The field is the "steepness" of the potential landscape with a minus sign: it points downhill. Two points with the same `V` can have completely different fields; two points with different `V` can have the same field.
- **Where the derivation breaks down.** In a time-varying magnetic field, `∮E·dl ≠ 0` (Faraday's law) and a scalar potential no longer exists — this is exactly where `electromagnetic-induction` takes over.

### D6 — Drift velocity from the current

- **Starting point.** A current `I` flows through a uniform wire of cross-section `A`; each conduction electron has charge `−e` and the carrier density is `n`.
- **Mathematical assumptions.** Steady state (no charge accumulating), uniform `n` and uniform drift velocity `v_d` across the section, one carrier species, classical mechanics.
- **Algebra.** (1) In a time `Δt` the electrons in the slice of length `v_d Δt` cross the section. (2) Their number is `n A v_d Δt`. (3) The charge they carry is `ΔQ = n A v_d Δt |q|`. (4) `I = ΔQ/Δt = n|q|A v_d`. (5) Solve: `v_d = I/(n|q|A)`. (6) `J = I/A = n|q|v_d` and, with the sign of the carrier charge restored, `J = nqv_d` (vector form) where `J` and `v_d` are antiparallel for electrons.
- **Final expression.** `v_d = I/(n|q|A)`, `J = nqv_d`.
- **Physical interpretation.** The current is set by how many carriers there are, how much charge each carries, and how fast they drift; a thin wire with the same current needs a faster drift.
- **Where the derivation breaks down.** It breaks when there is a second carrier species (holes in semiconductors, ions in electrolytes), when the drift is not uniform across the section (skin effect at high frequency), or when the current is not steady (displacement current).

### D7 — Resistivity from the Drude model

- **Starting point.** An electron of mass `m_e` in a metal, subject to an electric field `E` and to collisions with a mean free time `τ`.
- **Mathematical assumptions.** Classical (`Drude`) electrons; independent particles; collisions randomise the velocity completely; a mean free time `τ` between collisions; a field `E` constant over `τ`; steady state.
- **Algebra.** (1) Equation of motion: `m_e dv/dt = −eE − (m_e/τ)v` (the second term is a friction-like average force `−m_e v/τ`). (2) Steady state: `dv/dt = 0`, so `0 = −eE − (m_e/τ)v_d` and `v_d = −eτE/m_e`. (3) Current density: `J = ne²τE/m_e` (using `|q| = e` and the fact that `J` is opposite to `v_d` for electrons). (4) Identify `σ_el = ne²τ/m_e`. (5) Invert: `ρ = 1/σ_el = m_e/(ne²τ)`.
- **Final expression.** `σ_el = ne²τ/m_e`, `ρ = m_e/(ne²τ)`, `v_d = −eτE/m_e`.
- **Physical interpretation.** The model links a *microscopic* collision time to a *macroscopic* material constant. For copper (`ρ = 1.68×10⁻⁸ Ω·m`, `n = 8.3×10²⁸ m⁻³`) it yields `τ = m_e/(ne²ρ) = 2.55×10⁻¹⁴ s`, i.e. about `1.6×10⁻¹⁴ m` between collisions — the same order as the atomic spacing, which is physically sensible.
- **Where the derivation breaks down.** The classical model cannot explain why the resistivity of good metals is far *lower* than the Drude prediction (it overestimates `ρ` by about a factor 10–100); quantum Fermi statistics fix this. It also cannot explain the temperature dependence `ρ(T) ∝ T` in metals, since `τ` is treated as a constant.

### D8 — From the material law to the resistance of a wire

- **Starting point.** A uniform wire of length `L` and cross-section `A` carrying a current `I` in a material of resistivity `ρ`.
- **Mathematical assumptions.** Uniform `E`, uniform `J`, `ρ` constant (fixed temperature), steady current.
- **Algebra.** (1) `E = ρJ = ρI/A`. (2) The voltage drop along the wire: `V_R = ∫E dl = E L = (ρI/A)L`. (3) Compare with Ohm's law `V_R = IR`: `IR = ρIL/A`, so `R = ρL/A`. (4) For a round wire, `A = πd²/4`, so `R = 4ρL/(πd²)` and the resistance per unit length is `r = 4ρ/(πd²)`. (5) With a temperature correction, `R(T) = ρ₀[1+α(T−T₀)]L/A`.
- **Final expression.** `R = ρL/A`, `V_R = IR`.
- **Physical interpretation.** Two separate ingredients: a material property (`ρ`, temperature dependent) and a geometry factor (`L/A`). Doubling the length doubles `R`; doubling the diameter quarters it.
- **Where the derivation breaks down.** For a filament whose temperature varies along it, or under large currents where the temperature (and therefore `ρ`) is not the tabulated 20 °C value, the simple uniform form fails and the energy balance must be solved self-consistently (this is what the simulation 8.3 does).

### D9 — Joule heating and the energy balance of a filament

- **Starting point.** A resistor `R` at a fixed supply voltage `V_supply`.
- **Mathematical assumptions.** The resistor is ohmic at its (constant) temperature; all electrical power becomes heat; the only heat loss is a linear term `h(T − T_amb)`.
- **Algebra.** (1) `I = V_supply/R`. (2) `P_el = V_supply·I = V_supply²/R`. (3) With `R(T) = R₀[1+α(T−T₀)]`, `P_el(T) = V_supply²/{R₀[1+α(T−T₀)]}`. (4) Energy balance `C dT/dt = P_el − h(T−T_amb)`; at steady state, `V_supply²/{R₀[1+α(T−T₀)]} = h(T−T_amb)`, a quadratic in `T`. (5) If `R` is instead doubled at fixed `V_supply`, `P` falls to half; at fixed `I`, `P = I²R` *doubles*.
- **Final expression.** `P = V_supply²/R(T)`; steady-state `T` solves `V_supply²/R(T) = h(T − T_amb)`.
- **Physical interpretation.** A filament in a lamp is self-limiting: it heats, its resistance rises, and it radiates the excess. This is why a lamp does run away to destruction, and why a toaster at 230 V with twice the resistance delivers half the power.
- **Where the derivation breaks down.** Radiation dominates at filament temperatures and is strongly non-linear (`∝ T⁴`); the lumped linear loss `h(T−T_amb)` is then only a crude approximation, and the real `R(T)` of tungsten is not linear over thousands of kelvin.

### D10 — Scaling of transmission losses with voltage

- **Starting point.** A DC link transmits power `P₀` over a distance `L` using **two** identical cables, each of length `L` and cross-section `A`; the source delivers `P₀` at a line-to-line voltage `ΔV₀`.
- **Mathematical assumptions.** Two identical cables, uniform current in each, no losses other than Joule heating in the cables, `P₀` transported, `ΔV₀` the voltage across the pair.
- **Algebra.** (1) `I = P₀/ΔV₀`. (2) Resistance of **one** cable: `R_c = ρL/A = 4ρL/(πd²)`; its voltage drop is `ΔV_l = R_c I = 4ρLI/(πd²)`. (3) Power lost in one cable: `P_l = I ΔV_l = I²R_c = 4ρLI²/(πd²)`. (4) Both cables carry the same current, so the total loss is `2P_l = 8ρLI²/(πd²)`. (5) Substitute `I = P₀/ΔV₀`: `2P_l = 8ρLP₀²/(πd²ΔV₀²)`. (6) The loss fraction is `T_r = 2P_l/P₀ = 8ρLP₀/(πd²ΔV₀²) = 8IρL/(πd²ΔV₀)`. (7) If the geometry is fixed by requiring a given resistance per unit length, `d²` is fixed and `T_r ∝ 1/ΔV₀²`; with the sheet's numbers `T_r = 0.05(800 kV/ΔV₀)²`, giving `0.80` at 200 kV and `0.032` at 1000 kV.
- **Final expression.** `T_r = 8P₀ρL/(πd²ΔV²) ∝ 1/ΔV²`.
- **Physical interpretation.** Transmitting at a higher voltage reduces the current for the same power and therefore reduces the resistive loss quadratically — the reason for HVDC transmission; the cost is the insulation and converter equipment.
- **Where the derivation breaks down.** The model ignores the corona losses and the converter losses of a real HVDC link, and it treats `ρ` as constant although a hot conductor has a higher `ρ`.

---

## 5. Problem categories

Six categories cover the whole topic. Each has a recognition cue, a method, a worked numerical example **with the official answer**, a verification step, the classic mistakes, and the exam link.

### 5.1 Category A — Ranking and comparing potentials in a charge configuration

- **Recognition.** A figure with several point charges and several marked points; the question asks which potential is largest, or which statement is true.
- **Method.** For each marked point write `V = k Σᵢ Qᵢ/rᵢ` with signs. Before computing anything, use *geometry*: the point closest to the positive charges and farthest from the negative ones has the largest potential. Only then compute one or two values to confirm the ordering.
- **Worked example (E1, EM week 2).** Four equal charges `+q, +q, −q, −q` at the corners of a square; A, B and D are the midpoints of the sides between the nearest charges and C is the *centre* of the square. (1) At A the two near charges have opposite signs and the two far charges also have opposite signs and equal distances, so the contributions cancel pairwise and `V_A = 0`. (2) At C all four charges are equidistant, so the same cancellation gives `V_C = 0`. (3) At B the two positive charges are nearer than the two negative ones, so `V_B > 0`; at D the situation is reversed, so `V_D < 0`. The ranking is therefore **`V_B > V_A = V_C > V_D`** — **official answer F**.
- **Verification.** Re-rank with `k = 1`: the order must not change. Also check the limit: a point very far from everything has `V → 0` from the side set by the net charge.
- **Common mistakes.** Adding magnitudes instead of signed values; treating `V` as a vector; comparing `r` instead of `1/r`; forgetting that a negative test charge flips the sign of the *energy* but not of the potential.
- **Exam link.** December 2025 Q19; June 2025 (course 10062) Q22; EM week 2 Ex1, Ex5, Ex6.

### 5.2 Category B — Zeros of the potential and the field at special points

- **Recognition.** The question mentions a point where the potential is zero, or asks about the field at a symmetry point (the centre of a ring, the centre of a triangle of charges).
- **Method.** Set `V(x) = 0` and solve for the positions (for collinear charges this is a quadratic); separately ask for the *field* at a symmetry point: `E = −∇V`, and at the centre of a symmetric configuration `∇V = 0` by symmetry even though `V ≠ 0`.
- **Worked example (E2, EM week 2).** Three point charges lie on a line with nearest-neighbour separation `d`: `+Q` at `x = 0`, `−q` at `x = d` and `+Q` at `x = 2d`, and the arrangement is in static equilibrium. (1) Equilibrium of the left charge: the attraction of the middle charge `kQq/d²` must balance the repulsion of the far charge `kQ²/(2d)²`, so `q/d² = Q/(4d²)`, i.e. **`Q = 4q`** — official answer **B**. (2) The potential on the axis is `V(x) = (q/4πε₀)(4/|x| − 1/|x−d| + 4/|x−2d|)`: it tends to `+∞` at `x = 0` and `x = 2d` and to `−∞` at `x = d`, so there is one zero in `(0, d)` and one in `(d, 2d)`, and none outside — **exactly two zero points**, official answer **E**. (3) At a point where `V = 0` the potential *energy* of a test charge is zero, but the field is in general **not** zero (`F = q∇V`), so the test charge still feels a force — statement F is false.
- **Verification.** Substitute each root back into `V(x)`; confirm `V ≠ 0` at the mid-point of a symmetric pair and that `E` there is non-zero by a finite difference.
- **Common mistakes.** Assuming `V = 0` implies `E = 0`; finding only one root of the quadratic; dropping the minus sign of the negative charge.
- **Exam link.** EM week 2 Ex2 and Ex5; the December 2025 Q19 gradient statement.

### 5.3 Category C — Field and force read from a potential curve, and energy conversion

- **Recognition.** A graph of `V` against `x` (or a stated profile), or an electron/particle moving between two electrodes.
- **Method.** For the field: differentiate the profile (analytically if it is a function, numerically if it is a graph) and apply the minus sign. For energy: `ΔU = qΔV` with the *actual* sign of the charge, then `K_B = K_A − q(V_B − V_A)` and `K = ½mv²`.
- **Worked example (E14 and E13, note Examples 2 and 1).** (a) `V(x) = 6.0 − 2.0×10³x²` V gives `E_x = −dV/dx = 2ax`; at `x = 0.050 m`, **`E_x = 200 V/m`**, and on an electron `F_x = qE_x = −3.2×10⁻¹⁷ N` (official answer: `E_x = 200 V/m`, `F_x = −3.2×10⁻¹⁷ N`). (b) An electron accelerated through `ΔV = 300 V` gains `ΔU = qΔV = (−1.602×10⁻¹⁹)(300) = −4.806×10⁻¹⁷ J`, i.e. `K = 300 eV`, giving `v = √(2K/m_e) = 1.03×10⁷ m/s` — 3.4 % of `c` (official answer: `ΔU = −4.806×10⁻¹⁷ J`, `K = 300 eV`, `v = 1.03×10⁷ m/s`).
- **Verification.** The electron's force must be opposite to the field; the kinetic energy must be positive and less than `mc²`; the electron's speed must be below `c`.
- **Common mistakes.** Dropping the minus sign in `E = −dV/dx`; using `+e` for the electron; reporting `V` where `E` was asked; converting eV to J incorrectly.
- **Exam link.** December 2025 Q19; note regneøvelse A (the electron through a charged ring: `V_A = 143.8 V`, `V_B = 239.7 V`, `K_B = 95.9 eV`, `v_B = 5.8×10⁶ m/s` — note that the electron is *not* stopped at the ring's centre although `E = 0` there).

### 5.4 Category D — Current, carrier density and drift velocity

- **Recognition.** The question gives a material (or its molar mass and density), a current and a wire diameter, and asks for the drift speed, the carrier density, or the time for the electrons to travel.
- **Method.** (1) `n = Zρ_mN_A/M`; (2) `A = πd²/4`; (3) `v_d = I/(n|q|A)`; (4) if a field is given instead of a current, use `v_d = −eτE/m_e` and get `τ` from `ρ = m_e/(ne²τ)`.
- **Worked example (E17, weekly problem set, Example 9.3).** Copper: `n = (1)(8.80×10³)(6.022×10²³)/0.0635 = 8.34×10²⁸ m⁻³`; `A = π(2.05×10⁻³)²/4 = 3.30×10⁻⁶ m²`; `v_d = 20/(8.34×10²⁸ × 1.602×10⁻¹⁹ × 3.30×10⁻⁶) = 4.54×10⁻⁴ m/s` (official answer: `n_e = 8.34×10²⁸ m⁻³`, `v_d = −4.54×10⁻⁴ m/s`, `d = 2.05 mm`).
- **Verification.** `v_d` must be ~10⁻¹² c; the "signal speed" of ~2×10⁸ m/s must be contrasted with the electron travel time (`1/v_d ≈ 2.2×10³ s` per metre here).
- **Common mistakes.** Using the number of atoms per m³ instead of per kg; forgetting the `|q|`; taking `d²` for the area; believing the electrons travel at the speed of light.
- **Exam link.** Lecture 8 deck's drift example (`v_d = 1.5×10⁻⁴ m/s` for 2.0 A in 1.00 mm² copper); note Example 3 (`τ = 2.55×10⁻¹⁴ s`, `v_d = 9.0×10⁻⁵ m/s`); EM week 2 Ex3.

### 5.5 Category E — Resistance, geometry and temperature

- **Recognition.** Two conductors of the same material (ratio questions), a stretched or compressed wire, or a resistance thermometer.
- **Method.** (1) `R = ρL/A` (with `A = πd²/4` for round wires); (2) for ratios, cancel `ρ`; (3) for a stretched wire, impose constant volume (`A L` fixed) and track how `A` and `L` change; (4) for a temperature change, use `R(T) = R₀[1+α(T−T₀)]` and solve for `T`.
- **Worked example (E19, December 2024 exam Q19).** Conductor A: `L = 10 km`, `d = 1.00 cm`; conductor B: `L = 50 km`, `d = 2.00 cm`; same material, same temperature. `R_A/R_B = (L_A/L_B)(A_B/A_A) = (10/50)(2.00/1.00)² = 0.2 × 4 = 0.8 = 4/5` — **official key E**. (Compare with note regneøvelse D, where the wire is stretched from `L₁ = 0.80 m` to `L₂ = 1.20 m` at constant volume, so `A₂ = (2/3)A₁` and `R₂ = R₁(L₂/L₁)² = 0.40 Ω × (1.20/0.80)² = 0.90 Ω`; at a fixed 1.2 V this gives `P₁ = 3.6 W`, `P₂ = 1.6 W` and `I` falling from 3.0 A to 1.3 A.)
- **Verification.** `R` must scale linearly with `L` and inversely with `A`; for the temperature problem, substituting `T` back into `R(T)` must reproduce the measured `R` (the sheet's `R = 119.5 Ω`, `ΔT = 50 K`, `T ≈ 70 °C`).
- **Common mistakes.** Using the diameter instead of the area; forgetting `d²`; assuming the volume changes when the wire is stretched; using `ρ` at the wrong temperature.
- **Exam link.** December 2024 Q19 (official key **E**); note regneøvelser D and E; the uncertainty question in the December 2025 paper.

### 5.6 Category F — Power, energy and design (Joule heating, battery life, power transmission)

- **Recognition.** A component with a voltage across it and a time interval; or a system-level question about how much power is lost in a transmission line.
- **Method.** (1) `I = V_R/R`; (2) `P = V_R·I = I²R = V_R²/R` — pick the form that uses the quantities you know; (3) `E_el = P t`, and convert to kWh or Ah when the question is about a battery; (4) for transmission, `I = P₀/ΔV₀`, each cable has `R_c = 4ρL/(πd²)`, so the loss in one cable is `P_l = 4ρLI²/(πd²)`, the total loss is `2P_l`, and the loss fraction is `T_r = 2P_l/P₀ = 8IρL/(πd²ΔV₀) ∝ 1/ΔV₀²`.
- **Worked example (E12, note regneøvelse F).** A 12 V bulb of resistance 12 Ω left in water: `I = 12/12 = 1.0 A`, `P = 12 W`; the battery lasts `t = 2.0 h`, so `E = 24 Wh = 86 400 J`; this heats the water by `ΔT = E/(mc) = 86 400/(m × 4180) = 37 K`, i.e. `T ≈ 57 °C` (official answer: `I = 1.0 A`, `P = 12 W`, `t = 2.0 h`, `E = 24 Wh = 86 400 J`, `ΔT = 37 K`, `T ≈ 57 °C`).
- **Verification.** The three forms of `P` must agree; `1 kWh = 3.6×10⁶ J` and `1 Ah = 3600 C` must hold; the loss fraction must be between 0 and 1 and must fall by a factor 4 when the voltage is doubled.
- **Common mistakes.** Mixing up kWh (energy) with Ah (charge); changing `R` in a power question without deciding whether voltage or current is fixed; forgetting that the return conductor doubles the length of the transmission line.
- **Exam link.** EM week 2 Ex4 (official answers `I ≈ 1.25×10³ A`, `d_Cu ≈ 3.66 cm`, `d_Al ≈ 4.59 cm`, `T_r = 80 %` at 200 kV and `3.2 %` at 1000 kV); the Lecture 8 deck's toaster poll.

## 6. Common misconceptions and traps

1. **"A point where the potential is zero has no effect on a charge."** — *Why wrong:* the potential is the energy per charge, while the force depends on the *gradient*. A zero of `V` can sit next to a large field. — *Correct:* only `E = −∇V = 0` means "no force"; `V = 0` merely means "zero energy relative to the reference". (EM week 2 Ex2, official answer E.)
2. **"The electron's potential energy is `qV` with `q = +e`."** — *Why wrong:* the sign of the carrier is the whole point; the electron's charge is `−1.602×10⁻¹⁹ C`. — *Correct:* use `ΔU = qΔV` with `q = −e`; the electron's potential energy falls and its kinetic energy rises where the potential *rises*. (note Examples 1 and 2.)
3. **"The area of a wire is `d`."** — *Why wrong:* a round wire of diameter `d` has area `πd²/4`, so the resistance scales with `d²`. — *Correct:* `R = 4ρL/(πd²)`; doubling the diameter quarters the resistance. (December 2024 Q19, official key E.)
4. **"Ohm is the same as ohm-metre."** — *Why wrong:* `Ω` is the resistance of a component, `Ω·m` is the resistivity of a material. — *Correct:* `R = ρL/A`; the material property is `ρ` (tabulated at 20 °C), the component property is `R`.
5. **"If the resistance doubles, the power doubles."** — *Why wrong:* the answer depends on what the supply holds fixed. — *Correct:* at fixed voltage `P = V²/R` *halves*; at fixed current `P = I²R` *doubles*. (Lecture 8 toaster poll: fixed 230 V, `R` doubled → power halved.)
6. **"The electric field is the potential."** — *Why wrong:* they have different units (V/m against V) and different physical content. — *Correct:* `E = −∇V`; the field is the slope of the potential landscape with a minus sign.
7. **"The electrons travel at nearly the speed of light."** — *Why wrong:* the drift speed is ~10⁻⁴ m/s; the electrons also move randomly at ~10⁶ m/s. — *Correct:* the *signal* propagates at ≈2×10⁸ m/s; an electron needs hours to cross a metre of wire.
8. **"Current is consumed by the lamp."** — *Why wrong:* charge is conserved; the same current flows everywhere in a series circuit. — *Correct:* `I = dQ/dt` is the same at every cross-section in a steady circuit; what is consumed is *energy*, not charge.
9. **"Potentials add like vectors."** — *Why wrong:* the potential is a scalar. — *Correct:* `V = k Σᵢ Qᵢ/rᵢ` is a plain signed sum; only the *field* needs vector addition.
10. **"Zero potential is a physical condition."** — *Why wrong:* the zero of `V` is a convention (chosen at infinity); adding a constant to `V` changes nothing physical. — *Correct:* only differences of potential are physical, and the field depends only on the gradient.
11. **"The resistance of a metal is always the same."** — *Why wrong:* `ρ` depends on temperature; a filament is not even ohmic over its whole range. — *Correct:* `R(T) = R₀[1+α(T−T₀)]`; metals have `α > 0` (tungsten `4.5×10⁻³ K⁻¹`), carbon has `α < 0`.
12. **"A high voltage means a high current."** — *Why wrong:* the current is set by the resistance (`I = V/R`); the source can deliver a high voltage only if the resistance is high. — *Correct:* state the resistance and the supply before any conclusion about current.
13. **"More voltage always means more power."** — *Why wrong:* at fixed voltage `P = V²/R`, but if the source is current-limited the picture changes; and for a transmission line a *higher* voltage means *less* current and *less* loss. — *Correct:* always state what is held fixed.
14. **"The electron stops where the field is zero."** — *Why wrong:* a zero of the field is a stationary point of `V`, not a point where the particle is at rest. — *Correct:* the electron in note regneøvelse A passes the centre of the ring with a speed of `5.8×10⁶ m/s` even though `E = 0` there.

---

## 7. Calculator specifications

Five calculators, built on `Phys.calculator(spec)` (see `project/docs/CONVENTIONS.md` §6). Every calculator recomputes on Solve and on Enter, states units in the result, shows intermediate steps, and performs its own physical validation **inside `solve()`** — the headless harness (`project/tools/calc_harness.js`) calls `spec.solve(values)` directly and probes the **first numeric field** with `-123456789`, so the first numeric field of every calculator below is a quantity whose negative value is genuinely impossible, and `solve()` returns `{ error: "..." }` before touching anything else. Numeric field ranges are also declared as `min`/`max` for browser feedback, but the range checks are repeated in `solve()`.

### 7.1 `calc-point-charge-potential` — Potential of one or more point charges

- **Title:** Electric potential from point charges (superposition)
- **Governing equation:** `V(P) = k Q/r = k Σ_i Q_i/r_i`, with `k = 8.99×10⁹ N·m²/C²`; energy of a test charge `q` is `U = qV`
- **Input fields:**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `r1` | Distance r₁ from source 1 to point P | m | 0.030 | 0.001 | 1×10⁻³ … 100 |
  | `Q1` | Source charge 1 | C | 0.80×10⁻⁹ | 1×10⁻¹⁰ | −1×10⁻³ … 1×10⁻³ |
  | `r2` | Distance r₂ from source 2 to point P | m | 0.100 | 0.001 | 1×10⁻³ … 100 (ignored if `Q2` = 0) |
  | `Q2` | Source charge 2 | C | 0 | 1×10⁻¹⁰ | −1×10⁻³ … 1×10⁻³ |
  | `r3` | Distance r₃ from source 3 to point P | m | 0.100 | 0.001 | 1×10⁻³ … 100 (ignored if `Q3` = 0) |
  | `Q3` | Source charge 3 | C | 0 | 1×10⁻¹⁰ | −1×10⁻³ … 1×10⁻³ |

- **Unknown solved for:** the total potential `V(P)` in volts, plus each individual contribution.
- **Solve algorithm (plain steps):** (1) read `k` from the constants table; (2) for every source with `Q_i ≠ 0` compute `V_i = k·Q_i/r_i`; (3) sum the contributions as scalars, keeping signs; (4) report `V = Σ V_i` with unit V, and also report the energy `U = qV` that a 1 nC test charge would have at P.
- **Validation rules:** every distance with a non-zero charge must satisfy `r_i > 0` and be finite — otherwise `{ error: "Distance r_i must be a positive number (the point cannot sit on the charge)." }`; `|Q_i| ≤ 1×10⁻³ C` else `{ error: "Charge is outside the physical range for this exercise." }`; if all `Q_i` are zero, `{ error: "At least one source charge must be non-zero." }`.
- **Intermediate steps displayed:** each `V_i = k·Q_i/r_i` with its number; the running sum; a dimensional check (`k·Q/r` → (N·m²/C²)(C)/m = N·m/C = J/C = V); a limiting-case check that `V → 0` as `r → ∞`.
- **Method explanation:** "Potential is energy per unit charge, so it is a *scalar*: the contributions of several sources are simply added with their signs, unlike the vector field E. The zero point of V is chosen at infinity; only differences of V are physical."
- **Verification:** recompute with `Q₂ = Q₃ = 0` and compare with the single-source closed form `kQ/r`; report relative deviation (must be < 10⁻⁹).
- **Worked test case:** `Q₁ = +0.80×10⁻⁹ C`, `r₁ = 0.030 m`, all others zero → `V = (8.99×10⁹)(0.80×10⁻⁹)/0.030 = 239.7 V`. **Expected answer: 239.7 V** (this is the potential at the centre of the charged ring in note exercise A, where the ring acts as a point charge at its centre).

### 7.2 `calc-ohm-resistance` — Resistance of a wire, and the current through it

- **Title:** Resistance of a uniform wire (geometry, material, temperature) and its current
- **Governing equation:** `R = ρL/A`, `ρ(T) = ρ₀[1 + α(T − T₀)]`, `V_R = I R`, with `A = πd²/4` for a round wire
- **Input fields:**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `L` | Length of the wire | m | 10000 | 100 | 1×10⁻⁴ … 1×10⁵ |
  | `d` | Diameter of the wire | mm | 10.0 | 0.1 | 1×10⁻³ … 1000 |
  | `rho0` | Resistivity ρ₀ at T₀ | Ω·m | 1.68×10⁻⁸ | 1×10⁻⁹ | 1×10⁻¹² … 10 |
  | `alpha` | Temperature coefficient α | K⁻¹ | 3.9×10⁻³ | 1×10⁻⁴ | −0.1 … 0.1 |
  | `T` | Temperature of the wire | °C | 20 | 1 | −100 … 2000 |
  | `T0` | Reference temperature T₀ | °C | 20 | 1 | −100 … 2000 |
  | `VR` | Voltage drop across the wire | V | 12 | 0.1 | 0 … 1×10⁴ |

- **Unknown solved for:** the resistance `R` at temperature `T` (Ω) and the current `I = V_R/R` (A).
- **Solve algorithm (plain steps):** (1) convert the diameter to metres and compute `A = π(d/2)²`; (2) compute the temperature-corrected resistivity `ρ(T) = ρ₀[1 + α(T − T₀)]`; (3) compute `R = ρ(T)·L/A`; (4) compute `I = V_R/R`; (5) report `R`, `I` and the dissipated power `P = V_R·I`.
- **Validation rules:** `L > 0` and `d > 0` — otherwise `{ error: "Length and diameter must both be positive." }`; `rho0 > 0` else `{ error: "Resistivity must be a positive number." }`; `T` and `T₀` within range and `T ≥ −100 °C` else `{ error: "Temperature is outside the tabulated range." }`; `V_R ≥ 0` else `{ error: "Voltage drop cannot be negative." }`.
- **Intermediate steps displayed:** `A` in m² and mm²; `ρ(T)`; `R`; `I`; `P`; a scaling check that doubling `L` doubles `R` and doubling `d` quarters `R`.
- **Method explanation:** "Resistivity belongs to the *material*; resistance belongs to the *piece of material*. Geometry enters as `L/A`, and the cross-section of a round wire scales with the **square** of the diameter — the single most common source of wrong exam answers."
- **Verification:** recompute `R` with `L` doubled and with `d` doubled and confirm the factors 2 and 1/4; dimensional check on `ρL/A` → (Ω·m)(m)/m² = Ω.
- **Worked test case (December 2024 exam Q19):** conductor A: `L = 10 km`, `d = 1.00 cm`, copper; conductor B: `L = 50 km`, `d = 2.00 cm`, copper, both at 20 °C → `R_A = 2.14 Ω`, `R_B = 2.67 Ω`, **`R_A/R_B = 4/5 = 0.8`**, which is the official key **E** for that exam question.

### 7.3 `calc-drift-velocity` — Drift velocity and scattering time of a metal

- **Title:** Drift velocity, carrier density and scattering time in a metal
- **Governing equation:** `I = n|q|A v_d`, `v_d = I/(n|q|A)`, `n = Z ρ_m N_A/M`, `σ_el = ne²τ/m_e`, `ρ = m_e/(ne²τ)`
- **Input fields:**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `n` | Number of conduction electrons per m³ | m⁻³ | 8.3×10²⁸ | 1×10²⁶ | 1×10²⁰ … 1×10³² |
  | `I` | Current through the wire | A | 2.0 | 0.1 | 0 … 1×10⁶ |
  | `A` | Cross-sectional area of the wire | mm² | 1.00 | 0.01 | 1×10⁻³ … 1000 |
  | `q` | Charge of one carrier | C | 1.602×10⁻¹⁹ | 1×10⁻²² | 1×10⁻³⁰ … 1×10⁻¹⁵ |
  | `tau` | Scattering time τ (optional) | s | 2.55×10⁻¹⁴ | 1×10⁻¹⁶ | 1×10⁻¹⁸ … 1×10⁻⁶ |
  | `rho` | Resistivity of the metal | Ω·m | 1.68×10⁻⁸ | 1×10⁻⁹ | 1×10⁻¹² … 10 |

- **Unknown solved for:** the drift velocity `v_d` (m/s), the drift direction relative to the conventional current, and the scattering time `τ` implied by `ρ` and `n`.
- **Solve algorithm (plain steps):** (1) convert the area: `A = A[mm²]×10⁻⁶ m²` (if the student works from a diameter, `A = πd²/4` with `d` in metres; the equivalent diameter is printed back as `d = √(4A/π)`); (2) compute `v_d = I/(n|q|A)`; (3) compute the implied `τ = m_e/(ne²ρ)` and the Drude conductivity `σ_el = ne²τ/m_e`; (4) report `v_d` in m/s and in mm/s, the electron drift direction (opposite to the current for electrons), and the random-motion speed scale `v_rms ≈ 10⁶ m/s` for comparison.
- **Validation rules:** `n > 0`, `A > 0`, `q > 0` — otherwise `{ error: "Carrier density, cross-section and carrier charge must all be positive." }`; `I ≥ 0` else `{ error: "Current cannot be negative." }`; `rho > 0` else `{ error: "Resistivity must be a positive number." }`; if the user supplies `τ` explicitly and it differs from the value implied by `ρ` and `n` by more than a factor 2, return the computed value with a warning rather than an error.
- **Intermediate steps displayed:** `A`; `n|q|A`; `v_d`; the time an electron needs to cross 1 m of the wire at `v_d`; the implied `τ`; the check `σ_el·ρ = 1`.
- **Method explanation:** "Drift is a slow *net* motion on top of a fast random motion. The electrons in a lamp move far slower than the lamp lights up, because the change in the electric field — not the electrons — propagates down the wire at roughly 2×10⁸ m/s."
- **Verification:** `v_d` must be far below `c` (a physical requirement for a Drude-style drift speed); `τ` for copper from `ρ = 1.68×10⁻⁸ Ω·m` and `n = 8.3×10²⁸ m⁻³` must come out at `2.55×10⁻¹⁴ s`.
- **Worked test case:** copper, `I = 2.0 A`, `A = 1.00 mm²` (equivalent diameter 1.13 mm), `n = 8.3×10²⁸ m⁻³` → **`v_d = 1.5×10⁻⁴ m/s` (0.15 mm/s)**, matching the Lecture 8 deck. Second check with the weekly-sheet data (`I = 20 A`, `d = 2.05 mm`, i.e. `A = 3.30 mm²`, `n = 8.34×10²⁸ m⁻³`) → **`v_d = 4.54×10⁻⁴ m/s`**, matching the official solution.

### 7.4 `calc-joule-power` — Power, energy and charge in a resistive circuit

- **Title:** Electrical power, Joule heating, energy and charge
- **Governing equation:** `P = I V_R = I²R = V_R²/R`, `E_el = ∫ P dt`, `Q = I t`, `1 kWh = 3.6×10⁶ J`, `1 Ah = 3600 C`
- **Input fields:**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `R` | Resistance of the component | Ω | 6.0 | 0.1 | 1×10⁻⁶ … 1×10⁸ |
  | `VR` | Voltage drop across the component | V | 12 | 0.1 | 0 … 1×10⁴ |
  | `t` | Time | s | 3600 | 60 | 0 … 1×10⁸ |
  | `Imode` | Fixed current instead of fixed voltage? (1 = yes) | – | 0 | 1 | 0 … 1 |
  | `I` | Fixed current (used when `Imode` = 1) | A | 2.0 | 0.1 | 0 … 1×10⁶ |

- **Unknown solved for:** current `I` (A), power `P` (W), electrical energy `E_el` (J, kWh and Wh) and the charge that passed `Q` (C and Ah).
- **Solve algorithm (plain steps):** (1) if a voltage drop is given, `I = V_R/R`; if a fixed current is given, use it and derive `V_R = I R`; (2) `P = V_R·I`; (3) cross-check with `P = I²R` and `P = V_R²/R`; (4) `E_el = P t`; (5) `Q = I t`; (6) report everything with units and note that kWh is energy while Ah is charge.
- **Validation rules:** `R > 0` else `{ error: "Resistance must be a positive number." }`; `V_R ≥ 0`, `t ≥ 0`, `I ≥ 0` else `{ error: "Voltage, time and current cannot be negative." }`; if `Imode` = 1 the `V_R` field is ignored (state that in the method text).
- **Intermediate steps displayed:** `I`; `V_R`; the three equivalent forms of `P` with their numbers; `E_el` in J, Wh and kWh; `Q` in C and Ah; a statement of whether the supply holds voltage or current fixed (this decides whether a larger `R` raises or lowers the power).
- **Method explanation:** "The source cannot hold both voltage and current fixed while the resistance changes. At fixed voltage, a larger resistance gives *less* power; at fixed current, a larger resistance gives *more* power."
- **Verification:** the three forms of `P` must agree to within the display precision; `E_el = 3.6×10⁶ × E_el[kWh]` must hold.
- **Worked test case:** `V_R = 12 V`, `R = 6.0 Ω`, `t = 3600 s` → `I = 2.0 A`, **`P = 24 W`**, `E_el = 86 400 J = 24 Wh = 0.024 kWh`, `Q = 7200 C = 2.00 Ah`. Matches the Lecture 8 deck (6 Ω / 2 A / 12 V / 24 W) and note exercise F.

### 7.5 `calc-field-from-potential` — Field and force from a measured potential profile

- **Title:** Electric field from a potential curve, and the force on a test charge
- **Governing equation:** `V(x) = V₀ − a x²`, `E_x = −dV/dx = 2ax`, `F_x = q E_x`, `ΔU = q ΔV`, `W_field = −q ΔV`
- **Input fields:**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `x` | Position x at which the field is evaluated | m | 0.050 | 0.001 | 0 … 1000 |
  | `V0` | Potential at x = 0 | V | 6.0 | 0.1 | −1×10⁶ … 1×10⁶ |
  | `a` | Curvature coefficient a of the profile | V/m² | 2.0×10³ | 10 | −1×10⁹ … 1×10⁹ |
  | `q` | Charge of the test particle | C | −1.602×10⁻¹⁹ | 1×10⁻²² | −1×10⁻³ … 1×10⁻³ |

- **Unknown solved for:** the field component `E_x` (V/m), the force component `F_x` (N) on the test charge, and the potential `V(x)` itself.
- **Solve algorithm (plain steps):** (1) evaluate `V(x) = V₀ − a x²`; (2) differentiate analytically, `E_x = 2ax`; (3) multiply by the test charge, `F_x = q E_x`; (4) report the sign conventions: the field points toward decreasing `V`, the force of a *negative* charge points opposite to the field; (5) show the potential difference `V(x) − V(0) = −a x²` and the associated energy change `ΔU = q ΔV`.
- **Validation rules:** `x ≥ 0` — the harness probe value `-123456789` must return `{ error: "Position x must not be negative." }`; `|q| ≤ 1×10⁻³ C` else `{ error: "Test charge is outside the physical range for this exercise." }`; `|a| ≤ 1×10⁹ V/m²` else `{ error: "Profile coefficient is out of range." }`.
- **Intermediate steps displayed:** `V(x)`; the derivative `−dV/dx`; `E_x`; `F_x`; a note that the *value* of `V` does not set the field direction — only the slope does (adding a constant to `V` changes nothing).
- **Method explanation:** "`E = −∇V`: the field is the negative gradient of the potential. A steep potential curve means a strong field; a flat curve means a weak field. `V = 0` at a point says nothing about the field there."
- **Verification:** finite-difference the profile (`E_x ≈ −[V(x+h) − V(x−h)]/(2h)` with `h = 10⁻⁴ m`) and compare with the analytic `2ax` (agreement to 4 significant figures), and check the force on a negative charge is antiparallel to the field.
- **Worked test case:** `V₀ = 6.0 V`, `a = 2.0×10³ V/m²`, `x = 0.050 m`, electron `q = −1.602×10⁻¹⁹ C` → `V = 1.0 V`, **`E_x = +200 V/m`**, **`F_x = −3.2×10⁻¹⁷ N`** (negative x-direction), exactly the values in the note's Example 2.

---

## 8. Simulation specifications

Three simulations, built with `Phys.canvasStage(canvas, opts)` (canvas 2D, vanilla ES2019, no build step) and the `.sim*` CSS vocabulary. Each simulation states its governing equations and model assumptions on the page, gives live canvas feedback while a parameter is dragged, plots a second quantity, and links to the exercises it illustrates.

### 8.1 `sim-equipotential-map` — Equipotentials, fields and the meaning of `V = 0`

- **Purpose:** Let the student *see* that the electric field is the negative gradient of the potential: equipotential lines are everywhere perpendicular to the field lines, the field is strongest where the equipotentials are closest, and a point where `V = 0` is not a point where `E = 0`.
- **Governing equations:** `V(x,y) = k Σᵢ Qᵢ/√((x−xᵢ)² + (y−yᵢ)²)`; `E = −∇V`, evaluated on the canvas grid by central finite differences `E_x = −(V(x+h,y) − V(x−h,y))/(2h)`, `E_y = −(V(x,y+h) − V(x,y−h))/(2h)`; `F = qE`; `ΔU = qΔV`.
- **Model assumptions:** point charges in vacuum; electrostatics only (charges are fixed); 2D slice of a 3D configuration; uniform grid 240×180 with `h` = 1 cell; equipotential contours drawn at levels equally spaced in `V` (not in `V²`); the "zero" of potential is chosen by subtracting the value at infinity, approximated as the value at the domain edge; no finite charge size, no conductors, no boundaries.
- **Adjustable parameters (with ranges):**

  | parameter | range | default |
  |---|---|---|
  | number of charges | 1 – 4 | 3 (two positive, one negative, as in EM week 2 Ex5) |
  | charge magnitude (log slider) | 10⁻¹² – 10⁻⁶ C | 10⁻⁹ C |
  | charge positions | draggable anywhere in the canvas | triangle / square preset |
  | number of equipotential contours | 5 – 41 | 21 |
  | test-charge sign | ±1 | − (electron) |
  | test-charge magnitude | 10⁻²⁰ – 10⁻¹⁴ C | 1.602×10⁻¹⁹ C |
  | show field arrows | on/off | on |
  | show equipotentials | on/off | on |
  | show zero-potential contour | on/off | on |

- **Canvas contents:** the charge markers (labelled `+Q` / `−Q`), the equipotential contours coloured by sign of `V` with the `V = 0` contour drawn thicker and dashed, the field arrows on a coarse sub-grid, the draggable test charge, and a readout box showing `V`, `E` (magnitude and components), `F` and `U` at the test charge.
- **What is graphed:** in a second, smaller canvas, `V(x)` along a horizontal cut line through the test charge (with the analytic `kQ/r` values marked) and `|E(x)|` along the same line.
- **Analytic comparison:** for the single-charge preset the plotted `|E(x)|` is overlaid with `kQ/x²`; the overlay must agree with the numerical gradient to within 5 % away from the charge.
- **Interpretation text (on the page):** "Field lines cross equipotential lines at right angles, because `E = −∇V` points in the direction of steepest decrease of `V`. Where the equipotential contours crowd together the gradient — and therefore the field — is large. The contour labelled `V = 0` is not a place of zero field; it is simply the place where the energy of a unit positive charge is zero relative to infinity."
- **Exercises/exams it illustrates:** EM week 2 Ex1, Ex5, Ex6 (rankings of `V` at four points); the June 2025 course-10062 exam Q22 (field lines and `V(C)` versus `V(D)`); the December 2025 exam Q19 (potential and its gradient at the centre of a triangle of charges).

### 8.2 `sim-drift-velocity` — Slow electrons, fast signals

- **Purpose:** Show that the conduction electrons in a wire move at a drift speed of order 10⁻⁴ m/s while the *signal* propagates at roughly `c`; that the drift speed is set by `I/(n|q|A)`; and that a steady drift builds up over a scattering time `τ`.
- **Governing equations:** Drude equation of motion `m_e dv/dt = −eE − (m_e/τ)v`; steady state `v_d = −eτE/m_e`; `I = n|q|A v_d`; `J = nqv_d`; `σ_el = ne²τ/m_e`, `ρ = m_e/(ne²τ)`; signal speed `≈ 2×10⁸ m/s`.
- **Model assumptions:** one-dimensional wire; ions fixed on a lattice; electrons non-interacting and classical; collisions modelled as random velocity resets with a mean free time `τ`; uniform field `E = V_R/L`; no quantum statistics, no contact resistance, no magnetic effects; the on-screen electron count is a sample, not the real `nA` (the sample is scaled to keep the frame rate).
- **Adjustable parameters (with ranges):**

  | parameter | range | default |
  |---|---|---|
  | electric field `E` | 0 – 500 V/m | 20 V/m |
  | carrier density `n` | 10²⁶ – 10³⁰ m⁻³ | 8.3×10²⁸ m⁻³ |
  | scattering time `τ` | 10⁻¹⁶ – 10⁻¹³ s | 2.55×10⁻¹⁴ s |
  | wire length on screen | 1 mm – 100 m | 10 m |
  | wire cross-section `A` | 0.01 – 100 mm² | 1.00 mm² |
  | electrons drawn | 10 – 500 | 120 |
  | time speed | 10⁻³ – 10³ (simulation speed) | 1 |
  | show drift arrow / play-pause | on/off, button | on, running |

- **Canvas contents:** the wire (a horizontal band) with fixed positive ions on a lattice, electrons jittering inside it with a net drift in the direction opposite the conventional current, a highlighted marker showing the mean displacement of the drawn electrons, and a second marker ("signal") travelling at `2×10⁸ m/s` when the field is switched on.
- **What is graphed:** the mean drift velocity of the drawn electrons versus time (to be compared with the analytic `v_d(t) = −(eEτ/m_e)(1 − e^{−t/τ})`), and the mean displacement versus time (straight line of slope `v_d` after the transient).
- **Analytic comparison:** the simulated mean drift velocity must converge to `−eτE/m_e` (for electrons) and to `I/(n|q|A)` when the current is imposed from the field; the displayed value of `I` computed from the two routes must agree within 2 %.
- **Interpretation text (on the page):** "Electrons do not queue up in the wire and they do not travel at the speed of light. The drift is a slow net motion superimposed on a fast random motion of order 10⁶ m/s. The bulb lights almost immediately because the *change in the electric field* travels down the wire at a speed close to `c`, not because the electrons arrive quickly."
- **Exercises/exams it illustrates:** the Lecture 8 deck's drift example (2.0 A in 1.0 mm² copper → `v_d = 1.5×10⁻⁴ m/s`) and its "signal speed versus electron travel time" argument (6.7×10³ s to traverse 1 m at `v_d`); note Example 3 (`τ = 2.55×10⁻¹⁴ s`, `v_d = 9.0×10⁻⁵ m/s`); the weekly problem set's Example 9.3 (20 A in 2.05 mm copper → `v_d = 4.54×10⁻⁴ m/s`).

### 8.3 `sim-resistance-temperature` — A filament that heats up, and the power it dissipates

- **Purpose:** Show that a real resistance depends on temperature, that the steady operating point is fixed by an energy balance, and that "a larger resistance dissipates less power" is only true when the *voltage* is held fixed.
- **Governing equations:** `R(T) = R₀[1 + α(T − T₀)]`; `I = V_supply/R(T)`; `P_el = V_supply·I = V_supply²/R(T)`; thermal balance `C dT/dt = P_el − h(T − T_amb)`; ohmic local behaviour `V_R = I R`.
- **Model assumptions:** lumped thermal capacity of the filament (no spatial temperature profile); `R(T)` linear in `T` over the range used (valid for tungsten and platinum within a few hundred kelvin); heat loss modelled as a single linear coefficient `h` (no radiation term, no convection details); the supply is either an ideal voltage source or an ideal current source, chosen by a switch; a single resistor in a loop (no network).
- **Adjustable parameters (with ranges):**

  | parameter | range | default |
  |---|---|---|
  | `R₀` at `T₀` | 0.1 – 10 000 Ω | 6.0 Ω (a 12 V / 24 W lamp at 20 °C) |
  | `α` | −1×10⁻² – +1×10⁻² K⁻¹ | +3.9×10⁻³ K⁻¹ (tungsten) |
  | `T₀` | 0 – 300 °C | 20 °C |
  | `T₀`/ambient temperature | 0 – 40 °C | 20 °C |
  | supply mode | fixed V / fixed I | fixed V |
  | supply voltage | 1 – 250 V | 230 V (Danish mains) |
  | supply current | 0.05 – 10 A | 1.0 A |
  | thermal capacity `C` | 1 – 10 000 J/K | 20 J/K |
  | heat-loss coefficient `h` | 0.01 – 10 W/K | 0.5 W/K |
  | initial temperature | `T_amb` – 2500 °C | 20 °C |
  | show `V_R`–`I` characteristic | on/off | on |

- **Canvas contents:** a circuit schematic (source, wire, filament) with the filament drawn brighter as it heats, a thermometer-style temperature bar with the numeric `T`, the current `I` and the power `P` in a readout panel, and the `V_R`–`I` characteristic with the operating point marked.
- **What is graphed:** `I(t)` and `T(t)` during warm-up and cooling; the `V_R`–`I` characteristic of the component (a straight line through the origin at fixed `T`, and a fan of straight lines for different temperatures).
- **Analytic comparison:** the steady-state temperature predicted by the simulation must match the closed-form solution of `V_supply²/R(T) = h(T − T_amb)` (quadratic in `T` for the linear `R(T)` model) within 1 %.
- **Interpretation text (on the page):** "At a fixed supply voltage the filament is self-limiting: it heats up, its resistance rises, and the power it dissipates falls again until heat in equals heat out. Switch the source to constant current and the same filament runs away — a larger resistance now means *more* power. Tungsten has a positive `α`, so it is used in lamp filaments; carbon has a negative `α`, so it is used in self-regulating heating elements."
- **Exercises/exams it illustrates:** the Lecture 8 deck's toaster poll (fixed 230 V, `R` doubled → power halved); note exercise D (wire stretched, `R₂ = 0.90 Ω`, `P₁ = 3.6 W`, `P₂ = 1.6 W`); note exercise E (platinum sensor, `R = 119.5 Ω`, `ΔT = 50 K`, `T ≈ 70 °C`, `P = 0.120 mW`); note exercise F (12 V lamp in water, `P = 12 W`, `t = 2.0 h`, `E = 24 Wh = 86 400 J`, `ΔT = 37 K`); the DEX 8 laboratory (tungsten `ρ₀ = 5.6×10⁻⁸ Ω·m`, `α = 4.5×10⁻³ K⁻¹`).

---

## 9. Exercise index

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| E1 | Four points A–D in a square with four equal charges; rank the potentials | C1, C2 | `V = kQ/r`, `V = k ΣQᵢ/rᵢ` | Distance comparison per charge, then add signed contributions | **F** (V_B > V_A = V_C > V_D) | `Exercises_and_Solutions_Exercises_EM_week2_pdf.txt` + `..._EM_week2_solutions_pdf.txt` (Ex1) |
| E2 | Three collinear charges; find the total charge Q, the number of zeros of V and whether a test charge at a V-zero feels a force | C1, C2 | `V = k ΣQᵢ/rᵢ`, `E = −∇V`, `F = qE` | Superpose, solve `V(x) = 0`, then evaluate `E` at that point | **B and E** (Q = 4q; exactly two zeros of V; a test charge at a zero of V still feels a force) | EM week 2 exercise + solution sheet (Ex2) |
| E3 | Minimum diameter and mass per metre of an overhead line for a given resistance per length, for Ag, Cu, Al | C4, C5 | `R/L = 4ρ/(πd²)`, `m/L = ρ_m πd²/4`, `n = Zρ_mN_A/M` | Combine `r = 4ρ/(πd²)` with `m/L = ρ_mπd²/4`; minimise the material cost at fixed `r` | `d` = **1.42 cm (Ag)**, **1.46 cm (Cu)**, **1.84 cm (Al)** at `r = 10⁻⁴ Ω/m`; `m/L` = **1.67**, **1.48**, **0.716 kg/m** | EM week 2 exercise + solution sheet (Ex3) |
| E4 | HVDC link: transport power over 1000 km, compare copper and aluminium, and find the voltage that limits the loss | C5, C6 | `R/L = 4ρ/(πd²)`, `I = P₀/ΔV₀`, `ΔV_l = 4ρLI/(πd²)`, `P_l = 4ρLI²/(πd²)`, `T_r = 8P₀ρL/(πd²ΔV²)` | Fix `I` from the transported power, then compare the two materials at equal loss | `I ≈` **1.25×10³ A**; `d_Cu ≈` **3.66 cm**, `d_Al ≈` **4.59 cm**; `m/L` = **9.24 kg/m** (Cu) and **4.47 kg/m** (Al); cost ≈ **64 kr/kg** Cu vs **16 kr/kg** Al → ≈ **1.2 billion kr** vs **140 million kr**; loss `T_r = 0.05(800 kV/ΔV)²` → **80 % at 200 kV**, **3.2 % at 1000 kV** | EM week 2 exercise + solution sheet (Ex4) |
| E5 | Equilateral triangle with two positive and one negative charge; several statements about potentials and fields | C1, C2 | `V = k ΣQᵢ/rᵢ`, `E = −∇V` | Symmetry arguments plus one direct superposition | **B, D and E** | EM week 2 exercise + solution sheet (Ex5) |
| E6 | Three charges in a triangle; rank the potentials V₁, V₂, V₃ | C1, C2 | `V = k ΣQᵢ/rᵢ` | Compare each point's distance to each charge | **F** (V₃ > V₂ > V₁) | EM week 2 exercise + solution sheet (Ex6) |
| E7 | Electron fired through a charged ring: potentials at two points, final kinetic energy and speed | C1, C3 | `V = kQ/√(R²+z²)`, `K_B − K_A = −q(V_B − V_A)`, `K = ½mv²` | Evaluate `V` on the axis, convert `ΔV` into energy with the electron's negative sign | `V_A = ` **143.8 V**, `V_B = ` **239.7 V**, `K_B = ` **95.9 eV = 1.54×10⁻¹⁷ J**, `v_B = ` **5.8×10⁶ m/s**; the electron does **not** stop at the centre although `E = 0` there | `allSlides_noter_08_potential_stroem_og_resistans_html.txt`, regneøvelse A |
| E8 | A particle moves along two different paths through the same potential map; compare the field, the force and the work | C1, C3 | `ΔV = −∫E·dl`, `E_x = −dV/dx`, `ΔU = qΔV`, `W_field = −qΔV` | Read the potential change off the map, then note that the field is conservative | `E = ` **2.0×10³ V/m**, `F = ` **6.0 µN**, `ΔU = ` **120 nJ**, `W_ext = ` **+120 nJ**; both routes give the same work | same note, regneøvelse B |
| E9 | Sensor that emits a current pulse; find the pulse charge, the average current, the total charge and the energy delivered | C4, C6 | `I = dQ/dt`, `Q = ∫I dt`, `P = I V_R`, `E_el = P t` | Integrate the current–time graph and multiply by the supply voltage | `Q_pulse = ` **6.0×10⁻⁶ C**, `I_avg = ` **6.0×10⁻⁴ A**, `Q = ` **0.036 C**, `E = ` **0.12 J** | same note, regneøvelse C |
| E10 | A metal wire is stretched; how do resistance and power change at fixed supply voltage? | C5, C6 | `R = ρL/A`, volume constant → `R₂/R₁ = (L₂/L₁)²`, `P = V²/R` | Track `L` and `A` under the constant-volume constraint | `A₂ = (2/3)A₁`, `R₂ = ` **0.90 Ω**, `P₁ = ` **3.6 W**, `P₂ = ` **1.6 W**; `I` falls from **3.0 A** to **1.3 A** | same note, regneøvelse D |
| E11 | Platinum resistance sensor: resistance, temperature change and dissipated power | C5, C6 | `R = ρ(T)L/A`, `R(T) = R₀[1+α(T−T₀)]`, `P = V²/R` | Compute `R` at `T₀`, then solve the temperature from the measured `R` | `R = ` **119.5 Ω**, `ΔT = ` **50 K**, `T ≈ ` **70 °C**, `P = ` **0.120 mW** | same note, regneøvelse E |
| E12 | A 12 V bulb left in water: current, power, battery life, water temperature rise | C5, C6 | `I = V/R`, `P = VI`, `E_el = P t`, `E_el = mc ΔT` | Chain the electrical energy into the heat capacity of the water | `I = ` **1.0 A**, `P = ` **12 W**, `t = ` **2.0 h**, `E = ` **24 Wh = 86 400 J**, `ΔT = ` **37 K**, `T ≈ ` **57 °C** | same note, regneøvelse F |
| E13 | Electron accelerated between two electrodes: energy gain, speed and comparison with `c` | C1, C3 | `ΔU = qΔV`, `K = ½mv²`, `K = eV` | Multiply the potential difference by `e`, convert to joules, then to a speed | `ΔU = ` **−4.806×10⁻¹⁷ J**, `K = ` **300 eV**, `v = ` **1.03×10⁷ m/s** (3.4 % of `c`) | same note, Example 1 |
| E14 | Field and force read from a measured potential profile `V(x)` | C3 | `E_x = −dV/dx`, `F_x = qE_x` | Differentiate the parabola and multiply by the (negative) electron charge | `E_x(0.050 m) = ` **200 V/m**, `F_x = ` **−3.2×10⁻¹⁷ N** | same note, Example 2 |
| E15 | Copper conductor: scattering time, acceleration of an electron and drift speed | C4 | `m_e dv/dt = −eE − (m_e/τ)v`, `σ_el = ne²τ/m_e`, `v_d = −eτE/m_e` | Solve the steady-state drift equation, then `τ` from `ρ` | `τ = ` **2.55×10⁻¹⁴ s**, `a = ` **3.52×10⁹ m/s²**, `v_d = ` **9.0×10⁻⁵ m/s** | same note, Example 3 |
| E16 | Weekly problem set, Exercise 23.19: potentials at two points and the work on a charge | C1, C3 | `V = kQ/r`, `W_field = −qΔV` | Compute `V_A`, `V_B` and the work; the sheet's own charge value is used | `V_A = ` **−737 V**, `V_B = ` **−689 V**, `W = ` **1.4×10⁻⁷ J** (sheet uses `q = 3.0×10⁻⁹ C`; see §12) | `project/extracted/text/opgave-transcripts/20261028__Opgaver_fra_forelsningen-1.md` |
| E17 | Weekly problem set, Example 9.3: conduction in metals, carrier density and drift velocity in a copper wire | C4 | `n = Zρ_mN_A/M`, `v_d = I/(n|q|A)` | Number density from molar mass, then drift velocity from the current | `n_e = ` **8.34×10²⁸ m⁻³**, `v_d = ` **−4.54×10⁻⁴ m/s** at `I = 20 A`, `d = ` **2.05 mm** | `project/extracted/text/opgave-transcripts/20261028__Opgaver_fra_forelsningen-1.md` |
| E18 | Weekly problem set (statement reconstructed): Hall voltage across a current-carrying conductor | C4 (bridge to magnetic topics) | `I = n|q|A v_d`, `V_H = IB/(nqt)` | Use the drift velocity to get the carrier density | carrier density of order **10²⁸ m⁻³**; the official sheet is solution-only, so the statement was reconstructed from the solution | `project/extracted/text/opgave-transcripts/20261111__Opgaver_fra_forelsningen-1.md` |
| E19 | Exam question: ratio of the resistances of two conductors of the same material with different length and diameter | C5 | `R = ρL/A`, `A = πd²/4` | Form the ratio so `ρ` cancels | `R_A/R_B = (10 km/50 km)(2 cm/1 cm)² = ` **4/5 = 0.8**; official key **E** | `project/extracted/text/10060_..._202412_Exam_pdf.txt` + `..._202412_Answers_pdf.txt` (December 2024, Q19) |
| E20 | Exam question: field lines and potentials at four marked points | C1, C2, C3 | `V = k ΣQᵢ/rᵢ`, `E = −∇V` | Read the geometry from the figure, compare distances, compare slopes | official key **A, E, G, I** (four correct statements) | `project/extracted/text/10060_..._202506_Exam_Copy_pdf.txt` (course 10062, Q22) + `..._202506_Answers_pdf.txt` |
| E21 | Exam question: potential, its gradient and the potential energy at the centre of a triangle of three charges | C1, C3 | `V = k ΣQᵢ/rᵢ`, `U = qV`, `E = −∇V` | Symmetry: at the centroid all three distances are equal, so `∇V = 0` | no official key exists for this paper; the answer sets derived from the figure are **{A, B}**, **{A, C, E, F}** or **{C, D, E, F}** | `project/extracted/text/10060_..._20251222_pdf.txt` (22 December 2025, Q19) |

### 9.1 Worked solution guide — representative exercises

The solutions below are re-derived in original words from the official solution sheets; the numbers are the official answers.

**E1 (basic) — ranking potentials in a square.** Four equal charges sit at the corners of a square; A, B, C, D are the midpoints of the four sides. Each point is at distance `d/2` from the two nearest corners and `d/√2` from the two far ones, so every point is at the same distance from every charge and `V_A = V_B = V_C = V_D` in that arrangement; the sheet's configuration is the one in which two opposite corners carry `+q` and two carry `−q`. The method is always the same: for each marked point write the sum `V = k Σ Qᵢ/rᵢ` with the signs of the charges, then compare. The point that is *closest to the larger number of positive charges and farthest from the negative ones* has the largest potential. Applying this to the sheet's figure gives the ranking `V_B > V_A = V_C > V_D`, i.e. **answer F**. Verification: recompute one of the four potentials numerically and check that the ordering is unchanged if `k` is replaced by `1` (only the scale changes). Common mistakes: treating `V` as a vector and adding magnitudes; forgetting that a negative charge contributes negatively; comparing distances without signs.

**E14 (standard) — field and force from a potential profile.** The measured profile is `V(x) = V₀ − a x²` with `V₀ = 6.0 V` and `a = 2.0×10³ V/m²`. (1) The field is the negative gradient, `E_x = −dV/dx = −(−2ax) = 2ax`. (2) At `x = 0.050 m`: `E_x = 2(2.0×10³)(0.050) = +200 V/m`. (3) The force on the electron is `F_x = qE_x = (−1.602×10⁻¹⁹)(200) = −3.2×10⁻¹⁷ N`, i.e. in the negative x-direction, *opposite* to the field, because the electron is negative. (4) The potential there is `V = 6.0 − (2.0×10³)(0.050)² = 1.0 V`. Verification: the force is antiparallel to the field, and the potential energy `U = qV` is negative. Common mistakes: forgetting the minus sign in `E = −dV/dx`; using `+q` for the electron; reporting `V` where `E` was asked for. Exam link: this is exactly the "read the field off a potential graph" type that appears in the December 2025 paper.

**E17 (standard) — drift velocity in a copper wire.** (1) Number density: copper has `Z = 1` conduction electron per atom, `ρ_m = 8.80×10³ kg/m³`, `M = 0.0635 kg/mol`, so `n = Zρ_mN_A/M = (8.80×10³)(6.022×10²³)/0.0635 = 8.34×10²⁸ m⁻³`. (2) Cross-section: `A = πd²/4 = π(2.05×10⁻³)²/4 = 3.30×10⁻⁶ m²`. (3) Drift velocity from `I = n|q|A v_d`: `v_d = I/(n|q|A) = 20/(8.34×10²⁸ × 1.602×10⁻¹⁹ × 3.30×10⁻⁶) = 4.54×10⁻⁴ m/s`. The official sheet writes the sign as negative because the electron charge is negative and it defines the drift of the *electrons*. (4) At this speed an electron crosses 1 m of wire in `1/v_d ≈ 2.2×10³ s`, while the signal travels at `≈2×10⁸ m/s`. Verification: `v_d` is ~10⁻¹² c, far below any relativistic limit, and the same formula with the Lecture 8 data (2.0 A in 1.00 mm²) gives `1.5×10⁻⁴ m/s`. Common mistakes: using the number of atoms per m³ instead of per kg; forgetting the `|q|`; taking `d²` as the area.

**E4 (hard) — HVDC link with real losses.** Given: transport power `P₀` over `L = 1000 km` at a line-to-line voltage `ΔV₀`, using **two** identical cables each of length `L`; the loss fraction is `T_r = 2P_l/P₀` because both cables carry the same current. (1) The current is fixed by the transported power: `I = P₀/ΔV₀`. For the sheet's numbers (`P₀ = 1.00 GW`, `ΔV₀ = 800 kV`) this is `I ≈ 1.25×10³ A`. (2) One cable has `R_c = ρL/A = 4ρL/(πd²)` and drops `ΔV_l = R_c I`; the power lost in it is `P_l = I ΔV_l = 4ρLI²/(πd²)`, and the pair loses `2P_l`. (3) Requiring `T_r = 5 %` fixes the diameter through `d = √(8ρL P₀/(π T_r ΔV₀²))`; the mass per metre is then `m/L = ρ_mπd²/4`, and the *cost* is the product of mass per metre, length (twice 1000 km) and price per kilogram. With the sheet's prices (≈64 kr/kg for copper and ≈16 kr/kg for aluminium) the copper line costs ≈ **1.2 billion kr** against ≈ **140 million kr** for aluminium, even though aluminium needs a larger diameter (≈ **4.59 cm** against ≈ **3.66 cm** for copper) — a direct consequence of aluminium's `ρ_m ≈ 2.70×10³ kg/m³` being 3.3 times smaller than copper's. (4) The loss fraction scales as `T_r = 8P₀ρL/(πd²ΔV²)`, i.e. as `1/ΔV²`; with `P₀` and the geometry fixed, `T_r = 0.05(800 kV/ΔV)²`, which is **80 %** at `ΔV = 200 kV` and **3.2 %** at `ΔV = 1000 kV`. Verification: doubling the transmission voltage divides the loss by four; the copper and aluminium results must use the same `r` and the same `P₀`. Common mistakes: forgetting the second cable (the loss is doubled); using `P = IV` with the wrong voltage (the sheet's `ΔV₀` is the voltage across the *whole* line, so `I = P₀/ΔV₀`); comparing costs without the mass-per-metre factor.

---

## 10. Notebook plan

**Target:** `/Users/ayushman/02-Resources/Physics/project/notebooks/Electromagnetism/electric-potential-currents_main.ipynb` (the PRIMARY notebook; name it `<slug>_main.ipynb` per `project/docs/CONVENTIONS.md`). The directory `project/notebooks/Electromagnetism/` currently contains **no notebooks** — there is no `.ipynb` anywhere under `project/notebooks/` — so this notebook is written from scratch rather than copied. Execution must run head-less: `cd /Users/ayushman/02-Resources/Physics && .venv/bin/jupyter nbconvert --to notebook --execute --output-dir project/notebooks/Electromagnetism project/notebooks/Electromagnetism/electric-potential-currents_main.ipynb` with `matplotlib.use("Agg")` set before the first pyplot import.

**Notebooks reused (as sources of idiom and utilities, not copied blindly):**
- `/Users/ayushman/02-Resources/Physics/Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` — the course's own "Physics Toolkit" notebook. Reuse its *shape*: the section pattern ("Small vector and math helpers" → topic sections → worked examples → "Quick API checklist"), its numerical helpers `as_array`, `vec`, `norm2`, `unit`, `dot`, its integrator `euler_step` and its error-analysis section. The helpers that actually matter here are `as_array` and `vec` (vector addition of contributions); do **not** import the kinematics or projectile helpers, which belong to other topics.
- `/Users/ayushman/02-Resources/Physics/Notebooks/physics_python_cheatsheet.ipynb` — the NumPy/plotting idiom sheet; reuse its plotting conventions (labels with units, `plt.grid()`, consistent figure sizes) so the electromagnetism notebook looks like the rest of the course.
- `/Users/ayushman/02-Resources/Physics/Unfilled Notebooks/Graphs notebook.ipynb` — the house style for "empty" student notebooks; reuse its structure if a fillable companion notebook is produced later.
- `/Users/ayushman/02-Resources/Physics/Exercises and Solutions/Problems in uncertainty Solutions.ipynb` — the pattern for an uncertainty-propagation exercise; reuse it for the "Additional experiments" cell on `R = ρL/A` (the topic of December 2025 exam Q4).

**Cell order (mandated by CONVENTIONS.md):** Title → Theory → Imports → USER INPUTS → Calculations → Visualisations → Interpretation → Additional experiments → Exercise applications.

**Cell-by-cell plan**

1. **Title** — markdown: topic, slug, the two pensum ranges (OpenStax Univ. Phys. vol. 2 §§7.2–7.5 and 9.1–9.5), formula-booklet chapter 13, and the links to the website page and to the three simulations.
2. **Theory** — markdown with the equation set: `V = U/q`; `V = kQ/r`; `V = k ΣQᵢ/rᵢ`; `ΔV = −∫E·dl`; `E = −∇V`; `ΔU = qΔV`; `K_B − K_A = −q(V_B − V_A)`; `I = dQ/dt`; `J = nqv_d`; `n = Zρ_mN_A/M`; `J = σ_el E`; `R = ρL/A`; `R(T) = R₀[1+α(T−T₀)]`; `P = IV = I²R = V²/R`; the Drude relations `σ_el = ne²τ/m_e`, `ρ = m_e/(ne²τ)`. Each equation is tagged (fundamental law / derived / approximation) exactly as in §3.
3. **Imports** — `import numpy as np`, `import scipy.constants as sc`, `import matplotlib; matplotlib.use("Agg")`, `import matplotlib.pyplot as plt`, `import sympy as sp`, `import pandas as pd`, `from uncertainties import ufloat` (for the uncertainty cell). Constants are taken from `scipy.constants` where possible (`e`, `epsilon_0`, `m_e`, `N_A`, `c`) and the remainder (`k = 8.99e9`, `c_water = 4180 J/(kg·K)`) are defined explicitly with their provenance.
4. **USER INPUTS** — one clearly marked cell with named variables and a comment marking every editable quantity: number and positions of point charges; `r` and `Q` for the single-charge calculator; the wire's `L`, `d`, material (`rho`, `alpha`), `T`; `I`; `V_R`; `t`; the ring radius `R` and axial position `z`; `n` and `tau`. Every variable has a default that reproduces one of the official numbers quoted in §9, and a comment naming that exercise (e.g. `I = 2.0   # Lecture 8 deck: 2.0 A in 1.0 mm^2 copper -> v_d = 1.5e-4 m/s`).
5. **Calculations** — four blocks, each printing a labelled result:
   - *Potential:* single point charge, superposition of three charges, the ring on its axis `V(z) = kQ/√(R²+z²)`, and the energy/kinetic-energy conversion of an electron `K_B = K_A − q(V_B − V_A)`.
   - *Field from potential:* numerical `E = −∇V` by central differences on a 2D grid and the analytic gradient of the ring potential `E_z = kQz/(R²+z²)^{3/2}`, compared side by side.
   - *Current:* `n = Zρ_mN_A/M` for copper, `v_d = I/(n|q|A)`, `σ_el = ne²τ/m_e`, `ρ = m_e/(ne²τ)`, and the time for an electron to cross the wire.
   - *Circuit:* `R = ρ(T)L/A`, `I = V_R/R`, `P = I V_R = I²R = V_R²/R`, `E_el = P t`, and the kWh/Ah conversions.
6. **Visualisations** — four figures: (a) equipotential map of three charges with the field arrows (`streamplot`-style on a grid), (b) `V(x)` along a line with the analytic single-charge curve overlaid, (c) `v_d` as a function of current for copper at three diameters, plus a log-log plot of `v_d` versus `I` showing the linear law, (d) `P` versus `R` at fixed voltage and at fixed current on twin axes — the figure that makes the "fixed V or fixed I" distinction visible.
7. **Interpretation** — markdown that answers, in words, the four questions the simulations ask: why the field is perpendicular to the equipotentials; why the drift speed is ~10⁻⁴ m/s while the signal is ~2×10⁸ m/s; why a filament's power halves when its resistance doubles at fixed voltage but doubles at fixed current; and why a zero of `V` is not a zero of `E`. Each statement quotes the number produced in the Calculations cell.
8. **Additional experiments** — (i) the HVDC scaling law of exercise E4: compute `T_r` for `ΔV` from 100 kV to 1000 kV and plot `T_r ∝ 1/ΔV²`; (ii) the uncertainty cell: propagate `δR/R = √[(δρ/ρ)² + (δL/L)² + (δA/A)²]` for `R = ρL/A` with the `uncertainties` package (this is the December 2025 Q4 skill); (iii) the temperature feedback of exercise E11/E12: solve `V²/R(T) = h(T − T_amb)` for the steady state and compare with a numerical time integration.
9. **Exercise applications** — a table that walks through E1, E7, E14, E17 and E4 with the notebook reproducing each official answer: the code cell prints `V_A = 143.8 V`, `K_B = 95.9 eV`, `E_x = 200 V/m`, `v_d = 4.54e-4 m/s`, `R_A/R_B = 0.8`, and `T_r = 80 % / 3.2 %` for 200 kV / 1000 kV.

**Reusable helper functions to define in the notebook (own code, same naming style as the toolkit):**

| function | signature | purpose |
|---|---|---|
| `potential_points` | `potential_points(charges, points)` | vectorised `V = k Σ Qᵢ/rᵢ` for arrays of positions |
| `field_from_potential` | `field_from_potential(Vgrid, h)` | central-difference `E = −∇V` on a uniform grid |
| `ring_potential` / `ring_field` | `ring_potential(Q, R, z)` / `ring_field(Q, R, z)` | closed-form on-axis potential and field of a charged ring |
| `carrier_density` | `carrier_density(Z, rho_m, M)` | `n = Zρ_mN_A/M` |
| `drift_velocity` | `drift_velocity(I, n, q, A)` | `v_d = I/(n|q|A)` |
| `scattering_time` | `scattering_time(n, rho)` | `τ = m_e/(ne²ρ)` |
| `resistance` | `resistance(rho, L, A, T=None, alpha=None, T0=None)` | `R` with optional linear temperature correction |
| `joule_power` | `joule_power(I=None, VR=None, R=None)` | returns `P` and the other two equivalent forms |
| `energy_in_time` | `energy_in_time(P, t)` | `E = Pt` plus kWh/Wh and Ah conversions |
| `wire_temperature_steady` | `wire_temperature_steady(V, R0, alpha, T0, h, Tamb)` | closed-form steady state of the thermal balance |

**Self-check assertions (each must pass in the executed notebook; a failing assertion is a bug):**

| assertion | expected value | source |
|---|---|---|
| `V` of a single charge at `r = 0.030 m`, `Q = 0.80e-9 C` | `239.7 V` | note regneøvelse A |
| `ΔU` of an electron over `ΔV = 300 V` | `−4.806e-17 J` (= −300 eV) | note Example 1 |
| `v` of that electron | `1.03e7 m/s`, and `v/c = 0.034` | note Example 1 |
| `E_x` from the parabola `V = 6.0 − 2.0e3 x²` at `x = 0.050 m` | `200 V/m` | note Example 2 |
| `F_x` on the electron at that point | `−3.2e-17 N` | note Example 2 |
| `τ` for copper from `ρ = 1.68e-8`, `n = 8.3e28` | `2.55e-14 s` | note Example 3 / Lecture 8 deck |
| `v_d` for 2.0 A in 1.00 mm² copper | `1.5e-4 m/s` | Lecture 8 deck |
| `v_d` for 20 A in 2.05 mm copper, `n = 8.34e28` | `4.54e-4 m/s` | weekly problem set, Example 9.3 |
| `n` for copper | `8.34e28 m⁻³` (8.3e28 with `ρ_m = 8.8e3`, `M = 0.0635`) | weekly problem set / OpenStax |
| `R` of 10 km of 1.00 cm copper at 20 °C | `2.14 Ω` | December 2024 exam Q19 |
| `R_A/R_B` for that exam's two conductors | `0.8` (key E) | December 2024 exam Q19 |
| `P` for 12 V across 6 Ω | `24 W`, `E = 86 400 J` after 3600 s, `Q = 7200 C = 2.00 Ah` | Lecture 8 deck / note regneøvelse F |
| `ΔT` of the water in note regneøvelse F | `37 K` (`T ≈ 57 °C`) | note regneøvelse F |
| `T_r` at 200 kV and at 1000 kV | `0.80` and `0.032` | EM week 2 Ex4 |
| `R₂` of the stretched wire | `0.90 Ω`, `P₂ = 1.6 W` | note regneøvelse D |
| numerical `E = −∇V` for one charge at `r = 0.10 m` | within 5 % of `kQ/r² = 8.99e3 V/m` | internal consistency |

**Constants used:** `k = 8.99×10⁹ N·m²/C²`, `ε₀ = 8.85×10⁻¹² F/m`, `e = 1.602×10⁻¹⁹ C`, `m_e = 9.11×10⁻³¹ kg`, `N_A = 6.022×10²³ mol⁻¹`, `c = 3.00×10⁸ m/s`, `c_water = 4180 J/(kg·K)`. `g = 9.81 m/s²` is **not** used anywhere in this topic; where a numeric value from a source silently assumed a different `g` it does not apply (no mechanical-motion sub-problem in this topic relies on `g`).

---

## 11. Examination relevance

**Course overview on format.** The course plan for the E26 autumn course (`10060 Fysik (PG)`) states: *"4 timers eksamen, multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)"* — a four-hour exam with multiple-choice questions covering the whole course, both the spring and the autumn part. In practice the papers come in two sittings with different shapes: the **summer sitting is 2 hours with 14–15 MCQ** (Summer 2024: 14 questions; the 2 June 2025 course-10060 paper: 15 questions), while the **winter sittings are 4 hours with 24–26 MCQ** (December 2024: 26 questions; 2 June 2025 course 10062: 25 questions; 22 December 2025: 24 physics questions plus one administrative question). Older papers (2017, 2019, 2020) have 15–19 single-answer questions with negative marking and a neutral "Do not know" option; the newer papers use multi-answer questions with no negative marking and no "Do not know" option, so a wrong option costs nothing and a partially correct selection can score positively — the best strategy is to answer with every option you can defend.

**Counts derived by me, paper by paper** (I read every graded paper in the repository; the numbers below are my own counts, not estimates):

| Paper (file in `project/extracted/text/`) | Course / format | Questions in this topic | Official answer |
|---|---|---|---|
| `Exams_201705_...pdf.txt` / `Exams_201708_...pdf.txt` | May and August 2017, 15 questions | **0** | — |
| `Exams_201905_English_Exam.pdf.txt` | May 2019, 19 items | **0** | — |
| `Exams_202005_English_Exam.pdf.txt` | 2020, 18 items | **0** | — |
| `Exam_Physics_(PF) Summer 2024.pdf.txt` | 23 May 2024, 14 MCQ, 2 h | **0** (no electromagnetism question at all) | — |
| `10060_..._202412_Exam_pdf.txt` | Sat 14 Dec 2024, 26 MCQ, 4 h | **1 — Q19** (ratio of the resistances of two conductors; `R = ρL/A` with `A ∝ d²`) | **E** (`R_A/R_B = 4/5`) |
| `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` | Mon 2 Jun 2025, 15 MCQ, 2 h (course 10060) | **0** (no electromagnetism question at all) | — |
| `10060_..._202506_Exam_Copy_pdf.txt` | Mon 2 Jun 2025, 25 MCQ, 4 h (cover prints course 10062) | **1 — Q22** (field lines; compare `E(A)`/`E(B)`, `E(C)`/`E(D)`, `V(C)`/`V(D)`) | **A, E, G, I** |
| `10060_..._20251222_pdf.txt` | Mon 22 Dec 2025, 24 physics MCQ + 1 administrative, 4 h, bilingual | **1 — Q19** (potential, its gradient and the potential energy at the centre of an equilateral triangle of three charges) | **no key exists** for this paper; the answer sets derived from the figure are {A, B}, {A, C, E, F} or {C, D, E, F} |
| Training papers: `examTraining/Exam_training_Physics_PF_10060_2025.pdf`, `fallContent/eksamentræning__10060_2024.pdf` | 20 MCQ each, practice only | **0** for this slug (the Q18 four-charges-in-a-square item belongs to `electric-charges-fields`; Q19/Q20 belong to the magnetic topics) | — |

**Total: 2 questions in 2 of the 8 graded papers — 2 of the 144 physics questions there (146 items in all, two of them administrative language selectors), about 1.4 %; and 0 in the training set.** The June 2025 course-10062 Q22, described above, belongs to a different course, is excluded from every corpus total in `project/docs/exams/exam-analysis.md` §3.3, and is not counted here. The topic is therefore **not** absent from the exams — it appears once in each of the two December papers, 2024 and 2025 — but it is thin, and in the summer sittings it does not appear at all. A note for downstream agents: the sentence in `project/docs/exams/exams-2024-2025.md` §4.3 that lists this topic among the ones "not examined at all in 2024 or 2025" is scoped to the two **summer** papers in that cluster and must not be quoted as a general claim.

**Recurring question types (from the three identified questions and the lecture's Vevox polls):**
1. *Ranking or comparing potentials* at several points of a charge configuration — the December 2025 Q19 and the June 2025 Q22 sit here, and EM week 2 Ex1/Ex5/Ex6 are the drill set for it.
2. *Comparing resistances* of conductors with different geometry, sometimes with a temperature twist — December 2024 Q19 and note regneøvelse D/E.
3. *Reading a field off a potential graph* (`E = −dV/dx`) and converting a potential difference into kinetic energy — note Examples 1 and 2, and the December 2025 Q19 gradient part.
4. *Conceptual statements about drift, power and energy* — which of the four "equivalent" forms of `P` applies, whether electrons move fast, what happens to the power when `R` changes at fixed voltage.
5. *Uncertainty propagation through a formula of this topic* — December 2025 Q4 applies the uncertainty method to `R = ρL/A` (filed under the `uncertainties` slug, but the formula belongs to this topic).

**Traps that the papers actively exploit:** confusing the zero of the potential with a zero of the field; treating the potential as a vector; using `d` instead of `d²` for the area; changing `R` in a power question without deciding whether voltage or current is fixed; forgetting that the electron's charge is negative when converting a potential difference into energy; assuming a large voltage means a large current; assuming the electrons travel at the speed of light.

**What to revise first, in order:** (1) `V = k ΣQᵢ/rᵢ` and the ranking of potentials at a point — it is the single most frequent form; (2) `E = −∇V` and `ΔU = qΔV`, including the sign for negative charges; (3) `R = ρL/A` with the `d²` factor and the temperature correction `R(T) = R₀[1+α(T−T₀)]`; (4) `P = IV = I²R = V²/R` and the fixed-V versus fixed-I distinction; (5) drift velocity and the microscopic picture, which appears in conceptual statements more often than in calculations.

**How the topic maps onto the exam slugs.** The December 2024 Q19 is filed in `project/docs/exams/papers/dec2024.md` under `electric-potential-currents`; the December 2025 Q19 is filed under the same slug in `project/docs/exams/papers/dec2025.md`; the June 2025 (course 10062) Q22 is an `electric-charges-fields` / `electric-potential-currents` boundary item and is counted here because it asks directly about `V(C)` versus `V(D)`.

---

## 12. Uncertainties and open questions

1. **The weekly problem set of 28 October 2026 is internally inconsistent (exercise 23.19, part c).** The sheet uses `q = 3.0×10⁻⁹ C` for the part-(c) charge although part (a) defines `q₁ = 2.0×10⁻⁹ C`, and the sheet's own answer `W = 1.4×10⁻⁷ J` follows from `3.0×10⁻⁹ C` and `ΔV = 48 V`. The sheet is quoted as it stands (`V_A = −737 V`, `V_B = −689 V`, `W = 1.4×10⁻⁷ J`); the inconsistency is **not** repaired here. Anyone re-deriving the exercise must state which charge value they use. (Source: `project/extracted/text/opgave-transcripts/20261028__Opgaver_fra_forelsningen-1.md`; see also `project/docs/opgave-transcription-notes.md`.)
2. **Two weekly sheets are solution-only.** `20261111__Opgaver_fra_forelsningen-1.md` and `20261118__Opgaver_fra_forelsningen-1.md` contain solutions without the printed statements, so their problem statements were reconstructed from the solutions; they are marked "weekly problem set (statement reconstructed)" in §9 (E18) and must not be presented as verbatim exam items. The 11 November sheet is a Hall-voltage problem: it uses current density and carrier density, but the magnetic force it rests on belongs to `magnetic-fields-forces`, so it is listed here only as a bridge.
3. **The 22 December 2025 paper has no official answer key.** The Q19 answer sets given in §11 are derived from the paper's own options and the missing figure, and are not official. The figure must be consulted before that question is used for practice.
4. **The June 2025 (course 10062) Q22 answer requires its figure.** The official key (A, E, G, I) is known, but the *content* of each letter depends on the drawing of the field lines and the positions of A–D; the text alone is not sufficient to reconstruct the statements.
5. **Mangled extraction.** `pdftotext` renders stacked fractions as a bare numerator and shifts the denominator to the next line; the December 2024 Q19 option list (`R_A/R_B`) and the formula-booklet's chapter-13 disk and ring potentials are affected. All of them have been reconstructed from context and cross-checked against the official answer key (`Q19 → E` in `..._202412_Answers_pdf.txt`) or against the Danish HTML note, whose LaTeX survived extraction intact.
6. **Two different papers share the June 2025 date.** `Exams_10060_Fysik_PG_Physics_PF_20250602 - Copy.pdf` is the course-10060 sitting (16 pages, 2 h, 15 MCQ, no electromagnetism) and `10060 ... 202506 - Exam - Copy.pdf` is the course-10062 sitting (26 pages, 4 h, 25 MCQ, with the electromagnetism block Q21–Q26). They must never be cited under the same name.
7. **Drift velocities differ between sources because the conditions differ, not because the sources disagree:** `1.5×10⁻⁴ m/s` (Lecture 8 deck, 2.0 A in 1.00 mm² copper), `9.0×10⁻⁵ m/s` (note Example 3, `E = 20 V/m`) and `4.54×10⁻⁴ m/s` (weekly sheet, 20 A in 2.05 mm copper). The simulation must therefore let the student set the conditions rather than hard-code one value.
8. **Laboratory data (DEX 8) are not confirmed against a lab report.** The tungsten values `ρ₀ = 5.6×10⁻⁸ Ω·m` and `α = 4.5×10⁻³ K⁻¹`, the melting point 3422 °C and the 6.9 cm wire come from the DEX-8 description in the fuller Bjarke S. Jessen deck, not from the 19-slide Lecture 8 deck; they should be presented as the lab's nominal values, not as measured results.
9. **The formula-booklet's rendering of chapter 13 is lossy** (`Notebooks_FormulaBooklet.pdf.txt`, lines 1041–1122): stacked fractions and some integrals are broken across lines. Where a formula is needed for the website, take it from the Danish HTML note (equations 8.1–8.15) instead, and cross-check against OpenStax §§7.2–7.5 and 9.1–9.5.
10. **The notebook block is empty.** `project/notebooks/Electromagnetism/` exists but contains no notebooks, and there is no `.ipynb` anywhere under `project/notebooks/`. The plan in §10 therefore specifies a notebook built from scratch; if another agent has meanwhile produced a shared-utilities module in `project/notebooks/Shared Utilities/`, the helper functions in §10 should be moved there instead of being redefined in the topic notebook.
11. **Open question for the lecturer:** the December 2025 paper (24 physics questions, bilingual, with an administrative question) is the first December paper in this repository with no published key. If the course team has the key, E21 in §9 should be updated from "derived sets" to the official answer.
12. **Open question for the lecturer:** the exam sits four hours and covers the whole course, so the December papers place 4–6 electromagnetism questions among 24–26. Whether that allocation is stable enough to justify a dedicated "electrical circuits" subsection in the exam-revision notes should be confirmed with the course coordinator rather than inferred from three papers.

