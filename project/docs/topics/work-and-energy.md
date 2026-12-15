# Work, Energy and Power - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `work-and-energy` |
| **Title** | Work, Energy and Power |
| **Notebook directory** | `Work and Energy` (shared with `potential-energy`) |
| **Website directory** | `project/web/topics/work-and-energy/` |
| **Priority** | HIGH |
| **Lectures** | Lecture 8 — *Work and Energy* (kap. 7), spring 2026. Course overview deck `10060_Arbejde_og_Energi_Lecture_8_2_efter.pdf` schedules **26/03** for "Arbejde og energi" (kap. 7) and **09/04** for "Potentiel energi og energibevarelse" (kap. 8). The English deck `content/Work_and_Energy/Lecture.pdf` is dated **24 March 2026** and is titled "Work, Energy, and Power", 10063 Physics (Polytechnical Foundation), DTU Energy, taught by Luise Theil Kuhn (luku@dtu.dk), Mayank Jain (maja@dtu.dk), Juan Maria Garcia Lastra (jmgla@dtu.dk). The Danish deck `Lecture 8 - Work and Energy - with notes - Copy.pdf` is "Forårs-forelæsning #8, Arbejde og Energi", lecturer **Alexander Bagger, Lektor, DTU Fysik**. **Lecturer/date for the spring 2026 sitting differ between decks — see §12.** |
| **Textbook chapters** | *Fundamentals of Physics* (Halliday/Resnick/Walker) **chapter 7** — the course exercise sheet is literally "Chapter 7 - Problems" (8 pages, 8 problems). The Danish lecture deck names the textbook **University Physics Vol. 1** and the "with notes" deck maps the lecture to "Uge 8: Arbejde Og Energi (Kap. 7)". |
| **Formula-booklet chapter** | Chapter 4 "Work and energy" and Chapter 5 "Power" (`Notebooks/FormulaBooklet.pdf`; the booklet's 17-chapter table of contents defines the whole course structure). |
| **Block** | Mechanics (spring half: kinematics → forces → equations of motion → work/energy → potential energy → energy conservation → collisions → rotation) |
| **Prerequisites** | `kinematics-1d`, `kinematics-2d` (projectile range/trajectory, velocity), `forces` (Newton-2, friction \(f_k=\mu_k N\), normal force, tension), `uncertainties` (propagation for derived quantities) |
| **Leads to** | `potential-energy` (same notebook directory), `energy-conservation`, `collisions`, `rotation`, `gravitation`, `harmonic-motion`, `thermodynamics` (via work/heat), `sustainability-flywheels` |
| **Source files (read)** | `project/extracted/text/content_Work_and_Energy_Lecture_pdf.txt`; `allSlides_Lecture_8_Work_and_Energy_with_notes_Copy_pdf.txt`; `allSlides_Forel_sning_8_Arbejde_og_kinetisk_energi_pdf.txt`; `allSlides_10060_Arbejde_og_Energi_Lecture_8_2_efter_pdf.txt`; `content_Work_and_Energy_Problems_in_chapter_7_Physics_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_7_solutions_Physics_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_7_answers_Physics_pdf.txt`; `Notebooks_FormulaBooklet_pdf.txt`; `project/extracted/notebooks/content_Work_and_Energy_Work_and_Energy_ipynb.txt`; `Unfilled_Notebooks_Work_and_Energy_ipynb.txt` |

---

## 1. Topic identity and scope

This topic is the hinge of the first-year mechanics block: it is where the course stops asking *"which force
acts?"* and starts asking *"how much energy was moved, and by whom?"*. It corresponds to **Chapter 7 of
the course textbook** and to **Lecture 8 of the spring 2026 course** (see the header table for the three
conflicting lecture attributions and §12). The formula booklet covers it in chapter 4 (work and energy) and
chapter 5 (power).

**In scope.** The definition of work and its line-integral form; work of a constant force, of gravity, of a
spring force and of kinetic friction; work along a curved path and its evaluation as an area under an
F–x diagram; the work–energy theorem; kinetic energy in mass and in momentum form; instantaneous and
average power; unit conversions (W = J/s, hp, kWh); the physical picture of work as an energy transfer
("energy is nature's universal currency; work is the transaction").

**Explicitly NOT covered here (it lives in the neighbouring topic briefs).**
- **Potential energy** (`mgh`, `½kx²`) and the conservation of mechanical energy → `potential-energy`,
  `energy-conservation` (they share the notebook directory `Work and Energy`).
- **Momentum, impulse and collisions** (including the "how is the kinetic energy shared" questions that
  appear in exams) → `momentum-and-collisions`.
- **Rotation** (rotational kinetic energy `½Iω²`, torque) → `rotation`.
- **Thermodynamics and heat engines** (`Q = W + ΔU`, p–V work, COP, heat pumps, refrigerators) → the
  thermal-physics topics. Only the *power formula* is borrowed here.
- **Electrical, nuclear, radiation and internal energy** as quantities: they appear in the lecture deck as
  a list of energy forms and in exam options, but their physics is taught elsewhere. They are listed in
  §2.7 so the reader is not surprised by them, and nothing more.
- **Relativity** (`E = mc²`) and **fluid mechanics** (Bernoulli, viscosity).

## 2. Concepts

### 2.1 Work: energy transferred by a force through a displacement

**Principle.** A force does work on a body when it makes that body move. The amount of work measures how
much energy the force transfers to the body; only the component of the force **along the displacement**
does work.

**Governing equations.**

$$W = \int_{P_1}^{P_2} \vec{F}\cdot d\vec{r} \qquad \textbf{FUNDAMENTAL LAW}$$

$$W = F s \cos\varphi \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS}\ \ (\vec F \text{ constant in magnitude and direction, path straight})$$

**Definitions.** `W` — work done by a force on a body — SI unit **J** (joule) — dimension **M L² T⁻²**;
`F` — force — **N** — **M L T⁻²**; `s` — path length/displacement magnitude — **m** — **L**;
`\varphi` — angle between `F` and the displacement — **rad** — **dimensionless** (angle).

**Assumptions and validity.** Rigid-body point-mass model; `F` constant in time and space for the
`F s cosφ` form; the path is a straight segment; the displacement, not the distance travelled, enters the
integral (a closed path gives zero work for a constant force).

**Common misconception.** "Work = force × distance" — the projection `cosφ` cannot be dropped, and a force
perpendicular to the motion does **zero** work (a person pushing a wall does no work).

**Exam note.** Chapter-7 Problems 2a/2b; the Vevox items on the signs of gravity's work and on the
cable/elevator pair (the two members of a Newton's-third-law pair do *opposite* work).

### 2.2 Work of gravity — it depends only on the height difference

**Principle.** Gravity is conservative: the work it does on a body depends only on the change in height,
not on the shape of the path. It is positive when the body descends and negative when it rises.

**Governing equations.**

$$W_{grav} = -mg\,(y_2-y_1) = mg\,\Delta h \ \text{with } \Delta h = y_1-y_2 \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS}\ (g \text{ uniform})$$

$$\Delta U_{grav} = mg(y_2-y_1),\qquad W_{grav} = -\Delta U_{grav} \qquad \textbf{MATHEMATICAL IDENTITY}$$

**Definitions.** `m` — mass — **kg** — **M**; `g` — gravitational acceleration — **m s⁻²** — **L T⁻²**;
`y` — height above a fixed reference — **m** — **L**; `W_grav` — work of gravity — **J** — **M L² T⁻²**.

**Assumptions and validity.** Near-Earth field, `g` constant over the motion; the body is a point mass;
the height is measured along the vertical; no other body (a planet, a lift) moves appreciably.

**Common misconception.** That the work of gravity depends on the *path* (a longer ramp does not change
it) and that gravity does negative work when a body goes downhill (it does **positive** work).

**Exam note.** Chapter-7 Problems 3b, 4a (−401.7 J), 7b (770 J); May-2019 Q7; the ski-jumper and the
December-2025 cyclist questions.

### 2.3 Work of a spring force, and the elastic energy stored in the spring *(Bridge to `potential-energy`)*

**Principle.** A spring force is restoring and position-dependent; the work it does is the negative of the
change in the elastic potential energy it stores.

**Governing equations.**

$$W_{spring} = \int_{x_1}^{x_2}(-kx)\,dx = \tfrac{1}{2}k(x_1^2-x_2^2) \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS}\ (F=-kx,\ x \text{ from the unstretched length})$$

$$U_{spring} = \tfrac{1}{2}kx^2,\qquad W_{spring} = -\Delta U_{spring} \qquad \textbf{MATHEMATICAL IDENTITY}$$

**Definitions.** `k` — spring constant — **N m⁻¹** — **M T⁻²**; `x` — extension/compression from the
unstretched length — **m** — **L**; `U_spring` — elastic potential energy — **J** — **M L² T⁻²**.

**Assumptions and validity.** Hooke's law over the whole travel (elastic limit not exceeded); ideal
massless spring; `x` measured from the point where the spring is unstretched (never from the equilibrium
position of a loaded spring).

**Common misconception.** `W = kx²` — the factor ½ and the **difference of squares** `x₁² − x₂²` are both
needed; and that a compressed spring "does positive work" regardless of direction (it pushes *and* pulls
back).

**Exam note.** Chapter-7 Problem 4c (0.400 m); the Vevox spring item (6.1 m/s); May-2019 Q10; June-2025 Q11;
the bow-and-arrow slides in the 2026 deck, where the energy route replaces solving the ODE.

### 2.4 Work of kinetic friction — always negative, always a loss

**Principle.** Kinetic friction opposes the sliding and is not conservative: the mechanical energy it
removes is converted into internal (thermal) energy of the block and the surface. Its work is always
negative and always proportional to the sliding distance.

**Governing equations.**

$$W_{fric} = -\mu_k N s \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS}\ (N \text{ and } \mu_k \text{ constant, sliding not rolling})$$

$$\Delta E_{th} = -W_{fric} = \mu_k N s \qquad \textbf{MATHEMATICAL IDENTITY}$$

**Definitions.** `\mu_k` — coefficient of kinetic friction — **dimensionless**; `N` — normal force — **N** —
**M L T⁻²**; `s` — sliding distance — **m** — **L**; `E_th` — thermal/internal energy gained — **J**.

**Assumptions and validity.** Coulomb friction with a constant coefficient; the contact force is constant
along the path (so `N = mg` only on a horizontal surface); the body slides rather than rolls; the surfaces
do not deform significantly.

**Common misconception.** That friction is "internal" and therefore does no work on the block (it does
negative work on the block and positive work on the surface); and that `W_fric = -μ_k m g s` on any
surface (on an incline or with a pull at an angle, `N ≠ mg`).

**Exam note.** Chapter-7 Problems 2b, 3a, 4a–c, 6 (−157 W), 8; the conveyor-belt and skier questions are
deliberately *not* work-energy questions, which is itself worth pointing out.

### 2.5 Kinetic energy and the work–energy theorem

**Principle.** The net work done on a body equals the change of its kinetic energy. Work is not "used up";
it becomes kinetic energy.

**Governing equations.**

$$W_{tot} = \sum_i W_i = \Delta K = K_2 - K_1 \qquad \textbf{FUNDAMENTAL LAW}$$

$$K = \tfrac{1}{2}mv^2 \qquad \textbf{DEFINITION},\qquad K = \frac{p^2}{2m} \qquad \textbf{MATHEMATICAL IDENTITY}$$

**Definitions.** `K` — kinetic energy — **J** — **M L² T⁻²**; `v` — speed of the centre of mass —
**m s⁻¹** — **L T⁻¹**; `p` — momentum — **kg m s⁻¹** — **M L T⁻¹**; `W_tot` — total work — **J**.

**Assumptions and validity.** Newtonian mechanics; point mass or rigid body treated through its centre of
mass (add `½Iω²` if it also rotates); a single inertial frame; the work must be the work of **all** forces,
not of one.

**Common misconception.** That the work–energy theorem only holds for conservative forces (it is the
*total* work that equals ΔK, friction included) and that `W_tot = ΔK` can be applied to one body of a
multi-body system without stating which body is meant.

**Exam note.** Everything in this topic; it is the tool behind Chapter-7 Problems 2, 4, 5, 7 and 8 and
behind May-2019 Q7/Q10, June-2025 Q11/Q14/Q20 and December-2025 Q8.

### 2.6 Power — the rate of doing work

**Principle.** Power measures how fast work is done (equivalently, how fast energy is transferred).

**Governing equations.**

$$P = \frac{dW}{dt} = \vec{F}\cdot\vec{v} \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS}\ (\text{point of application moves at } \vec v)$$

$$P_{avg} = \frac{\Delta W}{\Delta t} \qquad \textbf{DEFINITION},\qquad 1\ \text{W} = 1\ \text{J s}^{-1}$$

**Definitions.** `P` — power — **W** (watt) — **M L² T⁻³**; `t` — time — **s** — **T**; `ΔW` — work done
over the interval — **J**.

**Assumptions and validity.** The force acts at the point whose velocity is used; for a rigid body use the
velocity of the centre of mass plus the rotational term `τ·ω`; average power is `W/Δt` only for the
interval over which that work was done (a *constant* power gives a linear `P(t)` graph, a *constant
force* gives `P = Fat`).

**Common misconception.** Writing `P = W` (missing `/Δt`) or dropping the angle in `P = F v cosθ`; and
confusing "large power" with "large energy" (a 1 kW heater running for 1 minute delivers 60 kJ).

**Exam note.** Chapter-7 Problem 1 (official answer A: `P = F·v` must increase linearly) and Problem 6
(−157 W); the pull-up and deadlift discussion slides; June-2025 Q14 (1.5 kW heater ⇒ 9.1 min).

### 2.7 The energy budget: work in, energy out *(Bridge — the bookkeeping picture)*

**Principle.** Work is a *transfer*; energy is a *store*. The lecture deck puts it as: "Energi er
naturens universelle valuta. Arbejde er selve transaktionen (betalingen). Energi er beløbet på kontoen."
Friction does not destroy energy, it converts mechanical energy into internal energy.

**Governing equations.**

$$E_{tot} = K + U_{grav} + U_{spring} + E_{th} + E_{el} + E_{nuc} + E_{rad} = \text{constant} \qquad \textbf{MATHEMATICAL IDENTITY}\ (\text{closed system, no external transfer})$$

**Definitions.** `E_el = I²RΔt` (electrical/Joule heating), `E_nuc = mc²` (nuclear), `E_rad = ħω`
(photon/radiation), `E_int = c_v N T` (internal energy of an ideal gas) — all in **J**; listed here only so
the reader recognises them in options.

**Assumptions and validity.** Closed system, no energy crosses the boundary as heat or radiation unless
accounted for; each term is defined with its own reference (e.g. `U_grav = 0` at a chosen height).

**Common misconception.** "Friction destroys energy" (it converts it into internal energy, which is why the
total is unchanged but the mechanical energy is not) and "energy is used up by the muscles" (the chemical
energy of ATP is the source).

**Exam note.** The "Energi: naturens universelle valuta" slide; the fusion question (June-2025 Q12, where
the kinetic energy is shared between a helium ion and a neutron — that is a *collisions* question); the
ski-jumper question, where the missing energy is thermal.

## 3. Equation catalogue

| symbol | equation | physical meaning | SI unit | dimension | validity condition | where derived |
|---|---|---|---|---|---|---|
| `W` | `W = ∫ F·dr` | work of a force along a path | J | M L² T⁻² | path integral; for a conservative force only the endpoints matter | §4.1, §4.2, §4.3 |
| `W` | `W = F s cosφ` | work of a constant force on a straight path | J | M L² T⁻² | `F` constant in magnitude and direction; path straight | §4.1 |
| `W_grav` | `W_grav = -mg(y₂-y₁)` | work of gravity | J | M L² T⁻² | uniform `g`, near-Earth field | §4.2 |
| `W_grav` | `W_grav = mgΔh`, `Δh = y₁-y₂` (descent positive) | same, signed by the height drop | J | M L² T⁻² | as above | §4.2 |
| `W_spring` | `W_spring = ½k(x₁²-x₂²)` | work by the spring force | J | M L² T⁻² | Hooke's law valid over the travel | §4.3 |
| `U_spring` | `U_spring = ½kx²` | elastic energy stored | J | M L² T⁻² | same | §4.3 |
| `W_fric` | `W_fric = -μ_k N s` | work of kinetic friction (always ≤ 0) | J | M L² T⁻² | constant `N` and `μ_k`; sliding | §4.4 |
| `W_tot` | `W_tot = Σᵢ Wᵢ` | total work of all forces | J | M L² T⁻² | all forces on the chosen body included | §4.1 |
| `ΔK` | `W_tot = ΔK = K₂-K₁` | work–energy theorem | J | M L² T⁻² | Newtonian mechanics, single body/centre of mass | §4.1 |
| `K` | `K = ½mv²` | kinetic energy | J | M L² T⁻² | point mass, non-relativistic | §2.5 |
| `K` | `K = p²/(2m)` | kinetic energy in momentum form | J | M L² T⁻² | non-relativistic | §3 (identity) |
| `v` | `v = sqrt(v₀² + 2W_tot/m)` | speed after a net work `W_tot` | m s⁻¹ | L T⁻¹ | constant net force along the path (else integrate) | §4.1 |
| `W_spring` balance | `½kd² + μ_k m g d - ½mv² = 0` | spring compression after a rough approach | m | L | constant `μ_k`, horizontal surface | §5.3 |
| `v` (spring launch) | `v = x₀ sqrt(k/m)` | speed of a body released by a spring | m s⁻¹ | L T⁻¹ | frictionless surface, massless spring | §4.6 |
| `P` | `P = dW/dt` | instantaneous power | W | M L² T⁻³ | work done at the moving point of application | §4.5 |
| `P` | `P = F v cosθ` | power delivered by a force | W | M L² T⁻³ | `F` constant, angle between `F` and `v` fixed | §4.5 |
| `P_avg` | `P_avg = ΔW/Δt` | average power over an interval | W | M L² T⁻³ | any work–time pair | §4.6 |
| `P_avg` (friction) | `P_avg = -½μ_k m g (v₀+v_f)`; `= -½μ_k m g v₀` if the block stops | average power delivered by friction | W | M L² T⁻³ | horizontal surface, constant `μ_k` | §4.6 |
| conversions | `1 hp = 746 W`; `1 kWh = 3.6×10⁶ J`; `1 W = 1 J s⁻¹` | unit bridges | — | — | exact definitions used in the course | §3 (definition) |
| `v` (shot put) | `v² = gL²/(2cos²θ(tanθ·L + h))` | launch speed from the range of a projectile | m² s⁻² | L² T⁻² | flat ground, no air resistance | §5.7 |
| `E_budget` | `E_tot = K + U_grav + U_spring + E_th + E_el + E_nuc + E_rad` | energy bookkeeping | J | M L² T⁻² | closed system | §2.7 |
## 4. Derivations

### 4.1 The work–energy theorem for a constant net force

**Starting point.** Newton's second law along the displacement, `F_net = ma`, together with the kinematic
identity `v² = v₀² + 2as`.

**Mathematical assumptions.** Constant acceleration over a straight segment (so `F_net` is constant in
magnitude and direction); a point mass; a single inertial frame; the work of the *net* force.

**Steps.**
1. `a = F_net/m`.
2. From `v² = v₀² + 2as`: `s = (v² - v₀²)/(2a) = (v² - v₀²)m/(2F_net)`.
3. `W_net = F_net·s = F_net·(v² - v₀²)m/(2F_net) = ½m v² - ½m v₀²`.
4. `½m v² - ½m v₀² = K₂ - K₁ = ΔK`, hence `W_tot = ΔK`.

**Final expression.** `W_tot = ΔK = ½mv₂² - ½mv₁²`, and with `W_tot` known,
`v = sqrt(v₁² + 2W_tot/m)`.

**Physical interpretation.** Work is the accumulated area under the force–displacement curve; that area is
exactly the change of kinetic energy, so energy is conserved for the particle when the forces of the
environment are included in `W_tot`.

**Where it breaks down.** Step 2 needs a *constant* `a`; if the force varies with position, integrate
`W = ∫F ds` instead (the identity is still true, the algebra is not). For a rotating rigid body add
`½Iω²` and use the centre-of-mass velocity. Relativistically `K ≠ ½mv²`.

### 4.2 Work of gravity, and why it is path independent

**Starting point.** `W = ∫F·dr` with `F_grav = -mg ķ`.

**Mathematical assumptions.** `g` constant; vertical coordinate `y` measured upward; only gravity acts
along the integration path (normal forces and tensions do no work when perpendicular to the motion).

**Steps.**
1. `W_grav = ∫_{y₁}^{y₂} (-mg)dy = -mg(y₂ - y₁)`.
2. Write `Δh = y₁ - y₂` (positive downwards): `W_grav = +mgΔh`.
3. Since `U_grav = mgy` (zero at `y=0`), `W_grav = -(U_grav,₂ - U_grav,₁) = -ΔU_grav`.

**Final expression.** `W_grav = -mg(y₂ - y₁)`, a function of the endpoints only.

**Physical interpretation.** Gravity is conservative; it converts potential energy into kinetic energy
without regard for the route taken. The work is positive going down, negative going up.

**Where it breaks down.** If `g` changes appreciably over the height range (planetary scale, or large
`Δh`), replace `mg` by `∫g(y)dy`. In a non-inertial frame add the inertial-force work. The
path-independence argument fails for friction, which is why the same body on a ramp and on a rope can
have different total works.

### 4.3 Work of a spring force

**Starting point.** Hooke's law, `F_s(x) = -kx`, and `W = ∫F dx`.

**Mathematical assumptions.** The spring obeys Hooke's law over the whole travel (elastic limit not
exceeded); the spring is ideal and massless; `x` is measured from the unstretched length.

**Steps.**
1. `W_spring = ∫_{x₁}^{x₂} (-kx)dx = -½k x²|₁² = ½k(x₁² - x₂²)`.
2. Define `U_spring = ½kx²`; then `W_spring = -(U_spring,₂ - U_spring,₁) = -ΔU_spring`.
3. Special case, released from rest at `x₀` and ending at `x = 0` on a frictionless surface:
   `½kx₀² = ½mv²` ⇒ `v = x₀ sqrt(k/m)`.

**Final expression.** `W_spring = ½k(x₁² - x₂²)` and `v = x₀ sqrt(k/m)` for a spring launch.

**Physical interpretation.** The spring is an energy store: the work done on it while it is compressed is
stored as `½kx²` and returned in full when it relaxes; it does positive work while pushing and negative
work while being compressed.

**Where it breaks down.** Beyond the elastic limit the relation `F = -kx` fails and the stored energy is
not returned (plastic deformation); a spring with mass adds inertia; for a spring attached to a body the
equilibrium point is shifted, so `x` must still be measured from the *unstretched* length.

### 4.4 The average power delivered by kinetic friction

**Starting point.** `W_fric = -μ_k m g s` on a horizontal surface, plus the uniformly decelerated motion.

**Mathematical assumptions.** Horizontal surface with `N = mg`; constant `μ_k`; the block slides; constant
deceleration `a = -μ_k g`.

**Steps.**
1. From `v_f² = v₀² + 2as` with `a = -μ_k g`: `s = (v₀² - v_f²)/(2μ_k g)`.
2. `W_fric = -μ_k m g s = -½m(v₀² - v_f²) = ΔK` (the work–energy theorem).
3. The stopping time: `t = (v_f - v₀)/a = (v₀ - v_f)/(μ_k g)`.
4. `P_avg = W_fric/t = -½m(v₀²-v_f²)·μ_k g/(v₀ - v_f) = -½μ_k m g (v₀ + v_f)`.
5. If the block comes to rest, `v_f = 0`: `P_avg = -½μ_k m g v₀`.

**Final expression.** `P_avg = -½μ_k m g v₀` for a block that slides to rest.

**Physical interpretation.** The minus sign shows that friction *removes* energy at a rate that is
proportional to the instantaneous speed; as the block slows, the power delivered by friction shrinks
linearly to zero.

**Where it breaks down.** Step 5 assumes the block reaches rest within the interval considered; if the
block is still moving, use the general form of step 4 and specify the interval. It also assumes `N = mg`
(no other vertical force) and constant `μ_k` (real friction coefficients vary with speed and temperature).

### 4.5 Instantaneous power as a dot product

**Starting point.** `W = ∫F·dr` and the kinematic identity `dr = v dt`.

**Mathematical assumptions.** The force is applied to the point whose velocity is used; `F` and `v` are
evaluated at the same instant.

**Steps.**
1. `W = ∫_{t₁}^{t₂} F·dr = ∫_{t₁}^{t₂} F·v dt`.
2. Differentiating: `P = dW/dt = F·v = F v cosθ`.

**Final expression.** `P = F·v` (vector form) or `P = F v cosθ` (scalar form).

**Physical interpretation.** Power measures the rate of energy transfer; a force perpendicular to the
velocity does no work at that instant (a magnetic force or a tension perpendicular to the motion), while a
force along the velocity transfers energy fastest. Doubling the speed at fixed force doubles the power.

**Where it breaks down.** For a rigid body the total power of a force is `F·v_cm + τ·ω`; the simple
`F·v` form is the centre-of-mass contribution only. It also says nothing about *who* pays and *who*
receives — the work–rate on the other body is equal and opposite.

### 4.6 Energy as a shortcut: the spring-launched body

**Starting point.** The bow/spring model of the 2026 lecture deck: a massless spring of constant `k` is
compressed by `A`; a body of mass `m` rests against it on a frictionless surface.

**Mathematical assumptions.** No friction or air resistance; the spring is massless; the body starts from
rest; the spring is relaxed completely before the body leaves.

**Steps (energy route).**
1. The spring does work `W_spring = ½kA²` while relaxing from `A` to `0`.
2. `W_spring = ΔK` ⇒ `½kA² = ½m v²` ⇒ `v = A sqrt(k/m)`.
3. Numbers from the Vevox item (m = 0.075 kg, k = 1460 N/m, A = 0.0435 m):
   `v = 0.0435·sqrt(1460/0.075) = 0.0435·139.52 = 6.07 m/s` ⇒ the deck's option A, 6.1 m/s.

**Steps (Newton route, for comparison).** `mẍ = -kx` ⇒ `x(t) = A cos(ωt)`, `ω = sqrt(k/m)`; the body
leaves when `x = 0` ⇒ `ωt = π/2` ⇒ `ẋ = -Aω = -A sqrt(k/m)` — the same speed, but the ODE route also
gives the trajectory and the departure time, while the energy route needs one equation.

**Final expression.** `v = A sqrt(k/m)` (energy route), `ẋ(t) = -Aω sin(ωt)` (Newton route).

**Physical interpretation.** "Energy is a shortcut because it ignores the details of the motion": one
scalar equation replaces the differential equation when only one final quantity is wanted. The deck makes
this point explicitly.

**Where it breaks down.** The energy route cannot give the time of flight, the trajectory or the maximum
height; with friction the spring work must be reduced by the friction work, and with a finite mass spring
part of the stored energy stays in the spring's kinetic energy.

### 4.7 The shot-put launch speed from the range (kinematics feeding the energy budget)

**Starting point.** The projectile equations, with the launch point `h` above the landing point and the
range `L` measured horizontally.

**Mathematical assumptions.** Flat ground; the launch and landing points at the same height are **not**
assumed (the shot lands 2.2 m below the release point); no air resistance; `g` constant.

**Steps.**
1. `x(t) = v cosθ t ⇒ t = L/(v cosθ)`.
2. `y(t) = h + v sinθ t - ½gt²` with `y(T) = 0`: `0 = h + L tanθ - ½g t²`.
3. Substitute `t`: `½g L²/(v²cos²θ) = h + L tanθ`.
4. `v² = gL²/(2cos²θ(tanθ·L + h))`.

**Final expression.** `v = sqrt(gL²/(2cos²θ(tanθ·L + h)))`; with `L = 20 m`, `h = 2.2 m`, `θ = 43°`,
`g = 9.81`: `v = 13.26 m/s` ⇒ the official answer 13.3 m/s.

**Physical interpretation.** The range fixes the launch speed only when the launch angle and the height
difference are given; the energy of the shot then follows from
`W = ½mv² + mgh = 770 J`.

**Where it breaks down.** Air resistance and spin are neglected; the derivation assumes the ground is level
and the landing point is known; for a launch from below the landing level the sign of `h` must be changed.

## 5. Problem categories

### 5.1 A single constant force acts along a straight path (with or without friction, at an angle)

**Recognition.** "A block is pulled/pushed by a constant force … determine the speed after a distance L."
**Method.** FBD → normal force → work of each force → `W_tot = ΔK`.
**Solution steps.** (1) `N = mg ∓ F sinθ`; (2) `W_F = F cosθ·L`; (3) `W_fric = -μ_k N L`; (4) gravity and
normal force do no work; (5) `½mv² = W_F + W_fric`.
**Verification.** Check `F sinθ < mg`; check that `v` decreases when `μ_k` increases; check the limit
`μ_k → 0` reproduces the smooth-floor answer.
**Common mistakes.** Using `N = mg` when the pull is inclined; using the distance along the path instead of
the horizontal distance; forgetting that the vertical pull does no work on a horizontal path.
**Exam link.** Chapter-7 Problems 2a/2b; the official answers are
`v = sqrt(2F cosθ L/m)` and `v = sqrt(2(F(cosθ + μ_k sinθ) - μ_k m g)L/m)`.

**Worked example.** Chapter-7 Problem 2 is stated symbolically (no numbers are given), so the official
answer is the *formula* `v = sqrt(2(F(cosθ + μ_k sinθ) - μ_k m g)L/m)`. To show the arithmetic, take
illustrative numbers `m = 5.00 kg`, `F = 20.0 N`, `θ = 30°`, `μ_k = 0.200`, `L = 3.00 m`, `g = 9.82 m/s²`:
`N = 5.00·9.82 - 20.0·0.5 = 39.10 N`; `W_F = 20.0·0.866·3.00 = 51.96 J`;
`W_fric = -0.200·39.10·3.00 = -23.46 J`; `W_tot = 28.50 J`;
`v = sqrt(2·28.50/5.00) = sqrt(11.4) = 3.38 m/s`.
Consistency check with the official formula: `v² = 2(20.0(0.866 + 0.200·0.5) - 0.200·5.00·9.82)·3.00/5.00
= 2(19.32 - 9.82)·0.600 = 11.4` ⇒ `v = 3.38 m/s`, identical.

### 5.2 The work of gravity over a height change, on a path of unknown shape

**Recognition.** "The block travels from one horizontal surface to another; determine the work done by
friction." No path length is given — deliberately.
**Method.** `W_fric = ΔK - W_grav`; use the height difference, not the path.
**Solution steps.** (1) `W_grav = ∓mgh` (sign set by whether the body rises or falls); (2)
`ΔK = ½m(v₂² - v₁²)`; (3) `W_fric = ΔK - W_grav`.
**Verification.** Friction must do negative work — if the computed value is positive, the sign of the
height change is wrong. The result is independent of the path.
**Common mistakes.** Assuming the block climbs when its speed increases; using the slope length instead of
the height; mixing g = 9.81 and g = 9.82.
**Exam link.** Chapter-7 Problem 4a (official answer `W_friction = -401.7 J` with g = 9.82); the same
argument gives the ski jumper's `E_v = 84.2 kJ` and the December-2025 cyclist's `W_wind = +399 J`.

**Worked example (Chapter-7 Problem 4a).** `m = 5.00 kg`, `v₁ = 5.00 m/s`, `v₂ = 10.0 m/s`, descent
`h = 12.0 m`, `g = 9.82`: `W_grav = +5.00·9.82·12.0 = +589.2 J`; `ΔK = ½·5.00·(10.0² - 5.00²) = 187.5 J`;
`W_fric = 187.5 - 589.2 = -401.7 J` ✓ official answer.

### 5.3 Energy budget with a spring (launch, compression, or both)

**Recognition.** A spring appears and the question asks for a speed or a compression.
**Method.** `W_spring = -ΔU_spring`; write one energy equation for the whole motion and solve.
**Solution steps (compression).** (1) `½mv₃² = ½kd² + μ_k m g d` — the spring stores `½kd²`, friction
dissipates `μ_k m g d`; (2) solve the quadratic `½kd² + μ_k m g d - ½mv₃² = 0`; (3) keep the positive
root.
**Verification.** The negative root must be discarded; the result must be smaller than the uncompressed
length; check the no-friction limit `d = v sqrt(m/k)`.
**Common mistakes.** Forgetting the friction work; using `kx²` instead of `½kx²`; keeping the negative
root; measuring the compression from the wrong zero.
**Exam link.** Chapter-7 Problem 4c (`d = 0.400 m`); the Vevox spring item (6.1 m/s); May-2019 Q10;
June-2025 Q11 (3 m/s); the bow-and-arrow slides.

**Worked example (Chapter-7 Problem 4c).** `m = 5.00 kg`, `v₃ = 5.89 m/s`, `k = 1000 N/m`,
`μ_k = 0.350`, `g = 9.82`: `½mv₃² = 86.75 J`; the equation is `500d² + 17.185d - 86.75 = 0`;
`d = (-17.185 + sqrt(295.3 + 173500))/1000 = 0.4003 m` ⇒ `d = 0.400 m` ✓ official answer.

### 5.4 Work of individual forces and their signs (tension, friction, gravity)

**Recognition.** "Determine the work done *by the tension* and *by the friction force* on this body."
**Method.** Identify the direction of the force and of the displacement of *that body* separately.
**Solution steps.** (1) Write the FBD of the requested body; (2) find the force (e.g. constant speed ⇒
`T = m₂g`); (3) `W = F s cosφ` with the sign taken from `cosφ`; (4) check with `W_tot = ΔK`.
**Verification.** The sum of the works on each body must equal that body's `ΔK`; a tension that opposes the
motion of a body gives negative work on it.
**Common mistakes.** Transferring the sign of the work on one body to the other (the two works are equal and
opposite for an ideal massless rope); forgetting that the work of the tension on the hanging body is
*negative* when the body moves down.
**Exam link.** Chapter-7 Problems 3a/3b (`W_tension = +m₂gd`, `W_friction = -m₂gd` on the table block;
`W_tension = -m₂gd`, `W_gravity = +m₂gd` on the hanging block); Chapter-7 Problem 5b (official answer D,
`W = -(3/4)mgh`); May-2019 Q7 (official answer D).

**Worked example (Chapter-7 Problem 5b).** The block is lowered `h` with `a = g/4`, so
`T = mg - m(g/4) = (3/4)mg`; the person's force is upward while the block moves down:
`W = -(3/4)mg·h` ⇒ option **D** ✓ official answer. Cross-check: `W_grav + W_person = mgh - (3/4)mgh =
(1/4)mgh = ΔK = ½m·(gh/2)` ✓.

### 5.5 Work–energy for a coupled two-block system

**Recognition.** Two bodies connected by a rope over a pulley; the question asks for a speed or a work.
**Method.** Either treat each body separately with the tension, or treat the system as one body when the
rope and pulley are ideal (then the internal tensions cancel and only external forces appear).
**Solution steps.** (1) Write the system equation: `T` cancels; (2) solve for the common acceleration
`a = (m₂ - μ_k m₁)g/(m₁+m₂)`; (3) `v² = 2as`; (4) `v = sqrt(2(m₂ - μ_k m₁)g l/(m₁+m₂))`.
**Verification.** If `μ_k = 0` the result reduces to the Atwood expression; if `m₂ = μ_k m₁` the system
does not accelerate (`v = 0`).
**Common mistakes.** Treating the two bodies as one without justifying the cancellation of the tension;
forgetting that the two bodies have the *same* speed but not the same acceleration when a rope is
inextensible (they do have the same acceleration here); mixing the tensions on the two sides when the
pulley has inertia or friction.
**Exam link.** Chapter-7 Problems 8 and 3 (official answer
`v = sqrt(2(m₂ - μ_k m₁)g l/(m₁+m₂))`); June-2025 Q11 (spring between two blocks, official answer D,
3 m/s).

**Worked example (June-2025 Q11).** `m_A = 2.00 kg`, `m_B = 6.00 kg`, `v_B = 1.00 m/s`: the spring does
the same work on both blocks and it ends up as kinetic energy, so `½m_A v_A² + ½m_B v_B²` is fixed; the
velocity ratio follows from the equal-and-opposite impulses (or from `m_A v_A = m_B v_B`):
`v_A = (6.00/2.00)·1.00 = 3.00 m/s` ⇒ option **D** ✓ official answer.

### 5.6 Power: instantaneous and average

**Recognition.** "What is the power delivered by …?" or "which graph shows P(t)?"
**Method.** Instantaneous: `P = F·v`. Average: `P_avg = W/Δt` with `W = ΔK`.
**Solution steps (average power of friction).** (1) `W_fric = ΔK`; (2) the time from the kinematics;
(3) divide.
**Verification.** The sign of the power of a dissipative force is negative; `P(t)` for a constant force
from rest is linear (`P = Fat`), which is exactly the official answer to Chapter-7 Problem 1 (A).
**Common mistakes.** `P = W` instead of `W/Δt`; using the final speed instead of the average speed in
`P = Fv`; forgetting the minus sign for friction; confusing watts with joules.
**Exam link.** Chapter-7 Problem 1 (A) and Problem 6 (`P = -157 W`); the pull-up and deadlift slides;
June-2025 Q14 (1.5 kW heater ⇒ 9.1 min).

**Worked example (Chapter-7 Problem 6).** `m = 20.0 kg`, `v₀ = 8.00 m/s`, `μ_k = 0.200`, `g = 9.82`:
`W_fric = -½m v₀² = -½·20.0·64.0 = -640 J`; the stopping time is `t = v₀/(μ_k g) = 8.00/1.964 = 4.07 s`;
`P_avg = -640/4.07 = -157 W` ✓ official answer (the same for g = 9.81 and 9.82).

### 5.7 Energy combined with projectile motion (the shot put)

**Recognition.** "A ball is launched at angle θ and lands a distance L away and h below the launch point.
Find the launch speed and the work done by the thrower."
**Method.** Projectile kinematics to get `v`, then the energy budget `W = ½mv² + mgh`.
**Solution steps.** (1) `t = L/(v cosθ)`; (2) `0 = h + L tanθ - ½gt²`; (3) `v = sqrt(gL²/(2cos²θ(tanθ·L+h)))`;
(4) `W = ΔK + ΔU = ½mv² + mgh`.
**Verification.** `W` must be larger than `½mv²` because the ball is raised before it is released; check the
flat-launch limit `h = 0` gives `v² = gL²/(2cos²θ tanθ)`.
**Common mistakes.** Using `h = 0` because the ball "starts at ground level"; forgetting that the shot
putter also raises the ball, so the work includes `mgh`; solving the range with the wrong sign for `h`.
**Exam link.** Chapter-7 Problems 7a/7b (official answers `v = 13.3 m/s` and `W = 770 J`).

**Worked example (Chapter-7 Problem 7a/7b).** `m = 7.0 kg`, `L = 20 m`, `h = 2.2 m`, `θ = 43°`, `g = 9.81`:
`v² = 9.81·400/(2·0.5356·(0.9325·20 + 2.2)) = 175.7` ⇒ `v = 13.3 m/s` ✓ official answer;
`W = ½·7.0·175.7 + 7.0·9.81·2.2 = 615 + 151 = 766 J ≈ 770 J` ✓ official answer.

### 5.8 Scaling and comparison questions ("who gets more?")

**Recognition.** "Which of the two has the greater kinetic energy / the greater work / arrives first?"
These are MCQ items with no calculation required, and they carry a large share of the marks.
**Method.** Compare the *work* delivered to each body: `W = F s` for the same force over the same distance;
for speeds use `W = ΔK`; for accelerations use `a = F/m`.
**Solution steps.** (1) Identify what is identical for the two bodies (force, distance, time, starting
speed); (2) write the comparison as an equation, not a feeling; (3) check the limiting cases.
**Verification.** The comparison must not depend on the numbers given; if it does, re-read the question.
**Common mistakes.** Assuming the heavier body always gets more energy (it gets more *kinetic* energy at the
same speed, but the *same* work if the same force acts over the same distance); confusing "arrives first"
with "has more energy".
**Exam link.** The Vevox ice-boat item (answer D, "same kinetic energy", but only 48.96 % chose it — the
most-missed item of the lecture); the elevator/cable item (60.71 %); May-2019 Q10.

**Worked example (Vevox ice boats).** Two boats of mass `m` and `2m` receive the same constant wind force
`F` and cross the finish line after the same distance `s`, both starting from rest: `W_wind = F s` is the
same for both, so `ΔK` is the same and, since both started from rest, `K` is the same ⇒ option **D**
("they have the same kinetic energy"), even though the heavy boat is slower (`a₂ = ½a₁`).

## 6. Common misconceptions and traps

1. **"Work = force × distance."** Wrong whenever the force is not parallel to the displacement. *Correct:*
   `W = F s cosφ`; a perpendicular force does zero work (pushing a wall).
2. **"Friction does no work because it is an internal force."** Wrong in the frame of the block. *Correct:*
   friction does negative work on the block and positive work on the surface; the block's mechanical energy
   is converted into internal energy, not destroyed.
3. **"Gravity's work depends on the path."** Wrong. *Correct:* `W_grav = -mg(y₂-y₁)` depends only on the
   height difference — gravity is conservative, friction is not.
4. **"A body that goes down a hill has negative work done by gravity."** Wrong. *Correct:* gravity does
   **positive** work when the body descends (Chapter-7 Problem 4a: `+589.2 J`, hence `W_fric = -401.7 J`).
5. **"The work–energy theorem is about conservative forces."** Wrong. *Correct:* the **total** work of all
   forces equals `ΔK`; friction is included as a negative contribution.
6. **"The heavier body receives more work when the same force acts on it."** Wrong in the work sense.
   *Correct:* the same force over the same distance does the same work on both; the heavier body then has
   the smaller acceleration (the Vevox ice-boat item).
7. **"The spring does work `kx²`."** Wrong. *Correct:* `W_spring = ½k(x₁² - x₂²)`; the factor ½ and the
   difference of squares are both essential.
8. **"The compression of the spring is measured from the equilibrium position."** Wrong. *Correct:* `x` is
   measured from the point where the spring is unstretched; otherwise `½kx²` is the wrong energy.
9. **"Power is energy."** Wrong. *Correct:* `P = dW/dt`; 1 kW for 1 minute delivers 60 kJ.
10. **"The power delivered by a force is `F v`."** Almost. *Correct:* `P = F v cosθ`; a force perpendicular
    to the velocity delivers no instantaneous power.
11. **"The work done by the person lowering the block is positive."** Wrong sign. *Correct:* the cord
    tension is upward while the block descends, so `W = -(3/4)mgh` (Chapter-7 Problem 5b, answer D).
12. **"If the force is constant, the power is constant."** Wrong. *Correct:* from rest `v = at`, so
    `P = Fat` is linear in time (Chapter-7 Problem 1, official answer A).
13. **"Use 9.81 because that is the standard value."** Wrong for reproducing the course answers.
    *Correct:* Chapter-7 Problem 4a requires `g = 9.82 m/s²` (→ −401.7 J); always state the value used.
14. **"One force does work, so I can ignore the others."** Wrong. *Correct:* the work–energy theorem needs
    the sum of the works of **all** forces acting on the body you are asking about.
15. **"A body at constant speed has zero work done on it."** Wrong. *Correct:* constant speed means
    `ΔK = 0`, hence the **total** work is zero — the individual works cancel (Chapter-7 Problem 3).
## 7. Calculator specifications

All five calculators use `Phys.calculator(spec)` (contract in `project/docs/CONVENTIONS.md` §6) and are mounted in the `#calculators` section of `project/web/topics/work-and-energy/index.html`, one slot per calculator (`calc-slot-speed`, `calc-slot-spring`, `calc-slot-power`, `calc-slot-friction-power`, `calc-slot-gravity`).

**Harness requirement.** `project/tools/calc_harness.js` calls `spec.solve(values)` directly and sets the **first numeric field** to `-123456789`, expecting `{ error: "..." }`. Therefore the first field of every calculator below is a mass or a time (physically positive), and `solve()` re-checks every range explicitly — the `min`/`max` attributes are UI sugar only.

**Convention for all specs.** `g` is an input, never a constant. The course prints use `g = 9.82 m/s²` (Danish lecture decks, Chapter-7 exercise solutions, the reused notebook), `9.81 m/s²` (global default and Dec-2025 exam paper), and `9.8 m/s²` (the bike-tour example in the 25-March lecture). Defaults below state which one they use.

### 7.1 `work-energy-speed-after-displacement`

**Title.** Speed after a displacement on a rough horizontal surface.
**Governing equation.** $\tfrac12 m v_f^2 - \tfrac12 m v_0^2 = \left(F\cos\theta - \mu_k N\right)s$, with $N = m g - F\sin\theta$.
**Unknown solved for.** $v_f$ (m/s) after the displacement $s$.

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the block | kg | 5.00 | 0.01 | 0.001 – 1000 |
| `v0` | Initial speed | m/s | 0.00 | 0.1 | 0 – 500 |
| `F` | Applied force | N | 0.00 | 1 | 0 – 100000 |
| `theta` | Angle of F above horizontal | deg | 0 | 1 | −90 – 90 |
| `mu_k` | Kinetic friction coefficient | – | 0.000 | 0.01 | 0 – 10 |
| `s` | Displacement | m | 10.0 | 0.1 | 0.001 – 10000 |
| `g` | Gravity | m/s² | 9.81 | 0.01 | 0.1 – 100 |

**Solve algorithm.** (1) Validate; convert $\theta$ to radians. (2) $N = mg - F\sin\theta$. (3) $W_F = F\cos\theta\,s$; $W_{\text{fric}} = -\mu_k N s$; $W_{\text{grav}} = 0$ (horizontal track). (4) $\Delta K = W_F + W_{\text{fric}}$. (5) $\tfrac12 m v_f^2 = \tfrac12 m v_0^2 + \Delta K$. (6) $v_f = \sqrt{v_0^2 + 2\Delta K/m}$; if the bracket is negative the block stops early.

**Validation rules.** `m ≤ 0` → "Mass must be a positive number."; `s ≤ 0` → "Displacement must be positive."; `F < 0` → "Force magnitude cannot be negative."; `mu_k < 0` → "Friction coefficient cannot be negative."; `|theta| > 90` → "Angle must be between −90° and 90°."; `g ≤ 0` → "Gravity must be positive."; $N \le 0$ → "The upward component of F exceeds the weight — the block leaves the surface, so the friction model does not apply."; $v_f^2 < 0$ → "The block stops after 3.4 m; it does not reach the requested displacement." (report the stopping distance).

**Intermediate steps displayed.** $N$; $W_F$; $W_{\text{fric}}$; $W_{\text{tot}} = \Delta K$; $\tfrac12 m v_f^2$; $v_f$.
**Method.** The course's 7-step work–energy method (force diagram → coordinates → Newton 1/2 → displacement → $W_i$ per force → $\Sigma W$ → $\Delta K = W_{\text{tot}}$), executed with the energy route rather than the ODE route.
**Verification.** Dimensional: $[mg s] = \mathrm{kg\,m^2/s^2} = \mathrm{J}$ ✔. Limiting cases: $F=0,\mu_k=0 \Rightarrow v_f = v_0$; $F=0 \Rightarrow v_f=\sqrt{v_0^2-2\mu_k g s}$, identical to Newton's-law uniform deceleration; $\mu_k = 0 \Rightarrow v_f = \sqrt{v_0^2 + 2Fs\cos\theta/m}$, identical to the official Chapter-7 Problem 2(a) answer.
**Worked test case (official).** $m=5.00$ kg, $v_0=10.0$ m/s, $F=0$, $\theta=0°$, $\mu_k=0.350$, $s=9.50$ m, $g=9.82$ m/s² → $N=49.10$ N, $W_{\text{fric}}=-163.25$ J, $\Delta K=-163.25$ J, $\tfrac12 m v_f^2 = 86.75$ J, **$v_f = 5.89$ m/s** — reproduces Chapter 7 Problem 4(b) exactly. With $g=9.81$ the value is 5.895 m/s, which rounds to 5.90; the official 5.89 requires $g=9.82$.

### 7.2 `work-energy-spring-compression`

**Title.** Speed at the spring and maximum compression of a spring.
**Governing equation.** $\tfrac12 k d^2 + \mu_k m g\, d - \tfrac12 m v_{\text{spr}}^2 = 0$ (compression), and $v_{\text{spr}}^2 = v_0^2 - 2\mu_k g L$ (run-up).
**Unknown solved for.** $d$ (max compression, m); $v_{\text{spr}}$ (m/s) is an intermediate.

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the block | kg | 5.00 | 0.01 | 0.001 – 1000 |
| `v0` | Speed at release | m/s | 0.00 | 0.1 | 0 – 500 |
| `x0` | Initial spring compression (mode B) | m | 0.000 | 0.001 | 0 – 10 |
| `L` | Run-up distance with friction | m | 0.000 | 0.1 | 0 – 10000 |
| `k` | Spring constant | N/m | 1000 | 10 | 0.001 – 1000000 |
| `mu_k` | Kinetic friction coefficient | – | 0.000 | 0.01 | 0 – 10 |
| `g` | Gravity | m/s² | 9.81 | 0.01 | 0.1 – 100 |

**Modes.** Mode A (`x0 = 0`): the block arrives with speed `v0` and compresses the spring. Mode B (`x0 > 0`, `v0 = 0`): the block starts at rest in contact with a spring already compressed by `x0`; then $v_{\text{spr}}^2 = (k/m)x_0^2 - 2\mu_k g L$.

**Solve algorithm.** (1) Validate; `x0 > 0` and `v0 > 0` together → error "Choose either an arrival speed or an initial compression, not both." (2) Mode A: $v_{\text{spr}}^2 = v_0^2 - 2\mu_k g L$; if $<0$ → "The block stops after 1.4 m and never reaches the spring." Mode B: $v_{\text{spr}}^2 = (k/m)x_0^2 - 2\mu_k g L$. (3) Solve the quadratic for $d$: $d = \dfrac{-\mu_k m g + \sqrt{(\mu_k m g)^2 + 2 k m v_{\text{spr}}^2}}{2k}$; show the discarded negative root. (4) Report $W_{\text{spring}} = -\tfrac12 k d^2$ and the check $\sum W = \Delta K$.

**Validation rules.** `m ≤ 0`, `k ≤ 0`, `g ≤ 0`, `mu_k < 0`, `L < 0` → specific messages; $v_{\text{spr}}^2 < 0$ → the "stops before the spring" error above; `x0` and `v0` both non-zero → the mode error above.
**Intermediate steps displayed.** $N=mg$; $W_{\text{fric,run-up}}$; $v_{\text{spr}}$; quadratic coefficients $a=\tfrac12 k$, $b=\mu_k m g$, $c=-\tfrac12 m v_{\text{spr}}^2$; both roots with the physical one marked; $W_{\text{spring}}$; energy check $\sum W = \Delta K$.
**Method.** Work–energy theorem with the spring force treated as a conservative force; the quadratic appears because the spring work is quadratic in $d$.
**Verification.** Dimensional: $[kd^2] = \mathrm{N\,m^2} = \mathrm{J}$ ✔. Limiting: $\mu_k = 0 \Rightarrow d = v_{\text{spr}}\sqrt{m/k}$ (closed form); $k\to\infty \Rightarrow d\to0$; $d\to0$ as $v_{\text{spr}}\to0$.
**Worked test cases (official).** (i) $m=5.00$ kg, $v_0=10.0$ m/s, $L=9.50$ m, $k=1000$ N/m, $\mu_k=0.350$, $g=9.82$ → $v_{\text{spr}}=5.89$ m/s, $d=0.3997$ m ≈ **0.400 m** = official Chapter-7 Problem 4(c). (ii) $m=0.075$ kg, $x_0=0.0435$ m, $k=1460$ N/m, no friction → $v_{\text{spr}}=6.07$ m/s ≈ **6.1 m/s** = official answer A of the 25-March lecture quiz (87.06 % of the class chose A).

### 7.3 `power-constant-force`

**Title.** Power of a constant force on a body moving at constant speed.
**Governing equation.** $P = \dfrac{dW}{dt} = \vec F \cdot \vec v = F v\cos\theta$.
**Unknown solved for.** $P$ (W).

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the body (for the start-from-rest case) | kg | 70.0 | 0.1 | 0.001 – 1000 |
| `F` | Force magnitude | N | 100 | 1 | 0 – 100000 |
| `v` | Speed | m/s | 5.00 | 0.1 | 0 – 10000 |
| `theta` | Angle between F and v | deg | 0 | 1 | −180 – 180 |
| `t` | Duration at constant F and v | s | 1.00 | 0.1 | 0.001 – 1000000 |

**Solve algorithm.** (1) Validate. (2) $P = F v\cos\theta$. (3) $W = P t$. (4) If `v = 0`: report $P = 0$ with the warning "A force on a body at rest delivers no power — power is a rate, not a force."; also give the time to reach speed `v` under constant force from rest, $t^\ast = m v/F$ (or "the body never reaches that speed" if $F = 0$).
**Validation rules.** `m ≤ 0` → "Mass must be a positive number."; `F < 0` → "Force magnitude cannot be negative."; `v < 0` → "Speed cannot be negative."; `t ≤ 0` → "Duration must be positive."; `|theta| > 180` → "Angle must be between −180° and 180°."; `F = 0` → warning "Zero force delivers zero power."
**Intermediate steps displayed.** $\cos\theta$; $P$; $W = Pt$; the $v = 0$ warning; $t^\ast$ when applicable.
**Method.** $P = dW/dt$ with $dW = \vec F\cdot d\vec r$, then $\vec v = d\vec r/dt$.
**Verification.** Dimensional: $[\mathrm{N\,m/s}] = \mathrm{kg\,m^2/s^3} = \mathrm{W}$ ✔; $1\ \mathrm{W} = 1\ \mathrm{J/s}$ ✔. Limiting: $\theta = 0 \Rightarrow P = Fv$; $\theta = 90° \Rightarrow P = 0$ (force perpendicular to motion); $\theta = 180° \Rightarrow P = -Fv$ (braking).
**Worked test case.** Flat-road cycling: $F = F_{\text{air}} = 8.2$ N (air resistance), $v = 4.4$ m/s, $\theta = 0°$ → **$P = 36$ W**, matching the flat-road value printed in the 25-March lecture deck. Raising the grade adds $mg\sin\theta$ to the force, so the same rider on a 50 % grade ($m = 75$ kg, $g = 9.8$, $\theta = 26.57°$) needs $P = (8.2 + 75\cdot9.8\cdot0.4472)\cdot4.4 = 1.48$ kW — the deck reports the qualitative jump from 36 W to a four-figure value, and students should be able to reproduce both.

### 7.4 `friction-deceleration-power`

**Title.** Average power delivered by kinetic friction while a block slides to rest.
**Governing equation.** $P_{\text{avg}} = \dfrac{W_{\text{fric}}}{\Delta t} = -\tfrac12 \mu_k m g v_0$.
**Unknown solved for.** $P_{\text{avg}}$ (W).

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the block | kg | 20.0 | 0.1 | 0.001 – 1000 |
| `v0` | Initial speed | m/s | 8.00 | 0.1 | 0 – 500 |
| `mu_k` | Kinetic friction coefficient | – | 0.200 | 0.01 | 0 – 10 |
| `g` | Gravity | m/s² | 9.82 | 0.01 | 0.1 – 100 |

**Solve algorithm.** (1) Validate. (2) $N = mg$; $f_k = \mu_k N$; $a = -\mu_k g$ (constant). (3) $\Delta t = v_0/(\mu_k g)$. (4) $W_{\text{fric}} = -\tfrac12 m v_0^2$ (from $\Delta K$). (5) $P_{\text{avg}} = W_{\text{fric}}/\Delta t$. (6) Also report the stopping distance $s = v_0^2/(2\mu_k g)$ and the instantaneous power $P(t) = -\mu_k m g (v_0 - \mu_k g t)$, which is linear in $t$ and reaches 0 exactly at $\Delta t$.
**Validation rules.** `m ≤ 0` → "Mass must be a positive number."; `v0 ≤ 0` → "Initial speed must be positive — the block must be moving."; `mu_k ≤ 0` → "Friction coefficient must be positive; with mu_k = 0 the block never stops."; `g ≤ 0` → "Gravity must be positive."
**Intermediate steps displayed.** $N$; $f_k$; $a$; $\Delta t$; $W_{\text{fric}}$; $P_{\text{avg}}$; $s$; $P(t)$.
**Method.** Work–energy for the work, Newton-2 for the stopping time, then $P_{\text{avg}} = W/\Delta t$ — exactly the route of the official Chapter-7 Problem 6 solution.
**Verification.** Dimensional: $[\mathrm{J/s}] = \mathrm{W}$ ✔. Limiting: $\mu_k \to 0 \Rightarrow P_{\text{avg}}\to 0$ and $\Delta t\to\infty$; $v_0 \to 0 \Rightarrow P_{\text{avg}}\to0$; and $P_{\text{avg}} = \tfrac12 P(0)$ because $P(t)$ is linear — a useful cross-check displayed in the steps.
**Worked test case (official).** $m=20.0$ kg, $v_0=8.00$ m/s, $\mu_k=0.200$, $g=9.82$ → $\Delta t = 4.074$ s, $W_{\text{fric}}=-640$ J, **$P_{\text{avg}} = -157.1$ W → −157 W** = official Chapter-7 Problem 6 answer (the same rounded value results with $g=9.81$).

### 7.5 `work-gravity-height-change`

**Title.** Work of gravity and the residual work done by everything else.
**Governing equation.** $W_{\text{grav}} = -m g (y_f - y_i)$; $\Delta K = \tfrac12 m (v_f^2 - v_i^2)$; $W_{\text{other}} = \Delta K - W_{\text{grav}}$.
**Unknown solved for.** $W_{\text{grav}}$ (J) and $W_{\text{other}}$ (J).

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the body | kg | 5.00 | 0.01 | 0.001 – 1000 |
| `yi` | Initial height | m | 12.0 | 0.1 | −10000 – 10000 |
| `yf` | Final height | m | 0.0 | 0.1 | −10000 – 10000 |
| `vi` | Initial speed | m/s | 5.00 | 0.1 | 0 – 500 |
| `vf` | Final speed | m/s | 10.0 | 0.1 | 0 – 500 |
| `g` | Gravity | m/s² | 9.82 | 0.01 | 0.1 – 100 |

**Sign convention.** $y$ is measured upward; $W_{\text{grav}} = -mg\,\Delta y$ is positive for a descent. This is stated on the calculator face.
**Solve algorithm.** (1) Validate. (2) $W_{\text{grav}} = -mg(y_f-y_i)$. (3) $\Delta K = \tfrac12 m(v_f^2-v_i^2)$. (4) $W_{\text{other}} = \Delta K - W_{\text{grav}}$ — the net work of friction, the string, the person, or whatever else acted. (5) If $W_{\text{other}}$ has the wrong sign for the intended physical situation (e.g. positive on a rough surface with no other energy source), show the warning "Positive residual work is impossible here: the only other force is friction, which does negative work."
**Validation rules.** `m ≤ 0`, `g ≤ 0` → "must be positive"; `vi < 0`, `vf < 0` → "Speed cannot be negative."
**Intermediate steps displayed.** $\Delta y$; $W_{\text{grav}}$; $\Delta K$; $W_{\text{other}}$; the energy balance check $\sum W = \Delta K$.
**Method.** Work–energy theorem; the point of the calculator is to separate the path-independent gravity term from the path-dependent remainder.
**Verification.** Dimensional: $[mg\,\Delta y] = \mathrm{J}$ ✔. Limiting: $y_f = y_i \Rightarrow W_{\text{grav}} = 0$; $v_f = v_i \Rightarrow W_{\text{other}} = -W_{\text{grav}}$ (energy converted entirely against gravity).
**Worked test case (official).** Chapter 7 Problem 4(a): $m = 5.00$ kg, $y_i = 12.0$ m, $y_f = 0.0$ m, $v_i = 5.00$ m/s, $v_f = 10.0$ m/s, $g = 9.82$ → $W_{\text{grav}} = +589.2$ J, $\Delta K = +187.5$ J, **$W_{\text{other}} = -401.7$ J** = official answer "W_friction = −401.7 J" (with $g=9.81$ the answer would be −401.1 J, so $g=9.82$ is required).

---

## 8. Simulation specifications

Three `Phys.canvasStage` simulations. Each canvas is a separate `<canvas>` inside a `.sim-canvas-wrap`, with `width:100%; height:auto;` and an explicit `height` attribute (360–420). Live numbers go in a `.sim-readout` panel below each canvas. Stage construction follows `project/docs/CONVENTIONS.md` §7: `Phys.canvasStage(canvasEl, {padding, xMin, xMax, yMin, yMax, xLabel, yLabel, equalScale, grid})`, then `stage.X()`, `stage.Y()`, `stage.drawGrid()`, `stage.theme()`, `stage.arrow()`, `stage.label()`. Animation uses `Phys.animate((dt, t) => {...}, () => {...})` with a fixed-timestep accumulator.

### 8.1 `constant-force-power-time`

**Purpose.** Make the Chapter-7 Problem 1 answer (official: **A**) self-evident: a constant force on a block starting from rest produces a power that grows **linearly** in time, because power depends on speed, not on force alone.
**Governing equations.** $a = F/m$ (constant); $v(t) = Ft/m$; $P(t) = Fv(t) = \dfrac{F^2}{m}\,t$; $W(t) = \tfrac12 \dfrac{F^2}{m} t^2$.
**Model assumptions.** Block on a *smooth* (frictionless) horizontal table, as stated in Problem 1; the force is constant in magnitude and direction; the block starts at rest at $t=0$; point mass, no drag, no rotation; the force acts for the whole displayed interval.
**Adjustable parameters.** `F` 0–100000 N (default 100); `m` 0.001–1000 kg (default 5.00); `t_max` 0.1–60 s (default 10.0); toggle `show_graph`.

**Canvas A — motion diagram.** World axes: $x$ (m) horizontal, $t$ (s) vertical is *not* used; instead the horizontal axis is $x$ (m) and the table is drawn as a hatched horizontal band at $y = 0$. Drawn: the block as a labelled rectangle at $x(t) = \tfrac12(F/m)t^2$; a constant-length red force arrow $\vec F$ anchored on the block; a blue velocity arrow $\vec v(t)$ whose length scales with $v$ (scale 1 px = 0.2 m/s, stated in the legend); a vertical dashed line tracking the block's current $x$; axis labels "x (m)" and "y (m)"; legend with the two arrow keys ("applied force F (constant length)", "velocity v(t) (scaled)"). The `.sim-readout` shows $t$, $x(t)$, $v(t)$, $P(t)$, $W(t)$.

**Canvas B — power graph.** World axes: $t$ (s) horizontal ($0 \to t_{\max}$), $P$ (W) vertical (0 → $F^2 t_{\max}/m$). Drawn: the analytic curve $P = (F^2/m)t$ as a solid 2 px line; the numerically integrated $P = Fv(t)$ from the animation state as a dashed overlay (must coincide); a faint horizontal guide at $P(t_{\max})$; axis labels "t (s)" and "P (W)"; a legend line with the analytic expression $P = \frac{F^2}{m}t$.

**What is graphed.** $P$ against $t$: a straight line through the origin, slope $F^2/m$.
**Analytic comparison shown.** The trapezoidal integral $\int_0^{t_{\max}} F v(t)\,dt$ (1000 samples) against the closed form $\tfrac12 (F^2/m) t_{\max}^2$; the panel prints the relative error (must be $<10^{-10}$ at 1000 samples because $v$ is exactly linear, and $<10^{-6}$ if the student replaces the analytic $v(t)$ with a numerically integrated one at $\Delta t = 10^{-3}$ s).
**Interpretation text (on-canvas).** "Power is the rate of doing work, $P = Fv$. The force is constant, so the *acceleration* is constant and the speed grows linearly; therefore the power grows linearly too. At $t = 0$ the block is at rest, so $P = 0$ even though the force is large. The correct graph in Chapter 7 Problem 1 is **A** (official answer file)."
**Illustrates.** Chapter 7 Problem 1 (official answer A); the 24-March English deck slide "Power definition"; the exam-prep lecture 13 revision list; the "energy is a shortcut because it ignores the details of the motion" argument from the Danish deck (this simulation is the "details" that the energy route skips).

### 8.2 `spring-launch-work-energy`

**Purpose.** Connect the area under the spring's $F$–$x$ graph to the kinetic energy gained, so that "spring energy $\tfrac12 kx^2$" becomes an area students can see and integrate.
**Governing equations.** $F_{\text{spring}} = -kx$; $W_{\text{spring}} = \int F\,dx = -\tfrac12 kx^2$; $\tfrac12 m v^2 = \tfrac12 k x_0^2$ (frictionless) $\Rightarrow v = x_0\sqrt{k/m}$; with friction $\tfrac12 m v^2 = \tfrac12 k x_0^2 - \mu_k m g L$; stored energy $E = \tfrac12 k x^2$.
**Model assumptions.** Ideal massless Hookean spring ($F=-kx$, valid over the displayed compression only), horizontal motion, no spring damping, rigid point-mass block, optional constant kinetic friction $\mu_k$, $x$ measured from the spring's equilibrium length.
**Adjustable parameters.** `m` 0.001–10 kg (default 0.075, the lecture-quiz value); `k` 1–1000000 N/m (default 1460); `x0` 0.001–1 m (default 0.0435); `mu_k` 0–10 (default 0); `L` 0–10000 m (default 0); `g` (default 9.81).

**Canvas A — the spring.** World axes: $x$ (m) horizontal from $-x_0$ to $+0.15$, $y$ (m) vertical. Drawn: the spring as a zigzag whose number of visible coils compresses with $x$; the block at the spring's tip; a red arrow for the spring force $kx$ (length ∝ $kx$) and a blue arrow for $v$; the undepressed equilibrium position marked with a dashed vertical line labelled "equilibrium"; the shaded area under the $F$–$x$ curve is *not* drawn here but referenced ("the area you see in the second graph is the energy"). Axis labels "x (m)" and "y (m)". Legend: "spring force kx", "velocity v". Readout: $x$, $kx$, $v$, $E_{\text{spring}}$, $E_{\text{kin}}$.

**Canvas B — force–displacement graph with area.** World axes: $x$ (m) horizontal, $F$ (N) vertical. Drawn: the straight line $F = kx$ from the origin to $(x_0, kx_0)$; the area under the line filled in a translucent accent colour and labelled "½kx² = 3.7 J"; markers at the current $x$; axis labels "x (m)" and "F (N)"; legend "F = kx (Hooke)".

**Canvas C — energy budget bars.** Two stacked bars, "spring PE" and "kinetic energy", with a third bar "lost to friction" when $\mu_k > 0$; the total bar length is constant (energy is conserved apart from friction). Labels in J.

**What is graphed.** $F(x)$ and the shaded area under it; the energy split as the spring releases.
**Analytic comparison shown.** $v$ from the energy route, $v = \sqrt{(k/m)(x_0^2-x^2)}$, against $v$ from numerically integrating $\ddot x = -(k/m)x$ with `scipy.integrate.solve_ivp` (RK45, `atol=rtol=1e-10`); the readout prints both and the relative difference (< $10^{-8}$). The conservation check $\tfrac12 m v^2 + \tfrac12 kx^2 = \text{const}$ is printed every frame to 9 significant figures.
**Interpretation text (on-canvas).** "The work done by the spring is the area under its force–displacement graph — a triangle of height $kx_0$ and width $x_0$, i.e. $\tfrac12 kx_0^2$. That area becomes kinetic energy. With the lecture's numbers ($x_0 = 4.35$ cm, $k = 1460$ N/m, $m = 0.075$ kg) the ball leaves the spring at 6.07 m/s ≈ **6.1 m/s**, official answer A — the answer 87.06 % of the class chose."
**Illustrates.** The 25-March lecture quiz item (official answer A); Chapter 7 Problem 4(c) (official $d = 0.400$ m) as the friction variant; the reused notebook's sympy spring section; the formula-booklet line $W_{\text{spring},AB} = -\tfrac12 k(x_B^2-x_A^2)$.

### 8.3 `rough-track-block`

**Purpose.** Run Chapter 7 Problem 4 end to end and show the *energy ledger* that the work–energy method really is.
**Governing equations.** $W_{\text{grav}} = mgh$; $W_{\text{fric}} = -\mu_k m g s$; $\Delta K = \sum W$; $\tfrac12 m v_3^2 = \tfrac12 m v_2^2 - \mu_k m g l$; $\tfrac12 k d^2 + \mu_k m g d = \tfrac12 m v_3^2$.
**Model assumptions.** Piecewise-straight track (flat ledge → straight slope → flat ledge → rough run → spring), motion constrained to the track, constant $\mu_k$, ideal spring, no rolling resistance, no air drag, $g = 9.82$ m/s² (the value used by the official Chapter-7 solutions).
**Adjustable parameters.** `m` 0.001–1000 kg (default 5.00); `h` 0–10000 m (default 12.0); `v1` 0–500 m/s (default 5.00); `v2` 0–500 m/s (default 10.0); `l` 0–10000 m (default 9.50); `mu_k` 0–10 (default 0.350); `k` 0.001–1000000 N/m (default 1000); `g` (default 9.82); toggles `show_fbd`, `show_ledger`.

**Canvas A — the track and the block.** World axes $x$ (m) and $y$ (m) with the profile drawn to scale (vertical exaggeration labelled "vertical scale ×3" if used). Drawn: the track polyline; the block at its current position; the spring drawn at the end of the rough run with a compression that grows to $d$; FBD arrows toggle: $mg$ (down), $N$ (up, only on horizontal parts), $f_k$ (opposite the motion, only where friction acts), $kx$ (only during compression); the three labelled stations "1", "2", "3" and the final position "4". Legend with the four arrow keys.
**Canvas B — energy ledger.** A stacked horizontal bar chart with segments "kinetic energy", "gravitational PE", "work done against friction (negative)", "energy stored in the spring", updating live; the total mechanical energy decreases exactly by the friction losses.
**Canvas C — speed along the track.** World axes: horizontal axis = distance along the track $s_{\text{track}}$ (m), vertical axis $v$ (m/s). Drawn: the analytic $v(s)$ profile (piecewise: constant on the ledge, $v = \sqrt{v_1^2+2g(h-\Delta y)}$ on the slope, linear decay $v^2 = v_2^2-2\mu_k g s$ on the rough run, $v = \sqrt{v_3^2 - 2\mu_k g d - (k/m)d^2}$ during compression) and the numerically integrated $v$ overlaid as dots; the station positions marked with vertical dashed lines.
**What is graphed.** Speed along the track and the live energy ledger; the spring's compression is directly visible.
**Analytic comparison shown.** The analytic $v_3 = \sqrt{v_2^2-2\mu_k g l}$ and $d$ against the values obtained by integrating the ODE $m\dot v = -mg\sin\alpha - \mu_k mg\cos\alpha - kx$ with RK45 (`atol=rtol=1e-10`); relative difference must be $<10^{-6}$. The panel prints the ledger values with the official answers for comparison: $W_{\text{grav}} = +589.2$ J, $W_{\text{fric,}\,1\to2} = -401.7$ J, $v_3 = 5.89$ m/s, $d = 0.400$ m, of which 79.9 J goes into the spring and 6.9 J into friction during the 0.400 m compression.
**Interpretation text (on-canvas).** "Gravity hands over 589.2 J during the 12.0 m descent; friction takes back 401.7 J on the way down and 163.3 J on the rough run; the spring finally keeps 79.9 J. Every number is a *work* number: the energy route replaces the equations of motion with one bookkeeping sentence — $\sum W = \Delta K$."
**Illustrates.** Chapter 7 Problem 4(a), (b), (c) with the official answers −401.7 J / 5.89 m/s / 0.400 m; Chapter 7 Problems 3 and 8 (the same ledger applied to two blocks and a pulley); the May-2019 exam questions 6 and 7, which are the Problem-5 scenario re-used.

## 9. Exercise index

All ids below are stable identifiers for the website and notebook to reference. "Official answer" means the
answer printed in the course answer/solution files; where no key exists the row says so explicitly.

### 9.1 Chapter 7 problem set (`Exercises and Solutions/Problems in chapter 7 Physics.pdf`)

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| `ch7-p1` | Block on a smooth table is pushed from rest by a constant force; which graph gives P(t)? | Power | `P = dW/dt = Fv`; `v = at` | P(t) = Fat, linear and increasing | **A** (official answer sheet: "Problem 1. A.") | `Exercises_and_Solutions_Problems_in_chapter_7_answers_Physics_pdf.txt` |
| `ch7-p2a` | Block pulled at angle θ on a smooth floor; speed after a horizontal distance L | Work, work–energy theorem | `W = F s cosθ`; `W_tot = ΔK` | `F cosθ·L = ½mv²` | `v = sqrt(2F cosθ L / m)` | answers file (Problem 2a) |
| `ch7-p2b` | Same block on a rough floor, coefficient μ_k | Friction and work | `N = mg − F sinθ`; `W_fric = −μ_k N L` | Sum the three works, solve for v | `v = sqrt(2(F(cosθ + μ_k sinθ) − μ_k m g)L / m)` | answers file (Problem 2b) |
| `ch7-p3a` | m₁ on a rough table, m₂ hanging, system moves at **constant speed** over d: work of tension and friction on m₁ | Work of a single force, signs | `T = m₂g`; `W = F s` | Constant speed ⇒ a = 0 ⇒ T = m₂g; friction force = T | `W_tension = +m₂ g d`; `W_friction = −m₂ g d` | answers file (Problem 3a) |
| `ch7-p3b` | Work of tension and gravity on the hanging block m₂ | Sign of work | `W = F s cosφ` | Tension points up while the block moves down ⇒ negative; gravity positive | `W_tension = −m₂ g d`; `W_gravity = +m₂ g d` (the answer sheet writes "W_friction" here — a typo for gravity) | answers file (Problem 3b) |
| `ch7-p4a` | Rough hilly terrain: work done by friction from surface 1 to surface 2 | Work–energy theorem with gravity | `W_tot = ΔK`; `W_grav = −mg(y₂−y₁)` | The block **descends** h = 12.0 m, so `W_grav = +mgh`; `W_fric = ΔK − W_grav` | `W_friction = −401.7 J` (requires g = 9.82 m/s²; 9.81 gives −401.1 J) | answers file (Problem 4a) + solutions file |
| `ch7-p4b` | Speed v₃ just before the block hits the spring, after l = 9.50 m of rough horizontal surface | Work–energy theorem | `½mv₃² = ½mv₂² − μ_k m g l` | Friction decelerates the block | `v₃ = 5.89 m/s` | answers file (Problem 4b) |
| `ch7-p4c` | Maximum compression d of the spring (k = 1000 N/m) | Energy balance with a spring | `½mv₃² = ½kd² + μ_k m g d` | Solve the quadratic, keep the positive root | `d = 0.400 m` | answers file (Problem 4c) |
| `ch7-p5a` | A person lowers a block of mass m at constant acceleration a = g/4: cord tension | Newton-2 inside a work problem | `mg − T = ma` | `T = mg − m(g/4)` | **F**, i.e. `T = (3/4)mg` | answers file (Problem 5a) + solutions file |
| `ch7-p5b` | Magnitude (signed) of the work the person does on the block from 1 to 2 | Work of a single force | `W = F s cosφ` | Person's force = T (up), displacement = h (down) ⇒ `W = −T h` | **D**, i.e. `W = −(3/4)mgh` | answers file (Problem 5b) + solutions file |
| `ch7-p5c` | Speed of the block in situation 2 | Kinematics + work | `v² = 2ad` | `v² = 2(g/4)h` | `v = sqrt(gh/2)` | answers file (Problem 5c) |
| `ch7-p6` | Average power delivered **by friction** to a 20.0 kg block moving at 8.00 m/s, μ_k = 0.200 | Average power | `P_avg = W/Δt`; `W = ΔK`; `v_avg = (v₀+v_f)/2` | `W = −½μ_k m g v₀²`, so `P_avg = −½μ_k m g v₀` | `P = −157 W` (identical for g = 9.81 and 9.82) | answers file (Problem 6a) + solutions file |
| `ch7-p7a` | Shot put: ball of mass 7.0 kg lands L = 20 m away from a release point h = 2.2 m above ground, θ = 43° | Projectile + energy | `x(t) = v cosθ t`; `y(t) = v sinθ t − ½gt²` | Eliminate t: `v² = gL²/(2cos²θ(tanθ·L + h))` | `v = 13.3 m/s` | answers file (Problem 7a) + solutions file |
| `ch7-p7b` | Work done on the ball by the shot putter | Work–energy theorem | `W = ΔK + ΔU` | `W = ½mv² + mgh` | `W = 770 J` | answers file (Problem 7b) + solutions file |
| `ch7-p8` | Block m₁ on a rough table + hanging m₂, released from rest: speed after distance l | Newton + work–energy | `a = (m₂ − μ_k m₁)g/(m₁+m₂)`; `v² = 2al` | Symbolic only; no numbers given | `v = sqrt(2(m₂ − μ_k m₁) g l / (m₁ + m₂))` | answers file (Problem 8a) |

### 9.2 Lecture-quiz items (Vevox, in the lecture decks)

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| `vevox-ab-three-boxes` | Three boxes A, B, C connected by ropes; signs of gravity's work after each has moved d | Sign of work | `W_grav = −mg(y₂−y₁)` | Compare the vertical displacement of each box | **C** ("zero on A, negative on B, positive on C"); 82.52 % of the class chose it | `allSlides_Lecture_8_Work_and_Energy_with_notes_Copy_pdf.txt` (Vevox ID 121-113-044) |
| `vevox-ab-iceboats` | Two ice boats of mass m and 2m, equal sails, same wind force: kinetic energy at the finish line | Work–energy theorem | `W = ΔK = F s` | Same force, same distance ⇒ same work ⇒ same ΔK ⇒ same K (both start from rest) | **D** ("same kinetic energy"), but only 48.96 % chose it — the single most-missed concept of the lecture | same deck, question 96 |
| `vevox-ab-two-boxes` | 6.00-kg box and 8.00-kg box coupled: compare the **total** work after each has moved 2.00 m | Work of tension vs gravity, work–energy | `W_T = ±T d`; `W_tot = ΔK` | On the frictionless table `W_tot(8 kg) = T d = 3.43 g·d` and `W_tot(6 kg) = m₆ g d − T d = 2.57 g·d` ⇒ the 8-kg box gets **more** | No key is printed in the deck; the physically correct choice is **A** ("større end"); the modal student answer was **B** (46.24 %) — see §12 | same deck, question 93 |
| `vevox-ab-spring` | Steel ball m = 0.075 kg released by a massless spring k = 1460 N/m compressed 4.35 cm | Spring work = ΔK | `½kx² = ½mv²` | `v = x sqrt(k/m)` | **A**, 6.1 m/s (87.06 %); the exact value is 6.07 m/s | same deck, question 85 |
| `vevox-2026-iceboats-who-first` | Two ice boats, same wind force: who crosses the finish line first? | Newton-2 | `a = F/m` | `a₂ = ½a₁` ⇒ the lighter boat arrives first | The deck ticks "Rød" (82 % vs 18 % "Blå"); the colour→mass mapping is not recoverable from the text extraction, so cite only the physics | `allSlides_10060_Arbejde_og_Energi_Lecture_8_2_efter_pdf.txt` (Vevox ID 128-421-644) |
| `vevox-2026-elevator` | Elevator lifted at constant speed by a steel cable: signs of the work between cable and elevator | Work, Newton's third law | `W = ∫F·dr`; `F_{12} = −F_{21}` | The cable does positive work on the elevator; the elevator does negative work on the cable | **Second option**, ticked in the deck, 60.71 % | same deck, question 28 |
| `vevox-2026-bow` | Bow modelled as a spring; speed of the arrow when it leaves the bow | Spring work = ΔK (energy shortcut) | `½kA² = ½mẋ²` | `ẋ = A sqrt(k/m)` — one equation instead of solving the ODE | No numbers in the deck; the slide's message is "energy is a shortcut because it ignores the details of the motion" | same deck, bow slides |
| `vevox-2026-vase` | A vase is dropped from height y₀: speed just before it hits the floor | Gravity work = ΔK | `W_g = mgy₀`; `v = sqrt(2gy₀)` | The five kinematic equations give the same result — a deliberate cross-check | No key printed; the slide walks through both routes | same deck |

### 9.3 Exam items that reuse or extend this topic

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| `exam-2019-q6` | Tension when a person lowers a box at constant acceleration a = g/4 | Newton-2 (Ch7 P5a verbatim) | `mg − T = ma` | Same as `ch7-p5a` | **F** (the May-2019 paper re-uses Chapter-7 Problem 5a word for word) | `Exams_201905_English_Exam_pdf.txt` |
| `exam-2019-q7` | "How much work W did the person do on the box during the move from 1 to 2?" | Work of a single force (Ch7 P5b verbatim) | `W = −T h` | Same as `ch7-p5b` | **D** | `Exams_201905_English_Exam_pdf.txt` |
| `exam-2019-q10` | Mass between two springs of different constants, released from x = A: velocity as a function of x | Spring work = ΔK | `½(k₁+k₂)x² = ½mv²` | `v(x) = sqrt((k₁+k₂)(A² − x²)/m)` | Multiple-choice; option F is `v = sqrt(2m(k₁+k₂)(A² − x²)/(k₁+k₂))` in the mangled layout — the correct algebra is the one written above | `Exams_201905_English_Exam_pdf.txt` |
| `exam-jun2025-q11` | Two blocks (2.00 kg and 6.00 kg) with a compressed spring between them, released from rest; speed of block A | Spring work = ΔK | `½kx² = ½m_A v_A² + ½m_B v_B²` | Same energy for both blocks ⇒ `v_A = (m_B/m_A) v_B = 3.00 m/s` | **D** (3 m/s) | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` |
| `exam-jun2025-q14` | A box is pushed from rest over a distance d in time t; how much work with another constant force over the same d in time 3t? | Kinematics → work | `d = ½at²`; `W = Fd` | `a ∝ 1/t²` ⇒ `F ∝ 1/t²` ⇒ `W₂ = W₁/9` | **B** (the pdftotext option list renders as "811 / 91 / 31 / W1 / 3W1 / 9W1 / 81W1"; B is the `W₁/9` option) | paper + `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt` |
| `exam-jun2025-q20` | Charged particle released at h/2 in a room of height h above a uniformly charged floor | Work of the electric field + gravity | `W_E = qE Δy`; `E = σ/(2ε₀)` | `F_E = qσ/(2ε₀)` vs `mg`; here `F_E` < `mg`, so the particle falls and `K = (mg − F_E)(h/2) = 0.26 J` | **A** ("hits the floor with K = 0.26 J") | `10060_..._202506_Exam_Copy_pdf.txt` + `10060_..._202506_Answers_pdf.txt` |
| `exam-dec2025-q8` | Cyclist (m = 70.0 kg) slows from 45.0 to 30.0 km/h while climbing 5.00 m in a tailwind, g = 9.82 | Work–energy theorem | `W_tot = ΔK`; `W_grav = −mgΔh` | `W_wind = ΔK − W_grav = −3038.2 + 3437 = +398.8 J` | **No answer key exists for this paper.** My own derivation gives **A** (+399 J); the option list is A) +399 J … H) −6.48 kJ | `10060_..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` |
| `train-2025-q6` | Ski jumper: thermal energy generated by air resistance and friction | Energy budget | `E_v = mgh − ½mv²` | `95.3·9.81·130 − ½·95.3·28.0² = 84.2 kJ` | **C** (84.2 kJ), confirmed in the solutions file | `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` + `..._10062_2025_solutions_pdf.txt` |
| `train-2025-q7` | Bungee jumper: identify the correct energy diagram | Potential + kinetic energy | `U = mgh`, `K = ½mv²` | Match the turning points of the curve | Solution given in the training solutions file | same training set |

### 9.4 Worked solution guides

**Basic — `ch7-p2b` (block pulled at an angle on a rough floor).**
1. FBD: `N + F sinθ − mg = 0` ⇒ `N = mg − F sinθ`. Validity check: `F sinθ < mg`, otherwise the block leaves the floor and the friction model is invalid.
2. Work by the pull: the displacement is horizontal (`L` along the floor), so the vertical component of `F` does no work and `W_F = F cosθ · L`.
3. Work by friction: `W_f = −μ_k N L = −μ_k (mg − F sinθ) L`.
4. Work by gravity and by the normal force: both are perpendicular to the displacement ⇒ 0.
5. Work–energy theorem: `½mv² = F cosθ L − μ_k(mg − F sinθ)L`, hence `v = sqrt(2(F(cosθ + μ_k sinθ) − μ_k m g)L/m)`, matching the official answer.
Validity: `F` and therefore `N` are constant along the path; μ_k is kinetic (not static); `L` is the horizontal distance.

**Standard — `ch7-p4a–c` (rough descent, rough horizontal run, spring).**
Given `m = 5.00 kg`, descent `h = 12.0 m`, `v₁ = 5.00 m/s`, `v₂ = 10.0 m/s`, `l = 9.50 m`, `k = 1000 N/m`, `μ_k = 0.350`, `g = 9.82 m/s²`.
1. (a) `W_grav = +mgh = +589.2 J` (the block goes **down** the hill: its speed rises from 5.00 to 10.0 m/s). `ΔK = ½·5.00·(10.0² − 5.00²) = 187.5 J`. `W_fric = ΔK − W_grav = 187.5 − 589.2 = −401.7 J` ✓ official.
2. (b) On the horizontal surface only friction does work: `½m(v₃² − v₂²) = −μ_k m g l` ⇒ `v₃² = 100 − 2·0.350·9.82·9.50 = 34.70` ⇒ `v₃ = 5.89 m/s` ✓ official.
3. (c) From the spring contact to the turning point: `½mv₃² = ½kd² + μ_k m g d` ⇒ `500 d² + 17.185 d − 86.75 = 0` ⇒ `d = (−17.185 + sqrt(295.3 + 173500))/1000 = 0.4003 m` ⇒ `d = 0.400 m` ✓ official (the second root is negative and must be discarded).
Trap: if the student assumes the block *climbs* 12.0 m, `W_fric` comes out as +776.7 J — physically impossible for friction.

**Hard — `ch7-p5a–c` (a person lowers a block at a = g/4).**
1. (a) Vertical Newton-2, downward positive: `mg − T = ma = m g/4` ⇒ `T = (3/4)mg` ⇒ option **F**.
2. (b) The person acts on the block through the cord, so the person's force is `T` upward, while the block moves `h` downward: `W_person = −T h = −(3/4)mgh` ⇒ option **D**.
3. (c) From rest, `v² = 2ad = 2(g/4)h = gh/2` ⇒ `v = sqrt(gh/2)`.
4. Consistency check (do this — it is what the examiner wants): `W_tot = W_grav + W_person = mgh − (3/4)mgh = (1/4)mgh`, and `ΔK = ½m v² = ½m·(gh/2) = (1/4)mgh` ✓.
Trap: the work done *by the person* is negative here; the +3/4 mgh answer has the wrong sign.

**Exam-style — `exam-dec2025-q8` (work of the wind on a cyclist).**
Given `m = 70.0 kg`, `v₁ = 45.0 km/h = 12.5 m/s`, `v₂ = 30.0 km/h = 8.333 m/s`, `Δh = 5.00 m`, `g = 9.82 m/s²`.
1. `ΔK = ½·70.0·(8.333² − 12.5²) = −3038.2 J` (the cyclist slows down, so ΔK is negative).
2. `W_grav = −mgΔh = −70.0·9.82·5.00 = −3437 J` (the cyclist climbs).
3. No other force does work in the model, so `W_wind + W_grav = ΔK` ⇒ `W_wind = −3038.2 + 3437 = +398.8 J ≈ +399 J` ⇒ option **A**.
Interpretation: the wind supplies the energy lost both to the climb (3437 J) and to the slowdown (3038 J), minus the 398 J that the kinetic energy lost; that is why the answer is far smaller than either loss.
Caveat: this paper has no answer key in the workspace; the +399 J value is my own derivation and reproduces option A exactly.

## 10. Notebook plan

**Target:** `/Users/ayushman/02-Resources/Physics/project/notebooks/Work and Energy/work-and-energy_main.ipynb`
(the directory `project/notebooks/Work and Energy/` exists and is currently empty). The nine mandatory
sections from `project/docs/CONVENTIONS.md` §8 must appear in order.

**Notebooks to reuse as the donors (do not start from scratch):**
- `/Users/ayushman/02-Resources/Physics/content/Work_and_Energy/Work and Energy.ipynb` — the filled course
  notebook (40 cells: 21 code, 7 plots). It already contains every numeric result quoted below.
- `/Users/ayushman/02-Resources/Physics/Unfilled Notebooks/Work and Energy.ipynb` — the blank student variant
  of the same notebook (same 662-line structure, same cell order); use it for the "try it yourself" copy.
- `/Users/ayushman/02-Resources/Physics/springContent/Work and Energy.ipynb` — a third variant to check for
  extra spring/pendulum material before writing new cells.

**Section-by-section plan (mapping to the existing cells):**

1. **Title + Introduction** (markdown) — what work, energy and power mean physically; the three governing
   equations of the chapter; learning objectives; links to the lecture decks (24 March 2026, DTU Energy;
   25 March 2026, Anders Henry Nielsen; Alexander Bagger's "Arbejde og Energi" deck) and to the Chapter-7
   problem set; link to `../../web/topics/work-and-energy/index.html`.
2. **Theory and mathematical background** (markdown) — `W = ∫F·dr`; constant force `W = F s cosφ`;
   gravity `W = −mg(y₂−y₁)`; spring `W = ½k(x₁²−x₂²)`; kinetic friction `W = −μ_k N s`; the
   work–energy theorem; `P = dW/dt = F·v` and `P_avg = W/Δt`; the validity conditions of each; the
   seven-step course method (FBD → coordinates → Newton 1/2 → displacement → W per force → ΣW → ΔK = W_tot).
3. **Imports and configuration** (code) — `matplotlib.use("Agg")` before `pyplot`; `numpy`, `sympy`,
   `scipy.integrate.trapezoid`, `scipy.integrate.solve_ivp`; constants `g = 9.82` (the value the course
   notebook already uses) and `g_ref = 9.81` for comparison.
4. **USER INPUTS** (code) — the delimited block from `CONVENTIONS.md` §8 with `m [kg]`, `g [m/s²]`,
   `L [m]`, `H [m]`, `F [N]`, `theta [rad]`, `mu_k [-]`, `k [N/m]`, `v0 [m/s]`, `dt [s]`.
5. **Calculations and solution** (code + markdown) — reuse the course notebook's symbolic and numeric
   machinery (see the helper list below); print every intermediate quantity; `assert` the physical results.
6. **Visualisations** (code) — reuse the 7 existing plots: the piecewise `F(x)` curve, the path with the
   work integral, the trapezoidal approximation, the convergence of the trapezoid rule, the spring
   oscillation `y(t)`, the inclined-plane FBD, and the spring-constant experiment.
7. **Interpretation** (markdown) — what the numbers mean; how the answer changes with `m`, `F`, `μ_k`;
   limiting cases (`μ_k → 0`, `k → ∞`, `F → 0`, `t → 0`).
8. **Additional experiments** (markdown + code) — vary `μ_k`, `k`, `θ`; add a rough incline; compare the
   trapezoid rule with the analytic integral; compare Newton's route with the energy route on the bow.
9. **Exercise applications** (markdown + code) — `ch7-p2b`, `ch7-p4a–c`, `ch7-p5a–c`, `ch7-p6`,
   `ch7-p7a–b`, `exam-jun2025-q14`, `exam-dec2025-q8`; each cell links back to §9 of this brief and names
   the matching calculator from §7.

**Reusable helper functions (lifted from the course notebook, cleaned up):**
- `work_dot(F_vec, dr)` — sympy `Matrix` dot product (course cell 2).
- `work_along_path(F_vec, r_of_t, t1, t2)` — `∫ F·(dr/dt) dt` with `sympy.integrate` (cells 11–15).
- `work_numeric(F_of_x, x_samples)` — `scipy.integrate.trapezoid` (cells 4–10).
- `kinetic_energy(m, v)`, `work_of_gravity(m, g, y1, y2)`, `work_of_spring(k, x1, x2)`,
  `work_of_friction(mu_k, N, s)`, `speed_from_work(m, v0, W_tot)`.
- `trapz_convergence(f, a, b, n_list)` — the 10 → 10⁶ point study (cells 24–25).

**Self-check assertions (PASS/FAIL summary):**
- Trapezoid rule on `f(t) = 1 + 5t/3 − 2t²/3` over `[0,3]`: with 10⁶ points the course notebook prints
  `4.5000000000`; assert `abs(I − 4.5) < 1e-6` (the analytic value is `∫ = 9/2`).
- Sympy dot product with `m = 0.45 kg`, `H = 2.5 m`, `g = 9.82`: assert `abs(W + 11.05) < 1e-9` (course cell 2 prints `Work = -11.05 J`).
- Piecewise-linear `F(x)`: assert `abs(W − 36.00) < 1e-9` and cross-check against the hand-computed area
  `0.5·6·6 + 2·6 + 0.5·2·6 = 36 J`.
- Spring release (m = 0.45 kg, v = 5.0 m/s, k = 10.0 N/m): assert the positive root `d = 1.0607 m`.
- Hanging mass on a spring (m = 0.345 kg, k = 10.5 N/m, g = 9.82): assert the equilibrium point
  `−mg/k = −0.3226 m` and the lowest point `−2mg/k = −0.6453 m` (course cells 20–23).
- Push plus gravity: assert `v = sqrt(2FL − 2Hgm)/sqrt(m)` and that it reduces to `sqrt(2FL/m)` when `g = 0`.
- Drop onto a vertical spring: assert `v = sqrt(2gh)` before contact and `k = 2gm(d+h)/d²`; check that
  `h = d` gives `k = 4gm/d` and that `[k] = N/m`.
- Ch7 P4c model: recompute `d` from `500d² + 17.185d − 86.75 = 0` and assert
  `|½mv₃² − ½kd² − μ_k m g d| < 1e-9`; note in a comment that the rounded official value `d = 0.400 m`
  leaves a 0.13 J (0.15 %) residual, which is a legitimate rounding check and not an error.

## 11. Examination relevance

**Exam format (from the course overview and the papers themselves).** `project/docs/CURRICULUM.md` §4 and
`project/docs/exams/exam-analysis.md` §4 are the authorities: the papers are
multiple-choice questions answered in an online task module and judged as a whole, the **item count varies
from 14 to 26** across the eight graded sittings (15, 15, 19, 18, 14, 15, 26, 24), and **whole-course
coverage** is explicit. The older papers spell the scoring out: the 2017 papers say "The exam consists of 15
multiple choice questions that should be answered on CampusNet. All questions must be answered (if a
question is not answered it is assumed that the intended answer is 'Don't know'). **Wrong answers deduct in
the evaluation.** In some questions a single option is the answer, in other questions the correct answer is a
combination of several options." The Spring-2026 course
deck lists "02/06 — Alle — Del-eksamen (2 h, MC, 20 %)", i.e. a 2-hour MCQ paper worth 20 % of the grade,
covering the whole course. **The marking rule has changed**: the December-2025 paper states "The set
consists of 24 multiple-choice questions. **Wrong answers do not lower the assessment.** Some questions have
a single correct answer, and in others the correct reply is a combination of several answers. Partially
correct answers may contribute positively to the assessment." (No internet access allowed on that paper.)
The exam-training sets contain 20 MCQs each.

**Counting criterion (mine, stated so the numbers can be checked):** a question counts as a *direct hit*
for this topic if it cannot be answered without (a) the definition of work, (b) the work–energy theorem
or the energy budget, or (c) a power formula. Questions that merely use the word "energy" but belong to
collisions, thermodynamics or electromagnetism are counted separately and excluded. The counts below come
from my own scan of the extracted `.txt` files (a keyword scan for *work / kinetic energy / potential
energy / power / watt / kWh*, followed by reading the flagged blocks and the blocks I knew from the
chapter); they are **not** official statistics, and they refer to the papers listed below by name.

| paper (file) | questions in the paper | direct hits for this topic | which ones, and why |
|---|---|---|---|
| `Exams_201705_English_Exam_pdf.txt` (May 2017, 15 MCQ, Physics 1) | 15 | **1** | Q6: two masses released by a compressed spring — spring work must be converted into kinetic energy. Q7 (inelastic collision, KE) belongs to collisions; Q14 (gas work, area under the p–V curve) belongs to thermodynamics. |
| `Exams_201708_English_Exam_pdf.txt` (Aug 2017 retake) | 14 blocks | **0** | Q7 mentions kinetic energy only as options in a runner/swimmer momentum question. No question requires work, the work–energy theorem or power. |
| `Exams_201905_English_Exam_pdf.txt` (May 2019) | 19 blocks | **3** | Q6 and Q7 are Chapter-7 Problems 5a and 5b verbatim (official answers F and D); Q10 asks for `v(x)` of a mass between two springs, i.e. spring work = ΔK. Q18 (gas work) is thermodynamics. |
| `Exams_202005_English_Exam_pdf.txt` (May 2020) | 18 blocks | **0** | Only Q18 contains the word "work" (gas work → thermodynamics). Q13 (conveyor belt, max acceleration without slipping) and Q4 (pulley) are force problems. |
| `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` (23 May 2024, 14 MCQ, 10060, 2 h) | 14 | **0** | A full keyword scan returns **no** occurrence of work / kinetic energy / potential energy / power. The paper is kinematics, free-body diagrams and rotation. |
| `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` (2 June 2025) | 15 (answer key lists Q1–Q15) | **2** | Q11: a compressed spring between two blocks — the spring's work splits into the two kinetic energies (answer D, 3 m/s); Q14: the same distance covered in 3t ⇒ `W₂ = W₁/9` (official answer B). Q12 (fusion, kinetic-energy split) is a collisions question. |
| `10060_..._202506_Exam_Copy_pdf.txt` (June 2025, long paper) | 25 (answer key lists Q2–Q25) | **2** | Q14: boiling 2.3 kg of water with a 1.5 kW heater ⇒ `t = mcΔT/P = 546 s = 9.1 min` (official answer G) — a *power* question; Q20: charged particle released above a charged floor ⇒ work of the E-field and gravity, `K = 0.26 J` (official answer A). Q12 is collisions, Q16 is a p–V cycle. |
| `10060_..._202412_Exam_pdf.txt` (Dec 2024) | 26 blocks | **0** | Q7 (two people pulling a spring) and Q20 (charged block on a table) are force problems; Q14 (p–V work) and Q16 (cyclic engine) are thermodynamics; Q19/Q24 are electromagnetism. |
| `10060_..._20251222_pdf.txt` (Dec 2025, 24 MCQ) | 24 | **1** | Q8: cyclist in a tailwind — work of the wind (my derivation: +399 J, option A; **no official key exists for this paper**). Q10 (freezer, `P = 150 W`, COP) and Q14 (heat pump) are thermodynamics; Q19 is electric potential energy. |
| `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` (training set with solutions) | 20 | **2** | Q6 ski jumper, `E_v = mgh − ½mv² = 84.2 kJ` (official answer C); Q7 bungee-jump energy curve. Q14 is gas work. |

**Recurring question types (from the hits above).**
1. *Sign of the work* — which force does positive/negative work (Vevox: three boxes, elevator, cable/elevator pair).
2. *Work of a single force* — tension, friction, gravity, the person in Ch7 P3 and P5 (2019 Q6/Q7 repeat them).
3. *Work–energy theorem as a speed machine* — find v from a known force and a known displacement (Ch7 P2, P7a; June-2025 Q14).
4. *Energy budget with a spring* — spring energy converted into kinetic energy (Ch7 P4c; 2019 Q10; June-2025 Q11; the bungee question).
5. *Energy budget with friction and gravity* — `W_fric = ΔK − W_grav` (Ch7 P4a; ski jumper; the Dec-2025 cyclist).
6. *Power* — `P = Fv` for a constant force (Ch7 P1), average power from a work and a time (Ch7 P6), and a
   power-and-heat-budget question (June-2025 Q14).

**Traps that the papers deliberately set.**
- Forgetting that work is signed and that the *pair* of forces between two bodies does opposite work.
- Believing that the heavier object always gets more work, when the correct comparison is `W = ΔK` at a common speed (Vevox 6-kg/8-kg item; the ice-boat item).
- Using the wrong sign for gravity when the body descends (Ch7 P4a: −401.7 J, not +776.7 J).
- Assuming `P = Fv` with the angle neglected, or using `P = W` instead of `P = W/Δt` (Ch7 P6).
- Treating "the work done by the person" as positive when the person is actually being slowed (Ch7 P5b → D).

**What to revise first, in order.**
1. The work–energy theorem with one force per line and a sign table (Ch7 P2, P4, P5, P8).
2. Work of gravity, spring and friction, with their validity conditions (Ch7 P3, P4).
3. The power formulas and their two forms (`P = Fv` instantaneous, `P = W/Δt` average) (Ch7 P1, P6).
4. The one-line "energy shortcut" for the last question of a multi-part problem (bow/arrow, vase, ski jumper).
5. Only then: the peripheral energy topics (electrical, nuclear, radiation, internal) that appear as options.

**Explicitly not found:** no question in the May-2020 paper, the Summer-2024 paper or the December-2024
paper requires the mechanical work–energy theorem or a power formula, and the Summer-2024 paper contains no
occurrence of the relevant keywords at all. Do not tell students that this topic appears in every paper.

## 12. Uncertainties and open questions

1. **Lecture attribution and date are contradictory.** Three decks describe "lecture 8, work and energy":
   Alexander Bagger ("Arbejde og Energi", `allSlides/Lecture 8 - Work and Energy - with notes - Copy.pdf`,
   Vevox ID 121-113-044), Anders Henry Nielsen, Seniorforsker DTU Fysik ("Arbejde og kinetisk energi",
   dated 25 March 2026, Vevox ID 128-421-644 session is a third deck), and the DTU Energy team
   (Luise Theil Kuhn, Mayank Jain, Juan Maria Garcia Lastra) whose English deck "Work, Energy, and Power"
   is dated **24 March 2026** and is labelled course **10063** Physics (PF), not 10060. The Bagger deck
   gives only "Uge 8" (week 8) with no date; the Nielsen deck's own course plan says
   "Lektion 8: Arbejde Og Energi (25/3, Kap. 7)", while the F2026 course overview deck schedules
   **26/03** for chapter 7 and **09/04** for chapter 8. **Action:** ask the course coordinator which
   sitting the website should reflect, and label the brief "Lecture 8, spring 2026" until then.
2. **Which `g` to use.** The course materials are inconsistent: the Danish lecture deck uses g = 9.8 m/s²,
   the course notebook uses 9.82, the exam-training paper states 9.81, and the Chapter-7 answers require
   **9.82** (Ch7 P4a = −401.7 J; 9.81 would give −401.1 J). **Action:** state g = 9.82 m/s² in the
   worked examples that mirror Chapter 7, g = 9.81 m/s² where the exam paper states it, and always print
   which value was used.
3. **The 320 W figure in the bike example.** In the 25 March 2026 deck the cycle example gives
   `P = (F_air + mg sinθ)v` and the printed value 320 W corresponds to a **5°** gradient
   (`75·9.8·sin 5°·4.4 = 318 W`); the adjacent bullet in the extracted text reads "På en 50 stigning" with
   `sin 50°`, which would give ≈ 2.5 kW. The extracted text merges the two slides. **Action:** reproduce
   only the flat-road value (36 W) and the 5° value (320 W) and label the gradient explicitly; do not
   quote a "50 % gradient" number until the slide is checked in the original PDF.
4. **`pdftotext` fraction mangling.** Chapter-7 Problems 5a/5b and the June-2025 Q14 option list are
   printed as stacked fractions and are mangled in the text extraction (e.g. "811 / 91 / 31 / W1 / 3W1 /
   9W1 / 81W1"). The option *letters* and the official keys (F, D, B) are reliable; the option *values*
   were reconstructed from physics and cross-checked against those keys (T = 3mg/4, W = −3mgh/4,
   W₂ = W₁/9). **Action:** when the website lists the options, re-check them against the rendered PDF page
   before publishing; never rely on the extracted text alone.
5. **Two different June-2025 papers.** `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt` (Q2=A …
   Q15=H, with **Q14 = B**) belongs to the 15-question paper `..._20250602 - Copy.pdf`, whereas
   `10060_..._202506_Answers_pdf.txt` (Q14 = **G**, Q20 = **A**) belongs to the 25-question paper
   `..._202506 - Exam - Copy.pdf`. The two keys must not be merged. The 20250602 paper also has a missing
   Q8 header in the text extraction.
6. **No answer key for the December-2025 paper.** `10060_..._20251222_pdf.txt` has no companion answers
   file. The +399 J result for Q8 is my own derivation; it matches option A exactly, but it is not
   officially confirmed.
7. **Vevox item without a printed key.** The "6.00-kg and 8.00-kg boxes" item (Alexander Bagger deck,
   question 93) has no tick in the extracted text. My analysis gives A ("greater than") for a frictionless
   table, but the modal student answer was B (46.24 %). **Action:** verify the intended answer — and the
   presence of friction on the table — from the rendered slide before publishing it.
8. **Colour-to-mass mapping in the 2026 ice-boat question.** The deck ticks "Rød" (82 %) but the colours
   are lost in the text extraction, so the claim "the lighter boat wins" cannot be tied to the tick from
   text alone. It follows from `a = F/m` and is safe to state as physics, but not as "the official answer".
9. **Colour/answer of the 2019 Q10 options.** The extracted option list is mangled; the correct algebra
   `v(x) = sqrt((k₁+k₂)(A² − x²)/m)` was derived independently, but which letter carries it should be
   re-checked against the rendered page.
10. **Chapter-to-textbook mapping.** The Danish decks name *University Physics Vol. 1* while the exercise
    sheet is *Fundamentals of Physics* chapter 7 ("Chapter 7 - Problems"). Both are in the repository
    (`University_Physics_Volume_1.pdf`, `fundamentals-of-physics-textbook.pdf`). **Action:** state the
    mapping per chapter rather than claiming one book for the whole course.
