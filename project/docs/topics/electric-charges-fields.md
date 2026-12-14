# Electric Charges and Fields - Topic Brief

| Field | Value |
|---|---|
| Slug | `electric-charges-fields` |
| Title | Electric Charges and Fields |
| Notebook directory | `/Users/ayushman/02-Resources/Physics/project/notebooks/Electromagnetism/` (files `electric-charges-fields_main.ipynb`, `electric-charges-fields_exercises.ipynb`; **no existing course notebook for this topic** — `topic-sources.json` lists `notebooks: []`) |
| Website directory | `/Users/ayushman/02-Resources/Physics/project/web/topics/electric-charges-fields/` (`index.html`, 7 required sections: `#overview #theory #formulas #problems #calculators #simulations #exercises`) |
| Priority | HIGH — CURRICULUM.md curriculum-map row 16, block "Electromagnetism" |
| Lectures | Autumn (efterår) block, **Electromagnetism week 7 of 13** — deck `E26__07__electric_charge_fields` ("Week 7 \| Electromagnetism / Electric Charges and Fields"), credited on the deck footer to **Alexander Simon Thrysøe, Technical University of Denmark, 10060 Physics (PG)**; English deck Vevox ID 145-599-654, Danish mirror `E26__07__elektriske_ladninger_felter` Vevox ID 179-270-284. Companion note `noter-07-ladning-og-felt` ("Elektromagnetisme 7 · Ladning, Coulombs lov og felt", note 7 of 12, Efterår 2026). Course-wide slot from `E26_00_kursusoversigt`: lectures 08:00–10:00 in 303A (aud. 42+43), problem classes 10:00–12:00 in 302. **No calendar date for this particular lecture appears in any extracted source** — do not invent one. |
| Textbook chapters | **OpenStax University Physics, vol. 2, §5.1–5.6 and §7.1** — pensum statement in noter-07: *"Pensum er OpenStax University Physics vol. 2, afsnit 5.1–5.6 og 7.1, og eksamen forudsætter, at man har læst dem"*. Sections: 5.1 Electric Charge (p. 170); 5.2 Conductors, Insulators, and Charging by Induction (p. 175); 5.3 Coulomb's Law (p. 179); 5.4 Electric Field (p. 184); 5.5 Calculating Electric Fields of Charge Distributions (p. 190); 5.6 Electric Field Lines (p. 198); 7.1 Electric Potential Energy (p. 268). **Explicitly NOT pensum:** ch. 6 Gauss's Law, §5.7 Electric Dipoles, §7.2–7.6 potential. The reading guide (`Reading_guide_fall_2026`) says: *"Det er kapitel 5 samt afsnit 7.1 i bogen. Læg særligt vægt på eksempel 5.2 omkring kraften fra ladninger, eksempel 5.4 omkring det elektriske felt, eksempel 5.9 omkring hvordan et uniformt elektrisk felt ser ud samt eksempel 7.3 omkring det elektriske potentiale."* |
| Formula-booklet chapter | Ch. **12 "Electric charges and fields"** (booklet page 11) of the course Formula Booklet (`Notebooks_FormulaBooklet_pdf.txt` lines 980–1080) |
| Block | Electromagnetism (autumn half, E26__01 … E26__13). Prerequisite edge in CURRICULUM.md: `electric-charges-fields ──► electric-potential-currents` |
| Prerequisites | Mechanics of particles (Newton's 3rd law, vectors, kinematics) via `kinematics-1d`, `kinematics-2d`, `equations-of-motion`; work and energy via `work-and-energy`, `energy-conservation`, `potential-energy`; Coulomb's-law-level vector superposition and 1/r² scaling (gravitational analogue in `gravitation`); integration of continuous distributions (calculus). Atomic structure (electron charge/mass) is assumed background. |
| Leads to | `electric-potential-currents` (potential, capacitance, current, resistance, drift velocity) — the weekly set `Exercises EM week2` exercises 3 and 4 (drift velocity; HVDC transmission) belong to that topic, not to this one. |
| Source files (read) | `/Users/ayushman/02-Resources/Physics/project/extracted/text/allSlides_noter_07_ladning_og_felt_html.txt` (primary, LaTeX intact) · `.../Slides_E26_07_electric_charge_fields_10060_alec_pdf.txt` · `.../allSlides_E26_07_elektriske_ladninger_felter_10060_alec_pdf.txt` · `.../Exercises_and_Solutions_Exercises_EM_week1_pdf.txt` + `..._week1_solutions_pdf.txt` + `.../fallContent_Exercises_EM_week1_correct_answers_pdf.txt` · `.../Exercises_and_Solutions_Exercises_EM_week2_pdf.txt` + `..._week2_solutions_pdf.txt` + `.../fallContent_Exercises_EM_week2_correct_answers_pdf.txt` · `.../Notebooks_FormulaBooklet_pdf.txt` (ch. 12) · `.../University_Physics_Volume_2_pdf__toc.txt` · `.../opgave-transcripts/20261021__Opgaver_fra_forelsningen-{1,2,3,4}.md`, `.../20261028__Opgaver_fra_forelsningen-{1,2}.md` · `.../allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt` · `.../allSlides_Reading_guide_fall_2026_pdf.txt` · `.../Exams_201705_English_Exam_pdf.txt`, `..._201708_...`, `..._201905_...`, `..._202005_...`, `.../Exams_Exam_Physics_PF_Summer_2024_pdf.txt` · `.../10060_..._202412_Exam_pdf.txt` + `..._202412_Answers_pdf.txt` · `.../10060_..._202506_Exam_Copy_pdf.txt` + `..._202506_Answers_pdf.txt` · `.../10060_Fysik_PG_Physics_PF_20251222_pdf.txt` · `.../examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` + `..._10062_2025_solutions_pdf.txt` · `.../fallContent_eksamenstr_ning_10060_2024_l_sning_pdf.txt` · `/Users/ayushman/02-Resources/Physics/project/docs/CONVENTIONS.md`, `CURRICULUM.md`, `topic-sources.json`, `opgave-transcription-notes.md`, `docs/topics/forces.md` |

---

## 1. Topic identity and scope

**What this topic is.** The first electromagnetism topic of the autumn half: how charge is quantified and conserved, how charged bodies exert forces (Coulomb), how those forces are re-expressed as an *electric field* that lives in space independently of the test charge, how to compute fields of point charges and of continuous charge distributions, and how the resulting conservative interaction is stored as electric potential energy and released as kinetic energy.

**Model statement (from noter-07, verbatim intent).** *"I denne note står ladningerne stille eller bevæger sig så langsomomt, at magnetiske virkninger kan ignoreres (elektrostatik). Ladninger regnes som punktladninger eller kuglesymmetriske fordelinger i vakuum … Luft ændrer kræfterne med under en promille og regnes som vakuum."* Everything in this topic is therefore **electrostatics**: charges at rest or moving slowly enough that magnetic effects ($q\mathbf v\times\mathbf B$) can be neglected. Static distributions only for the field computations; dynamic behaviour (a particle moving in a field) is still within scope because the *source* charges are static.

**What is in scope.** Charge quantization and conservation; conductors, insulators, charging by induction, polarization; Coulomb's law and superposition; electric field as force per unit charge; field lines; field of continuous distributions (line, surface, volume charge; infinite line, ring, disk, infinite plane, parallel plates); the uniform-field projectile analogy for a charged particle; electric potential energy of point-charge systems; energy conservation in electrostatic systems; the electrostatics/gravitation analogy.

**What is out of scope (and where it goes).** Electric *potential* ($V$), potential difference and equipotentials (ch. 7.2–7.6) belong to `electric-potential-currents`, except for §7.1 potential *energy*, which is here. Gauss's law (OpenStax ch. 6) is **not** pensum: the infinite-plane field must be obtained by direct integration, as the E26_07 deck does (slide 30). Capacitance, current, resistance, drift velocity: `electric-potential-currents`. Magnetism: `sources-magnetic-field`.

**Why the topic matters for the exam.** The topic carries at least one multi-part question in every recent paper, and the recurrent patterns are (a) direction/sign reasoning on charge arrangements, (b) field magnitude and direction for point charges and infinite surfaces, (c) potential-energy sign and energy-conservation arithmetic, (d) reading field-line diagrams. See §11 for the per-paper count.

---

## 2. Concepts

Ordered so that each concept uses only earlier ones. "(Bridge)" marks a concept that imports a result from another topic.

### 2.1 Electric charge, quantization and conservation

**Principle.** Charge is a scalar property of matter with exactly two signs, positive and negative. The smallest freely transferable unit of charge is the elementary charge $e$; all charge in nature comes in integer multiples of it. Charge is conserved in every closed system. Matter in the three states (conductors, insulators, isolated) responds differently to a charged object: charges in a conductor move freely, charges in an insulator are bound, and a charged object brought near an isolated neutral conductor induces a charge separation without net transfer.

**Governing equations.**

- $q = n e,\quad n \in \mathbb{Z}$ — **FUNDAMENTAL LAW** (charge quantization; $e = 1.602\times10^{-19}\,\mathrm{C}$).
- $q_{\text{total}} = \text{constant}$ — **FUNDAMENTAL LAW** (conservation of charge in a closed system).
- $\vec F_{12} = -\vec F_{21}$ — **FUNDAMENTAL LAW** (Newton's third law applied to charge–charge interaction).

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $q$ | electric charge | C | $\mathsf{Q}$ |
| $e$ | elementary charge | C | $\mathsf{Q}$ |
| $n$ | integer charge number | – | – |
| $\epsilon_0$ | vacuum permittivity | $\mathrm{C^2/(N\,m^2)}$ = F/m | $\mathsf{M^{-1}L^{-3}T^{2}Q^{2}}$ |
| $k$ | Coulomb constant $1/(4\pi\epsilon_0)$ | $\mathrm{N\,m^2/C^2}$ | $\mathsf{ML^{3}T^{-2}Q^{-2}}$ |

**Assumptions and validity.** Quantization is exact for free charges in the macroscopic world; in the standard model the elementary charges are $e$, $e/3$, $2e/3$ (quarks) — but quarks are confined, so free particles always carry $\pm e$, $\pm 2e$, $\pm 3e$. "Conserved" means conserved for the closed system: charge may leave an *open* system by crossing the boundary.

**Common misconception.** "The proton has charge $+e$ and the electron $-e$, so a neutral atom is charged because of the mass difference." No: the neutron is neutral and the net charge of an atom is exactly zero ($+Ze - Ze = 0$).

**Exam note.** The E26_07 deck's Vevox poll 1 asks *what is an electric charge* — the correct level of answer is "a scalar property with two signs, quantized in units of $e$, conserved"; it is **not** "a dimension" and not "an excess/deficit of electrons" only (proton-dominated positive ions exist). The E26_07 deck slide 14 explicitly tabulates the gravity-vs-electrostatics comparison that exam question types rely on.

### 2.2 Coulomb's law and superposition

**Principle.** Two point charges exert on each other a mutual force that is along the line joining them, proportional to the product of the charges and to the inverse square of their separation. The force exerted by a *collection* of charges is the vector sum of the individual Coulomb forces (superposition), because the electrostatic interaction is linear in each charge.

**Governing equations.**

- $\displaystyle \vec F_{12} = k\,\frac{q_1 q_2}{r_{12}^2}\,\hat r_{12} = \frac{1}{4\pi\epsilon_0}\frac{q_1q_2}{r_{12}^{2}}\hat r_{12}$ — **FUNDAMENTAL LAW** (Coulomb's law; $\hat r_{12}$ points from charge 1 to charge 2; $k = 8.99\times10^{9}\,\mathrm{N\,m^2/C^2}$, $\epsilon_0 = 8.85\times10^{-12}\,\mathrm{C^2/(N\,m^2)}$).
- $\displaystyle \vec F = k\sum_{i}\frac{q_i q_0}{r_i^2}\,\hat r_i$ — **MATHEMATICAL IDENTITY** (superposition; the sum runs over all source charges $i$, $q_0$ is the test charge).
- $\displaystyle \vec F_{1\leftarrow 2} = -\vec F_{2\leftarrow 1}$ — **FUNDAMENTAL LAW** (Newton's 3rd law; holds for Coulomb forces, including in superposition, because the interaction is symmetric).

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $F$ | force magnitude | N | $\mathsf{MLT^{-2}}$ |
| $r_{12}$ | separation between the two charges | m | $\mathsf{L}$ |
| $\hat r_{12}$ | unit vector from 1 to 2 | – | – |
| $k$ | $1/(4\pi\epsilon_0)$ | $\mathrm{N\,m^2/C^2}$ | $\mathsf{ML^{3}T^{-2}Q^{-2}}$ |

**Assumptions and validity.** Point charges (or spheres whose size is negligible compared with $r$, where spherical symmetry lets you use the centre as the point). Static charges (otherwise magnetic effects enter). Coulomb's law is exact in classical electrostatics for point charges; it is the *fundamental law* from which fields and potentials are derived, not a fit. In a medium with permittivity $\epsilon$ replace $\epsilon_0\to\epsilon=\epsilon_r\epsilon_0$; in air $\epsilon_r = 1.0006$, i.e. a change of well under a per mille — which is why air is treated as vacuum in this course.

**Common misconception.** Writing $F = k|q_1q_2|/r^2$ and then taking the direction from the sign of the product hides the geometry. The direction is decided by the *signs of the charges*: like signs repel, unlike signs attract. See §6, misconception 3.

**Exam note.** The E26_07 Vevox question *"Hvilken retning peger de(n) virkende kræft(er) på partiklen med ladning $q_2$"* (slides 11–12) is exactly this: sign of charge $+$ force direction on $q_2$, with the geometry of the 3-charge figure $q_1 = 2e$, $q_2 = -3e$, $q_3 = -5e$ at separations $d$ and $2d$ (deck slide 10). The 2025 training paper Q18 and the 2024 Danish training paper Spørgsmål 18 are the same idea with four charges at the corners of a square.

### 2.3 The electric field

**Principle.** The electric field is the electric force per unit *positive* test charge at a point, and it is a property of space that exists whether or not a test charge is placed there. The field of a point charge is the Coulomb force per unit charge, so it has the same $1/r^2$ radial dependence. The field of several charges is the vector sum of their individual fields.

**Governing equations.**

- $\displaystyle \vec E(\vec r) \equiv \frac{\vec F}{q_{\text{test}}}$ — **MATHEMATICAL IDENTITY** (definition; $q_{\text{test}}>0$ so that $\vec E$ has the direction of the force on a positive test charge).
- $\displaystyle \vec F = q\,\vec E$ — **FUNDAMENTAL LAW** (force on a charge $q$ in a field; note the sign: for $q<0$ the force is *opposite* to $\vec E$).
- $\displaystyle \vec E(\vec r) = k\,\frac{q}{r^2}\,\hat r$ — **DERIVED FORMULA UNDER ASSUMPTIONS** (point charge, static, vacuum; from Coulomb's law divided by $q$).
- $\displaystyle \vec E = \sum_i \vec E_i$ — **MATHEMATICAL IDENTITY** (superposition of fields; linearity).
- $\displaystyle \vec E = -\nabla V$ — **DERIVED FORMULA UNDER ASSUMPTIONS** (introduces the next topic's $V$; useful only as the bridge to `electric-potential-currents`).

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $E$ | electric field strength | N/C = V/m | $\mathsf{MLT^{-2}Q^{-1}}$ |
| $q_{\text{test}}$ | positive test charge | C | $\mathsf{Q}$ |
| $\hat r$ | unit vector from the source charge to the field point | – | – |

**Assumptions and validity.** The test charge must be small enough not to disturb the source distribution; the field is then independent of $q_{\text{test}}$. For continuous sources the test charge must be a point. "Force per unit charge" is a definition, not a law; the *law* is Coulomb's law.

**Common misconception.** "$E$ is the force on *the* charge" — no: $E$ is defined with a **positive** test charge and is a property of the point in space; the force on an electron is $\vec F = -e\vec E$, i.e. opposite to the field.

**Exam note.** Deck slide 24 states $F_E = qE$ and the field-line convention (lines leave positive charges, enter negative charges). The 2025 June exam Q21 (proton plus an unknown particle, an electron deflected at 45°) tests exactly the "force on an electron is opposite to $\vec E$" point; the December 2025 paper Q17 asks for the field direction given a charge and a deflection.

### 2.4 Field lines and fields of continuous charge distributions

**Principle.** A field line is a curve whose tangent at every point is the local field direction; its density represents the field magnitude. Field lines start on positive charges, end on negative charges, never cross, and are closed loops only for the fully electrostatic-plus-magnetic case (never in pure electrostatics). A continuous charge distribution is described by a density and the field is the integral of the point-charge field over the distribution.

**Governing equations.**

- $\displaystyle \vec E(\vec r) = k\int \frac{dq}{r^2}\,\hat r = \frac{1}{4\pi\epsilon_0}\int\frac{dq}{r^2}\hat r$ — **DERIVED FORMULA UNDER ASSUMPTIONS** (continuum approximation: the distribution is smooth at the scale of the integration element).
- $\displaystyle \vec E = \frac{1}{4\pi\epsilon_0}\int\frac{\lambda\,dl}{r^2}\hat r$ (line charge), $\displaystyle \frac{1}{4\pi\epsilon_0}\int\frac{\sigma\,dA}{r^2}\hat r$ (surface), $\displaystyle \frac{1}{4\pi\epsilon_0}\int\frac{\rho\,dV}{r^2}\hat r$ (volume) — **DERIVED FORMULA UNDER ASSUMPTIONS**.
- $\displaystyle E = \frac{\lambda}{2\pi\epsilon_0 r}$ (infinite line) — **DERIVED FORMULA UNDER ASSUMPTIONS** (infinite, thin, uniform line charge).
- $\displaystyle E = \frac{Q z}{4\pi\epsilon_0 (z^2+R^2)^{3/2}}$ (ring, on axis) — **DERIVED FORMULA UNDER ASSUMPTIONS** (uniform ring of radius $R$, total charge $Q$, field point on the symmetry axis at distance $z$).
- $\displaystyle E = \frac{\lambda L}{4\pi\epsilon_0\, z\sqrt{z^2+L^2/4}}$ (finite line of length $L$, on its perpendicular bisector at distance $z$) — **DERIVED FORMULA UNDER ASSUMPTIONS** (uniform).
- $\displaystyle E = \frac{|\sigma|}{2\epsilon_0}\Big(1-\frac{z}{\sqrt{R^2+z^2}}\Big)$ (uniform disk of radius $R$) — **DERIVED FORMULA UNDER ASSUMPTIONS** (uniform disk; on axis).
- $\displaystyle E = \frac{|\sigma|}{2\epsilon_0}$ (infinite plane) — **DERIVED FORMULA UNDER ASSUMPTIONS** (direct integration; Gauss's law is *not* in pensum).
- $\displaystyle E_{\text{between}} = \frac{\sigma}{\epsilon_0},\quad E_{\text{outside}} = 0$ (two parallel plates, $\pm\sigma$) — **DERIVED FORMULA UNDER ASSUMPTIONS** (each plate contributes $\sigma/2\epsilon_0$; charges on the outer faces neglected).

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $\lambda$ | linear charge density | C/m | $\mathsf{QL^{-1}}$ |
| $\sigma$ | surface charge density | C/m² | $\mathsf{QL^{-2}}$ |
| $\rho$ | volume charge density | C/m³ | $\mathsf{QL^{-3}}$ |
| $dq$ | infinitesimal charge | C | $\mathsf{Q}$ |
| $R$ | radius of ring/disk | m | $\mathsf{L}$ |
| $L$ | length of line charge | m | $\mathsf{L}$ |
| $z$ | axial distance from the distribution | m | $\mathsf{L}$ |

**Assumptions and validity.** All the closed forms require high symmetry (spherical, cylindrical, planar, axial) so that transverse components cancel. For the infinite plane the "point" must be at a distance from the plane that is negligible compared with the lateral extent, and the plane must be effectively infinite — the deck's slide-30 derivation integrates over a disc of radius $r\to\infty$. Air is treated as vacuum. The density is uniform unless stated.

**Common misconception.** "The field of an infinite sheet is $\sigma/\epsilon_0$." That is the field *between* two parallel plates; a *single* infinite sheet gives $\sigma/(2\epsilon_0)$ — a factor of two. This is the single most common factor-of-two error in this topic; see §6 misconception 4.

**Exam note.** The June 2025 exam Q20 (a charged particle above a charged floor) is exactly the infinite-plane case; the deck slide 30 works the integral with $dA = dx\,dy = r\,dr\,d\theta$ and $\cos\phi = a/\sqrt{r^2+a^2}$. The Vevox poll *"Hvilke af cirklerne er negative ladninger?"* (slides 27–28) reads field-line/charge signs off a picture.

### 2.5 Motion of a charged particle in a uniform field (Bridge)

**Principle.** In a spatially uniform electric field the force on a particle of charge $q$ is constant ($\vec F = q\vec E$), so the acceleration is constant and the motion is exactly the projectile motion already known from `kinematics-2d`, with $g$ replaced by $qE/m$ and the sign of $q$ fixing whether the acceleration is along or against $\vec E$.

**Governing equations.**

- $\displaystyle \vec a = \frac{q\vec E}{m}$ — **DERIVED FORMULA UNDER ASSUMPTIONS** (uniform $\vec E$, non-relativistic, no other forces).
- $\displaystyle x = v_{0x}t,\qquad y = v_{0y}t+\tfrac12 a t^2,\qquad v = v_0+\vec a t$ — **MATHEMATICAL IDENTITY** (constant-acceleration kinematics).
- $\displaystyle \Delta K = \tfrac12 m v_f^2-\tfrac12 m v_0^2 = qE\,\Delta x$ — **DERIVED FORMULA UNDER ASSUMPTIONS** (work–energy with uniform field along $x$).

**Definitions.** $a$ = acceleration magnitude (m/s², $\mathsf{LT^{-2}}$); $v_0$ = initial speed (m/s, $\mathsf{LT^{-1}}$).

**Assumptions and validity.** Uniform field over the whole trajectory; non-relativistic ($v \ll c$); the field is not altered by the particle's own charge; ignore gravity unless explicitly combined with it (then $a_y = g - qE/m$ for a particle with $qE$ upward).

**Common misconception.** "The particle curves, so it must be in a non-uniform field." A constant force gives a parabola; curvature does not imply non-uniformity. Conversely, a non-uniform field does not in general give a closed orbit.

**Exam note.** Deck slide 24 and the December 2025 paper Q16 (a 53 g ball with $q = 0.13$ mC released from 20 cm, find $a$ and $v$ after 0.65 s) and the 2024 December exam Q20 (a string with tension $T = 3qE$) test this concept directly.

### 2.6 Electric potential energy, conservative interaction and energy conservation

**Principle.** The electrostatic force is conservative: the work it does along any path between two points depends only on the endpoints, and the work around any closed loop is zero. The interaction energy of two point charges, with $U\to 0$ as $r\to\infty$, is $U = kq_1q_2/r$; the total energy of a system of $N$ charges is the sum over all distinct pairs, each counted once. Energy conservation then turns electrostatic problems into kinematics problems: the electric potential energy lost becomes kinetic energy gained.

**Governing equations.**

- $\displaystyle U(r) = k\frac{q_1q_2}{r} = \frac{q_1q_2}{4\pi\epsilon_0 r}$ — **DERIVED FORMULA UNDER ASSUMPTIONS** (point charges, vacuum, $U(\infty)=0$).
- $\displaystyle W_{\text{elec}} = -\Delta U = U_i - U_f$ — **FUNDAMENTAL LAW** (energy conservation with a conservative force).
- $\displaystyle W_{\text{elec}} = \int_{\text{path}} \vec F\cdot d\vec l$ — **MATHEMATICAL IDENTITY** (definition of work by the electric force).
- $\displaystyle U_{\text{system}} = \frac12\sum_{i=1}^{N}\sum_{j=1}^{N} \frac{k\,q_iq_j}{r_{ij}} = k\sum_{i<j}\frac{q_iq_j}{r_{ij}}$ — **DERIVED FORMULA UNDER ASSUMPTIONS** (work to assemble the system from infinity; the $1/2$ in the double sum removes double counting).
- $\displaystyle K_1 + U_1 = K_2 + U_2$ — **FUNDAMENTAL LAW** (conservation of mechanical energy in an electrostatic system).

**Definitions.** $U$ = electric potential energy (J, $\mathsf{ML^{2}T^{-2}}$); $W$ = work done by the electric force (J, $\mathsf{ML^{2}T^{-2}}$); $r_{ij}$ = separation of charges $i$ and $j$ (m, $\mathsf{L}$).

**Assumptions and validity.** The charges are the only interacting bodies (or other interactions are accounted for separately). $U(\infty)=0$ fixes the arbitrary additive constant. For $N>2$ charges the energy is the sum over **pairs**, and a pair is counted **once**.

**Common misconception.** "The potential energy of two like charges is positive, so the system is unstable." Correct: like charges give $U>0$ and repel, so the energy *decreases* as they fly apart to $U=0$; unlike charges give $U<0$ and attract, so energy is released. The Vevox poll *"Hvad er fortegnet på den elektriske potentielle energi?"* (slides 15–16) tests exactly this. Also: "counting too few pairs" when finding $U$ for multiple charges is listed among the *Fire typiske fejl* of noter-07.

**Exam note.** The December 2024 exam Q21 (electron in circular motion) and the weekly-sheet Exercise 23.19 (work = $q(V_B-V_A)$) are energy-conservation problems; the June 2025 exam Q20 gives a kinetic energy at impact, i.e. an energy budget in a uniform field.

### 2.7 Electrostatics versus gravitation (comparison concept)

**Principle.** Gravitation and electrostatics have the *same* functional form (inverse square, conservative, potential $\propto 1/r$ with the opposite sign convention for attraction) but different strengths and signs. This is the fastest route to a sanity check on any force or energy answer.

**Governing equations.**

- $\displaystyle F_g = G\frac{m_1m_2}{r^2},\qquad F_E = k\frac{|q_1q_2|}{r^2}$ — **FUNDAMENTAL LAW** (both).
- $\displaystyle \frac{F_E}{F_g} = \frac{k}{G}\frac{|q_1q_2|}{m_1m_2}$ — **MATHEMATICAL IDENTITY** (ratio of the two).
- $\displaystyle U_g = -\frac{Gm_1m_2}{r},\qquad U_E = +\frac{kq_1q_2}{r}$ — **DERIVED FORMULA UNDER ASSUMPTIONS** (sign conventions: gravitational energy is negative for attraction, electric energy is negative for *unlike* charges).

**Assumptions and validity.** Isolated two-body systems, Newtonian limit for gravity, Coulomb limit for electrostatics.

**Common misconception.** "Because both go as $1/r^2$, the electric force is also attractive." The sign is set by the charges, not by the functional form.

**Exam note.** Deck slide 14 is the comparison table; the Vevox poll *"Gravitatationel og elektrisk kraft — hvad er sandt?"* (slides 19–20) has four options built on this. In a hydrogen atom the electric force is about $2.3\times10^{39}$ times the gravitational force between proton and electron — the ratio quoted in the deck and worth remembering as an order-of-magnitude check.

---

## 3. Equation catalogue

Tags: **FL** = fundamental law · **DF** = derived formula under assumptions · **AP** = approximation · **MI** = mathematical identity. Note numbers (7.1)–(7.13) are the note's own numbering (`noter-07-ladning-og-felt`); "booklet" = Formula Booklet ch. 12.

| Symbol | Equation | Physical meaning | SI unit | Dimension | Validity condition | Where derived / source |
|---|---|---|---|---|---|---|
| $q$ | $q = ne,\ n\in\mathbb{Z}$ | charge quantization | C | $\mathsf{Q}$ | free charges; quarks confined | 2.1; deck slide 8; OpenStax §5.1 |
| $q_{\rm tot}$ | $q_{\rm tot} = $ const | charge conservation | C | $\mathsf{Q}$ | closed system | 2.1; deck slide 8 |
| $\vec F_{12}$ | $\vec F_{12} = k\dfrac{q_1q_2}{r_{12}^2}\hat r_{12}$ | Coulomb force on 1 from 2 | N | $\mathsf{MLT^{-2}}$ | point charges, static, vacuum (air ≈ vacuum) | **(FL)** Coulomb's law; note (7.1); booklet; deck slide 9 |
| $F_{12}$ | $F_{12} = k\dfrac{|q_1q_2|}{r_{12}^2} = \dfrac{1}{4\pi\epsilon_0}\dfrac{|q_1q_2|}{r_{12}^2}$ | magnitude only | N | $\mathsf{MLT^{-2}}$ | as above | **(FL)**; deck slide 9 |
| $\vec F$ | $\vec F = \sum_i \vec F_i$ | superposition of forces | N | $\mathsf{MLT^{-2}}$ | linear superposition | **(MI)** note (7.2); booklet; deck slide 29 |
| $\vec F_{1\leftarrow2}$ | $\vec F_{1\leftarrow2} = -\vec F_{2\leftarrow1}$ | Newton's 3rd law | N | $\mathsf{MLT^{-2}}$ | pair interaction | **(FL)** 2.2 |
| $\vec F$ | $\vec F = \dfrac{1}{4\pi\epsilon_0}\left(\dfrac{q_1q_2}{r_1^2}\hat r_1 + \dfrac{q_2q_3}{r_2^2}\hat r_2\right)$ | 3-charge resultant (deck figure, $q_1=2e,q_2=-3e,q_3=-5e$) | N | $\mathsf{MLT^{-2}}$ | as above | **(DF)** deck slide 10; deck slide 29 |
| $\vec E$ | $\vec E = \dfrac{\vec F}{q_0}$ | definition of the field | N/C = V/m | $\mathsf{MLT^{-2}Q^{-1}}$ | $q_0>0$, small test charge | **(MI)** note (7.3); booklet |
| $\vec F$ | $\vec F = q\vec E$ | force on a charge $q$ in a field | N | $\mathsf{MLT^{-2}}$ | any $q$ (sign flips the direction) | **(FL)** note (7.3); deck slide 24 |
| $E$ | $E = k\dfrac{|q|}{r^2}$ | field of a point charge | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | static point charge, vacuum | **(DF)** note (7.4); deck slide 24 |
| $\vec E$ | $\vec E = \sum_i \vec E_i$ | superposition of fields | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | linearity | **(MI)** note (7.5); booklet |
| $\vec E$ | $\vec E = k\int\dfrac{dq}{r^2}\hat r$ | field of a continuous distribution | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | continuum smooth at the element scale | **(DF)** note (7.6); booklet |
| $\vec E$ | $\vec E = \dfrac{1}{4\pi\epsilon_0}\int\dfrac{\lambda\,dl}{r^2}\hat r$ | line-charge field | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | uniform $\lambda$ | **(DF)** booklet; note §5 |
| $\vec E$ | $\vec E = \dfrac{1}{4\pi\epsilon_0}\int\dfrac{\sigma\,dA}{r^2}\hat r$ | surface-charge field | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | uniform $\sigma$ | **(DF)** booklet; deck slide 30 |
| $\vec E$ | $\vec E = \dfrac{1}{4\pi\epsilon_0}\int\dfrac{\rho\,dV}{r^2}\hat r$ | volume-charge field | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | uniform $\rho$ | **(DF)** booklet |
| $E$ | $E = \dfrac{2k|\lambda|}{r} = \dfrac{|\lambda|}{2\pi\epsilon_0 r}$ | infinite line charge | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | infinite, thin, uniform line | **(DF)** note (7.7) |
| $E$ | $E = \dfrac{k\lambda Lz}{z\sqrt{z^2+L^2/4}}$ | finite line, on perpendicular bisector | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | uniform $\lambda$, field point on the bisector | **(DF)** note §5 ("Lige tråd") |
| $E$ | $E = \dfrac{kQz}{(z^2+R^2)^{3/2}}$ | ring of radius $R$, on axis | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | uniform ring, point on the axis | **(DF)** note §5 ("Ring") |
| $E$ | $E = \dfrac{|\sigma|}{2\epsilon_0}\left(1-\dfrac{z}{\sqrt{R^2+z^2}}\right)$ | uniform disk, on axis | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | uniform disk, point on the axis | **(DF)** note (7.8) |
| $E$ | $E = \dfrac{|\sigma|}{2\epsilon_0}$ | infinite plane | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | infinite, uniform plane | **(DF)** note (7.9); deck slide 30; booklet |
| $E$ | $E = \dfrac{\sigma}{\epsilon_0}$ between plates, $0$ outside | two parallel plates $\pm\sigma$ | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | infinite plates, away from edges | **(DF)** note §5; deck |
| $a$ | $a = \dfrac{qE}{m}$ | acceleration in a uniform field | m/s² | $\mathsf{LT^{-2}}$ | uniform $\vec E$, non-relativistic, no other force | **(DF)** note (7.10) |
| $\vec r,\vec v$ | $x = v_{0x}t,\ y = v_{0y}t+\tfrac12at^2$ | constant-acceleration kinematics | m, m/s | $\mathsf{L}$, $\mathsf{LT^{-1}}$ | constant $a$ | **(MI)** note §6 |
| $U$ | $U = k\dfrac{q_1q_2}{r}$ | potential energy of a pair | J | $\mathsf{ML^2T^{-2}}$ | point charges, $U(\infty)=0$ | **(DF)** note (7.11); OpenStax §7.1 |
| $U$ | $U = \displaystyle\sum_{i<j}k\dfrac{q_iq_j}{r_{ij}}$ | energy of $N$ charges, each pair counted once | J | $\mathsf{ML^2T^{-2}}$ | point charges, $U(\infty)=0$ | **(DF)** note (7.12) |
| $W_{\rm asm}$ | $W_{\rm asm} = \dfrac12\displaystyle\sum_{i=1}^{N}\sum_{j=1}^{N}k\dfrac{q_iq_j}{r_{ij}}$ | work to assemble the system | J | $\mathsf{ML^2T^{-2}}$ | as above; $i=j$ terms are zero | **(DF)** booklet |
| $W_{\rm felt}$ | $W_{\rm felt} = -\Delta U = U_1-U_2$ | work done by the field | J | $\mathsf{ML^2T^{-2}}$ | electrostatic field is conservative | **(FL)** note (7.13) |
| $W$ | $W = \int \vec F\cdot d\vec l$ | work definition | J | $\mathsf{ML^2T^{-2}}$ | any force | **(MI)** booklet |
| $K,U$ | $\tfrac12 mv_1^2+U_1 = \tfrac12 mv_2^2+U_2$ | energy conservation | J | $\mathsf{ML^2T^{-2}}$ | only electric forces (count both bodies' $K$) | **(FL)** note (7.13) |
| $\Delta K$ | $\tfrac12 mv_2^2-\tfrac12 mv_1^2 = qE\Delta x$ | work–energy in a uniform field | J | $\mathsf{ML^2T^{-2}}$ | uniform field along $x$, $\Delta x$ signed | **(DF)** note §7 |
| $\Delta K$ | $\Delta K = kq^2\left(\dfrac{1}{r_i}-\dfrac{1}{r_f}\right)$ | energy released by a separating pair | J | $\mathsf{ML^2T^{-2}}$ | two equal charges, static | **(DF)** note Opg. 6 |
| $v$ | $v = \sqrt{\dfrac{2U}{m}} = \sqrt{\dfrac{2k|q_1q_2|}{mr}}$ | final speed of a released charge | m/s | $\mathsf{LT^{-1}}$ | released from rest, $U_f=0$ | **(DF)** EM week1 Ex. 4(b) |
| $v$ | $v = \sqrt{\dfrac{ke^2}{mr}}$ | head-on speed of two equal charges | m/s | $\mathsf{LT^{-1}}$ | two equal charges from infinity, closest approach $r$ | **(DF)** EM week1 Ex. 7 |
| $r_{\min}$ | $r_{\min} = \dfrac{2 k\, Z e^2}{m_p v_1^2}$ | closest approach to a fixed nucleus | m | $\mathsf{L}$ | fixed target, head-on, Coulomb only | **(DF)** note Example 6 |
| $K_{\min}$ | $K_{\min} = 3k\dfrac{(2e)^2}{2r_\alpha}$ | energy to bring 3 $\alpha$-particles to touching | J | $\mathsf{ML^2T^{-2}}$ | 3 identical spheres, charge at centre | **(DF)** EM week1 Ex. 8 |
| $F_{\rm el}$ | $F_{\rm el} = mg\tan\theta,\quad T = mg\cos\theta$ | charged bob on a string | N | $\mathsf{MLT^{-2}}$ | static equilibrium, horizontal electric force | **(DF)** note Opg. 2; EM week2 |
| $q_2$ | $|q_2| = q_1\left(\dfrac{r_2}{r_1}\right)^2$ | charge needed for equilibrium | C | $\mathsf{Q}$ | two fixed charges, test charge at rest | **(DF)** EM week1 Ex. 2 |
| $E$ | $E = \dfrac{m\left(v_i^2-v_f^2\right)}{2qd}$ | field that stops a charge over distance $d$ | N/C | $\mathsf{MLT^{-2}Q^{-1}}$ | uniform field, work–energy | **(DF)** EM week1 Ex. 3 |
| $\sigma$ | $\sigma = \epsilon_0\dfrac{mg}{|q|}$ | plate charge density that levitates a droplet | C/m² | $\mathsf{QL^{-2}}$ | between two plates, $E=\sigma/\epsilon_0$ | **(DF)** note Opg. 5 |
| $h_{\max}$ | $h_{\max} = \dfrac{v_0^2\sin^2\theta}{2a}$ | apex height of a charged projectile | m | $\mathsf{L}$ | constant acceleration | **(AP)** EM week1 Ex. 6 |
| $\dfrac{F_E}{F_g}$ | $\dfrac{F_E}{F_g} = \dfrac{k}{G}\dfrac{|q_1q_2|}{m_1m_2}$ | electric vs gravitational force | – | – | both interactions present | **(MI)** deck slide 14 |
| $U_g$ | $U_g = -\dfrac{Gm_1m_2}{r}$ | gravitational potential energy | J | $\mathsf{ML^2T^{-2}}$ | Newtonian gravity | **(DF)** deck slide 14 |

Constants used throughout: $k = 8.99\times10^{9}\,\mathrm{N\,m^2/C^2}$, $\epsilon_0 = 8.85\times10^{-12}\,\mathrm{C^2/(N\,m^2)}$, $e = 1.602\times10^{-19}\,\mathrm{C}$, $m_e = 9.11\times10^{-31}\,\mathrm{kg}$, $m_p = 1.67\times10^{-27}\,\mathrm{kg}$ (nucleon mass), $G = 6.67\times10^{-11}\,\mathrm{N\,m^2/kg^2}$, $g = 9.81\,\mathrm{m/s^2}$ — the note's own rounded table (noter-07 §8). The course sources use **g = 9.81 m/s²** for this topic; no electrostatics source in this topic states a different value.

---

## 4. Derivations

### D1. Field of an infinite uniformly charged plane (no Gauss's law)

**Starting point.** Coulomb's law for an element of charge, integrated over the plane (deck slide 30; note (7.9)).
**Mathematical assumptions.** Plane in the $xy$-plane with uniform $\sigma$; field point $P$ at height $a>0$; the plane is infinite; transverse components cancel pairwise by reflection symmetry; only the $z$-component survives.
**Steps.**
1. Take an annulus of radius $r$ and width $dr$: $dA = 2\pi r\,dr$ (deck: $dA = dx\,dy = r\,dr\,d\theta$), so $dq = \sigma\,2\pi r\,dr$.
2. Distance from the annulus to $P$: $R = \sqrt{r^2+a^2}$. Field from the annulus: $dE = k\,dq/R^2$.
3. Axial component only, with $\cos\phi = a/\sqrt{r^2+a^2}$: $dE_z = k\,dq\,a/R^3 = 2\pi k\sigma a\,\dfrac{r\,dr}{(r^2+a^2)^{3/2}}$.
4. Integrate $r:0\to\infty$. Substitute $u=r^2+a^2$, $du = 2r\,dr$:
$$E_z = 2\pi k\sigma a\int_0^\infty\frac{r\,dr}{(r^2+a^2)^{3/2}} = \pi k\sigma a\int_{a^2}^{\infty}u^{-3/2}du = \pi k\sigma a\left[-2u^{-1/2}\right]_{a^2}^{\infty} = 2\pi k\sigma a\cdot\frac1a = 2\pi k\sigma.$$
5. With $k = 1/(4\pi\epsilon_0)$: $2\pi k\sigma = \sigma/(2\epsilon_0)$.
**Final expression.** $E = \dfrac{|\sigma|}{2\epsilon_0}$, directed **away** from the plane for $\sigma>0$ and **towards** it for $\sigma<0$; independent of $a$.
**Physical interpretation.** Each added annulus is farther away and carries more charge, and the two effects exactly cancel, so the field is the same at any height. This is why a charged infinite plane is the standard "constant field" source for the projectile problems of §2.5.
**Where it breaks down.** Requires the plane to be effectively infinite (a finite disk needs (7.8)); ignores edge effects; assumes the test charge does not disturb $\sigma$; air is treated as vacuum ($\epsilon_r = 1.0006$).

### D2. Field on the axis of a uniformly charged ring

**Starting point.** Coulomb's law integrated over a ring of radius $R$ carrying total charge $Q$; field point on the axis at distance $z$ (note §5 "Ring").
**Mathematical assumptions.** Uniform ring; all elements at the same distance $\sqrt{R^2+z^2}$; components perpendicular to the axis cancel by rotational symmetry.
**Steps.**
1. $dq = \dfrac{Q}{2\pi}d\phi$; distance $R_{\rm f} = \sqrt{R^2+z^2}$; $dE = k\,dq/R_{\rm f}^2$.
2. Axial component: $dE_z = dE\dfrac{z}{R_{\rm f}}$.
3. Integrate: $E_z = \dfrac{kz}{R_{\rm f}^3}\int_0^{2\pi}dq = \dfrac{kQz}{(z^2+R^2)^{3/2}}$.
**Final expression.** $E = \dfrac{kQz}{(z^2+R^2)^{3/2}}$ (signed by $Qz$; zero at $z=0$).
**Physical interpretation.** $E=0$ at the centre (every element pulls equally), and far away $E \to kQ/z^2$ — the field of a point charge. The ring is the classic "field is zero somewhere but the potential is not" case.
**Where it breaks down.** Only on the axis; at $z=0$ the symmetry argument still holds but $z$-components vanish identically. Assumes a thin ring (no radial thickness).

### D3. Field of a finite line charge on its perpendicular bisector

**Starting point.** Coulomb's law for a line of length $L$, uniform density $\lambda$, lying along $x$; field point at perpendicular distance $z$ above the midpoint (note §5 "Lige tråd").
**Mathematical assumptions.** Uniform $\lambda$; the two halves of the line are mirror images, so the components along the line cancel pairwise and only the perpendicular component survives, with $\cos\theta = z/\sqrt{z^2+x^2}$.
**Steps.**
1. Element at distance $x$ from the midpoint: $dq = \lambda\,dx$; distance $\sqrt{x^2+z^2}$; $dE = k\lambda\,dx/(x^2+z^2)$.
2. Perpendicular component: $dE_z = dE\dfrac{z}{\sqrt{x^2+z^2}} = k\lambda z\dfrac{dx}{(x^2+z^2)^{3/2}}$.
3. $E_z = k\lambda z\displaystyle\int_{-L/2}^{L/2}\dfrac{dx}{(x^2+z^2)^{3/2}} = k\lambda z\left[\dfrac{x}{z^2\sqrt{x^2+z^2}}\right]_{-L/2}^{L/2} = k\lambda z\cdot\dfrac{L}{z^2\sqrt{z^2+L^2/4}}$.
4. Hence $E = \dfrac{k\lambda L}{z\sqrt{z^2+L^2/4}}$.
**Final expression.** $E = \dfrac{k\lambda L}{z\sqrt{z^2+L^2/4}}$ (equivalently $2k\lambda L/[z\sqrt{4z^2+L^2}]$).
**Physical interpretation / checks.** $L\to\infty$: $\sqrt{z^2+L^2/4}\to L/2$, so $E\to 2k\lambda/z = |\lambda|/(2\pi\epsilon_0 z)$ — the infinite-line result (7.7). $z\gg L$: $E \approx k\lambda L/z^2 = kQ/z^2$ — a point charge. Both limits are stated in the note.
**Where it breaks down.** Only on the perpendicular bisector; the line must be thin and uniform; a finite wire's field off-axis needs a full integration and no closed form.

### D4. Field on the axis of a uniformly charged disk

**Starting point.** D2 applied to concentric rings of the disk (note §5 "Skive").
**Mathematical assumptions.** Uniform $\sigma$; disk divided into rings of radius $r'$ with $dq = \sigma 2\pi r'\,dr'$; axial symmetry.
**Steps.**
1. Ring field (D2 with $Q\to dq$, $R\to r'$): $dE = \dfrac{k\,dq\,z}{(z^2+r'^2)^{3/2}} = \dfrac{2\pi k\sigma z\,r'\,dr'}{(z^2+r'^2)^{3/2}}$.
2. Integrate $r'$ from $0$ to $R$: $E = 2\pi k\sigma z\displaystyle\int_0^R\dfrac{r'\,dr'}{(z^2+r'^2)^{3/2}}$.
3. With $u = z^2+r'^2$: $E = \pi k\sigma z\left[-u^{-1/2}\right]_{z^2}^{z^2+R^2} = \pi k\sigma\left(1-\dfrac{z}{\sqrt{z^2+R^2}}\right)$.
4. $2\pi k\sigma = \sigma/(2\epsilon_0)$.
**Final expression.** $E = \dfrac{|\sigma|}{2\epsilon_0}\left(1-\dfrac{z}{\sqrt{R^2+z^2}}\right)$.
**Checks.** $R\to\infty$ gives (7.9) $E=|\sigma|/(2\epsilon_0)$; $z\gg R$: $z/\sqrt{z^2+R^2}\approx 1-R^2/(2z^2)$, so $E\approx \sigma R^2/(4\epsilon_0 z^2) = kQ/z^2$ — point charge.
**Where it breaks down.** Axis only; uniform $\sigma$; a non-uniform disk needs the ring integral applied to $d\sigma(r')$.

### D5. Potential energy of two point charges

**Starting point.** Work done by the Coulomb force while one charge is moved quasi-statically from infinity to distance $r$ (note (7.11), "Udledning af (7.11)"; OpenStax §7.1).
**Mathematical assumptions.** Charges are points; the moving charge does not disturb the source; $U(\infty)=0$; the force is conservative so the work is path-independent.
**Steps.**
1. Force at separation $r$: $F = k|q_1q_2|/r^2$ (attractive for unlike signs).
2. Quasi-static move means the external force equals the Coulomb force at each instant; the work done *by the field* on a charge moving inward (unlike signs) is $W_{\rm felt} = \int_\infty^r F\,dr'$.
3. $\displaystyle\int_\infty^r \dfrac{k|q_1q_2|}{r'^2}dr' = k|q_1q_2|\left[-\frac1{r'}\right]_\infty^{r} = -\dfrac{k|q_1q_2|}{r}$.
4. With $W_{\rm felt} = -\Delta U$ and $U(\infty)=0$: $U(r) = \dfrac{k|q_1q_2|}{r}$ for attraction; the signed form $U = kq_1q_2/r$ covers repulsion as well.
**Final expression.** $U = kq_1q_2/r = \dfrac{q_1q_2}{4\pi\epsilon_0 r}$.
**Physical interpretation.** $U>0$ for like charges (must be supplied to bring them together); $U<0$ for unlike charges (energy is released). $U\to0$ at infinity by construction.
**Where it breaks down.** Overlapping extended charges (then the point-charge form is wrong); a screening medium changes $\epsilon_0\to\epsilon$.

### D6. Energy of a system of $N$ charges: the pairwise sum

**Starting point.** D5 applied to every pair (note (7.12)).
**Mathematical assumptions.** Point charges; $U=0$ when all charges are infinitely separated; "assembling" means bringing the charges in one at a time from infinity to their final positions while the already-placed charges are held fixed.
**Steps.**
1. Bring charge 1 in: $U = 0$.
2. Bring charge 2 in: it interacts with charge 1 only, so $\Delta U_2 = kq_1q_2/r_{12}$.
3. Bring charge 3 in: it interacts with charges 1 and 2, so $\Delta U_3 = kq_1q_3/r_{13} + kq_2q_3/r_{23}$.
4. In general $U = \displaystyle\sum_{i<j}k\dfrac{q_iq_j}{r_{ij}}$.
5. Writing the same sum as a double sum counts each pair twice, so $U = \dfrac12\displaystyle\sum_{i=1}^N\sum_{j=1}^N k\dfrac{q_iq_j}{r_{ij}}$ (the $i=j$ terms vanish because $q_i^2/r_{ii}$ is undefined — they are omitted, not zero).
**Final expression.** $U = \sum_{i<j}kq_iq_j/r_{ij} = \tfrac12\sum_i\sum_j kq_iq_j/r_{ij}$.
**Physical interpretation.** The energy of a charge system is *not* the sum of "energies of the charges"; it is a property of the pairs. The factor $\tfrac12$ in the double sum is a counting device, not a physical factor.
**Where it breaks down.** $N=2$ gives no double counting; the formula still holds. Breaks down for overlapping extended distributions. Note: the assembly work equals the final energy because the field is conservative.

### D7. Closest approach / escape speed from energy conservation

**Starting point.** Conservation of energy in an electrostatic system (note (7.13); EM week1 Ex. 4, 7, 8; note Example 6).
**Mathematical assumptions.** Only electrostatic forces; the target is fixed or the two bodies' kinetic energies are both counted; the moving particle's own field does not back-react.
**Steps.**
1. Energy conservation: $K_1 + U_1 = K_2 + U_2$.
2. **Release from rest at infinity** ($K_1 = 0$, $U_1 = 0$), speed $v$ at separation $r$: $\tfrac12 mv^2 = k|q_1q_2|/r \Rightarrow v = \sqrt{2k|q_1q_2|/(mr)}$ (EM week1 Ex. 4b).
3. **Head-on approach** of two equal charges from infinity to closest approach $r$ (both moving, $v=0$ there): $K_i = \tfrac12 m v^2 + \tfrac12 m v^2 = mv^2$ and $U = ke^2/r$, so $mv^2 = ke^2/r \Rightarrow v = \sqrt{ke^2/(mr)}$ (EM week1 Ex. 7).
4. **Fixed nucleus** (note Example 6): $\tfrac12 m_pv_1^2 = kZe^2/r_{\min} \Rightarrow r_{\min} = 2kZe^2/(m_pv_1^2)$; for $Z=79$, $v_1 = 2.0\times10^7$ m/s: $K_1 = 3.3\times10^{-13}$ J and $r_{\min} = 5.5\times10^{-14}$ m.
5. **Three identical $\alpha$-particles** brought to touching (EM week1 Ex. 8): each centre is $2r_\alpha = 3.36\times10^{-15}$ m from the others, so $K_{\min} = 3k(2e)^2/(2r_\alpha) = 0.824$ pJ.
**Physical interpretation.** Energy stored in the Coulomb interaction is converted to kinetic energy; the "distance of closest approach" is a measure of the energy available.
**Where it breaksdown.** Ignores magnetic effects (the ions in Ex. 7 move fast — at $8.3\times10^6$ m/s, $v/c \approx 0.03$, so the error is small but not zero), radiation, and the finite size of nuclei; in Ex. 7 nuclear forces enter at $r = 10^{-15}$ m, which is exactly where the Coulomb calculation is asked to stop.

### D8. Field between two parallel plates by superposition

**Starting point.** D1 applied to each plate separately, then superposition.
**Mathematical assumptions.** Both plates infinite with uniform $\pm\sigma$; edge effects neglected; the field of the "outer" faces is ignored (thin plates, no net charge on the outer faces in the parallel-plate geometry).
**Steps.**
1. Plate A ($+\sigma$): $E_A = \sigma/(2\epsilon_0)$, away from A. Plate B ($-\sigma$): $E_B = |\sigma|/(2\epsilon_0)$, towards B.
2. Between the plates the two contributions point the same way: $E = \sigma/(2\epsilon_0)+\sigma/(2\epsilon_0) = \sigma/\epsilon_0$.
3. Outside the plates the contributions point oppositely and cancel: $E = 0$.
**Final expression.** $E = \sigma/\epsilon_0$ between, $0$ outside; uniform and directed from $+$ to $-$.
**Physical interpretation.** This is the capacitor field (capacitance itself belongs to `electric-potential-currents`). It is the reason the note's droplet example (Opg. 5) works: with one plate the field halves to $\sigma/(2\epsilon_0)$, which halves the electric force and leaves a net downward $mg/2$.
**Where it breaks down.** Away from the edges of a real capacitor; for finite plates the field is non-uniform near the edges; assumes no free charge on the outer surfaces.

---

## 5. Problem categories

Six categories cover the whole topic. Each is written as Recognition → Method → Solution steps → Verification → Common mistakes → Exam link, followed by a worked numerical example whose answer is taken from an official source (course answer key or the official solution file).

### PC-A — Coulomb force and equilibrium of a test charge

- **Recognition.** "Find the force between two charges"; "what charge is needed for equilibrium"; a charge on a line between two fixed charges; a charged ball on a string next to a fixed charge.
- **Method.** Coulomb's law per pair; require the vector sum of forces on the *test* charge to vanish; use one component equation at a time (horizontal and vertical separately).
- **Solution steps.** (1) Draw and label the geometry; convert to SI (cm→m, nC→C). (2) Compute each pair force $F = k|q_1q_2|/r^2$ with $r$ **between centres**. (3) Fix the direction from the signs. (4) Write the component equations (for a string: $T\cos\theta = mg$, $T\sin\theta = F_{\rm el}$). (5) Solve; check the sign of the unknown against the required direction of the force.
- **Verification.** Dimensional check on $F$; for equilibrium, verify the *magnitude* consistency ($|q_2| = q_1(r_2/r_1)^2$ must hold) and that the direction you assumed is self-consistent.
- **Common mistakes.** Using the distance from the edge of a charged body instead of centre to centre; forgetting the sign of $q$; solving for the string tension as $mg$ instead of $mg/\cos\theta$; converting nC to nC.
- **Exam link.** EM week1 Ex. 2; EM week2 Ex. 5 (equilibrium reasoning); Dec-2024 exam Q20 (string tension $T = 3qE$).

**Worked example (EM week1 Ex. 2, official answer key: F).** An electron and two fixed spherically symmetric charge distributions on a line: $q_1 = 1$ nC, electron at 1 cm to its right, $q_2 = ?$ at 2 cm to the right of $q_1$ (so 3 cm from the electron). For equilibrium the two forces on the electron must cancel: $\dfrac{k|q_1|q_e}{r_1^2} = \dfrac{k|q_2|q_e}{r_2^2}$ with $r_1 = 0.010$ m, $r_2 = 0.030$ m, so $|q_2| = q_1(r_2/r_1)^2 = 1\,\mathrm{nC}\times 9 = 9$ nC. To oppose the attraction to the positive $q_1$, $q_2$ must be **negative**: $q_2 = -9$ nC → **official answer F**.

### PC-B — Vector superposition of forces and fields

- **Recognition.** Two or more charges; "find the total force/field at a point"; a symmetric arrangement where the answer is *not* zero.
- **Method.** Compute each contribution separately, resolve into components **before** summing, sum components, then get the magnitude and direction.
- **Solution steps.** (1) Find $r$ to each source; (2) get $E_i = k|q_i|/r_i^2$; (3) draw the direction of each $E_i$ (away from $+$, towards $-$, into the page/out of the page as needed); (4) resolve with $\cos\theta$/$\sin\theta$ or with a 3-4-5 triangle; (5) $E=\sqrt{E_x^2+E_y^2}$, $\theta = \arctan(E_y/E_x)$; (6) sanity-check the direction against the geometry.
- **Verification.** Check that the symmetry is used *correctly*: equal distances do **not** imply cancellation unless the charges are also equal in magnitude and sign. Check that the final direction is physically sensible (e.g. net field at the midpoint of a $+$ and a $-$ pair points from $+$ to $-$).
- **Common mistakes.** Adding magnitudes; taking the direction from the formula's sign; forgetting the $1/r^2$ weighting when charges differ; mixing $E$ and $F$ (forgetting the test charge).
- **Exam link.** Deck slides 29–30; Vevox Q11–12 (direction of the force on $q_2$); EM week1 Ex. 1; 2025 training paper Q18; Dec-2025 exam Q19.

**Worked example (note Opg. 1, official note solution).** $q_1 = +4.0$ nC at $(-3.0\,\mathrm{cm};0)$, $q_2 = -2.0$ nC at $(+3.0\,\mathrm{cm};0)$, field point $P = (0;4.0\,\mathrm{cm})$. $r = \sqrt{0.030^2+0.040^2} = 0.050$ m to both. $E_1 = k|q_1|/r^2 = 1.44\times10^4$ N/C (up and to the right), $E_2 = k|q_2|/r^2 = 7.19\times10^3$ N/C (down and to the right). With the 3-4-5 triangle: $E_x = \tfrac35(E_1+E_2) = 1.29\times10^4$ N/C, $E_y = \tfrac45(E_1-E_2) = 5.75\times10^3$ N/C. Hence $E = 1.4\times10^4$ N/C at $\theta = \arctan(E_y/E_x) = 24^\circ$ above the $+x$ axis — **to the right and slightly up**. (The same configuration appears as EM week1 Ex. 1, whose official answer is **D) Upwards**.)

### PC-C — Field of continuous charge distributions and infinite surfaces

- **Recognition.** "Infinite sheet", "charged plate", "charged disk", "charged ring", "infinite wire"; anything with $\sigma$, $\lambda$, $\rho$.
- **Method.** Use the closed forms, each with its symmetry condition; for an infinite surface, one plate gives $\sigma/(2\epsilon_0)$, two plates $\sigma/\epsilon_0$ between them.
- **Solution steps.** (1) Identify the symmetry and the correct closed form; (2) check the geometry (on-axis? on the bisector? far field?); (3) convert $\sigma$ or $\lambda$ to SI; (4) compute and attach the direction; (5) for a single sheet, remember the field exists on **both** sides and is the same magnitude on each.
- **Verification.** Limiting cases: for the disk, $R\to\infty$ gives $\sigma/(2\epsilon_0)$ and $z\gg R$ gives $kQ/z^2$; for the ring, $E(0)=0$ and $E\to kQ/z^2$; for the plates, $E=0$ outside.
- **Common mistakes.** The factor of two for one vs two plates; putting the field of a disk only on one side; using the plane formula at a distance comparable with the disk radius; treating the field of an infinite sheet as falling off with distance.
- **Exam link.** Deck slide 30 (worked integral for the infinite plane); June-2025 exam Q20 (charged particle above a charged floor); Dec-2025 exam Q18 (options in kV/m).

**Worked example (note Opg. 5, official note solution).** A droplet $m = 5.0\times10^{-12}$ kg, $q = -2.0\times10^{-15}$ C hovers between two horizontal plates carrying $+\sigma$ (top) and $-\sigma$ (bottom). Between the plates both contributions point down, $E = \sigma/\epsilon_0$. Levitation: $|q|E = mg \Rightarrow E = mg/|q| = (5.0\times10^{-12}\times9.81)/(2.0\times10^{-15}) = 2.45\times10^4$ N/C, hence $\sigma = \epsilon_0 E = 8.85\times10^{-12}\times2.45\times10^4 = 2.2\times10^{-7}$ C/m². **Official answers: $E = 2.45\times10^4$ N/C, $\sigma = 2.2\times10^{-7}$ C/m².** (Same numbers as EM week1 Ex. 5's answer E, $E = 2.6\times10^4$ N/C — see §9 for that separate case.)

### PC-D — Charged particle in a uniform field (projectile analogy)

- **Recognition.** "Find the acceleration/speed/time of a charge in a field"; "does it reach the plate"; two field regions with different directions.
- **Method.** Either projectile kinematics ($a = qE/m$) or work–energy ($\Delta K = qE\Delta x$). Both must agree.
- **Solution steps.** (1) Find $E$ from the source (often an infinite plane, (7.9)); (2) $F = qE$, with the direction flipped if $q<0$; (3) $a = F/m$; (4) projectile kinematics with $a$ in place of $g$, or $\Delta K = qE\Delta x$ with signed $\Delta x$; (5) compare the apex height with the available distance to decide whether the particle hits the surface or escapes.
- **Verification.** Check the sign of $\Delta K$ against the direction of the force relative to the displacement; check $v^2 = v_0^2 + 2a\Delta x$; compare the two methods.
- **Common mistakes.** Using $g$ instead of $qE/m$; treating the acceleration as pointing along the *velocity* (it points along the *force*); comparing the apex height with the plate distance in the wrong direction; assuming the field is uniform when the source is a finite sheet.
- **Exam link.** EM week1 Ex. 6 (official: $F = 9.05\times10^{-15}$ N; projectile motion; does **not** fall back on the material); June-2025 exam Q20; Dec-2025 exam Q16; deck slide 24.

**Worked example (note Opg. 3, official note solution).** A proton is released from rest at the left edge of a field region $L_1 = 2.0$ cm with $E_1 = 2.0\times10^3$ N/C to the right, then enters a region $L_2 = 3.0$ cm with $E_2 = 1.0\times10^3$ N/C to the left. $K_1 = eE_1L_1 = 1.602\times10^{-19}\times2.0\times10^3\times0.020 = 6.408\times10^{-18}$ J, so $v_1 = \sqrt{2K_1/m_p} = 8.8\times10^4$ m/s. In the second region $W_2 = -eE_2L_2 = -4.806\times10^{-18}$ J, so $K_2 = 1.602\times10^{-18}$ J and $v_2 = 4.4\times10^4$ m/s. **It does pass through** — the field removes less energy than the proton has. The speed is halved, the kinetic energy quartered.

### PC-E — Potential energy, work and energy conservation

- **Recognition.** "Potential energy", "work done by the field", "final speed when far away", "closest approach", "energy needed to bring charges together".
- **Method.** Use $U = kq_1q_2/r$ (pairs), $W_{\rm felt} = -\Delta U$, and $K_1 + U_1 = K_2 + U_2$. Always count **both** bodies' kinetic energies when both move.
- **Solution steps.** (1) Fix the reference $U=0$ at infinity. (2) For two charges, one $U$ term. For $N$ charges, one term per pair. (3) Write the energy equation with the correct initial/final states. (4) Solve for the unknown. (5) Interpret the sign.
- **Verification.** Check $U\to0$ at infinity; check that the *field* does positive work when the potential energy decreases ($W_{\rm felt} = U_1-U_2 > 0$); check the sign of the external work is opposite.
- **Common mistakes.** Taking $U = k|q_1q_2|/r$ (losing the sign); counting a pair twice or omitting pairs; computing work as $F\cdot d$ with the *initial* force (the Coulomb force changes along the path — in note Opg. 4 it is 9× larger at the end than at the start); forgetting the second body's kinetic energy.
- **Exam link.** EM week1 Ex. 4 (official: $6.31\times10^{-17}$ J; $1.18\times10^7$ m/s), Ex. 7 (official: D, $8.31\times10^6$ m/s), Ex. 8 (official: D, $0.824$ pJ); note Example 6 ($r_{\min} = 5.5\times10^{-14}$ m); 2025 training paper Q18 ($U<0$).

**Worked example (EM week1 Ex. 4, official answer key: a) $6.31\times10^{-17}$ J, b) $1.18\times10^7$ m/s).** $q_1 = +3$ nC and $q_2 = -70$ nC fixed on the $x$-axis; an electron at rest is 30 cm from $q_1$ and 1.30 m from $q_2$. $U = kq_eq_1/r_1 + kq_eq_2/r_2 = -1.44\times10^{-17} + 7.75\times10^{-17} = +6.31\times10^{-17}$ J. Released from rest, far away ($U_f=0$): $v = \sqrt{2U/m_e} = \sqrt{2\times6.31\times10^{-17}/9.11\times10^{-31}} = 1.18\times10^7$ m/s.

### PC-F — Statics and dynamics with gravity plus an electric force

- **Recognition.** A charged bob on a string; a levitating droplet between plates; a ball thrown with a charge; a charged particle above a charged floor.
- **Method.** Write Newton's second law in components *including* $mg$ and $qE$; the electric force may be horizontal (string) or vertical (plates).
- **Solution steps.** (1) Identify the direction of $E$ (from the plate/plane rules) and the sign of $q$ → direction of $F_{\rm el}$. (2) Resolve forces. (3) Solve. (4) If the situation changes with time (a plate removed), recompute the new net force and redo the kinematics.
- **Verification.** Check the resulting acceleration is physically consistent (e.g. a negatively charged droplet between $\pm\sigma$ plates is pushed *up*); check the time by $\sqrt{2h/a}$.
- **Common mistakes.** Forgetting gravity entirely in a string problem; putting the electric force in the wrong direction for a negative charge; not re-computing the field after a plate is removed (the factor-of-two trap); treating the electric force as the only force in a projectile problem.
- **Exam link.** Dec-2024 exam Q20 (official answer C, $T = 3qE$); June-2025 exam Q20; Dec-2025 exam Q16 (ball with $q = 0.13$ mC); deck slide 14 (gravity vs electrostatics table).

**Worked example (note Opg. 2, official note solution).** An insulating sphere $m = 0.20$ g, $q = +5.0$ nC hangs in equilibrium on a string tilted $20^\circ$ from the vertical; a fixed point charge $Q$ is 5.0 cm to the left at the same height. The electric force must be horizontal and to the right (so $Q>0$). $F_{\rm el} = mg\tan 20^\circ = 2.0\times10^{-4}\times9.81\times0.364 = 7.14\times10^{-4}$ N; then $Q = F_{\rm el}r^2/(kq) = 7.14\times10^{-4}\times0.050^2/(8.99\times10^9\times5.0\times10^{-9}) = +4.0\times10^{-8}$ C $= +40$ nC, and $T = mg\cos20^\circ = 2.1\times10^{-3}$ N.

---

## 6. Common misconceptions and traps

1. **"The sign inside Coulomb's law tells me the direction."** Wrong: the scalar formula $F = k|q_1q_2|/r^2$ has already discarded the direction. The direction is decided by the *signs of the charges* (like → repel, unlike → attract) and by the geometry. The note states it explicitly: *"Brug (7.1) til størrelsen, og bestem retningen ud fra ladningernes fortegn, ikke fra et fortegn i formlen."*
2. **"I can add the field strengths because I add them anyway."** Field strengths are vectors; add the components, then take the magnitude. In note Opg. 1 the two contributions have *equal* lengths but different directions, and the answer $1.4\times10^4$ N/C is far from the sum $2.16\times10^4$ N/C you would get by adding scalars.
3. **"The electron is pushed in the direction of $\vec E$."** $\vec F = q\vec E$, and $q<0$ for an electron, so the force is *opposite* to the field. (note: *"Feltets retning er kraftretningen for en positiv ladning, så en elektron accelererer modsat feltet."*) This is one of the four *Fire typiske fejl* of noter-07.
4. **"A charged plate produces $E = \sigma/\epsilon_0$."** That is the field *between two* parallel plates. A **single** infinite plate gives $E = \sigma/(2\epsilon_0)$ (note (7.9)); the second factor of two comes from the second plate, not from the first.
5. **"The numbers can go in as they are."** cm, nC and µC must be converted to m and C before insertion (note: *"At indsætte cm og nC uden at omregn til m og C"*). $1\,\mathrm{cm} = 0.01$ m, $1\,\mathrm{nC} = 10^{-9}$ C, $1\,\mu\mathrm{C} = 10^{-6}$ C, $1\,\mathrm{pJ} = 10^{-12}$ J.
6. **"The potential energy of the system is the sum of the energies of the charges."** It is the sum over **pairs**: $U = \sum_{i<j}kq_iq_j/r_{ij}$, each pair counted once (note: *"at tælle for få par, når U for flere ladninger skal findes"*). Note Opg. 7 has three pairs, one of which is unchanged by the move and therefore drops out of $\Delta U$.
7. **"The potential energy of two like charges is positive, so the system is unstable/energetically expensive."** $U>0$ for like charges, but $U$ *decreases* as they separate, so repulsion is energetically driven; the system's energy is lowest when they are infinitely far apart. The binding case is $U<0$ (unlike charges), and then binding requires $K+U<0$ overall.
8. **"Zero work means zero force."** Note Example 7: a positive test charge is moved slowly down the mid-perpendicular between $+q$ and $-q$; the field does **no** work ($U$ is the same everywhere on that line, so $W_{\rm felt} = 0$) yet the force in the midpoint is $4.0\times10^{-5}$ N, perpendicular to the path. Zero work along one path $\ne$ zero field.
9. **"Where the potential is zero, the field is zero."** Not the same thing. $V$ is a scalar and $\vec E = -\nabla V$; a point can have $V=0$ with a large field (e.g. the midpoint of a dipole line) — the field is the *gradient*, not the value.
10. **"Zero work on the charge means it will keep going."** In a uniform field the work is $qE\Delta x$ with **signed** $\Delta x$; the note warns explicitly that unlike the braking distance of §6, $\Delta x$ may be negative. Compare note Opg. 3, where the proton keeps moving right although the field now points left.
11. **"The acceleration points along the motion."** The acceleration points along the **force** ($q\vec E$), which is opposite to the velocity whenever the charge is being slowed (note Opg. 3; Dec-2025 exam Q17).
12. **"If the electron does not reach the plate, it escapes to infinity."** It returns along the same parabola. Compare EM week1 Ex. 6, where the apex height is 1.5 cm but the plate is only 1.0 cm away — the electron *hits* the charged distribution on the way up and never falls back on the neutral material (official answer: "No").
13. **"Use $m = 9.11\times10^{-31}$ kg for a particle unless told otherwise."** The weekly sheets deliberately vary the mass: a deuterium ion uses the nucleon mass $1.67\times10^{-27}$ kg (two nucleons) and an $\alpha$-particle four nucleons ($6.68\times10^{-27}$ kg). The note's constants table lists $m_p = 1.67\times10^{-27}$ kg with the reminder that the deuteron has two nucleons and the alpha particle four.
14. **"Gravitational and electric forces are the same, so the electron is pulled towards the proton by both."** Same *functional form*, opposite *sign convention*: $U_g = -Gm_1m_2/r$ (attractive) vs $U_E = +kq_1q_2/r$ (negative only for unlike charges). In a hydrogen atom the electric force is $\sim2.3\times10^{39}$ times the gravitational one, so gravity on charges is completely negligible (note: the field needed to balance the electron's weight is only $m_eg/e = 5.6\times10^{-11}$ N/C).

---

## 7. Calculator specifications

These become `Phys.calculator(spec)` objects on the website (`#calculators`). Every spec has the shape `{id, title, fields: [...], solve(v)}`; `solve(v)` returns `{result, steps, method, warning}` on success or `{error: "message"}` on failure. **All validation lives inside `solve()`**, and the harness probes the **first numeric field** with `-123456789`, so `solve()` must return a clean `{error}` object — never `NaN`, `undefined` or an exception — for any out-of-range input. The first numeric field of every calculator is the physically significant one. Constants are embedded: $k = 8.99\times10^{9}\,\mathrm{N\,m^2/C^2}$, $\epsilon_0 = 8.85\times10^{-12}\,\mathrm{C^2/(N\,m^2)}$, $e = 1.602\times10^{-19}$ C, $m_e = 9.11\times10^{-31}$ kg, $m_p = 1.67\times10^{-27}$ kg, $g = 9.81\,\mathrm{m/s^2}$.

### C1 `coulomb-force` — Coulomb force between two point charges

- **Governing equation.** $F = k\dfrac{|q_1q_2|}{r^2}$, $k = 8.99\times10^{9}\,\mathrm{N\,m^2/C^2}$, direction from the signs of the charges.
- **Input fields** (order matters — first numeric field is the probe target):

| key | label | unit | default | step | allowed range | out-of-range error |
|---|---|---|---|---|---|---|
| `q1` | Charge 1 | nC | 2.00 | 0.01 | −1000 … 1000 | "Charge 1 must be between −1000 nC and +1000 nC." |
| `q2` | Charge 2 | nC | −3.00 | 0.01 | −1000 … 1000 | "Charge 2 must be between −1000 nC and +1000 nC." |
| `r` | Separation (centre to centre) | cm | 10.0 | 0.1 | 0.01 … 1000 | "Separation must be between 0.01 cm and 1000 cm." |

- **Unknown solved for.** The magnitude of the force on charge 1, and its direction (attractive / repulsive).
- **Solve algorithm.** (1) Validate every field against its range and check `r > 0`. (2) Convert: `q1C = q1*1e-9`, `q2C = q2*1e-9`, `rm = r*0.01`. (3) `F = 8.99e9 * Math.abs(q1C*q2C) / (rm*rm)`. (4) Direction: `sign(q1C) === sign(q2C) ? "repulsive — the force on charge 1 points away from charge 2" : "attractive — the force on charge 1 points towards charge 2"`. (5) Return the value with `Phys.num`/`Phys.fmt` and a step list.
- **Validation rules.** `r` strictly positive; at least one of `q1`, `q2` must be non-zero (otherwise return `{error: "At least one charge must be non-zero — the force is undefined without a direction."}`); NaN/undefined input → `{error: "All fields must be numbers."}`.
- **Intermediate steps displayed.** Converted SI values; $q_1q_2$ with sign; $r^2$; the substituted expression `8.99e9 * |6.00e-18| / 0.0100^2`; the result in N and in µN; the direction sentence.
- **Explanation of method.** "Coulomb's law gives the magnitude; the direction comes from the signs of the charges, never from a sign inside the formula. For several charges, add the forces as vectors."
- **Verification.** Dimensional check: $[\mathrm{N\,m^2/C^2}]\cdot[\mathrm{C^2}]/[\mathrm{m^2}] = \mathrm{N}$. Limiting case: doubling `r` must reduce the force by exactly a factor 4 (a self-check the notebook asserts).
- **Worked test case.** `q1 = 2.00`, `q2 = −3.00`, `r = 10.0` → $|q_1q_2| = 6.00\times10^{-18}$ C², $r^2 = 1.00\times10^{-2}$ m², $F = 5.39\times10^{-6}$ N = 5.39 µN, **attractive** (opposite signs).

### C2 `field-superposition` — Net electric field at a point from up to three point charges

- **Governing equation.** $\vec E = \sum_i k\dfrac{q_i}{r_i^2}\hat r_i$, resolved into $x$ and $y$ components.
- **Input fields.** The first three are the source charges (nC), the next six are their positions (cm); the field point is fixed at the origin of the field-point frame given by `px`, `py`.

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `q1` | Charge 1 | nC | 1.00 | 0.01 | −1000 … 1000 |
| `q2` | Charge 2 | nC | −1.00 | 0.01 | −1000 … 1000 |
| `q3` | Charge 3 | nC | 0.00 | 0.01 | −1000 … 1000 |
| `x1`,`y1` | Position of charge 1 | cm | −10.0, 0.0 | 0.1 | −1000 … 1000 |
| `x2`,`y2` | Position of charge 2 | cm | 10.0, 0.0 | 0.1 | −1000 … 1000 |
| `x3`,`y3` | Position of charge 3 | cm | 0.0, 10.0 | 0.1 | −1000 … 1000 |
| `px`,`py` | Field point | cm | 0.0, 0.0 | 0.1 | −1000 … 1000 |

- **Unknown solved for.** $|E|$ (N/C) and the direction $\theta$ measured from the $+x$ axis (degrees, counter-clockwise, $0…360^\circ$).
- **Solve algorithm.** (1) Validate all ranges; reject any source that coincides with the field point (`r = 0` → `{error: "A charge cannot be placed at the field point."}`). (2) Convert nC→C and cm→m. (3) For each charge: `r = hypot(px-xi, py-yi)`; `E_i = k*q_i/r^2`; direction vector `(px-xi, py-yi)/r`; accumulate `Ex += E_i*ux`, `Ey += E_i*uy`. (4) `E = hypot(Ex, Ey)`; `theta = atan2(Ey, Ex)` converted to degrees and normalised to $0…360^\circ$. (5) Return magnitude and direction.
- **Validation rules.** Range checks per field; coincident source/field point → error; if all charges are zero, return `{error: "At least one charge must be non-zero."}`.
- **Intermediate steps displayed.** A table of $r_i$ (m), $E_i$ (N/C), $\hat r_i$, $E_{ix}$, $E_{iy}$; then $\Sigma E_x$, $\Sigma E_y$; then $E$ and $\theta$.
- **Explanation of method.** "Fields are vectors: resolve each contribution into components before adding. A negative charge gives a field pointing *towards* it, which the signed formula handles automatically."
- **Verification.** Dimensional check on each term (N/C). Limiting case: with a single charge the result must equal $k|q|/r^2$ to three significant figures (the notebook asserts this). Direction check: for one positive charge the computed angle must point from the charge to the field point.
- **Worked test case (note Opg. 1, official solution $E = 1.4\times10^4$ N/C at $24^\circ$).** $q_1 = +4.00$ nC at $(-3.0, 0)$ cm, $q_2 = -2.00$ nC at $(+3.0, 0)$ cm, $q_3 = 0$, field point $(0, 4.0)$ cm → $E_x = 1.29\times10^4$ N/C, $E_y = 5.75\times10^3$ N/C, $E = 1.4\times10^4$ N/C, $\theta = 24^\circ$.

### C3 `surface-field` — Field of one or two infinite charged surfaces

- **Governing equation.** $E_{\rm single} = \dfrac{|\sigma|}{2\epsilon_0}$; $E_{\rm between} = \dfrac{\sigma}{\epsilon_0}$; $E_{\rm outside} = 0$.
- **Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `sigma` | Surface charge density (magnitude) | µC/m² | 1.00 | 0.01 | 0 … 1000 |
| `plates` | Number of plates (1 or 2) | – | 1 | 1 | 1 … 2 (integer) |
| `qsign` | Sign of the plate charge (−1 or +1) | – | 1 | 2 | −1 or +1 |
| `distance` | Distance from the plate(s) | cm | 1.00 | 0.1 | 0.001 … 1000 (informational only) |

- **Unknown solved for.** The field strength (N/C) and the direction (towards/away from the surface).
- **Solve algorithm.** (1) Validate ranges; `plates` must be 1 or 2 (integer) else error. (2) `E1 = sigma*1e-6 / (2*8.85e-12)`. (3) If `plates === 1`: `E = E1`. If `plates === 2`: between the plates `E = 2*E1`, outside `E = 0` — the calculator reports the *between-plates* value and states in the warning that the exterior field is zero. (4) Direction: for `qsign > 0` the field points *away* from the positive surface, for `qsign < 0` *towards* it; with two plates the field runs from $+$ to $-$.
- **Validation rules.** `plates` must be an integer in {1, 2}; `sigma` must be > 0 in the stated range; `qsign` must be ±1; `distance` may be zero but must not be negative.
- **Intermediate steps displayed.** $\sigma$ in C/m²; $2\epsilon_0 = 1.77\times10^{-11}$ C²/(N·m²); the substituted expression; the factor of two when two plates are present; the resulting value in N/C and V/m.
- **Explanation of method.** "One infinite sheet produces half of the field between two sheets. The distance does not enter — the field of an infinite sheet is independent of distance."
- **Verification.** Dimensional check: $\mathrm{C/m^2}/\mathrm{C^2/(N\,m^2)} = \mathrm{N/C}$. Limiting case: `plates = 2` must return exactly twice the `plates = 1` value for the same $\sigma$ (asserted in the notebook).
- **Worked test case.** $\sigma = 1.00$ µC/m², one plate → $E = 1.00\times10^{-6}/(1.77\times10^{-11}) = 5.65\times10^4$ N/C, away from a positive sheet. Two plates → $E = 1.13\times10^5$ N/C between them, zero outside.

### C4 `pair-energy` — Potential energy, work and final speed of two charges

- **Governing equation.** $U = k\dfrac{q_1q_2}{r}$; $W_{\rm felt} = U_1-U_2$; $\tfrac12mv_2^2 = U_1$ (released from rest at $r_1$).
- **Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `q1` | Charge 1 | nC | 2.00 | 0.01 | −1000 … 1000 |
| `q2` | Charge 2 | nC | −6.00 | 0.01 | −1000 … 1000 |
| `r1` | Initial separation | cm | 12.0 | 0.1 | 0.01 … 1000 |
| `r2` | Final separation | cm | 4.0 | 0.1 | 0.01 … 1000 |
| `mass` | Mass of the moving charge | u (atomic mass units) | 1.00 | 0.01 | 0.001 … 100000 |
| `m2` | Mass of the second charge (0 = fixed) | u | 0.00 | 0.01 | 0 … 100000 |

- **Unknown solved for.** $U$ at $r_1$ and at $r_2$ (J and µJ), the work done by the field (J), the work done by the external agent, and the final speed of the moving charge(s) if released from rest at $r_1$ (m/s).
- **Solve algorithm.** (1) Validate; $r_1,r_2 > 0$. (2) Convert: charges to C, distances to m, mass in u to kg ($1\ \mathrm{u} = 1.66054\times10^{-27}$ kg; electron 1.00866 u, proton 1.00728 u, deuteron 2.014 u, alpha 4.002 u — provide a dropdown `particle` that sets `mass`/`m2` automatically). (3) `U(r) = k*q1*q2/r`. (4) `Wfelt = U1 - U2`; `Wext = U2 - U1`. (5) Speed: $K_1 = U_1$ (from rest) → distribute over the two bodies by momentum conservation when `m2 > 0`: $v_1 = v_2\,\dfrac{m_2}{m_1+m_2}$, $v_2 = v_1\,\dfrac{m_1}{m_1+m_2}$ with $\tfrac12 m_1v_1^2+\tfrac12 m_2v_2^2 = U_1$; when `m2 = 0` the second charge is fixed and $v = \sqrt{2U_1/m_1}$. (6) If $U_1 < 0$ the pair is bound; return a warning that the charge cannot reach infinity.
- **Validation rules.** Range checks; $r_1, r_2 > 0$; at least one of `q1`, `q2` non-zero; `mass > 0`.
- **Intermediate steps displayed.** Converted SI values; each $U$ term with sign; $W_{\rm felt}$ and $W_{\rm ext}$; the speed equation with the substituted numbers.
- **Explanation of method.** "Energy of a pair of charges, with the zero point at infinity. The field is conservative, so the work it does is $-\Delta U$ regardless of the path."
- **Verification.** Dimensional check on $U$ (J). Limiting case: $r_1 = r_2$ must give $W_{\rm felt} = 0$ exactly; $U$ must scale as $1/r$ (doubling $r$ halves $|U|$).
- **Worked test case (note Opg. 4, official solution).** $q_1 = -6.00$ nC (fixed), $q_2 = +2.00$ nC (the moving ball), $r_1 = 12.0$ cm, $r_2 = 4.0$ cm → $U_1 = -0.899$ µJ, $U_2 = -2.697$ µJ, $W_{\rm felt} = +1.8$ µJ, $W_{\rm ext} = -1.8$ µJ. Warning: "The Coulomb force grows during the move — it is 9× larger at $r_2$ than at $r_1$, so $F\cdot d$ with the initial force is wrong."

### C5 `uniform-field-motion` — Charged particle in a uniform field

- **Governing equation.** $a = \dfrac{qE}{m}$ and the projectile relations $x = v_0x\,t$, $y = v_{0y}t+\tfrac12at^2$.
- **Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `q` | Charge of the particle | nC | −1.60 | 0.01 | −1000 … 1000 |
| `m` | Mass of the particle | u | 0.0005486 | 0.000001 | 0.000001 … 100000 |
| `E` | Field strength | kV/m | 10.0 | 0.1 | 0 … 1000 |
| `v0` | Initial speed | 1e6 m/s | 2.00 | 0.01 | 0 … 100 |
| `theta` | Initial direction measured from the field direction | ° | 0.0 | 1 | 0 … 180 |
| `d` | Distance to the surface (0 = free flight) | cm | 1.00 | 0.1 | 0 … 1000 |

- **Unknown solved for.** The acceleration (m/s², with direction along or against $\vec E$), the apex height $h_{\max}$ (m), the time to the apex, the time to reach the surface, and the range along the surface.
- **Solve algorithm.** (1) Validate; `m > 0`. (2) Convert nC→C, u→kg, kV/m→V/m, 1e6 m/s→m/s, cm→m. (3) `a_signed = q*E/m` (positive = along $\vec E$). (4) `v_par = v0*cos(theta)`, `v_perp = v0*sin(theta)`. (5) `t_apex = v_perp/|a|`, `h_max = v_perp^2/(2|a|)`. (6) If `d > 0`: solve $\tfrac12|a|t^2 = d$ for $t$, then `range = v_par * t`; if `h_max < d`, report "the particle does not reach the surface" and return `h_max` as the maximum distance. (7) Return everything with signs and a clear statement of the direction of the force (for `q < 0` the force is opposite $\vec E$).
- **Validation rules.** Range checks; `m > 0`; `E >= 0`; if `E = 0` return `{error: "The field strength is zero, so there is no acceleration."}`.
- **Intermediate steps displayed.** Converted SI values; $F = qE$; $a$; the velocity components; $t_{\rm apex}$; $h_{\max}$; the surface-crossing time and range.
- **Explanation of method.** "A uniform field gives a constant force, so the motion is exactly projectile motion with $g$ replaced by $qE/m$. The sign of $q$ decides whether the acceleration is along or against the field."
- **Verification.** Dimensional check on $a$. Limiting case: `theta = 90°` must give `v_par = 0` and a zero range; `d = 0` must return the free-flight apex height.
- **Worked test case (EM week1 Ex. 6, official $F = 9.05\times10^{-15}$ N).** An electron at 1.0 cm under an infinite plane with $\sigma = 1.0$ µC/m² ($\sigma < 0$): $E = |\sigma|/(2\epsilon_0) = 5.65\times10^4$ N/C, $F = eE = 9.05\times10^{-15}$ N, $a = 9.93\times10^{15}$ m/s², apex $h_{\max} = 1.5$ cm > $d = 1.0$ cm → **the electron hits the charged plane before the apex and never returns to the neutral material** (official answer for "will it fall back on the material": No).

---

## 8. Simulation specifications

These become `Phys.canvasStage(canvas, opts)` stages on the website (`#simulations`). The API available is `stage.X` / `stage.Y` (canvas-to-world transforms), `stage.drawGrid()`, `stage.theme()`, `stage.arrow()`, `stage.label()`, and `Phys.animate((dt, t) => {...}, () => {...})` with a fixed-timestep accumulator so the physics does not depend on the frame rate. World units are metres; the stage converts to pixels through `stage.X`/`stage.Y`.

### S1 `field-lines` — Field lines and field vectors of a small set of point charges

- **Purpose.** Show *where* the field points, how field lines start and end, where the field is zero and where it is strongest, and how a small change in one charge rearranges the whole picture. This is the visual answer to "which way does it point?" questions.
- **Governing equations.** $\vec E(\vec r) = \sum_{i=1}^{N} k\dfrac{q_i}{|\vec r-\vec r_i|^3}(\vec r-\vec r_i)$, with $k = 8.99\times10^{9}\,\mathrm{N\,m^2/C^2}$; $\vec F = q\vec E$.
- **Model assumptions.** Point charges in a plane; 2D slice of a 3D field (the in-plane components only, which is the correct picture for points lying in the drawing plane); no screening; vacuum.
- **Adjustable parameters.** `q1` (−20 … +20 nC, default +10), `q2` (−20 … +20 nC, default −10), `q3` (0 … +20 nC, default 0, "off" when 0), position of the probe point `px`, `py` (−20 … +20 cm), and a display toggle for "draw field lines" vs "draw the field vector only". A "place charge" mode lets the user click on the canvas to set `q3`'s position.
- **What is drawn on the canvas.** The charges as circles (red = positive, blue = negative, radius proportional to $\sqrt{|q|}$); the probe point with its field arrow (`stage.arrow`, length $\propto\log(1+E/E_0)$ so the display stays readable over many decades); a 3D-ish "charges"/"field lines" legend; a live readout of $E_x$, $E_y$, $|E|$ in N/C at the probe.
- **What is graphed.** A small companion plot of $|E|$ along the $x$-axis through the probe, with the analytic $1/r^2$ curve for a single charge drawn for comparison.
- **Analytic comparison shown.** The probe readout is compared with the closed form $E = k\sum_i |q_i|/r_i^2$; the canvas prints the residual (should be < 1 %) so the student can trust the numeric seeding of the field lines.
- **Interpretation text.** "Field lines leave positive charges and end on negative charges. They never cross, because the field has one direction at each point. Where two charges are equal and opposite, the field at the midpoint is zero, but *between* them it points from the positive to the negative charge — the midpoint is the only null point on that line. A negative test charge is pushed *against* the arrows."
- **Exercises/exam questions illustrated.** EM week1 Ex. 1 (official answer D) — the field at the midpoint of the right edge of a $\pm q$ square points **up**; deck slides 24 and 27–28 (Vevox: which circles are negative); the 2025 training paper Q18 and the 2024 Danish training paper Spørgsmål 18 (four charges at the corners of a square: $E = 0$ at the centre, but $U \ne 0$); Dec-2025 exam Q19 (three fixed charges, field direction at the centre of an equilateral triangle); EM week2 Ex. 5 (net force on the negative charge of an equilateral triangle is vertically downward; field at the midpoint of the two positive charges is straight up).

### S2 `distribution-field` — Field of a line, a disk and an infinite plane, with the analytic curve overlaid

- **Purpose.** Replace the "just quote the formula" habit with a picture of *how* the field depends on the geometry, and let the student verify the closed forms numerically.
- **Governing equations.** $\vec E = k\int\dfrac{dq}{r^2}\hat r$; $E_{\rm line} = \dfrac{2k|\lambda|}{r}$; $E_{\rm disk}(z) = \dfrac{|\sigma|}{2\epsilon_0}\left(1-\dfrac{z}{\sqrt{R^2+z^2}}\right)$; $E_{\rm plane} = \dfrac{|\sigma|}{2\epsilon_0}$; $E_{\rm plates} = \dfrac{\sigma}{\epsilon_0}$ between the plates, $0$ outside.
- **Model assumptions.** Symmetry is exploited exactly as in D1–D4: only the components that survive the symmetry are drawn. The infinite plane is approximated by a disk of radius $R_{\max} = 200$ m and the residual truncation error is displayed.
- **Adjustable parameters.** geometry selector (`line` / `disk` / `plane` / `plates`), $\lambda$ (−5 … +5 µC/m, default +1), $\sigma$ (−5 … +5 µC/m², default +1), $R$ (disk radius, 1 … 50 cm, default 15 cm), $z$ (height, 0.1 … 50 cm, default 8 cm), and a field-point probe that can be dragged along the axis.
- **What is drawn on the canvas.** The source (wire, disk or pair of plates) with its charge sign; the probe point with the field arrow; for the disk, a shaded profile of the analytic $E(z)$ under the axis; for the plates, the fringe-free interior field arrow and a grey "outside" region marked $E=0$.
- **What is graphed.** $E$ versus distance (log-log for the line, linear for the disk/plane): the **numerically integrated** field (thin line) overlaid with the **analytic** closed form (thick line), plus a residual panel.
- **Analytic comparison shown.** The numeric integral is evaluated with a simple midpoint sum over annuli (for the disk/plane) and the closed form is drawn on top; the maximum relative difference is printed and is < 0.5 % for $R_{\max} \ge 50\,z$.
- **Interpretation text.** "The field of an infinite sheet does not fall off with distance — adding more sheet far away exactly compensates for the extra distance. That is why the field of a finite disk approaches the infinite-sheet value as the disk grows, and why the field of a ring vanishes at its centre but not at the centre of a disk with uniform surface density of both signs."
- **Exercises/exam questions illustrated.** Deck slide 30 (the infinite-plane integral, $dA = dx\,dy = r\,dr\,d\theta$, $\cos\phi = a/\sqrt{r^2+a^2}$); note (7.7)–(7.9) and note figure 7.4 (field above a charged disk, $z = 8.0$ cm, $R = 15.0$ cm); note Opg. 5 (levitating droplet between plates); EM week1 Ex. 5 (field at point A of a square arrangement, official answer E, $2.6\times10^4$ N/C); EM week1 Ex. 6 (electron under an infinite plane with $-\sigma$); June-2025 exam Q20 (particle above a charged floor); Dec-2025 exam Q18 (options in kV/m).

### S3 `energy-landscape` — Potential-energy map of a test charge, with animated release

- **Purpose.** Make the sign of $U$, the meaning of the zero point and the conservation of $K+U$ visible and tactile — the single hardest idea in the topic.
- **Governing equations.** $U(\vec r) = k\sum_{i}\dfrac{q_iq_0}{|\vec r-\vec r_i|}$; $\vec F = -\nabla U$; $K + U = $ const; $\tfrac12mv^2 = U_{\rm start}-U(\vec r)$.
- **Model assumptions.** Fixed source charges; the test charge is a point; motion is quasi-static in the display (the trajectory is drawn from the energy relation, not from an ODE, so it is exact); no radiation. The release from rest is bootstrapped: over the first step the force is very nearly constant, so the speed grows linearly from 0, the average speed over that step is $v_1/2$ and the displacement is $\tfrac12 v_1 h$ — without that first step the energy relation returns $v=0$ at the start point (where $E_{\rm tot}=U$) and the charge would never move. The test mass is a **display dial**, $m=10^{-3}$ kg: the path drawn from the energy relation does not depend on it, only the clock does, and the clock runs as $1/\sqrt m$ (at $10^{-6}$ kg the flight lasted 3.4 ms and was over before it could be read; at $10^{-3}$ kg it lasts 3.42 s). It is *not* the mass of the droplet in Opg. 5, which is $10^{-6}$ kg. The flight is stopped by a **capture guard** at $r=12$ mm from a source, because the point-charge model is singular there.
- **Adjustable parameters.** $q_0$ (−10 … +10 nC, default +1), the source charges (drag to move), the start point (click), a "release" button and a "reset" button, and a toggle that flips $q_0$ (which inverts the whole map — hills become pits).
- **What is drawn on the canvas.** A colour map of $U$ over the plane (red = positive $U$, blue = negative $U$), contour lines of equal $U$ (the "energy landscape" of note figure 7.5), the source charges, the start point, and the animated test charge with its velocity arrow.
- **What is graphed.** Along the trajectory: $U(t)$ decreasing and $K(t)$ increasing, with the sum plotted as a flat line (this is the visual proof of conservation). A second readout shows the instantaneous force direction $\vec F=-\nabla U$.
- **Analytic comparison shown.** The numeric gradient is compared with the analytic $\vec F = k\sum_i q_iq_0(\vec r-\vec r_i)/r_i^3$ at the particle's position (residual < 1 %; the built page prints 0.007 % at the end of the default flight); the total energy is plotted as a constant line whose drift is a running error indicator. $U$ and $K$ are both evaluated at the same point, so the drift of $K+U$ is round-off only: the default flight (release from rest at $(0,\,6\,\mathrm{cm})$, $q_0=+1$ nC, sources $-5$ nC and $+5$ nC at $x=\pm4.5$ cm) runs 821 steps of $\Delta t=1/240$ s, i.e. 3.4208 s, and ends captured at $r=11.8$ mm from the $-5$ nC source with $U=-3.302$ µJ, $K=3.302$ µJ, $v_{\max}=0.0813$ m/s and a maximum $|K+U-E_{\rm tot}|$ of $4\times10^{-22}$ J.
- **Interpretation text.** "A positive test charge sits in a *pit* near a negative source charge and on a *hill* near a positive one; release it and it accelerates downhill in the direction the energy falls fastest. Flip the sign of the test charge and the whole map inverts. The kinetic energy gained is exactly the potential energy lost."
- **Exercises/exam questions illustrated.** Note figure 7.5 ("Energikort: bakker og brønde") and note Example 7 (zero work along the perpendicular bisector of a dipole, yet a non-zero force $4.0\times10^{-5}$ N at the midpoint); note Opg. 7 (moving one of three charges: $U_A = -0.4495$ µJ → $U_B = -0.2697$ µJ, external work $+0.18$ µJ); note Example 6 (proton scattered by a gold nucleus); the 2025 training paper Q18 and the 2024 Danish training paper Spørgsmål 18 (the total potential energy of four corner charges is **negative**: $U = -\pi\epsilon_0 q^2/a + 2\pi\epsilon_0 q^2/(\sqrt2\,a) < 0$); Dec-2025 exam Q19 (potential sign at the centre of an equilateral triangle).

---

## 9. Exercise index

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| W1-1 | Field at the midpoint of one edge of a square of four $\pm q$ charges | 2.3, PC-B | $E = k\|q\|/r^2$; superposition | vector sum at a point | **D) Upwards** | `Exercises_and_Solutions_Exercises_EM_week1_pdf.txt` |
| W1-2 | Charge $q_2$ needed to hold an electron in equilibrium between two fixed charges | 2.2, PC-A | Coulomb; force balance | equilibrium, magnitudes then signs | **F) $q_2 = -9$ nC** | same |
| W1-3 | Field strength and direction that stops a deuterium ion over 10 cm | 2.5, PC-D | $\Delta K = qEd$ | work–energy | **D) $\approx1042$ V/m, opposite to $\vec v$** | same |
| W1-4 | Potential energy of an electron near $+3$ nC and $-70$ nC, and its final speed at infinity | 2.6, PC-E | $U = kq_1q_2/r$; $K+U$ | energy conservation | **a) $6.31\times10^{-17}$ J; b) $1.18\times10^7$ m/s** | same |
| W1-5 | Field magnitude at the midpoint of one edge of a square with $\pm q_1 = \pm100$ nC, $s = 0.50$ m | 2.3, PC-B, PC-C | $E = k\|q\|/r^2$; symmetry | resolve 4 contributions | **E) $E = 2.6\times10^4$ N/C** | same |
| W1-6 | Electron launched at $2.0\times10^7$ m/s at $60^\circ$ under an infinite plane with $-\sigma$ | 2.4, 2.5, PC-C, PC-D | $E = \|\sigma\|/2\epsilon_0$; $a = qE/m$; projectile | field → force → kinematics | **a) $9.05\times10^{-15}$ N; b) projectile motion; c) No** | same |
| W1-7 | Speed of two deuterium ions that must come within $10^{-15}$ m | 2.6, PC-E | $U = ke^2/r$; $K+U$ | energy + momentum | **D) $\approx8.31\times10^6$ m/s** | same |
| W1-8 | Minimum kinetic energy to bring three $\alpha$-particles to touching | 2.6, PC-E | pairwise $U$ | three pairs, $K_{\min}=U$ | **D) $0.824$ pJ** | same |
| W2-1 | Order of the potentials at four points of a square of $\pm q$ | 2.6 (bridge to potentials) | $V = k\sum q_i/r_i$ | superposition of $1/r$ terms | **F) $V_B > V_A = V_C > V_D$** | `..._Exercises_EM_week2_pdf.txt` |
| W2-2 | Three collinear charges in mutual equilibrium, and the zeros of the potential | 2.2, 2.6 | force balance; $V(x)$ | symmetry + sign analysis | **two correct options (B, E): outer charge $Q = 4q$ of opposite sign to the middle one; exactly two zero points of $V$** | same |
| W2-5 | Statements about two positive and one negative charge at the corners of an equilateral triangle | 2.2, 2.3, 2.6 | Coulomb; superposition; sign of $U$ | symmetry + energy bookkeeping | **B, D, E** | same |
| W2-6 | Order of the potentials at three points of a triangle carrying $-4$, $+0.5$, $+2$ nC | 2.6 (bridge) | $V = k\sum q_i/r_i$ | compare terms | **F) $V_3 > V_2 > V_1$** | same |
| N-1 | Field above two unequal charges $q_1 = +4$ nC, $q_2 = -2$ nC | 2.3, PC-B | $E = k\|q\|/r^2$ | 3-4-5 components | $E = 1.4\times10^4$ N/C, $24^\circ$ above $+x$ | `allSlides_noter_07_ladning_og_felt_html.txt` §9 Opg. 1 |
| N-2 | Charged bob on a tilted string next to an unknown fixed charge | 2.2, PC-F | $F = mg\tan\theta$; Coulomb | component balance | $Q = +40$ nC, $T = 2.1\times10^{-3}$ N | same, Opg. 2 |
| N-3 | Proton through two field regions of opposite direction | 2.5, PC-D | $\Delta K = qE\Delta x$ | work–energy | $v_1 = 8.8\times10^4$ m/s, $v_2 = 4.4\times10^4$ m/s (passes) | same, Opg. 3 |
| N-4 | Work to bring a positive ball from 12 cm to 4 cm of a negative charge | 2.6, PC-E | $U = kQq/r$; $W = -\Delta U$ | energy bookkeeping | $U_A = -0.899$ µJ, $U_B = -2.697$ µJ, $W_{\rm felt} = +1.8$ µJ | same, Opg. 4 |
| N-5 | Droplet levitating between two charged plates, then the top plate removed | 2.4, PC-F | $E = \sigma/\epsilon_0$; $a = qE/m$ | balance then kinematics | $E = 2.45\times10^4$ N/C, $\sigma = 2.2\times10^{-7}$ C/m², $t = 0.045$ s | same, Opg. 5 |
| N-6 | Two spheres of different mass released together share the released energy | 2.6, PC-E | $\Delta K = kq^2(1/r_i-1/r_f)$; momentum | energy + momentum | $v = 0.19$ m/s, $u = 0.58$ m/s | same, Opg. 6 |
| N-7 | Move one of three charges; total energy before/after and external work | 2.6, PC-E | pairwise $U$ | three pairs, one unchanged | $U_A = -0.4495$ µJ, $U_B = -0.2697$ µJ, $W_{\rm ext} = +0.18$ µJ | same, Opg. 7 |
| N-8 | Proton fired at a gold nucleus: closest approach | 2.6, PC-E | $r_{\min} = 2kZe^2/(m_pv^2)$ | energy conservation | $r_{\min} = 5.5\times10^{-14}$ m | same, Example 6 |
| N-9 | Test charge moved along the bisector of a dipole: work vs force | 2.3, 2.6 | $U = 0$ on the bisector; $F = 2kqq_0/a^2$ | symmetry | $W = 0$ but $F = 4.0\times10^{-5}$ N | same, Example 7 |
| WS-21.9.6 | Geometry of a 5-12-13 triangle to find a unit direction vector for a Coulomb force | 2.2 | cosine law; unit vectors | trigonometry + vector normalisation | $\hat r_1 = [0.38; 0.92]$ (dimensionless; the sheet gives no unit) | `opgave-transcripts/20261021__Opgaver_fra_forelsningen-1.md` — **weekly problem set (statement reconstructed)** |
| WS-21.12 | Unknown $q_2$ from a known force $F = 0.6$ N at $r = 0.30$ m | 2.2 | Coulomb | algebra | $q_2 = +10.9$ µC | `.../20261021__Opgaver_fra_forelsningen-2.md` — weekly problem set (statement reconstructed) |
| WS-21.23 | Proton stopped over 0.033 m; same charge but electron mass | 2.5 | $a = v^2/2d$; $E = ma/q$ | kinematics + Newton 2 | $a = 3.07\times10^{14}$ m/s², $E = 3.2\times10^6$ N/C (proton) / $1.74\times10^3$ N/C (electron), $t = 14.7$ ns | `.../20261021__Opgaver_fra_forelsningen-3.md` — weekly problem set (statement reconstructed); the sheet's remark that "the acceleration is identical" for the two masses is **wrong** (only $a$ from $v,d$ is identical) |
| WS-23.9 | Two protons approaching to 0.75 nm | 2.6 | $U = ke^2/r$; $K+U$ | energy conservation | $v = 1.36\times10^4$ m/s, $F = 4.09\times10^{-10}$ N, $a = 2.45\times10^{17}$ m/s² | `.../20261021__Opgaver_fra_forelsningen-4.md` — weekly problem set (statement reconstructed) |
| WS-23.19 | Work from the potential difference between two points near two charges | 2.6 | $W = q(V_B-V_A)$ | potential difference | sheet value $W = 1.4\times10^{-7}$ J — **the sheet uses $q = 3.0\times10^{-9}$ C although the problem states $q_1 = 2.0\times10^{-9}$ C; the sheet is internally inconsistent, see §12** | `.../20261028__Opgaver_fra_forelsningen-1.md` — weekly problem set (statement reconstructed) |
| EX-2412-Q20 | Charged bead on a string in a field: tension | 2.5, PC-F | component balance | Newton 2 | **C) $T = 3qE$** | `10060_..._202412_Exam_pdf.txt` + `..._Answers_pdf.txt` |
| EX-2506-Q20 | Charged particle above a charged floor | 2.4, 2.5 | $E = \sigma/2\epsilon_0$; energy | uniform field + energy | **A) hits the floor with $K = 0.26$ J** | `10060_..._202506_Exam_Copy_pdf.txt` + answers |
| EX-2506-Q22 | Reading a field-line diagram | 2.3, 2.4 | field-line rules | reading a figure | **A, E, G, I** | same |
| EX-2512-Q16/17/18 | Charged ball ($q = 0.13$ mC) released in a field: acceleration, speed, field direction and magnitude | 2.5, PC-D | $a = qE/m$; kinematics | Newton 2 | options: $a = 0.47/0.95/1.3/1.9$ m/s², $v = 0.17/0.38/0.51/0.62$ m/s, field down/up/zero, $\|E\| = 2.4$ V/m, 1.7 kV/m, 3.6 kV/m, 23 kV/m, 35 kV/m, 39 kV/m | `10060_Fysik_PG_Physics_PF_20251222_pdf.txt` (**no answer key found**, see §12) |
| TR-2025-Q18 | Four charges at the corners of a square: $E$, forces and the sign of $U$ | 2.3, 2.6 | superposition; pairwise $U$ | vector + energy analysis | **A and D correct**; B, C, E, F, G wrong ($U = -\pi\epsilon_0 q^2/a + 2\pi\epsilon_0 q^2/(\sqrt2 a) < 0$) | `examTraining_..._10060_2025_pdf.txt` + `..._10062_2025_solutions_pdf.txt`; identical question in `fallContent_eksamenstr_ning_10060_2024_l_sning_pdf.txt` (Spørgsmål 18) |

*Out of scope for this topic but present in the same exercise sets: EM week2 Ex. 3 (drift velocity, mass per metre) and Ex. 4 (HVDC transmission) belong to `electric-potential-currents`; the weekly sheet `20261028__Opgaver_fra_forelsningen-2.md` (conduction in metals, $n_e = 8.34\times10^{28}$ e⁻/m³, $v_d = -4.54\times10^{-4}$ m/s) is likewise a currents-topic sheet.*

### Worked solution guide

**Basic — W1-2 (equilibrium of an electron between two fixed charges).** The electron sits between $q_1 = +1$ nC (1 cm away) and the unknown $q_2$ (3 cm away). For a net force of zero the two magnitudes must match: $k|q_1|q_e/r_1^2 = k|q_2|q_e/r_2^2$, so $|q_2| = q_1(r_2/r_1)^2 = 1\,\mathrm{nC}\times(3/1)^2 = 9$ nC. To oppose the attraction towards the positive $q_1$, the second charge must push the electron the other way, so $q_2$ must be negative. **Official answer: F) $q_2 = -9$ nC.** Note that the electron's own charge cancels from the equation — the equilibrium condition for a *test* charge does not depend on the test charge's magnitude, only on its sign.

**Basic — W1-3 (field that stops a deuterium ion).** The deuterium ion carries $+e$ and has mass $2\times1.67\times10^{-27} = 3.34\times10^{-27}$ kg (two nucleons — not the electron mass). Work–energy: $\tfrac12mv^2 = qE d$, so $E = mv^2/(2qd) = 3.34\times10^{-27}\times(10^5)^2/(2\times1.602\times10^{-19}\times0.10) = 3.34\times10^{-17}/3.204\times10^{-20} = 1.04\times10^3$ V/m. The ion moves in $+v$ and must be slowed, so the force — and hence $\vec E$ for a positive charge — must point **opposite** to $\vec v$. **Official answer: D) $\approx1042$ V/m, opposite to $\vec v$.** Options A and D have the same magnitude, so the direction is the whole discriminator.

**Standard — W1-5 (field at the midpoint of a square edge).** Square of side $s = 0.50$ m; the two charges adjacent to the midpoint are at $s/2 = 0.25$ m and the two opposite at $\sqrt{s^2+(s/2)^2} = 0.559$ m. The two near charges both contribute upward: $2\times kq_1/(s/2)^2 = 8kq_1/s^2$. The two far charges both contribute downward: each contributes $kq_1/(5s^2/4)$ with vertical factor $1/\sqrt5$, i.e. $4kq_1/(5\sqrt5\,s^2)$ downward each. So $E = \frac{8kq_1}{s^2}\left(1-\frac{1}{5\sqrt5}\right) = \frac{2q_1}{\pi\epsilon_0 s^2}\left(1-\frac{1}{5\sqrt5}\right) = 2.9\times10^4\times0.9106 = 2.6\times10^4$ N/C, upward. **Official answer: E) $E = 2.6\times10^4$ N/C.** The horizontal components of the two far charges cancel; the vertical ones add. (The printed solution file has a mangled intermediate expression for $E_y$; the reconstruction above reproduces the official answer exactly.)

**Standard — W1-4 (electron released between two fixed charges).** The electron is 30 cm from $q_1 = +3$ nC and 1.30 m from $q_2 = -70$ nC. The pair energies are $kq_eq_1/r_1 = -1.44\times10^{-17}$ J (attractive) and $kq_eq_2/r_2 = +7.75\times10^{-17}$ J (repulsive, longer distance), so $U = +6.31\times10^{-17}$ J. Released from rest, far away means $U\to0$ and $K_f = U_i$: $v = \sqrt{2U/m_e} = \sqrt{2\times6.31\times10^{-17}/9.11\times10^{-31}} = 1.18\times10^7$ m/s. **Official answers: a) $6.31\times10^{-17}$ J, b) $1.18\times10^7$ m/s.** The energy is positive, so the electron escapes; if $U$ had been negative the electron would have been trapped.

**Hard — W1-7 (two deuterium ions).** Both ions carry $+e$ and mass $3.34\times10^{-27}$ kg. Released from infinity, they convert their whole kinetic energy into pair potential energy at the closest approach $r = 10^{-15}$ m: $\tfrac12mv^2 + \tfrac12mv^2 = ke^2/r$, i.e. $mv^2 = ke^2/r$, so $v = \sqrt{ke^2/(mr)} = \sqrt{8.99\times10^9\times(1.602\times10^{-19})^2/(3.34\times10^{-27}\times10^{-15})} = \sqrt{6.91\times10^{13}} = 8.31\times10^6$ m/s. **Official answer: D) $\approx8.31\times10^6$ m/s.** Watch the factor of two: the two ions both move, so the kinetic energy is $mv^2$, not $\tfrac12mv^2$ — forgetting this gives $1.18\times10^7$ m/s, which is not among the options.

**Hard — W1-8 (triple-alpha process).** Three $\alpha$-particles (charge $2e$, radius $1.68\times10^{-15}$ m) touching each other have their centres $2r_\alpha = 3.36\times10^{-15}$ m apart. There are three pairs, each with energy $k(2e)^2/(2r_\alpha)$, so $U = 3k(2e)^2/(2r_\alpha) = 3\times8.99\times10^9\times(3.204\times10^{-19})^2/(3.36\times10^{-15}) = 8.24\times10^{-13}$ J. The minimum initial kinetic energy equals this: $K_{\min} = 0.824$ pJ. **Official answer: D) $0.824$ pJ.** Counting only two of the three pairs gives 0.549 pJ (option C) — the classic error, and the reason note-07 lists "counting too few pairs" among its four typical mistakes.

**Hard / exam style — TR-2025-Q18 (four charges on a square).** Two charges $+q$ sit on the $x$-axis at $(\pm a, 0)$ and two charges $-q$ on the $y$-axis at $(0, \pm a)$. At the centre the field of each pair cancels, so $E = 0$ (**A correct**, and B/C about non-zero forces are wrong). The potential energy of the four-charge system is $U = -\pi\epsilon_0q^2/a + 2\pi\epsilon_0q^2/(\sqrt2\,a) < 0$: the two opposite-sign pairs ($x$-axis pairs, separation $2a$) contribute $-2kq^2/(2a) = -kq^2/a = -\pi\epsilon_0q^2/a$, while the four like-sign pairs (separation $\sqrt2 a$) contribute $+4kq^2/(\sqrt2 a) = 2\sqrt2 kq^2/a = 2\pi\epsilon_0q^2/(\sqrt2 a)$. **Official answers: A and D correct; F and G (which claim $U>0$ or a positive gradient) are wrong.**

---

## 10. Notebook plan

**Files to create** in `/Users/ayushman/02-Resources/Physics/project/notebooks/Electromagnetism/`:
- `electric-charges-fields_main.ipynb` — the primary notebook (mandatory name).
- `electric-charges-fields_exercises.ipynb` — optional second notebook with the worked exercises (the website links to it from `#exercises`).

**Existing course notebooks to reuse: there are none for this topic.** `topic-sources.json` lists `"notebooks": []` for this slug, and the 45 dumped course notebooks under `project/extracted/notebooks/` contain **no** electrostatics notebook (checked by name). The notebook must therefore be written from scratch. The reusable material is *style and helper code*, not content — take the structure, the `matplotlib.use("Agg")` pattern, the USER INPUTS block and the PASS/FAIL self-check pattern from:
- `project/extracted/notebooks/Notebooks_physics_toolkit_kinematics_forces_uncertainty_ipynb.txt` — the physics toolkit (vector helpers, unit handling) that the new notebook's helper functions should imitate in style;
- `project/extracted/notebooks/content_Work_and_Energy_Work_and_Energy_ipynb.txt` — the energy-bookkeeping and self-check idiom (a work–energy section with a printed PASS/FAIL summary);
- `project/extracted/notebooks/content_SimulatingMotion_Simulation_notebook_ipynb.txt` — the fixed-step animation idiom that the energy-landscape animation in §8/S3 should follow;
- `project/extracted/notebooks/content_Forces_Newtons_laws_notebook_ipynb.txt` — the "resolve into components before adding" plotting idiom reused for the field-vector grid.

**Required sections, in order** (CONVENTIONS §8): 1 Title + Introduction · 2 Theory and mathematical background · 3 Imports and configuration · 4 USER INPUTS · 5 Calculations and solution · 6 Visualisations · 7 Interpretation · 8 Additional experiments · 9 Exercise applications · plus a **Self-check** block (PASS/FAIL summary) placed after section 5.

**Section 1 (markdown).** What charge is, Coulomb's law, the field, the energy; the four learning objectives from deck slide 7 (know what charge is and where it occurs; use Coulomb's law; use energy conservation and electric potential energy; draw, calculate and interpret fields); the note's model statement (electrostatics, point charges, vacuum); the pensum pointer to OpenStax vol. 2 §5.1–5.6 and §7.1; the link `../../web/topics/electric-charges-fields/index.html`.

**Section 2 (markdown).** The equations of §3 with their validity conditions, the four derivations D1–D4 in prose, and the note's "Fire typiske fejl" list.

**Section 3 (code).** `import numpy as np`, `import matplotlib; matplotlib.use("Agg")` **before** `import matplotlib.pyplot as plt`, `from scipy.integrate import quad`, `import sympy as sp`. Constants: `k = 8.99e9`, `eps0 = 8.85e-12`, `e_charge = 1.602e-19`, `m_e = 9.11e-31`, `m_p = 1.67e-27`, `g = 9.81`, `u_kg = 1.66054e-27`. Helper functions:

```python
def coulomb_force(q1, q2, r):          # N, magnitudes only; direction handled separately
    return k * abs(q1 * q2) / r**2

def field_at_point(charges, positions, p):   # -> (Ex, Ey) in N/C
    Ex = Ey = 0.0
    for q, (xi, yi) in zip(charges, positions):
        dx, dy = p[0] - xi, p[1] - yi
        r = np.hypot(dx, dy)
        Ex += k * q * dx / r**3
        Ey += k * q * dy / r**3
    return Ex, Ey

def pair_energy(q1, q2, r):           # J, signed
    return k * q1 * q2 / r

def system_energy(charges, positions):  # J, each pair counted once
    return sum(pair_energy(charges[i], charges[j],
                np.hypot(*(positions[i] - positions[j])))
               for i in range(len(charges)) for j in range(i + 1, len(charges)))

def infinite_sheet_field(sigma):      # N/C, single sheet
    return abs(sigma) / (2 * eps0)

def numeric_sheet_field(sigma, R_max, z, n=4000):  # annulus midpoint sum -> N/C
    r = np.linspace(0, R_max, n)
    dq = sigma * 2 * np.pi * r * (R_max / n)
    dE_z = k * dq * z / (r**2 + z**2)**1.5
    return dE_z.sum()
```

**Section 4 — USER INPUTS block** (exact style, near the top):

```python
# ============================================================
# USER INPUTS  — edit these values and re-run this cell
# ============================================================
q1 = 2.00e-9      # charge 1            [C]
q2 = -3.00e-9     # charge 2            [C]
r12 = 0.100       # separation          [m]
sigma = 1.0e-6    # surface charge      [C/m^2]
z_probe = 0.040   # height above sheet  [m]
q_test = -1.602e-19   # test charge    [C]
m_test = 9.11e-31     # test mass     [kg]
g = 9.81          # gravity             [m/s^2]
# ============================================================
```

**Section 5 (code + markdown).** Implement the equations; print the SI conversions explicitly ("r = 0.100 m = 10.0 cm"), the pair energies, the field components, the sheet field both analytically and numerically, the trajectory of the test charge, and the energy budget $\Delta K = qE\Delta x$. Handle invalid input with `assert` (e.g. `assert r12 > 0, "separation must be positive"`) and a clear message.

**Section 6 (visualisations).**
1. Field-vector grid (quiver) around two charges, with the null point marked — analogue of S1.
2. $E$ versus distance for the infinite sheet (flat line) and for the finite disk, with the analytic $z$ curve — analogue of S2.
3. Contour map of $U(x,y)$ for a test charge with the sources — analogue of S3.
4. Trajectory of the EM week1 Ex. 6 electron (parabola) with the plate at $d = 1.0$ cm and the apex marked at 1.5 cm.
5. $K(t)$ and $U(t)$ along that trajectory, showing $K+U$ constant.
Every plot: title, axis labels **with units**, legend, grid, `plt.subplots(..., constrained_layout=True)`.

**Section 7 (interpretation, markdown).** Why the sheet field is independent of distance; why the electron in Ex. 6 hits the plate before the apex; why the potential energy of four corner charges is negative although the field at the centre is zero; the gravity/electrostatics ratio $2.3\times10^{39}$ in a hydrogen atom; the four typical mistakes.

**Section 8 (additional experiments).** (a) Change `q2` from negative to positive and watch the field null point move; (b) set `sigma` to 0 and check the sheet field vanishes; (c) increase `R_max` in `numeric_sheet_field` and watch the numeric result converge to $|\sigma|/(2\epsilon_0)$; (d) reverse `q_test` and watch the force arrow flip while the field does not.

**Section 9 (exercise applications).** W1-1, W1-2, W1-3, W1-4, W1-5, W1-6, W1-7, W1-8 and N-1…N-7, each with a short original solution, a link to `../../web/topics/electric-charges-fields/index.html#exercises` and to the relevant calculator (`#calculators`).

**Self-check block — concrete assertions with expected values** (all must PASS with the default inputs; print a PASS/FAIL table):

| # | Assertion | Expected value |
|---|---|---|
| 1 | `abs(field_at_point([q],[(0,0)],(0.1,0))[0] - k*q/0.1**2) < 1e-6` | exact single-charge field |
| 2 | `abs(numeric_sheet_field(sigma, 200, 0.05) - abs(sigma)/(2*eps0))/ (abs(sigma)/(2*eps0)) < 5e-3` | numeric annulus sum vs $\sigma/(2\epsilon_0) = 5.65\times10^4$ N/C |
| 3 | `abs(2*infinite_sheet_field(sigma) - sigma/eps0) < 1e-6*sigma/eps0` | two plates give exactly twice one sheet |
| 4 | `abs(coulomb_force(1e-9, 9e-9, 0.01) - coulomb_force(1e-9, 9e-9, 0.03)) < 1e-12` | W1-2 equilibrium: equal forces |
| 5 | `abs(E_deuteron - 1042.0)/1042.0 < 1e-2` | W1-3: $E = 1.04\times10^3$ V/m, opposite to $\vec v$ |
| 6 | `abs(E_at_A - 2.6e4)/2.6e4 < 2e-2` | W1-5: $E = 2.6\times10^4$ N/C at the edge midpoint |
| 7 | `abs(U_electron - 6.31e-17)/6.31e-17 < 1e-2` | W1-4(a): $U = 6.31\times10^{-17}$ J |
| 8 | `abs(v_final - 1.18e7)/1.18e7 < 1e-2` | W1-4(b): $v = 1.18\times10^7$ m/s |
| 9 | `abs(v_ions - 8.31e6)/8.31e6 < 1e-2` | W1-7: $v = 8.31\times10^6$ m/s |
| 10 | `abs(K_min - 0.824e-12)/0.824e-12 < 1e-2` | W1-8: $K_{\min} = 0.824$ pJ |
| 11 | `abs(np.hypot(*field_at_point([4e-9,-2e-9],[(-0.03,0),(0.03,0)],(0,0.04))) - 1.4e4)/1.4e4 < 2e-2` | note Opg. 1: $E = 1.4\times10^4$ N/C |
| 12 | `abs(theta_deg - 24.0) < 1.0` | note Opg. 1: $24^\circ$ above $+x$ |
| 13 | `max(abs(K + U - (K + U)[0]))/abs((K+U)[0]) < 1e-9` | energy conserved along the simulated trajectory |
| 14 | `sp.simplify(sp.diff(sp.Symbol('r')**-1, sp.Symbol('r'))) == -sp.Symbol('r')**-2` | sympy check of $d(1/r)/dr = -1/r^2$ used in the pair-energy derivation |
| 15 | `h_apex > d` (Ex. 6) | apex 1.5 cm > plate distance 1.0 cm → the electron hits the charged plane |

---

## 11. Examination relevance

**Course-wide format** (`allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt`): *"Eksamen • 4 timers eksamen • Multiple choice spørgsmål i stof fra hele kurset (både forår og efterår) • Alle hjælpemidler tilladt, dog ingen internetadgang eller lokal LLM."* Lectures 08:00–10:00 in 303A (aud. 42+43), problem classes 10:00–12:00 in 302. The examination therefore covers the **whole course** (spring mechanics + autumn thermal physics and electromagnetism), and the electrostatics part is a minority of a 4-hour multiple-choice paper.

**Papers checked, with the number of electrostatics questions I counted in each** (counts derived by reading the extracted text of each paper; papers where I found none are stated explicitly):

| Paper (file in `project/extracted/text/`) | Date | Questions in the paper | Electrostatics questions (counted) | Which |
|---|---|---|---|---|
| `Exams_201705_English_Exam_pdf.txt` | Sat 20 May 2017 | 15 MCQ, negative marking | **0** | none found |
| `Exams_201708_English_Exam_pdf.txt` | Sat 26 Aug 2017 | 15 MCQ, negative marking | **0** | none found |
| `Exams_201905_English_Exam_pdf.txt` | Sat 25 May 2019 | 19 MCQ, negative marking, "the right answer is given by a combination of several answers", mandatory upload of a file with arguments/equations | **0** | none found |
| `Exams_202005_English_Exam_pdf.txt` | Sat 16 May 2020 | 18 MCQ, negative marking + mandatory upload of arguments/equations | **0** | none found |
| `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` | 23 May 2024 | 14 MCQ, stated duration 2 hours | **0** | none found |
| `10060_..._202412_Exam_pdf.txt` (+ `..._Answers_pdf.txt`) | 14 Dec 2024 | 26 MCQ, **no** negative marking | **2** | Q20 (string tension $T = 3qE$; official answer **C**), Q21 (electron in circular motion; official answers **B, F**) |
| `10060_..._202506_Exam_Copy_pdf.txt` (+ `..._Answers_pdf.txt`) | June 2025 | 25 MCQ, **no** negative marking | **3** | Q20 (particle above a charged floor; official **A**: hits the floor with $K = 0.26$ J), Q21 (proton + unknown particle, electron at 45°; official **E, F, G**), Q22 (field-line diagram; official **A, E, G, I**) |
| `10060_Fysik_PG_Physics_PF_20251222_pdf.txt` | 22 Dec 2025 | 24 MCQ | **2** (3 sub-parts in one stem) | Q16–Q18 (charged ball $q = 0.13$ mC: acceleration, speed, field direction and magnitude), Q19 (three fixed charges at the corners of an equilateral triangle: sign of the potential, $\nabla V$, field direction, external work on a negative charge) — **no answer key file was found for this paper**, see §12 |
| `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` (+ `..._10062_2025_solutions_pdf.txt`) | 2025 training paper | training | **1** | Q18 (four charges at the corners of a square: $E$, forces, sign of $U$; official **A and D**). The identical question appears as Spørgsmål 18 in `fallContent_eksamenstr_ning_10060_2024_l_sning_pdf.txt` (2024 Danish training paper) |
| `fallContent_eksamenstr_ning_10060_2024_l_sning_pdf.txt` | 2024 training paper | training | **1** | Spørgsmål 18 (same as above) |

**Total counted: 8 electrostatics questions in the three most recent graded papers (Dec 2024, Jun 2025, Dec 2025) plus 1 in each of the two training papers; 0 in each of the five older papers.** This is a small but non-zero share, so electrostatics must be revised — but it is *not* the part to revise first (that is the spring mechanics half).

**Recurring question types.**
1. *Direction reasoning on a charge arrangement* (Dec-2025 Q19, training Q18, EM week2 Ex. 5): decide the direction of $\vec E$ or $\vec F$ from the signs and the geometry; decide the sign of $U$ from the pairwise sum.
2. *Field magnitude for infinite surfaces* (Jun-2025 Q20, Dec-2025 Q18): $E = |\sigma|/(2\epsilon_0)$ for one sheet, $\sigma/\epsilon_0$ between two plates; options are given in V/m or kV/m.
3. *Uniform-field kinematics and energy* (Dec-2024 Q20, Jun-2025 Q20, Dec-2025 Q16): a charged body released in a constant field — find $a$, $v$, $T$, or the energy at impact.
4. *Reading field-line diagrams* (Jun-2025 Q22): which lines start/end where, where the field is strongest, whether the field can be zero at a point.
5. *Conservative-field statements* (Jun-2025 Q21, Dec-2024 Q21): work done along a path, force at a point where the potential is constant.

**Traps that the papers actively exploit.** Forgetting to flip the force for a negative charge (Dec-2025 Q17 asks for the field direction given a deflection); the factor of two between one and two plates; treating $U$ as positive for like charges and forgetting to count each pair once (training Q18's $U<0$); confusing acceleration direction with velocity direction (Dec-2025 Q17); treating "zero work along this path" as "zero force" (note Example 7, the type of statement tested in Jun-2025 Q21).

**What to revise first, in order.**
1. §6 misconceptions 1–4 (direction from the signs; vectors not scalars; force on an electron is opposite to $\vec E$; one plate vs two plates). These cause most of the lost marks.
2. The energy bookkeeping of §5/PC-E: pair counting, the sign of $U$, and $W_{\rm felt} = -\Delta U$.
3. The uniform-field projectile (PC-D): $a = qE/m$ and the signed $\Delta x$ in $\Delta K = qE\Delta x$.
4. The closed forms for the infinite sheet and the parallel plates, with their symmetry conditions.
5. Only then: the finer continuous-distribution results (disk, ring, finite line), which have not appeared in any exam paper I could find.

**Statement of what was NOT found.** No exam paper in the repository contains a question that requires Gauss's law, the dipole field of OpenStax §5.7, or the electric potential of §7.2–7.6; those are outside the topic's pensum. And **no answer key exists for the December 2025 paper**, so the correctness of its Q16–Q19 options could not be confirmed against an official key.

---

## 12. Uncertainties and open questions

1. **No calendar date for the lecture.** The sources give "Week 7", the deck code `E26__07`, the lecturer (Alexander Simon Thrysøe) and the autumn-2026 semester, but no date. The course overview's slot (08:00–10:00, 303A) is course-wide, not specific to this lecture.
2. **No answer key for the December 2025 paper** (`10060_Fysik_PG_Physics_PF_20251222_pdf.txt`). The Q16–Q19 options are reproduced as printed; the correct choices are inferred from the physics, not confirmed officially. In the same file the micro-prefix is rendered as "m" — the text reads "q = 1.0 mC" and "s = 5.0 mC/m2" where microcoulomb is intended; the extracted text alone cannot settle this, so the numbers are quoted verbatim with that caveat.
3. **The two `dex-*` sources are off-topic.** `allSlides_dex_01a_det_ukendte_stof_html.txt` is a calorimetry DEX ("find the unknown substance") and `allSlides_dex_01b_koelekassen_html.txt` is a fridge-insulation DEX; both belong to thermodynamics, not to this topic, and contribute nothing here. They should probably be removed from this slug's source list or moved.
4. **Extraction artefacts (important when re-reading the sources).** (a) `pdftotext` mangles the printed intermediate for the $y$-component in EM week1 Ex. 5; the reconstruction in §9 reproduces the official answer $2.6\times10^4$ N/C exactly and should be used instead of the mangled string. (b) The note is MathML, and the text extraction drops every square-root sign while concatenating numerator and denominator of a fraction — so "(7.8)" appears as `1 − zR2+z2` (really $1-z/\sqrt{R^2+z^2}$) and the finite-line result appears as `kλLzz2+L2/4`. The correct finite-line result is $E = k\lambda L/\big(z\sqrt{z^2+L^2/4}\big)$; the alternative reading $k\lambda Lz/\sqrt{z^2+L^2/4}$ is dimensionally wrong (it gives N·m/C instead of N/C) and would contradict the note's own stated limits. **Do not copy the flat-text form of that formula into the website or notebook.**
5. **Weekly sheet WS-21.23 contains an incorrect statement**: "The charge is the same but the mass is different. The acceleration is identical." The acceleration derived from $v$ and the stopping distance *is* identical ($3.07\times10^{14}$ m/s²), but the *field* required is not ($3.2\times10^6$ N/C for the proton vs $1.74\times10^3$ N/C for the electron mass). The sheet's numbers are quoted as written; the misleading sentence is flagged here.
6. **Weekly sheet WS-23.19 is arithmetically inconsistent**: the problem states $q_1 = 2.0$ nC, but the worked solution multiplies by $3.0\times10^{-9}$ C to obtain $1.4\times10^{-7}$ J. The sheet's value is quoted unchanged, with the inconsistency flagged (do not "correct" it silently).
7. **All weekly-problem-set entries are labelled "weekly problem set (statement reconstructed)"** because 14 of the 35 transcribed sheets contain only the written solution, with the question stem and any figure reconstructed from the handwriting.
8. **The transcription of "Exercise 21.9.6 Modified" is geometrically ambiguous**: the placement of the point $P$ relative to the vertex $c$ and which side carries the 5 cm label were inferred from the 5-12-13 side labels and the subsequent cosine law; the answer $\hat r_1 = [0.38; 0.92]$ is a dimensionless unit vector, so the boxed answer on the sheet carries no unit.
9. **Interpretation of EM week1 Ex. 6(c)**: the official answer key records "No" for "will the electron fall back on the neutral material", while the solution prose says the electron "will hit the planar charge distribution before it reaches the top of the parabolic curve". The two are consistent once the geometry is respected (the electron is launched from the material *towards* the plane, $h_{\max} = 1.5$ cm > $d = 1.0$ cm, so it strikes the charged plane at about 1.4 cm from the launch point and never returns to the material) — but the wording of the official solution is confusing and should be clarified before the exercise is published.
10. **Conflict in the exam-format description (resolved in the shared documents).** CONVENTIONS.md used to describe the MCQ exam as "14–15 multiple-choice questions … negative marking", but the 2024 and 2025 papers contain 24–26 questions and state that wrong answers do **not** count negatively, while the two 2017 papers and the 2019/2020 papers do deduct for wrong answers. `CONVENTIONS.md` §3 has since been corrected to the per-paper rule (item count 14–26; negative marking and the neutral "Do not know" option up to and including Summer 2024 only). The course overview (E26_00) mentions only the 4-hour duration, the whole-course coverage and the aid restrictions. The count and the marking rule must still be taken from the individual paper, not from the general description.
11. **Boundary of the topic.** EM week2 Ex. 1, 2, 5 and 6 use the electric *potential* $V$, which formally belongs to `electric-potential-currents`; they are indexed here because they are built on charge configurations, superposition and the sign of $U$, but the curator should decide whether the potential-based statements live here or in the next topic.
12. **The note's own "Opgaveeksempler" (N-1 … N-9)** are stated by the note to resemble "ugens opgavesæt Exercises EM week 1"; they are not the graded set and are labelled as note examples here.
13. **Which $g$ to use.** $g = 9.81$ m/s² is used throughout this brief, matching the note's constants table and every electrostatics source in this topic. The Summer 2024 paper states $9.82\pm0.01$ m/s² for its mechanics questions — a different paper, a different topic, but worth knowing when a student compares answers across papers.
14. **Open question for the lecturer**: whether the "Exercise 21.9.6 Modified" sheet (and the other weekly sets from 21 Oct and 28 Oct 2026) will be reissued with corrected figures, and whether the EM week-1/2 answer keys are intended to be the authoritative public answers.
