# Rotation, Torque and Angular Momentum - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `rotation` |
| **Title** | Rotation, Torque and Angular Momentum |
| **Notebook directory** | `project/notebooks/Rotation/` (primary file must be `rotation_main.ipynb`) |
| **Website directory** | `project/web/topics/rotation/` |
| **Priority** | HIGH (Mechanics block) |
| **Lectures** | Lecture 11 *Rotation 1* — 22 April 2026, DTU Fysik, Chapter 10 "Rotation og inertimoment"; lecturer **Anders Henry Nielsen**, Seniorforsker, DTU Fysik (Danish deck `Forelæsning 11 Rotation og inertimomenter`; also `Lecture 11 Rotation 1 - with notes2026.pdf` by **Alexander Bagger**, Lektor, DTU Fysik). Lecture 12 *Rotation 2* — 29 April 2026, Chapter 11 "Kraftmoment og impulsmoment"; lecture deck `Efter_Rotation2_10060_F12.pdf` (A/V lecture, includes the **delprøve on Wednesday 3 June 2026**); English decks `Lecture 12 Rotation 2 - with notes` (Alexander Bagger) and `Forelæsning 12 Rotation og inertimomenter 2` (Anders Henry Nielsen). A cross-department version of Lecture 1 of the topic (`content/Rotation/Lecture on Rotation.pdf`) was given **21 April 2026** by **Luise Theil Kuhn** (DTU Energy), **Mayank Jain** (DTU Physics) and **Juan Maria Garcia Lastra** (DTU Energy), and `content/Rotation/Lecture on Dynamics of Rotation.pdf` is the companion. |
| **Textbook chapters** | *Fundamentals of Physics* (Halliday/Resnick/Walker) — **Chapter 10** (Fixed-axis rotation: moment of inertia, torque) and **Chapter 11** (Angular momentum). The course exercise sheets are literally titled "Problems in chapter 10" and "Problems in chapter 11". The `Efter_10060_Rotation1_F11.pdf` deck lists *University Physics* Vol. 1 as the course text. |
| **Formula-booklet chapter** | `Notebooks/FormulaBooklet.pdf` — **Chapter 7 "Fixed-axis rotation"** (with §7.1 "Moment of inertia for various shapes" and §7.2 "Torque") and **Chapter 8 "Angular momentum"** (rolling-without-slipping conditions, `L = r × p`, `L = Iω`, gyroscope precession). |
| **Block** | Mechanics (spring half 2026, weeks 11–12) |
| **Prerequisites** | `kinematics-1d`, `kinematics-2d` (vectors, polar coordinates, ω and α, circular motion), `forces` (Newton's laws, free-body diagrams, friction, centre of mass), `work-and-energy` (work-energy theorem, conservative forces, potential energy), `energy-conservation`, `collisions` (impulse and momentum conservation), `uncertainties` (propagation for the interval-arithmetic exercise) |
| **Leads to** | `harmonic-motion` (physical pendulum `ω = √(mgd/I)`, torsional pendulum), `gravitation` (rotating bodies, `Ω = F_g r/(Iω)` gyroscope precession), `thermodynamics` (rotational kinetic energy in the heat-engine / flywheel context), `sustainability-flywheels` (flywheel energy storage), `electromagnetic-induction` / `generators-motors` (torque on a current loop, `τ = IAB sin θ`) |
| **Source files (read)** | `project/extracted/text/allSlides_Forel_sning_11_Rotation_og_inertimomenter_Copy_pdf.txt`; `allSlides_Forel_sning_12_Rotation_og_inertimomenter_2_Copy_pdf.txt`; `allSlides_Lecture_11_Rotation_1_with_notes2026_pdf.txt`; `allSlides_Lecture_12_Rotation_2_with_notes_Copy_pdf.txt`; `allSlides_Efter_10060_Rotation1_F11_pdf.txt`; `allSlides_Efter_Rotation2_10060_F12_pdf.txt`; `content_Rotation_Lecture_on_Rotation_Copy_pdf.txt`; `content_Rotation_Lecture_on_Dynamics_of_Rotation_Copy_pdf.txt`; `springContent_Lecture_on_Rotation_after_pptx.txt` (a **21 April 2026 DTU Energy lecture** on rotation, read out of its OOXML — 106 slides; supplementary only, see the note below); `Exercises_and_Solutions_Problems_in_chapter_10_Physics_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_10_solutions_Physics_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_11_Physics_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_11_solutions_Physics_pdf.txt`; `Notebooks_FormulaBooklet_pdf.txt`; plus `project/docs/exams/exams-2024-2025.md` and `project/docs/exams/papers/{combined,201708}.md` for examination cross-reference. |

**A supplementary DTU Energy lecture on rotation (21 April 2026, PowerPoint).** `springContent/Lecture on Rotation after.pptx` is a 106-slide lecture given by DTU Energy (Luise Theil Kuhn, Mayank Jain, Juan Maria Garcia Lastra) on 21 April 2026, read out of the deck's OOXML — the file name says *after*, i.e. it is the version shown after the lecture, with the exercise slides included. It is **not a 10060 course deck**: it is a different DTU course's lecture, and it is listed here only as supporting material. What it does add:

- a two-dimensional recap of constant-acceleration kinematics (slides 3–4) before rotation begins;
- the rigid-body framing (slide 5, *"Everything rotates / Rigid solids"*) and the coordinate choice (slide 6);
- a treatment of **rolling without slipping** (slides 16–22) that spells out the relation between the distance the wheel advances on the road and the distance it covers on its rim, with the rolling-motion chapter of the OpenStax/Lumen *University Physics* material linked on slides 20 and 22;
- the **parallel-axis (Steiner) theorem** as its own slide (75) and the moment of inertia worked through slides 27–36, including the two-mass form $I = m_1 r_1^2 + m_2 r_2^2$ and the centre-of-mass form $n_{CM} = \omega \times R_{CM}$.

**Two limits on this deck.** First, it is figure-heavy — 1800 embedded images — so the text extraction yields the headings and the written arguments but **not** the plotted curves or the equations drawn as pictures. Second, slides 76–106 are labelled *"Example: Exam May 2022"*. That exam is **not** a DTU 10060 paper: the 10060 papers in the workspace are May 2017, August 2017, May 2019, May 2020, Summer 2024, Summer 2025, December 2024 and December 2025, and there is no May 2022 among them. It belongs to the DTU Energy course, and **nothing from it is counted or quoted as a 10060 exam question** — the 10060 exam cross-reference in §11 uses only the 10060 papers. The deck is cited here for its physics, not for its exam.

---
## 1. Topic identity and scope

This brief covers **rigid-body rotation** for the DTU course 10060 Physics (PG) / 10018 Physics 1, taught in the Mechanics block of the spring half 2026 (Lectures 11 and 12, weeks 11–12). It is the topic in which the course stops treating "the body" as a point and starts treating it as a *distribution of mass*: the single scalar `m` is replaced by the axis-dependent scalar `I`, the force is replaced by the torque `τ`, and the linear momentum `p` is replaced by the angular momentum `L`.

**In scope (this brief is the specification for all of these):**

- Angular kinematics in the fixed-axis case: `θ`, `ω`, `α`, and the exact relations `v_t = ωr`, `a_t = αr`, `a_rad = ω²r`.
- Moment of inertia: definition, computation for standard shapes, the parallel-axis (Steiner) theorem, and the subtraction trick for bodies with holes.
- Torque: `τ = r × F = F·ℓ = rF sin φ`, and the rotational Newton's second law `τ = Iα`.
- Rotational kinetic energy `K_rot = ½Iω²`, rotational work `W = τ Δθ`, and rotational power `P = τω`.
- Angular momentum `L = r × p`, `L = Iω` for a fixed axis, `dL/dt = τ_ext`, and conservation of angular momentum (one of the four exact conservation laws of physics).
- Rolling without slipping: the geometric constraint `v_cm = Rω`, and combined translation + rotation.
- The gyroscope (bicycle wheel) as the textbook demonstration that `L` and `τ` need not be parallel, and the resulting precession.

**Explicitly NOT covered here (it lives in another topic brief, do not duplicate it):**

- **Non-rigid-body rotation / rotating frames** (Coriolis and centrifugal force in general, Euler equations, torque-free precession of a triaxial body). Only the single idealised gyroscope case is in scope.
- **Oscillations**: torsional pendulums, the physical pendulum as a *driven oscillator*, and the general harmonic-oscillator solution — these belong to `harmonic-motion`. Only the static formula `ω₀ = √(mgd/I_p)` for the physical pendulum's natural frequency is used here.
- **Rolling resistance, deformation, slip with friction coefficients, and tyre models** — only ideal Coulomb friction and pure rolling are used.
- **Vehicle dynamics and flywheel energy storage** — `sustainability-flywheels`.
- **Generators, motors, and `τ = IAB sin θ` for a current loop** — `electromagnetic-induction` / `generators-motors`.
- **Orbital and planetary rotation** — `gravitation`.
- **Fluid rotation, rigid-body rotation of a deformable body, and relativistic rotation.**
- **The Lagrangian/Hamiltonian formulation** — this topic is solved entirely with Newton's laws, the work–energy theorem, and conservation laws.

**Source-of-truth rule.** Every numerical result quoted in this brief was checked against the official solutions `Exercises_and_Solutions_Problems_in_chapter_10_solutions_Physics_pdf.txt` and `Exercises_and_Solutions_Problems_in_chapter_11_solutions_Physics_pdf.txt`; where the pdftotext extraction mangled a stacked fraction, the value was reconstructed from the algebra in the solution and from the stated answer letter, and cross-checked against the formula-booklet table. **Gravity is taken as `g = 9.81 m/s²` throughout, except where an official answer requires `g = 9.82 m/s²`** — this is explicitly flagged in Chapter 10 Problem 4 (§5.4) because the official interval endpoints (0.60 and 0.83) are reproduced exactly only with 9.82.

**Notation.** `θ` is an angle in radians, `ω = dθ/dt` is the angular velocity, `α = dω/dt` the angular acceleration. Rotation is counter-clockwise positive in the plane of the paper, and `z` denotes the rotation axis (course convention, Lecture 11/12 decks). `r` points **from the axis to the point of application** for torque, and `I` is always the moment of inertia **about the stated axis** — an `I` without an axis is meaningless.

---

## 2. Concepts

Seven concepts, ordered so that each one uses only the ones above it.

### 2.1 Angular kinematics and the radian (Bridge)

**Principle.** A rigid body rotating about a fixed axis has exactly one degree of freedom: its angle `θ`. Every point of the body sweeps out the same angle `θ` in the same time, so all points share one `ω` and one `α`; only their linear speeds and accelerations differ, through the factor `r`.

**Governing equations.**

$$\omega = \frac{d\theta}{dt}, \qquad \alpha = \frac{d\omega}{dt} = \frac{d^2\theta}{dt^2} \qquad \text{[FUNDAMENTAL LAW: definition of angular velocity and acceleration]}$$

$$v_t = r\omega, \qquad a_t = r\alpha, \qquad a_{\mathrm{rad}} = \omega^2 r \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: rigid body, fixed axis, r measured from the axis]}$$

$$\Delta\theta = s/r \quad (r \text{ constant}) \qquad \text{[MATHEMATICAL IDENTITY: arc length = angle × radius in radians]}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `θ` | angular position / angle turned | rad | 1 (dimensionless) |
| `ω` | angular velocity | rad s⁻¹ | T⁻¹ |
| `α` | angular acceleration | rad s⁻² | T⁻² |
| `r` | distance from the rotation axis to the point | m | L |
| `v_t` | tangential (linear) speed of a point | m s⁻¹ | L T⁻¹ |
| `a_t`, `a_rad` | tangential / radial acceleration of a point | m s⁻² | L T⁻² |

**Assumptions and validity.** Rigid body (no deformation, so `r` and `θ` are constant for each material point); fixed axis (the axis of rotation does not translate); planar motion (the axis is perpendicular to the plane of rotation). Radians are dimensionless but *must* be used in the `s = rθ` and `v = rω` relations — degrees break the identity by a factor `π/180`.

**Common misconception.** "The centripetal acceleration is `v²/r`" — true only for uniform circular motion. For a body whose `ω` is changing, the total acceleration is the vector sum `a = √(a_t² + a_rad²)`, and the "centripetal" term `ω²r` is only the radial part.

**Exam note.** The conversion between rpm and rad/s (`ω = 2π n/60`) is required in **Chapter 11 Problem 2** (official answer B, 2.6 s), and it is the single most common source of a factor-of-10 error in that question type. It also appears in **2019 Q15** (grinding wheel stopping time, official answer B).

### 2.2 Moment of inertia — the mass distribution scalar

**Principle.** The rotational inertia of a body about a given axis depends on *where the mass is*, not just how much of it there is. A body of mass `M` is equivalent, for rotation about that axis, to a point mass `I` concentrated at a distance `√(I/M)` from the axis. `I` is a **property of the pair (body, axis)** — the same body has a different `I` about every axis.

**Governing equations.**

$$I = \sum_i m_i r_i^2 \quad\text{(discrete bodies)}, \qquad I = \int r_\perp^2 \, \rho \, dV \quad\text{(continuous bodies)} \qquad \text{[FUNDAMENTAL LAW: definition of moment of inertia]}$$

$$I_P = I_{\mathrm{cm}} + M d^2 \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: rigid body, parallel axes, d = separation between the axes]}$$

Standard values (formula booklet §7.1, cross-checked against the Lecture 11/12 decks):

| Body | Axis | `I` |
|---|---|---|
| Solid disc / cylinder, radius `R` | symmetry axis | `½MR²` |
| Hollow cylinder (thin-walled), radius `R` | symmetry axis | `MR²` |
| Hollow cylinder, inner `R₁`, outer `R₂` | symmetry axis | `½M(R₁² + R₂²)` |
| Solid sphere, radius `R` | diameter | `⅖MR²` |
| Hollow sphere (thin-walled), radius `R` | diameter | `⅔MR²` |
| Solid rectangular plate, sides `a`, `b` | perpendicular, through centre | `(1/12)M(a² + b²)` |
| Solid rectangular plate, sides `a`, `b` | along one edge (length `a`) | `⅓Ma²` |
| Slender rod, length `L` | through centre, perpendicular | `(1/12)ML²` |
| Slender rod, length `L` | through one end, perpendicular | `⅓ML²` |

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `I` | moment of inertia about the stated axis | kg m² | M L² |
| `r⊥` | perpendicular distance from the axis to the mass element | m | L |
| `ρ` | mass density | kg m⁻³ | M L⁻³ |
| `d` | distance between the parallel reference axis and the cm axis | m | L |
| `c` | dimensionless inertia factor, `I = cMR²` | 1 | 1 |

**Assumptions and validity.** Rigid body; a single fixed axis of rotation; uniform density for the tabulated shapes (the booklet values are exact for homogeneous bodies). The parallel-axis theorem requires the two axes to be **parallel** and the body to be rigid; it does **not** apply to perpendicular axes, and it does not apply to a deformable body.

**Common misconception.** "`I` is a property of the body." It is a property of the *body and the axis together*. A thin ring has `I = MR²` about its symmetry axis and `½MR²` about a diameter through its centre — the same body, two different rotational inertias.

**Exam note.** The parallel-axis theorem and the subtraction trick for a drilled hole are exactly **Chapter 10 Problem 2** (official answer C, `I = (415/24)MR²`) and **2017 May Q8** (L-shaped two-rod body about its suspension point, official answer C). The subtraction trick — compute `I` of the *complete* body, compute `I` of the *missing* piece, subtract — is the exam-standard route and the one the official solution uses.

### 2.3 Torque and the rotational Newton's second law

**Principle.** A force does not "produce rotation" by itself; it produces rotation through its **lever arm**. The torque of a force about an axis is the component of the force perpendicular to the lever arm, multiplied by that arm. Torque is the rotational analogue of force and angular momentum the analogue of momentum.

**Governing equations.**

$$\boldsymbol{\tau} = \mathbf{r} \times \mathbf{F}, \qquad \tau = r F \sin\varphi = F\,\ell \qquad \text{[FUNDAMENTAL LAW: definition of torque; } \ell = r\sin\varphi \text{ is the lever (moment) arm]}$$

$$\sum \tau = I\alpha \qquad \text{[FUNDAMENTAL LAW: Newton's second law for rotation about a fixed axis]}$$

$$\tau = \frac{\Delta L}{\Delta t} \text{ (general),} \qquad \tau_{\mathrm{net}} = I\,\frac{\Delta\omega}{\Delta t} \text{ (constant } I\text{)} \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: fixed axis, constant } I]$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `τ` | torque about the axis (signed, or magnitude) | N m | M L² T⁻² |
| `ℓ` | lever arm / moment arm (perpendicular distance from axis to the line of action of `F`) | m | L |
| `φ` | angle between `r` and `F` | rad | 1 |
| `α` | angular acceleration about the axis | rad s⁻² | T⁻² |

**Assumptions and validity.** Fixed axis; the torque is taken about that axis; `I` is the inertia about the *same* axis. Torque about an axis through a pivot is computed from the perpendicular distance of each force's line of action from the pivot — a force whose line of action *passes through* the pivot contributes zero torque.

**Common misconception.** "The strongest force gives the biggest torque." It gives the biggest torque only if the lever arm is the same. A 1 N pull through the centre of a wheel produces zero torque; a 0.1 N tangential pull at the rim produces a large one. **Dec 2025 Q9** is built entirely on this misconception.

**Exam note.** The lever-arm form `τ = Fℓ` is used in **2017 Aug Q10** (thin stick balanced on a horizontal finger; the horizontal force's arm is `L cos θ` and the weight's arm is `(L/2) sin θ` — official answer D) and in **Chapter 11 Problem 1** (constant torque spinning up the revolving door, official answer C, 169 N·m).

### 2.4 Rotational kinetic energy and rotational work

**Principle.** Rotation carries kinetic energy, distributed over the body exactly the way linear kinetic energy is: each mass element has its own `½ m_i v_i²`, and summing them gives `½ I ω²` for a rigid body about a fixed axis. Consequently the **work–energy theorem** has a rotational form, and static friction in pure rolling does no work.

**Governing equations.**

$$K_{\mathrm{rot}} = \sum_i \tfrac12 m_i v_i^2 = \tfrac12 \sum_i m_i (\omega r_i)^2 = \tfrac12 I\omega^2 \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: rigid body, fixed axis, } v_i = \omega r_i]$$

$$W_{\mathrm{rot}} = \int \tau \, d\theta = \tau\,\Delta\theta \quad(\text{constant } \tau) \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: constant torque, fixed axis]}$$

$$P_{\mathrm{rot}} = \tau\omega = \frac{dK_{\mathrm{rot}}}{dt} \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: fixed axis]}$$

$$K_{\mathrm{total}} = \tfrac12 M v_{\mathrm{cm}}^2 + \tfrac12 I_{\mathrm{cm}}\omega^2 \qquad \text{[FUNDAMENTAL LAW: kinetic energy of a rolling body, split into translation and rotation]}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `K_rot` | rotational kinetic energy | J | M L² T⁻² |
| `W_rot` | work done by a torque through an angle | J | M L² T⁻² |
| `P_rot` | rotational power | W | M L² T⁻³ |

**Assumptions and validity.** Rigid body; fixed axis (or, for the split form, planar motion with `v_cm` and rotation independent). The work–energy form `W_rot = ΔK_rot` requires the torque to be the **only** effect, or all other work to be accounted for; it says nothing about the *time* taken, which is why the same problem can be solved by Newton's laws (Chapter 10 Problem 5 does exactly that, as a cross-check).

**Common misconception.** "Static friction does work, so I can't use energy methods for rolling." In pure rolling the contact point is instantaneously at rest, so the friction force does **zero** work and the energy method is exact. Friction only matters dynamically (it is what provides the torque).

**Exam note.** **Chapter 10 Problem 5** is deliberately solved twice by the official solution — once by energy and once by Newton's second law — because the two give different-looking but equivalent answers. **Chapter 10 Problem 6** (block hanging on a rope coiled round a cylinder) is a pure energy problem: official answer `ω = √(mgh / [(½m + ¼M)R²])`.

### 2.5 Angular momentum and its conservation

**Principle.** Angular momentum is the rotational analogue of linear momentum, but it is **not** proportional to the momentum: it is `r × p`, so it depends on the *line* of motion, not just the speed. Because the net external torque on a system is `dL/dt`, angular momentum is conserved whenever the net external torque about the chosen axis is zero — and that condition is far weaker than "no external forces", which is why a pivoted rod can conserve `L` even though the pivot exerts a large external force.

**Governing equations.**

$$\mathbf{L} = \mathbf{r} \times \mathbf{p} = m\,\mathbf{r} \times \mathbf{v}, \qquad L = r p \sin\theta = m v r_\perp \qquad \text{[FUNDAMENTAL LAW: definition of angular momentum]}$$

$$\mathbf{L} = I\boldsymbol{\omega} \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: rigid body, fixed axis, axis through the cm or a fixed pivot]}$$

$$\frac{d\mathbf{L}}{dt} = \boldsymbol{\tau}_{\mathrm{ext}} \qquad \text{[FUNDAMENTAL LAW: rotational impulse–momentum theorem]}$$

$$I_1\omega_1 = I_2\omega_2 \quad\text{(no external torque about the axis)} \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: closed system about the chosen axis]}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `L` | angular momentum about the origin/axis | kg m² s⁻¹ | M L² T⁻¹ |
| `r⊥` | perpendicular distance from the origin to the line of motion of the mass | m | L |
| `ω` | angular velocity about the same axis | rad s⁻¹ | T⁻¹ |

**Assumptions and validity.** The origin/axis must be the **same** before and after the interaction for `L` to be conserved. Conservation requires the **net external torque about that axis to be zero**, not zero external force: gravity torque about the pivot and the bearing reaction both vanish in the gymnast problem, and the inelastic collision dissipates energy but not `L`. Linear momentum is generally *not* conserved in these problems (the pivot force is external), and mechanical energy is *not* conserved in an inelastic impact.

**Common misconception.** "A force through the centre of mass cannot change the rotation." It cannot change the rotation *about the centre of mass*, but about a pivot elsewhere it has a full lever arm.

**Exam note.** **Chapter 11 Problem 5** (rod hits a block inelastically, official answers `ω₁ = √(3g/L)` and `ω₂ = (2/3)√(3g/L)`), **Chapter 11 Problem 6** (gymnast catches a bar, official answers `ω = (3/2L)√(2gh)` and `h = (2/3)L`), **2024 Q12/Q13** and the 2025 training papers (disc dropped on a disc, `I₂ = (2/3)I₁`) are all single-step `L`-conservation questions.

### 2.6 Rolling without slipping and combined translation + rotation (Bridge)

**Principle.** A body rolling without slipping on a surface satisfies a *geometric* constraint between its translation and its rotation: `v_cm = Rω` and `a_cm = Rα`. This constraint is what lets the ordinary 1-D kinematics and work–energy tools be reused for a rolling body, and it is what makes the two "masses" (`M` for translation, `I/R²` for rotation) appear together.

**Governing equations.**

$$v_{\mathrm{cm}} = R\omega, \qquad a_{\mathrm{cm}} = R\alpha, \qquad x_{\mathrm{cm}} = R\theta \qquad \text{[FUNDAMENTAL LAW: rolling constraint, pure rolling, rigid wheel of radius } R]$$

$$a_{\mathrm{cm}} = \frac{g\sin\theta}{1 + I_{\mathrm{cm}}/(MR^2)} \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: rigid body rolling down a rough incline, no energy loss]}$$

$$\omega(y) \propto \sqrt{y} \quad\text{for a body driven by a hanging mass} \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: constant acceleration from the hanging weight's net drive, } v = R\omega]$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `R` | rolling radius (wheel radius) | m | L |
| `v_cm` | speed of the centre of mass | m s⁻¹ | L T⁻¹ |
| `x_cm` | distance travelled by the centre of mass | m | L |

**Assumptions and validity.** Pure rolling — the contact point has zero relative velocity, so static friction does no work; a rigid body of constant radius; no rolling resistance. If the body **slides**, `v_cm ≠ Rω` and the energy budget changes (energy is lost to kinetic friction); the relation `a_cm = Rα` then fails.

**Common misconception.** "The bottom of a rolling wheel moves backwards." The *contact point* is momentarily at rest; the point that was at the bottom has moved forward by the wheel's own motion. The whole wheel's velocity of a rim point is `v_cm + ω × r`, not `v_cm`.

**Exam note.** **2024 Q12** (official answer C) asks for the *shape* of the `ω(y)` curve for a box falling and driving a massive pulley: `ω ∝ √y`, **not** linear in `y`. **2017 Aug Q11** asks for `α(θ)` of a released physical pendulum, and the key insight is that `α = 0` when the centre of mass is directly below the pivot, `θ = π`. The 2025 training papers (Q11 in each) ask for the speed of a solid cylinder rolling down a 30° incline while pulling a 1 kg mass, official answer C (0.63 m/s).

### 2.7 Gyroscope precession (Bridge)

**Principle.** A fast-spinning wheel has a large angular momentum `L` along its axle. Gravity applies a torque `τ` that is **perpendicular** to `L` (because `τ = r × F` with `r` vertical and `F` vertical-down). A torque perpendicular to `L` does not change the *magnitude* of `L`; it changes its *direction*. The axle therefore precesses around the vertical instead of falling.

**Governing equations.**

$$\Omega = \frac{\tau}{L} = \frac{F_g\, r}{I\,\omega} \qquad \text{[DERIVED FORMULA UNDER ASSUMPTIONS: steady slow precession, large } \omega \text{, } \tau \perp L\text{]}$$

$$\frac{d\mathbf{L}}{dt} = \boldsymbol{\tau}_{\mathrm{ext}} \qquad \text{[FUNDAMENTAL LAW: the governing equation of precession — } \tau \text{ turns } \mathbf{L}\text{ rather than changing it]}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| `Ω` | precession angular velocity | rad s⁻¹ | T⁻¹ |
| `r` | distance from the pivot to the wheel's centre of mass | m | L |
| `F_g` | weight of the wheel, `Mg` | N | M L T⁻² |

**Assumptions and validity.** Steady, slow precession (the spin `ω` is much larger than the precession `Ω`); the gyroscope's own spin axis is horizontal; pivot friction and nutation are neglected. The formula is the limit of the exact `dL/dt = τ` relation for fast spin.

**Common misconception.** "The gyroscope falls because gravity pulls on it." It does not fall — the torque is sideways, so gravity rotates the axle rather than tipping it. And the *faster* it spins, the *slower* it precesses (`Ω ∝ 1/ω`), which is exactly the observation that a spinning bicycle wheel is easier to balance than a stationary one.

**Exam note.** The bicycle-wheel sequence in the `Efter_Rotation2_10060_F12` deck (Lecture 12, 29 April 2026) builds this argument step by step and ends with the vevox multiple-choice question "why is it hard to balance a stationary bike but easy when moving?" — official answer F, "Hjulenes rotation gør det sværere at vælte".

---

## 3. Equation catalogue

| Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Where derived / used |
|---|---|---|---|---|---|---|
| `ω` | `ω = dθ/dt` | angular velocity | rad s⁻¹ | T⁻¹ | fixed axis | definition, §2.1 |
| `α` | `α = dω/dt = d²θ/dt²` | angular acceleration | rad s⁻² | T⁻² | fixed axis | definition, §2.1 |
| `s` | `s = rθ` | arc length | m | L | constant `r`, θ in rad | identity, §2.1 |
| `v_t` | `v_t = rω` | tangential speed | m s⁻¹ | L T⁻¹ | rigid body, fixed axis | §2.1 |
| `a_t` | `a_t = rα` | tangential acceleration | m s⁻² | L T⁻² | rigid body, fixed axis | §2.1 |
| `a_rad` | `a_rad = ω²r` | radial (centripetal) acceleration | m s⁻² | L T⁻² | circular motion about the axis | §2.1 |
| `ω` | `ω = 2πn/60` | rpm → rad/s | rad s⁻¹ | T⁻¹ | n in rev/min | unit conversion, Ch11 P2 |
| `I` | `I = Σ m_i r_i²` | discrete moment of inertia | kg m² | M L² | rigid body, fixed axis | definition, §2.2 |
| `I` | `I = ∫ r⊥² ρ dV` | continuous moment of inertia | kg m² | M L² | uniform density for tabulated values | definition, §2.2 |
| `I` | `I = cMR²` | inertia in terms of a shape factor `c` | kg m² | M L² | axis through the centre | parameterisation, Ch10 P4 |
| `I_P` | `I_P = I_cm + Md²` | parallel-axis (Steiner) theorem | kg m² | M L² | parallel axes, rigid body | §4.1 |
| `I` | `I = ½M(R₁² + R₂²)` | hollow cylinder | kg m² | M L² | about symmetry axis | booklet §7.1 |
| `I` | `I = ⅖MR²` | solid sphere | kg m² | M L² | about a diameter | booklet §7.1 |
| `I` | `I = ⅔MR²` | thin-walled hollow sphere | kg m² | M L² | about a diameter | booklet §7.1 |
| `I` | `I = (1/12)M(a² + b²)` | rectangular plate, axis ⊥ through centre | kg m² | M L² | uniform plate | booklet §7.1 |
| `I` | `I = (1/12)ML²` | slender rod, axis ⊥ through centre | kg m² | M L² | uniform rod | booklet §7.1, §4.2 |
| `I` | `I = ⅓ML²` | slender rod, axis through one end | kg m² | M L² | uniform rod | booklet §7.1, §4.2, Ch10 P3, Ch11 P5 |
| `τ` | `τ = r × F` | torque (vector form) | N m | M L² T⁻² | moment about a point/axis | definition, §2.3 |
| `τ` | `τ = rF sinφ = Fℓ` | torque magnitude via lever arm | N m | M L² T⁻² | — | definition, §2.3 |
| `τ` | `Στ = Iα` | rotational Newton's second law | N m | M L² T⁻² | fixed axis, constant `I` | §4.4 |
| `τ` | `τ = I Δω/Δt` | constant-torque spin-up | N m | M L² T⁻² | constant `I`, constant `τ` | Ch11 P1 (official answer C) |
| `τ` | `τ = μNR` | friction torque of an axe on a wheel | N m | M L² T⁻² | kinetic friction at the rim | Ch11 P2, 2019 Q15 |
| `K_rot` | `K_rot = ½Iω²` | rotational kinetic energy | J | M L² T⁻² | rigid body, fixed axis | §4.3 |
| `K_tot` | `K_tot = ½Mv_cm² + ½I_cm ω²` | kinetic energy of a rolling body | J | M L² T⁻² | planar motion | §2.4 |
| `W_rot` | `W_rot = τ Δθ` | work done by a torque | J | M L² T⁻² | constant `τ` | §2.4 |
| `P_rot` | `P_rot = τω` | rotational power | W | M L² T⁻³ | fixed axis | §2.4 |
| `L` | `L = r × p = m r v sinθ` | angular momentum | kg m² s⁻¹ | M L² T⁻¹ | about a chosen origin | definition, §2.5 |
| `L` | `L = m v r⊥` | angular momentum via the perpendicular arm | kg m² s⁻¹ | M L² T⁻¹ | — | Dec 2024 Q10 |
| `L` | `L = Iω` | angular momentum of a rigid body | kg m² s⁻¹ | M L² T⁻¹ | fixed axis | §4.5 |
| `L` | `dL/dt = τ_ext` | rotational impulse–momentum | kg m² s⁻¹ | M L² T⁻¹ | — | §4.6 |
| `L` | `I₁ω₁ = I₂ω₂` | conservation of angular momentum | kg m² s⁻¹ | M L² T⁻¹ | zero external torque about the axis | §4.7, 2024 Q13 |
| `v` | `v = Rω` | rolling constraint (speed) | m s⁻¹ | L T⁻¹ | pure rolling | §2.6 |
| `a` | `a = Rα` | rolling constraint (acceleration) | m s⁻² | L T⁻² | pure rolling | Ch11 P4, P7 |
| `a` | `a = g sinθ/(1 + I/(MR²))` | acceleration rolling down an incline | m s⁻² | L T⁻² | rough incline, pure rolling | §4.8 |
| `ω` | `ω = √(2gH/v² − 1)` → `c = 2gH/v² − 1` | identify a rolling body from its speed | 1 | 1 | pure rolling, from rest | Ch10 P4 (official answer B and E) |
| `ω` | `ω = √(mgh / [(½m + ¼M)R²])` | cylinder spun by a falling block | rad s⁻¹ | T⁻¹ | no friction at the nail | Ch10 P6 |
| `ω` | `ω = √(3g/2L)` | rod released horizontally, at the vertical | rad s⁻¹ | T⁻¹ | frictionless pivot | Ch10 P3 (official answer) |
| `ω` | `ω = √((3/2)(g/L) cosθ)` | rod at angle θ to the vertical | rad s⁻¹ | T⁻¹ | frictionless pivot | Ch10 P3 |
| `v_cm` | `v_cm = Lω = √((3/2)gL cosθ)` | cm speed of that rod | m s⁻¹ | L T⁻¹ | frictionless pivot | Ch10 P3 |
| `ω` | `ω = (2/R)√(FL/3M)` | cylinder pulled at its centre | rad s⁻¹ | T⁻¹ | pure rolling | Ch10 P5a |
| `ω` | `ω = (2/R)√(2FL/3M)` | cylinder pulled at its top | rad s⁻¹ | T⁻¹ | pure rolling | Ch10 P5b |
| `ω` | `ω₁ = √(3g/L)` | rod just before the inelastic impact | rad s⁻¹ | T⁻¹ | frictionless pivot | Ch11 P5a |
| `ω` | `ω₂ = (2/3)√(3g/L) = (2/√3)√(g/L)` | rod + block just after the impact | rad s⁻¹ | T⁻¹ | perfectly inelastic, `L` conserved | Ch11 P5b |
| `ω` | `ω = (3/2L)√(2gh)` | gymnast just after catching the bar | rad s⁻¹ | T⁻¹ | point catch on the bar | Ch11 P6a |
| `h` | `h = (2/3)L` | fall height for a handstand finish | m | L | as Ch11 P6 | Ch11 P6b |
| `a` | `a = (2/3)(F sinθ/m − g)` | paint roller pushed up a wall | m s⁻² | L T⁻² | rolls without slipping | Ch11 P4b |
| `μ_s` | `μ_s ≥ (1/3)(tanθ − mg/(F cosθ))` | no-slip condition for that roller | 1 | 1 | — | Ch11 P4c |
| `a_x` | `a_x = (2/3)g sinθ` | cylinder on a smooth slope, string to a wall | m s⁻² | L T⁻² | smooth slope, string does not slip | Ch11 P7d |
| `a_x` | `a_x = −rα` | geometric relation on that slope | m s⁻² | L T⁻² | sign convention of the figure | Ch11 P7c |
| `F₁` | `F₁ = 2F₂` | forces giving equal `α` on two cylinders | N | M L T⁻² | same `α`, axes through centres | Ch11 P3 (official answer E) |
| `Ω` | `Ω = F_g r/(Iω)` | gyroscope precession rate | rad s⁻¹ | T⁻¹ | fast spin, steady precession | §2.7 |
| `T` | `T = 2π√(I_p/(mgd))` | physical pendulum period | s | T | small oscillations | `harmonic-motion` (bridge) |
| `α` | `α = (mgd/I_p) sinθ` | angular acceleration of a physical pendulum | rad s⁻² | T⁻² | rigid body on a fixed pivot | 2017 Aug Q11 |
| `ω₀` | `ω₀ = √(mgd/I_p)` | natural angular frequency of a physical pendulum | rad s⁻¹ | T⁻¹ | small oscillations | `harmonic-motion` (bridge) |

---
## 4. Derivations

### 4.1 The parallel-axis (Steiner) theorem

**Starting point.** Two parallel axes, both perpendicular to the plane of the body: axis `P` (arbitrary) and the axis through the centre of mass, `C`, separated by `d`.

**Mathematical assumptions.** Rigid body; the mass distribution is fixed; `d` is the distance between the two parallel axes; the body's total mass is `M`.

**Step-by-step algebra.**

1. Write the inertia about `C` in a coordinate system whose origin is the cm, with the `z`-axis along `C`:
   `I_C = ∫ (x² + y²) dm`.
2. Write the inertia about the parallel axis `P`, whose origin is displaced by `d` along the `x`-direction:
   `I_P = ∫ ((x − d)² + y²) dm`.
3. Expand: `I_P = ∫ (x² − 2dx + d² + y²) dm = ∫ (x² + y²) dm − 2d ∫ x dm + d² ∫ dm`.
4. The first integral is `I_C`. The third is `M`. The middle integral vanishes because the origin is the **centre of mass**: `∫ x dm = 0`.
5. Therefore `I_P = I_C − 0 + Md²`.

**Final expression.** `I_P = I_C + Md²`.

**Physical interpretation.** Moving the axis a distance `d` from the cm adds `Md²` to the rotational inertia, always in the direction of *more* inertia. The `Md²` term is exactly the parallel-axis contribution of a single point mass `M` at distance `d`. If `I_C` is known, `I_P` is known immediately — this is why the exam always asks "about an axis through the end" (answer: `I_cm + M(L/2)²`).

**Where it breaks down.** It does **not** apply to non-parallel axes (perpendicular-axis theorem needs a planar lamina and a third axis), and not to a deformable body. It also cannot be applied "backwards" if the reference axis is not the cm axis.

### 4.2 `I = ⅓ML²` for a slender rod about one end (and `(1/12)ML²` about its centre)

**Starting point.** A uniform slender rod of mass `M` and length `L`, pivoted about a horizontal axis through one end, perpendicular to the rod.

**Mathematical assumptions.** Rigid, uniform rod (linear density `λ = M/L`); the axis is perpendicular to the rod at its end; the rod is thin so that all mass lies at distance `r` from the axis.

**Step-by-step algebra.**

1. Slice the rod into elements of length `dr` at distance `r` from the pivot. `dm = λ dr = (M/L) dr`.
2. By definition `I = ∫ r² dm = (M/L) ∫₀^L r² dr`.
3. `∫₀^L r² dr = L³/3`, so `I = (M/L)(L³/3) = ML²/3`.
4. About the centre, symmetry gives `I_cm = ½ ∫ r² dm` over the two symmetric halves, i.e. `I_cm = ML²/12`.
5. Apply the parallel-axis theorem with `d = L/2`: `I_end = I_cm + M(L/2)² = ML²/12 + ML²/4 = (1/12 + 3/12)ML² = (4/12)ML² = ML²/3`.

**Final expression.** `I_end = ⅓ML²`, `I_cm = (1/12)ML²`.

**Physical interpretation.** The end-axis value is exactly **4×** the centre-axis value for a rod (`(1/3)/(1/12) = 4`). That factor 4 is why a rod pivoted at its end and a rod pivoted at its centre behave very differently in the same gravitational field: a rod of length `L` on a string has `I_cm = ML²/12`, but the same rod rotating about its tip has `I = ML²/3`.

**Check against the official solutions.** Chapter 11 Problem 5 (rod of mass `6m`, length `L`, axis through one end) gives `I₁ = (1/3)(6m)L² = 2mL²`; Chapter 10 Problem 3 (rod of mass `6M`, length `2L`, axis through one end) gives `I₁ = (1/3)(6M)(2L)² = 8ML²`. Both use the `1/3` end value, and both are consistent with the cm dropping `L` (resp. `L`) — the pivot-to-cm distance is half the rod length in both cases.

**Where it breaks down.** A rod with appreciable thickness is not "slender" and needs the parallel-axis form with the real radius; a rod with a non-uniform density does not factor out `λ`.

### 4.3 `K_rot = ½Iω²`

**Starting point.** A rigid body rotating about a fixed axis with angular speed `ω`, made of mass elements `m_i` at distances `r_i`.

**Mathematical assumptions.** Rigid body (each element keeps its `r_i`); fixed axis; all elements share the same `ω`.

**Step-by-step algebra.**

1. Each element has linear speed `v_i = ω r_i` (from §2.1).
2. Its kinetic energy is `K_i = ½ m_i v_i² = ½ m_i ω² r_i²`.
3. Sum over the body: `K_rot = Σ K_i = ½ ω² Σ m_i r_i²`.
4. The sum `Σ m_i r_i²` is *exactly* the definition of the moment of inertia `I` about that axis.
5. Hence `K_rot = ½ I ω²`. For a continuous body the sum becomes the integral `∫ r⊥² ρ dV`, giving the same form.

**Final expression.** `K_rot = ½Iω²`; for a rolling body, `K = ½Mv_cm² + ½I_cm ω²`.

**Physical interpretation.** `½Iω²` has exactly the same algebraic form as `½mv²`: `I` plays the role of `m` and `ω` the role of `v`. That is why the whole work–energy and impulse–momentum machinery of the linear world transfers with a single substitution.

**Where it breaks down.** It is not the total kinetic energy of a body whose parts also translate independently (a body in general 3D motion needs the full `½Mv_cm² + ½I ω²` split, and `I` must be about the cm); and it says nothing about the *time* evolution — an energy method cannot answer "how long does it take".

### 4.4 `τ = Iα` for a rigid body about a fixed axis

**Starting point.** A rigid body rotating about a fixed axis; every element `m_i` at radius `r_i` experiences a tangential force producing a tangential acceleration `a_{t,i} = r_i α`.

**Mathematical assumptions.** Fixed axis; rigid body so `α` is common to all elements; the axis is fixed in an inertial frame so the reaction forces at the axis contribute no torque about it.

**Step-by-step algebra.**

1. For element `i`, Newton's second law tangentially gives `F_{t,i} = m_i a_{t,i} = m_i r_i α`.
2. Its torque about the axis is `τ_i = r_i F_{t,i} = r_i m_i r_i α = m_i r_i² α`.
3. Sum over all elements: `Στ_i = α Σ m_i r_i²`.
4. `Σ m_i r_i²` is `I`, so `Στ = Iα`.

**Final expression.** `Στ = Iα`, and for constant `I` and constant `τ`, `τ = I Δω/Δt`.

**Physical interpretation.** The "mass" that resists angular acceleration is `I`, not `m`. A long rod (`I = ⅓ML²` about its end) is far harder to spin up than a compact disc of the same mass (`I = ½MR²`) — for the same `M` and the same length/diameter `R`, the rod's `I` about its end is smaller, but for the same mass at the same *outer* radius the disc still wins because more of its mass sits near the axis. The equation is the *exact* analogue of `ΣF = ma`.

**Where it breaks down.** Not valid about a non-fixed (accelerating or translating) axis — then `Στ_C = I_cm α + r_cm × M a_cm` and the "axis reaction contributes no torque" step fails. It also assumes the body's `I` does not change (a deforming body needs `τ = Iα + 2İω`).

### 4.5 `L = Iω` for a rigid body about a fixed axis

**Starting point.** `L = Σ r_i × p_i` for the elements of a rigid body rotating about a fixed axis through the origin.

**Mathematical assumptions.** Rigid body; fixed axis through the origin; the axis is the rotation axis; each element's velocity is purely tangential (`v_i = ω × r_i`).

**Step-by-step algebra.**

1. For each element, `p_i = m_i v_i = m_i (ω × r_i)`, and `L_i = r_i × p_i = m_i [r_i × (ω × r_i)]`.
2. Use the vector triple product `r × (ω × r) = ω(r·r) − r(r·ω)`. Since `r` is perpendicular to the axis, `r·ω = 0`, so `L_i = m_i r_i² ω`.
3. All the `L_i` point along the axis (they are parallel to `ω`), so they add directly:
   `L = Σ m_i r_i² ω = I ω`.

**Final expression.** `L = Iω` (vector form `L = I ω` with `I` the scalar inertia about the axis).

**Physical interpretation.** `L` is the rotational analogue of `p = mv`, with `I` in place of `m`. It is also the reason the wheel of a spinning bicycle is "gyroscopic": the wheel carries a large `L` along its axle that resists changing direction.

**Where it breaks down.** `L = Iω` as a *vector* equality holds only when `L` is parallel to the axis (fixed-axis rotation) or when `I` is the full inertia **tensor** (general 3D rigid-body motion, out of scope here). For a body whose axis of rotation does not pass through the origin, use `L = I ω` about the cm plus the orbital term `M r_cm × v_cm`.

### 4.6 `dL/dt = τ_ext` (rotational impulse–momentum theorem)

**Starting point.** Newton's second law for a particle, `dp/dt = F`, applied to each element of a system.

**Mathematical assumptions.** Fixed origin for the moment arms; the system may exchange forces internally; `r_i` is measured from that same origin at all times.

**Step-by-step algebra.**

1. `dL/dt = d/dt (Σ r_i × p_i) = Σ [ (dr_i/dt) × p_i + r_i × (dp_i/dt) ]`.
2. `dp_i/dt = F_i` (total force on element `i`, internal + external).
3. The first term: `dr_i/dt × p_i = v_i × m_i v_i = 0` (parallel vectors cross to zero).
4. The second term: `Σ r_i × F_i = Σ r_i × F_i^{int} + Σ r_i × F_i^{ext}`.
5. The internal forces cancel **in pairs** by Newton's third law *only if* they act along the line joining the two elements (true for contact forces between rigid-body elements); for a rigid body they are central, so `Σ r_i × F_i^{int} = 0`.
6. Therefore `dL/dt = Σ r_i × F_i^{ext} = τ_ext`.

**Final expression.** `dL/dt = τ_ext`; integrated over a short interval, `ΔL = ∫τ_ext dt ≈ τ_ext Δt`.

**Physical interpretation.** Torque is the rate of change of angular momentum. This is the *only* reason angular momentum is conserved in the problems where it is: if `τ_ext = 0` about the chosen axis, then `dL/dt = 0` and `L` is constant. This is why the gymnast (Ch11 P6) conserves `L` about the bar even though gravity and the bar's reaction are both acting: the gravity torque about the bar is zero during the (instantaneous) catch and the bar's force acts through the axis.

**Where it breaks down.** It is exact only for a system of particles/rigid bodies with internal forces central. For a deformable body, or for a system where internal forces have a net couple (e.g. a motor inside a sealed box), the internal torque term does not cancel and `dL/dt = τ_ext` fails. Also, `L` must be computed about the *same* origin throughout.

### 4.7 Conservation of angular momentum in an inelastic impact

**Starting point.** Two bodies rotate about a common fixed axis and collide; after the collision they rotate together with a common `ω₂`.

**Mathematical assumptions.** Zero **net external torque** about the axis during the (short) collision — the pivot reaction acts at the axis and so exerts no torque about it; the collision time is short enough that gravity's impulse is negligible; the bodies stick.

**Step-by-step algebra.**

1. Before: `L₁ = I₁ω₁`. After: `L₂ = (I₁ + I₂)ω₂`.
2. Conservation: `I₁ω₁ = (I₁ + I₂)ω₂`.
3. Solve for `ω₂`: `ω₂ = I₁ω₁/(I₁ + I₂)`.
4. Solve for the added inertia: `I₂ = I₁ω₁/ω₂ − I₁ = I₁(ω₁/ω₂ − 1)`.
5. For the course's "second disc settles at `ω₂ = (3/5)ω₁`" version: `I₂ = I₁(5/3 − 1) = (2/3)I₁`.

**Final expression.** `I₁ω₁ = (I₁ + I₂)ω₂`, and `I₂ = I₁(ω₁/ω₂ − 1)`.

**Physical interpretation.** The kinetic energy is *not* conserved: `K₂ = ½(I₁+I₂)ω₂² < ½I₁ω₁²`, and the deficit is dissipated as heat in the slipping contact. The exam's characteristic distractor is to invert the ratio, getting `I₂ = (3/2)I₁` instead of `(2/3)I₁`, or to read the angular-velocity ratio as an inertia ratio.

**Where it breaks down.** If the collision is not perfectly inelastic (the bodies separate, or the second disc bounces), `L` is still conserved but the final `I` in the equation is not `I₁ + I₂`. It also fails if there is an appreciable external torque about the axis during the impact (e.g. a friction brake on the axle), or if the axis itself is not fixed.

### 4.8 Acceleration of a body rolling down an incline

**Starting point.** A body of mass `M`, radius `R`, moment of inertia `I_cm` about its centre, rolls without slipping down a rough incline of angle `θ`.

**Mathematical assumptions.** Pure rolling (so `a = Rα`); the incline is rough enough to prevent slipping; `I_cm` is constant; the body is rigid; `θ` is measured from the horizontal.

**Step-by-step algebra.**

1. Translational equation along the slope: `Mg sinθ − f = Ma`, with `f` the static friction acting *up* the slope.
2. Rotational equation about the centre: `fR = I_cm α = I_cm (a/R)`, so `f = I_cm a/R²`.
3. Substitute into (1): `Mg sinθ − I_cm a/R² = Ma`, i.e. `Mg sinθ = a(M + I_cm/R²)`.
4. Therefore `a = g sinθ / (1 + I_cm/(MR²))`.
5. Cross-check by energy over a drop `h` (no energy loss in pure rolling):
   `Mgh = ½Mv² + ½I_cm ω² = ½Mv²(1 + I_cm/(MR²))`, and `v² = 2ah` gives
   `2ah = 2gh/(1 + I_cm/(MR²))` — the same `a`. ✓

**Final expression.** `a = g sinθ/(1 + I_cm/(MR²))`.

**Physical interpretation.** The factor `I_cm/(MR²)` is the "rotational tax": a solid cylinder has `I/(MR²) = ½` and accelerates at `(2/3)g sinθ`; a hoop has `I/(MR²) = 1` and accelerates at `(½)g sinθ`; a solid sphere has `2/5` and accelerates at `(5/7)g sinθ`. The faster-rolling body is the one with more mass far from the axis.

**Where it breaks down.** If the body slides (friction too small), `a = g sinθ − μ_k g cosθ` and the `I` term vanishes from the *acceleration* (though the body may start to rotate). Rolling resistance and air drag add terms not in this formula.

### 4.9 `ω ∝ √y` for a mass falling on a string wound round a massive pulley

**Starting point.** A box of mass `m` falls from rest, unwinding a string from a pulley of mass `M` and radius `R`; `y` is the distance fallen, measured downwards.

**Mathematical assumptions.** The string does not slip on the pulley, so `v = Rω` and `a = Rα`; the pulley is a uniform disc, `I = ½MR²`; the axle is frictionless; the string is massless and taut; the box falls freely enough that the string stays taut.

**Step-by-step algebra.**

1. Tension `S` differs from the weight: `mg − S = ma` for the box.
2. For the pulley: `SR = I α = ½MR² (a/R)`, so `S = ½Ma`.
3. Substitute: `mg − ½Ma = ma`, so `a = (2/3)g` — a constant.
4. Then `v² = 2ay = (4/3)gy`.
5. And `ω = v/R`, so `ω² = v²/R² = 4gy/(3R²)`, i.e. `ω = √(4gy/(3R²))`.

**Final expression.** `ω(y) = (2/R)√(gy/3)` — a **square root**, not a straight line.

**Physical interpretation.** The angular acceleration is constant, so `ω` grows like `t`; but `y ∝ t²`, so `ω ∝ √y`. The exam question asks for the *shape* of the curve, and the trap is to draw a straight line through the origin.

**Where it breaks down.** If the string slackens (box in free fall, `a = g`), if the axle has friction, if the pulley has a non-constant `I` (a spool with the string on an inner radius), or if the box is heavy enough that `S` would have to be negative. The general form with `I` and effective radius `r` is `a = mg/(m + I/r²)`.

---

## 5. Problem categories

### 5.1 Computing the moment of inertia of a body

**Recognition.** The question mentions a shape (rod, disc, sphere, plate, ring, cylinder) and an axis ("about its centre", "about one end", "about the axis perpendicular to the plate", "about the contact point with the slope").

**Method.** (1) Pick the standard value of `I_cm` for the shape from the booklet table. (2) If the requested axis is not the cm axis, apply the parallel-axis theorem with the correct `d`. (3) If the body has a hole, compute the complete body and the hole separately and subtract.

**Solution steps (Ch10 P2, official answer C).** Cylinder, mass `M`, radius `6R`, with a hole of radius `R` drilled at the side (so the hole's centre is `5R` from the cylinder's centre).

1. Hole mass: `m_h = M(R/(6R))² = M/36`.
2. Complete cylinder about the central axis: `I₁ = ½M(6R)² = 18MR²`.
3. "Massive hole" about its own centre: `I₂ = ½(M/36)R² = (1/72)MR²`.
4. Hole about the cylinder's axis (parallel-axis, `d = 5R`): `I₃ = I₂ + (M/36)(5R)² = (1/72 + 25/36)MR² = (1/72 + 50/72)MR² = (51/72)MR² = (17/24)MR²`.
5. Subtract: `I = I₁ − I₃ = 18MR² − (17/24)MR² = (432 − 17)/24 MR² = (415/24)MR² ≈ 17.29 MR²`.

**Verification.** Dimension: `MR²` ✓. Limiting case: if the hole radius → 0, `I → 18MR²` = the solid cylinder ✓. Plausibility: the holed cylinder must have a *smaller* `I` than the solid one (mass was removed near the rim, where it contributed most) — 17.29 < 18 ✓.

**Common mistakes.** Using the hole's *own* axis instead of shifting it to the cylinder's axis (dropping `I₃`'s parallel-axis term); forgetting that the removed mass is `M/36` and not `M`; adding instead of subtracting.

**Exam link.** **Ch10 P2** (official answer C); **2017 May Q8**, L-shaped two-rod body about its suspension point (official answer **C**, `(17/12)mL²`) — and note the documented arithmetic caveat in that paper's own analysis: the official key's four terms (`(1/12)mL² + m(L/2)² + (1/12)mL² + mL²`) sum to `(3/2)mL²`, not `(17/12)mL²`, and the figure could not be inspected, so the *method* (treat each rod separately, shift its own cm with the parallel-axis theorem, then add) is what the learning site should teach rather than the printed number; **2025 training Q12 / 2024 Q13**, the disc-on-disc version.

### 5.2 The revolving door: `I` of a composite body of identical pieces

**Recognition.** Several identical slender wings/rods attached at a common axis, each pivoted about one end.

**Method.** Compute each piece's `I` about the shared axis and add; the axis is fixed so the pieces rotate together.

**Solution steps (Ch10 P1, official answer A).** Three thin uniform wings, each of mass `M` and length `R`, each rotating about an axis through one end (the central vertical axis).

1. One wing about its end: `I_wing = ⅓MR²`.
2. Three wings: `I = 3 × (⅓MR²) = MR²`.

**Verification.** `MR²` has the right dimension. The three wings together have mass `3M` spread over three radii, each wing's mass running from `0` to `R`; three point masses `M` at distance `R` would give `3MR²`, so the distributed wings must be well below that — and `MR²` is exactly one third of the point-mass bound ✓. The cleaner comparison: a solid disc of mass `3M` and radius `R` would have `½(3M)R² = 1.5MR² > MR²` ✓ (the wings hold less mass near the rim than a disc, so the smaller `I` is correct).

**Common mistakes.** Treating each wing as a solid disc of radius `R` (`½MR²`) and forgetting to multiply by 3 → `½MR²`, which is **option C**; using the rod's centre value `(1/12)MR²` per wing → `(1/4)MR²`, a quarter of the answer; treating each wing as a point mass at the rim → `3MR²`, which is **option E**; using the correct per-wing value `(1/3)MR²` but forgetting to multiply by 3 → `(1/3)MR²`, which is **option D**. The official option ladder in Chapter 10 Problem 1 is `A) MR²`, `B) (1/12)MR²`, `C) (1/2)MR²`, `D) (1/3)MR²`, `E) 3MR²`, `F) 2MR²`, `G) Do not know`, and the official answer is **A**.

**Exam link.** **Ch10 P1** (official answer A, `I = MR²`); the same door reappears in **Ch11 P1**, where the *given* `I = 112.5 kg m²` is used to find the required torque.

### 5.3 Energy of a body released from rest and swinging (rod about a pivot)

**Recognition.** "Released from rest in a horizontal position", "at the vertical position", "at an angle θ to the vertical", "find the angular velocity / the speed of the centre of mass".

**Method.** Work–energy theorem with the drop of the centre of mass; the pivot does no work (its force acts at a fixed point, so its point of application has zero displacement).

**Solution steps (Ch10 P3, official answers).** Rod of mass `6M` and length `2L` about a horizontal axis through one end, released from horizontal.

(a) *Angular velocity at the vertical.* `I₁ = ⅓(6M)(2L)² = 8ML²`. The cm is at `L` from the pivot, so it drops `L`: `6MgL = ½(8ML²)ω₁²` → `ω₁² = (12MgL)/(8ML²) = 3g/(2L)` → `ω₁ = √(3g/2L)`.

(b) *Speed of the cm at angle θ to the vertical.* The cm is at depth `L cos θ` below the pivot, so it has fallen `L cos θ` from the horizontal (at `θ = 0` it is at the vertical and has fallen the full `L`; at `θ = 90°` it is back at the horizontal and has fallen nothing). Taking the pivot as the zero of potential energy: `6MgL cos θ = ½(8ML²)ω₂²` → `ω₂² = (3g/(2L)) cos θ` → `ω₂ = √((3/2)(g/L) cos θ)`. The cm speed is `v_cm = ω₂ × (L)` → `v_cm = Lω₂ = √((3/2)gL cos θ)`.

**Verification.** At `θ = 0` (the vertical) part (b) must reproduce part (a): `√((3/2)(g/L)·1) = √(3g/2L)` ✓. At `θ = 90°` (back at the horizontal) `v_cm = 0` ✓. Dimensional: `√(g/L)` is s⁻¹ ✓.

**Common mistakes.** Forgetting the `cos θ` and using `sin θ`; taking the cm drop as `L sin θ` instead of `L(1 − cos θ)`; using the centre value `I = (1/12)mL²` for a rod that is pivoted at its **end** (the correct end value is `⅓ML²`); forgetting that the rod's length is `2L`, not `L`.

**Exam link.** **Ch10 P3**; the same structure appears in **Ch11 P5a** (rod `6m`, length `L`, about one end, released horizontally) and in **2017 Aug Q9** (a child on a swing — the bearing force needs both the centripetal term and the cm location).

### 5.4 Identifying a rolling body from a measured speed (energy + the shape factor `c`)

**Recognition.** "A body that looks circular from the side rolls down a slope; its speed at the bottom is between v₁ and v₂; which shape can it be?"

**Method.** Write `I = cMR²` with `c` unknown, use the work–energy theorem with the rolling constraint `ω = v/R`, and solve for `c` at *both* ends of the measured speed interval. Each candidate shape contributes a known `c`; the body must be one whose `c` lies inside the interval.

**Solution steps (Ch10 P4, official answer B and E).** `M = 0.45 kg`, `R = 0.37 m`, `H = 1.8 m`, `v ∈ [4.40, 4.70] m/s`. **The official solution uses `g = 9.82 m/s²`** — with `g = 9.81` the upper endpoint becomes 0.82 instead of 0.83, which does not change the answer set.

1. `MgH = ½Mv² + ½Iω²` with `I = cMR²` and `ω = v/R`:
   `MgH = ½Mv² + ½cMR²(v/R)² = ½Mv²(1 + c)`.
2. Solve for `c`: `c = 2gH/v² − 1`.
3. At `v = 4.40 m/s`: `c = 2(9.82)(1.8)/(4.40)² − 1 = 35.352/19.36 − 1 = 1.826 − 1 = 0.826 ≈ 0.83`.
4. At `v = 4.70 m/s`: `c = 35.352/(4.70)² − 1 = 35.352/22.09 − 1 = 1.600 − 1 = 0.600 ≈ 0.60`.
5. The interval is `c ∈ [0.60, 0.83]`.
6. Candidate values: thin ring `c = 1`; thick ring with inner radius `R/2`, `I = ½M(R² + (R/2)²) = (5/8)MR²` → `c = 0.625`; solid cylinder `c = ½`; solid sphere `c = ⅖`; thin-walled hollow sphere `c = ⅔ ≈ 0.667`.
7. Inside `[0.60, 0.83]`: `0.625` (thick ring, option B) and `0.667` (hollow sphere, option E). `1`, `0.5` and `0.4` are outside.

**Final answer:** **B and E** (official answer).

**Verification.** `c` must be dimensionless and in `[0, 1]` for a body of radius `R` — all candidates obey this, and the interval `[0.60, 0.83]` does too ✓. Plausibility: the body's inertia must be *less* than that of a thin ring of the same mass and radius (`c < 1`), so a `c = 1` is excluded ✓. Sanity: with `H = 1.8 m` and `v ≈ 4.5 m/s`, `v²/(2gH) ≈ 0.58`, so `1 + c = 1/0.58 ≈ 1.72` → `c ≈ 0.72`, which sits between 0.625 and 0.667 ✓.

**Common mistakes.** Using `g = 9.81` and quoting `c = 0.82` — harmless here, but it is not the official endpoint; computing `c` at only one end of the speed interval; forgetting the `½` on `Iω²` and getting `c = 4gH/v² − 2`; confusing the thick-ring value `5/8` with `3/4`.

**Exam link.** **Ch10 P4** (official answer B and E). The same "shape factor" idea appears in **2019 Q13** (a coin on a rotating disc slides out at a critical `ω`).

### 5.5 Pulling a cylinder: rolling with an applied force (Newton vs energy)

**Recognition.** "A cylinder is pulled by a horizontal force `F` at the centre (or at the top); it rolls without slipping; find `ω` after the cm has moved `L`."

**Method.** Either energy (work of `F` plus friction doing no work) or Newton's laws (translational + rotational, with the rolling constraint). Do **both** — the official solution does, and the agreement is the check.

**Solution steps (Ch10 P5).** Uniform cylinder, radius `R`, mass `M`, `I = ½MR²`.

(a) *Force at the centre of mass.* Energy: `FL = ½Mv² + ½Iω² = ½M R²ω² + ¼MR²ω² = (3/4)MR²ω²`, so `ω = (2/R)√(FL/3M)`.
Newton: `F − f = Ma` and `fR = Iα = ½MR²(a/R)` → `f = ½Ma` → `F = (3/2)Ma` → `a = 2F/(3M)`, `f = F/3` (backwards, as expected). Then `v² = 2aL = 4FL/(3M)` → `ω = v/R = (2/R)√(FL/3M)` ✓.

(b) *Force at the top of the cylinder.* The point of application moves `2L` (the top of a rolling cylinder advances at `v + ωR = 2v`), so the work is `2FL`: `2FL = (3/4)MR²ω²` → `ω = (2/R)√(2FL/3M)`.
Newton: `F + f = Ma` and `FR − fR = ½MR²(a/R)` → `F − f = ½Ma` → `2F = (3/2)Ma` → `a = 4F/(3M)`, `f = F/3` (now **forwards** — friction keeps the cylinder from spinning up too fast). Then `v² = 8FL/(3M)` → `ω = (2/R)√(2FL/3M)` ✓.

**Verification.** (b) is exactly `√2` times (a) ✓ (as the official solution states). Dimensional check: `√(FL/(MR²))` is s⁻¹ ✓. Limiting case: `F → 0` gives `ω → 0` ✓. Numerical cross-check with `F = 10 N`, `M = 2 kg`, `R = 0.5 m`, `L = 1 m`: (a) gives `a = 2F/(3M) = 3.333 m/s²`, `v = 2.582 m/s`, `ω = 5.164 rad/s`, and the energy budget closes: `FL = 10 J = ½Mv² (6.667 J) + ½Iω² (3.333 J)` ✓.

**Note on how the official solution's radicals extract.** The official solution prints `ω = (2/R)√(FL/3M)` for (a) and `ω = (2/R)√(2FL/3M)` for (b). `pdftotext -layout` detaches the `2/R` prefactor from the radical and prints it above the radical sign, so a naive read of the extracted text can mistake the whole expression for `√(2FL/(3MR²))`. That reading is wrong: squaring the printed answers gives `ω² = 4FL/(3MR²)` and `ω² = 8FL/(3MR²)`, which satisfy the solution's own energy equation `FL = (3/4)MR²ω²` (and `2FL = (3/4)MR²ω²` for (b)) exactly, and agree with the Newton-method chain printed alongside it (`a = 2F/(3M)`, `v² = 4FL/(3M)` for (a); `a = 4F/(3M)`, `v² = 8FL/(3M)` for (b)) and with the official's own statement that (b) is "a factor `√2` larger than in a)". **Action:** quote the answers as `(2/R)√(FL/3M)` and `(2/R)√(2FL/3M)` — equivalently `√(4FL/(3MR²))` and `√(8FL/(3MR²))`; the official solution is self-consistent and needs no caveat (see §12).

**Common mistakes.** Using `FL` in (b) instead of `2FL` (giving the same answer as (a) — the single most common error here); putting the friction in the wrong direction in (b); forgetting that the force at the centre produces *no* torque about the centre, so the rotation is driven entirely by friction.

**Exam link.** **Ch10 P5** (official answers a and b).

### 5.6 Torque and angular acceleration of a rigid body about a fixed axis

**Recognition.** "A constant torque `τ` is applied to a body with moment of inertia `I`; it must reach angular speed `ω` from rest in time `Δt`" or "two cylinders are given forces so that they reach the same `α`".

**Method.** Use `τ = I Δω/Δt` for the spin-up; for the two-cylinder comparison write one rotational equation per cylinder and divide.

**Solution steps (Ch11 P1 and Ch11 P3).**

*Ch11 P1* (revolving door, `I = 112.5 kg m²`, `ω = 1.50 rad/s`, `Δt = 1.00 s`):
`τ = I Δω/Δt = 112.5 × 1.50/1.00 = 168.75 N·m ≈ 169 N·m` → **official answer C**.

*Ch11 P3* (two cylinders of equal mass `m`, radii `2r` and `r`, same `α`):
Cylinder 1: `½m(2r)² α = F₁(2r)` → `2mr²α = 2rF₁` → `F₁ = mrα`.
Cylinder 2: `½m(r)² α = F₂(r)` → `½mr²α = rF₂` → `F₂ = ½mrα`.
Dividing: `F₁/F₂ = mrα/(½mrα) = 2` → **`F₁ = 2F₂`**, official answer **E**.

**Verification.** Dimensional: `I Δω/Δt` → `kg m² · s⁻¹ / s = N m` ✓. For Ch11 P3, `I ∝ R²` and the torque arm ∝ `R`, so the force needed scales as `R` — the bigger cylinder needs the bigger force, and the ratio is `2r/r = 2` ✓ (a useful sanity check before any algebra).

**Common mistakes.** Forgetting that the force is applied at the rim, so the arm is `2r` and `r` respectively; taking `F ∝ 1/R` by mistake; using the linear analogue `F = ma` instead of `τ = Iα`; forgetting to convert rpm to rad/s (Ch11 P2).

**Exam link.** **Ch11 P1** (answer C), **Ch11 P2** (answer B), **Ch11 P3** (answer E); **2019 Q15** (grinding wheel stop time).

### 5.7 Friction torque bringing a spinning wheel to rest

**Recognition.** "A wheel of mass `M` and radius `R` spins at `n` rpm; a tool presses on the rim with normal force `N` and friction coefficient `μ`; how long until it stops?"

**Method.** Convert rpm to rad/s; compute `I`; the friction force `μN` at the rim gives a constant torque `μNR`; the constant-deceleration relation `0 = ω₀ + αt` gives the time.

**Solution steps (Ch11 P2, official answer B).** Solid cylinder, `M = 40 kg`, `R = 0.50 m`, `n = 180 rev/min`, `N = 120 N`, `μ = 0.60`.

1. `ω₀ = 180 × 2π/60 = 6π ≈ 18.85 rad/s`.
2. `I = ½MR² = ½(40)(0.50)² = 5.0 kg m²`.
3. `τ = μNR = 0.60 × 120 × 0.50 = 36 N·m`.
4. `Δt = I Δω/τ = 5.0 × 18.85/36 = 94.25/36 = 2.618 s ≈ 2.6 s`.

**Verification.** Dimensional: `I ω/τ` → `kg m² s⁻¹ / (N m)` = s ✓. Plausibility: doubling `μ` halves the time; a bigger `N` shortens it proportionally; the time scales **linearly** with `R` (`Δt = ½MRΔω/(μN)`), so a bigger wheel takes longer. Limiting case `μ → 0` → infinite time ✓; a heavier wheel (`M ∝ R²` at fixed density) also takes longer.

**Common mistakes.** Forgetting the rpm → rad/s conversion (this changes the answer by a factor of `2π/60 ≈ 0.105`, i.e. the answer becomes 0.27 s instead of 2.6 s); using `N` alone as the friction force; using `MR²` instead of `½MR²`; treating the normal force as the torque (the *friction* it generates provides the torque, and the normal force does no work through the contact).

**Exam link.** **Ch11 P2** (official answer B, 2.6 s); **2019 Q15** (official answer B) and the exam-prep lecture item 12 ask exactly this question in the "why does it stop?" form; **2017 May Q12** asks for the angular acceleration at the turning point of a bullet-embedded cylinder, official answer A.

### 5.8 Rolling body driven by a hanging mass (pulley-and-box, and cylinder on a slope)

**Recognition.** A box hanging from a string wound round a pulley; or a cylinder rolling down a slope while pulling a hanging mass.

**Method.** Write the translational equation for the falling body, the rotational equation for the pulley/cylinder, add them, and use the no-slip constraint.

**Solution steps (2024 Q12, official answer C).** Box of mass `m` falling and turning a pulley of mass `M` and radius `R` by a non-slipping string; `y` measured downwards.

1. `mg − S = ma`.
2. `SR = Iα`, `I = ½MR²` for a uniform disc, `α = a/R` → `S = ½Ma`.
3. `mg − ½Ma = ma` → `a = (2/3)g`.
4. `v² = 2ay = (4/3)gy`; `ω = v/R` → `ω² = 4gy/(3R²)`.
5. `ω(y) = (2/R)√(gy/3)` — a square-root curve through the origin.

**Verification.** As `y → 0`, `ω → 0` ✓; `ω` is finite and independent of `m` (the string tension and the weight of the box both scale with `m`) — a strong internal check; `a = (2/3)g < g`, as it must be, because the pulley takes part of the energy ✓.

**Common mistakes.** Drawing `ω ∝ y` (linear) because "the acceleration is constant"; using `S = mg`; forgetting that `ω = v/R` so the curve's axis is `y` for `ω`, not `v`.

**Exam link.** **2024 Q12** (official answer C); the same configuration in the 2025 training papers, Q11 in each (solid cylinder rolling down a 30° incline pulling a 1 kg mass, official answer C, 0.63 m/s), and **2017 Aug Q9** (force on a swing bearing — the same "the tension is not the weight" structure).

### 5.9 Angular momentum conservation in an inelastic impact

**Recognition.** "A bullet embeds in a cylinder", "a block sticks to the end of a rod", "a second disc is placed on top of a spinning disc", "a gymnast catches a bar".

**Method.** Decide the axis, compute `I` before and after, write `I₁ω₁ = I₂ω₂`, and remember that **energy is not conserved** in the collision but may be conserved before and after it.

**Solution steps.**

*Ch11 P5 (rod and block, official answers).* Rod of mass `6m`, length `L`, about one end, released horizontally; at the vertical it hits a block of mass `m` and they move together.
(a) Before: `I₁ = ⅓(6m)L² = 2mL²`; the cm drops `L/2`: `6mg(L/2) = ½(2mL²)ω₁²` → `3mgL = mL²ω₁²` → `ω₁ = √(3g/L)`.
(b) After: `I₂ = I₁ + mL² = 3mL²`; `I₁ω₁ = I₂ω₂` → `ω₂ = (2/3)ω₁ = (2/3)√(3g/L) = (2/√3)√(g/L)`.

*Ch11 P6 (gymnast, official answers).** Modelled as a uniform rod of length `L`; falls from rest through height `h` without rotating, then catches a stationary horizontal bar.
(a) Energy to just before the catch: `mgh = ½mv²` → `v = √(2gh)`. Angular momentum about the **bar**: the rod's angular momentum about the bar is `m v (L/2)` (the cm is `L/2` from the bar), and after the catch it is `Iω = (1/3)mL² ω`:
`(L/2) m √(2gh) = (1/3)mL² ω` → `ω = (3/(2L))√(2gh)`.
(b) Then the gymnast swings up to the vertical handstand: `½Iω² = mg(L/2)` → `½(1/3)mL²ω² = mgL/2` → `ω² = 3g/L`. Substituting `ω² = 9(2gh)/(4L²)`: `9·2gh/(4L²) = 3g/L` → `18gh = 12gL` → `h = (2/3)L`.

**Verification.** Ch11 P5: `ω₂ < ω₁` ✓ (the energy is *not* conserved in the impact: `K_before = ½(2mL²)ω₁² = 3mgL` and `K_after = ½(3mL²)ω₂² = 2mgL`, so one third of the kinetic energy is dissipated — a large but correct inelastic loss). Ch11 P6: `h = (2/3)L` is independent of `g` ✓ (a strong check — the `g` cancels, as it must when both the fall and the rise are gravitational); `h = (2/3)L < L` so the fall height is less than the rod length, which is sensible.

**Common mistakes.** Conserving energy through the impact (it is inelastic — that is the whole point); conserving linear momentum (the pivot/bar force is external); forgetting that the pivot force does no *torque* about the pivot but does exert a large *force*; using `L/2` instead of `L` as the cm's distance from the bar in the gymnast problem; forgetting the block's own contribution `mL²` to `I₂`.

**Exam link.** **Ch11 P5**, **Ch11 P6**, **2017 May Q10** (bullet speed from the post-collision `ω`, official answer B), **2017 May Q11** (turning-point height angle, official answer C), **2024 Q13** and the 2025 training papers (disc on disc, official answer D, `I₂ = (2/3)I₁`).

### 5.10 Torque balance about a chosen pivot, and "which forces produce a torque about this point?"

**Recognition.** "Which forces generate a torque about the contact point with the slope?" or "the stick rests on a finger; find the angle". The trick is that the *axis* is given and you must pick the forces whose lines of action miss it.

**Method.** For each force, draw its line of action; the torque about the chosen point is zero **iff** the line of action passes through that point. For a pivot on a body, sum the torques of the forces that do not pass through it and set the sum to zero (or to `Iα`).

**Solution steps (Ch11 P7, official answers a: A and D; b: A and C).** Homogeneous cylinder of mass `m`, radius `r`, on a rough slope of angle `θ`, with a string wound round it and fastened to a wall.

(a) Axis through the **contact point with the slope**: the normal force and the friction both act *at* that point → zero torque. The **gravitational force** acts at the cm, one radius above the contact point → non-zero torque. The **tension** in the string acts along the string, tangent to the cylinder → non-zero torque. → **A and D**.
(b) Axis through the **contact point with the string**: the tension acts there → zero torque. The normal force is perpendicular to the slope and its line of action passes through the cm and *not* through the string's contact point → non-zero torque. Friction acts at the slope contact point, at distance `2r` from the string's contact point → non-zero torque. Gravity acts at the cm → non-zero torque. → **A and C** (official answer).

**Verification.** The two answers are *different sets*, which is the point of the question: changing the axis changes which torques are non-zero. A force's torque about a point is zero exactly when the point lies on the force's line of action — a statement independent of the body's motion.

**Common mistakes.** Assuming that "the normal force does no work, so it does no torque" (it has zero torque only about points on its line of action); forgetting that friction, which acts at the slope contact point, has a long lever arm about the string contact point; treating "which forces produce a torque" as "which forces cause the rotation" (about the cm, for instance, the tension's torque is balanced by friction's).

**Exam link.** **Ch11 P7** (official answers a and b); **2017 Aug Q10** (thin stick on a finger — the horizontal force's arm is `L cos θ` and the weight's arm is `(L/2) sin θ`, official answer D); **Dec 2025 Q9** (torque from pairs of forces including oblique pulls).

### 5.11 The paint roller pushed up a wall (rolling + friction constraint)

**Recognition.** "A roller is pushed up a vertical wall by a rod at angle `θ`; it rolls without slipping; find its acceleration and the condition on `μ_s`."

**Method.** Draw the free-body diagram (four forces: `F`, `mg`, `n`, `f`), write the horizontal and vertical translational equations, the rotational equation about the cm, and the rolling constraint; then impose `f ≤ μ_s n`.

**Solution steps (Ch11 P4, official answers).** Solid cylinder, mass `m`, radius `R`, `I = ½mR²`; force `F` at angle `θ` above the horizontal; `x` horizontal into the wall, `y` vertical up.

1. N2(x): `n = F cos θ`.
2. N2(y): `ma = F sin θ − f − mg`.
3. RN2(cm): `fR = Iα = ½mR²α`.
4. Rolling constraint: `a = Rα`.
5. Substitute (4) into (3): `fR = ½mR²(a/R)` → `f = ½ma`.
6. Insert into (2): `ma = F sin θ − ½ma − mg` → `(3/2)ma = F sin θ − mg` → **`a = (2/3)(F sin θ/m − g)`**.
7. `f = ½ma = (1/3)(F sin θ − mg)`.
8. No-slip condition: `f ≤ μ_s n` → `μ_s ≥ f/n = (1/3)(F sin θ − mg)/(F cos θ)` → **`μ_s ≥ (1/3)(tan θ − mg/(F cos θ))`**.

**Verification.** `a = (2/3)(F sinθ/m − g)`: if `F sin θ = mg` the roller has zero acceleration ✓ (the push exactly balances the weight, and the friction is then zero ✓); the result is independent of `R`, as expected for a solid cylinder (the `R` cancels between `I` and the rolling constraint) ✓; dimensional: `F/m` is m s⁻² ✓.

**Common mistakes.** Putting the friction in the wrong vertical direction (it acts **down** the wall for a roller being pushed **up** and rolling up — the wall's friction must supply the torque for the rotation while the roller climbs); forgetting the `−mg` term; forgetting the `cos θ` in `n`.

**Exam link.** **Ch11 P4** (official answers a–c); the exam-prep lecture item 12 (grinding wheel, friction torque) and **2017 Aug Q9** (bearing force on a swing, where the same "friction must supply the torque" logic appears).

### 5.12 Reading an angular-momentum or lever-arm diagram

**Recognition.** "Compute the angular momentum of these four particles about the origin", "which of these force pairs produces the larger torque".

**Method.** For each particle, draw the **velocity line** and drop the perpendicular from the origin; the length of that perpendicular is `r⊥`, and `L = m v r⊥` (the component of `p` perpendicular to `r⊥` is the whole of `p` only if `v ⊥ r⊥`, which holds when `r⊥` is perpendicular to the velocity line). Sum the signed contributions.

**Solution steps (Dec 2024 Q10, official answer B, C, F, G, J, L).** Four masses with different speeds about a fixed origin; the correct options correspond to computing `m v r⊥` with the **perpendicular** distance rather than `|r| |v|`.

**Verification.** `L` is invariant under shifting the origin *if* the total linear momentum of the system is zero — otherwise `L` changes by `r₀ × p_total`. This is a standard check and a standard trap.

**Common mistakes.** Multiplying `|r|` by `|v|` instead of using the perpendicular arm (this is the documented trap for this question); forgetting that `L` is a **vector** and that contributions must be added with signs; confusing `L` with `Iω` when the mass distribution is not a rigid body about that axis.

**Exam link.** **Dec 2024 Q10** (official answer B, C, F, G, J, L — a multi-select question, and the paper's own recommendation is a **moment-arm visualiser**); **Dec 2025 Q9** (torque from pairs of forces with oblique pulls, official key not published in the paper file).

---
## 6. Common misconceptions and traps

1. **"The moment of inertia belongs to the body."** Wrong — it belongs to the *body and the axis together*. A thin ring has `I = MR²` about its symmetry axis and `½MR²` about a diameter through its centre. Correct statement: always state the axis with `I`; if the axis is not given, the question is not well posed.

2. **"Mass measures how hard something is to rotate."** Wrong — `I` does. A thin hoop of mass `M` and radius `R` is twice as hard to spin up as a solid disc of the same `M` and `R`, because the hoop's mass sits entirely at radius `R` (`⟨r²⟩ = R²`) while the disc's is spread over the area (`⟨r²⟩ = R²/2`). Correct statement: the rotational inertia is `I = Σ m r²`, so it is the *distribution* of mass, weighted by `r²`, that resists rotation.

3. **"A force through the centre of mass cannot affect the rotation."** Only true about the centre of mass. About any other axis the same force has a full lever arm. Correct statement: the torque is `F` times the *perpendicular distance from the chosen axis to the force's line of action*.

4. **"The strongest force gives the biggest torque."** Wrong. `τ = Fℓ` depends on the lever arm as much as on the force. Correct statement: torque is `r F sin φ`; a force along the radius gives zero torque however large it is, and a small tangential force at a large radius can beat a huge force near the axis. This is the trap in **Dec 2025 Q9**.

5. **"The lever arm is just the distance `r` from the axis to the point of application."** Wrong — that is only true when `F` is perpendicular to `r`. Correct statement: the lever arm is the **perpendicular distance from the axis to the line of action of the force**, `ℓ = r sin φ`.

6. **"Static friction does work, so I can't use energy methods for rolling bodies."** Wrong in pure rolling: the contact point is instantaneously at rest, so friction does zero work and the energy method is exact. Correct statement: friction is *dynamically* essential (it supplies the torque) but *energetically* irrelevant in pure rolling.

7. **"The bottom of a rolling wheel moves backwards."** Wrong. The contact point is instantaneously at rest; the material point that was at the bottom has moved forward by the wheel's translation. Correct statement: the velocity of a rim point is the vector sum `v_cm + ω × r`, not `v_cm` alone.

8. **"Rolling without slipping means `v_cm = ωR`."** It means `v_cm = ωR` *with the correct sign*; the two can have opposite senses. Correct statement: the rolling constraint is about the *contact point*, `v_contact = v_cm + ω × r_contact = 0`.

9. **"A falling mass always pulls with its full weight `mg` on the string."** Wrong when the driver has inertia. Correct statement: `S < mg` for a falling box driving a massive pulley, because part of `mg` goes into spinning the pulley up: `mg − S = ma`, `SR = Iα`, `a = Rα`. The 2025 training Q11 answer (0.63 m/s) is entirely built on this.

10. **"If the angular acceleration is constant, `ω` is proportional to the distance travelled."** Wrong. `ω ∝ t`, and the *distance* `y ∝ t²`, so `ω ∝ √y`. Correct statement: for constant `α`, `ω² = ω₀² + 2αΔθ`; starting from rest, `ω = √(2αy)`. **2024 Q12** is exactly this trap (official answer C, a square-root curve).

11. **"Angular momentum is conserved because the collision was elastic."** Wrong — angular momentum is conserved because the **net external torque** about the axis was zero. Correct statement: `dL/dt = τ_ext`; with `τ_ext = 0`, `L` is conserved *whatever happens to the energy*. Inelastic collisions conserve `L` and destroy energy.

12. **"If the pivot holds the rod still, linear momentum is also conserved."** Wrong — the pivot force is an external force on the rod, so the linear momentum balance fails. Correct statement: a *constraint* that removes linear momentum still allows angular momentum about the constraint point to be conserved, because the constraint force acts at the axis and therefore exerts no torque about it.

13. **"Energy is conserved in the gymnast problem, so I can skip the angular-momentum step."** Wrong. Energy is conserved *before* and *after* the catch but **not during** it; the catch is a completely inelastic collision. Correct statement: use energy to get the speed before the catch, angular momentum *about the bar* to get `ω` after the catch, then energy again for the rise to the handstand (Ch11 P6).

14. **"Angular momentum is `mvr`."** Only when `v ⊥ r`. Correct statement: `L = m v r⊥` where `r⊥` is the perpendicular distance from the origin to the **line of motion** of the mass. This is the documented trap for **Dec 2024 Q10**.

15. **"A gyroscope falls because gravity pulls on its rim."** Wrong. Gravity's torque is horizontal and perpendicular to the spin angular momentum, so it turns the axle rather than tipping it. Correct statement: `dL/dt = τ` with `τ ⊥ L` means `|L|` is unchanged and its direction sweeps around — that is precession, and it is *slower* the faster the wheel spins (`Ω = F_g r/(Iω)`).

16. **"More mass makes a rolling body accelerate faster down a slope."** Wrong — more mass changes nothing in `a = g sinθ/(1 + I/(MR²))` because both the driving term and the inertia scale with `M`. Correct statement: the slope acceleration depends only on the *shape* (the dimensionless ratio `I/(MR²)`), not on the mass or the size.

17. **"The angular velocity of the cm matters; the rotation of the body is what counts."** For a rolling body, both energies contribute: `K = ½Mv_cm² + ½I_cm ω²`. Correct statement: for a solid cylinder, `½Iω² = ¼Mv²`, so a quarter of the kinetic energy is rotational and omitting it changes 0.63 m/s into ≈0.70 m/s — the exact distractor in the 2025 training papers.

18. **"A uniform rod pivoted at its end and one pivoted at its centre have the same `I`."** Wrong: `⅓ML²` versus `(1/12)ML²`, a factor 4. Correct statement: moving the axis from the centre to the end adds `M(L/2)²` by the parallel-axis theorem, so `(1/12 + 1/4)ML² = ⅓ML²`.

19. **"A hole in a cylinder adds to the moment of inertia because the hole has its own axis."** Wrong — removing mass always *reduces* `I` about the original axis (for the same `M` before removal). Correct statement: `I_holed = I_complete − I_hole`, where `I_hole` is computed about the *original* axis using the parallel-axis theorem (Ch10 P2, official answer C, `I = (415/24)MR²`).

20. **"The rpm number is the angular velocity."** Wrong. Correct statement: `ω [rad/s] = 2π n [rev/min] / 60`. A wheel at 180 rpm has `ω = 6π ≈ 18.85 rad/s`; skipping the conversion turns Ch11 P2's answer from 2.6 s into 0.27 s.

21. **"Torque is a force, so its units are newtons."** Wrong. Correct statement: `τ` has units `N·m` and dimensions `M L² T⁻²`; power is `τω` in watts and work is `τΔθ` in joules.

22. **"A body on a frictionless slope just slides down."** For a *cylinder with a string wound round it and fastened to a wall*, the string is what couples the translation to the rotation. Correct statement: on a smooth slope with the string attached, `ma_x = mg sinθ − S` and `½mr²α = −Sr` with the geometric relation `a_x = −rα`, giving `a_x = (2/3)g sinθ` (Ch11 P7d) — **not** `g sinθ`, because the string takes part of the driving force.

---

## 7. Calculator specifications

Five calculators. All are built with `Phys.calculator(spec)` per `project/docs/CONVENTIONS.md` §6 and mount into `#calc-slot`. **Every one of them performs its own validation inside `solve()`, as the first statement** — the headless harness (`project/tools/calc_harness.js`) calls `spec.solve(values)` directly, bypassing the browser UI, so `min`/`max` on the fields is only a UI nicety. **In every calculator the first numeric field is a mass, a moment of inertia, a length or a time — never a quantity that may legitimately be negative.**

### 7.1 `rotation-moment-of-inertia`

**Title.** Moment of inertia of a body, and of a parallel axis.

**Governing equation.** `I_cm = c M R²` (shape factor table) and `I_P = I_cm + M d²`.

**Input fields** (in this order; `min`/`max` are the UI bounds, and `solve()` re-checks each one):

| # | key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|---|
| 1 | `M` | Total mass | kg | 2.0 | 0.1 | 0.001 … 10 000 |
| 2 | `shape` | Body shape | — | `solid-cylinder` | — | select, 7 options |
| 3 | `R` | Characteristic length (radius, or half-width for a plate, half-length for a rod) | m | 0.50 | 0.01 | 0.001 … 1000 |
| 4 | `R1` | Inner radius (hollow cylinder only) | m | 0.30 | 0.01 | 0.001 … 1000 |
| 5 | `b` | Second side of the plate (plate only) | m | 0.40 | 0.01 | 0.001 … 1000 |
| 6 | `axis` | Axis | — | `through-centre` | — | select, 3 options |
| 7 | `d` | Offset of the axis from the centre of mass | m | 0.25 | 0.01 | 0 … 1000 |

`shape` options and their shape factors / geometry:
`solid-cylinder` (`c = ½`, radius `R`); `hollow-cylinder` (`I = ½M(R1² + R2²)` with `R2 = R`); `thin-ring` (`c = 1`, radius `R`); `solid-sphere` (`c = ⅖`, radius `R`); `hollow-sphere` (`c = ⅔`, radius `R`); `plate` (`I = (1/12)M((2R)² + b²)`, sides `2R` and `b`, axis ⊥ through the centre); `rod` (`I = (1/12)M(2R)²` about the centre, length `2R`).

`axis` options: `through-centre` (no shift), `through-end` (shift `d` = the body's half-length: `R` for a rod, `R` for a plate, and for a cylinder/sphere the "end" is not defined so this option is rejected), `offset` (shift by the entered `d`).

**Unknown solved for.** The moment of inertia `I` about the requested axis, in `kg·m²`.

**Solve algorithm.** (1) Validate `M > 0` and that every dimension used by the chosen shape is `> 0`; reject `R1 ≥ R` for the hollow cylinder. (2) Look up the shape factor `c` (or the explicit formula for the hollow cylinder and the plate). (3) Compute `I_cm`. (4) If the axis is `through-end`, set the shift to the body's half-length; if `offset`, use `d`. (5) Apply `I = I_cm + M d²` with `d = 0` for `through-centre`. (6) Return.

**Validation rules and the exact error strings.**
- `M ≤ 0` → `"Mass must be a positive number."`
- `R ≤ 0` → `"Characteristic length must be a positive number."`
- `b ≤ 0` when `shape = plate` → `"The second side of the plate must be a positive number."`
- `R1 ≤ 0` or `R1 ≥ R` when `shape = hollow-cylinder` → `"The inner radius must be positive and smaller than the outer radius."`
- `d < 0` → `"The axis offset cannot be negative."`
- `axis = through-end` for a cylinder, ring or sphere → `"A cylinder, ring or sphere has no 'end' axis; use 'Offset' or 'Through centre'."`

**Intermediate steps displayed.** (i) The shape factor or the explicit formula used; (ii) `I_cm` with its numeric value; (iii) the shift distance `d` actually used, with a note when `through-end` overrode the entered `d`; (iv) the parallel-axis arithmetic `I = I_cm + M d²`; (v) the dimension check `[kg m²]`.

**Explanation of method (shown under the calculator).** "Look the shape's moment of inertia up about its centre of mass, then move the axis with the parallel-axis theorem: `I_P = I_cm + M d²`. The `M d²` term is always an *increase*. Never subtract: a body with a hole is handled by computing the complete body and the missing piece and subtracting those, which is the route used in Chapter 10 Problem 2."

**Verification.** Dimensional: the result is reported with `[kg·m²]` and the check line prints it. Limiting case: `d = 0` returns `I_cm` unchanged. Monotonicity: `I(d)` is a parabola in `d` with minimum at `d = 0`; the calculator prints "increasing d raises I" when `d > 0`.

**Worked test case (must reproduce exactly).** `M = 2.0 kg`, `shape = solid-cylinder`, `R = 0.50 m`, `axis = through-centre` → **`I = 0.250 kg·m²`** (`½ × 2.0 × 0.50²`). With `axis = offset`, `d = 0.25 m` → **`I = 0.375 kg·m²`** (`0.250 + 2.0 × 0.25²`). Second test: `shape = rod`, `R = 0.50` (so the rod's length is `2R = 1.0 m`), `M = 2.0`, `axis = through-end` → `I_cm = (1/12)(2.0)(1.0)² = 0.1667`, the end shift is the half-length `d = R = 0.50`, so **`I = 0.1667 + 2.0 × 0.50² = 0.6667 kg·m²`**, which is exactly `⅓ML² = (1/3)(2.0)(1.0)²` (the same `1/3` end value the official Chapter 10 Problem 3 and Chapter 11 Problem 5 solutions use).

### 7.2 `rotation-torque-and-alpha`

**Title.** Torque, angular acceleration and power from a force, a lever arm and an angle.

**Governing equation.** `τ = r F sin φ`, `α = τ/I`, `P = τω`.

**Input fields.**

| # | key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|---|
| 1 | `I` | Moment of inertia about the axis | kg·m² | 2.0 | 0.1 | 0.0001 … 10 000 |
| 2 | `F` | Force magnitude | N | 10.0 | 0.5 | 0 … 10 000 000 |
| 3 | `r` | Distance from the axis to the point of application | m | 0.25 | 0.01 | 0 … 1000 |
| 4 | `phi` | Angle between `r` and `F` | ° | 90.0 | 1 | 0 … 360 |
| 5 | `omega` | Angular speed (for the power) | rad/s | 0.0 | 0.1 | 0 … 10 000 |

**Unknown solved for.** `τ` (N·m), `α` (rad/s²), and `P` (W).

**Solve algorithm.** (1) Validate `I > 0`, `F ≥ 0`, `r ≥ 0`, `0 ≤ φ ≤ 360`, `ω ≥ 0`. (2) Convert `φ` from degrees to radians. (3) `τ = r F sin φ`. (4) `α = τ/I`. (5) `P = τω`. (6) Also report the lever arm `ℓ = r sin φ` and note the special cases `φ = 0°` and `φ = 180°` (torque zero).

**Validation rules and error strings.**
- `I ≤ 0` → `"The moment of inertia must be a positive number."`
- `F < 0` → `"The force magnitude cannot be negative."`
- `r < 0` → `"The lever-arm distance cannot be negative."`
- `φ < 0 || φ > 360` → `"The angle must be between 0 and 360 degrees."`
- `ω < 0` → `"The angular speed cannot be negative."`

**Intermediate steps displayed.** (i) `φ` in radians; (ii) the lever arm `ℓ = r sin φ`; (iii) `τ = r F sin φ` with numbers; (iv) `α = τ/I`; (v) `P = τω`; (vi) a dimensional check line `[kg m² s⁻²]` for `τ`.

**Explanation of method.** "Torque is force times the *perpendicular* lever arm, not the raw distance: `τ = r F sin φ = F ℓ`. The angle matters — a pull along the radius (`φ = 0°`) spins nothing, and a pull at right angles (`φ = 90°`) gives the maximum `F r`. Once the torque is known, `α = τ/I` is the rotational Newton's second law: the same `I` that sets the body's rotational inertia sets how hard it is to spin up."

**Verification.** Dimensional: `τ` in N·m; `α = τ/I` in rad/s². Limiting cases printed automatically: `φ = 0°` → `τ = 0`, `α = 0`; `φ = 90°` → `τ = rF`; `F = 0` → `τ = 0`, `P = 0`.

**Worked test case (must reproduce exactly).** `I = 2.0 kg·m²`, `F = 10.0 N`, `r = 0.25 m`, `φ = 90°`, `ω = 0` → **`τ = 2.50 N·m`**, **`α = 1.250 rad/s²`**, `P = 0 W`. With `φ = 0°` → `τ = 0`. With `φ = 30°` → `τ = 1.25 N·m`, `α = 0.625 rad/s²`. Cross-check against Ch11 P3: two cylinders of equal mass `m` at radii `2r` and `r` with equal `α` give `F₁ = 2F₂` — reproduced by entering `I₁ = ½m(2r)²`, `I₂ = ½mr²` and comparing `F = Iα/r`.

### 7.3 `rotation-rolling-speed`

**Title.** Which rolling body is it? — the shape factor `c` from a measured speed.

**Governing equation.** `c = 2gH/v² − 1` with `I = cMR²` and the rolling constraint `ω = v/R`.

**Input fields.**

| # | key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|---|
| 1 | `M` | Mass of the body | kg | 0.45 | 0.01 | 0.001 … 10 000 |
| 2 | `R` | Rolling radius | m | 0.37 | 0.01 | 0.001 … 1000 |
| 3 | `H` | Height difference | m | 1.80 | 0.05 | 0.001 … 10 000 |
| 4 | `v` | Speed at the bottom | m/s | 4.55 | 0.01 | 0.001 … 10 000 |
| 5 | `g` | Gravitational acceleration | m/s² | 9.81 | 0.01 | 0.1 … 100 |

**Unknown solved for.** The shape factor `c = I/(MR²)` and the list of shapes whose `c` is compatible with the measurement.

**Solve algorithm.** (1) Validate `M > 0`, `R > 0`, `H > 0`, `v > 0`, `g > 0`. (2) `c = 2gH/v² − 1`. (3) Compare `c` against the table `{thin ring: 1, thick ring (inner R/2): 0.625, solid cylinder: 0.5, solid sphere: 0.4, hollow sphere: 0.667}`. (4) Mark the compatible shapes; if none is within 10 % of `c`, say so explicitly and report the closest.

**Validation rules and error strings.**
- `M ≤ 0` → `"The mass must be a positive number."`
- `R ≤ 0` → `"The rolling radius must be a positive number."`
- `H ≤ 0` → `"The height difference must be a positive number."`
- `v ≤ 0` → `"The speed must be a positive number."`
- `g ≤ 0` → `"Gravitational acceleration must be a positive number."`
- `c` outside `[0, 1]` → the result is still returned but a `warning` is attached: `"c = ... is outside the physical range 0…1 for a body of radius R — check the numbers."`

**Intermediate steps displayed.** (i) `MgH`; (ii) `½Mv²`; (iii) the rotational term `½Iω²` with `ω = v/R`; (iv) the rearrangement `c = 2gH/v² − 1` with the substituted numbers; (v) the candidate table with each `c` and a tick or a cross; (vi) the note that the speed interval `[v_min, v_max]` gives the *interval* `c ∈ [2gH/v_max² − 1, 2gH/v_min² − 1]`.

**Explanation of method.** "Rolling down a slope, the gravitational potential energy is shared between translation and rotation. Write the inertia as `I = cMR²` with `c` unknown — `c` is the dimensionless fingerprint of the shape. Then `MgH = ½Mv² + ½cMR²(v/R)² = ½Mv²(1 + c)`, so `c = 2gH/v² − 1`. Measure the speed, get `c`, and look up the shape. With an *uncertain* speed, use both ends of the interval: every shape whose `c` lies inside the resulting interval is admissible."

**Verification.** Dimensional: `c` is dimensionless (the `gH/v²` is dimensionless) ✓. Limiting case: a body sliding without rotating would give `c = 0`, and a thin ring gives `c = 1`; the calculator reports when the measured `c` is outside `[0, 1]`. Cross-check: the speed of a solid cylinder (`c = 0.5`) must be `√(2gH/1.5)`, i.e. smaller than the sliding speed `√(2gH)`.

**Worked test case (must reproduce exactly).** `M = 0.45 kg`, `R = 0.37 m`, `H = 1.8 m`, `v = 4.40 m/s`, `g = 9.82 m/s²` → **`c = 0.826 ≈ 0.83`**; with `v = 4.70 m/s` → **`c = 0.600`**. The interval `[0.60, 0.83]` admits **the thick ring with inner radius `R/2` (`c = 0.625`) and the hollow thin-walled sphere (`c = 0.667`)** — the official answer **B and E** for Chapter 10 Problem 4. With `g = 9.81` the upper endpoint is 0.824 instead of 0.83 and the admissible set is unchanged.

### 7.4 `rotation-angular-momentum-collision`

**Title.** Inelastic coupling of two rotating bodies: the common final angular speed.

**Governing equation.** `I₁ω₁ = I₂ω₂` with `I₂ = I₁ + I_added`, i.e. `ω₂ = I₁ω₁/(I₁ + I_added)`.

**Input fields.**

| # | key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|---|
| 1 | `M1` | Mass of the first body | kg | 2.0 | 0.1 | 0.001 … 10 000 |
| 2 | `R1` | Radius of the first body | m | 0.20 | 0.01 | 0.001 … 1000 |
| 3 | `omega1` | Initial angular speed | rad/s | 10.0 | 0.1 | 0 … 10 000 |
| 4 | `M2` | Mass of the second body | kg | 1.0 | 0.1 | 0.001 … 10 000 |
| 5 | `R2` | Radius of the second body | m | 0.15 | 0.01 | 0.001 … 1000 |
| 6 | `k` | Target common speed as a fraction of `ω₁` | 1 | 0.60 | 0.01 | 0.05 … 1 |

Both bodies are solid discs, `I = ½MR²`.

**Unknown solved for.** (a) `ω₂` for the two discs as entered; (b) the added inertia `I₂` that would produce the target ratio `k`; (c) the kinetic energy before and after, and the fraction lost.

**Solve algorithm.** (1) Validate `M1, M2 > 0`, `R1, R2 > 0`, `0 < k ≤ 1`. (2) `I₁ = ½M₁R₁²`, `I₂ = ½M₂R₂²`. (3) `ω₂ = I₁ω₁/(I₁ + I₂)`. (4) `K_before = ½I₁ω₁²`, `K_after = ½(I₁+I₂)ω₂²`, `loss = (K_before − K_after)/K_before`. (5) Invert for the target: `I_target = I₁(1/k − 1)`, and the corresponding disc radius `R_target = √(2I_target/M₂)`. (6) Report.

**Validation rules and error strings.**
- `M1 ≤ 0` → `"The mass of the first body must be a positive number."`
- `M2 ≤ 0` → `"The mass of the second body must be a positive number."`
- `R1 ≤ 0` → `"The radius of the first body must be a positive number."`
- `R2 ≤ 0` → `"The radius of the second body must be a positive number."`
- `omega1 < 0` → `"The initial angular speed cannot be negative."`
- `k ≤ 0 || k > 1` → `"The target speed ratio must be between 0 and 1 — the common speed cannot exceed the initial speed."`

**Intermediate steps displayed.** (i) `I₁` and `I₂`; (ii) `L_before = I₁ω₁`; (iii) the equation `I₁ω₁ = (I₁ + I₂)ω₂`; (iv) `ω₂`; (v) `K_before`, `K_after` and the percentage lost; (vi) the inversion `I_target = I₁(1/k − 1)` with the resulting radius; (vii) the warning that energy is **not** conserved in the impact.

**Explanation of method.** "When two bodies rotate about the same axis and stick together, angular momentum about that axis is conserved provided the external torque is negligible (the axle reaction acts *on* the axis and so exerts no torque about it). Kinetic energy is **not** conserved — the slipping contact dissipates it as heat. The ratio `k = ω₂/ω₁` fixes the ratio of the inertias: `I₂/I₁ = (1 − k)/k`."

**Verification.** Dimensional: `ω₂` in rad/s; `I` in kg·m². Limiting case: `k → 1` gives `I_target → 0` (nothing added) ✓; `k → 0` requires an infinite `I₂` ✓. Energy check: `K_after < K_before` always, and the calculator prints the loss fraction, which must be in `(0, 1)`.

**Worked test case (must reproduce exactly).** `M1 = 2.0 kg`, `R1 = 0.20 m`, `ω₁ = 10.0 rad/s`, `M2 = 1.0 kg`, `R2 = 0.15 m` → `I₁ = 0.0400 kg·m²`, `I₂ = 0.01125 kg·m²`, **`ω₂ = 7.805 rad/s`**, `K_before = 2.000 J`, `K_after = 1.561 J`, **21.95 % of the kinetic energy lost** (the loss fraction for two solid discs is `I₂/(I₁+I₂) = 0.2195`, a useful closed form). Target `k = 0.60` → `I_target = I₁(1/0.6 − 1) = (2/3)I₁ = 0.02667 kg·m²` → `R_target = 0.2309 m` for `M₂ = 1.0 kg`. This is the official answer **D** (`I₂ = ⅔I₁`) for **2024 Q13** and for Q12 of the 2025 training papers.

### 7.5 `rotation-physical-pendulum`

**Title.** Physical pendulum: natural frequency, period and angular acceleration.

**Governing equations.** `ω₀ = √(mgd/I_p)`, `T = 2π√(I_p/(mgd))`, `α(θ) = (mgd/I_p) sin θ`.

**Input fields.**

| # | key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|---|
| 1 | `m` | Mass of the body | kg | 2.0 | 0.1 | 0.001 … 10 000 |
| 2 | `Ip` | Moment of inertia about the pivot | kg·m² | 0.2222 | 0.0001 | 0.0001 … 10 000 |
| 3 | `d` | Distance from the pivot to the centre of mass | m | 0.50 | 0.01 | 0.001 … 1000 |
| 4 | `theta` | Angle from the downward vertical (for `α`) | ° | 30.0 | 1 | 0 … 360 |
| 5 | `g` | Gravitational acceleration | m/s² | 9.81 | 0.01 | 0.1 … 100 |

**Unknown solved for.** `ω₀` (rad/s), `T` (s), `α(θ)` (rad/s²), and the restoring torque `τ(θ) = −mgd sin θ` (N·m).

**Solve algorithm.** (1) Validate `m > 0`, `Ip > 0`, `d > 0`, `g > 0`, `0 ≤ θ ≤ 360`. (2) `ω₀ = √(mgd/Ip)`. (3) `T = 2π/ω₀`. (4) `α = ω₀² sin θ` (with `θ` in radians). (5) `τ = −mgd sin θ`. (6) Report, and additionally report the equivalent simple-pendulum length `L_eq = Ip/(m d)` for comparison.

**Validation rules and error strings.**
- `m ≤ 0` → `"The mass must be a positive number."`
- `Ip ≤ 0` → `"The moment of inertia must be a positive number."`
- `d ≤ 0` → `"The distance to the centre of mass must be a positive number."`
- `g ≤ 0` → `"Gravitational acceleration must be a positive number."`
- `θ < 0 || θ > 360` → `"The angle must be between 0 and 360 degrees."`

**Intermediate steps displayed.** (i) `mgd`; (ii) `ω₀ = √(mgd/Ip)`; (iii) `T = 2π/ω₀`; (iv) `sin θ` and `α`; (v) the restoring torque; (vi) the equivalent length `L_eq = Ip/(md)`; (vii) the note that `α = 0` at `θ = 0` and `θ = 180°` and is maximal at `θ = 90°`.

**Explanation of method.** "A physical pendulum is a rigid body on a pivot, not a point mass on a string. The torque about the pivot is `τ = −mgd sin θ` and the rotational inertia about the pivot is `I_p`, so `I_p α = −mgd sin θ` gives `α = −(mgd/I_p) sin θ` — exactly the equation of a simple pendulum with `ω₀² = mgd/I_p`. Two consequences: the period depends on the *distribution* of mass through `I_p`, not just on `m`, and the angular acceleration vanishes when the centre of mass is directly below the pivot, so `α` is **zero at the bottom**, not maximal."

**Verification.** Dimensional: `mgd/Ip` → s⁻² ✓; `T` in s ✓. Limiting case: `Ip → m d²` (a point mass at distance `d`) gives `ω₀ = √(g/d)` and `T = 2π√(d/g)`, the simple pendulum ✓ — the calculator prints this comparison. Sign check: `α` has the opposite sign to `θ` for `0 < θ < 180°`, i.e. the restoring direction ✓.

**Worked test case (must reproduce exactly).** `m = 2.0 kg` (a uniform rod of length `1.0 m` pivoted at one end), `Ip = 0.6667 kg·m²` (from `I_cm = (1/12)(2.0)(1.0)² = 0.1667` plus the shift `m(L/2)² = 0.5000`), `d = 0.50 m`, `θ = 30°`, `g = 9.81 m/s²` → **`ω₀ = 3.836 rad/s`**, **`T = 1.638 s`**, **`α = 7.358 rad/s²`** (restoring, `−7.358` in the sign convention of §2.7), `L_eq = 0.6667 m`. At `θ = 0°` the calculator must return `α = 0` — the key fact behind **2017 Aug Q11** (official answer A).

---
## 8. Simulation specifications

Three canvas simulations, all built on `Phys.canvasStage(canvas, opts)` and `Phys.animate((dt, t) => {...}, () => {...})` per `project/docs/CONVENTIONS.md` §7. Every one uses a **fixed-timestep accumulator** (not a raw variable `dt`), integrates with a proper method, and **shows the analytic solution alongside the numerical one** wherever one exists. All read-outs use the shared `.sim-readout` class.

### 8.1 `rotation-rolling-lab` — rolling shapes down a ramp

**Purpose.** Let the student *see* that the shape of a rolling body — not its mass — decides how fast it accelerates down a slope, and that the rotational kinetic energy is a real, visible share of the total.

**Governing equations.**

$$a = \frac{g\sin\theta}{1 + I_{\mathrm{cm}}/(MR^2)}, \qquad \alpha = \frac{a}{R}, \qquad v_{\mathrm{cm}} = a t, \qquad \omega = \alpha t$$

$$K_{\mathrm{trans}} = \tfrac12 Mv_{\mathrm{cm}}^2, \qquad K_{\mathrm{rot}} = \tfrac12 I_{\mathrm{cm}}\omega^2$$

**Model assumptions.** Rigid body; a circular body of constant radius `R`; pure rolling (no slip, no rolling resistance); a straight incline of angle `θ`; uniform gravity `g`; the body starts from rest; contact with the incline is modelled as a no-slip constraint, not as a friction law.

**Adjustable parameters (with ranges).**

| Parameter | Range | Default |
|---|---|---|
| Shape | select: solid cylinder, thin ring, solid sphere, hollow sphere, solid disc (same as cylinder) | solid cylinder |
| `M` mass | 0.05 … 50 kg | 1.0 kg |
| `R` radius | 0.02 … 1.0 m | 0.15 m |
| `θ` incline angle | 1 … 89 ° | 20 ° |
| `g` | 1 … 30 m/s² | 9.81 m/s² |
| Simulation time | 0 … 10 s | 5 s |

**What is drawn on the canvas.** A ramp drawn as a thick line at angle `θ` with the horizontal, the body as a circle whose **rotation is visibly rendered** (a marked radius line and a set of spokes that turn), the contact point marked with a small cross, the horizontal and vertical axes drawn with `stage.drawGrid()` and labelled with units, the centre-of-mass velocity vector as an arrow along the ramp, the velocity of the **contact point** drawn as a separate arrow that visibly shrinks to zero length (this is the single most instructive element), the acceleration arrow down the ramp, and a legend box naming: body (shape), centre-of-mass velocity, contact-point velocity, ramp normal. Every vector is drawn to the same scale and labelled with its magnitude in m/s.

**What is graphed.** Two time series against `t`: (i) `v_cm(t)` — the **numerical** integration (velocity Verlet on `θ'' = (g sinθ)/(1 + I/(MR²))`) drawn as a solid line and the **analytic** `v = a t` as a dashed line; (ii) the **energy split**, `K_trans(t)` and `K_rot(t)` as two stacked filled areas on a second small canvas, with the constant ratio `K_rot/K_trans = I/(MR²)` printed.

**Analytic comparison shown.** The numerical `v_cm(t)` curve is overlaid with the analytic straight line `v = at`, and the maximum relative deviation over the run is printed (must stay below ~0.5 % with the chosen step). The energy split is checked against the closed form `K_rot/K_trans = I/(MR²)`.

**Interpretation text (shown under the canvas).** "Every body here has the same mass and the same radius, yet the solid cylinder reaches the bottom before the thin ring does. The reason is the rotational kinetic energy: a thin ring must put all of its mass at radius `R` to spin up, so `½Iω²` takes a larger share of the available `MgH`, and less is left for translation. For the solid cylinder `I/(MR²) = ½`, so a quarter of the kinetic energy is rotational and `a = (2/3)g sinθ`; for the ring `I/(MR²) = 1`, so half is rotational and `a = (½)g sinθ`. The mass cancels entirely — change `M` and nothing happens."

**Exercises and exam questions illustrated.** **Ch10 P4** (the shape factor `c` from a measured speed — the simulation's `c` readout is exactly the quantity P4 asks for); **2017 Aug Q9** (rotational energy and the cm of a compound body); the 2025 training papers' **Q11** (solid cylinder rolling down a 30° incline while pulling a 1 kg mass, official answer C, 0.63 m/s — the simulation can be set to that geometry and the student can verify the string tension is *not* `mg`).

### 8.2 `rotation-angular-momentum-collision` — bullet into a rod, disc onto disc

**Purpose.** Show, live and simultaneously, that **angular momentum is conserved while kinetic energy is not** in an inelastic impact, and that the conserved quantity is angular momentum *about a chosen axis*, not about the centre of mass.

**Governing equations.**

$$I_1\omega_1 = I_2\omega_2 \quad\text{(no external torque about the axis)}$$

$$K_{\mathrm{before}} = \tfrac12 I_1\omega_1^2, \qquad K_{\mathrm{after}} = \tfrac12 I_2\omega_2^2, \qquad \Delta K = K_{\mathrm{before}} - K_{\mathrm{after}} \ge 0$$

$$\omega(t) = \omega_1 + \alpha t, \qquad \alpha = \frac{\tau_{\mathrm{ext}}}{I}$$

**Model assumptions.** The rod rotates freely about a frictionless, fixed pivot; the impact is instantaneous (the external torque impulse during it is neglected); the projectile embeds (perfectly inelastic); the pivot exerts a force but **no torque about itself**; the rod's inertia about the pivot is `⅓ML²`; the projectile is treated as a point mass.

**Adjustable parameters (with ranges).**

| Parameter | Range | Default |
|---|---|---|
| Projectile mass `m` | 0.01 … 5 kg | 0.05 kg |
| Projectile speed `v` | 1 … 500 m/s | 200 m/s |
| Impact distance from the pivot `l` | 0.05 … 2.0 m | 0.5 m |
| Rod mass `M` | 0.1 … 20 kg | 2.0 kg |
| Rod length `L` | 0.2 … 4.0 m | 1.0 m |
| `g` | 1 … 30 m/s² | 9.81 m/s² |
| "disc onto disc" mode | toggle | off |

**What is drawn on the canvas.** The rod as a bar pivoted at the left end with the pivot marked and labelled, the projectile as a moving dot that travels in and stops dead at the impact point, the impact point marked, the **line of action of the momentum** drawn from the projectile's path to the pivot with the perpendicular arm `r⊥` highlighted (this is the moment-arm geometry), the angular-velocity indicator (a curved arrow around the pivot whose length and label track `ω`), and a legend naming the rod, projectile, pivot, impact point and the `r⊥` arm. In "disc onto disc" mode the canvas instead shows two concentric discs from above, the second one dropped vertically onto the first, and the common final rotation drawn as one combined disc.

**What is graphed.** Two stacked plots against `t`: (i) `ω(t)` — the **numerical** integration of the post-impact rotation (including the gravitational torque `−mg(l/2) sin θ` for the swinging rod) as a solid line and the **analytic** `ω(t) = ω₂ + α t` (small-angle) / the energy-conserving turning-point behaviour as a dashed marker line; (ii) a two-bar energy chart (before and after) showing `ΔK` as the dissipated heat, with the percentage printed.

**Analytic comparison shown.** The post-impact angular speed from the simulation is compared with the closed form `ω₂ = I₁ω₁/I₂`; the turning-point angle is compared with the energy-based value `½I₂ω₂² = mg(l/2)(1 − cos θ_max)`; the simulated `ΔK` is compared with the closed-form `½I₁ω₁² − ½I₂ω₂²`. All three must agree to within the integrator tolerance.

**Interpretation text.** "The projectile's linear momentum is *not* conserved — the pivot supplies a large external impulse — and its kinetic energy is *not* conserved either: the difference is heat and deformation at the impact point. But the angular momentum **about the pivot** is conserved, because the pivot's force acts at the pivot and so exerts no torque about it. Notice that `L` is conserved about the pivot and *not* about the centre of mass: change the axis and the conserved quantity changes."

**Exercises and exam questions illustrated.** **Ch11 P5** (rod + block, official answers `ω₁ = √(3g/L)` and `ω₂ = (2/3)√(3g/L)` — set `M_rod = 6m`, `L`, `m_block = m` at the end and reproduce both); **2017 May Q10** (bullet speed from the post-collision `ω`, official answer B) and **Q11** (turning-point height angle, official answer C) and **Q12** (angular acceleration at the turning point, official answer A); **2024 Q13** and the 2025 training papers' **Q12** (disc on disc, official answer D, `I₂ = (2/3)I₁`); the exam-prep lecture item 6 ("which conservation laws survive?").

### 8.3 `rotation-torque-moment-arm` — the lever-arm visualiser

**Purpose.** Build the physical intuition that the *lever arm*, not the force size, sets the torque; and that angular momentum needs the *perpendicular* distance from the origin to the line of motion. This is the interactive that the December 2024 exam paper itself recommends, and it is the antidote to the December 2025 Q9 misconception.

**Governing equations.**

$$\tau = \mathbf{r}\times\mathbf{F} = rF\sin\varphi = F\,\ell, \qquad \ell = r\sin\varphi$$

$$\mathbf{L} = \mathbf{r}\times\mathbf{p} = m\,\mathbf{r}\times\mathbf{v}, \qquad L = m v r_\perp$$

$$I_p = I_{\mathrm{cm}} + M d^2 \qquad\text{(and the lever arm of the weight about the pivot is } d\sin\theta\text{)}$$

**Model assumptions.** Planar motion in the plane of the screen; a single rigid body; forces applied at marked points; the moment-arm geometry is exact (no small-angle approximation); the simulation does **not** solve the motion of the body — it is a *static* geometry tool — but a slow rotation preview of the resulting angular acceleration is available as an option.

**Adjustable parameters (with ranges).**

| Parameter | Range | Default |
|---|---|---|
| Force magnitude `F` | 0 … 500 N | 50 N |
| Force direction `φ` (from `r`) | 0 … 360 ° | 90 ° |
| Distance `r` from the axis | 0.05 … 2.0 m | 0.50 m |
| Axis position along the rod | 0 … 1 (fraction of `L`) | 0 |
| Body mass `M` | 0.1 … 50 kg | 2.0 kg |
| Body length `L` | 0.2 … 4.0 m | 1.0 m |
| Second-body mass `m` and speed `v` (angular-momentum mode) | 0.1 … 50 kg; 0 … 50 m/s | 1.0 kg; 2.0 m/s |
| Mode | toggle: torque / angular momentum | torque |

**What is drawn on the canvas.** A reference body (a rod or a disc) with the chosen axis drawn as a crosshair and labelled "axis". The force drawn as an arrow at the application point, with its magnitude labelled. The position vector `r` drawn from the axis to the application point, with its length labelled. The **line of action** of the force drawn as a thin dashed line extended past the body, and the **perpendicular lever arm `ℓ`** drawn as a short bold segment from the axis to that line, with `ℓ` labelled. The angle `φ` marked with an arc and labelled. A second panel shows the **perpendicular distance `r⊥`** from the origin to the line of motion of a moving particle, with the velocity arrow and the perpendicular arm `r⊥` drawn and labelled. A legend names every element.

**What is graphed.** A bar chart of `τ` (or `L`) as a function of the swept parameter: in torque mode, `τ` versus `φ` from 0 to 360 °, showing the sine curve with zeros at 0° and 180° and maxima at 90° and 270°; in angular-momentum mode, `L` versus `r⊥` for the moving particle, linear through the origin, with the point corresponding to the current geometry highlighted.

**Analytic comparison shown.** The drawn lever arm `ℓ` is compared numerically with the analytic `r sin φ` (the difference must be < 1e-9 in the model units), and the graph's sine shape is labelled with the analytic function so the student can read off `τ` and check it against the drawn geometry.

**Interpretation text.** "Torque does not care how big the force is; it cares how well the force is geared to the axis. Rotate the force until it points straight at the axis and the torque vanishes even though the force is unchanged. That is why the biggest force in Dec 2025 Q9 is not the one producing the biggest torque. In angular-momentum mode the same picture reappears: `L` depends on the **perpendicular** distance from the origin to the line of motion, not on the distance to the particle. Move the particle along its trajectory and `L` changes only through the perpendicular arm."

**Exercises and exam questions illustrated.** **Dec 2024 Q10** (angular momentum of four masses about a fixed origin, official answer B, C, F, G, J, L — the paper's own recommendation is a moment-arm visualiser); **Dec 2025 Q9** (torque from pairs of forces including oblique pulls); **2017 Aug Q10** (thin stick balanced on a horizontal finger — the horizontal force's arm is `L cos θ` and the weight's arm is `(L/2) sin θ`, official answer D); **Ch11 P7** (which forces produce a torque about a given contact point); **Ch11 P4** (lever arm of the push force relative to the wall normal).

---

## 9. Exercise index

### 9.1 Table of all course exercises

The two course exercise sheets are `Exercises and Solutions/Problems in chapter 10 Physics.pdf` (6 problems) and `Problems in chapter 11 Physics.pdf` (7 problems). The **official answer** column below is the answer from the corresponding `… solutions …` file; where the paper's answer is a letter, the letter is given and the physical result is added.

| id | One-line description | Concept | Required equations | Method | Official answer | Source file |
|---|---|---|---|---|---|---|
| ch10-p1 | Moment of inertia of a three-wing revolving door about its vertical axis | §2.2 | `I = ⅓MR²` (rod about end), `I = Σ I_i` | Add the three wings' inertias about the shared axis | **A**, `I = MR²` | `Problems_in_chapter_10` + `…solutions` |
| ch10-p2 | Moment of inertia of a radius-`6R` cylinder with a radius-`R` hole drilled at the side | §2.2 | `I = ½MR²`, `I_P = I_cm + Md²` | Complete body minus hole, hole shifted by `5R` | **C**, `I = (415/24)MR²` | same |
| ch10-p3 | Rod `6M`, length `2L`, about one end, released horizontally: `ω` at the vertical and `v_cm` at angle `θ` | §2.4, §5.3 | `I = ⅓ML²`, `K = ½Iω²`, work–energy | Energy conservation with the cm drop | `ω₁ = √(3g/2L)`; `ω₂ = √((3/2)(g/L) cosθ)`; `v_cm = Lω₂` | same |
| ch10-p4 | A round body rolls down a slope; speed at the bottom between 4.40 and 4.70 m/s — which shape? | §5.4 | `MgH = ½Mv² + ½Iω²`, `I = cMR²`, `ω = v/R` | Solve for `c` at both ends of the speed interval | **B and E** (thick ring with inner radius `R/2`, and the hollow thin-walled sphere); `c ∈ [0.60, 0.83]` | same |
| ch10-p5 | Cylinder pulled horizontally by `F` at the centre (a) and at the top (b): `ω` after displacement `L` | §5.5 | `FL = ½Mv² + ½Iω²`, `v = Rω`, `F − f = Ma`, `fR = Iα` | Energy method and Newton method, cross-checked | `ω = (2/R)√(FL/3M) = √(4FL/(3MR²))`; `ω = (2/R)√(2FL/3M) = √(8FL/(3MR²))` (a factor `√2` larger) — the `2/R` is the prefactor of the radical, not part of the radicand; see the note on how the official solution extracts in §5.5 and §12 | same |
| ch10-p6 | Cylinder spun by a hanging block over a frictionless nail: `ω` after the block falls `h` | §5.9 | `mgh = ½mv² + ½Iω²`, `v = Rω` | Energy conservation for the block + cylinder | `ω = √(mgh / [(½m + ¼M)R²])` | same |
| ch11-p1 | Constant torque needed to spin the revolving door (`I = 112.5 kg m²`) up to 1.50 rad/s in 1.00 s | §5.6 | `τ = I Δω/Δt` | Rotational Newton's second law | **C**, `τ = 168.75 N·m ≈ 169 N·m` | `Problems_in_chapter_11` + `…solutions` |
| ch11-p2 | Grinding wheel (solid cylinder, 40 kg, 0.50 m, 180 rpm) stopped by an axe with `N = 120 N`, `μ = 0.60` | §5.7 | `τ = μNR`, `τ = I Δω/Δt`, `I = ½MR²`, rpm → rad/s | Constant friction torque, constant deceleration | **B**, `Δt = 2.618 s ≈ 2.6 s` | same |
| ch11-p3 | Two cylinders of equal mass `m`, radii `2r` and `r`, same angular acceleration: relation between `F₁` and `F₂` | §5.6 | `τ = Iα`, `I = ½mR²` | One rotational equation per cylinder, then divide | **E**, `F₁ = 2F₂` | same |
| ch11-p4 | Paint roller pushed up a wall by a rod at angle `θ`: FBD, acceleration, and the `μ_s` condition | §5.11 | `N2(x)`, `N2(y)`, `RN2(cm)`, `a = Rα`, `f ≤ μ_s n` | Four-equation system | `a = (2/3)(F sinθ/m − g)`; `μ_s ≥ (1/3)(tanθ − mg/(F cosθ))` | same |
| ch11-p5 | Rod `6m`, length `L`, about one end, released horizontally, hits a block `m` at the vertical | §5.9 | energy before, `I₁ω₁ = I₂ω₂` after | Energy then angular-momentum conservation | `ω₁ = √(3g/L)`; `ω₂ = (2/3)√(3g/L) = (2/√3)√(g/L)` | same |
| ch11-p6 | Gymnast as a uniform rod falls `h`, catches a bar, ends in a handstand | §5.9 | `mgh = ½mv²`, `L_b− = L_b+` about the bar, `½Iω² = mg(L/2)` | Energy → angular momentum about the bar → energy | `ω = (3/2L)√(2gh)`; `h = (2/3)L` | same |
| ch11-p7 | Cylinder on a slope with a string fastened to a wall: which forces torque about each contact point, the geometric relation, and `a_x` | §5.10, §5.11 | `τ = r×F`, `N2`, `RN2`, `a_x = −rα` | Line-of-action test; then Newton for a smooth slope | (a) **A and D**; (b) **A and C**; (c) `a_x = −rα`; (d) `a_x = (2/3)g sinθ` | same |

### 9.2 Worked solution guide — basic (ch10-p1)

**Source:** `Exercises and Solutions/Problems in chapter 10 Physics.pdf`, Problem 1, with the official solution file. The statement is summarised and re-derived here; the numbers are the official ones.

**Problem (summarised).** A revolving door consists of three vertical, thin, homogeneous wings, each of mass `M` and length `R`, joined at a common vertical axis through the centre of the door.

**Concept tested.** §2.2 — that `I` is the sum of the parts' inertias about the *shared* axis, and that a rod pivoted at its **end** has `I = ⅓MR²`.

**Solution.**

1. Each wing is a slender rod of length `R` rotating about an axis through one of its ends (the central axis of the door).
2. From the table, a slender rod about an end has `I = ⅓MR²`.
3. The three wings rotate together about the same axis, so the inertias add:
   `I = 3 × (⅓MR²) = MR²`.

**Answer.** **A**, `I = MR²`.

**Verification.** (i) *Dimensional*: `MR²` ✓. (ii) *Plausibility*: the three wings together have mass `3M` spread over three radii, each wing's mass running from `0` to `R`; three point masses `M` at distance `R` would give `3MR²`, so the distributed wings must be well below that — and `MR²` is exactly one third of the point-mass bound ✓. The cleaner comparison: a solid disc of mass `3M` and radius `R` has `I = ½(3M)R² = 1.5MR² > MR²` ✓ — the three wings hold less mass near the rim than a disc, so the smaller `I` is correct. (iii) *Limiting case*: `R → 0` gives `I → 0` ✓.

**Common mistakes.** (a) Treating each wing as a solid disc of radius `R`, `I = ½MR²`, and forgetting to multiply by 3 → `½MR²`, which is **option C**. (b) Using the centre value `(1/12)MR²` for a wing that rotates about its **end** → `(1/4)MR²`, a quarter of the answer. (c) Treating each wing as a point mass at the rim → `3MR²`, which is **option E**. (d) Using the correct per-wing value `(1/3)MR²` but forgetting to multiply by 3 → `(1/3)MR²`, which is **option D**. The official option ladder in Chapter 10 Problem 1 is `A) MR²`, `B) (1/12)MR²`, `C) (1/2)MR²`, `D) (1/3)MR²`, `E) 3MR²`, `F) 2MR²`, `G) Do not know`, and the official answer is **A**.

**Exam link.** **Ch10 P1**; the same revolving door returns in **Ch11 P1**, where the *given* `I = 112.5 kg m²` is used to find the required torque.

### 9.3 Worked solution guide — standard (ch10-p4 and ch11-p3)

**ch10-p4 (identifying a rolling body).** *Source:* `Problems in chapter 10 Physics.pdf` Problem 4 and its official solution.

*Problem (summarised).* A body that looks circular from the side starts from rest and rolls down a slope; at the bottom its speed is between 4.40 m/s and 4.70 m/s. `M = 0.45 kg`, `R = 0.37 m`, height difference `H = 1.8 m`. Which shape can it be? Options: thin ring / thick ring with inner radius `R/2` / cylinder / solid sphere / hollow thin-walled sphere.

*Solution.*

1. The body rolls without slipping, so `ω = v/R`.
2. Parameterise the unknown inertia as `I = cMR²` (`c` is the dimensionless shape factor).
3. Work–energy from the top to the bottom: `MgH = ½Mv² + ½Iω² = ½Mv² + ½cMR²(v/R)² = ½Mv²(1 + c)`.
4. Rearrange: **`c = 2gH/v² − 1`**.
5. At `v = 4.40 m/s` with `g = 9.82 m/s²` (the value the official solution uses): `c = 2(9.82)(1.8)/(4.40)² − 1 = 35.352/19.36 − 1 = 0.826 ≈ 0.83`.
6. At `v = 4.70 m/s`: `c = 35.352/22.09 − 1 = 0.600`.
7. The admissible interval is `c ∈ [0.60, 0.83]`.
8. Candidate values: thin ring `c = 1`; thick ring with inner radius `R/2`, `I = ½M(R² + (R/2)²) = (5/8)MR²` → `c = 0.625`; solid cylinder `c = ½`; solid sphere `c = ⅖`; hollow thin-walled sphere `c = ⅔ ≈ 0.667`.
9. Inside the interval: `0.625` (thick ring, option **B**) and `0.667` (hollow sphere, option **E**). The ring (`1`), the cylinder (`0.5`) and the solid sphere (`0.4`) are outside.

*Answer.* **B and E** (official answer).

*Verification.* `c` is dimensionless ✓; `c ≤ 1` for any body of radius `R` ✓; the measured `c ≈ 0.72` (from `v ≈ 4.55 m/s`) lies between `0.625` and `0.667` ✓; the corresponding speeds, `v = √(2gH/(1+c))`, are `4.42 m/s` for the thick ring and `4.54 m/s` for the hollow sphere — both inside the measured interval, while the cylinder would give `4.78 m/s` (too fast) and the solid sphere `5.02 m/s` (far too fast) ✓.

*Common mistakes.* Using `g = 9.81` and quoting `c = 0.82` — harmless here (the admissible set is unchanged) but it is not the official endpoint; computing `c` at only one end of the speed interval; forgetting the `½` on `Iω²`; using `½MR²` for the thick ring instead of `½M(R² + R₁²)`.

**ch11-p3 (equal angular acceleration, two cylinders).** *Source:* `Problems in chapter 11 Physics.pdf` Problem 3 and its official solution.

*Problem (summarised).* Two homogeneous cylinders of equal mass `m`, one of radius `2r` and one of radius `r`, rotate freely about horizontal axes through their centres. Horizontal forces `F₁` and `F₂` act at the rims (at `2r` and `r`) and give both cylinders the *same* angular acceleration `α`. Find the relation between `F₁` and `F₂`.

*Solution.*

1. Cylinder 1 (radius `2r`): `I₁ = ½m(2r)² = 2mr²`. Torque equation: `F₁(2r) = I₁α = 2mr²α` → `F₁ = mrα`.
2. Cylinder 2 (radius `r`): `I₂ = ½mr²`. Torque equation: `F₂(r) = I₂α = ½mr²α` → `F₂ = ½mrα`.
3. Divide: `F₁/F₂ = mrα/(½mrα) = 2`.

*Answer.* **`F₁ = 2F₂`** — official answer **E**.

*Verification.* Dimensional ✓. Physically: `I ∝ R²` but the torque arm ∝ `R`, so the required force grows only like `R` — the bigger cylinder needs the bigger force, and the ratio is `2r/r = 2` ✓ (a useful pre-check before any algebra). Also note the *mass cancels*, so the answer is independent of `m`.

*Common mistakes.* Taking the torque arms as `r` for both cylinders; using `F = ma` (the linear law) instead of `τ = Iα`; forgetting the `½` in `I = ½mR²`; dropping the `2` from `(2r)²` while keeping it in the arm.

### 9.4 Worked solution guide — hard (ch11-p6, the gymnast)

**Source:** `Problems in chapter 11 Physics.pdf` Problem 6 and its official solution.

**Problem (summarised).** A gymnast with raised arms is modelled as a homogeneous rod of length `L`. The gymnast falls from rest through a height `h` without rotating, catches a stationary horizontal bar, and begins to rotate about the bar without friction between bar and hands.

**Concepts tested.** §5.9 — the three-phase structure (energy → angular momentum about the bar → energy), and the fact that **energy is not conserved during the catch** but `L` is.

**Solution, part (a) — the angular speed immediately after the catch.**

1. *Before the catch (energy conserved).* The gymnast falls freely, so `mgh = ½mv²` → `v = √(2gh)`. The zero of potential energy is at the bar's height.
2. *During the catch (angular momentum about the bar conserved).* The collision is brief, so the gravitational impulse is negligible; the bar's force acts *through the bar*, i.e. at the axis, so it exerts **no torque about the bar**. Therefore the angular momentum about the bar is conserved.
3. *Before*: the gymnast is not rotating, but it is translating with speed `v`, and its cm is a perpendicular distance `L/2` from the bar. So `L_b− = m v (L/2)`.
4. *After*: the gymnast rotates about the bar as a rod pivoted at one end, `I = ⅓mL²`, so `L_b+ = I ω_b+ = (⅓)mL² ω_b+`.
5. Equate: `(L/2)m√(2gh) = (⅓)mL² ω_b+` → **`ω_b+ = (3/(2L))√(2gh)`**.

**Solution, part (b) — the height for a handstand finish.**

6. *After the catch (energy conserved again).* From the catch to the handstand the gymnast rotates about the bar; at the handstand it is at rest, with its cm `L/2` **above** the bar (it must rise by `L/2` from the catch position, where the rod hangs with the cm level with the bar):
   `½ I ω_b+² = mg(L/2)`.
7. Insert `I = ⅓mL²`: `½(⅓)mL² ω_b+² = mgL/2` → `ω_b+² = 3g/L`.
8. Insert `ω_b+ = (3/(2L))√(2gh)`: `9(2gh)/(4L²) = 3g/L` → `18gh = 12gL` → **`h = (2/3)L`**.

**Answers.** (a) `ω = (3/(2L))√(2gh)`; (b) `h = (2/3)L` (official).

**Verification.** (i) The `g` **cancels** in part (b) — a strong correctness check, because both the fall and the rise are gravitational, so the required height must be a pure ratio of lengths ✓. (ii) `h = (2/3)L < L`: the fall height is smaller than the rod's length ✓. (iii) Dimensional: `√(2gh)` is a speed; divided by `L` it is s⁻¹ ✓. (iv) Sanity by energy over the whole manoeuvre: the gymnast must gain `mgL/2` of potential energy between the catch and the handstand, and the kinetic energy at the catch is `½(⅓)mL²ω² = mL²ω²/6`; setting them equal gives `ω² = 3g/L` ✓ (consistent with step 7).

**Common mistakes.** Conserving energy through the catch (it is perfectly inelastic — the catch is where the energy is lost); conserving *linear* momentum instead of angular momentum about the bar; forgetting that the bar's reaction exerts no torque about the bar (this is the whole reason `L` survives); using `L` instead of `L/2` for the cm's distance from the bar; taking the cm to rise by `L` instead of `L/2` at the handstand; assuming the gymnast's cm is at the bar's height at the catch.

**Exam link.** **Ch11 P6**; the same "energy → `L` about a pivot → energy" pattern appears in **2017 May Q10–Q12** (bullet into a cylinder) and in the exam-prep lecture item 6.

---
## 10. Notebook plan

**There is no existing course notebook for this topic.** `project/docs/topic-sources.json` lists `"notebooks": []` for the `rotation` entry, and the 45 files in `project/extracted/notebooks/` contain no rotation notebook — the topic must be written from scratch. The notebook below is therefore a **new** file, but it deliberately reuses the helper functions of two existing course notebooks so that the student sees one consistent API across the course.

**File to create:** `project/notebooks/Rotation/rotation_main.ipynb` (the directory `project/notebooks/Rotation/` does not yet exist and must be created).

**Notebooks reused, and how.**

| Existing notebook | How it is reused |
|---|---|
| `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` | The **primary source of helper functions**. Copy (not import — the course notebooks are standalone) the constants and functions listed below into the "Imports and configuration" cell, and keep the same names, so that a student who used the toolkit in the forces topic sees no change of vocabulary. In particular reuse `G = 9.81`, `vec()`, `norm2()`, `unit()`, `dot()`, `project()`, `rotate2d()`, `tangential_speed(omega, r)`, `centripetal_acceleration(v, r)`, `centripetal_force(m, v, r)`, `angular_speed_from_period(T)`, `period_from_angular_speed(omega)`, `friction_static_max(mu_s, N)`, `friction_kinetic(mu_k, N)`, `newtons_second_law(net_force, mass)`, `force_balance_1d(forces)`, `equilibrium_check(forces, tol=1e-12)`, `solve_ode(rhs, t_span, y0, t_eval=None, **kwargs)` (a `scipy.integrate.solve_ivp` wrapper), `euler_step`, `integrate_euler`, `combine_uncertainties_quadrature(*sigmas)`, `propagate_uncertainty_sympy(expr, symbols, values, sigmas, cov=None)`, and `nondimensionalize`/`redimensionalize`. |
| `Notebooks/physics_python_cheatsheet.ipynb` | The **style reference** for plotting, fitting and the "model vs. data" idiom: reuse the `driven_oscillator`, `projectile_drag`, `hit_ground` and `exponential_decay` right-hand-side + event-function pattern for the ODE cells, and the `T_model` fitting idiom for the pendulum-period experiment. |
| `Notebooks/FormulaBooklet.pdf` (via its extracted text) | The source of the moment-of-inertia table used in the "Theory" cell; the notebook reproduces the table as a pandas `DataFrame` so it can be queried numerically. |

**Section-by-section plan (the section order below is fixed by `project/docs/CONVENTIONS.md` §8).**

1. **Title + Introduction** (markdown). Topic, learning objectives (state six: compute `I` for standard shapes and about a parallel axis; relate torque to angular acceleration; use the work–energy theorem for rotation; predict rolling acceleration and identify a rolling body from a measured speed; conserve angular momentum in inelastic impacts; read `τ` and `L` off a diagram using the perpendicular arm), key equations, links to the two lectures (22 and 29 April 2026) and to the two exercise sheets, and a link to the topic website page `project/web/topics/rotation/`.
2. **Theory** (markdown). The definition table from §2, the moment-of-inertia table, and the sign convention (counter-clockwise positive). Reference the formula booklet chapters 7 and 8.
3. **Imports and configuration** (code). `matplotlib.use("Agg")` **before** `import matplotlib.pyplot as plt`; `numpy`, `pandas`, `sympy`, `scipy.integrate.solve_ivp`; the copied toolkit helpers; `G = 9.81`; a `SHAPES` dict of the shape factors (`solid-cylinder: 0.5`, `thin-ring: 1.0`, `solid-sphere: 0.4`, `hollow-sphere: 2/3`, `rod-centre: 1/12`, `rod-end: 1/3`, `plate: (1/12)*(a²+b²)` form); and a `print_check(name, ok)` helper that prints `PASS`/`FAIL` with the numeric residual.
4. **USER INPUTS** (code cell, clearly marked). All parameters in one place: `M`, `R`, `L`, `m`, `F`, `theta`, `H`, `g`, `v_measured`, `omega1`, and a `SHAPE` selector. Every downstream cell reads from this cell — no hard-coded numbers elsewhere. Also a `SHAPES_TABLE = pd.DataFrame(...)` built from the booklet.
5. **Calculations** (several code cells).
   - (a) `I` of the selected shape about the cm and about a parallel axis at distance `d`, with the parallel-axis theorem printed.
   - (b) Torque and angular acceleration for the selected body: `τ = r F sin φ`, `α = τ/I`.
   - (c) Rolling down a slope: the analytic `a = g sinθ/(1 + I/(MR²))` and the numeric `solve_ivp` integration of the same equation, with the maximum relative deviation printed.
   - (d) The work–energy route for the same motion and a check that the two agree.
   - (e) The shape factor `c` from a measured speed, and the list of compatible shapes (`c = 2gH/v² − 1`).
   - (f) The inelastic-collision route: `ω₂ = I₁ω₁/(I₁+I₂)`, the kinetic-energy loss, and the inversion `I₂ = I₁(1/k − 1)`.
   - (g) A **sympy** cell (the convention requires sympy at least once): symbolically confirm `τ = Iα` from `dL/dt = τ` for a rod, and symbolically derive `a = g sinθ/(1 + I/(MR²))` by solving the symbolic pair of Newton equations for `a` and `f`. Use `sp.solve` and print the simplification.
6. **Visualisations** (code cells with plots).
   - Plot 1: `v_cm(t)` for four shapes (cylinder, ring, sphere, hollow sphere) rolling down the same slope, with the analytic straight lines overlaid; one line per shape, labelled, with the axes labelled "t (s)" and "v_cm (m/s)".
   - Plot 2: the **energy split** stacked-area chart (`K_trans` and `K_rot` versus `t`) for the selected shape, showing the constant ratio `I/(MR²)`.
   - Plot 3: `ω(y)` for the falling-box-and-pulley system, compared with `√y` (plot `ω` against `y` and overlay `ω ∝ √y`) — the shape of the 2024 Q12 answer curve.
   - Plot 4: `τ` versus `φ` (the sine curve) with the current operating angle marked, and the lever arm drawn in an inset sketch.
   - Plot 5: the pendulum's `α(θ)` over one swing, with `α = 0` at `θ = 0` marked.
7. **Interpretation** (markdown). One paragraph per plot, saying what the student should *see* and what it proves (shape beats mass; a quarter of a solid cylinder's energy is rotational; `ω ∝ √y`; torque is set by the lever arm; the angular acceleration of a pendulum vanishes at the bottom).
8. **Additional experiments** (code cells).
   - (i) **Pendulum period**: measure the period of the physical pendulum numerically and compare with `T = 2π√(I_p/(mgd))`; also compare with the simple-pendulum formula `2π√(d/g)` to show the difference caused by the mass distribution.
   - (ii) **Uncertainty in the shape factor**: propagate the uncertainty of the measured speed with `propagate_uncertainty_sympy` into `c`, and report the interval of admissible shapes — the generalisation of Ch10 P4.
   - (iii) **Energy audit**: for a body dropped through a height with rotation, verify that `Mgh = ½Mv² + ½Iω²` to machine precision, and that the fractional share `K_rot/(K_trans+K_rot)` equals `I/(MR² + I)`.
9. **Exercise applications** (markdown + code). One worked application per course exercise family: the revolving door (Ch10 P1, Ch11 P1), the holed cylinder (Ch10 P2), the released rod (Ch10 P3, Ch11 P5), the rolling-body identification (Ch10 P4), the pulled cylinder (Ch10 P5), the cylinder-plus-hanging-block (Ch10 P6), the grinding wheel (Ch11 P2), the paint roller (Ch11 P4) and the gymnast (Ch11 P6) — each with the exercise's variables entered, the notebook's value printed, and the official answer quoted for comparison.

**Self-check assertions (each must print PASS; the notebook prints `PASS`/`FAIL` with the residual).**

| # | Assertion | Expected value / residual |
|---|---|---|
| 1 | Rod about its end equals `⅓ML²` | `|I − M L²/3| < 1e-12` for `M = 2.0`, `L = 1.0` → `I = 0.666667…` |
| 2 | Parallel-axis theorem closes | `|I_end − (I_cm + M (L/2)²)| < 1e-12`, with `I_cm = (1/12)ML²` → `I_end = (1/12 + 1/4)ML² = ⅓ML²` |
| 3 | Solid cylinder inertia | `|I − ½MR²| < 1e-12` for `M = 1.0`, `R = 0.3` → `I = 0.045` |
| 4 | Rotational kinetic energy identity | `|½Iω² − Σ ½ m_i v_i²| / (½Iω²) < 1e-12` for a discretised rod (the discrete sum converges to the integral as `n → ∞`; use `n = 200000` and a tolerance of `1e-6` on the *convergence*, not the exact value) |
| 5 | `τ = Iα` from the simulation | the numerically integrated `ω(t)` after `t` seconds equals `τt/I` to `< 1e-9` relative |
| 6 | Rolling acceleration: analytic vs `solve_ivp` | max relative deviation of `v_cm` over 5 s `< 1e-6` |
| 7 | Energy audit for rolling | `|Mgh − (½Mv² + ½Iω²)| / (Mgh) < 1e-10` |
| 8 | Shape factor reproduces Ch10 P4 | `|c(4.40 m/s, g=9.82) − 0.826| < 0.002` and `|c(4.70 m/s) − 0.600| < 0.002`; admissible set `{thick ring, hollow sphere}` |
| 9 | Angular momentum conserved in the impact | `|I₁ω₁ − (I₁+I₂)ω₂| / (I₁ω₁) < 1e-12` |
| 10 | Energy is **not** conserved in the impact | `K_after < K_before` strictly, and `0 < (K_before − K_after)/K_before < 1` |
| 11 | Gymnast height is independent of `g` | `|h(L, g=9.81) − h(L, g=9.82)| < 1e-12`, with `h = (2/3)L` |
| 12 | Pendulum period formula | `|T_numeric − 2π√(I_p/(mgd))| / T_numeric < 1e-4` |
| 13 | Pendulum `α` vanishes at the bottom | `|α(θ = 0)| < 1e-12` |
| 14 | RPM conversion | `|180 rev/min → 6π rad/s − 6π| < 1e-12` |
| 15 | Dimensional sanity of every printed result | assert each printed quantity carries the expected SI unit string |

---

## 11. Examination relevance

### 11.1 What the course overview says about the exam format

The course overview (`E26__00__kursusoversigt`, cited in `project/docs/CURRICULUM.md`) states the exam is *"4 timers eksamen, multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)"* — **4 hours, multiple-choice questions, material from the whole course (both the autumn and the spring halves)**. `project/docs/CURRICULUM.md` summarises the format as **multiple-choice questions, 14–26 items depending on the paper, whole-course coverage**; negative marking with a neutral "Do not know" option applies only to the papers up to and including Summer 2024, and every later paper is unpenalised and carries no "Do not know" option (`project/docs/exams/exam-analysis.md` §2.2 is the authority).

The two most recent papers make the mechanics explicit. The **Summer 2024** paper (14 questions) states: *"The set consists of 14 multiple-choice questions. Incorrect answers lower the assessment. The answer 'Do not know' is neutral. Some questions have one correct answer, in others the correct answer is a combination of several options."* Duration **2 hours**; aids: *"All aids allowed, but no internet access"*. The **Summer 2025** paper (15 items, item 1 administrative) has the same duration and the same aids rule but **no negative marking** and **no "Do not know" option** — the escape hatch was removed. The **Lecture 12 delprøve** (Wednesday 3 June 2026) is specified in the deck `Efter_Rotation2_10060_F12.pdf` as *"Skriftlig digital multiple choice, 2 timer … Du må medbringe bøger og noter. Ingen internet adgang."*

Consequences for a rotation revision plan: the course formula booklet is the primary recall aid and is explicitly allowed; the "Do not know" option is worth taking when the calculation is not converging (it is neutral in the 2024 format); and the same topic can be tested in several registers — a single number, a combination of letters, or a statement-true/false list.

### 11.2 Rotation questions per paper (counts derived by reading each paper)

Every count below was obtained by reading the paper file in `project/docs/exams/papers/`, not from an estimate. "Rotation" means the question's primary concept is the rotational one; a question that merely *uses* rotation as a step (for example the Dec 2024 pendulum tension question) is listed as secondary.

| Paper | Total questions | Rotation questions | Which |
|---|---|---|---|
| **May 2017** (`201705.md`, Physics 1 / 10018, 15 MCQ, 4 h) | 15 | **4** | Q8, Q10, Q11, Q12 |
| **August 2017** (`201708.md`, retake, 15 MCQ) | 15 | **3** | Q9, Q10, Q11 |
| **May 2019** (`201905.md`, 19 MCQ) | 19 | **2** | Q13, Q15 |
| **May 2020** (`202005.md`, 18 MCQ) | 18 | **1** | Q14 |
| **Summer 2024** (`summer2024.md`, 10060, 14 MCQ, 2 h) | 14 | **3** | Q12, Q13, Q14 |
| **Summer 2025** (analysed in `exams-2024-2025.md` §3.2, 15 items) | 15 | **2** | Q13, Q15 |
| **December 2024** (`dec2024.md`, 26 questions) | 26 | **1** | Q10 |
| **December 2025** (`dec2025.md`, 24 questions) | 24 | **1** | Q9 |

**Total across the eight real examination papers: 17 rotation questions.** Training material adds **2** more multiple-choice items (the training set's Q11 and Q12; the combined handout's three rotation items re-present 2024 Q12/Q13 and 2020 Q14 and add no new questions), 4 exam-prep items, 1 quiz item and 11 glossary entries: the **2024 training set** (`examstraening2024.md`, 20 questions) has **2** (Q11, Q12); the **2025 training set** (`examstraening2025.md`, 20 questions) covers the same **2** (Q11, Q12); `examtraining2025.md` (20 questions) covers the same **2** again (Q11, Q12), so the three handouts contribute **2** distinct questions and not six; the **quiz/glossary collection** (`quizzes-glossary.md`) has **1** question (Q8) plus **11 glossary entries** tagged `rotation` (angular acceleration, angular momentum, angular position, angular velocity, lever arm, moment of inertia, parallel-axis theorem, pure rolling, rigid object, torque, vector product); and the **exam-prep lecture** (`examprep.md`) contains **4** rotation items (Q6, Q8, Q11, Q12).

**Frequency, ranked** (occurrences across the corpus - the categories **overlap**, so one question can be tagged in more than one): the most common rotation question type is **angular-momentum conservation in an inelastic coupling** - **7** items in all, **4** of them real-paper questions (the 2017 May bullet-into-cylinder pair Q10-Q11, 2024 Q13 and 2025 Q15), the other three being Chapter 11 Problems 5-6 and the 2025 training Q12. Next, **rotational energy, combined translation + rotation, and rolling** (2017 Aug Q9, 2025 training Q11 ×3): **4**. Then **computing `I` / the inertia of a body or about an axis** (2017 May Q8, 2024 Q13 in its inertia-ratio form, exam-prep Q11, 2025 Summer Q13): **4**. Then **torque and the lever arm** (2017 Aug Q10, Dec 2025 Q9, exam-prep Q12): **3**. Then **friction torque stopping a wheel** (2019 Q15, exam-prep Q12, Ch11 P2): **3**. Then **`ω` or `α` as a function of angle or time** (2017 May Q12, 2017 Aug Q11, 2020 Q14): **3**. The six counts add up to **24** occurrences drawn from the 17 real-paper questions in the table above plus the training, exam-prep and chapter items - they are **not** a partition of those 17 questions.

**No rotation question has ever been a "define the term" question** in the eight real papers — every one required a calculation or a judgement about signs, arms or conservation laws. The glossary *does* test definitions, but only in the quiz collection.

### 11.3 Recurring question types and the exact trap in each

| Type | Where it appears | The trap |
|---|---|---|
| Inelastic coupling, solve for the final `ω` or the added `I` | 2017 May Q10; 2024 Q13; 2025 training Q12 (×3); exam-prep Q6 | Inverting the ratio (`I₂ = ⅗I₁` instead of `⅔I₁`); conserving linear momentum; conserving energy through an inelastic impact |
| `ω` or `α` as a function of `θ`, `y` or `t` | 2017 Aug Q11; 2020 Q14; 2024 Q12 | `ω ∝ y` instead of `ω ∝ √y`; `α = 0` at the bottom of a pendulum (it is **maximal** there); finding `ω = 0` when the question asks for `α = 0`; forgetting the second derivative of `t³` |
| Rolling / rotational energy | 2017 Aug Q9; 2025 training Q11 (×3) | Dropping `½Iω²` (0.63 m/s becomes ≈0.70 m/s) and dropping the hanging mass's `½mv²` (≈0.81 m/s); using `I = MR²` instead of `½MR²`; omitting the cylinder's height change |
| Lever arm / torque diagram | 2017 Aug Q10; Dec 2024 Q10; Dec 2025 Q9 | `|r| × |v|` instead of `r⊥ v`; treating the largest force as giving the largest torque; wrong arms (`L cos θ` vs `(L/2) sin θ`) |
| `I` about a given axis | 2017 May Q8; 2024 Q13; exam-prep Q11 | Treating `I` as a property of the body rather than of the (body, axis) pair; using `½MR²` for a rod; the official key's own arithmetic slip in 2017 May Q8 (`17/12` vs `3/2`) |
| Friction torque / spinning wheel | 2019 Q15; exam-prep Q12 | Blaming the normal force instead of the friction it generates; forgetting `I = ½MR²` or the rpm → rad/s conversion |
| Compound-body inertia + bearing force | 2017 Aug Q9 | Answering only the weight `Mg` for the bearing force and forgetting the centripetal term `M·a_cm`; misplacing the cm of the child; using `I` about the wrong axis |

### 11.4 What to revise first, in order

1. **Angular-momentum conservation about a chosen axis** — the highest-yield single idea (7 of the 17 real-paper questions). Be able to state in one sentence *why* `L` survives (zero external torque about that axis) and *what* does not (energy, linear momentum). Drill Ch11 P5 and Ch11 P6 and the disc-on-disc version.
2. **The moment of inertia table and the parallel-axis theorem** — 5 minutes of recall covers every "find `I`" question (2017 May Q8, exam-prep Q11, and the first half of 2024 Q13). Also drill the *shape-factor* form `I = cMR²` for Ch10 P4.
3. **Rolling: the constraint, the energy split, and the shape factor.** Three sentences: `v = Rω`; `K = ½Mv² + ½Iω²`; `c = 2gH/v² − 1`. This covers 2017 Aug Q9, Ch10 P4, Ch10 P5, and the 2025 training Q11.
4. **Torque via the perpendicular lever arm**, and the corresponding `L = m v r⊥`. This is the December 2024 and December 2025 material, and the paper's own recommendation is a **moment-arm visualiser** — build §8.3 first for these two papers.
5. **The two "shape of the curve" results**: `ω ∝ √y` (2024 Q12) and `α(θ) = (mgd/I_p) sin θ` for a physical pendulum (2017 Aug Q11, and the linked harmonic-motion topic).
6. **The rpm → rad/s conversion and the friction-torque stopping time** (2019 Q15, Ch11 P2). Low frequency, but it is a one-line trap that is easy to lose marks on.

**Not worth much revision time:** the sign conventions beyond "counter-clockwise positive"; gyroscope precession (it appears in the *lectures* and in the Lecture 12 vevox MCQ, but in none of the eight real papers); the exact `I` values for exotic shapes that are not in the booklet table.

---

## 12. Uncertainties and open questions

1. **The formula-booklet's moment-of-inertia table is correct, but `pdftotext` mangles every stacked fraction in it, and two of the mangled tokens are dangerously easy to misread.** The extracted lines are:
   - `Slender rod, axis through center: I = 12` followed by an isolated `1` on the next line → this is **`I = (1/12)ML²`**;
   - `Slender rod, axis through one end: I = 13 M L2` → this is **`I = (1/3)ML²`**;
   - `Solid cylinder: I = 12 M R2` → **`I = ½MR²`** — the *same* token `12` means a different fraction here, because the two-digit denominator `12` splits across two output lines only in the rod and plate rows;
   - `Rectangular plate, axis through center: I = 12` + isolated `1` → **`I = (1/12)M(a² + b²)`**; `Rectangular plate, axis along edge: I = 31 M a2` → **`I = (1/3)Ma²`**;
   - `Hollow cylinder: I = 21 M (R12 + R22)` → **`½M(R1² + R2²)`**; `Solid sphere: I = 52 M R2` → **`⅖MR²`**; `Thin-walled hollow sphere: I = 32 M R2` → **`⅔MR²`**.
   The correct rod pair — centre `ML²/12`, end `ML²/3` — is confirmed independently by the two official solutions: Ch11 P5 gives `I₁ = (1/3)(6m)L² = 2mL²` and Ch10 P3 gives `I₁ = (1/3)(6M)(2L)² = 8ML²`, both for rods pivoted at an **end**. **Action:** use `⅓ML²` (end) and `(1/12)ML²` (centre) everywhere; anyone reading the booklet PDF itself must not read the mangled text as `⅓ML²` for the centre or `⅑ML²` for the end.
2. **`g = 9.81` versus `9.82`.** The course default is `g = 9.81 m/s²`, but the official Chapter 10 Problem 4 solution reproduces its published endpoints `c = 0.60` and `c = 0.83` only with `g = 9.82 m/s²` (with 9.81 the endpoints are 0.5987 and 0.8246, which round to 0.60 and 0.82 — the upper one no longer matches the printed 0.83). **Action:** the brief and the calculators use 9.81 by default and expose `g` as a field; the website should show the Ch10 P4 worked answer with `g = 9.82` and say so. No exam paper in `project/docs/exams/papers/` states a value of `g` explicitly, so 9.82 must never be presented as the course-wide constant.
3. **Lecture dates differ between decks by one day.** The `Forelæsning 11/12` decks are dated 22 and 29 April 2026 (both Wednesdays), while the `Efter_10060_Rotation1_F11` schedule table lists Rotation 1 on 23/04 and Rotation 2 on 30/04. The separate DTU Energy lecture is dated 21 April 2026. **Action:** the website should use the `Forelæsning` dates (22 and 29 April 2026) as primary, mention the schedule table's dates as a variant, and date the delprøve Wednesday 3 June 2026 as the decks state.
4. **Figures did not survive extraction in several exam items**, so the exact wording of the options is unknown for: 2017 May Q1, Q4, Q5, Q8, Q10, Q14, Q15; 2017 Aug Q10 and Q11 (the stick-and-finger geometry and the four angular-acceleration-vs-angle graphs); 2025 Summer Q15 (the eight energy graphs, official answer H); and Dec 2025 Q9 (a figure-dependent item with no answer key published in the paper file). **Action:** the learning sites must present these as *method* questions (which formula, which conservation law, which sign) rather than reproducing option text that was never read. The 2019 May Q13 coin-on-disc item is **not** figure-dependent — its option text survives — so it can be taught in full.
5. **The 2017 May Q8 official key contains an arithmetic inconsistency** (its four terms sum to `(3/2)mL²` but the printed answer is `(17/12)mL²`), and the figure could not be inspected, so the intended rod layout is not certain. The same error propagates into that paper's Q9. **Action:** flag the discrepancy explicitly where that question is taught.
6. **The May 2020 and December 2025 papers have no published answer keys** for every rotation item (2020 Q14's answer D was derived by the course's own analysis; Dec 2025 Q9 has no key at all). **Action:** present the derived answers as "derived, not from a key".
7. **The `2025` summer paper has no standalone file** in `project/docs/exams/papers/`; its question-by-question analysis lives in `project/docs/exams/exams-2024-2025.md` §3.2. **Action:** cite the analysis file, not a non-existent `papers/summer2025.md`.
8. **The sign convention for the ω in 2025 Summer Q13 (bowling ball) is stated in an unextracted figure.** The official answer is the letter set B, C, F, I, but the reason for excluding the other options depends on the figure's arrow. **Action:** teach the question as a "decide from the physics" exercise (sign of `a`, sign of `α`, static vs kinetic friction, and whether `v = ±rω` holds) and show all four judgements.
9. **The gymnast model's cm position at the catch is a modelling assumption.** The official solution treats the gymnast as a uniform rod whose cm is `L/2` from the bar at the catch, and whose cm then rises `L/2` to the handstand. A real gymnast is not a uniform rod. **Action:** state the idealisation in the notebook and in §5.9 so the student knows what is idealised.
10. **The "thick ring with inner radius `R/2`" in Ch10 P4** is not in the booklet's moment-of-inertia table; the value `c = 5/8` was derived here as `I = ½M(R² + (R/2)²)`. **Action:** keep the derivation visible in the worked solution (it is already in §5.4) so the student can reproduce it, since the booklet cannot be consulted for it.
11. **The official Chapter 10 Problem 5 solution's printed final radicals only *look* inconsistent, because `pdftotext -layout` detaches the prefactor from the radical.** The extracted text shows `2FL` and `2/R` sitting above the radical sign, so it can be misread as `ω = √(2FL/(3MR²))` for (a) and `ω = √(4FL/(3MR²))` for (b). The printed answers are actually `ω = (2/R)√(FL/3M)` and `ω = (2/R)√(2FL/3M)`, i.e. `ω² = 4FL/(3MR²)` and `ω² = 8FL/(3MR²)`, which satisfy the official's own energy equation `FL = (3/4)MR²ω²` (and `2FL = (3/4)MR²ω²` for (b)) and match its Newton chain (`a = 2F/(3M)`, `v² = 4FL/(3M)`; `a = 4F/(3M)`, `v² = 8FL/(3M)`) exactly. **Action:** quote the answers as `(2/R)√(FL/3M)` and `(2/R)√(2FL/3M)`; do not report the official solution as wrong — it is self-consistent.
12. **Whether the `dec2024.md` "moment-arm visualiser" recommendation has already been implemented** elsewhere in the project is unknown — `project/docs/topics/rotation.md` §8.3 specifies it, but the website builder should check for an existing interactive before adding a duplicate.

---
