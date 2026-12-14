# Generators and Electric Motors - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `generators-motors` |
| **Title** | Generators and Electric Motors (Danish: *Generatorer og elektromotorer*) |
| **Notebook directory** | `project/notebooks/Electromagnetism/` |
| **Website directory** | `project/web/topics/generators-motors/` |
| **Priority** | HIGH |
| **Lectures** | Week 12 of the Electromagnetism block — *Generatorer og elektromotorer*. **Two week-12 decks exist in the extracted material** (see §12.1): `E26__12__generatorer_og_elektromotorer` by **Søren Bang Korsholm** (seniorforsker in plasma physics and fusion energy; teaches 10402 and Fysik 1), and `Lecture_12_part1` + `Lecture_12_turnering_loesninger` by **Bjarke S. Jessen**. The Jessen deck, the minigolf solutions and the course note agree numerically, so they are the primary numeric source for this brief. Companion course note: *Elektromagnetisme 12 · Generatorer og elektromotorer*, "Efterår 2026 · note 12 af 12". The deck opens by reviewing Week 11 (*elektromagneter og induktion*) and closes with the course's standard problem-solving strategy slide (OpenStax Vol. 1 §1.7) and the "Og så skal I regne!" slide. The **next session, 3 December, is repetition and exam preparation**, so week 12 is the last new content of the block. |
| **Textbook chapters** | OpenStax *University Physics* **Vol. 2, §13.3 and §13.4** (the note's "Pensum" line); §13.1–13.2 (magnetic flux, Faraday's law, Lenz's law) are carried over from Week 11. The lecture deck points to "bogen side 577-578" for the moving-conductor effect. Course-wide, exercises are referenced as "Problem 50 in the textbook volume 2 chapter 1"-style pointers; for this topic the working chapter is **Ch. 29 (electromagnetic induction)** of the *Halliday/Resnick/Walker Fundamentals of Physics* used in the autumn problem sets, plus Ch. 28 for sources of magnetic fields. |
| **Formula-booklet chapter** | *Electromagnetic Induction*, pp. 58-59 of the course Formula Booklet (`Physics (PF) Formula Booklet.docx`): **Magnetic Flux** (p. 58), **Faraday's Law** (p. 58), **Lenz's Law** (p. 59), **Induced Emf** (p. 59), **Induced Electric Field** (p. 59). Plus **"Force and Torque on a Current Loop (magnetic dipole)"**, p. 54 of the *Magnetic Forces and Fields* chapter. |
| **Block** | Electromagnetism |
| **Prerequisites** | `electromagnetic-induction` (flux, Faraday's law, Lenz's law), `magnetic-fields-forces` (force on a current-carrying conductor, force and torque on a current loop), `sources-magnetic-field` (field of a solenoid / current loop), `electric-potential-currents` (Ohm's law, resistance of a wire, electric power). Note the note is explicitly built on Week 11 ("Fra sidste uge bruger vi flux, Faradays lov og Lenz' lov (13.1 og 13.2)"). |
| **Leads to** | `rotation` (torque on a magnetic dipole is the bridge to rigid-body rotation), Week 13 *Repetition* / exam preparation, and the applied topics `sustainability-flywheels` (generator drive trains) and the EV / efficiency discussion in the deck (induction motors in electric cars). |
| **Source files** | `project/extracted/text/allSlides_noter_12_generatorer_og_elektromotorer_v10_html.txt` (course note 12, Danish, LaTeX intact — **primary source**); `project/extracted/text/allSlides_E26_12_generatorer_og_elektromotorer_10060_sbko_pdf.txt` (lecture deck, Søren Bang Korsholm); `project/extracted/text/allSlides_dex12t_minigolf_turnering_html.txt` (course competition tool "Turneringen: Elektrisk minigolf", weeks 7-12); `project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_Physics_PF_Formula_Booklet_docx.txt`; `project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202412_Exam_pdf.txt` + `..._202412_Answers_pdf.txt`; `project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202506_Exam_Copy_pdf.txt` + `..._202506_Answers_pdf.txt`; `project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_Exam_Physics_PF_Summer_2024_pdf.txt` + `Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`; `project/extracted/text/Exams_201705_English_Exam_pdf.txt`, `Exams_201708_English_Exam_pdf.txt`, `Exams_201905_English_Exam_pdf.txt`, `Exams_202005_English_Exam_pdf.txt`; `project/extracted/text/opgave-transcripts/20261118__Opgaver_fra_forelsningen-2.md`, `20261126__Opgaver_fra_forelsningen-1.md`, `20261126__Opgaver_fra_forelsningen-2.md`; `project/docs/opgave-transcription-notes.md`. `project/extracted/text/allSlides_Lecture_12_part1_pdf.txt` (week-12 lecture deck, Bjarke S. Jessen — primary numeric source); `project/extracted/text/allSlides_Lecture_12_turnering_loesninger_pdf.txt` (official minigolf answers, holes 7-11); `project/extracted/text/fallContent_Exercises_EM_week6_pdf.txt` + `project/extracted/text/fallContent_Exercises_EM_week6_w_solutions_pdf.txt` (the week-12 exercise sheet "Electromagnetism for a sustainable future" and its official solutions); `project/extracted/notebooks/Notebooks_physics_toolkit_kinematics_forces_uncertainty_ipynb.txt` and `project/extracted/notebooks/content_Sustainability_flywheels_ipynb.txt` (notebook patterns reused in §10); `project/docs/CONVENTIONS.md`; `project/docs/CURRICULUM.md`; `project/docs/topic-sources.json` |

## 1. Topic identity and scope

### 1.1 One-line definition

Week 12 of the Electromagnetism block turns "fields plus circuits" into **machines**: a changing
magnetic flux produces a voltage; the voltage drives a current; the current in a magnetic field
produces a force that opposes the motion that created it (a **generator**), and a battery-driven
current produces a torque on a shaft while the rotating coil generates a **back emf** that
opposes the battery (a **motor**). Every equation of the week is the same statement seen from
a different side: *energy can only enter through the mechanical or electrical port — the
magnetic field never does work.*

### 1.2 Learning outcomes

By the end of the week a student should be able to:

1. Compute the emf of a conductor moving in a uniform field (`ε = Bℓv`) and explain the
   `E = vB` terminal balance that creates it.
2. Apply Faraday's law and Lenz's law in **all three ways the flux can change** — area, field
   strength, orientation (the note's figure 12.1 A/B/C) — and get the *direction* of the
   induced current right.
3. Find the induced electric field of a cylindrically symmetric changing field and relate it
   to eddy currents (why a magnet falls slowly through a copper tube and freely through a
   plastic one).
4. Derive the emf of a rotating coil, `ε = NBAω sin(ωt)`, and locate the emf peak relative to
   the flux curve.
5. Explain the reaction torque of a loaded generator: its direction (always braking), its
   double-frequency ripple, and two ways to reduce the ripple.
6. Write the DC-motor terminal equation `V = ε_mod + IR`, explain the commutator, the stall
   current and the efficiency, and name the three motor types taught (Ørsted / permanent
   magnet, DC with commutator, induction) with their advantages.
7. Size a small electromagnetic device from first principles (the magnet bicycle light: field,
   emf, winding resistance, wire gauge).

### 1.3 In scope

* Magnetic flux through a loop and its three routes to change.
* Faraday's law, Lenz's law, motional emf, induced electric field.
* The moving conductor on rails: emf, current, braking force, energy balance ("who pays?").
* Eddy currents and the copper-tube brake.
* The rotating-coil generator: emf, frequency, phase, load current, reaction torque, torque
  ripple, three-phase and flywheel fixes.
* The DC motor: back emf, commutator, torque-vs-angle, efficiency, stall current; the three
  motor types; the induction motor and slip.
* Two worked real devices: a wind-turbine generator and a magnet bicycle light.

### 1.4 Explicitly **not** covered here

Self-inductance and mutual inductance; AC circuit analysis (phasors, impedance, resonance);
transformers; three-phase systems, grids and power distribution; electric-machine theory
(winding factor, armature reaction, field weakening); the field of a rotating machine;
thermoelectric, photovoltaic and fuel-cell generation; flywheel design (belongs to
`sustainability-flywheels`); and the Week-11 induction material, which is a **prerequisite**
here and is not re-derived from scratch.

### 1.5 Teaching resources and time

One lecture session (the deck includes a 15-minute break and the session ran to about 14:05;
the **exact calendar date is not stated in any source**). The **next session, 3 December, is
repetition and exam training** — Week 12 is therefore the last new content of the block and
is immediately followed by the exam-prep session. Resources: course note 12 (Danish, LaTeX
intact), the lecture deck, the weekly sheet *"Electromagnetism for a sustainable future"*
(3 exercises) and the course minigolf "Turneringen: Elektrisk minigolf", whose **holes 7-11**
are exactly this week's five equations (holes 1-6 belong to notes 7-10).

### 1.6 Assessment

No separate hand-in. The topic is assessed through the multiple-choice exam (§11): four
questions in the two most recent papers, always at the end of the paper.

---

## 2. Concepts

Seven concepts, ordered so that each one uses only the ones above it. Concepts marked
**(Bridge)** are prerequisites owned by an earlier topic and are used here, not re-taught.

### 2.1 C1 — Magnetic flux through a loop **(Bridge)**

**Principle.** A uniform magnetic field through a flat loop of area `A` is described by the
scalar flux `Φ = B A cos θ`, where `θ` is the angle between the field and the **normal** of
the loop (not the plane). The sign of `Φ` depends on the choice of normal; the *physical*
quantity is the flux magnitude and the *rate* of change.

**Governing equations.** [FUNDAMENTAL LAW] `Φ = B A cos θ`; [DEFINITION] `1 Wb = 1 T·m²`.

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| `Φ` | magnetic flux through the loop | Wb | `M L² T⁻² I⁻¹` |
| `B` | magnetic flux density | T | `M T⁻² I⁻¹` |
| `A` | area of the loop | m² | `L²` |
| `θ` | angle between `B` and the loop normal | rad (1) | `1` |

**Assumptions and validity.** `B` uniform over the whole area; the loop flat; `A` is the area
*per turn*; the chosen normal is fixed to the body of the loop (for a rotating coil the normal
rotates with it).

**Common misconception.** `θ = 0` means "the field lies in the plane of the loop". It means the
opposite: the field is **perpendicular** to the loop and the flux is maximal.

**Exam note.** December 2024 Q26 and June 2025 Q24 are both read off a `Φ`/`B` graph: the
emf follows the **slope**, never the height.

### 2.2 C2 — Faraday's law and Lenz's law **(Bridge)**

**Principle.** A changing magnetic flux through a circuit induces an emf around it, and the
induced current always acts to **oppose the change** that produced it.

**Governing equations.** [FUNDAMENTAL LAW] `ε = −N dΦ/dt`; [FUNDAMENTAL LAW] the minus sign
*is* Lenz's law; [DERIVED FORMULA UNDER ASSUMPTIONS] `ε_avg = −N ΔΦ/Δt` for a flux change
that is linear in time.

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| `ε` | induced emf around the loop | V | `M L² T⁻³ I⁻¹` |
| `N` | number of turns | 1 | `1` |
| `dΦ/dt` | rate of change of flux | Wb/s = V | `M L² T⁻³ I⁻¹` |

**Assumptions and validity.** Quasi-static fields; a well-defined closed path; the flux is
that of the *external* field through the path; self-inductance neglected (the note states
this explicitly: *"opgaven ser bort fra selvinduktion og viklingsmodstand"*).

**Common misconception.** "The induced emf opposes the field." It opposes the **change** in
the flux: if the external flux is decreasing, the induced field points the *same* way as the
external field.

**Exam note.** Lenz's law is the single most frequent reasoning error in the two counted exam
papers (December 2024 Q25/Q26, June 2025 Q24/Q25).

### 2.3 C3 — Motional emf and the charge-separation equilibrium

**Principle.** A conductor moving across a field has its free charges pushed by the magnetic
force `q v × B`. Charge separation builds up an electric field `E` inside the conductor until
`qE` balances `qvB`; the resulting potential difference between the ends is the motional emf.

**Governing equations.** [DERIVED FORMULA UNDER ASSUMPTIONS] `E = vB` (terminal balance);
[FUNDAMENTAL LAW applied to a moving path] `ε = Bℓv`.

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| `E` | electric field inside the moving bar | V/m | `M L T⁻³ I⁻¹` |
| `v` | speed of the conductor | m/s | `L T⁻¹` |
| `ℓ` | length of the conductor across the field | m | `L` |
| `ε` | emf between the ends | V | `M L² T⁻³ I⁻¹` |

**Assumptions and validity.** `ℓ`, `v` and `B` mutually perpendicular; `B` uniform over the
bar; the bar is a good conductor so the internal field is tiny; the velocity is non-relativistic.

**Common misconception.** Pulling the bar *along its own length* induces nothing — the
magnetic force is then across the bar and no charge separates end-to-end.

**Exam note.** Hole 8 of the minigolf (TRN-8) is exactly this: `ε = 0.020 V` with
`ℓ = 0.40 m`, `v = 1.00 m/s` gives `B = 50 mT`.

### 2.4 C4 — Current, reaction force and the energy/heat balance

**Principle.** Closing the circuit lets the induced emf drive a current; the current in the
field experiences a magnetic force that **opposes the motion** (Lenz's law applied to a
mechanical system). The mechanical power the driver must supply equals the electrical power
dissipated in the circuit.

**Governing equations.** [FUNDAMENTAL LAW] `I = ε/R` (Ohm); [DERIVED FORMULA UNDER
ASSUMPTIONS] `F = IℓB` ⇒ `F = B²ℓ²v/R`; [MATHEMATICAL IDENTITY] `P = Fv = ε²/R = I²R`.

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| `I` | circuit current | A | `I` |
| `R` | total circuit resistance | Ω | `M L² T⁻³ I⁻²` |
| `F` | magnetic (braking) force on the bar | N | `M L T⁻²` |
| `P` | power | W | `M L² T⁻³` |

**Assumptions and validity.** Steady speed (so the net force is zero and `P = Fv` is the
driver's power); the only loss is the ohmic loss in `R`; friction neglected; the field does no
work.

**Common misconception.** "The magnet supplies the energy." The field can only *redirect* the
force; the energy comes from whoever moves the conductor. If the magnetic force helped the bar
along, you could release it and get both more speed and more heat — which is impossible.

**Exam note.** The "who pays?" question (energy balance) appears directly in the deck's
*Hvem betaler* slide and in the weekly sheet's Exercise 1(d).

### 2.5 C5 — The induced electric field and eddy currents

**Principle.** A changing magnetic field creates a **circulating electric field** in the space
around it, even where there is no conductor. `∮E·dl = −dΦ/dt` is Faraday's law applied to a
virtual loop. If a conductor is present, the field drives a current — an **eddy current** —
whose magnetic force opposes the motion that created it.

**Governing equations.** [FUNDAMENTAL LAW] `ε = ∮E·dl = −dΦ/dt`; [DERIVED FORMULA UNDER
ASSUMPTIONS] `E = (r/2)|dB/dt|` for `r ≤ a` and `E = (a²/2r)|dB/dt|` for `r > a` in a
cylindrically symmetric region of radius `a`; [DERIVED FORMULA UNDER ASSUMPTIONS]
`E = (1/2) r μ₀ n |dI/dt|` inside a long solenoid.

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| `E(r)` | induced electric field on a circle of radius `r` | V/m | `M L T⁻³ I⁻¹` |
| `a` | radius of the region where `B` changes | m | `L` |
| `n` | turns per unit length of a solenoid | m⁻¹ | `L⁻¹` |
| `μ₀` | vacuum permeability, `4π×10⁻⁷ H/m` | H/m | `M L T⁻² I⁻²` |

**Assumptions and validity.** Cylindrical symmetry (so `E` is constant on a circle and purely
tangential); `B` uniform inside the region and zero outside; a long solenoid for the `μ₀ n I`
form.

**Common misconception.** The induced field exists only if there is a wire. The note stresses
that the field is there even with the copper removed; the copper merely lets the current flow.

**Exam note.** Hole 10 (TRN-10): `E = 0.597 V/m` on a circle of radius `0.40 m` gives
`dB/dt = 2.99 T/s`. Weekly sheet OPS-29.36: `E = 1.02·10⁻⁴ V/m`.

### 2.6 C6 — The rotating coil: generator emf, phase and reaction torque **(Bridge for τ)**

**Principle.** A rigid coil rotating in a uniform field has a flux `Φ = BA cos(ωt)`; Faraday's
law gives a **sinusoidal** emf that is *90° out of phase* with the flux. When the coil is
loaded, the induced current in the field exerts a torque that always opposes the rotation.

**Governing equations.** [DERIVED FORMULA UNDER ASSUMPTIONS] `Φ = BA cos(ωt)`,
`ε = NBAω sin(ωt) = ε₀ sin(ωt)`, `ε₀ = NBAω`, `ω = 2πf`; [BRIDGE — from note 9 / textbook
eq. 11.22] `τ = μ × B`, `μ = NIA`, `|τ| = NIAB|sin θ|`; [DERIVED FORMULA UNDER ASSUMPTIONS]
`τ_z(t) = N²B²A²ω sin²(ωt)/R₀` (resistive load, no self-inductance).

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| `ω` | angular velocity of the coil | rad/s | `T⁻¹` |
| `f` | rotation frequency = electrical frequency (1 pole pair) | Hz | `T⁻¹` |
| `ε₀` | peak emf | V | `M L² T⁻³ I⁻¹` |
| `μ` | magnetic moment of the coil, `NIA` | A·m² | `I L²` |
| `τ` | torque on the coil about the axis | N·m | `M L² T⁻²` |

**Assumptions and validity.** Rigid coil; uniform field; no self-inductance or winding
resistance beyond the load `R₀`; one pole pair (with `p` pole pairs the electrical frequency is
`p f`); the torque route assumes `B` and the loop normal are both perpendicular to the axis.

**Common misconception.** The emf is largest when the flux is largest. The flux is *stationary*
at its maximum, so `dΦ/dt = 0` and the emf is **zero** there; the emf peaks where the flux
crosses zero.

**Exam note.** Hull 11 (TRN-11): `ε₀ = 2.625 V` for `N = 50`, `B = 0.50 T`, `A = 0.010 m²`
gives `ω = 10.5 rad/s`.

### 2.7 C7 — The DC motor, the commutator and the induction motor

**Principle.** A battery drives a current through a coil in a field; the magnetic force on the
coil's long sides produces a torque. Because the coil also acts as a generator while rotating,
it develops a **back emf** that opposes the battery. The commutator reverses the current every
half turn so the torque keeps pointing the same way.

**Governing equations.** [FUNDAMENTAL LAW] `V = ε_mod + I R`; [DERIVED FORMULA UNDER
ASSUMPTIONS] `ε_mod = NBAω`; [DERIVED FORMULA UNDER ASSUMPTIONS] `I = (V − NBAω)/R`,
`I_stall = V/R`; [DERIVED FORMULA UNDER ASSUMPTIONS] `P_mech = ε_mod I`, `P_loss = I²R`,
`η = ε_mod/V` (copper loss only).

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| `V` | battery / terminal voltage | V | `M L² T⁻³ I⁻¹` |
| `ε_mod` | back emf of the rotating coil | V | `M L² T⁻³ I⁻¹` |
| `η` | efficiency | 1 | `1` |
| `slip` | relative speed of rotor and rotating field | 1 | `1` |

**Assumptions and validity.** Steady state (no transients); negligible friction and iron
losses; the torque is proportional to `I` and to the active area of the coil.

**Common misconception.** A motor's current is `V/R` always. That is only the **stall**
current; once the motor spins, the back emf reduces the current to `I = (V − ε_mod)/R`.

**Exam note.** The weekly sheet's Exercise 3(b)-(c) asks exactly for the commutator's job and
for where the torque is largest (at the start) and zero (at 90°).

---

## 3. Equation catalogue

| symbol | equation | physical meaning | SI unit | dimension | validity condition | where derived |
|---|---|---|---|---|---|---|
| `Φ` | `Φ = B A cos θ` | flux through a flat loop | Wb | `M L² T⁻² I⁻¹` | uniform `B` over area `A`; `θ` from the normal | definition, note 12.1 |
| `ε` | `ε = −N dΦ/dt` | induced emf around the loop | V | `M L² T⁻³ I⁻¹` | quasi-static; path fixed; no self-inductance | Faraday (note 12.2) |
| `ε_avg` | `ε_avg = −N ΔΦ/Δt` | average emf over `Δt` | V | `M L² T⁻³ I⁻¹` | `Φ` linear in `t` on the interval | §5 P3 |
| `ε` | `ε = Bℓv` | motional emf of a moving conductor | V | `M L² T⁻³ I⁻¹` | `ℓ ⟂ v ⟂ B`; `B` uniform | §4 D1, D2 (note 12.3) |
| `E` | `E = vB` | terminal field inside the moving bar | V/m | `M L T⁻³ I⁻¹` | charge separation reaches balance | §4 D2 |
| `I` | `I = ε/R` | circuit current | A | `I` | ohmic circuit; no self-inductance | note 12.4 |
| `F` | `F = IℓB` | magnetic force on a conductor | N | `M L T⁻²` | `ℓ ⟂ B`; uniform `B` | note 12.5 (note 9) |
| `F` | `F = B²ℓ²v/R` | braking force | N | `M L T⁻²` | closed circuit; constant speed | §4 D3 |
| `P` | `P = Fv` | mechanical power the driver supplies | W | `M L² T⁻³` | constant speed | note 12.6 |
| `P` | `P = ε²/R = I²R` | heat produced in the resistor | W | `M L² T⁻³` | only loss is ohmic | note 12.6 |
| `ε` | `∮E·dl = −dΦ/dt` | induced electric field around a path | V | `M L² T⁻³ I⁻¹` | any (virtual) closed path | note 12.7 |
| `E` | `E = (r/2)\lvert dB/dt\rvert`, `r ≤ a` | induced field inside the changing region | V/m | `M L T⁻³ I⁻¹` | cylindrical symmetry | §4 D4 (note 12.8) |
| `E` | `E = (a²/2r)\lvert dB/dt\rvert`, `r > a` | induced field outside the region | V/m | `M L T⁻³ I⁻¹` | cylindrical symmetry; `B = 0` outside | §4 D4 |
| `ε` | `ε = 2πr E` | emf around a circle of radius `r` | V | `M L² T⁻³ I⁻¹` | `E` tangential and constant on the circle | note 12.8 |
| `B` | `B = μ₀ n I` | field inside a long solenoid | T | `M T⁻² I⁻¹` | long solenoid, air core | source topic `sources-magnetic-field` |
| `E` | `E = (1/2) r μ₀ n \lvert dI/dt\rvert` | induced field inside a solenoid | V/m | `M L T⁻³ I⁻¹` | long solenoid; `r` < solenoid radius | §4 D6 |
| `μ₀` | `μ₀ = 4π×10⁻⁷ H/m` | vacuum permeability | H/m | `M L T⁻² I⁻²` | — | definition (SI) |
| `Φ(t)` | `Φ = B A cos(ωt)` | flux of a rotating coil | Wb | `M L² T⁻² I⁻¹` | rigid coil; uniform `B` | §4 D5 |
| `ε(t)` | `ε = N B A ω sin(ωt)` | generator emf | V | `M L² T⁻³ I⁻¹` | rigid coil, `N` turns, no self-inductance | §4 D5 (note 12.9) |
| `ε₀` | `ε₀ = N B A ω` | peak emf | V | `M L² T⁻³ I⁻¹` | as above | note 12.9 |
| `ω`, `f` | `ω = 2πf` | angular frequency / frequency | rad/s, Hz | `T⁻¹` | one pole pair: `f` = rotation frequency | note 12.9 |
| `μ` | `μ = NIA` | magnetic moment of the coil | A·m² | `I L²` | planar coil, `N` turns | note 9 / textbook 11.22 |
| `τ` | `τ = μ × B`; `\\lvert τ\\rvert = NIAB\lvert sin θ\rvert` | torque on a current loop | N·m | `M L² T⁻²` | uniform `B` | note 9 (bridge) |
| `τ_z(t)` | `τ_z = N²B²A²ω sin²(ωt)/R₀` | reaction torque of a loaded generator | N·m | `M L² T⁻²` | resistive load; no self-inductance; `N` turns | §4 D5b (see §12.13) |
| `V` | `V = ε_mod + I R` | motor terminal equation | V | `M L² T⁻³ I⁻¹` | steady state | note 12.10 |
| `ε_mod` | `ε_mod = N B A ω` | back emf | V | `M L² T⁻³ I⁻¹` | rigid coil in a uniform field | note 12.9 + 12.10 |
| `I` | `I = (V − N B A ω)/R` | motor current | A | `I` | steady state | §4 D7 |
| `I_stall` | `I_stall = V/R` | current at zero speed | A | `I` | `ω = 0`, `ε_mod = 0` | §4 D7 |
| `η` | `η = ε_mod I/(V I) = ε_mod/V` | motor efficiency (copper loss only) | 1 | `1` | steady state | §4 D7 |
| `R_coil` | `R = 4ρL/(πd²)`, `L = Nπd_S` | resistance of a winding | Ω | `M L² T⁻³ I⁻²` | uniform wire, mean turn diameter `d_S` | weekly sheet Ex. 2(b) |
| `d_Cu` | `d_Cu,min = (4ρN d_S/R)^{1/2}` | minimum wire diameter | m | `L` | as above | weekly sheet Ex. 2(b) |
| `ε_MAX` | `ε_MAX = π d_S² N B v/(4 d_M)` | peak emf of a magnet-wheel generator | V | `M L² T⁻³ I⁻¹` | field roughly linear over the magnet width `d_M` | weekly sheet Ex. 2(a) |
| `R_max` | `R_max = V_LED/I_LED` | maximum allowed series resistance | Ω | `M L² T⁻³ I⁻²` | LED in series | weekly sheet Ex. 2(b) |
| `W` | `W = P/f` | work per revolution of the hand generator | J | `M L² T⁻²` | constant speed | deck slide 33 |

---

## 4. Derivations

### 4.1 D1 — From Faraday's law to the motional emf `ε = Bℓv`

* **Starting point.** Faraday's law for the loop formed by the bar, the rails and the
  resistor, `ε = −dΦ/dt`.
* **Mathematical assumptions.** Uniform `B` perpendicular to the plane of the rails; the bar
  has length `ℓ` across the field and moves with constant speed `v`; the contact resistance of
  the rails is negligible.
* **Algebra.** (i) The area enclosed by the loop grows as the bar moves: `A(t) = ℓ x(t)`,
  `x(t) = vt`. (ii) The flux is `Φ(t) = B A(t) = B ℓ v t` (the normal is along `B`, so
  `cos θ = 1`). (iii) Differentiate: `dΦ/dt = B ℓ v`. (iv) Substitute:
  `ε = −dΦ/dt = −B ℓ v`.
* **Final expression.** `ε = B ℓ v` (magnitude).
* **Physical interpretation.** The emf is the rate at which the circuit "sweeps up" field lines.
  A bar moving *along* its own length sweeps up no new area, so it induces nothing.
* **Where it breaks down.** If `B` varies along the path, if `v` is not perpendicular to `B`,
  or if the field is not uniform over the swept area, the simple product fails and the flux
  integral must be used.

### 4.2 D2 — From the charge balance to `E = vB` and back to `ε = Bℓv`

* **Starting point.** A single charge `q` in the moving bar.
* **Mathematical assumptions.** Steady state (charge separation has finished); the bar's
  lattice does not move appreciably; `v ⟂ B`.
* **Algebra.** (i) Magnetic force: `F_B = q v B`. (ii) Electric force from the separated
  charges: `F_E = q E`. (iii) Balance: `qE = qvB` ⇒ `E = vB`. (iv) The potential difference
  across the bar is `ε = E ℓ = v B ℓ`.
* **Final expression.** `E = vB` and `ε = Bℓv` — the same result as D1, obtained by following
  one electron instead of the flux.
* **Physical interpretation.** The bar becomes a small Hall-effect element; the open-circuit
  voltage is a genuine potential difference between its ends.
* **Where it breaks down.** If the bar's resistance is comparable to the external load, or if
  `v` is large enough that the carriers' drift matters, the terminal voltage is reduced.

### 4.3 D3 — The braking force and the energy balance

* **Starting point.** `I = ε/R` with `ε = Bℓv`; `F = IℓB`.
* **Mathematical assumptions.** Closed circuit; constant speed (net force zero); the only
  dissipative element is the resistor `R`.
* **Algebra.** (i) `I = Bℓv/R`. (ii) `F = IℓB = (Bℓv/R)·ℓB = B²ℓ²v/R`. (iii) Driver's power:
  `P_hand = Fv = B²ℓ²v²/R`. (iv) Electrical power: `P_heat = I²R = (Bℓv/R)²·R = B²ℓ²v²/R`.
  (v) Hence `P_hand = P_heat = ε²/R`.
* **Final expression.** `F = B²ℓ²v/R` and `P_hand = P_heat`.
* **Physical interpretation.** The magnetic force is a **drag** that converts mechanical work
  into heat; the more you draw, the more you pay. The identity is the quantitative form of
  "the field does no work".
* **Where it breaks down.** At constant speed only — with acceleration the two powers differ by
  the rate of change of kinetic energy. Friction and other losses break the equality.

### 4.4 D4 — The induced electric field of a cylindrically symmetric changing field

* **Starting point.** `ε = ∮E·dl = −dΦ/dt` for a circle of radius `r` concentric with the
  changing region of radius `a`.
* **Mathematical assumptions.** Cylindrical symmetry, so `E` is tangential and constant along
  the circle; `B` is uniform inside the region and zero outside.
* **Algebra.** (i) For `r > a` the enclosed flux is `Φ = Bπa²`, the path length is `2πr`:
  `2πr·E = −πa² dB/dt` ⇒ `E = (a²/2r)|dB/dt|`. (ii) For `r ≤ a` the enclosed flux is
  `Φ = Bπr²`: `2πr·E = −πr² dB/dt` ⇒ `E = (r/2)|dB/dt|`. (iii) At the edge `r = a` both give
  `E = (a/2)|dB/dt|`, so the field is continuous. (iv) The emf around the circle is
  `ε = 2πr E`.
* **Final expression.** `E = (r/2)|dB/dt|` inside, `E = (a²/2r)|dB/dt|` outside.
* **Physical interpretation.** The induced field is largest where the flux it encloses changes
  fastest; it grows linearly with `r` inside and decays as `1/r` outside.
* **Where it breaks down.** Without cylindrical symmetry the field is not constant on a circle
  and the line integral must be done element by element.

### 4.5 D5 — The emf of a rotating coil

* **Starting point.** `Φ = B A cos θ` with `θ = ωt` for a coil rotating at constant `ω`.
* **Mathematical assumptions.** Rigid coil, uniform field, `N` identical turns, no
  self-inductance; `t = 0` chosen with the normal along `B`.
* **Algebra.** (i) `Φ(t) = B A cos(ωt)`. (ii) `dΦ/dt = −B A ω sin(ωt)`. (iii)
  `ε = −N dΦ/dt = N B A ω sin(ωt)`. (iv) Define `ε₀ = N B A ω` and `ω = 2πf`.
* **Final expression.** `ε(t) = ε₀ sin(ωt)`, `ε₀ = N B A ω`.
* **Physical interpretation.** The emf is a sine 90° behind the flux; it is zero at the flux
  maximum and maximal a quarter turn later, at the zero crossing. Doubling the speed doubles
  `ε₀` and doubles the frequency.
* **Where it breaks down.** With `p` pole pairs the electrical frequency is `p f`; with a
  non-uniform field, a real (non-sinusoidal) magnet shape or a coil with iron, the waveform
  changes.

### 4.6 D5b — The reaction torque of a loaded generator, and its energy balance

* **Starting point.** `τ = μ × B` with `μ = NIA` (note 9), and the load current
  `I(t) = ε(t)/R₀`.
* **Mathematical assumptions.** Resistive load only; no self-inductance; `B` and the loop
  normal both perpendicular to the rotation axis, so the torque is purely axial.
* **Algebra.** (i) `I(t) = ε₀ sin(ωt)/R₀ = N B A ω sin(ωt)/R₀`. (ii) The angle between `μ` and
  `B` is `θ = ωt`, so `|τ_z| = N I A B |sin(ωt)| = N·(N B A ω sin(ωt)/R₀)·A·B·|sin(ωt)|`.
  (iii) `τ_z = (N²B²A²ω/R₀) sin²(ωt)`, with the sign chosen by Lenz's law so that the torque
  always opposes the rotation. (iv) Energy check: the mechanical power delivered is
  `τ_z ω = N²B²A²ω² sin²(ωt)/R₀`; the electrical power is `ε I = (N B A ω sin(ωt))·(N B A ω
  sin(ωt)/R₀) = N²B²A²ω² sin²(ωt)/R₀`. The two agree exactly, which fixes the `B²`.
* **Final expression.** `τ_z(t) = (N²B²A²ω/R₀) sin²(ωt) = (N²π²r⁴B²ω/R₀) sin²(ωt)`
  (`A = πr²`), always braking, always at **double** the rotation frequency.
* **Physical interpretation.** The generator loads its shaft; the ripple at `2ω` is what makes
  a single-coil wind turbine noisy and uneven, and why real machines use three coils 60° apart
  (3-phase) or a flywheel.
* **Where it breaks down.** With an inductive load the current lags the emf and the torque is
  no longer exactly `sin²`; with `R₀ → ∞` (open circuit) there is no current and no torque.
  *(The official solution prints the same expression **without** the second factor `B`; see
  §12.13 — the printed form is dimensionally a magnetic moment, not a torque, and the energy
  balance above closes only with the second `B`.)*

### 4.7 D7 — The DC motor: back emf, current, efficiency and stall current

* **Starting point.** Kirchhoff's loop rule for the motor: `V = ε_mod + I R`.
* **Mathematical assumptions.** Steady state; the only loss is the ohmic loss `I²R`; the
  back emf of the rotating coil is `ε_mod = N B A ω`.
* **Algebra.** (i) `V = NBAω + IR`. (ii) `I = (V − NBAω)/R`. (iii) At stall `ω = 0`, so
  `I_stall = V/R`. (iv) Mechanical power `P_mech = ε_mod I = (NBAω)(V − NBAω)/R`.
  (v) Loss `P_loss = I²R`. (vi) Efficiency `η = P_mech/(V I) = ε_mod/V = NBAω/V`.
* **Final expression.** `I = (V − NBAω)/R`, `I_stall = V/R`, `η = NBAω/V`.
* **Physical interpretation.** The motor is its own generator: the faster it spins, the more
  it opposes the battery, the smaller the current, and the larger the share of the battery's
  power that leaves as mechanical work. At stall all the power is heat in the winding.
* **Where it breaks down.** Friction, iron losses and brush losses are ignored here; at start
  the current is `V/R` and the winding must survive it.

---

## 5. Problem categories

### 5.1 P1 — Motional emf of a conductor moving in a uniform field

* **Recognition.** "A bar moves across a field" / "a rod on rails" / "a wire moves in a field".
  The deliverable is usually a **voltage**, sometimes a field strength.
* **Method.** Identify `B`, `ℓ` (length *across* the field) and `v` (component perpendicular
  to both) → `ε = Bℓv`; for the direction use `q v × B` on the positive charges and the
  right-hand rule; remember `E = vB` inside the bar.
* **Solution steps (worked example — minigolf hole 8 / TRN-8).** (1) Given `ε = 0.020 V`,
  `ℓ = 0.40 m`, `v = 1.00 m/s`; find `B`. (2) `B = ε/(ℓv)`. (3)
  `B = 0.020 V/(0.40 m · 1.00 m/s) = 0.050 T`. (4) Answer: **`B = 50 mT`**.
* **Verification.** `ℓv = 0.40 V/T`; `0.050 T · 0.40 V/T = 0.020 V` ✓. Cross-check with the
  course note's own example: `B = 0.50 T`, `ℓ = 0.40 m`, `v = 3.0 m/s` ⇒ `ε = 0.60 V` ✓.
* **Common mistakes.** Using the speed component *along* the field; using the bar's length
  instead of the part inside the field; forgetting that the answer depends on the **component**
  of `v` perpendicular to `B`.
* **Exam link.** TRN-8; note 12 (12.3); the flux example in figure 12.1.

### 5.2 P2 — Bar on rails: current, braking force and the energy balance

* **Recognition.** "A bar slides on rails closed by a resistor" / "you feel a pull when you
  close the switch" / "who pays?" / "where does the energy go?".
* **Method.** `ε = Bℓv` → `I = ε/R` → `F = IℓB` → `P_hand = Fv` and compare with
  `P_heat = I²R`. The direction of `F` follows Lenz: it opposes the motion.
* **Solution steps (worked example — the course note's numbers).** (1) `B = 0.50 T`,
  `ℓ = 0.40 m`, `v = 3.0 m/s`, `R = 0.20 Ω`. (2) `ε = Bℓv = 0.50·0.40·3.0 = 0.60 V`.
  (3) `I = ε/R = 0.60/0.20 = 3.0 A`. (4) `F = IℓB = 3.0·0.40·0.50 = 0.60 N`.
  (5) `P_hand = Fv = 0.60·3.0 = 1.8 W`; `P_heat = I²R = 9.0·0.20 = 1.8 W`. (6) They agree:
  **the hand supplies 1.8 J every second, the resistor dissipates 1.8 J every second.**
* **Verification.** `ε²/R = 0.36/0.20 = 1.8 W` ✓ (the third route to the same number).
  Second example: minigolf hole 9 / TRN-9 gives `F = 0.00160 N`, `B = 0.080 T`, `ℓ = 0.50 m`,
  `v = 1.00 m/s` ⇒ `R = B²ℓ²v/F = 1.00 Ω` (official answer **`R = 1.00 Ω`**).
* **Common mistakes.** Forgetting the sign of the force (it always opposes the motion);
  writing `P = Fv` when the speed is changing; adding `P_hand` and `P_heat` instead of
  comparing them.
* **Exam link.** TRN-9; the deck's *Hvem betaler* slide; weekly sheet Exercise 1(d).

### 5.3 P3 — Changing flux: Faraday's law and Lenz's law

* **Recognition.** "A magnet moves into a coil" / "the field in a solenoid is switched" /
  "the flux through the loop is plotted against time" / "find the induced current".
* **Method.** (i) Write `Φ(t)` or read it off the graph; (ii) differentiate — the emf is the
  **slope**; (iii) for the direction, find whether the flux grows or shrinks, decide the
  direction of the induced field, and use the right-hand rule for the current; (iv) convert
  to a current with `I = ε/R` if the circuit is closed.
* **Solution steps (worked example — minigolf hole 7 / TRN-7).** (1) Given `ε = 0.625 V`,
  `N = 25`, `A = 0.10 m²`; find `dB/dt`. (2) `|ε| = N A |dB/dt|` (area and field fixed).
  (3) `|dB/dt| = ε/(N A) = 0.625/(25·0.10) = 0.250 T/s`. (4) With the chosen normal the
  answer is **`dB/dt = −0.250 T/s`** (the field decreases).
* **Verification.** `25 · 0.10 m² · 0.250 T/s = 0.625 V` ✓. Second example — weekly sheet
  OPS-29.2 (solution-only, statement reconstructed): `B = 6·10⁻⁵ T`, `A = 12·10⁻⁴ m²`,
  `N = 200`, `Δt = 0.04 s` ⇒ `Φ = 7.2·10⁻⁸ Wb` and `|ε_avg| = N ΔΦ/Δt = 200·7.2·10⁻⁸/0.04 =
  3.6·10⁻⁴ V` (**official answer `0.36 mV`**).
* **Common mistakes.** Using the flux value instead of its rate; forgetting the factor `N`;
  reversing Lenz's law ("the induced field opposes the field" instead of "opposes the change").
* **Exam link.** TRN-7, OPS-29.2; **December 2024 Q26 and June 2025 Q24** are exactly this
  category, read off a graph.

### 5.4 P4 — The induced electric field and the emf around a circle

* **Recognition.** "A magnet falls through a copper tube" / "what is the electric field at
  distance `r` from a changing field?" / "a solenoid carries a changing current".
* **Method.** Decide first whether the point is **inside** (`r ≤ a`) or **outside** (`r > a`)
  the changing region; use the matching branch; the emf around the circle is `2πr E`.
* **Solution steps (worked example — the course note).** (1) `a = 5.0 cm`, `r = 3.0 cm`,
  `dB/dt = 1.0 T/s`, and `r ≤ a`. (2) `E = (r/2)|dB/dt| = (0.030/2)·1.0 = 0.015 V/m`.
  (3) `|ε| = 2πr E = 2π·0.030·0.015 = 2.8·10⁻³ V ≈ 2.8 mV`. (4) The field is **clockwise**
  (it must oppose the growing outward flux).
* **Verification.** At `r = a` both branches give `(a/2)|dB/dt|` ✓. Second example — minigolf
  hole 10 / TRN-10: `E = 0.597 V/m` at `r = 0.40 m` (inside branch) ⇒ `|dB/dt| = 2E/r =
  2·0.597/0.40 = 2.99 T/s`, and with the sheet's sign convention **`dB/dt = −2.99 T/s`**
  (official answer). Third example — weekly sheet OPS-29.36: `r = 0.005 m`, `n = 900`,
  `dI/dt = 36` ⇒ `E = (1/2)·0.005·μ₀·900·36 = 1.02·10⁻⁴ V/m`.
* **Common mistakes.** Using the outside branch for a point inside the region; forgetting that
  the field is *tangential* and therefore does no work on a charge moving radially; expecting
  a zero field where `dB/dt = 0`.
* **Exam link.** TRN-10, OPS-29.36; the deck's copper-tube demo (magnet falls 1.7 m in 22.9 s
  in copper, freely in plastic).

### 5.5 P5 — Rotating-coil generator: emf, frequency, phase and load current

* **Recognition.** "A wind turbine with a coil and magnets" / "how large an emf does this
  generator produce?" / "why does the hand generator dim when you slow down?".
* **Method.** `Φ = BA cos(ωt)` → `ε = NBAω sin(ωt)`; the peak is `ε₀ = NBAω`; the electrical
  frequency equals the rotation frequency for one pole pair; the load current is
  `I(t) = ε(t)/R₀`; the average power into the load is `ε₀²/(2R₀)`.
* **Solution steps (worked example — minigolf hole 11 / TRN-11).** (1) Given `ε₀ = 2.625 V`,
  `N = 50`, `B = 0.50 T`, `A = 0.010 m²`; find `ω`. (2) `ω = ε₀/(NBA) = 2.625/(50·0.50·0.010)`.
  (3) `ω = 2.625/0.250 = 10.5 rad/s`. (4) Answer: **`ω = 10.5 rad/s`** (`f = 1.67 Hz`).
* **Verification.** `50·0.50·0.010·10.5 = 2.625 V` ✓. Second example — the deck's hand
  generator: `N = 200`, `B = 0.25 T`, `A = 20 cm²`, `f = 5.0 rev/s` ⇒ `ω = 31.4 rad/s` and
  `ε₀ = 200·0.25·2.0·10⁻³·31.4 = 3.14 V ≈ 3.1 V` (official deck value **`3.1 V`**).
* **Common mistakes.** Putting the peak of the emf at the peak of the flux; using `f` where
  `ω` is needed (or forgetting the `2π`); ignoring that the torque direction flips every half
  turn and that the current must be reversed by the commutator.
* **Exam link.** TRN-11, weekly sheet Exercise 1(a)-(b); the deck slides on the hand generator.

### 5.6 P6 — Reaction torque and torque ripple of a generator

* **Recognition.** "Why is the handle harder to turn when the lamp is on?" / "why does a
  single-coil wind turbine run unevenly?" / "how do you keep the speed constant?".
* **Method.** `I(t) = ε(t)/R₀`; `τ = μ × B` with `μ = NIA`; direction from Lenz (the torque
  must oppose the rotation, so it always brakes); the ripple has frequency `2ω`.
* **Solution steps (worked example — the deck's hand generator).** (1) The lamp takes `3.0 W`
  and the handle turns at `2 rev/s`. (2) The mechanical power the hand supplies equals the
  electrical power: `P = 3.0 W`. (3) Work per revolution `W = P/f = 3.0/2 = 1.5 J`.
  (4) Answer: **`1.5 J per revolution`** (official deck value) — this is the extra "heaviness"
  the student feels in the handle.
* **Verification.** `W·f = 1.5 J·2 s⁻¹ = 3.0 W` ✓ consistent with the lamp. The symbolic case
  is in §4 D5b: `τ_z(t) = (N²B²A²ω/R₀) sin²(ωt)`.
* **Common mistakes.** Believing the torque reverses every half turn (it does not — the
  current reverses with it, so the torque keeps its sign); forgetting that the ripple is at
  `2ω`, not `ω`; omitting the load resistance, which makes the torque zero.
* **Exam link.** Weekly sheet Exercise 1(d)-(e); note 12's "momentet bremser stadig rotationen".

### 5.7 P7 — DC motor: back emf, current, torque and efficiency

* **Recognition.** "A battery drives the coil" / "why does the motor current drop when it
  starts?" / "what does the commutator do?" / "which of the three motor types is used in an
  EV?".
* **Method.** `V = ε_mod + IR` with `ε_mod = NBAω`; the current follows from the balance; the
  torque is proportional to `I` and to `sin θ`; the commutator flips the current every half
  turn; the induction motor is driven by a rotating field and never reaches it (slip).
* **Solution steps (worked example — the weekly sheet's Exercise 3, answers are qualitative).**
  (1) Follow one long side of the coil through a half turn. (2) With the current unchanged,
  the magnetic force would reverse after 90° and the coil would swing back. (3) The
  commutator therefore **reverses the current after the coil has passed 90°**, so the force
  always points the same way round. (4) The torque is **largest at the start** (θ = 0) and
  **zero at 90°**; more coils, a split commutator, more turns or more current raise the
  average torque. (5) Official answer: a **permanent magnet inside a solenoid field** (stator
  and rotor solenoids), an **AC motor**, **stepper motors** for industrial robots, and the
  **induction motor** — rotating field, induced rotor current, torque.
* **Verification.** `I = (V − ε_mod)/R` reduces to `V/R` at `ω = 0` (stall) and to `0` when
  `ε_mod → V` (no-load). A `η` between 0 and 1 for all `ω` in `[0, V/NBA]` ✓.
* **Common mistakes.** Treating the motor current as `V/R` always; forgetting that the back
  emf is the *same* equation as the generator emf; claiming that a generator's torque helps
  the rotation.
* **Exam link.** Weekly sheet Exercise 3(a)-(f); the deck's three-motor-types slide and its
  Tesla induction-motor link.

### 5.8 P8 — Sizing an electromagnetic device: the magnet bicycle light

* **Recognition.** "A magnet on the wheel, a coil in the fork, an LED" / "how thick must the
  wire be?" / "does it still work at half the speed?".
* **Method.** (i) The field of the magnet on the axis gives `B(z)`. (ii) The flux through the
  coil changes as the magnet passes, giving `ε_MAX = π d_S² N B v/(4 d_M)`. (iii) The LED
  needs `V_LED` and `I_LED`, so the series winding may have at most `R_max = V_LED/I_LED`.
  (iv) The winding resistance `R = 4ρN d_S/d_Cu²` then sets the **minimum wire diameter**.
* **Solution steps (worked example — the weekly sheet's Exercise 2).** (1) `d_S = 1 cm`,
  `N = 1000`, `d_M = 1 cm`, `h = 0.5 cm`, `M = 1000 kA/m`, `v = 18 km/h = 5 m/s`,
  `z = 2.5 mm`. (2) The official solution's field value is **`B(z) = 0.22 T`**.
  (3) `ε_MAX = π d_S² N B v/(4 d_M) = π·10⁻⁴·1000·0.22·5/(4·0.01) = 8.64 V ≈ 8.7 V`
  (**official answer `8.7 V`**). (4) `R_max = 3.7 V/0.02 A = 185 Ω` (**official answer
  `185 Ω`**). (5) With `L = Nπd_S = 31.4 m` and `ρ_Cu = 1.68·10⁻⁸ Ω·m`:
  `d_Cu,min = (4ρN d_S/R_max)^{1/2} = (4·1.68·10⁻⁸·1000·0.01/185)^{1/2} = 6.03·10⁻⁵ m`
  ⇒ **`60 µm`** (official answer).
* **Verification.** `R = 4ρN d_S/d_Cu² = 185 Ω` ✓; at half the speed (9 km/h) the emf halves
  linearly (the single coil gives `4.32 V` at 9 km/h; the sheet's own **`4.2 V` belongs to
  `z = 5 mm` at 18 km/h**, official answer) because `ε_MAX ∝ v B`; reversing the pole order
  (N-S-N) doubles the flux change.
* **Common mistakes.** Forgetting that the emf scales with **speed**; using the peak instead of
  the RMS voltage when sizing the resistor; assuming the magnet's field is uniform along the
  coil; ignoring the copper's temperature dependence.
* **Exam link.** Weekly sheet Exercise 2(a)-(b); GM-2a/GM-2b in §9.

---

## 6. Common misconceptions and traps

1. **"The emf is largest when the flux is largest."** Wrong: the emf is `-N dΦ/dt`, and at the
   flux maximum the flux is stationary, so the emf is **zero**. The emf peaks where the flux
   crosses zero.
2. **"Lenz's law says the induced field opposes the external field."** Wrong: it opposes the
   **change** in flux. If the external flux is decreasing, the induced field points the *same*
   way as the external field.
3. **"A big magnetic field means a big induced voltage."** Wrong: only a **changing** flux
   induces anything. A constant field, however strong, gives zero emf, zero current and zero
   force.
4. **"The magnet (or the field) supplies the energy."** Wrong: the magnetic force does no
   work. The energy that appears as heat in the resistor comes from whoever moves the
   conductor. If the magnetic force helped the motion, you could let go and get both more
   speed and more heat — which is impossible.
5. **"θ is the angle between the field and the plane of the loop."** Wrong: `Φ = BA cos θ`
   uses the angle to the **normal**; `θ = 0` means maximum flux.
6. **"The induced electric field only exists where there is a conductor."** Wrong: the field
   exists everywhere around the changing flux (the note removes the copper and the field
   remains); the conductor merely allows a current to flow.
7. **"The induced field points along `B`."** Wrong: it circulates *around* the changing flux
   (tangentially to the circles of figure 12.8), because `∮E·dl` is a tangential line
   integral.
8. **"Pulling the bar along its own length induces a voltage."** Wrong: the magnetic force is
   then across the bar and no charge separates end-to-end.
9. **"The braking force helps the bar along."** Wrong: it always opposes the motion. The
   reliable check is the energy balance `Fv = I²R`, which must hold.
10. **"The generator's torque changes sign every half turn."** Wrong: the **current** changes
    sign; the torque keeps the same (braking) sign, because the coil's sides also swap sides.
    What changes is the magnitude, with a ripple at `2ω`.
11. **"The motor draws `V/R`."** Wrong in operation: `I = (V − ε_mod)/R`. `V/R` is the
    **stall** current.
12. **"The commutator makes the motor's torque reverse so that it keeps turning."** Wrong: the
    commutator reverses the **current** so that the **torque** keeps its direction; if the
    current were not reversed, the torque would reverse at 90° and the coil would swing back.
13. **"More turns always give more power."** Wrong: more turns raise the emf but also raise the
    resistance and the material cost; the official solution explicitly notes the practical
    limit on how many turns fit.
14. **"The emf is proportional to `v`, so doubling the speed doubles the power."** Half right:
    the emf doubles and so does the braking force, so the **power** grows as `v²` and the
    heat as `v²` too.
15. **"A magnet falls equally slowly in plastic and copper."** Wrong: the copper supports
    eddy currents whose induced field opposes the approach, so the magnet falls slowly; in
    plastic the induced field exists but the current cannot flow, so there is no braking.
16. **"An induction motor's rotor must reach the speed of the rotating field."** Wrong: if it
    did, the flux through the rotor would stop changing and the torque would vanish. The
    difference is the **slip**.

---

## 7. Calculator specifications

Five calculators. All numbers below are computed from the entered inputs; no answer is
pre-baked. **Every `solve()` starts with its own physical validation** — the headless
harness (`project/tools/calc_harness.js`) calls `solve()` directly with the *first* numeric
field set to `-123456789`, bypassing the HTML `min`/`max` attributes, so the first field of
each calculator is always a quantity that is genuinely non-negative.

---

### 7.1 `motional-emf-conductor` — Motional emf of a moving conductor

* **Title:** "Motional emf of a moving conductor"
* **Governing equation:** `$$\varepsilon = B\,\ell\,v$$` with the induced field `$$E = vB$$`
* **Input fields**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `B` | Magnetic flux density (magnitude) | T | 0.50 | 0.01 | 0 … 100 |
  | `l` | Active length of the conductor | m | 0.40 | 0.01 | 0.001 … 100 |
  | `v` | Speed of the conductor | m/s | 3.0 | 0.1 | 0 … 1e5 |

* **Solves for:** the induced emf `ε` (V) and the induced electric field `E` (V/m) inside the
  conductor.
* **Solve algorithm (plain steps)**
  1. Validate `B ≥ 0` (magnitude only; direction is chosen by the sign convention),
     `l > 0`, `v ≥ 0`, all finite.
  2. `E = v * B` (the terminal-velocity balance `|q|E = |q|vB`).
  3. `eps = B * l * v`.
  4. Report the sign convention: with `B` **into** the page and the bar moving **right**, the
     top end of the bar is at higher potential, so `ε` is positive upward in the bar.
* **Validation rules / errors**
  * `B < 0` → `{error: "Magnetic flux density must be given as a non-negative magnitude; choose the field direction with the sign convention."}`
  * `l <= 0` → `{error: "The active length of the conductor must be positive."}`
  * `v < 0` → `{error: "Speed cannot be negative."}`
  * `B = 0` is **allowed** and gives `ε = 0` (no flux change, no emf).
* **Intermediate steps to display**
  1. `Terminal balance: |q|E = |q|vB ⇒ E = vB = (v)(B) = <E> V/m`
  2. `EMF: ε = B ℓ v = (<B>)(<l>)(<v>) = <ε> V`
  3. `Dimensional check: [B ℓ v] = (kg·s⁻²·A⁻¹)(m)(m·s⁻¹) = kg·m²·s⁻³·A⁻¹ = V ✓`
* **Method explanation:** "The conduction electrons move with the bar, so the magnetic force
  `F_B = |q|vB` pushes them along the bar. They separate until the resulting electric force
  `F_E = |q|E` balances it. The field therefore has magnitude `E = vB`, and the potential
  difference over the active length is `ε = E ℓ = B ℓ v`. This is the *motional emf*; it is
  the same quantity that Faraday's law gives from the growing loop area, see derivation 4.2."
* **Verification:** limiting case `B = 0` → `ε = 0`; limiting case `v = 0` → `ε = 0`;
  the result is linear in each of `B`, `ℓ`, `v`.
* **Worked test case (course value):** `B = 0.50 T`, `ℓ = 0.40 m`, `v = 3.0 m/s`
  → `ε = 0.60 V`, `E = 1.50 V/m`.
  *(Course source: lecture deck `allSlides_Lecture_12_part1_pdf.txt`, slide 8, and note 12
  eq. (12.3). The deck's worked example uses exactly these three numbers.)*

---

### 7.2 `rail-bench-power-balance` — Moving bar on rails: current, braking force, energy balance

* **Title:** "Moving bar on rails — current, braking force and who pays for the heat"
* **Governing equations**
  $$\varepsilon = B\ell v,\qquad I = \frac{\varepsilon}{R} = \frac{B\ell v}{R},\qquad
  F = I\ell B = \frac{B^{2}\ell^{2}v}{R},\qquad
  P = Fv = \frac{\varepsilon^{2}}{R} = I^{2}R$$
* **Input fields**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `B` | Magnetic flux density | T | 0.50 | 0.01 | 0 … 100 |
  | `l` | Length of the moving bar | m | 0.40 | 0.01 | 0.001 … 100 |
  | `v` | Speed of the bar | m/s | 3.0 | 0.1 | 0 … 1e5 |
  | `R` | Resistance of the whole circuit | Ω | 0.20 | 0.01 | 1e-4 … 1e7 |

* **Solves for:** `I` (A), `F` (N), `P` (W), and the energy split `P_hand` vs `P_heat`.
* **Solve algorithm**
  1. Validate `B ≥ 0`, `l > 0`, `v ≥ 0`, `R > 0` — `R <= 0` is an error (a zero-resistance
     loop is a different, singular problem, not this one).
  2. `eps = B*l*v`; `I = eps/R`.
  3. `F = I*l*B` (the magnetic force on the current-carrying bar; its direction opposes the
     motion — Lenz).
  4. `P_hand = F*v`; `P_heat = I*I*R`; `diff = P_hand - P_heat`.
* **Validation rules / errors**
  * `B < 0` → "Magnetic flux density must be given as a non-negative magnitude."
  * `l <= 0` → "The length of the bar must be positive."
  * `v < 0` → "Speed cannot be negative."
  * `R <= 0` → "The circuit resistance must be positive."
* **Intermediate steps to display**
  1. `Flux change: |ΔΦ/Δt| = B ℓ Δx/Δt = B ℓ v = <eps> V`
  2. `Ohm's law: I = ε/R = <eps>/<R> = <I> A`
  3. `Braking force: F = I ℓ B = (<I>)(<l>)(<B>) = <F> N  (opposes the motion)`
  4. `Hand power: P_hand = F v = (<F>)(<v>) = <P_hand> W`
  5. `Heat in the resistor: P_heat = I²R = (<I>)²(<R>) = <P_heat> W`
  6. `Energy balance: P_hand − P_heat = <diff> W  (identically zero — the hand pays exactly for the heat)`
* **Method explanation:** "While the bar is being pulled the flux through the loop grows, so
  Faraday's law drives a current. The current in the bar then feels a magnetic force from the
  *external* field, and by Lenz's law that force points against the motion. The puller must
  supply `F·v`; the resistor dissipates `I²R`. The two are identical, which is the cleanest
  proof that the field does no work: the energy comes from whoever holds the speed."
* **Verification:** `P_hand − P_heat` is an algebraic identity and must be zero to within
  1e-12 relative (assert `|diff| < 1e-9 * max(1, P)`). Limiting case `R → 1e7 Ω`
  (effectively open circuit) → `I → 0`, `F → 0`, `P → 0`: a bar with no closed circuit has
  an emf but no current and no braking force.
* **Worked test case (course value):** `B = 0.50 T`, `ℓ = 0.40 m`, `v = 3.0 m/s`, `R = 0.20 Ω`
  → `ε = 0.60 V`, `I = 3.0 A`, `F = 0.60 N`, `P_hand = P_heat = 1.8 W`.
  *(Course source: deck slides 9, 12 and 15; note 12 eqs. (12.3)–(12.6). All three numbers
  are the course's own.)*

---

### 7.3 `rotating-coil-generator` — Rotating-coil generator: emf, current and torque

* **Title:** "Rotating-coil generator — emf amplitude, current and torque"
* **Governing equations**
  $$\Phi(t) = BA\cos(\omega t),\qquad
  \varepsilon(t) = -N\frac{d\Phi}{dt} = NBA\omega\sin(\omega t),\qquad
  \varepsilon_0 = NBA\omega$$
  $$I(t) = \frac{\varepsilon_0}{R_0}\sin(\omega t),\qquad
  \tau_z(t) = N I(t) A B \sin(\omega t) = \frac{N^{2}B^{2}A^{2}\omega}{R_0}\sin^{2}(\omega t)$$
* **Input fields**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `N` | Number of turns | – | 200 | 1 | 1 … 1e6 |
  | `B` | Magnetic flux density | T | 0.25 | 0.01 | 0 … 100 |
  | `A` | Coil area | m² | 2.0e-3 | 1e-4 | 1e-8 … 10 |
  | `f` | Rotation frequency | Hz | 5.0 | 0.1 | 1e-4 … 1e6 |
  | `R0` | Load resistance | Ω | 10.0 | 0.1 | 1e-4 … 1e7 |

* **Solves for:** `ω = 2πf` (rad/s), `ε₀` (V), `I_amp = ε₀/R₀` (A), `I_rms = ε₀/(√2 R₀)` (A),
  `τ_max = N²B²A²ω/R₀` (N·m), and `Φ₀ = BA` (Wb).
* **Solve algorithm**
  1. Validate `N ≥ 1` (integer-ish, `> 0`), `B ≥ 0`, `A > 0`, `f > 0`, `R0 > 0`, all finite.
  2. `omega = 2*Math.PI*f`.
  3. `Phi0 = B*A`; `eps0 = N*B*A*omega`.
  4. `I_amp = eps0/R0`; `I_rms = I_amp/Math.SQRT2`.
  5. `tau_max = N*N*B*B*A*A*omega/R0`.
  6. Report the torque waveform: `τ_z(t) = τ_max · sin²(ωt)` — always non-negative (it always
     opposes the rotation) with a **double frequency**.
* **Validation rules / errors**
  * `N <= 0` → "The number of turns must be at least 1."
  * `B < 0` → "Magnetic flux density must be a non-negative magnitude."
  * `A <= 0` → "The coil area must be positive."
  * `f <= 0` → "The rotation frequency must be positive."
  * `R0 <= 0` → "The load resistance must be positive."
* **Intermediate steps to display**
  1. `Angular speed: ω = 2πf = 2π(<f>) = <omega> rad/s`
  2. `Flux amplitude: Φ₀ = BA = (<B>)(<A>) = <Phi0> Wb`
  3. `EMF amplitude: ε₀ = N B A ω = (<N>)(<B>)(<A>)(<omega>) = <eps0> V`
  4. `Load current: I(t) = (ε₀/R₀) sin(ωt), amplitude <I_amp> A, rms <I_rms> A`
  5. `Torque: τ_z(t) = N I(t) A B sin(ωt) = τ_max sin²(ωt) with τ_max = <tau_max> N·m`
  6. `Dimensional check: [NBAω] = (kg·m²·s⁻²·A⁻¹)(m²)(s⁻¹) = kg·m⁴·s⁻³·A⁻¹ = V ✓`
* **Method explanation:** "With the coil normal at angle `θ = ωt` to `B`, the flux is
  `BA cos(ωt)`. Differentiating gives `−N·BA·(−ω sin ωt) = NBAω sin ωt`: the minus sign of
  Faraday's law cancels the minus sign of the derivative of the cosine, so the emf is a
  *sine*. The emf is therefore zero at the flux maximum and maximum where the flux crosses
  zero — the current is largest exactly where the flux changes fastest. The reaction torque
  `τ = μ × B` with `μ = NIA` always opposes the drive, which is why the handle gets heavier
  when the lamp is connected."
* **Verification:** limiting case `f → 0` gives `ε₀ → 0` (a stationary coil produces no emf);
  doubling `f` doubles `ε₀` and halves the period; `τ_max ∝ ω` while `ε₀ ∝ ω`.
* **Worked test cases (course values)**
  * `N = 200`, `B = 0.25 T`, `A = 2.0e-3 m²`, `f = 5.0 Hz` → `ω = 31.4 rad/s`,
    `ε₀ = 3.14 V ≈ 3.1 V`.
    *(Course source: deck slide 28 — "N = 200, B = 0.25 T, A = 20 cm², 5.0 omgange pr. sekund
    ⇒ ω = 31.4 rad/s ⇒ ε₀ = 3.1 V" — and note 12 eq. (12.9).)*
  * *Turnering hole 11 ("Vindmøllen"), official answer:* `N = 50`, `B = 0.50 T`,
    `A = 0.010 m²`, `ω = 10.5 rad/s` → `ε₀ = 2.625 V`. Enter `f = 10.5/(2π) = 1.6709 Hz`
    and the calculator must return `ε₀ = 2.625 V`.
    *(Source: `allSlides_Lecture_12_turnering_loesninger_pdf.txt`, Hul 11.)*

---

### 7.4 `induced-electric-field` — The induced electric field around a changing field

* **Title:** "Induced electric field around a changing magnetic field"
* **Governing equations**
  $$\oint \vec{E}\cdot d\vec{\ell} = -\frac{d\Phi}{dt},\qquad
  E(r) = \frac{r}{2}\left|\frac{dB}{dt}\right|\ \ (r\le a),\qquad
  E(r) = \frac{a^{2}}{2r}\left|\frac{dB}{dt}\right|\ \ (r>a),\qquad
  |\varepsilon| = 2\pi r E$$
* **Input fields**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `a` | Radius of the region where the field exists | m | 0.050 | 0.001 | 1e-4 … 100 |
  | `r` | Radius of the circular path | m | 0.030 | 0.001 | 1e-4 … 1000 |
  | `dBdt` | Rate of change of B (signed) | T/s | 1.0 | 0.01 | −1e6 … 1e6 |

  (`dBdt` may legitimately be negative or zero, so it is **not** the first field; the first
  field `a` is a length and is probed by the harness.)
* **Solves for:** the induced electric field `E` (V/m) on the circle of radius `r`, the
  induced emf around that circle `|ε|` (V), and which of the two branches applies.
* **Solve algorithm**
  1. Validate `a > 0`, `r > 0`, `dBdt` finite.
  2. If `r <= a`: the enclosed flux is `π r² B`, so `2πr E = π r² |dB/dt|` →
     `E = (r/2)*|dB/dt|`. Branch label: **inside the field region**.
  3. If `r > a`: the enclosed flux is `π a² B`, so `2πr E = π a² |dB/dt|` →
     `E = (a*a/(2*r))*|dB/dt|`. Branch label: **outside the field region**.
  4. `eps = 2*Math.PI*r*E` (magnitude).
  5. Report the sign of the induced emf direction: with `dB/dt > 0` (field growing out of the
     page) the induced current is clockwise; with `dB/dt < 0` it is anticlockwise.
* **Validation rules / errors**
  * `a <= 0` → "The radius of the field region must be positive."
  * `r <= 0` → "The radius of the path must be positive."
  * `dBdt = 0` is **allowed**: `E = 0` and `ε = 0` (a constant field induces nothing).
* **Intermediate steps to display**
  1. `Branch: r (<=) a → <inside/outside> the field region`
  2. `Inside: 2πr E = π r² |dB/dt| ⇒ E = (r/2)|dB/dt| = <E> V/m`
     `Outside: 2πr E = π a² |dB/dt| ⇒ E = (a²/2r)|dB/dt| = <E> V/m`
  3. `EMF around the circle: |ε| = 2πr E = <eps> V`
  4. `Continuity check at r = a: E(a⁻) = E(a⁺) = (a/2)|dB/dt| = <E_at_a> V/m`
  5. `Dimensional check: [E] = kg·m·s⁻³·A⁻¹ = V/m ✓`
* **Method explanation:** "A changing magnetic field creates a *circulating* electric field
  even where there is no wire: the field lines close on themselves. Faraday's law in integral
  form says that the circulation of `E` around any closed loop equals the negative rate of
  change of the enclosed flux. Inside the region the enclosed area grows with `r²` while the
  path length grows only with `r`, so `E ∝ r`; outside, the enclosed area is fixed at `πa²`
  while the path keeps growing, so `E ∝ 1/r`. The two branches agree at `r = a`."
* **Verification:** limiting case `dB/dt → 0` gives `E → 0`; the function `E(r)` is continuous
  at `r = a` and peaks at `r = a` (`E_max = (a/2)|dB/dt|`); for `r > a`, `E` decreases as `1/r`.
* **Worked test cases (course values)**
  * `a = 5.0 cm`, `r = 3.0 cm`, `dB/dt = 1.0 T/s` → `E = 0.015 V/m`, `|ε| ≈ 2.8 mV`.
    *(Course source: note 12 eq. (12.8) and its worked example.)*
  * *Turnering hole 10 ("Ringen"), official answer:* `E = 0.597 V/m` at `r = 0.40 m`
    ⇒ `|dB/dt| = 2E/r = 2.99 T/s`, and since the field into the screen must grow,
    `dB/dt = −2.99 T/s`.
    *(Source: `allSlides_Lecture_12_turnering_loesninger_pdf.txt`, Hul 10.)*

---

### 7.5 `dc-motor-back-emf` — DC motor: back emf, running current and stall current

* **Title:** "DC motor — back emf, running current and stall current"
* **Governing equations**
  $$V = \varepsilon_{\text{mod}} + I R,\qquad \varepsilon_{\text{mod}} = NBA\omega,\qquad
  I = \frac{V - NBA\omega}{R},\qquad I_{\text{stall}} = \frac{V}{R}$$
  $$P_{\text{mech}} = \varepsilon_{\text{mod}} I,\qquad P_{\text{loss}} = I^{2}R,\qquad
  \eta = \frac{P_{\text{mech}}}{VI}$$
* **Input fields**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `V` | Supply voltage | V | 12.0 | 0.1 | 0.1 … 1000 |
  | `R` | Winding resistance | Ω | 1.0 | 0.05 | 1e-3 … 1e6 |
  | `N` | Number of turns | – | 200 | 1 | 1 … 1e6 |
  | `B` | Magnetic flux density | T | 0.25 | 0.01 | 0 … 100 |
  | `A` | Coil area | m² | 2.0e-3 | 1e-4 | 1e-8 … 10 |
  | `omega` | Angular speed of the armature | rad/s | 31.4 | 0.1 | 0 … 1e6 |

* **Solves for:** `ε_mod` (V), the running current `I` (A), the stall current `I_stall` (A),
  `P_mech` (W), `P_loss` (W) and the efficiency `η` (%).
* **Solve algorithm**
  1. Validate `V > 0`, `R > 0`, `N > 0`, `B ≥ 0`, `A > 0`, `omega ≥ 0`.
  2. `eps_mod = N*B*A*omega`.
  3. **Physical-branch check:** if `eps_mod >= V` the motor cannot sustain this speed —
     return `{error: "The back emf (… V) is not smaller than the supply voltage (… V): the
     motor cannot run at this speed."}` (this is the "which root is physical" case: the
     algebraic solution for `I` would be non-positive).
  4. `I = (V - eps_mod)/R`; `I_stall = V/R`.
  5. `P_mech = eps_mod*I`; `P_loss = I*I*R`; `eta = P_mech/(V*I)`.
* **Validation rules / errors**
  * `V <= 0` → "The supply voltage must be positive."
  * `R <= 0` → "The winding resistance must be positive."
  * `N <= 0` → "The number of turns must be at least 1."
  * `B < 0` → "Magnetic flux density must be a non-negative magnitude."
  * `A <= 0` → "The coil area must be positive."
  * `omega < 0` → "The angular speed cannot be negative."
* **Intermediate steps to display**
  1. `Back emf: ε_mod = N B A ω = (<N>)(<B>)(<A>)(<omega>) = <eps_mod> V`
  2. `Running current: I = (V − ε_mod)/R = (<V> − <eps_mod>)/<R> = <I> A`
  3. `Stall current (ω = 0, no back emf): I_stall = V/R = <I_stall> A`
  4. `Mechanical power: P_mech = ε_mod I = <P_mech> W`
  5. `Winding loss: P_loss = I²R = <P_loss> W`
  6. `Check: P_mech + P_loss = V I = <VI> W`
  7. `Efficiency: η = P_mech/(V I) = <eta> %`
* **Method explanation:** "A motor is a generator run backwards. While the armature turns,
  it induces a back emf that opposes the supply. At standstill there is no back emf, so the
  current is at its maximum `V/R` and the winding heats up fastest — this is why a stalled
  drill or a jammed power drill burns out. As the motor reaches speed the back emf rises,
  the current falls and the motor settles at the speed where torque balances the load."
* **Verification:** `P_mech + P_loss == V·I` identically (assert within 1e-9 relative);
  `I` lies between 0 and `I_stall`; `eta ≤ 1`; the limiting case `omega → 0` gives
  `I → I_stall`, `P_mech → 0`, `eta → 0`.
* **Worked test case (constructed from the course's coil data — no official answer exists
  for this combination, so the expected values below are computed, not quoted):**
  `V = 12.0 V`, `R = 1.0 Ω`, `N = 200`, `B = 0.25 T`, `A = 2.0e-3 m²`, `omega = 31.4 rad/s`
  → `ε_mod = 3.14 V`, `I = 8.86 A`, `I_stall = 12.0 A`, `P_mech = 27.8 W`, `P_loss = 78.5 W`,
  `η = 26.17 %` (`26.1 %` if the intermediate powers are rounded to three digits first).
  At `omega = 0` the same motor draws `12.0 A` and dissipates `144 W` with zero mechanical
  output.

---


## 8. Simulation specifications

Three `Phys.canvasStage` simulations. Each one has: a physical description, the governing
equations, the model assumptions, adjustable parameters with ranges, a canvas drawing
(axes, vectors, labels, legend), a graph, the analytic comparison that must be overlaid,
written interpretation, and links to the exercises/exam questions it illustrates.

---

### 8.1 `moving-bar-rails` — A bar dragged across rails: motional emf, braking force, energy balance

* **Purpose:** Answer the lecture's opening question — *why does the handle get heavier when
  the lamp is switched on?* — by letting the student pull a conducting bar along two rails
  in a magnetic field and watching the current, the braking force and the energy split appear
  in real time.
* **Governing equations**
  $$\varepsilon = B\ell v,\qquad I = \frac{B\ell v}{R},\qquad
  F = I\ell B = \frac{B^{2}\ell^{2}v}{R},\qquad
  P_{hand} = Fv = \frac{\varepsilon^{2}}{R} = I^{2}R$$
  $$\Phi(t) = B\,\ell\,x(t),\qquad x(t) = x_0 + vt$$
* **Model assumptions:** rigid bar of fixed length `ℓ` on frictionless rails; uniform static
  `B` filling the region between the rails, perpendicular to the plane; the field of the
  induced current is neglected (it is ~10⁴ times weaker than the external field — the deck
  states this explicitly); the circuit resistance `R` is lumped and constant; the bar is
  pulled at **constant speed** by a spring/hand, so the net force on the bar is zero and the
  hand's pull equals the magnetic braking force; no friction, no self-inductance.
* **Adjustable parameters (ranges)**
  | parameter | symbol | range | default |
  |---|---|---|---|
  | Flux density | `B` | 0 … 2 T | 0.50 T |
  | Bar length | `ℓ` | 0.05 … 2 m | 0.40 m |
  | Speed | `v` | 0 … 10 m/s | 3.0 m/s |
  | Circuit resistance | `R` | 0.01 … 100 Ω | 0.20 Ω |
  | Switch (open / closed) | — | — | closed |
* **Canvas drawing (main stage):** rails drawn horizontally as two lines; the bar as a
  vertical rectangle of length `ℓ` sliding to the right; `B` drawn as a field of crosses
  (into the page) over the rail region; a large `⊗` field marker and a legend entry
  "B into page"; purple arrows along the bar (conventional current upward, per the deck) and
  along the rails; a green arrow labelled `F_mag` pointing **left** on the bar (the braking
  force) and a red arrow labelled `F_hand` pointing **right** on the spring; a numeric
  read-out (`.sim-readout`) with `x`, `Φ`, `ε`, `I`, `F_mag`, `P_hand`, `P_heat`.
* **Graphs (second canvas):** `Φ(t)` (rising straight line), `ε(t)` (flat line `Bℓv`),
  `I(t)` (flat), `F(t)` (flat), and a **bar pair** comparing `P_hand` and `P_heat`
  (two equal bars). Overlay the analytic curves as solid lines.
* **Analytic comparison that must be shown:** the simulation is analytic in this model, so
  the plotted curves and the closed-form expressions must agree to machine precision; the
  overlay is drawn from the closed-form values, and the residual `|P_hand − P_heat|` is
  printed (it must be < 1e-12 W).
* **Interpretation text:** "While the switch is open the bar still has a voltage across its
  ends, but no current flows and the magnetic force is zero — you can pull it freely. Close
  the switch: a current appears, the external field pushes the current-carrying bar
  *backwards* (Lenz's law), and to keep the same speed you must pull harder. The spring
  stretches. The power you deliver, `F·v`, equals the heat `I²R` in the resistor to the last
  digit — the field only steers the energy; it does not create any."
* **Illustrates:** course exercise *Exercise 1(a–e)* of the week-12 sheet (the same
  motional-emf mechanism in a wind-turbine generator), the weekly problem set **Opg. 29.24**
  (`ε = vBL`, `I = BLv/R`, `F = vBL²/R`), *Turnering* hole 8 ("Stangens spænding", `ε = Bℓv`)
  and hole 9 ("Bremsekraften", `F = B²ℓ²v/R`), the note's worked example
  (`ℓ = 0.40 m`, `v = 3.0 m/s`, `B = 0.50 T`, `R = 0.20 Ω` → `ε = 0.60 V`, `I = 3.0 A`,
  `F = 0.60 N`, `P = 1.8 W`), and the **December 2024 exam Q24** (force on a current loop
  used to hold a mass in equilibrium) as the force-on-a-conductor precursor.

---

### 8.2 `rotating-coil-generator` — The hand generator: flux, emf, lamp and reaction torque

* **Purpose:** Reproduce the lecture's central demonstration — the hand crank generator — and
  make the two "learned" claims visible: (i) the emf is a sine whose maximum sits where the
  flux crosses zero, and (ii) the crank gets heavier exactly when the lamp is connected.
* **Governing equations**
  $$\Phi(t) = BA\cos(\omega t),\qquad
  \varepsilon(t) = -N\frac{d\Phi}{dt} = NBA\omega\sin(\omega t),\qquad
  \varepsilon_0 = NBA\omega$$
  $$I(t) = \frac{\varepsilon(t)}{R_0},\qquad
  \tau_z(t) = \mu\times B,\quad \mu = NIA\ \Rightarrow\
  \tau_z(t) = \frac{N^{2}B^{2}A^{2}\omega}{R_0}\sin^{2}(\omega t)$$
* **Model assumptions:** a rigid rectangular coil of area `A` and `N` turns rotates about a
  horizontal axis in a *uniform, static* `B`; one pole pair, so the emf frequency equals the
  rotation frequency; the coil's own field and its self-inductance are neglected; the lamp is
  modelled as a pure resistance `R_0` (no filament temperature dependence); the moment of
  inertia is large enough that the reaction torque does not visibly slow the rotation (the
  crank is turned at constant `ω`).
* **Adjustable parameters (ranges)**
  | parameter | symbol | range | default |
  |---|---|---|---|
  | Turns | `N` | 1 … 5000 | 200 |
  | Flux density | `B` | 0 … 2 T | 0.25 T |
  | Coil area | `A` | 1e-4 … 1e-1 m² | 2.0e-3 m² (20 cm²) |
  | Rotation frequency | `f` | 0.1 … 20 Hz | 5.0 Hz |
  | Load resistance | `R₀` | 0.1 … 1000 Ω | 20 Ω |
  | Lamp connected? | — | on / off | on |
* **Canvas drawing (main stage):** the coil seen along its axis (as in the note's figure
  12.4) with the two long sides drawn as small circles at the left and right of the axis;
  the normal `n` drawn as a dashed arrow through the coil, rotating with it; the `B` arrow
  drawn as a straight arrow (out of / into the page is shown with `⊙`/`⊗` in a second
  view); purple current arrows on the two long sides that **swap every half turn** (the
  commutator action for a DC machine, the generator action for an AC one); black force
  arrows on the two long sides when the lamp is connected; a crank icon whose colour
  changes from "free" to "heavy"; read-out of `θ`, `Φ`, `ε`, `I`, `τ`, `ω`.
* **Graphs (second canvas):** `Φ(t)` (cosine) and `ε(t)` (sine) on **one** set of axes with a
  legend, plus `|τ_z(t)|` (a `sin²` curve with double frequency) on a second pair of axes.
  The maximum of `ε` must be marked on the flux curve at the zero crossing.
* **Analytic comparison that must be shown:** the drawn `Φ` and `ε` are the closed-form
  cosines and sines; the graph must additionally draw the **numerical derivative**
  `−N dΦ/dt` computed from the plotted flux samples, so the student sees that the graph of
  the emf is the negative slope of the flux graph and that the two agree.
* **Interpretation text:** "The emf is zero at the top of the flux curve and largest where
  the flux passes through zero — the voltage follows the *slope* of the flux, not its value.
  With the lamp disconnected there is a voltage but no current and therefore no force and
  no torque: the crank turns freely. Connect the lamp and a current flows in the two long
  sides; the external field pushes those sides in opposite directions, but because they sit
  on opposite sides of the axis the pair makes a torque that always opposes the rotation.
  That is the 'heavier' feeling. If you let go of the crank while the lamp burns, the
  energy comes out of the rotating coil instead."
* **Illustrates:** course exercise *Exercise 1(a–e)* of the week-12 sheet (flux and emf of a
  rotating solenoid, torque, and the gearbox discussion), *Exercise 3(b, c)* of the same
  sheet (commutator and torque ripple), *Turnering* hole 11 ("Vindmøllen", `ε₀ = NBAω`),
  the note's worked example (2 turns/s, 3.0 W lamp, `W = 1.5 J` per revolution), and the
  lecture deck's hand-generator example (`N = 200`, `B = 0.25 T`, `A = 20 cm²`,
  `f = 5.0 Hz` → `ε₀ = 3.1 V`).

---

### 8.3 `eddy-current-braking` — Eddy currents: the magnet in the copper tube, the metal detector and the cryostat

* **Purpose:** Show the second way of changing the flux — change `B` instead of the area or
  the angle — and connect it to three real devices the course mentions: the magnet falling
  slowly through a copper tube, the metal detector at an airport, and the cryostat whose
  copper holder heats up when the field is swept.
* **Governing equations**
  $$\varepsilon = -\frac{d\Phi}{dt},\qquad
  I = \frac{\varepsilon}{R},\qquad P = \frac{\varepsilon^{2}}{R}$$
  $$\oint\vec{E}\cdot d\vec{\ell} = -\frac{d\Phi}{dt},\qquad
  E(r) = \frac{r}{2}\left|\frac{dB}{dt}\right|\ (r\le a),\quad
  E(r) = \frac{a^{2}}{2r}\left|\frac{dB}{dt}\right|\ (r>a)$$
  $$F_{\text{brake}} \propto v,\qquad F_{\text{brake}} = mg \ \Rightarrow\ \text{terminal speed}$$
* **Model assumptions:** the copper tube is modelled as a stack of independent thin rings
  (the note's model); the eddy-current braking force is proportional to the magnet's speed
  with a constant of proportionality that is *not* derived analytically; self-inductance is
  neglected; the plastic tube has infinite resistance (no eddy currents); the cryostat
  calculation uses a single copper ring of radius `a` with a lumped resistance `R`.
* **Adjustable parameters (ranges)**
  | parameter | symbol | range | default |
  |---|---|---|---|
  | Magnet drop height (tube length) | `h` | 0.5 … 5 m | 1.7 m |
  | Eddy-force constant | `k` | 0 … 20 kg/s | 3.0 kg/s |
  | Sweep rate of `B` | `dB/dt` | −20 … 20 T/s | 1.0 T/s |
  | Field-region radius | `a` | 0.005 … 0.5 m | 0.05 m |
  | Ring resistance | `R` | 1e-7 … 1e2 Ω | 1.0e-6 Ω |
  | Ring radius (cryostat) | `a_ring` | 0.005 … 0.1 m | 0.015 m |
* **Canvas drawing:** left half — the vertical copper tube seen from the side with the magnet
  inside, plus the plastic tube beside it for comparison; purple circular arrows in the tube
  wall drawn at the height of the magnet (and reversed above it), a red arrow on the magnet
  pointing up labelled `F_brake`; a height ruler with the falling magnet's position; a
  speed read-out. Right half — the top view of the field region: a circle of radius `a` filled
  with crosses (or dots) for `B`, concentric arrows showing the circulating induced `E`
  (tangential), and a graph of `E` against `r` showing the linear rise inside and the `1/r`
  decay outside, with the two branches meeting at `r = a`.
* **Graphs:** `v(t)` for the magnet in the copper tube (free fall decelerating into a
  constant terminal speed) versus the plastic tube (parabola); and `E(r)` as described.
* **Analytic comparison that must be shown:** the `E(r)` curve must be plotted together with
  the two analytic branches `(r/2)|dB/dt|` and `(a²/2r)|dB/dt|` and the numerical
  line-integral estimate `E ≈ 2πr·E / 2πr` must agree with them. For the tube, the free-fall
  reference `v = gt` (with `g = 9.81 m/s²`) must be drawn for the plastic tube.
* **Interpretation text:** "Copper is not magnetic, yet the magnet falls slowly through it.
  The reason is that the falling magnet changes the flux through each ring of the tube wall,
  so a current circulates in the wall; that current makes its own magnetic field, which by
  Lenz's law pushes the magnet up below it and pulls it up above it. Both forces point up.
  The faster the magnet moves, the larger `dΦ/dt` and the larger the current, so the braking
  force grows with speed — until it equals the weight and the magnet settles at a constant
  terminal speed. Swap the copper for plastic and the eddy currents vanish. The same
  mechanism heats the copper holder of a cryostat: sweeping the field at 1.0 T/min through a
  1.5 cm ring of 1.0 µΩ gives 140 µW of heat, ten times the 12 µW the refrigerator can remove."
* **Illustrates:** the lecture deck's cryostat example (a = 1.5 cm, R = 1.0 µΩ,
  `dB/dt` = 1.0 T/min → `ε = 1.2·10⁻⁵ V`, `I = 12 A`, `P = 140 µW`; halving the sweep rate
  gives a quarter of the heat, so the maximum is 0.3 T/min and 12 T takes 40 min),
  *Turnering* hole 10 ("Ringen", `E = (r/2)|dB/dt|`), the weekly problem set **Opg. 29.36**
  (induced field of a solenoid, `E = (1/2) r μ₀ n dI/dt`), the deck's "induction is
  everywhere" list (train brake, bicycle light, wireless charging, metal detector,
  cryostat), and the **June 2025 exam Q24** (a conducting ring in a time-varying field:
  reading a current-vs-time graph).

---


## 9. Exercise index

### 9.1 Table of every course exercise for this topic

ID prefixes: **GM-** = week-12 exercise sheet (*Electromagnetism for a sustainable future*,
`fallContent_Exercises_EM_week6_pdf.txt` + `_w_solutions_pdf.txt`); **OPS-** = handwritten
weekly problem set (`project/extracted/text/opgave-transcripts/`); **TRN-** = the course
competition *Turneringen: Elektrisk minigolf* (official answers in
`allSlides_Lecture_12_turnering_loesninger_pdf.txt`); **LD-** = worked example in the week-12
lecture deck (`allSlides_Lecture_12_part1_pdf.txt`); **EX-** = examination paper.

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| GM-1a | Flux through a rotating solenoid as a function of the rotation angle | rotating coil | `Φ = BA cos θ` | analytic, geometry | `Φ(θ) = Φ₀ cos θ`, `Φ₀ = πr²B` | `fallContent_Exercises_EM_week6_w_solutions_pdf.txt` |
| GM-1b | Induced emf and load current of a rotating solenoid | Faraday + Ohm | `ε = −N dΦ/dt`, `I = ε/R₀` | differentiate, then Ohm | `ε = πr²Bω sin(ωt)` (N = 1), `I = (Φ₀ω/R₀) sin(ωt)` — sinusoidal AC | same |
| GM-1c | Which design changes raise the emf of a turbine generator | design reasoning | `ε₀ = NBAω` | qualitative + scaling | more turns, stronger/closer magnets, iron core, higher ω, more magnet pairs; NdFeB; ≈1 t of magnetic material per MW | same |
| GM-1d | Torque on the solenoid of a generator, and its direction | torque on a magnetic dipole | `τ = μ × B`, `μ = NIA` | cross product + Lenz | `τ_z = (Φ₀ωπr²/R₀) sin²(ωt)` as printed by the official solution — it is **missing one factor `B`** (see §12.13); the dimensionally correct form is `τ_z = N²B²A²ω sin²(ωt)/R₀`, always anti-clockwise against the rotation | same |
| GM-1e | How to keep the rotation speed constant against a varying reaction torque | torque ripple | `τ_z(t)` from GM-1d | discussion | three coils 60° apart (3-phase AC), a flywheel, or a larger moment of inertia | same |
| GM-1f | Show the emf, current and torque are unchanged if the *magnets* rotate instead of the solenoid | relative motion | Faraday + torque | re-derive with the same method | identical emf, current and torque; rotating magnets need no slip rings and are easier to spin | same |
| GM-2a | Order of magnitude of the emf of a magnet bicycle light | changing `B` through a coil | `ε = N·ΔΦ/Δt`, `ε_MAX = π d_S² N B v/(4 d_M)`, `B(z)` of a magnetised cylinder | insert, differentiate, estimate | `B(z) = 0.22 T`, `ε_MAX = 8.7 V`; at `v = 9 km/h` the emf drops to 4.35 V; at `z = 5 mm`, `ε ≈ 4.2 V`; N–S–N magnets double the flux change | same |
| GM-2b | Minimum copper-wire diameter so that two series LEDs light | circuit design | `V = ε − I R`, `R = ρL/A` | design inequality | `R_max = (8.7 − 5.0)/0.02 = 185 Ω`, `d_Cu,min = 60 µm` | same |
| GM-3a | Force on each wire section of a DC-motor loop and the resulting rotation | `dF = I dℓ × B` | `F = IℓB` | right-hand rule per segment | forces on the two long sides point up and down, on the short sides `dF = 0`; the loop turns clockwise | same |
| GM-3b | Why the DC motor needs a commutator | commutator | `F = IℓB`, `τ = μ × B` | conceptual + right-hand rule | the current must be reversed once the loop has turned more than 90°, otherwise the torque reverses and the loop swings instead of rotating | same |
| GM-3c | Torque ripple in a single-coil DC motor, and how to reduce it | torque ripple | `τ = NIA B sin θ` | analyse `sin θ` over a turn | torque is largest at the start position and smallest (zero) at 90°; fix with several coils at different angles and a split commutator, or more turns / more current | same |
| GM-3d | Two other ways to build a motor from current and magnets | torque principle | `τ = m × B` | design reasoning | (i) a permanent magnet in the field of a solenoid; (ii) stator and rotor solenoids whose currents are varied so they attract and repel in turn | same |
| GM-3e | The "ideal Ørsted motor" and the practical multi-solenoid motor | torque principle | `τ = m × B` | design reasoning | permanent magnet + stator coils, currents varied to keep it turning ⇒ an **AC** motor; used for precise positioning, e.g. in industrial robots (stepper motors) | same |
| GM-3f | Principle of the induction motor used in electric vehicles | induction + torque | `ε = −dΦ/dt`, `τ = μ × B` | conceptual | three phase-shifted stator currents create a rotating field; it induces current in the rotor's squirrel cage; the field then exerts a torque on that current and turns the rotor | same |
| OPS-29.2 | Flux through a coil and average induced emf when the field switches off (statement reconstructed) | flux + Faraday | `Φ = BA cos θ`, `ε_avg = N ΔΦ/Δt` | insert, average | `Φ = 7.2·10⁻⁸ Wb`, `\\lvert ε_avg\\rvert = 3.6·10⁻⁴ V = 0.36 mV` | `opgave-transcripts/20261118__Opgaver_fra_forelsningen-2.md` |
| OPS-29.24 | Motional emf, current and magnetic force for a bar moving across a field region (statement reconstructed) | motional emf | `ε = vBL`, `I = BLv/R`, `F = vBL²/R` | insert, differentiate the flux | sheet gives `F = 6.48·10⁻³ N` — **the sheet is internally inconsistent** (the written numbers give `2.7·10⁻³ N`); see §12 | `opgave-transcripts/20261126__Opgaver_fra_forelsningen-1.md` |
| OPS-29.36 | Induced electric field inside a solenoid whose current changes (statement reconstructed) | induced `E` | `∮E·dl = −dΦ/dt`, `B = μ₀ n I` | symmetry + line integral | `E = (1/2) r μ₀ n dI/dt = 1.02·10⁻⁴ V/m` | `opgave-transcripts/20261126__Opgaver_fra_forelsningen-2.md` |
| TRN-7 | Minigolf hole 7 "Faradays spole" | Faraday | `ε = −N dΦ/dt`, `Φ = BA` | rearrange for `dB/dt` | `dB/dt = ε/(NA) = 0.250 T/s`, and since the field into the screen must grow, `dB/dt = −0.250 T/s` | `allSlides_Lecture_12_turnering_loesninger_pdf.txt` |
| TRN-8 | Minigolf hole 8 "Stangens spænding" | motional emf | `ε = Bℓv` | rearrange for `B` | `B = ε/(ℓv) = 0.050 T = 50 mT` | same |
| TRN-9 | Minigolf hole 9 "Bremsekraften" | braking force | `F = B²ℓ²v/R` | rearrange for `R` | `R = B²ℓ²v/F = 1.00 Ω` (smaller `R` ⇒ bigger current ⇒ bigger braking force) | same |
| TRN-10 | Minigolf hole 10 "Ringen" | induced `E` | `E = (r/2)\lvert dB/dt \rvert` | rearrange for `dB/dt` | `\\lvert dB/dt\\rvert = 2E/r = 2.99 T/s`; field into the screen must grow ⇒ `dB/dt = −2.99 T/s` | same |
| TRN-11 | Minigolf hole 11 "Vindmøllen" | generator amplitude | `ε₀ = NBAω` | rearrange for `ω` | `ω = ε₀/(NBA) = 10.5 rad/s`; twice the speed ⇒ twice the voltage | same |
| LD-A | Metal bar on rails: emf, current, braking force and power | motional emf + energy | `ε = Bℓv`, `I = ε/R`, `F = IℓB`, `P = Fv = ε²/R` | insert | `ε = 0.60 V`, `I = 3.0 A`, `F = 0.60 N`, `P = 1.8 W` | `allSlides_Lecture_12_part1_pdf.txt` slide 9/12/15 |
| LD-B | A changing field heats a copper ring in a cryostat | `P = ε²/R` | `ε = A dB/dt`, `I = ε/R` | insert | `ε = 1.2·10⁻⁵ V`, `I = 12 A`, `P = 140 µW` vs a 12 µW cooling power; halve the rate ⇒ quarter the heat ⇒ ≤ 0.3 T/min, 12 T in 40 min | same, slides 23-24 |
| LD-C | Hand generator emf amplitude | generator | `ε₀ = NBAω` | insert | `ε₀ = 3.1 V` at 5.0 rev/s; half speed ⇒ half amplitude and half as many peaks | same, slide 28 |
| LD-D | Magnet dropped through a copper tube versus a plastic tube | eddy currents | `ε = −dΦ/dt`, `F ∝ v` | qualitative + terminal speed | in copper the magnet falls at a constant speed, 1.7 m in 22.9 s (free fall would take 0.59 s for g = 9.81 m/s²) | same, slides 17-22 |
| LD-E | Extra work per revolution of the crank when the lamp burns | energy | `W = P Δt` | insert | `W = (3.0 W)(0.50 s) = 1.5 J` per revolution | same, slide 33; note 12 |
| LD-F | Carnot-style poll: what fraction of your work can become electrical energy? | energy accounting | `P = Fv = ε²/R` | concept | **100 %** — Carnot limits heat→work, not work→electricity | same, slides 13/15 |
| EX-2024-12-Q25 | Electron spiralling in a time-varying magnetic field | Faraday + Lorentz | `F = qv × B` | qualitative + right-hand rule | official answers **D, G** (field into the screen, magnitude increasing) | `..._202412_Exam_pdf.txt`, `..._202412_Answers_pdf.txt` |
| EX-2024-12-Q26 | Current in a circular loop in a time-varying field at three marked times | Lenz | `ε = −N dΦ/dt` | read the `B(t)` graph, use Lenz | official answers **C, E, G** (zero at A, anticlockwise at B, clockwise at C) | same |
| EX-2025-06-Q24 | Direction and trend of `B` from a measured current-vs-time graph in a ring | Lenz | `ε = −dΦ/dt` | read the graph | official answers **B, E, H** (field into the plane at the end, into the plane at the current minimum, field strength decreasing at the minimum) | `..._202506_Exam_Copy_pdf.txt`, `..._202506_Answers_pdf.txt` |
| EX-2025-06-Q25 | A current-carrying rectangle falling in an inhomogeneous vertical field | Faraday + magnetic force | `ε = −dΦ/dt`, `F = IℓB` | qualitative | official answers **B, D** (acceleration smaller than `g`; induction makes the current increase as the loop starts to fall) | same |

### 9.2 Worked solution guides

---

#### BASIC — Moving bar, unknown field: TRN-8 / LD-A

*Recognise it:* a conductor of known length moves with known speed across a field of unknown
strength and a voltage is measured across its ends.

*Method:* `ε = Bℓv` (note 12 eq. (12.3)). Solve for the unknown, don't blind-substitute.

*Steps*
1. Write the master equation: `ε = Bℓv`, where `B` is the flux density, `ℓ` the active
   length and `v` the speed; all three are mutually perpendicular in this geometry.
2. Divide both sides by `ℓv`: `B = ε/(ℓv)`.
3. Insert the minigolf values `ε = 0.020 V`, `ℓ = 0.40 m`, `v = 1.00 m/s`:
   `B = 0.020 V / ((0.40 m)(1.00 m/s)) = 0.050 V·s·m⁻² = 0.050 T`.

*Result:* `B = 50 mT` — the official TRN-8 answer.

*Verification:* dimensional check `[ε/(ℓv)] = kg·m²·s⁻³·A⁻¹ /(m·m·s⁻¹) = kg·s⁻²·A⁻¹ = T` ✓.
Limiting case: `v → 0` ⇒ `B` would have to be infinite to produce the same `ε` — correct,
because a stationary bar has no motional emf. Cross-check with the lecture example
(LD-A): `ε = (0.50 T)(0.40 m)(3.0 m/s) = 0.60 V` ✓.

*Common mistakes:* treating `ε` as a force (it is volts, not newtons); forgetting that the
field, the bar and the velocity must be pairwise perpendicular — only the perpendicular
components count, so a bar moving along its own length gives `ε = 0`.

*Exam link:* the same equation is the whole of TRN-8 and of the first half of the
December 2024 examination's force-on-a-conductor questions.

---

#### STANDARD — Flux and average emf of a coil: OPS-29.2

*Recognise it:* a coil of known area sits in a magnetic field; the field is switched or
rotated to a new orientation; find the flux and the average induced voltage over a known
time interval.

*Method:* `Φ = BA cos θ`; average emf `|ε_avg| = N|ΔΦ/Δt|`.

*Steps*
1. The field is perpendicular to the coil at the start (`θ = 0`), so
   `Φ_i = B·A·cos 0° = (6·10⁻⁵ T)(12·10⁻⁴ m²) = 7.2·10⁻⁸ Wb`.
2. After the half turn the field is parallel to the coil (`θ = 90°`), so
   `Φ_f = B·A·cos 90° = 0`.
3. Average emf over `Δt = 0.04 s` with `N = 200` turns:
   `|ε_avg| = N|Φ_f − Φ_i|/Δt = 200·(7.2·10⁻⁸ − 0)/(0.04 s) = 3.6·10⁻⁴ V`.

*Result:* `Φ = 7.2·10⁻⁸ Wb`, `|ε_avg| = 3.6·10⁻⁴ V = 0.36 mV` — the sheet's own answers.

*Verification:* `1 Wb = 1 T·m²` ✓; `1 Wb/s = 1 V` ✓ (the note says explicitly that one
weber per second is one volt).

*Common mistakes:* forgetting the factor `N` (the sheet's flux is *per turn*); using the
final flux instead of the *change* in flux; mixing up `Φ = BA` with `Φ = BA cos θ` when the
field is not perpendicular.

*Source:* `opgave-transcripts/20261118__Opgaver_fra_forelsningen-2.md` — a **weekly problem
set** sheet, and the problem statement is **reconstructed** from the working.

---

#### STANDARD — Generator amplitude and speed: TRN-11 / GM-1a, GM-1b

*Recognise it:* a coil of `N` turns and area `A` rotates with angular speed `ω` in a uniform
field `B`; find the emf amplitude, or find the speed needed for a given amplitude.

*Method:* `Φ(t) = BA cos(ωt)` → `ε = −N dΦ/dt = NBAω sin(ωt)` → `ε₀ = NBAω`.

*Steps*
1. At `t = 0` the coil normal is parallel to `B`, so `Φ(0) = BA = Φ₀`; after a half turn the
   normal is antiparallel and `Φ = −Φ₀`. Hence `Φ(θ) = Φ₀ cos θ`, with `θ = ωt`.
2. Differentiate: `dΦ/dt = −BAω sin(ωt)`.
3. Faraday: `ε = −N dΦ/dt = +NBAω sin(ωt)` — the two minus signs cancel, so the emf is a
   **sine** whose amplitude is `ε₀ = NBAω`.
4. TRN-11 asks for `ω` given `ε₀ = 2.625 V`, `N = 50`, `B = 0.50 T`, `A = 0.010 m²`:
   `ω = ε₀/(NBA) = 2.625/(50·0.50·0.010) = 10.5 rad/s`.

*Result:* `ω = 10.5 rad/s` — the official TRN-11 answer; `ε₀ = 2.625 V`.

*Verification:* at `ωt = 0` (flux maximum) the emf is zero; at `ωt = π/2` (flux zero) the
emf is maximal — the voltage follows the *slope* of the flux, not its value. Units:
`[NBAω] = (kg·m²·s⁻²·A⁻¹)(m²)(s⁻¹) = kg·m⁴·s⁻³·A⁻¹ = V` ✓.

*Common mistakes:* writing `ε = NBAω cos(ωt)` (a cosine — wrong phase); forgetting the
factor `N`; assuming the emf frequency is `ω/(2π)` times something else — with one pole
pair the emf frequency equals the rotation frequency.

*Exam link:* GM-1a, GM-1b, TRN-11 and the December 2024 exam's Lenz-type questions.

---

#### HARD — Reaction torque of a generator: GM-1d

*Recognise it:* a rotating solenoid drives a current through a load; find the torque the
magnetic field exerts on the solenoid and say which way it acts.

*Method:* `τ = μ × B` with `μ = NIA`; direction from Lenz's law plus the right-hand rule.

*Steps*
1. The current is `I(t) = (Φ₀ω/R₀) sin(ωt)` (from GM-1b with `N = 1`), and the flux is
   `Φ(t) = Φ₀ cos(ωt)`, `Φ₀ = BA`.
2. Magnetic moment of the coil: `μ = NIA = I·πr²` (a single loop, `N = 1`).
3. Magnitude of the torque: `|τ| = |μ||B| sin θ`, where `θ` is the angle between the coil
   normal and `B`, i.e. `θ = ωt`. So
   `τ_z(t) = I(t)·πr²·B·sin(ωt) = (Φ₀ωπr²/R₀)·sin²(ωt)`.
4. Substitute `Φ₀ = BA` and `A = πr²`:
   `τ_z(t) = (π²r⁴Bω/R₀) sin²(ωt)`.
5. Direction: with `θ` growing, the flux `Φ = Φ₀cos θ` is positive but *decreasing*, so by
   Lenz the induced current must create a field along `+n`; the induced `μ` is therefore
   along `n`, and `μ × B` points **against** the rotation (anticlockwise for a clockwise
   rotation).

*Result:* `τ_z(t) = (Φ₀ωπr²/R₀) sin²(ωt) = (π²r⁴Bω/R₀) sin²(ωt)`, always opposing the drive
— the official GM-1d answer.

*Verification:* the torque is never negative, so it always brakes; it has **double
frequency** (`sin²`), and its mean value is half the peak. Energy check: the mechanical
power `τ_z ω` equals the electrical power `I²R₀` in the load — the shaft does exactly the
work that the resistor dissipes. Sanity limit: `R₀ → ∞` (open circuit) gives `I → 0` and
`τ → 0`, which is right: with the lamp disconnected the crank is free.

*Common mistakes:* using `τ = μB` instead of `τ = μB sin θ`; forgetting the `sin θ` factor
that comes from the cross product (the official solution calls this out: "the extra factor
`sin(ωt)` comes from the cross-product"); believing the torque reverses every half turn —
it does not, because the current also reverses, so the product stays positive.

*Exam link:* GM-1d/1e/1f, GM-3c (torque ripple), and the December 2024 exam Q24 (force on a
current loop in equilibrium).

---

*Course-consistency note.* The official solution prints
`τ_z = (Φ₀ωπr²/R₀) sin²(ωt) = (π²r⁴Bω/R₀) sin²(ωt)`. That expression is missing one factor of `B`: the note's own recipe (note 9 / textbook eq. 11.22) is `|τ| = N|I|AB|sin θ|`, and with `I = ε/R₀ = NBAω sin(ωt)/R₀` it gives `τ_z = N²B²A²ω sin²(ωt)/R₀`. The printed form is dimensionally a magnetic moment (Wb), not a torque (N·m), and the energy check `τ_z ω = ε I` closes only with the second `B`. Both forms are recorded; the corrected one is used in §4 D5b. See §12.13.

#### HARD — Designing a magnet bicycle light: GM-2a and GM-2b

*Recognise it:* a wheel-mounted permanent magnet passes a fixed solenoid; the emf drives two
LEDs in series; find the emf and the minimum copper wire gauge.

*Method:* treat the magnet as a circular current loop whose on-axis field is
`B(z) = μ₀ M h d_M² / (8[((d_M/2)² + (h/2)² + z²)^{3/2}])`; the field changes linearly
from `B = 0` to `B_max` while the magnet travels its own diameter `d_M`; then Faraday
(divided by the passage time) and Ohm.

*Steps**
1. Passage time: `t_pass = d_M/v`. With `d_M = 1 cm` and `v = 18 km/h = 5.0 m/s`,
   `t_pass = 0.01/5.0 = 2.0·10⁻³ s`.
2. Field at the coil: with `M = 1000 kA/m`, `h = 0.5 cm`, `d_M = 1 cm`, `z = 2.5 mm`, the
   official solution obtains `B = 0.22 T`.
3. Flux change per turn: `ΔΦ = A·B` with `A = πd_S²/4 = π(10⁻² m)²/4 = 7.85·10⁻⁵ m²`.
4. Peak emf: `ε_MAX = N|ΔΦ|/t_pass = (πd_S² N B v)/(4 d_M)`
   `= (π·(10⁻²)²·1000·0.22·5.0)/(4·10⁻²) = 8.7 V`.
5. Two LEDs in series drop `2 × 2.5 V = 5.0 V`, so at most `8.7 − 5.0 = 3.7 V` may be
   dropped in the winding. To push the required `20 mA` through it, the winding resistance
   must satisfy `R ≤ 3.7 V/0.02 A = 185 Ω`.
6. Wire length `L ≈ N·π·d_S = 1000·π·0.01 = 31.4 m`; copper resistivity
   `ρ = 1.68·10⁻⁸ Ω·m`; `R = ρL/A_wire = ρL/(πd_Cu²/4)`.
   Solving for `d_Cu`: `d_Cu = sqrt(4ρL/(πR)) = sqrt(4·1.68·10⁻⁸·31.4/(π·185))
   = 6.0·10⁻⁵ m = 60 µm`.

*Result:* `B = 0.22 T`, `ε_MAX = 8.7 V`, `R_max = 185 Ω`, `d_Cu,min = 60 µm` — the official
GM-2a and GM-2b answers.

*Verification:* check the emf independently: `ε_MAX = N·A·B/t_pass = 1000·7.85·10⁻⁵·0.22/(2.0·10⁻³) = 8.64 V` ✓ (rounding to 8.7 V). Dimensional check on the wire: `[sqrt(ρL/R)] = sqrt((Ω·m·m)/Ω) = m` ✓. Limiting case: `z → 0` (magnet touching the coil) maximises `B` and hence `ε`; `z = 5 mm` roughly halves `ε` to ≈ 4.2 V, the official sheet's figure.

*Common mistakes:* forgetting that the two LEDs are **in series** (the drop is 5.0 V, not
2.5 V); using the *field* instead of the *flux change* (the field is zero at the start and
end of the passage, so it is the maximum rate of change that matters); forgetting that `ε`
scales **linearly** with `v` — riding at 9 km/h halves the voltage, which is why the
official solution recommends doubling `N` rather than riding faster.

*Exam link:* GM-2a/2b; the deck's "induction is everywhere" slide (bicycle light as the
example of changing `B`); the weekly problem set OPS-29.24 (same `ε = vBL` mechanism for a
moving conductor instead of a changing field).

---


## 10. Notebook plan

**Directory:** `project/notebooks/Electromagnetism/`
**Primary notebook (mandatory name):** `generators-motors_main.ipynb`
**Optional second notebook:** `generators-motors_exercises.ipynb` (the worked course exercises
from §9.2; the website links to it as "Worked solutions").

**What can be reused.** `project/docs/topic-sources.json` lists `"notebooks": []` for this
slug — **no existing course notebook covers generators and motors**, and the 44 course
notebooks (listed in `project/extracted/notebooks/_index.json`) contain only kinematics,
forces, gravitation, uncertainty, work-and-energy, simulation and flywheel material. So the
notebook is written from scratch, but two existing notebooks supply the *patterns* that the
course already uses and that students will meet again:

| existing notebook (absolute path) | what to reuse |
|---|---|
| `/Users/ayushman/02-Resources/Physics/Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` (dump: `project/extracted/notebooks/Notebooks_physics_toolkit_kinematics_forces_uncertainty_ipynb.txt`) | the uncertainty-propagation helper pattern (independent input uncertainties combined in quadrature) and the standard matplotlib house style used in the course's notebooks |
| `/Users/ayushman/02-Resources/Physics/content/Sustainability_flywheels.ipynb` (dump: `project/extracted/notebooks/content_Sustainability_flywheels_ipynb.txt`) | the "green transition" USER INPUTS block + PASS/FAIL self-check layout, which is the same theme as the week-12 sheet (*Electromagnetism for a sustainable future*) |

Do **not** import across notebooks — copy the helper functions into the notebook's own
"Imports and configuration" cell so the file stands alone.

### 10.1 Section-by-section plan for `generators-motors_main.ipynb`

1. **Title + Introduction** (markdown) — what the topic is; learning objectives (compute a
   motional emf, apply Faraday and Lenz, derive the emf of a rotating coil and the reaction
   torque, explain the induced electric field and eddy currents, size a bicycle-light
   winding); key equations; a link to `../../web/topics/generators-motors/index.html`; the
   three real devices (wind turbine, bicycle light, EV motor) that the week-12 sheet uses.
2. **Theory and mathematical background** (markdown) — the eight equations of §3 with their
   validity conditions, plus the derivation sketches of §4 (the flux route to `ε = Bℓv`, the
   torque route to `τ = NIA B sin θ`).
3. **Imports and configuration** (code) — `import numpy as np`, `import matplotlib`,
   `matplotlib.use("Agg")` **before** `import matplotlib.pyplot as plt`, `from scipy import
   integrate`, `import sympy as sp`; constants `g = 9.81`, `mu0 = 4*np.pi*1e-7`,
   `rho_cu = 1.68e-8`; then the helper functions (below).
4. **USER INPUTS** (code) — one clearly delimited block, near the top, in the exact house
   style, e.g.

   ```python
   # ============================================================
   # USER INPUTS  — edit these values and re-run this cell
   # ============================================================
   B_bar   = 0.50      # magnetic flux density          [T]
   l_bar   = 0.40      # length of the moving bar        [m]
   v_bar   = 3.0       # speed of the bar                [m/s]
   R_circ  = 0.20      # resistance of the circuit       [Ohm]
   N_gen   = 200       # turns of the generator coil     [-]
   A_coil  = 2.0e-3    # area of the generator coil      [m^2]
   f_gen   = 5.0       # rotation frequency              [Hz]
   R_load  = 20.0      # load resistance of the coil     [Ohm]
   a_field = 0.050     # radius of the changing field region [m]
   r_path  = 0.030     # radius of the circular path     [m]
   dBdt    = 1.0       # rate of change of B             [T/s]
   t_max   = 2.0       # simulation end                  [s]
   dt      = 0.001     # time step                       [s]
   # ============================================================
   ```

5. **Calculations and solution** (code + markdown) — implement the three "routes" of the
   topic and compare them numerically:
   *Route A (flux route):* build `Phi(t)` for the rotating coil, differentiate it
   numerically (`np.gradient`) and compare with the closed-form `N B A ω sin(ωt)`.
   *Route B (conductor route):* `ε = Bℓv`, `I = ε/R`, `F = IℓB`, `P_hand = Fv`, `P_heat = I²R`
   and the residual.
   *Route C (field route):* `E(r)` on both branches and the line-integral check
   `∮E·dl = −dΦ/dt`.
   Include `sympy` once: differentiate `B*A*cos(omega*t)` symbolically to obtain the emf
   expression, and integrate `E(r)·2πr` to check the emf.
   Handle invalid input with `assert` (e.g. `assert R_circ > 0, "The circuit resistance must be positive."`).
6. **Visualisations** (code) — five figures, each with labelled axes **including units**, a
   legend, grid and `plt.subplots(..., constrained_layout=True)`:
   * F1 *Bar on rails*: `Φ(x)`, `ε`, `I`, `F` versus time (flat lines) plus a paired-bar
     chart of `P_hand` vs `P_heat` with the residual printed.
   * F2 *Generator*: `Φ(t)` (cosine) and `ε(t)` (sine) on twin axes, with the **numerical**
     `−N dΦ/dt` overlaid as a dashed line on the emf curve; the zero crossing of the flux
     marked.
   * F3 *Torque*: `τ_z(t) = τ_max sin²(ωt)` with `τ_max` annotated and the mean value
     `τ_max/2` drawn.
   * F4 *Induced field*: `E(r)` for `r ≤ a` and `r > a` on one axis, marking `r = a`, plus the
     numerical line integral versus the analytic `|ε|`.
   * F5 *Bicycle light / magnet*: `B(z)` and `ε_MAX(v)` (and `ε_MAX(z)`), using the
     on-axis field of a magnetised cylinder.
7. **Interpretation** (markdown) — what the numbers mean; how each parameter changes the
   outcome; the limiting cases (open circuit → no current and no braking force; `ω → 0` →
   no emf; `R → ∞` → no torque; `dB/dt → 0` → no induced field); the physical meaning of
   the `sin²` torque ripple; and the explicit statement that the field does no work, so the
   energy always comes from whoever drives the motion.
8. **Additional experiments** (markdown + code) — variations the reader can try, each with a
   one-line comment saying what to change: (i) sweep `R` and plot `F` and `P` against it;
   (ii) add a second coil 120° away and add the two torques to show the ripple shrinking
   (GM-1e); (iii) add self-inductance to the generator model and show the phase lag;
   (iv) compare the coil's `B(z)`-based emf with the `ε = vBL` result for the same magnet;
   (v) compute the terminal speed of a magnet in a copper tube with `F = kv`.
9. **Exercise applications** (markdown + code) — the representative exercises of §9.2 with
   links back to the website sections and to the calculators
   (`motional-emf-conductor`, `rail-bench-power-balance`, `rotating-coil-generator`,
   `induced-electric-field`, `dc-motor-back-emf`): TRN-8 / LD-A, OPS-29.2, TRN-11 / GM-1a-b,
   GM-1d (torque), GM-2a-b (bicycle light).
10. **Self-check** (code) — the assertions below, each printing `PASS`/`FAIL` and a final
    summary line.

### 10.2 Reusable helper functions (defined in the notebook)

```python
def flux(B, A, theta):                       # B [T], A [m^2], theta [rad] -> Wb
    return B * A * np.cos(theta)

def emf_numerical(Phi, t, N=1):              # -N dPhi/dt from sampled flux -> V
    return -N * np.gradient(Phi, t)

def motional_emf(B, l, v):                   # -> V
    return B * l * v

def brake_force(B, l, v, R):                 # -> N
    return B**2 * l**2 * v / R

def power_balance(B, l, v, R):               # -> dict(P_hand, P_heat, residual)
    eps = motional_emf(B, l, v); I = eps / R
    F = I * l * B
    P_hand, P_heat = F * v, I**2 * R
    return {"eps": eps, "I": I, "F": F, "P_hand": P_hand,
            "P_heat": P_heat, "residual": P_hand - P_heat}

def generator_emf(N, B, A, omega, t):        # -> V
    return N * B * A * omega * np.sin(omega * t)

def generator_torque(N, B, A, omega, R0, t): # -> N*m, always >= 0
    return N**2 * B**2 * A**2 * omega * np.sin(omega * t)**2 / R0

def induced_E(r, a, dBdt):                  # piecewise V/m
    return np.where(r <= a, r / 2 * abs(dBdt), a**2 / (2 * np.maximum(r, 1e-12)) * abs(dBdt))

def magnet_on_axis_field(M, h, d_M, z):     # T, magnetised cylinder on its axis
    return mu0 * M * h * d_M**2 / (8 * ((d_M/2)**2 + (h/2)**2 + z**2)**1.5)

def coil_resistance(d_Cu, d_S, N, rho=1.68e-8):   # Ohm
    return 4 * rho * N * d_S / d_Cu**2

def propagate(u_rel, F):                    # quadrature rule for independent inputs
    return np.sqrt(sum((u_rel * np.gradient(F, 0.01))**2))
```

### 10.3 Self-check assertions and their expected values

| # | assertion | expected value | tolerance |
|---|---|---|---|
| 1 | `motional_emf(0.50, 0.40, 3.0)` | `0.60 V` | `< 1e-12` |
| 2 | `brake_force(0.50, 0.40, 3.0, 0.20)` | `0.60 N` | `< 1e-12` |
| 3 | `power_balance(...)["residual"]` (`P_hand − P_heat`) | `0 W` | `< 1e-12 * max(1, P)` |
| 4 | `max(generator_emf(200, 0.25, 2e-3, 2*pi*5, t))` | `3.1416 V` (course rounds to `3.1 V`) | `< 1e-3` |
| 5 | numerical `−N dΦ/dt` peak vs the closed-form `ε₀` | agree | `< 1 %` |
| 6 | `max(generator_torque(...))` vs `N*B*A*omega*(NBA*omega/R0)*...` computed the other way (`μ×B` route) | agree | `< 1 %` |
| 7 | mean of `τ(t) = τ_max sin²(ωt)` over one period | `τ_max/2` | `< 1e-9` relative |
| 8 | `induced_E(a, a, dBdt)` from the inside branch vs the outside branch | identical | `< 1e-12` |
| 9 | `E(r)*r` for `r > a` | constant | `< 1 %` |
| 10 | `∮E·dl` computed by numerical integration of `E(r)` over the circle vs `\lvert dΦ/dt \rvert` | agree | `< 1 %` |
| 11 | `coil_resistance(d_Cu=60.3e-6, d_S=0.01, N=1000)` | `185 Ω` | `< 0.5 %` |
| 12 | `magnet_on_axis_field(1e6, 0.005, 0.01, 0.0025)` | see §12 caveat (official sheet says `0.22 T`) | flagged, do not assert |
| 13 | `eps_MAX` from the bicycle-light model with `B = 0.22 T` | `8.64 V` (sheet: `8.7 V`) | `< 1 %` of `8.7 V` |
| 14 | rms of `generator_emf` over one period vs `eps0/np.sqrt(2)` | agree | `< 1e-9` relative |
| 15 | terminal speed of the magnet in the copper tube, from `kv = mg` | `v_t = mg/k` | `< 1e-12` |

Assertions 1, 2, 3 and 11 reproduce the course's own numbers; assertion 12 is deliberately
**not** asserted because the printed magnet-field formula could not be evaluated reliably
from the extracted PDF text (see §12).

---

## 11. Examination relevance

### 11.1 Counted papers and questions

I counted **eight** examination papers (plus one exam-training set) from
`project/extracted/text/`:

| paper (file) | date / length | induction-type questions |
|---|---|---|
| `Exams_201705_English_Exam_pdf.txt` | May 2017 | **0** |
| `Exams_201708_English_Exam_pdf.txt` | August 2017 | **0** |
| `Exams_201905_English_Exam_pdf.txt` | May 2019 | **0** |
| `Exams_202005_English_Exam_pdf.txt` | May 2020 | **0** |
| `..._Exam_Physics_PF_Summer_2024_pdf.txt` (+ `Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`) | Summer 2024, 14 questions | **0** |
| `..._202412_Exam_pdf.txt` (+ `..._202412_Answers_pdf.txt`) | Saturday 14 December 2024, 26 questions, 4 h | **2** (Q25, Q26) |
| `..._202506_Exam_Copy_pdf.txt` (+ `..._202506_Answers_pdf.txt`) | Monday 2 June 2025, 25 questions, 4 h | **2** (Q24, Q25) |
| `examTraining_Eksamenstr_ning_Fysik_PG_10060_2025_Copy_pdf.txt` (+ `..._l_sninger_pdf.txt`) | exam training, December 2024, 20 questions | **0** on induction (Q1 is an EV-motor *force* question — Newton's second law with uncertainties, official answer D `20 ± 2 kN`; Q19 is the net force on a square loop in the field of a straight wire and Q20 a chloride ion crossing a 1 T region — both are magnetic-*force* questions, not induction) |

**Total: 4 induction/genuinely-this-topic questions, in 2 of the 8 papers** — the December
2024 paper and the June 2025 paper. In the papers I searched, the magnetic-flux / induction
material appears **only** in the two most recent papers, and then as **two consecutive
questions at the end of the paper** — which suggests induction is the last thing taught
before the exam, and is therefore worth roughly two question-slots.

**Adjacent, same block but not induction** (counted here so the website agent does not
mis-attribute them): December 2024 Q23 (proton velocity filter — `magnetic-fields-forces`),
December 2024 Q24 (square current loop holding a mass in equilibrium in a field —
`magnetic-fields-forces`, but it is the force-on-a-conductor step that the motor story
builds on; official answer **B**, `I = mg/(2Bl)`), June 2025 Q23 (an electron moving parallel to a current-carrying wire — `sources-magnetic-field`; official answer **D**, deflected *towards* the wire).

### 11.2 Recurring question types

1. **Lenz's law from a graph (2 of the 4 counted questions).** The paper shows `B(t)` or
   `I(t)` and asks for the direction of the induced current or the direction/trend of the
   field. December 2024 Q26 (answers **C, E, G**) and June 2025 Q24 (answers **B, E, H**).
   *Method:* (i) find the sign of `dΦ/dt` from the slope of the graph, (ii) decide whether
   the flux is growing or shrinking, (iii) the induced field must oppose that change,
   (iv) right-hand rule to get the current direction, (v) the current is **zero** where the
   flux graph has zero slope.
2. **What changes when the geometry changes (1 of 4).** June 2025 Q25: a current-carrying
   rectangle is released in an inhomogeneous vertical field and the question asks about the
   acceleration and about whether induction makes the current grow or shrink (answers
   **B, D**: acceleration smaller than `g`, induction *increases* the current as the loop
   starts to fall, because the flux through it changes as it moves in the field gradient).
3. **A particle in a time-varying field (1 of 4).** December 2024 Q25: an electron sent
   "up" into a region with a time-varying field of constant direction traces a spiral
   (answers **D, G**: the field is into the screen and its magnitude is increasing with
   time, so the radius of the spiral shrinks).

### 11.3 The traps these questions are built from

* **Flux value vs flux rate.** The emf is `-N dΦ/dt`; students who read the *height* of a
  `Φ(t)` or `B(t)` curve instead of its *slope* get the current direction or magnitude wrong.
  This is the single most frequent error in the two counted papers.
* **Zero current vs zero emf.** At a maximum or a minimum of the current the emf is zero,
  not maximum. December 2024 Q26's correct option "the current is zero at time A" is exactly
  this trap.
* **Direction at a minimum vs at a maximum.** June 2025 Q24 asks for the field direction at
  the *minimum* of the current, which is where `dΦ/dt` is largest, not where the field is
  largest.
* **A constant field induces nothing.** If `dΦ/dt = 0` there is no emf, no current and no
  force, however large `B` is.
* **The field does no work.** A magnetic force is always perpendicular to the velocity of a
  charge, so a generator's energy comes from the mechanical drive; a student who expects
  the magnet or the field to supply the energy will pick the wrong option.

### 11.4 What to revise first

1. `Φ = BA cos θ` — **θ is measured from the surface normal**, not from the plane; `1 Wb =
   1 T·m²`; `1 Wb/s = 1 V`.
2. `ε = −N dΦ/dt` and "emf follows the *slope* of the flux graph"; the minus sign is
   Lenz's law, not a convention to be dropped.
3. Lenz's law as a four-step procedure (direction of external `B` → is the flux growing or
   shrinking? → direction of the induced field → right-hand rule to the current).
4. `ε = Bℓv` (moving conductor) and `F = IℓB` (the reaction force, always opposing the
   motion).
5. `ε₀ = NBAω` for a rotating coil, and the phase fact that the emf is a **sine** whose
   peak sits where the flux crosses zero.
6. `V = ε_mod + IR` for a DC motor, and the consequence that a stalled motor draws
   `V/R`.

### 11.5 The course overview's exam format

From the two paper headers I read directly, and from the exam-training set:

* **Multiple choice**, marked on CampusNet, **all aids allowed except internet access**,
  duration **2-4 hours** (the two most recent papers are 4 hours; the Summer 2024 paper is
  shorter).
* "**Weighting**: the exam will be assessed as a whole" / "the answers will be assessed as
  a whole" — the mark is not a simple sum of per-question scores.
* Some questions have a single correct answer; others require a **combination** of correct
  options, and **partially correct** options contribute positively ("some, not quite
  correct, answer options may increase the score").
* A **"Do not know"** option is present in the exam-training set ("Ved ikke", option J in
  question 1).
* The number of questions varies by paper: **14** (Summer 2024), **25** (June 2025),
  **26** (December 2024), **20** (December 2024 exam-training set).
* **On negative marking there is a conflict in the course's own material.**
  `project/docs/CONVENTIONS.md` §3 states "negative marking ('wrong answers lower the
  assessment', 'Do not know' is neutral)". The two most recent paper headers state the
  opposite: *"Incorrect answers do not count negatively in the assessment"* (December 2024)
  and *"Wrong answers do not count negatively in the assessment"* (June 2025). The exam
  website should quote the **paper header of the paper being sat** rather than the generic
  note. (Flagged again in §12.)

**Design consequence:** because the exam is MC with combined and partially-correct options,
the site must teach *discrimination*, not only recall: the option lists in §5 and §6 are the
highest-value part of this topic's page.

---

## 12. Uncertainties and open questions

1. **Two different week-12 decks exist in the extracted material.** `allSlides_E26_12_generatorer_og_elektromotorer_10060_sbko_pdf.txt` is by **Søren Bang Korsholm**; `allSlides_Lecture_12_part1_pdf.txt` and `allSlides_Lecture_12_turnering_loesninger_pdf.txt` are by **Bjarke S. Jessen**. Both say "Efterår 2026". They cover the **same physics with the same numbering (12.1)–(12.9)** and the same worked numbers, so they are two deliveries (or two revisions) of the same lecture, but the extracted text does not say which is the official E26 lecture and which is a reused earlier version. The Korsholm deck carries two footer dates "02.09.2024" and a slide advertising a *spring* course revision day ("Forårs pensum gennemgang med IDA, D. 28 november"), which suggests it is an earlier version that was re-branded; the Jessen deck's content matches the course note 12 numerically and is the better match for the week-12 exercise sheet. **All numerical content in this brief is taken from the Jessen deck and from note 12**, which agree with each other.
2. **No lecture date is stated.** The Jessen deck says only "Næste gang, 3. december: repetition og eksamenstræning" and "PAUSE – 15 min, til ca. 14:05", so week 12 lies in the week before 3 December 2026. The exact calendar date is **not** in the sources and has not been invented.
3. **The magnet bicycle-light field value (GM-2a) could not be reproduced.** The official solution prints `B(z) = 0.22 T` from the on-axis field of a magnetised cylinder. The bracketed expression survives extraction only as `8[ (5·10⁻³)² + (5·10⁻³)² + (2,5·10⁻³)² ]^{3/2}`-shaped text; evaluating the most literal reconstructions of that bracket with `d_M = 1 cm`, `h = 0.5 cm`, `z = 2.5 mm` gives between ≈ 0.19 T and ≈ 0.34 T depending on how the bracket is read. **The sheet's own numbers are quoted here (`B = 0.22 T`, `ε_MAX = 8.7 V`, `R_max = 185 Ω`, `d_Cu,min = 60 µm`) because the sheet is the authority**, but a reader who re-evaluates the formula from the printed expression may get a different field. The derived `ε = 8.64 V` from `B = 0.22 T` rounds to the printed `8.7 V`, so at least that link is consistent.
4. **OPS-29.24 is internally inconsistent.** The handwritten sheet prints
   `= 3.0 m/s (2.4 T)(0.015 m)² / 0.6 Ω = 6.48·10⁻³ N`, but those written numbers give
   `2.7·10⁻³ N`. The sheet's value is quoted as-is in §9 and the discrepancy is flagged here
   (this is the flag recorded in `project/docs/opgave-transcription-notes.md` for 20261126).
   The likely misread quantity is the length (possibly `0.045 m`), but that was **not**
   substituted.
5. **OPS-29.2, OPS-29.24 and OPS-29.36 are solution-only sheets.** Their "Given/Find"
   lines were reconstructed from the working, so they are marked *weekly problem set
   (statement reconstructed)*. OPS-29.36 additionally uses capital `R` for the solenoid
   radius in the prose and lowercase `r` in the working, and the value `36` for `dI/dt`
   carries no explicit unit on the sheet.
6. **The week-12 exercise sheet's file name does not announce itself.**
   `fallContent_Exercises_EM_week6_pdf.txt` ("Electromagnetism for a sustainable future")
   is identified as the week-12 sheet because its three exercises match the three "Hjælp til
   ugens opgaver" sections of note 12 one-for-one (wind turbine generator, magnet bicycle
   light, DC motor). The mapping "autumn EM week 6 ↔ course week 12" is an inference, not a
   statement found in the sources.
7. **Photographs in the sheet and the note were not inspected.** The hand-generator photo,
   the dismantled bicycle-light photos, the wind-turbine generator photographs and the
   "Reelight" product shots are images; no description of them has been invented here.
   Figures that carry physics meaning (the coil cross-sections, the current-carrying
   rectangles, the `B(t)` and `I(t)` graphs of the two exam questions) were described in
   words where the text allowed it and otherwise flagged.
8. **The December 2024 Q24 / June 2025 Q24 figures are not available.** Both questions turn
   on a graph or a field map that exists only as an image in the paper. My descriptions of
   those questions in §5 and §9 are reconstructed from the **option wording and the official
   answer letters**, not from the figures. A website agent reproducing them must obtain the
   figures from the paper PDF (or redraw equivalent ones and say so).
9. **Older papers: "no induction questions" is a text-search result.** The conclusion for
   the 2017 May, 2017 August, 2019 May, 2020 May and Summer 2024 papers rests on grepping
   their extracted text for *magnet, loop, coil, flux, Faraday, induction, emf, generator,
   motor*. The papers are scans, so a purely graphical question with no keyword in the text
   could in principle have been missed — although all these papers' text extracts are
   complete enough to show their question structure.
10. **The Vevox poll results are not in the extraction.** The lecture deck's polls show
    placeholders (`##.##%`) in the text, so the class's actual answers are unknown. The
    deck's own answer to the Carnot poll (100 % of the hand's work can become electrical
    energy) is stated in §9 as LD-F.
11. **Negative marking: the course's shared conventions file contradicts the two most recent
    paper headers** (see §11.5). The paper header should win; this brief does not resolve
    which documents the course intends the website to follow.
12. **The note's equation (12.5) and the torque formula belong partly to neighbouring
    topics.** `F = IℓB` is `magnetic-fields-forces` material (note 9), `τ = μ × B` is
    note 9 / formula booklet p. 54, and `∮E·dl = −dΦ/dt` is Week-11 (`electromagnetic-
    induction`) material. They are used here as **bridge** concepts and are marked as such.
13. **The official GM-1d torque formula is missing a factor `B`.** The official solution prints
    `τ_z = (Φ₀ωπr²/R₀) sin²(ωt) = (π²r⁴Bω/R₀) sin²(ωt)`. The note's own recipe (note 9 / textbook
    eq. 11.22) is `|τ| = N|I|AB|sin θ|`, and with `I = ε/R₀ = NBAω sin(ωt)/R₀` that gives `τ_z =
    N²B²A²ω sin²(ωt)/R₀` — one factor of `B` more. The printed expression is dimensionally a
    magnetic moment (Wb), not a torque (N·m), and the energy check `τ_z ω = ε I` closes only with
    the second `B`, so the omission is a typo in the printed solution rather than different
    physics. The note also states that the exercise solenoid has a single turn, so the general
    `N`-turn form reduces to `N = 1`. **Both forms are printed in §4 D5b and §9; the corrected one
    is used for the physics.**
14. **The copper-tube terminal speed.** The deck states the magnet falls 1.7 m in 22.9 s
    (mean speed ≈ 0.074 m/s) after a transient, and that the braking force is proportional
    to speed. The proportionality constant is **not** given, so the terminal speed cannot
    be computed from the sources — only quoted.
15. **Not verified against a rendered figure:** the orientation conventions in the note's
    figures 12.1-12.4 (which side of the axis the "long sides" of the coil sit on, the sign
    of the drawn normal in parts A and B) were taken from the figure captions in the HTML
    note, which are explicit, rather than from the images themselves.
