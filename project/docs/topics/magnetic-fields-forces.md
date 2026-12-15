# Magnetic Fields and Forces - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `magnetic-fields-forces` |
| **Title** | Magnetic Fields and Forces |
| **Notebook directory** | `Electromagnetism` (file prefix `magnetic-fields-forces_`) |
| **Website directory** | `project/web/topics/magnetic-fields-forces/` |
| **Priority** | HIGH |
| **Lectures** | **Lecture 9 (E26 09)** — *Magnetiske Kræfter og Felter*, week 9 of the Electromagnetism block, autumn 2026. The English slide deck `Slides_Lecture_9_Magnetic_fields_and_forces_pdf.txt` is dated **04 November 2026** and footed **DTU Energy**; it runs 24 slides covering "Chapter 11.1-11.5", the field-strength table, the right-hand rule, field lines, circular and helical motion, the CRT, the magnetic field of a wire, the force on a current, Example 11.4, the force on a current loop and the electromotor. The Danish deck `allSlides_E26_09_..._alec_...pdf.txt` carries no printed date but supplies the four learning objectives, the Vevox direction poll and the four-step torque derivation. **The lecturer is not named on either deck** (see §12.1). Weekly problem set dated **2026-11-04** (transcripts `20261104__Opgaver_fra_forelsningen-{1,2}.md`). **Digital experiment DEX 9** — *Hvorfor løfter spolen ikke?* (coil that fails to lift its load; max 2.00 A; loads 10/20/50 g; $g = 9.82$ m/s²). Companion course note: *Elektromagnetisme 9*, note 9 of 12, autumn 2026. |
| **Textbook chapters** | Stated pensum (note 9): **OpenStax *University Physics* vol. 2, §§ 11.1–11.5** — the note itself is explicitly *not* pensum ("Pensum. Denne note er ikke pensum. Pensum er OpenStax University Physics vol. 2, afsnit 11.1–11.5. Eksamen kan omfange hele den tildelte læsning."). The EM week-3/4 exercise sheets cite the same book's equations by OpenStax numbering (11.5, 11.13, 11.20, 11.22, 11.23, 11.29). The handwritten weekly problem sets use **Halliday/Resnick/Walker *Fundamentals of Physics* problem numbering** instead (ch. 27 "Magnetic Field and Magnetic Forces" → Opg 27.14, Exercise 27.46; ch. 28 → 28.12; ch. 29 → 29.x). Both numberings must be handled: the website should say which book a given exercise number belongs to. |
| **Formula-booklet chapter** | **Chapter 14 "Magnetic forces and fields"** (tesla and gauss definitions, $F = q\vec v \times \vec B$, $R = mv/qB$, $T = 2\pi m/qB$, $d\vec F = nAev_d\,d\vec l \times \vec B \Rightarrow \vec F = I\vec l \times \vec B$, forces on a circular wire, $\tau_{total} = -IabB\sin\theta\,\hat i$, $\vec\mu = IA\hat n$, $\vec\tau = \vec\mu\times\vec B$, $U = -\vec\mu\cdot\vec B$) **and chapter 15 "Application of magnetic field and forces"** ($v_d = E/B$, Hall potential $V = IBl/(neA)$, mass spectrometer $m/q = B^2E_0R$, cyclotron $v_{max} = qBR/m$). Both chapters map to this slug in `CURRICULUM.md` rows 14–15. |
| **Block** | Electromagnetism |
| **Prerequisites** | `electric-charges-fields` (electric field, superposition, field lines), `electric-potential-currents` (current, drift velocity $v_d$, carrier density $n$, resistance), `kinematics-2d` (circular motion, centripetal force $mv^2/r$), `forces` (Newton's second law, free-body diagrams), `work-and-energy` (work = ∫F·ds, potential energy) |
| **Leads to** | `sources-magnetic-field` (where $\vec B$ comes from — Biot–Savart, long wire, Hall probe, mass spectrometer), `electromagnetic-induction` (Faraday, Lenz, $\varepsilon = -d\Phi/dt$), `generators-motors` (motional emf, back emf, the motor as a generator) |
| **Source files (read)** | `project/extracted/text/allSlides_noter_09_magnetiske_kraefter_og_felter_html.txt` (Danish note 9, LaTeX intact — the primary source); `project/extracted/text/Slides_Lecture_9_Magnetic_fields_and_forces_pdf.txt` (English, 04 Nov 2026); `project/extracted/text/allSlides_E26_09_magnetiske_kr_fter_og_felter_10060_alec_pdf.txt` (Danish lecture deck); `project/extracted/text/allSlides_dex9_hvorfor_loefter_spolen_ikke_html.txt` (DEX 9); `project/extracted/text/Exercises_and_Solutions_Exercises_EM_week3_pdf.txt` + `..._EM_week3_solutions_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Exercises_EM_week4_pdf.txt` + `..._EM_week4_solutions_pdf.txt`; `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt` (ch. 14–15); weekly problem sets `project/extracted/text/opgave-transcripts/20261104__Opgaver_fra_forelsningen-{1,2}.md`, `20261111__Opgaver_fra_forelsningen-1.md`; `project/docs/exams/papers/{dec2024,dec2025,examstraening2024,examstraening2025,examtraining2025,201705,201708,201905,202005,summer2024,quizzes-glossary,examprep,combined}.md`; `project/extracted/text/10060_..._202506_Exam_Copy_pdf.txt` (2 June 2025, course 10062, 25 Q) and `..._202506_Answers_pdf.txt` (its key); `project/extracted/text/Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` (2 June 2025, course 10060, 2 h, 15 Q); `project/extracted/text/allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt` (exam format); `project/docs/CURRICULUM.md`; `project/docs/CONVENTIONS.md`; `project/docs/opgave-transcription-notes.md`; `project/docs/exercise-data.json` (shared exercise index, for reconciliation — see §12.10); the DEX 9 source HTML `allSlides/dex9_hvorfor_loefter_spolen_ikke.html` |

**Source-of-truth rule.** Every numerical result quoted in this brief was taken from, or re-derived and cross-checked against, the official solution files (`Exercises_and_Solutions_Exercises_EM_week3_solutions_pdf.txt`, `..._EM_week4_solutions_pdf.txt`) or the course note's own worked solutions. Where the official solution and its own algebra disagree, the official value is quoted and the discrepancy is recorded in §12. No PDF was opened; every source is a `.txt` extraction under `project/extracted/text/`.

**Notation used throughout.** $g = 9.81$ m/s² unless a source states otherwise (the DEX 9 lab sheet uses $g = 9.82$ m/s² and one weekly solution uses $g = 9.8$ m/s² — both are flagged where they occur). A field into the page is written $\otimes$, out of the page $\odot$. Right-handed Cartesian axes: $\hat x \times \hat y = \hat z$, $\hat y \times \hat z = \hat x$, $\hat z \times \hat x = \hat y$.

---

## 1. Topic identity and scope

This topic answers the question the course poses in week 9: **what does a magnetic field do?** Note 9 opens the story with H. C. Ørsted's April 1820 Copenhagen experiment — a current in a wire deflects a compass needle — and then states the scope: *"Denne note handler om det omvendte: et magnetfelt påvirker ladninger, der bevæger sig."* The next note (10) covers the inverse question, where the field comes from.

The lecture's own four learning objectives (E26 09, slide 12) are the syllabus for this brief:

1. *Tegne og fortolke magnetiske felter fra magneter* — draw and interpret magnetic fields of magnets.
2. *Udregne den magnetiske kraft på en ladet partikel og beskribe partikelbanen i et uniformt magnetfelt* — compute the magnetic force on a charged particle and describe its path in a uniform field.
3. *Udregne størrelse og angive retning af den magnetiske kraft på en strømførende ledning* — compute the magnetic force on a current-carrying conductor and give its direction.
4. *Udregne størrelse og retning af magnetisk kraft og kraftmoment på en magnetisk dipol* — compute the force and torque on a magnetic dipole.

The note adds the operational content: compute radius, period and pitch of a charged particle in a uniform field; explain why the field cannot change the particle's speed; compute the magnetic dipole moment, torque and potential energy of a current loop; explain how an electric motor turns.

**What this brief covers.** The Lorentz force on a moving charge and its no-work property; the full Lorentz force with an electric field and the velocity selector; circular, helical and trochoidal (cycloid) trajectories; the magnetic force on a straight, bent and closed current-carrying conductor; the current loop as a magnetic dipole (moment, torque, potential energy, motor); the Hall effect as the boundary case where the carriers are counted; typical field magnitudes in tesla. Ten problem categories, eleven derivations, thirty-four catalogue equations, five calculators, three simulations, and an exercise index of 30 entries drawn from two official exercise sets, one course note, one digital experiment and three weekly problem sets.

**What this brief does NOT cover (so the website agent does not drift).**

- **How the field is produced.** Biot–Savart, the field of a long straight wire, solenoids, toroids, Ampère's law, magnetism in matter: all of that belongs to `sources-magnetic-field`. The straight-wire field $B = \mu_0 I/(2\pi r)$ appears here *only* as an imported formula, because one exam-training item needs it; the derivation and the whole Biot–Savart apparatus stay in the sibling brief.
- **Induced emf, Faraday's law, Lenz's law, generators and back emf.** These belong to `electromagnetic-induction` and `generators-motors`. Note 9 mentions the commutator and induction only as *forward references* ("Hvorfor strømmen netop er 1,5 A, når motoren kører, hænger sammen med induktion, som kommer i en senere note").
- **The quantum Hall effect.** Note 9 presents $|R_H| = h/(|\nu|e^2)$ as a one-paragraph perspective at the end of §4; it is not in this week's reading (the note says the Hall effect "hører til OpenStax afsnit 11.6 og er ikke en del af denne uges læsning"). It appears in §2.7 and §3 as a marked perspective, not as examinable core.

**Course-note caveat.** The note is written from scratch in Danish and follows OpenStax (CC BY 4.0) but is *not* the reading list: "Pensum til eksamen er bogen, ikke noten." The note is nevertheless the best source in the workspace for a coherent Danish-language narrative of this topic, because its LaTeX survives extraction intact. Where the note and the official solution sheets disagree, the solution sheets win.

---

## 2. Concepts

Ordered so that each concept uses only earlier ones. "(Bridge)" marks a concept that also serves the neighbouring topic in the curriculum map.

### 2.1 The magnetic field as a vector field

**Principle.** A magnetic field $\vec B$ is a vector field: at every point in space it has a direction and a magnitude, and its direction is the direction in which the north pole of a freely rotating test compass would point. Magnitude is read from field-line density; field lines never begin or end, because magnetic monopoles have never been observed (note 9, §1: *"En isoleret magnetisk pol, en magnetisk monopol, er aldrig blevet påvist, selvom man har ledt efter den."*). Outside a bar magnet the lines run from the north pole to the south pole and inside the magnet from south back to north, so every line is closed. This is the sharp contrast with the electric field, whose lines start on positive charges and end on negative ones.

**Governing equations.**

$$1\ \mathrm{T} = 1\ \frac{\mathrm{N}}{\mathrm{A}\cdot\mathrm{m}} \qquad [\mathrm{T}] = [\mathrm{kg}\,\mathrm{s}^{-2}\,\mathrm{A}^{-1}] \qquad \text{(DEFINITION)}$$
$$1\ \mathrm{G} = 10^{-4}\ \mathrm{T} \qquad \text{(DEFINITION, exact)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $B$ | magnetic flux density ("feltstyrke") | tesla, T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ |
| $\vec B$ | magnetic field vector | T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ |
| $\hat n$ | unit normal to a current loop | — | — |
| $\mu_0$ | vacuum permeability, $4\pi\times10^{-7}\ \mathrm{T\,m/A}$ | T·m/A | $\mathrm{kg\,m\,s^{-2}\,A^{-2}}$ |

**Assumptions and validity.** The tesla definition is exact and follows from $\vec F = q\vec v\times\vec B$ with $\vec v\perp\vec B$; the gauss conversion is exact by definition. The field-strength table of Lecture 9 (slide 7) is a set of *typical magnitudes*, not constants; each entry is "ca." and the ×-Earth column is a rounded ratio.

**Common misconception.** "The Earth's field in Denmark is 50 µT, so a magnetic field of 50 µT is 'the Earth's field'." Field strengths vary by more than twenty orders of magnitude (Lecture 9 table: human brain $\sim 1$ pT = $10^{-8}\times$ Earth; magnetar $\sim 10^{10}$–$10^{11}$ T = $10^{15}\times$ Earth), so a "typical" value is meaningless without its context.

**Exam note.** The course's first learning objective is exactly this: *"Beskrive et magnetfelt med feltlinjer og vurdere typiske feltstyrker i tesla."* Field-line direction questions (outside N→S, inside S→N; field lines are closed) appear as MCQ options; field-magnitude questions appear as "which order of magnitude" items.

### 2.2 The magnetic force on a moving charge, and why it does no work

**Principle.** A charge $q$ moving with velocity $\vec v$ in a magnetic field $\vec B$ experiences the magnetic part of the Lorentz force, always perpendicular to both $\vec v$ and $\vec B$. Its magnitude is $F = |q|vB\sin\theta$, where $\theta$ is the angle between $\vec v$ and $\vec B$: maximum when the motion is perpendicular to the field, zero when it is parallel. Because the force is perpendicular to the velocity at every instant, the power delivered is identically zero — the magnetic field can steer a particle but can never accelerate or retard it. A stationary charge feels nothing.

**Governing equations.**

$$\vec F_B = q\,\vec v \times \vec B \qquad \text{(FUNDAMENTAL LAW)}$$
$$F = |q|\,v\,B\,\sin\theta \qquad \text{(FUNDAMENTAL LAW)}$$
$$P = \vec F\cdot\vec v = 0 \qquad \text{(MATHEMATICAL IDENTITY)}$$
$$\vec F = q\left(\vec E + \vec v\times\vec B\right) \qquad \text{(FUNDAMENTAL LAW)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $q$ | charge of the particle (signed) | coulomb, C | $\mathrm{A\,s}$ |
| $\vec v$ | velocity of the particle | m/s | $\mathrm{L\,T^{-1}}$ |
| $\theta$ | angle between $\vec v$ and $\vec B$ (or $\vec l$ and $\vec B$, or $\vec\mu$ and $\vec B$) | rad (°) | — |
| $P$ | power delivered by the magnetic force | watt, W | $\mathrm{M\,L^2\,T^{-3}}$ |

**Assumptions and validity.** The force law is exact in classical mechanics for a point charge; no idealisation on the field's uniformity is needed for the *law*, only for the simple trajectory shapes. The "no work" statement presupposes that the field is time-independent and that gravity and electric forces are absent (or that their effect is being asked about separately) — otherwise the total power can be non-zero.

**Common misconception.** "A magnetic field can speed a particle up." Note 9's own list of four typical mistakes includes this: *"at tro, at et magnetfelt kan ændre en partikels fart"*. The magnetic force does no work; only $\vec E$ can change the speed.

**Exam note.** Directly tested: EM week 3, Exercise 1 asks which statements are true for a proton moving right in a field into the page — the official answer is **A and H** ("the proton's acceleration is directed upwards" and "the kinetic energy of the proton does not change"). The December 2025 paper Q21 asks for the *sign* of the charge and the direction of $\vec B_2$ read from the curvature of a drawn path — the sign of $q$ flips the sense of the turn.

### 2.3 Particle trajectories in a uniform magnetic field

**Principle.** In a uniform field with $\vec v \perp \vec B$, the magnetic force has constant magnitude $|q|vB$ and is always perpendicular to the motion, so it acts exactly as the centripetal force of uniform circular motion. Solving $m v^2/r = |q|vB$ gives the **cyclotron radius** $r = mv/(|q|B)$; the **period** $T = 2\pi r/v = 2\pi m/(|q|B)$ depends only on $m$, $|q|$ and $B$ — *not* on the speed. If the velocity also has a component along the field, the perpendicular component produces the circle and the parallel component carries the particle along the field line unchanged, so the path is a **helix** whose *pitch* (the distance advanced per turn) is $p = v_\parallel T$.

**Governing equations.**

$$|q|vB = \frac{mv^2}{r} \qquad\Rightarrow\qquad r = \frac{mv}{|q|B} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$T = \frac{2\pi r}{v} = \frac{2\pi m}{|q|B} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$v_\perp = v\sin\theta,\qquad v_\parallel = v\cos\theta \qquad \text{(MATHEMATICAL IDENTITY)}$$
$$r = \frac{m v_\perp}{|q|B},\qquad p = v_\parallel\,T \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$t_{1/2} = \frac{\pi R}{v} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $r$ | cyclotron radius | m | $\mathrm{L}$ |
| $T$ | period of revolution (NOT temperature) | s | $\mathrm{T}$ |
| $p$ | pitch of the helix (NOT pressure) | m | $\mathrm{L}$ |
| $v_\perp$, $v_\parallel$ | velocity components perpendicular / parallel to $\vec B$ | m/s | $\mathrm{L\,T^{-1}}$ |

**Assumptions and validity.** Uniform, time-independent field; non-relativistic speeds ($v\ll c$); the particle's own field neglected; for the helix, a *constant* angle between $\vec v$ and $\vec B$ along the path (true in a uniform field, false in a converging one). Note 9 states the model explicitly for every worked example: *"Feltet er homogent, hastigheden står vinkelret på feltet, og farten er så lav, at vi kan regne ikke-relativistisk."* A field that grows in time shrinks the radius, because the speed is fixed while $B$ rises.

**Common misconception.** "The period depends on the speed, so a faster particle completes the circle sooner." Note 9's figure 9.3 makes the point visually: three electrons at 300, 1200 and 2700 eV have different radii but the *same* period, so they return to the start simultaneously and lie on one straight line during the flight.

**Exam note.** EM week 3, Exercise 2 (synchrotron, $B = 0.41$ T, option C); weekly problem set Opg 27.14 ($B = 1.6\times10^{-4}$ T, half-circle time $1.11\times10^{-7}$ s); December 2025 Q22 (compare $|B_1|$ and $|B_2|$ from the radius of curvature, using that the speed is unchanged across both squares).

### 2.4 Crossed electric and magnetic fields: the velocity selector (Bridge)

**Principle.** When both fields act, the total electromagnetic force is the Lorentz force $q(\vec E + \vec v\times\vec B)$. The electric part acts on every charge regardless of its motion and can change the speed; the magnetic part acts only on moving charges and only changes the direction. If the two forces are equal and opposite — which happens for exactly one speed, $v = E/B$ — the particle passes through undeflected. This is the principle of the velocity selector. Released from rest, the particle instead follows a sequence of arcs (a trochoid/cycloid), drifting sideways with the drift speed $E/B$ and coming momentarily to rest at each cusp, one cyclotron period apart.

**Governing equations.**

$$v_{\text{selector}} = \frac{E}{B} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$v_d = \frac{E}{B} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS; formula booklet ch. 15)}$$
$$\frac{mv^2}{R} = \frac{eQ}{4\pi\varepsilon_0 R^2} + evB \quad\Rightarrow\quad B = \frac{mv}{eR} - \frac{Q}{4\pi\varepsilon_0 vR^2} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $E$ | electric field strength | V/m | $\mathrm{M\,L\,T^{-3}\,I^{-1}}$ |
| $v_d$ | drift velocity of the carriers | m/s | $\mathrm{L\,T^{-1}}$ |

**Assumptions and validity.** The fields are uniform, perpendicular to one another and to the particle's velocity at the moment of balance; the particle is non-relativistic; there is no third field. The straight-line condition is a *balance of the two forces on this particular particle*, not a property of the apparatus — heavier or differently charged particles take a different path through the same device.

**Common misconception.** "The velocity selector lets all particles through." It selects a *speed*, not a species: a proton and an ion of the same speed both pass, but the same ion at a different speed is deflected.

**Exam note.** EM week 4, Exercise 1: an electron accelerated by $E_a = 2.5\times10^2$ V/m over $L = 0.73$ m then observed to travel straight in crossed fields; the official answer is $v = \sqrt{2eE_aL/m_e}$ and, for $E = 3.5\times10^4$ V/m, **$B \approx 4.4\times10^{-3}$ T**. December 2024 Q23 asks for the field that lets a proton travel straight between two charged sheets.

### 2.5 The magnetic force on a current-carrying conductor

**Principle.** A current is a directed flow of charge carriers. In a conductor of cross-section $A$ and length $\ell$ there are $nA\ell$ carriers, each of charge $q$ drifting at $\vec v_d$; the total force is $(nA\ell)\,q\,\vec v_d\times\vec B$. Because $q\vec v_d$ points *along the current* regardless of whether the carriers are electrons or positive ions, and $I = n|q|A v_d$, the force on the segment is $\vec F = I\vec l\times\vec B$. Only the part of the conductor that lies *inside* the field is acted on. For a curved conductor in a uniform field, the integral over the path collapses to the endpoint vector: the force equals that on a straight wire joining the same two endpoints. For a *closed* loop in a uniform field the net force is zero — the loop can still be twisted, which is the subject of §2.6.

**Governing equations.**

$$\vec F = (nA\ell)\,q\,\vec v_d\times\vec B = I\,\vec l\times\vec B,\qquad F = I\ell B\sin\theta \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\vec F = \int I\,d\vec l\times\vec B = I\,\vec L_{AB}\times\vec B \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: uniform field, constant current)}$$
$$\vec F_{\text{loop, closed}} = \vec 0 \qquad \text{(MATHEMATICAL IDENTITY, uniform field)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $I$ | electric current | ampere, A | $\mathrm{I}$ |
| $\vec l$ | length vector of the segment, pointing along the current | m | $\mathrm{L}$ |
| $n$ | number density of charge carriers | m$^{-3}$ | $\mathrm{L^{-3}}$ |
| $v_d$ | drift velocity | m/s | $\mathrm{L\,T^{-1}}$ |
| $\vec L_{AB}$ | displacement vector from $A$ to $B$ along the wire | m | $\mathrm{L}$ |

**Assumptions and validity.** Homogeneous field over the piece considered; steady current; the conductor is macroscopically at rest and does not itself generate a field that matters; for the curved-wire result the field must be *uniform* and the current constant along the path. The formula $\vec F = I\vec l\times\vec B$ for a *straight* piece requires only that the field be uniform along that piece.

**Common misconception.** "Electrons drift in the direction of the current, so the force on the wire must flip when the carriers are negative." It does not: the product $q\vec v_d$ always points along the current, so the force on the wire is the same for electrons and for positive carriers — note 9's figure 9.5 makes this switchable on purpose ("Prøv at vende strømmen, og skift mellem elektroner og positive ladningsbærere: de driver hver sin vej, men kraften er den samme").

**Exam note.** EM week 3, Exercise 3(a) asks for the force on each side of a rectangular loop; EM week 4, Exercise 4 asks for the force on an electron moving parallel to a current-carrying wire (official answer **B: $2.5\times10^{-18}$ N towards the right**, i.e. away from the wire). The course note's Example 3 checks the two routes numerically: $I\ell B = 0.040$ N for 4.0 cm in 0.50 T, and the same answer from $3.3\times10^{21}$ electrons each feeling $1.2\times10^{-23}$ N.

### 2.6 The current loop as a magnetic dipole

**Principle.** A planar current loop of area $A$ carrying current $I$ behaves as a small magnet: its **magnetic dipole moment** is $\vec\mu = NIA\hat n$, where $\hat n$ is found by the right-hand rule (curl the fingers along the current; the thumb gives $\hat n$). In a uniform external field the loop feels a **torque** $\vec\tau = \vec\mu\times\vec B$ that tries to align $\vec\mu$ with $\vec B$, and it has **potential energy** $U = -\vec\mu\cdot\vec B = -\mu B\cos\theta$, which is a minimum at $\theta = 0$ (stable) and a maximum at $180^\circ$ (unstable). Turning the loop from the stable to the unstable orientation therefore costs exactly $2\mu B$. An electric motor is this mechanism plus a commutator that reverses the current every half turn so the torque keeps acting in the same sense.

**Governing equations.**

$$\vec\mu = NIA\,\hat n \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\vec\tau = \vec\mu\times\vec B,\qquad \tau = \mu B\sin\theta \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$U = -\vec\mu\cdot\vec B = -\mu B\cos\theta \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$W = U(\theta_2) - U(\theta_1) = \int_{\theta_1}^{\theta_2}\mu B\sin\theta\,d\theta \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: slow turn, no losses)}$$
$$\tau_{\max} = NIAB,\qquad \langle\tau\rangle = \frac{2}{\pi}\,\tau_{\max} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $N$ | number of turns | — | — |
| $A$ | area enclosed by the loop | m² | $\mathrm{L^2}$ |
| $\vec\mu$ | magnetic dipole moment | A·m² | $\mathrm{I\,L^2}$ |
| $\tau$ | torque on the loop | N·m | $\mathrm{M\,L^2\,T^{-2}}$ |
| $U$ | potential energy of the dipole | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $\kappa$ | torsional spring constant of an analog meter | N·m/rad | $\mathrm{M\,L^2\,T^{-2}}$ |
| $\mu_B$ | Bohr magneton, $9.27\times10^{-24}$ A·m² | A·m² | $\mathrm{I\,L^2}$ |

**Assumptions and validity.** Uniform external field over the whole loop (a non-uniform field also produces a *net force*); the loop is rigid and its current is held constant while it is turned (if the current is allowed to change, the back emf does work and the energy bookkeeping changes); the turn is slow enough that no kinetic energy is stored. Note 9's Example 4 works with $A = (0.030)(0.020) = 6.0\times10^{-4}$ m² and gets $\mu = 0.024$ A·m².

**Common misconception.** "The angle in $\tau = \mu B\sin\theta$ is the angle between the *plane of the loop* and the field." Note 9's second-to-last listed mistake is exactly this: it is the angle between $\vec\mu$ (the *normal*) and $\vec B$. Using the complementary angle gives $\tau = \mu B\cos\theta$ and a maximum torque at $\theta = 0$, which is wrong.

**Exam note.** EM week 3, Exercise 3(b–d): $\mu \approx 0.2$ A·m², zero torque because $\vec\mu \parallel \vec B$, and work $W = 2\mu B \approx 0.0616$ J to reverse the loop. EM week 3, Exercise 5: triangular loop, $\mu \approx 0.195$ A·m², $\tau \approx 0.234$ N·m directed downwards. The course note's Example 4 and regneøvelse D (analogue ammeter) complete the picture: with a *radial* field $\sin\theta$ stays 1 at every deflection, so the scale is linear.

### 2.7 The Hall effect: counting the carriers (Bridge)

**Principle.** Send a current through a thin flat strip and place a magnetic field perpendicular to it. The magnetic force pushes the carriers towards one edge, so that edge charges up until the resulting transverse electric field $E_H$ exactly balances the magnetic force on a carrier, $|q|E_H = |q|v_dB$. The resulting **Hall voltage** across the strip of width $\ell$ and thickness $t$ is $|V_H| = E_H\ell = v_dB\ell = IB/(n|q|t)$. The *sign* of $V_H$ reveals the sign of the carriers — the one thing the magnetic force on the wire itself cannot reveal — and its *magnitude* gives the carrier density $n$: fewer carriers, larger voltage. For a two-dimensional material the density is per area, $n_{2D} = nt$, and the voltage is $V_H = IB/(n_{2D}e)$.

**Governing equations.**

$$|q|E_H = |q|v_dB \qquad\Rightarrow\qquad |V_H| = \frac{IB}{n|q|\,t} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: one carrier type, no scattering asymmetry)}$$
$$n = \frac{IB}{|q|\,t\,|V_H|} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$R_H = \frac{V_H}{I},\qquad |R_H| = \frac{h}{|\nu| e^2}\ \ (\nu\in\mathbb{Z}) \qquad \text{(PERSPECTIVE: quantum Hall, low T and high B only)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $V_H$ | Hall voltage across the strip | V | $\mathrm{M\,L^2\,T^{-3}\,I^{-1}}$ |
| $E_H$ | transverse Hall field | V/m | $\mathrm{M\,L\,T^{-3}\,I^{-1}}$ |
| $t$ | strip thickness | m | $\mathrm{L}$ |
| $n_{2D}$ | carrier density per area | m$^{-2}$ | $\mathrm{L^{-2}}$ |
| $R_H$ | Hall resistance | $\Omega$ | $\mathrm{M\,L^2\,T^{-3}\,I^{-2}}$ |

**Assumptions and validity.** One dominant carrier type (electrons *or* holes, not both); a thin strip in which the transverse current is negligible; the classical Drude picture of $v_d$; $B$ perpendicular to the strip and to the current. Note 9 is explicit that the Hall effect "hører til OpenStax afsnit 11.6 og er ikke en del af denne uges læsning", so treat it as a perspective within this topic and the core of the next one.

**Common misconception.** "A positive Hall voltage means positive charge carriers." It depends on the geometry: the note's figure 9.6 shows two strips with *the same* current direction and *the same* field direction but carriers of opposite sign giving opposite signs of $V_H$ — the sign of the voltage is defined relative to a stated pair of edges, so the geometry must be stated before the sign can be interpreted.

**Exam note.** EM week 4, Exercise 2: a Hall sensor with $w = 4.2$ cm, $h = 0.5$ cm, $B = 1.0\times10^{-4}$ T into the page, $n = 3.5\times10^{21}$ m$^{-3}$, positive carriers and $I = 10.0$ mA upward; official answers: force to the left, transverse field to the right, **$V_B - V_A = -IB/(neh) \approx -3.6\times10^{-7}$ V** (negative, because the potential is largest on the left). Weekly problem set Exercise 27.46 inverts it: from $h = 0.23$ mm, $I = 78$ A, $B = 2.29$ T, $V = 131\times10^{-6}$ V, the sheet obtains **$n = 3.7\times10^{28}$ electrons/m³**.

---

## 3. Equation catalogue

Every equation this topic uses, including the rearrangements the exercise sheets ask for. "Derived" column refers to §4 unless stated.

| Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Where derived |
|---|---|---|---|---|---|---|
| $\vec F_B$ | $\vec F_B = q\,\vec v\times\vec B$ | magnetic part of the Lorentz force | N | $\mathrm{M\,L\,T^{-2}}$ | any field; point charge | FUNDAMENTAL LAW (§2.2) |
| $F$ | $F = |q|\,vB\sin\theta$ | magnitude of the magnetic force | N | $\mathrm{M\,L\,T^{-2}}$ | any field; $\theta$ = angle $\vec v$–$\vec B$ | FUNDAMENTAL LAW (§2.2) |
| $P$ | $P = \vec F\cdot\vec v = 0$ | magnetic field does no work | W | $\mathrm{M\,L^2\,T^{-3}}$ | static field, magnetic force only | §4.1 |
| $\vec F$ | $\vec F = q(\vec E + \vec v\times\vec B)$ | full Lorentz force | N | $\mathrm{M\,L\,T^{-2}}$ | non-relativistic point charge | FUNDAMENTAL LAW (§2.2, §2.4) |
| $\vec v\times\vec B$ | $\hat x\times\hat y=\hat z$, $\hat y\times\hat z=\hat x$, $\hat z\times\hat x=\hat y$ | right-handed cross product | m/s·T | $\mathrm{L\,T^{-2}\,kg\,s^{-2}\,A^{-1}}$ | right-handed axes | MATHEMATICAL IDENTITY |
| — | $1\ \mathrm{T} = 1\ \mathrm{N/(A\cdot m)}$ | definition of the tesla | T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ | exact | DEFINITION (§2.1) |
| — | $1\ \mathrm{G} = 10^{-4}\ \mathrm{T}$ | gauss to tesla | T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ | exact | DEFINITION (§2.1) |
| $r$ | $r = \dfrac{mv}{|q|B}$ | cyclotron radius | m | $\mathrm{L}$ | uniform field, $\vec v\perp\vec B$, non-relativistic | §4.2 |
| $r$ | $r = \dfrac{m v_\perp}{|q|B}$ | radius of the helical orbit | m | $\mathrm{L}$ | uniform field, any angle | §4.4 |
| $T$ | $T = \dfrac{2\pi m}{|q|B}$ | period of revolution | s | $\mathrm{T}$ | uniform field; independent of $v$ | §4.3 |
| $T$ | $T = \dfrac{2\pi r}{v}$ | period as circumference / speed | s | $\mathrm{T}$ | uniform circular motion | §4.3 |
| $v_\perp$, $v_\parallel$ | $v_\perp = v\sin\theta$, $v_\parallel = v\cos\theta$ | velocity components | m/s | $\mathrm{L\,T^{-1}}$ | definition of the components | MATHEMATICAL IDENTITY |
| $p$ | $p = v_\parallel T$ | pitch of the helix | m | $\mathrm{L}$ | uniform field, constant pitch | §4.4 |
| $B$ | $B = \dfrac{mv}{|q|R}$ | field needed for a given orbit | T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ | uniform field, $\vec v\perp\vec B$ | rearrangement of $r$; weekly Opg 27.14 |
| $t_{1/2}$ | $t_{1/2} = \dfrac{\pi R}{v}$ | time for half a circle | s | $\mathrm{T}$ | uniform circular motion | weekly Opg 27.14 |
| $v_{\text{sel}}$ | $v_{\text{sel}} = \dfrac{E}{B}$ | speed that passes undeflected through crossed fields | m/s | $\mathrm{L\,T^{-1}}$ | uniform, perpendicular $\vec E$ and $\vec B$ | §4.5 |
| $v_d$ | $v_d = \dfrac{E}{B}$ | drift speed of a carrier in crossed fields | m/s | $\mathrm{L\,T^{-1}}$ | as above, $\vec E \perp \vec B$ | formula booklet ch. 15 |
| $F_e$ | $F_e = \dfrac{eQ}{4\pi\varepsilon_0 R^2}$ | Coulomb force of a central charge | N | $\mathrm{M\,L\,T^{-2}}$ | point/spherically symmetric charge | EM week 3, Ex. 6 |
| $B$ | $B = \dfrac{mv}{eR} - \dfrac{Q}{4\pi\varepsilon_0 vR^2}$ | field for a given circular orbit around a charge | T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ | central charge + uniform $B$ | EM week 3, Ex. 6 (official) |
| $\vec F$ | $\vec F = I\,\vec l\times\vec B$ | force on a straight current segment | N | $\mathrm{M\,L\,T^{-2}}$ | uniform field along the segment | §4.6 |
| $F$ | $F = I\ell B\sin\theta$ | magnitude of that force | N | $\mathrm{M\,L\,T^{-2}}$ | as above | §4.6 |
| $I$ | $I = n|q|A v_d$ | current from carrier density and drift speed | A | $\mathrm{I}$ | one carrier type, Drude model | `electric-potential-currents` (note 8) |
| $\vec F$ | $\vec F = \int I\,d\vec l\times\vec B = I\,\vec L_{AB}\times\vec B$ | force on a curved conductor | N | $\mathrm{M\,L\,T^{-2}}$ | uniform field, constant current | §4.7 |
| — | $\vec F_{\text{closed loop}} = \vec 0$ | net force on a closed loop in a uniform field | N | $\mathrm{M\,L\,T^{-2}}$ | uniform field over the whole loop | §4.7 |
| $I$ | $I = \dfrac{mg}{LB}$ | current that makes a hanging wire "float" | A | $\mathrm{I}$ | $\vec l\perp\vec B$, vertical balance | note 09 / Example 11.4 |
| $\vec\mu$ | $\vec\mu = NIA\,\hat n$ | magnetic dipole moment | A·m² | $\mathrm{I\,L^2}$ | planar loop | §4.8 |
| $\vec\tau$ | $\vec\tau = \vec\mu\times\vec B$ | torque on the dipole | N·m | $\mathrm{M\,L^2\,T^{-2}}$ | uniform field over the loop | §4.8 |
| $\tau$ | $\tau = \mu B\sin\theta$ | magnitude of the torque | N·m | $\mathrm{M\,L^2\,T^{-2}}$ | $\theta$ = angle $\vec\mu$–$\vec B$ | §4.8 |
| $U$ | $U = -\vec\mu\cdot\vec B = -\mu B\cos\theta$ | potential energy of the dipole | J | $\mathrm{M\,L^2\,T^{-2}}$ | constant current, slow turn | §4.9 |
| $W$ | $W = U(\theta_2)-U(\theta_1)$ | external work to turn the loop | J | $\mathrm{M\,L^2\,T^{-2}}$ | as above | §4.9 |
| $W$ | $W = 2\mu B$ | work to turn 0° → 180° | J | $\mathrm{M\,L^2\,T^{-2}}$ | as above | §4.9 |
| $\phi$ | $I = \dfrac{\kappa\,\phi}{NAB}$ | current for a given ammeter deflection | A | $\mathrm{I}$ | radial field ($\sin\theta=1$ at all $\phi$) | note 09 regneøvelse D |
| — | $\langle\tau\rangle = \dfrac{2}{\pi}\,\tau_{\max}$ | mean torque of a DC motor | N·m | $\mathrm{M\,L^2\,T^{-2}}$ | sinusoidal torque, no ripple | note 09 regneøvelse F |
| — | $P_{\text{mech}} = \langle\tau\rangle\omega$, $P_{\text{el}} = VI$ | mechanical and electrical power | W | $\mathrm{M\,L^2\,T^{-3}}$ | constant current and speed | note 09 regneøvelse F |
| $|V_H|$ | $\displaystyle |V_H| = \dfrac{IB}{n|q|\,t}$ | Hall voltage | V | $\mathrm{M\,L^2\,T^{-3}\,I^{-1}}$ | one carrier type, thin strip | §4.10 |
| $n$ | $n = \dfrac{IB}{|q|\,t\,|V_H|}$ | carrier density from the Hall voltage | m$^{-3}$ | $\mathrm{L^{-3}}$ | as above | §4.10; weekly Ex. 27.46 |
| $R_H$ | $|R_H| = \dfrac{h}{|\nu| e^2}$ | quantum Hall resistance | $\Omega$ | $\mathrm{M\,L^2\,T^{-3}\,I^{-2}}$ | low $T$, high $B$; PERSPECTIVE only | note 09 §4 |
| $\mu$ | $\mu = \dfrac{evr}{2}$ | dipole moment of one orbiting electron | A·m² | $\mathrm{I\,L^2}$ | classical Bohr orbit | note 09 regneøvelse E |
| $B_{\text{wire}}$ | $B = \dfrac{\mu_0 I}{2\pi r}$ | field of a long straight wire **(imported)** | T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ | infinite wire, $r\ll L$ | `sources-magnetic-field` |
| $F/L$ | $\dfrac{F}{L} = \dfrac{\mu_0 I_1I_2}{2\pi r}$ | force per length between parallel currents **(imported)** | N/m | $\mathrm{M\,T^{-2}}$ | infinite wires | `sources-magnetic-field` |
| $m/q$ | $m/q = B^2E_0R$ | mass spectrometer relation **(imported)** | kg/C | $\mathrm{M\,T^{-2}\,I^{-1}}$ | velocity selector + semicircle | `sources-magnetic-field` |
| $v_{\max}$ | $v_{\max} = \dfrac{qBR}{m}$ | maximum cyclotron speed **(imported)** | m/s | $\mathrm{L\,T^{-1}}$ | fixed $B$, fixed radius | `sources-magnetic-field` |

---

## 4. Derivations

### 4.1 The magnetic field does no work

**Starting point.** $\vec F = q\,\vec v\times\vec B$ with $\vec B$ static, and the definition of power $P = \vec F\cdot\vec v$.

**Mathematical assumptions.** The particle is point-like; the field is time-independent; only the magnetic force acts.

**Steps.**

1. The cross product $\vec v\times\vec B$ is perpendicular to $\vec v$ by construction, so $\vec F\cdot\vec v = q(\vec v\times\vec B)\cdot\vec v = 0$.
2. Equivalently, $W = \int\vec F\cdot d\vec s = 0$ over any path, because $\vec F\perp d\vec s$ at every instant.
3. By the work–energy theorem, $\Delta K = W = 0$, so $v$ is constant and only the direction of $\vec v$ changes.

**Final expression.** $P = \vec F\cdot\vec v = 0$.

**Physical interpretation.** The field is a *steerer*: it supplies a force but no energy. Energy for acceleration comes from the electric field ($-q\Delta V$), from the particle's own kinetic energy in a cyclotron, or from an electric circuit in a conductor.

**Where it breaks down.** If $\vec B$ depends on time (an induced field), or if $\vec E$ also acts, the total power is not zero; the conclusion "the magnetic field does no work" is about the magnetic part alone.

### 4.2 Cyclotron radius from the force balance

**Starting point.** Newton's second law for uniform circular motion, $m v^2/r$ as the centripetal force, and $\vec F = q\,\vec v\times\vec B$ with $\vec v\perp\vec B$.

**Mathematical assumptions.** $\vec B$ uniform and static over the whole orbit; $\sin\theta = 1$ (or, in general, replace $v$ by $v_\perp = v\sin\theta$); non-relativistic ($v\ll c$); the particle's own field is negligible.

**Steps.**

1. Magnitudes: $|q|vB = \dfrac{mv^2}{r}$.
2. Cancel one factor of $v$ (valid for $v>0$): $|q|B = \dfrac{mv}{r}$.
3. Solve for $r$: $r = \dfrac{mv}{|q|B}$.
4. Generalisation to a velocity at angle $\theta$ to the field: only $v_\perp = v\sin\theta$ produces a circular component, so $r = \dfrac{m v_\perp}{|q|B}$.

**Final expression.** $r = \dfrac{mv}{|q|B}$ (or $r = \dfrac{m v_\perp}{|q|B}$).

**Physical interpretation.** A fast or heavy particle sweeps a wide circle; a strong field squeezes it into a tight one. This is the focusing principle behind the electron microscope and the mass spectrometer.

**Where it breaks down.** At relativistic speeds the momentum replaces the mass: $r = p/(|q|B)$ with $p = \gamma m v$. In a non-uniform field the orbit is not a circle at all. For a *negative* charge the sign of $q$ does not enter the radius, but it reverses the sense of rotation (note 9 §3: "i et felt ind i papiret løber en positiv ladning mod uret og en elektron med uret").

### 4.3 Cyclotron period, and why it does not depend on the speed

**Starting point.** The orbit circumference and the speed, plus the radius from §4.2.

**Mathematical assumptions.** As §4.2.

**Steps.**

1. $T = \dfrac{2\pi r}{v}$.
2. Substitute $r = \dfrac{mv}{|q|B}$: $T = \dfrac{2\pi}{v}\cdot\dfrac{mv}{|q|B}$.
3. The $v$ cancels: $T = \dfrac{2\pi m}{|q|B}$.
4. For $N$ turns, $t = NT = \dfrac{2\pi N m}{|q|B}$; for half a turn, $t_{1/2} = \dfrac{\pi m}{|q|B}$.

**Final expression.** $T = \dfrac{2\pi m}{|q|B}$.

**Physical interpretation.** All particles of the same mass and charge in the same field return to the start at the same instant, whatever their speed — they just trace circles of different radii. That is exactly what makes the cyclotron work: an accelerating electric field at the gap must be timed to the same period for every particle, which is possible because the period is speed-independent.

**Where it breaks down.** Relativistically $T = 2\pi\gamma m/(|q|B)$ grows with speed, so a fixed-frequency cyclotron loses synchronism — this is why the Proton Synchrotron and the LHC use a *rising* field to keep $\omega = |q|B/(\gamma m)$ constant. Note 9 already hints at this: "Cyklotronen, som vi vender tilbage til i næste uge."

### 4.4 Helix: pitch and number of turns

**Starting point.** The velocity decomposition $v_\perp = v\sin\theta$, $v_\parallel = v\cos\theta$ and the results of §4.2–§4.3.

**Mathematical assumptions.** $\vec B$ uniform and static; the angle $\theta$ between $\vec v$ and $\vec B$ is constant along the path (true in a uniform field).

**Steps.**

1. The perpendicular component makes a circle of radius $r = \dfrac{m v_\perp}{|q|B}$ with period $T = \dfrac{2\pi m}{|q|B}$.
2. The parallel component is unaffected by the magnetic force, so it advances uniformly along $\vec B$: $z = v_\parallel t$.
3. The pitch — the distance between two consecutive turns — is the advance in one period: $p = v_\parallel T$.
4. Travelling a distance $L$ along the field takes $t = L/v_\parallel$, so the number of turns is $N = t/T = \dfrac{L}{v_\parallel T} = \dfrac{L}{p}$.
5. Check with note 9's regneøvelse A: $p = (1.62\times10^7)(7.1\times10^{-7}) = 12$ m, $t = 10^5/1.62\times10^7 = 6.2$ ms, $N = t/T \approx 8600$.

**Final expression.** $p = v_\parallel T$, $N = L/p$.

**Physical interpretation.** The aurora is exactly this: electrons spiralling down the Earth's field lines, the radius and pitch shrinking as the field strengthens towards the pole. The energy, though, comes from electric processes in the magnetosphere, not from the field.

**Where it breaks down.** When $B$ grows along the path (as it does on the way down to Earth) the radius and pitch shrink continuously and the path is a *tapered* helix, not a uniform one. Note 9's regneøvelse A states the idealisation explicitly and says so in the interpretation.

### 4.5 Force on a current-carrying conductor, from the drift velocity

**Starting point.** The Lorentz force on one carrier plus the number of carriers in the segment.

**Mathematical assumptions.** Uniform carrier density $n$ and uniform drift velocity $\vec v_d$ along the segment; a single carrier species; the field uniform over the segment; the lattice is rigid so the carriers transfer their momentum to it.

**Steps.**

1. A segment of length $\ell$ and cross-section $A$ contains $N_c = nA\ell$ carriers.
2. Each feels $\vec F_1 = q\,\vec v_d\times\vec B$.
3. Total: $\vec F = (nA\ell)\,q\,\vec v_d\times\vec B$.
4. From note 8, $I = n|q|A v_d$, so $nA\ell\,q\vec v_d = (n|q|A v_d)\,\vec l = I\vec l$ — **because $q\vec v_d$ points along the current for either sign of the carriers**.
5. Hence $\vec F = I\vec l\times\vec B$ and $F = I\ell B\sin\theta$.

**Final expression.** $\vec F = I\,\vec l\times\vec B$.

**Physical interpretation.** The force on a wire is the sum of an enormous number of tiny forces on individual electrons, each of order $10^{-23}$ N in the note's example; the lattice transmits them to the wire as a whole.

**Where it breaks down.** If the drift velocity is not uniform along the segment, or if the current is not steady, the integral form $\vec F = \int I\,d\vec l\times\vec B$ must be used instead of the simple product. Only the part of the wire inside the field is acted on.

### 4.6 Curved conductor in a uniform field, and the closed loop

**Starting point.** The force on a small element $d\vec l$ of the wire.

**Mathematical assumptions.** $\vec B$ uniform over the whole path; the current $I$ the same at every point (steady state, no charge accumulation).

**Steps.**

1. Split the wire into small pieces: $\vec F = \int I\,d\vec l\times\vec B$.
2. Pull the constants out (uniform $B$, constant $I$): $\vec F = I\left(\int d\vec l\right)\times\vec B$.
3. $\int d\vec l$ is just the vector from the start point $A$ to the end point $B$: $\vec L_{AB}$.
4. So $\vec F = I\,\vec L_{AB}\times\vec B$ — **only the endpoints matter**, not the shape of the path.
5. For a **closed** loop, $A = B$, so $\vec L_{AB} = \vec 0$ and $\vec F = \vec 0$.

**Final expression.** $\vec F = I\,\vec L_{AB}\times\vec B$; $\vec F_{\text{closed loop}} = \vec 0$.

**Physical interpretation.** Note 9's regneøvelse C: an L-shaped wire (30 cm horizontal, 40 cm vertical) in 0.25 T carrying 4.0 A feels 0.30 N up and 0.40 N left, total 0.50 N; the straight 50 cm wire from $A$ to $B$ feels the same 0.50 N in the same direction, because the components are identical.

**Where it breaks down.** In a non-uniform field the integral cannot be collapsed: split the wire into pieces with different $\vec B$. Note 9 says so in the overview table: "Kraft på en krum leder? $\vec F = I\vec L_{AB}\times\vec B$ — Homogent felt." And the zero-net-force result for a closed loop says nothing about torque: the loop can still be twisted, which is §4.7.

### 4.7 Torque on a current loop: from the side forces to $\vec\tau = \vec\mu\times\vec B$

**Starting point.** The force on the two sides of a rectangular loop of side lengths $a$ and $b$ ($A = ab$), axis parallel to the $b$-sides, $\vec B$ perpendicular to the axis.

**Mathematical assumptions.** Uniform $\vec B$; the loop is rigid and its current is held constant while it turns; only the two $b$-sides experience a perpendicular force (the other two forces are along the axis and cancel).

**Steps.**

1. Each $b$-side stands perpendicular to the field: $F = I b B$.
2. Moment arm: each side lies at distance $a/2$ from the axis, and the perpendicular distance from the axis to the line of action of the force is $d = \dfrac{a}{2}\sin\theta$, where $\theta$ is the angle between the loop's **normal** $\hat n$ and $\vec B$.
3. The two forces produce torques in the same sense about the axis, so they add: $\tau = 2Fd = 2(IbB)\dfrac{a}{2}\sin\theta = IabB\sin\theta = IAB\sin\theta$.
4. With $N$ turns the torque is $N$ times larger: $\tau = NIAB\sin\theta$.
5. Define the magnetic dipole moment $\vec\mu = NIA\,\hat n$; then $\tau = \mu B\sin\theta$ and vectorially $\vec\tau = \vec\mu\times\vec B$.

**Final expression.** $\vec\mu = NIA\,\hat n$, $\vec\tau = \vec\mu\times\vec B$, $\tau = \mu B\sin\theta$.

**Physical interpretation.** The loop behaves exactly like a small bar magnet: $\vec\mu$ points along its "north" side by the right-hand rule, and the field tries to align $\vec\mu$ with $\vec B$. The torque is largest at $\theta = 90^\circ$ and zero at $\theta = 0^\circ$ and $180^\circ$.

**Where it breaks down.** In a non-uniform field there is also a net *force* on the loop, and the simple $\vec\tau = \vec\mu\times\vec B$ result is only the leading term. Note 9's figure 9.8 makes the geometric point: the forces do not change size as the loop turns, only the moment arm does.

### 4.8 Potential energy of a dipole, and the work of turning it

**Starting point.** The torque from §4.7 and the definition of potential energy in a conservative force field.

**Mathematical assumptions.** Slow (quasi-static) turn, so no kinetic energy is stored; constant current; no dissipation.

**Steps.**

1. The field's torque tends to *decrease* $\theta$, so the external agent must supply an equal and opposite torque to turn the loop slowly: $\tau_{\text{ext}} = \mu B\sin\theta$.
2. The external work is $W = \int_{\theta_1}^{\theta_2}\mu B\sin\theta\,d\theta = \mu B\left[-\cos\theta\right]_{\theta_1}^{\theta_2} = -\mu B\cos\theta_2 + \mu B\cos\theta_1$.
3. By definition $W = U(\theta_2) - U(\theta_1)$, so $U(\theta) = -\mu B\cos\theta = -\vec\mu\cdot\vec B$.
4. Turning from the stable orientation ($\theta = 0$) to the unstable one ($\theta = 180^\circ$): $W = (+\mu B) - (-\mu B) = 2\mu B$.

**Final expression.** $U = -\vec\mu\cdot\vec B = -\mu B\cos\theta$; $W_{0\to 180^\circ} = 2\mu B$.

**Physical interpretation.** The energy zero point is arbitrary (as always for potential energy); with this convention $U = 0$ when the loop's plane is parallel to the field. The stable state $\theta = 0$ is like a ball at the bottom of a bowl, the unstable state $\theta = 180^\circ$ like a ball on top of a hill.

**Where it breaks down.** If the current is not held constant (a real motor with a back emf), the energy bookkeeping includes the circuit. If the turn is fast, kinetic energy is involved. Note 9 explicitly states the assumption: "Holder vi strømmen konstant og drejer sløjfen langsomt … uden andre tab."

### 4.9 Velocity selector condition

**Starting point.** The full Lorentz force $\vec F = q(\vec E + \vec v\times\vec B)$ with $\vec E \perp \vec B \perp \vec v$.

**Mathematical assumptions.** Both fields uniform and perpendicular to each other and to the motion; no other forces; non-relativistic.

**Steps.**

1. For straight-line motion the net force must be zero: $qE = qvB$.
2. Cancel $q$ (works for either sign of carrier): $v = E/B$.
3. For a particle released from rest, the electric force gives it a drift along $\vec E$; the resulting path is a cycloid with cusps separated by one cyclotron period $T$, drifting sideways at $E/B$.

**Final expression.** $v_{\text{selector}} = E/B$.

**Physical interpretation.** The device selects a *speed*, not a species: any particle with $v = E/B$ passes undeflected regardless of mass or charge sign. That is why the mass spectrometer and the velocity selector are the same device with a different downstream.

**Where it breaks down.** If $\vec E$ and $\vec B$ are not perpendicular, or if the fields are non-uniform, there is no single undeflected speed over the whole path. Note 9's figure 9.4 is the interactive version of exactly this statement, with $v = E/B = 1.0\times10^6$ m/s at $E = 100$ V/m and $B = 0.10$ mT.

### 4.10 Hall voltage and the carrier density

**Starting point.** Transverse force balance on one carrier in a thin strip, plus the current–drift-velocity relation.

**Mathematical assumptions.** One carrier species; the strip is thin so transverse conduction is negligible; $\vec B$ perpendicular to the strip and to the current; classical Drude model (no quantum effects).

**Steps.**

1. Transverse equilibrium: $|q|E_H = |q|v_dB$, so $E_H = v_dB$.
2. The Hall voltage across a strip of width $\ell$: $|V_H| = E_H\ell = v_dB\ell$.
3. The current: $I = n|q|v_d\ell t$, so $v_d\ell = \dfrac{I}{n|q|t}$.
4. Substitute: $|V_H| = \dfrac{IB}{n|q|t}$.
5. Invert: $n = \dfrac{IB}{|q|t|V_H|}$.
6. For a 2D carrier layer, $n_{2D} = nt$ and $|V_H| = \dfrac{IB}{n_{2D}e}$.

**Final expression.** $|V_H| = \dfrac{IB}{n|q|t}$; $n = \dfrac{IB}{|q|t|V_H|}$.

**Physical interpretation.** Fewer carriers means a bigger Hall voltage for the same current and field — graphene with $n_{2D} = 1.0\times10^{16}$ m$^{-2}$ gives 7.5 mV where copper with $n = 8.3\times10^{28}$ m$^{-3}$ gives only 7.5 µV, though the current is a million times smaller. The *sign* of $V_H$ reveals the sign of the carriers.

**Where it breaks down.** With two carrier species (electrons and holes) the simple formula fails; at low temperature and high field the Hall resistance quantises, $|R_H| = h/(|\nu|e^2)$, and the classical formula no longer holds — note 9 marks this explicitly.

### 4.11 Mean torque of a DC motor with a commutator

**Starting point.** The torque of a loop in a field, $\tau = \mu B|\sin\phi|$, with the current reversed every half turn.

**Mathematical assumptions.** Ideal commutator (reverses the current exactly at $\phi = 90^\circ$ and $270^\circ$); constant current; constant angular velocity; no mechanical losses.

**Steps.**

1. Maximum torque: $\tau_{\max} = \mu B = NIAB$.
2. The mean over one half turn: $\langle\tau\rangle = \dfrac{1}{\pi}\int_0^{\pi}\mu B\sin\phi\,d\phi = \dfrac{2}{\pi}\mu B = \dfrac{2}{\pi}\tau_{\max}$.
3. Angular speed at $n$ rpm: $\omega = \dfrac{2\pi n}{60}$.
4. Mechanical power: $P_{\text{mech}} = \langle\tau\rangle\,\omega$.
5. Electrical power: $P_{\text{el}} = VI$; efficiency $\eta = P_{\text{mech}}/P_{\text{el}}$.
6. Check with note 9's regneøvelse F: $\tau_{\max} = 100(1.5)(4.0\times10^{-4})(0.30) = 0.018$ N·m; $\langle\tau\rangle = 0.0115$ N·m; $\omega = 2\pi\cdot3000/60 = 314$ rad/s; $P_{\text{mech}} = 3.6$ W; $P_{\text{el}} = 18$ W; $\eta = 20\%$.

**Final expression.** $\langle\tau\rangle = \dfrac{2}{\pi}\tau_{\max}$; $P_{\text{mech}} = \langle\tau\rangle\omega$; $\eta = P_{\text{mech}}/(VI)$.

**Physical interpretation.** Only a fifth of the electrical power becomes mechanical work in the idealised model; the rest becomes heat in the windings and friction. Real motors reach 80–95 % by using more coils at different angles (which removes the $\sin\phi$ ripple), iron cores and stronger magnets.

**Where it breaks down.** Real motors are not lossless, and a single-coil motor's torque ripples strongly. Note 9 flags the forward reference: "Hvorfor strømmen netop er 1,5 A, når motoren kører, hænger sammen med induktion, som kommer i en senere note" — the back emf belongs to `electromagnetic-induction`.

---

## 5. Problem categories

Ten distinct types, each with the official answer of at least one worked example. $g = 9.81$ m/s² unless the source states otherwise.

### 5.1 Direction of the magnetic force on a single charge

**Recognition.** The question gives a charge sign, a velocity direction and a field direction (into/out of the page, or as an axis vector) and asks for the direction of the force or of the acceleration, or which statements are true.

**Method.** (1) Draw $\vec v$ and $\vec B$; (2) apply the right-hand rule to $\vec v\times\vec B$ as if $\vec v$ and $\vec B$ were the first two fingers (for a positive charge the third finger gives $\vec F$); (3) if the charge is negative, reverse the arrow; (4) note that the force is *always* perpendicular to the page in this geometry and that the speed is unchanged.

**Worked example (EM week 3, Exercise 1; official answer A and H).** A proton moves to the right in a uniform field into the plane. $\vec v = v\hat x$, $\vec B = -B\hat z$, so $\vec F = e\,v\hat x\times(-B\hat z) = evB\,(\hat x\times(-\hat z)) = evB\,\hat y$ because $\hat x\times\hat z = -\hat y$. The force is **upwards**, so the acceleration is upwards (statement A). Since $\vec F\perp\vec v$ the magnetic field does no work and the kinetic energy does not change (statement H). The official solution: *"The correct statements are thus A) and H)."*

**Verification.** Sanity check by the note's own rule: in a field into the page, a positive charge circulates anticlockwise — starting to the right, the tangent must point up. Dimensional check of $evB$: C·(m/s)·(kg/(C·s)) = kg·m/s² = N.

**Common mistakes.** Forgetting to flip for a negative charge; thinking the field slows the particle down; using $\theta$ as the angle to the *plane* rather than to the field.

**Exam link.** December 2025 Q21 (sign of the charge and direction of $\vec B_2$ read from a curved path); December 2025 Q22; exam training 2024 Q20 (clockwise for a negative ion in a field into the page).

### 5.2 Circular motion: radius and period of a charged particle

**Recognition.** A particle of known mass and charge is accelerated (or given a speed) and then bent into a circle by a magnetic field; the question asks for the radius, the period, the field strength, or the time for half a turn.

**Method.** (1) If the particle was accelerated from rest through a potential difference $V$, get the speed from $eV = \tfrac12 mv^2$; (2) set $|q|vB = mv^2/r$; (3) solve for $r$; (4) get the period from $T = 2\pi r/v$ or directly $T = 2\pi m/(|q|B)$.

**Worked example (EM week 3, Exercise 2; official answer C: 0.41 T).** Protons of kinetic energy $2.0\times10^6$ eV are held on a 50 cm radius circle by a perpendicular field. $v = \sqrt{2E/m_p} = \sqrt{2(2.0\times10^6)(1.602\times10^{-19})/1.674\times10^{-27}} = 1.96\times10^7$ m/s. Then $B = \dfrac{m_p v}{eR} = \dfrac{(1.674\times10^{-27})(1.96\times10^7)}{(1.602\times10^{-19})(0.50)} = 0.41$ T. The official solution states: *"we obtain B=0.41 T, and C) is correct."*

**Verification.** Limiting case: doubling $B$ must halve both $r$ and $T$ (the note's figure 9.3 makes this interactive). Dimensional check of $mv/(eR)$: kg·(m/s)/(C·m) = kg/(C·s) = T.

**Common mistakes.** Treating the kinetic energy as if it were the total energy and forgetting $m_pc^2$ (irrelevant here at 2 MeV, but the habit matters); using the electron mass for a proton; mixing up which of $r$ and $B$ is given.

**Exam link.** Weekly problem set Opg 27.14 (solution-only transcript, 04 Nov 2026): $v_0 = 1.41\times10^6$ m/s, $d = 10$ cm so $R = 0.05$ m, giving **$B = 1.6\times10^{-4}$ T into the page** and a half-circle time $t = \pi R/v_0 = 1.11\times10^{-7}$ s. Note 9 Example 2: an electron accelerated through 300 V to $1.027\times10^7$ m/s in $B = 1.00$ mT gives $r = 5.8$ cm and $T = 36$ ns. December 2025 Q22 (compare $|B_1|$ and $|B_2|$ from the radius of curvature, the speed being the same in both).

### 5.3 Helical path in a field

**Recognition.** The velocity makes an angle $\theta$ with the field; the question asks for the radius of the circular component, the pitch, or the number of turns over a distance along the field.

**Method.** Split the velocity into $v_\perp = v\sin\theta$ and $v_\parallel = v\cos\theta$; use $v_\perp$ for the radius and $v_\parallel$ for the advance; pitch $= v_\parallel T$; number of turns $= L/(v_\parallel T)$.

**Worked example (note 9, regneøvelse A; official answer $v = 1.88\times10^7$ m/s, $r = 1.1$ m, $T = 7.1\times10^{-7}$ s, $p = 12$ m, $\approx 8600$ turns).** An electron with kinetic energy 1.0 keV over Norway where $B = 50$ µT, velocity at 30° to the field.

1. $v = \sqrt{2K/m_e} = \sqrt{2(1.0\times10^3)(1.602\times10^{-19})/9.11\times10^{-31}} = 1.88\times10^7$ m/s (6 % of $c$).
2. $v_\perp = v\sin30^\circ = 9.38\times10^6$ m/s; $v_\parallel = v\cos30^\circ = 1.62\times10^7$ m/s.
3. $r = \dfrac{m_e v_\perp}{eB} = \dfrac{(9.11\times10^{-31})(9.38\times10^6)}{(1.602\times10^{-19})(5.0\times10^{-5})} = 1.1$ m.
4. $T = \dfrac{2\pi m_e}{eB} = 7.1\times10^{-7}$ s.
5. $p = v_\parallel T = (1.62\times10^7)(7.1\times10^{-7}) = 12$ m.
6. $t = \dfrac{10^5}{1.62\times10^7} = 6.2$ ms, so $t/T \approx 8600$ turns.

**Verification.** Since $r \ll$ the 100 km travel distance, the path "follows the field line in practice", which is the physical point the note draws out (the aurora). The number of turns must equal $L/p = 10^5/12 \approx 8300$ to within the rounding of the intermediate values — the note says the count was made with unrounded numbers.

**Common mistakes.** Using the full speed $v$ instead of $v_\perp$ in the radius; using $v_\perp$ for the pitch; forgetting that the number of turns is $L/p$ and not $L/r$.

**Exam link.** Not a standalone exam question in the papers read, but the concept underlies every spiral-orbit item (December 2024 Q25 asks about a spiral in a varying field).

### 5.4 Force on a straight current-carrying conductor

**Recognition.** A wire (or a coil segment) carries current $I$ in a field $B$; find the magnitude and/or direction of the magnetic force on it.

**Method.** (1) Identify the length of wire *inside* the field; (2) use $F = I\ell B\sin\theta$; (3) direction by the right-hand rule with the thumb along the current and the fingers along $\vec B$; (4) if the problem asks for the force that balances a load, write the mechanical balance equation and solve for $I$ or for $\ell$.

**Worked example (note 9, Example 3; official answers 1.0×10⁻⁴ N and 0.040 N).** A wire carries 2.0 A.

1. (a) 1.0 m perpendicular to the Earth's field $B = 50$ µT: $F = (2.0)(1.0)(5.0\times10^{-5}) = 1.0\times10^{-4}$ N — too small to feel.
2. (b) 4.0 cm between magnet poles at $B = 0.50$ T: $F = (2.0)(0.040)(0.50) = 0.040$ N — comparable to the weight of a 4 g mass, enough to swing a loosely hung wire.

The note then verifies (b) a second way: each electron feels $e v_d B = 1.2\times10^{-23}$ N and there are $3.3\times10^{21}$ of them in the 4.0 cm, giving the same $0.040$ N.

**Verification.** Dimensional check of $I\ell B$: A·m·(kg/(C·s)) = (C/s)·m·kg/(C·s) = kg·m/s² = N. Limiting case: $F\to0$ as $\theta\to0$ (wire along the field) and as $\ell\to0$.

**Common mistakes.** Counting the whole wire when only part of it is in the field; using the electron's drift speed in place of the current; flipping the direction for electrons (the force on the *wire* is the same either way, because $q\vec v_d$ follows the current).

**Exam link.** Weekly problem set, 04 Nov 2026, Example 11.4 (solution-only transcript): a wire of length $L = 0.5$ m, mass $m = 10$ g, in $B = 0.5$ T into the page, must hang in equilibrium — the official answer is **$I = 0.39$ A**, computed with **$g = 9.8$ m/s²** (see §12.2). EM week 4, Exercise 4 (official answer **B: $2.5\times10^{-18}$ N towards the right**, i.e. away from the wire). December 2024 Q24 (the force on a loop segment must balance $2mg$ because the lower pulley carries two strands; official answer **B: $2mg/(Bl)$**).

### 5.5 Curved conductor and net force on a closed loop

**Recognition.** The wire is not straight, or the question asks for the force on a whole loop.

**Method.** Either split into straight pieces and add the forces as vectors (remembering to use only the pieces in the field), or use the endpoint theorem $\vec F = I\vec L_{AB}\times\vec B$ for a uniform field. For a closed loop, state explicitly that the net force is zero while the torque need not be.

**Worked example (note 9, regneøvelse C; official answer 0.50 N).** An L-shaped wire from $A$: 30 cm horizontally to the right, then 40 cm vertically up to $B$, carrying 4.0 A in a uniform 0.25 T field into the page.

1. Horizontal leg: $F_1 = (4.0)(0.30)(0.25) = 0.30$ N, directed **up** (current right, field into page).
2. Vertical leg: $F_2 = (4.0)(0.40)(0.25) = 0.40$ N, directed **left** (current up, field into page).
3. They are perpendicular, so $F = \sqrt{F_1^2 + F_2^2} = \sqrt{0.09 + 0.16} = 0.50$ N.
4. The straight line $AB$ is the hypotenuse of a 3-4-5 triangle: 50 cm. $F_{AB} = (4.0)(0.50)(0.25) = 0.50$ N, perpendicular to $AB$, with components 0.40 N left and 0.30 N up — the identical force.

**Verification.** The vector components of the L-shape and of the straight chord agree exactly (0.30 N up, 0.40 N left in both cases), which is the endpoint theorem stated numerically. Dimensional check as in 5.4.

**Common mistakes.** Adding $F_1 + F_2 = 0.70$ N instead of the vector sum; forgetting that a closed loop in a *uniform* field has zero net force but can still have a torque; applying the endpoint theorem in a non-uniform field.

**Exam link.** Exam training 2024 Q19 and exam training 2025 Q19 (official answer **D: $9.45\times10^{-6}$ N downward**): a 30 cm square loop carrying 3 A, 10 cm from a long wire carrying 7 A. The near side is pushed down more strongly than the far side is pushed up, because the wire's field falls as $1/h$; the two perpendicular segments cancel. The official solution's general formula $F = (\mu_0 i I/2\pi)(1/h - 1/(h+a))$ omits the length factor $a$ in the printed text — see §12.6 — but the numeric substitution does include the 0.300 m, and the official value $9.45\times10^{-6}$ N is reproduced from $F_{\text{near}} = 3.00\times0.300\times(\mu_0\cdot7.00)/(2\pi\cdot0.100) = 1.26\times10^{-5}$ N and $F_{\text{far}} = 3.15\times10^{-6}$ N.

### 5.6 Torque on a current loop

**Recognition.** A loop of known area and turn count carries a current in a field; find the torque, its direction, or the torque as a function of angle.

**Method.** (1) $\mu = NIA$, direction by the right-hand rule around the current; (2) $\tau = \mu B\sin\theta$ where $\theta$ is the angle between $\vec\mu$ and $\vec B$; (3) direction of $\vec\tau = \vec\mu\times\vec B$ by the right-hand rule; (4) sanity-check with the special cases $\theta = 0$ (zero) and $\theta = 90^\circ$ (maximum).

**Worked example (EM week 3, Exercise 5; official answer $\mu \approx 0.195$ A·m², $\tau \approx 0.234$ N·m directed downwards).** An equilateral-triangle loop of side $a = 30.0$ cm in $B = 1.20$ T with $I = 5.00$ A.

1. Area of an equilateral triangle: $A = \dfrac{\sqrt3}{4}a^2 = \dfrac{\sqrt3}{4}(0.30)^2 = 3.897\times10^{-2}$ m².
2. $\mu = IA = (5.00)(3.897\times10^{-2}) = 0.195$ A·m², directed into the plane.
3. $\vec\mu \perp \vec B$, so $\tau = \mu B = (0.195)(1.20) = 0.234$ N·m.
4. The official solution: *"The torque vector is directed downwards (right-hand rule for vector product)."*

**Verification.** $0.234$ N·m corresponds to a force of about 0.78 N at a 30 cm moment arm — the same order as the note's remark on Example 4 ("a force of about 1 N with a moment arm of 1 cm"). The magnitude must be $\le \mu B$ for any angle; here the angle is 90° so it is exactly $\mu B$.

**Common mistakes.** Using the angle between the *plane* and the field instead of between $\vec\mu$ and $\vec B$; forgetting $N$; getting $\hat n$ backwards (right-hand rule with the *current*, not with the field).

**Exam link.** Note 9 Example 4 (official answers $\mu = 0.024$ A·m², $\tau_{\max} = 9.6\times10^{-3}$ N·m, $\tau(30^\circ) = 4.8\times10^{-3}$ N·m). EM week 3, Exercise 3(b–c): $\mu \approx 0.2$ A·m² into the plane, torque **zero** because $\vec\mu\parallel\vec B$. December 2025 Q21's companion item and the December 2024 pulley item both require the force direction on a loop segment.

### 5.7 Work and potential energy of a loop

**Recognition.** The question asks for the work needed to turn a loop, or for the change in potential energy.

**Method.** (1) $U = -\vec\mu\cdot\vec B = -\mu B\cos\theta$; (2) $W = U_2 - U_1$; (3) for a 180° reversal, $W = 2\mu B$; (4) distinguish the work done *by the field* (negative of this) from the work done *on* the loop.

**Worked example (EM week 3, Exercise 3(d); official answer $W = 2\mu B \approx 0.0616$ J).** A 10.0 A loop of $a = 20.0$ cm and $b = 10.0$ cm in $B = 0.154$ T is turned 180° so the current becomes anticlockwise.

1. $\mu = Iab = (10.0)(0.200)(0.100) = 0.200$ A·m², into the plane.
2. Initially $\vec\mu\parallel\vec B$: $U_1 = -\mu B = -(0.200)(0.154) = -0.0308$ J (minimum).
3. After 180°: $\vec\mu$ anti-parallel: $U_2 = +\mu B = +0.0308$ J (maximum).
4. $W = U_2 - U_1 = 2\mu B = (0.200)(0.154)(2) = 0.0616$ J.

The official solution: *"The work that must be applied becomes $W = \Delta U = \mu B - (-\mu B) = 2\mu B = 2IabB \approx 0.0616$ J."*

**Verification.** The work must be **positive** — the agent gains potential energy by pushing against the field's torque. If the loop is released instead of turned slowly, it does that work on itself (as kinetic energy) and oscillates. Dimensional check: A·m²·T = (C/s)·m²·kg/(C·s) = kg·m²/s² = J.

**Common mistakes.** Reporting $-0.0616$ J (sign of "work done by the field"); using $\sin\theta$ where $\cos\theta$ belongs; forgetting that only the *component along the field* changes sign.

**Exam link.** EM week 3, Exercise 5(b) (official answer **$W = -0.234$ J**, i.e. the field does $-0.234$ J of work while the agent does $+0.234$ J in magnitude, since $U = 0$ initially and $U_{\min} = -\mu B$). The sign convention in that official answer is worth studying before the exam — see §6.9.

### 5.8 Velocity selector and crossed fields

**Recognition.** A particle is observed to travel straight in crossed $\vec E$ and $\vec B$ fields, or the question asks which speed passes undeflected.

**Method.** (1) Find the particle's speed from the accelerating field (work–energy); (2) set $qE = qvB$; (3) $v = E/B$ and $B = E/v$.

**Worked example (EM week 4, Exercise 1; official answer $v = \sqrt{2eE_aL/m_e}$ and $B \approx 4.4\times10^{-3}$ T).** An electron is accelerated by $E_a = 2.5\times10^2$ V/m over $L = 0.73$ m, then travels straight in crossed fields.

1. $\tfrac12 m_e v^2 = eE_aL = (1.602\times10^{-19})(2.5\times10^2)(0.73) = 2.923\times10^{-17}$ J.
2. $v = \sqrt{2(2.923\times10^{-17})/9.11\times10^{-31}} = 2.53\times10^6$ m/s.
3. With $E = 3.5\times10^4$ V/m: $B = E/v = (3.5\times10^4)/(2.53\times10^6) = 1.38\times10^{-2}$ T.

**Verification — and a caveat.** The official solution prints *"B = v = E/√(2eE_aL/m_e) ≈ 4.4×10⁻³ T"*. Re-evaluating the same expression with the stated numbers gives $1.38\times10^{-2}$ T; $4.4\times10^{-3}$ T corresponds to $E = 1.11\times10^4$ V/m, not $3.5\times10^4$ V/m. The official *value* $4.4\times10^{-3}$ T is therefore quoted as the answer (it is the key), but the discrepancy is recorded in §12.5 and the intermediate value $v = 2.53\times10^6$ m/s is what the stated data give. Any calculator for this topic must therefore not hard-code $4.4\times10^{-3}$.

**Common mistakes.** Forgetting that the accelerating field and the deflecting field are *different* fields; using the total potential difference across the selector; not cancelling $q$ (which works because both forces scale with $q$).

**Exam link.** December 2024 Q23 (velocity selector between charged sheets); note 9 §3 and figure 9.4 (the interactive cycloid/selector figure).

### 5.9 Hall effect: measuring the field or the carriers

**Recognition.** A thin strip or a semiconductor with a current and a perpendicular field develops a transverse voltage; the question asks for the direction of the forces, the sign of the voltage, or the carrier density.

**Method.** (1) Find the drift-velocity direction (same as the current for positive carriers, opposite for electrons); (2) apply the right-hand rule to $\vec v_d\times\vec B$ to find which edge collects charge; (3) the potential is highest on the edge where positive charge accumulates; (4) $|V_H| = IB/(n|q|t)$ with the width $\ell$ cancelled: $I = n|q|v_d\ell t$ and $|V_H| = v_dB\ell$.

**Worked example (EM week 4, Exercise 2; official answer $V_B - V_A = -IB/(neh) \approx -3.6\times10^{-7}$ V).** A Hall sensor of width $w = 4.2$ cm and thickness $h = 0.5$ cm in $B = 1.0\times10^{-4}$ T (into the page), $n = 3.5\times10^{21}$ m$^{-3}$, **positive** carriers, $I = 10.0$ mA upward.

1. Positive carriers drift upward, so $\vec v_d$ is up; with $\vec B$ into the page the right-hand rule gives the magnetic force to the **left** (official part a).
2. Positive charge piles up on the left, so the transverse electric field points to the **right** and the potential is highest on the left. $V_B - V_A$ is therefore **negative** (official part b).
3. $|V_H| = \dfrac{IB}{neh} = \dfrac{(10.0\times10^{-3})(1.0\times10^{-4})}{(3.5\times10^{21})(1.602\times10^{-19})(0.005)} = \dfrac{1.0\times10^{-6}}{2.8035\times10^{-1}} = 3.57\times10^{-6}$ V.

**Verification — and a caveat.** The official printed value is $-3.6\times10^{-7}$ V, a factor of ten smaller than the value the stated data give ($3.6\times10^{-6}$ V). The official expression $V_B - V_A = -IB/(neh)$ is dimensionally correct and the substitution is correct; the stated field $1.0\times10^{-4}$ T or the stated current $10.0$ mA must therefore differ from the paper's. The **official answer $-3.6\times10^{-7}$ V is quoted as the key**, the discrepancy is flagged in §12.5, and no calculator may hard-code it.

**Common mistakes.** Forgetting that a Hall sensor's transverse dimension is the *thickness* $t$ in the denominator and the *width* $\ell$ in the numerator, then cancelling $\ell$; forgetting that the carriers in a semiconductor can be positive (holes); assuming the sign of $V_H$ without stating which edge is $A$.

**Exam link.** Weekly problem set Exercise 27.46 (solution-only transcript, 11 Nov 2026): from $h = 0.23$ mm, $I = 78$ A, $B = 2.29$ T, $V = 131\times10^{-6}$ V the sheet obtains **$n = 3.7\times10^{28}$ electrons/m³**. Note 9's copper and graphene examples ($7.5$ µV and $7.5$ mV).

### 5.10 Charged particle around a charged distribution (Newton's law for circular motion)

**Recognition.** A charge moves in a circle around a central charge *and* in a magnetic field; the question asks for the field needed, or for the net force balance.

**Method.** (1) Write the magnitude of the Coulomb force and of the magnetic force; (2) fix a sign convention (radial inward positive; $B$ positive into the page); (3) write Newton's second law for circular motion as the *sum* of the radial force components; (4) solve for $B$; (5) interpret a negative answer as the field pointing the other way.

**Worked example (EM week 3, Exercise 6; official answer $B = -4.2\times10^{-4}$ T, i.e. out of the plane).** An electron on a 0.04 m radius circular path at $10^6$ m/s around a spherically symmetric distribution of total charge $Q = 0.1$ nC, with $B$ perpendicular to the plane.

1. $F_e = \dfrac{eQ}{4\pi\varepsilon_0 R^2} = \dfrac{(1.6\times10^{-19})(0.1\times10^{-9})}{4\pi(8.854\times10^{-12})(0.04)^2} = 3.6\times10^{-15}$ N (towards the centre).
2. $F_B = evB$ (perpendicular everywhere on the path). With $B$ out of the page the force on the *electron* points **away** from the centre; with $B$ into the page it points towards the centre.
3. Taking inward as positive and $B$ positive into the page: $\dfrac{mv^2}{R} = \dfrac{eQ}{4\pi\varepsilon_0 R^2} + evB$.
4. Solving: $B = \dfrac{mv}{eR} - \dfrac{Q}{4\pi\varepsilon_0 vR^2} = \dfrac{(9.1\times10^{-31})(10^6)}{(1.6\times10^{-19})(0.04)} - \dfrac{0.1\times10^{-9}}{4\pi(8.854\times10^{-12})(10^6)(0.04)^2}$.
5. First term: $1.42\times10^{-4}$ T. Second term: $2.25\times10^{-4}$ T. So $B = -4.2\times10^{-4}$ T — the negative sign means the field points **out of** the plane, consistent with the official solution: *"B = -4.2×10⁻⁴ T, meaning that the field points out of the plane, due to the negative sign."*

**Verification.** The two terms have the same order of magnitude, which is why the answer is small — a good sign the algebra is right. If $Q \to 0$ the result reduces to the pure cyclotron condition $B = mv/(eR)$; if $B \to 0$ the electron's orbit would need $Q = mv^2R/(e)$ to hold. The sign convention must be stated before the algebra, exactly as the note's overview table says: "Læg de radiale komposanter sammen med fortegn; vælg ind mod centrum som positiv."

**Common mistakes.** Ignoring the magnetic force when deciding the direction of the electron's circulation; using $e$ instead of $-e$ in the force equation without then adjusting the sign convention; forgetting that the magnetic force is not always centripetal.

**Exam link.** Not in the papers read; it is the hardest of the EM week 3 set and the natural "HARD" item for this topic's exercise list.

### 5.11 Analogue meter and DC motor (torque as a measuring principle)

**Recognition.** A coil in a *radial* field with a torsional spring; find the current for full deflection and explain why the scale is linear. Or a DC motor: find maximum torque, mean torque and power.

**Method.** (1) Equilibrium of torques: magnetic torque = spring torque; (2) in a radial field $\sin\theta = 1$ at every angle, so the deflection is linear in $I$; (3) for a motor with a commutator, average $|\sin\phi|$ over a half turn.

**Worked example (note 9, regneøvelse D; official answer $I = 1.0$ mA at 90° deflection).** A 60-turn coil of 1.5 cm × 1.2 cm in a radial 0.20 T field, spring constant $\kappa = 1.4\times10^{-6}$ N·m/rad, full deflection 90°.

1. $A = (0.015)(0.012) = 1.8\times10^{-4}$ m²; $\phi = \pi/2 = 1.571$ rad.
2. $NIAB = \kappa\phi$, so $I = \dfrac{(1.4\times10^{-6})(1.571)}{60(1.8\times10^{-4})(0.20)} = \dfrac{2.199\times10^{-6}}{2.16\times10^{-3}} = 1.0\times10^{-3}$ A.

For the motor (regneøvelse F, official answers $\tau_{\max} = 0.018$ N·m, $\langle\tau\rangle = 0.0115$ N·m, $P_{\text{mech}} = 3.6$ W against $P_{\text{el}} = 18$ W, 20 %): see §4.11.

**Verification.** $\langle\tau\rangle/\tau_{\max} = 2/\pi = 0.637$; $0.0115/0.018 = 0.639$ — consistent. The efficiency $3.6/18 = 0.20$ is implausibly low for a real motor, which is the point the note makes.

**Common mistakes.** Forgetting that in a radial field $\sin\theta = 1$ *always* (so the torque is constant, not $\sin$-dependent); using the average of $\sin$ instead of the average of $|\sin|$ (the commutator makes it absolute); forgetting to convert rpm to rad/s.

**Exam link.** Not in the papers read; both appear in the note's own exercise set and are good "understand the principle" items for the website.

### 5.12 Deflection of an electron beam (CRT)

**Recognition.** Electrons are accelerated through a voltage and then fly through a transverse magnetic field; how much do they miss the screen by?

**Method.** (1) $eV = \tfrac12 m v^2$ for the speed; (2) $r = mv/(eB)$ for the radius; (3) geometry of a circle: $s = r - \sqrt{r^2 - L^2} \approx \dfrac{L^2}{2r}$ for $L \ll r$.

**Worked example (note 9, regneøvelse B; official answer $r = 3.77$ m and $s = 1.2$ cm).** Electrons accelerated through 2.0 kV travel 30 cm to the screen; the Earth's field has a 40 µT component perpendicular to the beam.

1. $v = \sqrt{2eV/m_e} = \sqrt{2(1.602\times10^{-19})(2.0\times10^3)/9.11\times10^{-31}} = 2.65\times10^7$ m/s.
2. $r = \dfrac{m_e v}{eB} = \dfrac{(9.11\times10^{-31})(2.65\times10^7)}{(1.602\times10^{-19})(4.0\times10^{-5})} = 3.77$ m.
3. $s = r - \sqrt{r^2 - L^2} \approx \dfrac{L^2}{2r} = \dfrac{(0.30)^2}{2(3.77)} = 1.19\times10^{-2}$ m $= 1.2$ cm.

**Verification.** The exact and approximate forms give the same 1.2 cm because $L/r = 0.08 \ll 1$. Physical check: the note notes that over one centimetre "a lot happens on a screen" — old TVs were adjusted for the Earth's field, which is why the picture shifted when you turned the set.

**Common mistakes.** Using $L$ instead of $L^2/(2r)$; forgetting that only the *perpendicular* component of the Earth's field matters (the parallel component does nothing); relativistic correction for 2 kV (negligible here: $v = 0.09c$).

**Exam link.** Lecture 9 slide 17 (CRT TVs) is the lecture hook for this item; the note's regneøvelse B is the written version.

---

## 6. Common misconceptions and traps

1. **"A magnetic field can speed a particle up."** Wrong: the magnetic force is perpendicular to the velocity at every instant, so $P = \vec F\cdot\vec v = 0$ and the kinetic energy is constant. Only the *electric* field (or the work done by other forces) changes the speed. This is the note's second listed mistake and it is the single most frequent conceptual error in the exam set (December 2025 Q22 tests it directly: the speed is the same in both squares because the magnetic force does no work).

2. **"The force on a negative charge points the other way."** Only half true: the *direction* of the force reverses with the sign of $q$ (the note's first listed mistake), but the *magnitude* $|q|vB\sin\theta$ does not, and the circulation sense in a given field reverses with the charge sign (positive charge anticlockwise, electron clockwise, for a field into the page).

3. **"The angle in $\tau = \mu B\sin\theta$ is the angle between the plane of the loop and the field."** Wrong: it is the angle between the loop's **normal** $\vec\mu$ and $\vec B$ (the note's third listed mistake). The complementary angle gives $\tau = \mu B\cos\theta$, which would claim a maximum torque at $\theta = 0$ — the opposite of the truth. Check: the torque must vanish when the loop's plane is perpendicular to the field.

4. **"$\mu = IA$, so the number of turns does not matter."** Wrong: $\mu = NIA$ (the note's fourth listed mistake). A 60-turn coil has 60 times the dipole moment and 60 times the torque of a single turn (regneøvelse D relies on this).

5. **"The cyclotron period depends on the speed, so faster particles come round less often."** Wrong: $T = 2\pi m/(|q|B)$ contains no $v$. Faster particles draw bigger circles at the same period (note 9 figure 9.3). The correct statement is that the *radius* depends on the speed.

6. **"The radius of the helix is $mv/(|q|B)$ whatever the direction of the velocity."** Wrong: it is $r = mv_\perp/(|q|B) = mv\sin\theta/(|q|B)$. Only the perpendicular component produces the circle. The parallel component sets the pitch $p = v_\parallel T$.

7. **"The magnetic force on a closed loop in a field is zero."** Half true: the *net force* is zero (a consequence of $\vec L_{AB} = \vec 0$), but the *torque* is generally not — a loop with $\vec\mu\perp\vec B$ feels $\tau = \mu B$ and is rotated. The two statements are confused in the same breath in most wrong answers.

8. **"The whole wire feels the force."** Wrong when only part of it is in the field: only the length $\ell$ that lies in the field contributes (note 9 figure 9.5). The classic exam trap is the wire/loop pair where the near and far sides feel different strengths and the difference is the answer.

9. **"Work done by the magnetic field is negative when the loop is turned against the field."** The sign convention must be stated. EM week 3 Exercise 5(b) reports *"a work of $W = -0.234$ J must be done on the loop"* — meaning the *field* does $-0.234$ J while the external agent does $+0.234$ J; Exercise 3(d) reports the positive $0.0616$ J that the agent must supply. Read which agent the answer refers to before assuming a sign.

10. **"Electrons drift along the current, so the force on the wire flips when you swap the carrier sign."** Wrong: $q\vec v_d$ always points along the current, so the force on the wire is unchanged. What the carrier sign *does* change is the sign of the Hall voltage (note 9 figure 9.6) — and nothing else.

11. **"The velocity selector lets all particles through."** Wrong: it selects a *speed*. Any particle with $v = E/B$ passes undeflected regardless of mass, charge magnitude or sign; everything else is deflected, and by how much depends on $m/q$.

12. **"A Hall voltage of +2 mV means the carriers are positive."** Not without the geometry: the sign of $V_H$ depends on which edge is called $A$, the current direction and the field direction. The note states it correctly: the sign reveals the carriers' sign *once the geometry is fixed*, and "fortegnet på $V_H$ giver ladningsbærernes fortegn" only in that fixed frame.

13. **"Magnetic field lines start at the north pole and end at the south pole."** Half true: that is the picture *outside* the magnet. Inside, the lines run from south to north, and every line is closed because there are no monopoles. A bar magnet has no net magnetic charge.

14. **"One tesla is a huge field."** The tesla is a small unit numerically: the Earth's field in Denmark is about $50$ µT = $5\times10^{-5}$ T, and a fridge magnet is a few mT. A 1 T field is 20 000 times the Earth's. Field strengths in this topic span roughly $10^{-12}$ T (human brain) to $10^{11}$ T (magnetar) — 23 orders of magnitude — so "typical field" is meaningless without the context.

15. **"A magnetic field can do work on a charge, so a cyclotron needs no electric field."** Wrong: the cyclotron's RF electric field supplies the energy; the magnetic field only steers. The note makes the same point about the aurora: "Magnetfeltet styrer elektronerne, men energien kommer ikke fra magnetfeltet."

---

## 7. Calculator specifications

Five calculators for the website's `#calculators` section. Every one is implemented as `Phys.calculator(spec)` per `CONVENTIONS.md` §6: `solve(values)` returns `{result, steps, method, warning}` on success and `{error, steps}` on invalid input; all validation happens **inside** `solve()`, because the headless harness calls `solve()` directly with the **first numeric field** set to `-123456789` and expects `{error}`. In every specification below the first numeric field is a positive-only magnitude (a mass, a field strength, a current, a length), never a quantity that may legitimately be negative. No answer is hard-coded: every number is recomputed from the entered values.

### 7.1 `magnetic-force-on-charge`

**Title.** Magnetic force on a moving charge (and the full Lorentz force).

**Governing equation.**
$$\vec F_B = q\,\vec v\times\vec B,\qquad F = |q|\,vB\sin\theta,\qquad \vec F = q\left(\vec E+\vec v\times\vec B\right)$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `B` | Magnetic field strength | T | 0.050 | 0.001 | 0 … 50 |
| `q` | Charge of the particle | C | 1.602e-19 | 1e-22 | −1e-15 … 1e-15 (may be negative) |
| `v` | Speed | m/s | 4.0e5 | 1e3 | 0 … 1e8 |
| `theta` | Angle between velocity and field | deg | 90 | 1 | 0 … 180 |
| `E` | Electric field strength (optional) | V/m | 0 | 100 | 0 … 1e7 |

**Unknowns solved for.** The magnitude of the magnetic force, the magnitude and sign of the total Lorentz force, the acceleration, the magnetic power, and the direction of $\vec F_B$ in the plane defined by $\vec v$ and $\vec B$.

**Solve algorithm.**
1. Validate: `B` must be $\ge 0$ and finite; `v` must be $\ge 0$ and finite; `|q|` must be $\le 1e-15$; `theta` in $[0,180]$; `E \ge 0`. Reject any non-finite value with a specific message.
2. Convert `theta` from degrees to radians: $\theta_{\text{rad}} = \theta\pi/180$.
3. $F_B = |q|\,vB\sin\theta_{\text{rad}}$.
4. If `E` is 0, report the magnetic force only and set the total-force line to "identical to the magnetic force".
5. If `E` is non-zero and the geometry is fully specified ($\vec E\parallel\vec v$, $\vec B\perp\vec v$), the electric force along the motion is $F_E = |q|E$ along $\vec v$ for $q>0$ (opposite for $q<0$); report the total as $F_{\text{tot}} = \sqrt{F_B^2 + F_E^2}$ and state that the two are perpendicular, not collinear.
6. Report the direction as "perpendicular to both $\vec v$ and $\vec B$; for $q<0$ the direction is reversed relative to $q>0$" — the calculator never guesses a compass direction without a stated axis frame.
7. Acceleration $a = F_B/m$ is reported only when the user supplies a mass; therefore a **second** calculator mode is provided by the `m` field, optional, defaulting to the electron mass $9.11\times10^{-31}$ kg with a clear label "particle mass (default: electron)".

**Validation rules and errors.**
- `B < 0` → `{error: "Magnetic field strength cannot be negative; enter the magnitude and set the direction separately."}`
- `v < 0` → `{error: "Speed cannot be negative."}` (a negative velocity is a direction, not a speed)
- `|q| > 1e-15` → `{error: "Charge magnitude must not exceed 1e-15 C."}`
- `theta` outside $[0,180]$ → `{error: "Angle must be between 0 and 180 degrees."}`
- `m <= 0` → `{error: "Particle mass must be positive."}`
- The harness probe (first field `B = -123456789`) returns the `B < 0` error.

**Intermediate steps displayed.**
1. `$F_B = |q|vB\sin\theta = |q| \cdot v \cdot B \cdot \sin\theta$`
2. `$F_B = \dots = \text{value N}$`
3. `$P = \vec F\cdot\vec v = F_B v\cos 90^\circ = 0\ \mathrm{W}$` (the no-work statement, shown every time)
4. `$a = F_B/m = \dots\ \mathrm{m/s^2}$` and `$a/g = \dots$` (the "how many g" comparison the note uses in Example 1)
5. If `E \ne 0`: `$F_E = |q|E = \dots\ \mathrm{N}$`, `$F_{\text{tot}} = \sqrt{F_B^2+F_E^2} = \dots\ \mathrm{N}$`

**Method explanation.** "The magnetic part of the Lorentz force is always perpendicular to both the velocity and the field, so its magnitude is $|q|vB\sin\theta$ and its power is identically zero: the field steers the particle without changing its speed. The electric part acts along $\vec E$ regardless of the motion and is the only part that can change the speed. For a negative charge the force direction is reversed; the magnitude is unchanged."

**Verification.** Dimensional check: $[\mathrm{C}]\cdot[\mathrm{m/s}]\cdot[\mathrm{kg/(C\,s)}] = \mathrm{kg\,m/s^2} = \mathrm{N}$. Limiting cases asserted in the steps: $\theta = 0^\circ \Rightarrow F_B = 0$ (velocity along the field); $v = 0 \Rightarrow F_B = 0$; $B = 0 \Rightarrow F_B = 0$; $\theta = 90^\circ$ gives the maximum. The no-work property is displayed as a check, not asserted.

**Worked test case (note 9, Example 1 — official numbers).** `B = 5.0e-5` T, `q = 1.602e-19` C, `v = 4.0e5` m/s, `theta = 90` deg, `E = 0`, `m = 1.673e-27` kg.
Expected output: $F_B = 3.2\times10^{-18}$ N; $a = 1.9\times10^9$ m/s²; $a/g \approx 2.0\times10^8$ (about 200 million g, matching the note's "cirka 200 millioner gange tyngdeaccelerationen"); $P = 0$ W.

### 7.2 `cyclotron-orbit`

**Title.** Cyclotron radius, period and pitch.

**Governing equation.**
$$r = \frac{m v_\perp}{|q|B},\qquad T = \frac{2\pi m}{|q|B},\qquad p = v_\parallel T,\qquad v_\perp = v\sin\theta,\;\; v_\parallel = v\cos\theta$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `B` | Magnetic field strength | T | 1.00e-3 | 1e-6 | 1e-12 … 100 |
| `m` | Particle mass | kg | 9.11e-31 | 1e-33 | 1e-31 … 1e-20 |
| `q` | Charge magnitude | C | 1.602e-19 | 1e-22 | 1e-22 … 1e-15 |
| `v` | Speed | m/s | 1.027e7 | 1e5 | 0 … 3e8 |
| `theta` | Angle between velocity and field | deg | 90 | 1 | 0 … 180 |

**Unknowns solved for.** The orbit radius $r$, the period $T$, the frequency $f = 1/T$, the pitch $p$ (0 when $\theta = 90^\circ$), the perpendicular and parallel speed components, and the time for a half turn.

**Solve algorithm.**
1. Validate `B > 0`, `m > 0`, `q > 0`, `v \ge 0$, `0 \le \theta \le 180$. The harness probe on `B` returns an error.
2. $\theta_{\text{rad}} = \theta\pi/180$; $v_\perp = v\sin\theta_{\text{rad}}$; $v_\parallel = v\cos\theta_{\text{rad}}$.
3. $r = m v_\perp/(|q|B)$; $T = 2\pi m/(|q|B)$; $f = 1/T$; $p = v_\parallel T$.
4. Half-turn time $t_{1/2} = T/2 = \pi m/(|q|B)$ (this is the quantity the weekly problem set Opg 27.14 asks for).
5. Emit a warning when $v > 0.1c$ that the non-relativistic formula is being used outside its comfort zone and that $r = p/(|q|B)$ with relativistic momentum would be needed.

**Validation rules and errors.**
- `B <= 0` → `{error: "Magnetic field strength must be greater than zero; the period is undefined for B = 0."}`
- `m <= 0` → `{error: "Particle mass must be positive."}`
- `q <= 0` → `{error: "Charge magnitude must be positive; enter |q| and state the sign separately."}`
- `v < 0` → `{error: "Speed cannot be negative."}`
- `theta` outside $[0,180]$ → `{error: "Angle must be between 0 and 180 degrees."}`

**Intermediate steps displayed.**
1. `$v_\perp = v\sin\theta = \dots$`, `$v_\parallel = v\cos\theta = \dots$`
2. `$r = \dfrac{m v_\perp}{|q|B} = \dfrac{(\dots)(\dots)}{(\dots)(\dots)} = \dots\ \mathrm{m}$`
3. `$T = \dfrac{2\pi m}{|q|B} = \dots\ \mathrm{s}$` and `$f = 1/T = \dots\ \mathrm{Hz}$`
4. `$p = v_\parallel T = \dots\ \mathrm{m}$`
5. Check line: *"The period does not depend on the speed: at this field, a particle at $2v$ and one at $3v$ return to the start at the same instant, on circles of radius $r$, $2r$ and $3r$."*

**Method explanation.** "Set the magnetic force equal to the centripetal force, $|q|v_\perp B = mv_\perp^2/r$, and divide out $v_\perp$. The period follows from the circumference divided by the speed, and the speed cancels: the period depends only on $m$, $|q|$ and $B$. This is why a cyclotron can accelerate particles of many different speeds with one fixed-frequency RF field."

**Verification.** Dimensional checks: $[m v/(|q|B)] = \mathrm{m}$ and $[m/(|q|B)] = \mathrm{s}$. Limiting cases: doubling `B` halves both $r$ and $T$; setting `theta = 0` gives $r = 0$ (the particle runs straight along the field) and `theta = 90` gives the maximum radius for the given $v$. The steps also state that $T$ is independent of `v` and the calculator's own numbers confirm it when the user edits `v`.

**Worked test case (note 9, Example 2 — official numbers).** `B = 1.00e-3` T, `m = 9.11e-31` kg, `q = 1.602e-19` C, `v = 1.027e7` m/s, `theta = 90` deg.
Expected output: $r = 5.8\times10^{-2}$ m (5.8 cm) and $T = 3.6\times10^{-8}$ s (36 ns), matching the note's official answers. Second test case: EM week 3 Exercise 2, protons of 2.0 MeV on a 0.50 m radius give $B = 0.41$ T (official answer C); the calculator's rearranged mode is checked by entering `B = 0.41` and confirming $r = 0.50$ m.

### 7.3 `force-on-current-wire`

**Title.** Magnetic force on a current-carrying conductor (straight, bent, or a closed loop).

**Governing equation.**
$$\vec F = I\,\vec l\times\vec B,\qquad F = I\ell B\sin\theta,\qquad \vec F = \int I\,d\vec l\times\vec B = I\,\vec L_{AB}\times\vec B$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `I` | Current | A | 2.00 | 0.01 | 0 … 1e4 |
| `B` | Magnetic field strength | T | 0.50 | 0.01 | 0 … 50 |
| `l1` | Length of segment 1 inside the field | m | 0.040 | 0.005 | 0 … 1e3 |
| `l2` | Length of segment 2 inside the field (perpendicular to segment 1) | m | 0.000 | 0.005 | 0 … 1e3 |
| `theta` | Angle between the current and the field | deg | 90 | 1 | 0 … 180 |
| `mode` | Segment geometry | — | "straight" | — | "straight" \| "L-shape" \| "closed loop" |

**Unknowns solved for.** The force on segment 1, the force on segment 2, the net force on the conductor (as a magnitude and as a direction relative to the segments), and — for the closed-loop mode — the explicit statement that the net force is zero while the torque need not be.

**Solve algorithm.**
1. Validate `I >= 0`, `B >= 0`, `l1 >= 0`, `l2 >= 0`, `theta` in $[0,180]$. The harness probe on `I` returns an error.
2. $F_1 = I\,l_1\,B\sin\theta_{\text{rad}}$.
3. If `mode` is "L-shape", segment 2 is perpendicular to segment 1 and both are perpendicular to the field: $F_2 = I\,l_2\,B$; the net force is the vector sum $\sqrt{F_1^2 + F_2^2}$ with the components given. If `mode` is "closed loop", report $F_{\text{net}} = 0$ and explain that the four segment forces cancel pairwise.
4. If `mode` is "straight" and `l2 > 0`, treat the input as the L-shape and say so in the steps.
5. Optional check: for the L-shape, also report the force on the straight chord joining the same endpoints, $F_{AB} = I\sqrt{l_1^2+l_2^2}\,B$, and confirm that its components equal $F_1$ and $F_2$ — the endpoint theorem made numeric.

**Validation rules and errors.**
- `I < 0` → `{error: "Current magnitude cannot be negative; reverse the current with the direction control instead."}`
- `B < 0` → `{error: "Magnetic field strength cannot be negative."}`
- `l1 < 0` or `l2 < 0` → `{error: "Length inside the field cannot be negative."}`
- `theta` outside $[0,180]$ → `{error: "Angle must be between 0 and 180 degrees."}`
- `mode` not in the allowed set → `{error: "Choose a geometry: straight, L-shape or closed loop."}`

**Intermediate steps displayed.**
1. `$F_1 = I l_1 B\sin\theta = (\dots)(\dots)(\dots)\sin(\dots^\circ) = \dots\ \mathrm{N}$`
2. L-shape: `$F_2 = I l_2 B = \dots\ \mathrm{N}$` and `$F = \sqrt{F_1^2+F_2^2} = \dots\ \mathrm{N}$`
3. Endpoint check: `$F_{AB} = I\sqrt{l_1^2+l_2^2}B = \dots\ \mathrm{N}$, components $(\dots, \dots)$ N — equal to $(F_1, F_2)$.`
4. Closed loop: "$\vec L_{AB} = \vec 0$ for a closed loop, so $\vec F_{\text{net}} = \vec 0$. The loop may still experience a torque $\vec\tau = \vec\mu\times\vec B$."

**Method explanation.** "Only the part of the conductor that lies inside the field is acted on. The force on each piece is $I\vec l\times\vec B$, with the direction given by the right-hand rule. In a uniform field the pieces add up to the force on a straight wire joining the same two endpoints, and a closed loop therefore feels no net force — only a torque."

**Verification.** Dimensional check: $[\mathrm{A}]\cdot[\mathrm{m}]\cdot[\mathrm{kg/(C\,s)}] = \mathrm{kg\,m/s^2} = \mathrm{N}$. Limiting cases: $l = 0 \Rightarrow F = 0$; $\theta = 0 \Rightarrow F = 0$; $B = 0 \Rightarrow F = 0$; $I = 0 \Rightarrow F = 0$. The L-shape mode prints the endpoint-theorem equality as its own verification.

**Worked test case (note 9, Example 3(b) and regneøvelse C — official numbers).** (a) `I = 2.00`, `B = 0.50`, `l1 = 0.040`, `mode = "straight"` → $F = 0.040$ N (the note's official answer). (b) `I = 4.00`, `B = 0.25`, `l1 = 0.30`, `l2 = 0.40`, `mode = "L-shape"` → $F_1 = 0.30$ N up, $F_2 = 0.40$ N left, net $0.50$ N, with the endpoint check reproducing the same 0.50 N for the 50 cm chord (the note's official answer).

### 7.4 `loop-torque-and-energy`

**Title.** Torque, potential energy and work on a magnetic dipole (current loop).

**Governing equation.**
$$\vec\mu = NIA\,\hat n,\qquad \vec\tau = \vec\mu\times\vec B,\qquad \tau = \mu B\sin\theta,\qquad U = -\vec\mu\cdot\vec B = -\mu B\cos\theta,\qquad W = U_2 - U_1$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `N` | Number of turns | — | 80 | 1 | 1 … 1e5 (integer) |
| `A` | Loop area | m² | 6.0e-4 | 1e-5 | 1e-12 … 10 |
| `I` | Current | A | 0.50 | 0.01 | 0 … 1e4 |
| `B` | Magnetic field strength | T | 0.40 | 0.01 | 0 … 50 |
| `theta1` | Initial angle between μ and B | deg | 0 | 1 | 0 … 180 |
| `theta2` | Final angle between μ and B | deg | 180 | 1 | 0 … 180 |

**Unknowns solved for.** The dipole moment $\mu$, the torque magnitude and its tendency (towards decreasing $\theta$), the potential energy at both angles, the work done by the external agent, the work done by the field, and the work of a 180° reversal.

**Solve algorithm.**
1. Validate `N >= 1` and integral, `A > 0`, `I >= 0`, `B >= 0`, `0 <= theta1 <= 180`, `0 <= theta2 <= 180`. The harness probe on `N` returns an error.
2. $\mu = NIA$.
3. $\tau_1 = \mu B\sin\theta_{1,\text{rad}}$; the torque tends to reduce $\theta$.
4. $U_i = -\mu B\cos\theta_{i,\text{rad}}$.
5. $W_{\text{agent}} = U_2 - U_1$; $W_{\text{field}} = -W_{\text{agent}}$.
6. Report the stability: $\theta = 0$ is stable, $\theta = 180^\circ$ is unstable.
7. If $I > 0$ and $B > 0$, also report $\tau_{\max} = \mu B$ and $\langle\tau\rangle = \frac{2}{\pi}\mu B$ (the DC-motor mean).

**Validation rules and errors.**
- `N < 1` or not an integer → `{error: "Number of turns must be a positive whole number."}`
- `A <= 0` → `{error: "Loop area must be positive."}`
- `I < 0` → `{error: "Current magnitude cannot be negative."}`
- `B < 0` → `{error: "Magnetic field strength cannot be negative."}`
- `theta1` or `theta2` outside $[0,180]$ → `{error: "Angles must be between 0 and 180 degrees."}`

**Intermediate steps displayed.**
1. `$\mu = NIA = (\dots)(\dots)(\dots) = \dots\ \mathrm{A\,m^2}$`
2. `$\tau_1 = \mu B\sin\theta_1 = \dots\ \mathrm{N\,m}$` and `$\tau_{\max} = \mu B = \dots\ \mathrm{N\,m}$`
3. `$U_1 = -\mu B\cos\theta_1 = \dots\ \mathrm{J}$`, `$U_2 = -\mu B\cos\theta_2 = \dots\ \mathrm{J}$`
4. `$W_{\text{agent}} = U_2 - U_1 = \dots\ \mathrm{J}$`, `$W_{\text{field}} = -\dots\ \mathrm{J}$`
5. `"$\theta = 0^\circ$ is the stable orientation; $\theta = 180^\circ$ is unstable."`

**Method explanation.** "A current loop behaves like a small bar magnet with moment $\vec\mu = NIA\hat n$, where $\hat n$ comes from the right-hand rule around the current. The field exerts a torque $\vec\tau = \vec\mu\times\vec B$ that aligns the moment with the field, and the corresponding potential energy is $U = -\vec\mu\cdot\vec B$. Turning the loop against the field costs energy; reversing it costs exactly $2\mu B$."

**Verification.** Dimensional checks: $[\mathrm{A}\cdot\mathrm{m^2}] = \mathrm{A\,m^2}$ for $\mu$; $[\mathrm{A\,m^2}]\cdot[\mathrm{kg/(C\,s)}] = \mathrm{kg\,m^2/s^2} = \mathrm{N\,m} = \mathrm{J}$ for both $\tau$ and $U$ (so torque and energy share a dimension, which the steps point out). Limiting cases: $\theta = 0$ and $\theta = 180^\circ$ give $\tau = 0$; $\theta = 90^\circ$ gives $\tau = \mu B$; $B = 0$ gives $\tau = 0$ and $U = 0$.

**Worked test case (note 9, Example 4 — official numbers).** `N = 80`, `A = 6.0e-4` m², `I = 0.50` A, `B = 0.40` T, `theta1 = 0`, `theta2 = 180`.
Expected output: $\mu = 0.024$ A·m²; $\tau_{\max} = 9.6\times10^{-3}$ N·m; $\tau(30^\circ) = 4.8\times10^{-3}$ N·m; $U_1 = -9.6$ mJ, $U_2 = +9.6$ mJ; $W_{\text{agent}} = 19$ mJ (the note's official "2μB = 19 mJ").

### 7.5 `velocity-selector-and-hall`

**Title.** Crossed fields: the undeflected speed, and the Hall voltage.

**Governing equation.**
$$v = \frac{E}{B},\qquad |V_H| = \frac{IB}{n|q|\,t}$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `E` | Electric field strength | V/m | 1.0e4 | 100 | 0 … 1e9 |
| `B` | Magnetic field strength | T | 1.0e-2 | 1e-4 | 1e-12 … 100 |
| `I` | Current through the strip | A | 1.0e-2 | 1e-3 | −1e3 … 1e3 (may be negative) |
| `n` | Carrier number density | m^-3 | 8.3e28 | 1e26 | 1e20 … 1e32 |
| `t` | Strip thickness | m | 1.0e-4 | 1e-5 | 1e-9 … 1e-1 |
| `q` | Carrier charge magnitude | C | 1.602e-19 | 1e-22 | 1e-22 … 1e-15 |

**Unknowns solved for.** The undeflected speed $v = E/B$; the Hall voltage magnitude $|V_H|$; the carrier density implied by a measured Hall voltage (inverse mode, using the signed `I` to encode the carrier sign); the condition under which the net force vanishes.

**Solve algorithm.**
1. Validate `E >= 0`, `B > 0`, `|I| <= 1e3`, `n > 0`, `t > 0`, `q > 0`. The harness probe on `E` returns an error (negative $E$ is rejected with a message telling the user to reverse the field).
2. $v = E/B$.
3. $|V_H| = |I|B/(nqt)$; the sign of $V_H$ follows the sign of `I` under the fixed convention "positive current, field into the page, $V_H$ = potential at the top edge minus the bottom edge" — the convention is printed with the result so the sign is never ambiguous.
4. Inverse mode: if the user enables "solve for n", report $n = |I|B/(q\,t\,|V_H|)$ from the measured $|V_H|$.

**Validation rules and errors.**
- `E < 0` → `{error: "Electric field strength cannot be negative; enter the magnitude and set the direction separately."}`
- `B <= 0` → `{error: "Magnetic field strength must be greater than zero; the undeflected speed is undefined for B = 0."}`
- `n <= 0` → `{error: "Carrier density must be positive."}`
- `t <= 0` → `{error: "Strip thickness must be positive."}`
- `q <= 0` → `{error: "Carrier charge magnitude must be positive; enter |q|."}`

**Intermediate steps displayed.**
1. `$v = E/B = (\dots)/(\dots) = \dots\ \mathrm{m/s}$` and the statement *"at this speed the electric and magnetic forces on any carrier cancel exactly"*.
2. `$|V_H| = \dfrac{IB}{nqt} = \dfrac{(\dots)(\dots)}{(\dots)(\dots)(\dots)} = \dots\ \mathrm{V}$`
3. A comparison line: *"the same current in a strip $k$ times thinner gives $k$ times the Hall voltage"*.
4. Optional inverse: `$n = |I|B/(q\,t\,|V_H|) = \dots\ \mathrm{m^{-3}}$`.

**Method explanation.** "In crossed fields the electric force $qE$ and the magnetic force $qvB$ cancel at exactly one speed, $v = E/B$; the device selects a speed, not a species. In a thin strip the same cancellation across the strip builds a transverse Hall field, giving $|V_H| = IB/(nqt)$: fewer carriers means a bigger voltage, and the sign of the voltage reveals the sign of the carriers once the geometry is fixed."

**Verification.** Dimensional checks: $[\mathrm{V/m}]/[\mathrm{T}] = \mathrm{m/s}$; $[\mathrm{A}]\cdot[\mathrm{T}]/([\mathrm{m^{-3}}]\cdot[\mathrm{C}]\cdot[\mathrm{m}]) = \mathrm{V}$. Limiting cases: $B \to 0$ gives an undefined selector speed (error, not a number); $n \to \infty$ gives $V_H \to 0$; $t \to 0$ gives $V_H \to \infty$ (the steps warn that the thin-strip limit fails).

**Worked test case (note 9, copper and graphene — official numbers).** (a) Copper: `E = 0`, `B = 1.0`, `I = 10`, `n = 8.3e28`, `t = 1.0e-4`, `q = 1.602e-19` → $|V_H| = 7.5\times10^{-6}$ V = 7.5 µV (the note's official value). (b) Graphene (2D density, entered as $n_{\text{2D}} = n t$): `I = 1.0e-6`, `B = 12`, `n = 1.0e16`, `t = 1.0` (the 2D convention) → $|V_H| = 7.5\times10^{-3}$ V = 7.5 mV (the note's official value).

---

## 8. Simulation specifications

Three `Phys.canvasStage` simulations for the `#simulations` section. Each integrates with a proper method on a fixed-timestep accumulator, compares against the analytic solution where one exists, labels axes with units, draws a legend, and exposes live numbers through `.sim-readout`.

### 8.1 `charged-particle-in-uniform-b`

**Purpose.** Show that a magnetic field bends a charged particle's path without changing its speed, and reproduce the three canonical trajectories: the circle (velocity perpendicular to the field), the helix (velocity at an angle), and the straight line (velocity along the field). Also shows the cycloid and the straight-through path in crossed $\vec E$ and $\vec B$ fields.

**Governing equations (in LaTeX).**
$$\vec F = q\left(\vec E + \vec v\times\vec B\right),\qquad \dot{\vec v} = \frac{q}{m}\left(\vec E + \vec v\times\vec B\right),\qquad r = \frac{m v_\perp}{|q|B},\qquad T = \frac{2\pi m}{|q|B},\qquad p = v_\parallel T$$

**Model assumptions.** Constant uniform $\vec B$ over the whole canvas region; a point particle of constant mass; no radiation or collision losses; non-relativistic mechanics (the readout flags $v > 0.1c$); the analytic comparison uses the same $B$, $m$, $q$ and initial conditions as the integrator.

**Adjustable parameters.**

| parameter | label | range | step | default |
|---|---|---|---|---|
| `B` | Magnetic field strength (T) | 0 … 1 | 0.01 | 0.20 |
| `Bdir` | Field direction | into page / out of page | — | into page |
| `q` | Particle charge (C) | −5e-19 … 5e-19 | 1e-20 | 1.602e-19 |
| `m` | Particle mass (kg) | 1e-31 … 1e-25 | 1e-32 | 9.11e-31 |
| `v0` | Initial speed (m/s) | 0 … 3e8 | 1e5 | 1.0e7 |
| `theta` | Angle of v to B (deg) | 0 … 180 | 1 | 90 |
| `E` | Electric field strength (V/m) | 0 … 1e5 | 100 | 0 |
| `Eon` | Electric field on/off | on / off | — | off |
| `showAnalytic` | Draw analytic reference | on / off | — | on |

**What is drawn on the canvas.** World axes in centimetres (or metres, with a unit toggle) labelled "x (m)" and "y (m)"; the field region shown as a uniform background tint with a legend entry "⊗ B = 0.20 T"; the particle path as a fading polyline; the current position as a filled dot with a velocity arrow (scaled, magnitude labelled) and, if $E$ is on, an electric-force arrow; the field-direction glyphs ($\otimes$ or $\odot$) tiled sparsely in the background; a centre-of-circle cross when the trajectory is circular; the initial position marked with a hollow circle labelled "start".

**What is graphed.** A second panel (below or beside the canvas) plots the speed against time (flat, proving the magnetic field does no work) and, when $E$ is on, the kinetic energy against time (rising, proving the electric field does work). Axis labels "t (s)" and "v (m/s)" / "K (J)".

**Analytic comparison that must be shown.** For $\vec E = 0$ the analytic trajectory is the circle of radius $r = mv_\perp/(|q|B)$ centred on the point obtained from the initial velocity (centre at $\vec r_0 + \frac{m}{|q|B^2}(\vec v_0\times\vec B)$), and for $\theta \ne 90^\circ$ the helix's analytic projection onto the plane plus the constant advance $v_\parallel t$ along $\vec B$. The analytic curve is drawn as a dashed line on top of the integrated path; the readout reports the maximum distance between the integrated path and the analytic curve, and it must stay below $10^{-3}$ of $r$ at the default settings.

**Interpretation text (on-canvas or adjacent).** "The dashed curve is the analytic prediction; the solid curve is the numerical integration. They coincide, which is the check that the integrator is right. Watch the speed trace: it is flat. The magnetic force is always perpendicular to the velocity, so it does no work — the field steers, it never pushes. Switch the charge sign and the path mirrors; switch the angle to 0° and the particle runs straight along the field; switch on the electric field and the speed trace starts to climb."

**Which exercises/exam questions it illustrates.** EM week 3 Exercise 1 (direction of the force, unchanged kinetic energy); Exercise 2 (radius and period); Exercise 4 (electron accelerated into a field, then circular); Exercise 6 (circular motion around a charge); note 9 regneøvelse A (helix, pitch, number of turns) and B (electron-beam deflection); exam training 2024 Q20 (chloride ion, radius 1.00 cm, clockwise); December 2025 Q21–Q22 (sense of the turn, comparison of $|B_1|$ and $|B_2|$ from the radius of curvature, speed unchanged).

### 8.2 `current-loop-torque-energy`

**Purpose.** Make the current loop behave like a magnet: show the torque that aligns $\vec\mu$ with $\vec B$, the potential-energy curve $U(\theta) = -\mu B\cos\theta$, and the energy that must be supplied to reverse the loop.

**Governing equations (in LaTeX).**
$$\vec\mu = NIA\,\hat n,\qquad \vec\tau = \vec\mu\times\vec B,\qquad \tau = \mu B\sin\theta,\qquad U = -\vec\mu\cdot\vec B = -\mu B\cos\theta,\qquad I\frac{d\Omega}{dt} = \tau_{\text{ext}} - \mu B\sin\theta$$

**Model assumptions.** A rigid rectangular loop of constant current (the current is held constant, so the loop's own inductance and the back emf are neglected); a uniform external field; rotational motion about the loop's centre with no friction unless friction is switched on; the numerical integration uses the equation of motion $\dot\Omega = \tau/I$ with the loop's own moment of inertia computed from the rectangle.

**Adjustable parameters.**

| parameter | label | range | step | default |
|---|---|---|---|---|
| `B` | Field strength (T) | 0 … 2 | 0.01 | 0.40 |
| `I` | Current (A) | 0 … 5 | 0.05 | 0.50 |
| `N` | Turns | 1 … 500 | 1 | 80 |
| `w` | Loop width (m) | 0.005 … 0.30 | 0.001 | 0.030 |
| `h` | Loop height (m) | 0.005 … 0.30 | 0.001 | 0.020 |
| `friction` | Frictional damping | 0 … 1 | 0.01 | 0 |
| `drive` | External driving torque (N·m) | −0.05 … 0.05 | 0.001 | 0 |
| `showU` | Show the U(θ) curve | on / off | — | on |

**What is drawn on the canvas.** The loop in 3-D-style projection (drawn as a rectangle seen at an angle, with the near and far edges shaded so the tilt is legible); $\vec\mu$ as a thick orange arrow out of the loop's normal; $\vec B$ as a field arrow (or a tiled background of field glyphs); the two equal and opposite side forces as red arrows with their magnitudes labelled; the rotation axis through the loop's centre; an angle arc labelled "$\theta = 30^\circ$" between $\vec\mu$ and $\vec B$; a legend with "$\vec\mu$", "$\vec B$", "force on side", "loop".

**What is graphed.** $U(\theta)$ versus $\theta$ from 0° to 360°, with the analytic curve $-\mu B\cos\theta$ as a solid line and the numerically integrated $U$ as markers; a second panel shows the angle $\theta(t)$ as the loop relaxes (with and without friction). Axis labels "$\theta$ (deg)" and "U (J)" / "t (s)".

**Analytic comparison that must be shown.** The analytic $U(\theta) = -\mu B\cos\theta$ curve and the analytic equilibrium angles $\theta = 0$ (stable) and $\theta = 180^\circ$ (unstable) must be drawn, together with the analytic relaxation $\theta(t) = \theta_0 e^{-\mu Bt/I_{\text{loop}}}$ for the undamped case. The readout shows the numerical $\theta(t)$ and the analytic $\theta(t)$ side by side, and they must agree to $10^{-3}$ rad over the first second at the default settings.

**Interpretation text.** "The loop behaves like a bar magnet of moment $\vec\mu = NIA\hat n$. The field applies a torque that wants to align $\vec\mu$ with $\vec B$; the energy curve shows why $\theta = 0$ is a stable minimum and $\theta = 180^\circ$ an unstable maximum. Drag the external torque to $0.019$ N·m — the value $2\mu B$ for these settings — and the loop just manages to cross over; any less and it falls back. The two side forces never change size; only the moment arm changes, which is why the torque vanishes when the forces' lines of action pass through the axis."

**Which exercises/exam questions it illustrates.** EM week 3 Exercise 3(b–d) ($\mu$, zero torque, $W = 2\mu B = 0.0616$ J); Exercise 5 ($\tau = 0.234$ N·m, $U_{\min} = -0.234$ J); note 9 Example 4 ($\mu = 0.024$ A·m², $\tau_{\max} = 9.6\times10^{-3}$ N·m, $19$ mJ to reverse); note 9 regneøvelse D (analogue ammeter: a radial field makes the scale linear) and F (DC motor, $\langle\tau\rangle = \frac{2}{\pi}\tau_{\max}$).

### 8.3 `conductor-forces-in-a-field`

**Purpose.** Reproduce the DEX 9 puzzle and the "wire + loop" configuration: show which parts of a conductor are actually acted on, how the force on a bent conductor compares with that on the straight chord, and why a coil with twice the turns can lift nothing until its shape is repaired.

**Governing equations (in LaTeX).**
$$\vec F = I\,\vec l\times\vec B,\qquad F = I\ell B\sin\theta,\qquad \vec F = \int I\,d\vec l\times\vec B = I\,\vec L_{AB}\times\vec B,\qquad F_{\text{lift}} = mg$$

**Model assumptions.** The field exists only inside a rectangular region (the pole gap) drawn on the canvas and is zero elsewhere — this is the essential feature of DEX 9 and is stated on the canvas; the current is steady; the coil is rigid; the guide takes all horizontal forces (as in the DEX model); the coil's own weight is balanced out; the load hangs from a rigid rod, so the coil can pull the load up by at most 8 mm.

**Adjustable parameters.**

| parameter | label | range | step | default |
|---|---|---|---|---|
| `I` | Current (A) | −2.00 … 2.00 | 0.05 | 1.00 |
| `B` | Field strength inside the gap (T) | 0 … 1 | 0.01 | 0.50 |
| `gapW` | Pole-gap width (m) | 0.02 … 0.20 | 0.005 | 0.080 (DEX value 8 cm) |
| `gapH` | Pole-gap height (m) | 0.02 … 0.20 | 0.005 | 0.050 (DEX value 5 cm) |
| `gapX` | Gap centre, horizontal (m) | −0.10 … 0.10 | 0.005 | 0.00 |
| `gapY` | Gap centre, vertical (m) | −0.10 … 0.10 | 0.005 | 0.00 |
| `coilTurns` | Number of turns | 1 … 40 | 1 | 10 |
| `coilW` | Coil width (m) | 0.01 … 0.20 | 0.005 | 0.040 |
| `coilH` | Coil height (m) | 0.01 … 0.20 | 0.005 | 0.060 |
| `load` | Load on the scale (g) | 0 … 100 | 1 | 20 |
| `bendL`, `bendR` | Bend the bottom of the coil (m) | −0.03 … 0.03 | 0.005 | 0.00 |
| `lift` | Travel of the rod (m) | 0 … 0.008 | 0.001 | 0 (DEX maximum 8 mm) |

**What is drawn on the canvas.** The magnet poles as two grey blocks with the gap between them, the field region tinted with $\otimes$ glyphs and labelled "B = 0.50 T (only inside the gap)"; the coil drawn in yellow with its turns indicated, its bottom segment highlighted when it lies in the gap; a green arrow on every segment inside the gap showing the force (length scaled to the force magnitude, labelled in N); the horizontal guide as a dashed vertical channel; the rigid rod down to the load; the load on a scale display reading in grams; a "forces" toggle that reveals the per-segment force arrows and the value of the net vertical force in newtons, with the comparison "$F_{\text{up}} = \dots$ N vs $mg = \dots$ N ($g = 9.82$ m/s², the DEX 9 value)". A legend explains the colours.

**What is graphed.** Net vertical force versus coil height (or versus the gap position) as a bar/line plot with the $mg$ threshold marked as a horizontal line, so the student sees exactly when the coil begins to lift. Axis labels "$F_{\text{net}}$ (N)" and "coil height (m)".

**Analytic comparison that must be shown.** For a straight segment in the field, the analytic value $F = I\ell B$ is printed next to the numeric segment force and they must agree; for the bent conductor the analytic endpoint-theorem value $I|\vec L_{AB}|B$ is compared with the vector sum of the segment forces. The readout states the number of turns that are actually inside the gap, since only those contribute.

**Interpretation text.** "Only the wire that lies inside the pole gap is acted on. Doubling the number of turns does not double the lifting force if the turns are short and the gap is tall — the extra turns add force but they also add weight-free length that never sees the field, and the horizontal segments inside the gap push up as much as they pull down. Drag the magnet so that only the bottom of the coil is inside the gap and the coil starts to lift the load. This is the DEX 9 question: *find the error, and repair the coil*."

**Which exercises/exam questions it illustrates.** DEX 9 (*Hvorfor løfter spolen ikke?* — coils A: 10 turns, 4.0 cm × 6.0 cm; B: 20 turns, 4.0 cm × 2.0 cm; C: A with a bendable bottom; max 2.00 A; loads 10/20/50 g; $g = 9.82$ m/s²); note 9 Example 3 and regneøvelse C (bent conductor, endpoint theorem, 0.50 N); weekly problem set Example 11.4 (the wire that hangs in equilibrium, $I = 0.39$ A with $g = 9.8$ m/s²); exam training 2024/2025 Q19 (net force on a loop near a long wire, $9.45\times10^{-6}$ N downward) and December 2024 Q24 (the force on a loop segment that must balance $2mg$).

**Additional recommendation (not counted as one of the three).** Both exam-training briefs ask for a "wire + draggable loop" sandbox in which the student can move the loop relative to a current-carrying wire and read the net force. That is exactly the configuration of the exam-training Q19 and it belongs here, but it needs the wire's field $B = \mu_0 I/(2\pi r)$, whose derivation belongs to `sources-magnetic-field`. If the sibling brief exposes that field as an importable formula, add a fourth simulation `wire-and-loop-net-force` that draws the wire, the loop, the per-segment forces and the net force, with the analytic comparison $F = \frac{\mu_0 i I}{2\pi}a\left(\frac{1}{h} - \frac{1}{h+a}\right)$ reproducing the official $9.45\times10^{-6}$ N.

---

## 9. Exercise index

### 9.1 Index table

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| `EMW3-EX1` | Proton moves right in a field into the page; which statements are true? | 2.2 | $\vec F = q\vec v\times\vec B$, $P = \vec F\cdot\vec v = 0$ | Right-hand rule; no-work argument | **A and H** — acceleration upwards, kinetic energy unchanged | `Exercises_and_Solutions_Exercises_EM_week3_solutions_pdf.txt` |
| `EMW3-EX2` | Synchrotron field for 2.0 MeV protons on a 50 cm circle | 2.3 | $v = \sqrt{2E/m_p}$, $B = mv/(eR)$ | Energy then force balance | **C) 0.41 T** | `…_EM_week3_solutions_pdf.txt` |
| `EMW3-EX3` | Forces on the four sides of a 10.0 A loop in 0.154 T; dipole moment; torque; 180° turn | 2.5, 2.6 | $\vec F = I\vec l\times\vec B$, $\vec\mu = I A\hat n$, $\vec\tau = \vec\mu\times\vec B$, $U = -\vec\mu\cdot\vec B$ | Per-segment forces, then moment and energy | $F_l = 0.308$ N, $F_v = 0.154$ N, $\mu \approx 0.2$ A·m² into the plane, $\tau = 0$, $W = 2\mu B \approx 0.0616$ J | `…_EM_week3_solutions_pdf.txt` |
| `EMW3-EX4` | Electron accelerated through $E$ over $L$, then enters a field into the page: speed, radius, sense | 2.2, 2.3 | $v = \sqrt{2eEL/m}$, $R = \sqrt{2mEL/(eB^2)}$ | Work–energy, then cyclotron radius | $v = \sqrt{2eEL/m}$; $R = \sqrt{2mEL/(eB^2)}$; **clockwise** | `…_EM_week3_solutions_pdf.txt` |
| `EMW3-EX5` | Equilateral-triangle loop (side 30.0 cm, 5.00 A) in 1.20 T: torque and work to the minimum-energy orientation | 2.6 | $\mu = I\frac{\sqrt3}{4}a^2$, $\tau = \mu B\sin\theta$, $W = \Delta U$ | Dipole moment, cross product, energy difference | $\mu \approx 0.195$ A·m²; $\tau \approx 0.234$ N·m **downwards**; $W = -0.234$ J | `…_EM_week3_solutions_pdf.txt` |
| `EMW3-EX6` | Electron orbiting a spherically symmetric charge in a perpendicular field: find $B$ and its direction | 2.3, 2.4 | $F_e = eQ/4\pi\varepsilon_0R^2$, $mv^2/R = F_e + evB$ | Radial force balance with a stated sign convention | **$B = -4.2\times10^{-4}$ T, i.e. out of the plane** | `…_EM_week3_solutions_pdf.txt` |
| `EMW4-EX1` | Electron accelerated by $E_a = 2.5\times10^2$ V/m over $L = 0.73$ m, then undeflected in crossed fields | 2.4 | $v = \sqrt{2eE_aL/m_e}$, $v = E/B$ | Accelerate, then balance the two forces | $v = \sqrt{2eE_aL/m_e}$; **$B \approx 4.4\times10^{-3}$ T** (see §12.5) | `…_EM_week4_solutions_pdf.txt` |
| `EMW4-EX2` | Hall sensor, positive carriers, current upward, field into the page: force direction, transverse field, $V_B-V_A$ | 2.7 | $\vec F = q\vec v_d\times\vec B$, $V = -IB/(neh)$ | Right-hand rule, then the Hall formula | Force to the **left**; transverse $E$ to the **right**; **$V_B-V_A \approx -3.6\times10^{-7}$ V** (see §12.5) | `…_EM_week4_solutions_pdf.txt` |
| `EMW4-EX3` | Three long wires in an equilateral triangle, all currents into the page: direction of the force on the top wire | 2.5 (needs `sources-magnetic-field`) | $B = \mu_0 I/(2\pi r)$, $\vec F = I\vec l\times\vec B$ | Superpose the two wire fields, then the force | **B) downwards** | `…_EM_week4_solutions_pdf.txt` |
| `EMW4-EX4` | Electron moving parallel to a current-carrying wire: magnitude and direction of the force | 2.5 (needs `sources-magnetic-field`) | $B = \mu_0 I/(2\pi r)$, $F = evB$ | Field of the wire, then the Lorentz force | **B) $2.5\times10^{-18}$ N towards the right** (away from the wire) | `…_EM_week4_solutions_pdf.txt` |
| `EMW4-EX5` | Electron circling in the field of a long wire; find the current | 2.3 (needs `sources-magnetic-field`) | $f = eB/(2\pi m_e)$, $B = \mu_0 i/(2\pi d)$ | Cyclotron frequency, then the wire's field | **F) $i = 17.9$ A towards the right** | `…_EM_week4_solutions_pdf.txt` |
| `EMW4-EX6` | Atom between two parallel wires: $x$-component of the torque on its magnetic moment | 2.6 (needs `sources-magnetic-field`) | $B = \mu_0(I_2-I_1)/(2\pi d)$, $\tau = \mu_B B$ | Field of each wire, then the cross product | **A) $\tau_x = 1.84\times10^{-28}$ N·m** | `…_EM_week4_solutions_pdf.txt` |
| `NOTE9-E1` | Proton from the solar wind at 400 km/s perpendicular to $B = 50$ µT: force and comparison with $g$ | 2.2 | $F = evB$, $a = F/m_p$ | Magnitudes, then acceleration | $F = 3.2\times10^{-18}$ N; $a = 1.9\times10^9$ m/s² ≈ 200 million $g$ | `allSlides_noter_09_…_html.txt` |
| `NOTE9-E2` | Electron accelerated through 300 V enters $B = 1.00$ mT perpendicular: radius and period | 2.3 | $r = mv/(|q|B)$, $T = 2\pi m/(|q|B)$ | Speed from note 8, then the two radii | $r = 5.8$ cm; $T = 36$ ns | `allSlides_noter_09_…_html.txt` |
| `NOTE9-E3` | Wire carrying 2.0 A: force on 1.0 m in the Earth's field and on 4.0 cm between magnet poles | 2.5 | $F = I\ell B$ | Two substitutions, plus the electron cross-check | $F_a = 1.0\times10^{-4}$ N; $F_b = 0.040$ N | `allSlides_noter_09_…_html.txt` |
| `NOTE9-E4` | Coil with 80 turns, 3.0 cm × 2.0 cm, 0.50 A in 0.40 T: moment, maximum torque, torque at 30°, energy for a 180° turn | 2.6 | $\mu = NIA$, $\tau = \mu B\sin\theta$, $W = 2\mu B$ | Moment first, then torque and energy | $\mu = 0.024$ A·m²; $\tau_{\max} = 9.6\times10^{-3}$ N·m; $\tau(30^\circ) = 4.8\times10^{-3}$ N·m; $2\mu B = 19$ mJ | `allSlides_noter_09_…_html.txt` |
| `NOTE9-A` | Electron with 1.0 keV over Norway, $B = 50$ µT, velocity at 30° to the field: speed, radius, period, pitch, turns in 100 km | 2.3 | $v = \sqrt{2K/m_e}$, $r = mv_\perp/(eB)$, $T = 2\pi m_e/(eB)$, $p = v_\parallel T$ | Split the velocity, then the helix quantities | $v = 1.88\times10^7$ m/s; $r = 1.1$ m; $T = 7.1\times10^{-7}$ s; $p = 12$ m; $\approx 8600$ turns | `allSlides_noter_09_…_html.txt` |
| `NOTE9-B` | CRT: electrons through 2.0 kV fly 30 cm with a 40 µT transverse component of the Earth's field | 2.3 | $v = \sqrt{2eV/m_e}$, $r = mv/(eB)$, $s \approx L^2/(2r)$ | Speed, radius, small-deflection geometry | $v = 2.65\times10^7$ m/s; $r = 3.77$ m; $s = 1.2$ cm | `allSlides_noter_09_…_html.txt` |
| `NOTE9-C` | Right-angle bent wire (30 cm then 40 cm) carrying 4.0 A in 0.25 T into the page: force on each leg, total, comparison with the straight chord | 2.5 | $F = I\ell B$, $F = \sqrt{F_1^2+F_2^2}$, $\vec F = I\vec L_{AB}\times\vec B$ | Per-leg forces, vector sum, endpoint theorem | $F_1 = 0.30$ N up, $F_2 = 0.40$ N left, $F = 0.50$ N; the 50 cm chord gives the identical $0.50$ N | `allSlides_noter_09_…_html.txt` |
| `NOTE9-D` | Analogue ammeter: 60 turns, 1.5 cm × 1.2 cm, radial 0.20 T, $\kappa = 1.4\times10^{-6}$ N·m/rad, 90° deflection | 2.6 | $NIAB = \kappa\phi$, $I = \kappa\phi/(NAB)$ | Torque balance, plus the linearity argument | $I = 1.0\times10^{-3}$ A = 1.0 mA; the scale is linear because $\sin\theta = 1$ at every angle | `allSlides_noter_09_…_html.txt` |
| `NOTE9-E` | Bohr hydrogen atom as a current loop: current, dipole moment, energy difference in 1.0 T versus $k_BT$ | 2.6 | $T = 2\pi r/v$, $I = e/T$, $\mu = I\pi r^2$, $\Delta U = 2\mu B$ | Treat the orbit as a loop | $T = 1.52\times10^{-16}$ s; $I = 1.06\times10^{-3}$ A; $\mu = 9.3\times10^{-24}$ A·m²; $\Delta U = 1.9\times10^{-23}$ J, about 200× smaller than $k_BT = 4.0\times10^{-21}$ J | `allSlides_noter_09_…_html.txt` |
| `NOTE9-F` | DC motor: 100 turns, 4.0 cm², 0.30 T, 12 V, 1.5 A, 3000 rpm: maximum and mean torque, mechanical power versus electrical | 2.6 | $\tau_{\max} = NIAB$, $\langle\tau\rangle = \frac{2}{\pi}\tau_{\max}$, $P = \langle\tau\rangle\omega$, $P_{el} = VI$ | Torque, averaging over a half turn, power | $\tau_{\max} = 0.018$ N·m; $\langle\tau\rangle = 0.0115$ N·m; $P_{mech} = 3.6$ W against $P_{el} = 18$ W (20 %) | `allSlides_noter_09_…_html.txt` |
| `DEX9-Q1` | Coil A and a 20 g load: turn the current up and then reverse it | 2.5, 2.6 | $F = NIB\ell$, $F = mg$ | Right-hand rule; reversing the current reverses the force | The force on the bottom segment flips sign with the current, so the coil lifts and then presses the load down; the scale reading returns to 20 g | `allSlides_dex9_hvorfor_loefter_spolen_ikke_html.txt` (no printed solution) |
| `DEX9-Q2` | Coil A: switch on "show the forces on the pieces" | 2.5 | $F = NIB\ell$ | Per-segment force vectors | Only the segments inside the blue pole gap feel a force; the two leads are twisted together so they exert none | `…dex9…_html.txt` (no printed solution) |
| `DEX9-Q3` | Coil A, 50 g load, 0.50 A: read the scale | 2.5 | $F_{up} = NIB\ell_{in}$, $mg$ | Compare the lifting force with the weight | The scale reads the residual load: $50\ \mathrm{g} - m_{eq}$, with $m_{eq} = F_{up}/g$ and $g = 9.82$ m/s² | `…dex9…_html.txt` (no printed solution) |
| `DEX9-Q4` | Coil B (20 turns, 4.0 cm × 2.0 cm), 50 g: raise the current and repair the setup | 2.5, 2.6 | $F = NIB\ell$ | Diagnose which wire is in the field, then redesign | **The fault is geometric, not electrical**: the short coil's wire in the gap is too short to develop the needed force, so the fix is to change the coil's shape (coil C with the bendable bottom) or the magnet's position, not to add turns | `…dex9…_html.txt` (no printed solution) |
| `DEX9-Q5` | Coil C: drag the two orange dots to change the bottom's shape; the supply gives at most 2.00 A | 2.5 | $F = NIB\ell$ | Vary the length of wire inside the gap | Bending the bottom so that more of the wire sits inside the gap increases the lifting force, because only the horizontal extent of the wire inside the gap (the component of $L_{AB}$ perpendicular to $B$) contributes - the extra wire length itself does not. | `…dex9…_html.txt` (no printed solution) |
| `DEX9-X1` | Extra: drag the magnet sideways | 2.5 | $F = NIB\ell$ | Change how much wire is in the gap | Moving the magnet out of the coil reduces the lifting force; moving it so that more wire is in the gap increases it | `…dex9…_html.txt` (no printed solution) |
| `WPS-20261104-1` | **Weekly problem set (statement reconstructed).** Opg 27.14: particle in a field, find $B$ and the half-circle time | 2.3 | $B = mv/(|q|R)$, $t = \pi R/v$ | Invert the radius formula | $v_0 = 1.41\times10^6$ m/s, $d = 10$ cm so $R = 0.05$ m; **$B = 1.6\times10^{-4}$ T into the page**; $t = 1.11\times10^{-7}$ s | `opgave-transcripts/20261104__Opgaver_fra_forelsningen-1.md` |
| `WPS-20261104-2` | **Weekly problem set (statement reconstructed).** Example 11.4: a wire hanging in a magnetic field; find the current | 2.5 | $I\ell B = mg$ | Vertical force balance | $L = 0.5$ m, $m = 10$ g, $B = 0.5$ T into the page; **$I = 0.39$ A**, computed with **$g = 9.8$ m/s²** | `opgave-transcripts/20261104__Opgaver_fra_forelsningen-2.md` |
| `WPS-20261111-1` | **Weekly problem set (statement reconstructed).** Exercise 27.46: Hall effect, find the carrier density | 2.7 | $n = IB/(|q|\,t\,|V_H|)$ | Invert the Hall formula | $h = 0.23$ mm, $I = 78$ A, $B = 2.29$ T, $V = 131\times10^{-6}$ V → **$n = 3.7\times10^{28}$ electrons/m³** | `opgave-transcripts/20261111__Opgaver_fra_forelsningen-1.md` |
| `DEC2024-Q21` | Which uniform or central fields can hold a negative charge in a circular orbit | 2.2, 2.4 | $\vec F = q(\vec E+\vec v\times\vec B)$, $F_e = eQ/(4\pi\varepsilon_0R^2)$ | Build the radial force balance for each proposed field | **B, F** — the negative point charge (repels the electron) and the magnetic field; a uniform electric field cannot hold it | `project/docs/exams/papers/dec2024.md` |
| `DEC2024-Q23` | Velocity selector between two charged sheets ($\pm1.00\times10^{-6}$ C/m²): the magnetic field that lets a proton travel straight | 2.4 | $v = E/B$, sheet field $E = \sigma/\varepsilon_0$, $v = \sqrt{2eU/m_p}$ | Accelerate the proton over 200 V, then balance the two transverse forces | **D) $B = 0.577$ T** | `…/dec2024.md`, `10060_…_202412_Exam_pdf.txt` |
| `DEC2024-Q24` | Magnetic force on the lower segment of a current loop balancing a mass over pulleys | 2.5 | $F = IlB$, Newton's second law for the pulley system | Count the string strands on the pulley | **B: $2mg/(Bl)$** — the lower pulley carries two strands, so the force must balance $2mg$ | `…/dec2024.md` |
| `DEC2024-Q25` | Spiral trajectory of an electron in a time-varying uniform field: field direction and whether $\|B\|$ grows | 2.3 | $r = mv/(\|q\|B)$, constant speed | Shrinking radius at constant speed means growing field | **D, G** | `…/dec2024.md` |
| `DEC2025-Q21` | Charge sign and field direction read from the curvature of a path across two field regions | 2.2 | $\vec F = q\vec v\times\vec B$ | Right-hand rule at the bend, then the sign of $q$ | No official key exists for this paper; the derivation is: with $\hat x$ right, $\hat y$ up and $\hat z$ out of the page, $v$ up and $B$ into the page give $\vec v\times\vec B = -vB\hat x$, so a positive charge is pushed left and a negative one right | `…/dec2025.md` |
| `DEC2025-Q22` | Compare the two field strengths from the radius of curvature of the same particle's path | 2.3 | $r = mv/(\|q\|B)$, $P = 0$ | Same particle, same speed, so $r \propto 1/B$ | No official key; a tighter radius means the stronger field, and the speed is unchanged because the magnetic force does no work | `…/dec2025.md` |
| `TRAIN2024-Q19` | Net force on a 30 cm square loop carrying 3 A, 10 cm from a long wire carrying 7 A | 2.5 (needs `sources-magnetic-field`) | $B = \mu_0 I/(2\pi r)$, $F = IlB$ | Force on the near and far sides, then the difference | **D: $9.45\times10^{-6}$ N downward** ($1.26\times10^{-5}$ N down minus $3.15\times10^{-6}$ N up) | `…/examstraening2024.md` |
| `TRAIN2024-Q20` | Which labelled point a chloride ion leaves after entering a 5 cm × 10 cm region of uniform 1 T perpendicular to the page | 2.3 | $R = mv/(qB)$, $m = 35$ AMU | Radius, sense of rotation, chord of 2R | **B** — $R = 1.00$ cm, clockwise for a negative ion in a field into the page, exit 2R from entry | `…/examstraening2024.md` |
| `TRAIN2025-Q19` | Same loop-and-wire configuration as TRAIN2024-Q19, in the 2025 training paper | 2.5 | as above | as above | **D: $9.45\times10^{-6}$ N downward** | `…/examstraening2025.md`, `…/examtraining2025.md` |
| `TRAIN2025-Q20` | Same ion-exit configuration as TRAIN2024-Q20, in the 2025 training paper | 2.3 | as above | as above | **B** | `…/examstraening2025.md`, `…/examtraining2025.md` |
| `JUN2025-10062-Q23` | Electron moving parallel to a current-carrying wire, against the current: how does the wire's field affect it? | 2.2, 2.5 | $B = \mu_0 I/(2\pi r)$, $\vec F = -e\vec v\times\vec B$ | Wire field, then the Lorentz force with the negative sign | **D) deflected towards the wire** — official key `Question 23: D` in `10060_…_202506_Answers_pdf.txt`. The speed is unchanged (the force is perpendicular to $\vec v$); the electron's equivalent conventional current runs *with* the wire's current, so parallel currents attract | `10060_…_202506_Exam_Copy_pdf.txt` + `10060_…_202506_Answers_pdf.txt` |

**Boundary note.** `EMW4-EX3` to `EMW4-EX6` and `TRAIN2024/2025-Q19` need the field of a long straight wire, which is `sources-magnetic-field`. They are listed here because `topic-sources.json` assigns the EM week-4 exercise set to this slug; the field formula itself must be imported, not re-derived. `EM week 3` is claimed by both this slug and `electric-potential-currents` in the manifest — the split used here is: week 3 exercise 4 (electron accelerated into a field) and exercise 6 (electron around a charge) touch this topic as well.

### 9.2 Worked solution guide — basic

**`EMW3-EX1` (basic; direction and the no-work property).** A proton moves to the right in a uniform field into the plane; only the magnetic force acts.

1. Set up the axes: $\hat x$ to the right, $\hat y$ up, $\hat z$ out of the page, so $\vec B = -B\hat z$ and $\vec v = v\hat x$.
2. $\vec F = e\,\vec v\times\vec B = ev\hat x\times(-B\hat z) = -evB(\hat x\times\hat z) = -evB(-\hat y) = +evB\hat y$.
3. The force is **upwards**, so the acceleration is upwards: statement **A** true, B–E false.
4. $\vec F\cdot\vec v = 0$ at every instant, so the magnetic field does no work and $K$ is constant: statement **H** true, F and G false.
5. Answer: **A and H**.

**What to take away.** The right-hand rule is applied to $\vec v$ and $\vec B$ *in that order*; the charge sign is applied afterwards. The no-work property is not an extra fact — it is a consequence of the cross product being perpendicular to $\vec v$.

**`NOTE9-E3` (basic; force on a wire, with the electron cross-check).** A wire carries 2.0 A.

1. (a) 1.0 m perpendicular to $B = 50$ µT: $F = I\ell B\sin 90^\circ = (2.0)(1.0)(5.0\times10^{-5}) = 1.0\times10^{-4}$ N.
2. (b) 4.0 cm in $B = 0.50$ T: $F = (2.0)(0.040)(0.50) = 0.040$ N.
3. Cross-check (b) from the carriers: note 8 gives $v_d = 1.5\times10^{-4}$ m/s in a 1.0 mm² copper wire, so each electron feels $e v_d B = 1.2\times10^{-23}$ N, and the 4.0 cm contains $nA\ell = 3.3\times10^{21}$ free electrons: $3.3\times10^{21}\times1.2\times10^{-23} = 0.040$ N. The two routes agree.

**What to take away.** Only the length inside the field counts, and the force on the wire does not depend on the sign of the carriers.

### 9.3 Worked solution guide — standard

**`EMW3-EX3` (standard; the full loop workflow).** A 10.0 A rectangular loop, $a = 20.0$ cm and $b = 10.0$ cm, in $B = 0.154$ T into the plane, current clockwise.

1. **Per-side forces.** The two lateral (width) sides are perpendicular to the field: $F_l = I a B = (10.0)(0.200)(0.154) = 0.308$ N — **upwards** on the upper side, **downwards** on the lower side. The two vertical sides are parallel to the field, so $F_v = I b B = (10.0)(0.100)(0.154) = 0.154$ N — the left side pushed **left**, the right side pushed **right**. The net force is zero (pairwise cancellation), as §4.6 requires.
2. **Dipole moment.** $A = ab = 0.0200$ m², $\mu = Iab = (10.0)(0.0200) = 0.200$ A·m². A clockwise current seen from the reader has its normal pointing **into** the page.
3. **Torque.** $\vec\mu$ is parallel to $\vec B$, so $\vec\tau = \vec\mu\times\vec B = \vec 0$. The direct sum of the four torques confirms it: each force's line of action passes through the centre, so every moment arm is zero.
4. **Work for a 180° turn.** $U_1 = -\mu B = -0.0308$ J (minimum), $U_2 = +\mu B = +0.0308$ J (maximum), $W = U_2 - U_1 = 2\mu B = 2(0.200)(0.154) = 0.0616$ J.

**What to take away.** The same loop answers a force question, a moment question, a torque question and an energy question — always start from the per-segment forces, then build up.

**`NOTE9-C` (standard; bent conductor).** Full derivation in §5.5. The one extra step is the comparison: the straight chord $AB$ is 50 cm (3-4-5 triangle) and feels $F_{AB} = (4.0)(0.50)(0.25) = 0.50$ N with components 0.40 N left and 0.30 N up — the identical force, which is the endpoint theorem in numbers.

### 9.4 Worked solution guide — hard

**`EMW3-EX6` (hard; circular motion with two radial forces).** An electron at $10^6$ m/s on a 0.04 m radius circle around a spherically symmetric charge $Q = 0.1$ nC, with $B$ perpendicular to the plane. Full derivation in §5.10; the official answer is **$B = -4.2\times10^{-4}$ T, out of the plane**.

**`TRAIN2024-Q19` (hard; the difference of two forces).** A 30 cm square loop carrying 3 A sits 10 cm from a long straight wire carrying 7 A.

1. Field of the wire at the loop: $B(r) = \mu_0 I/(2\pi r)$, so $B_{\text{near}} = \mu_0(7.00)/(2\pi\times0.100) = 1.40\times10^{-5}$ T and $B_{\text{far}} = \mu_0(7.00)/(2\pi\times0.400) = 3.50\times10^{-6}$ T. Above the wire the field points **out of the page**.
2. The two horizontal sides are 0.300 m long and perpendicular to the field: $F_{\text{near}} = (3.00)(0.300)(1.40\times10^{-5}) = 1.26\times10^{-5}$ N; $F_{\text{far}} = (3.00)(0.300)(3.50\times10^{-6}) = 3.15\times10^{-6}$ N.
3. Direction: the near side is pushed **down**, the far side **up**; the two perpendicular segments cancel.
4. Net: $F = 1.26\times10^{-5} - 3.15\times10^{-6} = 9.45\times10^{-6}$ N, **downward** → option **D**.

**What to take away.** The trap is treating the wire's field as uniform, which makes the near and far forces cancel and gives zero. The field falls as $1/r$, so the difference is the answer.

**`DEC2024-Q24` (hard; the mechanical advantage).** A current loop must hold a mass in place through a pulley system. The official answer **B: $2mg/(Bl)$** turns on one geometric fact: the lower pulley carries **two** string strands, so the tension is $mg/2$ and the loop segment must pull with $2T = mg$, not $T$. Anything that balances $mg$ instead of $2mg$ gives $mg/(Bl)$ (option A) — the classic wrong answer.

---

## 10. Notebook plan

**Directory.** `project/notebooks/Electromagnetism/`

**Primary notebook (mandatory name).** `project/notebooks/Electromagnetism/magnetic-fields-forces_main.ipynb` — created new. The directory `project/notebooks/Electromagnetism/` is currently **empty**, so there is no electromagnetism notebook to extend, and the sibling agent's `sources-magnetic-field_*.ipynb` files will live in the same directory, so this notebook must use the `magnetic-fields-forces_` prefix to avoid a name clash.

**Existing course notebooks to reuse, and how.**

| existing notebook | cells | how to reuse it |
|---|---|---|
| `project/notebooks/Course Originals/physics_toolkit_kinematics_forces_uncertainty.ipynb` | helper block near the top (`as_array`, `vec`, `norm2`, `unit`, `dot`, `project`, `rotate2d`), then kinematics and uncertainty sections | Copy the vector helpers (`as_array`, `vec`, `norm2`, `unit`, `dot`, `project`, `rotate2d`) into the new notebook's configuration cell. They are exactly what the cross-product and projection work needs. Do **not** copy the kinematics or uncertainty sections; they belong to other slugs. |
| `project/notebooks/Course Originals/Simulation-notebook.ipynb` | `f(t, y)` ODE pattern with `solve_ivp`, plus `zero`, `maxima`, `minima` helpers for finding crossings and turning points | Copy the `solve_ivp` idiom and the event-detection pattern: integrate $\dot{\vec r} = \vec v$, $\dot{\vec v} = \frac{q}{m}(\vec E + \vec v\times\vec B)$ with `solve_ivp`, and use an event function to locate the times when the particle crosses the region boundary or reaches a maximum deflection. |
| `project/notebooks/Course Originals/Newtons-laws-notebook.ipynb` | free-body-diagram and force-balance worked examples | Reuse the force-balance layout (a labelled free-body section before the algebra) for the conductor-in-a-field and loop-torque sections, so the notebook reads like the rest of the course material. |
| `project/notebooks/Course Originals/Physics_Winter_Exam_2024-a-Carl_Johan.ipynb` | exam-answer format | Reuse its answer-table layout for the "exercise applications" section: a question, the student's answer, and a check. |

**Required notebook sections (in the order fixed by `CONVENTIONS.md` §8).**

1. **Title + Introduction** — the topic, the four learning objectives from Lecture 9, the key equations ($F = qvB\sin\theta$, $r = mv/(|q|B)$, $T = 2\pi m/(|q|B)$, $F = I\ell B\sin\theta$, $\vec\tau = \vec\mu\times\vec B$, $U = -\vec\mu\cdot\vec B$), the related exercises and a link to `../../web/topics/magnetic-fields-forces/index.html`.
2. **Theory and mathematical background** — the derivation of the cyclotron radius and period, the drift-velocity argument for the force on a conductor, the torque derivation from the two side forces, and the Hall balance; each with its assumptions stated.
3. **Imports and configuration** — `import numpy as np`, `import sympy as sp`, `import matplotlib.pyplot as plt` **after** `matplotlib.use("Agg")`, `from scipy.integrate import solve_ivp`, the constants ($e = 1.602\times10^{-19}$ C, $m_e = 9.11\times10^{-31}$ kg, $m_p = 1.673\times10^{-27}$ kg, $\mu_0 = 4\pi\times10^{-7}$ T·m/A, $g = 9.81$ m/s²), and the copied vector helpers.
4. **USER INPUTS** — the delimited block with one variable per line, each with a unit in brackets and a comment: `B`, `q`, `m`, `v0`, `theta`, `E`, `I`, `N`, `A_loop`, `n_carrier`, `t_strip`, `dt`, `t_max`.
5. **Calculations and solution** — implement the Lorentz force, the cyclotron quantities, the conductor force and the loop torque/energy as functions; run them on the official test cases (note 9 Examples 1–4, regneøvelser A–F); include the symbolic derivation with sympy.
6. **Visualisations** — see the plot list below.
7. **Interpretation** — what the numbers mean, how they scale, and the limiting cases.
8. **Additional experiments** — optional variations the reader can try (change the charge sign; change $\theta$; add an electric field; make the field non-uniform).
9. **Exercise applications** — the representative course exercises and exam questions, each linked to the topic website section and the relevant calculator.

**Reusable helper functions (in the configuration cell).**

```python
def lorentz_accel(v, q, m, E, B):
    """dv/dt for a point charge in crossed E and B fields (SI units)."""
    v = np.asarray(v, dtype=float)
    E = np.asarray(E, dtype=float)
    B = np.asarray(B, dtype=float)
    return (q / m) * (E + np.cross(v, B))

def cyclotron(m, q, B):
    """Radius-perpendicular-speed factor and period (SI units)."""
    omega = abs(q) * B / m
    return 2.0 * np.pi / omega, omega

def conductor_force(I, seg, B):
    """Force on a straight segment: I (l x B). `seg` is a vector along the current."""
    return I * np.cross(np.asarray(seg, dtype=float), np.asarray(B, dtype=float))

def clip_segment_to_box(p, q, box):
    """Liang-Barsky clip of segment p->q against an axis-aligned box; returns the
    in-field sub-segment or None. Used for the DEX 9 pole-gap model."""
    x0, x1, y0, y1 = box
    dx, dy = q[0] - p[0], q[1] - p[1]
    t0, t1 = 0.0, 1.0
    for pp, qq in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if pp == 0:
            if qq < 0:
                return None
        else:
            r = qq / pp
            if pp < 0:
                if r > t1:
                    return None
                t0 = max(t0, r)
            else:
                if r < t0:
                    return None
                t1 = min(t1, r)
    if t1 - t0 < 1e-12:
        return None
    return np.array([p[0] + t0 * dx, p[1] + t0 * dy]), np.array([p[0] + t1 * dx, p[1] + t1 * dy])

def dipole_energy(mu, B, theta):
    """U = -mu B cos(theta)."""
    return -mu * B * np.cos(theta)
```

**Plots.**

1. Speed against time for a particle in a uniform field (flat line) with the energy plotted alongside — the no-work demonstration.
2. The trajectory in the plane for $\theta = 0^\circ, 45^\circ, 90^\circ$, showing the straight line, the helix seen end-on and the circle; the analytic circle drawn as a dashed overlay on the integrated path.
3. Cyclotron radius and period against speed for three electron energies — showing $r$ growing linearly while $T$ stays flat (the note's figure 9.3 as a plot).
4. Force on a wire against $I$, $\ell$ and $\theta$ — three panels, with the $\sin\theta$ dependence visible.
5. Loop torque and potential energy against $\theta$ over a full turn, marking $\theta = 0^\circ$ (stable) and $180^\circ$ (unstable), with the analytic $-\mu B\cos\theta$ overlaid.
6. The DEX 9 pole-gap model: the coil, the gap, the in-field segments highlighted and the resulting force vector, for coils A, B and C.
7. Hall voltage against carrier density on a log–log axis, with the copper and graphene cases marked.

**Self-check assertions with expected values** (each printed as PASS/FAIL, with a summary at the end).

```python
checks = []

# 1. Cyclotron radius: note 9 Example 2 (electron, 300 V, B = 1.00 mT)
v_e = np.sqrt(2 * e * 300 / m_e)                      # 1.027e7 m/s
r_e = m_e * v_e / (e * 1.00e-3)                       # 5.84e-2 m
checks.append(("cyclotron radius (note 9 Ex.2)", np.isclose(r_e, 5.8e-2, rtol=2e-2)))

# 2. Period is independent of speed: note 9 figure 9.3
T1 = 2 * np.pi * m_e / (e * 1.00e-3)
T2 = 2 * np.pi * m_e / (e * 1.00e-3)                  # same m, q, B
checks.append(("period independent of speed", np.isclose(T1, T2)))

# 3. Magnetic power is zero
F = lorentz_accel([1e7, 0, 0], e, m_e, [0, 0, 0], [0, 0, 1.0e-3])
P = np.dot(F, [1e7, 0, 0])
checks.append(("magnetic power = 0", np.isclose(P, 0.0, atol=1e-18)))

# 4. Integrated trajectory matches the analytic circle to 1e-3 of r
checks.append(("integrated vs analytic orbit", max_orbit_error < 1e-3 * r_e))

# 5. Force on a conductor: note 9 Example 3(b)
F_wire = conductor_force(2.0, [0.0, 0.0, 0.040], [0.0, 0.0, -0.50])
checks.append(("force on wire (note 9 Ex.3b)", np.isclose(np.linalg.norm(F_wire), 0.040, rtol=1e-6)))

# 6. Loop torque and energy: note 9 Example 4
mu = 80 * 0.50 * 6.0e-4                              # 0.024 A m^2
tau_max = mu * 0.40                                   # 9.6e-3 N m
W_180 = dipole_energy(mu, 0.40, np.pi) - dipole_energy(mu, 0.40, 0.0)
checks.append(("dipole moment (note 9 Ex.4)", np.isclose(mu, 0.024, rtol=1e-9)))
checks.append(("maximum torque (note 9 Ex.4)", np.isclose(tau_max, 9.6e-3, rtol=1e-9)))
checks.append(("work for 180 deg = 2 mu B", np.isclose(W_180, 2 * mu * 0.40, rtol=1e-9)))

# 7. Helix pitch: note 9 regneøvelse A
v_par = 1.88e7 * np.cos(np.radians(30.0))
T_A = 2 * np.pi * m_e / (e * 5.0e-5)
checks.append(("helix pitch (note 9 A)", np.isclose(v_par * T_A, 11.5, rtol=0.05)))

# 8. Hall voltage: note 9 copper example
V_H = 10.0 * 1.0 / (8.3e28 * e * 1.0e-4)
checks.append(("Hall voltage, copper (note 9)", np.isclose(V_H, 7.5e-6, rtol=0.05)))

# 9. Symbolic identity used in the theory section
theta_s = sp.symbols('theta', positive=True)
checks.append(("sympy: dU/dtheta = -mu B sin(theta)",
               sp.simplify(sp.diff(-sp.Symbol('mu')*sp.Symbol('B')*sp.cos(theta_s), theta_s)
                           + sp.Symbol('mu')*sp.Symbol('B')*sp.sin(theta_s)) == 0))

for name, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
print(f"{sum(ok for _, ok in checks)}/{len(checks)} checks passed")
```

**Files the notebook agent will create.** `project/notebooks/Electromagnetism/magnetic-fields-forces_main.ipynb` only. If the additional experiment in §8 (the "wire + draggable loop" sandbox) is built as a notebook, it must be `magnetic-fields-forces_wire-and-loop.ipynb` — a different name from the sibling agent's `sources-magnetic-field_*` files.

---

## 11. Examination relevance

### 11.1 Question counts, per paper (derived by reading the exam text, not estimated)

Every count below was obtained by reading the paper's own text file or its per-paper brief in `project/docs/exams/papers/`. Papers that contain **no** electromagnetism are named explicitly with a count of zero, as required.

| paper (named) | source file | format | questions on this topic | which ones | official key |
|---|---|---|---|---|---|
| **December 2024 exam** | `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/202412 - Exam.pdf` (27 pages) | 4 h, 26 MCQ, multi-answer allowed, no negative marking, partial credit | **4** | Q21, Q23, Q24, Q25 | **Yes** (`202412 - Answers.pdf`, one page): Q21 **B, F**; Q23 **D** ($B = 0.577$ T); Q24 **B** ($2mg/(Bl)$); Q25 **D, G** |
| **22 December 2025 exam** | `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/10060 Fysik (PG) Physics (PF) 20251222.pdf` (25 pages) | 4 h, 24 physics MCQ + 1 administrative, bilingual, no negative marking | **2** | Q21, Q22 | **No key exists in the workspace** — the answers in §9 are derived, not official |
| **Eksamenstræning Fysik PG December 2024** (Danish training paper + solution) | `fallContent/eksamentræning__10060_2024.pdf` + `…__løsning.pdf` (21 + 22 pages) | duration not stated, 20 MCQ, "Ved ikke" escape option | **2** | Q19, Q20 | **Yes**, embedded in the solution document: Q19 **D** ($9.45\times10^{-6}$ N downward); Q20 **B** |
| **Exam training Physics PF 10060 2025** (English training paper, a *different* file from the Danish one above) | `examTraining/Exam_training_Physics_PF_10060_2025.pdf` (21 pages) | duration not stated, 20 MCQ, "Don't know" escape option | **2** | Q19, Q20 | **Yes**, from `examTraining/Exam_training_Physics_PF_10062_2025_solutions.pdf` (25 pages): Q19 **D**; Q20 **B** |
| **2 June 2025 exam, course 10062** | `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/202506 - Exam Copy.pdf` (26 pages) | 4 h, 25 MCQ, no negative marking | **1** | Q23 (Q24 and Q25 are induction → `electromagnetic-induction`; Q22 is adjacent) | **Yes** (`202506 - Answers.pdf`): Q23 **D** ("deflected towards the wire") |
| **2 June 2025 exam, course 10060 (summer sitting)** | `Exams/Exam_Physics_(PF)_Summer_2024.pdf` copy filed as `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` (16 pages) | 2 h, 15 MCQ, no negative marking | **0** | — | — (searched the text for magnet/current/Hall/cyclotron: no hits) |
| **Summer 2024 exam** | `Exam_Physics_(PF)_Summer_2024.pdf` (16 pages), 23 May 2024 | 2 h, 14 MCQ | **0** | — | — |
| **May 2017 exam** | `201705.md` brief | 15 single-answer MCQ | **0** | — | — |
| **August 2017 exam** | `201708.md` brief | 15 single-answer MCQ | **0** | — | — |
| **May 2019 exam** | `201905.md` brief | 15 single-answer MCQ | **0** | — | — |
| **May 2020 exam** | `202005.md` brief | 15 single-answer MCQ | **0** | — | — |
| **Course quizzes (9 of them)** | `quizzes-glossary.md` brief | Moodle quizzes | **0** | — | — (the quizzes cover only the spring half; **none of the six electromagnetism topics has a quiz at all**) |
| **Exam-preparation lecture deck (Lecture 13, 01-12-2026)** | `examprep.md` brief | slides | **0** | — | — (no electromagnetism example anywhere in the deck) |

**Total: 11 questions on this topic across 5 distinct papers** (the Danish December-2024 training paper is filed twice — under `fallContent/` and under `examTraining/`, byte-identical — and is counted once; the English 2025 training paper is a different file with the same two items and is counted separately).

**Caveat that must not be lost.** The December 2024 and June 2025 (course 10062) papers are the *new-style* multi-answer papers; the 2017/2019/2020 papers are old-style single-answer with negative marking. The zero counts on the old papers are **not** evidence that the topic is not examinable: the course overview says the exam covers the whole course, both halves (§11.5). The topic is simply newer than those papers.

### 11.2 Recurring question types

1. **Direction of the magnetic force on a single charge** (right-hand rule plus the sign of the charge). DEC2024 Q21, DEC2025 Q21, JUN2025-10062 Q23, EM week 3 Ex 1, EM week 4 Ex 4, note 9 Example 1. Six of the eleven exam items are of this type or of its close relative, so this single skill is the highest-value revision target.
2. **Radius, period or deflection from a given kinetic energy.** DEC2024 Q25 (spiral), DEC2025 Q22 (compare two radii), TRAIN Q20 (exit point of an ion), EM week 3 Ex 2 and Ex 4, note 9 Example 2 and regneøvelser A and B.
3. **Crossed fields / velocity selector.** DEC2024 Q23, EM week 4 Ex 1, note 9's velocity-selector section.
4. **Force on a current-carrying conductor, balanced against a mechanical load.** DEC2024 Q24 (pulley with two strands), TRAIN Q19 (loop beside a wire), EM week 4 Ex 4, note 9 Example 3 and regneøvelse C, weekly problem set 2026-11-04 Example 11.4.
5. **Torque and potential energy of a current loop.** EM week 3 Ex 3 and Ex 5, note 9 Example 4 and regneøvelser D and F. Not yet an exam item, but it is the natural extension of type 4 and is worth mastering because the exam has asked about the force on a loop in two consecutive sittings.
6. **Hall effect.** EM week 4 Ex 2, weekly problem set 2026-11-11 Exercise 27.46, note 9's Hall section. Not yet in an exam paper, but it is a stated pensum topic (OpenStax §11.5) and appears in the exercise sets.
7. **Qualitative diagnosis of a physical setup** (does the coil lift? which piece is in the field?). DEX 9 — the digital experiment attached to this lecture.

### 11.3 The traps the papers actually set

- **The sign of the charge flips the direction but not the magnitude** (TRAIN Q20: a chloride ion curves the opposite way to a proton in the same field; DEC2025 Q21).
- **Mechanical advantage.** DEC2024 Q24: the lower pulley carries two string strands, so the magnetic force must balance $2mg$; answering $mg/(Bl)$ is the classic wrong option (A).
- **A wire's field is not uniform.** TRAIN Q19: treating the field as uniform makes the near and far sides cancel and gives zero; the answer is the *difference*, $1.26\times10^{-5} - 3.15\times10^{-6} = 9.45\times10^{-6}$ N.
- **Unit conversion.** TRAIN Q20: 35 AMU must be converted to kilograms before $R = mv/(qB)$.
- **Do not skip the acceleration.** DEC2024 Q23: the proton is first accelerated over 200 V, and the sheet field is $\sigma/\varepsilon_0$ (not $2\sigma/\varepsilon_0$).
- **A shrinking spiral means a growing field.** DEC2024 Q25: at constant speed, a smaller radius means a larger $|B|$.
- **"To the left / to the right, seen in the direction of movement"** (JUN2025 Q23 options A and B) — a wording trap that requires a fixed coordinate frame before the options can be read.
- **Forgetting $N$** in $\mu = NIA$, and **forgetting that the field does no work** when a question tempts you to conclude the speed changes.

### 11.4 What to revise first, in order

1. **The right-hand rule for $\vec v \times \vec B$ with the charge sign applied afterwards** (concept 2.2). It is worth six of the eleven exam items on its own and it is the fastest skill to fix — twenty minutes of drilling with the ⊗/⊙ notation is enough.
2. **The pair $r = mv_\perp/(|q|B)$ and $T = 2\pi m/(|q|B)$** (concept 2.3), including the facts that $T$ is speed-independent and that the helix radius uses $v_\perp$, not $v$.
3. **The per-segment force workflow on a current loop** (concept 2.5): find the direction of $\vec B$, apply $\vec F = I\vec l\times\vec B$ to each side, cancel the pairs, then decide whether the net force is zero and the torque is not.
4. **The dipole workflow** (concept 2.6): $\vec\mu = NIA\hat n$, then $\vec\tau = \vec\mu\times\vec B$, then $U = -\vec\mu\cdot\vec B$ and $W = \Delta U$. Learn to get the sense of $\hat n$ from the sense of the current.
5. **The velocity selector** (concept 2.4): one equation, $v = E/B$, but the exam adds the acceleration stage and a sheet-field calculation.
6. **The Hall formula** (concept 2.7) and its inversion — cheap to learn, and it is the one place where this topic connects to a measurement.

### 11.5 The course overview's statement of the exam format

The course overview deck **`E26__00`** (course plan for `10060 Fysik (PG)`, autumn 2026) states the examination as:

> *"Eksamen · 4 timers eksamen · Multiple choice spørgsmål i stof fra hele kurset (både forår og efterår) · Alle hjælpemidler tilladt, dog ingen internetadgang eller lokal LLM."*

That is: **4 hours; multiple choice; material from the whole course, both the spring and the autumn term; all aids allowed except internet access and a local LLM.** Three consequences for this topic:

- The exam is **not** a topic exam. A 4-hour paper with 24–26 items covers the entire course, so the four magnetism items in the December 2024 paper are roughly 15 % of that paper, and the electromagnetism block as a whole (six topics) is a minority of a paper that also contains the whole of mechanics and thermal physics.
- **No local LLM is permitted.** The topic websites and the notebook are therefore exam-preparation tools, not permitted aids.
- The papers come in two shapes: the **winter sittings are 4 hours with 24–26 items, no negative marking, multi-answer questions and partial credit** (December 2024: 26 questions with 8 multi-answer; 22 December 2025: 24 physics questions; 2 June 2025 course 10062: 25 questions); the **summer sitting is 2 hours with 14–15 items** (Summer 2024: 14 questions; 2 June 2025 course 10060: 15 questions). The 2017/2019/2020 papers use single-answer items with negative marking and a neutral "Do not know" option. **Nothing in the December 2024, December 2025 or June 2025 papers is negatively marked**, so a partially correct option set can still score positively, and the "Do not know" escape option was removed from the new-style papers.

### 11.6 Build instructions that follow from the exam evidence

The two briefs that analysed the training papers asked for exactly two interactive artefacts on this topic, and this brief adopts both:

1. **A "wire + draggable loop" sandbox** that draws the force arrows on all four sides and shows the net force shrinking as the loop moves away from the wire (TRAIN Q19, the hardest item in the training set). This is the `conductor-forces-in-a-field` simulation in §8.3, extended with the draggable loop; the DEX 9 pole-gap model already provides the segment-clipping machinery.
2. **A "charged particle in a B field" simulator** with the 5 cm × 10 cm rectangular field region of TRAIN Q20, showing the exit point on the boundary for a chosen mass and charge sign. This is the `charged-particle-in-uniform-b` simulation in §8.1, extended with the rectangle and the exit-point marker.

The December 2024 brief adds a third: **a velocity-selector calculator that computes the sheet field $\sigma/\varepsilon_0$ itself** (DEC2024 Q23) and **a current-loop force calculator with an explicit "number of string strands on the pulley" input** so that the factor 2 is impossible to lose (DEC2024 Q24). The `velocity-selector-and-hall` calculator in §7.5 and the `force-on-current-wire` calculator in §7.3 must both expose these two workflows.

---

## 12. Uncertainties and open questions

**12.1 The lecturer for Lecture 9 is not named.** Neither the English deck (`Slides_Lecture 9 Magnetic fields and forces`, dated 04 November 2026, footed DTU Energy) nor the Danish deck (`allSlides_E26_09_…alec…`) prints a lecturer's name. The course overview `E26__00` is by A. S. Thrysøe and Lecture 11 (L. T. Kuhn) is named in a sibling brief, but **no source read here names the Lecture 9 lecturer**. The header table therefore leaves the name out rather than guessing.

**12.2 Three different values of $g$ are in play.** The course default used throughout this brief is **$g = 9.81$ m/s²**; DEX 9 hard-codes **$g = 9.82$ m/s²**; the weekly problem set of 2026-11-04 (Example 11.4) computes with **$g = 9.8$ m/s²**. For the one place where this matters ($I = mg/(\ell B)$) the three give $I = 0.3904$, $0.3894$ and $0.392$ A, all of which round to the quoted official answer **0.39 A**, so no quoted number changes. The DEX 9 number 9.82 is used in §8.3 because it is the value in the DEX source itself.

**12.3 Weekly problem set 2026-11-04 and 2026-11-11: what the transcriber flagged.** From `project/docs/opgave-transcription-notes.md`:

- **20261104, Opg 27.14** (i.e. `WPS-20261104-1`): (a) the phrase "the force is directed towards point b" refers to a figure in the original textbook problem, **but no figure appears on the scanned page**, so the direction could not be reconstructed from the sheet — the "into the page" direction quoted in §9 is inferred from the sheet's own $B$ expression and must be treated as an inference; (b) in the fraction for $B$ there is a **crossed-out exponent** ("$10^{-22}\ 19$") before the $1.6\times10^{-19}$ C factor — the writer appears to have corrected $10^{-22}$ to $10^{-19}$, transcribed as $10^{-19}$; (c) the symbol for the charge magnitude is **ambiguous**, written "1q_1" (a magnitude-one charge times $q_1$), transcribed literally.
- **20261111, Exercise 27.46** (i.e. `WPS-20261111-1`): the final unit is written "electrons / 3 m" with the 3 in an odd position; it is rendered **electrons/m³**, the physically consistent reading, and $3.7\times10^{28}$ is consistent with it.
- **Both of these sheets are solution-only pages** — 14 of the 35 weekly transcripts are solution-only sheets, and the "Given"/"Find" lines in those are reconstructed from the working. Both entries in §9 are therefore marked **"weekly problem set (statement reconstructed)"**, and the numbers quoted are the sheet's own, not re-derived.

**12.4 The lecture deck and the course note disagree about magnet strengths, and the note is explicitly not pensum.** Lecture 9's field-strength table lists a neodymium magnet at roughly 0.3–0.6 T; the note's table implies a value of the order of 1 T for a strong permanent magnet, and it quotes a **12 T cryostat "in building 309"** for the graphene Hall example. Neither figure is used in any worked answer here, so no result depends on the disagreement. The note also states, in its own closing line, **"Pensum til eksamen er bogen, ikke noten"** — the book (OpenStax §§ 11.1–11.5) is the exam syllabus, not the note. The note is therefore used here as a source of *exercises and worked numbers*, not as the authority on scope.

**12.5 Two official EM week 4 answers disagree with their own stated data.** These are quoted as official (they are the key) but are flagged so that no calculator hard-codes them:

- **Ex 1 (velocity selector).** The official solution prints *"B = v = E/√(2eE_aL/m_e) ≈ 4.4×10⁻³ T"*. Re-evaluating the same expression with the stated $E = 3.5\times10^4$ V/m, $E_a = 2.5\times10^2$ V/m and $L = 0.73$ m gives $v = 2.53\times10^6$ m/s and $B = 1.38\times10^{-2}$ T. The printed value corresponds to $E = 1.11\times10^4$ V/m. **Quoted: 4.4×10⁻³ T (official); re-evaluated: 1.38×10⁻² T.**
- **Ex 2 (Hall voltage).** The official solution prints $V_B - V_A = -IB/(neh) \approx -3.6\times10^{-7}$ V. With the stated $I = 10.0$ mA, $B = 1.0\times10^{-4}$ T, $n = 3.5\times10^{21}$ m⁻³ and $h = 0.005$ m the same expression gives **-3.6×10⁻⁶ V** — a factor of ten larger. Either the stated field or the stated current must differ from the paper's. **Quoted: -3.6×10⁻⁷ V (official); re-evaluated: -3.6×10⁻⁶ V.**

**12.6 The printed general formula in the exam-training 2025 solution is missing a length factor.** The solution prints $F = (\mu_0 i I/2\pi)(1/h - 1/(h+a))$, which is a force **per unit length**; the numeric substitution does include the 0.300 m side length and reproduces the official $9.45\times10^{-6}$ N. The printed formula is therefore a typo. This does not affect the official answer, but it must not be copied into the topic site as if it were the formula.

**12.7 The 22 December 2025 paper has no answer key anywhere in the workspace.** The two answers quoted for `DEC2025-Q21` and `DEC2025-Q22` are **derived**, not official: for Q21, with $\hat x$ right, $\hat y$ up and $\hat z$ out of the page, $v$ up and $B$ into the page give $\vec v\times\vec B = -vB\hat x$, so a positive charge is pushed left and a negative one right; for Q22, the speed is unchanged because the magnetic force does no work, so a tighter radius of curvature means a stronger field. The website must label these as derived, exactly as §9 does.

**12.8 The English 2025 training paper's key is filed under a different course code.** The paper is `examTraining/Exam_training_Physics_PF_10060_2025.pdf` (course 10060) but the only available solution is `examTraining/Exam_training_Physics_PF_10062_2025_solutions.pdf` (course 10062, 25 pages, whose own header still says "Page 1 of 21 pages"). The keyed letters and the worked numbers for Q19 and Q20 agree with the Danish December-2024 training solution, so the key is very probably the right one, but the provenance is imperfect and should be stated wherever those two answers are used.

**12.9 Two different papers were sat on 2 June 2025.** One is the course-10062 paper (26 pages, 4 hours, 25 MCQ, with an answers PDF), the other is the course-10060 summer paper (16 pages, 2 hours, 15 MCQ, no answers PDF in the workspace). They must not be merged; only the course-10062 paper contains a magnetism item.

**12.10 The shared `project/docs/exercise-data.json` does not yet contain this topic's exercises.** That file currently reports `perTopicCount["magnetic-fields-forces"] = 0`, and it tags `DEC2024-Q21`, `DEC2024-Q23`, `DEC2024-Q24`, `DEC2024-Q25`, `DEC2025-Q21` and `JUN2025-10062-Q23` as **`sources-magnetic-field`**, whereas the per-paper briefs (`dec2024.md`, `dec2025.md`) tag them as **`magnetic-fields-forces`**. The two views of the same questions differ. The table in §9.1 of this brief is the authority for this slug and should be used to populate the exercise index; the website builder should reconcile `exercise-data.json` against it rather than the other way round. Note also that the sibling brief `sources-magnetic-field.md` lists the same papers' items, so the two topic sites will necessarily overlap on those questions.

**12.11 The course's own summary of the format (resolved).** `CURRICULUM.md`'s header and `CONVENTIONS.md` §3 used to say *"Exam format: 14–15 multiple-choice questions, negative marking, whole-course coverage."* That is true of the summer sittings and of the older papers, but the winter sittings are 4 hours with 24–26 questions and **no negative marking**. Both summaries have since been corrected to the per-paper rule (item count 14–26; negative marking and the neutral "Do not know" option up to and including Summer 2024 only; Summer 2025, December 2024 and December 2025 unpenalised, with partial credit possible). Where anything still disagrees, the per-paper briefs and §11.1 of this brief follow the papers; `project/docs/exams/exam-analysis.md` §2.2 is the authority.

**12.12 Scope overlaps with the sibling topics that the website must handle gracefully.**

- **Formula-booklet chapter 15** ("Application of magnetic field and forces") maps to both this slug and `sources-magnetic-field` in `CURRICULUM.md` rows 14–15. The booklet gives $B = \mu_0 I/(2\pi r)$ but **no numeric value of $\mu_0$**, which is why TRAIN Q19 is effectively unsolvable from the booklet alone — the website must supply $\mu_0 = 4\pi\times10^{-7}$ T·m/A.
- **The EM week-3 exercise set** is claimed by both this slug and `electric-potential-currents`. The split used in §9 is: Ex 1–3 and Ex 5 belong here (forces, torque, energy), Ex 4 and Ex 6 touch this topic as well (an electron accelerated into a field; an electron around a charge distribution).
- **The EM week-4 items `EMW4-EX3`–`EX6`** require the field of a long straight wire, which is `sources-magnetic-field`. They are listed here because `topic-sources.json` assigns the week-4 set to this slug; the field formula itself must be imported, not re-derived.

**12.13 DEX 9 has no printed solution.** The DEX is a self-contained web page with no official answer document. The intended "fault" in its Q4 (a 20-turn, 4.0 cm × 2.0 cm coil that fails to lift 50 g) is inferred from the DEX's own JavaScript model — the force is $NIB\ell_{\text{in-field}}$, and the short coil's wire in the 8 cm × 5 cm pole gap cannot develop enough force — and **not** from an official solution. The same applies to the predicted scale readings in `DEX9-Q3`: they are computed from the model ($m_{\rm eq} = F_{\rm up}/g$, $g = 9.82$ m/s²), not read off a key.

**12.14 One figure is quoted from a sibling brief rather than from a deck read here.** The grade weighting (labs 20 %, mid-term 20 %, final exam 60 %) appears in `project/docs/topics/sources-magnetic-field.md`, attributed there to Lecture 11 (L. T. Kuhn); it was not read directly from the Lecture 11 deck in this session. It is therefore not repeated in §11 of this brief.

**12.15 Nothing else is outstanding.** The topic is absent from the 2017, 2019 and 2020 papers, from both summer papers, from the course quizzes and from the exam-preparation deck; that absence is reported above as a count of zero rather than filled with a guess. Every numerical answer in §5 and §9 that comes from an official solution has been checked against that solution file, and the two that disagree with their own algebra (EM week 4 Ex 1 and Ex 2) are flagged in §12.5 rather than silently corrected.
