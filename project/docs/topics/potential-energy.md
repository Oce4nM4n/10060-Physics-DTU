# Potential Energy and Conservative Forces - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `potential-energy` |
| **Title** | Potential Energy and Conservative Forces |
| **Notebook directory** | `project/notebooks/Work and Energy/` (shared with `work-and-energy`) |
| **Website directory** | `project/web/topics/potential-energy/` |
| **Priority** | HIGH |
| **Lectures** | **09/04/2026** — "Potentiel energi og energibevarelse" (Kap. 8), University Physics Vol. 1, taught by Kristina and Carsten Knudsen (Physics, DTU); deck title "Potentiel energi & energibevarelse, Fysik PG (10060), F2026" (session ID 116-196-933). Follow-on deck "Lecture 9 – energibevarelse" (older course version; same F2026 content on energy conservation). The deck's own course plan (F2026) runs: 26/03 ch.7 Arbejde og energi → **09/04 ch.8 Potentiel energi og energibevarelse** → 16/04 ch.9 Impulsbevarelse → 23/04 & 30/04 ch.10 Rotationsbevægelse. |
| **Textbook chapters** | *University Physics* Vol. 1, Ch. 8 "Potential Energy and Conservation of Energy" (ch. 7 "Work and Kinetic Energy" is the direct prerequisite); course deck also quotes "Kap. 7" for the work–kinetic-energy theorem. |
| **Formula-booklet chapter** | Chapter **4 — "Work and energy"** (`Notebooks_FormulaBooklet_pdf.txt`, lines 278–330); the same booklet repeats gravitational PE in ch. 11 (Gravitation, line 930) and electric PE in ch. 13 (line 1032). |
| **Block** | Mechanics (Block 4 of the course map: "Work and energy" covers `work-and-energy`, `energy-conservation`, `potential-energy`) |
| **Prerequisites** | `work-and-energy` (work by constant and varying forces, work–kinetic-energy theorem $W_\text{net}=\Delta K$, power), `forces` (Newton's laws, vector addition, free-body diagrams), `equations-of-motion` (1D kinematics $y(t)=y_0+v_0t-\tfrac12gt^2$), `kinematics-1d` |
| **Leads to** | `energy-conservation` (Lecture 9, mechanical energy in the gravitational field, energy diagrams), `rotation` (rotational work and $U$), `gravitation` ($-GMm/r$ potential), `harmonic-motion` (spring potential $\tfrac12kx^2$), `electric-potential-currents` (electric potential energy), `collisions` (elastic vs inelastic energy balance) |
| **Source files** | `project/extracted/text/allSlides_Efter_10060_PotentielEnergi_F2026_2_pdf.txt` (primary lecture deck, 1329 lines) · `project/extracted/text/allSlides_Lecture_9_energibevarelse_Copy_pdf.txt` (Lecture 9 energy-conservation deck) · `project/extracted/text/content_Energy_consv_Energy_Conservation_Copy_pdf.txt` (energy-conservation note) · `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt` (formula booklet ch. 4) · `project/extracted/notebooks/content_Work_and_Energy_Work_and_Energy_ipynb.txt` (course notebook to reuse) |

---

## 1. Topic identity and scope

**What the topic is.** Potential energy is the course's bookkeeping device for *stored* energy: the
energy a body can give back because of where it is (or how it is deformed) rather than how fast it
moves. The topic is the bridge between "work done by a force" (Chapter 7, `work-and-energy`) and
"energy is conserved" (Chapter 8 of the course deck / Lecture 9, `energy-conservation`).

**Why it exists in the course.** The F2026 lecture deck `Efter_10060_PotentielEnergi_F2026_2.pdf`
is titled *"Potentiel energi & energibevarelse, Fysik PG (10060), F2026"* and states the learning
objectives verbatim:

> - kunne bruge $U$ til at beskrive arbejde udført af konservative kræfter
> - kunne afgøre hvornår $E = K + U$ er bevaret
> - kunne bruge $W = \Delta E$, når ikke-konservative kræfter udfører arbejde
> - kunne finde kraften fra et potentiale

The lecture's own agenda is: *Konservative kræfter → Elastisk potentiel energi → Energidiagrammer
(potentialfunktioner)*. The companion deck "Lecture 9 – energibevarelse" (Anders Henry Nielsen,
Seniorforsker, DTU Fysik, 8 April 2026) presents the same content as: *Konservative kræfter →
Mekanisk energi → Potential energi (Gravitation, Fjeder) → Ikke-konservative kræfter →
Energibevarelse*.

**The single sentence that organises the topic** (deck, "Opsummering energibevarelse"):
> "En konservativ kraft vil altid skubbe systemet mod lavere potentiel energi."

**What the topic is NOT (scope guard for the website agent).**

- **Not** the definition of kinetic energy, the work–kinetic-energy theorem or power. Those belong to
  `work-and-energy`; this topic *assumes* them and only adds $U$.
- **Not** the general law of conservation of energy across all forms (chemical, electrical, nuclear,
  thermal) — that is `energy-conservation` and `thermodynamics`. Here the scope is *mechanical*
  energy $E = K + U$ plus the work of non-conservative forces.
- **Not** gravitation as a central inverse-square field ($U = -GMm/r$). That is the `gravitation`
  topic; here gravity is *uniform near Earth's surface* and $U_g = mgh$.
- **Not** electric potential energy $U = kqQ/r$ or the definition of electric potential $V$; those are
  `electric-potential-currents`. The deck only *reuses* the vocabulary.
- **Not** rotational work, $W = \tau\,\Delta\theta$, or rotational kinetic energy — `rotation`.
- **Not** power, $P = dW/dt$ — `work-and-energy`.
- **Not** quantum potential wells / molecular bonding energies (mentioned in Lecture 9 as motivation
  only, with no course calculation attached).
- **Not** the full course-level statement "energy is never created or destroyed, only shuffled"
  (that is the framing of the DTU Energy recap note, `content_Energy_consv_Energy_Conservation_Copy_pdf.txt`).

**Two conventions the whole topic depends on.**

1. $g = 9.81\ \mathrm{m/s^2}$ is the course default, but **the source slides use 9.82** in their own
   numerical examples (e.g. the ball-thrown-up quiz uses $y_2 = v_1^2/(2g) = 10^2/(2\cdot 9.82) = 5\ \mathrm{m}$),
   the Energy Conservation note uses **9.82**, and the 2025 December exam uses **9.82**. Every
   calculator and worked example in this brief therefore takes $g$ as an **input**, defaulting to
   9.81, and states which value it used.
2. **Sign conventions:** $y$ (or $h$) positive upwards; $x$ positive to the right; the potential-energy
   zero point is *chosen by the student* and must be stated. Uphill motion is positive $y$; a
   conservative force does negative work when it opposes the displacement.

**Source-deck quiz statistics (real, from the Vevox results embedded in the deck).** These are
useful for the website's "what students get wrong" panels:

| Deck quiz | Correct answer | Class vote for it |
|---|---|---|
| Ball on string, vertical circle, $m=3$ kg, $R=2$ m, from lowest to highest point | $W_g = -118$ J and $W_T = 0$ | 0 % |
| "Where does the kinetic energy come from when a ball is dropped?" | (b) from the work done by gravity | 92 % |
| Pendulum positions A, B, C vs six graphs | (5), (2), (6) | 0 % |
| Ball thrown up at $10\ \mathrm{m/s}$: maximum height | 5 m | 55.56 % |
| Ball thrown up at $20\ \mathrm{m/s}$: speed at $y_3 = y_2/2$ | $v_3 > 10.0$ m/s (in fact $14.1$ m/s) | 46 % |
| Ball of mass $m$ on a table at height $d$: gravitational PE | "Vilkårlig værdi" (an arbitrary value) | 2 % |
| Two frictionless ramps of equal height, different length | They arrive with the same speed | 0 % |
| Block accelerating horizontally on a frictionless floor: which statement is correct | $\Delta K = W$ | 0 % |
| Block on a rough table stopping: what is true of the energy | $\Delta K = W_\text{friction}$ | 84 % |
| Box compressing a spring on a frictionless ramp | $U_g$ decreases, $U_s$ increases | 0 % |
| Particle moving in $-x$ on a $U(x)$ graph: where is the force zero? | where the slope is zero | — |

---

## 2. Concepts

### 2.1 Conservative forces and path independence

**Principle.** A force is *conservative* if the total work it does around any closed path is zero.
Equivalently, the work it does between two points is the same for every path connecting them. This
is a property of the *force field*, not of the object: it means the force can be described by a
scalar function of position alone (the potential energy), and that function exists only if the
force is conservative.

The course's own definition, verbatim from both decks:

> "En konservativ kraft er enhver kraft, for hvilken arbejdet $W$ langs enhver lukket vej ('path') er
> lig nul. Kræfter, som ikke opfylder dette, kaldes for ikke-konservative kræfter."

and the two practical corollaries the deck derives from it:

$$W_{A\to B} = -\,W_{B\to A} \qquad\text{and}\qquad W_{A\to B,\;\text{path }1} = W_{A\to B,\;\text{path }2}$$

**Governing equations.**

$$\boxed{W_{\text{closed}}=\oint \vec F\cdot d\vec r = 0}\tag{C1 — FUNDAMENTAL LAW (definition of a conservative force)}$$

$$\boxed{W_{A\to B} = \int_A^B \vec F\cdot d\vec r \quad\text{is independent of the path}}\tag{C2 — DERIVED FORMULA UNDER ASSUMPTIONS (holds iff C1 holds)}$$

$$\boxed{W_{A\to B} = -W_{B\to A}}\tag{C3 — DERIVED FORMULA UNDER ASSUMPTIONS (follows from C1 applied to the closed loop A→B→A)}$$

$$\boxed{W_{\text{tot}} = \int_A^B \sum_i \vec F_i\cdot d\vec r = \Delta K = K_2 - K_1}\tag{C4 — FUNDAMENTAL LAW (work–kinetic-energy theorem, imported from `work-and-energy`)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $W$ | work done by a force (energy transferred) | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $\vec F$ | force | N | $\mathrm{M\,L\,T^{-2}}$ |
| $d\vec r$ | infinitesimal displacement | m | L |
| $K$ | kinetic energy | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $A,B$ | two points in space (position vectors $\vec r_A,\vec r_B$) | — | — |
| "closed path" | a loop that returns to its starting point | — | — |

**Assumptions and validity.** The criterion is tested on a *specific* force field in a *specific*
region of space. A force can be conservative in one region and not in another. The theorem $W=\Delta K$
itself always holds (all forces, conservative or not); what conservativeness buys you is that the
*individual* work of a conservative force can be replaced by a difference of state functions.

**Common misconception.** "The tension in a string is a conservative force because the string pulls
along the string." It is not: the deck's own quiz on a ball on a string shows $W_T = 0$ over the
motion but $T$ does not vanish — the *work* vanishes because $\vec T \perp \vec v$ throughout, which
is a statement about this geometry, not about the force being conservative. A force can do zero work
on one path and non-zero work on another; then it is not conservative.

**Exam note.** The course's recurring trap is the *friction* case. The deck's "Sådan løser vi
opgaven" slide (labelled *Eksamen Aug. 2019*) insists on the three-step routine: **which forces
act? → are they conservative? → which forces do work?** With friction present, $E = K + U$ is
*not* conserved and $W_\text{nc} = \Delta E$ must be used instead. On the 2025 December exam,
Question 8 (cyclist coasting uphill from 45.0 km/h to 30.0 km/h over 5.00 m) is exactly this
shape: it needs $W_\text{air/friction} = \Delta E$.

---

### 2.2 Potential energy as a state function

**Principle.** For a conservative force, the work it does moving a body from a reference point to a
position can be stored as a number attached to that position. We define the potential energy so
that

$$U \equiv -W_{\text{by the force, reference} \to \text{position}}$$

so that $W = -\Delta U$. The deck states it in words:

> "Den potentielle energis nulpunkt vælges vilkårligt. Den potentielle energi af et legeme er et
> udtryk for det arbejde, det kræver at flytte legemet fra den potentielle energis nulpunkt
> (referencepunktet) til den faktiske position."

Because $U$ is defined only up to an additive constant, $U$ is not an observable; only *differences*
$\Delta U$ are.

**Governing equations.**

$$\boxed{U(\vec r) \equiv -\int_{\vec r_0}^{\vec r} \vec F(\vec r')\cdot d\vec r'}\tag{P1 — DERIVED FORMULA UNDER ASSUMPTIONS (defined only for conservative $\vec F$)}$$

$$\boxed{\Delta U = U_2 - U_1 = -\int_1^2 \vec F\cdot d\vec r = -W_{1\to 2}}\tag{P2 — DERIVED FORMULA UNDER ASSUMPTIONS (equivalent to P1)}$$

$$\boxed{W = -\Delta U \quad\Longleftrightarrow\quad \Delta K = -\Delta U \quad\Longleftrightarrow\quad K_1 + U_1 = K_2 + U_2}\tag{P3 — DERIVED FORMULA UNDER ASSUMPTIONS (energy conservation for a conservative force)}$$

$$\boxed{U(\vec r) + \text{const.}}\tag{P4 — MATHEMATICAL IDENTITY (the zero point is arbitrary; only differences are physical)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $U$ | potential energy | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $\vec r_0$ | reference position where $U=0$ | m | L |
| $\Delta U$ | change in potential energy | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $E = K + U$ | total mechanical energy | J | $\mathrm{M\,L^2\,T^{-2}}$ |

**Assumptions and validity.** P1 requires $\vec F$ conservative over the region between $\vec r_0$
and $\vec r$. If it is not, the integral depends on the path and no $U$ exists.

**Common misconception.** *"$U$ of a ball on a table is $mgd$."* The course quizzes exactly this:
> "En bold med masse $m$ ligger på et bord i højden $d$. Den gravitationelle potentielle energi for
> bolden er…" — and the correct option chosen by the class was **"Vilkårlig værdi" (an arbitrary
> value)**, not $mgd$. Only $2 % of the class voted for the correct answer, while $55\%$ voted
> $mgd$. $mgd$ is $U$ *relative to the floor as zero*, not $U$ itself. The deck's verdict:
> "Den potentielle energis nulpunkt vælges vilkårligt."

**Exam note.** Exam options frequently include "$U = 0$" as a distractor. Since the zero point is
free, "the potential energy is zero" is never a defensible answer unless the reference point has
been specified — the correct statement is always a *difference* $\Delta U$.

---

### 2.3 Gravitational potential energy near Earth's surface

**Principle.** Close to Earth's surface the gravitational field is uniform ($\vec F_g = m\vec g$
with $\vec g$ constant and pointing down). A uniform field has a potential that depends only on the
vertical coordinate, so $U_g = mgy$ (plus a constant). This is the deck's most-used formula.

**Governing equations.**

$$\boxed{U_g = mgh}\tag{G1 — DERIVED FORMULA UNDER ASSUMPTIONS (uniform $\vec g$; $h$ measured from the chosen zero)}$$

$$\boxed{\Delta U_g = mg(y_2 - y_1) = mg\,\Delta y}\tag{G2 — DERIVED FORMULA UNDER ASSUMPTIONS (uniform $\vec g$; the $\Delta$ form is the one that is reference-free)}$$

$$\boxed{W_{g,\,A\to B} = -mg(y_B - y_A) = mg(y_A - y_B)}\tag{G3 — DERIVED FORMULA UNDER ASSUMPTIONS (uniform $\vec g$)}$$

$$\boxed{\vec F_g = m\vec g,\qquad g = 9.81\ \mathrm{m/s^2}\ (\text{course default; slides use } 9.82)}\tag{G4 — FUNDAMENTAL LAW (uniform-field idealisation)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $U_g$ | gravitational potential energy | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $m$ | mass of the body | kg | M |
| $g$ | magnitude of gravitational acceleration | $\mathrm{m/s^2}$ | $\mathrm{L\,T^{-2}}$ |
| $h$ (or $y$) | height above the chosen zero level | m | L |
| $\Delta y$ | height difference (signed, up positive) | m | L |
| $\vec g$ | gravitational field, pointing down | $\mathrm{m/s^2}$ | $\mathrm{L\,T^{-2}}$ |

**Assumptions and validity.** Valid only where $g$ is effectively constant — i.e. within a few
Earth radii, and where the change in height is small compared with Earth's radius ($R_E \approx
6.4\times10^6$ m). For a $30$ m bungee jump the fractional variation of $g$ is $<0.05\%$, so the
uniform-field model is excellent. It also assumes the body is not deformed and that the Earth's
rotation/centrifugal term is ignored.

**Common misconception.** "Potential energy belongs to the object." The course treats $U_g$ as a
property of the *object–Earth system*; the deck's phrasing is "the work it takes to move the body
from the zero point to the actual position". Also: $U_g$ does **not** depend on the path, which is
why two ramps of equal height but different length give the same final speed (deck quiz; the class
split 0 % / 0 % / 0 % over the three options — a perfect trap).

**Exam note.** The 2025 training paper (`examTraining_Exam_training_Physics_PF_10062_2025_solutions.pdf`),
Question 6, is a pure $U_g \to K$ conversion: a 95.3 kg ski jumper starts at rest 130 m above the
landing point and arrives with $v = 28.0\ \mathrm{m/s}$; the official answer is
$E_v = mgh - \tfrac12mv^2 = 84.2$ kJ (option C), with $g = 9.81\ \mathrm{m/s^2}$.
Check: $95.3\cdot9.81\cdot130 = 121\,551$ J; $\tfrac12\cdot95.3\cdot28^2 = 37\,357$ J;
difference $= 84\,194$ J $\approx 84.2$ kJ. ✓

---

### 2.4 Elastic (spring) potential energy

**Principle.** A body is *elastic* if it returns to its original shape after being deformed
(deck wording: "Et legeme kaldes elastisk, hvis det returnerer til sin oprindelige form efter at
være deformeret"). A stretched spring stores energy. The deck derives the storage law rather than
asserting it: it starts from the work done by the spring force (computed in Chapter 7,
$W_s = \int F_x\,dx = \tfrac12k(x_1^2 - x_2^2)$) and *defines* $U_s$ so that $W_s = -\Delta U_s$.

**Governing equations.**

$$\boxed{U_s = \tfrac12 k x^2}\tag{S1 — DERIVED FORMULA UNDER ASSUMPTIONS (Hooke-law spring, $x$ measured from the unstretched length)}$$

$$\boxed{W_s = -\Delta U_s = \tfrac12 k x_1^2 - \tfrac12 k x_2^2}\tag{S2 — DERIVED FORMULA UNDER ASSUMPTIONS (work done *by* the spring force)}$$

$$\boxed{F_{s,x} = -k x}\tag{S3 — FUNDAMENTAL LAW (Hooke's law, $x$ the extension, restoring force opposite the displacement)}$$

$$\boxed{K_1 + U_{s,1} = K_2 + U_{s,2}\quad\text{(spring alone acting)}}\tag{S4 — DERIVED FORMULA UNDER ASSUMPTIONS (from P3 with $U = U_s$)}$$

$$\boxed{K_1 + \tfrac12 m v_1^2 = K_2 + \tfrac12 m v_2^2 + \tfrac12 k(x_2^2 - x_1^2)}\tag{S5 — DERIVED FORMULA UNDER ASSUMPTIONS (work–energy theorem with the spring, fully expanded)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $U_s$ | elastic potential energy stored in the spring | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $k$ | spring constant (stiffness) | N/m | $\mathrm{M\,T^{-2}}$ |
| $x$ | extension of the spring beyond its natural length (signed) | m | L |
| $F_{s,x}$ | spring force component along $x$ | N | $\mathrm{M\,L\,T^{-2}}$ |

**Assumptions and validity.** Hooke's law must hold over the whole range of $x$ used: the spring
must be linear, massless in the energy budget (or its own mass accounted for), must not be
compressed beyond its buckling limit, and the deformation must be reversible (no plastic yield, no
hysteresis). The deck notes the biological example: "Akillessenen virker som en naturlig fjeder.
Når den strækkes oplagres potentiel elastisk energi, der frigives når den afslappes, dvs. at den
reducerer mængden af arbejdet som lægmusklerne må udføre, når vi løber."

**Common misconception.** "The spring pushes the block, so the spring does positive work on it."
In the deck's own quiz ("En kasse slippes fra hvile på en friktionsløs rampe. Når kassen trykker
fjederen sammen, hvad sker der så med $U_g$ og $U_s$?") the correct answer was **$U_g$ decreases
while $U_s$ increases**, and *no* student chose it. The sign error is in thinking that a force
pointing in the direction of motion must do positive work; here the spring force opposes the
compression, so it does *negative* work and $U_s$ rises.

**Exam note.** The 2025 June exam (paper `10060 Fysik (PG) Physics (PF) 20250602`), Question 11,
is exactly the spring-energy question: two blocks, $m_A = 2.00$ kg and $m_B = 6.00$ kg, a light
compressed spring between them on a smooth table, released from rest; when the spring has fully
expanded and fallen away, block B is observed moving right at $1.00\ \mathrm{m/s}$; find the speed
of block A. The spring's elastic energy is the only energy source; conservation of momentum and of
energy give $v_A = 3.00\ \mathrm{m/s}$ (opposite in direction to B).

---

### 2.5 Mechanical energy conservation and the work of non-conservative forces

**Principle.** The deck's punchline is the *general* energy statement for a mechanical system:

$$K_1 + U_1 + W_{\text{other}} = K_2 + U_2$$

where $W_{\text{other}}$ is the work done by **all** forces other than the ones already represented
in $U$. In the deck's notation $W_\text{andre}$ ("the work done by all forces except $W_g$"):

> "Det arbejde $W_\text{andre}$ som alle andre kræfter end $W_g$ udfører, er lig med ændringen i den
> totale mekaniske energi $E$: $W_\text{andre} = E_2 - E_1 \iff W_\text{andre} = \Delta E$."

Note the direction of the logic: **energy conservation always holds; the *mechanical* energy is
what may or may not be conserved.** The deck says it explicitly in "Opsummering energibevarelse":
"Energibevarelse gælder ALTID selv hvis $W_\text{andre} \neq 0$, men den mekaniske energi er ikke
bevaret." The Energy Conservation note phrases the same thing as the extended energy equation
$K_1 + U_1 + E_\text{int} = K_2 + U_2$, where mechanical energy that is lost becomes internal
(thermal) energy.

**Governing equations.**

$$\boxed{K_1 + U_1 = K_2 + U_2 \quad\text{if } W_{\text{other}} = 0}\tag{E1 — DERIVED FORMULA UNDER ASSUMPTIONS (all forces conservative or doing no work)}$$

$$\boxed{K_1 + U_1 + W_{\text{other}} = K_2 + U_2 \quad\iff\quad W_{\text{other}} = \Delta E}\tag{E2 — DERIVED FORMULA UNDER ASSUMPTIONS (general mechanical-energy balance)}$$

$$\boxed{W_{\text{fric}} = -\mu_k N\,\Delta s}\tag{E3 — DERIVED FORMULA UNDER ASSUMPTIONS (kinetic friction on a horizontal surface, $N=mg$)}$$

$$\boxed{\Delta K = -\Delta U + W_{\text{other}}}\tag{E4 — DERIVED FORMULA UNDER ASSUMPTIONS (work–energy theorem split into conservative and non-conservative parts)}$$

$$\boxed{K_1 + U_1 + W_{\text{other}} = K_2 + U_2 + E_{\text{int}}}\tag{E5 — FUNDAMENTAL LAW (general energy conservation, stated in the Energy Conservation note)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $E = K + U$ | mechanical energy | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $W_\text{other}$ | work done by forces not represented in $U$ (friction, air drag, a motor, …) | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $\mu_k$ | kinetic (sliding) friction coefficient | dimensionless | 1 |
| $N$ | normal force | N | $\mathrm{M\,L\,T^{-2}}$ |
| $\Delta s$ | sliding distance | m | L |
| $E_\text{int}$ | internal (thermal) energy gained by the system | J | $\mathrm{M\,L^2\,T^{-2}}$ |

**Assumptions and validity.** $W_\text{other}$ must include *every* force that does work and is not
already in $U$. Forces that are perpendicular to the displacement do zero work and need not appear
(this is why the normal force drops out of the deck's Aug-2019 solution: "Men begge er $\perp$ på
bevægelsesretningen, så de bidrager ikke til arbejdet"). Kinetic friction $\mu_k$ is constant over
the sliding distance in E3; real friction is velocity- and temperature-dependent.

**Common misconception.** "$\Delta K = -\Delta U$ always." The deck deliberately un-teaches this:
> "Indtil nu har vi været i en 'luksusverdener', hvor vi kan skrive $\Delta K = -\Delta U$. Men det
> kræver, at vi kan beskrive kræfterne med potentiel energi. Det kan vi ikke altid. Det kan vi kun
> for konservative kræfter."

and then the quiz "En klods bevæger sig vandret og accelererer pga. en konstant kraft. Der er ingen
friktion." where the correct answer is $\Delta K = W$ (not $\Delta K = -\Delta U$).

**Exam note.** The deck's own worked example, labelled **"Eksamen Aug. 2019"**, is the canonical
exam-style problem and is reproduced in §5.2 and §9 below: a block slides down a smooth ramp
(height $H = 0.3$ m), crosses a rough horizontal section ($\mu_k = 0.1$), and stops; find the
entry speed. It exercises the "split the problem into a conservative part and a dissipative part"
routine that the deck labels *E-bevarelse (1)&(2)* and *Friktion (3)*.

---

### 2.6 Force from potential energy: the gradient relation

**Principle.** The deck's fourth learning objective is "kunne finde kraften fra et potentiale"
("be able to find the force from a potential"). Because $U$ is defined by an integral of the force,
differentiating gives the force back:

$$F_x = -\frac{dU}{dx}$$

In 3D this becomes the gradient, $\vec F = -\nabla U$. Physically, the *slope* of the potential
energy landscape is the force: a steep downhill slope is a large forward force, a flat region is
no force, an uphill slope is a backward force. The deck states:

> "Smart, når det er nemmere at beskrive energien end kræfterne — e.g., i komplekse baner eller i
> modeller af molekylbevægelser."

**Governing equations.**

$$\boxed{F_x = -\frac{dU}{dx}}\tag{F1 — DERIVED FORMULA UNDER ASSUMPTIONS (1D, differentiable $U(x)$, conservative force)}$$

$$\boxed{\vec F = -\nabla U = -\left(\frac{\partial U}{\partial x}\hat{\imath} + \frac{\partial U}{\partial y}\hat{\jmath} + \frac{\partial U}{\partial z}\hat{k}\right)}\tag{F2 — DERIVED FORMULA UNDER ASSUMPTIONS (3D, conservative force)}$$

$$\boxed{F_x = -\frac{d}{dx}\left(\tfrac12kx^2\right) = -kx}\tag{F3 — DERIVED FORMULA UNDER ASSUMPTIONS (spring potential recovers Hooke's law)}$$

$$\boxed{F_y = -\frac{d}{dy}(mgy) = -mg}\tag{F4 — DERIVED FORMULA UNDER ASSUMPTIONS (gravitational potential recovers the uniform field)}$$

$$\boxed{U = -\alpha x^2 \;\Rightarrow\; F_x = +2\alpha x}\tag{F5 — DERIVED FORMULA UNDER ASSUMPTIONS (worked example of an inverted parabola: unstable equilibrium at $x=0$)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $F_x$ | component of the force along $x$ | N | $\mathrm{M\,L\,T^{-2}}$ |
| $\nabla U$ | gradient of the scalar field $U$ | N | $\mathrm{M\,L\,T^{-2}}$ |
| $\hat\imath,\hat{\jmath},\hat{k}$ | unit vectors of a right-handed Cartesian frame | — | — |
| $\alpha$ | curvature coefficient of $U = -\alpha x^2$ | J/m² | $\mathrm{M\,T^{-2}}$ |

**Assumptions and validity.** Requires $U$ to be differentiable and $\vec F$ to be conservative in
the region of interest. If $U$ has a corner (a kink), the force has a discontinuity; if $U$ is
multi-valued, no single force exists.

**Common misconception.** "The force points from high $U$ to low $U$." Correct only in 1D, and only
in the sense that $\vec F$ has a component down the gradient. In general $\vec F = -\nabla U$ is
*perpendicular to the level curves* of $U$, not along them; the force is never "along the slope of
the graph" in the plane of the graph for a 2D potential.

**Exam note.** The deck's quiz — "Grafen viser den potentielle energi $U$ for en partikel, der
bevæger sig i den negative $x$-retning. Ved hvilket punkt er kraften nul?" — is answered
**"Når hældningen er nul, så er kraften også nul"**, i.e. $dU/dx = 0$. The companion question
" Ved hvilket punkt bremser partiklen?" is answered by the deck's reasoning: at a point where the
slope is negative (so $F>0$ while the particle moves in $-x$), $W = F\Delta x < 0$, hence
$\Delta K < 0$ and the particle slows down.

---

### 2.7 Energy landscapes, equilibrium points and energy diagrams (Bridge concept)

**Principle.** (Bridge: the concept is borrowed from `energy-conservation` / `harmonic-motion` and
from the course's "energidiagrammer / potentialfunktioner" agenda item, but the *reading* of a
$U(x)$ graph is where the deck spends its last slides, so it belongs here.) A potential energy
function $U(x)$ drawn as a curve is the "energy landscape". From it one can read, without any
force diagram:

- where the force is zero (horizontal tangent, $dU/dx = 0$) → **equilibrium points**;
- whether that equilibrium is **stable** (a local *minimum* of $U$: the system is pushed back) or
  **unstable** (a local *maximum*: it is pushed away);
- where the kinetic energy is largest (where $U$ is smallest along the path) and where the particle
  stops (where $U$ reaches the total energy $E$);
- the turning points: $x$ where $U(x) = E$.

**Governing equations.**

$$\boxed{F_x = 0 \;\Longleftrightarrow\; \frac{dU}{dx} = 0}\tag{L1 — DERIVED FORMULA UNDER ASSUMPTIONS (equilibrium condition)}$$

$$\boxed{\text{stable equilibrium} \;\Longleftrightarrow\; U''(x_{\text{eq}}) > 0}\tag{L2 — DERIVED FORMULA UNDER ASSUMPTIONS (local minimum of $U$)}$$

$$\boxed{\text{unstable equilibrium} \;\Longleftrightarrow\; U''(x_{\text{eq}}) < 0}\tag{L3 — DERIVED FORMULA UNDER ASSUMPTIONS (local maximum of $U$)}$$

$$\boxed{K(x) = E - U(x)}\tag{L4 — DERIVED FORMULA UNDER ASSUMPTIONS (energy conservation in one dimension, $E$ the total mechanical energy)}$$

$$\boxed{K(x) \ge 0 \;\Longrightarrow\; U(x) \le E}\tag{L5 — MATHEMATICAL IDENTITY (the particle can only reach $x$ where $U(x) \le E$)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $U(x)$ | potential energy as a function of position | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $E$ | conserved total mechanical energy | J | $\mathrm{M\,L^2\,T^{-2}}$ |
| $x_{\text{eq}}$ | equilibrium position | m | L |
| $U''$ | curvature of $U$ | J/m² | $\mathrm{M\,T^{-2}}$ |

**Assumptions and validity.** One degree of freedom and a conservative force; multi-dimensional
landscapes need the gradient and a multidimensional energy surface.

**Common misconception.** "A point where $F=0$ is always an equilibrium point you can rest at."
The deck is explicit: *"Det koster energi at komme væk fra et sådan et ligevægtspunkt"* — a point
where $F=0$ but $U$ has a *maximum* is an **unstable** equilibrium (the deck's example
$U = -\alpha x^2$, $F_x = +2\alpha x$: objects are pushed *away* from the centre). The deck's quiz
"Hvilke punkter er stabile ligevægtspunkter" answers this with the two sentences:
- "Stabilt ligevægtspunkt: svært at komme væk fra"
- "Ustabilt ligevægtspunkt: nemt at komme væk herfra"

**Exam note.** The **2025 training paper, Question 7** is a pure energy-diagram question: a bungee
jumper falls from a bridge, the rope's unstretched length is $l = 20$ m, and four curves (i)–(iv)
show $U$, $U_s$, $K$ and $E$ as functions of the fallen distance $x$. The official solution
(`examTraining_Exam_training_Physics_PF_10062_2025_solutions.pdf`) states:

> "Only conservative forces are acting, so the mechanical energy is conserved (iv). The gravitational
> potential energy decreases linearly with the height (i). The elastic potential energy begins to
> increase when the elastic rope is being stretched (ii). The kinetic energy is always positive (iii)."
> Correct answers: **A), E), H), L)**.

That single question tests: (a) $U_g$ is *linear* in height; (b) $U_s = 0$ until the rope starts
stretching at $x = l$; (c) $K \ge 0$ always; (d) $E$ is a horizontal line.

---

## 3. Equation catalogue

Every equation the topic needs, including the rearrangements the exercise sheets actually ask for.
`§` references are to derivations in **section 4** of this brief.

| # | Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|---|
| Q1 | $W_{\text{closed}}$ | $\displaystyle\oint \vec F\cdot d\vec r = 0$ | Work around a closed loop; zero defines a conservative force | J | $\mathrm{M\,L^2T^{-2}}$ | Single force field in a region; test on at least one loop | §4.1 |
| Q2 | $W_{A\to B}$ | $\displaystyle\int_A^B \vec F\cdot d\vec r$ | Work done by $\vec F$ from $A$ to $B$ | J | $\mathrm{M\,L^2T^{-2}}$ | Any force, any path | §4.1 |
| Q3 | $W_{A\to B}$ | $W_{A\to B} = -W_{B\to A}$ | Reversibility of a conservative force's work | J | $\mathrm{M\,L^2T^{-2}}$ | Conservative $\vec F$ only | §4.1 |
| Q4 | $W_{A\to B}$ | $W_{A\to B,\text{path 1}} = W_{A\to B,\text{path 2}}$ | Path independence | J | $\mathrm{M\,L^2T^{-2}}$ | Conservative $\vec F$ only | §4.1 |
| Q5 | $W_{\text{tot}}$ | $W_{\text{tot}} = \Delta K = K_2 - K_1$ | Work–kinetic-energy theorem | J | $\mathrm{M\,L^2T^{-2}}$ | Always; classical point mass | §4.4 |
| Q6 | $U$ | $\displaystyle U(\vec r) = -\int_{\vec r_0}^{\vec r}\vec F\cdot d\vec r'$ | Potential energy as work-to-reference, negated | J | $\mathrm{M\,L^2T^{-2}}$ | Conservative $\vec F$; reference point must be stated | §4.2 |
| Q7 | $\Delta U$ | $\Delta U = -\int_1^2 \vec F\cdot d\vec r = -W_{1\to2}$ | Change in potential energy equals minus the work | J | $\mathrm{M\,L^2T^{-2}}$ | Conservative $\vec F$ | §4.2, §4.4 |
| Q8 | $U$ | $U \to U + \text{const.}$ | Zero-point arbitrariness | J | $\mathrm{M\,L^2T^{-2}}$ | Always (only $\Delta U$ is physical) | §4.2 |
| Q9 | $U_g$ | $U_g = m g h$ | Gravitational potential energy | J | $\mathrm{M\,L^2T^{-2}}$ | Uniform $g$ (near Earth's surface) | §4.3 |
| Q10 | $\Delta U_g$ | $\Delta U_g = m g (y_2 - y_1) = m g\,\Delta y$ | Height-only change in gravitational PE | J | $\mathrm{M\,L^2T^{-2}}$ | Uniform $g$; $y$ up positive | §4.3 |
| Q11 | $W_g$ | $W_g = -m g (y_B - y_A) = m g (y_A - y_B)$ | Work done by gravity between two heights | J | $\mathrm{M\,L^2T^{-2}}$ | Uniform $g$ | §4.3 |
| Q12 | $\vec F_g$ | $\vec F_g = m\vec g$ | Gravity as a uniform field | N | $\mathrm{MLT^{-2}}$ | Near Earth's surface; $g\approx9.81$ (slides: 9.82) | — |
| Q13 | $U_s$ | $U_s = \tfrac12 k x^2$ | Elastic energy stored in a spring | J | $\mathrm{M\,L^2T^{-2}}$ | Linear (Hooke) spring, reversible deformation | §4.5 |
| Q14 | $W_s$ | $W_s = -\Delta U_s = \tfrac12 k x_1^2 - \tfrac12 k x_2^2$ | Work done *by* the spring force | J | $\mathrm{M\,L^2T^{-2}}$ | Hooke-law spring | §4.5 |
| Q15 | $F_{s,x}$ | $F_{s,x} = -k x$ | Hooke's law (restoring force) | N | $\mathrm{MLT^{-2}}$ | Linear regime | §4.7 |
| Q16 | $E$ | $E = K + U$ | Total mechanical energy | J | $\mathrm{M\,L^2T^{-2}}$ | Conservative forces only | §4.4 |
| Q17 | — | $K_2 + U_2 = K_1 + U_1$ | Mechanical-energy conservation | J | $\mathrm{M\,L^2T^{-2}}$ | Only conservative forces do work | §4.4 |
| Q18 | — | $K_2 + U_2 = K_1 + U_1 + W_{\text{other}}$ | Mechanical-energy balance with non-conservative work | J | $\mathrm{M\,L^2T^{-2}}$ | General; $W_{\text{other}}$ = work of all remaining forces | §4.6 |
| Q19 | $W_{\text{other}}$ | $W_{\text{other}} = \Delta E = E_2 - E_1$ | Non-conservative work equals change in mechanical energy | J | $\mathrm{M\,L^2T^{-2}}$ | General | §4.6 |
| Q20 | $W_{\text{fric}}$ | $W_{\text{fric}} = -\mu_k N\,\Delta s$ | Work of kinetic friction (opposite the motion) | J | $\mathrm{M\,L^2T^{-2}}$ | Horizontal surface, $N=mg$, constant $\mu_k$ | §4.6 |
| Q21 | $F_x$ | $\displaystyle F_x = -\frac{dU}{dx}$ | Force from the slope of the potential | N | $\mathrm{MLT^{-2}}$ | 1D, differentiable $U(x)$, conservative | §4.7 |
| Q22 | $\vec F$ | $\displaystyle \vec F = -\nabla U$ | Gradient form (3D) | N | $\mathrm{MLT^{-2}}$ | 3D, conservative, differentiable $U$ | §4.7 |
| Q23 | $K(x)$ | $K(x) = E - U(x)$ | Kinetic energy read off an energy landscape | J | $\mathrm{M\,L^2T^{-2}}$ | Conservative, 1 DOF | §4.8 |
| Q24 | $x_{\text{eq}}$ | $F_x(x_{\text{eq}})=0 \iff dU/dx = 0$ | Equilibrium position | m | L | Conservative, 1 DOF | §4.8 |
| Q25 | — | $U''(x_{\text{eq}})>0$ (min) / $<0$ (max) | Stability test for equilibrium | J/m² | $\mathrm{MT^{-2}}$ | Smooth $U$ | §4.8 |
| Q26 | $v$ | $\displaystyle v = \sqrt{2g\,\Delta y}$ | Speed from a height change (free fall / throw) | m/s | $\mathrm{LT^{-1}}$ | Conservative gravity, released from rest at the top | §4.9 |
| Q27 | $v$ | $\displaystyle v = \sqrt{2gR(1-\cos\theta)}$ | Pendulum speed at the lowest point | m/s | $\mathrm{LT^{-1}}$ | Massless inextensible string, no losses | §4.9 |
| Q28 | $T$ | $\displaystyle T = mg(3 - 2\cos\theta)$ | String tension at the bottom of a pendulum swing | N | $\mathrm{MLT^{-2}}$ | Same as Q27 | §4.9 |
| Q29 | $d$ | $\displaystyle d = \frac{mg}{k}\left(1 + \sqrt{1 + \frac{2kh}{mg}}\right)$ | Maximum compression of a vertical spring | m | L | Spring compressed vertically; $h$ = free-fall gap | §4.10 |
| Q30 | $k$ | $\displaystyle k = \frac{2 m g (H + L)}{L^{2}}$ | Spring constant from a bungee-jump energy balance | N/m | $\mathrm{MT^{-2}}$ | Neglect the body as a point mass at the COM; $L$ = stretch | §4.11 |
| Q31 | $\vec F$ | $\vec F = -\nabla U$; in components $F_x=-\partial U/\partial x$, $F_y=-\partial U/\partial y$, $F_z=-\partial U/\partial z$ | 3D gradient, the deck's final "Résumé" line | N | $\mathrm{MLT^{-2}}$ | Conservative forces | §4.7 |
| Q32 | $E_v$ | $\displaystyle E_v = mgh - \tfrac12 m v^2$ | Thermal energy generated by drag/friction in a fall | J | $\mathrm{M\,L^2T^{-2}}$ | Conservative gravity only; $v$ the speed at the end | §4.6 |

**Rearrangements the exercise sheets explicitly ask for** (all present in the official solutions):

| Asked for | Rearrangement | Where it appears |
|---|---|---|
| $v$ at a height $h$ above a reference | $\displaystyle v = \sqrt{v_0^2 + 2g(y_0 - y)}$ | Deck quiz (ball thrown up at 20 m/s); 2025 June Q4 (two balls) |
| $v$ at the top of a throw | $\displaystyle v_2 = \sqrt{v_1^2 - 2g\,\Delta y}$ | Deck quiz: $y_2 = v_1^2/(2g)$ |
| Maximum height from a launch speed | $\displaystyle y_{\max} = \frac{v_1^2}{2g}$ | Deck quiz: $10^2/(2\cdot 9.82) = 5$ m |
| Speed at half the maximum height | $\displaystyle v_3 = v_1/\sqrt{2}$ | Deck quiz: $v_3 = 14.1$ m/s from $v_1 = 20$ m/s |
| $\theta_c$ for leaving a circular track | $\displaystyle \cos\theta_c = -\tfrac{2}{3}$ | Ch. 8 Problem 4(c) → $131.8^\circ$ |
| $h$ at which a block first stops in a frictional valley | $\displaystyle h = \tfrac34 d$ | Ch. 8 Problem 6 → option D |
| $v_3$ at the end of a rough horizontal section | $\displaystyle v_3 = \sqrt{2gh}$ | Ch. 8 Problem 2(a) → option D |
| Work of friction over a rough section | $\displaystyle W = mg(h - H)$ | Ch. 8 Problem 2(b) → option C |
| Minimum $d$ for a full pendulum rotation | $\displaystyle d = \tfrac35 L$ | Ch. 8 Problem 8 |
| Spring energy converted to speed of two blocks | $\displaystyle v_A = \frac{m_B}{m_A}v_B$ | 2025 June Q11 → $3.00$ m/s |

---

## 4. Derivations

### 4.1 Conservative force ⇒ path independence and reversibility

**Starting point.** The line-integral definition of work, $W_{A\to B} = \int_A^B \vec F\cdot d\vec r$, and
the definition of a conservative force: $W_{\text{closed}} = \oint \vec F \cdot d\vec r = 0$.

**Mathematical assumptions.** $\vec F$ is a single-valued function of position $\vec F(\vec r)$ (a
force field); the path is piecewise smooth; integrals exist.

**Step-by-step algebra.**

1. Take two arbitrary paths $P_1$ and $P_2$ from $A$ to $B$. Form the closed loop
   $A \xrightarrow{P_1} B \xrightarrow{P_2} A$ (path 2 traversed backwards).
2. Split the closed-loop integral into the two pieces:
   $$\oint \vec F\cdot d\vec r = \int_{A}^{B}\!\!\text{(path 1)} \vec F\cdot d\vec r - \int_{A}^{B}\!\!\text{(path 2)} \vec F\cdot d\vec r = W_{A\to B}^{(1)} - W_{A\to B}^{(2)}.$$
3. Conservative $\vec F$ ⇒ the left-hand side is $0$:
   $$0 = W_{A\to B}^{(1)} - W_{A\to B}^{(2)} \;\Longrightarrow\; W_{A\to B}^{(1)} = W_{A\to B}^{(2)}.$$
   This is **path independence**.
4. Now choose the two paths to be $A\to B$ and the reverse of the same path $B\to A$. Then
   $$W_{A\to B} + W_{B\to A} = 0 \;\Longrightarrow\; W_{A\to B} = -W_{B\to A}.$$
   This is **reversibility**.
5. Because the work no longer depends on the path, it can be written as a difference of a function
   of the endpoints only:
   $$W_{A\to B} = f(\vec r_B) - f(\vec r_A).$$
   Choosing $f \equiv -U$ gives $W_{A\to B} = U_A - U_B = -\Delta U$.

**Final expression.** $W_{A\to B} = W_{A\to B}^{(1)} = W_{A\to B}^{(2)}$, $W_{A\to B} = -W_{B\to A}$,
and therefore $W = -\Delta U$.

**Physical interpretation.** A conservative force stores its work in the configuration of the
system, so the system's future does not depend on how it got there. That is precisely what makes
"energy" a state function rather than a path integral.

**Where the derivation breaks down.** If $\vec F$ depends on time (e.g. a magnetic force), on the
velocity of the body (e.g. drag $\vec F = -c\vec v$, or a magnetic force on a moving charge), or on
the history of the body (friction), then $\oint \vec F\cdot d\vec r \ne 0$ and no $U$ exists.

---

### 4.2 Definition of potential energy and the arbitrariness of the zero point

**Starting point.** The work–kinetic-energy theorem for a *single* conservative force:
$W_{1\to2} = \Delta K = K_2 - K_1$.

**Mathematical assumptions.** $\vec F$ conservative on the region of interest.

**Step-by-step algebra.**

1. We want a function $U$ of position with $W_{1\to2} = -\Delta U$. Define
   $$U(\vec r) \equiv -\int_{\vec r_0}^{\vec r} \vec F(\vec r')\cdot d\vec r'.$$
2. Evaluate the difference:
   $$\Delta U = U(\vec r_2) - U(\vec r_1) = -\int_{\vec r_0}^{\vec r_2}\vec F\cdot d\vec r' + \int_{\vec r_0}^{\vec r_1}\vec F\cdot d\vec r'.$$
3. Path independence lets us concatenate the two integrals into one:
   $$\Delta U = -\left(\int_{\vec r_0}^{\vec r_2} - \int_{\vec r_0}^{\vec r_1}\right)\vec F\cdot d\vec r' = -\int_{\vec r_1}^{\vec r_2}\vec F\cdot d\vec r' = -W_{1\to2}.$$
4. Since only differences appear, replacing $\vec r_0$ by any other reference point adds a constant:
   $$U(\vec r) \to U(\vec r) + \text{const.},\qquad \Delta U \text{ unchanged}.$$
5. Substituting $\Delta U = -W$ into the work–energy theorem:
   $$W = \Delta K \quad\text{and}\quad W = -\Delta U \quad\Longrightarrow\quad \Delta K = -\Delta U \quad\Longrightarrow\quad K_1 + U_1 = K_2 + U_2.$$

**Final expression.** $\boxed{\Delta U = -W,\quad \Delta K = -\Delta U,\quad K_1 + U_1 = K_2 + U_2}$.

**Physical interpretation.** $U$ is "the work you would have to do, against the force, to bring the
body from the reference point out to where it is". The energy is not *in* the body alone; it is in
the body–source configuration (body–Earth, body–spring).

**Where the derivation breaks down.** If the force is not conservative, step 3 (concatenating the
integrals) is invalid: the integral $\int_{\vec r_1}^{\vec r_2}\vec F\cdot d\vec r'$ depends on the
path and $U$ cannot be defined.

---

### 4.3 Gravitational potential energy from the uniform-field integral

**Starting point.** $\vec F_g = m\vec g$ (uniform field, constant $\vec g$).

**Mathematical assumptions.** $g$ constant over the region; only the vertical coordinate matters;
the work is $\int \vec F\cdot d\vec r = F\,s\cos\phi$.

**Step-by-step algebra.**

1. Take the displacement from $A$ (height $y_A$) to $B$ (height $y_B$). The vertical component of
   the displacement is $\Delta y = y_B - y_A$; the horizontal displacement contributes nothing
   because $\vec F_g$ has no horizontal component.
2. The angle between $\vec F_g$ (downward) and the displacement satisfies
   $\cos\phi = -\dfrac{\Delta y}{\Delta s}$ where $\Delta s$ is the path length.
3. Therefore
   $$W_g = F_g\,\Delta s\,\cos\phi = mg\,\Delta s\left(-\frac{\Delta y}{\Delta s}\right) = -mg\,\Delta y = -mg(y_B - y_A).$$
4. By definition $\Delta U_g = -W_g$:
   $$\Delta U_g = mg(y_B - y_A) = mg\,\Delta y.$$
5. Fixing $U_g = 0$ at $y = 0$ gives $U_g = mgy \equiv mgh$.

**Final expression.** $\boxed{U_g = mgh,\quad \Delta U_g = mg\,\Delta y,\quad W_g = -mg\,\Delta y}$.

**Physical interpretation.** Only the *height* matters; the path is irrelevant. Gravity is
conservative precisely because its work depends on $\Delta y$ alone. This is why the two-ramp
question ("the one path is longer than the other") has the answer "same final speed".

**Where the derivation breaks down.** For a non-uniform field (gravity far from Earth, $U = -GMm/r$)
the horizontal position matters too and $U_g = mgh$ is wrong; for $g$ varying appreciably,
$\Delta U_g = -\int m g(y)\,\mathrm{d}y$.

---

### 4.4 From the work–kinetic-energy theorem to mechanical-energy conservation

**Starting point.** $W_{\text{tot}} = \int \sum_i \vec F_i\cdot d\vec r = \Delta K$.

**Mathematical assumptions.** The set of forces splits into a conservative set $\{F_c\}$ (those with
a potential energy) and a remainder $\{F_{\text{other}}\}$.

**Step-by-step algebra.**

1. Split the total work:
   $$W_{\text{tot}} = \sum_{i\in c} W_i + \sum_{j\in\text{other}} W_j = W_c + W_{\text{other}}.$$
2. For the conservative part, $W_c = -\Delta U$ (by §4.2). So
   $$\Delta K = W_{\text{tot}} = -\Delta U + W_{\text{other}}.$$
3. Rearranged:
   $$\Delta K + \Delta U = W_{\text{other}} \quad\Longleftrightarrow\quad K_2 + U_2 = K_1 + U_1 + W_{\text{other}}.$$
4. Define the mechanical energy $E = K + U$. Then
   $$\Delta E = W_{\text{other}}.$$
5. **Special case A** — only conservative forces (or forces doing zero work): $W_{\text{other}} = 0$
   ⇒ $\Delta E = 0$ ⇒ $E = K + U = $ const.
6. **Special case B** — only friction does extra work on a horizontal surface:
   $$W_{\text{other}} = W_{\text{fric}} = -\mu_k N\,\Delta s = -\mu_k mg\,\Delta s.$$
   Then $\Delta E = -\mu_k mg\,\Delta s < 0$: mechanical energy decreases by exactly the energy
   dissipated as heat.
7. **Special case C** — the extended statement: the lost mechanical energy appears as internal
   energy, $E_{\text{int}}$, so $K_1 + U_1 + E_{\text{int}} = K_2 + U_2$ (Energy Conservation note,
   "Den udvidede energisætning").

**Final expression.** $\boxed{K_2 + U_2 = K_1 + U_1 + W_{\text{other}},\quad W_{\text{other}} = \Delta E}$.

**Physical interpretation.** *Energy* is always conserved; what is conserved in a frictionless
mechanical problem is the *mechanical part* $E = K + U$. Friction does not destroy energy, it
moves it from the mechanical budget into the internal (thermal) budget.

**Where the derivation breaks down.** If the "other" forces do work that is not captured by a
scalar $W$ (e.g. a force whose line of action depends on the history, or a non-conservative field),
$W_{\text{other}}$ must be computed as a path integral and the scalar balance is still valid only
if the force is constant along the path (as $\mu_k N$ is on a flat table).

---

### 4.5 Elastic potential energy from the work done by a spring

**Starting point.** Hooke's law $F_{s,x} = -kx$, and the Chapter-7 result for the work of a
position-dependent force, $W = \int_{x_1}^{x_2} F_x\,dx$.

**Mathematical assumptions.** Linear spring; $x$ measured from the unstretched length; the spring
is the only force doing work (or its work is isolated).

**Step-by-step algebra.**

1. Compute the work done **by** the spring when it relaxes from $x_1$ to $x_2$:
   $$W_s = \int_{x_1}^{x_2} F_{s,x}\,dx = \int_{x_1}^{x_2} (-kx)\,dx = -k\left[\frac{x^2}{2}\right]_{x_1}^{x_2} = -\frac{k}{2}(x_2^2 - x_1^2) = \frac{k}{2}(x_1^2 - x_2^2).$$
2. Define the elastic energy so that $W_s = -\Delta U_s$:
   $$U_s(x) \equiv \frac12 k x^2.$$
   Check: $\Delta U_s = \frac12 k x_2^2 - \frac12 k x_1^2$, so $-\Delta U_s = \frac12 k(x_1^2 - x_2^2) = W_s$. ✓
3. Combine with the work–energy theorem for a system acted on by the spring alone:
   $$W_{\text{tot}} = W_s = \Delta K = K_2 - K_1$$
   $$\frac12 k(x_1^2 - x_2^2) = \frac12 m v_2^2 - \frac12 m v_1^2$$
   $$\Longrightarrow\quad \frac12 m v_1^2 + \frac12 k x_1^2 = \frac12 m v_2^2 + \frac12 k x_2^2.$$
4. With gravity also present, the full balance is
   $$\frac12 m v_1^2 + mg y_1 + \frac12 k x_1^2 = \frac12 m v_2^2 + mg y_2 + \frac12 k x_2^2.$$
5. Differentiate the definition to recover the force (cross-check of §4.7):
   $$\frac{dU_s}{dx} = kx \quad\Longrightarrow\quad F_{s,x} = -\frac{dU_s}{dx} = -kx,$$
   which reproduces Hooke's law exactly. ✓

**Final expression.** $\boxed{U_s = \tfrac12 k x^2,\quad W_s = -\Delta U_s = \tfrac12 k(x_1^2 - x_2^2)}$
and the spring-only conservation law
$\tfrac12 mv_1^2 + \tfrac12 kx_1^2 = \tfrac12 mv_2^2 + \tfrac12 kx_2^2$.

**Physical interpretation.** Energy stored in the deformation of the spring. The deck's comment:
"Når fjederen strækkes: $U$ stiger, energi lagres. Når fjederen trækker tilbage: $U$ falder, energi
bliver til kinetisk energi." And the reason the course introduces $U_s$ at all:
> "Vi introducerer potentiel energi $U_\text{el}$ for at slippe for at integrere hver gang. Vi gør
> præcis det samme som før — vi giver arbejdet et navn: potentiel energi."

**Where the derivation breaks down.** For a non-linear spring ($F \ne -kx$) the definition still works
but $U_s \ne \tfrac12 kx^2$; one must integrate $U_s = \int_0^x F(-x')\,dx'$. For a spring with mass,
part of the stored energy is kinetic.

---

### 4.6 Non-conservative work equals the change in mechanical energy (the "Eksamen Aug. 2019" case)

**Starting point.** The general balance of §4.4, applied to the deck's labelled exam problem:
a block of mass $m$ slides down a smooth ramp from height $H$ onto a rough horizontal section
(length $\Delta s$, kinetic friction coefficient $\mu_k$) and stops.

**Mathematical assumptions.** Smooth ramp (no friction); rough horizontal section with constant
$\mu_k$; $N = mg$ on the horizontal section; air resistance neglected; $g$ constant.

**Step-by-step algebra — part (1): the conservative section, from the top of the ramp to the
bottom (points 1 → 2).**

1. Forces: gravity only (normal force is $\perp$ to the motion, so $W_N = 0$).
2. Energy conservation ($W_{\text{other}} = 0$):
   $$E_1 = E_2 \;\Longrightarrow\; K_1 + U_1 = K_2 + U_2.$$
3. Take the bottom of the ramp as the zero of $U$, and let the block start from rest at height $H$:
   $$K_1 = 0,\quad U_1 = mgH;\qquad K_2 = \tfrac12 m v_1^2,\quad U_2 = 0.$$
4. Hence
   $$mgH = \tfrac12 m v_1^2 \;\Longrightarrow\; \boxed{v_1 = \sqrt{2gH}}.$$
   (The deck prints exactly this: "$v_1 = \sqrt{2gH}$".)

**Step-by-step algebra — part (2): the rough section (points 2 → 3).**

5. Forces: gravity (down), normal force (up), friction (horizontal, opposite the motion). Only
   friction does work.
6. Newton's first law vertically: $\Sigma F_y = N - mg = 0 \Rightarrow N = mg$.
7. Newton's first law horizontally: $\Sigma F_x = -f_k = 0 \Rightarrow f_k = \mu_k N = \mu_k mg$.
8. Work of friction:
   $$W_{\text{other}} = \vec F\cdot\Delta\vec s = -f_k\,\Delta s = -\mu_k mg\,\Delta s.$$
9. Mechanical-energy balance:
   $$W_{\text{other}} = \Delta E = E_3 - E_2 = (K_3 + U_3) - (K_2 + U_2).$$
10. The block stops, $K_3 = 0$, and $U_2 = U_3 = 0$ (same height):
    $$-\mu_k mg\,\Delta s = (0 + 0) - (\tfrac12 m v_1^2 + 0) = -\tfrac12 m v_1^2.$$
11. Cancel $m$:
    $$\mu_k g\,\Delta s = \frac12 v_1^2 = gH \quad\Longrightarrow\quad \boxed{\Delta s = \frac{H}{\mu_k}}.$$
12. Insert the deck's numbers $H = 0.3$ m, $\mu_k = 0.1$: $\Delta s = 0.3/0.1 = 3$ m — exactly the
    deck's printed result "$H/\mu_k = 0.3/0.1 = 3$ m". ✓

**Final expression.** $v_1 = \sqrt{2gH}$ (smooth section), $\Delta s = H/\mu_k$ (rough section), and
in general $W_{\text{other}} = \Delta E$.

**Physical interpretation.** The mechanical energy lost to friction is exactly the thermal energy
generated. The deck's summary of what it did:
> "Vi opdelte problemet i to dele: en del med $E$-bevarelse (1)&(2) og en med friktion (3).
> $E$-bevarelse: $\Delta E = 0$ (1)&(2). Friktion: $W_{\text{andre}} = \Delta E = \vec F\cdot\Delta\vec s$
> (kst. kraft) (3). Metoden bestemmes af kræfterne."

**Where the derivation breaks down.** If the rough section is inclined, $N \ne mg$ and the friction
work becomes $-\mu_k mg\cos\theta\,\Delta s$; if $\mu_k$ varies with speed, the work must be
integrated. Also, if the block does not actually stop within the section, $K_3 \ne 0$ and step 10
fails.

---

### 4.7 Force from potential energy: $F = -\nabla U$

**Starting point.** The definition $U(\vec r) = -\int_{\vec r_0}^{\vec r}\vec F\cdot d\vec r'$.

**Mathematical assumptions.** $\vec F$ conservative; $U$ twice differentiable in the region.

**Step-by-step algebra — 1D first.**

1. Consider two nearby points $x$ and $x + \mathrm{d}x$:
   $$U(x + \mathrm{d}x) - U(x) = -\int_x^{x+\mathrm{d}x} F_x(x')\,\mathrm{d}x' \approx -F_x(x)\,\mathrm{d}x.$$
2. Divide by $\mathrm{d}x$ and take the limit $\mathrm{d}x \to 0$:
   $$\frac{\mathrm{d}U}{\mathrm{d}x} = -F_x(x) \quad\Longrightarrow\quad \boxed{F_x = -\frac{\mathrm{d}U}{\mathrm{d}x}}.$$
3. **Alternative derivation from the work–energy theorem** (the deck's "Når vi kan integrere, kan vi
   også differentiere" slide): for a displacement $\mathrm{d}x$ with no change in kinetic energy
   beyond the conservative force, $\Delta K = F_x\,\mathrm{d}x = -\Delta U = -\frac{\mathrm{d}U}{\mathrm{d}x}\mathrm{d}x$, which gives the same result.

**Step-by-step algebra — 3D.**

4. In Cartesian components the line element is $d\vec r = \mathrm{d}x\,\hat\imath + \mathrm{d}y\,\hat{\jmath} + \mathrm{d}z\,\hat{k}$, so
   $$\mathrm{d}U = -\vec F\cdot d\vec r = -\left(F_x\,\mathrm{d}x + F_y\,\mathrm{d}y + F_z\,\mathrm{d}z\right).$$
5. Matching coefficients of the independent differentials:
   $$F_x = -\frac{\partial U}{\partial x},\qquad F_y = -\frac{\partial U}{\partial y},\qquad F_z = -\frac{\partial U}{\partial z}.$$
6. In vector form: $\boxed{\vec F = -\nabla U}$, where
   $\nabla U = \frac{\partial U}{\partial x}\hat\imath + \frac{\partial U}{\partial y}\hat{\jmath} + \frac{\partial U}{\partial z}\hat{k}$.

**Final expression.** $\boxed{F_x = -\dfrac{\mathrm{d}U}{\mathrm{d}x}\quad\text{(1D)},\qquad \vec F = -\nabla U\quad\text{(3D)}}$.

**Physical interpretation.** The force is the *negative* slope of the potential energy. The deck's
bullets:
> - Hvis banen falder stejlt → stor kraft fremad
> - Hvis banen er næsten flad → lille kraft
> - Hvis banen går op → kraft bagud (ikke vist)

and the punchline: *"Hvis vi kender energilandskabet, så kender vi også kræfterne — og dermed hele
bevægelsen."*

**Where the derivation breaks down.** If $U$ is not differentiable (a kink), the force has a jump and
must be handled piecewise. If the force is not conservative, $U$ does not exist and the slope of
*some* arbitrary function cannot give the force.

---

### 4.8 Reading an energy landscape: equilibrium, turning points, stability

**Starting point.** $F_x = -\mathrm{d}U/\mathrm{d}x$ (§4.7) and $K(x) = E - U(x)$ (§4.4, 1 DOF).

**Mathematical assumptions.** One degree of freedom; conservative force; the particle is confined
to the region where $U(x)\le E$.

**Step-by-step algebra.**

1. **Equilibrium.** At a turning point of the *motion* (where the particle momentarily stops) the
   net force is zero:
   $$F_x(x_{\text{eq}}) = 0 \iff \frac{\mathrm{d}U}{\mathrm{d}x}\bigg|_{x_{\text{eq}}} = 0.$$
   This is the condition that the graph of $U$ has a horizontal tangent.
2. **Stability.** Expand $U$ about the equilibrium point, $x_{\text{eq}} + \xi$ with $|\xi| \ll 1$:
   $$U(x_{\text{eq}}+\xi) \approx U(x_{\text{eq}}) + \frac12 U''(x_{\text{eq}})\,\xi^2.$$
   - If $U'' > 0$ (a **minimum**), then $U$ increases on both sides, so any displacement raises $U$
     and the force $F_x = -U'\xi$ points back toward $x_{\text{eq}}$ → **stable**.
   - If $U'' < 0$ (a **maximum**), $U$ decreases on both sides and the force points *away* →
     **unstable**.
3. **Worked instance — harmonic potential.** $U_s = \tfrac12 kx^2$ has a minimum at $x=0$
   ($U'' = k > 0$): stable equilibrium; the deck notes "Objekter bliver skubbet ind 'mod midten'".
4. **Worked instance — inverted parabola.** $U = -\alpha x^2$ has a maximum at $x=0$
   ($U'' = -2\alpha < 0$): unstable equilibrium; the deck notes "Objekter bliver skubbet væk 'fra
   midten'". Also $F_x = -\frac{d}{dx}(-\alpha x^2) = +2\alpha x$, which points away from $x=0$.
5. **Worked instance — gravity.** $U_g = mgy$ has $U'' = 0$ and no minimum; the deck says "Intet
   minimum (og vi vælger selv referencepunktet). Hældning altid positiv, så $F_y < 0$ og konstant."
   Gravity always points to the lowest $y$.
6. **Turning points and accessible region.** From $K(x) = E - U(x)$ and $K \ge 0$:
   $$U(x) \le E.$$
   The turning points are the solutions of $U(x) = E$; between them $K>0$.
7. **Speed from the landscape.** $\displaystyle v(x) = \sqrt{\frac{2[E - U(x)]}{m}}$.

**Final expression.** $\mathrm{d}U/\mathrm{d}x = 0$ (equilibrium); $U'' > 0$ (stable), $U'' < 0$
(unstable); $U(x) = E$ (turning points); $v(x) = \sqrt{2[E-U(x)]/m}$.

**Physical interpretation.** The landscape is a map of "energy hills". A ball rolls downhill; it
cannot climb a hill higher than its total energy $E$; it oscillates between two turning points.

**Where the derivation breaks down.** Multi-dimensional landscapes need $U(x,y,z)$ and the force is
the full gradient; also the "1 DOF" assumption fails for, e.g., a pendulum constrained to a plane
(the angle is the coordinate).

---

### 4.9 Pendulum: speed and tension from energy and Newton's second law

**Starting point.** Energy conservation (§4.4) plus the radial equation of motion.

**Mathematical assumptions.** Massless inextensible string; point mass $m$; no air resistance, no
pivot friction; $g$ constant.

**Step-by-step algebra.**

1. Geometry: a pendulum released from angle $\theta$ (measured from the vertical) has its bob at
   height $h = R - R\cos\theta = R(1-\cos\theta)$ above the lowest point.
2. Energy conservation from the release point (1) to the lowest point (2), with $U=0$ at the lowest
   point:
   $$mgR(1-\cos\theta) + 0 = 0 + \tfrac12 m v_2^2.$$
3. Cancel $m$ and solve:
   $$\boxed{v_2 = \sqrt{2gR(1-\cos\theta)}}.$$
4. At the lowest point the forces on the bob are $T$ (up, along the string) and $mg$ (down). The
   centripetal acceleration is $a_{\text{rad}} = v_2^2/R$ directed upward (towards the pivot):
   $$T - mg = m\frac{v_2^2}{R}.$$
5. Insert $v_2^2 = 2gR(1-\cos\theta)$:
   $$T = mg + m\frac{2gR(1-\cos\theta)}{R} = mg + 2mg(1-\cos\theta) = mg(3 - 2\cos\theta).$$
6. **Checks.** At $\theta = 0$: $v_2 = 0$ and $T = mg$ ✓. At $\theta = 180^\circ$ (bob at the top of
   the circle, released from rest there): $v_2 = 2\sqrt{gR}$ and $T = 5mg$ ✓ (the classical result).

**Final expression.** $\boxed{v_2 = \sqrt{2gR(1-\cos\theta)},\qquad T = mg(3-2\cos\theta)}$.

**Physical interpretation.** This is exactly the official solution to Chapter 8 Problem 7, and it is
the standard "energy first, then Newton's second law in the radial direction" two-step that the
exam expects.

**Where the derivation breaks down.** If the string goes slack ($T < 0$) the constraint fails; if
$\theta$ exceeds the value for which the string can stay taut through the top, the motion changes
character. Friction at the pivot destroys the conservation assumption.

---

### 4.10 Vertical spring compression (weight dropped onto a spring)

**Starting point.** Energy conservation with *two* potential energies, $U_g$ and $U_s$.

**Mathematical assumptions.** Massless spring; the falling body is a point mass; no losses;
vertical motion only; spring obeys Hooke's law up to the compression $d$.

**Step-by-step algebra.**

1. Situation: a body of mass $m$ is released from rest a distance $h$ above the *top* of an
   uncompressed vertical spring. It falls $h$, then compresses the spring by a further $d$.
2. Choose the zero of $U_g$ at the top of the spring (position 2 in the official solution).
3. Energy conservation from release (1) to maximum compression (2):
   $$U_{g,1} + U_{s,1} + K_1 = U_{g,2} + U_{s,2} + K_2.$$
4. Insert the values: $U_{g,1} = mg(h+d)$, $U_{s,1}=0$, $K_1=0$; $U_{g,2}=0$, $U_{s,2}=\tfrac12 kd^2$, $K_2=0$:
   $$mg(h+d) = \tfrac12 k d^2.$$
5. Rearrange into a quadratic in $d$:
   $$\tfrac12 k d^2 - mg\,d - mgh = 0 \quad\Longleftrightarrow\quad k d^2 - 2mg\,d - 2mgh = 0.$$
6. Solve with the quadratic formula $d = \frac{2mg \pm \sqrt{4m^2g^2 + 8kmgh}}{2k}$:
   $$d = \frac{mg \pm \sqrt{m^2g^2 + 2kmgh}}{k} = \frac{mg}{k}\left(1 \pm \sqrt{1 + \frac{2kh}{mg}}\right).$$
7. **Root selection:** the minus sign gives $d < 0$ (a "negative compression"), which is
   unphysical. The physical root is
   $$\boxed{d = \frac{mg}{k}\left(1 + \sqrt{1 + \frac{2kh}{mg}}\right)}.$$
8. **Numerical check against the official answer** (Chapter 8 Problem 5: $m=1.20$ kg, $h=0.80$ m,
   $k=1600$ N/m, $g = 9.81\ \mathrm{m/s^2}$):
   $mg = 11.772$ N; $\frac{mg}{k} = 7.3575\times10^{-3}$ m;
   $\frac{2kh}{mg} = \frac{2\cdot1600\cdot0.80}{11.772} = 217.5$;
   $\sqrt{1+217.5} = 14.774$;
   $d = 7.3575\times10^{-3}\times(1+14.774) = 7.3575\times10^{-3}\times15.774 = 0.1161$ m.
   The official solution prints **$d = 0.12$ m**. ✓ (agreement to the quoted precision; the
   official rounding presumably used $g=9.82$, giving $d=0.1162$ m → 0.12 m.)

**Final expression.** $\boxed{kd^2 - 2mgd - 2mgh = 0}$ with the physical root as above.

**Physical interpretation.** The weight's gravitational energy is stored in the spring. Because the
fall continues while the spring compresses, the compression is *larger* than the naive
"the spring absorbs $mgh$" estimate — hence the extra $mgd$ term and the $\tfrac12 kd^2$ term.

**Where the derivation breaks down.** If the body bounces (elastic collision with the spring), the
system is not in equilibrium at the turning point and $K_2 \ne 0$; if the spring has mass, its own
kinetic energy must be included.

---

### 4.11 Bungee-jump spring constant from an energy balance (Aug 2023 exam)

**Starting point.** The DTU Energy note's worked "Exam Problem August 2023".

**Mathematical assumptions.** The jumper's centre of mass (CoM) is the point mass; the elastic is
massless and Hooke-law; no air resistance; $g$ constant; at the lowest point the speed is zero.

**Step-by-step algebra.**

1. Given: student height $2.00$ m, mass $m = 90.0$ kg, bridge $H = 30.0$ m above the river,
   unstretched elastic length $l_0 = 10.0$ m, $g = 9.82\ \mathrm{m/s^2}$.
2. Because the CoM is in the middle of the body, the CoM starts $1.00$ m below the bridge, i.e. at
   height $H - 1.00 = 29.0$ m above the water, and ends (head just touching the water) $1.00$ m
   above the water.
3. **Part 1 — speed at the moment the elastic starts to stretch.** At that instant the CoM is
   $l_0 = 10.0$ m below the bridge, i.e. at $30.0 - 10.0 = 20.0$ m above the water. The fall so far
   is $29.0 - 20.0 = 9.0$ m. Energy conservation (gravity only):
   $$mg(9.0) = \tfrac12 m v_B^2 \;\Longrightarrow\; v_B = \sqrt{2g\cdot9.0} = \sqrt{176.76} = 13.29\ \mathrm{m/s}.$$
4. **Part 2 — spring constant.** At the lowest point the CoM is at $1.00$ m above the water, so the
   total fall is $29.0 - 1.00 = 28.0$ m. The elastic is anchored at the bridge ($30.0$ m above the
   water) and runs down to the centre of mass ($1.00$ m above the water), so its **length** at the
   lowest point is $30.0 - 1.00 = 29.0$ m and the stretch is
   $x = 29.0 - 10.0 = 19.0$ m. (The stretch is the elastic *length* minus its unstretched length —
   not the fall distance minus $l_0$; the fall distance and the elastic length differ by the
   $1.00$ m CoM offset.) With $v = 0$ at the lowest point:
   $$mg(28.0) = \tfrac12 k (19.0)^2 \;\Longrightarrow\; k = \frac{2 m g (28.0)}{19.0^2}.$$
   $$k = \frac{2\cdot90.0\cdot9.82\cdot28.0}{361} = \frac{49492.8}{361} = 137.1\ \mathrm{N/m}.$$
5. **Sanity check on the physics:** with $k = 137.1$ N/m the static equilibrium extension would be
   $mg/k = 883.8/137.1 = 6.45$ m, less than the 19.0 m stretch — correct, because the jumper is
   momentarily at rest *below* the static equilibrium, at the bottom of a deep oscillation. ✓

**Final expression.** $\boxed{v_B = \sqrt{2g\,(H - l_0 - h_{\text{CoM offset}})}\ \text{(≈ 13.3 m/s)},\quad
k = \dfrac{2mg\,\Delta H}{x^{2}}\ \text{(≈ 137 N/m)}}$, where $x = (H - h_{\text{CoM offset}}) - l_0$
is the elastic's length at the lowest point minus its unstretched length ($x = 19.0$ m here).

> **Uncertainties.** The bridge height, the CoM offset and the attachment point are read from the
> exam figure, which is not reproduced in the extracted text, so the $k$ above is *derived* and not
> verified against an official key. If the elastic is instead attached at the jumper's feet, the
> stretched length is $20.0$ m and $k = 2\cdot90.0\cdot9.82\cdot28.0/20.0^2 = 123.7\ \mathrm{N/m}$.
> The built simulation uses the centre-of-mass attachment ($k = 137.1$ N/m).

**Physical interpretation.** This is the "two-phase" bungee problem: free fall first (only $U_g$),
then the elastic phase (both $U_g$ and $U_s$). It is the standard exam structure for
"spring + gravity" problems.

**Where the derivation breaks down.** Treating the student as a point mass at the CoM is an
approximation; the real elastic acts on the harness/hips, not the CoM, so the geometry in the
original figure matters (the note refers to "figure A/B/C"). Also $k$ from a *single* zero-speed
condition assumes the elastic is exactly Hooke-law over a 19 m stretch.

> **Uncertainty flag (see §12):** the numbers in steps 3–4 above are my own reconstruction from the
> problem statement in `content_Energy_consv_Energy_Conservation_Copy_pdf.txt`; the *official*
> August-2023 answer key was **not** among the extracted sources, so these two values (13.3 m/s and
> 153 N/m) are **derived, not verified against an official answer**.

---

## 5. Problem categories

Eight distinct problem types occur in the course material. Each entry gives the recognition cues,
the method, a numbered solution, a verification, the mistakes that actually occur, and the
exam/exercise link. Worked examples carry the **official** answer from the course's own solution
files.

### 5.1 Height change ⇄ speed exchange (vertical throw, free fall)

**Recognition.** The problem mentions only a launch/initial speed, a height, a height difference,
or "how high does it go / how fast is it at height $y$". No friction, no spring, no curved path.
Given: $m$ (usually cancels), $v_0$ or $v_1$, $y_0$, $y$, $g$. Asked: $v$ or $y$.

**Method.** Energy conservation with $U_g$ only: $\tfrac12mv_0^2 + mgy_0 = \tfrac12mv^2 + mgy$.
Cancel $m$ immediately. Use the *difference* form $v^2 = v_0^2 + 2g(y_0 - y)$ so the zero point is
irrelevant. No integration, no kinematics required.

**Solution steps (standard worked example).** *Deck quiz: "En bold kastes lodret op fra jorden med en
hastighed på 10 m/s. Den maksimale højde er …"*
1. At the maximum height the speed is zero: $v_2 = 0$, $y_2 = h_{\max}$; at launch $v_1 = 10\ \mathrm{m/s}$, $y_1 = 0$.
2. $\tfrac12mv_1^2 + mgy_1 = 0 + mgy_2 \Rightarrow \tfrac12v_1^2 = gy_2$.
3. $y_2 = \dfrac{v_1^2}{2g} = \dfrac{10^2}{2\times 9.82} = 5.09\ \mathrm{m} \approx 5\ \mathrm{m}$.
4. **Official deck answer: 5 m** (option A; the class chose it 55.56 % of the time — the second
   most popular option, 10 m, got 14.81 %, and 20 m got 14.81 %).

**Hard variant (deck quiz).** *"Bolden (m = 0.150 kg) kastes op med $v_1 = 20$ m/s. Hvad er
hastigheden $v_3$ når $y_3 = \tfrac12 y_2$?"* — official answer **$v_3 > 10.0$ m/s** (46 % of the
class; 30 % wrongly answered $0 < v_3 < 10$ m/s). Full solution:
1. Top: $\tfrac12mv_1^2 = mgy_2 \Rightarrow y_2 = \frac{v_1^2}{2g}$.
2. At $y_3 = \tfrac12y_2$: $\tfrac12mv_1^2 = \tfrac12mv_3^2 + mg\tfrac12y_2 = \tfrac12mv_3^2 + \tfrac12mgy_2$.
3. Substitute $gy_2 = \tfrac12v_1^2$: $\tfrac12v_1^2 = \tfrac12v_3^2 + \tfrac14v_1^2 \Rightarrow v_3^2 = \tfrac12v_1^2$.
4. $v_3 = \dfrac{v_1}{\sqrt2} = \dfrac{20}{\sqrt2} = 14.14\ \mathrm{m/s}$ ✓ (this is why the correct
   option is "$v_3 > 10.0$ m/s").

**Verification.** Dimensional check: $[v^2] = \mathrm{m^2/s^2}$ and $[g\Delta y] = \mathrm{m^2/s^2}$.
Limiting case: $g\to0$ ⇒ no height change, $v$ constant ✓. Plausibility: the maximum height can
never exceed the initial total energy $\tfrac12mv_0^2$ divided by $mg$ — the deck uses exactly this
argument in Chapter 8 Problem 1 to eliminate a distractor graph.

**Common mistakes.** Using $y_{\max} = \frac{v_0}{g}$ (dimensionally wrong). Using $mgh = mv^2$
instead of $\tfrac12mv^2$. Forgetting that $y$ is measured from the launch point when the launch
point is not the ground. Forgetting the sign of $g(y_0-y)$.

**Exam link.** Deck quizzes (ball up at 10 and 20 m/s); 2025 June exam Question 4 (two balls: one
thrown up at 50 m/s from the ground, one dropped from 100 m above it — official answer **I**);
2019 May exam Question 11 (ball on a string hit to make a vertical circle — needs $v^2 = 2g\,\Delta y$).

---

### 5.2 Multi-stage motion: a conservative phase followed by a dissipative phase

**Recognition.** The problem has two or more clearly separated regions: a smooth part and a rough
part, or "before $P$" and "after $P$". The deck labels this *opdel problemet* ("split the problem").

**Method.** Split the trajectory into segments. In each segment decide (i) which forces act,
(ii) which are conservative, (iii) which do work. Use $E = K + U = $ const inside a conservative
segment; use $W_{\text{other}} = \Delta E$ inside a dissipative segment. Carry $v$ (or $K$) across
the boundary.

**Solution steps (worked example = the deck's "Eksamen Aug. 2019").** A block of mass $m$ slides
down a smooth ramp of height $H = 0.3$ m onto a rough horizontal section ($\mu_k = 0.1$) and stops.
1. *Forces before $P$*: gravity and the normal force. Normal ⟂ motion ⇒ $W_N = 0$. Gravity is
   conservative ⇒ $E$ conserved.
2. $K_1 + U_1 = K_2 + U_2$: $\tfrac12mv_1^2 + 0 = 0 + mgH$ ⇒ $v_1 = \sqrt{2gH}$.
3. *Forces after $P$*: gravity, normal, friction. Only friction does work. $N = mg$ (vertical
   balance), $f_k = \mu_k mg$.
4. $W_{\text{other}} = -f_k\Delta s = -\mu_k mg\Delta s$ and $W_{\text{other}} = \Delta E = E_3 - E_2$.
5. Block at rest at the end and at the same height: $-\mu_k mg\Delta s = -\tfrac12mv_1^2$.
6. Substitute $v_1^2 = 2gH$: $\mu_k g\Delta s = gH \Rightarrow \Delta s = \dfrac{H}{\mu_k} = \dfrac{0.3}{0.1} = \mathbf{3\ \mathrm{m}}$.
   **This is the deck's printed answer** ("$H/\mu_k = 0.3/0.1 = 3$ m").

**Verification.** $\Delta s$ scales as $H/\mu_k$: halving the friction doubles the distance ✓.
Energy audit: the mechanical energy lost, $mgH = m\cdot9.81\cdot0.3 = 2.943m$ J, equals
$\mu_k mg\Delta s = 0.1\cdot m\cdot9.81\cdot3 = 2.943m$ J ✓.

**Common mistakes.** Using $E=$ const for the *whole* motion (the single most common error, and the
one the deck's own quiz on a block stopping on a rough table exposes — 84 % of the class correctly
chose $\Delta K = W_\text{friction}$, but only 6 % realised $\Delta E \ne 0$). Forgetting the minus
sign on friction work. Including the normal force's work.

**Exam link.** Deck slide "Eksamen Aug. 2019"; Chapter 8 Problem 2 (block on a rough horizontal
segment of length $L$, official answers: (a) option **D**, $v_3 = \sqrt{2gh}$; (b) option **C**,
$W = mg(h - H)$).

---

### 5.3 Rough-track distance, sliding to a stop, and the "half the friction" trap

**Recognition.** A body slides on a horizontal surface and stops, or slides up and down a valley
with rough horizontal segments. Given $\mu_k$, $m$, $v_0$; asked for a distance, a height, or a
coefficient.

**Method.** Work–energy theorem with friction as the only non-conservative force:
$\Delta K = W_\text{fric}$, with $W_\text{fric} = -\mu_k mg\,\Delta s$. For a valley, add the
gravitational potential of the two flat segments.

**Solution steps (worked example = Chapter 8 Problem 6).** A block starts at rest at height $d$
above a valley whose two horizontal segments have $\mu_k = \tfrac12$ (total rough length
$\Delta s = d + \tfrac32 d = \tfrac52 d$); find the height $h$ above the lower flat segment where
it first comes to rest.
1. Reference: the lowest point of the valley, $U = 0$.
2. Energy balance with friction: $U_1 + K_1 + W = U_2 + K_2$.
3. $K_1 = K_2 = 0$, $U_1 = mgd$, $U_2 = mgh$:
   $$mgd + W = mgh.$$
4. Friction work: $W = f_k\Delta s\cos 180^\circ = -\mu_k N\Delta s$; on the horizontal segments
   $N = mg$, so $W = -\mu_k mg\left(d + \tfrac32 d\right) = -\tfrac12 mg\cdot\tfrac52 d = -\tfrac34 mgd$.
5. $mgd - \tfrac34 mgd = mgh \Rightarrow h = \tfrac34 d$.
   **Official answer: option D, $h = \tfrac34 d$.**

**Harder variant (DTU Energy note, "Exam Problem May 2023").** A bartender slides a glass along a
counter; it stops after distance $x$. Liquid is spilled, halving $\mu_k$. How far now?
1. First glass: $\tfrac12mv^2 = \mu_k mgx \Rightarrow x = \dfrac{v^2}{2\mu_k g}$.
2. Second glass, same $v$, $\mu_k' = \mu_k/2$: $x' = \dfrac{v^2}{2(\mu_k/2)g} = \dfrac{v^2}{\mu_k g} = 2x$.
3. **Answer: the glass travels twice as far** — the kinetic energy is unchanged but the dissipative
   force is halved.

**Verification.** $x \propto 1/\mu_k$ ✓. Dimensional check: $\mu_k m g \Delta s$ has units of J ✓.

**Common mistakes.** Assuming the stopping distance depends on $m$ (it does not). Using static
friction $\mu_s$ instead of $\mu_k$. Forgetting that the block must *climb back* on the far side.

**Exam link.** Chapter 8 Problem 6 (official answer D); 2025 June exam Question 9 (curling stone —
find $\mu_k$; official answer **A**, $\mu_k \cong 0.01$); May 2023 exam (bartender).

---

### 5.4 Spring energy: compression, release, and spring between two blocks

**Recognition.** The word *spring*, *elastic*, *fjeder* appears; a block compresses a spring; two
blocks are pushed together by a spring; a bungee rope stretches.

**Method.** Split into phases. **Free phase** (spring not yet engaged): only gravity acts, use
$\tfrac12mv^2 + mgy = $ const. **Engaged phase**: add $U_s = \tfrac12kx^2$ to the balance. Keep
$x$ = extension from the *unstretched* length.

**Solution steps (basic worked example = Chapter 8 Problem 5).** A 1.20 kg weight is dropped
through $h = 0.80$ m onto a vertical spring with $k = 1600$ N/m; find the maximum compression $d$.
1. One combined balance from release to maximum compression:
   $mg(h+d) = \tfrac12 kd^2$.
2. Rearranged: $kd^2 - 2mgd - 2mgh = 0$.
3. Roots: $d = \dfrac{mg}{k}\left(1 \pm \sqrt{1 + \dfrac{2kh}{mg}}\right)$.
4. The minus root is negative ⇒ unphysical; take the plus root.
5. With $g = 9.81$: $d = 0.116\ \mathrm{m}$.
   **Official answer: $d = 0.12$ m** (matches the official solution's printed value).

**Harder worked example = 2025 June exam Question 11.** Blocks $A$ ($2.00$ kg) and $B$ ($6.00$ kg)
on a smooth table, a light compressed spring between them, released from rest; when the spring has
fully expanded and fallen away, $B$ moves right at $1.00$ m/s; find $v_A$.
1. Energy: the spring's elastic energy is the only source, so $\tfrac12mv_A^2 + \tfrac12mv_B^2 = U_{s,\text{initial}}$.
2. Momentum (no external horizontal force): $m_Av_A + m_Bv_B = 0 \Rightarrow v_A = -\dfrac{m_B}{m_A}v_B = -\dfrac{6.00}{2.00}(1.00) = -3.00\ \mathrm{m/s}$.
3. $|v_A| = 3.00$ m/s (to the left). **Official answer: option D, 3 m/s** (answer key for the
   Summer 2025 test confirms Question 11 → D).

**Verification.** For the two-block case the energy check gives $U_{s,0} = \tfrac12(2.00)(3.00)^2 + \tfrac12(6.00)(1.00)^2 = 9.0 + 3.0 = 12.0$ J ⇒ the spring was compressed by
$x_0 = \sqrt{2U/k}$ — positive and consistent ✓.

**Common mistakes.** Using $x$ measured from the *compressed* position instead of the natural
length. Forgetting the extra $mgd$ term (the body keeps falling while the spring compresses).
Assuming the spring "gives back" all of its energy to one block (momentum must be conserved too).

**Exam link.** Chapter 8 Problem 5 ($d = 0.12$ m); 2025 June exam Question 11 (answer D, 3 m/s);
2019 May exam Question 10 (mass between two springs of constants $k_1,k_2$: official answer
**C**, $v = \sqrt{\frac{(k_1+k_2)(A^2-x^2)}{m}}$); DTU Energy note, Aug 2023 bungee problem
(§4.11); 2025 training paper Question 7 (energy curves, answers A, E, H, L).

---

### 5.5 Curved paths: loops, circular tracks and projectiles off a ramp

**Recognition.** A track/track-and-ramp figure; "leaves the track", "loses contact", "airborne";
a horizontal launch from a height.

**Method.** Two-part: (i) energy from the start to the point of interest gives $v$; (ii) Newton's
second law in the *radial* direction (or the projectile equations) gives the rest.

**Solution steps (worked example = Chapter 8 Problem 4).** A block is released from rest and slides
down a smooth track whose centre follows a circle of radius $R$; find $v_P(\theta)$ and the angle
$\theta_c$ at which it loses contact.
1. Energy from the start (height $2R$) to $P$ (height $R - R\cos\theta$), reference at the bottom:
   $$mg(2R) = mg(R - R\cos\theta) + \tfrac12mv_P^2.$$
2. Divide by $m$: $2gR = gR - gR\cos\theta + \tfrac12v_P^2 \Rightarrow \tfrac12 v_P^2 = gR(1+\cos\theta)$.
3. $\boxed{v_P = \sqrt{2gR(1+\cos\theta)}}$.
4. Radial Newton: $m\dfrac{v_P^2}{R} = n - mg\cos\theta$ ( $n$ = normal force, inward positive).
5. Contact is lost when $n = 0$: $\dfrac{v_P^2}{R} = -g\cos\theta$.
6. Substitute step 3: $2g(1+\cos\theta) = -g\cos\theta \Rightarrow 2 + 3\cos\theta = 0 \Rightarrow \cos\theta = -\tfrac23$.
7. $\theta_c = \arccos(-\tfrac23) = 131.8^\circ$. **Official answer: $131.8^\circ$.**

**Related worked example (Chapter 8 Problem 3 — sled off a ramp).** Speed 10 m/s at the bottom of a
hill, launched horizontally from a 3 m ramp.
1. Energy down the hill: $v_2^2 = v_1^2 - 2gh = 100 - 2(9.81)(3) = 41.14$, $v_2 = 6.414$ m/s.
2. Projectile from height $h$ with horizontal speed $v_2$: $y(x) = h - \dfrac{g}{2v_2^2}x^2$; set $y=0$:
   $x = \sqrt{\dfrac{2hv_2^2}{g}} = \sqrt{\dfrac{2(3)(41.14)}{9.81}} = 5.02$ m.
3. **Official answer: option A, 5.0 m.**

**Verification.** For the loop, $v_P$ at $\theta = 0$ (bottom) is $\sqrt{4gR} = 2\sqrt{gR}$ — the
speed at the bottom of a drop of height $2R$ ✓; at $\theta = 180^\circ$, $v_P = 0$ ✓ (it just
reaches the top). $\theta_c = 131.8^\circ > 90^\circ$ means the block leaves *above* the horizontal,
which is correct.

**Common mistakes.** Using $N = 0$ at the *bottom* instead of at the top. Sign errors in
$mg\cos\theta$. Forgetting that $v^2/R$ is the centripetal acceleration only for circular motion.

**Exam link.** Chapter 8 Problems 3 and 4; 2025 training paper Question 7 (bungee energy curves).

---

### 5.6 Pendulum: speed at the bottom and string tension

**Recognition.** "Pendulum", "string of length $R$", "released from rest at angle $\theta$",
"tension in the string".

**Method.** Energy first (to get $v$ at the point of interest), then Newton's second law in the
radial direction (to get $T$). The tension is *not* obtainable from energy alone.

**Solution steps (worked example = Chapter 8 Problem 7).** A pendulum of length $R$ and mass $m$ is
dropped from rest at angle $\theta$ from the vertical.
1. Height drop: $h = R - R\cos\theta = R(1-\cos\theta)$.
2. Energy: $mgR(1-\cos\theta) = \tfrac12mv_2^2 \Rightarrow v_2 = \sqrt{2gR(1-\cos\theta)}$.
3. Radial Newton at the bottom: $T - mg = m\dfrac{v_2^2}{R}$.
4. Substitute: $T = mg + 2mg(1-\cos\theta) = mg(3-2\cos\theta)$.
   **Official answers: (a) $v_2 = \sqrt{2gR(1-\cos\theta)}$; (b) $T = mg(3-2\cos\theta)$.**

**Variant (2025 June exam Question 10).** The string starts *vertical* and the bob has a *horizontal*
speed $v$; find $T$ when the string is horizontal.
1. From the vertical to the horizontal position the bob rises by $R$: $v_h^2 = v^2 - 2gR$ (energy).
2. With the string horizontal, $T$ is the only force with a radial component, and the centripetal
   acceleration is horizontal: $\boxed{T = m\dfrac{v_h^2}{R} = \dfrac{m(v^2 - 2gR)}{R}}$.
3. The numeric values of $m, R, v$ are in the figure and are **not extractable from the PDF text**,
   so the numeric answer is quoted from the official key: **option F, $T = 80.4$ N**.

**Verification.** $\theta = 0$ gives $T = mg$ ✓. $\theta = 180^\circ$ gives $T = 5mg$, the classical
"just enough to complete the loop" tension ✓. $T$ must be $\ge 0$; a negative value means the string
has gone slack.

**Common mistakes.** Using $T = mg$ at the bottom (that is only the static case). Forgetting the
$2mg(1-\cos\theta)$ term. Treating the string tension as doing work.

**Exam link.** Chapter 8 Problem 7; 2025 June exam Question 10 (answer F); Chapter 8 Problem 8
(pendulum with a nail, $d = \tfrac35L$).

---

### 5.7 Reading an energy landscape (graph → force, equilibrium, turning points)

**Recognition.** A graph of $U$ against $x$ is given and the question asks where the force is zero,
where the particle stops, which curve is which energy, or which equilibrium is stable.

**Method.** Purely qualitative-plus-slope reading. Never integrate unless you must.

**Solution steps (worked example = 2025 training paper Question 7).** A bungee jumper falls from a
bridge; the rope's unstretched length is $l = 20$ m; four curves (i)–(iv) show energies versus the
fallen distance $x$ (positive downward). Identify them.
1. Only conservative forces act (gravity, the elastic) ⇒ the total mechanical energy is constant
   ⇒ curve **(iv)** is $E$, a horizontal line.
2. Gravity is uniform ⇒ $U_g = mg\,x$ (up to a constant) ⇒ **linear, decreasing** as $x$ grows ⇒
   curve **(i)**.
3. The elastic stores nothing until it starts stretching at $x = l = 20$ m, then
   $U_s = \tfrac12k(x-l)^2$ ⇒ zero, then **quadratic and rising** ⇒ curve **(ii)**.
4. $K = E - U \ge 0$ always ⇒ curve **(iii)**, zero at both turning points and maximum at the
   lowest point.
5. **Official answer: A, E, H, L** (i is $U_g$, ii is $U_s$, iii is $K$, iv is $E$).

**Second worked example (deck quiz).** "The graph shows $U$ for a particle moving in the $-x$
direction from $x = d$. Where is the force zero?" ⇒ **wherever the slope is zero** ($dU/dx = 0$),
because $F_x = -dU/dx$. "Where does the particle slow down?" ⇒ at a point where the slope is
negative, so $F_x > 0$ while the velocity is $<0$: then $W = F\Delta x < 0 \Rightarrow \Delta K < 0$.

**Verification.** Check $K = E - U \ge 0$ everywhere on the drawn range. Check that the slope of $U$
is consistent with the direction of motion: the particle moves toward decreasing $U$ unless
something stops it.

**Common mistakes.** Saying the force is zero where $U$ is zero (it is where the *slope* is zero).
Saying the force points along the graph (it points perpendicular to the level curves in 2D).
Confusing a local maximum of $U$ with a stable equilibrium.

**Exam link.** Deck quizzes on the $U(x)$ graph and on stable equilibrium points; 2025 training
paper Question 7; Lecture 9 deck, "Kurve for potentiel energi" and the five sub-questions
(1) where is the force largest, (2) rightmost position where $E = E_1$, (3) leftmost position where
$E = E_2$, (4) where is the force zero, (5) where does the force point left.

---

### 5.8 Energy accounting: how much thermal energy was generated?

**Recognition.** "How much heat/thermal energy was generated", "how much of the energy was lost",
"why does the block stop sooner than the spring alone would predict".

**Method.** $E_v = mgh - \tfrac12mv^2$ (or, in general, $E_v = (K_1 + U_1) - (K_2 + U_2)$ with
both endpoints known). Energy that disappears from the mechanical budget must appear as internal
energy.

**Solution steps (worked example = 2025 training paper Question 6).** A 95.3 kg ski jumper starts
from rest at the top of a hill and lands 130 m below with $v = 28.0$ m/s; how much thermal energy
$E_v$ was generated by air resistance and friction? ($g = 9.81\ \mathrm{m/s^2}$.)
1. The jumper loses gravitational potential energy $U = mgh = 95.3\cdot9.81\cdot130 = 121\,551$ J.
2. At impact the kinetic energy is $K = \tfrac12mv^2 = \tfrac12\cdot95.3\cdot28^2 = 37\,357$ J.
3. The difference went into thermal energy:
   $E_v = mgh - \tfrac12mv^2 = 121\,551 - 37\,357 = 84\,194$ J.
4. **Official answer: option C, $E_v = 84.2$ kJ.**

**Second worked example (2025 December exam Question 8).** A 70.0 kg cyclist coasts from
45.0 km/h to 30.0 km/h while rising 5.00 m ($g = 9.82\ \mathrm{m/s^2}$); find the work done by the
wind.
1. $v_1 = 45.0/3.6 = 12.5$ m/s; $v_2 = 30.0/3.6 = 8.333$ m/s.
2. $\Delta K = \tfrac12(70.0)(8.333^2 - 12.5^2) = 2430.6 - 5468.8 = -3038.2$ J.
3. $\Delta U = mg\Delta h = 70.0\cdot9.82\cdot5.00 = 3437$ J.
4. $W_{\text{wind}} = \Delta E = \Delta K + \Delta U = -3038.2 + 3437 = +398.8$ J.
5. **Answer: option A, $W = 399$ J** (positive, because it is a tailwind). *The official answer key
   for the December 2025 paper was not among the extracted sources; the option value 399 J was
   obtained by this independent computation — see §12.*

**Verification.** $E_v \ge 0$ always, and $E_v \le mgh$ (a body cannot lose more than it had).
$E_v = 0$ when the motion is lossless ✓.

**Common mistakes.** Forgetting the final kinetic energy. Using $mgh$ alone. Expecting $E_v$ to be
negative for a fall (it cannot be).

**Exam link.** 2025 training paper Question 6 (84.2 kJ); 2025 December exam Question 8 (399 J);
DTU Energy note, May 2023 bartender problem.

---

## 6. Common misconceptions and traps

Each entry: the wrong belief, why it is wrong, the correct statement. Items 1–11 are drawn directly
from the deck's Vevox quizzes (with the class's actual voting percentages), the Chapter 8 solution
file, and the exam papers.

1. **"$U_g$ of a ball on a table of height $d$ is $mgd$."** *Why wrong:* the zero point of
   potential energy is chosen freely; $mgd$ is $U_g$ *relative to the floor*. *Correct:* the
   gravitational potential energy is an **arbitrary value** unless a reference level is stated; only
   $\Delta U$ is meaningful. (Deck quiz: only **2 %** of the class picked "Vilkårlig værdi";
   55 % picked $mgd$.)
2. **"$\Delta K = -\Delta U$ always."** *Why wrong:* it is the *conservative-force* form of the
   work–energy theorem. *Correct:* $\Delta K = W_{\text{tot}}$ always; $\Delta K = -\Delta U$ only
   when every force is conservative (or does no work). (Deck quiz: "a block accelerates horizontally
   under a constant force with no friction" — the correct answer is $\Delta K = W$, and $\Delta U = 0$
   because the height never changes.)
3. **"Friction destroys energy."** *Why wrong:* energy is conserved; the *mechanical* energy is not.
   *Correct:* friction performs negative work $W_{\text{fric}} = -\mu_kmg\,\Delta s$ and converts
   the lost mechanical energy into internal (thermal) energy; $W_{\text{other}} = \Delta E$.
4. **"A string tension is a conservative force because the string pulls along its length."**
   *Why wrong:* the tension is perpendicular to the displacement in the motion considered, so it does
   no work — that is a statement about this geometry, not about conservativeness.
   *Correct:* conservativeness is a property of the force *field* (zero work around any closed
   path); tension in a pendulum is not conservative.
5. **"The force is zero where the potential energy is zero."** *Why wrong:* $F_x = -dU/dx$ depends on
   the *slope*, not the value. *Correct:* the force vanishes where the **slope** of $U$ is zero.
6. **"A point where $F = 0$ is a place where the body will rest."** *Why wrong:* an unstable
   equilibrium also has $F = 0$. *Correct:* $U'' > 0$ ⇒ stable (a minimum of $U$, the body is pushed
   back); $U'' < 0$ ⇒ unstable (a maximum of $U$, the body is pushed away — the deck's example
   $U = -\alpha x^2$, $F_x = +2\alpha x$).
7. **"The spring does positive work while it compresses."** *Why wrong:* the spring force opposes the
   compression. *Correct:* the spring does **negative** work, $U_s$ **increases** while $U_g$
   decreases (deck quiz; no student chose the correct option).
8. **"Two ramps of the same height but different length give different final speeds."**
   *Why wrong:* gravity is conservative; the work depends only on $\Delta y$. *Correct:* both give
   the same speed $v = \sqrt{2g\,\Delta y}$; only the *time* differs. (Deck quiz: 0 % correct.)
9. **"The maximum height of a vertical throw is $v_0/g$."** *Why wrong:* dimensionally wrong.
   *Correct:* $h_{\max} = \dfrac{v_0^2}{2g}$ (deck quiz: 10 m/s ⇒ **5 m**, only 55.56 % correct).
10. **"If the ball is thrown up at 20 m/s, its speed at half the maximum height is 10 m/s."**
    *Why wrong:* $v$ is proportional to $\sqrt{\text{height}}$, not to height. *Correct:*
    $v_3 = v_1/\sqrt{2} = 14.1$ m/s, i.e. **$v_3 > 10$ m/s** (deck quiz: only 46 % correct, 30 %
    chose $0 < v_3 < 10$ m/s).
11. **"The normal force does work on a block sliding on a horizontal table."** *Why wrong:* it is
    perpendicular to the displacement. *Correct:* $W_N = 0$; only friction does work there
    (the deck's "Eksamen Aug. 2019" solution states exactly this).
12. **"If the block stops, then $\Delta K = 0$."** *Why wrong:* the block's kinetic energy changed
    from $\tfrac12mv^2$ to 0; $\Delta K = -\tfrac12mv^2 \ne 0$. *Correct:* $\Delta K = W_\text{fric}$
    (deck quiz: 84 % correct, the only quiz in the deck the class mastered).
13. **"Potential energy belongs to the object."** *Why wrong:* it belongs to the *system*
    (body + Earth, body + spring). *Correct:* $U_g$ is the work required to move the body against
    gravity from the reference point.
14. **"Energy conservation depends on the system being isolated."** *Why wrong:* the *general* law
    always holds; what depends on the system is which terms you must write down.
    *Correct:* $K_1 + U_1 + W_{\text{other}} = K_2 + U_2 + E_{\text{int}}$ always; only
    $E = K + U = $ const needs a closed, lossless mechanical system.
15. **Exam-format trap: forgetting the sign of $W_{\text{fric}}$.** Options in the MC papers
    differ by sign alone ($+399$ J vs $-399$ J in 2025 December Q8; $-118$ J vs $+118$ J in the
    deck's string-tension quiz). *Correct:* friction opposes the motion, so $W_{\text{fric}} < 0$.
16. **Exam-format trap: treating a numerically equal option as correct.** In the 2024 Summer paper
    Q1 the distractors include $1.14 \pm 0.01$ s and $1.141 \pm 0.011$ s — identical to three
    significant figures but different in their uncertainty. Always match the *format* of the
    uncertainty as well as the value.

---

## 7. Calculator specifications

Five calculators for the website (`Phys.calculator(spec)` per CONVENTIONS §6). Common conventions
for all five:

- All numeric fields are validated: a non-numeric entry, a value outside the stated range, or a
  physically impossible combination returns `{ error: "..." }` — never `NaN`, never a silent `0`.
- `g` is an **input on every calculator**, default **9.81 m/s²**; the deck, the Energy Conservation
  note and the December 2025 exam use **9.82**, so the default value is stated in the readout.
- Every calculator shows its intermediate steps, a dimensional/limiting verification, and a `method`
  paragraph. Where an equation has two algebraic roots, both are printed and the physical one is
  named.
- The unknown solved for is always named explicitly ("Solve for: …").

---

### 7.1 `potential-energy-gravity-speed`

| Item | Value |
|---|---|
| **Title** | Gravity field — speed at a height, and maximum height |
| **Governing equation** | $\tfrac12 m v_0^2 + m g y_0 = \tfrac12 m v^2 + m g y \;\Longrightarrow\; v^2 = v_0^2 + 2g(y_0-y)$ |
| **Solve for** | the speed $v$ at height $y$ (and, as a by-product, the maximum height $y_{\max}$) |
| **Input fields** | `m` "Mass" kg, default 1.000, step 0.001, range [0.001, 1 000 000]; `v0` "Initial speed (up = +)" m/s, default 10.0, step 0.1, range [-10 000, 10 000]; `y0` "Initial height" m, default 0.0, step 0.1, range [-1 000 000, 1 000 000]; `y` "Height at which v is wanted" m, default 0.0, step 0.1, range [-1 000 000, 1 000 000]; `g` "Gravitational acceleration" m/s², default 9.81, step 0.01, range [0.01, 100] |
| **Validation** | `m ≤ 0` ⇒ *"Mass must be positive."*; `g ≤ 0` ⇒ *"Gravitational acceleration must be positive."*; `v0² + 2g(y0 − y) < 0` ⇒ *"The body cannot reach that height: it stops at y_max = y0 + v0²/(2g)."*; any field outside its range ⇒ *"Field <name> is out of range (min … max …)."* |
| **Solve algorithm** | 1. Compute the discriminant-like term $D = v_0^2 + 2g(y_0 - y)$. 2. If $D < 0$ → return the error above. 3. Return $v = \sqrt{D}$ (the speed is a magnitude; the sign of the vertical velocity is $+/-$ depending on whether the body is still rising or already falling — state this). 4. Also compute $y_{\max} = y_0 + v_0^2/(2g)$ and $v_{\max} = |v_0|$. |
| **Steps to display** | $D = v_0^2 + 2g(y_0 - y)$; $v = \sqrt{D}$; $y_{\max} = y_0 + v_0^2/(2g)$; "Height check: $y \le y_{\max}$? yes"; "Dimensional check: $[g(y_0-y)] = \mathrm{m^2/s^2} = [v^2]$"; "Limiting case $g \to 0$ gives $v = v_0$ (no height change)"; a note that $m$ cancels. |
| **Method** | "Pure energy conservation in a uniform gravitational field. We use the difference form $\Delta U_g = mg\Delta y$ so that the choice of the zero level never enters. No kinematics is used." |
| **Worked test case** | `m = 1.000`, `v0 = 10.0`, `y0 = 0.0`, `y = 0.0`, `g = 9.82` ⇒ $v = 10.00$ m/s, $y_{\max} = 5.09$ m. **Expected answer (official deck quiz): 5 m** for the maximum height with $v_0 = 10$ m/s. Second test: `v0 = 20.0`, `y = y_max/2 = 10.19`, `g = 9.82` ⇒ $v = 14.14$ m/s; official answer: $v_3 > 10.0$ m/s (in fact 14.1 m/s). |

---

### 7.2 `potential-energy-spring-compression`

| Item | Value |
|---|---|
| **Title** | Vertical spring — maximum compression from a drop |
| **Governing equation** | $mg(h+d) = \tfrac12 k d^2 \;\Longrightarrow\; k d^2 - 2mgd - 2mgh = 0$ |
| **Solve for** | the maximum compression $d$ (m) |
| **Input fields** | `m` "Mass of the falling body" kg, default 1.20, step 0.01, range [0.001, 10 000]; `h` "Free-fall gap above the spring" m, default 0.80, step 0.01, range [0, 10 000]; `k` "Spring constant" N/m, default 1600, step 10, range [0.01, 1e7]; `g` "Gravitational acceleration" m/s², default 9.81, step 0.01, range [0.01, 100] |
| **Validation** | `m ≤ 0` ⇒ *"Mass must be positive."*; `h < 0` ⇒ *"The free-fall gap cannot be negative."*; `k ≤ 0` ⇒ *"Spring constant must be positive."*; out-of-range field ⇒ *"Field <name> is out of range (min … max …)."* |
| **Solve algorithm** | 1. Write the quadratic $k d^2 - 2mgd - 2mgh = 0$. 2. Solve: $d_{\pm} = \dfrac{mg \pm \sqrt{m^2g^2 + 2kmgh}}{k}$. 3. Print **both** roots. 4. The minus root is negative (or zero when $h=0$) ⇒ discard it; return $d_+$. 5. If $h = 0$, report that $d_+ = 2mg/k$ (the standard "released exactly onto the spring" result) as a special case. |
| **Steps to display** | the quadratic; $mg$; the discriminant $\Delta = m^2g^2 + 2kmgh$; $d_+$ and $d_-$; "Root $d_- = \dots$ is negative ⇒ unphysical, discarded"; the final $d$; "Verification: substituting $d$ gives $\tfrac12kd^2 - mgd - mgh = \dots \approx 0$"; "Limiting case $k \to \infty$ gives $d \to 0$"; "Limiting case $h \to 0$ gives $d = 2mg/k$". |
| **Method** | "One energy balance from release to the turning point. The body keeps falling while the spring compresses, which is why the gravitational term is $mg(h+d)$ and not $mgh$." |
| **Worked test case** | `m = 1.20`, `h = 0.80`, `k = 1600`, `g = 9.81` ⇒ $d = 0.1161$ m. **Official answer (Chapter 8 Problem 5): $d = 0.12$ m.** |

---

### 7.3 `potential-energy-smooth-then-rough`

| Item | Value |
|---|---|
| **Title** | Smooth ramp then rough track — entry speed and stopping distance |
| **Governing equation** | Stage 1: $\tfrac12mv_1^2 = mgH$; Stage 2: $W_\text{fric} = -\mu_k mg\,\Delta s = \Delta E$ |
| **Solve for** | the speed $v_1$ at the foot of the ramp **and** the stopping distance $\Delta s$ on the rough section |
| **Input fields** | `m` "Mass" kg, default 1.000, step 0.01, range [0.001, 1e6]; `H` "Height of the smooth drop" m, default 0.300, step 0.01, range [0, 1e4]; `mu_k` "Kinetic friction coefficient on the rough section" dimensionless, default 0.100, step 0.005, range [0, 5]; `g` "Gravitational acceleration" m/s², default 9.81, step 0.01, range [0.01, 100] |
| **Validation** | `mu_k ≤ 0` ⇒ *"With no friction the block never stops — give a positive coefficient."*; `H < 0` ⇒ *"Height must be non-negative."*; `m ≤ 0` ⇒ *"Mass must be positive."*; out-of-range field ⇒ range error message. |
| **Solve algorithm** | 1. Stage 1 (conservative): $v_1 = \sqrt{2gH}$. 2. Stage 2 (dissipative): $-\mu_k mg\Delta s = -\tfrac12mv_1^2$, so $\Delta s = \dfrac{v_1^2}{2\mu_k g} = \dfrac{H}{\mu_k}$. 3. Return both numbers plus the energy audit $mgH = \mu_kmg\Delta s$. |
| **Steps to display** | "Stage 1 — conservative: $E$ is conserved, $W_N = 0$"; $v_1 = \sqrt{2gH}$; "Stage 2 — friction: $N = mg$, $f_k = \mu_k mg$"; $W_\text{fric} = -\mu_kmg\Delta s$; $\Delta s = H/\mu_k$; "Energy audit: $mgH = \dots$ J lost, $\mu_kmg\Delta s = \dots$ J — equal ✓"; "Limiting case $\mu_k \to 0$ ⇒ $\Delta s \to \infty$ (never stops)". |
| **Method** | "Split the motion at the transition: conservative forces only in stage 1, friction only as a work term in stage 2. This is exactly the deck's 'Eksamen Aug. 2019' routine." |
| **Worked test case** | `m = 1.000`, `H = 0.300`, `mu_k = 0.100`, `g = 9.81` ⇒ $v_1 = 2.426$ m/s, $\Delta s = 3.000$ m. **Official/deck answer: 3 m** (deck: "$H/\mu_k = 0.3/0.1 = 3$ m"). |

---

### 7.4 `potential-energy-force-from-potential`

| Item | Value |
|---|---|
| **Title** | Force and equilibrium from a potential energy function |
| **Governing equation** | $F_x = -\dfrac{\mathrm{d}U}{\mathrm{d}x}$, $\quad \dfrac{\mathrm{d}U}{\mathrm{d}x}=0 \iff$ equilibrium |
| **Solve for** | $F_x$ at a chosen position, and the stability of the equilibrium at $x=0$ |
| **Input fields** | `model` "Potential energy model" (select) with options `harmonic` ($U=\tfrac12kx^2$), `gravity` ($U=mgy$), `inverted` ($U=-\alpha x^2$), `quartic` ($U=\alpha x^4$), default `harmonic`; then `k` "Spring constant k" N/m, default 1600, step 10, range [0.01, 1e7] (only for `harmonic`); `m` "Mass" kg, default 1.000, step 0.01, range [0.001, 1e6]; `y` "Height y" m, default 0.0, step 0.1, range [-1e6, 1e6] (only for `gravity`); `alpha` "Curvature coefficient α" J/m², default 2.0, step 0.1, range [0.0001, 1e6] (for `inverted`/`quartic`); `x` "Position at which the force is wanted" m, default 0.050, step 0.005, range [-1e5, 1e5] |
| **Validation** | `x` outside range ⇒ range error; `k ≤ 0` for `harmonic` ⇒ *"Spring constant must be positive."*; `alpha ≤ 0` ⇒ *"α must be positive."*; `m ≤ 0` ⇒ *"Mass must be positive."* |
| **Solve algorithm** | 1. Build $U(x)$ symbolically for the chosen model. 2. Compute $U(x)$ and $\mathrm{d}U/\mathrm{d}x$ analytically (closed form per model, not a numerical derivative). 3. Return $F_x = -\mathrm{d}U/\mathrm{d}x$. 4. Determine the equilibrium at $x=0$ from $U''(0)$: $U'' > 0$ ⇒ stable, $U'' < 0$ ⇒ unstable, $U'' = 0$ ⇒ no minimum (neutral / no equilibrium). 5. For `gravity` also report that there is no minimum and that the force is constant and downward. |
| **Steps to display** | the chosen $U(x)$; $U(x)$ at the point; $\mathrm{d}U/\mathrm{d}x$; $F_x = -\mathrm{d}U/\mathrm{d}x$ with its sign and direction; the value of $U''(0)$ and the stability verdict; "Sign check: a positive slope of $U$ ⇒ $F_x < 0$ (points towards lower $U$)"; "Dimensional check: $[\mathrm{d}U/\mathrm{d}x] = \mathrm{J/m} = \mathrm{N}$". |
| **Method** | "Differentiate the potential energy rather than integrating a force. This is the deck's fourth learning objective, 'kunne finde kraften fra et potentiale', and its punchline: 'Hvis vi kender energilandskabet, så kender vi også kræfterne — og dermed hele bevægelsen.'" |
| **Worked test case 1** | `model = harmonic`, `k = 1600`, `x = 0.050` ⇒ $U = 2.00$ J, $\mathrm{d}U/\mathrm{d}x = 80.0$ N, $F_x = -80.0$ N (towards $x=0$); equilibrium at $x=0$ is **stable** ($U'' = k = 1600 > 0$). |
| **Worked test case 2** | `model = inverted`, `alpha = 2.0`, `x = 0.300` ⇒ $U = -0.180$ J, $F_x = +1.20$ N (pointing **away** from the centre); equilibrium at $x=0$ is **unstable** ($U'' = -2\alpha = -4.0 < 0$). This is the deck's worked example. |

---

### 7.5 `potential-energy-two-blocks-spring`

| Item | Value |
|---|---|
| **Title** | Two blocks released by a compressed spring |
| **Governing equation** | Momentum: $m_Av_A + m_Bv_B = 0$; Energy: $\tfrac12m_Av_A^2 + \tfrac12m_Bv_B^2 = U_{s,0}$ |
| **Solve for** | the speed of block A (and the spring's initial energy and compression) |
| **Input fields** | `mA` "Mass of block A" kg, default 2.00, step 0.01, range [0.001, 1e6]; `mB` "Mass of block B" kg, default 6.00, step 0.01, range [0.001, 1e6]; `vB` "Observed speed of block B" m/s, default 1.00, step 0.05, range [0, 1e5]; `k` "Spring constant" N/m, default 500, step 10, range [0.01, 1e7] (optional; only needed for the compression) |
| **Validation** | `mA ≤ 0` or `mB ≤ 0` ⇒ *"Masses must be positive."*; `vB < 0` ⇒ *"Enter the speed as a positive magnitude."*; out-of-range field ⇒ range error. |
| **Solve algorithm** | 1. Momentum (no external horizontal force): $v_A = -\dfrac{m_B}{m_A}v_B$; the minus sign means the blocks separate. 2. Energy: $U_{s,0} = \tfrac12m_Av_A^2 + \tfrac12m_Bv_B^2$ (positive, so the spring really was compressed). 3. If `k > 0` is supplied, the initial compression is $x_0 = \sqrt{2U_{s,0}/k}$. 4. Report the direction of $v_A$ as opposite to $v_B$. |
| **Steps to display** | "Momentum: $m_Av_A + m_Bv_B = 0$"; $v_A = -\frac{m_B}{m_A}v_B$; "Energy: $U_{s,0} = \dots$ J"; "Compression $x_0 = \sqrt{2U_{s,0}/k}$" (if $k$ given); "Check: the spring energy equals the total kinetic energy ✓"; "Dimensional check: $[U_{s,0}] = \mathrm{J}$". |
| **Method** | "The spring is internal to the two-block system, so the system's momentum is conserved while its mechanical energy is also conserved (no friction on the table). Both are needed; either alone is insufficient." |
| **Worked test case** | `mA = 2.00`, `mB = 6.00`, `vB = 1.00` ⇒ $v_A = -3.00$ m/s, $|v_A| = 3.00$ m/s; $U_{s,0} = 12.0$ J. **Official answer (2025 June exam Question 11, answer key D): 3 m/s.** |

---

## 8. Simulation specifications

Three `Phys.canvasStage` simulations. All three integrate with a **fixed-timestep velocity-Verlet /
RK4** integrator and show the **analytic** solution alongside the numerical one, so the comparison
required by CONVENTIONS §7 is always visible.

---

### 8.1 `potential-energy-landscape`

| Item | Value |
|---|---|
| **Purpose** | Let the student *see* that the shape of the potential energy curve determines the whole motion: where the force points, where the particle stops, and why some equilibria are stable and others are not. |
| **Governing equations** | $F_x = -\dfrac{\mathrm{d}U}{\mathrm{d}x}$, $\quad m\ddot x = -\dfrac{\mathrm{d}U}{\mathrm{d}x}$, $\quad \dfrac12mv^2 + U(x) = E$, $\quad x = x_0 + v_0 t - \int_0^t\!\left(\int_0^{t'}\!\frac{1}{m}\frac{\mathrm{d}U}{\mathrm{d}x}\mathrm{d}t\right)\mathrm{d}t'$ |
| **Model assumptions** | One degree of freedom; a single conservative force; massless "environment" so the spring/pendulum does not carry its own inertia; $U(x)$ from a closed-form family so the analytic trajectory can be computed exactly; no damping (any damping would break $E=$ const and confuse the lesson). |
| **Adjustable parameters** | **Model** (select): `harmonic` ($U=\tfrac12kx^2$), `gravity` ($U=mgy$), `inverted` ($U=-\alpha x^2$), `quartic` ($U=\alpha x^4$), `double-well` ($U = \tfrac{\alpha}{2}(x^2-a^2)^2$). **$m$** 0.1–20 kg (default 1.0). **$k$** 1–5000 N/m (default 400) for `harmonic`. **$\alpha$** 0.1–500 J/m² (default 20) for `inverted`/`quartic`/`double-well`. **$a$** 0.1–5 m (default 1.5) for `double-well`. **$y_0$** −20–20 m (default 10) for `gravity`. **$E$** (total mechanical energy) — set automatically from $x_0,v_0$ but user-editable, range chosen so that $0 \le E \le U_{\max} + 50$ J. **$x_0$** and **$v_0$** initial conditions, range such that $U(x_0) \le E$. **$dt$** 0.0005–0.02 s (default 0.002), shown on screen. |
| **What is drawn on the canvas** | Top panel: the curve $U(x)$ over $[-L, L]$ (themed accent colour), the horizontal line $E$ (dashed), the curve $K(x) = E - U(x)$ shaded where it is positive, a filled marker for the particle's current $x$, a vertical arrow whose length and direction are the instantaneous force $F_x = -U'(x)$ with its magnitude printed, small crosses at the equilibria $U'(x_{\text{eq}})=0$, filled dots at the minima (stable) and open circles at the maxima (unstable), and vertical dashed lines at the turning points $U(x) = E$. Bottom panel: $x(t)$ (numerical, solid) over $E$ (dashed) and $K(t)$ (solid). Axis labels with units: "$x$ (m)", "$U$, $K$, $E$ (J)", "$t$ (s)". A legend box: "U (potential)", "K (kinetic)", "E (total)", "F (force)". |
| **What is graphed** | $U(x)$ and $K(x)$ against $x$; $x(t)$ and $K(t)$ against $t$; the instantaneous $F_x(t)$ printed in the readout. |
| **Analytic comparison that must be shown** | The analytic turning points (roots of $U(x)=E$) drawn as vertical lines and compared with the numerically observed turning points; the analytic equilibrium positions with their stability, compared with the numerically observed drift; and the analytic speed $v(x) = \sqrt{2(E-U(x))/m}$ printed next to the numerical $v$. |
| **Interpretation text** | "The force is minus the slope of the potential. Where the curve falls, the particle is pushed to the right; where it rises, to the left. The particle can only reach places where $U \le E$. A *minimum* of $U$ is a stable equilibrium (the particle is pushed back); a *maximum* is unstable (it is pushed away)." |
| **Exercises / exam questions illustrated** | Deck quiz "where is the force zero?" (slope = 0) and "where does the particle slow down?"; deck quiz on stable vs unstable equilibrium points; 2025 training paper Question 7 (energy curves); Chapter 8 Problem 6 (frictional valley, the $U$ landscape with two flat segments). |

---

### 8.2 `potential-energy-bungee`

| Item | Value |
|---|---|
| **Purpose** | Reproduce the bungee-jump energy diagram that the 2025 training paper asks students to read, and let the student verify the three energy curves numerically against the analytic model. |
| **Governing equations** | Phase 1 ($0 \le x \le l_0$): $\ddot x = g$. Phase 2 ($x > l_0$): $m\ddot x = mg - k(x - l_0)$, with $U_s = \tfrac12 k(x-l_0)^2$. Energies: $U_g(x) = -mgx$ (up to a constant), $U_s(x) = \tfrac12k(x-l_0)^2$ for $x>l_0$, $K(x) = E - U_g - U_s$, $E$ constant. |
| **Model assumptions** | Point mass; massless Hooke-law elastic; no air resistance; the rope only pulls (never pushes) so the force is zero for $x < l_0$ and $k(x-l_0)$ for $x \ge l_0$; $g$ constant. |
| **Adjustable parameters** | **$m$** 20–150 kg (default 90.0). **$l_0$** 5–60 m (default 20.0) — unstretched length. **$k$** 20–2000 N/m (default 137.1 — the value derived in §4.11 from the August 2023 exam). **$g$** 9.81 or 9.82 (default 9.82, matching the exam). **$dt$** 0.0005–0.01 s (default 0.001). |
| **What is drawn on the canvas** | A bridge at the top with a rope of length $l_0$; a jumper (dot with a simple body) falling, with the rope drawn as a line that is slack below the unstretched length and straight/taut above it; the elastic drawn in a colour that changes with the stored energy. On the right, a second panel showing four curves against the fallen distance $x$: $U_g$ (straight line), $U_s$ (zero then a parabola), $K$ (a smooth hump, zero at the turning points), and $E$ (horizontal line) — exactly the four curves (i)–(iv) of the training-paper figure, labelled to match. Axis labels "$x$ (m)", "energy (J)". Legend: "$U_g$", "$U_s$", "$K$", "$E$". |
| **What is graphed** | The four energy curves versus $x$ (the second panel) and the live read-out of $x$, $v$, $U_g$, $U_s$, $K$, $E$. |
| **Analytic comparison that must be shown** | The analytic turning point $x_{\max}$ obtained from $E = U_g(x_{\max}) + U_s(x_{\max})$, printed next to the numerically observed lowest point (agreement to better than 1 %). The analytic speed $v(x) = \sqrt{2(E - U_g(x) - U_s(x))/m}$ compared with the numerical speed. A dashed vertical line at $x = l_0$ marking where the elastic starts to stretch. |
| **Interpretation text** | "Only conservative forces act, so the total mechanical energy $E$ is a horizontal line. The gravitational potential energy falls linearly. The elastic energy is zero until the rope starts to stretch at $x = l_0$, then grows as a parabola. The kinetic energy is the gap between $E$ and the other two curves: it is largest at the lowest point and zero at the two turning points." |
| **Exercises / exam questions illustrated** | **2025 training paper Question 7** (identify curves (i)–(iv): official answers A, E, H, L); the DTU Energy note's **August 2023 bungee exam problem** (§4.11); Chapter 8 Problem 5 (vertical spring compression, the $l_0 = 0$ limit of this model). |

---

### 8.3 `potential-energy-friction-budget`

| Item | Value |
|---|---|
| **Purpose** | Show, as a live energy budget, *where* mechanical energy goes when friction is present — the single most-missed idea in the course. |
| **Governing equations** | Stage 1 (smooth ramp of height $H$): $v^2 = v_0^2 + 2g(H - y)$. Stage 2 (rough horizontal section, length $\Delta s$): $m\dfrac{\mathrm{d}v}{\mathrm{d}t} = -\mu_kmg$. Energy budget: $E_{\text{mech}}(x) = K(x) + U(x)$, $E_{\text{int}}(x) = -W_\text{fric}(x) = \mu_kmg\,x$, and $E_{\text{mech}}(x) + E_{\text{int}}(x) = E_0$. |
| **Model assumptions** | Friction only on the horizontal section; $N = mg$ there; constant $\mu_k$; the ramp is smooth; no air resistance; 1D motion along a piecewise profile. |
| **Adjustable parameters** | **$m$** 0.1–50 kg (default 1.0). **$H$** 0.1–20 m (default 0.300). **$\mu_k$** 0–1 (default 0.100). **length of the rough section** 0.1–50 m (default 5.0). **$g$** 9.81 / 9.82 (default 9.81). **$dt$** 0.0005–0.02 s (default 0.002). |
| **What is drawn on the canvas** | A side-view track: a smooth ramp down to a horizontal rough section (hatched with the friction arrow $\vec f_k$ drawn on the block), then the block sliding and stopping. Above the track, a stacked bar chart of the energy budget with three segments — $K$ (kinetic), $U$ (potential), $E_{\text{int}}$ (thermal) — whose total length stays constant. Labels: "$E_{\text{mech}} = K + U$", "$E_{\text{int}}$". A graph panel showing $K(x)$, $U(x)$ and $E_{\text{int}}(x)$ against $x$, with the total $E_0$ drawn as a horizontal line. Legend: "K", "U", "E_int". |
| **What is graphed** | $K(x)$, $U(x)$, $E_{\text{int}}(x)$; the live read-out of $x$, $v$, $\Delta E$, $E_{\text{int}}$. |
| **Analytic comparison that must be shown** | The analytic entry speed $v_1 = \sqrt{2gH}$, the analytic stopping distance $\Delta s = H/\mu_k$ (when it is shorter than the rough section) and the analytic value of $E_{\text{int}}$ at the stop, all printed next to the numerical values; the numerical stopping distance must agree with $H/\mu_k$ to better than 1 %. |
| **Interpretation text** | "The mechanical energy is not conserved here, but *energy* is. Every joule that disappears from $K+U$ appears as $E_{\text{int}}$ — heat. The bar chart's total length never changes. The block's stopping distance is set by how fast the mechanical energy is drained, $\Delta s = H/\mu_k$, not by its mass." |
| **Exercises / exam questions illustrated** | Deck slide "Eksamen Aug. 2019" ($H = 0.3$ m, $\mu_k = 0.1$ ⇒ 3 m); Chapter 8 Problem 2 (block on a rough horizontal segment); Chapter 8 Problem 6 (frictional valley, $h = \tfrac34 d$); the May 2023 bartender problem (halving $\mu_k$ doubles the distance); deck quiz "a block on a rough table stopping" ($\Delta K = W_\text{friction}$). |

---

## 9. Exercise index

Every course exercise that touches this topic. The descriptions are **original paraphrases**; the
official answers are quoted from the course's own solution files and answer keys, never from the
exercise text itself.

| id | One-line description | Concept | Required equations | Method | Official answer | Source file |
|---|---|---|---|---|---|---|
| PE-01 | A snowboarder jumps off a ramp; choose the graph (of $v$, $K$, $U$) that matches the motion | 2.2, 2.7 | $K_1+U_1=K_2+U_2$, $K=\tfrac12mv^2$ | Energy bookkeeping + reading the graph | **Option C** | `Exercises_and_Solutions_Problems_in_chapter_8_Physics.pdf` / `..._chapter_8_solutions_Physics.pdf` |
| PE-02 | A block slides down a smooth hill, along a rough horizontal strip, then up a second hill: find the speed at the end of the rough strip and the work of friction | 2.3, 2.5 | $v_3=\sqrt{2gh}$, $W = mg(h-H)$ | Two-stage energy balance | (a) **option D** $v_3=\sqrt{2gh}$; (b) **option C** $W=mg(h-H)$ | Chapter 8 Problems + Solutions |
| PE-03 | A sled reaches 10 m/s at the bottom of a hill and leaves a 3 m horizontal ramp; how far is it airborne? | 2.3, 2.5 | $v^2 = v_1^2-2g\Delta h$, $y(x)=h-\tfrac{g}{2v_2^2}x^2$ | Energy for the speed, projectile motion for the range | **Option A, 5.0 m** | Chapter 8 Problems + Solutions |
| PE-04 | A block slides down a smooth track that is circular with radius $R$: speed as a function of $\theta$, and the angle at which it leaves the track | 2.5, 2.7 | $v_P=\sqrt{2gR(1+\cos\theta)}$, $mv^2/R = n - mg\cos\theta$ | Energy, then radial Newton; $n=0$ for loss of contact | $v_P=\sqrt{2gR(1+\cos\theta)}$; $\theta_c = \arccos(-\tfrac23) = \mathbf{131.8^\circ}$ | Chapter 8 Problems + Solutions |
| PE-05 | A 1.20 kg weight dropped 0.80 m onto a vertical spring with $k=1600$ N/m: maximum compression | 2.4, 2.5 | $mg(h+d)=\tfrac12kd^2$ | Quadratic in $d$, pick the physical root | $\mathbf{d = 0.12\ \mathrm{m}}$ | Chapter 8 Problems + Solutions |
| PE-06 | A block released in a valley with two rough horizontal segments ($\mu_k=\tfrac12$): at what height $h$ above the lower flat segment does it first stop? | 2.5 | $mgd + W = mgh$, $W=-\mu_kmg\,\Delta s$ | Energy balance including friction work | **Option D, $h = \tfrac34 d$** | Chapter 8 Problems + Solutions |
| PE-07 | A pendulum released from rest at angle $\theta$: speed at the lowest point and the string tension there | 2.5 | $v_2=\sqrt{2gR(1-\cos\theta)}$, $T-mg=mv_2^2/R$ | Energy, then radial Newton | $v_2=\sqrt{2gR(1-\cos\theta)}$; $T=mg(3-2\cos\theta)$ | Chapter 8 Problems + Solutions |
| PE-08 | A pendulum released at $90^\circ$ hits a nail a distance $d$ below the pivot: find the smallest $d$ that still allows a full rotation | 2.5, 2.7 | $v^2=g(4d-2L)$, $v^2/(L-d)=g$ | Energy to the top, then $T=0$ condition | $\mathbf{d = \tfrac35 L}$ | Chapter 8 Problems + Solutions |
| PE-09 | A 3 kg ball on a 2 m string swings from the lowest to the highest point of a vertical circle: find $W_g$ and $W_T$ | 2.1, 2.5 | $W_g = F_g\Delta s = -mg\,2R$, $W_T = 0$ | Work of a constant force; tension ⟂ displacement | $W_g = -118$ J, $W_T = 0$ (option E) | `allSlides_Efter_10060_PotentielEnergi_F2026_2_pdf.txt` (Vevox quiz) |
| PE-10 | A ball is thrown vertically up at 10 m/s: what is the maximum height? | 2.3 | $mgy_2 = \tfrac12mv_1^2$ | Energy conservation | **5 m** (option A) | Potential-energy deck (Vevox quiz) |
| PE-11 | A 0.150 kg ball is thrown up at 20 m/s; what is its speed at half its maximum height? | 2.3 | $v_3^2 = v_1^2/2$ | Energy conservation at two heights | $v_3 = 14.1$ m/s, i.e. **$v_3 > 10.0$ m/s** (option C) | Potential-energy deck (Vevox quiz) |
| PE-12 | A ball of mass $m$ rests on a table at height $d$: what is its gravitational potential energy? | 2.2 | $U \to U + \text{const.}$ | Zero-point arbitrariness | **An arbitrary value** (option E) | Potential-energy deck (Vevox quiz) |
| PE-13 | Two frictionless ramps of equal height but different length: which box arrives with the larger speed? | 2.1, 2.3 | $v=\sqrt{2g\,\Delta y}$ | Path independence | **They have the same speed** (option C) | Potential-energy deck (Vevox quiz) |
| PE-14 | A block accelerates horizontally under a constant force with no friction: which statement is correct? | 2.5 | $\Delta K = W_{\text{tot}}$ | Work–energy theorem (not the conservative form) | **$\Delta K = W$** (option E) | Potential-energy deck (Vevox quiz) |
| PE-15 | A block slides on a rough table and stops: what is true of the energy? | 2.5 | $\Delta K = W_\text{fric}$, $\Delta E = W_\text{other}$ | Non-conservative work | **$\Delta K = W_\text{friction}$** (option B) | Potential-energy deck (Vevox quiz) |
| PE-16 | A box released on a frictionless ramp compresses a spring: what happens to $U_g$ and $U_s$? | 2.3, 2.4 | $U_g = mgy$, $U_s = \tfrac12kx^2$ | Compare the two potential energies | **$U_g$ decreases, $U_s$ increases** (option D) | Potential-energy deck (Vevox quiz) |
| PE-17 | A graph of $U(x)$ is given; at which point is the force zero? | 2.6 | $F_x = -\mathrm{d}U/\mathrm{d}x$ | Slope of the potential | **Where the slope is zero** | Potential-energy deck (Vevox quiz) |
| PE-18 | The same $U(x)$ graph, particle moving in $-x$ from $x=d$: at which point does the particle slow down? | 2.6, 2.7 | $W = F\Delta x < 0 \Rightarrow \Delta K < 0$ | Sign of force vs direction of motion | **Where the slope is negative** (i.e. $F>0$ while $v<0$) | Potential-energy deck (Vevox quiz) |
| PE-19 | Two blocks (2.00 kg and 6.00 kg) pushed together by a spring on a smooth table; block B is later seen moving at 1.00 m/s: find block A's speed | 2.4, 2.5 | Momentum + $\tfrac12mv^2$ balance | Momentum **and** energy | **3 m/s** (option D; answer key confirms Q11 → D) | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` + `..._202506_Answers_pdf.txt` |
| PE-20 | A pendulum starts vertical with a horizontal speed $v$; find the string tension when the string is horizontal | 2.5 | $v_h^2 = v^2 - 2gR$, $T = mv_h^2/R$ | Energy, then radial Newton | **80.4 N** (option F; answer key confirms Q10 → F) | 2025 June exam + answer key |
| PE-21 | A cyclist coasts from 45.0 km/h to 30.0 km/h while climbing 5.00 m ($g=9.82$): find the work done by the wind | 2.5 | $W_\text{wind} = \Delta K + \Delta U$ | Mechanical-energy balance with a non-conservative force | **399 J** (option A) — value confirmed by an independent computation, see §12 | `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` |
| PE-22 | A 95.3 kg ski jumper starts at rest 130 m above the landing point and lands at 28.0 m/s: how much thermal energy was generated? ($g=9.81$) | 2.5 | $E_v = mgh - \tfrac12mv^2$ | Energy budget | **84.2 kJ** (option C) | `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt` |
| PE-23 | A bungee jumper falls from a bridge; four curves (i)–(iv) show energies versus fallen distance: identify them | 2.3, 2.4, 2.7 | $U_g = -mgx$, $U_s = \tfrac12k(x-l_0)^2$, $K = E-U_g-U_s$ | Read the energy diagram | **(i) $U_g$, (ii) $U_s$, (iii) $K$, (iv) $E$ — answers A, E, H, L** | `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt` |
| PE-24 | A mass between two springs of constants $k_1,k_2$ is displaced by $A$ and released: give $v(x)$ | 2.4, 2.6 | $\tfrac12(k_1+k_2)A^2 = \tfrac12mv^2 + \tfrac12(k_1+k_2)x^2$ | Energy with two springs | **Option C**: $v = \sqrt{\dfrac{(k_1+k_2)(A^2-x^2)}{m}}$ | `Exams_201905_English_Exam_pdf.txt` |
| PE-25 | A block slides from rest down a smooth ramp of height $H$ onto a rough horizontal strip ($\mu_k$) and stops: find the entry speed and the stopping distance (the deck's "Eksamen Aug. 2019") | 2.5 | $v_1=\sqrt{2gH}$, $\Delta s = H/\mu_k$ | Split into a conservative and a dissipative stage | $v_1 = \sqrt{2gH}$; $\Delta s = 3$ m for $H=0.3$ m, $\mu_k=0.1$ | Potential-energy deck, slide labelled *Eksamen Aug. 2019* |

---

### Worked solution guide

Four representative problems are solved in full. Each is labelled with its difficulty. The prose is
original; the numbers are checked against the course's official solutions.

#### PE-12 — the zero point of potential energy (BASIC, conceptual)

*What the exercise asks.* A ball of mass $m$ lies on a table at height $d$. Which expression is its
gravitational potential energy?

*Solution.*
1. The candidate answers are $mgd$, $0$, $-mgd$, $\tfrac12mv^2$, and "an arbitrary value".
2. Ask what potential energy *means*: the work needed to move the body from the reference point
   (where $U=0$) out to its present position. The reference point has **not** been specified.
3. Choosing the floor as the reference gives $U = mgd$; choosing the table top gives $U = 0$;
   choosing a point $d$ above the table gives $U = -mgd$. All three are the *same physical
   situation*, described with different zero points.
4. Therefore none of the three numeric expressions is "the" potential energy; only differences are
   physical.
5. The course's own answer key selects **"an arbitrary value"**, and only 2 % of the class voted for
   it while 55 % voted for $mgd$.

*Verification.* If $U$ had a unique value, then $U$ would depend on where the reference point
happens to be, which is absurd. The quantity $\Delta U$ between two positions is the same for every
choice of reference, and that is what enters every calculation.

*Common mistake.* Quoting $mgd$ without saying "relative to the floor".

---

#### PE-05 — a weight dropped onto a vertical spring (STANDARD)

*What the exercise asks.* A weight of mass $m = 1.20$ kg is dropped from rest a height
$h = 0.80$ m above a vertical spring of spring constant $k = 1600$ N/m. Find the maximum
compression $d$.

*Solution.*
1. **Set up the energy budget.** Two potential energies are involved: $U_g$ and $U_s$. Choose the
   reference so that $U_g = 0$ at the *top of the uncompressed spring*.
2. **Initial state.** The body is at rest, $h$ above the spring: $U_{g,1} = mg(h+d)$, $U_{s,1} = 0$,
   $K_1 = 0$. (Note the $d$ already included: the body is $h+d$ above the reference.)
3. **Final state.** Maximum compression: $K_2 = 0$, $U_{g,2} = 0$, $U_{s,2} = \tfrac12kd^2$.
4. **Energy conservation** (only gravity and the spring act; both conservative):
   $$mg(h+d) = \tfrac12 k d^2.$$
5. **Quadratic:** $kd^2 - 2mgd - 2mgh = 0$.
6. **Solve:** $d = \dfrac{mg \pm \sqrt{m^2g^2 + 2kmgh}}{k}$.
7. **Root selection:** with $m,g,h,k>0$ the minus sign gives $d < 0$ — a negative compression is
   meaningless — so it is discarded; the plus sign is physical.
8. **Numbers** ($g = 9.81\ \mathrm{m/s^2}$): $mg = 11.772$ N; $\frac{mg}{k} = 7.358\times10^{-3}$ m;
   $\frac{2kh}{mg} = 217.5$; $\sqrt{1+217.5} = 14.774$;
   $d = 7.358\times10^{-3}(1+14.774) = 0.1161$ m.
9. **Official answer: $d = 0.12$ m** (matches the official solution's printed value).

*Verification.* Substitute back: $\tfrac12(1600)(0.1161)^2 = 10.79$ J; $mg(h+d) = 11.772(0.9161) = 10.79$ J ✓.
Limiting case $k \to \infty$ gives $d \to 0$ ✓. Limiting case $h \to 0$ gives $d = 2mg/k$ ✓ (the
standard "weight placed on the spring" result).

*Common mistakes.* Using $mgh = \tfrac12kd^2$ (omitting the extra $mgd$) — this gives
$d = \sqrt{2mgh/k} = 0.1084$ m, about 7 % too small; forgetting that the body keeps falling while
the spring compresses; reporting both quadratic roots without saying which is physical.

---

#### PE-02 — smooth hill, rough strip, second hill (STANDARD)

*What the exercise asks.* A block starts at rest at height $H$ above the ground, slides down a
smooth hill, crosses a horizontal rough strip of length $L$, then climbs a second smooth hill and
stops at height $h$. (a) Find the speed at the end of the rough strip. (b) Find the work of
friction on the strip.

*Solution (a).*
1. Look only at the *smooth* second hill, from the bottom (3) up to the turning point (4). Gravity
   is conservative, the normal force does no work, so $E$ is conserved on this segment.
2. Reference: the bottom of the hill, $U=0$. At (3): $K_3 = \tfrac12mv_3^2$, $U_3 = 0$. At (4):
   $K_4 = 0$, $U_4 = mgh$.
3. $\tfrac12mv_3^2 = mgh \Rightarrow v_3 = \sqrt{2gh}$.
4. **Official answer: option D.**

*Solution (b).*
1. Now take the *whole* trip from (1) to (3) and include the friction work $W$.
2. $U_1 + K_1 + W = U_3 + K_3$ with $U_1 = mgH$, $K_1 = 0$, $U_3 = 0$, $K_3 = \tfrac12mv_3^2$:
   $$mgH + W = \tfrac12mv_3^2.$$
3. Insert $v_3^2 = 2gh$: $W = \tfrac12 m(2gh) - mgH = mg(h - H)$.
4. **Official answer: option C**, $W = mg(h-H)$. The sign is negative because $h < H$.

*Verification.* Dimensional check on $W = mg(h-H)$: $\mathrm{kg}\cdot\mathrm{m/s^2}\cdot\mathrm{m} = \mathrm{J}$ ✓.
Plausibility: $W$ must be negative (friction removes energy) and $|W| \le mgH$ ✓.
Limiting case $h = H$ (no net height loss) gives $W = 0$, i.e. no friction — consistent.

*Common mistakes.* Using $E=$ const for the whole trip (would give $W = 0$); forgetting the sign of
$W$; confusing $H$ with $h$.

---

#### PE-04 — a block on a circular track (HARD)

*What the exercise asks.* A block is released from rest and slides down a smooth track whose
centre follows a circle of radius $R$. (a) Draw the force diagram at a point $P$ on the circular
part. (b) Find the speed as a function of the angle $\theta$. (c) Find the angle $\theta_c$ at which
the block loses contact with the track.

*Solution (b).*
1. The block starts at rest at the top of the loop, height $2R$ above the bottom. Reference: the
   bottom of the loop.
2. At the point $P$ the height above the bottom is $R - R\cos\theta$.
3. Energy conservation (smooth track, gravity conservative):
   $$mg(2R) = mg(R - R\cos\theta) + \tfrac12mv_P^2.$$
4. Divide by $m$ and solve:
   $$2gR = gR - gR\cos\theta + \tfrac12v_P^2 \;\Longrightarrow\; \tfrac12v_P^2 = gR(1+\cos\theta)$$
   $$\boxed{v_P = \sqrt{2gR(1+\cos\theta)}}.$$
5. Checks: $\theta=0 \Rightarrow v = 2\sqrt{gR}$ (a fall of $2R$ ✓); $\theta = 180^\circ \Rightarrow v = 0$
   (it just reaches the top ✓).

*Solution (c).*
1. Force diagram at $P$: weight $mg$ (vertically down) and normal force $n$ (radially inward);
   no friction (smooth track). Choose the radial direction as $x$, inward positive.
2. Newton's second law, radial: $m\dfrac{v_P^2}{R} = n - mg\cos\theta$.
3. Contact is lost when $n = 0$:
   $$\frac{v_P^2}{R} = -g\cos\theta.$$
4. Substitute $v_P^2 = 2gR(1+\cos\theta)$:
   $$2g(1+\cos\theta) = -g\cos\theta \;\Longrightarrow\; 2 + 3\cos\theta = 0 \;\Longrightarrow\; \cos\theta = -\tfrac23.$$
5. $\theta_c = \arccos(-\tfrac23) = 131.8^\circ$.
6. **Official answer: 131.8°.**

*Verification.* $131.8^\circ > 90^\circ$, so the block leaves *above* the horizontal — correct,
because below the horizontal the track would have to pull the block *downward*, which it cannot do.
Also $\cos\theta_c = -2/3$ is the classic result for a loop with no friction. The requirement
$v_{\text{top}} \ge \sqrt{gR}$ for contact is satisfied: $v(180^\circ) = 0$ here, so the block does
not even reach the top — consistent with leaving the track at $131.8^\circ$.

*Common mistakes.* Writing $n + mg\cos\theta = mv^2/R$ (wrong sign for the weight's radial
component at $\theta > 90^\circ$); setting $n = 0$ at the bottom; using $v^2 = 2g\,\Delta h$ with the
wrong $\Delta h$ (the height of $P$ is $R - R\cos\theta$, not $R\cos\theta$).

---

#### PE-07 — a pendulum released from rest (HARD)

*What the exercise asks.* A pendulum of length $R$ and mass $m$ is dropped from rest at an angle
$\theta$ from the vertical. (a) Find the speed when the string is first vertical. (b) Find the
tension at that moment.

*Solution (a).*
1. The bob falls from height $h = R - R\cos\theta = R(1-\cos\theta)$ to the lowest point.
2. Energy: $mgR(1-\cos\theta) = \tfrac12mv_2^2$.
3. $\boxed{v_2 = \sqrt{2gR(1-\cos\theta)}}$.

*Solution (b).*
1. At the lowest point the forces on the bob are $T$ (up, along the string) and $mg$ (down). The
   acceleration is centripetal, $a = v_2^2/R$, directed upward.
2. Newton's second law, vertical: $T - mg = m\dfrac{v_2^2}{R}$.
3. Insert $v_2^2 = 2gR(1-\cos\theta)$:
   $$T = mg + 2mg(1-\cos\theta) = mg(3 - 2\cos\theta).$$
4. **Official answers: (a) $v_2=\sqrt{2gR(1-\cos\theta)}$; (b) $T = mg(3-2\cos\theta)$.**

*Verification.* $\theta = 0 \Rightarrow T = mg$ ✓. $\theta = 180^\circ \Rightarrow T = 5mg$, the
classical "just fast enough at the top" tension ✓. $T$ must be positive; a negative result would
mean the string went slack and the circular-motion assumption has failed.

*Common mistakes.* Using $T = mg$ at the bottom; forgetting that the bob is at speed $v_2$ when the
string is vertical, not at rest; treating the string tension as doing work.

---

#### PE-23 — identifying the four bungee energy curves (HARD, conceptual)

*What the exercise asks.* A bungee jumper is connected to a bridge by an elastic rope of
unstretched length $l = 20$ m. She falls from the bridge, is in free fall for the first $l$ metres,
then the rope stretches and slows her. Four curves (i)–(iv) show energies as functions of the fallen
distance $x$ (positive downward). Which curve is which?

*Solution.*
1. **Which forces act?** Gravity and the elastic only — both conservative. Nothing dissipates energy.
   Therefore the *total mechanical energy* $E = K + U_g + U_s$ is constant.
2. **Curve (iv) is $E$:** a horizontal line (the answer key's wording: "Only conservative forces are
   acting, so the mechanical energy is conserved (iv)").
3. **Curve (i) is $U_g$:** with a uniform field, $U_g = -mgx$ up to a constant, i.e. a straight
   line decreasing with $x$ ("The gravitational potential energy decreases linearly with the height").
4. **Curve (ii) is $U_s$:** the rope is slack for $x < l$, so $U_s = 0$ there; for $x > l$,
   $U_s = \tfrac12k(x-l)^2$, a parabola ("The elastic potential energy begins to increase when the
   elastic rope is being stretched").
5. **Curve (iii) is $K$:** $K = E - U_g - U_s \ge 0$ always, zero at the two turning points, maximum
   at the lowest point ("The kinetic energy is always positive").
6. **Official answer: A, E, H, L.**

*Verification.* $U_g + U_s + K$ must equal $E$ at every point; check it at $x = 0$ (all energy
kinetic) and at the lowest point (all energy potential).

*Common mistakes.* Assuming the elastic energy starts increasing immediately (it does not — the rope
is slack for the first 20 m); assuming $K$ is monotonically increasing; forgetting that $U_g$
*decreases* as $x$ grows downwards.

---

## 10. Notebook plan

**Target notebook.** `project/notebooks/Work and Energy/potential-energy_main.ipynb`
(directory shared with the `work-and-energy` topic; the naming rule is `<slug>_main.ipynb`).
The notebook is built to run top-to-bottom with **no internet** and **no widgets required**.

**Course notebook to reuse and how.** The course's own notebook
`content/Work and Energy/Work and Energy.ipynb` (extraction:
`project/extracted/notebooks/content_Work_and_Energy_Work_and_Energy_ipynb.txt`, 40 cells) is the
donor. Do **not** copy it; *call* it. Concretely:

| Donor cell | What is reused | How it is reused in `potential-energy_main.ipynb` |
|---|---|---|
| 2, 33, 34 | `sympy.Matrix`, `symbols`, `solve`, `Rational`, `Eq` | Build the force vectors $\vec F_g = (0,-mg)$, $\vec F_s$, and the 2-D gradient $\vec F = -\nabla U$ symbolically; the 3-D gradient derivation in the potential-energy deck is reproduced with the same `Matrix` idiom. |
| 3–6 | piecewise-linear force as a Python function, `np.vectorize`, `scipy.integrate.trapezoid` | Use the same idiom to build $U(x) = -\int F\,dx$ numerically from a *given* force, so that the student sees $U$ is derived, not asserted. |
| 7–8 | running work integral $W(x)$ in a loop | Becomes the numerical $U(x)$ curve, plotted against the analytic $mgy$ and $\tfrac12 kx^2$. |
| 10 | `scipy.optimize.fsolve` | Finds turning points ($U = E$), equilibria ($F = 0$), and the physical root of the spring quadratic. |
| 23 | `scipy.integrate.solve_ivp` | Integrates the bungee ODE with a fixed step and re-checks the energy budget; also used for the friction-budget slide. |
| 25–36 | trapezoidal-rule convergence demo | Kept as a *calibration* section: the donor's integral converges to $9/2 = 4.5$; the potential-energy notebook reuses the same routine to show $W_{\text{spring}} \to -\tfrac12 kx^2$. |
| 37–38 | the **vertical spring** symbolic solution: `solve` returns $v = \sqrt{2gh}$ and $k = 2gm(d+h)/d^2$ | This is exactly the general form of course problem PE-05. The new notebook re-runs the donor's result, then solves the quadratic for $d$ and compares with the official $d = 0.12$ m. |
| 1, 4, 5 | matplotlib style: `plt.xlabel('$x$ (m)')` with units, `plt.grid()`, `plt.figure()` | Copied verbatim as the plotting house style so the two notebooks look like one course. |

**Reusable helper functions** (defined once, in a "helpers" code cell immediately after the
imports, each with a one-line docstring and units in the argument names):

```python
def potential_from_force(force_fn, x_reference, x_grid):
    """U(x) = -int_{x_reference}^{x} F(s) ds, with U(x_reference) = 0.
    force_fn: callable, F(s) in N.  x_grid: array of positions in m."""

def force_from_potential(U_values, x_grid):
    """F(x) = -dU/dx by central differences. Returns F in N."""

def mechanical_energy(x, v, m, k=0.0, g=0.0, y0=0.0):
    """K + U_s + U_g for a 1-D oscillator on a slope; returns J."""

def relative_energy_drift(E_array):
    """(max(E) - min(E)) / |max(E)| — the self-check metric for energy conservation."""

def turning_points(U_fn, E, x_bracket):
    """All roots of U(x) = E inside x_bracket, via fsolve from several starts."""

def classify_equilibrium(U_fn, x0, h=1e-6):
    """Sign of U''(x0) via a second central difference -> 'stable' / 'unstable' / 'neutral'."""
```

**USER INPUTS block** (near the top, exactly in the house style):

```python
# ============================================================
# USER INPUTS  — edit these values and re-run this cell
# ============================================================
m        = 1.20    # mass               [kg]
g        = 9.81    # gravity            [m/s^2]
k        = 1600.0  # spring constant    [N/m]
h_drop   = 0.80    # drop height above spring [m]
H_bridge = 30.0    # bungee bridge height above river [m]
l0       = 10.0    # unstretched elastic length       [m]
mu_k     = 0.10    # kinetic friction coefficient    [-]
x_max    = 0.50    # landscape x-range                [m]
dt       = 0.001   # simulation time step             [s]
# ============================================================
```

**Section plan** (the nine house sections from `CONVENTIONS.md`, then the topic sections):

1. *Title + learning objectives* — the objectives from the lecture deck, stated in English.
2. *Theory and mathematical background* — conservative vs non-conservative, path independence,
   $U$ as a state function, $F = -\nabla U$, the energy budget with other forces.
3. *Imports and configuration* — `matplotlib.use("Agg")` before `pyplot`; `numpy`, `sympy`,
   `matplotlib`, `scipy.integrate` (`trapezoid`, `solve_ivp`), `scipy.optimize` (`fsolve`).
4. *USER INPUTS* — the block above.
5. *Calculations and solution* — Sections A–H below, each ending with a `print` of the physical
   quantity and its unit.
6. *Visualisations* — the eight plots below.
7. *Interpretation* — markdown on what each plot and each number means, with limiting cases.
8. *Additional experiments* — four short "try this" variations (see below).
9. *Exercise applications* — PE-05, PE-07, PE-04, PE-23, each linked to §9 and to the matching
   calculator from §7.
10. *Self-checks* — the assertion block; prints a PASS/FAIL table.

**Topic sections inside "Calculations and solution"**

- **A. Conservative or not? A numerical path-independence test.** Evaluate $W = \int \vec F\cdot d\vec r$
  for a constant gravitational field along (i) a straight line and (ii) a parabola between the same
  two endpoints; print the two works and their difference.
- **B. From work to potential energy.** Symbolically: $U(x_2) = U(x_1) - W_{1\to2}$, with $U$ defined
  by $U(x) = -\int F\,dx$; show $U$ is defined up to an additive constant by shifting the reference.
- **C. The spring.** $F = -kx \Rightarrow U_s = \tfrac12 kx^2$ (sympy `integrate`); $W_s = -\Delta U_s$;
  compare with the donor's trapezoidal integral.
- **D. Gravity.** $F_g = -mg\hat y \Rightarrow U_g = mgy$ (uniform field only).
- **E. Force from potential.** Numerically differentiate the numerically built $U$ and overlay it on
  $-kx$; then the 2-D case: a 2-D potential on a grid, a quiver plot of $-\nabla U$ (this is the
  deck's 3-D-gradient derivation in 2-D).
- **F. Energy landscapes.** Plot $U(x)$, the $K(x)$ implied by a chosen $E$, the $E$ line, the
  equilibria and the turning points for the harmonic, gravity-only, inverted-quadratic, quartic and
  double-well families.
- **G. Energy balance with friction.** The deck's "Eksamen Aug. 2019" case: smooth ramp of height
  $H$ then a rough strip; analytic $\Delta s = H/\mu_k$ against a `solve_ivp` integration with
  friction; then the stacked $K/U/E_{\text{int}}$ budget.
- **H. The bungee jumper.** Two phases (free fall, then elastic), integrated with `solve_ivp`, with
  the four energy curves of the 2025 training paper reproduced.

**Plots (all with axis labels carrying units, legends, grids, `plt.subplots` + constrained layout)**

1. $F(x)$ and $U(x)$ for the harmonic oscillator, with the numerical $-dU/dx$ overlaid on the
   analytic $-kx$.
2. Path independence: the two paths and a bar chart of the two works (identical to within 1e-10 J).
3. The $U(x)$ landscape family: five potentials on one axes, with stable (solid) and unstable
   (open) equilibria marked.
4. Energy decomposition for one chosen $E$: $U(x)$, $K(x) = E - U(x)$, the $E$ line, and the two
   turning points shaded.
5. 2-D potential with a quiver plot of $-\nabla U$ (field arrows) over a contour plot of $U$.
6. Spring: $U_s(x)$ and $F_s(x)$ side by side, and $W_s$ versus $x$ (the donor's running integral).
7. Bungee: the four curves $U_g(x)$, $U_s(x)$, $K(x)$, $E$ versus the fallen distance $x$ — the
   answer to the 2025 training Q7 — plus $x(t)$ from the ODE integration.
8. Friction budget: three stacked bars (initial, mid-slide, final) showing $K$, $U$, $E_{\text{int}}$
   with a constant total height.

**Self-check assertions** — each is a hard `assert` with an expected value; the cell prints
`PASS`/`FAIL` per line and a final summary. All expected values below were computed
independently and, where the course has an official answer, match it.

| id | Assertion | Expected value |
|---|---|---|
| SC-01 | `sympy.integrate(-k*x, (x, 0, x))` equals `k*x**2/2` | exact symbolic identity |
| SC-02 | `U_s(0.30 m)` for $k = 1600$ N/m | `72.0` J, tolerance 1e-9 |
| SC-03 | Spring work $W_s(0 \to 0.30\ \mathrm m)$ | `-72.0` J, tolerance 1e-9 |
| SC-04 | Gravity work for $m = 0.45$ kg, $g = 9.82$, $H = 2.5$ m, $L = 2.0$ m (donor cell 2) | `-11.0475` J — reproduces the donor's printed `-11.05 J` |
| SC-05 | `trapezoid` on the donor's piecewise force (donor cell 6) | `36.00` J, tolerance 1e-2 |
| SC-06 | Donor trapezoid-convergence example at $N = 10^6$ points | `4.5` (= 9/2), tolerance 1e-6 |
| SC-07 | $F = -dU/dx$ from the numerically built $U$, central difference, $\Delta x = 10^{-4}$ m, $k = 100$ N/m, $x = 0.50$ m | `-50.0` N, tolerance 1e-6 |
| SC-08 | Harmonic oscillator integrated with `solve_ivp` (`rtol = atol = 1e-10`) over 10 periods: relative drift of $K + U_s$ | `< 1e-8` |
| SC-09 | Turning points of $U_s = \tfrac12 kx^2$ at $E = \tfrac12 kA^2$, $A = 0.30$ m, found with `fsolve` | $x = \pm 0.300$ m, tolerance 1e-9; and $E = 4.5$ J for $k = 100$, $A = 0.30$ |
| SC-10 | Equilibrium classification of $U = \tfrac12 kx^2$ at $x = 0$ | `U'' > 0` → **stable**; of $U = -\tfrac12 kx^2$ → **unstable** |
| SC-11 | Path independence: work along the straight path vs the parabolic path, $(0,0)\to(2,2)$ m | difference `< 1e-10` J |
| SC-12 | PE-05 spring quadratic, $m = 1.20$ kg, $h = 0.80$ m, $k = 1600$ N/m, $g = 9.81$: physical root | `d = 0.116106` m, tolerance 1e-5; the discarded root is negative; $k = 2mg(h+d)/d^2$ reproduces `1600` N/m (matches donor cell 38) |
| SC-13 | Deck "Eksamen Aug. 2019": $H = 0.3$ m, $\mu_k = 0.1$ → entry speed and stop distance | `v = 2.4273` m/s and `Δs = 3.000` m, tolerance 1e-2 m |
| SC-14 | Energy budget closes: $K_1 + U_1 + W_{\text{other}} = K_2 + U_2$ for the friction slide | residual `< 1e-9` J |
| SC-15 | Bungee: $v_B$ after a 9.0 m free fall with $g = 9.82$ | `13.295` m/s, tolerance 1e-3 — the *derived* value of §4.11, labelled as derived |

**Additional experiments (each one comment telling the reader what to change)**

1. *Change the reference point.* Set `y0` from 0 to 5 m and watch $U_g$ shift while every $\Delta U$,
   every speed and every turning point stays identical. This is the zero-point lesson.
2. *Make the field non-uniform.* Replace $U_g = mgy$ with $U_g = -GMm/r$ and re-run section E; the
   1-D gradient still returns the right force but the landscape is no longer a parabola.
3. *Add a damping term.* Add $-\gamma v$ to the harmonic ODE and watch the relative drift in SC-08
   grow from 1e-8 to O(1): the energy budget then needs the $E_{\text{int}}$ term.
4. *Change $g$.* Run everything with $g = 9.82$ and list which self-checks change by more than
   their tolerance — this makes the 9.81 vs 9.82 issue concrete.

**Notebook / website cross-links** (required by the house style)

- §9 exercises PE-05, PE-07, PE-04, PE-23 link to the notebook's "Exercise applications" section.
- §7 calculators `potential-energy-gravity-speed`, `potential-energy-spring-compression`,
  `potential-energy-smooth-then-rough`, `potential-energy-force-from-potential` and
  `potential-energy-two-blocks-spring` are embedded as static HTML forms in the topic page and are
  mirrored by the notebook's USER INPUTS + the corresponding section.

---

## 11. Examination relevance

### 11.1 What the course overview says about the exam format

`project/docs/CONVENTIONS.md` (section 3) states the format for the papers available at the time of
writing: **multiple-choice questions, 14–26 items depending on the paper, answered in an online task
module (CampusNet in the two 2017 papers, the DTU Inside task module in 2019 and 2020); negative
marking ("wrong answers lower the assessment") and a neutral "Do not know" option only in the papers
up to and including Summer 2024, while Summer 2025, December 2024 and December 2025 are unpenalised,
carry no "Do not know" option and can award credit for a partially correct combination of options;
duration 2–4 hours, all aids allowed except internet.** The paper covers the whole course (mechanics + thermodynamics + electromagnetism) in
one sitting, and multi-part questions share a stem (e.g. the Summer-2024 "stone thrown upward"
questions 1 and 2).

**The papers themselves are explicit about the mechanics, and the newer ones differ from the older
ones.** Quoting the front pages of the extracted papers:

| Paper | Duration | Questions (own front page) | Marking wording on the front page |
|---|---|---|---|
| Summer 2024, 23 May 2024 (`..._Exam_Physics_PF_Summer_2024_pdf.txt`) | 2 h | 14 | "Incorrect answers lower the assessment. The answer 'Do not know' is neutral." |
| December 2024, 14 Dec 2024 (`..._202412_Exam_pdf.txt`) | 4 h | 26 | "Incorrect answers do not count negatively in the assessment. ... Partially correct answers will contribute positively to the evaluation." |
| 2 June 2025, 10060 (`Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`) | 2 h | 15 | "Wrong answers do not count negatively in the assessment. ... Partially correct answers may contribute positively." |
| 2 June 2025, 10062 (`..._202506_Exam_Copy_pdf.txt`) | 4 h | 25 | identical wording to the row above |
| 22 December 2025 (`..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt`) | 4 h | 24 | "Wrong answers do not lower the assessment. ... Partially correct answers may contribute positively." |

So the format changed: the two most recent families reward a *partially* correct option set, which
means that when two options are both plausible, answering the union of the two defensible ones is
better than committing to one. This is flagged in §12.

### 11.2 Question counts I derived, paper by paper

Counts below were produced by reading the question headers in each extracted text file and
classifying each question by hand. "Direct" = the question can only be solved with potential
energy / conservative-force machinery. "Adjacent" = it is an energy question but really belongs to
collisions, rotation or thermodynamics.

| Paper (extracted file) | Course / date | Total MCQ | Direct | Adjacent | Which questions |
|---|---|---|---|---|---|
| `Exams_201705_English_Exam_pdf.txt` | 10022, May 2017 | 15 | 1 | 1 | **Q6** two masses joined by a compressed spring on a smooth table — which statements are correct (answer key `Exams_201705_English_Answers_extra_pdf.txt`: **A + E**). **Q7** fully inelastic collision, ratio $K_f/K_i$ (**B**) — adjacent (collisions). |
| `Exams_201708_English_Exam_pdf.txt` | 10022, Aug 2017 | 15 (14 headers in the extraction; Q2's header did not survive `pdftotext`) | 1 | 1 | **Q8** elastic collision with a spring on each block (**A**) — adjacent. **Q9** potential energy converted into rotational energy of a swing (**D**) — adjacent (rotation). |
| `Exams_201905_English_Exam_pdf.txt` | 10018 Physics 1, May 2019 | 19 | 2 | 0 | **Q10** mass between two springs: find $v(x)$ (answer key `Exams_201905_English_Answers_pdf.txt`: **C**, i.e. $v=\sqrt{(k_1+k_2)(A^2-x^2)/m}$). **Q11** pendulum struck by a bullet, use $\Delta K = -\Delta U$ (**C**). |
| `Exams_202005_English_Exam_pdf.txt` | 2020 | 18 | 0 | 0 | The only question matching "work" is a thermodynamics item; **no direct question on this topic was found in this paper.** |
| `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` | 10060, 23 May 2024 | 14 | 0 | 0 | **No question on potential energy or conservative forces was found in this paper** (its stems are kinematics-with-uncertainties, force diagrams, friction and collisions, rotation). |
| `..._202412_Exam_pdf.txt` | 10063, 14 Dec 2024 | 26 | 0 | 1 | **Q7** two people stretching a horizontal spring — magnitudes of the spring forces (answer key `..._202412_Answers_pdf.txt`: **E, F**). Adjacent: it tests Hooke's law, not $U_s$. Q14, Q23, Q25 are thermodynamics/electricity. |
| `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` | 10060, 2 Jun 2025 | 15 | 1 | 3 | **Q11** two blocks and a light spring on a smooth table — speed of block A (**D**, i.e. 3 m/s). **Q12** fusion: split of the released kinetic energy (**D**). **Q14** work $W_1$ vs $W_2$ for the same distance in three times the time (**B**). **Q15** total mechanical energy of two discs, one dropped on the other (**H**). Answer key `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`. |
| `..._202506_Exam_Copy_pdf.txt` (+ `..._202506_Answers_pdf.txt`) | 10062, 2 Jun 2025 | 25 | 1 | 4 | **Q11** the same two-blocks-and-spring question (**D**). **Q12** fusion energy split (**D**). **Q16** cyclic process, work on an ideal gas (**B**) — thermodynamics. **Q20** charged particle in a gravitational + electric field (**A**) — electromagnetism. **Q22** electric potential along field lines (**A, E, G, I**) — electromagnetism. |
| `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` | 10060, 22 Dec 2025 | 24 | 1 | 0 | **Q8** a cyclist coasts up a hill in a tailwind: the work done by the wind (**A**, $W = 399$ J). Q13–Q15 are thermodynamics and Q19 is electric potential. |
| `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt` | 10062 training paper, 2025 | 20 | 2 | 1 | **Q6** ski jumper: thermal energy generated (**C**, 84.2 kJ). **Q7** bungee jumper: identify the four energy curves (**A, E, H, L**). **Q11** block on a pulley plus a rolling cylinder (**C**) — adjacent (mixed rotation). |

**Totals across the 10 papers counted:** 9 direct questions and 11 adjacent ones. The topic is
**not** a large part of the paper — typically **one to three questions per paper**, and in two
papers (Summer 2024 and the 2020 paper) it was **not examined directly at all**. The material
appears mostly as *one question embedded in a mechanics/energy block*, not as a dedicated section.

### 11.3 Recurring question types

1. **Spring released between two bodies** (2017 Q6, 2019 Q10, 2025 Q11). The spring's potential
   energy is shared out; the two bodies leave with equal and opposite momentum but different
   kinetic energies. Method: momentum **and** energy. Recurring trap: forgetting that the *smaller*
   body gets the larger kinetic energy.
2. **Energy budget with a non-conservative contribution** (deck "Eksamen Aug. 2019", 2025 training
   Q6, Dec 2025 Q8). Either find the dissipated thermal energy, or find the work of a named
   non-conservative force (friction, wind). Method: $K_1 + U_1 + W_{\text{other}} = K_2 + U_2$.
3. **Identify the energy curves** (2025 training Q7; the lecture deck's Vevox quizzes). Match
   $U_g$, $U_s$, $K$ and $E$ to four graphs. Method: know the shape of each (linear, parabolic,
   $\ge 0$, flat) and the fact that $U_g$ *decreases* as you fall.
4. **"Which statement(s) is/are correct?" multi-select on energy** (2017 Q6 A+E; 2025 Q12, Q15).
   These are the questions where a partially correct set earns partial credit.
5. **Equilibrium and turning points from a $U(x)$ graph** (the deck's Vevox quizzes; 2017 Q9).
   Method: force $\propto$ slope of $U$; stable equilibrium where the slope is zero and the curve
   is convex.
6. *Adjacent, for orientation only:* work on a $pV$ diagram (2024 Q14, 2025 Q16), electric potential
   (2024 Q23/Q25, 2025 Q20/Q22, Dec 2025 Q19) — these belong to the thermodynamics and
   electromagnetism topics, not to this one.

### 11.4 Traps that the papers actively exploit

- **Sign pairs.** Dec 2025 Q8 offers $\pm399$ J, $\pm2.34$ kJ, $\pm3.44$ kJ, $\pm6.48$ kJ. The
  verified distractors are **3.44 kJ** (= $\Delta U$ alone, i.e. forgetting the change in kinetic
  energy — $\Delta U = 70.0\cdot9.82\cdot5.00 = 3437$ J) and **6.48 kJ** (= $\Delta U - \Delta K$
  with the wrong sign on $\Delta K$: $3437 + 3038 = 6475$ J). A third distractor, 2.34 kJ, has no
  interpretation I could verify and is left unexplained here.
- **Unit slips.** The same question gives the speeds in km/h (45.0 and 30.0 km/h); forgetting to
  convert gives a completely different answer. The paper also states $g = 9.82\ \mathrm{m/s^2}$
  explicitly — use the stated value, not 9.81.
- **Zero-point traps.** "What is the potential energy of a body on a table at height $d$?" has no
  unique answer; the deck's own Vevox quiz shows the class split 55 % for $mgd$ against 2 % for
  "an arbitrary value".
- **Which quantity is conserved.** Options that offer "kinetic energy is conserved" in a collision
  or "mechanical energy is conserved" when friction acts are the standard distractors.
- **Positive/negative spring energy.** $U_s = \tfrac12 kx^2$ is never negative; $U_s = -\tfrac12 kx^2$
  appears only as a distractor.
- **$E = K + U$ versus $E = K$.** In a system with a spring, "the total energy is $\tfrac12 mv^2$"
  is wrong.
- **Multi-answer marking.** From the 2025 papers: an answer set with one wrong option can score
  *worse* than the closest defensible set; and "Do not know" / "cannot be determined" options are
  deliberately present.

### 11.5 What to revise first, in order

1. **The energy budget** $K_1 + U_1 + W_{\text{other}} = K_2 + U_2$ and the meaning of each term.
   It is the skeleton of at least three of the nine direct questions (Aug 2019 deck example, 2025
   training Q6, Dec 2025 Q8) and it is the fastest route to marks.
2. **The two potential energies and their domains.** $U_g = mgy$ (uniform field only) and
   $U_s = \tfrac12 kx^2$ (Hooke law only), plus the one-line derivations $U = -\int F\,dx$ and
   $F = -dU/dx$.
3. **Conservative vs non-conservative** and the criterion (path independence, zero closed-loop
   work). This is what tells you *whether* the energy budget closes.
4. **The two-block-plus-spring problem.** One template, three exam appearances. Rehearse the
   answer as a two-line derivation: momentum gives $v_2 = m_1v_1/m_2$; energy gives the same thing
   in the form $\tfrac12 m_1v_1^2 = \tfrac12 m_1u_1^2 + \tfrac12 m_2u_2^2$.
5. **Reading a $U(x)$ graph**: slope → force, curvature → stability, $U = E$ → turning points.
6. **The zero-point arbitrariness** — one sentence, but it is a free mark and a frequent trap.

**Do not spend time on:** deriving the 3-D gradient from first principles beyond recognising it,
or on elastic-versus-inelastic collision algebra (that is the collisions topic).

### 11.6 Not found

- **No question in the extracted set asks for a potential-energy *value* with a specified reference
  point.** The papers always ask for a *difference*, a *speed*, a *work* or a *curve
  identification*.
- **No paper in the extracted set contains a question on the gradient of a potential in three
  dimensions.** The 3-D gradient derivation appears only in the lecture deck; it is exam-relevant
  only through the 1-D and 2-D versions.
- **No answer key exists in the extracted set for the 22 December 2025 paper**, so the value quoted
  for its Q8 ($399$ J) is **my own computation**, verified arithmetically
  ($\Delta K = -3038.19$ J, $\Delta U = +3437.0$ J, $W = 398.81$ J → option A) but not confirmed
  against an official key. See §12.

---

## 12. Uncertainties and open questions

Numbered. Each says what is uncertain, what the evidence is, and what should be done about it.
Items 1–5 affect published numbers; items 6–11 affect structure and cross-references.

1. **Lecture date for this topic is inconsistent between two course decks.**
   The "Efter" F2026 deck (`allSlides_Efter_10060_PotentielEnergi_F2026_2_pdf.txt`) gives the course
   plan as *26/03 ch. 7 Arbejde og energi → **09/04 ch. 8 Potentiel energi og energibevarelse** →
   16/04 ch. 9 Impulsbevarelse*. The deck titled "Lecture 9 – energibevarelse"
   (`allSlides_Lecture_9_energibevarelse_Copy_pdf.txt`) is by **Anders Henry Nielsen, Seniorforsker,
   DTU Fysik, 8 April 2026** and its own plan lists "Lektion 9: Energibevarelse (8/4, Kap. 8)".
   The same content is also covered by the DTU note dated **7 April 2026**
   (`content_Energy_consv_Energy_Conservation_Copy_pdf.txt`).
   **Action:** the header table already shows both dates; the website should show *8 or 9 April 2026*
   rather than pick one, and should name Anders Henry Nielsen for the Lecture-9 deck and the
   "Efter" deck's lecturers (Kristina, Carsten Knudsen) for the other.

2. **The August-2023 bungee-jump numbers are mine, not official.** $v_B = 13.295$ m/s and
   $k = 137.1$ N/m come from my own reconstruction of the geometry in §4.11 (CoM starts 1.00 m below
   the bridge; the elastic is attached at the CoM; 9.00 m of free fall before the elastic bites;
   28.00 m total drop; the elastic's length at the lowest point is 29.00 m, so the stretch is
   19.00 m). The **figure in the source slide is an image**, so the
   attachment geometry cannot be re-read from the extracted text, and no answer key for the
   August-2023 paper exists in the extracted set. **Action:** every place these numbers appear
   (§4.11, §7.5, §8.2, §9 PE-23, §10 SC-15) must keep the "derived, not verified" label. If the
   original August-2023 paper or its solution can be located, §4.11 must be recomputed before
   publication.
   $k = 152.8$ N/m come from my own reconstruction of the geometry in §4.11 (CoM starts 1.00 m below
   the bridge; the elastic is attached at the CoM; 9.00 m of free fall before the elastic bites;
   28.00 m total drop; 18.00 m stretch). The **figure in the source slide is an image**, so the
   attachment geometry cannot be re-read from the extracted text, and no answer key for the
   August-2023 paper exists in the extracted set. **Action:** every place these numbers appear
   (§4.11, §7.5, §8.2, §9 PE-23, §10 SC-15) must keep the "derived, not verified" label. If the
   original August-2023 paper or its solution can be located, §4.11 must be recomputed before
   publication.

3. **There is no answer key in the extracted set for the 22 December 2025 paper.** Its Q8 is quoted
   in §5 and §9 as "$W = 399$ J (option A)". That is **my computation**
   ($\Delta K = -3038.19$ J, $\Delta U = +3437.0$ J, $W = 398.81$ J → option A), verified
   arithmetically but not against an official key. **Action:** keep the label "independently
   computed" on the website; do not print it as an official answer.

4. **$g$ = 9.81 or 9.82?** `CONVENTIONS.md` sets the course default at **9.81 m/s²** and says
   "always state which value you use and make it an input where a problem gives it". The potential-
   energy deck's own worked numbers use **9.82**, and the December-2025 paper explicitly states
   $g = 9.82\ \mathrm{m/s^2}$. Both are therefore published values. **Action:** every calculator takes
   $g$ as an input with default **9.81** (course default) and an allowed set of $\{9.81, 9.82\}$;
   the result line always states the value used. Note that the Chapter-8 P5 official answer
   ($d = 0.12$ m) is *insensitive* to this choice — my values are 0.116106 m (9.81) and 0.116169 m
   (9.82), both rounding to 0.12 m at two significant figures — so the 0.12 m figure is a rounding,
   not a different $g$.

5. **Sign convention for depth vs height.** The lecture deck works with $x$ measured **downwards**
   for the bungee (so $U_g = -mgx$), while the textbook and this brief use $y$ **upwards**
   ($U_g = mgy$). Both are used in the sources. **Action:** the brief and the website use the
   textbook convention everywhere; the bungee simulation (§8.2) states explicitly that its $x$ axis
   points downwards and that its $U_g$ curve is therefore negative.

6. **Who owns the Chapter-8 problem sheet?** `Problems_in_chapter_8_Physics.pdf` (7 p) with
   `Problems_in_chapter_8_solutions_Physics.pdf` (8 p) is mapped in `CURRICULUM.md` to the
   `energy-conservation` topic, because Chapter 8 of *University Physics* is titled "Conservation of
   Energy". I have listed all eight problems in §9 of this brief because every one of them uses the
   potential-energy machinery. **Action:** the sheet should be **cross-listed**. Suggested split:
   `potential-energy` owns P1 (graph reading), P4 (circular track), P5 (vertical spring), P6
   (frictional valley), P7 and P8 (pendulum); `energy-conservation` owns P2 and P3. Both briefs
   should link to the same sheet, and the exercise ids must stay consistent across the two pages
   (the `PE-xx` ids in §9 are this brief's own; the `energy-conservation` brief should use a
   different prefix or the shared one, but not both).

7. **Two different papers share the title "Summer Test in 10060" on 2 June 2025.**
   `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` is course 10060, 2 h, 15 questions;
   `..._202506_Exam_Copy_pdf.txt` is course **10062**, 4 h, 25 questions. Both answer files start
   with "Answers to Summer Test in 10060", and the two keys **disagree** from Q14 on
   (25-Q key: Q14→G, Q15→B; 15-Q key: Q14→B, Q15→H), which confirms they are different papers.
   **Action:** on the website, always label a question with the paper it came from
   ("2 June 2025, 10062 (4 h)") — never just "Summer 2025".

8. **The shared conventions file understated the exam format (resolved).**
   `CONVENTIONS.md` used to say "14–15 multiple-choice questions … negative marking". The extracted papers
   show 14 (Summer 2024), 26 (Dec 2024), 15 and 25 (2 June 2025) and 24 (Dec 2025) questions, and
   the four most recent state that **wrong answers do not count negatively** and that **partially
   correct answers contribute positively**. `CONVENTIONS.md` §3 has since been corrected to the
   per-paper rule (item count 14–26; negative marking and the neutral "Do not know" option up to and
   including Summer 2024 only; Summer 2025, December 2024 and December 2025 unpenalised, with partial
   credit possible), and every topic brief that quoted the stale format has been re-checked.
   §11.1 reports both versions verbatim.

9. **`pdftotext` artefacts affect option letters.** Several papers extract with double-struck
   letters ($𝑣𝑣$, 𝑚𝑚$, $𝐴𝐴$) and stacked fractions, so an option's *expression* can be separated
   from its *letter* by a line break. The most consequential case is **2019 Q10** (mass between two
   springs), where the option expressions are badly mangled; I reconstructed option **C** as
   $v=\sqrt{(k_1+k_2)(A^2-x^2)/m}$ and the official key (`Exams_201905_English_Answers_pdf.txt`)
   independently confirms **C**, which is reassuring but not a substitute for re-reading the
   original page. **Action:** re-read any option that carries a number in this brief against the
   PDF (not the extraction) before publishing.

10. **Exam figures are images, so several numerical exam parameters are not recoverable.**
    The December-2025 Q8, the June-2025 Q20 and Q22, and the August-2023 bungee slide all rely on
    figures whose labels did not survive extraction. **Action:** do not publish any exam number
    that was read out of a figure unless it is also given in the prose.

11. **The Vevox quiz percentages are not exam statistics.** The vote percentages quoted in §5 and
    §6 (for example 55 % for "$mgd$" against 2 % for "an arbitrary value") come from one lecture's
    live quiz in the potential-energy deck. They are useful as evidence of *where students
    actually err*, and that is how they are used here — they are **not** a measure of exam
    performance and must never be presented as one.

12. **Open question: the "Eksamen Aug. 2019" source.** The potential-energy deck's worked example
    cites an August-2019 exam, with $H = 0.3$ m and $\mu_k = 0.1$, giving $\Delta s = 3$ m. The
    extracted set contains exam papers for 2017 (May and August), 2019 (May), 2020, 2024 (Summer
    and December), 2025 (June and December) and the 2025 training paper — but **no August-2019
    paper**. The values are therefore taken from the lecture deck, which is an authoritative course
    source but not the original paper. **Action:** cite the deck, not the exam.

13. **Open question: should the 2025 training paper's bungee question get its own exercise id?**
    PE-23 currently bundles the four-curve identification from the training paper's Q7. If the
    `energy-conservation` brief also wants that question, one of the two briefs must own it and the
    other must link to it rather than restate it — the same rule as item 6.

14. **Not decided here:** the electric-potential questions (Dec 2025 Q19, June 2025 Q20 and Q22)
    belong to the electromagnetism topic and are deliberately *not* claimed here, even though they
    use the same $\nabla U$ machinery. If the electromagnetism brief does not cover them, this
    topic's page should carry a one-line forward link ("the same $F = -\nabla U$ structure appears
    for electric potential") rather than duplicate the questions.
