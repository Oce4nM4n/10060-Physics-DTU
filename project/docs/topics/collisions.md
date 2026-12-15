# Collisions and Momentum - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `collisions` |
| **Title** | Collisions and Momentum |
| **Notebook directory** | `Collisions` (must contain `collisions_main.ipynb`) |
| **Website directory** | `project/web/topics/collisions/` |
| **Priority** | HIGH |
| **Lectures** | **Lecture 10 — "Stød og impulsbevarelse" / "Impacts and Conservation of Momentum".** English deck `Lecture_10_Impacts_and_Conservation_of_Momentum_with_notes` names the lecturer: **Alexander Bagger, Lektor, DTU Fysik**. The Danish deck `Forelæsning 10 - Impuls og impulsbevarelse` is stamped **15 April 2025** ("Kapitel 9 Stød og impulsbevarelse"). The F2026 course overview inside `Efter_10060_Impuls_F10` schedules **16/04 — Kapitel 9 "Impulsbevarelse"** (week 10 of the spring half), followed by 23/04 Rotation 1, 30/04 Rotation 2, 07/05 sustainability theme, and **02/06 — del-eksamen (2 h, MC, 20 %)**. A separate DTU Energy deck `content/Collisions/Collisions and Momentum` (dated **14 April 2026**) covers the same material for the Energy programme; its authors are **Luise Theil Kuhn** (luku@dtu.dk), **Mayank Jain** (maja@dtu.dk) and **Juan Maria Garcia Lastra** (jmgla@dtu.dk). |
| **Textbook chapters** | **Chapter 9.** The course exercise sheet for this topic is `Problems_in_chapter_9_Physics.pdf` (9 problems) with official solutions `Problems_in_chapter_9_solution_Physics.pdf` (11 pages). In the lecture decks' own numbering "Uge 10: Stød Og Impulsbevarelse (Kap. 9)". Two books are in play and both use chapter 9 for this material: *Fundamentals of Physics* (Halliday/Resnick/Walker) — the book's Ch. 9 is *Center of Mass and Linear Momentum* — and *University Physics* Vol. 1 (OpenStax), Ch. 9 *Linear Momentum and Collisions*, which the F2026 deck names as the course book ("Lærebog: University Physics Vol. 1"). |
| **Formula-booklet chapter** | **Chapter 6 "Collisions"** of the course formula booklet (`Notebooks/FormulaBooklet.pdf`): momentum, impulse, impulse–momentum theorem, momentum conservation, inelastic/elastic/explosion energy statements, the rocket equation and the centre-of-mass position. |
| **Block** | Mechanics (spring half) |
| **Prerequisites** | `forces` (Newton 2 and 3, action–reaction), `kinematics-1d`, `kinematics-2d` (vector addition, relative velocity), `work-and-energy` (kinetic energy $K=\tfrac12 mv^2$), `energy-conservation` (Lecture 9), `uncertainties` (propagation for derived quantities) |
| **Leads to** | `rotation` (angular momentum is the rotational analogue; the 2017 May exam cylinder–bullet question belongs there), `harmonic-motion` (impulse in the collision-integrator context), `sustainability-flywheels` (crash/braking impulse from the exam-prep deck), `thermodynamics` (via inelastic dissipation) |
| **Source files (read)** | `project/extracted/text/content_Collisions_Collisions_and_Momentum_Copy_pdf.txt`; `allSlides_Lecture_10_Impacts_and_Conservation_of_Momentum_with_notes_Copy_pdf.txt`; `allSlides_Forel_sning_10_Impuls_og_impulsbevarelse_Copy_pdf.txt`; `allSlides_Efter_10060_Impuls_F10_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_9_Physics_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_9_solution_Physics_pdf.txt`; `Notebooks_FormulaBooklet_pdf.txt`; exam texts `…_201705_English_Exam_pdf.txt`, `…_201708_English_Exam_pdf.txt`, `Exams_201905_English_Exam_pdf.txt`, `Exams_202005_English_Exam_pdf.txt`, `…_Exam_Physics_PF_Summer_2024_pdf.txt`, `…_202506_Exam_Copy_pdf.txt` plus the keys `…_201705_English_Answers_extra`, `…_201708_English_Answers_extra`, `Exams_201905_English_Answers`, `…_Summer_2024_Answers`, `…_202506_Answers`; `project/docs/exams/exams-2024-2025.md`; `project/docs/CONVENTIONS.md`; `project/docs/CURRICULUM.md` |

---

## 1. Topic identity and scope

This topic is the course's first encounter with a **system**. Lectures 1–9 treated a single body: its position, its velocity, its energy. Lecture 10 changes the unit of analysis. The Danish title is *Stød og impulsbevarelse* — "impacts and conservation of momentum" — and the lecture's own agenda slide lists exactly four items:

> Definition på impuls · Kraftens impuls · Impulsbevarelse · Kollisioner (elastisk / uelastisk / fuldstændig uelastisk)

The single physical claim that runs through the whole lecture is: **when two bodies interact, the interaction forces are internal and equal-and-opposite, so the total momentum of the pair is unchanged.** Everything else — impulse, average impact force, the three collision types, the elastic-collision algebra — is a consequence or a corollary of that claim, together with the energy statement that distinguishes the collision types.

The lecture's pedagogical spine is a deliberate three-step escalation:

1. **Momentum** $\vec p = m\vec v$ is introduced as the quantity that *scales with the amount of matter*. The lecture's own "Impuls, masse og hastighed" slide makes the point numerically: ball A ($m_A=0.50$ kg, $v_A=4.0$ m/s) and ball B ($m_B=0.10$ kg, $v_B=20$ m/s) have the **same** momentum ($2.0$ kg·m/s each) but **very different** kinetic energies (4.0 J vs 20 J).
2. **Impulse** $\vec J = \int \vec F\,\mathrm dt = \Delta \vec p$ is Newton's second law integrated over time. This is what makes the *duration* of a collision meaningful.
3. **Impulse–momentum theorem** $\vec F_{\text{av}}\Delta t = \Delta\vec p$ converts a force history into a velocity change, and the "collision-time" quizzes (Wozniacki return, 0.004 s contact) drill the vector bookkeeping.
4. **Momentum conservation** is then *derived* from Newton's 3rd law plus the isolation condition, and only afterwards applied to the three collision types.

**What the course does NOT cover in this topic (do not drift into these):**

- **Angular momentum and rotational collisions.** Lecture 11/12 owns rotation. The 2017 May exam question with a bullet embedding in the edge of a cylinder is a *rotation* question (it is solved with $\vec L = I\vec\omega$), even though it is verbally a collision. This brief mentions it only as an "exam link" and does not develop it.
- **Relativistic mechanics.** $p=\gamma mv$, relativistic collisions, mass-energy conversion. The 2025 fusion question (Q12) is filed here because the *physics tested* is two-body momentum/energy splitting in the Newtonian limit — the $2\times10^8$ °C and "17.6 MeV" are context only, and the official solution uses $K=p^2/2m$.
- **Continuum mechanics, stress/strain, fracture energy** beyond what is needed to say "some kinetic energy went into deformation, heat and sound".
- **Rocket propulsion mechanics** beyond the one-line rocket equation that appears in the formula booklet (ch. 6) — the rocket slide in the Energy deck is a conceptual prompt, not a derivation. The rocket equation is listed in §3 but no derivation is given for it here.
- **Nuclear/particle reactions as such.** The fusion question is treated purely as a two-body momentum split.
- **Coefficient-of-restitution theory beyond the empirical table.** The course *introduces* COR and tabulates measured ranges; it does not derive COR from a contact model.

**Notation used throughout.** $m$ mass (kg); $M$ total system mass; $m_A, m_B, m_1, m_2$ masses of two colliding bodies; $v$ speed, $\vec v$ velocity; $u$ the common approach speed used in the Velcro/spring problems; $p$ momentum, $\vec p$ momentum vector; $J$ impulse, $\vec J$ impulse vector; $F$ force, $F_{\text{av}}$ average force during a collision; $\Delta t$ collision duration; $K$ kinetic energy; $e$ (COR) coefficient of restitution; $\vec r_{\text{CM}}$ centre-of-mass position; $\vec v_{\text{CM}}$ centre-of-mass velocity; $\theta$ scattering/impact angle; $b$ impact parameter; $g = 9.81\ \mathrm{m/s^2}$ unless a source states otherwise (the F2026 deck uses 9.82 in one Newton-3 example; §5.8 records this).

**Source-of-truth rule.** Every numerical result quoted in this brief was checked against the official solutions file `…_Problems_in_chapter_9_solution_Physics_pdf.txt` or against a published exam answer key. Where an official answer is quoted, the exam year and question number are named.

---

## 2. Concepts

### 2.1 Linear momentum

**Principle.** Momentum is the product of mass and velocity, $\vec p = m\vec v$. It is a **vector**: its direction is the direction of motion, and in one dimension its sign carries the direction information. Two bodies can have equal momentum while having very different kinetic energies, because $K = p^2/(2m)$ is *not* a function of $p$ alone. The Danish/English terminology slide in the Lecture 10 deck fixes the language: **Dansk "impuls" = English "momentum"** ($\vec p = m\vec v$); **"kraftens impuls" = "impulse"** ($\vec J = \Delta\vec p = \int \vec F\,\mathrm dt$). The deck also fixes the index convention: $p_1 = mv_1$ before, $p_2 = mv_2$ after; particles are named $A, B, C, \ldots$ (e.g. $p_{B2} = m_B v_{B2}$).

**Governing equations.**

$$\vec p = m\vec v \qquad \text{(FUNDAMENTAL LAW — definition of linear momentum)}$$
$$K = \frac{p^2}{2m} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — valid for a body of fixed mass in Newtonian mechanics)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $p$ | linear momentum (magnitude) | kg·m·s⁻¹ (= N·s) | $MLT^{-1}$ |
| $\vec p$ | linear momentum vector | kg·m·s⁻¹ | $MLT^{-1}$ |
| $m$ | inertial mass | kg | $M$ |
| $\vec v$ | velocity | m·s⁻¹ | $LT^{-1}$ |
| $K$ | kinetic energy | J | $ML^2T^{-2}$ |

**Assumptions and validity.** $\vec p = m\vec v$ is a definition valid in Newtonian mechanics for a body of constant mass. It is *not* valid for a variable-mass body (a rocket, a leaking tank) and *not* valid relativistically ($\vec p = \gamma m\vec v$). The relation $K = p^2/2m$ additionally requires that $m$ is constant over the interval considered — see §4.3.

**Common misconception.** "The ball with the larger momentum has the larger kinetic energy." False: $K = p^2/(2m)$, so at *fixed* momentum the lighter body has the larger kinetic energy. The lecture's own example (both balls $p = 2.0$ kg·m/s, but $K_A = 4.0$ J and $K_B = 20$ J) is built to break this intuition.

**Exam note.** The 2025 June paper Q11 sets a spring between a 2.00 kg and a 6.00 kg block; the trap answer "1 m/s" comes from the *equal-mass* intuition (equal and opposite speeds). Momentum gives $2.00\,v_A = 6.00\times1.00$, i.e. $v_A = 3.00$ m/s (key D). The same trap appears in 2017 May Q6 (a spring between $M$ and $2M$).

### 2.2 Impulse and the impulse–momentum theorem

**Principle.** The *impulse* of a force is the time integral of that force, $\vec J = \int_{t_1}^{t_2}\vec F\,\mathrm dt$. Newton's second law says $\sum\vec F = m\vec a = \mathrm d\vec p/\mathrm dt$, so integrating over the interaction gives $\vec J = \Delta\vec p$. This is the *impulse–momentum theorem*. Its practical form uses the average force over the interval: $\vec F_{\text{av}}\Delta t = \Delta\vec p$. Physically, a given change of momentum can be produced by a large force over a short time or a small force over a long time — that is why a crash into a wall and a crash into a gelatine tank produce the *same* total impulse but wildly different average forces.

**Governing equations.**

$$\sum \vec F = \frac{\mathrm d\vec p}{\mathrm dt} \qquad \text{(FUNDAMENTAL LAW — Newton's second law in momentum form)}$$
$$\vec J = \int_{t_1}^{t_2}\vec F(t)\,\mathrm dt = \Delta\vec p = \vec p_2 - \vec p_1 \qquad \text{(FUNDAMENTAL LAW — impulse–momentum theorem)}$$
$$\vec F_{\text{av}}\,\Delta t = \Delta\vec p \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — the average force is defined as } \vec F_{\text{av}} = \frac{1}{\Delta t}\int\vec F\,\mathrm dt \text{)}$$
$$\Delta\vec p = \int_{x_1}^{x_2}\vec F(x)\,\mathrm dx = \Delta K \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — work–energy theorem, used to contrast } \Delta\vec p \text{ with } \Delta K\text{)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $\vec J$ | impulse (time integral of force) | N·s (= kg·m·s⁻¹) | $MLT^{-1}$ |
| $\vec F(t)$ | force as a function of time | N | $MLT^{-2}$ |
| $\vec F_{\text{av}}$ | average force over the collision | N | $MLT^{-2}$ |
| $\Delta t$ | duration of the interaction | s | $T$ |
| $\Delta\vec p$ | change of momentum | N·s | $MLT^{-1}$ |

**Assumptions and validity.** The integral form is exact for any force history. The *average-force* form is exact as a definition of the mean force, but it only predicts a *result* if you already know the collision duration; the deck stresses that the detailed force curve during a deformation is "voldsomt kompliceret/ukendt" and that we do not need it — only the area under it. The component-wise form $\vec F_{\text{av}}\Delta t = \Delta\vec p$ requires a chosen coordinate system; impulse is a **vector**, so the deck's own slide instructs "Impuls er en vektor – definér koordinatsystem, regn komponentvis".

**Common misconception.** "A harder collision delivers more impulse." For a car brought to rest, the impulse is the same (option C in the lecture's own crash-test poll, 66 % of the class answered correctly) whether the car hits a wall or a gelatine tank. What differs is the *average force*, not the impulse.

**Exam note.** Chapter 9 Problem 2 is exactly this: a $10.0$ kg particle with $v_0 = 10.0$ m/s is subject to a time-dependent force shown in a graph; the answer requires the **area under the $F$–$t$ curve** (a $10\ \mathrm N\times5\ \mathrm s$ rectangle plus a $10\ \mathrm N\times 5\ \mathrm s$ triangle = $75$ N·s), giving $v = 17.5$ m/s (option D). Chapter 9 Problem 4 asks for the average force during an elastic bounce off a wall at $60^\circ$ with $\Delta t = 1.0\times10^{-3}$ s (answer $1.7$ kN, option D).

### 2.3 Conservation of linear momentum (isolated systems)

**Principle.** For a system of bodies whose only interactions are *internal* (Newton's 3rd law pairs, equal and opposite, acting along the line joining the bodies), the total momentum of the system is constant. The Danish deck's argument is explicit: the idealised situation has *no external forces*, $F_{A\to B} = -F_{B\to A}$, so the impulse delivered to A is the negative of the impulse delivered to B, so $\vec p_{A1} + \vec p_{B1} = \vec p_{A2} + \vec p_{B2}$ at every instant, not just before and after. Conservation holds **during** the collision, not merely across it.

**Governing equations.**

$$\vec p_{A1} + \vec p_{B1} = \vec p_{A2} + \vec p_{B2} \qquad \text{(FUNDAMENTAL LAW — valid whenever the net external force on the system is zero)}$$
$$m_1\vec v_{01} + m_2\vec v_{02} = m_1\vec v_1 + m_2\vec v_2 \qquad \text{(FUNDAMENTAL LAW — same statement written for two bodies)}$$
$$\vec F_{\text{ext,net}} = 0 \;\Longrightarrow\; \frac{\mathrm d\vec P}{\mathrm dt} = 0 \qquad \text{(MATHEMATICAL IDENTITY — the general system form; } \vec P = \sum_i m_i \vec v_i \text{)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $\vec P$ | total momentum of the system | kg·m·s⁻¹ | $MLT^{-1}$ |
| $F_{\text{ext,net}}$ | resultant of all external forces on the system | N | $MLT^{-2}$ |
| $\vec p_{A1},\vec p_{B1}$ | momenta of the two bodies *before* the collision | kg·m·s⁻¹ | $MLT^{-1}$ |
| $\vec p_{A2},\vec p_{B2}$ | momenta *after* the collision | kg·m·s⁻¹ | $MLT^{-1}$ |

**Assumptions and validity.** The system must be **isolated**: no external net force during the collision. In a laboratory frame this typically means a smooth horizontal table (no friction, no net horizontal force) or a short collision time during which gravity's impulse is negligible. Momentum is conserved *in every inertial frame*; kinetic energy is not. The deck's example of a car–truck collision states the condition in one line: *"The total impulse before and after the impact is conserved (for an isolated system)"*.

**Common misconception.** "Momentum is conserved because no force acts during the collision." Forces *do* act during the collision — they are large and internal. Momentum is conserved because the *internal* forces cancel in the sum (Newton 3), not because there are no forces.

**Exam note.** Chapter 9 Problem 3 (spring between $M$ and $2M$) asks exactly the discrimination between "same momentum" and "same kinetic energy"; the official answer is **A and E** — both blocks receive the *same magnitude* of momentum (in opposite directions) and the *smaller* block receives *more* kinetic energy. The 2017 August exam Q7 asks the same thing for a runner vs the ground and a swimmer vs the water: the two bodies in each interaction exchange **equal and opposite momentum** but **not** equal kinetic energy (key A+D+H+K).

### 2.4 Centre of mass (Bridge concept)

**Principle.** The centre of mass is the point at which one can imagine all the mass of a system concentrated: $\vec r_{\text{CM}} = \frac{\sum_i m_i \vec r_i}{\sum_i m_i}$. Differentiating twice gives $\vec v_{\text{CM}} = \frac{\sum_i m_i \vec v_i}{M} = \frac{\vec P}{M}$ and $M\vec a_{\text{CM}} = \sum \vec F_{\text{ext}}$. The Energy deck's summary slide says it directly: *"The forces act upon the CM. Only external forces contribute to the net force."* The F2026 deck closes with the punchline: *"In all the collisions we have looked at, it was actually the centre of mass we were describing."* This is a **bridge**: the definition itself belongs to `forces`/`kinematics`, but the CM frame is the natural laboratory for collisions.

**Governing equations.**

$$\vec r_{\text{CM}} = \frac{\sum_{i=1}^{n} m_i \vec r_i}{\sum_{i=1}^{n} m_i} = \frac{\sum m_i \vec r_i}{M} \qquad \text{(FUNDAMENTAL LAW — definition)}$$
$$\vec v_{\text{CM}} = \frac{\mathrm d\vec r_{\text{CM}}}{\mathrm dt} = \frac{1}{M}\sum_i m_i \frac{\mathrm d\vec r_i}{\mathrm dt} = \frac{1}{M}\sum_i m_i \vec v_i = \frac{\vec P}{M} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — mass-constant bodies)}$$
$$M\vec a_{\text{CM}} = \sum_i \vec F_i = \sum \vec F_{\text{ext}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — internal forces cancel by Newton's 3rd law)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $\vec r_{\text{CM}}$ | position of the centre of mass | m | $L$ |
| $\vec r_i$ | position of mass element $i$ | m | $L$ |
| $M$ | total mass of the system | kg | $M$ |
| $\vec v_{\text{CM}}$ | CM velocity | m·s⁻¹ | $LT^{-1}$ |

**Assumptions and validity.** Valid for any isolated system of particles in an inertial frame. It is *not* the same as the geometric centre unless the mass is uniformly distributed (the Energy deck notes: "If the mass is uniformly distributed, it lies in the geometric centre"). The CM moves as a free particle only if $\sum\vec F_{\text{ext}} = 0$.

**Common misconception.** "The centre of mass is where the heaviest object is." No — it is the *mass-weighted* average position, $\vec r_{\text{CM}} = \frac{m_1\vec r_1 + m_2\vec r_2}{m_1+m_2}$; for a light object far from a heavy one it lies close to the heavy one, but it is never *at* it unless the other masses vanish.

**Exam note.** The CM is not directly examined as a quantity, but the CM frame is the fastest way to see the elastic-collision result, and the rocket slide (Energy deck) uses it: an exploding rocket's CM continues on the same trajectory because only external forces move it. The 2017 May exam Q10 (bullet into a cylinder) is a *rotation* question that is solved with the rotational analogue of exactly this bookkeeping.

### 2.5 Classification of collisions and the coefficient of restitution

**Principle.** The Energy deck's own three-part taxonomy, with the F2026 deck's refinement:

| Type | Momentum | Kinetic energy | Signature |
|---|---|---|---|
| **Elastic** | conserved | conserved ($K_1 = K_2$) | the bodies separate with *no* loss; in the CM frame each velocity simply reverses sign |
| **Inelastic (partly)** | conserved | **not** conserved ($K_1 > K_2$) | some energy goes into deformation, heat and sound |
| **Perfectly inelastic (totally)** | conserved | **not** conserved ($K_1 > K_2$) | the bodies stick together and share one velocity, $v_2 = 0$ in the CM frame |

The F2026 deck adds the physical reason for the elastic case: a tennis ball "behaves a bit like a spring; it stores energy when it is compressed and gives it back again". The formula booklet states the same three cases in one line: *Inelastic collision: stick together after collision, $0 < K_f < K_i$; Elastic collision: bounce off each other, $K_f = K_i$; Explosion: $K_f > K_i$*.

For a **real** (partly inelastic) collision one introduces the empirical **coefficient of restitution** (COR), the ratio of the relative speed of separation to the relative speed of approach. The F2026 deck tabulates measured ranges (rubber–rubber 0.90–0.98, ice–ice 0.90–0.99, glass–glass 0.90–0.95, rubber ball–concrete 0.85–0.95, basketball–hardwood ≈ 0.75, ceramic ball–steel 0.75–0.85, tennis ball–court 0.55–0.60, steel–steel 0.60–0.70, aluminium–steel 0.55–0.65, steel–concrete 0.50–0.60, magnesium–steel 0.50–0.60, copper–steel 0.4–0.5, plastic–steel 0.45–0.55, wood–concrete 0.40–0.55, lead–lead 0.1–0.2) and warns that COR also depends on speed, geometry and temperature.

**Governing equations.**

$$e = \frac{v_{\text{separation}}}{v_{\text{approach}}} = \frac{|v_{A2} - v_{B2}|}{|v_{A1} - v_{B1}|} \qquad \text{(APPROXIMATION — empirical quantity defined from the measured relative speeds)}$$
$$e = 1:\ \text{elastic}\ ;\qquad e = 0:\ \text{perfectly inelastic}\ ;\qquad 0 < e < 1:\ \text{inelastic} \qquad \text{(MATHEMATICAL IDENTITY — classification)}$$
$$K_f - K_i = \tfrac12 \mu (1-e^2)\,v_{\text{rel}}^2 \le 0 \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — energy loss of a 1D two-body collision; } \mu = \frac{m_1m_2}{m_1+m_2}\text{)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $e$ (COR) | coefficient of restitution | — | dimensionless |
| $v_{\text{rel}}$ | relative speed along the line of impact | m·s⁻¹ | $LT^{-1}$ |
| $\mu$ | reduced mass, $m_1m_2/(m_1+m_2)$ | kg | $M$ |

**Assumptions and validity.** $e$ is defined **only along the line of impact** for a 1D or head-on collision; for oblique impacts it characterises the normal component only (the tangential component is untouched — see §2.7). It is *empirical*: the table in the F2026 deck is measurement data, not a law. The energy-loss formula requires a two-body collision with a fixed coefficient of restitution over the event and no external impulse.

**Common misconception.** "An elastic collision means the objects bounce without any energy loss, always." Real collisions are essentially never perfectly elastic; $e = 1$ is an idealisation that is exactly true only for billiard balls in an idealised frictionless, non-rotating model. The deck is explicit: *"This is an idealisation. In reality the angle is smaller than 90°, because the collision is not perfectly elastic: rolling balls, friction with the table, …"*

**Exam note.** Classification by COR is not directly examined, but the exam asks students to *identify* the collision type from the wording: "stick together" ⇒ perfectly inelastic (2017 May Q7, Chapter 9 Problem 5); "elastic" ⇒ momentum **and** kinetic energy conserved (2017 August Q8, Chapter 9 Problem 8); "no friction, elastic" against a wall (Chapter 9 Problem 4).

### 2.6 Elastic one-dimensional collision

**Principle.** In a head-on elastic collision between two bodies, momentum **and** kinetic energy are both conserved. Two consequences follow, and the course's decks use both. First, the **relative velocity reverses**: $v_{B2} - v_{A2} = -(v_{B1} - v_{A1})$, equivalently $v_{A1} - v_{B1} = -(v_{A2} - v_{B2})$. The F2026 deck labels this the "smart trick" and the "elegant" form of the energy equation. Second, and more striking, the **CM-frame statement**: in the centre-of-mass frame an elastic collision simply reverses the sign of every particle's velocity — no scattering angle, no energy transfer between the two particles' CM speeds. The deck's punchline: *"In the CM reference frame, particles simply change the sign of their velocities."*

Two special cases the deck extracts from the general solution and that students must know cold:

- **Equal masses, one at rest:** the bodies **exchange velocities**. ($m_A = m_B = m$, $v_{B1}=0$: $v_{A2}=0$, $v_{B2}=v_{A1}$.) The deck's worked example uses $m_A = m$, $m_B = 2m$, $v_{A1} = v$, $v_{B1} = 0$, giving $v_{A2} = -\tfrac13 v$ and $v_{B2} = \tfrac23 v$ — "the light ball gets about twice the speed the heavy one had before the impact" in the limit $m_B \gg m_A$.
- **Heavy body struck by a light body:** $v_{B2}\approx \frac{2m_A}{m_A+m_B}v_{A1}\approx 2v_{A1}$ while the heavy body hardly moves (the "tennis ball vs bowling ball" case in the Danish deck).

**Governing equations.**

$$m_A v_{A1} + m_B v_{B1} = m_A v_{A2} + m_B v_{B2} \qquad \text{(FUNDAMENTAL LAW — momentum conservation)}$$
$$\tfrac12 m_A v_{A1}^2 + \tfrac12 m_B v_{B1}^2 = \tfrac12 m_A v_{A2}^2 + \tfrac12 m_B v_{B2}^2 \qquad \text{(FUNDAMENTAL LAW — kinetic energy conservation, valid only for an elastic collision)}$$
$$v_{B2} - v_{A2} = -(v_{B1} - v_{A1}) \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — follows from the two conservation laws for a 1D elastic collision)}$$
$$v_{A2} = \frac{(m_A - m_B)\,v_{A1} + 2m_B\,v_{B1}}{m_A + m_B},\qquad v_{B2} = \frac{2m_A\,v_{A1} + (m_B - m_A)\,v_{B1}}{m_A + m_B} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — closed-form solution for a 1D elastic collision)}$$
$$v_{A2} = v_{\text{CM}} - \frac{m_B}{M}(v_{A1}-v_{B1}),\qquad v_{B2} = v_{\text{CM}} + \frac{m_A}{M}(v_{A1}-v_{B1}) \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — CM-frame form)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $v_{A1}, v_{B1}$ | velocities before the collision (signed) | m·s⁻¹ | $LT^{-1}$ |
| $v_{A2}, v_{B2}$ | velocities after the collision (signed) | m·s⁻¹ | $LT^{-1}$ |
| $v_{\text{CM}}$ | CM velocity, $(m_Av_{A1}+m_Bv_{B1})/(m_A+m_B)$ | m·s⁻¹ | $LT^{-1}$ |
| $M$ | $m_A + m_B$ | kg | $M$ |

**Assumptions and validity.** Head-on (1D, central) impact; momentum conserved (isolated system); kinetic energy conserved (elastic); no rotation; no sound/deformation losses. The relative-velocity identity $v_{A1}-v_{B1} = -(v_{A2}-v_{B2})$ is valid **only** for a 1D elastic collision — it is *not* valid for an inelastic one and *not* valid component-wise in 2D.

**Common misconception.** "In an elastic collision the faster object stays faster." It can reverse: with $m_A = m$, $m_B = 2m$ and $v_{A1}=v$, $v_{B1}=0$, the light body comes back with $v_{A2} = -v/3$. Related: "the heavier body always ends up slower" — only true because the lighter body was the incoming one.

**Exam note.** 2017 August exam Q8 is this problem verbatim in MC form: $m$ moving right at $u$, $4m$ moving left at $u$, spring-mounted so the collision is elastic. Correct answer **A**: $v_A = -\tfrac{11}{5}u$, $v_B = -\tfrac15 u$. (Note the distractor C in the exam text repeats $v_A$ twice — a typo in the exam, not a different option.) Chapter 9 Problem 8 gives the same numbers with a full solution.

### 2.7 Oblique (2D) elastic collisions and the impact parameter

**Principle.** When two bodies collide off-centre, the contact force acts **along the line joining the centres** (the normal). Consequently the momentum component *perpendicular* to the normal (the tangential component) of each body is **unchanged**, and only the normal components change. This is the F2026 deck's central claim: *"there is NO change in the momentum perpendicular to the normal line"* — the tangential momentum is simply transferred from one body to the other. For **equal masses in an elastic collision**, the two bodies always emerge at **right angles** to each other; the deck proves this with a dot-product trick (squaring the momentum equation) and notes the special cases: head-on (the bodies exchange velocities) and grazing (each keeps its own velocity).

The **impact parameter** $b$ — the perpendicular distance from the centre of B to the line along which A travels — determines the *split* of the velocity, not the angle between the outgoing velocities: for equal masses, $v_{B2} = v_{A1}\cos\alpha$ along the normal and $v_{A2} = v_{A1}\sin\alpha$ perpendicular, with $\alpha$ set by $b$.

**Governing equations.**

$$\vec p_{A1} = \vec p_{A2} + \vec p_{B2} \qquad \text{(FUNDAMENTAL LAW — momentum conservation, vector form)}$$
$$\vec p_{A1\parallel} = \vec p_{B2\parallel},\qquad \vec p_{A1\perp} = \vec p_{A2\perp} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — normal/tangential decomposition of an equal-mass elastic collision; tangential momentum transfers, normal momentum swaps)}$$
$$\vec v_{A2}\cdot\vec v_{B2} = 0 \qquad \text{(MATHEMATICAL IDENTITY — outgoing velocities of two equal masses are perpendicular in an elastic collision)}$$
$$v_{B2} = v_{A1}\cos\alpha,\qquad v_{A2} = v_{A1}\sin\alpha \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — equal masses, elastic, } \alpha \text{ set by the impact parameter } b)$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $b$ | impact parameter (perpendicular miss distance) | m | $L$ |
| $\alpha$ | angle between the incoming path and the normal | rad (°) | 1 |
| $\vec p_{\parallel}, \vec p_{\perp}$ | momentum components along / perpendicular to the line of centres | kg·m·s⁻¹ | $MLT^{-1}$ |

**Assumptions and validity.** Smooth (frictionless) contact between hard bodies so that the force during contact is purely along the normal; no spin; equal masses for the 90° result. The Danish deck explicitly flags the idealisation: the outgoing angle is "less than 90° in reality because the collision is not perfectly elastic: rolling balls, friction with the table, …".

**Common misconception.** "In a 2D elastic collision, kinetic energy is conserved in each direction separately." No: only the *total* $K$ and the *total* $\vec p$ are conserved. The tangential momentum component is what is conserved direction-wise, and it swaps between the bodies.

**Exam note.** Summer 2024 exam Q11 shows two identical-mass particles A and B colliding, with A's outgoing velocity drawn, and asks which of five velocity diagrams is B's outgoing velocity (key **B**). The trap: applying the 1D "equal masses exchange velocities" rule, or conserving kinetic energy, in a 2D collision where only **vector** momentum is conserved.

---

## 3. Equation catalogue

| Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Where derived |
|---|---|---|---|---|---|---|
| $\vec p$ | $\vec p = m\vec v$ | linear momentum of a body | kg·m·s⁻¹ | $MLT^{-1}$ | Newtonian mechanics, constant mass | definition (§4.1) |
| $K$ | $K = \tfrac12 mv^2 = \tfrac{p^2}{2m}$ | kinetic energy, momentum form | J | $ML^2T^{-2}$ | constant mass, non-relativistic | §4.3 |
| $\vec F$ | $\sum\vec F = \mathrm d\vec p/\mathrm dt$ | Newton's 2nd law, momentum form | N | $MLT^{-2}$ | inertial frame, point mass | Newton's 2nd law, restated |
| $\vec J$ | $\vec J = \int_{t_1}^{t_2}\vec F\,\mathrm dt$ | impulse of a force history | N·s | $MLT^{-1}$ | any force history | §4.1 |
| $\vec J$ | $\vec J = \Delta\vec p = \vec p_2 - \vec p_1$ | impulse–momentum theorem | N·s | $MLT^{-1}$ | any force history, constant $m$ | §4.1 |
| $\vec F_{\text{av}}$ | $\vec F_{\text{av}}\,\Delta t = \Delta\vec p$ | average force over the interval | N | $MLT^{-2}$ | $\Delta t$ known; $F$ roughly constant | §4.1 |
| $\Delta K$ | $\Delta K = \int \vec F\cdot\mathrm d\vec x$ | work–energy theorem (contrast with $\Delta\vec p$) | J | $ML^2T^{-2}$ | constant mass | work–energy, `work-and-energy` |
| $\vec P$ | $\vec P = \sum_i m_i\vec v_i$ | total momentum of a system | kg·m·s⁻¹ | $MLT^{-1}$ | any set of bodies | definition |
| — | $\vec p_{A1}+\vec p_{B1} = \vec p_{A2}+\vec p_{B2}$ | conservation of linear momentum | kg·m·s⁻¹ | $MLT^{-1}$ | isolated system, net external force zero | §4.2 |
| — | $m_1\vec v_{01}+m_2\vec v_{02} = m_1\vec v_1+m_2\vec v_2$ | two-body momentum conservation | kg·m·s⁻¹ | $MLT^{-1}$ | isolated system | §4.2 |
| $\vec r_{\text{CM}}$ | $\vec r_{\text{CM}} = \frac{\sum_i m_i\vec r_i}{\sum_i m_i}$ | centre-of-mass position | m | $L$ | any discrete or continuous system | definition |
| $\vec v_{\text{CM}}$ | $\vec v_{\text{CM}} = \frac{1}{M}\sum_i m_i\vec v_i = \frac{\vec P}{M}$ | CM velocity | m·s⁻¹ | $LT^{-1}$ | constant masses | §4.8 |
| $\vec a_{\text{CM}}$ | $M\vec a_{\text{CM}} = \sum\vec F_{\text{ext}}$ | CM equation of motion | N | $MLT^{-2}$ | internal forces cancel (Newton 3) | §4.8 |
| — | $K_2 = K_1$ | elastic collision | J | $ML^2T^{-2}$ | perfectly elastic, no loss | definition |
| — | $0 < K_2 < K_1$ | inelastic collision (partial) | J | $ML^2T^{-2}$ | some energy dissipated | definition |
| — | $K_2 < K_1$, one common $v$ | perfectly inelastic (sticking) | J | $ML^2T^{-2}$ | bodies stick | definition |
| — | $K_2 > K_1$ | explosion | J | $ML^2T^{-2}$ | internal energy released | definition |
| $e$ | $e = \lvert v_{A2}-v_{B2}\rvert / \lvert v_{A1}-v_{B1}\rvert$ | coefficient of restitution | — | 1 | head-on collision, empirical | §2.5 |
| $e$ | $e=1$ elastic; $e=0$ perfectly inelastic; $0<e<1$ inelastic | COR classification | — | 1 | — | §2.5 |
| $\mu$ | $\mu = \frac{m_1m_2}{m_1+m_2}$ | reduced mass | kg | $M$ | two-body system | algebra |
| — | $\Delta K = -\tfrac12\mu(1-e^2)v_{\text{rel}}^2$ | kinetic energy lost in a 1D collision | J | $ML^2T^{-2}$ | two-body, constant $e$, no external impulse | §4.6 |
| — | $v_{A1}-v_{B1} = -(v_{A2}-v_{B2})$ | relative-velocity reversal | m·s⁻¹ | $LT^{-1}$ | 1D **elastic** collision only | §4.4 |
| — | $v_{A2} = \frac{(m_A-m_B)v_{A1}+2m_Bv_{B1}}{m_A+m_B}$ | closed form, A after a 1D elastic collision | m·s⁻¹ | $LT^{-1}$ | 1D, elastic, isolated | §4.5 |
| — | $v_{B2} = \frac{2m_Av_{A1}+(m_B-m_A)v_{B1}}{m_A+m_B}$ | closed form, B after a 1D elastic collision | m·s⁻¹ | $LT^{-1}$ | 1D, elastic, isolated | §4.5 |
| — | $v_{A2} = v_{\text{CM}}-\frac{m_B}{M}(v_{A1}-v_{B1})$ | CM-frame form of the 1D elastic result | m·s⁻¹ | $LT^{-1}$ | 1D, elastic | §4.8 |
| — | $v_{B2} = v_{\text{CM}}+\frac{m_A}{M}(v_{A1}-v_{B1})$ | CM-frame form of the 1D elastic result | m·s⁻¹ | $LT^{-1}$ | 1D, elastic | §4.8 |
| — | $v_f = \frac{m_Av_{A1}+m_Bv_{B1}}{m_A+m_B}$ | common velocity after sticking | m·s⁻¹ | $LT^{-1}$ | perfectly inelastic, isolated | §4.6 |
| — | $K_f/K_i = \frac{m_A m_B (v_{A1}-v_{B1})^2}{(m_A+m_B)\left(m_Av_{A1}^2+m_Bv_{B1}^2\right)}$ | kinetic-energy ratio for a sticking collision | — | 1 | perfectly inelastic | §4.6 |
| — | $\vec v_{A2}\cdot\vec v_{B2} = 0$ | equal masses in a 2D elastic collision separate at $90^\circ$ | m²·s⁻² | $L^2T^{-2}$ | equal masses, elastic, frictionless | §4.9 |
| $b$ | $v_{B2} = v_{A1}\cos\alpha$, $v_{A2} = v_{A1}\sin\alpha$ | impact-parameter split for equal masses | m·s⁻¹ | $LT^{-1}$ | equal masses, elastic, frictionless | §4.9 |
| — | $K_1 : K_2 = \frac{1}{m_1} : \frac{1}{m_2}$ | energy split of a two-body decay with equal and opposite momenta | — | 1 | two-body final state, equal and opposite $\vec p$ | §4.7 |
| — | $v_f = v_i + u\ln(m_i/m_f)$ | Tsiolkovsky rocket equation | m·s⁻¹ | $LT^{-1}$ | constant exhaust velocity $u$, instantaneous burn | formula booklet ch. 6 (not derived here) |

---

## 4. Derivations

### 4.1 Impulse–momentum theorem from Newton's second law

**Starting point.** Newton's second law for a single body of constant mass, $\sum\vec F = m\vec a = m\,\mathrm d\vec v/\mathrm dt = \mathrm d(m\vec v)/\mathrm dt$.

**Mathematical assumptions.** (i) $m$ is constant over the interval, so $m$ can be moved inside the derivative; (ii) $\vec F$ is a continuous function of time so the integral exists; (iii) a single inertial frame.

**Step-by-step algebra.**

1. Write $\sum\vec F = \mathrm d\vec p/\mathrm dt$ with $\vec p = m\vec v$.
2. Multiply both sides by $\mathrm dt$: $\sum\vec F\,\mathrm dt = \mathrm d\vec p$.
3. Integrate from $t_1$ to $t_2$: $\displaystyle\int_{t_1}^{t_2}\sum\vec F\,\mathrm dt = \int_{t_1}^{t_2}\mathrm d\vec p = \vec p_2-\vec p_1$.
4. If the force is (approximately) constant in magnitude and direction over the interval, $\displaystyle \vec F_{\text{av}}\Delta t = \Delta\vec p$ with $\Delta t = t_2-t_1$.
5. For a single body, $\Delta\vec p = m(\vec v_2-\vec v_1) = m\Delta\vec v$, so $\vec J = m\Delta\vec v$.

**Final expression.** $\boxed{\vec J = \int_{t_1}^{t_2}\vec F\,\mathrm dt = \Delta\vec p = m\,\Delta\vec v}$

**Physical interpretation.** Momentum is the *accumulated* effect of force; impulse is the *book-keeping* of a force history. The area under the $F$–$t$ curve is the impulse, and the impulse is exactly the change of momentum. This is why a crash into gelatine and a crash into a rigid wall deliver the same impulse (same $\Delta\vec p$) but different average forces (same area, different width).

**Where the derivation breaks down.** It cannot be used for a *system* without also specifying the external force; for a system, $\int\vec F_{\text{ext}}\mathrm dt = \Delta\vec P$. It also cannot be used to find the *duration* of a collision from the momentum change — the relation is one-way: knowing $\Delta\vec p$ and $\Delta t$ gives $F_{\text{av}}$, but not the reverse. Finally, if $m$ changes during the interval (rocket burn) the step $m\,\mathrm d\vec v/\mathrm dt = \mathrm d(m\vec v)/\mathrm dt$ fails and the correct form is $\vec F = \mathrm d\vec p/\mathrm dt$ with $p$ evaluated at the instantaneous mass.

### 4.2 Conservation of linear momentum from Newton's third law

**Starting point.** Two bodies $A$ and $B$ interact over the interval $[t_1,t_2]$. Newton's third law gives $\vec F_{A\to B}(t) = -\vec F_{B\to A}(t)$ at every instant.

**Mathematical assumptions.** (i) The system $\{A,B\}$ is isolated: the net external force on it is zero; (ii) Newton's 3rd law holds instantaneously (it fails for electromagnetic retardation over large distances and for the "Newton's 3rd law violation" in accelerating radiation — irrelevant at this level); (iii) masses constant.

**Step-by-step algebra.**

1. Body $A$: $\displaystyle\int_{t_1}^{t_2}\vec F_{A\to B}\,\mathrm dt = \vec p_{A2}-\vec p_{A1}$.
2. Body $B$: $\displaystyle\int_{t_1}^{t_2}\vec F_{B\to A}\,\mathrm dt = \vec p_{B2}-\vec p_{B1}$.
3. Add the two equations: $\displaystyle\int_{t_1}^{t_2}(\vec F_{A\to B}+\vec F_{B\to A})\,\mathrm dt = (\vec p_{A2}+\vec p_{B2})-(\vec p_{A1}+\vec p_{B1})$.
4. Use Newton's 3rd law in the integrand: $\vec F_{A\to B}+\vec F_{B\to A} = \vec 0$ at every instant, so the left-hand side is $\vec 0$.
5. Hence $\vec p_{A2}+\vec p_{B2} = \vec p_{A1}+\vec p_{B1}$ — **and** the same argument applied to any sub-interval of $[t_1,t_2]$ shows the total momentum is constant *during* the collision, not merely before and after it.
6. Write $\vec p = m\vec v$ with constant masses: $m_Av_{A1}+m_Bv_{B1} = m_Av_{A2}+m_Bv_{B2}$.

**Final expression.** $\boxed{\vec p_{A1}+\vec p_{B1} = \vec p_{A2}+\vec p_{B2}}$, valid for every instant of the interaction.

**Physical interpretation.** The internal forces never cancel for a *single* body — the interaction force on A is large. They cancel only in the *sum* over the system, which is exactly why momentum is the right invariant for a system but not for a body. Momentum is conserved in **every** inertial frame; kinetic energy is not.

**Where the derivation breaks down.** If the net external force is non-zero, only $\Delta\vec P = \int\vec F_{\text{ext}}\mathrm dt$ survives. On a rough table, the friction impulse is an external impulse and must be subtracted. If the two bodies are not the whole system (a third body is involved), the two-body equation is incomplete. And if the "collision" lasts long enough that gravity delivers a comparable impulse (e.g. a long fall, or a collision on a slope), the vertical component is no longer conserved.

### 4.3 Kinetic energy in momentum form

**Starting point.** $K = \tfrac12 mv^2$ from `work-and-energy`, and $\vec p = m\vec v$.

**Mathematical assumptions.** Constant mass, non-relativistic speeds, scalar 1D treatment (for the vector form, $K = p^2/(2m)$ uses the *magnitude* of $\vec p$).

**Step-by-step algebra.**

1. From $\vec p = m\vec v$: $v = p/m$.
2. Substitute: $\displaystyle K = \frac12 m\left(\frac{p}{m}\right)^2 = \frac12\frac{p^2}{m}$.
3. Hence $p = \sqrt{2mK}$ and, symmetrically, $K = p^2/(2m)$.

**Final expression.** $\boxed{K = \dfrac{p^2}{2m}}$

**Physical interpretation.** Momentum and kinetic energy are *different* invariants for the same body: momentum is linear in $v$, kinetic energy is quadratic. This is the algebraic root of the lecture's favourite illustration — balls with equal $p$ ($2.0$ kg·m/s) have very different $K$ ($4.0$ J vs $20$ J) because the lighter one carries the same $p$ at five times the speed. It also explains why an elastic collision conserves *both* $p$ and $K$ only in 1D, whereas in 2D it conserves the *vector* $\vec p$ and the *scalar* $K$ but not the components of either.

**Where the derivation breaks down.** Relativistically $p = \gamma mv$ and $K = (\gamma-1)mc^2$; the formula $p^2/2m$ is then wrong. It also breaks for a variable-mass body (the mass in $p^2/2m$ is not a single well-defined value during a rocket burn).

### 4.4 Relative-velocity reversal for a 1D elastic collision (the "smart trick")

**Starting point.** Momentum conservation and kinetic-energy conservation for a head-on collision:

$$m_Av_{A1}+m_Bv_{B1} = m_Av_{A2}+m_Bv_{B2} \tag{1}$$
$$m_Av_{A1}^2+m_Bv_{B1}^2 = m_Av_{A2}^2+m_Bv_{B2}^2 \tag{2}$$

(the factors $\tfrac12$ are cancelled).

**Mathematical assumptions.** (i) 1D, head-on; (ii) perfectly elastic ($K$ conserved); (iii) isolated system (momentum conserved); (iv) the division in step 4 requires $v_{A2}\neq v_{A1}$ and $v_{B1}\neq v_{B2}$.

**Step-by-step algebra.**

1. Rearrange (1): $\;m_A(v_{A2}-v_{A1}) = m_B(v_{B1}-v_{B2})$.
2. Rearrange (2): $\;m_A(v_{A2}^2-v_{A1}^2) = m_B(v_{B1}^2-v_{B2}^2)$.
3. Factor both differences of squares: $\;m_A(v_{A2}-v_{A1})(v_{A2}+v_{A1}) = m_B(v_{B1}-v_{B2})(v_{B1}+v_{B2})$.
4. Divide by the result of step 1 (the common factor $m_A(v_{A2}-v_{A1}) = m_B(v_{B1}-v_{B2})$): $\;v_{A2}+v_{A1} = v_{B1}+v_{B2}$.
5. Rearrange: $\;v_{A1}-v_{B1} = -(v_{A2}-v_{B2})$, equivalently $v_{B2}-v_{A2} = -(v_{B1}-v_{A1})$.

**Final expression.** $\boxed{v_{A1}-v_{B1} = -(v_{A2}-v_{B2})}$ — "the relative speed of approach equals the relative speed of separation, with the opposite sign."

**Physical interpretation.** Elasticity is equivalent to saying that the *relative* motion is simply reversed. The CM velocity is unchanged by the collision, so the entire story is: each body keeps its CM-frame velocity magnitude but flips its sign. Equivalently, the pair behaves as if they passed through each other and swapped labels — the "ghost particle" picture, which is exactly the "sign flip" statement the F2026 deck makes about the CM frame.

**Where the derivation breaks down.** Step 4 divides by the change in velocity; if the collision is trivial (no relative motion, $v_{A1}=v_{B1}$ and $v_{A2}=v_{B1}$) the identity is not obtained this way. More importantly, the identity is **false** for a non-elastic collision: with $e\neq1$ the correct statement is $v_{A2}-v_{B2} = -e\,(v_{A1}-v_{B1})$. And in 2D it does not hold component-wise along an arbitrary axis; only the *normal* (line-of-centres) component satisfies it.

### 4.5 Closed-form final velocities for a 1D elastic collision

**Starting point.** The momentum equation (1) and the relative-velocity identity from §4.4.

**Mathematical assumptions.** As §4.4, plus $m_A+m_B \neq 0$ (automatic).

**Step-by-step algebra.**

1. From the identity, $v_{B2} = v_{A2} + (v_{A1}-v_{B1})$.
2. Substitute into (1): $m_Av_{A2} + m_B\bigl(v_{A2}+v_{A1}-v_{B1}\bigr) = m_Av_{A1}+m_Bv_{B1}$.
3. Collect $v_{A2}$: $(m_A+m_B)v_{A2} = m_Av_{A1}+m_Bv_{B1}-m_Bv_{A1}+m_Bv_{B1}$.
4. Divide: $\displaystyle v_{A2} = \frac{(m_A-m_B)v_{A1}+2m_Bv_{B1}}{m_A+m_B}$.
5. By the mirror argument (or by using $v_{A2} = v_{B2}-(v_{A1}-v_{B1})$): $\displaystyle v_{B2} = \frac{2m_Av_{A1}+(m_B-m_A)v_{B1}}{m_A+m_B}$.

**Final expression.** $\boxed{v_{A2}=\frac{(m_A-m_B)v_{A1}+2m_Bv_{B1}}{m_A+m_B},\qquad v_{B2}=\frac{2m_Av_{A1}+(m_B-m_A)v_{B1}}{m_A+m_B}}$

**Physical interpretation.** Two limit checks that students must be able to do in their head:

- $m_A=m_B$: $v_{A2}=v_{B1}$ and $v_{B2}=v_{A1}$ — **equal masses exchange velocities**.
- $m_B\gg m_A$ (bowling ball struck by a ping-pong ball): $v_{B2}\to 2v_{A1}$, $v_{A2}\to -v_{A1}$ — the heavy body moves as if the light one bounced off a wall.

**Where the derivation breaks down.** It is specific to 1D elastic collisions. For an inelastic collision replace the identity by the COR relation and the result is different (e.g. sticking gives $v_f = \frac{m_Av_{A1}+m_Bv_{B1}}{m_A+m_B}$). For an *explosion* the sign structure is the same algebra but $K$ increases, so the identity of §4.4 does not apply and the outcome is not determined by momentum alone.

### 4.6 Perfectly inelastic collision: common velocity, energy loss, restitution

**Starting point.** Momentum conservation with the constraint that the bodies stick: $v_{A2}=v_{B2}=v_f$.

**Mathematical assumptions.** (i) Isolated system; (ii) bodies stick, so one common velocity; (iii) 1D for the scalar algebra.

**Step-by-step algebra.**

1. Momentum: $m_Av_{A1}+m_Bv_{B1} = (m_A+m_B)v_f$, so $\displaystyle v_f = \frac{m_Av_{A1}+m_Bv_{B1}}{m_A+m_B}$.
2. Kinetic energy before: $K_i = \tfrac12 m_Av_{A1}^2+\tfrac12 m_Bv_{B1}^2$.
3. Kinetic energy after: $K_f = \tfrac12(m_A+m_B)v_f^2 = \frac{(m_Av_{A1}+m_Bv_{B1})^2}{2(m_A+m_B)}$.
4. Ratio: $\displaystyle \frac{K_f}{K_i} = \frac{(m_Av_{A1}+m_Bv_{B1})^2}{(m_A+m_B)\left(m_Av_{A1}^2+m_Bv_{B1}^2\right)}$.
5. Rewrite the numerator as the CM decomposition. Let $v_{\text{CM}} = \frac{m_Av_{A1}+m_Bv_{B1}}{m_A+m_B}$ and $v_{\text{rel}} = v_{A1}-v_{B1}$. Then $m_Av_{A1}^2+m_Bv_{B1}^2 = Mv_{\text{CM}}^2+\mu v_{\text{rel}}^2$ with $\mu = \frac{m_Am_B}{m_A+m_B}$, and $(m_Av_{A1}+m_Bv_{B1})^2 = M^2v_{\text{CM}}^2$, i.e. $\tfrac12m_Av_{A1}^2+\tfrac12m_Bv_{B1}^2 = \tfrac12Mv_{\text{CM}}^2+\tfrac12\mu v_{\text{rel}}^2$ and $K_f=\tfrac12Mv_{\text{CM}}^2$.
6. Therefore $\displaystyle \frac{K_f}{K_i} = \frac{Mv_{\text{CM}}^2}{Mv_{\text{CM}}^2+\mu v_{\text{rel}}^2}$ and the energy lost is $\displaystyle \Delta K = K_i-K_f = \frac{\mu v_{\text{rel}}^2}{2}$.
7. Generalising to a coefficient of restitution $e$ (1D, two bodies): the final relative speed is $e$ times the initial relative speed, so the surviving CM-frame energy is $e^2\mu v_{\text{rel}}^2/2$ and $\displaystyle \Delta K = -\frac{\mu v_{\text{rel}}^2}{2}(1-e^2)$.

**Final expression.** $\boxed{v_f=\frac{m_Av_{A1}+m_Bv_{B1}}{m_A+m_B}},\qquad \boxed{\Delta K = -\frac{\mu v_{\text{rel}}^2}{2}(1-e^2)}$

**Physical interpretation.** A sticking collision does not destroy the CM kinetic energy $Mv_{\text{CM}}^2/2$ — that part is untouched. It destroys the *relative* kinetic energy $\mu v_{\text{rel}}^2/2$, which is exactly the energy of the internal relative motion; it goes into deformation, heat and sound. This is the physical content of "the collision converts relative motion into internal energy".

**Where the derivation breaks down.** Step 1 requires the bodies to stick (or to have a specified $e$); if the bodies separate with a relative speed, momentum alone does not fix the outcome. Step 5's CM decomposition requires constant masses and a two-body system.

### 4.7 Two-body energy split (fusion / decay)

**Starting point.** A single incoming particle of mass $m_{\text{tot}}$ splits into two products of masses $m_1$ and $m_2$ with total mass $m_1+m_2 = m_{\text{tot}}$.

**Mathematical assumptions.** (i) The parent is at rest in the chosen frame, so by momentum conservation the two products have **equal and opposite** momenta $\lvert\vec p_1\rvert=\lvert\vec p_2\rvert=p$; (ii) non-relativistic kinetic energy $K=p^2/2m$; (iii) no external impulse during the split.

**Step-by-step algebra.**

1. Momentum conservation in the parent rest frame: $\vec p_1+\vec p_2 = 0 \Rightarrow \vec p_2 = -\vec p_1$, and $\lvert\vec p_1\rvert=\lvert\vec p_2\rvert=p$.
2. Kinetic energy of product $i$: $K_i = \frac{p^2}{2m_i}$.
3. Therefore $\displaystyle \frac{K_1}{K_2} = \frac{m_2}{m_1}$, i.e. $K_1:K_2 = \frac{1}{m_1}:\frac{1}{m_2}$.
4. Fractions of the total kinetic energy: $\displaystyle f_1 = \frac{K_1}{K_1+K_2} = \frac{m_2}{m_1+m_2}$, $\displaystyle f_2 = \frac{m_1}{m_1+m_2}$.
5. The velocities are $v_1 = p/m_1$, $v_2 = p/m_2$: the lighter product moves faster, in inverse proportion to its mass.

**Final expression.** $\boxed{K_1:K_2 = m_2:m_1,\qquad f_1 = \frac{m_2}{m_1+m_2}}$

**Physical interpretation.** The kinetic energy is *not* shared in proportion to mass; it is shared in inverse proportion to mass, because the momentum — not the speed — is what is equal. A heavy product is a slow, heavy "carry" of the momentum; a light product is a fast "runner" of the same momentum.

**Where the derivation breaks down.** It fails when the parent is *not* at rest (then the products do not have equal momenta in the lab frame and one must first go to the CM frame), and it fails relativistically, where the relativistic energy–momentum relation replaces $p^2/2m$. It also says nothing about *how* the energy is shared if the two-body final state is not the only possible one.

### 4.8 Centre-of-mass kinematics and the CM-frame elastic collision

**Starting point.** $\vec r_{\text{CM}} = \frac{\sum m_i\vec r_i}{M}$ with $M = \sum m_i$, and $\vec P = \sum m_i\vec v_i$.

**Mathematical assumptions.** Constant masses; Newtonian mechanics; an inertial frame; for part (b), isolated two-body system with a perfectly elastic collision.

**Step-by-step algebra — part (a): the CM equations of motion.**

1. Differentiate: $\displaystyle \vec v_{\text{CM}} = \frac{\sum m_i\vec v_i}{M} = \frac{\vec P}{M}$.
2. Differentiate again: $\displaystyle M\vec a_{\text{CM}} = \frac{\mathrm d\vec P}{\mathrm dt} = \sum_i \vec F_i$.
3. By Newton's 3rd law the internal forces occur in equal-and-opposite pairs, so $\sum_i\vec F_i = \sum\vec F_{\text{ext}}$.

**Step-by-step algebra — part (b): elastic collision in the CM frame.**

4. Go to the CM frame, where $\vec P' = 0$ and hence $\vec v'_{A1}+\frac{m_B}{m_A}\vec v'_{B1}=0$, i.e. $\vec v'_{B1}=-\frac{m_A}{m_B}\vec v'_{A1}$.
5. Momentum conservation in the CM frame: $m_A\vec v'_{A1}+m_B\vec v'_{B1}=m_A\vec v'_{A2}+m_B\vec v'_{B2}=0$, so again $\vec v'_{B2}=-\frac{m_A}{m_B}\vec v'_{A2}$.
6. Energy conservation: $m_Av_{A1}'^2+m_Bv_{B1}'^2=m_Av_{A2}'^2+m_Bv_{B2}'^2$. Substitute step 4/5 ($m_Bv_{B'}^2=\frac{m_A^2}{m_B}v_{A'}^2$): $m_A\left(1+\frac{m_A}{m_B}\right)v_{A1}'^2 = m_A\left(1+\frac{m_A}{m_B}\right)v_{A2}'^2$, hence $v_{A2}'^2=v_{A1}'^2$.
7. So $v_{A2}'=\pm v_{A1}'$. The **plus** sign means "nothing happened"; the physical branch of an elastic collision is the **minus** sign: $\vec v'_{A2}=-\vec v'_{A1}$, and likewise $\vec v'_{B2}=-\vec v'_{B1}$.
8. Transform back: $\vec v_{A2}=\vec v_{\text{CM}}-\frac{m_B}{M}(v_{A1}-v_{B1})$ (with the 1D sign convention), which reproduces §4.5.

**Final expression.** $\boxed{\vec v_{\text{CM}}=\frac{\vec P}{M},\quad M\vec a_{\text{CM}}=\sum\vec F_{\text{ext}},\quad \vec v'_{A2}=-\vec v'_{A1}\ \text{(elastic, CM frame)}}$

**Physical interpretation.** In the CM frame the collision is trivial: the two particles reverse. All the apparent complexity of the lab frame comes from adding the common CM velocity back. The F2026 deck's summary — "In the CM reference frame, particles simply change the sign of their velocities" — is exactly step 7.

**Where the derivation breaks down.** If the system is not isolated, $\vec v_{\text{CM}}$ accelerates (step 2 gives a non-zero $\sum\vec F_{\text{ext}}$) and the "sign flip" conclusion of step 7 no longer holds. The CM frame is inertial only if the net external force is zero; if it is not, the CM frame is a *pseudo*-frame and fictitious forces must be added.

### 4.9 Two-dimensional elastic collision of equal masses: perpendicularity and the impact parameter

**Starting point.** Momentum conservation in vector form for two equal masses $m$: $\vec p_{A1} = \vec p_{A2}+\vec p_{B2}$, with $\vec p = m\vec v$.

**Mathematical assumptions.** (i) Equal masses $m_A=m_B=m$; (ii) perfectly elastic; (iii) frictionless contact so the impulse acts along the line of centres; (iv) 2D.

**Step-by-step algebra — part (a): perpendicularity.**

1. Square the momentum equation: $\lvert\vec p_{A1}\rvert^2 = \lvert\vec p_{A2}+\vec p_{B2}\rvert^2 = \lvert\vec p_{A2}\rvert^2+\lvert\vec p_{B2}\rvert^2+2\vec p_{A2}\cdot\vec p_{B2}$.
2. Elasticity with equal masses: $\tfrac12 m\lvert\vec v_{A1}\rvert^2 = \tfrac12m\lvert\vec v_{A2}\rvert^2+\tfrac12m\lvert\vec v_{B2}\rvert^2$, and since $\vec p = m\vec v$ with the same $m$, $\lvert\vec p_{A1}\rvert^2=\lvert\vec p_{A2}\rvert^2+\lvert\vec p_{B2}\rvert^2$.
3. Substitute step 2 into step 1: $2\vec p_{A2}\cdot\vec p_{B2}=0$, so $\vec p_{A2}\cdot\vec p_{B2}=0$.
4. Because both momenta carry the same mass factor, $\vec v_{A2}\cdot\vec v_{B2}=0$: the outgoing velocities are perpendicular.

**Step-by-step algebra — part (b): normal/tangential decomposition and the impact parameter.**

5. Let the line of centres at contact be the $x$-axis (the normal) and $y$ the tangential direction. The contact impulse is along $x$, so the tangential momenta are individually unchanged: $m v_{Ay1}=m v_{Ay2}$ and $m v_{By1}=m v_{By2}$.
6. For the special case "B initially at rest", $v_{B1}=0$, and let $\alpha$ be the angle between A's incoming velocity and the normal. Then A's incoming tangential velocity is $v_{A1}\sin\alpha$ and its normal component is $v_{A1}\cos\alpha$.
7. Equal masses and an elastic collision exchange the *normal* momenta while keeping the tangential momenta with their original owners, so $v_{B2}=v_{A1}\cos\alpha$ along the normal and $v_{A2}=v_{A1}\sin\alpha$ perpendicular to it.
8. The angle $\alpha$ is set by the impact parameter $b$; for a hard-sphere model $b = R_A+R_B$ gives a central collision ($\alpha=90^\circ$, pure normal exchange) and $b\to0$ gives a grazing collision.

**Final expression.** $\boxed{\vec v_{A2}\cdot\vec v_{B2}=0},\qquad \boxed{v_{B2}=v_{A1}\cos\alpha,\; v_{A2}=v_{A1}\sin\alpha}$

**Physical interpretation.** The 90° rule is the course's most famous visual: in a real billiards break, the object ball and the cue ball leave at 90° — and the deck notes the idealisation, because in reality the angle is *smaller* than 90° due to non-elasticity, rolling, and table friction.

**Where the derivation breaks down.** Step 3 requires equal masses — for unequal masses the outgoing angle is not 90° (the general result keeps an extra $\cos\theta$ term). Step 5 requires frictionless contact; with friction the tangential momentum changes and the ball acquires spin. And the whole analysis ignores rotation: a real billiard ball slides before it rolls, and the rolling energy comes out of the translational kinetic energy.

---

## 5. Problem categories

Ten categories cover every collision problem the course has examined. Each is stated as a *recognition cue* → *method* → *solution skeleton* → *verification*, with the trap that the category is designed to catch.

### PC-1 — Elastic head-on (1D) collision, unequal masses

**Recognition.** The statement contains "elastic" (or "spring", "bounce back") and the geometry is one-dimensional. Two unknown final velocities, two conservation laws.

**Method.** Momentum + kinetic energy, but use the *relative-velocity* form of the energy equation: $u_A-u_B = -(v_A-v_B)$, which turns the two equations into two linear ones.

**Solution steps.** (1) Pick +x along A's initial motion; write $u_A=+u$, $u_B=-u$ with signs. (2) Momentum: $m_Au_A+m_Bu_B = m_Av_A+m_Bv_B$. (3) Energy in relative form: $u_A-u_B = -(v_A-v_B)$. (4) Solve the 2×2 linear system.

**Verification.** Check $p$ before = $p$ after, and $K$ before = $K$ after to 3 significant figures. Check the sign pattern: the heavier body ($4m$) ends up slower than the lighter one, and both end up moving *against* A's original direction, because the system's CM velocity is negative ($v_{\text{CM}}=-3u/5$).

**Common mistakes.** Using the 1D "equal masses exchange velocities" rule when the masses differ. Dropping the sign of $u_B$ and adding instead of subtracting. Forgetting that the answer for A can exceed $u$ (the lighter body is sped up by the heavier one).

**Exam link.** Chapter 9 Problem 8 (option **A**) and the **same problem verbatim** as 2017 August exam Q8 (key **A**); the same physics appears in 2019 May Q11 (elastic collision whose outcome sets a threshold for a vertical circle, key **D**).

**Worked example (official answer).** $m_A=m$ at $u_A=+u$; $m_B=4m$ at $u_B=-u$; elastic.
Momentum: $mu-4mu = mv_A+4mv_B \Rightarrow -3u = v_A+4v_B$.
Relative velocity: $u-(-u) = -(v_A-v_B) \Rightarrow v_A-v_B=-2u$.
Substituting $v_A=-3u-4v_B$ gives $-3u-4v_B-v_B=-2u \Rightarrow v_B=-u/5$, and $v_A=-3u+\tfrac45u=-\tfrac{11}{5}u$.
**Official answer: option A, $v_A=-\tfrac{11}{5}u$, $v_B=-\tfrac15u$.**

### PC-2 — Perfectly inelastic (sticking) collision

**Recognition.** "Stick together", "Velcro", "clay", "snow", "the bodies move as one" → one common final velocity, so momentum conservation is enough to find it, and the kinetic-energy fraction is a second, separate question.

**Method.** Momentum for the common velocity; then $K_f/K_i$ either from explicit energies or from the CM decomposition $K_i = \tfrac12 Mv_{\text{CM}}^2+\tfrac12\mu v_{\text{rel}}^2$.

**Solution steps.** (1) $v_f = \frac{m_Au_A+m_Bu_B}{m_A+m_B}$. (2) $K_f=\tfrac12(m_A+m_B)v_f^2$, $K_i=\tfrac12m_Au_A^2+\tfrac12m_Bu_B^2$. (3) Ratio.

**Verification.** $K_f/K_i$ must lie in $[0,1]$ and must be strictly less than 1 unless $u_A=u_B$. For masses $m$ and $4m$ at equal and opposite speeds the ratio is $9/25=0.36$ — a large loss, because the two bodies were approaching at $2u$ and end up moving together.

**Common mistakes.** Assuming the ratio is $1/2$ (equal masses) or $m_{\text{small}}/m_{\text{total}}$. Forgetting that the CM kinetic energy survives: the correct statement is that the *relative* kinetic energy is what is destroyed.

**Exam link.** Chapter 9 Problem 5 (option **B**) and the identical 2017 May exam Q7 (key **B**). Also 2017 August Q7 (runner/ground, swimmer/water; key **A+D+H+K**) asks the same "equal and opposite momentum, unequal kinetic energy" discrimination in a different disguise.

**Worked example (official answer).** $m_A=m$ at $u_A=+u$; $m_B=4m$ at $u_B=-u$; Velcro.
$v = \frac{mu+4m(-u)}{5m} = -\frac{3}{5}u$.
$K_i = \tfrac12mu^2+\tfrac12(4m)u^2 = \tfrac52mu^2$; $K_f = \tfrac12(5m)(\tfrac{3u}{5})^2 = \tfrac{9}{10}mu^2$.
$\dfrac{K_f}{K_i} = \dfrac{9/10}{5/2} = \dfrac{9}{25}$.
**Official answer: option B, $K_f/K_i = 9/25$ (and $v=-\tfrac35u$).**

### PC-3 — Internal interaction (spring) transferring momentum to two blocks

**Recognition.** "A compressed spring between two blocks on a smooth table", "not attached to either block", "the spring falls away". The system is the two blocks (+spring); the spring force is internal.

**Method.** Equal and opposite *impulses* from the spring force, so the two blocks receive equal and opposite momentum — but not equal kinetic energy.

**Solution steps.** (1) Draw the force diagram: $-F_{\text{spring}}$ on the small block, $+F_{\text{spring}}$ on the large one. (2) Integrate the spring force over the contact time for each block to get its impulse. (3) Momentum: $p_{2M} = -p_M$, so $2Mv_{2M} = -Mv_M$, i.e. $v_M=-2v_{2M}$. (4) Compare kinetic energies: $K_M = 2K_{2M}$.

**Verification.** Total momentum of the two blocks stays zero (the CM does not move). The lighter block always ends up with the larger speed and the larger kinetic energy.

**Common mistakes.** Saying the blocks receive equal *kinetic* energy because the spring force is equal. Treating the spring as an external force. Forgetting that the spring's own momentum is zero (it is at rest before and after), so the blocks' momenta must be equal and opposite.

**Exam link.** Chapter 9 Problem 3 (options **A and E**) and the identical 2017 May exam Q6 (key **A+E**). The 2025 June exam Q11 is the same set-up with numbers: 2.00 kg and 6.00 kg blocks, B observed at 1.00 m/s to the right, asking for A's speed (key **D**, 3.00 m/s — *not* the 1 m/s "equal speeds" trap).

**Worked example (official answer).** 2025 June exam Q11: $m_A = 2.00$ kg, $m_B = 6.00$ kg, $v_B = 1.00$ m/s to the right, spring not attached.
Momentum: $0 = m_Av_A + m_Bv_B \Rightarrow v_A = -\frac{6.00\times1.00}{2.00} = -3.00$ m/s.
**Official answer: option D, speed of A = 3.00 m/s** (to the left).

### PC-4 — Projectile embedding in a block, followed by free flight

**Recognition.** "A bullet is shot into a block and stops", "the penetration occurs quickly", then a second question about how high the combined body rises. This is a **two-part** problem: an inelastic collision followed by projectile motion.

**Method.** Momentum for the impact (the penetration is fast, so the external impulse from gravity and the table normal is negligible during it); then energy for the rise (no external work other than gravity during the flight).

**Solution steps.** (1) $mv_1 = (m+M)v_2 \Rightarrow v_2 = \frac{m}{m+M}v_1$. (2) After the collision the system leaves the table with speed $v_2$ and rises to height $h$: $\tfrac12(m+M)v_2^2 = (m+M)gh \Rightarrow h = \frac{v_2^2}{2g} = \left(\frac{m}{m+M}\right)^2\frac{v_1^2}{2g}$.

**Verification.** $h < v_1^2/(2g)$ always (the bullet's energy is partly destroyed), with $h\to v_1^2/(2g)$ in the limit $m\gg M$.

**Common mistakes.** Applying energy conservation *through* the collision (it is inelastic). Using $g = 9.82$ without saying so — the course default is $9.81\ \mathrm{m/s^2}$.

**Exam link.** Chapter 9 Problem 1 (official answer: $v_2=\frac{m}{m+M}v_1$, $h=\left(\frac{m}{m+M}\right)^2\frac{v_1^2}{2g}$). The Danish lecture deck's *ballistisk pendul* example is the pendulum analogue of the same two-stage structure.

### PC-5 — Bullet through one block into a second block

**Recognition.** "Passes completely through block $M_1$", "immediately afterwards impacts $M_2$", "thereafter travels with $M_2$". Two sequential collisions, two different elasticities.

**Method.** Write a momentum equation for *each* collision separately, with a consistent set of "before/after" situations, then solve the 2×2 system.

**Solution steps.** (1) Collision 1 (bullet + $M_1$): $mv = mv_1+M_1v_2$. (2) Collision 2 (bullet + $M_2$): $mv_1 = (m+M_2)v_2$. (3) Solve: $v_2 = \frac{m}{M_1+M_2+m}v$, and $v_1 = \frac{M_2+m}{M_1+M_2+m}v$.

**Verification.** Check $0<v_1<v$ (the bullet slows down but stays forward) and $v_2>0$. Check that the *total* momentum of bullet+$M_1$+$M_2$ is unchanged across the whole sequence: $mv = M_1v_2+(m+M_2)v_2$.

**Common mistakes.** Writing one combined equation and trying to solve for both unknowns. Forgetting that the bullet has *two* different velocities ($v$ before, $v_1$ between the collisions, and it is embedded afterwards).

**Exam link.** Chapter 9 Problem 6 (official answer: $v_1=\frac{M_2+m}{M_1+M_2+m}v$, $v_2=\frac{m}{M_1+M_2+m}v$).

### PC-6 — Impulse from a force–time graph

**Recognition.** A figure of $F$ versus $t$, a mass, an initial velocity, and a request for the speed at a later time.

**Method.** $v_f = v_0 + \frac{1}{m}\int_0^{t_f}F\,\mathrm dt$; compute the area under the graph as rectangles and triangles.

**Solution steps.** (1) Read the graph into pieces: constant segments (rectangles) and ramps (triangles). (2) Sum the signed areas. (3) Divide by $m$ and add to $v_0$.

**Verification.** The impulse has units N·s and the resulting $\Delta v$ has units m/s. Check that the sign of the area matches the sign of the velocity change. For a graph that is entirely above the axis, the speed increases monotonically.

**Common mistakes.** Taking the area under the axis as negative when the force is *below* the axis and the object is moving in +x. Using the *value* of $F$ at $t_f$ instead of the integral. Forgetting that the answer is a speed, so $|v_f|$ is wanted.

**Exam link.** Chapter 9 Problem 2 (option **D**). The lecture's own "grib bolde" comparison and the wall/racket example use the same idea; the Danish deck's worked example gives $F_{\text{av}} = 2.0$ kN for a 0.4 kg ball going from $+20$ m/s to $-30$ m/s in $0.01$ s and compares it with "one Airbus A220 engine: 100 kN".

**Worked example (official answer).** $m = 10.0$ kg, $v_0 = 10.0$ m/s, force graph = a $10$ N rectangle over 5 s plus a $10$ N triangle over 5 s.
$\int_0^{10}F\,\mathrm dt = 10\cdot5 + \tfrac12\cdot10\cdot5 = 75$ N·s.
$v_f = 10.0 + \frac{75}{10.0} = 17.5$ m/s.
**Official answer: option D, $v = 17.5$ m/s.**

### PC-7 — Average contact force during an impact

**Recognition.** A collision duration $\Delta t$ is given and the question asks for a *force*. The key move is to get $\Delta\vec p$ first and then divide by $\Delta t$.

**Method.** $\vec F_{\text{av}} = \Delta\vec p/\Delta t$, component-wise, using only the components the contact force can change.

**Solution steps.** (1) Identify the contact geometry: for a frictionless wall the force is purely along the normal. (2) Compute the initial and final normal momentum components. (3) For an elastic bounce off a fixed wall, the normal velocity reverses: $v_{2x} = -v_{1x}$. (4) $\lvert F_{\text{av}}\rvert = \lvert\Delta p_x\rvert/\Delta t$.

**Verification.** Order-of-magnitude check: 1.7 kN on a 0.1 kg ball is $1.7\times10^4$ m/s² — about 1700 g, i.e. an enormous acceleration over 1 ms, which is exactly why balls deform. The answer should scale as $1/\Delta t$.

**Common mistakes.** Using $F = ma$ with the *pre-collision* speed instead of the change in momentum (forgetting the sign reversal). Applying the momentum change in both $x$ and $y$ when the contact force has only one component. Using the angle from the wrong reference (the $60^\circ$ is measured from the wall, so the *normal* component is $v\sin60^\circ$).

**Exam link.** Chapter 9 Problem 4 (option **D**). Related: the Danish lecture's football-kick example (2D, $\Delta t = 0.01$ s) and the Wozniacki-return poll (contact time 0.004 s, correct answer A: $\Delta F_{\text{av},x}=0.5$ kN, $\Delta F_{\text{av},y}=0.1$ kN, 57.9 % of the class).

**Worked example (official answer).** $m = 0.1$ kg, $v = 10$ m/s, $60^\circ$ to the wall, elastic, $\Delta t = 1.0\times10^{-3}$ s.
$p_{1x} = -mv\sin60^\circ$; elastic bounce off a fixed wall gives $v_{2x} = -v_{1x}$, so $p_{2x} = +mv\sin60^\circ$.
$F_{\text{av}} = \frac{2mv\sin60^\circ}{\Delta t} = \frac{2\cdot0.1\cdot10\cdot0.866}{1.0\times10^{-3}} = 1.73\times10^3$ N.
**Official answer: option D, $F_{\text{av}} \approx 1.7\times10^3$ N.**

### PC-8 — Multi-stage collisions (three or more bodies)

**Recognition.** "A undergoes a central elastic collision with B; afterwards B undergoes a central completely inelastic collision with C". Each stage has its own classification; you must chain them.

**Method.** Solve stage 1 with PC-1, then feed its output into stage 2 with PC-2.

**Solution steps.** (1) Stage 1 (A–B, elastic, masses $m$ and $2m$, A at 9.0 m/s): $v_{A2}=-3.0$ m/s, $v_{B2}=+6.0$ m/s. (2) Stage 2 (B–C, perfectly inelastic, masses $2m$ and $m$): $2m\,v_{B2} = (2m+m)v_3 \Rightarrow v_3 = 4.0$ m/s.

**Verification.** Track the total momentum of all three blocks through both stages — it is unchanged. Check that after stage 1, $v_{B2}>v_{A1}$ in magnitude for a light body hitting a heavier one (here the heavier B goes *faster*: 6.0 > 9.0? no — 6.0 < 9.0, as expected for $m$ into $2m$).

**Common mistakes.** Treating the whole sequence as one collision and applying the elastic formula to stage 2. Forgetting that C is initially at rest and that stage 2's result is a *common* velocity.

**Exam link.** Chapter 9 Problem 9 (option **D**).

**Worked example (official answer).** $m_A=m$, $m_B=2m$, $m_C=m$; A at 9.0 m/s.
Stage 1: $v_{A2}=\frac{(m-2m)(9.0)}{3m}=-3.0$ m/s; $v_{B2}=\frac{2m(9.0)}{3m}=6.0$ m/s.
Stage 2: $v_3=\frac{2m\cdot6.0}{3m}=4.0$ m/s.
**Official answer: option D, the final speed of block C is 4.0 m/s.**

### PC-9 — Two-dimensional (vector) momentum

**Recognition.** Two bodies with velocity vectors at an angle to each other; a request for a *direction* as well as a magnitude, or a request for one body's outgoing velocity given the other's.

**Method.** Conserve momentum **component-wise** in a chosen $x$–$y$ frame, then form the magnitude with Pythagoras and the direction with $\tan^{-1}$.

**Solution steps.** (1) Choose axes (e.g. east = $+x$, north = $+y$). (2) Write $m_Av_{A1x}+m_Bv_{B1x}=(m_A+m_B)v_{2x}$ and the same for $y$. (3) Solve for $v_{2x}$, $v_{2y}$. (4) $\lvert\vec v_2\rvert = \sqrt{v_{2x}^2+v_{2y}^2}$, $\theta = \tan^{-1}(v_{2y}/v_{2x})$.

**Verification.** $p_x$ and $p_y$ are each separately conserved. If the answer for a 2D elastic collision of *equal masses* comes out at other than $90^\circ$ between the outgoing velocities, something is wrong.

**Common mistakes.** Adding speeds instead of velocity components ($25+20=45$ is the classic error; the correct magnitude is 15.6 m/s). Forgetting the direction is measured from the chosen $x$-axis. Applying the 1D "equal masses exchange velocities" rule in 2D.

**Exam link.** Chapter 9 Problem 7 (official answer: $v_{2x}=9.38$ m/s, $v_{2y}=12.5$ m/s, $\lvert v_2\rvert = 15.6$ m/s, $\theta = 53.1^\circ$) and Summer 2024 exam Q11 (key **B**), which asks which of five drawn velocity vectors belongs to particle B after an equal-mass oblique collision.

**Worked example (official answer).** Car A: 1500 kg east at 25.0 m/s; car B: 2500 kg north at 20.0 m/s; they stick.
$v_{2x}=\frac{1500\cdot25.0}{4000}=9.38$ m/s; $v_{2y}=\frac{2500\cdot20.0}{4000}=12.5$ m/s.
$\lvert v_2\rvert=\sqrt{9.38^2+12.5^2}=15.6$ m/s; $\theta=\tan^{-1}(12.5/9.38)=53.1^\circ$ north of east.
**Official answer: $v = 15.6$ m/s at $53.1^\circ$.**

### PC-10 — Two-body decay: how the kinetic energy splits

**Recognition.** A parent body splits into exactly two products, the parent is (approximately) at rest, and the question asks for the *energy* distribution.

**Method.** Equal and opposite momenta ⇒ equal $|p|$ ⇒ $K = p^2/2m$ ⇒ the energy share is *inversely* proportional to mass.

**Solution steps.** (1) $p_1 = p_2 = p$. (2) $K_1=p^2/(2m_1)$, $K_2=p^2/(2m_2)$. (3) $f_1 = \frac{K_1}{K_1+K_2}=\frac{m_2}{m_1+m_2}$.

**Verification.** The heavier product gets the *smaller* share of the energy and the smaller speed. The two fractions must add to 1.

**Common mistakes.** Splitting the energy in proportion to mass (the intuitive but wrong answer — this is the trap the exam option list is built around). Assuming the two products get equal energy.

**Exam link.** 2025 June exam Q12 (key **D**).

**Worked example (official answer).** Deuterium + tritium → helium ion (mass $4m_n$) + neutron (mass $m_n$); the reactants' velocities are neglected, so the products have equal and opposite momenta.
$K_{\text{He}}/K_n = m_n/(4m_n) = 1/4$, so $f_{\text{He}} = \frac{1}{5} = 20\%$ and $f_n = 80\%$.
**Official answer: option D, the helium ion gets 20 % and the neutron 80 %.**

---

## 6. Common misconceptions and traps

1. **"Momentum is conserved because no force acts during the collision."** *Why wrong:* enormous forces act during the collision — they are the collision. *Correct:* the internal forces are equal and opposite, so they cancel in the *sum* over the system; momentum conservation is a statement about a system, not about a body.
2. **Confusing "impulse" (Danish *impuls*) with "momentum" (Danish *bevægelsesmængde*).** *Why wrong:* in Danish, *impuls* means momentum ($p=mv$) and *kraftens impuls* means impulse ($J=\Delta p$). *Correct:* the Lecture 10 terminology table is explicit; momentum is $mv$, impulse is $\int F\,\mathrm dt$.
3. **"Equal momentum implies equal kinetic energy."** *Why wrong:* $K=p^2/2m$, so at fixed $p$ the *lighter* body has *more* kinetic energy. *Correct:* the lecture's own example — two balls with $p = 2.0$ kg·m/s each but $K = 4.0$ J and $K = 20$ J.
4. **"A harder collision means a bigger impulse."** *Why wrong:* for a car brought to rest, the impulse is set by $\Delta p$ and is the same whether the obstacle is a wall or a gelatine tank (66 % of the class got this right in the lecture poll). *Correct:* what changes is the *average force*, $F_{\text{av}}=\Delta p/\Delta t$, because $\Delta t$ changes.
5. **"In an elastic collision the two bodies exchange velocities."** *Why wrong:* that is true *only* for equal masses. *Correct:* for $m$ into $2m$ at $u$, $v_A=-u/3$, $v_B=2u/3$.
6. **"Momentum is a scalar."** *Why wrong:* it is a vector; in 1D its sign carries the direction. *Correct:* $p_{M}=-2v_{2M}$ in Chapter 9 Problem 3 — equal magnitude, opposite sign.
7. **"Kinetic energy is conserved in every collision."** *Why wrong:* only in a perfectly elastic collision. *Correct:* momentum is conserved in *every* isolated collision; $K$ is conserved only in the elastic case.
8. **"The heavier object ends up moving faster."** *Why wrong:* the lighter object is the one that is sped up (or reversed). *Correct:* in the $m$ vs $4m$ elastic collision, the light block reaches $11u/5$ backwards while the heavy one moves at $u/5$ backwards.
9. **"Momentum is conserved in all situations."** *Why wrong:* a rough table or a long collision on a ramp delivers a non-zero external impulse. *Correct:* $\Delta\vec P = \int\vec F_{\text{ext}}\mathrm dt$; conservation requires the external impulse to be negligible compared with the internal one.
10. **"The wall does not move, so the ball's momentum does not change."** *Why wrong:* the wall is part of the Earth, whose momentum change is spread over $6\times10^{24}$ kg. *Correct:* the wall's momentum change is not zero, just negligible for the wall — and the ball's momentum *does* change.
11. **"In a 2D collision, each velocity component is conserved."** *Why wrong:* only the *total vector* $\vec p$ is conserved. *Correct:* for an equal-mass elastic collision the *total* $K$ and the *total* $\vec p$ are conserved, and the outgoing velocities are perpendicular (Summer 2024 Q11's trap).
12. **"The centre of mass is the geometric centre / the heaviest object."** *Why wrong:* it is the mass-weighted average position $\vec r_{\text{CM}}=\sum m_i\vec r_i/M$. *Correct:* for uniform mass distribution it coincides with the geometric centre; otherwise it lies nearer the heavier body but never at it.
13. **"Two equal masses always bounce off at 90°."** *Why wrong:* that is the idealised elastic, frictionless, spin-free result. *Correct:* real billiard balls leave at *less* than 90° because of non-elasticity, rolling and table friction — the Danish deck says so explicitly.
14. **"Momentum conservation depends on the reference frame."** *Why wrong:* it does not. *Correct:* $\vec P$ transforms between frames exactly like any other momentum, so $\vec P_2-\vec P_1=0$ holds in every inertial frame. (Kinetic energy *does* depend on the frame.)
15. **"The impulse is the force."** *Why wrong:* the impulse is the *time integral* of the force; it has units N·s, not N. *Correct:* $\vec J=\int\vec F\,\mathrm dt=\Delta\vec p$, and $F_{\text{av}}=\vec J/\Delta t$.
16. **"An explosion conserves energy so it cannot create kinetic energy."** *Why wrong:* in an explosion the *internal* energy of the system is converted into kinetic energy of the fragments, so $K_f>K_i$ while momentum is still conserved. *Correct:* the formula booklet lists "explosion: $K_f>K_i$" as a third case alongside elastic and inelastic.

---

## 7. Calculator specifications

Five calculators, all built with `Phys.calculator(spec)` per `project/docs/CONVENTIONS.md` §6. Universal rules applied to every one of them: (i) `solve()` performs its own physical validation **first**, because the headless harness calls `solve(values)` directly with the first numeric field set to `-123456789` and expects `{error}`; (ii) the physically-positive quantity (a mass, a time) is therefore the **first** field; (iii) every number in `steps` is recomputed from the entered inputs — no pre-baked answers; (iv) every calculator ends with a verification step; (v) `min`/`max` are declared on the fields for the browser UI *and* duplicated as explicit `if` guards inside `solve()`.

### C1 — `elastic-1d-final-velocities`

| Property | Specification |
|---|---|
| **Title** | Elastic 1D collision — final velocities |
| **Governing equation** | $m_Av_{A1}+m_Bv_{B1}=m_Av_{A2}+m_Bv_{B2}$ and $\tfrac12m_Av_{A1}^2+\tfrac12m_Bv_{B1}^2=\tfrac12m_Av_{A2}^2+\tfrac12m_Bv_{B2}^2$, solved in the linear form $v_{A1}-v_{B1}=-(v_{A2}-v_{B2})$ |
| **Unknown solved** | $v_{A2}$ and $v_{B2}$ (signed, m·s⁻¹), plus the CM velocity $v_{\text{CM}}$ and the final KE ratio $K_2/K_1$ (both as displayed extras) |
| **Fields** | `mA` "Mass A" kg, default 1.0, step 0.1, range $0 < m_A \le 10^4$; `mB` "Mass B" kg, default 4.0, step 0.1, range $0 < m_B \le 10^4$; `uA` "Velocity A before" m·s⁻¹, default 1.0, step 0.5, range $-10^3 \le u_A \le 10^3$; `uB` "Velocity B before" m·s⁻¹, default -1.0, step 0.5, range $-10^3 \le u_B \le 10^3$ |
| **Solve algorithm** | 1) Momentum: `mA*uA + mB*uB = mA*vA + mB*vB`. 2) Relative velocity: `uA - uB = -(vA - vB)` ⇒ `vA - vB = -(uA-uB)`. 3) Substitute `vB = vA + (uA-uB)` into the momentum equation ⇒ `(mA+mB)*vA = (mA-mB)*uA + 2*mB*uB` ⇒ `vA`. 4) `vB = vA + (uA-uB)`. 5) `vCM = (mA*uA+mB*uB)/(mA+mB)`. 6) `K2/K1` from the two energies. |
| **Validation rules (all inside `solve()`)** | `if (!isFinite(v.mA) \|\| v.mA <= 0) return {error:"Mass A must be a positive number."}`; `if (!isFinite(v.mB) \|\| v.mB <= 0) return {error:"Mass B must be a positive number."}`; `if (!isFinite(v.uA) \|\| Math.abs(v.uA) > 1e3) return {error:"Velocity A must lie between -1000 and 1000 m/s."}`; same bound for `uB`. A **zero relative speed** (`uA === uB`) is *not* an error — return `result` "No collision: both bodies keep their velocity" with a `warning`, because that is the physical limit of the relative-velocity identity (§4.4). |
| **Intermediate steps displayed** | (a) momentum equation with the numbers substituted; (b) relative-velocity equation and its solution; (c) the two solved velocities; (d) the CM velocity and the check $v_{A2}-v_{\text{CM}} = -(v_{A1}-v_{\text{CM}})$; (e) verification of $\Delta p = 0$ and $\Delta K = 0$ in SI units; (f) the special-case line: equal masses ⇒ velocities exchanged. |
| **Method explanation** | Two conservation laws, but the energy law is used in its *linear* relative-velocity form so that the system is solved by ordinary algebra rather than by squaring. State that the identity $u_A-u_B=-(v_A-v_B)$ is valid **only** for a 1D elastic collision and explain in one sentence why: the relative motion is reversed. |
| **Verification** | `Δp = mA*uA+mB*uB - (mA*vA+mB*vB)` must be 0 to within $10^{-9}$ kg·m·s⁻¹, and `ΔK` 0 to within $10^{-9}$ J; both differences are printed. Also print the limit check for $m_B \gg m_A$: `vB ≈ 2*uA`. |
| **Worked test case** | `mA = 1.0`, `mB = 4.0`, `uA = 1.0`, `uB = -1.0` (the chapter-9 Problem-8 geometry with $u = 1$ m/s): momentum gives $-3u = v_A+4v_B$; the relative-velocity equation gives $v_A-v_B=-2u$; the solution is $v_A = -2.2$ m/s, $v_B = -0.2$ m/s, i.e. $v_A = -\tfrac{11}{5}u$, $v_B = -\tfrac15u$ — **the official Chapter 9 Problem 8 answer, option A**. |

### C2 — `sticking-collision-energy-split`

| Property | Specification |
|---|---|
| **Title** | Sticking (perfectly inelastic) collision — common velocity and energy loss |
| **Governing equation** | $m_Av_{A1}+m_Bv_{B1}=(m_A+m_B)v_f$ and $K_f/K_i = \dfrac{(m_Av_{A1}+m_Bv_{B1})^2}{(m_A+m_B)(m_Av_{A1}^2+m_Bv_{B1}^2)}$ |
| **Unknown solved** | $v_f$ (signed, m·s⁻¹), $K_f/K_i$ (dimensionless), the energy lost $\Delta K = K_i-K_f$ (J), and $v_{\text{CM}}$ |
| **Fields** | `mA` "Mass A" kg, default 1.0, step 0.1, range $0 < m_A \le 10^4$; `mB` "Mass B" kg, default 4.0, step 0.1, range $0 < m_B \le 10^4$; `uA` "Velocity A before" m·s⁻¹, default 1.0, step 0.5, range $-10^3 \le u_A \le 10^3$; `uB` "Velocity B before" m·s⁻¹, default -1.0, step 0.5, range $-10^3 \le u_B \le 10^3$ |
| **Solve algorithm** | 1) `vCM = (mA*uA+mB*uB)/(mA+mB)`; `vRel = uA-uB`; `mu = mA*mB/(mA+mB)`. 2) `vf = vCM` (the sticking condition makes the final velocity *identical* to the CM velocity — this is the physically transparent route). 3) `Ki = 0.5*mA*uA*uA + 0.5*mB*uB*uB`; `Kf = 0.5*(mA+mB)*vf*vf`. 4) `ratio = Kf/Ki`; `dK = Ki-Kf`. 5) Cross-check `dK` against the CM decomposition `0.5*mu*vRel*vRel`. |
| **Validation rules** | `mA <= 0` ⇒ `{error:"Mass A must be a positive number."}`; `mB <= 0` ⇒ `{error:"Mass B must be a positive number."}`; `|uA| > 1e3` or `|uB| > 1e3` ⇒ `{error:"Velocities must lie between -1000 and 1000 m/s."}`; **`Ki === 0`** (both bodies at rest) ⇒ `{error:"Both bodies are at rest, so there is no kinetic energy to compare."}` — the ratio would be 0/0. |
| **Intermediate steps displayed** | (a) $v_f$ from momentum, with the substitution; (b) $K_i$ term by term; (c) $K_f$; (d) the ratio; (e) the CM decomposition $K_i=\tfrac12 Mv_{\text{CM}}^2+\tfrac12\mu v_{\text{rel}}^2$ with the two pieces printed separately, and the statement that the *relative* piece is exactly what is destroyed; (f) verification that `dK` computed two ways agrees. |
| **Method explanation** | Explain why the CM velocity survives: the common final velocity *is* the CM velocity, so the CM kinetic energy is untouched and the loss is entirely the relative kinetic energy. State that this is why the energy ratio depends on the *approach speed* and not only on the masses. |
| **Verification** | Print `dK_direct` and `dK_CM` and check they agree to $10^{-9}$ J; assert $0 \le K_f/K_i \le 1$ and print a `warning` if the ratio is exactly 1 (no relative motion — nothing was lost). |
| **Worked test case** | `mA = 1.0`, `mB = 4.0`, `uA = 1.0`, `uB = -1.0`: $v_f = -0.6$ m/s ($= -\tfrac35u$), $K_i = 2.5$ J, $K_f = 0.9$ J, $K_f/K_i = 0.36 = \tfrac{9}{25}$, $\Delta K = 1.6$ J — **the official Chapter 9 Problem 5 answer, option B ($9/25$)**, and the identical 2017 May exam Q7 (key B). |

### C3 — `impulse-from-force-time`

| Property | Specification |
|---|---|
| **Title** | Impulse from a force–time graph |
| **Governing equation** | $\displaystyle v_f = v_0 + \frac{1}{m}\int_0^{t_f}F\,\mathrm dt$, with $F(t)$ a trapezoid: constant $F_0$ on $[0,t_1]$, then linear from $F_0$ to $F_2$ on $[t_1,t_2]$ |
| **Unknown solved** | the impulse $J$ (N·s), $v_f$ (m·s⁻¹), the average force $J/t_f$ (N) |
| **Fields** | `m` "Mass" kg, default 10.0, step 0.5, range $0 < m \le 10^4$; `v0` "Initial velocity" m·s⁻¹, default 10.0, step 0.5, range $-10^3 \le v_0 \le 10^3$; `F0` "Force plateau" N, default 10.0, step 1.0, range $-10^6 \le F_0 \le 10^6$; `F2` "Force at t = tf" N, default 0.0, step 1.0, range $-10^6 \le F_2 \le 10^6$; `t1` "End of plateau" s, default 5.0, step 0.5, range $0 \le t_1 \le 10^4$; `t2` "End of graph" s, default 10.0, step 0.5, range $0 < t_2 \le 10^4$ |
| **Solve algorithm** | 1) `area = F0*t1 + 0.5*(F0+F2)*(t2-t1)` (rectangle + trapezoid). 2) `J = area`. 3) `vf = v0 + J/m`. 4) `Fav = J/t2`. 5) Optionally report the time of maximum $F$. |
| **Validation rules** | `m <= 0` ⇒ `{error:"Mass must be a positive number."}`; `t2 <= 0` ⇒ `{error:"The end time must be positive."}`; `t1 > t2` ⇒ `{error:"The plateau must end before the graph ends (t1 ≤ t2)."}`; `t1 < 0` ⇒ `{error:"Times cannot be negative."}`; `|v0| > 1e3` ⇒ `{error:"Initial velocity must lie between -1000 and 1000 m/s."}`; `|F0| > 1e6` or `|F2| > 1e6` ⇒ `{error:"Forces must lie between -1e6 and 1e6 N."}`; `t2 - t1 < 0` ⇒ covered by the `t1 <= t2` guard. A **negative net impulse** is legal (the force graph may lie below the axis); it is reported, not rejected. |
| **Intermediate steps displayed** | (a) the rectangle contribution `F0*t1`; (b) the trapezoid contribution `(F0+F2)/2*(t2-t1)`; (c) the total impulse $J$; (d) `Δv = J/m`; (e) `vf = v0 + Δv`; (f) the average force; (g) the verification `Δp = m*(vf-v0)` equals `J`. |
| **Method explanation** | The area under an $F$–$t$ curve is the impulse; the impulse is the change of momentum; dividing by the mass gives the change of velocity. Explain why the *shape* of the curve matters only through its area, and why the average force is not the peak force. |
| **Verification** | Print `m*(vf-v0)` and `J` side by side and confirm they match to $10^{-9}$. If the force changes sign within the interval, print a `warning` that the net impulse is a difference of large areas and the result is sensitive to the graph reading. |
| **Worked test case** | `m = 10.0`, `v0 = 10.0`, `F0 = 10.0`, `F2 = 0.0`, `t1 = 5.0`, `t2 = 10.0`: area $=10\cdot5 + \tfrac12(10+0)(10-5)=75$ N·s, $v_f = 10 + 75/10 = 17.5$ m/s, $F_{\text{av}} = 7.5$ N — **the official Chapter 9 Problem 2 answer, option D (17.5 m/s)**. |

### C4 — `collision-average-force-wall`

| Property | Specification |
|---|---|
| **Title** | Average contact force in an oblique bounce off a fixed wall |
| **Governing equation** | $\vec F_{\text{av}} = \Delta\vec p/\Delta t$, with $v_{2x}=-v_{1x}$ for an elastic bounce off a fixed frictionless wall |
| **Unknown solved** | $\lvert F_{\text{av}}\rvert$ (N), the normal momentum change $\Delta p_x$ (kg·m·s⁻¹), and the impulse (N·s) |
| **Fields** | `m` "Ball mass" kg, default 0.1, step 0.01, range $0 < m \le 10^3$; `v` "Incident speed" m·s⁻¹, default 10.0, step 0.5, range $0 < v \le 10^3$; `theta` "Angle to the wall surface" °, default 60.0, step 1.0, range $0 < \theta \le 90$; `dt` "Contact time" s, default 0.001, step 0.0001, range $10^{-6} \le \Delta t \le 10$ |
| **Solve algorithm** | 1) Normal component of the incident velocity: `v1x = -v*sin(theta)` (the $x$-axis is the wall normal; the ball approaches in $-x$). 2) Elastic, fixed wall ⇒ `v2x = -v1x`. 3) `dp = m*(v2x - v1x)`. 4) `Fav = dp/dt`; `J = dp`. |
| **Validation rules** | `m <= 0` ⇒ `{error:"Ball mass must be a positive number."}`; `v <= 0` ⇒ `{error:"The incident speed must be positive."}`; `theta <= 0 \|\| theta > 90` ⇒ `{error:"The angle to the wall must satisfy 0° < θ ≤ 90°."}`; `dt < 1e-6` ⇒ `{error:"Contact time must be at least 1 µs."}`; `dt > 10` ⇒ `{error:"Contact time must be at most 10 s."}`; `v > 1000` ⇒ `{error:"The incident speed must not exceed 1000 m/s."}`; `m > 1000` ⇒ `{error:"The ball mass must not exceed 1000 kg."}` |
| **Intermediate steps displayed** | (a) `v1x = -v sin θ` and `v2x = -v1x`; (b) `p1x` and `p2x`; (c) `Δp = p2x - p1x`; (d) `F_av = Δp/Δt`; (e) the impulse; (f) verification: `Δp = F_av · Δt`. |
| **Method explanation** | The contact force is along the wall normal only, so only the normal momentum component changes; the tangential component is untouched because the collision is frictionless. Emphasise the angle convention: $\theta$ is measured **from the wall surface**, so the normal component is $v\sin\theta$ — this is the single most common source of a wrong factor of two. |
| **Verification** | Recompute `Fav*dt` and compare with `dp`; also print the resulting average acceleration `Fav/m` in units of $g$ (using $g=9.81$) as a sanity check on the plausibility of the impact. |
| **Worked test case** | `m = 0.1`, `v = 10`, `theta = 60`, `dt = 0.001`: $\Delta p = 2\cdot0.1\cdot10\cdot\sin60^\circ = 1.732$ kg·m·s⁻¹, $F_{\text{av}} = 1.73\times10^3$ N, $J = 1.732$ N·s, average acceleration $\approx 176\,g$ — **the official Chapter 9 Problem 4 answer, option D ($1.7\times10^3$ N)**. |

### C5 — `two-body-energy-split`

| Property | Specification |
|---|---|
| **Title** | Two-body decay — how the kinetic energy splits |
| **Governing equation** | $\vec p_1=-\vec p_2$ ⇒ $K_1:K_2 = \tfrac{1}{m_1}:\tfrac{1}{m_2}$ ⇒ $f_1=\dfrac{m_2}{m_1+m_2}$ |
| **Unknown solved** | the energy fractions $f_1, f_2$ (dimensionless), the speed ratio $v_1/v_2 = m_2/m_1$, and — if a total kinetic energy is given — the individual energies |
| **Fields** | `m1` "Mass of product 1" kg, default 4.0, step 0.1, range $0 < m_1 \le 10^4$; `m2` "Mass of product 2" kg, default 1.0, step 0.1, range $0 < m_2 \le 10^4$; `Ktot` "Total kinetic energy released" J, default 17.6e6*1.602e-19, step 1.0, range $0 \le K_{\text{tot}} \le 10^{12}$ |
| **Solve algorithm** | 1) `f1 = m2/(m1+m2)`, `f2 = 1-f1`. 2) `K1 = f1*Ktot`, `K2 = f2*Ktot`. 3) `v1/v2 = m2/m1` and, for a check, `v1 = sqrt(2*K1/m1)`, `v2 = sqrt(2*K2/m2)` — these must satisfy `m1*v1 = m2*v2`. |
| **Validation rules** | `m1 <= 0` ⇒ `{error:"Mass of product 1 must be a positive number."}`; `m2 <= 0` ⇒ `{error:"Mass of product 2 must be a positive number."}`; `m1 > 1e4` or `m2 > 1e4` ⇒ `{error:"Masses must not exceed 10 000 kg."}`; `Ktot < 0` ⇒ `{error:"The released energy cannot be negative."}`; `Ktot > 1e12` ⇒ `{error:"The released energy must not exceed 1e12 J."}`; `Ktot === 0` ⇒ return the fractions with a `warning` "No energy released: the speeds are indeterminate", because $v=p/m$ cannot be reconstructed from $K=0$. |
| **Intermediate steps displayed** | (a) the momentum statement $\vec p_1 = -\vec p_2$; (b) $K_i = p^2/(2m_i)$; (c) the ratio $K_1/K_2 = m_2/m_1$; (d) the fractions $f_1, f_2$; (e) the individual energies; (f) the velocities and the momentum check $m_1v_1 \stackrel?= m_2v_2$. |
| **Method explanation.** | The *momentum* is shared equally, not the energy; because $K\propto 1/m$ at fixed $p$, the lighter product carries more of the energy. Give the fusion-reactor instance (helium ion four times heavier than the neutron ⇒ 20 % / 80 %) as the canonical example. |
| **Verification** | Assert $f_1+f_2 = 1$ to within $10^{-12}$ and that $m_1v_1 - m_2v_2$ is 0 to within $10^{-9}$ kg·m·s⁻¹. |
| **Worked test case** | `m1 = 4.0` (helium ion), `m2 = 1.0` (neutron), `Ktot` default: $f_1 = 1/5 = 20\,\%$, $f_2 = 80\,\%$ — **the official 2025 June exam Q12 answer, option D (helium 20 %, neutron 80 %)**. |

---

## 8. Simulation specifications

Three simulations, all using `Phys.canvasStage(canvas, opts)` and `Phys.animate((dt,t)=>{}, ()=>{})` with a **fixed-timestep accumulator** (never a raw variable `dt`), per `project/docs/CONVENTIONS.md` §7. Every simulation shows a live numeric read-out in `.sim-readout`, labels axes with units, draws a legend, and compares the numerical result with the analytic solution.

### S1 — `sim-elastic-1d-collision`

**Purpose.** Make the elastic 1D collision legible as *three* simultaneous conservation statements (momentum, kinetic energy, and the relative-velocity reversal), and show why the laboratory frame and the CM frame tell the same story in different words.

**Governing equations.** $m_Av_{A1}+m_Bv_{B1}=m_Av_{A2}+m_Bv_{B2}$; $\tfrac12m_Av_{A1}^2+\tfrac12m_Bv_{B1}^2=\tfrac12m_Av_{A2}^2+\tfrac12m_Bv_{B2}^2$; $v_{A1}-v_{B1}=-(v_{A2}-v_{B2})$; $v_{\text{CM}}=(m_Av_{A1}+m_Bv_{B1})/(m_A+m_B)$.

**Model assumptions.** Point masses on a frictionless horizontal line; perfectly elastic contact (a spring-like contact is modelled so the collision is *animated*, not teleported); no rotation; no external force.

**Adjustable parameters (with ranges).** `mA` 0.1–20 kg (default 1.0); `mB` 0.1–20 kg (default 4.0); `uA` −20–20 m·s⁻¹ (default 3.0); `uB` −20–20 m·s⁻¹ (default −1.0); `e` coefficient of restitution 0–1 (default 1.0) — lowering `e` turns the same animation into an inelastic collision and the energy bar visibly drops; `frame` toggle *lab* | *CM*; `speed` 0.25–4× real time.

**Canvas drawing.** Two circles (radius proportional to $\sqrt{m}$, so the mass ratio is visible) on a horizontal track; each carries a velocity arrow of length ∝ speed with the numeric label; the CM position is marked with a cross labelled "CM"; a translucent bar under each body shows $m v$ (red, right of zero; blue, left) and a second bar shows $\tfrac12mv^2$; a wall at each end reflects nothing (the bodies pass through, as ghosts do, so the collision can repeat).

**Graphs.** Two small stacked plots to the right of the stage: (i) $v(t)$ for A and B across the collision (a smooth reversal for `e = 1`, a damped reversal for `e < 1`); (ii) the running totals $\sum p$ and $\sum K$ versus time, which must be **flat** across the collision — this is the simulation's central teaching point.

**Analytic comparison.** The integration uses a stiff spring contact ($F = k\,\delta$ with $k$ chosen so the contact lasts a few milliseconds); the plot overlays the **analytic** final velocities $v_{A2}, v_{B2}$ from §4.5 as horizontal dashed lines, and the read-out prints the numerical-vs-analytic difference (target: below $10^{-3}$ m·s⁻¹). For `e < 1` the analytic reference is the general restitution solution $v_{A2}-v_{B2}=-e\,(v_{A1}-v_{B1})$.

**Interpretation text (on-canvas, one line at a time as the user explores).** "Equal masses: the blocks exchange velocities." "The CM never moves — the system is isolated." "In the CM frame each block simply reverses its velocity." "Lower `e`: the momentum bars stay level, the energy bars do not."

**Exercises illustrated.** (1) Set $m_A=m_B$ and confirm velocity exchange. (2) Set $m_B \gg m_A$ and confirm $v_{B2}\to 2u_A$. (3) Switch to the CM frame and verify that both velocities flip sign. (4) Set `e = 0` and confirm the bodies end up with the same velocity. (5) Read the $\sum K$ graph before and after a contact and explain the drop.

### S2 — `sim-impulse-force-time`

**Purpose.** Show that the *impulse* is the area under a force–time curve, and that changing the collision *duration* (not the momentum change) is what changes the force on the body.

**Governing equations.** $\vec J=\int\vec F\,\mathrm dt=\Delta\vec p=m\Delta\vec v$; $F_{\text{av}}=J/\Delta t$; and, for the moving body, $v(t)=v_0+\frac{1}{m}\int_0^t F\,\mathrm dt$.

**Model assumptions.** A single body on a frictionless track; the force history is a configurable shape (a "crash pulse": a half-sine or a triangle with a controllable rise and fall); no other bodies are present, so the body is the system.

**Adjustable parameters (with ranges).** `m` 0.5–2000 kg (default 1000, a car); `v0` 0–60 m·s⁻¹ (default 20); `peakF` 1–2000 kN (default 200); `contactTime` 1 ms–1 s (default 50 ms); `shape` pulse | triangle | flat (default pulse); `target` choose the *stopping* case (the force profile is then scaled so that $\int F\,\mathrm dt = m v_0$) or the *fixed-force* case (the peak force is kept and the body is not stopped).

**Canvas drawing.** On the left, a side view of the body on the track with a force arrow whose length is ∝ $F(t)$; on the right, the $F$–$t$ graph with the **shaded area under the curve** (the impulse) drawn in the accent colour and the rectangle of area $F_{\text{av}}\Delta t$ overlaid in a lighter tone so the two can be compared visually.

**Graphs.** (i) $F(t)$ with the shaded impulse area and the $F_{\text{av}}$ rectangle; (ii) $v(t)$ obtained by integrating the curve, with the analytic $v(t) = v_0 + \frac{1}{m}\int_0^t F$ overlaid.

**Analytic comparison.** For a triangular pulse the impulse is $\tfrac12 F_{\text{peak}}\Delta t$ and for a half-sine it is $\tfrac{2}{\pi}F_{\text{peak}}\Delta t$; both are printed and compared with the numerically integrated area (target agreement $10^{-6}$ N·s). The analytic $F_{\text{av}}$ is compared with the plotted mean.

**Interpretation text.** "The impulse is the same for a hard wall and a soft barrier — the area is the same." "A softer barrier spreads the same area over a longer time, so the force is smaller." "Average force is not peak force."

**Exercises illustrated.** (1) Fix the stopping condition and halve the contact time; confirm the peak force doubles. (2) Show that the $\Delta v$ is unchanged between the wall and the gelatine case. (3) Compare the half-sine and triangle shapes: same impulse, different peak.

### S3 — `sim-oblique-equal-mass-collision`

**Purpose.** Demonstrate the 90° rule for equal masses, the tangential-momentum decomposition, and the role of the impact parameter.

**Governing equations.** $\vec p_{A1}=\vec p_{A2}+\vec p_{B2}$; $\vec p_{A1\parallel}=\vec p_{B2\parallel}$ and $\vec p_{A1\perp}=\vec p_{A2\perp}$ (equal masses, elastic, frictionless); $v_{B2}=v_{A1}\cos\alpha$, $v_{A2}=v_{A1}\sin\alpha$; $\vec v_{A2}\cdot\vec v_{B2}=0$.

**Model assumptions.** Two identical smooth discs on a frictionless plane; contact force along the line of centres; perfectly elastic; no spin; the second disc starts at rest.

**Adjustable parameters (with ranges).** `vA1` 0.5–20 m·s⁻¹ (default 5.0); `b` impact parameter 0–2 R (default 0.6 R, where $R$ is the disc radius); `e` 0.5–1.0 (default 1.0) — reducing `e` shows the outgoing angle *closing below* 90°, exactly as the Danish deck warns for real billiards; `R` 0.05–0.5 m (default 0.15); `showVectors` on/off.

**Canvas drawing.** Top-down view of the two discs; the incoming path is drawn as a dashed line with the impact parameter $b$ marked as a perpendicular offset to the line of centres at contact; after contact, the two discs move along their outgoing paths with velocity arrows; a right-angle marker is drawn between the outgoing arrows when $e=1$; the line of centres at contact is drawn in a distinct colour.

**Graphs.** (i) the outgoing angle between the two velocity vectors versus the impact parameter $b$ (flat at $90^\circ$ for $e=1$, dipping below it for $e<1$); (ii) the tangential and normal momentum components as stacked bars before and after, showing that the tangential component is simply *swapped* between the two bodies.

**Analytic comparison.** The analytic outgoing angles $\alpha_A = 90^\circ-\alpha$ and $\alpha_B = \alpha$ (with $\alpha$ from $b$) are overlaid on the animation and the numerical integrator's angles are compared with them (target agreement $0.5^\circ$). The dot product $\vec v_{A2}\cdot\vec v_{B2}$ is printed live and must be 0 to within $10^{-6}$ m²·s⁻² when $e=1$.

**Interpretation text.** "Equal masses in an elastic collision always leave at right angles." "Reduce `e` and the angle closes — that is why real billiards balls leave at less than 90°." "The tangential momentum is unchanged for each body; it is the *normal* momentum that is swapped."

**Exercises illustrated.** (1) Sweep $b$ from 0 to $2R$ and show the outgoing angle stays at 90° for $e=1$. (2) Set $e = 0.9$ and find the $b$ at which the angle drops to 85°. (3) Verify by measurement that $v_{A2}^2+v_{B2}^2 = v_{A1}^2$ (energy conservation in 2D). (4) Identify the case $b=0$ (head-on: velocities are exchanged) and $b=R$ (grazing).

---

## 9. Exercise index

### 9.1 Course exercise set — Chapter 9 problems

| id | Description | Concept | Required equations | Method | Official answer | Source file |
|---|---|---|---|---|---|---|
| `ch9-p1` | Bullet of mass $m$ and speed $v_1$ embeds in a block of mass $M$ on a table; find the speed and the height the combined body rises to | §2.1, §2.3, inelastic collision + projectile | $mv_1=(m+M)v_2$; $\tfrac12(m+M)v_2^2=(m+M)gh$ | momentum for the impact, then energy for the rise | $v_2=\dfrac{m}{m+M}v_1$; $h=\left(\dfrac{m}{m+M}\right)^2\dfrac{v_1^2}{2g}$ | `Exercises_and_Solutions/Problems_in_chapter_9_Physics.pdf` + `…_solution_Physics.pdf` |
| `ch9-p2` | 10.0 kg particle at 10.0 m/s acted on by a time-dependent force; find the speed at $t=10$ s | §2.2, impulse from an $F$–$t$ graph | $v_f=v_0+\frac{1}{m}\int_0^{t_f}F\,\mathrm dt$ | area under the curve (rectangle + triangle) | **option D**, $v=17.5$ m·s⁻¹ | same |
| `ch9-p3` | Masses $M$ and $2M$ released from a compressed spring on a smooth table; which statements are correct | §2.1, §2.3, internal impulse | $\Delta p=\int F\,\mathrm dt$; $p=0$ for the pair; $K=p^2/2m$ | equal and opposite spring impulse; compare $K$ | **options A and E** (same momentum magnitude; smaller block gets more kinetic energy) | same |
| `ch9-p4` | 0.1 kg ball hits a fixed wall elastically at 60°, contact lasts 1.0 ms; find the average force | §2.2, §2.7 | $\vec F_{\text{av}}\Delta t=\Delta\vec p$; $v_{2x}=-v_{1x}$ | normal component only; $F_{\text{av}}=2mv\sin\theta/\Delta t$ | **option D**, $F_{\text{av}}\approx1.7\times10^3$ N | same |
| `ch9-p5` | Blocks $m$ and $4m$ approach at equal speed $u$ with Velcro; find the final speed and $K_f/K_i$ | §2.5, perfectly inelastic | $m u+4m(-u)=5mv$; $K_f/K_i$ | momentum, then energies | $v=-\tfrac35u$; **option B**, $K_f/K_i=\tfrac{9}{25}$ | same |
| `ch9-p6` | Bullet of mass $m$ and speed $v$ passes through $M_1$ then sticks to $M_2$; find $v_1$ and $v_2$ | §2.3, sequential collisions | $mv=mv_1+M_1v_2$; $mv_1=(m+M_2)v_2$ | one momentum equation per collision, then solve | $v_1=\dfrac{M_2+m}{M_1+M_2+m}v$; $v_2=\dfrac{m}{M_1+M_2+m}v$ | same |
| `ch9-p7` | 1500 kg car east at 25.0 m·s⁻¹ hits a 2500 kg car north at 20.0 m·s⁻¹ and they stick; find the final speed and direction | §2.3, 2D vector momentum | $\sum m_Av_{Ax}=\sum m v_x$ and the same for $y$ | component-wise momentum, then magnitude and angle | $v_{2x}=9.38$ m·s⁻¹, $v_{2y}=12.5$ m·s⁻¹, $v=15.6$ m·s⁻¹ at $\theta=53.1^\circ$ | same |
| `ch9-p8` | Same as `ch9-p5` but with springs (elastic); find the final velocities | §2.6, elastic 1D | momentum + $u_A-u_B=-(v_A-v_B)$ | two linear equations | **option A**, $v_A=-\tfrac{11}{5}u$, $v_B=-\tfrac15u$ | same |
| `ch9-p9` | Block $m$ at 9.0 m·s⁻¹ hits $2m$ elastically, which then hits $m$ inelastically; find C's final speed | §2.6 + §2.5, multi-stage | elastic 1D, then sticking | solve stage 1, feed into stage 2 | **option D**, $v_C=4.0$ m·s⁻¹ | same |

A second, one-page official key for the same set exists at `springContent/Problems_in_chapter_9_answers_Physics.pdf` ("Chapter 9 – Correct answers"): P4 = D, P5 = B, P8 = A, P9 = D, plus the same closed-form answers for P1, P6 and P7. It is consistent with the 11-page solution file; the long file is the one used here because it shows the algebra.

### 9.2 Exam drills drawn from the real papers

| id | Description | Concept | Required equations | Method | Official answer | Source file |
|---|---|---|---|---|---|---|
| `ex-2017aug-q8` | Blocks $m$ and $4m$ at equal and opposite speed $u$ collide elastically (spring-mounted); final velocities | §2.6 | momentum + relative-velocity reversal | identical to `ch9-p8` | **A** ($v_A=-\tfrac{11}{5}u$, $v_B=-\tfrac15u$) | `Exams/201708_English_Exam.pdf` + `…_Answers_extra.pdf` |
| `ex-2017aug-q7` | A runner on the ground and a swimmer in water start from rest; compare the momentum exchanged with the medium | §2.3 | equal and opposite impulses; $K=p^2/2m$ | Newton 3 on each interaction | **A+D+H+K** | same |
| `ex-2017may-q6` | Masses $M$ and $2M$ pushed apart by a released spring; which statements are correct | §2.1, §2.3 | impulse, $p$, $K=p^2/2m$ | identical to `ch9-p3` | **A+E** | `Exams/201705_English_Exam.pdf` + `…_Answers_extra.pdf` |
| `ex-2017may-q7` | Two masses $m$ and $4m$ with clay collide fully inelastically; find $K_f/K_i$ | §2.5 | sticking-collision ratio | identical to `ch9-p5` | **B** ($9/25$) | same |
| `ex-2019may-q9` | A child jumps onto a swinging pendulum bob; by how much does the amplitude angle change? | §2.5, inelastic landing + swing | energy for the fall, momentum for the landing, energy for the new rise | the 100 kg bob is released 1.0 m above its lowest point ($v=4.43$ m/s); the 50 kg child joins it ($v'=2.95$ m/s, $h'=0.444$ m), so the angle goes from $60^\circ$ to $38.9^\circ$ | **F** — the change is $21^\circ$ (not the new angle $39^\circ$) | `Exams/201905_English_Exam.pdf` + `…_English_Answers.pdf` |
| `ex-2019may-q11` | An incoming ball strikes an identical hanging ball elastically; what incoming speed is needed for the hanging ball to complete a vertical circle | §2.6 + `rotation`/`circular-motion` | elastic 1D then $v_{\text{top}}\ge\sqrt{gl}$ | elastic collision first, then the energy/constraint condition | **D** | same |
| `ex-2019may-q14` | A nucleus decays emitting an electron and a perpendicular antineutrino; which angle does the recoiling nucleus make with the antineutrino? | §2.2, momentum conservation in a decay | vector momentum conservation, $\vec p=m\vec v$, $\vec p_{\text{total}}=0$ | the two emitted momenta are perpendicular, so their resultant is $1.55$ MeV/$c$; the nucleus recoils opposite to it | **G** — $130^\circ$ (not the $50^\circ$ the total momentum makes with the antineutrino) | same |
| `ex-2020may-q4` | Clay of mass $m$ dropped from height $h$ onto a $3m$ mass on one side of a pulley (the other side also $3m$); after the collision the left side is $4m$; find the acceleration | §2.5 + `forces` | inelastic collision, then Atwood | momentum for the impact, then $a=(4m-3m)g/(4m+3m)$ | **no answer key in the workspace** — the derived value is $a=\tfrac17 g$ (option A) | `Exams/202005_English_Exam.pdf` (no key file) |
| `ex-2024sum-q11` | Two equal-mass particles collide obliquely; A's outgoing velocity is drawn; choose which of five diagrams is B's | §2.7 | vector momentum + $\vec v_{A2}\cdot\vec v_{B2}=0$ | 2D momentum with equal masses | **B** | `Exams/Exam_Physics_PF_Summer_2024.pdf` + `…_Answers.pdf` |
| `ex-dec2024-q8` | A spaceship docks with a stationary space station; what is the combined speed afterwards? | §2.5, perfectly inelastic | momentum conservation, $v_f=\dfrac{mv}{m+M}$ | the spaceship's momentum is shared with the much heavier station | **E** — $v_f = \dfrac{7500\times10}{7500+30000} = 2$ km/h | `…_202412_Exam_pdf.txt` Q8 + `…_202412_Answers_pdf.txt` Q8 |
| `ex-2025jun-q11` | Spring between a 2.00 kg and a 6.00 kg block; B is observed at 1.00 m·s⁻¹; find A's speed | §2.1, §2.3 | $m_Av_A+m_Bv_B=0$ | momentum of the pair | **D**, 3.00 m·s⁻¹ | `Exams/…_202506_Exam_Copy.pdf` + `…_202506_Answers.pdf` |
| `ex-2025jun-q12` | Deuterium–tritium fusion produces a helium ion and a neutron; how is the kinetic energy split | §2.5, two-body split | $K_1:K_2=\tfrac{1}{m_1}:\tfrac{1}{m_2}$ | equal and opposite momenta | **D**, helium 20 %, neutron 80 % | same |

### 9.3 Worked solution guide

Six representative solutions in three difficulty bands. The prose is original; the numbers and the final answers are those of the official solutions.

**Band A — basic.**

**W1 · `ch9-p2` (impulse from a force–time graph).** *What the question is really asking.* The graph of $F(t)$ is given; the velocity at $t=10$ s is not something you can read off, because the force varies. The bridge is the impulse–momentum theorem: the change in momentum equals the area under the force–time curve. *Working.* Split the graph into a rectangle and a triangle. The rectangle is $10\ \mathrm N$ tall and $5\ \mathrm s$ wide, so $50$ N·s; the triangle has base $5$ s and height $10$ N, so $25$ N·s. The total impulse is $75$ N·s, all in the direction of the force. *Finishing.* With $m = 10.0$ kg and $v_0 = 10.0$ m·s⁻¹, $\Delta v = J/m = 7.5$ m·s⁻¹ and $v_f = 17.5$ m·s⁻¹. *Check.* $m(v_f-v_0) = 10.0\times7.5 = 75$ N·s, identical to the area — the two routes to the same number agree. **Official answer: option D, 17.5 m/s.**

**W2 · `ch9-p5` (sticking collision).** *Set-up.* Take A's direction as positive, so $u_A = +u$ and $u_B = -u$ — the signs matter, since the two momenta nearly cancel and the answer is sensitive to them. *Step 1.* The bodies stick, so they leave with one common velocity $v$. Momentum conservation gives $mu + 4m(-u) = (m+4m)v$, i.e. $-3mu = 5mv$, hence $v = -\tfrac35u$. The negative sign says the combined body moves in B's original direction, which makes sense: B is four times heavier. *Step 2.* Before the collision $K_i = \tfrac12mu^2 + \tfrac12(4m)u^2 = \tfrac52mu^2$; after, $K_f = \tfrac12(5m)(\tfrac{3u}{5})^2 = \tfrac{9}{10}mu^2$. *Step 3.* The ratio is $\tfrac{9/10}{5/2} = \tfrac{9}{25} = 0.36$. *Interpretation.* 64 % of the initial kinetic energy disappears. The bodies were approaching at $2u$; afterwards they move together, so all of that relative motion has been converted into internal energy (deformation, heat, sound). **Official answer: $v = -\tfrac35u$ and option B, $K_f/K_i = 9/25$.**

**Band B — standard.**

**W3 · `ch9-p3` (spring: equal momenta, unequal energies).** *What is conserved.* The spring pushes the two blocks apart with equal magnitude and opposite direction at every instant, so the impulses it delivers are equal and opposite. Integrating the spring force over the contact time for each block gives $p_{2M} = \int F_{\text{spring}}\,\mathrm dt$ and $p_M = -\int F_{\text{spring}}\,\mathrm dt$, hence $p_{2M} = -p_M$. So statement **A** is true and B and C are false. *The energy question.* Write the momenta in terms of the velocities: $2Mv_{2M} = -Mv_M$, so $v_M = -2v_{2M}$. The small block therefore moves twice as fast as the large one. The kinetic energies are $K_{2M} = \tfrac12(2M)v_{2M}^2 = Mv_{2M}^2$ and $K_M = \tfrac12M(2v_{2M})^2 = 2Mv_{2M}^2$: the small block gets **twice** the kinetic energy, so statement **E** is true and D and F are false. *Check.* The total momentum is zero throughout, which is the same statement as "the centre of gravity does not move". **Official answer: options A and E.**

**W4 · `ch9-p8` (elastic 1D, unequal masses).** *Equations.* Momentum: $m(u) + 4m(-u) = mv_A + 4mv_B$, i.e. $-3u = v_A + 4v_B$. Energy: rather than expanding the squares, use the relative-velocity form $u_A - u_B = -(v_A - v_B)$, which here reads $u-(-u) = -(v_A-v_B)$, i.e. $v_A - v_B = -2u$. *Solving.* From the first equation $v_A = -3u - 4v_B$; substitute into the second: $-3u-4v_B-v_B = -2u$, so $-5v_B = u$ and $v_B = -\tfrac15u$. Then $v_A = -3u+\tfrac45u = -\tfrac{11}{5}u$. *Sanity.* Both blocks reverse direction (the system's CM velocity is $-3u/5$, and both end up slower than that CM velocity in magnitude, one of them more and one less), and the light block leaves faster than it arrived while the heavy one crawls away backwards. **Official answer: option A, $v_A = -\tfrac{11}{5}u$ and $v_B = -\tfrac15u$.**

**Band C — hard.**

**W5 · `ch9-p9` (two collisions in sequence).** *Stage 1 — A ($m$, 9.0 m·s⁻¹) hits B ($2m$, at rest), elastically.* Use the closed-form solution for "one body initially at rest": $v_{A2} = \frac{m_A-m_B}{m_A+m_B}v_{A1} = \frac{m-2m}{3m}\times9.0 = -3.0$ m·s⁻¹ and $v_{B2} = \frac{2m_A}{m_A+m_B}v_{A1} = \frac{2m}{3m}\times9.0 = 6.0$ m·s⁻¹. A is now moving left at 3.0 m·s⁻¹, B is moving right at 6.0 m·s⁻¹, so they separate and B is free to meet C. *Stage 2 — B ($2m$, 6.0 m·s⁻¹) hits C ($m$, at rest), perfectly inelastically.* They stick, so momentum alone suffices: $2m\times6.0 + m\times0 = (2m+m)v_3$, giving $v_3 = \tfrac{12}{3} = 4.0$ m·s⁻¹. *Global check.* Total momentum before the first collision is $m\times9.0 = 9m$ kg·m·s⁻¹; after both collisions it is $m(-3.0) + 3m(4.0) = -3m + 12m = 9m$. It balances. **Official answer: option D, 4.0 m/s.**

**W6 · `ch9-p6` (bullet through one block into another).** *Why it is hard.* There are two unknowns ($v_1$, the bullet's speed between the collisions, and $v_2$, the common speed of $M_1$ and of the bullet+$M_2$) but the two collisions are separate events; one momentum equation per event, then solve. *Collision 1 (bullet + $M_1$).* Before: only the bullet moves. After: the bullet at $v_1$ and $M_1$ at $v_2$. So $mv = mv_1 + M_1v_2$ — equation (1). *Collision 2 (bullet + $M_2$).* Before: only the bullet moves, at $v_1$. After: the bullet and $M_2$ move together at $v_2$. So $mv_1 = (m+M_2)v_2$ — equation (2). *Solving.* From (2), $v_1 = \frac{m+M_2}{m}v_2$; substitute into (1): $mv = \frac{m+M_2}{m}v_2\cdot m + M_1v_2 = (m+M_2)v_2 + M_1v_2$, so $v_2 = \frac{m}{M_1+M_2+m}v$ and then $v_1 = \frac{M_2+m}{M_1+M_2+m}v$. *Check.* $0 < v_1 < v$ (the bullet is slowed but keeps going), $v_2 > 0$, and the total momentum of the bullet plus both blocks is unchanged. **Official answer: $v_1 = \frac{M_2+m}{M_1+M_2+m}v$, $v_2 = \frac{m}{M_1+M_2+m}v$.**

---

## 10. Notebook plan

**Path.** `project/notebooks/Collisions/collisions_main.ipynb` — the directory already exists but is empty, and `project/docs/topic-sources.json` lists `"notebooks": []` for this topic, so there is no legacy notebook to migrate. The notebook is therefore built from scratch and must be self-contained apart from the course's shared helper modules.

**Reusable helpers to import.** The course already ships two helper notebooks whose code should be reused rather than re-invented:
`project/extracted/notebooks/Notebooks_physics_toolkit_kinematics_forces_uncertainty_ipynb.txt` provides `ufloat`, `as_array`, `vec`, `norm2`, `unit`, `dot`, `project`, `rotate2d`, `kinematics_1d`, `solve_time_1d_for_position`, `kinematics_vector`, `kinematics_2d`, `kinematics_3d`, `galilean_transform`, `relative_state_transform`, `inertial_force`, `projectile_*`, `angular_speed_from_period` and `centripetal_force`; `Notebooks_physics_python_cheatsheet_ipynb.txt` provides `driven_oscillator`, `projectile_drag`, `hit_ground`, `exponential_decay` and `T_model`. `galilean_transform` and `relative_state_transform` are the natural way to build the CM-frame section; `ufloat` from `uncertainties` is the course's convention for propagating errors into derived quantities.

**Global conventions.** `import matplotlib; matplotlib.use("Agg")` before any plotting (the notebook is executed head-less by the build pipeline); `numpy`, `sympy`, `matplotlib` and `uncertainties` only — no new dependencies; every plot saves to `figures/` with a descriptive name; `sympy` is used at least once (§3 below); a `USER INPUTS` cell block near the top holds the editable constants; a final self-check cell prints **PASS**/**FAIL** per assertion.

**Cell plan.**

| # | Section | What it does | Key outputs |
|---|---|---|---|
| 0 | Title, objectives, `USER INPUTS` | States the three learning objectives ("compute an impulse from a force–time graph", "apply momentum conservation in 1D and 2D", "distinguish elastic, inelastic and sticking outcomes") and exposes `g = 9.81`, default masses/speeds and a `PLOT_STYLE` switch | — |
| 1 | Momentum and impulse | Defines `p = m v`; builds a piecewise-linear $F(t)$ (rectangle + ramp) and integrates it with `numpy.trapezoid` to get $J$; plots $F(t)$ with the **area shaded** and $v(t)$ underneath | figure `impulse_force_time.png`; printout of $J$, $\Delta v$ |
| 2 | Conservation of momentum | Numeric check that $p_A+p_B$ is invariant for a random 1D collision; the same in 2D with vector components | figure `momentum_ledger.png` (running $\Sigma p$) |
| 3 | Elastic 1D closed form — **sympy** | Uses `sympy.solve` on the simultaneous momentum/energy equations for $v_{A2}, v_{B2}$ and on the relative-velocity form; simplifies to the closed forms of §4.5; prints the symbolic result next to the numeric one | symbolic output; figure `elastic_1d_special_cases.png` (bar chart of $v_{A2}, v_{B2}$ versus the mass ratio, with the equal-mass exchange and the heavy-target limit marked) |
| 4 | Perfectly inelastic and the CM decomposition | Computes $K_i$, $K_f$, the ratio, and the two CM pieces $\tfrac12Mv_{\text{CM}}^2$ and $\tfrac12\mu v_{\text{rel}}^2$; verifies that the sum reproduces $K_i$ | figure `cm_energy_decomposition.png` (stacked bars) |
| 5 | CM frame | Uses `galilean_transform` to move to the CM frame; shows that the velocities flip sign in an elastic collision and that the relative velocity reverses | figure `cm_frame_velocity.png` |
| 6 | 2D collisions and the 90° rule | Sweeps the impact parameter; computes the outgoing velocities analytically and checks $\vec v_{A2}\cdot\vec v_{B2}=0$ numerically for equal masses; repeats for unequal masses to show the rule fails | figure `oblique_outgoing_angle.png` (angle versus $b$) |
| 7 | Coefficient of restitution | Sweeps $e$ from 0 to 1 for a fixed pair of masses; plots $K_f/K_i$ against $e$ and overlays the analytic $\tfrac{K_f}{K_i} = \ldots$ curve | figure `cor_energy_ratio.png` |
| 8 | Exam problems | Runs all nine Chapter 9 problems numerically and prints each answer beside the official answer from §9.1 | printout of nine comparisons |
| 9 | Self-checks | `assert` statements with printed PASS/FAIL for: impulse equals $\Delta p$; $\Delta p = 0$ in a closed system; $\Delta K = 0$ for the elastic case; $K_f/K_i = 9/25$ for the Velcro case; $v_A = -11u/5$, $v_B = -u/5$; $v_C = 4.0$ m·s⁻¹; $v = 15.6$ m·s⁻¹ at $53.1^\circ$ for the two-car crash; dot product zero in the 2D equal-mass case | one PASS/FAIL line per check |

**Numerical hygiene.** Use `g = 9.81\ \mathrm{m/s^2}$ throughout and say so in the notebook text; keep the official answers as *comparisons* only (never as the values the notebook computes); report at least three significant figures; and state the assumption list (isolated system, elastic or sticking as the case requires, no rotation, no friction) in a markdown cell above each numerical section.

---

## 11. Examination relevance

### 11.1 What the course overview says about the exam

The course overview deck `E26__00` states that the exam is *"4 timers eksamen, multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)"* — **4 hours, multiple choice, material from the whole course, both the spring and the autumn halves**. `project/docs/CONVENTIONS.md` §3 adds the mechanics of the format: **multiple-choice questions, 14–26 items depending on the paper, answered in an online task module** (CampusNet in the two 2017 papers, the DTU Inside task module in 2019 and 2020); **negative marking** ("wrong answers lower the assessment") and a **neutral "Do not know" option** in the papers up to and including Summer 2024, and neither of them in Summer 2025, December 2024 or December 2025, where a partially correct combination of options can score positively; duration 2–4 hours. The F2026 schedule in `Efter_10060_Impuls_F10` puts the spring part-exam on **02/06 — del-eksamen (2 h, MC, 20 %)**. Two consequences for this topic:

- The collisions questions sit **inside a mixed paper**. A student revising only mechanics will still meet thermodynamics and electromagnetism questions in the same sitting, so the collision material must be reachable from the homepage cross-topic navigation, not buried in a mechanics-only page.
- **Negative marking changes the optimal strategy — but only in the penalised papers.** In the papers up to and including Summer 2024, a guess costs more than a blank on a single-answer item, while the "Do not know" option is free; on a multiple-correct item, partially-correct selections are also penalised, so the safest behaviour is to answer only those options you can derive. In Summer 2025, December 2024 and December 2025 there is no penalty for a wrong answer and no "Do not know" option at all, so the best behaviour is to answer with the options you can derive and add the physically plausible ones you are unsure about. Either way this is exactly the argument for mastering the *derivation* (momentum and energy) rather than pattern-matching the option list.

### 11.2 Collisions questions in the exam papers (counts derived by direct inspection)

| Paper | Questions in the paper | Collisions questions | Type | Official key | Source file |
|---|---|---|---|---|---|
| **May 2017** (10022 Physics 1, English) | 15 | **2** — Q6 (spring: momentum/KE), Q7 (fully inelastic $K_f/K_i$) | multiple-correct conceptual; numeric | Q6 = **A+E**, Q7 = **B** | `Exams/201705_English_Exam.pdf`; `Exams/201705_English_Answers_extra.pdf` |
| **August 2017** (10022 Physics 1, English) | 15 | **2** — Q7 (runner/ground, swimmer/water), Q8 (elastic spring collision) | multiple-correct conceptual; numeric | Q7 = **A+D+H+K**, Q8 = **A** | `Exams/201708_English_Exam.pdf`; `Exams/201708_English_Answers_extra.pdf` |
| **May 2019** (10018 Physics 1, English) | 19 | **1** — Q11 (elastic collision feeding a vertical circle) | hybrid multi-step | Q11 = **D** | `Exams/201905_English_Exam.pdf`; `Exams/201905_English_Answers.pdf` |
| **May 2020** (English) | 18 | **1** — Q4 (clay dropped on a pulley mass, then Atwood) | hybrid multi-step | **no key in the workspace** (see §11.5) | `Exams/202005_English_Exam.pdf` |
| **Summer 2024** | 14 | **1** — Q11 (equal-mass oblique collision, choose B's velocity diagram) | figure/vector reading | Q11 = **B** | `Exams/Exam_Physics_PF_Summer_2024.pdf`; `…_Answers.pdf` |
| **June 2025** (`…_202506_Exam_Copy`, bilingual DK/EN) | the extracted text numbers items 1–25; the course's own exam analysis counts **15 items** for 2025 | **2** — Q11 (spring, 2.00 kg / 6.00 kg), Q12 (fusion energy split) | numeric | Q11 = **D**, Q12 = **D** | `Exams/…_202506_Exam_Copy.pdf`; `…_202506_Answers.pdf` |

**Totals: nine collisions-relevant questions across six papers** — eight where collisions is the primary topic and one (May 2020 Q4) where an inelastic collision is the setup for a force question. The course's own exam analysis (`project/docs/exams/exams-2024-2025.md`) independently files **three** items under `collisions` for 2024–2025 (2024 Q11; 2025 Q11 and Q12) and rates the topic **High** priority; the count here agrees with that file for the two most recent papers and extends it to the four older ones.

Note on provenance: the 2017 and 2019 papers are from the predecessor courses **10022** and **10018**; the current course is **10060**. The *content* is directly relevant (Q6/Q8 of the older papers are the current Chapter 9 Problems 3 and 8, verbatim), but the paper length and format have changed since.

### 11.3 Question types seen for this topic

1. **Multiple-correct conceptual statements** — "which of the following statements are correct?" with the correct set being two or more options (2017 May Q6, 2017 Aug Q7, Chapter 9 P3). Requires comparing momentum magnitudes *and* kinetic energies, i.e. using $p$ and $K=p^2/2m$ rather than only $v$.
2. **Single-answer numeric multiple choice** — the workhorse (Chapter 9 P2, P4, P5, P8, P9; 2017 May Q7; 2025 Q11). Options are spaced far enough apart that a factor-of-two slip (e.g. $F_{\text{av}}$ from $2mv\sin\theta/\Delta t$ versus $mv/\Delta t$) is visible, but sign and ratio errors are not.
3. **Figure and vector reading** — the candidate must interpret a drawn velocity diagram and recognise the correct outgoing velocity vector (Summer 2024 Q11). This is the only item in the six papers that is *qualitative about directions*.
4. **Hybrid multi-step items** — a collisions sub-problem feeds a second topic (Chapter 9 P1 → projectile rise; 2019 May Q11 → vertical circle; 2020 May Q4 → Atwood machine; Chapter 9 P6 and P9 → two collisions each). These are the hardest, and they always begin with the momentum equation.

### 11.4 Traps that actually appear

| Trap | Where it appears | The wrong answer it produces | The correct answer | Why the trap works |
|---|---|---|---|---|
| Equal-mass intuition applied to unequal masses | 2025 Q11 (and the same trap in Chapter 9 P3 / 2017 May Q6) | "1 m/s" (option B) | **3.00 m/s** (option D) | Momentum is shared in *inverse* proportion to mass; equal masses would exchange speeds, but 2.00 kg and 6.00 kg do not |
| Energy shared in proportion to mass | 2025 Q12 | 80 %/20 %, 50 %/50 %, 25 %/75 %, 75 %/25 % | **helium 20 %, neutron 80 %** (option D) | The *momentum* is shared equally; $K=p^2/2m$ then inverts the mass ratio |
| The 1D "equal masses exchange velocities" rule used in 2D | Summer 2024 Q11 | diagrams A, C, D or E | **diagram B** | In 2D only the vector $\vec p$ and the scalar $K$ are conserved; the outgoing velocities are perpendicular |
| Adding speeds instead of velocity components | Chapter 9 P7 | 45 m·s⁻¹ | **15.6 m·s⁻¹ at 53.1°** | The two cars approach at right angles; momentum is a vector |
| Using $F=ma$ with the *pre-collision* speed | Chapter 9 P4 | $1.0\times10^3$ N (option C) | **$1.7\times10^3$ N** (option D) | The elastic bounce *reverses* the normal velocity, so the change is $2mv\sin\theta$, not $mv\sin\theta$ |
| Assuming the spring gives the two blocks equal energy | Chapter 9 P3, 2017 May Q6 | option D | **options A and E** | Equal *forces* give equal *impulses* (equal momentum), but $K=p^2/2m$ favours the lighter block |
| Expecting $K$ to be conserved in a sticking collision | Chapter 9 P5, 2017 May Q7 | option C (1) | **option B** ($9/25$) | Only the relative kinetic energy survives; the CM part is untouched |
| Confusing impulse with force, or averaging over the wrong interval | Chapter 9 P2 | 7.5, 15.0, 32.0 m·s⁻¹ | **17.5 m·s⁻¹** (option D) | The impulse is the *area* under $F(t)$; the average force is that area divided by the total time |

### 11.5 What could **not** be found (stated explicitly)

- **No August 2023 exam paper exists in this workspace.** The DTU Energy deck `content_Collisions` contains a slide titled *"Example: Exam August 2023"*, but the slide is a figure with no extractable text, so the example's content could not be verified and is **not** used anywhere in this brief.
- **No answer key for the May 2020 paper.** `Exams_202005_English_Exam_pdf.txt` is present but there is no corresponding answers file. For May 2020 Q4 the derived answer is $a = g/7$ (option A) — obtained by a perfectly inelastic impact ($m$ onto $3m$, giving $4m$ on the left against $3m$ on the right, so $a=(4m-3m)g/(4m+3m)$) — but this is **my derivation, not a verified official answer**.
- **No December 2025 solutions.** `…_202412_Exam_pdf.txt` and `…_202412_Answers_pdf.txt` exist, but the collisions content in that paper is angular-momentum material (a `rotation` topic), so nothing is claimed here.
- **No exam item on the coefficient of restitution or on the impact parameter** was found in any of the six papers. Those appear only in the lecture decks; treat them as examinable only in the "understand the concept" sense.

### 11.6 Revise-first order

1. **Momentum conservation and its derivation (§2.3, §4.2).** Every one of the nine items uses it; it is the highest-yield single idea in the topic.
2. **Elastic 1D: relative-velocity reversal and the closed form (§2.6, §4.4–§4.5).** Exam items: 2017 Aug Q8, Chapter 9 P8, 2019 May Q11, and the momentum half of 2017 May Q6.
3. **Perfectly inelastic collisions and the CM energy decomposition (§2.5, §4.6).** Exam items: Chapter 9 P5, 2017 May Q7, Chapter 9 P3, 2020 May Q4.
4. **Impulse and the impulse–momentum theorem (§2.2, §4.1).** Exam items: Chapter 9 P2 and P4; also the most useful item for the `sustainability`/crash material in the exam-prep deck.
5. **2D vector momentum and the 90° rule (§2.7, §4.9).** Exam items: Summer 2024 Q11, Chapter 9 P7 — the two items students most often get wrong.
6. **The two-body energy split (§4.7).** One item (2025 Q12) but it is a guaranteed discrimination against the mass-proportional intuition.
7. **Centre of mass (§2.4).** Not directly examined, but it is the frame in which items 2, 3 and 6 become obvious, so revise it last but do revise it.

---

## 12. Uncertainties and open questions

1. **Which textbook's "chapter 9" is meant.** The exercise sheet is named `Problems_in_chapter_9`, which in the course's primary text (*Fundamentals of Physics*, Halliday/Resnick/Walker) is *Center of Mass and Linear Momentum*. The lecture decks instead name *University Physics* Vol. 1 (OpenStax), whose Ch. 9 is *Linear Momentum and Collisions*. Both books put this material in chapter 9, so the brief is safe, but the website should say "Chapter 9" without claiming a title unless the website author checks which book is actually used in the spring 2026 run.
2. **$g$ = 9.81 or 9.82?** The global convention is $g = 9.81\ \mathrm{m/s^2}$. The F2026 deck `Efter_10060_Impuls_F10` uses **9.82 m·s⁻²** in its Newton-3 rocket example. Chapter 9 Problem 1 needs $g$ for the height $h$; this brief uses 9.81 and the notebook must state it. Any solution key for Problem 1 that used 9.82 would differ by 0.1 % — worth checking if a numeric comparison is built.
3. **Sign convention in the printed COR formula.** The F2026 deck prints the coefficient of restitution as $(v_{A2}-v_{B2})/(v_{A1}-v_{B1})$ with no absolute value, and separately states that $e=1$ for an elastic collision. Taken literally the printed expression gives $-1$ for an elastic head-on collision, so the deck's own formula must be read as a ratio of *speeds* (or with an absolute value). This brief uses the unambiguous definition $e = \lvert v_{A2}-v_{B2}\rvert/\lvert v_{A1}-v_{B1}\rvert$ and flags the printed form in §2.5 — but the discrepancy with the deck should be raised with the lecturer before the website reproduces the deck's formula verbatim.
4. **Two different answer keys for "Summer 2025".** `…_202506_Answers.pdf` lists keys for Questions 2–25 while `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1.pdf` lists Questions 2–15. Both give **Q11 = D** and **Q12 = D**, so the two collisions claims in §11 are unaffected; but the paper's true length (15 items per the course's exam analysis, 25 numbered items in the extracted text) is unresolved and affects any statistics built on it.
5. **May 2020 has no official key.** See §11.5. The $a=g/7$ answer for Q4 is derived, not verified.
6. **The August 2023 example cannot be reconstructed.** The Energy deck's slide *"Example: Exam August 2023"* is a figure only. If that example is still in the exam pool, its content should be obtained from the lecturer; it may be the closest thing to an "August 2023 paper" for this topic.
7. **Chapter 9 Problem 4 depends on a figure reading.** The $60^\circ$ is measured between the incoming velocity and the *wall surface*, so the normal component is $v\sin60^\circ$ and the answer is $1.7\times10^3$ N (option D). If a student reads the $60^\circ$ as measured from the normal, they get option C ($1.0\times10^3$ N). The website figure must reproduce the original angle placement unambiguously.
8. **Chapter 9 Problem 8 option C has a typo.** It reads "$v_A = -\tfrac{23}{17}u$ and $v_A = -\tfrac{23}{17}u$" — the second should be $v_B$. The same typo appears in the August 2017 exam Q8. Worth noting so that the exercise index does not "correct" it silently, and so students who see it are not confused.
9. **The DTU Energy deck's provenance.** `content/Collisions/Collisions and Momentum` (14 April 2026; Luise Theil Kuhn, Mayank Jain, Juan Maria Garcia Lastra) is authored by the **Energy** programme's lecturers, not by the 10060 Physics (PG) lecturer, Alexander Bagger. It covers the same ground and was used here as corroboration and for the CM/rocket slides, but the 10060-specific decks (Lecture 10, 15 April 2025; F2026 `Efter_10060_Impuls_F10`) are the authoritative course sources.
10. **Coverage gaps in the exercise set.** The nine Chapter 9 problems contain **no** problem on the coefficient of restitution, none on the 2D impact parameter, and none on the CM frame; the only 2D problem (P7) is a sticking crash with no elastic 2D component. If the website's simulation section is to be justified by the exercise set, those gaps should be stated; if they are to be filled, the exam papers are the only evidence that they matter.
11. **Whether the two "problem set" files are the same artefact.** `Exercises_and_Solutions/Problems_in_chapter_9_Physics.pdf` (9 problems) + `…_solution_Physics.pdf` (11 pages) and `springContent/Problems_in_chapter_9_answers_Physics.pdf` (1 page, "Correct answers") cover the same nine problems and agree on every answer checked, but they are separate files with different depth. The 11-page file is treated as authoritative here.
12. **No existing notebook or website to reconcile.** `project/docs/topic-sources.json` lists `"notebooks": []` for this topic and `project/notebooks/Collisions/` is empty, so the notebook plan in §10 is greenfield and the calculator/simulation specifications in §7–§8 have no existing implementation to be consistent with. If another agent has since produced a `collisions` page or notebook, the constants ($g$, the COR sign convention, the 9.82/9.81 choice) should be reconciled before publication.

---
