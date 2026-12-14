# Kinematics in One Dimension - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `kinematics-1d` |
| **Title** | Kinematics in One Dimension |
| **Notebook directory** | `Kinematics` (shared with `kinematics-2d`) |
| **Website directory** | `project/web/topics/kinematics-1d/` |
| **Priority** | HIGH |
| **Lectures** | Lecture 1 — *Kinematics 1D*, Spring 2026. Course-introduction deck `Lecture 1 - Copy.pdf` is dated **Tuesday 03/02-2026** and is presented by **Mayank Jain** (Professor at DTU Physics, Head of Section: Luminescence Physics and Technologies; simola@dtu.dk), with **Luise Theil Kuhn** (DTU Energy, luku@dtu.dk), **Juan Maria Garcia Lastra** (DTU Energy, jmgla@dtu.dk), TAs Martha, Drin and Olivia, and **Carsten Knudsen** as course administrator. Two F2026 decks carry the kinematics content itself: `10060_1D_kinematics_F2026_efter.pdf` and `10060_F2026_Lecture1_Kinematik_1D_prior_lecture - Copy.pdf`. The F2026 schedule table lists the kinematics block against **Kapitel 3 – Position, forskydning, hastighed og acceleration** with **19/02** as the date carrying that chapter. |
| **Textbook chapters** | **University Physics Vol. 1 (Young & Freedman)** — the F2026 kinematics deck states *"Lærebog: University Physics Vol. 1"* and the course plan lists *"Uge 1: Kinematik 1D (Kap. 3)"*. In Young & Freedman, **Chapter 3 is "Motion Along a Straight Line"** and Chapter 4 is "Motion in Two and Three Dimensions" — this matches the F2026 schedule table exactly (05/02 → Kap. 3 *Bevægelse i 1D*; 12/02 → Kap. 4 *Bevægelse i 2D & 3D*), and explains the name of the course exercise sheet `Problems_in_chapter_3_Physics.pdf`. Halliday/Resnick/Walker *Fundamentals of Physics* Ch. 3 covers the same material but is **not** the course's set text. |
| **Formula-booklet chapter** | Kinematics chapter of the course formula booklet (`Notebooks/FormulaBooklet.pdf`; the second booklet extract `Formula Booklets/Unknown-4.pdf` carries the same kinematics block) — motion in one dimension: displacement, average and instantaneous velocity, average and instantaneous acceleration, constant-acceleration kinematics, free fall, relative motion in 1D, and the area-under-the-v(t) interpretation. |
| **Block** | Mechanics (Block 1 of the spring semester: Kinematics 1D → Kinematics 2D → Experiments 1/2 → Experiments 2/2 → Forces 1/2 → Forces 2/2 → Equation of Motion → Work and Energy → Conservation of Energy → Impacts and Momentum → Rotation 1/2 → Rotation 2/2 → Sustainability theme) |
| **Prerequisites** | Basic algebra, scientific notation, trigonometry at a pre-calculus level, and the ability to graph and interpret a function. No calculus is required for the core of the topic; a chain rule and one definite integral are needed only for Problem 12b. SI unit handling and unit conversion (km/h ↔ m/s) are assumed. |
| **Leads to** | `kinematics-2d` (vectors, components, projectiles), `equations-of-motion` (Newton's second law turned into kinematic equations), `forces` (deriving the constant-acceleration equations from F = ma), `gravitation` (g as a field, free-fall as the special case a = −g), `harmonic-motion` (SHM as non-uniform 1D motion), `collisions` (1D impulse problems). |
| **Source files** | `project/extracted/text/Slides_Lecture_1_Copy_pdf.txt`; `project/extracted/text/allSlides_10060_1D_kinematics_F2026_efter_pdf.txt`; `project/extracted/text/allSlides_10060_F2026_Lecture1_Kinematik_1D_prior_lecture_Copy_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_3_Physics_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_3_solutions_Physics_pdf.txt`; `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt`; `project/extracted/text/Formula_Booklets_Unknown_4_pdf.txt`; `project/extracted/notebooks/content_Kinematics_1d_Kinematics1D_notebook_ipynb.txt`; `project/extracted/notebooks/content_Kinematics_1d_Numpy_notebook_ipynb.txt`; `project/extracted/notebooks/Unfilled_Notebooks_Kinematics1D_notebook_ipynb.txt`; `project/docs/CURRICULUM.md`; `project/docs/CONVENTIONS.md`. |

---

## 1. Topic identity and scope

**What it is.** Kinematics in one dimension (1D kinematics) is the description of *where* a body is and *how fast* it is moving along a single straight line, without asking what causes the motion. The course treats it as Chapter 3 of Halliday's *Fundamentals of Physics* ("Motion in One Dimension"), and the whole exercise set for the topic is drawn from `Exercises and Solutions/Problems_in_chapter_3_Physics.pdf` (13 pages, 12 problems, with an official solutions PDF of the same length).

**Why it exists in the course.** The F2026 slide deck states the course aim in the block header for lecture 1: *"Løse problemer for objekter der bevæger sig"* — to solve problems for objects that move. Kinematics is the language in which every later mechanics topic is written. It supplies:

1. the *kinematic equations* that `forces` and `equations-of-motion` later *derive* from Newton's second law (in kinematics they are definitions/algebra; in dynamics they become consequences of `F = ma`);
2. the graph-reading skills (`v`–`t`, `x`–`t`, `a`–`t` diagrams and their areas) that recur in every exam question in the course;
3. the *free-fall* case `a = −g`, which is the bridge to `gravitation` and to the pendulum/oscillator topics.

**What the course's own lecture deck says.** The Danish F2026 kinematics deck is organised as: a course-structure table (date / chapter / lecture / experiment), a chapter-3 block head reading *"Kapitel 3 – Position, forskydning, hastighed og acceleration"* with the date **19/02**, and then the physics content, ending with the homework instruction *"Regn opgaverne 1-7"* (do exercises 1–7). It marks the *"Fri fald"* (free fall) section explicitly as *"iii. 'Frit fald' er et eksempel på 1D"* — free fall as a worked example of 1D motion — and closes with a live-worked *"Find g"* example, so the deck treats a measurable experiment on a falling object as part of the 1D topic, not as a separate one.

**Explicitly NOT covered here (scope boundary for the website agent):**

- **Two-dimensional motion**, vector decomposition, projectile motion, relative motion in 2D, circular motion → belong to `kinematics-2d`. The 1D relative-motion result (`v_{AB} = v_A − v_B`, all along one line) is used here only as a scalar subtraction and is flagged "(Bridge)".
- **Forces and their causes** (gravity as a force, Newton's laws, friction, tension, drag) → `forces`, `gravitation`. This topic *assumes* `a` is given or constant; it does not compute `a` from `F`.
- **Energy and momentum** → `work-and-energy`, `energy-conservation`, `collisions`. Problem 10 in the exercise set uses an *energy* argument ("the ball does not lose energy in the collision"), which is a **Bridge** — it is quoted here because it is the official solution's method, but the energy topic is not developed.
- **Oscillations** → `harmonic-motion`.
- **Vector/rotational** quantities: angle, angular velocity, moment of inertia → `rotation`.
- **Uncertainty quantification** → `uncertainties`. The kinematics topics assume exact given values; the one place where precision matters (comparing km/h figures with m/s²) is handled numerically in Problem 4–6.
- **Numerical integration of arbitrary $a(t)$** as a course topic: only the chain-rule integral of Problem 12b appears, and it is treated as a bridge to `equations-of-motion`.

---

## 2. Concepts

*(concepts in dependency order; each uses only earlier ones)*

### 2.1 Position, displacement and distance (1D)

- **Principle.** A point body in 1D motion is fully located by one number, its **position** $x$ along a chosen axis. The **displacement** $\Delta x = x(t_2) - x(t_1)$ is a *signed* change of position; the **distance** is the path length $|x_2 - x_1|$ and is never negative. Displacement is not distance: an object that goes out and comes back has $\Delta x = 0$ but a nonzero distance.
- **Governing equations.**
  $$\Delta x = x_2 - x_1 \qquad [\text{MATHEMATICAL IDENTITY}]$$
  $$d = |\Delta x| \qquad [\text{MATHEMATICAL IDENTITY}]$$
- **Definitions.**

  | Symbol | Meaning | SI unit | SI dimension |
  |---|---|---|---|
  | $x$ | position of the body along the axis | m | $\mathsf{L}$ |
  | $\Delta x$ | displacement (signed change of position) | m | $\mathsf{L}$ |
  | $d$ | distance travelled (path length) | m | $\mathsf{L}$ |
  | $x_1,x_2$ | positions at the start and end of the interval | m | $\mathsf{L}$ |

- **Assumptions and validity.** Holds by definition for any 1D motion, with no assumption about the time dependence of $x$. It becomes useless for extended objects or for motion in more than one dimension, where position is a vector and displacement is a vector difference.
- **Common misconception.** "Displacement equals distance travelled." It does not; they agree only for motion in one direction with no reversal.
- **Exam note.** The course's Problem 1d uses exactly this distinction: the wolf's *distance from the starting point* is the **net** displacement (signed area of the $v$–$t$ curve), not the total path length. The official solution says: *"the distance from the starting point is determined by integrating the v–t curve, i.e., summing the area between the curve and the x-axis. An area below the x-axis is subtracted from the total area… the largest positive area … can be found at point E"* (Answer B).

### 2.2 Average velocity

- **Principle.** Average velocity is displacement per elapsed time. It is a *single number* that characterises a whole interval and is exactly the slope of the chord of the $x$–$t$ graph between two points.
- **Governing equations.**
  $$v_{\text{av}} = \frac{\Delta x}{\Delta t} = \frac{x_2 - x_1}{t_2 - t_1} \qquad [\text{DEFINITION / DERIVED FORMULA UNDER ASSUMPTIONS}]$$
- **Definitions.**

  | Symbol | Meaning | SI unit | SI dimension |
  |---|---|---|---|
  | $v_{\text{av}}$ | average velocity over the interval | m/s | $\mathsf{L}\mathsf{T}^{-1}$ |
  | $\Delta t$ | elapsed time, $t_2 - t_1$ | s | $\mathsf{T}$ |

- **Assumptions and validity.** Valid for any 1D motion over any interval. It equals the *average speed* only when the motion is unidirectional.
- **Common misconception.** "Average velocity is the midpoint of the initial and final velocities." That is true **only** for constant acceleration; in general $v_{\text{av}} = \frac{1}{t_2-t_1}\int_{t_1}^{t_2} v\,dt$, which is the *time-average* of the velocity, not the average of the endpoints.
- **Exam note.** Problem 3 of the exercise set is built on reading slope and curvature off an $x$–$t$ graph; the official answer uses curvature (i.e. the sign of the second derivative), so students must be able to convert "slope" and "curvature" into "velocity" and "acceleration" on sight.

### 2.3 Instantaneous velocity and the derivative view

- **Principle.** Instantaneous velocity is the limit of the average velocity as the observation interval shrinks to zero. It is the slope of the $x$–$t$ tangent at that instant, and it exists only where $x(t)$ is differentiable. Its *sign* is the direction of motion, its *magnitude* is the speed.
- **Governing equations.**
  $$v(t) = \lim_{\Delta t \to 0} \frac{x(t+\Delta t) - x(t)}{\Delta t} = \frac{dx}{dt} \qquad [\text{DEFINITION}]$$
  $$v_{\text{av}} = \frac{1}{t_2-t_1}\int_{t_1}^{t_2} v(t)\,dt \qquad [\text{APPROXIMATION: exact only if } v \text{ is constant}]$$
- **Definitions.**

  | Symbol | Meaning | SI unit | SI dimension |
  |---|---|---|---|
  | $v(t)$ | instantaneous velocity at time $t$ | m/s | $\mathsf{L}\mathsf{T}^{-1}$ |
  | $v_{\text{av}}$ | time-average of $v$ over the interval | m/s | $\mathsf{L}\mathsf{T}^{-1}$ |

- **Assumptions and validity.** The derivative definition requires $x(t)$ differentiable at $t$ (a cusp, e.g. the bounce of the ball in Problem 10, has no well-defined $v$ at the instant of impact). The integral form is the *fundamental theorem of calculus*; the equality $v_{\text{av}} = \frac{v_1+v_2}{2}$ needs constant acceleration.
- **Common misconception.** "Instantaneous velocity is the value of the velocity graph at that time." The velocity graph *is* the derivative of the position graph; conflating $v$ with $\dot x$ is fine, but confusing $\dot x$ with $\dot v$ (acceleration) is the standard error.
- **Exam note.** Problem 2 asks which of three $v$–$t$ graphs fits a motion given by a sequence of *positions* at equal time intervals. The official solution: *"The velocity is increasing in the beginning, constant in the midsection, until the velocity eventually decreases. The answer is option A."* The required skill is finite-difference reasoning, not calculus.

### 2.4 Instantaneous acceleration

- **Principle.** Acceleration is the rate of change of velocity: the slope of the $v$–$t$ graph, the curvature of the $x$–$t$ graph. It is a **vector-like** signed quantity in 1D and can be positive while the object slows down.
- **Governing equations.**
  $$a(t) = \frac{dv}{dt} = \frac{d^2x}{dt^2} \qquad [\text{DEFINITION}]$$
  $$a_{\text{av}} = \frac{\Delta v}{\Delta t} \qquad [\text{DEFINITION}]$$
- **Definitions.**

  | Symbol | Meaning | SI unit | SI dimension |
  |---|---|---|---|
  | $a$ | instantaneous acceleration | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ |
  | $a_{\text{av}}$ | average acceleration over the interval | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ |

- **Assumptions and validity.** Defined for any motion where $v(t)$ is differentiable. $a = 0$ means *constant velocity*, not *constant speed* and not "not moving".
- **Common misconception.** "$a = 0$ means the object is at rest." No: $a = 0$ means $v$ is constant (possibly nonzero). The course tests exactly this in Problem 1b, where the official answer is the pair of points where the $v$–$t$ graph has zero **slope** (C and F) — not the points where $v = 0$ (A, E, H). And Problem 7 option F ("between $t = 4$ s and $t = 5$ s the particle is at rest") is **false** in the official solution precisely because the slope is zero while $v = +5$ m/s.
- **Exam note.** Problem 1 asks three separate graph-reading questions (where $v=0$, where $a=0$, where $a$ is constant). The official answers are B (A, E, H), C (C and F) and C (intervals D–E and G–H). This single problem is the archetype of "read the graph before you compute".

### 2.5 Motion with constant acceleration (the core kinematic equations)

- **Principle.** When $a$ is constant in time, the velocity is linear in time and the position is quadratic in time. Integrating the definitions yields a closed set of relations among $x$, $v$, $a$ and $t$ from which any one unknown can be solved. These are the equations the entire course is built on.
- **Governing equations.**
  $$v = v_0 + a\,t \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = \text{const}]$$
  $$x = x_0 + v_0 t + \tfrac{1}{2} a t^2 \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = \text{const}]$$
  $$v^2 = v_0^2 + 2a\,\Delta x \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = \text{const}]$$
  $$\Delta x = \tfrac{1}{2}(v_0 + v)\,t \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = \text{const}]$$
  $$x = x_0 + v t - \tfrac{1}{2} a t^2 \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = \text{const, } v \text{ measured at } t]$$
- **Definitions.**

  | Symbol | Meaning | SI unit | SI dimension |
  |---|---|---|---|
  | $x_0$ | position at the reference time $t=0$ | m | $\mathsf{L}$ |
  | $v_0$ | initial velocity at $t=0$ | m/s | $\mathsf{L}\mathsf{T}^{-1}$ |
  | $v$ | final velocity at time $t$ | m/s | $\mathsf{L}\mathsf{T}^{-1}$ |
  | $a$ | constant acceleration | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ |
  | $t$ | time elapsed since the reference instant | s | $\mathsf{T}$ |
  | $\Delta x$ | displacement $x - x_0$ | m | $\mathsf{L}$ |

- **Assumptions and validity.** All five require $a$ constant over the *entire* interval being used. The $t$-form must not be used with a velocity that is not at one of the two endpoints. The $v^2$ form contains no $t$ and is the right choice when time is not asked for. If $a$ varies, none of these hold and one must integrate (see §4.6).
- **Common misconception.** Using $x = x_0 + v_0 t + \tfrac12 a t^2$ with a *final* velocity in place of $v_0$. In the last equation the sign of the $\tfrac12 a t^2$ term flips because the reference velocity is the final one; students routinely use the wrong sign.
- **Exam note.** These are the equations behind every braking/closing-gap question in the exercise set (Problems 4, 5, 6) and behind the "car reaches the pedestrian" question of Problem 6, where the official solution rearranges to $L - x_R = v_0 t - \tfrac12 a t^2$ and solves the quadratic for $t = 0.895$ s.

### 2.6 Free fall: $a = -g$

- **Principle.** Near the Earth's surface, and only near it, all objects accelerate downwards at the same rate $g \approx 9.81$ m/s², independent of mass (this is the *equivalence principle* in its weak form and is empirically, not logically, a consequence of $F = ma$ with $F_g = mg$). With the vertical axis positive **up**, $a = -g$.
- **Governing equations.**
  $$a = -g \qquad [\text{APPROXIMATION (local field: constant g near the Earth's surface)}]$$
  $$v = v_0 - g\,t \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = -g]$$
  $$y = y_0 + v_0 t - \tfrac{1}{2} g\,t^2 \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = -g]$$
  $$v^2 = v_0^2 - 2g(y - y_0) \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = -g]$$
  $$t_{\text{fall}} = \sqrt{\frac{2h}{g}} \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = -g,\ v_0 = 0]$$
  $$v_{\text{hit}} = \sqrt{2gh} \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: } a = -g,\ v_0 = 0]$$
- **Definitions.**

  | Symbol | Meaning | SI unit | SI dimension |
  |---|---|---|---|
  | $g$ | magnitude of gravitational acceleration near Earth | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ |
  | $y$ | height above a chosen datum, positive up | m | $\mathsf{L}$ |
  | $y_0$ | release height | m | $\mathsf{L}$ |
  | $h$ | vertical distance fallen | m | $\mathsf{L}$ |

- **Assumptions and validity.** Requires: (i) $g$ constant over the fall — true only over a small height compared with Earth's radius ($h \ll R \approx 6.37\times10^6$ m; the relative variation of $g$ over 100 m is $\approx 3\times10^{-5}$); (ii) negligible air resistance; (iii) a uniform gravitational field, i.e. no significant tidal effects from Moon/Sun; (iv) the object is in the vacuum, so the mass-independence of the fall is exact.
- **Common misconception.** "Heavier objects fall faster." Air resistance is what makes a sheet of paper fall slower than a stone; in vacuum all masses fall with the same $g$. Conversely, "the acceleration is $g$ downwards, so the velocity is $g$" confuses acceleration with velocity — velocity is $gt$ only after release from rest.
- **Exam note.** The F2026 kinematics deck explicitly labels *"Frit fald"* as *"et eksempel på 1D"* and includes a live example *"Find g"*, i.e. the course wants students to be able to *extract* $g$ from a measured fall time: $h = \tfrac12 g t^2 \Rightarrow g = 2h/t^2$. Problem 11 of the exercise set is the same idea applied to the athlete's jump.

### 2.7 Relative motion in one dimension (Bridge)

- **Principle.** In 1D, all velocities are signed scalars along the same axis, so the velocity of one object *relative to* another is simply the algebraic difference of their velocities. This is the 1D special case of the vector subtraction that `kinematics-2d` develops.
- **Governing equations.**
  $$v_{AB} = v_A - v_B \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: common axis, Galilean frame}]$$
  $$a_{AB} = a_A - a_B \qquad [\text{DERIVED FORMULA UNDER ASSUMPTIONS: common axis, Galilean frame}]$$
- **Definitions.**

  | Symbol | Meaning | SI unit | SI dimension |
  |---|---|---|---|
  | $v_{AB}$ | velocity of A as measured in B's frame | m/s | $\mathsf{L}\mathsf{T}^{-1}$ |
  | $v_A, v_B$ | velocities of A and B in the lab frame | m/s | $\mathsf{L}\mathsf{T}^{-1}$ |

- **Assumptions and validity.** Valid only for inertial frames (Galilean relativity): no acceleration of the frame itself. Two objects in different directions in 2D cannot be handled this way — see `kinematics-2d`.
- **Common misconception.** "Closing speed is the sum of the two speeds." That is true only when the two objects move *towards each other* along the line; the sign must be chosen consistently (car 1 at $+\hat x$, car 2 at $-\hat x$, then the closing rate is $v_1 - (-v_2) = v_1 + v_2$ in magnitude, but the *relative* velocity $v_1 - v_2$ is the algebraic quantity to use).
- **Exam note.** Problems 4 and 5 (two cars driving towards each other) are exactly this: the official solution halves the problem by treating the symmetric case as "each car has $l = 50$ m to reduce its velocity to 0" and then doubling the residual gap, $L = 2(l - \Delta x)$ (Problem 5: $L = 61.4$ m; Problem 4: $L = 10.4$ m). This "symmetry + relative motion" trick is the fastest route in the exam.

---
## 3. Equation catalogue

Every equation the topic needs, including the rearrangements the exercise sheets actually ask for. "Derived in" refers to §4 of this brief.

| # | Symbol / equation | Physical meaning | SI unit | SI dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|
| E1 | $\Delta x = x_2 - x_1$ | signed displacement | m | $\mathsf{L}$ | any 1D motion | §2.1 |
| E2 | $d = |\Delta x|$ | distance (path length) | m | $\mathsf{L}$ | single straight-line leg | §2.1 |
| E3 | $v_{\text{av}} = \dfrac{\Delta x}{\Delta t} = \dfrac{x_2-x_1}{t_2-t_1}$ | average velocity (slope of the chord of $x(t)$) | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | any 1D motion | §2.2 |
| E4 | $v(t) = \lim_{\Delta t\to 0}\dfrac{x(t+\Delta t)-x(t)}{\Delta t} = \dfrac{dx}{dt}$ | instantaneous velocity (slope of the tangent) | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | $x(t)$ differentiable at $t$ | §2.3 |
| E5 | $v_{\text{av}} = \dfrac{1}{t_2-t_1}\displaystyle\int_{t_1}^{t_2} v(t)\,dt$ | time-average of the velocity | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | exact identity; $=(v_1+v_2)/2$ only if $a$ is constant | §2.3, §4.7 |
| E6 | $a_{\text{av}} = \dfrac{\Delta v}{\Delta t} = \dfrac{v_2-v_1}{t_2-t_1}$ | average acceleration | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ | any 1D motion | §2.4 |
| E7 | $a(t) = \dfrac{dv}{dt} = \dfrac{d^2x}{dt^2}$ | instantaneous acceleration (slope of $v(t)$, curvature of $x(t)$) | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ | $v(t)$ differentiable | §2.4 |
| E8 | $v = v_0 + a\,t$ | velocity after time $t$ | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | **$a$ constant** over the interval | §4.1 |
| E9 | $x = x_0 + v_0 t + \tfrac{1}{2} a t^2$ | position after time $t$ | m | $\mathsf{L}$ | **$a$ constant** over the interval | §4.2 |
| E10 | $x = x_0 + v\,t - \tfrac{1}{2} a t^2$ | position, with $v$ the velocity **at the end** of the interval | m | $\mathsf{L}$ | **$a$ constant** | §4.2 |
| E11 | $v^2 = v_0^2 + 2a\,\Delta x$ | velocity–displacement relation (no time) | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | **$a$ constant** | §4.3 |
| E12 | $\Delta x = \tfrac{1}{2}(v_0+v)\,t$ | displacement from the mean of the two speeds | m | $\mathsf{L}$ | **$a$ constant** | §4.4 |
| E13 | $\Delta x = \bar v\,t$ with $\bar v = \tfrac{v_0+v}{2}$ | same as E12, written as a mean-speed rule | m | $\mathsf{L}$ | **$a$ constant** | §4.4 |
| E14 | $\Delta x = \displaystyle\int_{t_1}^{t_2} v(t)\,dt$ | displacement = signed area under the $v$–$t$ curve | m | $\mathsf{L}$ | any $v(t)$ | §4.7 |
| E15 | $v(t) = v_0 + \displaystyle\int_{t_0}^{t} a(t')\,dt'$ | velocity = initial velocity + signed area under the $a$–$t$ curve | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | any $a(t)$ | §4.8 |
| E16 | $a = -g$ | free-fall acceleration, vertical axis positive **up** | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ | near Earth's surface, no drag | §2.6 |
| E17 | $y = y_0 + v_0 t - \tfrac{1}{2} g\,t^2$ | height of a freely falling body | m | $\mathsf{L}$ | $a=-g$ constant | §4.5 |
| E18 | $v^2 = v_0^2 - 2g(y-y_0)$ | vertical velocity–height relation | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | $a=-g$ constant | §4.5 |
| E19 | $t_{\text{fall}} = \sqrt{2h/g}$ | fall time from rest through a height $h$ | s | $\mathsf{T}$ | $a=-g$, $v_0=0$ | §4.5 |
| E20 | $v_{\text{hit}} = \sqrt{2gh}$ | impact speed after falling from rest through $h$ | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | $a=-g$, $v_0=0$ | §4.5 |
| E21 | $g = \dfrac{2h}{t^2}$ | **measured** $g$ from a timed free fall (the course's "Find $g$" example) | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ | $a=-g$, dropped from rest | §4.6 |
| E22 | $t_{\text{up}} = \dfrac{v_0}{g}$, $t_{\text{down}} = \dfrac{v_0}{g}$ | up/down times of a vertical throw | s | $\mathsf{T}$ | $a=-g$ | §4.5 |
| E23 | $h_{\max} = \dfrac{v_0^2}{2g}$ | maximum height of a vertical throw | m | $\mathsf{L}$ | $a=-g$ | §4.5 |
| E24 | $v_{AB} = v_A - v_B$, $a_{AB} = a_A - a_B$ | velocity / acceleration of A in B's frame | m/s, m/s² | $\mathsf{L}\mathsf{T}^{-1}$, $\mathsf{L}\mathsf{T}^{-2}$ | 1D, inertial frames (Bridge) | §2.7 |
| E25 | $v_{\text{closing}} = v_1 + v_2$ (head-on, opposite directions) | rate at which a gap closes | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | 1D head-on approach | §2.7, §5.2 |
| E26 | $\dfrac{t_{\text{above } h/2}}{t_{\text{jump}}} = \dfrac{1}{\sqrt{2}} \approx 0.707$ | fraction of a jump spent above half the apex height | — | — | $a=-g$ constant | §4.11 |
| E27 | $v_{\max} = \sqrt{gR}$ | speed at the centre of a uniform Earth, for $a(x) = -\dfrac{x}{R}g$ | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | uniform-density Earth, tunnel | §4.12 |
| E28 | $v_0 = \sqrt{2g(h_1-h_0)}$ | launch speed of an elastic bouncing ball (Bridge: uses energy) | m/s | $\mathsf{L}\mathsf{T}^{-1}$ | elastic bounce, $h_1>h_0$ | §4.10 |
| E29 | $\Delta x = \tfrac{1}{2} v_{\max} t_{\text{acc}} + v_{\max}(t_{\text{dec,total}} - t_{\text{acc}}) + \tfrac{1}{2}v_{\max}t_{\text{dec}}$ | distance for a trapezoidal $v(t)$ profile (accelerate–cruise–brake) | m | $\mathsf{L}$ | piecewise-constant $a$ | §4.9 |

**Rearrangements the exercise sheets explicitly ask for** (all with $a$ constant):

| Unknown | Rearrangement | Used in |
|---|---|---|
| $v$ from $v^2 = v_0^2+2a\Delta x$ | $v = \sqrt{v_0^2 + 2a\Delta x}$ (take the **positive** root for speed) | Ch.3 Problem 4, Problem 6 |
| $\Delta x$ from $v^2 = v_0^2+2a\Delta x$ | $\Delta x = \dfrac{v^2-v_0^2}{2a}$ | Ch.3 Problem 4, Problem 5 |
| $t$ from $v = v_0+at$ | $t = \dfrac{v-v_0}{a}$ | Ch.3 Problem 5 (stopping time) |
| $t$ from $x = x_0+v_0t+\tfrac12at^2$ | $\tfrac12 a t^2 + v_0 t + (x_0-x) = 0 \Rightarrow t = \dfrac{-v_0 \pm \sqrt{v_0^2+2a(x-x_0)}}{a}$ (two roots; discard the one before release) | Ch.3 Problem 6, Problem 10; 2024 Summer Test Q1 |
| $v$ from $x = x_0+v_0t+\tfrac12at^2$ | $v = v_0 + at$ (use with the same $t$) | Ch.3 Problem 10 |
| $g$ from $y = y_0+v_0t-\tfrac12gt^2$ | $g = \dfrac{2(y_0-y)}{t^2}$ for $v_0=0$ | F2026 deck, "Find $g$" example; "Find $g_M$" moon example |

---

## 4. Derivations

### 4.1 Velocity from constant acceleration

**Starting point.** $a = \dfrac{dv}{dt}$ (E7), with $a$ constant.

**Mathematical assumptions.** $a$ is a constant (does not depend on $t$); $v(t)$ is differentiable on the interval $[t_0,t]$.

**Step-by-step algebra.**

$$
\int_{t_0}^{t} a\,dt' = \int_{t_0}^{t}\frac{dv}{dt'}\,dt'
$$
$$
a\,(t-t_0) = v(t) - v(t_0)
$$
$$
\boxed{v(t) = v_0 + a(t-t_0)}
$$

Choosing $t_0 \equiv 0$ gives $v = v_0 + at$.

**Final expression.** $v = v_0 + at$ (E8).

**Physical interpretation.** On a $v$–$t$ diagram this is the equation of a straight line of slope $a$ through the point $(0, v_0)$. Conversely, **a straight $v(t)$ graph means $a$ is constant** — the deck states this explicitly: *"Hvis $v(t)$ lineær, så er $a(t)$ konstant"*.

**Where it breaks down.** If $a$ varies with time, the integral cannot be pulled out: $v(t) = v_0 + \int_0^t a(t')\,dt'$ (E15). The slope of the $v$–$t$ graph then *is* the acceleration, and the "average of initial and final velocity" trick fails.

### 4.2 Position from constant acceleration

**Starting point.** $v = \dfrac{dx}{dt}$ (E4), with $v(t) = v_0 + at$ from §4.1.

**Mathematical assumptions.** $a$ constant; $x(t)$ differentiable.

**Step-by-step algebra.**

$$
\int_{0}^{t} v(t')\,dt' = \int_0^t \left(v_0 + a t'\right) dt'
$$
$$
x(t) - x_0 = v_0 t + a\,\frac{t^2}{2}
$$
$$
\boxed{x(t) = x_0 + v_0 t + \tfrac{1}{2}a t^2}
$$

**Final expression.** E9. The equivalent form with the *final* velocity as reference follows from $v_0 = v - at$:

$$
x = x_0 + (v-at)t + \tfrac12 at^2 = x_0 + v\,t - \tfrac12 a t^2 \qquad (\text{E10})
$$

**Physical interpretation.** $x(t)$ is a parabola; its curvature is proportional to $a$. If $a>0$ the parabola opens upward (*konveks*), if $a<0$ it opens downward (*konkav*), and if $a=0$ it is a straight line. The deck's summary slide states this as: *"$x(t)$ konveks ⇒ $a>0$; $x(t)$ konkav ⇒ $a<0$"*.

**Where it breaks down.** Non-constant $a$ requires $x(t) = x_0 + \int_0^t v(t')dt'$ with $v$ itself an integral — a double integral (this is the setup of Ch.3 Problem 12b, §4.12).

### 4.3 The velocity–displacement relation $v^2 = v_0^2 + 2a\Delta x$

**Starting point.** E8 and E9.

**Mathematical assumptions.** $a$ constant; both forms valid over the same interval.

**Step-by-step algebra.**

$$
x - x_0 = v_0 t + \tfrac12 a t^2 \quad\text{(E9)}
$$
$$
v^2 = (v_0 + at)^2 = v_0^2 + 2a v_0 t + a^2 t^2 \quad\text{(from E8)}
$$
Now substitute $a t^2 = 2(x - x_0 - v_0 t)$:
$$
v^2 = v_0^2 + 2a v_0 t + a\left[2(x-x_0) - 2 v_0 t\right]
$$
$$
v^2 = v_0^2 + 2a v_0 t + 2a(x-x_0) - 2a v_0 t
$$
$$
\boxed{v^2 = v_0^2 + 2a\,\Delta x}
$$

**Final expression.** E11.

**Physical interpretation.** Time cancels. This is the *only* one of the five equations with no $t$ in it, and therefore the fastest route whenever the problem does not ask for a time. It is exactly the form the official solution uses for the braking-distance problems: *"$v^2 = v_0^2 + 2a\Delta x \Leftrightarrow \Delta x = \dfrac{v^2-v_0^2}{2a}$"* (Ch.3 Problems 4 and 5).

**Where it breaks down.** If $a$ varies, the correct statement is $v^2 = v_0^2 + 2\int_{x_0}^{x} a(x')\,dx'$, which for $a(x)$ position-dependent is *not* the same as $2a\Delta x$.

### 4.4 The mean-velocity form $\Delta x = \tfrac12(v_0+v)t$

**Starting point.** E8 (to find the mid-interval velocity) and E9.

**Mathematical assumptions.** $a$ constant, so $v(t)$ is linear in $t$ and the mean of the endpoints is the mean over the interval.

**Step-by-step algebra.**

The velocity at the mid-point $t/2$ is $v_{\text{mid}} = v_0 + a\frac{t}{2}$.
Since $v(t)$ is linear, the average over $[0,t]$ equals the mid-point value:
$$
\bar v = \frac{1}{t}\int_0^t (v_0+at')dt' = v_0 + \frac{at}{2} = \frac{v_0 + (v_0+at)}{2} = \frac{v_0+v}{2}
$$
Multiplying by $t$:
$$
\boxed{\Delta x = \tfrac{1}{2}(v_0+v)\,t = \bar v\,t}
$$

**Final expression.** E12/E13.

**Physical interpretation.** Geometrically, the area of the trapezoid under a straight $v(t)$ line is (base × mean height). This is why the trapezium under the *curved* $v(t)$ graph in Ch.3 Problem 7 must be split into triangles and rectangles — you can only use the trapezium shortcut when the line is straight.

**Where it breaks down.** For any curved $v(t)$ the trapezium rule *approximates* the area; the error is zero only for a straight line.

### 4.5 Free fall

**Starting point.** E8, E9, E11 with $a = -g$ (upward axis positive).

**Mathematical assumptions.** Uniform gravitational field ($g$ constant); negligible air resistance; the body is a point particle.

**Step-by-step algebra.** From E8 with $a=-g$:

$$
v = v_0 - g\,t \qquad\Rightarrow\qquad t_{\text{up}} = \frac{v_0}{g}\ \text{when}\ v=0
$$

From E9 with $a=-g$:

$$
y = y_0 + v_0 t - \tfrac12 g t^2
$$

Setting $y = y_{\max}$ at $t = v_0/g$:
$$
y_{\max} = y_0 + v_0\frac{v_0}{g} - \tfrac12 g\frac{v_0^2}{g^2} = y_0 + \frac{v_0^2}{g} - \frac{v_0^2}{2g} = y_0 + \frac{v_0^2}{2g}
$$

From E11 with $a=-g$:
$$
v^2 = v_0^2 - 2g(y-y_0)
$$

For a body dropped from rest ($v_0=0$) through a height $h = y_0 - y$:
$$
v^2 = 2g h \quad\Rightarrow\quad \boxed{v_{\text{hit}} = \sqrt{2gh}}
$$

and from $y=0,\ v_0=0$:
$$
0 = h - \tfrac12 g t^2 \quad\Rightarrow\quad \boxed{t_{\text{fall}} = \sqrt{\frac{2h}{g}}}
$$

**Final expression.** E16–E20, E22, E23.

**Physical interpretation.** A vertical throw is one smooth parabola; the ascent and descent take equal times ($t_{\text{up}} = t_{\text{down}} = v_0/g$) because the acceleration is the same magnitude on the way down and up. The *speed* is zero at the top but the *acceleration* is maximal in magnitude and points down. The deck's Vexox poll makes this explicit: for a ball thrown up, the correct statement is *"Boldens accelerationsvektor peger nedad og dens hastighed er nul"* (83.05 % of the live class got this right; 10.17 % wrongly claimed the acceleration is zero at the top).

**Where it breaks down.** $g$ varies with height ($g(h) = g_0 R^2/(R+h)^2$); air resistance dominates for light or broad objects; above ~50 km the atmosphere is thin enough that the "constant $g$" idealisation needs care; near the Earth's centre $g \to 0$ (see §4.12).

### 4.6 Measuring $g$ from a timed fall (the course's own live example)

**Starting point.** The free-fall position equation with $v_0 = 0$ (E17).

**Mathematical assumptions.** Released from rest; $g$ constant over the fall; the timer measures the fall time accurately; the fall is vertical.

**Step-by-step algebra.**

Given the measured fall height $y_0$ and the measured fall time $t$:
$$
0 = y_0 + 0\cdot t - \tfrac12 g t^2
$$
$$
y_0 = \tfrac12 g t^2
$$
$$
\boxed{g = \frac{2 y_0}{t^2}}
$$

**Final expression.** E21.

**Physical interpretation.** $g$ is *not* a law of nature that must be taken on trust — it is a measurable quantity. The F2026 deck does exactly this: a PC is dropped from a 12.7 m roof and filmed, giving $y = 12.7 - 12 g t^2$ (with $g$ in m/s², so $\tfrac12 g = 12$ for $g = 24$? — no: the deck writes $y = 12{,}7 - 12 g t^2$, i.e. $\tfrac12 g = 12$ is a typo for $\tfrac12 g \approx 4{,}905$, so the intended form is $y = 12{,}7 - 4{,}905\,t^2$). The deck's *live* version is the Moon version: the Apollo 15 hammer (1.32 kg) and falcon feather (0.03 kg) were dropped from $\approx 1.6$ m and fell for 1.41 s, giving

$$
g_M = \frac{2\times 1{,}60}{1{,}41^2} = \frac{3{,}20}{1{,}9881} = 1{,}610\ \mathrm{m/s^2} \approx \boxed{1{,}6\ \mathrm{m/s^2}}
$$

(the deck's own worked answer, and the correct Vexox option, chosen by 44.9 % of the class; 24.49 % each chose 1.7 m/s², 4.8 m/s² and 12.3 m/s²).

**Physical interpretation.** Because $g$ appears only through the ratio $h/t^2$, a *mass-independent* result is obtained: the hammer and the feather land together on the Moon because there is essentially no atmosphere there. On Earth the same experiment with the feather fails because of air resistance, which the deck explicitly identifies as the reason for the everyday observation that "heavy objects fall faster than light ones" — *"Forskellen skyldes friktion (luftmodstand)"*.

**Where it breaks down.** Air resistance (for a feather on Earth), timing resolution (the deck films a PC from a roof precisely because $t \approx \sqrt{2\times12.7/9.81} = 1.61$ s is easy to time), and any release that is not from rest.

### 4.7 Displacement as the area under the $v$–$t$ graph

**Starting point.** $v = \dfrac{dx}{dt}$ (E4).

**Mathematical assumptions.** $v(t)$ continuous (piecewise-linear is fine); $x$ differentiable.

**Step-by-step algebra.**

$$
dx = v(t)\,dt
$$
$$
\int_{t_1}^{t_2} v(t)\,dt = \int_{x_1}^{x_2} dx = x_2 - x_1 = \Delta x
$$

So

$$
\boxed{\Delta x = \int_{t_1}^{t_2} v(t)\,dt}
$$

and averaging over the interval:

$$
\boxed{\bar v = \frac{1}{t_2-t_1}\int_{t_1}^{t_2}v(t)\,dt}
$$

**Final expression.** E14, E5.

**Physical interpretation.** Displacement is the **signed** area: area above the $t$-axis counts positive, area below counts negative. The official solution for Ch.3 Problem 1d uses exactly this: *"the distance from the starting point is determined by integrating the v–t curve, i.e., summing the area between the curve and the x-axis. An area below the x-axis is subtracted from the total area… the largest positive area … can be found at point E"* (Answer B). And Problem 7 option A is true for the same reason: *"The area below the curve when the velocity is positive is larger compared to when the velocity is negative."*

**Where it breaks down.** The common student shortcut "add up the areas under the curve" is only correct if you keep the sign. Total *path length* is $\int |v(t)|\,dt$, which is a different integral.

### 4.8 Velocity as the area under the $a$–$t$ graph

**Starting point.** $a = \dfrac{dv}{dt}$ (E7).

**Mathematical assumptions.** $a(t)$ integrable on $[t_0,t]$.

**Step-by-step algebra.**

$$
\int_{t_0}^{t} a(t')\,dt' = \int_{t_0}^{t} \frac{dv}{dt'}\,dt' = v(t) - v(t_0)
$$

$$
\boxed{v(t) = v_0 + \int_{t_0}^{t} a(t')\,dt'}
$$

**Final expression.** E15.

**Physical interpretation.** The velocity *change* is the signed area under the acceleration graph. This is the method required by the **December 2024 exam, Q1**: *"A car is driving at $t=0$ s with a velocity $v$ on a straight road. At time $t=2$ s, the car begins to brake, and at time $t=8$ s, the car comes to a complete stop. The car's acceleration is shown in the figure."* The answer key gives **H ($v = 9$ m/s)**, so $\int_2^8 a\,dt = -9$ m/s (the $a$–$t$ figure itself did not extract, so the profile must be inferred from the key; a constant $a = -1.5$ m/s² over the 6 s braking phase reproduces the key).

**Where it breaks down.** For a piecewise-constant $a$ you must not forget the phase boundaries (Ch.3 Problem 9 and the December 2025 exam Q2 both test this). Dec 2025 Q2: $a = 1.00$ m/s² for the first 1.00 s and $a = 0.500$ m/s² for the second 1.00 s from rest gives

$$
\Delta x = \tfrac12(1{,}00)(1{,}00)^2 + (1{,}00)(1{,}00) + \tfrac12(0{,}500)(1{,}00)^2 = 0{,}500 + 1{,}000 + 0{,}250 = \boxed{1{,}75\ \text{m}}
$$

(option E of the eight options 0.75–2.50 m).

### 4.9 Distance for an accelerate–cruise–brake profile

**Starting point.** Area under a trapezoidal $v(t)$ curve (E14), with each phase governed by E8/E9.

**Mathematical assumptions.** Three constant-acceleration phases: accelerate at $+a$ from rest to $v_{\max}$, hold $v_{\max}$, then brake at $-2a$ (as in the course problem) to rest.

**Step-by-step algebra.**

Let $t_1$ = acceleration time, $t_2$ = braking time, $t_3$ = total time.

$$
v_{\max} = a\,t_1 \quad\Rightarrow\quad t_1 = \frac{v_{\max}}{a}
$$
$$
0 = v_{\max} - 2a\,t_2 \quad\Rightarrow\quad t_2 = \frac{v_{\max}}{2a}
$$

The distance is the area of the trapezoid:

$$
L = \tfrac12 v_{\max} t_1 + v_{\max}(t_3 - t_1 - t_2) + \tfrac12 v_{\max} t_2
$$

Substituting $t_1$ and $t_2$:

$$
L = \tfrac12 v_{\max}\frac{v_{\max}}{a} + v_{\max}t_3 - v_{\max}\frac{v_{\max}}{a} - v_{\max}\frac{v_{\max}}{2a} + \tfrac12 v_{\max}\frac{v_{\max}}{2a}
$$
$$
L = \frac{v_{\max}^2}{2a} + v_{\max}t_3 - \frac{v_{\max}^2}{a} - \frac{v_{\max}^2}{2a} + \frac{v_{\max}^2}{4a}
$$
$$
L = v_{\max} t_3 - \frac{3v_{\max}^2}{4a}
$$

$$
\boxed{t_3 = \frac{L + \tfrac34\frac{v_{\max}^2}{a}}{v_{\max}}}
$$

**Final expression.** E29 and the rearranged $t_3$ above.

**Physical interpretation.** For a fixed distance and a fixed top speed, the *fastest* profile is always: accelerate as hard as possible, cruise at the cap, brake as hard as possible — the classic bang-bang profile of a car or an RC car.

**Where it breaks down.** If the cruise phase does not exist (the distance is too short to reach $v_{\max}$), the piecewise structure changes and the formula must be re-derived for the triangular profile. The official solution for Ch.3 Problem 9 uses $L = 500$ m, $v_{\max} = 10$ m/s, $a = 1.00$ m/s², braking $2.00$ m/s² and gets

$$
t_3 = \frac{500 + \tfrac34\frac{100}{1}}{10} = \frac{500 + 75}{10} = \frac{115}{2} = \boxed{57.5\ \text{s}}
$$

(*"It takes 57.5 s for the car to travel the distance $L = 500$ m."*). Note that $t_1 = 10$ s and the braking phase lasts $5$ s, so the cruise phase lasts $57.5 - 15 = 42.5$ s — the cruise phase does exist here.

### 4.10 The elastic bouncing ball (Ch.3 Problem 10)

**Starting point.** $v^2 = v_0^2 + 2a\Delta x$ (E11) applied to the fall and to the rise, plus the statement that the bounce is perfectly elastic (Bridge to energy conservation).

**Mathematical assumptions.** Upward axis positive; $a = -g$ constant on both legs; the speed immediately before the impact equals the speed immediately after (elastic bounce); the ball is in free flight both before and after.

**Step-by-step algebra.**

Fall from $h_0$ to the ground ($x = 0$), speed just before impact $v_{\text{before}}$:

$$
v_{\text{before}}^2 = v_0^2 - 2g(0 - h_0) = v_0^2 + 2g h_0 \tag{1}
$$

Rise from the ground to $h_1$, speed just after impact $v_{\text{after}}$:

$$
0 = v_{\text{after}}^2 - 2g h_1 \quad\Rightarrow\quad v_{\text{after}}^2 = 2g h_1 \tag{2}
$$

Elastic bounce: $v_{\text{before}} = v_{\text{after}}$, so

$$
v_0^2 + 2g h_0 = 2g h_1
$$
$$
v_0^2 = 2g(h_1 - h_0)
$$
$$
\boxed{v_0 = \sqrt{2g(h_1-h_0)}}
$$

**Final expression.** E28 — the official answer for Ch.3 Problem 10 is **option D**.

**Physical interpretation.** The *bounce height* $h_1$ and the *release height* $h_0$ enter only through their difference, because the ground absorbs no energy (elastic collision) and therefore only the extra height gained above $h_0$ matters.

**Where it breaks down.** A real bounce is inelastic, so $v_{\text{before}} \neq v_{\text{after}}$ and the "energy conservation" shortcut is invalid. Also note that $v(t)$ is undefined at the instant of impact (a discontinuity), so the derivative form of acceleration does not exist there.

### 4.11 Why a jumper seems to "hang" in the air (Ch.3 Problem 11)

**Starting point.** The free-fall position equation measured from the apex (E17 with $v_0 = 0$, $y = h$).

**Mathematical assumptions.** $a = -g$ constant; the athlete is treated as a point; the take-off and landing instants are excluded.

**Step-by-step algebra.**

Time to fall from the apex ($y=h$, $v=0$) to $y = h/2$:

$$
\frac{h}{2} = h - \tfrac12 g t_1^2 \quad\Rightarrow\quad t_1 = \sqrt{\frac{h}{g}}
$$

Time to fall from the apex to the ground:

$$
0 = h - \tfrac12 g t_2^2 \quad\Rightarrow\quad t_2 = \sqrt{\frac{2h}{g}}
$$

By symmetry, the time from take-off to apex is also $t_2$, so the **total jump time** is

$$
t_{\text{jump}} = 2t_2 = 2\sqrt{\frac{2h}{g}}
$$

and the time spent **above** $h/2$ (up and down) is

$$
t_{\text{up}} = 2t_1 = 2\sqrt{\frac{h}{g}}
$$

Therefore

$$
\boxed{\frac{t_{\text{up}}}{t_{\text{jump}}} = \frac{2\sqrt{h/g}}{2\sqrt{2h/g}} = \frac{1}{\sqrt{2}} \approx 0.707 = 70.7\ \%}
$$

**Final expression.** E26 — the official solution's answer: *"The athlete spends 70.7 % of the time near their maximum jump height, which makes it seem like they are 'hanging' in the air."*

**Physical interpretation.** The apparent hanging is a **geometric** consequence of the parabolic height profile, not an aerodynamic or physiological effect. Near the apex the height changes very slowly, so the athlete passes through the top band of the jump in a large fraction of the total time.

**Where it breaks down.** The result is independent of $h$ — so it is universal for a constant-$g$ vertical jump of any height. It does break down if the athlete's centre of mass does not follow a clean parabola (e.g. tuck-and-extend in the high jump, which is precisely how high jumpers *beat* this estimate).

### 4.12 Motion through the Earth with a position-dependent gravity (Ch.3 Problem 12b)

**Starting point.** The chain rule supplied in the problem: $a = \dfrac{dv}{dt} = \dfrac{dv}{dx}\dfrac{dx}{dt} = \dfrac{dv}{dx}\,v$, hence $a\,dx = v\,dv$. The acceleration law $a = -\dfrac{x}{R}g$ (uniform-density Earth).

**Mathematical assumptions.** $x$ is measured from the Earth's centre; the Earth is of uniform density so that $g$ falls linearly with $x$; the stone is dropped from rest at the North Pole and moves along the diameter; no friction; the tunnel is evacuated.

**Step-by-step algebra.**

Part (a), constant-$g$ approximation (the naive version): $v^2 = v_0^2 + 2a\Delta x$ with $v_0 = 0$, $a = g$, $\Delta x = R$:

$$
v^2 = 2gR \quad\Rightarrow\quad v = \sqrt{2gR}
$$

Part (b), the correct treatment. Integrate the acceleration from $x = R$ down to $x = 0$, and the velocity from 0 up to $v$:

$$
\int_{x=R}^{x=0} a(x)\,dx = \int_{v=0}^{v} v\,dv
$$
$$
\int_{R}^{0}\left(-\frac{x}{R}g\right)dx = \frac{v^2}{2}
$$
$$
-\frac{g}{R}\left[\frac{x^2}{2}\right]_{R}^{0} = \frac{v^2}{2}
$$
$$
-\frac{g}{R}\left(0 - \frac{R^2}{2}\right) = \frac{v^2}{2}
$$
$$
\frac{gR}{2} = \frac{v^2}{2} \quad\Rightarrow\quad v^2 = gR \quad\Rightarrow\quad \boxed{v = \sqrt{gR}}
$$

**Final expression.** E27. With $g = 9.81$ m/s² and $R = 6.37\times10^6$ m: $v = \sqrt{9.81 \times 6.37\times10^6} = \sqrt{6.249\times10^7} \approx 7.91\times10^3$ m/s $= 7.91$ km/s. The official solution states the result as $v = \sqrt{gR}$.

**Physical interpretation.** The true speed at the centre is $\sqrt{gR} = 1/\sqrt{2}\approx 0.707$ times the naive $\sqrt{2gR}$ of part (a) — the constant-$g$ approximation **overestimates** the speed by a factor $\sqrt{2}$, because it ignores that gravity weakens to zero as the stone approaches the centre. (This problem is the bridge to `harmonic-motion`: inside a uniform Earth the radial motion is simple harmonic with $\omega = \sqrt{g/R} = \sqrt{4\pi G/(3\rho)}$.)

**Where it breaks down.** The uniform-density assumption is real: the Earth's density increases with depth, so the actual central speed is slightly higher (about 7.9 km/s is the accepted figure, and the SHM approximation is poor in the inner third). Part (a)'s constant-$g$ treatment breaks down for a distance of the order of $R$.

## 5. Problem categories

Six distinct problem types, each one taken from the actual Chapter-3 exercise sheet, the weekly sets or the exam papers. For every category: what it looks like, the method, a fully worked numerical example checked against the official solutions, verification, the mistakes that cost marks, and the exam links.

---

### 5.1 Reading a motion graph ($x$–$t$, $v$–$t$, $a$–$t$)

**Recognition.** The question shows a picture, not numbers. Typical wording: *"In which of the marked points does the body not move?"*, *"In which interval does it move at constant acceleration?"*, *"At what time is it furthest from the start?"*, *"What is the position at $t = 10$ s?"*. The graph may be $v$–$t$ (then position comes from areas) or $x$–$t$ (then velocity is the slope, acceleration the curvature).

**Method.** Fix the three graph-reading rules first, then answer each sub-question by inspection:

| Graph | velocity | acceleration |
|---|---|---|
| $x$ vs $t$ | slope of the tangent | curvature (2nd derivative): concave up ⇒ $a>0$, concave down ⇒ $a<0$, straight ⇒ $a=0$ |
| $v$ vs $t$ | the value itself | slope of the tangent: flat ⇒ $a=0$ |
| $a$ vs $t$ | slope of the tangent | the value itself |

For "position at time $T$" from a $v$–$t$ graph, use $\Delta x = \int v\,dt$: split the region into triangles and rectangles, keep the sign (above the axis positive, below negative), add to $x_0$.

**Solution steps (worked example — Ch.3 Problem 7, official answer A, D and E).** The stem: *"The graph below shows the velocity of a particle in a time interval from $t = 0$ s to $t = 8$ s."* The graph is a trapezoid rising from 0 to $+10$ m/s over 0–2 s, constant $+5$ m/s over 2–4 s? — read from the official solution's own arithmetic.

1. *Option A* — "position at $t=8$ s is greater than at $t=0$ s". The positive area (0–6 s) exceeds the negative area (6–8 s), so $\Delta x > 0$ ⇒ **A is true**.
2. *Option B* — "never faster than 5 m/s". The solution states *"When $t = 2$ s the velocity is 10 m/s"* ⇒ **B is false**.
3. *Option C* — "moved 20 m from 0 to 4 s". The official area calculation is
   $$
   A_{0-4\,\text{s}} = \tfrac12(2\,\text{s})(10\,\text{m/s}) + \tfrac12(2\,\text{s})(5\,\text{m/s}) + (2\,\text{s})(5\,\text{m/s}) = 10 + 5 + 10 = 25\ \text{m}
   $$
   ⇒ **C is false** (it is 25 m, not 20 m).
4. *Option D* — "moves 5 m in the negative direction". The negative phase is 6–8 s: $A = \tfrac12(2\,\text{s})(-5\,\text{m/s}) = -5$ m ⇒ **D is true**.
5. *Option E* — "acceleration $+5$ and $-5$ m/s²". At $t = 1$ s the slope is $+5$ m/s²; at $t = 6$ s the slope is $-5$ m/s² ⇒ **E is true**.
6. *Option F* — "at rest between 4 s and 5 s". The official solution: *"The particle is not at rest, since the velocity is positive, $v_{4s-5s} = 5$ m/s (even though the slope is 0)"* ⇒ **F is false**.

**Verification.** Option C's 25 m can be cross-checked: over 0–4 s the mean velocity is $25/4 = 6.25$ m/s, which lies between 5 and 10 m/s as required. The final answer **A, D, E** matches the official solution.

**Common mistakes.** (i) Reading $a=0$ as "$v=0$" (the $F$ trap). (ii) Adding *absolute* areas and losing the sign, so a body that reverses is reported as having gone further. (iii) Treating a *straight but sloped* $x$–$t$ line as "$v=0$" — it means constant *non-zero* velocity.

**Exam link.** Ch.3 Problems 1, 2, 3, 7; **May 2019 exam Q1, Q3, Q4** (the "wild wolf in Jutland with a GPS tracker" question — *the same figure and the same three sub-questions as Ch.3 Problem 1*); **Summer Test 2024 Q3** (v–t graph, $x_0 = 10.0$ m, find $x$ at $t = 10$ s; key **I** = 68.0 m) and **Q4** (six panels with $\vec v$ and $\vec a$ arrows; in which panels does the car turn; key **C, D, E, F** — turning requires an acceleration component *perpendicular* to $\vec v$); **Summer Test 2025 Q6** (bird's vertical acceleration $a_y$ vs time; key **C**); **December 2024 exam Q5** (six $a$–$t$ graphs for a block on a rough table with a hanging mass; key **D**); **December 2025 exam Q3** (direction of the average acceleration between two velocity vectors; eight directional options).

---

### 5.2 Braking distance and stopping speed

**Recognition.** A body (car, skier, crate) has a known initial speed and a known braking acceleration; you are asked for the distance needed to stop, the speed at a given distance, or the time to stop. Keywords: *brakes*, *comes to a complete stop*, *deceleration*, *skid*.

**Method.** Use $v^2 = v_0^2 + 2a\Delta x$ (E11) with $v = 0$ at the stop. It contains no $t$, so it is the fastest route whenever the time is not asked for. If the time *is* asked for, use $v = v_0 + at$ (E8) afterwards, or the mean-speed form $\Delta x = \tfrac12(v_0+v)t$. Always convert km/h to m/s first.

**Solution steps (worked example — Ch.3 Problem 4, official answer).** Stem: *"The largest braking acceleration for a car on a dry road is 8 m/s². Two cars are driving towards each other with 88 km/h and the drivers brake when they are 85 m apart."*

1. Convert: $v_0 = 88\ \text{km/h} = 88/3.6 = 24.44\ \text{m/s}$.
2. Braking distance of **one** car:
   $$
   v^2 = v_0^2 + 2a\Delta x \;\Leftrightarrow\; \Delta x = \frac{v^2-v_0^2}{2a} = \frac{0 - 24.44^2}{2(-8)} = \frac{597.3}{16} = 37.3\ \text{m}
   $$
3. Each car must cover $\ell = 85/2 = 42.5$ m to close the gap. Since $\Delta x = 37.3\ \text{m} < 42.5$ m ⇒ **they do not crash**.
4. Residual separation when both have stopped:
   $$
   L = 2(\ell - \Delta x) = 2(42.5 - 37.3) = \boxed{10.4\ \text{m}}
   $$
5. Sketch: two parabolas, each with zero slope at the end (stopped).

**Verification.** Dimensions: $\frac{(\text{m/s})^2}{\text{m/s}^2} = \text{m}$ ✔. Plausibility: a car at 88 km/h braking at 8 m/s² stops in about 4 s over 37 m — right for a dry road. Limiting case: if the braking acceleration were doubled to 16 m/s², $\Delta x$ would halve to 18.7 m and the cars would be 47.6 m apart.

**Common mistakes.** (i) Forgetting the km/h → m/s conversion (a factor 3.6 in the answer). (ii) Using $a = +8$ instead of $-8$ (sign convention: braking opposes the motion). (iii) Forgetting to *halve* the 85 m gap for a symmetric pair of cars — the official solution's trick is $L = 2(\ell-\Delta x)$, not $L = \ell-\Delta x$.

**Exam link.** Ch.3 Problems 4, 5, 6; **May 2017 exam Q1** ($v$–$t$ graph → $a$–$t$ graph) and **Q2** (when is average velocity equal to the average of the initial and final velocities? — exactly when $a$ is constant); **August 2017 retake Q1** (car accelerates then brakes: find the average velocity / distance); **May 2020 exam Q1** (car at constant velocity, driver distracted, then brakes); **December 2024 exam Q1** ($a$–$t$ graph of a braking car; key **H** = $v = 9$ m/s).

---

### 5.3 Head-on approach and closing gap (relative motion in 1D)

**Recognition.** Two objects move towards each other along one line and either (a) you must decide if they collide and how fast at impact, or (b) they must pass the same point / meet, and you need the relative speed. Keywords: *towards each other*, *the gap*, *will they crash*, *when do they meet*.

**Method.** Two equivalent routes:

- **Symmetry route (fastest, and the course's official route).** For identical cars, each car alone has $\ell/2$ of the gap to cover. Compute one car's braking distance $\Delta x$ and compare with $\ell/2$; the residual gap when both stop is $L = 2(\ell/2 - \Delta x) = \ell - 2\Delta x$.
- **Relative-motion route.** Work in the frame of one car: $v_{\text{closing}} = v_1 + v_2$ (head-on), and the closing distance is $\tfrac12(v_1+v_2)t$ only if both have the same acceleration. With *different* decelerations, solve each car separately and find the time when $x_1 = x_2$.

**Solution steps (worked example — Ch.3 Problem 5, official answers B and H).** Stem: *"Two identical cars are driving towards each other with a speed of 50.0 km/h. When there is 100 meters between, each car brakes with a constant acceleration of 5.00 m/s²."*

1. Convert: $v_0 = 50.0\ \text{km/h} = 13.89\ \text{m/s}$, $a = -5.00$ m/s².
2. Braking distance of one car:
   $$
   \Delta x = \frac{v^2-v_0^2}{2a} = \frac{0-13.89^2}{2(-5.00)} = \frac{192.9}{10.0} = 19.3\ \text{m}
   $$
3. Each car has $\ell = 100/2 = 50$ m to cover. $19.3 < 50$ ⇒ **no crash**.
4. Separation when they stop:
   $$
   L = 2(\ell - \Delta x) = 2(50 - 19.3) = \boxed{61.4\ \text{m}}
   $$
   ⇒ **option B**.
5. Time to stop: $v = v_0 + at \Rightarrow t = \dfrac{v_0}{|a|} = \dfrac{13.89}{5.00} = \boxed{2.78\ \text{s}}$ ⇒ **option H**.
6. Cross-check with the mean-speed form: $\Delta x = \tfrac12(v_0+0)t = \tfrac12(13.89)(2.78) = 19.3$ m ✔.

**Verification.** Dimensions ✔. Limiting case: with $a = 0$ the cars would close the full 100 m and crash; the formula gives $L = 100 - 2(100/2) = 0$ ✔ (consistent, since with $a=0$, $\Delta x$ is unbounded — the formula only applies in the braking regime, so state the regime). Plausibility: 61.4 m is more than half the original 100 m, as expected since each car only needs 19.3 m of its 50 m allowance.

**Common mistakes.** (i) Treating the "closing speed" as $v_1 - v_2$ when the cars move in opposite directions (the signed sum is what closes the gap). (ii) Answering "they crash" whenever $2\Delta x > \ell$ without checking whether they actually reach each other before stopping. (iii) Forgetting that the cars keep moving during the reaction time of a driver.

**Exam link.** Ch.3 Problems 4 and 5; **Summer Test 2025 Q5** (boat on a river: downstream time $T$, upstream time $2T$ over the same stretch $L$; find the speed $v$ of the boat relative to the water — **key B, $v = 3v_0$**; the method is exactly relative-velocity algebra: $L = (v+v_0)T = (v-v_0)(2T)$ ⇒ $v+v_0 = 2v-2v_0$ ⇒ $v = 3v_0$).

---

### 5.4 Vertical throw, free fall and time to ground

**Recognition.** A body is thrown or dropped; you need the time to reach the ground, the impact speed, the maximum height, or the time to the apex. Keywords: *thrown up*, *dropped*, *frees from rest*, *hits the ground*.

**Method.** Choose the axis **upward positive** so that $a = -g$; then $y = y_0 + v_0 t - \tfrac12 g t^2$ (E17). Solve for $t$ at $y = 0$; the quadratic has two roots — keep the positive one and say why the other is discarded. For the impact speed use $v^2 = v_0^2 + 2g(y_0-y)$ (E18) or $v = v_0 - gt$ at the impact time.

**Solution steps (worked example — Summer Test 2024 Q1, official answer I).** Stem: *"A stone is thrown vertically into the air from a height $1.60 \pm 0.05$ m above ground and with an initial speed of $4.20 \pm 0.05$ m/s. The gravitational acceleration is $9.82 \pm 0.01$ m/s². The uncertainties are independent. At what time $t$ does the rock hit the ground?"*

1. Set up with $y$ positive **up**, ground at $y = 0$:
   $$
   0 = 1{,}60 + 4{,}20\,t - \tfrac12(9{,}82)t^2 \;\Rightarrow\; 4{,}91\,t^2 - 4{,}20\,t - 1{,}60 = 0
   $$
2. Quadratic formula:
   $$
   t = \frac{4{,}20 \pm \sqrt{4{,}20^2 + 4(4{,}91)(1{,}60)}}{2(4{,}91)} = \frac{4{,}20 \pm \sqrt{17{,}64 + 31{,}424}}{9{,}82} = \frac{4{,}20 \pm 7{,}0046}{9{,}82}
   $$
3. Roots: $t_+ = 11{,}2046/9{,}82 = 1{,}141$ s; $t_- = (4{,}20-7{,}0046)/9{,}82 = -0{,}286$ s.
4. **Discard $t_-$** — it lies before release (the official key lists −0.286 s as an *option*, i.e. a deliberate trap).
5. Answer: $\boxed{t = 1.141 \pm 0.011\ \text{s}}$ — **option I**.
6. Uncertainty (quadrature over three independent inputs). Use the closed form $t = (v_0+\sqrt{v_0^2+2gy_0})/g$ with $D \equiv v_0^2+2gy_0$ and $\sqrt D = 7{,}0046$ m/s. **All three partial derivatives are total derivatives** — $D$ itself depends on $g$:
   $$
   \frac{\partial t}{\partial v_0} = \frac{1}{g}\left(1+\frac{v_0}{\sqrt D}\right) = \frac{1}{9{,}82}\left(1+\frac{4{,}20}{7{,}0046}\right) = +0{,}16289\ \text{s/(m/s)}
   $$
   $$
   \frac{\partial t}{\partial y_0} = \frac{1}{\sqrt D} = \frac{1}{7{,}0046} = +0{,}14276\ \text{s/m}
   $$
   $$
   \frac{\partial t}{\partial g} = \frac{1}{g}\frac{y_0}{\sqrt D} - \frac{v_0+\sqrt D}{g^2} = 0{,}02326 - 0{,}11619 = -0{,}09293\ \text{s/(m/s}^2\text{)}
   $$
   $$
   \delta t = \sqrt{(0{,}16289\cdot0{,}05)^2 + (0{,}14276\cdot0{,}05)^2 + (0{,}09293\cdot0{,}01)^2} = \sqrt{6{,}63\times10^{-5}+5{,}10\times10^{-5}+8{,}64\times10^{-7}} = 0{,}01087\ \text{s}
   $$
   ⇒ $\boxed{t = 1{,}141 \pm 0{,}011\ \text{s}}$ ✔ (matches the key).
   *Cross-check (implicit route).* Propagating on the defining equation $F \equiv y_0 + v_0t - \tfrac12 gt^2 = 0$ with $\partial F/\partial t = v_0-gt = -7{,}0046$, $\partial F/\partial v_0 = t = 1{,}141$, $\partial F/\partial y_0 = 1$, $\partial F/\partial g = -\tfrac12 t^2 = -0{,}65088$ gives $\delta t = \sqrt{(1{,}141\cdot0{,}05)^2+(1\cdot0{,}05)^2+(0{,}65088\cdot0{,}01)^2}/7{,}0046 = 0{,}01087$ s — the identical value, as it must be, and a useful check that the partials above were taken correctly.
   *Ranking the three contributions* (Summer Test 2024 Q2, key **B, C, E**): $\delta t(v_0) = 8{,}14\times10^{-3}$ s $>$ $\delta t(y_0) = 7{,}14\times10^{-3}$ s $>$ $\delta t(g) = 9{,}29\times10^{-4}$ s. The paper asks which pairwise inequalities hold, and the three true ones are **B** ($\delta t(h)<\delta t(v)$), **C** ($\delta t(h)>\delta t(g)$) and **E** ($\delta t(v)>\delta t(g)$); A, D and F are false. So the initial-speed uncertainty dominates, the launch-height uncertainty is a close second, and the uncertainty in $g$ is two orders of magnitude smaller.

**Verification.** Dimensional analysis of each term in $4{,}91t^2-4{,}20t-1{,}60=0$: all metres ✔. Limiting case $y_0\to 0$: $t = 2v_0/g = 0{,}855$ s (the ball is thrown up and comes back down to its release level) ✔. Plausibility: apex reached at $t = v_0/g = 0{,}428$ s, total flight 1.141 s — more than twice the ascent time because it starts 1.6 m above the ground ✔. Impact speed $v = v_0-gt = 4{,}20-11{,}205 = -7{,}005$ m/s, i.e. 7.00 m/s downward; equivalently $\sqrt{v_0^2+2gy_0} = 7{,}0046$ m/s ✔. Apex height $y_{\max} = y_0+v_0^2/2g = 1{,}60+0{,}898 = 2{,}498$ m ✔.

**Common mistakes.** (i) Choosing downward-positive and then forgetting to flip the sign of $v_0$ — the source of the −0.286 s trap option. (ii) Reporting both quadratic roots. (iii) Adding the ascent time to the fall time instead of solving the quadratic.

**Exam link.** Ch.3 Problems 10, 11, 12; **Summer Test 2024 Q1** (above) and **Q2** (rank the three uncertainty contributions $\delta t(h)$, $\delta t(v)$, $\delta t(g)$ — key **B, C, E**); **Summer Test 2025 Q4** (ball thrown up at 50 m/s from the ground; a second ball dropped from 100 m at the same instant; at what height do they meet? — key **I** = 80.4 m: meeting time $t$ from $50t - \tfrac12gt^2 = 100 - \tfrac12gt^2$ gives $t = 2.00$ s and $y = 50(2.00) - \tfrac12(9{,}81)(4.00) = 100 - 19{,}62 = 80.4$ m); **December 2025 exam Q14** (ball with charge falling in an electric field, $h = 20$ cm in $t = 0.65$ s — kinematics inside an EM context).

---

### 5.5 Time-optimal / piecewise-constant-acceleration motion

**Recognition.** "The car must travel distance $L$ as fast as possible", "accelerates at $a$, brakes at $2a$, top speed $v_{\max}$, starts and ends at rest". You must produce a $v(t)$ graph and a total time. Also the December 2025 variant: two different constant accelerations in two time intervals.

**Method.** Build the $v(t)$ graph first (trapezoid for the three-phase case, piecewise-linear for the two-phase case), then get the distance from the **area under the graph** and the time from the **slopes**. Solve algebraically by eliminating the phase times.

**Solution steps (worked example — Ch.3 Problem 9, official answer 57.5 s).** Stem: *"A RC car must travel 500 m. When accelerating, the magnitude of the acceleration is 1.00 m/s². When the car is braking, the magnitude is 2.00 m/s². The maximum speed is 10 m/s. The car must start and end at rest and has to travel the distance as fast as possible."*

1. $v(t)$ graph: rises linearly at $+1.00$ m/s² from 0 to $v_{\max} = 10$ m/s, flat at 10 m/s, then falls linearly at $-2.00$ m/s² to 0.
2. Acceleration time: $t_1 = v_{\max}/a = 10/1{,}00 = 10$ s.
3. Braking time: $t_2 = v_{\max}/(2a) = 10/2{,}00 = 5$ s.
4. Distance is the area (trapezoid), with $t_3$ the total time:
   $$
   L = \tfrac12 v_{\max} t_1 + v_{\max}(t_3-t_1-t_2) + \tfrac12 v_{\max} t_2
   $$
5. Substitute $t_1, t_2$:
   $$
   500 = \tfrac12(10)(10) + 10(t_3-10-5) + \tfrac12(10)(5) = 50 + 10t_3 - 150 + 25 = 10t_3 - 75
   $$
6. $10t_3 = 575 \Rightarrow \boxed{t_3 = 57.5\ \text{s}}$ — matches the official solution (*"It takes 57.5 s"*).
7. Sanity: cruise phase $= 57.5 - 15 = 42.5$ s > 0, so the trapezoid shape is valid ✔. Distance check: $50 + 425 + 25 = 500$ m ✔.

**Second worked example — December 2025 exam Q2.** Stem: *"A body starts from rest and has an acceleration of 1.00 m/s² for 1.00 s. Then the body has an acceleration of 0.500 m/s² for 1.00 s. How far does the object move during the 2.00 s?"*

1. Phase 1: $\Delta x_1 = \tfrac12 a_1 t_1^2 = \tfrac12(1{,}00)(1{,}00)^2 = 0{,}500$ m; end speed $v_1 = 1{,}00$ m/s.
2. Phase 2: $\Delta x_2 = v_1 t_2 + \tfrac12 a_2 t_2^2 = (1{,}00)(1{,}00) + \tfrac12(0{,}500)(1{,}00)^2 = 1{,}000 + 0{,}250 = 1{,}250$ m; end speed $v_2 = 1{,}00 + 0{,}500 = 1{,}50$ m/s.
3. Total: $\Delta x = 0{,}500 + 1{,}250 = \boxed{1{,}75\ \text{m}}$ — **option E** of the eight options 0.75–2.50 m.

**Verification.** Phase 1 gives $\Delta x_1 = \tfrac12 v_{\text{avg}} t = \tfrac12(0+1{,}00)(1{,}00) = 0{,}500$ m ✔. Limiting case $a_2 = a_1 = 1{,}00$: $\Delta x = 0{,}500 + 1{,}50 = 2{,}00$ m, matching a single uniform-acceleration segment $\tfrac12(1)(2)^2 = 2{,}00$ m ✔.

**Common mistakes.** (i) Treating the whole motion as one constant acceleration. (ii) Forgetting that the *second* phase starts at $v_1 = 1{,}00$ m/s, not at rest — this is the single most common error, and it changes 1.75 m to 0.75 m (option A). (iii) Forgetting to *divide* the gap by 2 in the symmetric head-on problems (§5.3).

**Exam link.** Ch.3 Problem 9; **December 2025 exam Q2**; **Ch.3 Problem 8** (two cars start from rest with the same acceleration, one 2 s late — the answer $L = \tfrac38 aT^2$, **option G**, is a pure relative-position calculation).

---

### 5.6 Extracting $g$, and dimensional/natural-scale reasoning about a motion model

**Recognition.** The question gives a fall height and a measured time and asks for $g$; or it asks which expressions are "natural scales" (lengths, times) of a model equation such as $a = f(m, v, L, g, F)$. The underlying skill is *dimensional analysis applied to kinematics*, and it recurs in the exam every year.

**Method.** For $g$ from a fall: $g = 2h/t^2$ (§4.6). For natural scales: fix $a$ and build the model out of $\{m, v, L, g, F\}$; check each candidate expression's SI dimensions against the dimension it must have ($a$ is $\mathsf{L}\mathsf{T}^{-2}$; a length scale must be $\mathsf{L}$; a time scale must be $\mathsf{T}$).

**Solution steps (worked example — the F2026 "Find $g_M$" live example).** Hammer and feather fall 1.60 m in 1.41 s on the Moon.

1. $y_0 = 1{,}60$ m, $v_0 = 0$, $y = 0$, $t = 1{,}41$ s, $a = -g_M$.
2. $0 = 1{,}60 - \tfrac12 g_M (1{,}41)^2$.
3. $g_M = \dfrac{2(1{,}60)}{(1{,}41)^2} = \dfrac{3{,}20}{1{,}9881} = 1{,}610\ \text{m/s}^2 \approx \boxed{1{,}6\ \text{m/s}^2}$ — the deck's own answer, and the option chosen by 44.9 % of the live class.
4. Comparison: $g_M/g_\oplus \approx 1.6/9.82 \approx 0.163$, consistent with the Moon's lower mass (and it matches the accepted $g_M \approx 1.62$ m/s²).

**Second worked example — natural scales.** For a model $a = f(m, v, L, g, F)$: candidate length scales must have dimension $\mathsf{L}$ — e.g. $v^2/g$ ($\mathsf{L}^2\mathsf{T}^{-2}/\mathsf{L}\mathsf{T}^{-2} = \mathsf{L}$) and $L$; candidate time scales must have dimension $\mathsf{T}$ — e.g. $\sqrt{L/g}$ ($\sqrt{\mathsf{L}/\mathsf{L}\mathsf{T}^{-2}} = \mathsf{T}$), $v/L$, $\sqrt{m/F}$ ($\sqrt{\mathsf{M}/(\mathsf{M}\mathsf{L}\mathsf{T}^{-2})} = \mathsf{T}$). Anything that comes out dimensionless or with the wrong dimension is rejected *without* doing any arithmetic — the fastest possible exam strategy, and the one the exam analysis flags as the trap in **2024 Q6** (*"Declaring an expression a 'natural scale' without checking its dimensions"*) and **December 2024 Q3**.

**Verification.** For the natural-scale method, the acid test is always dimensional: an expression with the wrong dimension cannot be the answer, whatever its numerical value. For the Moon example, compare with the Earth's $g$: $1.6 < 9.82$ ✔, and check the fall time: $t = \sqrt{2\times1{,}60/1{,}61} = 1{,}410$ s ✔ (matches the measured 1.41 s).

**Common mistakes.** (i) Using $g = 9.81$ because it is "known" when the question asks you to *measure* $g$ from the data. (ii) Reporting $g = 1.61$ m/s² when the option list offers 1.6 m/s². (iii) Accepting a candidate scale whose dimensions do not match the required dimension.

**Exam link.** The F2026 deck's live "Find $g_M$" example and the 12.7 m PC-from-the-roof measurement; **May 2017 exam Q3** (astronaut on an unknown planet who must use the spacecraft's motion to find the planet's gravity); **Summer Test 2024 Q6** (natural scales of $a = f(m,v,L,g,F)$; key **B, D, F, H**); **December 2024 exam Q3** (natural time and length scales for a model with $v$ and $g$); **May 2020 exam Q8** (which additional assumptions are needed to set up a simple model of a thrown ball).

---

## 6. Common misconceptions and traps

1. **"$a = 0$ means the object is not moving."** *Wrong:* $a = 0$ means $v$ is **constant**, not zero. *Correct:* the object moves with constant velocity, which may be non-zero. *Source:* Ch.3 Problem 1b — the official answer for "where does the wolf not accelerate" is **C (points C and F)**, the points where the $v$–$t$ graph has zero **slope**, not the points where $v=0$ (A, E, H). And Ch.3 Problem 7 option F ("at rest between 4 s and 5 s") is **false** in the official solution precisely because the slope is zero while $v = +5$ m/s.

2. **"Distance travelled equals displacement."** *Wrong:* displacement is signed and net; distance is the path length. *Correct:* $\Delta x = \int v\,dt$ counts area below the $t$-axis negatively; the path length is $\int |v|\,dt$. *Source:* the deck's opening Vexox poll — *"DTU lies 1.5 km from Lyngby Storcenter. You walked there and back. Which statement is true?"* — **99.04 %** of the class correctly chose *"the distance was 3.0 km and the displacement was 0.0 km"*.

3. **"Positive acceleration always means speeding up."** *Wrong:* the sign of $a$ alone does not decide; it is the *relative* sign of $\vec v$ and $\vec a$ that matters. *Correct:* the object speeds up when $\vec v$ and $\vec a$ point the same way, and slows down when they point opposite ways. *Source:* the F2026 live poll *"You are driving on a straight road with a negative velocity and a positive acceleration"* — the correct answer (*"you are driving slower and slower in the negative direction"*) was chosen by only **34.29 %**, while **52.86 %** wrongly picked *"faster and faster in the negative direction"*. In the companion poll on an $x(t)$ graph with $v(0) = -10$ m/s, $v(2) = -5$ m/s, the correct option B was chosen by only **38.46 %** while D took **53.85 %**. This is *the* most-missed kinematics concept in the course's own lecture.

4. **"At the top of a vertical throw the acceleration is zero."** *Wrong:* only the **velocity** is zero at the top. *Correct:* the acceleration is $-g$ throughout the flight. *Source:* the F2026 poll *"When the ball reaches its highest point $h$?"* — the correct statement (*"the acceleration vector points down and the velocity is zero"*) was chosen by **83.05 %**, but **10.17 %** claimed "the acceleration is zero and the velocity points up".

5. **"The acceleration is $g$ downwards, so the velocity is $g$."** *Wrong:* acceleration is the *rate of change* of velocity. *Correct:* $v = -gt$ only after release from rest; $g$ itself is a rate, not a velocity.

6. **"Heavier objects fall faster."** *Wrong:* in the absence of air resistance all masses fall with the same $g$. *Correct:* the everyday observation is caused by air resistance (drag), which is larger per unit mass for light, broad objects. *Source:* the F2026 deck explicitly makes this point (*"MEN der er ingen masse (m) i ligningen!!!"*) and uses the Apollo 15 hammer-and-feather drop (1.32 kg vs 0.03 kg, 1.6 m, on the Moon, where there is essentially no atmosphere) as the demonstration.

7. **"The mean of the initial and final velocities is the average velocity."** *Wrong:* only for constant acceleration. *Correct:* in general $\bar v = \frac{1}{\Delta t}\int v\,dt$, which equals $\tfrac12(v_0+v)$ only because $v(t)$ is then a straight line. *Source:* **May 2017 exam Q2** asks precisely when $v_{\text{av}} = \tfrac12(v_1+v_2)$ — the answer is "when the acceleration is constant".

8. **"The area under the $v$–$t$ graph is the distance travelled."** *Wrong:* the signed area is the **displacement**; the path length is the unsigned area. *Correct:* negative areas subtract. *Source:* Ch.3 Problem 1d and Problem 7 option A (official: *"An area below the x-axis is subtracted from the total area"*).

9. **"A straight $x$–$t$ graph means the object is at rest."** *Wrong:* a straight line means **constant velocity** (zero *slope*, not zero value). *Correct:* constant non-zero velocity is a perfectly good motion; the deck's Case 1 in *"Positionsgrafer"* is exactly a car at constant 54 km/h.

10. **"A concave-up $x$–$t$ graph means the object is slowing down."** *Wrong:* concave up means $a > 0$. *Correct:* the object speeds up or slows down depending on the sign of $v$ as well; curvature gives only the *sign of the acceleration*.

11. **Using the constant-acceleration equations when $a$ is not constant.** *Wrong:* the "five fantastic five" ($v = v_0+at$, $\Delta x = v_0t+\tfrac12at^2$, $v^2=v_0^2+2a\Delta x$, $\Delta x = \bar v t$, …) require constant $a$. *Correct:* when $a$ varies, integrate ($v = v_0+\int a\,dt$) or solve piecewise (Dec 2025 Q2). The deck's summary slide makes this explicit: *"Hvis $v(t)$ lineær, så er $a(t)$ konstant"*.

12. **Reporting both roots of the ground-impact quadratic.** *Wrong:* the quadratic $0 = h_0 + v_0t - \tfrac12 gt^2$ has a negative root that corresponds to a time *before* release. *Correct:* keep the positive root and say why. *Source:* the −0.286 s option in **Summer Test 2024 Q1** is exactly that wrong answer, offered as a trap; the key is **I**, $t = 1.141 \pm 0.011$ s.

13. **Forgetting the reaction time when braking.** *Wrong:* the braking distance is only part of the total distance needed. *Correct:* add $x_R = v_0 t_R$ before the braking starts. *Source:* Ch.3 Problem 6, where the official solution computes $x_R = 26{,}4\times1{,}5 = 39{,}6$ m of the available 60 m, leaving 20.4 m for the braking phase.

14. **Using $g = 9.81$ when the problem states a different value.** *Wrong:* the course uses 9.81 m/s² in some places and **9.82 m/s²** in others (the F2026 kinematics deck writes $g = 9.82$ m/s²; the Summer Test 2024 Q1 uses $g = 9.82 \pm 0.01$ m/s²; the December 2024 exam Q4 and the December 2025 exam Q8 use $g = 9.82$ m/s²). *Correct:* read the number in the problem and use it; make $g$ an input in every calculator and notebook.

15. **Conflating velocity and speed.** *Wrong:* "negative speed" is meaningless. *Correct:* in 1D the *velocity* is a signed scalar; the *speed* is $|v|$, always non-negative. The deck states this explicitly: *"Farten er altid nul eller positiv; Hastighed er en vektor, mens farten er en skalar."*

## 7. Calculator specifications

Five calculators for the website (`Phys.calculator(spec)` per `project/docs/CONVENTIONS.md` §6). Every one must: show units next to each variable, validate every input numerically and physically, display the intermediate steps, show the final result with units, explain the method, return `{error: "..."}` when the input is insufficient or impossible, and show *all* algebraic roots with a statement of which is physical.

**Shared conventions for all five:** $g$ is always an input (never hard-coded); the default is **9.81 m/s²** and the F2026 kinematics deck's own value **9.82 m/s²** is accepted and stated in the step output when used; sign conventions are stated in the `method` text; results are rounded to 4 significant figures unless a field's step implies more.

---

### 7.1 `kinematics1d-braking-distance`

**Title.** Braking distance, speed at a given point, and crash check.

**Governing equation.**
$$v^2 = v_0^2 + 2a\,\Delta x \qquad (a = -a_{\text{brake}},\ \text{constant deceleration})$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `v0` | Initial speed | m/s | 24.44 | 0.01 | 0 … 200 |
| `aBrake` | Braking deceleration (magnitude) | m/s² | 8.00 | 0.01 | 0.01 … 100 |
| `xAvail` | Distance available before the obstacle | m | 42.50 | 0.1 | 0 … 5000 |

**Unknowns solved for.** (a) the braking distance $\Delta x_{\text{stop}}$; (b) the speed $v(x)$ after travelling `xAvail`; (c) whether a collision occurs and, if so, the impact speed.

**Solve algorithm.**

1. Validate: `v0` numeric, $0 \le v_0 \le 200$; `aBrake` numeric, $0 < a_{\text{brake}} \le 100$ (a zero deceleration means the car never stops — return an error explaining that); `xAvail` numeric, $0 \le x \le 5000$.
2. Substitute $a = -a_{\text{brake}}$ into $v^2 = v_0^2 + 2a\Delta x$ and set $v = 0$:
   $\Delta x_{\text{stop}} = \dfrac{0 - v_0^2}{2(-a_{\text{brake}})} = \dfrac{v_0^2}{2a_{\text{brake}}}$.
3. Compare $\Delta x_{\text{stop}}$ with `xAvail`:
   - if $\Delta x_{\text{stop}} \le$ `xAvail` → **no collision**; report the remaining distance `xAvail - xAvail_stop` and the stopping time $t_{\text{stop}} = v_0/a_{\text{brake}}$;
   - if $\Delta x_{\text{stop}} >$ `xAvail` → **collision**; the speed at `xAvail` is $v = \sqrt{v_0^2 - 2a_{\text{brake}}\,x_{\text{Avail}}}$ (the radicand is positive because $x_{\text{Avail}} < \Delta x_{\text{stop}}$), and the time to the obstacle is $t = \dfrac{v_0 - v}{a_{\text{brake}}}$.
4. Speed at `xAvail` in the no-collision case is 0.

**Validation rules and errors.**
- `aBrake <= 0` → `{error: "The braking deceleration must be greater than zero; with aBrake = 0 the vehicle never slows down."}`
- `xAvail < 0` → `{error: "Distance available must be non-negative."}`
- `v0 < 0` → `{error: "Initial speed must be non-negative — enter the speed, not the velocity."}` (the calculator works with speeds; for a signed velocity the direction is irrelevant to the braking distance).
- `xAvail > Δx_stop` and `xAvail` exceeds the slider maximum → out-of-range message naming the maximum.
- Never return `NaN` or `Infinity`: the radicand $v_0^2 - 2a_{\text{brake}}x_{\text{Avail}}$ is guaranteed positive by the branch test above; guard anyway and return `{error: "..."}` if it is ≤ 0.

**Intermediate steps displayed.**

1. `Convert to SI and set the sign: $a = -${aBrake} = ${aBrake} \mathrm{m/s^2}$ (deceleration opposes the motion).`
2. `Stopping distance: $\Delta x = \frac{v^2-v_0^2}{2a} = \frac{0 - ${v0}^2}{2(-${aBrake})} = ${Phys.fmt(dxStop)} \mathrm{m}$.`
3. `Stopping time: $t = \frac{v_0}{|a|} = ${Phys.fmt(tStop)} \mathrm{s}$.`
4. `Available distance ${xAvail} m ${dxStop <= xAvail ? "> stopping distance → no collision, ${Phys.fmt(xAvail-dxStop)} m to spare" : "< stopping distance → COLLISION at ${Phys.fmt(vImpact)} m/s"}`
5. `Dimensional check: $[\mathrm{m/s}]^2/[\mathrm{m/s^2}] = \mathrm{m}$ ✔`
6. `Limiting check: doubling $a_{\text{brake}}$ halves $\Delta x$ — here $2\Delta x = ${...}$ m.`

**Method explanation.** "We use the velocity–displacement relation $v^2 = v_0^2 + 2a\Delta x$, which is valid because the deceleration is constant. Setting the final velocity to zero gives the braking distance directly; no time is needed. If the obstacle is closer than that distance we solve for the speed at the obstacle instead."

**Verification.** Dimensional check as above; limiting case $a_{\text{brake}}\to\infty$ gives $\Delta x \to 0$ ✔; $a_{\text{brake}} = v_0^2/(2x_{\text{Avail}})$ gives exactly $\Delta x = x_{\text{Avail}}$ (the borderline) ✔.

**Worked test case (official numbers, Ch.3 Problem 4).** `v0 = 24.44`, `aBrake = 8.00`, `xAvail = 42.50` ⇒ $\Delta x_{\text{stop}} = 37.3$ m, $t_{\text{stop}} = 3.06$ s, **no collision**, 5.2 m to spare. Official solution: *"the braking distance $\Delta x$ is 37.3 m. Since $\Delta x < l$ the cars will not crash"* and *"the distance $L$ from each other is $L = 2(l-\Delta x) = 10.4$ m"* (i.e. 5.2 m per car). ✔

---

### 7.2 `kinematics1d-vertical-throw-time`

**Title.** Vertical throw or drop — time to reach the ground and impact speed.

**Governing equation.**
$$y(t) = y_0 + v_0 t - \tfrac{1}{2} g\,t^2 = 0 \qquad (a = -g,\ \text{vertical axis positive up})$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `y0` | Release height above ground | m | 1.60 | 0.01 | 0 … 10000 |
| `v0` | Initial vertical velocity (up positive) | m/s | 4.20 | 0.01 | −1000 … 1000 |
| `g` | Gravitational acceleration | m/s² | 9.81 | 0.01 | 0.1 … 50 |

**Unknowns solved for.** the time $t$ until the body reaches the ground, the impact speed $v$, and the maximum height (and the time to it).

**Solve algorithm.**

1. Validate: `y0` numeric, $0 \le y_0 \le 10^4$; `v0` numeric, $-1000 \le v_0 \le 1000$; `g` numeric, $0.1 \le g \le 50$. A negative `y0` means the body starts below the ground → `{error: "Release height must be measured above the ground (y0 >= 0)."}`.
2. Substitute into $\tfrac12 g t^2 - v_0 t - y_0 = 0$ (multiply the position equation by $-1$ so the leading coefficient is positive):
   $$t = \frac{v_0 \pm \sqrt{v_0^2 + 2g y_0}}{g}$$
3. Compute **both** roots. The discriminant $D = v_0^2 + 2g y_0$ is always positive for $y_0 \ge 0$, $g>0$. With $y_0>0$ exactly one root is positive; with $y_0 = 0$ the roots are $t = 2v_0/g$ (positive if $v_0>0$) and $t = 0$ (the release instant itself — physically valid but degenerate; report it and flag the degeneracy).
4. Report the positive root as the physical answer; report the other root in a `warning` and say explicitly that it lies before release (or is the release instant when $y_0 = 0$).
5. Impact speed from $v = v_0 - g t$ at the physical root; equivalently $v^2 = v_0^2 + 2g y_0$, so $|v| = \sqrt{v_0^2+2gy_0}$ — display the identity as a cross-check.
6. Maximum height: $t_{\max} = v_0/g$ (only if $v_0 > 0$; otherwise the maximum is at release) and $y_{\max} = y_0 + v_0^2/(2g)$.

**Validation rules and errors.**
- `g <= 0` → `{error: "Gravitational acceleration must be positive (use g > 0.1)."}` — a negative $g$ would mean an upward field.
- `v0` outside ±1000 m/s → `{error: "Initial velocity must lie between −1000 and 1000 m/s."}`
- `y0 < 0` → as above.
- If the quadratic has no positive root (possible only if $y_0=0$ and $v_0\le 0$), return `{error: "With y0 = 0 and a non-positive initial upward velocity the body is already at the ground; there is no flight time."}`

**Intermediate steps displayed.**

1. `Sign convention: vertical axis positive up, so $a = -g = -{g} \mathrm{m/s^2}$.`
2. `Ground condition: $0 = {y0} + {v0}t - \tfrac12({g})t^2 \Rightarrow {g/2}t^2 - {v0}t - {y0} = 0$.`
3. `Discriminant $D = v_0^2 + 2g y_0 = {v0}^2 + 2({g})({y0}) = {D}$.`
4. `Roots: $t_+ = ({v0}+\sqrt{D})/g = {tPos} \mathrm{s}$ and $t_- = ({v0}-\sqrt{D})/g = {tNeg} \mathrm{s}$.`
5. `The physical root is $t_+ = {tPos} \mathrm{s}$ (the other root lies before release and is discarded).`
6. `Impact speed: $v = v_0 - gt = {v0} - ({g})({tPos}) = {vImpact} \mathrm{m/s}$ (downward).`
7. `Cross-check: $v^2 = v_0^2 + 2g y_0 = {v0}^2 + 2({g})({y0}) = {vSq}$ ⟹ $|v| = {Phys.fmt(Math.sqrt(vSq))} \mathrm{m/s}$ ✔`
8. `Maximum height: $y_{\max} = y_0 + v_0^2/(2g) = {yMax} \mathrm{m}$ (reached after $t_{\max} = {tMax} \mathrm{s}$).`
9. `Dimensional check: every term in the quadratic has dimension of length ✔`

**Method explanation.** "We take upward as positive, so gravity is $a = -g$. The ground is at $y = 0$. Substituting into the constant-acceleration position equation gives a quadratic in $t$; we solve it exactly, show both roots, and keep the one that lies after release. The impact speed is then obtained from $v = v_0 - gt$ and cross-checked with the velocity–height relation."

**Verification.** Dimensional check; limiting case $y_0 \to 0$, $v_0 = 0$ gives $t = 0$ ✔; limiting case $v_0 = 0$ gives $t = \sqrt{2y_0/g}$ and $|v| = \sqrt{2gy_0}$ ✔; the impact-speed identity holds to the last displayed digit.

**Worked test case (official numbers, Summer Test 2024 Q1).** `y0 = 1.60`, `v0 = 4.20`, `g = 9.82` ⇒ $t = 1.141$ s (physical root), the discarded root $t = -0.286$ s, impact speed $v = v_0-gt = -7.005$ m/s (i.e. 7.00 m/s downward), $y_{\max} = 2.498$ m, $\delta t = 0.011$ s. The official key gives **t = 1.141 ± 0.011 s** and lists −0.286 s as a distractor. ✔

---

### 7.3 `kinematics1d-constant-acceleration`

**Title.** Constant-acceleration solver — position and velocity at a given time.

**Governing equations.**
$$x(t) = x_0 + v_0 t + \tfrac{1}{2}a t^2 \qquad\text{and}\qquad v(t) = v_0 + a t$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `x0` | Initial position | m | 0.00 | 0.1 | −100000 … 100000 |
| `v0` | Initial velocity | m/s | 0.00 | 0.1 | −10000 … 10000 |
| `a` | Acceleration (constant) | m/s² | 9.81 | 0.01 | −1000 … 1000 |
| `t` | Elapsed time | s | 2.00 | 0.01 | 0 … 100000 |

**Unknowns solved for.** the position $x(t)$ and the velocity $v(t)$.

**Solve algorithm.**

1. Validate all four fields as numbers within the ranges above; `t` must be ≥ 0.
2. Compute $v = v_0 + a t$ (E8).
3. Compute $x = x_0 + v_0 t + \tfrac12 a t^2$ (E9).
4. Also compute the alternative form $x' = x_0 + v t - \tfrac12 a t^2$ (E10) and show that it gives the **same** number — this is the sign-convention check that catches the most common student error (§6, misconception about the sign of the $\tfrac12at^2$ term).
5. Compute the displacement $\Delta x = x - x_0$ and the distance travelled (which is different if $v$ changes sign — flag when it does: report the reversal time $t^* = -v_0/a$ if it lies inside $[0,t]$).

**Validation rules and errors.**
- Any non-numeric or out-of-range value → `{error: "..."}` naming the field and the allowed range.
- `t < 0` → `{error: "Elapsed time must not be negative."}`

**Intermediate steps displayed.**

1. `Velocity (E8): $v = v_0 + at = {v0} + ({a})({t}) = {v} \mathrm{m/s}$.`
2. `Position (E9): $x = x_0 + v_0 t + \tfrac12 a t^2 = {x0} + ({v0})({t}) + \tfrac12({a})({t})^2 = {x} \mathrm{m}$.`
3. `Cross-check with the final-velocity form (E10): $x = x_0 + v t - \tfrac12 a t^2 = {x0} + ({v})({t}) - \tfrac12({a})({t})^2 = {xAlt} \mathrm{m}$ — identical ✔`
4. `Displacement $\Delta x = x - x_0 = {dx} \mathrm{m}$.`
5. `Dimensional check: $[v_0 t] = \mathrm{m/s}\cdot\mathrm{s} = \mathrm{m}$, $[at^2] = \mathrm{m/s^2}\cdot\mathrm{s^2} = \mathrm{m}$ ✔`
6. `Limiting check: with $a = 0$ the result reduces to $x = x_0 + v_0 t$ ✔`

**Method explanation.** "Both equations hold only while the acceleration is constant. We use the initial-velocity form $x = x_0+v_0t+\tfrac12at^2$ and check it against the final-velocity form $x = x_0+vt-\tfrac12at^2$; the two agree because $v = v_0+at$."

**Verification.** Dimensional check; the two algebraic forms agree; $a = 0$ reduces to uniform motion; $t = 0$ returns $x = x_0$, $v = v_0$.

**Worked test case (official numbers, Ch.3 Problem 10 / Summer Test 2025 Q4).** `x0 = 0`, `v0 = 50`, `a = -9.81`, `t = 2.00` ⇒ $v = 30.38$ m/s, $x = 80.4$ m, $\Delta x = 80.4$ m; cross-check form gives 80.4 m ✔. This reproduces the **Summer Test 2025 Q4** key value **I = 80.4 m**.

---

### 7.4 `kinematics1d-measure-g`

**Title.** Measure $g$ from a timed fall — and predict the fall from $g$.

**Governing equations.**
$$g = \frac{2h}{t^2} \qquad\text{and}\qquad t = \sqrt{\frac{2h}{g}},\quad v = \sqrt{2gh}$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `h` | Fall height | m | 12.70 | 0.01 | 0.01 … 100000 |
| `t` | Measured fall time | s | 1.61 | 0.01 | 0.01 … 10000 |
| `gRef` | Reference $g$ (used only when no time is measured) | m/s² | 9.81 | 0.01 | 0.1 … 50 |

**Unknowns solved for.** the measured $g$ from $h$ and $t$; the fall time and impact speed predicted from $h$ and `gRef`; the ratio $g/g_\oplus$ and the equivalent radius $R$ of a planet with that $g$ (optional extra).

**Solve algorithm.**

1. Validate: `h` numeric, $0.01 \le h \le 10^5$; `t` numeric, $0.01 \le t \le 10^4$; `gRef` numeric, $0.1 \le g_{\text{ref}} \le 50$.
2. Measured gravity: $g_{\text{meas}} = \dfrac{2h}{t^2}$.
3. Predicted fall time from `gRef`: $t_{\text{pred}} = \sqrt{2h/g_{\text{ref}}}$; predicted impact speed $v = \sqrt{2 g_{\text{ref}} h}$.
4. Compare the measured and predicted times and report the discrepancy in per cent.
5. Report $g_{\text{meas}}/g_{\text{ref}}$ (≈ 0.163 on the Moon) and the implied planetary radius $R = g_{\text{meas}} R_\oplus^2/G$ — optional; if included, state that it assumes a spherical body and $R_\oplus = 6.371\times10^6$ m, $G = 6.674\times10^{-11}$ N·m²/kg².

**Validation rules and errors.**
- `h <= 0` → `{error: "Fall height must be greater than zero."}`
- `t <= 0` → `{error: "Measured fall time must be greater than zero."}`
- `t` longer than free fall would allow at `gRef` (i.e. $t > \sqrt{2h/g_{\text{ref}}}$) → **not** an error: report *"the measured time is longer than the vacuum prediction; air resistance (or a timing error) is indicated"* — this is the physics of the feather on Earth.

**Intermediate steps displayed.**

1. `Free-fall model: $y = y_0 + v_0 t - \tfrac12 g t^2$ with $v_0 = 0$ and the ground at $y = 0$.`
2. `$0 = {h} - \tfrac12 g({t})^2 \Rightarrow g = \frac{2({h})}{({t})^2} = {gMeas} \mathrm{m/s^2}$.`
3. `Vacuum prediction with $g_{\text{ref}} = {gRef}$: $t = \sqrt{\frac{2({h})({gRef})}} = {tPred} \mathrm{s}$ and $v = \sqrt{2({gRef})({h})} = {vPred} \mathrm{m/s}$.`
4. `Measured/predicted time ratio: ${ratio} (${pct} %).`
5. `Dimensional check: $[\mathrm{m}]/[\mathrm{s}^2] = \mathrm{m/s^2}$ ✔`
6. `Limiting check: quadrupling $t$ divides $g$ by 16 ✔`

**Method explanation.** "This is the course's own 'Find $g$' experiment: measure the fall height and the fall time of an object released from rest and invert the free-fall equation. The result is independent of the mass, which is why the Apollo 15 hammer and feather fell together on the Moon."

**Verification.** Dimensional check; $t \propto 1/\sqrt g$; the Moon example reproduces the deck's own answer (§4.6).

**Worked test case (course numbers).** `h = 12.70`, `t = 1.61`, `gRef = 9.81` ⇒ $g_{\text{meas}} = 2(12.70)/1.61^2 = 25.40/2.5921 = 9.80$ m/s² ✔ (close to 9.81, as it must be for the PC dropped from the 12.7 m roof in the deck). With the deck's Moon numbers `h = 1.60`, `t = 1.41` ⇒ $g_{\text{meas}} = 3.20/1.9881 = 1.610 \approx \boxed{1.6\ \text{m/s}^2}$ ✔ (the deck's answer).

---

### 7.5 `kinematics1d-closing-gap`

**Title.** Head-on approach — time to meet, gap when they stop, impact speed.

**Governing equations.**
$$x_1(t) = x_1^0 + v_1 t + \tfrac12 a_1 t^2,\qquad x_2(t) = x_2^0 + v_2 t + \tfrac12 a_2 t^2,\qquad x_1(t) = x_2(t)$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `gap` | Initial separation | m | 85.00 | 0.1 | 0 … 100000 |
| `v1` | Speed of car 1 | m/s | 24.44 | 0.01 | 0 … 500 |
| `v2` | Speed of car 2 | m/s | 24.44 | 0.01 | 0 … 500 |
| `a1` | Deceleration of car 1 (magnitude) | m/s² | 8.00 | 0.01 | 0.01 … 200 |
| `a2` | Deceleration of car 2 (magnitude) | m/s² | 8.00 | 0.01 | 0.01 … 200 |

**Unknowns solved for.** whether they collide; the time of collision; the relative impact speed; the remaining separation if both come to a stop first; the individual stopping times.

**Solve algorithm.**

1. Validate every field numerically and within range; `a1` and `a2` must be > 0 (a car that never brakes cannot be handled by this routine).
2. Set up a single axis: car 1 moves in $+x$, car 2 in $-x$. Car 1 starts at $x_1^0 = 0$, car 2 at $x_2^0 = $ `gap`. Then
   $$x_1(t) = v_1 t - \tfrac12 a_1 t^2,\qquad x_2(t) = \text{gap} - v_2 t + \tfrac12 a_2 t^2$$
3. Meeting condition $x_1 = x_2$:
   $$\tfrac12(a_1 + a_2)\,t^2 - (v_1+v_2)t + \text{gap} = 0$$
   Solve for $t$ with the quadratic formula; the discriminant $D = (v_1+v_2)^2 - 2(a_1+a_2)\,\text{gap}$ decides the outcome:
   - $D < 0$ ⇒ **no collision** (the closing speed is exhausted before the gap is closed);
   - $D \ge 0$ ⇒ two roots; the **smaller** root is the first meeting. The larger root is the *second* mathematical crossing and must be rejected — say so explicitly in the `warning`, because it is a genuine second root and students must be told which is physical.
4. Also check the collision root against the stopping times $t_{1,\text{stop}} = v_1/a_1$ and $t_{2,\text{stop}} = v_2/a_2$: a "collision" root beyond a stopping time is not a collision, because that car has already stopped. Reject any root $t > t_{i,\text{stop}}$ for the corresponding car.
5. Relative impact speed at the first root: $v_{\text{rel}} = (v_1 - a_1 t) + (v_2 - a_2 t)$ (both still moving towards each other).
6. If no collision: the final separation is $\text{gap} - d_1 - d_2$, where $d_i = v_i^2/(2a_i)$ are the two braking distances.

**Validation rules and errors.**
- `a1 <= 0` or `a2 <= 0` → `{error: "Both cars must brake; enter a deceleration greater than zero."}`
- `gap <= 0` → `{error: "Initial separation must be greater than zero."}`
- If $D < 0$ → **not** an error: return the "no collision" result with the final separation and the two stopping times, and state the inequality $2a_{\text{closing}}\,\text{gap} < (v_1+v_2)^2$ that caused it.

**Intermediate steps displayed.**

1. `One axis, car 1 to the right: $x_1(t) = {v1}t - \tfrac12({a1})t^2$, $x_2(t) = {gap} - {v2}t + \tfrac12({a2})t^2$.`
2. `Meeting condition: $\tfrac12({a1}+{a2})t^2 - ({v1}+{v2})t + {gap} = 0$.`
3. `Discriminant $D = ({v1}+{v2})^2 - 2({a1}+{a2})({gap}) = {D}$.`
4. `Roots: $t_1 = \dots = {t1} \mathrm{s}$ and $t_2 = \dots = {t2} \mathrm{s}$. The smaller root is the first meeting; the larger one is rejected.`
5. `Stopping times: $t_{1,\text{stop}} = {v1}/{a1} = {ts1} \mathrm{s}$, $t_{2,\text{stop}} = {v2}/{a2} = {ts2} \mathrm{s}$.`
6. `Result: ${D<0 ? "no collision — they stop ${separation} m apart" : "they collide at t = ${t1} s with relative speed ${vRel} m/s"}.`
7. `Symmetry check: for identical cars $L = 2(\text{gap}/2 - v_0^2/2a) = \text{gap} - v_0^2/a = {Lsym} \mathrm{m}$.`
8. `Dimensional check: $[\mathrm{m/s^2}]\cdot[\mathrm{m}] = [\mathrm{m^2/s^2}] = [\mathrm{m/s}]^2$ ✔`

**Method explanation.** "Both cars are described in one coordinate system with a single time origin. Setting the two positions equal gives one quadratic in $t$ whose smaller root is the meeting time. We then check that neither car has already stopped at that instant, and we reject the second mathematical root explicitly."

**Verification.** Symmetry cross-check (step 7) reproduces the official $L = 2(\ell-\Delta x)$ shortcut for identical cars; dimensional check; limiting case `gap` → 0 gives $t \to 0$ ✔.

**Worked test case (official numbers, Ch.3 Problem 4).** `gap = 85`, `v1 = v2 = 24.44`, `a1 = a2 = 8.00` ⇒ each car needs 42.5 m of the 85 m gap; braking distance 37.3 m each ⇒ **no collision**; final separation $L = 85 - 2(37.3) = 10.4$ m; stopping time 3.06 s. Official solution: *"$\Delta x = 37.3$ m. Since $\Delta x < l$ the cars will not crash"* and *"$L = 2(l-\Delta x) = 10.4$ m"*. ✔ (Second official case, Ch.3 Problem 5: `gap = 100`, `v1 = v2 = 13.89`, `a1 = a2 = 5.00` ⇒ no collision, separation 61.4 m, stopping time 2.78 s — the official answers **B** and **H**.) ✔

---

## 8. Simulation specifications

Three canvas simulations (`Phys.canvasStage(canvas, opts)` + `Phys.animate`, per `project/docs/CONVENTIONS.md` §7). All three: fixed-timestep integrator, device-pixel-ratio aware, themed labels with units, a legend, live read-outs, and an explicit analytic comparison drawn alongside the numerical result.

---

### 8.1 `kinematics1d-motion-graphs`

**Purpose.** Make the relationships between the three graphs *invisible→obvious*: position, velocity and acceleration for one chosen motion, with the area-under-the-curve link drawn in.

**Governing equations.**
$$\dot x = v,\qquad \dot v = a,\qquad a = a_0\ \text{(const)}$$
$$v(t) = v_0 + a_0 t,\qquad x(t) = x_0 + v_0 t + \tfrac12 a_0 t^2,\qquad \Delta x = \int_0^t v\,dt'$$

**Model assumptions.** A point particle on a straight track; constant acceleration; no limits on track length; $t \ge 0$ only; the sign convention is "right is positive".

**Adjustable parameters (ranges).**

| parameter | label | range | step | default |
|---|---|---|---|---|
| `v0` | Initial velocity | −30 … 30 m/s | 0.5 | 10 |
| `a0` | Constant acceleration | −20 … 20 m/s² | 0.5 | 2 |
| `tMax` | Time window | 1 … 30 s | 0.5 | 10 |

**What is drawn on the canvas.** Two panels. *Left panel (world view)*: a horizontal track, a car (rectangle) whose position follows $x(t)$, a velocity arrow drawn from the car (length proportional to $|v|$, colour-coded red for $v>0$, blue for $v<0$), and an acceleration arrow (green, length proportional to $|a|$), plus the numeric read-out of $x$, $v$, $a$ at the cursor time. *Right panel (graph view)*: the $x(t)$ parabola (accent colour), the $v(t)$ straight line (red), the $a(t)$ horizontal line (green), a tangent line drawn on the $x(t)$ curve at the cursor time, and a **shaded region between the $v(t)$ line and the $t$-axis from 0 to the cursor time**, labelled "area = displacement $\Delta x$ = … m". Axes labelled *x (m)*, *v (m/s)*, *t (s)*; grid on; legend at the top right.

**What is graphed.** All three quantities on one time axis, plus the shaded displacement area.

**Analytic comparison that must be shown.** The shaded area must equal $x(t)-x_0$ to the displayed precision, and the numeric read-out must state `area under v(t) = {area} m = x(t) − x0 = {dx} m ✔`. A live badge shows the relative error $|area - \Delta x|/\max(|\Delta x|,1)$, which must remain below $10^{-3}$ — it is exactly 0 for the analytic curves, so it doubles as an integration check if the numerical integrator is used for the ball animation.

**Interpretation text (to be shown on the page).** "The slope of the blue $x(t)$ curve *is* the red $v(t)$ line; the slope of the red line *is* the green $a(t)$ level. Notice that when $v$ is negative and $a$ is positive the car is moving left but *slowing down* — the shaded area shrinks. Set $v_0 = -10$ and $a_0 = +5$ and watch the displacement decrease even though the acceleration is positive."

**Which exercises/exam questions it illustrates.** Ch.3 Problems 1, 2, 3 and 7; Summer Test 2024 Q3 (area under the $v$–$t$ graph) and Q4; Summer Test 2025 Q6; December 2024 exam Q5; December 2025 exam Q3; May 2019 exam Q1/Q3/Q4 (the wolf).

---

### 8.2 `kinematics1d-free-fall`

**Purpose.** The course's free-fall experiment: drop an object, watch it fall, and *measure* $g$ from the motion; compare Earth, Moon and a custom $g$.

**Governing equations.**
$$\ddot y = -g,\qquad y(t) = y_0 + v_0 t - \tfrac12 g t^2,\qquad v(t) = v_0 - g t$$
$$g = \frac{2h}{t^2}\quad\text{(from a timed fall)}$$

**Model assumptions.** Vacuum (no air resistance); uniform gravitational field; the body is a point; the release instant is $t = 0$; the ground is at $y = 0$ and absorbs the body without bounce (the bounce is not modelled).

**Adjustable parameters (ranges).**

| parameter | label | range | step | default |
|---|---|---|---|---|
| `y0` | Release height | 1 … 100 m | 0.5 | 12.7 |
| `v0` | Initial vertical velocity (up +) | −20 … 20 m/s | 0.5 | 0 |
| `g` | Gravity | 0.5 … 25 m/s² | 0.1 | 9.81 |
| `mode` | Body | dropdown: ball / feather / PC | — | PC |

**What is drawn on the canvas.** *Left panel*: a vertical building/tower of height $y_0$ with a launch mark at the top; the falling body; a vertical velocity arrow (downward, red) and a vertical acceleration arrow (downward, green) that stays the same length all the way down; a dashed ghost of the body at the release height; the elapsed time and the height fallen shown next to the body. *Right panel*: the $y(t)$ parabola (accent) and the $v(t)$ straight line (red) versus time, with a moving marker at the current time, and the tangent to the $y(t)$ curve drawn at that marker.

**What is graphed.** Height versus time and velocity versus time, with the tangent that demonstrates $v = dy/dt$.

**Analytic comparison that must be shown.** A second, dashed curve on the $y(t)$ plot is the **numerically integrated** trajectory (velocity Verlet, fixed step $dt = 0.001$ s) and the badge must show `max |y_numeric − y_analytic| < 1e−6 m ✔`; the analytic parabola and the dashed numerical curve must be visually indistinguishable. The measured-$g$ box must display `g_measured = 2h/t² = {g_meas} m/s²` computed from the *simulated* fall time and compare it with the input $g$.

**Interpretation text.** "The velocity arrow grows linearly and the acceleration arrow never changes: gravity does not care how fast you are already going. The feather and the PC fall together here because the model has no air resistance — on Earth the feather loses to drag, which this model omits. Change $g$ to 1.62 and the fall takes 1.41 s instead of 1.61 s, exactly as in the Apollo 15 experiment."

**Which exercises/exam questions it illustrates.** The F2026 deck's 12.7 m PC-from-the-roof measurement and the "Find $g_M$" live example (1.60 m in 1.41 s → $g_M = 1.6$ m/s²); Ch.3 Problems 11 and 12; Summer Test 2024 Q1; Summer Test 2025 Q4.

---

### 8.3 `kinematics1d-bang-bang-car`

**Purpose.** The time-optimal car profile: accelerate, cruise, brake — the fastest way to cover a fixed distance, and the graph that proves it.

**Governing equations.**
$$\dot v = a\quad(0\le t<t_1),\qquad \dot v = 0\quad(t_1\le t<t_2),\qquad \dot v = -2a\quad(t_2\le t\le t_3)$$
$$\dot x = v,\qquad t_1 = \frac{v_{\max}}{a},\qquad t_2 = \frac{v_{\max}}{2a},\qquad t_3 = \frac{L + \tfrac34 v_{\max}^2/a}{v_{\max}}$$

**Model assumptions.** Constant accelerations within each phase; a hard speed cap $v_{\max}$; start and end at rest; a straight track of length $L$; no jerk limit; the profile is *bang-bang* (bang at the limits of the acceleration and the speed).

**Adjustable parameters (ranges).**

| parameter | label | range | step | default |
|---|---|---|---|---|
| `L` | Track length | 50 … 2000 m | 10 | 500 |
| `vMax` | Speed cap | 1 … 60 m/s | 0.5 | 10 |
| `aAcc` | Acceleration | 0.5 … 10 m/s² | 0.1 | 1.0 |
| `aBrake` | Braking deceleration | 0.5 … 20 m/s² | 0.1 | 2.0 |

**What is drawn on the canvas.** *Left panel (track)*: a horizontal track of length $L$; the car accelerating, cruising and braking, with a colour-coded body (red while accelerating, grey while cruising, blue while braking); the instantaneous velocity arrow and the acceleration arrow; a marker at the finish line. *Right panel*: the $v(t)$ graph built live — a rising straight line, a flat top at $v_{\max}$ and a falling straight line — with the **area under it shaded**, and a running total of the distance covered. The three phase boundaries $t_1$, $t_2$ and $t_3$ are drawn as vertical dashed lines and labelled.

**What is graphed.** Velocity versus time, with the shaded area = distance travelled; and the cumulative distance as a running number in the read-out.

**Analytic comparison that must be shown.** Two read-outs side by side: `t_total (numerical, integrated with dt = 0.001 s) = {t_num} s` and `t_total (analytic, t3 = (L + 3vmax²/4a)/vmax) = {t_ana} s`, with the badge `relative difference < 1e−3 ✔`. A third line reports the *distance* recomputed from the shaded area and checks it equals $L$ to within $10^{-3}$. A warning must appear when the cruise phase vanishes, i.e. when $L < \tfrac{v_{\max}^2}{2a} + \tfrac{v_{\max}^2}{2a_{\text{brake}}}$ — in that regime the profile is triangular and the analytic formula for $t_3$ no longer applies (the simulation shows the triangular case and the badge says "triangular profile — analytic formula not applicable").

**Interpretation text.** "The fastest strategy is always to accelerate as hard as possible, hold the speed limit, then brake as late as possible. The area under the $v(t)$ graph is the distance; making the graph as wide as possible while keeping its area fixed is what minimises the time. Halve the speed cap and the trip takes roughly twice as long, because the distance is then dominated by the slow cruise."

**Which exercises/exam questions it illustrates.** Ch.3 Problem 9 (RC car, 500 m, $a = 1.00$ m/s², braking 2.00 m/s², $v_{\max} = 10$ m/s ⇒ **$t_3 = 57.5$ s**, the official answer) and Ch.3 Problem 8; December 2025 exam Q2 (two-phase constant acceleration, 1.75 m).

## 9. Exercise index

All twelve problems of the course's Chapter-3 exercise set (`Exercises and Solutions/Problems_in_chapter_3_Physics.pdf`, 13 pages) with their official answers from `Exercises_and_Solutions/Problems_in_chapter_3_solutions_Physics.pdf` (13 pages). The descriptions below are original; no exercise text is reproduced.

### 9.1 Index table

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| K3-P01a | GPS-tracked wolf: on which marked points of a $v$–$t$ graph is the velocity zero? | 2.3, 2.4 | E4, E7 | read the $v$–$t$ graph | **B** — points A, E and H | `..._Problems_in_chapter_3_Physics.pdf` p.1 / solutions p.1 |
| K3-P01b | same graph: on which marked points is the acceleration zero? | 2.4 | E7 | read the **slope** of the $v$–$t$ graph | **C** — points C and F | solutions p.1 |
| K3-P01c | same graph: over which intervals is the acceleration approximately constant? | 2.4, 2.5 | E7, E8 | constant $a$ ⇔ $v(t)$ is a straight line | **C** — intervals D–E and G–H | solutions p.1 |
| K3-P01d | same graph: at which point is the animal furthest from its start? | 2.1, 2.3 | E14, E5 | signed area under $v$–$t$ | **B** — point E | solutions p.1 |
| K3-P02 | particle starts from rest and moves rightward; which of three $v$–$t$ graphs fits the given positions? | 2.2, 2.3 | E3, E4 | finite differences on the $x$–$t$ samples | **A** (velocity rises, then constant, then falls) | solutions p.2 |
| K3-P03 | position–time graph of a car; at which of points A–E does the car slow down? | 2.2, 2.4 | E3, E7 | slope sign + curvature sign of $x(t)$ | **D and E** | solutions p.3 |
| K3-P04 | two cars approach at 88 km/h, 85 m apart, braking at 8 m/s²: crash? relative speed at impact? separation at rest? sketch $x(t)$ | 2.5, 2.7 | E11, E8, E25 | $v^2=v_0^2+2a\Delta x$, symmetry, relative motion | **no crash**; $L = 2(\ell-\Delta x) = 10.4$ m at rest; $x(t)$ are parabolas ending with a horizontal tangent | solutions p.4 |
| K3-P05 | two identical cars approach at 50.0 km/h, 100 m apart, braking at 5.00 m/s²: which statements are correct? | 2.5, 2.7 | E11, E8, E25 | same as P04, plus the stopping time | **B and H** — they stop 61.4 m apart, after 2.78 s | solutions p.5 |
| K3-P06 | car at 95 km/h sees a pedestrian 60 m ahead; reaction time 1.5 s, braking 8.0 m/s²: speed on reaching the pedestrian? | 2.5 | E11, E8, E9 | reaction leg, then braking leg, then the $v^2$ relation | **B** — 69 km/h (19.2 m/s = 69.2 km/h) | solutions p.6 |
| K3-P07 | $v$–$t$ graph from 0 to 8 s: which of seven statements are true? | 2.1, 2.4 | E14, E7 | signed areas and slopes | **A, D and E** (area 0–4 s is 25 m, not 20 m) | solutions p.7 |
| K3-P08 | two cars start from rest with the same acceleration, one 2 s late: separation at time $T$? | 2.5, 2.7 | E9, E24 | relative position from two $x(t)$ quadratics | **G** — $L = \tfrac{3}{8}aT^2$ | solutions p.8 |
| K3-P09 | RC car must cover 500 m, $a = 1.00$ m/s², braking 2.00 m/s², $v_{\max} = 10$ m/s: sketch $v(t)$ and find the total time | 2.5 | E8, E14, E29 | area of the trapezoid under $v(t)$ | $t_3 = \dfrac{115}{2} = \mathbf{57.5\ s}$ | solutions p.9 |
| K3-P10 | elastic ball thrown down from $h_0$ rebounds to $h_1$: find $v_0$ | 2.5, 2.6 | E11, E18, E28 | kinematics on both legs + elastic-bounce condition | **D** — $v_0 = \sqrt{2g(h_1-h_0)}$ | solutions p.10 |
| K3-P11 | vertical jump of height $h$: what fraction of the jump is spent above $y = h/2$? | 2.6 | E17, E19 | times from the apex | **70.7 %** ($1/\sqrt{2}$) | solutions p.11–12 |
| K3-P12a | stone dropped down a straight tunnel through the Earth: speed at the centre if $g$ is taken as constant | 2.5, 2.6 | E11 | $v^2 = 2gR$ | $v = \sqrt{2gR}$ | solutions p.13 |
| K3-P12b | same, with $a = -\tfrac{x}{R}g$: speed at the centre | 2.3, 2.5 | E7, E15, E27 | $a\,dx = v\,dv$, integrate | $v = \sqrt{gR}$ | solutions p.13 |

**Exam-derived items with no exercise-sheet counterpart** (kept here so the exercise index is complete for revision purposes). Every row below is a real exam question; the official answer is the one printed in that paper's key, and the descriptions are original. See §11 for the per-paper breakdown.

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| EX-2024-Q3 | a $v$–$t$ graph is given and the body starts at $x = 10.0$ m: find $x$ at $t = 10$ s | 2.3, 2.4 | E14 | signed area under the $v$–$t$ graph **plus** $x(0)$ | **I** — $x = 68.0$ m (the area alone is 58.0 m, option G) | `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` Q3 / `..._Answers_pdf.txt` Q3 |
| EX-2024-Q4 | six panels each show a velocity arrow and an acceleration arrow: in which panels does the car turn? | 2.4, 2.7 | E7, E24 | the car turns only where $\vec a$ has a component perpendicular to $\vec v$ (braking alone only changes the speed, so it does not turn the car) | **C, D, E, F** | `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` Q4 / `..._Answers_pdf.txt` Q4 |
| EX-2025-Q4 | a ball is thrown vertically up from the ground at 50 m/s; at the same instant a second ball is dropped from 100 m above it: at what height do they meet? | 2.6 | E9, E17 | two vertical motions with a common time; $50t = 100$ gives $t = 2.00$ s | **I** — $h = 80.4$ m | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` Q4 / `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt` Q4 |
| EX-2025-Q5 | a boat takes time $T$ downstream over a stretch $L$ and $2T$ upstream over the same stretch: find its speed relative to the water | 2.7 | E11, E24 | $L = (v+v_0)T = (v-v_0)\,2T$ | **B** — $v = 3v_0$ | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` Q5 / `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt` Q5 |
| EX-2024D-Q1 | a car brakes from $t = 2$ s to a stop at $t = 8$ s and an $a$–$t$ graph is given: find $v$ at $t = 0$ | 2.4, 2.5 | E7, E8 | signed area under the $a$–$t$ graph over the braking window | **H** — $v = 9$ m/s | `..._202412_Exam_pdf.txt` Q1 / `..._202412_Answers_pdf.txt` Q1 |
| EX-2025D-Q2 | from rest: $a = 1.00$ m/s² for 1.00 s, then $a = 0.500$ m/s² for 1.00 s: distance travelled in 2.00 s | 2.5 | E8, E9 | area under the piecewise $a$–$t$ graph (no key published; derived) | **E** — $s = 1.75$ m | `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` Q2 — **no key in the workspace** |
| EX-2019-Q1 | the GPS-tracked wolf: on which marked points of the $v$–$t$ graph is the velocity zero? | 2.3, 2.4 | E4, E7 | read the **value** of the curve | **B** — points A, E and H | `Exams_201905_English_Exam_pdf.txt` Q1 / `Exams_201905_English_Answers_pdf.txt` Q1 |
| EX-2019-Q3 | the same wolf graph: over which intervals is the acceleration approximately constant? | 2.4, 2.5 | E7, E8 | constant $a$ ⇔ $v(t)$ is a straight line (not a horizontal one) | **C** — intervals D–E and G–H | `Exams_201905_English_Exam_pdf.txt` Q3 / `Exams_201905_English_Answers_pdf.txt` Q3 |
| EX-2019-Q4 | the same wolf graph: at which point is the animal furthest from its start? | 2.1, 2.3 | E14, E5 | largest accumulated area under the $v$–$t$ curve | **B** — point E | `Exams_201905_English_Exam_pdf.txt` Q4 / `Exams_201905_English_Answers_pdf.txt` Q4 |

**A cross-reference, not a duplicate.** *Summer Test 2024 Q1* (a stone thrown up from $1.60\pm0.05$ m at $4.20\pm0.05$ m/s with $g = 9.82\pm0.01$ m/s²; find the time until it hits the ground, key **I** = $1.141\pm0.011$ s) is filed under `uncertainties` in the central index, because the tested skill is the uncertainty propagation and not the kinematics. It is **not** repeated here as an exercise of this topic; §11.1 of this brief and the website's exam table both say so where they mention it.

### 9.2 Worked solution guide

#### Basic — K3-P04: two cars braking head-on

*Recognition.* Two objects approach along one line; each has a speed and a braking deceleration; you must decide whether they collide.

*Method.* $v^2 = v_0^2 + 2a\Delta x$ with $v = 0$ gives the braking distance of one car. By symmetry each car must cover $\ell = 85/2 = 42.5$ m of the gap.

*Solution.*
1. $v_0 = 88/3.6 = 24.44$ m/s; $a = -8$ m/s².
2. $\Delta x = \dfrac{v^2-v_0^2}{2a} = \dfrac{0 - 24.44^2}{2(-8)} = \dfrac{-597.3}{-16} = 37.3$ m.
3. $37.3\ \text{m} < 42.5\ \text{m} \Rightarrow$ **no crash**.
4. Residual separation: $L = 2(42.5 - 37.3) = \mathbf{10.4}$ m.
5. Sketch: two concave-down parabolas in one $x$–$t$ diagram, each flattening (horizontal tangent) at its stopping time.

*Verification.* $\Delta x$ has dimension m ✔; a car at 88 km/h stopping in 37 m at 8 m/s² needs $t = 24.44/8 = 3.06$ s, and the mean-speed check gives $\tfrac12(24.44)(3.06) = 37.4$ m ✔.

*Common mistakes.* Using $+8$ for $a$; forgetting to halve the 85 m; reporting the *relative* closing distance as 74.6 m against a gap of 85 m (correct, but the students' wrong answers usually forget the doubling).

*Exam link.* Ch.3 P04, P05, P06; **Dec 2024 exam Q1**; **May 2017 Q1–Q2**; **Aug 2017 Q1**; **May 2020 Q1**.

#### Standard — K3-P06: reaction time plus braking

*Recognition.* A driver sees a hazard, reacts after a delay, then brakes. The distance budget must be split into two legs.

*Method.* Leg 1 (reaction): $x_R = v_0 t_R$ at constant speed. Leg 2 (braking): $v_B^2 = v_0^2 + 2a_B(L - x_R)$. If the braking distance exceeds the remaining distance, the car stops short.

*Solution.*
1. $v_0 = 95/3.6 = 26.39$ m/s; $L = 60$ m; $t_R = 1.5$ s; $a_B = -8.0$ m/s².
2. Reaction leg: $x_R = 26.39 \times 1.5 = 39.59$ m.
3. Remaining distance: $L - x_R = 60 - 39.59 = 20.41$ m.
4. $v_B^2 = 26.39^2 + 2(-8.0)(20.41) = 696.4 - 326.6 = 369.8$, so $v_B = 19.23$ m/s $= 69.2$ km/h.
5. Alternative route (the official solution's): $20.41 = 26.39\,t - 4.0\,t^2 \Rightarrow t = 0.895$ s, then $v = 26.39 - 8.0(0.895) = 19.23$ m/s.
6. Answer **B** (69 km/h) — the car does reach the pedestrian, still doing 69 km/h.

*Verification.* Braking distance needed = $26.39^2/16 = 43.5$ m, but only 20.41 m remain ⇒ the car cannot stop in time ✔; the speed 19.23 m/s is between 0 and 26.39 m/s ✔.

*Common mistakes.* Omitting the reaction distance entirely (would give $v_B = \sqrt{26.39^2 - 2(8)(60)} < 0$ — impossible, a sign that something is wrong); treating the reaction as part of the braking.

*Exam link.* Ch.3 P06; **Dec 2024 exam Q1**; **May 2020 exam Q1**; **Exam training 2025 Q2**.

#### Hard — K3-P10: elastic bouncing ball

*Recognition.* A ball is thrown down from a height, bounces elastically, and rises to a greater height. Find the launch speed. The trap is that the ball is not in free flight for the whole motion.

*Method.* Two separate constant-acceleration legs (down and up), joined by the elastic-bounce condition (equal speeds).

*Solution.*
1. Upward positive; ground at $y = 0$; $a = -g$; $v_0$ is the (downward) launch speed, so $v_0 < 0$ with this convention, or keep $v_0$ as a magnitude and set the launch velocity to $-v_0$.
2. Falling leg, from $y = h_0$ to $y = 0$: $v_{\text{before}}^2 = v_0^2 + 2g h_0$. *(The official solution writes this as $v_{\text{before}}^2 = v_0^2 - 2g(0-h_0)$, which is the same statement.)*
3. Rising leg, from $y = 0$ to $y = h_1$: $v_{\text{after}}^2 = 2g h_1$.
4. Elastic bounce: $v_{\text{before}} = v_{\text{after}}$ ⇒ $v_0^2 + 2g h_0 = 2g h_1$ ⇒ $v_0^2 = 2g(h_1-h_0)$.
5. $\boxed{v_0 = \sqrt{2g(h_1-h_0)}}$ — **option D**.

*Verification.* With $h_0 = 1.0$ m and $h_1 = 3.0$ m and $g = 9.81$: $v_0 = \sqrt{2(9.81)(2.0)} = 6.26$ m/s. Check leg 2: $v_{\text{before}}^2 = 6.26^2 + 2(9.81)(1.0) = 39.2 + 19.6 = 58.8$; check leg 3: $v_{\text{after}}^2 = 2(9.81)(3.0) = 58.9$ ✔ (rounding).

*Common mistakes.* Treating the motion as one free fall from $h_0$ to $h_1$ and getting $v_0 = \sqrt{2g(h_1-h_0)}$ for the wrong reason (it happens to be the same expression here, but the reasoning differs — the correct route is via the two legs and the elastic condition); forgetting that only the *difference* $h_1 - h_0$ appears; assuming energy is conserved through the bounce without the problem saying so.

*Exam link.* Ch.3 P10; related to **Summer Test 2025 Q4** (two-body vertical kinematics) and **Summer Test 2024 Q1**.

#### Hard — K3-P12b: through the Earth with a position-dependent gravity

*Recognition.** The acceleration depends on position, so the constant-acceleration equations do not apply; the problem supplies the chain-rule step $a = \frac{dv}{dt} = v\frac{dv}{dx}$.

*Method.* Convert the time derivative into a position derivative, then integrate both sides with the boundary conditions $x: R \to 0$ and $v: 0 \to v$.

*Solution.* (See the full derivation in §4.12.)
1. $\displaystyle\int_{R}^{0} -\frac{x}{R}g\,dx = \int_0^v v\,dv$.
2. $-\dfrac{g}{R}\left[\dfrac{x^2}{2}\right]_{R}^{0} = \dfrac{v^2}{2}$.
3. $-\dfrac{g}{R}\left(-\dfrac{R^2}{2}\right) = \dfrac{v^2}{2} \Rightarrow \dfrac{gR}{2} = \dfrac{v^2}{2}$.
4. $\boxed{v = \sqrt{gR}} \approx 7.9$ km/s for $g = 9.81$ m/s² and $R = 6.37\times10^6$ m.

*Verification.* Compare with part (a), $v = \sqrt{2gR} \approx 11.2$ km/s: the constant-$g$ approximation overestimates by a factor $\sqrt{2} \approx 1.414$ ✔ (the true answer must be *smaller*, because gravity weakens on the way down). Units: $[\sqrt{gR}] = \sqrt{(\mathrm{m/s^2})(\mathrm{m})} = \mathrm{m/s}$ ✔.

*Common mistakes.* Integrating $a\,dx = v\,dv$ with the limits the wrong way round (sign); assuming the constant-$g$ result is the right answer for part (b); forgetting that the interior field is proportional to $x$ only for a uniform-density Earth.

*Exam link.* Ch.3 P12; bridges to **May 2017 Q3** (finding an unknown planet's gravity) and to `harmonic-motion` (the interior motion is SHM).

---

## 10. Notebook plan

**Directory.** `project/notebooks/Kinematics/` — shared with `kinematics-2d`, so **every file name must carry the `kinematics_1d_` prefix** to avoid collisions with the 2D agent.

**Primary notebook (mandatory name).** `project/notebooks/Kinematics/kinematics-1d_main.ipynb`.
> **Naming correction (2026-12-11).** This brief originally named the file
> `kinematics_1d_main.ipynb` (underscores).  CONVENTIONS.md §8 requires
> `<slug>_main.ipynb`, i.e. `kinematics-1d_main.ipynb` with a hyphen, so the
> notebook was written under the hyphenated name and a second, parallel
> implementation was produced under the underscored name.  The two were
> merged (see `project/tools/merge_kinematics_stray.py`); the unique physics
> of the parallel implementation - the bang-bang triangular profile, the
> event-driven transit time through the Earth, the December 2025 Q2 item
> and a Brent-root-finding landing time - is now in the canonical notebook.

**Existing course notebooks to reuse, and how.**

| existing notebook | cells | how to reuse it |
|---|---|---|
| `content/Kinematics_1d/Kinematics1D notebook.ipynb` | 16 (12 code) | **The primary source.** Cell 1 states the three-part stone-throw problem; cells 2–4 solve it with `sympy` (`Eq`, `solve`, `Rational`), one cell per part, with the substitution pattern `eq.subs({a:-g, y1:h, y2:0})` and the "print the general solution, then select the proper root" discipline. Cells 5–10 handle a piecewise-defined cyclist velocity with `numpy` and list comprehensions. Cells 11–15 carry a third problem. **Extend and rewrite** rather than copy: keep the sympy root-selection idiom and the piecewise-velocity idiom, add the USER INPUTS block, the required section order, the three plots and the self-check block. Note that its stored outputs are `[display_data image, 0 b64 chars]` placeholders — the original notebook's LaTeX rendering is not recoverable from the dump, so the rewritten notebook must render its own `display()` output. |
| `Unfilled Notebooks/Kinematics1D notebook.ipynb` | 16 (12 code) | Byte-identical to the above after stripping the stored stdout (verified by diff). It is the **student template**: the rewritten main notebook should keep the same three problems and their order, with the outputs removed and the USER INPUTS block inserted, so that a student can work through it. Suggested name: `kinematics_1d_exercises.ipynb`. |
| `content/Kinematics_1d/Numpy notebook.ipynb` | 21 (11 code) | A numpy primer (arrays, element-wise ops, `linspace`, slicing, boolean masks, statistics). **Keep as a shared numpy primer**, but give it a topic-specific name `kinematics_1d_numpy_primer.ipynb` and add a short section showing that the same array operations implement the kinematics helpers (e.g. building the $v(t)$ array and taking `np.trapezoid`). Do not duplicate it wholesale in the main notebook — link to it instead. |
| `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` | 27 (14 code) | Contains a reusable **uncertainty-propagation** routine. Reuse it (or a copy of its quadrature helper) for the Summer Test 2024 Q1 reconstruction and for the "which input dominates?" comparison question. |
| `Notebooks/Physics_Winter_Exam_2024-a-Carl_Johan.ipynb` | 4 (2 code) | An exam drill for the Winter 2024 paper. Review only; mine it for the December 2024 Q1/Q5 wording if useful. |

**Required notebook sections (in the order mandated by `CONVENTIONS.md` §8).**

1. **Title + Introduction** — what 1D kinematics is; the learning objectives taken from the F2026 deck (*"Forstå hvordan position, forskydning og middelhastighed kan beskrive retlinet bevægelse; forstå forskellen på øjeblikkelig og middelhastighed samt forskellen på hastighed og fart; forstå hvad acceleration er; løse problemer for objekter der bevæger sig med konstant acceleration, f.eks. frit fald"*); the five kinematic equations; the link to `../../web/topics/kinematics-1d/index.html`.
2. **Theory and mathematical background** — position/displacement, average and instantaneous velocity, acceleration, the graph relationships, the five constant-$a$ equations, free fall $a = -g$; a `sympy`-based symbolic check that all five equations are mutually consistent (solve E8 for $v$, substitute into E9, recover E11).
3. **Imports and configuration** — `import numpy as np`, `matplotlib.use("Agg")` **before** `import matplotlib.pyplot as plt`, `from scipy.integrate import solve_ivp`, `import sympy as sp`, `import uncertainties` (already installed), constants `G_EARTH = 9.81`, `G_MOON = 1.62`, `R_EARTH = 6.371e6`.
4. **USER INPUTS** — a clearly delimited block near the top, in the exact style required by the conventions:

   ```python
   # ============================================================
   # USER INPUTS  — edit these values and re-run this cell
   # ============================================================
   x0   = 0.00     # initial position            [m]
   v0   = 4.20     # initial velocity (up = +)   [m/s]
   a    = -9.81    # constant acceleration       [m/s^2]
   y0   = 1.60     # release height above ground [m]
   g    = 9.81     # gravitational acceleration  [m/s^2]
   L    = 500.0    # track length                [m]
   v_max = 10.0    # speed cap                   [m/s]
   a_acc = 1.00    # acceleration                [m/s^2]
   a_brake = 2.00  # braking deceleration        [m/s^2]
   t_end = 5.0     # simulation end              [s]
   dt   = 0.001    # time step                   [s]
   # ============================================================
   ```
5. **Calculations and solution** — implement the five equations, the free-fall solution with both roots, the braking distance, the trapezoid area, the RC-car profile, the uncertainty propagation; print the intermediate values; `assert` the physical constraints.
6. **Visualisations** — (a) $x(t)$, $v(t)$ and $a(t)$ on one time axis for a configurable $v_0$, $a$; (b) the $v$–$t$ curve **with the area shaded** to show that the area equals the displacement; (c) the free-fall $y(t)$ parabola with the analytic curve overlaid on a numerically integrated one; (d) the RC-car $v(t)$ trapezoid with the three phases shaded and the area annotated with the distance. Every plot: title, axis labels **with units**, legend, grid, `constrained_layout`.
7. **Interpretation** — what the numbers mean; how the answer changes when $v_0$ flips sign; the "hanging" fraction of the jump; the mass-independence of $g$.
8. **Additional experiments** — (i) set $v_0 < 0$ and $a > 0$ and observe that the speed decreases; (ii) change $g$ to the Moon value; (iii) reduce $v_{\max}$ and watch the trip time grow.
9. **Exercise applications** — K3-P04, K3-P06, K3-P10, K3-P11, K3-P12b and the two exam items (Summer Test 2024 Q1, 2025 Q4), each with a link to the topic website section and the relevant calculator.

**Reusable helper functions (write once, in the imports/configuration cell).**

```python
def position_const_accel(x0, v0, a, t):        # E9
    return x0 + v0*t + 0.5*a*t**2

def velocity_const_accel(v0, a, t):            # E8
    return v0 + a*t

def free_fall_roots(y0, v0, g):                # both roots of 0 = y0 + v0 t - 0.5 g t^2
    disc = v0**2 + 2*g*y0
    return (v0 + np.sqrt(disc))/g, (v0 - np.sqrt(disc))/g

def braking_distance(v0, a_brake):             # E11 with v = 0
    return v0**2 / (2*a_brake)

def displacement_from_v(t_arr, v_arr):         # signed area, E14
    return np.trapezoid(v_arr, t_arr)

def integrate_free_fall(y0, v0, g, t_end, dt): # velocity Verlet, returns (t, y, v)
    ...

def propagate_uncertainty(func, inputs, sigmas):  # finite-difference quadrature
    ...
```

**Self-check section (a PASS/FAIL summary is mandatory).** Each line asserts a physically expected result against an analytic value:

| # | assertion | expected value | tolerance |
|---|---|---|---|
| 1 | numerical free-fall time from rest vs $\sqrt{2h/g}$ | 1.6090 s for $h = 12.7$ m, $g = 9.81$ m/s² | relative < $10^{-6}$ |
| 2 | numerical free-fall height vs $y_0 - \tfrac12 g t^2$ at $t = 1$ s | $y = 12.7 - 4.905 = 7.795$ m | absolute < $10^{-9}$ m |
| 3 | trapezoid area under $v(t)$ vs $x(t)-x_0$ | equal | absolute < $10^{-12}$ m |
| 4 | $v^2 = v_0^2 + 2a\Delta x$ vs direct computation of $v$ | equal | relative < $10^{-12}$ |
| 5 | the two quadratic roots for $y_0 = 1.60$, $v_0 = 4.20$, $g = 9.82$ | $t_+ = 1.141$ s, $t_- = -0.286$ s | relative < $0.1\%$ (the official Summer Test 2024 Q1 answer) |
| 6 | braking distance for $v_0 = 24.44$ m/s, $a = 8.00$ m/s² | 37.3 m (official K3-P04 value) | relative < $0.5\%$ |
| 7 | speed on reaching the pedestrian (K3-P06) | 19.2 m/s = 69.2 km/h (official) | relative < $0.5\%$ |
| 8 | two-ball meeting height (Summer Test 2025 Q4) | 80.4 m (official key) | relative < $0.1\%$ |
| 9 | measured lunar gravity $2(1.60)/1.41^2$ | 1.61 m/s² ≈ 1.6 m/s² (deck answer) | relative < $0.5\%$ |
| 10 | fraction of a jump spent above $h/2$ | $1/\sqrt{2} = 0.7071$ (official K3-P11) | relative < $0.1\%$ |
| 11 | RC-car total time for 500 m (K3-P09) | 57.5 s (official) | relative < $0.5\%$ |
| 12 | speed at the Earth's centre | $\sqrt{gR} = 7.91\times10^3$ m/s (K3-P12b) | relative < $0.5\%$ |
| 13 | elastic bounce: $v_0$ for $h_0 = 1.0$, $h_1 = 3.0$ m | 6.26 m/s | relative < $0.5\%$ |
| 14 | sympy: the symbolic roots of the ground quadratic equal the numeric roots | identical | exact |

**Notebook execution.** `.venv/bin/python -m jupyter nbconvert --to notebook --execute --stdout --ExecutePreprocessor.timeout=300 project/notebooks/Kinematics/kinematics-1d_main.ipynb` must complete without error and print a PASS for every assertion.

## 11. Examination relevance

### 11.1 What the course overview says about the exam format

The course has **one final grade**, assembled from three components (from the F2026 "prior lecture" deck, *Fysik PG 10060, Forårs-forelæsning #1*, by **Alexander Bagger, Lektor, DTU Fysik**):

> *"Der er én endelig karakter. Der er ingen karakterer for de enkelte komponenter. Den er baseret på en sommer to-timers skriftlig test (20 %), fire laboratorierapporter (20 %), og en sidste fire timers skriftlig eksamen (60 %) om vinteren."*
> *"Den skriftlige prøve og eksamens format er multiple choice."*

The F2026 schedule table confirms the two written components: **02/06 — "Alle — Del-eksamen (2 h, MC, 20 %)"** and the winter exam. Across the papers I read, the format is: **MCQ only, all aids allowed except internet, no internet access**, with the paper in Danish and English. Two important differences between the papers:

- **Summer test (May 2024):** 14 MCQ, 2 hours, and **incorrect answers lower the assessment** (negative marking), while *"Do not know"* is neutral.
- **Summer test (June 2025), both variants:** 15 MCQ (`10060 Fysik (PG) Physics (PF) 20250602 - Copy.pdf`) or 25 MCQ (`202506 - Exam - Copy.pdf`, sharing Q1–Q13 with the shorter paper) — and *"Forkerte svar trækker ikke ned i bedømmelsen"* (no negative marking).
- **Winter exams (Dec 2024, Dec 2025):** 4 hours, 26 and 24 MCQ respectively, **no negative marking**, *"Partially correct answers will contribute positively to the evaluation"*, and some questions have several correct options.

### 11.2 Questions per paper — counted from the exam text files

I counted every 1D-kinematics question myself, in the extracted text of each paper (file names as they appear in `project/extracted/text/`). "Core" = the question is *about* 1D kinematics; "in-context" = the physics is 1D kinematics but the question is officially filed under another topic.

| Paper | Date / length | Core 1D-kinematics questions | In-context | Count |
|---|---|---|---|---|
| **Summer Test 2024** — `Exam_Physics_(PF)_Summer_2024.pdf` | Thu 23 May 2024, 2 h, 14 MCQ, negative marking | **Q3** ($v$–$t$ graph → $x$ at $t=10$ s; key **I** = 68.0 m), **Q4** (six $\vec v$/$\vec a$ panels — in which does the car turn; key **C, D, E, F**) | **Q1** (stone thrown up, $h = 1.60\pm0.05$ m, $v_0 = 4.20\pm0.05$ m/s, $g = 9.82\pm0.01$ m/s² → time to hit the ground; key **I** = $1.141\pm0.011$ s), **Q2** (rank $\delta t(h)$, $\delta t(v)$, $\delta t(g)$; key **B, C, E**) — filed under `uncertainties` | **4** |
| **Summer Test June 2025** — `10060 Fysik (PG) Physics (PF) 20250602 - Copy.pdf` (15 MCQ) and the 25-MCQ variant `202506 - Exam - Copy.pdf` (Q1–Q13 identical) | 2 h, no negative marking | **Q4** (ball up at 50 m/s + ball dropped from 100 m → meeting height; key **I** = 80.4 m), **Q5** (boat: time $T$ downstream, $2T$ upstream over $L$; find $v/v_0$; key **B** = $3v_0$), **Q6** (bird's vertical acceleration $a_y$ vs time; key **C**) | **Q9** (curling stone → $\mu_k$; key **A** ≈ 0.01) — filed under `forces` | **3** (+1) |
| **Winter exam, December 2024** — `202412 - Exam.pdf` | Sat 14 Dec 2024, 4 h, 26 MCQ, no negative marking, partial credit | **Q1** (car braking from $t=2$ s to a stop at $t=8$ s, $a$–$t$ graph given → $v$ at $t=0$; key **H** = 9 m/s), **Q5** (block on a rough table with a hanging mass — which of six $a$–$t$ graphs?; key **D**) | — | **2** |
| **Winter exam, December 2025** — `10060 Fysik (PG) Physics (PF) 20251222.pdf` | Mon 22 Dec 2025, 4 h, 24 MCQ, no negative marking, partial credit | **Q2** (from rest, $a = 1.00$ m/s² for 1.00 s then $a = 0.500$ m/s² for 1.00 s → distance in 2.00 s; **1.75 m**, option E) | **Q3** (direction of the *average acceleration* between two velocity vectors; eight directional options) — uses vectors, so it is borderline with `kinematics-2d` | **1** (+1 borderline) |
| **Exam training paper 2025** — `Exam_training_Physics_PF_10060_2025.pdf` (20 Q) and its Danish twin `Eksamenstræning_Fysik_PG_10060_2025.pdf` (same 20 Q) | — | **Q2** (car off the road at 220 km/h, stops 4.60 s after first contact, constant $a$ → distance travelled), **Q3** (the same $v$–$t$ graph → $x$ at $t=10$ s as Summer Test 2024 Q3) | **Q13** (raindrop from 1 km slowed by air resistance → heating; kinematics + energy) | **2 per language version** |
| **Physics 1 / 10018 papers (older, English)** | | | | |
| May 2017 — `201705 English - Exam.pdf` (15 MCQ) | 20 May 2017, 4 h | **Q1** (from a $v$–$t$ graph, which $a$–$t$ graph?), **Q2** (car: when is average velocity equal to the mean of the initial and final velocities? — exactly when $a$ is constant) | **Q3** (astronaut finding an unknown planet's gravity from orbital motion), **Q11/Q12** (bullet maximum height) | **2** |
| Aug 2017 retake — `201708 English - Exam.pdf` (14 MCQ) | Aug 2017 | **Q1** (car accelerates with constant $a$, then brakes to a stop) | — | **1** |
| May 2019 — `201905 English - Exam.pdf` | May 2019 | **Q1, Q3, Q4** = the **wild wolf with a GPS tracker** — *the same figure and the same three sub-questions as Ch.3 Problem 1* | — | **3** |
| May 2020 — `202005 English - Exam.pdf` | May 2020 | **Q1** (car at constant velocity, driver distracted, then brakes), **Q2** (Moon position at two times → average velocity vector) | **Q8** (which extra assumptions are needed to model a thrown ball?), **Q10** (dog catching a thrown ball → trajectory) | **2** (+2) |

**Totals for the current 10060 course papers (2024 and 2025, the four papers above the divider):** **10 questions out of 78 MCQ items** (14 + 15 + 26 + 24 = 79 items, of which 1 is the administrative language question in each summer paper) touch 1D kinematics — **6 core** (Summer Test 2024 Q3–Q4; Summer Test 2025 Q4–Q6; Dec 2024 Q1, Q5; Dec 2025 Q2) and **4 in-context** (Summer Test 2024 Q1–Q2). In the older Physics-1 papers a further **8** 1D-kinematics questions appear, including the wolf problem that is literally the Chapter-3 exercise set.

A `Combined exams and solutions.pdf` in `Exercises and Solutions/` is a student-compiled answer booklet covering 2017a, 2017b, 2019, 2024, 2020 and 2025; it confirms several keys (2024 Q11 "The correct diagram is C"; 2025 Q8 "a = 20/2 = 10 m/s"; 2025 Q9 "$\mu \approx 0.01$"; 2025 Q10 "80.4 N"; 2025 Q11 "3 m/s").

**Cross-check with the orchestrator's exam analysis.** `project/docs/exams/exams-2024-2025.md` classifies the 2024 and 2025 summer papers as `kinematics-1d`: **2 questions in 2024 (Q3, Q4) and 3 in 2025 (Q4, Q5, Q6), total 5**, with the note that 2025 Q5 (relative motion) is filed here rather than under `kinematics-2d`. My own count reproduces that exactly for the two summer papers (2 + 3 = 5) and adds the two December papers, which that document does not cover.

### 11.3 Recurring question types

1. **Read a graph and extract a number** — position from a $v$–$t$ graph (area), acceleration from a $v$–$t$ graph (slope), acceleration from an $x$–$t$ graph (curvature), velocity from an $a$–$t$ graph (area). *Appears in every paper examined* (Summer Test 2024 Q3, Summer Test 2025 Q6, Dec 2024 Q1 and Q5, Dec 2025 Q3, training paper Q3, May 2017 Q1, May 2019 Q1/Q3/Q4).
2. **Multi-step constant-acceleration calculation with a numerical answer** — usually "throw/drop something and find a time, a height or a speed", with the answer offered as a list of numerical values plus "Do not know". *Summer Test 2024 Q1, Summer Test 2025 Q4, Dec 2025 Q2, training paper Q2.*
3. **Braking / stopping distance** — the "will they crash?" family. *Dec 2024 Q1, training paper Q2, May 2017 Q2, Aug 2017 Q1, May 2020 Q1.*
4. **Relative motion in 1D** — one object measured from another, usually with a *ratio* answer. *Summer Test 2025 Q5 (boat, $v = 3v_0$).*
5. **Conceptual discrimination of signs** — which statements about $v$ and $a$ are true; whether "turning" requires $a \perp v$. *Summer Test 2024 Q4, Dec 2025 Q3, and the lecture's live Vexox polls.*
6. **Dimensional analysis / natural scales** — pick the correctly dimensioned expressions without doing arithmetic. *Summer Test 2024 Q6, Dec 2024 Q3, May 2020 Q8.*

### 11.4 The traps that actually cost marks

1. **Taking the discarded quadratic root.** The −0.286 s option in Summer Test 2024 Q1 exists precisely for students who mishandle the sign of $v_0$. *The key is I, $t = 1.141 \pm 0.011$ s.*
2. **Confusing "constant acceleration" with "constant velocity".** The wolf problem (May 2019 Q1/Q3/Q4 and Ch.3 P01) separates the three cases: $v = 0$ (A, E, H), $a = 0$ (C, F), $a$ constant (D–E, G–H).
3. **Sign of $v$ versus sign of $a$.** The lecture's own live polls show this is the *single most-missed* concept in the topic: on *"negative velocity, positive acceleration"* only **34.29 %** of the class answered correctly while **52.86 %** chose the wrong option; on the companion $x(t)$ question **38.46 %** were right and **53.85 %** wrong.
4. **Reading the exam's $g$.** The papers use **9.82 m/s²** (Summer Test 2024 Q1; Dec 2024 Q4; Dec 2025 Q8), while the F2026 kinematics deck writes $g = 9.82$ m/s² in the free-fall slide and `CONVENTIONS.md` defaults to 9.81 m/s². Read the number in the problem.
5. **km/h versus m/s.** Every braking question in the course (K3-P04, P05, P06) is stated in km/h; the official solutions convert to 24.4, 13.9 and 26.4 m/s.
6. **Unit mismatches between the answers.** Dec 2024 Q2's options are all in seconds (the correct $\delta\bar v$ is a speed, the paper's options are mangled) — a dimensional check catches it. Dec 2024 Q6 offers an acceleration/length ratio as a time.
7. **Ignoring the "Do not know" option.** Every paper has one; it is *neutral* in the 2024 summer test, so there is never a penalty for using it when genuinely unsure.

### 11.5 What to revise first

1. **The graph trio** ($x$–$t$ → $v$–$t$ → $a$–$t$) and the area/slope/curvature rules. This is the single highest-yield revision item: it is the *only* mechanism needed for 6+ of the questions I counted, and it is the mechanism behind every graph-based question in every paper.
2. **The sign logic**: speeding up ⇔ $\vec v \cdot \vec a > 0$. The lecture poll data show the class is weakest exactly here.
3. **The five constant-$a$ equations and how to choose between them** (has time? has distance? need $v$? need $x$?), plus the three *rearrangements* the exercise set actually asks for: $\Delta x = (v^2-v_0^2)/(2a)$, $t = (v-v_0)/a$, and the quadratic for $t$.
4. **Braking-distance problems with unit conversion** — one drill on the "two cars, halve the gap" symmetry trick.
5. **Free fall with an upward-positive axis**, including the two-root quadratic and the "which root is physical" discipline.
6. **Dimensional analysis** as a zero-arithmetic way to eliminate MCQ options.

---

## 12. Uncertainties and open questions

1. **The value of $g$ used by the course is not uniform.** `CONVENTIONS.md` says the course slides use **9.81 m/s²** and that some problems state 9.82; the F2026 kinematics deck's free-fall slide explicitly prints **$g = 9.82$ m/s²**; the Summer Test 2024 paper, the December 2024 paper (Q4) and the December 2025 paper (Q8) all state **9.82 m/s²**. **Recommendation adopted here:** `g` is an *input* in every calculator, simulation and notebook, defaulting to 9.81 m/s², and every quoted number states which value was used. The one place this bites is the moon example, where $g_M = 2(1.60)/1.41^2 = 1.610$ m/s² regardless of $g_\oplus$, so no ambiguity arises there.
2. **The textbook attribution needed correcting.** `CURRICULUM.md` implies *Fundamentals of Physics* Ch. 3 for kinematics, but the F2026 deck states *"Lærebog: University Physics Vol. 1"* and the course plan lists *"Uge 1: Kinematik 1D (Kap. 3)"*. In Young & Freedman, **Ch. 3 = "Motion Along a Straight Line"** and Ch. 4 = "Motion in Two and Three Dimensions", which matches the F2026 schedule (05/02 → Kap. 3 *Bevægelse i 1D*; 12/02 → Kap. 4 *Bevægelse i 2D & 3D*) and explains the exercise sheet's name `Problems_in_chapter_3_Physics.pdf`. I have used **University Physics Vol. 1, Chapter 3** in the header. *Uncertain:* whether the course additionally uses Halliday anywhere for this topic — the exercise sheet does not say.
3. **Two different June-2025 papers exist.** `10060 Fysik (PG) Physics (PF) 20250602 - Copy.pdf` has **15** MCQ; `202506 - Exam - Copy.pdf` (with the answer key that lists Questions 2–25) has **25** MCQ. They share Q1–Q13 but differ from Q14 onwards (the 15-Q paper's Q14 is the work-scaling question; the 25-Q paper's Q14 is boiling water, and Q16–Q25 are thermodynamics and electromagnetism). Both carry the same date and the same "no negative marking" statement. I have reported the kinematics-1d content as **3 questions, which is identical in both versions**. *Uncertain:* which of the two is the official summer test for 2025 — possibly the 25-Q version is the full paper and the 15-Q version a subset.
4. **Question counts in the older papers.** My stem-counting script found **19** question blocks in `201905 English - Exam.pdf` and **18** in `202005 English - Exam.pdf`, whereas `CURRICULUM.md` records 12 and 14 respectively. The extra blocks are almost certainly *continuation* items printed as separate "Question N" headers (the 2024 paper does this explicitly: *"Question 9. [Continuation of previous question]"*). The kinematics-1d counts I give for 2019 and 2020 (3 and 2) are counts of *kinematics* questions, not of total items, and are unaffected by this ambiguity.
5. **Figures did not extract.** The $v$–$t$ graphs of Ch.3 Problems 1, 2, 3 and 7, the $x$–$t$ graph of Problem 3, the $a$–$t$ graph of December 2024 Q1, the $\vec v/\vec a$ panels of Summer Test 2024 Q4, the eight $a_y$ graphs of Summer Test 2025 Q6 and the eight directions of December 2025 Q3 are all images that `pdftotext` could not reproduce. The *answers* and the *official solution text* were extracted and are quoted above; the *shapes* are not, so the website agent must not fabricate a specific graph. For December 2024 Q1 the key (**H**, $v = 9$ m/s) implies $\int_2^8 a\,dt = -9$ m/s, which a constant $a = -1.5$ m/s² reproduces; **that constant value is inferred from the key, not read from the figure**, and is flagged as such.
6. **Problem 12a's "constant $g$" baseline.** The official solution gives $v = \sqrt{2gR}$ for part (a) but does not evaluate it numerically, so no value for $R$ is stated in the course material; I used $R = 6.371\times10^6$ m (standard Earth mean radius) when quoting $7.91$ km/s for part (b), and flagged that this is external.
7. **Problem 12b assumes a uniform-density Earth.** The supplied $a = -\tfrac{x}{R}g$ is the uniform-density result; the real Earth is denser at the centre. The official solution accepts the given law, so the brief does too, but the SHM connection to `harmonic-motion` is a consequence of that assumption.
8. **The Ch.3 Problem 9 cruise phase.** The official algebra yields $t_3 = 57.5$ s, from which the cruise phase lasts 42.5 s. That is consistent, but the official solution never states the phase durations explicitly; they are derived here and marked as such.
9. **The Ch.3 Problem 7 graph.** The official solution's area decomposition ("two triangles and one rectangle", 25 m over 0–4 s, peak 10 m/s at $t = 2$ s, 5 m/s over 2–4 s) is quoted directly, but the *shape* of the curve between 4 s and 8 s is not described in the text. The $v = +5$ m/s over 4–5 s (used to reject option F) and the $-5$ m/s over 6–8 s (used for option D) come from the official solution's own arithmetic, so the reconstruction is consistent with the key but the figure itself was not seen.
10. **The "wild wolf" problem is two problems.** The May 2019 exam and the Chapter-3 exercise sheet share the same scenario and the same three sub-questions. *Inferred:* the exercise sheet was built from the 2019 exam (or vice versa). Both are cited separately.
11. **Lecture attribution.** The course-introduction deck is dated **Tuesday 03/02-2026** and presented by **Mayank Jain**; the "prior lecture" deck (*Forårs-forelæsning #1 — Introduktion, kursus indhold og kinematik 1D*) is by **Alexander Bagger, Lektor, DTU Fysik**. The F2026 schedule table lists the kinematics block against **19/02** in one table and **05/02** in another (the 05/02 row is the Ch. 3 *Bevægelse i 1D* lecture). The two dates are therefore both plausible; the header lists **05/02** as the chapter-3 lecture and mentions 19/02 as the row that names the chapter. *Uncertain:* which deck was actually presented on which date in which semester.
12. **The Danish deck's "12 g t²" typo.** The free-fall slide writes $y = 12{,}7 - 12 g t^2$, which is inconsistent with $\tfrac12 g t^2$ for any physical $g$. The intended form is $y = 12{,}7 - \tfrac12 g t^2 = 12{,}7 - 4{,}905 t^2$. Flagged here so that no agent copies the literal "12".
13. **No `uncertainties` content is developed here**, although Summer Test 2024 Q1–Q2 are 1D kinematics *with* uncertainties. The propagation shown in §5.4 is included only because it is needed to reproduce that exam answer; the general topic belongs to the `uncertainties` brief.
14. **Exam statistics are limited to the papers I read.** Counts are given only for: Summer Test 2024, Summer Test June 2025 (both variants), December 2024, December 2025, the two 2025 exam-training papers, and the older 2017a / 2017b / 2019 / 2020 Physics-1 papers. The `Exercises and Solutions/Combined exams and solutions.pdf` booklet was inspected but not exhaustively classified, and no frequency is claimed for it.
15. **The error-propagation route matters for Summer Test 2024 Q1.** The key's $\pm0{,}011$ s is reproduced only if the partial derivatives of $t$ are taken as *total* derivatives of $t=(v_0+\sqrt{v_0^2+2gy_0})/g$ — in particular $\partial t/\partial y_0 = 1/\sqrt D$ (not $v_0/(g\sqrt D)$) and $\partial t/\partial g$ includes the $g$-dependence of the discriminant. Treating $g$ as independent of the discriminant, or differentiating only the explicit prefactor, gives $\delta t \approx 0{,}009$ s and would *not* reproduce the key. The implicit route on $y_0+v_0t-\tfrac12 gt^2=0$ gives the same $0{,}01087$ s and is the safer way to present it. *Verified* numerically for both routes; the official key value $1{,}141 \pm 0{,}011$ s is unchanged.

