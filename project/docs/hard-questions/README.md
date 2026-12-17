# Hard Questions

The hardest questions in every topic of DTU 10060 Physics (PG), written
as original multi-step problems with complete worked solutions.

*Topics:* 21 &nbsp;&nbsp; *Questions:* 95

This file is generated from `project/docs/hard-questions/*.json` by
`project/tools/build_hard_questions.py`.  The interactive version of
the same material is `project/web/hard-questions/index.html`.

No exam paper, exercise sheet or solution document is reproduced:
every problem is original prose written for this ecosystem, and the
*Exam link* line names the paper and question number when a question is
modelled on something the course has actually asked.

---

## Kinematics in One Dimension

`kinematics-1d` &mdash; 5 questions

### 1. Shortest time over a short track: the cruise phase that never happens

`kinematics-1d/HQ-1` &middot; difficulty: hard

Concepts: constant-acceleration kinematics applied piecewise; accelerate-cruise-brake velocity profile; time minimisation (bang-bang control); branch condition on whether a speed limit binds

**Exam link.** December 2025 Q2 - displacement under a two-stage constant acceleration

An automated warehouse robot has to carry a load along a straight corridor, starting from rest and coming to rest again. Its controller is a *bang-bang* controller: whenever the robot is too slow it uses the full available throttle, and whenever it is too fast it uses the full available brake. The specifications are

- available acceleration: $a = 2.0\ \mathrm{m/s^2}$

- available braking deceleration: $|a_{\mathrm{brake}}| = 4.0\ \mathrm{m/s^2}$ (twice as strong as the throttle)

- top speed: $v_{\max} = 12.0\ \mathrm{m/s}$

- corridor length: $L = 24.0\ \mathrm{m}$

**(a)** Find the shortest time the robot can take to traverse the corridor, together with the peak speed and the duration of each phase of the run.

**(b)** Find the critical corridor length at which the $12.0\ \mathrm{m/s}$ top speed first becomes reachable, i.e. the value above which the robot spends a non-zero time cruising at the top speed.

**(c)** Show that no motion allowed by the specifications can cover $24.0\ \mathrm{m}$ in less time than your answer to (a).

<details><summary>Worked solution</summary>

**Route.** Within each phase the acceleration is constant, so the constant-$a$ equations apply *phase by phase*; velocity and position are continuous at the phase boundaries, the acceleration is not. The shortest-time profile is 'accelerate as hard as possible, then brake as hard as possible', with a cruise phase only if the top speed is reached. So the first job is to check whether the top speed is reachable at all.

**Step 1 - is the top speed reachable in 24.0 m?** Reaching $v_{\max} = 12.0\ \mathrm{m/s}$ at $a = 2.0\ \mathrm{m/s^2}$ takes $t = v_{\max}/a = 6.0\ \mathrm{s}$ and covers $\tfrac12 v_{\max} t = 36.0\ \mathrm{m} > 24.0\ \mathrm{m}$. The limit therefore cannot be reached: the profile is triangular (accelerate, then brake) with no cruise phase.

**Step 2 - the peak speed.** Let $v_p$ be the peak speed and let $b = 4.0\ \mathrm{m/s^2}$ be the braking deceleration. Then $t_1 = v_p/a = v_p/2$ and $t_2 = v_p/b = v_p/4$, and the distance is the area under the $v$-$t$ graph:

$$\Delta x = \tfrac12 v_p t_1 + \tfrac12 v_p t_2 = \frac{v_p^2}{2a} + \frac{v_p^2}{2b} = \frac{v_p^2}{4} + \frac{v_p^2}{8} = \frac{3v_p^2}{8} = 24.0\ \mathrm{m}.$$

Hence $v_p^2 = 64.0\ \mathrm{m^2/s^2}$ and $v_p = 8.00\ \mathrm{m/s}$, which is indeed below the $12.0\ \mathrm{m/s}$ limit.

**Step 3 - the times.** $t_1 = 8.00/2.0 = 4.00\ \mathrm{s}$, $t_2 = 8.00/4.0 = 2.00\ \mathrm{s}$, so $T = 6.00\ \mathrm{s}$.

**Step 4 - (b) the critical length.** The top speed first becomes reachable when the triangular peak equals $12.0\ \mathrm{m/s}$, i.e. when $\tfrac38 v_{\max}^2 = \tfrac38 \times 144 = 54.0\ \mathrm{m}$. So the critical length is $54.0\ \mathrm{m}$: the peak speed just touches $12.0\ \mathrm{m/s}$ there, the cruise phase has zero duration at exactly $54.0\ \mathrm{m}$, and a non-zero cruise phase appears only for $L > 54.0\ \mathrm{m}$.

**Step 5 - (c) the optimality proof.** Let any admissible run last $T$ s. At time $t$ its speed cannot exceed $a t$ (it started from rest and can accelerate at most at $a$) and cannot exceed $b(T-t)$ (it must still be able to stop at $b$). So $v(t) \le \min\{at,\, b(T-t)\}$ and therefore

$$\Delta x \le \int_0^T \min\{at,\, b(T-t)\}\,dt = \frac{a t_*^2}{2} + \frac{b\,(T-t_*)^2}{2}, \qquad t_* = \frac{bT}{a+b} = \frac{2T}{3},$$

which for $a = 2.0$ and $b = 4.0\ \mathrm{m/s^2}$ gives $\Delta x \le 2T^2/3$. Covering $24.0\ \mathrm{m}$ therefore needs $2T^2/3 \ge 24.0\ \mathrm{m}$, i.e.

$$T \ge \sqrt{\frac{3 \times 24.0}{2}} = 6.00\ \mathrm{s}.$$

The profile of steps 2-3 has $v(t) = \min\{2t,\, 4(6.0-t)\}$ exactly, so it attains the bound: $6.00\ \mathrm{s}$ is the minimum.

*Checks.* The area under the $v$-$t$ graph is $\tfrac12 \times 8.00 \times 4.00 + \tfrac12 \times 8.00 \times 2.00 = 16.0 + 8.0 = 24.0\ \mathrm{m}$ ✓, and the phase ratio $t_1/t_2 = b/a = 2.00$ is reproduced by $4.00/2.00$ ✓. Units: $[v_p] = \sqrt{\mathrm{m^2/s^2}} = \mathrm{m/s}$ ✓.

**Final answer.** (a) $T_{\min} = 6.00\ \mathrm{s}$: 4.00 s accelerating to a peak of $8.00\ \mathrm{m/s}$, then 2.00 s braking, with no cruise phase; (b) the critical length is $54.0\ \mathrm{m}$; the cruise phase has non-zero duration only for $L > 54.0\ \mathrm{m}$ (it is exactly zero at $L = 54.0\ \mathrm{m}$); (c) every admissible motion satisfies $T \ge 6.00\ \mathrm{s}$.

**The trap.** Applying the course's trapezoidal result $L = v_{\max}T - \tfrac34 v_{\max}^2/a$ with $v_{\max} = 12.0\ \mathrm{m/s}$ gives $T = 6.50\ \mathrm{s}$. That expression assumes a cruise phase, which needs at least the critical length $54.0\ \mathrm{m}$ of track (and a non-zero cruise phase needs strictly more than that); in $24.0\ \mathrm{m}$ the robot never reaches $12.0\ \mathrm{m/s}$ (reaching it alone would need $36.0\ \mathrm{m}$), so the cruise term must be dropped.

</details>

### 2. Two balls, one of them launched a second late

`kinematics-1d/HQ-2` &middot; difficulty: hard

Concepts: free fall with a constant acceleration; two-body motion in a common frame; relative motion with zero relative acceleration; checking that both bodies are still in flight

**Exam link.** Summer 2025 Q4 - a ball thrown up from the ground and a ball dropped from 100 m meet at 80.4 m

Ball A is released from rest at the top of a tower that stands $30.0\ \mathrm{m}$ above level ground. Exactly $1.00\ \mathrm{s}$ later, ball B is thrown vertically upward from the ground with an initial speed of $20.0\ \mathrm{m/s}$. Take $g = 9.81\ \mathrm{m/s^2}$ and neglect air resistance.

**(a)** Do the two balls meet while both are still in flight? If they do, find the time measured from the release of ball A, the height above the ground at which they meet, and check that neither ball has already reached the ground at that instant.

**(b)** What is the velocity of each ball at the meeting point, and what do the signs of those velocities tell you about the meeting?

**(c)** Which ball reaches the ground first, and how much earlier?

<details><summary>Worked solution</summary>

**Route.** Work in the ground frame with the upward direction positive, so both balls have $a = -g$. The useful modelling step is to look at the *relative* motion: because both balls have exactly the same acceleration, their relative acceleration is zero and the separation changes uniformly. (Equivalently, the $\tfrac12 g t^2$ terms cancel when the two position equations are subtracted.)

**Step 1 - the state at $t = 1.00\ \mathrm{s}$, when B is launched.** For A: $y_A = 30.0 - \tfrac12 (9.81)(1.00)^2 = 30.0 - 4.905 = 25.095\ \mathrm{m}$ and $v_A = -(9.81)(1.00) = -9.81\ \mathrm{m/s}$. B starts at $y_B = 0$ with $v_B = +20.0\ \mathrm{m/s}$. The separation is $25.095\ \mathrm{m}$ and the relative velocity of A with respect to B is $v_A - v_B = -9.81 - 20.0 = -29.81\ \mathrm{m/s}$.

**Step 2 - the meeting time.** With zero relative acceleration, $y_A - y_B = 25.095 - 29.81\,(t - 1.00) = 0$, so $t - 1.00 = 25.095/29.81 = 0.8418\ \mathrm{s}$ and

$$t = 1.842\ \mathrm{s}.$$

**Step 3 - the height.** $y = 30.0 - \tfrac12 (9.81)(1.842)^2 = 30.0 - 16.64 = 13.36\ \mathrm{m}$.

**Step 4 - the check that both are still airborne.** A reaches the ground at $t_A = \sqrt{2 \times 30.0/9.81} = 2.473\ \mathrm{s}$, and B is in the air from $t = 1.00\ \mathrm{s}$ until $t = 1.00 + 20.0/9.81 = 3.039\ \mathrm{s}$. Since $1.00 < 1.842 < 2.473$ and $1.842 < 3.039$, the meeting really does happen with both balls in flight.

**Step 5 - (b) the velocities at the meeting.** $v_A = -g t = -(9.81)(1.842) = -18.07\ \mathrm{m/s}$ (downwards) and $v_B = 20.0 - g(t - 1.00) = 20.0 - 8.26 = +11.74\ \mathrm{m/s}$ (upwards). The balls are moving *towards* each other: B is still rising when it passes A, so the meeting is head-on and they separate again afterwards.

**Step 6 - (c) who lands first.** A lands at $2.473\ \mathrm{s}$ and B at $3.039\ \mathrm{s}$, so A reaches the ground $3.039 - 2.473 = 0.566\ \mathrm{s}$ earlier.

*Checks.* The separation is a straight line in time, so the relative speed is constant: $25.095/0.8418 = 29.81\ \mathrm{m/s}$ ✓. Units: $[t] = \mathrm{m/(\mathrm{m/s})} = \mathrm{s}$ ✓.

**Final answer.** (a) Yes - they meet at $t = 1.84\ \mathrm{s}$ after A is released, at $13.4\ \mathrm{m}$ above the ground; (b) $v_A = -18.1\ \mathrm{m/s}$ (downwards) and $v_B = +11.7\ \mathrm{m/s}$ (upwards); (c) ball A reaches the ground $0.566\ \mathrm{s}$ before ball B.

**The trap.** Starting both balls at the same instant, i.e. forgetting B's $1.00\ \mathrm{s}$ delay, makes the separation shrink at only $20.0\ \mathrm{m/s}$ from $30.0\ \mathrm{m}$, giving a meeting at $t = 1.50\ \mathrm{s}$ and $19.0\ \mathrm{m}$ - $5.6\ \mathrm{m}$ too high. The delay changes the initial separation *and* the relative velocity, and both have to be evaluated at $t = 1.00\ \mathrm{s}$.

</details>

### 3. A ball that bounces for ever but stops in a finite time

`kinematics-1d/HQ-3` &middot; difficulty: hard

Concepts: vertical kinematics of a free-flight phase; impulsive collision changing the speed; geometric series of bounce heights and bounce times; distance travelled versus net displacement

A small rubber ball is dropped from rest from a height $h_0 = 20.0\ \mathrm{m}$ onto a hard, level floor. Every impact is instantaneous, and after each impact the ball leaves the floor with $80\ \%$ of the speed with which it arrived. Take $g = 9.81\ \mathrm{m/s^2}$ and neglect air resistance.

**(a)** What is the height of the first rebound?

**(b)** How far does the ball travel in total before it finally comes to rest?

**(c)** How much time passes between the release and the moment the ball finally stops moving? Explain why this time is finite even though the number of bounces is infinite.

<details><summary>Worked solution</summary>

**Route.** Each bounce is a separate constant-$a$ free-flight phase joined by an instantaneous collision. The key observation is that a *fixed fraction of the speed* survives each impact, and the speed - not the height - is what sets the time scale.

**Step 1 - (a) the first rebound.** The impact speed follows from $v^2 = 2gh_0$: $v = \sqrt{2 \times 9.81 \times 20.0} = 19.81\ \mathrm{m/s}$. After the impact $v_1 = 0.80 v = 15.85\ \mathrm{m/s}$, so the first apex is at

$$h_1 = \frac{v_1^2}{2g} = 0.80^2 h_0 = 0.64 \times 20.0 = 12.80\ \mathrm{m}.$$

More generally the height of the $n$-th apex is $h_n = 20.0 \times 0.64^n\ \mathrm{m}$ and the speed after the $n$-th impact is $0.80^n \times 19.81\ \mathrm{m/s}$. The *height* falls by a factor $0.64$ per bounce, but the *time* falls by a factor $0.80$, because $t \propto v$.

**Step 2 - (b) the total distance.** The ball covers $h_0 = 20.0\ \mathrm{m}$ on the first fall and then rises and falls once through every apex height:

$$\Delta x = 20.0 + 2\left(12.80 + 12.80 \times 0.64 + 12.80 \times 0.64^2 + \cdots\right) = 20.0 + 2\frac{12.80}{1 - 0.64} = 20.0 + 71.11 = 91.11\ \mathrm{m}.$$

**Step 3 - (c) the total time.** The first fall lasts $\sqrt{2h_0/g} = \sqrt{40.0/9.81} = 2.0193\ \mathrm{s}$. The first rebound takes $2\sqrt{2h_1/g} = 2 \times 1.6154 = 3.2308\ \mathrm{s}$, and every later bounce is $0.80$ times as long as the previous one:

$$t = 2.0193 + 3.2308\left(1 + 0.80 + 0.80^2 + \cdots\right) = 2.0193 + \frac{3.2308}{1 - 0.80} = 2.0193 + 16.154 = 18.17\ \mathrm{s}.$$

Both series converge, because the ratio ($0.64$ for the heights, $0.80$ for the times) is smaller than 1. So although the ball bounces an infinite number of times, the motion is over after a finite $18.2\ \mathrm{s}$ in this idealisation: the bouncing dies out in a finite time.

*Checks.* Summing the first 50 bounces numerically gives $91.1111\ \mathrm{m}$ and $18.1732\ \mathrm{s}$, against the closed forms $91.1111\ \mathrm{m}$ and $18.1735\ \mathrm{s}$ - agreement to the truncation error ✓. Dimensional: $[t] = \sqrt{\mathrm{m}/(\mathrm{m/s^2})} = \mathrm{s}$ ✓.

**Final answer.** (a) $12.80\ \mathrm{m}$; (b) $91.1\ \mathrm{m}$ in total; (c) $18.2\ \mathrm{s}$ - the infinite series of bounces converges, so the ball is at rest after a finite time.

**The trap.** Two traps sit here. (i) Using the *height* ratio $0.64$ as the *time* ratio - the time scales with the speed ratio $0.80$, and using $0.64$ gives $10.99\ \mathrm{s}$ instead of $18.17\ \mathrm{s}$. (ii) Assuming the impact is elastic, as in the course's Chapter-3 exercise set (`Exercises_and_Solutions_Problems_in_chapter_3_solutions_Physics_pdf.txt`, Problem 10): with a perfectly elastic bounce the height never decreases, so both the distance and the time sums would diverge and the ball would bounce for ever. The $0.80$ factor is exactly what makes the series converge.

</details>

### 4. Through the Earth with a gravity that weakens to zero

`kinematics-1d/HQ-4` &middot; difficulty: hard

Concepts: position-dependent acceleration; chain rule a dx = v dv; integration of a non-constant acceleration; comparison with a constant-g model

**Exam link.** May 2017 Q3 - a gravitation item that asks for a planet's radius from its known mass plus a free-fall timing over a known drop height; the same inversion of a free fall, here with the gravity weakening linearly towards the centre

A uniform spherical body of radius $R = 6.37 \times 10^{6}\ \mathrm{m}$ has a surface gravitational acceleration $g = 9.81\ \mathrm{m/s^2}$. Inside it, the gravitational acceleration points towards the centre and has magnitude $(g/R)\,x$, where $x$ is the distance from the centre. A stone is released from rest at the surface and falls down an evacuated tunnel that runs along a diameter.

**(a)** Find the speed of the stone when it reaches the centre.

**(b)** Find the time it takes to reach the centre.

**(c)** Follow the stone through to the far surface: what is its speed there, and how long does the whole trip from one surface to the other take?

**(d)** A student treats $g$ as constant over the whole diameter. What speed and what time does that give for the trip to the centre, and by what factors do they differ from (a) and (b)?

<details><summary>Worked solution</summary>

**Route.** The acceleration is a function of position, so *none* of the constant-$a$ equations is valid over the trip. Use the chain rule (the step the course exercise set supplies in `Exercises_and_Solutions_Problems_in_chapter_3_Physics_pdf.txt`, Problem 12):

$$a = \frac{dv}{dt} = \frac{dv}{dx}\frac{dx}{dt} = v\frac{dv}{dx} \quad\Longrightarrow\quad a\,dx = v\,dv,$$

with $x$ measured from the centre along the tunnel. The stone moves in the $-x$ direction, so $v < 0$ and $a = -\frac{g}{R}x$.

**Step 1 - (a) the speed at the centre.** Let $v_s$ be the *speed* at the centre; the velocity there is $-v_s$, because the stone moves towards the centre in the $-x$ direction. Integrate from the surface ($x = R$, $v = 0$) to the centre ($x = 0$, $v = -v_s$):

$$\int_R^0 -\frac{g}{R}x\,dx = \int_0^{-v_s} v\,dv \quad\Longrightarrow\quad -\frac{g}{R}\left[\frac{x^2}{2}\right]_R^0 = \frac{(-v_s)^2}{2} = \frac{v_s^2}{2} \quad\Longrightarrow\quad \frac{gR}{2} = \frac{v_s^2}{2}.$$

So $v_s = \sqrt{gR} = \sqrt{9.81 \times 6.37 \times 10^6} = 7.905 \times 10^3\ \mathrm{m/s} = 7.91\ \mathrm{km/s}$, i.e. a velocity of $-7.905 \times 10^3\ \mathrm{m/s}$ in the $-x$ direction. The equation $v^2 = gR$ has the two algebraic roots $v = \pm\sqrt{gR}$; only the negative one is physical here, because the stone is heading for the centre.

**Step 2 - the speed at depth.** The same integral, left with $x$ free, gives

$$v^2 = \frac{g}{R}\left(R^2 - x^2\right), \qquad |v(x)| = \sqrt{\frac{g}{R}\left(R^2 - x^2\right)}.$$

**Step 3 - (b) the time to the centre.** Now the time is an integral of $1/|v|$:

$$t_c = \int_0^R \frac{dx}{|v(x)|} = \sqrt{\frac{R}{g}}\int_0^R \frac{dx}{\sqrt{R^2 - x^2}}.$$

Put $x = R\sin\theta$; then $dx = R\cos\theta\,d\theta$ and $\sqrt{R^2 - x^2} = R\cos\theta$, so the integral becomes $\int_0^{\pi/2} d\theta = \pi/2$. Hence

$$t_c = \frac{\pi}{2}\sqrt{\frac{R}{g}} = \frac{\pi}{2}\sqrt{\frac{6.37 \times 10^6}{9.81}} = \frac{\pi}{2}(805.8\ \mathrm{s}) = 1.266 \times 10^3\ \mathrm{s} = 21.1\ \mathrm{min}.$$

(Equivalently, $a = -\frac{g}{R}x$ is simple harmonic motion with $\omega = \sqrt{g/R} = 1.241 \times 10^{-3}\ \mathrm{s^{-1}}$ and $x(t) = R\cos\omega t$, so the centre is reached at a quarter period, $\frac{\pi}{2\omega} = 1.266 \times 10^3\ \mathrm{s}$.)

**Step 4 - (c) the far surface.** The speed from step 2 is zero at $x = \pm R$, so the stone arrives at the far surface *at rest* and then falls back again: the motion is a pure oscillation. By symmetry the second half of the trip takes another $1.266 \times 10^3\ \mathrm{s}$, so the full trip from one surface to the other is $2.53 \times 10^3\ \mathrm{s} = 42.2\ \mathrm{min}$ (half a period, $\pi\sqrt{R/g}$).

**Step 5 - (d) the constant-$g$ mistake.** Treating $g$ as constant over a distance $R$ gives $v = \sqrt{2gR} = 1.118 \times 10^4\ \mathrm{m/s} = 11.18\ \mathrm{km/s}$ and $t = \sqrt{2R/g} = 1.140 \times 10^3\ \mathrm{s} = 19.0\ \mathrm{min}$. The speed is too large by the factor $\sqrt{2} = 1.414$ and the time too small by the factor $\frac{2\sqrt{2}}{\pi} = 0.900$, because the real field weakens to zero at the centre: for part of the trip the stone is pulled by a force far weaker than $mg$.

*Checks.* Units: $[\sqrt{gR}] = \sqrt{(\mathrm{m/s^2})(\mathrm{m})} = \mathrm{m/s}$ ✓ and $[\sqrt{R/g}] = \mathrm{s}$ ✓. The mean speed down to the centre is $R/t_c = 6.37 \times 10^6/1265.8 = 5.03\ \mathrm{km/s}$, below the final speed of $7.91\ \mathrm{km/s}$ ✓; the naive model gives a mean speed of $R/t_{\rm naive} = 5.59\ \mathrm{km/s}$, which is $11\ \%$ above the correct mean speed - it is too optimistic at every stage, not only at the centre.

**Final answer.** (a) $v_{\rm centre} = \sqrt{gR} = 7.91\ \mathrm{km/s}$; (b) $t = \frac{\pi}{2}\sqrt{R/g} = 1.27 \times 10^3\ \mathrm{s} \approx 21.1\ \mathrm{min}$; (c) $v = 0$ at the far surface, total trip $2.53 \times 10^3\ \mathrm{s} \approx 42.2\ \mathrm{min}$; (d) the constant-$g$ model gives $11.18\ \mathrm{km/s}$ and $19.0\ \mathrm{min}$, i.e. a speed too large by a factor $\sqrt{2} = 1.414$ and a time too small by a factor $\frac{2\sqrt{2}}{\pi} = 0.900$ (10 \% too short).

**The trap.** Using the constant-$g$ shortcut $v = \sqrt{2gR}$ (and $t = \sqrt{2R/g}$) over the whole diameter: it predicts $11.2\ \mathrm{km/s}$ and $19.0\ \mathrm{min}$ because it treats the field as full strength all the way to the centre, where in fact $a = 0$. A second trap is to assume the stone reaches the far surface with speed $\sqrt{gR}$: its speed is maximal at the centre and it arrives at the far surface at rest.

</details>

### 5. A trolley that brakes harder than it accelerates

`kinematics-1d/HQ-5` &middot; difficulty: hard

Concepts: piecewise-constant acceleration and continuity of v and x; displacement as the signed area under the v-t graph; distance travelled versus net displacement; average velocity versus average speed

**Exam link.** December 2024 Q1 - velocity recovered as the area under an acceleration-time graph

An autonomous test trolley runs along a straight track. At $t = 0$ it is at rest at the origin, and the controller runs this programme:

1. accelerate at $+3.0\ \mathrm{m/s^2}$ for $2.0\ \mathrm{s}$;

2. coast at constant speed for $3.0\ \mathrm{s}$;

3. apply a constant $-3.0\ \mathrm{m/s^2}$ for a further $4.0\ \mathrm{s}$ (a reversing thrust), after which the run is declared over.

Find **(a)** the trolley's speed as a function of time and the largest speed it reaches; **(b)** how far from the origin it is when the run ends, and the greatest distance from the origin it reaches during the run (with the time at which that happens); **(c)** the total distance it travels; **(d)** its average velocity and its average speed over the whole run.

<details><summary>Worked solution</summary>

**Route.** Integrate the acceleration in three separate constant-$a$ phases: $v$ and $x$ are continuous at $t = 2.0\ \mathrm{s}$ and $t = 5.0\ \mathrm{s}$, but the acceleration is not. The distances are the areas under the $v$-$t$ graph, which is piecewise linear with slopes $+3.0$, $0$ and $-3.0\ \mathrm{m/s^2}$; the *signed* area gives the displacement, the unsigned area the distance.

**Phase 1 (0 to 2.0 s).** $v = 3.0t$, so $v(2.0) = 6.0\ \mathrm{m/s}$; distance $= \tfrac12 \times 2.0 \times 6.0 = 6.0\ \mathrm{m}$, hence $x(2.0) = 6.0\ \mathrm{m}$.

**Phase 2 (2.0 to 5.0 s).** $v = 6.0\ \mathrm{m/s}$; distance $= 6.0 \times 3.0 = 18.0\ \mathrm{m}$, hence $x(5.0) = 24.0\ \mathrm{m}$.

**Phase 3 (5.0 to 9.0 s).** $v(t) = 6.0 - 3.0(t - 5.0)$, so $v = 0$ at $t = 7.0\ \mathrm{s}$ and $v(9.0) = -6.0\ \mathrm{m/s}$. The trolley coasts forward for another $\tfrac12 \times 2.0 \times 6.0 = 6.0\ \mathrm{m}$ up to $t = 7.0\ \mathrm{s}$ and then moves *backwards* by $6.0\ \mathrm{m}$, ending where that phase began: $x(9.0) = 24.0\ \mathrm{m}$.

**(a)** The largest speed is $6.0\ \mathrm{m/s}$, reached at $t = 2.0\ \mathrm{s}$ and held until $t = 5.0\ \mathrm{s}$. The trolley is momentarily at rest at $t = 7.0\ \mathrm{s}$, with $a = -3.0\ \mathrm{m/s^2}$, so it immediately reverses.

**(b)** At the end of the run the trolley is $24.0\ \mathrm{m}$ from the origin; its greatest distance from the origin is $24.0 + 6.0 = 30.0\ \mathrm{m}$, reached at $t = 7.0\ \mathrm{s}$, where $v = 0$ for an instant.

**(c)** Total distance $= 6.0 + 18.0 + 6.0 + 6.0 = 36.0\ \mathrm{m}$, larger than the $24.0\ \mathrm{m}$ displacement because the last $6.0\ \mathrm{m}$ are covered backwards.

**(d)** Average velocity $= \Delta x/\Delta t = 24.0/9.0 = 2.67\ \mathrm{m/s}$; average speed $= 36.0/9.0 = 4.00\ \mathrm{m/s}$.

*Checks.* The signed area under $v(t)$ is $\tfrac12(6)(2) + (6)(3) + \tfrac12(6)(2) - \tfrac12(6)(2) = 6 + 18 + 6 - 6 = 24.0\ \mathrm{m}$ ✓, equal to $x(9.0) - x(0)$, while the unsigned area is $6 + 18 + 6 + 6 = 36.0\ \mathrm{m}$ ✓. The mean of the endpoint velocities, $\tfrac12(v(0) + v(9.0)) = -3.0\ \mathrm{m/s}$, is *not* the average velocity: that rule needs a constant acceleration.

**Final answer.** (a) $v_{\max} = 6.0\ \mathrm{m/s}$, held for $2.0 \le t \le 5.0\ \mathrm{s}$, with $v(9.0) = -6.0\ \mathrm{m/s}$; (b) $x(9.0) = 24.0\ \mathrm{m}$, greatest distance from the origin $30.0\ \mathrm{m}$ at $t = 7.0\ \mathrm{s}$; (c) total distance $36.0\ \mathrm{m}$; (d) average velocity $2.67\ \mathrm{m/s}$, average speed $4.00\ \mathrm{m/s}$.

**The trap.** Treating the run as one constant-acceleration motion (e.g. $x = \tfrac12 at^2$ over 9 s, which gives $121.5\ \mathrm{m}$), or using the mean of the endpoint velocities as the average velocity, $\tfrac12(v(0)+v(9.0)) = -3.0\ \mathrm{m/s}$ instead of $+2.67\ \mathrm{m/s}$: both rules require a constant acceleration. The third trap is to report $24.0\ \mathrm{m}$ as the distance travelled - the trolley reverses at $t = 7.0\ \mathrm{s}$, so the distance is $36.0\ \mathrm{m}$.

</details>

---

## Kinematics in Two Dimensions

`kinematics-2d` &mdash; 4 questions

### 1. Lobbing onto a ledge: minimum speed, the two roots, and the flight time

`kinematics-2d/HQ-1` &middot; difficulty: hard

Concepts: projectile motion; trajectory equation y(x); minimum launch speed; quadratic roots and physical root selection

**Exam link.** Summer 2024 Q5 — identifying a projectile from its range (the same inversion skill, but there the launch and landing heights are equal)

A ball is thrown from level ground so that it lands exactly on a ledge that is **30.0 m horizontally away and 10.0 m above the launch point**. Model the throw as an ideal projectile: no air resistance, flat ground, constant $g = 9.81\ \mathrm{m/s^2}$. Take the launch point as the origin, $x$ horizontal to the right and $y$ vertically up, so the target is the point $(x,y) = (30.0\ \mathrm{m}, +10.0\ \mathrm{m})$.

(a) Find the **smallest launch speed** that can reach the ledge, and the launch angle that goes with it.

(b) For that (minimum-speed) throw, find the **time of flight** and the **speed of the ball when it reaches the ledge**.

(c) The player is told to launch faster: he uses $v_0 = 22.0\ \mathrm{m/s}$. Show that **two different launch angles** now reach the ledge, find both of them, and find by how much their **flight times** differ.

<details><summary>Worked solution</summary>

**Route.** Model the throw as an ideal projectile and use the trajectory equation (eliminating $t$ between the two component equations of motion), with the launch point as the origin:
$$y(x) = x\tan\theta - \frac{g x^2}{2v_0^2\cos^2\theta}$$
The target is $(D,h) = (30.0\ \mathrm{m}, +10.0\ \mathrm{m})$: note that the target is **above** the launch point, so the equal-height range formula $R = v_0^2\sin 2\theta/g$ does **not** apply.

**Step 1 — the trajectory condition.** Put $u = \tan\theta$, so $\cos^2\theta = 1/(1+u^2)$:
$$h = Du - \frac{gD^2(1+u^2)}{2v_0^2}\quad\Longrightarrow\quad gD^2u^2 - 2v_0^2Du + (gD^2 + 2v_0^2h) = 0$$
so
$$u = \frac{v_0^2 \pm \sqrt{v_0^4 - g^2D^2 - 2gh\,v_0^2}}{gD}$$

**(a) Minimum speed.** The discriminant must not be negative:
$$v_0^4 - 2gh\,v_0^2 - g^2D^2 \geq 0$$
With $w = v_0^2$ this is $w^2 - 2gh\,w - g^2D^2 \geq 0$, whose positive root is $w = gh + g\sqrt{h^2+D^2}$. Therefore
$$v_{0,\min}^2 = 9.81\,(10.0 + \sqrt{900 + 100}) = 9.81 \times 41.6228 = 408.32\ \mathrm{m^2/s^2}$$
$$v_{0,\min} = 20.21\ \mathrm{m/s}$$
At the minimum the quadratic in $u$ has a **double root**, so there is only one launch angle:
$$u = \frac{v_0^2}{gD} = \frac{408.32}{9.81 \times 30.0} = 1.38743 \quad\Longrightarrow\quad \theta = 54.22^\circ$$

**(b) Flight time and impact speed.** The components are $v_{0x} = v_0\cos\theta = 11.815\ \mathrm{m/s}$ and $v_{0y} = v_0\sin\theta = 16.393\ \mathrm{m/s}$. The vertical motion must reach $h = +10.0\ \mathrm{m}$:
$$\tfrac12 gT^2 - v_{0y}T + h = 0 \quad\Longrightarrow\quad T = \frac{v_{0y} \pm \sqrt{v_{0y}^2 - 2gh}}{g}$$
With $v_{0y}^2 - 2gh = 268.72 - 196.20 = 72.52$, the two roots are $T = 0.803\ \mathrm{s}$ and $T = 2.539\ \mathrm{s}$. **Both are physical crossings of the height 10.0 m**: the first is on the way **up**, at $x = v_{0x}T = 9.49\ \mathrm{m}$, and the second is on the way **down**. The apex is at $x = v_{0x}v_{0y}/g = 19.74\ \mathrm{m} < 30.0\ \mathrm{m}$, so the ball is descending when it arrives at the ledge: the flight time is $T = 2.539\ \mathrm{s}$ ($v_{0x}T = 30.0\ \mathrm{m}$ checks out).

The impact speed follows from the speed-height relation $v^2 = v_0^2 - 2g(y-y_0)$:
$$v^2 = 408.32 - 196.20 = 212.12\ \mathrm{m^2/s^2}\quad\Longrightarrow\quad v = 14.56\ \mathrm{m/s}$$

**(c) Two angles at $v_0 = 22.0\ \mathrm{m/s}$.** Now $v_0^2 = 484.0$, so the square root is $\sqrt{484.0^2 - 9.81^2(30.0)^2 - 2(9.81)(10.0)(484.0)} = \sqrt{52\,682.7} = 229.53$:
$$u_\pm = \frac{484.0 \pm 229.53}{9.81 \times 30.0} = 0.86467 \;\text{ or }\; 2.42449\quad\Longrightarrow\quad \theta = 40.85^\circ \;\text{ or }\; 67.59^\circ$$
Both trajectories are already descending at the ledge (their apexes are at $x = 24.41\ \mathrm{m}$ and $x = 17.39\ \mathrm{m}$), so the flight times are
$$T_{\text{flat}} = \frac{14.390 + \sqrt{14.390^2 - 196.20}}{9.81} = 1.803\ \mathrm{s},\qquad T_{\text{lofted}} = \frac{20.338 + \sqrt{20.338^2 - 196.20}}{9.81} = 3.576\ \mathrm{s}$$
and they differ by $\Delta T = 1.774\ \mathrm{s}$.

**Final answer.** (a) $v_{0,\min} = 20.21\ \mathrm{m/s}$ at $\theta = 54.2^\circ$; (b) $T = 2.54\ \mathrm{s}$ and $v = 14.56\ \mathrm{m/s}$ at the ledge; (c) $\theta = 40.8^\circ$ or $67.6^\circ$, flight times $1.80\ \mathrm{s}$ and $3.58\ \mathrm{s}$, i.e. they differ by $1.77\ \mathrm{s}$.

**The trap.** The classic trap is to use the equal-height range formula $R = v_0^2\sin 2\theta/g$: the ledge is 10.0 m **above** the launch point, so the flight is not symmetric and that formula is invalid. The second trap is taking the **smaller root** of the flight-time quadratic: the ball crosses the ledge's height twice (going up at $x = 9.49\ \mathrm{m}$ and coming down at $x = 30.0\ \mathrm{m}$), and only the later, descending crossing is at the ledge. A third trap is to assume that reaching a target above the launch point requires a *higher* angle than 45° in general — here the minimum-speed angle is 54.2°, and the equal-speed pair in (c) straddles 45° only because the target is offset in height.

</details>

### 2. The string breaks: from circular motion into a free projectile

`kinematics-2d/HQ-2` &middot; difficulty: hard

Concepts: uniform circular motion; tangential velocity; projectile motion; transition from a constrained path to free flight

**Exam link.** May 2020 Q6 — a circular constraint that is released into free projectile motion

A small ball is tied to a string of length $L = 2.00\ \mathrm{m}$ and swings in a **vertical circle** about a fixed pivot. At the instant when the string makes an angle of $60.0^\circ$ with the **downward vertical**, on the right-hand side of the pivot, the ball is moving at $5.00\ \mathrm{m/s}$ and is on its way **up**. At that instant the string breaks. The floor is $1.50\ \mathrm{m}$ below the lowest point of the swing.

Take the pivot as the origin, $x$ to the right and $y$ vertically up, and use $g = 9.81\ \mathrm{m/s^2}$.

(a) What are the **position and the velocity** of the ball at the instant the string breaks?

(b) How high above the lowest point of the swing does the ball rise, and how long after the break does it reach that highest point?

(c) How long after the break does the ball hit the floor, and how far (horizontally) from the vertical through the pivot does it land?

(d) With what speed, and in what direction, does it hit the floor?

<details><summary>Worked solution</summary>

**Route.** Two models in sequence. Before the break: uniform circular motion (constant speed $5.00\ \mathrm{m/s}$ on a circle of radius $L$) — the velocity is **tangential**, i.e. perpendicular to the string. After the break: an ideal projectile with $\vec a = (0,-g)$, launched with the velocity found in (a).

**(a) Position and velocity at the break.** The string makes $60.0^\circ$ with the downward vertical, so the ball is at
$$\vec r = (L\sin 60.0^\circ,\ -L\cos 60.0^\circ) = (1.732,\ -1.000)\ \mathrm{m}$$
The velocity is perpendicular to $\vec r$. Because the ball is moving **up** (and it is on the right of the pivot, so at this point "up the circle" is up and to the right), the tangential unit vector is $(\cos 60.0^\circ,\ \sin 60.0^\circ) = (0.5,\ 0.86603)$:
$$\vec v_0 = 5.00\,(0.5,\ 0.86603) = (2.500,\ 4.330)\ \mathrm{m/s}$$
Check: $|\vec v_0| = 5.00\ \mathrm{m/s}$ and $\vec r\cdot\vec v_0 = 1.732(2.500) - 1.000(4.330) = 0$ ✓ (velocity perpendicular to the string).

**(b) Highest point.** After the break the vertical motion is free fall with $v_{0y} = 4.330\ \mathrm{m/s}$:
$$t_* = \frac{v_{0y}}{g} = 0.4414\ \mathrm{s},\qquad \Delta y_* = \frac{v_{0y}^2}{2g} = \frac{18.749}{19.62} = 0.9556\ \mathrm{m}$$
The break point is $L(1-\cos 60.0^\circ) = 1.000\ \mathrm{m}$ above the lowest point of the swing, so the ball rises to $1.000 + 0.956 = 1.956\ \mathrm{m}$ above the lowest point of the swing — i.e. still $0.044\ \mathrm{m}$ **below** the pivot, because the string broke on the way up and the ball is still climbing. At that moment $x = 1.732 + 2.500(0.4414) = 2.836\ \mathrm{m}$.

**(c) Time and place of impact.** The floor is $1.50\ \mathrm{m}$ below the lowest point, i.e. $3.50\ \mathrm{m}$ below the pivot and $2.50\ \mathrm{m}$ below the break point. The vertical equation is
$$-3.500 = -1.000 + 4.330\,T - 4.905\,T^2 \quad\Longrightarrow\quad 4.905\,T^2 - 4.330\,T - 2.500 = 0$$
$$T = \frac{4.330 \pm \sqrt{4.330^2 + 4(4.905)(2.500)}}{9.81} = \frac{4.330 \pm 8.234}{9.81}$$
The negative root ($-0.398\ \mathrm{s}$) lies before the break and is discarded; the physical root is $T = 1.281\ \mathrm{s}$. The horizontal motion is uniform, so
$$x = 1.732 + 2.500(1.281) = 4.934\ \mathrm{m}$$
from the vertical through the pivot.

**(d) Impact speed and direction.** $v_x = 2.500\ \mathrm{m/s}$ is unchanged and $v_y = 4.330 - 9.81(1.281) = -8.234\ \mathrm{m/s}$:
$$v = \sqrt{2.500^2 + 8.234^2} = 8.605\ \mathrm{m/s}$$
directed $73.1^\circ$ below the horizontal. Independent check with the speed-height relation over the $2.50\ \mathrm{m}$ drop: $v^2 = 5.00^2 + 2(9.81)(2.500) = 74.05 \Rightarrow v = 8.605\ \mathrm{m/s}$ ✓.

**Final answer.** (a) $\vec r = (1.732,\ -1.000)\ \mathrm{m}$, $\vec v_0 = (2.500,\ 4.330)\ \mathrm{m/s}$; (b) $1.956\ \mathrm{m}$ above the lowest point of the swing, reached $0.441\ \mathrm{s}$ after the break (at $x = 2.836\ \mathrm{m}$); (c) impact after $1.281\ \mathrm{s}$, $4.934\ \mathrm{m}$ horizontally from the vertical through the pivot; (d) $8.61\ \mathrm{m/s}$ at $73.1^\circ$ below the horizontal.

**The trap.** The main trap is to keep the body in circular motion after the string breaks: the centripetal acceleration $v^2/L = 12.5\ \mathrm{m/s^2}$ exists only while the string is taut, and from the break onwards the acceleration is $(0,-g)$ alone. The second trap is to take the velocity at the break to be **radial** (along the string) instead of tangential — at $60.0^\circ$ from the downward vertical the velocity points $60.0^\circ$ **above the horizontal**, not along the string. A third trap is to measure the drop from the pivot or from the lowest point instead of from the break point: the ball falls $2.50\ \mathrm{m}$, not $3.50\ \mathrm{m}$.

</details>

### 3. Braking on a circular bend: tangential plus radial acceleration

`kinematics-2d/HQ-3` &middot; difficulty: hard

Concepts: non-uniform circular motion; tangential and radial acceleration; vector sum of perpendicular components; constant tangential deceleration

**Exam link.** Summer 2024 Q4 - a kinematics item that asks in which of six panels a car turns (the acceleration must have a component perpendicular to the velocity); here the bend is explicit and the braking is tangential

A car drives at $20.0\ \mathrm{m/s}$ around a circular bend of radius $R = 50.0\ \mathrm{m}$ on a level road. The driver then brakes with a **constant tangential deceleration** of $4.00\ \mathrm{m/s^2}$: the brakes slow the car along its path, and the path stays circular. No value of $g$ is needed for this problem.

(a) At the instant the brakes are applied, what is the **magnitude** of the car's total acceleration, and in what **direction** does it point? Give the angle it makes with the inward radial direction and with the velocity.

(b) At what **speed** is the total acceleration directed at $45.0^\circ$ to the velocity?

(c) When the speed has fallen to $10.0\ \mathrm{m/s}$, how far along the arc has the car travelled, through what **angle** has it turned, and what is the magnitude and direction of the total acceleration at that moment?

(d) The driver brakes to a standstill. How far does the car travel along the arc, and what is the total acceleration just before it stops?

<details><summary>Worked solution</summary>

**Route.** On a circle of fixed radius the acceleration always has a **radial** (centripetal) part $a_c = v^2/R$, directed inward, and — while the speed changes — a **tangential** part $a_T = dv/dt$, directed along (or against) the motion. These two components are exactly perpendicular, so they combine in quadrature, not linearly. Sign convention: the tangential acceleration is negative (opposite to the motion) while braking; magnitudes are used for the geometry, and the direction is stated relative to the inward radius and to the velocity.

**(a) At the start of braking.**
$$a_c = \frac{v_0^2}{R} = \frac{20.0^2}{50.0} = 8.00\ \mathrm{m/s^2}\ \ (\text{inward}),\qquad |a_T| = 4.00\ \mathrm{m/s^2}\ \ (\text{backwards})$$
$$|\vec a| = \sqrt{a_c^2 + a_T^2} = \sqrt{8.00^2 + 4.00^2} = 8.944\ \mathrm{m/s^2}$$
The direction: the angle with the **inward radial** direction is $\arctan(a_T/a_c) = \arctan(4.00/8.00) = 26.57^\circ$, tilted *backwards* (against the direction of travel); equivalently the angle with the **velocity** is $90^\circ - 26.57^\circ = 63.43^\circ$. The acceleration is therefore neither radial nor tangential — it lies between them.

**(b) Acceleration at $45.0^\circ$ to the velocity.** If the total acceleration makes $45.0^\circ$ with the velocity, it also makes $45.0^\circ$ with the inward radius (the two reference directions are perpendicular), so the two components are equal:
$$a_c = |a_T| = 4.00\ \mathrm{m/s^2}\quad\Longrightarrow\quad \frac{v^2}{R} = 4.00\quad\Longrightarrow\quad v = \sqrt{4.00 \times 50.0} = 14.14\ \mathrm{m/s}$$
(at that instant $|\vec a| = \sqrt{2}\times 4.00 = 5.66\ \mathrm{m/s^2}$).

**(c) At $v = 10.0\ \mathrm{m/s}$.** The tangential (arc) speed satisfies $v^2 = v_0^2 - 2|a_T|s$, so the distance along the arc is
$$s = \frac{v_0^2 - v^2}{2|a_T|} = \frac{20.0^2 - 10.0^2}{2(4.00)} = 37.5\ \mathrm{m}$$
and the swept angle is $\Delta\varphi = s/R = 37.5/50.0 = 0.750\ \mathrm{rad} = 42.97^\circ$. The components are now
$$a_c = \frac{10.0^2}{50.0} = 2.00\ \mathrm{m/s^2},\qquad |a_T| = 4.00\ \mathrm{m/s^2}$$
$$|\vec a| = \sqrt{2.00^2 + 4.00^2} = 4.472\ \mathrm{m/s^2}$$
with angle $\arctan(4.00/2.00) = 63.43^\circ$ from the inward radial direction (equivalently $26.57^\circ$ from the velocity). Notice how the direction has swung toward the tangential: because $a_c \propto v^2$ shrinks as the car slows while $a_T$ stays constant, the two reference angles swap between (a) and (c).

**(d) Braking to rest.**
$$s = \frac{v_0^2}{2|a_T|} = \frac{400}{8.00} = 50.0\ \mathrm{m},\qquad \Delta\varphi = \frac{s}{R} = 1.000\ \mathrm{rad} = 57.30^\circ$$
Just before the car stops, $v \to 0$ so $a_c = v^2/R \to 0$: the total acceleration is then **purely tangential**, $|\vec a| = 4.00\ \mathrm{m/s^2}$, directed exactly opposite to the velocity. (Note that a car whose speed is falling still turns, as long as $v \neq 0$ — the radial component only vanishes at the instant of stopping.)

**Final answer.** (a) $|\vec a| = 8.94\ \mathrm{m/s^2}$, $26.6^\circ$ from the inward radius (i.e. $63.4^\circ$ from the velocity); (b) $v = 14.1\ \mathrm{m/s}$; (c) $s = 37.5\ \mathrm{m}$, $\Delta\varphi = 0.750\ \mathrm{rad} = 43.0^\circ$, $|\vec a| = 4.47\ \mathrm{m/s^2}$ at $63.4^\circ$ from the inward radius; (d) $s = 50.0\ \mathrm{m}$, $\Delta\varphi = 1.000\ \mathrm{rad} = 57.3^\circ$, and just before stopping $|\vec a| = 4.00\ \mathrm{m/s^2}$ purely tangential.

**The trap.** Adding the tangential and radial accelerations **linearly** ($8.00 + 4.00 = 12.0\ \mathrm{m/s^2}$) instead of in quadrature: they are exactly perpendicular, so the magnitude is the Pythagorean combination $8.94\ \mathrm{m/s^2}$. A second trap is to quote the angle of the total acceleration with respect to the wrong reference direction — "26.6°" means measured from the **inward radius**, while the angle with the **velocity** is its complement $63.4°$. A third trap is to keep $a_c$ at its initial value $8.00\ \mathrm{m/s^2}$ while the car slows down: $a_c = v^2/R$ falls with $v$, which is exactly why the total acceleration direction rotates during the braking.

</details>

### 4. Crabbing into the wind: recovering the wind and planning two legs

`kinematics-2d/HQ-4` &middot; difficulty: hard

Concepts: relative motion; Galilean transformation of velocity; crosswind; quadratic flight-time equation

An aircraft flies at a constant **airspeed** of $500.0\ \mathrm{km/h}$ through a steady horizontal wind.

* **First leg:** it flies from $A$ to $B$, where $B$ lies $720.0\ \mathrm{km}$ due east of $A$. Its **heading** (the direction of its velocity *relative to the air*) is $5.00^\circ$ **north of east**, and the flight takes $1.50\ \mathrm{h}$.
* **Second leg:** from $A$ it flies to $C$, where $C$ lies $720.0\ \mathrm{km}$ due east **and** $400.0\ \mathrm{km}$ north of $A$, with the same airspeed $500.0\ \mathrm{km/h}$. On this leg it flies a straight path from $A$ to $C$.

Take $x$ east and $y$ north; all speeds in this problem are in $\mathrm{km/h}$, so no unit conversion is needed.

(a) Determine the **wind's velocity vector**, its **speed**, and the **direction it blows from**.

(b) On the second leg, what **heading** (relative to the air) must the aircraft fly, and how **long** does that flight take?

(c) Finally the aircraft flies straight back from $C$ to $A$ at the same airspeed. What **heading** does it need, and how **long** does that take?

<details><summary>Worked solution</summary>

**Route.** Galilean transformation of velocity: the ground velocity is the air velocity plus the wind velocity,
$$\vec G = \vec V_{\rm air} + \vec W$$
Because the wind is constant and the air velocity is constant in magnitude and direction on each leg, the ground velocity is constant, so **each ground path is a straight line** and $\vec G = \vec D/T$.

**(a) The wind.** On the first leg the ground track is due east and the distance is $720.0\ \mathrm{km}$ in $1.50\ \mathrm{h}$, so
$$\vec G = (720.0/1.50,\ 0) = (480.0,\ 0)\ \mathrm{km/h}$$
The air velocity is $500.0\ \mathrm{km/h}$ at $5.00^\circ$ north of east:
$$\vec V_{\rm air} = 500.0\,(\cos 5.00^\circ,\ \sin 5.00^\circ) = (498.10,\ 43.58)\ \mathrm{km/h}$$
Therefore the wind is $\vec W = \vec G - \vec V_{\rm air} = (-18.097,\ -43.578)\ \mathrm{km/h}$, with
$$|\vec W| = \sqrt{18.097^2 + 43.578^2} = 47.19\ \mathrm{km/h}$$
The wind vector points towards the south-south-west, so it comes **from** the north-north-east, $22.55^\circ$ east of north. (Physically: the aircraft must point $5.00^\circ$ north of its ground track because the wind is blowing it south.)

**(b) The second leg.** With $\vec D = (720.0,\ 400.0)\ \mathrm{km}$ the constant ground velocity is $\vec G = \vec D/T$, and the air velocity must be $\vec V_{\rm air} = \vec D/T - \vec W$ with $|\vec V_{\rm air}| = 500.0$:
$$\left|\frac{\vec D}{T} - \vec W\right|^2 = 500.0^2\quad\Longrightarrow\quad (|\vec W|^2 - 500.0^2)T^2 - 2(\vec D\cdot\vec W)\,T + |\vec D|^2 = 0$$
With $|\vec D|^2 = 720.0^2 + 400.0^2 = 678\,400\ \mathrm{km^2}$, $\vec D\cdot\vec W = 720.0(-18.097) + 400.0(-43.578) = -30\,461\ \mathrm{km^2/h}$ and $|\vec W|^2 - 500.0^2 = -247\,773.5$:
$$-247\,773.5\,T^2 + 60\,922\,T + 678\,400 = 0\quad\Longrightarrow\quad T = \frac{60\,922 \pm \sqrt{60\,922^2 + 4(247\,773.5)(678\,400)}}{2(247\,773.5)}$$
The square root is $822\,235$, so the roots are $T = 1.782\ \mathrm{h}$ and $T = -1.536\ \mathrm{h}$; only the positive one is physical. Hence
$$\vec G = \frac{(720.0,\ 400.0)}{1.782} = (404.00,\ 224.44)\ \mathrm{km/h},\qquad \vec V_{\rm air} = \vec G - \vec W = (422.10,\ 268.02)\ \mathrm{km/h}$$
with $|\vec V_{\rm air}| = 500.00\ \mathrm{km/h}$ ✓ (the check that the construction is consistent). The heading is
$$\theta = \arctan\frac{268.02}{422.10} = 32.41^\circ \ \text{north of east}$$
Note that the straight line $A\to C$ is at $29.05^\circ$, so the aircraft **crabs** about $3.36^\circ$ further north into the wind.

**(c) The return leg.** Now $\vec D' = (-720.0,\ -400.0)$, so $\vec D'\cdot\vec W = +30\,461$ and the quadratic is $247\,773.5\,T^2 + 60\,922\,T - 678\,400 = 0$, giving the positive root $T = 1.536\ \mathrm{h}$. Then
$$\vec G = (-468.66,\ -260.36)\ \mathrm{km/h},\qquad \vec V_{\rm air} = \vec G - \vec W = (-450.56,\ -216.79)\ \mathrm{km/h},\qquad |\vec V_{\rm air}| = 500.00\ \mathrm{km/h}\ \checkmark$$
which is a heading $25.69^\circ$ **south of west**. The return is *faster* than the outward leg (1.536 h against 1.782 h) because on this leg the southward component of the wind is largely in the direction of travel.

**Final answer.** (a) $\vec W = (-18.10,\ -43.58)\ \mathrm{km/h}$, i.e. a wind of $47.19\ \mathrm{km/h}$ blowing **from $22.6^\circ$ east of north** (a north-north-easterly wind); (b) heading $32.41^\circ$ north of east, flight time $1.782\ \mathrm{h}$; (c) heading $25.69^\circ$ south of west, flight time $1.536\ \mathrm{h}$.

**The trap.** The first trap is to treat the **heading** as the ground track: the heading $5.00^\circ$ north of east is the direction of the velocity *relative to the air*, while the aircraft's actual track over the ground was due east. The second trap is to add the wind to the ground velocity instead of subtracting it — the correct relation is $\vec W = \vec G - \vec V_{\rm air}$. A third trap is to insist that the aircraft's ground path must be the straight line $A\to C$ **and** that its air velocity must point along that line; in a wind the aircraft must crab, so its air velocity is tilted $3.36^\circ$ away from its ground track, and the flight time is set by the quadratic above rather than by $|AC|/|\vec V_{\rm air}|$.

</details>

---

## Forces and Newton's Laws

`forces` &mdash; 5 questions

### 1. Crate on a belt that accelerates, matches and then brakes

`forces/HQ-1` &middot; difficulty: hard

Concepts: static friction as an inequality versus kinetic friction as an equality; friction opposes relative sliding, not motion relative to the ground; multi-phase kinematics with a piecewise-constant acceleration; free-body diagram and Newton's second law

**Exam link.** May 2020 Q13 — the friction budget on an inclined conveyor belt before the sand slips

A wooden crate of mass $m = 6.0\,\mathrm{kg}$ is dropped onto a horizontal conveyor belt at $t = 0$. At that instant crate and belt are both momentarily at rest, but the motor drives the belt uniformly to the right at $a_b = 6.00\,\mathrm{m/s^2}$ until it reaches a constant belt speed $v_b = 3.00\,\mathrm{m/s}$, after which the belt runs at that constant speed.

The coefficient of static friction between crate and belt is $\mu_s = 0.55$ and the coefficient of kinetic friction is $\mu_k = 0.40$. Use $g = 9.81\,\mathrm{m/s^2}$, take right as positive, and neglect everything except the horizontal forces on the crate.

**(a)** Does the crate stay locked to the belt, or does it slip? Justify the answer by comparing the friction force that would be *required* with the friction force that is *available*.

**(b)** While the crate is slipping relative to the belt, what is its acceleration? For how long does it slip, and what is its speed at the instant it stops slipping?

**(c)** How far does the crate travel relative to the ground from $t = 0$ until it stops slipping? How far does the belt travel in the same time, and how much belt passes under the crate?

**(d)** The belt is then braked at $6.00\,\mathrm{m/s^2}$ until it stops, and then stays at rest. Describe the crate's motion during braking and find how far the crate slides relative to the belt before the two are finally at rest relative to each other.

**(e)** What is the largest belt acceleration for which the crate never slips at all?

<details><summary>Worked solution</summary>

**(a) It slips.** The crate's free-body diagram contains weight $mg$ down, the normal force $n = mg = 58.86\,\mathrm{N}$ up, and one horizontal friction force. To stay locked to the belt the crate would have to accelerate at $a_b$, which needs a horizontal friction force

$$f_{\text{req}} = ma_b = 6.0\,\mathrm{kg}\times 6.00\,\mathrm{m/s^2} = 36.0\,\mathrm{N}.$$

The largest static friction available is

$$f_{s,\max} = \mu_s n = \mu_s mg = 0.55\times 6.0\times 9.81 = 32.4\,\mathrm{N}.$$

Since $36.0\,\mathrm{N} > 32.4\,\mathrm{N}$, static friction cannot hold the crate: it breaks loose immediately and kinetic friction applies for all $t > 0$.

**(b) The friction points *forwards*.** While the belt slides forward under the crate, the relative sliding is forwards, so the friction on the crate points forwards too, with $f_k = \mu_k mg = 0.40\times 58.86 = 23.54\,\mathrm{N}$ and

$$a_c = \frac{f_k}{m} = \mu_k g = 3.924\,\mathrm{m/s^2}.$$

The belt reaches $v_b$ at $t_b = v_b/a_b = 0.500\,\mathrm{s}$, at which moment the crate has only $v_c = a_c t_b = 1.962\,\mathrm{m/s}$, so the belt is still sliding forward under it. After $t_b$ the belt holds $3.00\,\mathrm{m/s}$ while the crate keeps accelerating at $3.924\,\mathrm{m/s^2}$ until it catches up:

$$\Delta t = \frac{v_b - v_c(t_b)}{a_c} = \frac{3.00 - 1.962}{3.924} = 0.2645\,\mathrm{s},\qquad t^* = 0.500 + 0.2645 = 0.765\,\mathrm{s}.$$

At $t^*$ the crate moves at $3.00\,\mathrm{m/s}$. From then on it needs *no* friction at all to keep moving with the belt (constant velocity, zero net force), so it stays locked with $f_s = 0$.

**(c)** The crate accelerates at a constant $3.924\,\mathrm{m/s^2}$ from rest to $3.00\,\mathrm{m/s}$, so

$$s_{\text{crate}} = \tfrac12 a_c (t^*)^2 = 1.147\,\mathrm{m}.$$

The belt covers $s_{\text{belt}} = \tfrac12 a_b t_b^2 + v_b\,\Delta t = 0.750 + 0.794 = 1.544\,\mathrm{m}$, so the length of belt that passes under the crate is $1.544 - 1.147 = 0.397\,\mathrm{m}$.

**(d)** Now the belt decelerates at $6.00\,\mathrm{m/s^2}$ while the crate can only decelerate at $\mu_k g = 3.924\,\mathrm{m/s^2}$, so the crate slides *forwards* over the belt and the friction on it now points *backwards*. The crate therefore slows uniformly from $3.00\,\mathrm{m/s}$ to rest, covering

$$s_{\text{crate, brake}} = \frac{v_b^2}{2\,\mu_k g} = \frac{9.00}{7.848} = 1.147\,\mathrm{m},$$

while the belt stops after $0.500\,\mathrm{s}$ having covered $v_b^2/(2a_b) = 0.750\,\mathrm{m}$. The crate therefore slides $1.147 - 0.750 = 0.397\,\mathrm{m}$ forwards over the belt before both are at rest.

**(e)** Locking requires $ma_b \le \mu_s mg$, i.e.

$$a_b \le \mu_s g = 0.55\times 9.81 = 5.40\,\mathrm{m/s^2}.$$

**Final answer.** (a) The crate slips at once: $36.0\,\mathrm{N}$ required against $32.4\,\mathrm{N}$ available. (b) $a_c = \mu_k g = +3.92\,\mathrm{m/s^2}$ (forward); slipping ends at $t^* = 0.765\,\mathrm{s}$ with $v = 3.00\,\mathrm{m/s}$. (c) Crate travels $1.15\,\mathrm{m}$, belt travels $1.54\,\mathrm{m}$, so $0.397\,\mathrm{m}$ of belt passes under the crate. (d) During braking the crate slides $0.397\,\mathrm{m}$ forward over the belt. (e) $a_b \le \mu_s g = 5.40\,\mathrm{m/s^2}$.

**The trap.** Friction on the crate is drawn opposing the crate's motion relative to the *ground*, so in (b) the friction is taken to point backwards and the crate is decelerated. Friction opposes the *relative* sliding of the two surfaces in contact: while the belt accelerates forward under the crate the friction on the crate is forward, and it only reverses when the belt brakes. The second trap is assuming the crate stays locked to the belt because $\mu_s$ looks large.

</details>

### 2. The pull that just breaks a crate loose

`forces/HQ-2` &middot; difficulty: hard

Concepts: static friction as an inequality that adapts to the applied force; the normal force as a consequence of the perpendicular equation; optimising the pull angle; the jump from static to kinetic friction at breakaway

**Exam link.** May 2017 Q4 — how many boxes an angled pull can drag along a rough floor

A crate of mass $m = 8.0\,\mathrm{kg}$ rests on a rough horizontal floor. The coefficients are $\mu_s = 0.45$ (static) and $\mu_k = 0.30$ (kinetic). A rope pulls the crate at an angle $\theta$ above the horizontal with a force $F$; the pull must be large enough to break the crate loose but small enough not to lift it off the floor. Use $g = 9.81\,\mathrm{m/s^2}$.

**(a)** Write down the condition on $F$ and $\theta$ for the crate to stay at rest, showing explicitly where the normal force enters.

**(b)** Find the *smallest* force $F_{\min}$ that will start the crate moving, and the angle $\theta^*$ at which it must be applied.

**(c)** The crate is just broken loose by the force from (b), and the pull is held at that same force and angle. Find the acceleration of the crate immediately afterwards and explain why it is not zero.

**(d)** Once the crate is sliding, what is the smallest force that will keep it moving at constant velocity, and at what angle?

<details><summary>Worked solution</summary>

**(a)** The free-body diagram has four forces: weight $mg$ down, normal force $n$ up, the pull $F$ at angle $\theta$, and friction along the floor. Vertically there is no acceleration, so

$$n + F\sin\theta - mg = 0 \;\Longrightarrow\; n = mg - F\sin\theta .$$

The upward component of the pull *reduces* the normal force and therefore the friction budget. Horizontally the crate is at rest, so the static friction must exactly equal the horizontal pull, $f_s = F\cos\theta$, while static friction is only guaranteed to satisfy

$$f_s \le \mu_s n = \mu_s(mg - F\sin\theta).$$

Combining,

$$F\cos\theta \le \mu_s mg - \mu_s F\sin\theta \;\Longrightarrow\; F(\cos\theta + \mu_s\sin\theta) \le \mu_s mg,$$

i.e. the crate stays put provided $F \le F_{\text{th}}(\theta) = \dfrac{\mu_s mg}{\cos\theta + \mu_s\sin\theta}$ and $F\sin\theta \le mg$ so that contact is kept.

**(b)** $F_{\min}$ is the smallest value of $F_{\text{th}}$, so we maximise the denominator $D(\theta) = \cos\theta + \mu_s\sin\theta$: $D' = -\sin\theta + \mu_s\cos\theta = 0$, giving

$$\tan\theta^* = \mu_s,\qquad \theta^* = \arctan(0.45) = 24.2^\circ,$$

at which $D = \sqrt{1+\mu_s^2} = 1.0966$. Hence

$$F_{\min} = \frac{\mu_s mg}{\sqrt{1+\mu_s^2}} = \frac{0.45\times 78.48}{1.0966} = 32.2\,\mathrm{N}.$$

The crate is not lifted: $F_{\min}\sin\theta^* = 13.2\,\mathrm{N} \ll mg = 78.5\,\mathrm{N}$, so $n = mg - F\sin\theta^* = 65.3\,\mathrm{N}$, and indeed $F_{\min}\cos\theta^* = 29.4\,\mathrm{N} = \mu_s n$.

**(c)** Once the crate slides, the friction drops to $f_k = \mu_k n = 0.30\times 65.26 = 19.58\,\mathrm{N}$. The normal force is unchanged, because the pull is unchanged and there is still no vertical acceleration. Newton 2 along the floor gives

$$ma = F_{\min}\cos\theta^* - f_k = 29.37 - 19.58 = 9.79\,\mathrm{N} \;\Longrightarrow\; a = \frac{9.79}{8.0} = 1.22\,\mathrm{m/s^2}.$$

It is not zero because the force that was balancing the pull was *static* friction sitting at its maximum value; kinetic friction is smaller by the factor $\mu_k/\mu_s = 0.667$, so the net force jumps from $0$ to $F_{\min}\cos\theta^*(1-\mu_k/\mu_s) = 9.79\,\mathrm{N}$ the instant the crate breaks loose.

**(d)** Constant velocity means $a = 0$, so $F = \dfrac{\mu_k mg}{\cos\theta + \mu_k\sin\theta}$. Minimising in the same way gives $\tan\theta = \mu_k$, i.e. $\theta = 16.7^\circ$, and

$$F_{cv} = \frac{\mu_k mg}{\sqrt{1+\mu_k^2}} = \frac{0.30\times 78.48}{1.0440} = 22.6\,\mathrm{N}.$$

So $32.2\,\mathrm{N}$ starts the crate moving but only $22.6\,\mathrm{N}$ keeps it moving at constant speed — the classic "harder to start than to keep going".

**Final answer.** (a) $n = mg - F\sin\theta$ and the rest condition is $F(\cos\theta + \mu_s\sin\theta) \le \mu_s mg$. (b) $F_{\min} = 32.2\,\mathrm{N}$ at $\theta^* = 24.2^\circ$ (then $n = 65.3\,\mathrm{N}$). (c) $a = 1.22\,\mathrm{m/s^2}$ forward. (d) $22.6\,\mathrm{N}$ at $\theta = 16.7^\circ$.

**The trap.** Treating $f = \mu_s n$ (or $\mu_k n$) as the *actual* friction force instead of the maximum available static friction, and setting $F\cos\theta = \mu_s n$ for a static problem. Static friction is an inequality that adapts to the situation; the equality holds only at the threshold. The second trap is keeping $\mu_s$ in the acceleration of (c): once the crate is sliding the friction is $\mu_k n$, so the acceleration jumps from zero to a finite value.

</details>

### 3. Does it even move, and which way?

`forces/HQ-3` &middot; difficulty: hard

Concepts: multi-body systems linked by an inextensible rope over an ideal pulley; the static-friction threshold decides whether a system moves at all; the direction of kinetic friction follows the relative sliding; tension in a shared rope and the cancellation of internal forces

**Exam link.** December 2024 Q5 — a block on a rough table whose friction reverses direction when it passes over a pulley

An ideal (massless, frictionless) pulley at the top of a rough incline carries a massless, inextensible rope. One end of the rope carries a block of mass $M = 4.0\,\mathrm{kg}$ that rests on the incline; the other end carries a hanging block of mass $m = 3.5\,\mathrm{kg}$. The incline makes an angle $\theta = 30.0^\circ$ with the horizontal, the coefficient of static friction between block and incline is $\mu_s = 0.35$ and the coefficient of kinetic friction is $\mu_k = 0.25$. The system is released from rest. Use $g = 9.81\,\mathrm{m/s^2}$.

**(a)** If the system were at rest, what tension would the rope carry and what static friction force would the block on the incline need? Can that friction force be supplied?

**(b)** Does the system move at all? If it does, which way? Justify the direction from the numbers, not from the picture.

**(c)** If it moves, find the acceleration of both blocks and the tension in the rope.

**(d)** For which values of the hanging mass $m$ would the system be exactly on the threshold of slipping, and over what range of $m$ would it stay at rest?

<details><summary>Worked solution</summary>

**(a) The static check comes first.** A stationary hanging block needs a rope tension

$$T = mg = 3.5\times 9.81 = 34.34\,\mathrm{N}.$$

For the block on the incline (up-slope positive) the rope pulls up the slope with $34.34\,\mathrm{N}$ while gravity pulls down it with $Mg\sin\theta = 4.0\times 9.81\times 0.5 = 19.62\,\mathrm{N}$. Without friction the block would be dragged *up* the slope, so the friction would have to act *down* the slope with

$$f_s = T - Mg\sin\theta = 34.34 - 19.62 = 14.72\,\mathrm{N}.$$

The normal force is $n = Mg\cos\theta = 4.0\times 9.81\times 0.86603 = 33.98\,\mathrm{N}$, so the largest static friction is $\mu_s n = 0.35\times 33.98 = 11.89\,\mathrm{N}$. Since $14.72\,\mathrm{N} > 11.89\,\mathrm{N}$ the required friction cannot be supplied, so the system does move.

**(b) The hanging mass descends.** The incline can supply at most $Mg\sin\theta + \mu_s Mg\cos\theta = 19.62 + 11.89 = 31.51\,\mathrm{N}$ of downhill pull, while the hanging mass supplies $mg = 34.34\,\mathrm{N}$. Since $34.34 > 31.51$, the hanging block goes down and the block on the incline is dragged *up* the slope. The kinetic friction on the incline block therefore acts *down* the slope, opposing its upward relative sliding.

**(c)** Take the hanging block's downward direction as positive and the incline block's uphill direction as positive (they are the same rope direction). For the hanging block, $ma = mg - T$. For the incline block, $Ma = T - Mg\sin\theta - f_k$ with $f_k = \mu_k n = 0.25\times 33.98 = 8.50\,\mathrm{N}$ down the slope. Adding the two equations cancels the internal tension:

$$(M+m)a = mg - Mg\sin\theta - \mu_k Mg\cos\theta,$$

$$a = g\,\frac{m - M\sin\theta - \mu_k M\cos\theta}{M+m} = 9.81\,\frac{3.5 - 2.0 - 0.86603}{7.5} = 9.81\frac{0.63397}{7.5} = 0.829\,\mathrm{m/s^2}.$$

The tension follows from the hanging block, $T = m(g-a) = 3.5(9.81 - 0.829) = 31.43\,\mathrm{N}$, and the incline block agrees: $Ma + Mg\sin\theta + f_k = 3.32 + 19.62 + 8.50 = 31.43\,\mathrm{N}$. Note $T < mg$, the signature of a body accelerating downwards.

**(d) There are two thresholds, because the friction can point either way.** The static condition is an inequality: the hanging block at rest needs $T = mg$, so the incline block needs $f_s = mg - Mg\sin\theta$ of friction (down the slope when $mg > Mg\sin\theta$, up the slope when $mg < Mg\sin\theta$), and static friction can only supply $|f_s| \le \mu_s Mg\cos\theta$. The system therefore stays at rest exactly when

$$|mg - Mg\sin\theta| \le \mu_s Mg\cos\theta \;\Longrightarrow\; M(\sin\theta - \mu_s\cos\theta) \le m \le M(\sin\theta + \mu_s\cos\theta),$$

i.e. for $0.788\,\mathrm{kg} \le m \le 3.212\,\mathrm{kg}$. The two edges of that window are the two thresholds:

$$m_{\text{crit}} = M(\sin\theta + \mu_s\cos\theta) = 4.0(0.5 + 0.35\times 0.86603) = 3.212\,\mathrm{kg},$$

with the friction at its maximum and directed *down* the slope (the hanging mass is about to descend), and

$$m_{\text{low}} = M(\sin\theta - \mu_s\cos\theta) = 4.0(0.5 - 0.35\times 0.86603) = 0.788\,\mathrm{kg},$$

with the friction at its maximum and directed *up* the slope (the incline block is about to slide down). Both edges are physical, not artefacts of the algebra: the lower one exists because $\tan 30^\circ = 0.577 > \mu_s = 0.35$, so once the rope is too light the incline block slides down unaided. The edge that answers this question is the upper one, $m = 3.212\,\mathrm{kg}$, because the given $m = 3.5\,\mathrm{kg}$ lies above the static window and the hanging mass descends, exactly as found in (b). Check: with the critical mass $m_{\text{crit}} = 3.212\,\mathrm{kg}$, $m_{\text{crit}}\,g = 31.51\,\mathrm{N}$, so the friction needed is $31.51 - 19.62 = 11.89\,\mathrm{N} = \mu_s Mg\cos\theta$ exactly.

**Final answer.** (a) A static state would need $T = 34.34\,\mathrm{N}$ and $f_s = 14.72\,\mathrm{N}$ down the slope, but only $\mu_s n = 11.89\,\mathrm{N}$ is available, so the system moves. (b) $m$ descends and $M$ is dragged up the slope. (c) $a = 0.829\,\mathrm{m/s^2}$ and $T = 31.4\,\mathrm{N}$. (d) The thresholds are $m = 3.212\,\mathrm{kg}$ (friction down the slope, hanging mass about to descend, the edge that applies to the given $m = 3.5\,\mathrm{kg}$) and $m = 0.788\,\mathrm{kg}$ (friction up the slope, incline block about to slide down); the system stays at rest only for $0.788\,\mathrm{kg} \le m \le 3.212\,\mathrm{kg}$.

**The trap.** Reading the picture and assuming that the block on the incline slides *down* the slope, so that the kinetic friction acts up the slope. Friction follows the *relative* sliding, and here the hanging mass is heavy enough to drag the incline block upwards. A second trap is to skip the static-friction check and then use the maximum static friction $f = \mu_s n$ during the motion instead of $f_k = \mu_k n$: the acceleration then comes out as $0.376\,\mathrm{m/s^2}$ and the tension as $33.0\,\mathrm{N}$ instead of $31.4\,\mathrm{N}$. A third trap is to solve only the branch $mg = Mg\sin\theta + \mu_s Mg\cos\theta$ in (d) and report a single threshold, missing that the static window has two edges: $0.788\,\mathrm{kg}$, where the incline block is about to slide down, and $3.212\,\mathrm{kg}$, where the hanging mass is about to descend.

</details>

### 4. A lamp on two strings: when does a string go slack?

`forces/HQ-4` &middot; difficulty: hard

Concepts: equilibrium of concurrent forces; two-component resolution of two tensions; a string can pull but never push, so a tension must not be negative; boundary conditions where a constraint becomes active

**Exam link.** May 2020 Q11 and Q12 — the ratio and the absolute value of the two string tensions for a lamp in equilibrium

A lamp of mass $m = 3.0\,\mathrm{kg}$ hangs in equilibrium from two strings attached to the ceiling. The left-hand string makes an angle $\theta_1 = 55.0^\circ$ with the horizontal ceiling and pulls the lamp up and to the left; the right-hand string makes an angle $\theta_2 = 35.0^\circ$ with the ceiling and pulls the lamp up and to the right. A horizontal force $F$ is then applied to the lamp, positive to the right. Use $g = 9.81\,\mathrm{m/s^2}$.

**(a)** Find the two tensions $T_1$ and $T_2$ as functions of $F$.

**(b)** For which values of $F$ can the lamp still be in static equilibrium with both strings taut?

**(c)** At the largest admissible value of $F$, which string goes slack and what is the tension in the other one? What happens if $F$ is made larger than that?

**(d)** At the most negative admissible value of $F$, which string goes slack and what is the tension in the other one?

<details><summary>Worked solution</summary>

**(a) Two equations, two unknowns.** The free-body diagram of the lamp contains $T_1$ along the left string (up and to the left, at $\theta_1$ to the horizontal), $T_2$ along the right string (up and to the right, at $\theta_2$ to the horizontal), the weight $mg$ downwards and $F$ horizontally to the right. Resolving,

$$-T_1\cos\theta_1 + T_2\cos\theta_2 + F = 0 \qquad\text{(horizontal)},$$
$$T_1\sin\theta_1 + T_2\sin\theta_2 = mg \qquad\text{(vertical)}.$$

Eliminating the tensions with the identity $\sin(\theta_1+\theta_2) = \sin\theta_1\cos\theta_2 + \cos\theta_1\sin\theta_2$ gives

$$T_2 = \frac{mg\cos\theta_1 - F\sin\theta_1}{\sin(\theta_1+\theta_2)},\qquad T_1 = \frac{mg\cos\theta_2 + F\sin\theta_2}{\sin(\theta_1+\theta_2)}.$$

Here $\theta_1 + \theta_2 = 90.0^\circ$, so $\sin(\theta_1+\theta_2) = 1$ and the two tensions are simply

$$T_1 = mg\cos 35^\circ + F\sin 35^\circ = 24.11\,\mathrm{N} + 0.5736\,F,$$
$$T_2 = mg\cos 55^\circ - F\sin 55^\circ = 16.88\,\mathrm{N} - 0.8192\,F,$$

with $F$ in newtons. Check at $F = 0$: horizontally $24.11\cos 55^\circ = 13.83\,\mathrm{N} = 16.88\cos 35^\circ$, and vertically $24.11\sin 55^\circ + 16.88\sin 35^\circ = 19.75 + 9.68 = 29.43\,\mathrm{N} = mg$.

**(b) A string can only pull.** Both tensions must be non-negative:

$$T_2 \ge 0 \;\Longrightarrow\; F \le mg\cot\theta_1 = \frac{29.43}{\tan 55^\circ} = 20.61\,\mathrm{N},$$
$$T_1 \ge 0 \;\Longrightarrow\; F \ge -mg\cot\theta_2 = -\frac{29.43}{\tan 35^\circ} = -42.03\,\mathrm{N}.$$

So static equilibrium is possible only for $-42.03\,\mathrm{N} \le F \le 20.61\,\mathrm{N}$.

**(c)** At $F = +20.61\,\mathrm{N}$ we get $T_2 = 0$: the right-hand string goes slack and the lamp hangs from the left string alone. The tension there is $T_1 = 24.11 + 0.5736\times 20.61 = 35.93\,\mathrm{N}$; check $T_1\sin 55^\circ = 29.43\,\mathrm{N} = mg$ and $T_1\cos 55^\circ = 20.61\,\mathrm{N}$, which balances $F$. If $F$ is made larger the formula would return $T_2 < 0$, i.e. the string would have to *push*, which it cannot. In reality the right-hand string slackens, $T_2 = 0$, and the lamp swings about the left-hand anchor; the static equations no longer apply and the tension in the slack string stays zero until the lamp swings back far enough to tighten it.

**(d)** At $F = -42.03\,\mathrm{N}$ (that is, $42.03\,\mathrm{N}$ to the left) the left-hand string goes slack, $T_1 = 0$, and the lamp hangs from the right string alone with

$$T_2 = \frac{mg}{\sin 35^\circ} = \frac{29.43}{0.5736} = 51.31\,\mathrm{N}.$$

**Final answer.** (a) $T_1 = 24.11\,\mathrm{N} + 0.5736\,F$ and $T_2 = 16.88\,\mathrm{N} - 0.8192\,F$ ($F$ in newtons). (b) Equilibrium with both strings taut only for $-42.0\,\mathrm{N} \le F \le 20.6\,\mathrm{N}$. (c) At $F = +20.6\,\mathrm{N}$ the right-hand string goes slack and $T_1 = 35.9\,\mathrm{N}$; for larger $F$ the lamp swings and $T_2 = 0$. (d) At $F = -42.0\,\mathrm{N}$ the left-hand string goes slack and $T_2 = 51.3\,\mathrm{N}$.

**The trap.** Substituting into the tension formulas and quoting the negative result as a 'negative tension', or taking its magnitude. A string can only pull, so $T < 0$ means that string has gone slack: its tension is $0$ and the lamp is no longer in equilibrium. The second trap is swapping $\sin$ and $\cos$ because the angles are measured from the horizontal ceiling rather than from the vertical.

</details>

### 5. How fast can the car take the banked curve?

`forces/HQ-5` &middot; difficulty: hard

Concepts: two-component force balance on a tilted surface; static friction as an inequality with two possible directions; centripetal force as the net force, not an extra force; frictionless ideal speed versus the widened speed range with friction

**Exam link.** May 2020 Q9 — the centripetal force on a body in uniform circular motion

A road is banked at an angle $\theta = 15.0^\circ$ above the horizontal and curves with radius $R = 40.0\,\mathrm{m}$ measured to the centre of the circle. A car of mass $m = 1200\,\mathrm{kg}$ drives around the curve at constant speed. The tyres and the road surface have a coefficient of static friction $\mu_s = 0.20$. Use $g = 9.81\,\mathrm{m/s^2}$.

**(a)** At what speed could the car take the curve if there were no friction at all? Give the normal force at that speed.

**(b)** Friction lets the car take the curve faster and slower than that. Find the largest speed $v_{\max}$ and the smallest speed $v_{\min}$ at which the car can still hold the curve without sliding.

**(c)** A particular driver takes the curve at $v = 12.0\,\mathrm{m/s}$. What is the smallest coefficient of static friction that would let the car hold the curve at that speed?

<details><summary>Worked solution</summary>

**Geometry first.** The road surface is tilted at $\theta$, so the normal force $N$ is perpendicular to the surface and points up and *inwards*, while the friction force $f_s$ acts *along* the surface, i.e. at angle $\theta$ above the horizontal — up the bank (outwards) or down the bank (inwards). Resolving both of those tilted directions is the whole difficulty of the problem.

**(a) Frictionless.** Vertically $N\cos\theta = mg$, so $N = mg/\cos\theta = 1200\times 9.81/0.96593 = 12.19\,\mathrm{kN}$. Horizontally the inward component supplies the centripetal force, $N\sin\theta = mv^2/R$, which gives

$$v^2 = gR\tan\theta \;\Longrightarrow\; v = \sqrt{9.81\times 40.0\times 0.26795} = 10.25\,\mathrm{m/s}.$$

Note that the speed does not depend on the mass; only the force does.

**(b) The general balance.** Let $f_s$ be positive when it points up the bank (outwards). Then

$$N\cos\theta + f_s\sin\theta = mg \qquad\text{(vertical)},$$
$$N\sin\theta - f_s\cos\theta = \frac{mv^2}{R} \qquad\text{(horizontal, inwards)},$$

and the condition is $|f_s| \le \mu_s N$.

*Largest speed:* the car is about to slide *up* the bank, so friction points *down* the bank (inwards), $f_s = -\mu_s N$. Then $N(\cos\theta - \mu_s\sin\theta) = mg$ and $N(\sin\theta + \mu_s\cos\theta) = mv^2/R$, so

$$v_{\max}^2 = gR\,\frac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta} = 392.4\,\frac{0.258819 + 0.193185}{0.965926 - 0.051764} = 392.4\times 0.494453 = 194.02,$$

$$v_{\max} = 13.93\,\mathrm{m/s}.$$

*Smallest speed:* the car is about to slide *down* the bank, so friction points *up* the bank (outwards), $f_s = +\mu_s N$. Then $N(\cos\theta + \mu_s\sin\theta) = mg$ and $N(\sin\theta - \mu_s\cos\theta) = mv^2/R$, giving

$$v_{\min}^2 = gR\,\frac{\sin\theta - \mu_s\cos\theta}{\cos\theta + \mu_s\sin\theta} = 392.4\,\frac{0.258819 - 0.193185}{0.965926 + 0.051764} = 392.4\times 0.064492 = 25.31,$$

$$v_{\min} = 5.03\,\mathrm{m/s}.$$

So the curve can be held anywhere in $5.03\,\mathrm{m/s} \le v \le 13.93\,\mathrm{m/s}$, with the frictionless $10.25\,\mathrm{m/s}$ sitting in the middle.

**(c)** For a general speed, eliminating $N$ and $f_s$ from the two balance equations gives

$$f_s = mg\sin\theta - \frac{mv^2}{R}\cos\theta,\qquad N = mg\cos\theta + \frac{mv^2}{R}\sin\theta .$$

At $v = 12.0\,\mathrm{m/s}$, $v^2/R = 144.0/40.0 = 3.60\,\mathrm{m/s^2}$, so per unit mass

$$f_s/m = 9.81(0.258819) - 3.60(0.965926) = 2.53902 - 3.47733 = -0.9383\,\mathrm{m/s^2},$$

(the negative sign says friction must point down the bank, inwards), and

$$N/m = 9.81(0.965926) + 3.60(0.258819) = 9.47574 + 0.93175 = 10.4075\,\mathrm{m/s^2}.$$

Hence the smallest coefficient that will hold the curve is

$$\mu_{s,\min} = \frac{|f_s|}{N} = \frac{0.9383}{10.4075} = 0.0902 .$$

**Final answer.** (a) $v = 10.25\,\mathrm{m/s}$ with $N = 12.2\,\mathrm{kN}$. (b) $v_{\min} = 5.03\,\mathrm{m/s}$ and $v_{\max} = 13.93\,\mathrm{m/s}$, so the curve is holdable for $5.03 \le v \le 13.93\,\mathrm{m/s}$. (c) $\mu_s \ge 0.0902$.

**The trap.** Treating the friction force as horizontal, or taking the normal force to be $mg$, instead of resolving both $N$ and $f_s$ in the frame tilted by the road surface. Because the friction acts along the bank, the normal force itself changes with the speed ($N = mg/(\cos\theta \mp \mu_s\sin\theta)$), so the answer is *not* the simpler $v^2 = gR(\tan\theta \pm \mu_s)$. A second trap is quoting only the frictionless speed and missing that friction widens the range of speeds the curve can be taken at.

</details>

---

## Equations of Motion and Numerical Simulation

`equations-of-motion` &mdash; 5 questions

### 1. Explicit Euler's secular energy drift, derived exactly

`equations-of-motion/HQ-1` &middot; difficulty: hard

Concepts: explicit Euler integrator and its local truncation error; mass-spring harmonic oscillator; eigenvalue analysis of a linear update map; energy conservation as a diagnostic of a numerical scheme; step-size convergence and half-angle phase error

**Exam link.** Course quiz 9 (Exams/all quizzes.pdf, 'Equations of motion') — setting up and integrating the equations of motion; the same oscillator the course's Simulation notebook integrates with Euler, Euler-Cromer and solve_ivp

A mass $m = 1.00\ \mathrm{kg}$ is attached to an ideal spring of stiffness $k = 10.0\ \mathrm{N/m}$ and moves on a frictionless horizontal surface. It is displaced to $x_0 = 0.100\ \mathrm{m}$ and released from rest ($v_0 = 0$). The exact equation of motion is $m\ddot x = -kx$, so the exact motion is a sinusoid with

$$\omega_0 = \sqrt{k/m} = 3.16228\ \mathrm{rad/s}, \qquad T_0 = 2\pi\sqrt{m/k} = 1.98692\ \mathrm{s}.$$

You integrate it with the **explicit Euler** scheme

$$v_{i+1} = v_i - \frac{k}{m}x_i\,\Delta t, \qquad x_{i+1} = x_i + v_i\,\Delta t,$$

using a fixed step $\Delta t = 0.0100\ \mathrm{s}$ over $t\in[0,\,10.00]\ \mathrm{s}$, i.e. $N = 1000$ steps.

**(a)** For a single Euler step, derive an *exact* expression for the change in the mechanical energy $E = \tfrac{1}{2}mv^2 + \tfrac{1}{2}kx^2$, and state what it implies about the sign of $\Delta E$.

**(b)** One Euler step is a linear map on the state $(x,v)$. Determine its eigenvalues, the exact factor by which the energy grows in one step, and hence the exact value of $E(10.00\ \mathrm{s})/E(0)$. Also give the largest $|x|$ the trajectory reaches, both as the *envelope* predicted by the analysis and as the value a direct Euler loop actually reports.

**(c)** Find the largest step size $\Delta t$ for which the amplitude growth over the whole 10.00 s run stays below 1 %.

**(d)** The scheme's numerical angular frequency is not $\omega_0$. Determine it from the eigenvalues, and use it to explain the small difference between the envelope amplitude in (b) and the sampled maximum.

<details><summary>Worked solution</summary>

**(a) One-step energy balance.** Write $a_i = -\frac{k}{m}x_i$ so that $v_{i+1} = v_i + a_i\Delta t$ and $x_{i+1} = x_i + v_i\Delta t$. Then

$$\Delta E = \tfrac{1}{2}m\bigl(v_i + a_i\Delta t\bigr)^2 + \tfrac{1}{2}k\bigl(x_i + v_i\Delta t\bigr)^2 - \tfrac{1}{2}mv_i^2 - \tfrac{1}{2}kx_i^2$$

$$= \bigl(mv_i a_i + kx_i v_i\bigr)\Delta t + \tfrac{1}{2}\bigl(ma_i^2 + kv_i^2\bigr)\Delta t^2 .$$

The linear term vanishes identically, because $ma_i = -kx_i$ gives $mv_i a_i + kx_i v_i = v_i(ma_i + kx_i) = 0$. What is left is

$$\boxed{\Delta E = \tfrac{1}{2}\bigl(ma_i^2 + kv_i^2\bigr)\,\Delta t^2 \;\ge\; 0}$$

for *every* step. Explicit Euler can only add energy (strictly, except at the equilibrium points $x_i = v_i = 0$). The error is not a random fluctuation: it is a systematic, one-signed gain.

**(b) Eigenvalues and the exact drift.** One step is

$$\begin{pmatrix}x_{i+1}\\ v_{i+1}\end{pmatrix} = M\begin{pmatrix}x_i\\ v_i\end{pmatrix},\qquad M = \begin{pmatrix}1 & \Delta t\\ -\omega_0^2\Delta t & 1\end{pmatrix}.$$

The characteristic equation $\lambda^2 - 2\lambda + 1 + \omega_0^2\Delta t^2 = 0$ gives $\lambda = 1 \pm i\omega_0\Delta t$, so $|\lambda|^2 = 1 + \omega_0^2\Delta t^2$. The map scales the ellipse $E = \text{const}$ by $|\lambda|$ in the phase plane, so the energy is multiplied by

$$E_{i+1} = |\lambda|^2 E_i = \bigl(1 + \omega_0^2\Delta t^2\bigr)E_i .$$

With $\omega_0^2\Delta t^2 = 10.0\times(0.0100)^2 = 1.000\times10^{-3}$ and $N = 1000$ steps,

$$\frac{E(10.00\ \mathrm{s})}{E(0)} = 1.001^{1000} = 2.7169239 .$$

A direct Euler loop with the same step returns $2.7169239322$ — the analytic result is exact, not an approximation. The amplitude scales by $|\lambda|$ per step, so the envelope after $N$ steps is

$$A_N = x_0\bigl(1+\omega_0^2\Delta t^2\bigr)^{N/2} = 0.100\times1.001^{500} = 0.164831\ \mathrm{m},$$

while the loop's sampled maximum is $\max_i|x_i| = 0.164334\ \mathrm{m}$ (0.30 % lower, for the reason in (d)). For comparison, the **Euler–Cromer** update $x_{i+1} = x_i + v_{i+1}\Delta t$ gives $E(10.00\ \mathrm{s})/E(0) = 0.99363$ and $\max|x| = 0.100012\ \mathrm{m}$: bounded, not drifting.

**(c) Step size for a 1 % amplitude error.** The amplitude factor over the fixed 10.00 s run is $f(\Delta t) = \bigl(1+\omega_0^2\Delta t^2\bigr)^{N/2}$ with $N = 10.00/\Delta t$, i.e. $f = (1+10\Delta t^2)^{5/\Delta t}$. Solving $f(\Delta t) = 1.0100$ by bisection on $f$ gives

$$\Delta t_{\max} = 1.99\times10^{-4}\ \mathrm{s}\quad(\text{about } 50\,000\ \text{steps}).$$

Checks: at $\Delta t = 2.0\times10^{-4}\ \mathrm{s}$, $f = 1.01005$; at $\Delta t = 1.0\times10^{-4}\ \mathrm{s}$, $f = 1.005013$ — halving the step halves the error, as a first-order method must.

**(d) Numerical frequency.** The eigenvalues have argument $\arctan(\omega_0\Delta t)$, so the scheme advances the phase by $\arctan(\omega_0\Delta t)$ per step instead of $\omega_0\Delta t$; here $\omega_0\Delta t = 3.1622777\times0.0100 = 0.031622777$. The numerical angular frequency is therefore

$$\omega_{\mathrm{num}} = \frac{\arctan(\omega_0\Delta t)}{\Delta t} = \frac{\arctan(0.031622777)}{0.01} = 3.161224\ \mathrm{rad/s},$$

i.e. 0.033 % below $\omega_0 = 3.162278\ \mathrm{rad/s}$ (numerical period 1.987580 s against the exact 1.986918 s; the period measured from the descending zero crossings of the Euler orbit is 1.987580 s). Because the turning points of the discrete orbit do not fall exactly on the sample instants, the sampled $\max|x| = 0.164334\ \mathrm{m}$ falls 0.30 % short of the envelope $0.164831\ \mathrm{m}$.

**Final answer.** $E(10.00\ \mathrm{s})/E(0) = 2.7169$ (energy more than doubles); sampled $\max|x| = 0.16433\ \mathrm{m}$ (envelope $0.16483\ \mathrm{m}$); largest step for a 1 % amplitude growth: $\Delta t \le 1.99\times10^{-4}\ \mathrm{s}$; numerical frequency $\omega_{\mathrm{num}} = 3.16122\ \mathrm{rad/s}$ instead of $3.16228\ \mathrm{rad/s}$.

**The trap.** Halving $\Delta t$ does not make explicit Euler correct — it only halves the error: the growth is *secular*, so at $\Delta t = 0.01\ \mathrm{s}$ the energy has nonetheless more than doubled after 10 s and every smaller fixed step keeps the same qualitative runaway. The related error is to read '$\Delta E \ge 0$' as 'Euler is conservative'; it is the opposite (Euler–Cromer gives $E(10)/E(0) = 0.99363$, $\max|x| = 0.100012\ \mathrm{m}$), and the fix is the scheme, not the step size.

</details>

### 2. Throwing a ball far enough against quadratic air drag

`equations-of-motion/HQ-2` &middot; difficulty: hard

Concepts: quadratic air resistance and terminal velocity; coupled first-order system for planar motion; event detection for touchdown; root-finding on the launch speed; convergence and tolerance checks

**Exam link.** Training set (December 2024) Q8 — air-drag force on a skier sliding at constant speed (265 N): the same drag law in its force-balance limit

A solid rubber ball of mass $m = 40.0\ \mathrm{g}$ and radius $r = 20.0\ \mathrm{mm}$ is thrown from a height $y_0 = 2.00\ \mathrm{m}$ above level ground at an angle $\theta = 35.0^\circ$ above the horizontal. The air is still, of density $\rho = 1.20\ \mathrm{kg/m^3}$, and $g = 9.81\ \mathrm{m/s^2}$.

Use the quadratic drag law for a sphere with form factor $c = 0.50$,

$$\vec F_d = -\tfrac{1}{2}\rho A c\, v\,\vec v,\qquad v = |\vec v|,\qquad A = \pi r^2,$$

and assume that the Reynolds number is large enough throughout the flight for the quadratic law to be the right one.

**(a)** Write the coupled first-order system for $x, y, v_x, v_y$, define $\beta = \rho A c/(2m)$, and compute $\beta$ and the terminal speed $v_\infty = \sqrt{g/\beta}$.

**(b)** Find the launch speed $v_0$ for which the ball lands **25.00 m horizontally from the launch point** — it must touch down on the ground ($y = 0$), not return to the launch height. Give the flight time as well. State the integration method and the tolerances, and show that your answer is converged.

**(c)** How much faster does the ball have to be thrown than in a vacuum to cover the same 25.00 m from the same height at the same angle? Give the drag-free launch speed.

**(d)** Two independent checks on the answer of (b): (i) what range would the same launch speed give in a vacuum, and (ii) what is the largest speed the ball reaches during the flight? Say why each of these two numbers is a useful check.

<details><summary>Worked solution</summary>

**(a) Model and parameters.** With the drag magnitude $\tfrac{1}{2}\rho A c v^2$ acting along $-\vec v$, the four-state system (up positive, $x$ horizontal from the launch point) is

$$\dot x = v_x,\quad \dot y = v_y,\quad \dot v_x = -\beta v\,v_x,\quad \dot v_y = -g - \beta v\,v_y,\qquad v = \sqrt{v_x^2+v_y^2}.$$

Note that the *same* $\beta v$ multiplies both velocity components: the drag force is proportional to the total speed and points opposite to the full velocity vector.

$$A = \pi r^2 = \pi(0.0200\ \mathrm{m})^2 = 1.25664\times10^{-3}\ \mathrm{m^2},$$

$$\beta = \frac{\rho A c}{2m} = \frac{1.20\times1.25664\times10^{-3}\times0.50}{2\times0.0400} = 9.42478\times10^{-3}\ \mathrm{m^{-1}},$$

$$v_\infty = \sqrt{\frac{g}{\beta}} = \sqrt{\frac{9.81}{9.42478\times10^{-3}}} = 32.26\ \mathrm{m/s}.$$

**(b) Root-finding on the launch speed.** I integrated the system with `scipy.integrate.solve_ivp` (RK45), $\texttt{atol} = \texttt{rtol} = 10^{-10}$, with a *terminal event* $y = 0$ with $\texttt{direction} = -1$ so that the touchdown is located by the integrator's own root finding rather than by a sampled grid. The landing range $R(v_0)$ is then bracketed on $v_0\in[5,60]\ \mathrm{m/s}$ and solved with Brent's method:

$$v_0 = 16.73785\ \mathrm{m/s}, \qquad t_{\mathrm{flight}} = 2.077804\ \mathrm{s}.$$

*Convergence.* Tightening the adaptive tolerances from $\texttt{atol} = \texttt{rtol} = 10^{-10}$ to $10^{-12}$ moves the landing range by $1.4\times10^{-10}\ \mathrm{m}$ (at $10^{-8}$ it is $7.2\times10^{-9}\ \mathrm{m}$ short of 25.00 m). An independent fixed-step RK4, with the landing point found by linear interpolation of the $y = 0$ crossing, gives $v_0 = 16.7378544\ \mathrm{m/s}$ at $\Delta t = 2\times10^{-3}\ \mathrm{s}$, $16.7378540$ at $10^{-3}\ \mathrm{s}$, $16.7378538$ at $5\times10^{-4}\ \mathrm{s}$ and $16.7378537$ at $2.5\times10^{-4}\ \mathrm{s}$ — monotonically converging to the adaptive value $16.7378537\ \mathrm{m/s}$, with the flight time $2.077804\ \mathrm{s}$ in every case. The answer is converged to 7 significant figures.

**(c) The price of drag.** In a vacuum the range from $y_0$ with speed $v_0$ and angle $\theta$ is $R = v_0\cos\theta\,t$ with $t$ the positive root of $y_0 + v_0\sin\theta\, t - \tfrac{1}{2}gt^2 = 0$, i.e. $t = [v_0\sin\theta + \sqrt{v_0^2\sin^2\theta + 2gy_0}]/g$. Requiring $R = 25.00\ \mathrm{m}$ gives $v_{0,\mathrm{vac}} = 15.30453\ \mathrm{m/s}$. Drag therefore demands

$$\frac{16.73785}{15.30453} - 1 = 9.37\ \%$$

more launch speed.

**(d) Two checks.** (i) The same launch speed in a vacuum would carry the ball $29.44\ \mathrm{m}$ — more than the 25.00 m actually achieved. This is the right sign and a sensible size: drag can only shorten the range, and it costs 4.44 m — 15 % of the 29.44 m vacuum range — here. (ii) The largest speed along the trajectory is $16.7379\ \mathrm{m/s}$, reached at launch; it stays well below the terminal speed $v_\infty = 32.26\ \mathrm{m/s}$, so the ball never approaches terminal velocity — this is a genuine projectile flight modified by drag, not a body falling at its terminal speed. The Reynolds number, $\mathrm{Re} = \rho v d/\mu = 1.20\times16.74\times0.0400/1.81\times10^{-5} = 4.44\times10^{4}$, is comfortably in the quadratic regime.

*(Trap note: writing the vertical equation as $\dot v_y = -g - \beta v\,v_x$ — using the horizontal speed in the vertical drag term — is the classic slip here. With that mistake the same launch lands at 22.69 m and one would have to launch at 17.94 m/s, 7.2 % too fast.)*

**Final answer.** $v_0 = 16.738\ \mathrm{m/s}$ at $35.0^\circ$ (flight time $2.0778\ \mathrm{s}$), with $\beta = 9.4248\times10^{-3}\ \mathrm{m^{-1}}$ and $v_\infty = 32.26\ \mathrm{m/s}$; drag demands $9.37\ \%$ more launch speed than the vacuum value $15.305\ \mathrm{m/s}$.

**The trap.** Writing the vertical drag term with the *horizontal* speed, $\dot v_y = -g-\beta v v_x$, instead of the vertical one: the drag force is $-\tfrac{1}{2}\rho Ac\,v\,\vec v$, so both components get the same factor $\beta v$ built from the total speed, and the wrong version over-drags the ascent (on the way up $v_x > v_y$, so the vertical drag term is too large) while removing the upward drag on the descent (the term $-\beta v v_x$ always points downward), so the flight is cut short: it lands at 22.69 m instead of 25.00 m and needs $v_0 = 17.94\ \mathrm{m/s}$, 7.2 % too fast. A second trap is forgetting that the ball must land on the ground at $y=0$, not at the launch height $y_0 = 2.00\ \mathrm{m}$ — the latter needs a *larger* $v_0$ ($v_0 = 17.67\ \mathrm{m/s}$ instead of $16.74\ \mathrm{m/s}$, 5.6 % too fast, so the ball actually lands at 27.19 m) and a shorter flight ($1.97\ \mathrm{s}$ instead of $2.08\ \mathrm{s}$).

</details>

### 3. Driven damped oscillator: the transient, the beat and the steady state in a numerical run

`equations-of-motion/HQ-3` &middot; difficulty: hard

Concepts: first-order state form and the information an ODE integrator needs; transient versus steady state in a driven damped oscillator; beating between the transient and the steady state, and why the early envelope is not the steady-state amplitude; late-window extraction of amplitude and phase by least squares; the atan2 quadrant branch for a phase lag above pi/2; error budget of a numerically located resonance peak: grid resolution versus integrator tolerance

**Exam link.** Course quiz 9 (Exams/all quizzes.pdf, 'Equations of motion') — numerical simulation of a dynamical system rather than a closed-form solution

A mass $m = 1.00\ \mathrm{kg}$ is mounted on a spring of stiffness $k = 40.0\ \mathrm{N/m}$ with a viscous damper $b = 2.00\ \mathrm{kg/s}$, and is driven by a horizontal force $F(t) = F_0\cos(\omega t)$ with $F_0 = 1.00\ \mathrm{N}$. The spring and the damper are the only forces besides the drive (there is no gravity along the line of motion). The mass starts from rest at the equilibrium position, $x(0) = 0$, $\dot x(0) = 0$.

Your task is to **simulate** the system and report what the simulation says. The closed-form steady-state results are handed to you as a validation reference — do not derive them:

$$A(\omega) = \frac{F_0}{\sqrt{m^2(\omega_0^2-\omega^2)^2 + b^2\omega^2}},\qquad \tan\delta = \frac{b\omega}{m(\omega_0^2-\omega^2)},$$

with $\omega_0 = \sqrt{k/m}$ and with the phase lag $\delta$ taken in the correct quadrant, $0 \le \delta \le \pi$.

**(a)** Write the first-order state form of the system, and state everything the integrator must be told: the state variables, the initial data, the time window, the method, and the tolerances. From the homogeneous solution show that the transient dies away as $e^{-\gamma t}$ with $1/\gamma = 2m/b$, and give the numerical time constant and the time by which the transient has fallen below $1\ \%$ of its initial size.

**(b)** Run at $\omega = 4.00\ \mathrm{rad/s}$, which lies below the damped frequency. Show that the response is a superposition of a decaying transient at $\omega_d$ and a steady-state oscillation at $\omega$, give both frequencies, and compute the period of the beat between them. Then show, from the run, that the steady-state amplitude cannot be read off the first second: quote the largest amplitude reached in the first second and compare it with the reference value $A(4.00)$.

**(c)** Extract the amplitude and the phase lag from the run at $\omega = 4.00\ \mathrm{rad/s}$ by least-squares fitting $x(t) = a\cos\omega t + b\sin\omega t$ on a late window, and compare with the reference values. Then repeat the fit on the first second only and comment on the error. Finally repeat at $\omega = 8.00\ \mathrm{rad/s}$, above $\omega_0$: explain what a plain $\arctan$ of $b\omega/[m(\omega_0^2-\omega^2)]$ would report there and why it is wrong, and give the correct lag.

**(d)** Sweep the drive frequency from $4.00$ to $8.00\ \mathrm{rad/s}$, measuring $A(\omega)$ from a late window at each frequency, and locate the peak. Use a grid of $\Delta\omega = 0.05\ \mathrm{rad/s}$, state the resulting uncertainty in the peak position, then refine it and quote the peak frequency and the amplitude there. Say what limits the accuracy of the located peak (the grid, the integrator tolerance, or the fit window), and quote the numbers that justify your answer.

<details><summary>Worked solution</summary>

**(a) State form and what the integrator needs.** Newton's second law gives $m\ddot x = F_0\cos(\omega t) - b\dot x - kx$, i.e. the two-state system

$$\dot x = v,\qquad \dot v = \frac{F_0\cos(\omega t) - bv - kx}{m},\qquad x(0) = 0,\quad v(0) = 0 .$$

The integrator must be told the state vector $(x,v)$, the initial data, the integration interval, the method, and both the absolute and the relative tolerance; and, if an amplitude is to be fitted afterwards, the sample times inside the window. The drive is not a state variable but a function of $t$, so the phase of the drive is fixed by starting the clock at $t = 0$ — a common error is to start the run at a different point and then wonder why the phase does not match.

The homogeneous equation $m\ddot x + b\dot x + kx = 0$ has the roots $-\gamma \pm i\omega_d$ with

$$\omega_0 = \sqrt{\frac{k}{m}} = \sqrt{40} = 6.324555\ \mathrm{rad/s},\qquad \gamma = \frac{b}{2m} = 1.000\ \mathrm{s^{-1}},\qquad \omega_d = \sqrt{\omega_0^2-\gamma^2} = \sqrt{39} = 6.244998\ \mathrm{rad/s},$$

so $x_{\mathrm{hom}}(t) = e^{-\gamma t}\bigl(C_1\cos\omega_d t + C_2\sin\omega_d t\bigr)$: the transient is an oscillation at $\omega_d$ under an envelope that falls by a factor $e$ every $1/\gamma = 2m/b = 1.00\ \mathrm{s}$. It is below $1\ \%$ of its initial size when $e^{-\gamma t} = 0.01$, i.e. at $t = \ln 100/\gamma = 4.6052\ \mathrm{s}$, so from about $5/\gamma = 5.00\ \mathrm{s}$ onwards the transient is negligible.

**(b) Transient and steady state, and the beat.** At $\omega = 4.00\ \mathrm{rad/s}$ the run is the sum of the decaying transient at $\omega_d = 6.244998\ \mathrm{rad/s}$ and the steady-state oscillation at $\omega = 4.00\ \mathrm{rad/s}$:

$$x(t) = e^{-\gamma t}\bigl(C_1\cos\omega_d t + C_2\sin\omega_d t\bigr) + A\cos(\omega t - \delta).$$

The two pieces beat against each other: their relative phase slips at $|\omega_d-\omega| = 2.244998\ \mathrm{rad/s} = 0.357303\ \mathrm{Hz}$, so one beat cycle — a full $2\pi$ slip of the relative phase — lasts $T_{\mathrm{beat}} = 2\pi/|\omega_d-\omega| = 2.7987\ \mathrm{s}$. Note that $1/|\omega_d-\omega| = 0.4454\ \mathrm{s}$ is *not* the beat period: it is the reciprocal of the beat angular frequency, and the beat period carries the extra factor $2\pi$. The depth of the modulation is $e^{-\gamma t}$, so only the first beat is ever visible.

In the run (integrated with `solve_ivp`, RK45, $\texttt{atol} = \texttt{rtol} = 10^{-10}$, to $t = 40\ \mathrm{s}$) the peak of $|x|$ in each successive cycle of the transient is

$$0.049071,\quad 0.047179,\quad 0.037408,\quad 0.040181,\quad 0.040107,\quad 0.039378,\quad \ldots\ \mathrm{m},$$

which oscillates about the steady-state level $A(4.00) = 0.0395285\ \mathrm{m}$: the first two cycles lie above it, the third falls below it (the first beat node), and the modulation then dies with the transient. The largest amplitude reached in the first second of the run is $0.049071\ \mathrm{m}$, at $t = 0.949\ \mathrm{s}$ — $1.24$ times the reference $A(4.00)$, a $24\ \%$ overestimate. So the steady-state amplitude cannot be read off the first second of the run: the early envelope is modulated by the transient, and the bias is not even of a fixed sign (the first second overshoots, the beat node undershoots).

**(c) Late-window extraction and the atan2 branch.** Fitting $x(t) = a\cos\omega t + b\sin\omega t$ by least squares over the window $t\in[20,40]\ \mathrm{s}$ (200 001 samples) gives, at $\omega = 4.00\ \mathrm{rad/s}$,

$$a = 0.0375000\ \mathrm{m},\quad b = 0.0125000\ \mathrm{m}\quad\Longrightarrow\quad \hat A = \sqrt{a^2+b^2} = 0.0395285\ \mathrm{m},\qquad \delta = \operatorname{atan2}(b,a) = 0.321751\ \mathrm{rad} = 18.435^\circ .$$

This reproduces the reference $A(4.00) = 0.0395285\ \mathrm{m}$ and $\delta = 0.321751\ \mathrm{rad} = 18.435^\circ$ to eight digits: at $t = 20\ \mathrm{s}$ the transient is already down to $e^{-20} = 2.1\times10^{-9}$ of its initial size, i.e. $2.0\times10^{-9}$ of the steady-state amplitude, and the window still holds $20/(2\pi/4) \approx 12.7$ carrier cycles, so the least-squares system is well conditioned.

Doing the same fit on the first second only, $t\in[0,1]\ \mathrm{s}$, returns $\hat A = 0.0298730\ \mathrm{m}$ and $\delta = 0.850661\ \mathrm{rad} = 48.739^\circ$: the amplitude comes out $24.4\ \%$ too small and the phase $30.3^\circ$ too large, because over such a window the fit has to compromise between the transient and the steady state, and neither has died away.

At $\omega = 8.00\ \mathrm{rad/s} > \omega_0 = 6.324555\ \mathrm{rad/s}$ the quadrant matters. Here $\omega_0^2-\omega^2 = 40-64 = -24\ \mathrm{s^{-2}}$ and $b\omega/m = 16.00\ \mathrm{s^{-2}}$, so the reference ratio is $\tan\delta = 16.00/(-24) = -0.6667$. A plain $\arctan$ of that returns $-0.588003\ \mathrm{rad} = -33.690^\circ$ — a *negative* lag, which is not a lag at all, and exactly $\pi = 180^\circ$ away from the physical answer. The physics fixes the branch: the damper always opposes the velocity, so once the drive is faster than $\omega_0$ the displacement lags by more than $90^\circ$, i.e. $\cos\delta < 0$ while $\sin\delta > 0$, and

$$\delta = \operatorname{atan2}(16.00,\,-24) = 2.553590\ \mathrm{rad} = 146.310^\circ .$$

The late-window fit at $\omega = 8.00\ \mathrm{rad/s}$ returns $\hat A = 0.0346688\ \mathrm{m}$ and $\delta = 2.553590\ \mathrm{rad} = 146.310^\circ$, i.e. it lands on the correct branch, against the reference $A = 0.0346688\ \mathrm{m}$, $\delta = 2.553590\ \mathrm{rad} = 146.310^\circ$.

**(d) The error budget for the located peak.** Sweeping $\omega$ from $4.00$ to $8.00\ \mathrm{rad/s}$ in steps of $\Delta\omega = 0.05\ \mathrm{rad/s}$ (81 frequencies, each integrated to $t = 40\ \mathrm{s}$ with $\texttt{atol} = \texttt{rtol} = 10^{-10}$ and fitted on $t\in[20,40]\ \mathrm{s}$) puts the sampled peak at

$$\omega_{\mathrm{grid}} = 6.15\ \mathrm{rad/s},\qquad \hat A(6.15) = 0.0800560\ \mathrm{m}.$$

A peak located on a grid of spacing $\Delta\omega$ can be quoted only to $\pm\Delta\omega/2 = \pm 0.025\ \mathrm{rad/s}$, so on this grid alone the peak position is uncertain within $[6.125,\,6.175]\ \mathrm{rad/s}$. The *amplitude* is already essentially exact: $\hat A(6.15)$ is $8.1\times10^{-6}\ \mathrm{m}$, i.e. $0.010\ \%$ below the true maximum $0.0800641\ \mathrm{m}$, because the resonance curve is flat at its top.

Refining — a three-point parabolic interpolation through the grid maximum and its two neighbours, or a second sweep with $\Delta\omega = 0.005\ \mathrm{rad/s}$ — puts the peak at $6.1642\ \mathrm{rad/s}$ and $6.1650\ \mathrm{rad/s}$ respectively, both consistent with the closed-form check

$$\omega = \sqrt{\omega_0^2-\frac{b^2}{2m^2}} = \sqrt{40-2} = \sqrt{38} = 6.1644\ \mathrm{rad/s},\qquad \hat A_{\max} = \frac{F_0}{\sqrt{m^2(40-38)^2+b^2\cdot 38}} = \frac{1.00}{\sqrt{4+152}} = 0.0800641\ \mathrm{m}.$$

What limits the result is the **grid**, not the integrator and not the fit window. Repeating the run at the grid peak with $\texttt{atol} = \texttt{rtol} = 10^{-12}$ instead of $10^{-10}$ moves $\hat A(6.15)$ by $6.1\times10^{-11}\ \mathrm{m}$ (a relative $7.6\times10^{-10}$), five orders of magnitude below the $8.1\times10^{-6}\ \mathrm{m}$ that separates the grid peak's amplitude from the maximum; and the residual transient at the start of the fit window is $2\times10^{-9}$ of the amplitude. So on the coarse grid the peak position is trustworthy only to $\pm0.025\ \mathrm{rad/s}$ while its amplitude is already good to $0.01\ \%$; after the refinement the position agrees with the closed-form check to $2\times10^{-4}\ \mathrm{rad/s}$.

**Final answer.** Transient time constant $1/\gamma = 2m/b = 1.00\ \mathrm{s}$ (transient below $1\ \%$ after $4.61\ \mathrm{s}$, i.e. from about $5.00\ \mathrm{s}$); at $\omega = 4.00\ \mathrm{rad/s}$ the beat period is $2\pi/|\omega_d-\omega| = 2.7987\ \mathrm{s}$ ($0.3573\ \mathrm{Hz}$) and the first second overshoots the steady-state amplitude by $24\ \%$ ($0.049071\ \mathrm{m}$ against $A = 0.039528\ \mathrm{m}$); the late-window fit returns $A = 0.0395285\ \mathrm{m}$ and $\delta = 0.32175\ \mathrm{rad} = 18.435^\circ$ (a fit on the first second only returns $A = 0.029873\ \mathrm{m}$, $\delta = 48.74^\circ$); at $\omega = 8.00\ \mathrm{rad/s}$ the lag is $\delta = 2.55359\ \mathrm{rad} = 146.31^\circ$, not the $-33.69^\circ$ a plain $\arctan$ returns; the amplitude peak lies at $\omega = 6.15 \pm 0.025\ \mathrm{rad/s}$ on the $0.05$ grid, refined to $6.1644\ \mathrm{rad/s}$ with $\hat A_{\max} = 0.080064\ \mathrm{m}$, and the position is limited by the grid, not by the integrator.

**The trap.** Reading the steady-state amplitude (or phase) out of the first seconds of a run: while the transient at $\omega_d$ is still alive it beats against the steady state, the first second overshoots the true amplitude by $24\ \%$ and a least-squares fit on the first second returns $\delta = 48.74^\circ$ instead of $18.435^\circ$ — fit a late window (here 20 s of decay, $e^{-20} \approx 2\times10^{-9}$). The second trap is taking the phase lag with a plain $\arctan$ of $b\omega/[m(\omega_0^2-\omega^2)]$ above $\omega_0$: there $\cos\delta < 0$, so it returns a negative angle that is $\pi$ away from the physical lag ($146.31^\circ$, not $-33.69^\circ$), and the lag must be taken with $\operatorname{atan2}$. A third: quoting $1/|\omega_d-\omega| = 0.4454\ \mathrm{s}$ as the beat period — that is the reciprocal of the beat angular frequency, and the beat period is $2\pi/|\omega_d-\omega| = 2.7987\ \mathrm{s}$.

</details>

### 4. The apex of a thrown ball in linear drag: an exact integral

`equations-of-motion/HQ-4` &middot; difficulty: hard

Concepts: linear (Stokes) drag and terminal velocity; separation of variables for a linear ODE; closed-form apex time and height; asymmetry of the rising and falling legs; physical bounds used to audit a numerical answer

**Exam link.** Training set (December 2024) Q13 — work done against a drag force over a 1 km fall (answer 4.2 K): the same drag-does-negative-work idea with a velocity-dependent drag law

A body of mass $m = 0.250\ \mathrm{kg}$ is thrown straight upward from $x_0 = 0$ with $v_0 = 12.0\ \mathrm{m/s}$. Take the upward direction as positive. While it is in the air the body experiences gravity and a linear drag force $F_d = -b\,v$ with $b = 0.300\ \mathrm{kg/s}$; use $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Write the equation of motion, solve it exactly by separation of variables, and write down $v(t)$ and $x(t)$ for the upward part of the flight. State the assumptions your solution needs.

**(b)** Find the exact time $t_*$ at which the body stops rising and the exact apex height $x(t_*)$, in closed form.

**(c)** Find the time at which the body returns to $x = 0$. Explain in words why this is not simply $2t_*$.

**(d)** Check your apex height against the drag-free bound $v_0^2/(2g)$. Then repeat the calculation after making one deliberate mistake: treating the drag force $F_d = -bv$ as if it were already an acceleration, i.e. writing $\dot v = -bv - mg$ instead of $\dot v = -(bv)/m - g$. Explain how the bound exposes the error.

<details><summary>Worked solution</summary>

**(a) Exact solution.** With up positive, Newton's second law reads $m\dot v = -bv - mg$, i.e.

$$\dot v = -\frac{b}{m}v - g = -u\,(v+V),\qquad u \equiv \frac{b}{m} = 1.200\ \mathrm{s^{-1}},\qquad V \equiv \frac{mg}{b} = 8.175\ \mathrm{m/s}.$$

$V$ is the magnitude of the downward terminal speed; it appears with a minus sign because the terminal motion is downward. Separating variables, $\mathrm{d}v/(v+V) = -u\,\mathrm{d}t$, and integrating from $v(0)=v_0$:

$$\ln\frac{v+V}{v_0+V} = -ut \;\Longrightarrow\; \boxed{v(t) = (v_0+V)\,e^{-ut} - V}$$

and integrating once more with $x(0)=0$:

$$\boxed{x(t) = \frac{v_0+V}{u}\,\bigl(1-e^{-ut}\bigr) - V\,t}.$$

The assumptions: the linear (Stokes) drag law is valid, which requires a low Reynolds number and hence a small, slow, compact body; $g$ is constant; the body is a point mass with no lift, spin or buoyancy; the drag is a function of the instantaneous velocity only.

**(b) Apex.** Setting $v(t_*) = 0$ gives $e^{-ut_*} = V/(v_0+V)$, hence

$$t_* = \frac{1}{u}\ln\!\left(1+\frac{v_0}{V}\right) = \frac{1}{1.200}\ln\!\left(1+\frac{12.0}{8.175}\right) = \frac{0.9033635}{1.200} = 0.7528029\ \mathrm{s}.$$

At that instant $e^{-ut_*} = V/(v_0+V)$, so $(v_0+V)(1-e^{-ut_*}) = v_0$ and

$$x(t_*) = \frac{v_0 - V\ln(1+v_0/V)}{u} = \frac{12.0 - 8.175\times0.9033635}{1.200} = \frac{4.615003}{1.200} = 3.845836\ \mathrm{m}.$$

**(c) Return to the launch level.** Solving $x(t) = 0$, i.e. $\frac{v_0+V}{u}(1-e^{-ut}) = Vt$, has no elementary closed form (it is a Lambert-type equation); a Newton or bisection iteration on $f(t) = \frac{v_0+V}{u}(1-e^{-ut}) - Vt$ gives

$$t_{\mathrm{return}} = 1.8269468\ \mathrm{s}.$$

The equation has two roots: the trivial $t = 0$ (the release instant) and the physical $t_{\mathrm{return}} = 1.8269468\ \mathrm{s}$. Since $f'(t) = (v_0+V)e^{-ut} - V$ and $f'(0) = v_0 = 12.0\ \mathrm{m/s} > 0$, $f$ is positive just after $t = 0$; indeed $f'(t) = 0$ only at $t = 0.7528\ \mathrm{s}$, where $f = x = 3.84584\ \mathrm{m} > 0$, so $f$ rises to that single maximum and then falls, vanishing again only at the return. The physical root is therefore the one bracketed on $t\in[1.5, 2.5]\ \mathrm{s}$, where $f$ changes sign (from $+1.77\ \mathrm{m}$ to $-4.46\ \mathrm{m}$); the root $t = 0$ is discarded because the body has not moved yet. The two roots also come out of the closed form: with $z = -\frac{v_0+V}{V}e^{-(v_0+V)/V}$ the principal Lambert-$W$ branch $W_0$ gives $t = 1.8269468\ \mathrm{s}$ and the branch $W_{-1}$ gives $t = 0$.

The descent therefore takes $1.8269468-0.7528029 = 1.0741439\ \mathrm{s}$ while the ascent took only $0.7528029\ \mathrm{s}$. The two halves are not symmetric because the drag is asymmetric in time: on the way up the body is moving at up to 12.0 m/s, far above the 8.175 m/s terminal speed, so the drag is strong and the upward velocity is killed quickly; on the way down the body never exceeds the terminal speed, so the drag is weak and the fall back is slower than the rise.

**(d) The bound, and the deliberate mistake.** Without drag the apex would be $v_0^2/(2g) = 144/19.62 = 7.33945\ \mathrm{m}$, and drag can only remove energy, so the true apex must be smaller: $3.84584\ \mathrm{m} = 52.4\ \%$ of the vacuum value. Consistent.

Now repeat with the erroneous equation $\dot v = -bv - mg$. The rate constant is then $u' = b = 0.300\ \mathrm{s^{-1}}$ instead of $b/m = 1.200\ \mathrm{s^{-1}}$, while $V$ is unchanged:

$$t_*' = \frac{0.9033635}{0.300} = 3.011212\ \mathrm{s},\qquad x' = \frac{12.0 - 8.175\times0.9033635}{0.300} = \frac{4.615003}{0.300} = 15.383343\ \mathrm{m}.$$

That is exactly four times the correct apex and $2.10\times$ the drag-free bound of 7.33945 m — impossible, since no drag law can make the body rise higher than in a vacuum. The bound catches the error at a glance: the mistake has replaced the physical rate $b/m$ by the raw coefficient $b$, so the body 'forgets' its drag four times too slowly and keeps rising four times as long. As a cross-check, integrating the correct system with `solve_ivp` ($\texttt{atol} = \texttt{rtol} = 10^{-12}$, a non-terminal event on $v=0$ to locate the apex and a terminal event on $x=0$ to locate the return) returns $t_* = 0.7528029\ \mathrm{s}$, $x = 3.845836\ \mathrm{m}$ and $t_{\mathrm{return}} = 1.8269468\ \mathrm{s}$, matching the closed form to ten digits.

**Final answer.** Apex at $t_* = 0.7528\ \mathrm{s}$ with height $h = 3.8458\ \mathrm{m}$ (52.4 % of the drag-free $7.3394\ \mathrm{m}$); the body returns to $x=0$ at $t = 1.8269\ \mathrm{s}$.

**The trap.** Writing the drag *force* as if it were already an acceleration, $\dot v = -bv-mg$ instead of $\dot v = -(bv)/m-g$: it replaces the rate constant $b/m = 1.200\ \mathrm{s^{-1}}$ by $b = 0.300\ \mathrm{s^{-1}}$ and returns an apex of 15.38 m, which is more than twice the drag-free maximum $v_0^2/(2g) = 7.34\ \mathrm{m}$ and therefore physically impossible. Any numerical answer for this problem must be checked against that vacuum bound before it is believed.

</details>

### 5. Lennard-Jones atoms: the period far from the minimum

`equations-of-motion/HQ-5` &middot; difficulty: hard

Concepts: Lennard-Jones potential and its dimensionless scaling; natural length and time scales; anharmonic oscillator and amplitude-dependent period; event-based measurement of a period in a simulation; root-finding on an amplitude parameter

**Exam link.** Summer 2024 Q6 — natural length and time scales of a model equation (answers B, D, F, H): the same dimensionless-scaling idea

Two atoms interact through the 12–6 Lennard-Jones potential

$$V(r) = 4\epsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right].$$

One atom is fixed at the origin; the other has mass $m$ and is released from rest, so the motion stays radial.

**(a)** Introduce $R = r/\sigma$ and $T = t/k_t$ with $k_t = \sqrt{m\sigma^2/(24\epsilon)}$, and derive the dimensionless equation of motion. Show that $\epsilon$, $\sigma$ and $m$ have all disappeared, and write down the dimensionless potential $U(R)$.

**(b)** Find the equilibrium separation $R_{\mathrm{eq}}$ and the value of $U$ there. Then find the small-oscillation angular frequency and period about the minimum, in dimensionless units.

**(c)** Now release the atom from rest at $R_0 = 2.0$, well outside the minimum, and find the dimensionless period of the resulting oscillation numerically. State the method, the tolerances, and show that your number is converged.

**(d)** Explain, in one or two sentences, why this period is so much longer than the small-oscillation period in (b). Then find the value of $R_0$ at which the period first reaches twice the small-oscillation period of (b).

<details><summary>Worked solution</summary>

**(a) Dimensionless equation.** The force is $F(r) = -\mathrm{d}V/\mathrm{d}r = \frac{24\epsilon}{\sigma}\left[2\left(\frac{\sigma}{r}\right)^{13} - \left(\frac{\sigma}{r}\right)^7\right]$, so with $r = \sigma R$ and $t = k_t T$ ($k_t^2 = m\sigma^2/(24\epsilon)$)

$$m\,\frac{\sigma}{k_t^2}\,\frac{\mathrm{d}^2R}{\mathrm{d}T^2} = \frac{24\epsilon}{\sigma}\bigl(2R^{-13} - R^{-7}\bigr)\;\Longrightarrow\; \boxed{\frac{\mathrm{d}^2R}{\mathrm{d}T^2} = \frac{2}{R^{13}} - \frac{1}{R^{7}}}.$$

Substituting $k_t^2 = m\sigma^2/(24\epsilon)$ gives $m\sigma/k_t^2 = 24\epsilon/\sigma$, which is exactly the prefactor on the right, so it cancels: $m$, $\epsilon$ and $\sigma$ have all disappeared, as they must — with these two scales there is no unit left for the equation of motion to violate. The potential in the same units is

$$U(R) = \frac{1}{6R^{12}} - \frac{1}{6R^{6}},\qquad U'(R) = -2R^{-13} + R^{-7} = -\frac{\mathrm{d}^2R}{\mathrm{d}T^2},$$

which is consistent: the dimensionless force is minus the dimensionless gradient. The time unit is $1/k_t = \sqrt{24\epsilon/(m\sigma^2)}$.

**(b) Minimum and small oscillations.** $U'(R) = 0$ gives $2R^{-13} = R^{-7}$, i.e. $R^6 = 2$, so $R_{\mathrm{eq}} = 2^{1/6} = 1.122462048$ (the only positive root) and

$$U(R_{\mathrm{eq}}) = \tfrac{1}{6}\left(\tfrac{1}{4} - \tfrac{1}{2}\right) = -\frac{1}{24} = -0.0416667 .$$

The curvature is $U''(R) = 26R^{-14} - 7R^{-8}$; using $R_{\mathrm{eq}}^{-6} = 1/2$ gives $U''(R_{\mathrm{eq}}) = 3R_{\mathrm{eq}}^{-2} = 3\cdot2^{-1/3} = 2.3811016$, so the small-oscillation angular frequency and period are

$$\omega_{\mathrm{LJ}} = \sqrt{U''(R_{\mathrm{eq}})} = 1.5430818,\qquad T_{\mathrm{LJ}} = \frac{2\pi}{\omega_{\mathrm{LJ}}} = 4.0718419 .$$

**(c) Period at $R_0 = 2.0$.** I integrated $\ddot R = 2R^{-13} - R^{-7}$ from $(R,\dot R) = (2.0, 0)$ with `solve_ivp` (DOP853), $\texttt{atol} = \texttt{rtol}$ as in the table and a step cap $\texttt{max\_step}$. The period is measured from the *inner* turning points: a non-terminal event on $\dot R = 0$ with $\texttt{direction} = +1$ (the crossings from inward to outward motion, which are spaced by exactly one period) fires at $T/2,\,3T/2,\,\ldots$, and the period is the mean spacing of those event times over $T\in[0,4000]$ (163 inner turning points, i.e. 162 measured periods over 4000 time units). The inner turning points are used deliberately: the event function $\dot R = 0$ is also satisfied at $t=0$, where the atom is released from rest, so a *terminal* event with $\texttt{direction} = -1$ stops the integration immediately and reports a zero period. The convergence table reads

| tol | max_step 1.0 | 0.5 | 0.1 |
|---|---|---|---|
| $10^{-10}$ | 24.6131983 | 24.6132083 | 24.6132053 |
| $10^{-12}$ | 24.6132058 | 24.6132058 | 24.6132059 |
| $10^{-13}$ | 24.6132059 | 24.6132059 | 24.6132059 |

so $T = 24.6132$ in dimensionless units, i.e. $24.6132/4.07184 = 6.04$ times the small-oscillation period. As a conservation check, $E = \tfrac{1}{2}\dot R^2 + U(R)$ is constant to $1.4\times10^{-13}$ over 200 time units.

**(d) Why so long, and where the period doubles.** The energy of the released atom is $U(2.0) = \frac{1}{6\cdot2^{12}} - \frac{1}{6\cdot2^{6}} = -2.56348\times10^{-3}$, only 6.2 % of the well depth $|U_{\min}| = 1/24$. Solving $U(R) = U(2.0)$ gives the turning points $R_{\max} = 2.0$ and $R_{\min} = (64/63)^{1/6} = 1.0026282$, so the atom swings the full length of the well, from the nearly flat tail right down to $R\approx1$ and back: 80 % of the half period (9.89 s out of 12.31 s) is spent between $R=2.0$ and $R=1.5$, where the potential changes slowly, and only the final steep plunge is fast. A Hookean spring is amplitude-independent, but this anharmonic potential is not — and as $R_0\to\infty$ the period grows without bound.

Finally, root-finding the measured period on $R_0$ (bisection on $T(R_0) - 2T_{\mathrm{LJ}} = T(R_0) - 8.1436838$, with $T(1.13) = 4.075834$ and $T(1.5) = 8.417613$ bracketing the root) gives

$$R_0 = 1.485795\quad\bigl(U(R_0) = -0.0140516\bigr).$$

**(Trap note: the equilibrium distance of the 12–6 potential is $2^{1/6} = 1.122462$, not 1.1244; the course's own solutions notebook prints 1.1244, which is 0.17 % high.)**

**Final answer.** $R_{\mathrm{eq}} = 2^{1/6} = 1.122462$ with $U_{\min} = -1/24 = -0.0416667$; $\omega_{\mathrm{LJ}} = 1.54308$, $T_{\mathrm{LJ}} = 4.07184$; released from $R_0 = 2.0$ the dimensionless period is $24.6132$ (6.04 times $T_{\mathrm{LJ}}$), and the period doubles at $R_0 = 1.4858$.

**The trap.** Two wrong paths: quoting the equilibrium separation as $1.1244$ — the analytic minimum of the 12–6 potential is $2^{1/6} = 1.122462$, and 1.1244 (the value printed in the course's own solutions notebook) is 0.17 % high — and assuming the period is amplitude-independent as it is for a Hookean spring. At $R_0 = 2.0$ the period is 6.04 times the small-oscillation value, because the atom spends most of its time in the flat tail of the well; a third trap is confusing the time-unit conversion $1/k_t = \sqrt{24\epsilon/(m\sigma^2)} = \sqrt{24}\,\sqrt{\epsilon/(m\sigma^2)}$ (i.e. $\sqrt{24} = 4.899$ in units where $\sqrt{m\sigma^2/\epsilon} = 1$) with the dimensionless frequency $\omega_{\mathrm{LJ}} = 1.54308$.

</details>

---

## Work, Energy and Power

`work-and-energy` &mdash; 5 questions

### 1. A spring-loaded block on a rough incline: how far up does it travel?

`work-and-energy/HQ-1` &middot; difficulty: hard

Concepts: spring work and elastic energy; static versus kinetic friction; work-energy theorem with gravity and friction; quadratic energy balance and its two roots; validity conditions

**Exam link.** May 2019 Q10 — the speed of a block launched by compressed springs (the same spring-energy-to-kinetic-energy route, here with friction on an incline)

A light spring is anchored at the foot of a rough incline and is attached to a block of mass $m = 2.00\ \mathrm{kg}$. The spring constant is $k = 400\ \mathrm{N/m}$. The block is held at the anchor point with the spring compressed by $x_0 = 0.150\ \mathrm{m}$ (measured from the spring's unstretched length) and is then released from rest. The incline makes an angle $\theta = 30.0^\circ$ with the horizontal. The coefficients of friction are $\mu_s = 0.300$ (static) and $\mu_k = 0.200$ (kinetic). Take $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Does the block break loose? Justify your answer with numbers and state the condition that has to be checked.

**(b)** How far up the incline does the block travel before it stops for the first time? Give the distance measured along the incline and state the spring's extension at that moment.

**(c)** The block slides back down. Find its speed at the instant it passes the spring's unstretched length on the way down.

**(d)** Check your model: show that the block really does pass the unstretched length on the way up (otherwise it would stop while the spring is still compressed and (b) would have a different answer), and show that the friction force is the same on the way down as on the way up and that the block does not stop before it reaches the unstretched length.

<details><summary>Worked solution</summary>

**Route.** Two phases: the spring pushes the block up the incline to a turning point, then the block slides back down. Every force is constant, so one energy equation per phase is enough. The subtlety: the distance travelled is *not* the spring's final extension.

**Step 1 — (a) does it break loose?** At release the spring pushes along the incline with $F_s = kx_0 = 60.0\ \mathrm{N}$, the downslope weight component is $mg\sin\theta = 9.81\ \mathrm{N}$, and $N = mg\cos\theta = 16.99\ \mathrm{N}$, so the largest static friction is $\mu_s N = 5.10\ \mathrm{N}$. The net up-slope drive is $60.0 - 9.81 - 5.10 = +45.1\ \mathrm{N} > 0$: **the block breaks loose** and $\mu_k$ applies from then on. The condition is $kx_0 > mg\sin\theta + \mu_s mg\cos\theta$.

**Step 2 — (b) the turning point.** Let $S$ be the distance travelled up the incline from the release point and $X = S - x_0$ the spring's extension there (positive = stretched). The spring's work is $\tfrac12 k(x_0^2 - X^2)$, gravity's is $-mg\sin\theta\,S$ and friction's is $-\mu_k mg\cos\theta\,S$; the kinetic energy is zero at both ends, so

$$\tfrac12 k\left(x_0^2 - (S-x_0)^2\right) = \left(mg\sin\theta + \mu_k mg\cos\theta\right)S .$$

With $B = 9.81 + 3.398 = 13.208\ \mathrm{N}$ this becomes $\tfrac12 k(2x_0 S - S^2) = BS$, i.e. $S\left[(kx_0 - B) - \tfrac12 k S\right] = 0$. The two algebraic roots are $S = 0$ (the block has not moved) and $S = 2x_0 - 2B/k = 0.300 - 0.06604 = 0.23396\ \mathrm{m}$; only the second is physical. So the block travels $S = 0.234\ \mathrm{m}$ up the incline and the spring ends stretched by $X = 0.08396\ \mathrm{m}$.

**Step 3 — (c) the way back.** At the turning point the block momentarily stops, but it cannot stay there: the downslope drive is the stretched spring plus gravity, $kX + mg\sin\theta = 33.58 + 9.81 = 43.39\ \mathrm{N}$, while the largest static friction is only $\mu_s N = 5.10\ \mathrm{N}$, so the block must slide back down. On the way down the stretched spring pulls the block down the incline, gravity also helps, and friction still opposes the motion. From the turning point to $x = 0$:

$$\tfrac12 mv^2 = \tfrac12 kX^2 + mg\sin\theta\,X - \mu_k mg\cos\theta\,X = 1.4098 + 0.8236 - 0.2853 = 1.9481\ \mathrm{J},$$

so $v = \sqrt{2(1.9481)/2.00} = 1.396\ \mathrm{m/s}$.

**Step 4 — (d) checks.** (i) $S = 0.234\ \mathrm{m} > x_0 = 0.150\ \mathrm{m}$, so the block does pass the unstretched length; equivalently $\tfrac12 kx_0^2 = 4.50\ \mathrm{J} > Bx_0 = 1.98\ \mathrm{J}$, the energy needed for the first $0.150\ \mathrm{m}$. (ii) The spring force is parallel to the ramp, so it has no component perpendicular to it; the only perpendicular force is the weight's $mg\cos\theta$, balanced by $N$, so $N = 16.99\ \mathrm{N}$ and $f = \mu_k N = 3.40\ \mathrm{N}$ on the way down too; the downslope drive $mg\sin\theta = 9.81\ \mathrm{N} > f$, so the block cannot stop before it reaches $x = 0$.

**Final answer.** $S = 0.234\ \mathrm{m}$ up the incline (spring stretched $0.0840\ \mathrm{m}$ at the turning point); on the way back the block passes the unstretched length with $v = 1.40\ \mathrm{m/s}$.

**The trap.** Writing the gravity and friction work over the spring's final extension $X$ instead of over the distance actually travelled $S = X + x_0$ gives $X = 0.121\ \mathrm{m}$ and $S = 0.271\ \mathrm{m}$ instead of $0.0840\ \mathrm{m}$ and $0.234\ \mathrm{m}$: the block travels further than the spring's final extension because it started with the spring compressed. The second trap is taking $N = mg$ on the incline, which overstates the friction by a factor $1/\cos\theta$.

</details>

### 2. A block dropped on a moving conveyor belt: friction does not always do negative work

`work-and-energy/HQ-2` &middot; difficulty: hard

Concepts: work of kinetic friction; laboratory frame versus the frame of the sliding surface; Newton's third law and the work of a force pair; average power; energy balance for a driven belt

**Exam link.** May 2020 Q13 — sand on a conveyor belt inclined at 20°: the largest belt acceleration before the sand slips (the same belt-and-friction physics, here asked as a work-and-energy problem)

A horizontal conveyor belt runs at a constant speed $v_b = 2.50\ \mathrm{m/s}$ to the right. A block of mass $m = 3.00\ \mathrm{kg}$ is dropped onto the belt at $t = 0$ with zero horizontal velocity (the belt is long enough that the block never reaches its end). The coefficient of kinetic friction between the block and the belt is $\mu_k = 0.300$. Take $g = 9.81\ \mathrm{m/s^2}$.

**(a)** How long does the block slide relative to the belt, and what distance does it cover (i) relative to the belt surface and (ii) relative to the ground?

**(b)** While the block slides, find the work done by the friction force (i) on the block and (ii) on the belt. Are the two works equal and opposite? Why not?

**(c)** Find the average power that the friction force delivers to the block during the sliding phase, and the average power it delivers to the belt.

**(d)** The belt is driven by a motor that keeps it at constant speed. How much extra work must the motor do during the sliding phase compared with a belt running empty, and how much of the block's kinetic energy ends up as heat?

<details><summary>Worked solution</summary>

**Route.** The block slides on the belt until it reaches the belt's speed. Everything can be done with the work–energy theorem, but the displacements must be taken in the right frame: the work of a force is computed with the displacement of the *point of application*, so the same friction force does different amounts of work on the block and on the belt.

**Step 1 — (a) the sliding phase.** While the block slides, $N = mg = 29.43\ \mathrm{N}$ and $f = \mu_k N = 8.829\ \mathrm{N}$, so the block accelerates at $a = f/m = \mu_k g = 2.943\ \mathrm{m/s^2}$ to the right. It stops sliding relative to the belt when its speed equals $v_b$:

$$t = \frac{v_b}{a} = \frac{2.50}{2.943} = 0.8495\ \mathrm{s}.$$

In that time the belt surface travels $v_b t = 2.1237\ \mathrm{m}$ and the block travels $\tfrac12 a t^2 = 1.0618\ \mathrm{m}$ (ground frame). The relative sliding distance is $s_{rel} = v_b t - \tfrac12 a t^2 = \tfrac12 v_b^2/a = 1.0618\ \mathrm{m}$ — exactly the same as the ground-frame distance, since the block starts from rest and ends at the belt speed.

**Step 2 — (b) the two works.** On the block, the friction force points forward (the belt drags it forward) and the block's displacement is forward, so $W_{block} = +f(1.0618) = +9.375\ \mathrm{J}$. On the belt, the friction force points backwards while the belt's surface moves forwards, so $W_{belt} = -f(2.1237) = -18.750\ \mathrm{J}$. The two works are **not** equal and opposite: they would be only if the two contact points moved the same distance, and here they do not. Their sum is $-9.375\ \mathrm{J} = -\mu_k N s_{rel}$, the energy converted into heat — the frame-independent statement. This is the sense in which kinetic friction always does negative work: it does negative work *in the frame in which the surface it slides on is at rest*.

**Step 3 — (c) the powers.** $P_{avg} = W/\Delta t$: to the block, $9.375/0.8495 = +11.04\ \mathrm{W}$ (equivalently $f\bar v = f v_b/2$); to the belt, $-18.750/0.8495 = -22.07\ \mathrm{W}$ (equivalently $-f v_b$).

**Step 4 — (d) the motor and the heat.** The belt's speed is constant, so its kinetic energy does not change and the motor's work must cancel the work the block does on the belt: $W_{motor} = +18.750\ \mathrm{J}$ more than for an empty belt. The block's kinetic energy grows by $\tfrac12 m v_b^2 = 9.375\ \mathrm{J}$, and $18.750 - 9.375 = 9.375\ \mathrm{J}$ is dissipated as heat. Check: $\mu_k N s_{rel} = 8.829 \times 1.0618 = 9.375\ \mathrm{J}$ ✓.

**Final answer.** $t_{slip} = 0.849\ \mathrm{s}$, $s_{rel} = 1.062\ \mathrm{m}$; $W_{block} = +9.38\ \mathrm{J}$, $W_{belt} = -18.75\ \mathrm{J}$; $P_{block} = +11.0\ \mathrm{W}$, $P_{belt} = -22.1\ \mathrm{W}$; the motor does $18.75\ \mathrm{J}$ of extra work and $9.38\ \mathrm{J}$ ends up as heat.

**The trap.** Writing the work of friction on the block as $-\mu_k N s$ with a minus sign, because 'friction always does negative work'. That is the work in the frame where the surface is at rest. In the ground frame the belt drags the block forwards, so friction does **positive** work on the block ($+9.375\ \mathrm{J}$) and the block does negative work on the belt ($-18.750\ \mathrm{J}$); only their sum ($-9.375\ \mathrm{J}$) is the negative quantity that appears in the energy balance.

</details>

### 3. A skier with a tailwind: finding an unknown distance from the energy budget

`work-and-energy/HQ-3` &middot; difficulty: hard

Concepts: work of gravity over a height change on a path of unknown shape; path dependence of the work of friction; positive non-conservative work and the energy budget; the energy route versus the Newton route; average power of a constant force

**Exam link.** Course quiz 6 — Work and energy: the work of each force, the work–kinetic-energy theorem, power, and the choice between the energy route and the Newton route

A skier of mass $m = 70.0\ \mathrm{kg}$ starts from rest at the top of a smooth slope whose shape is not given and whose top lies $h_1 = 12.0\ \mathrm{m}$ above the valley floor. He skis down onto a horizontal strip of rough, crusted snow of unknown length $L$ (kinetic friction coefficient $\mu_k = 0.500$), crosses it, and then climbs a second smooth slope, also of unknown shape, where he comes to rest at a height $h_2 = 3.00\ \mathrm{m}$ above the floor. A tailwind pushes him with a constant horizontal force $F_w = 100\ \mathrm{N}$ while he is on the rough strip only; the two slopes are sheltered. Take $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Using the work–energy theorem for the whole journey, find the length $L$ of the rough strip. Explain why the shapes of the two slopes do not enter the answer.

**(b)** Find the skier's speed where he enters the rough strip and where he leaves it. The speed changes monotonically across the strip, so these two values bound the whole passage.

**(c)** How much energy is dissipated as heat on the rough strip, and how much work does the wind do? Check that the works of all the forces add up to the change of kinetic energy over the journey.

**(d)** Do the same with the Newton route: find the acceleration on the rough strip, use it to get $L$ again, and find the time $t$ the skier spends on the strip. From that, find the average power the wind delivers to the skier and the average power friction delivers to him. Explain when the two routes must agree and when they need not.

**(e)** How long would the rough strip have to be if there were no wind? And how long if the wind blew against him with the same strength?

<details><summary>Worked solution</summary>

**Route.** One energy equation for the whole journey is enough, because the work of gravity depends only on the height change, while the work of friction depends on the *path*. The trick is that the only length the problem hides is $L$, the length of the rough strip, and $L$ appears in two non-conservative works at once: the friction's, which is negative, and the wind's, which is positive. Both act over the same unknown distance, so the two can be separated.

**Step 1 — (a) the length of the strip.** Sign convention: a work is positive when it adds mechanical energy. Over the whole journey the skier starts and ends at rest, so $\Delta K = 0$ and the work–energy theorem reads $W_{grav} + W_{wind} + W_{fric} = 0$. Gravity's work is path-independent: $W_{grav} = +mg(h_1 - h_2) = 70.0(9.81)(12.0 - 3.00) = +6180.3\ \mathrm{J}$. On the flat strip $N = mg$, so $f = \mu_k mg = 0.500(70.0)(9.81) = 343.35\ \mathrm{N}$ and $W_{fric} = -fL$. The wind pushes in the direction of travel, so $W_{wind} = +F_w L = +100\,L$. Hence

$$6180.3 + 100\,L - 343.35\,L = 0 \quad\Rightarrow\quad L = \frac{6180.3}{343.35 - 100} = 25.397\ \mathrm{m}.$$

The slopes do not appear because their normal forces are perpendicular to the displacement and do no work, and because gravity's work depends only on $h_1 - h_2$. Note also that $f = 343.35\ \mathrm{N} > F_w = 100\ \mathrm{N}$, so the net tangential force on the strip points backwards: the wind does not speed the skier up there.

**Step 2 — (b) the two speeds.** On the first smooth slope mechanical energy is conserved, so at the foot $v_A = \sqrt{2gh_1} = \sqrt{2(9.81)(12.0)} = 15.344\ \mathrm{m/s}$. On the second smooth slope the skier arrives at the floor with $v_B$ and coasts up to rest at $h_2$, so $v_B = \sqrt{2gh_2} = \sqrt{2(9.81)(3.00)} = 7.672\ \mathrm{m/s}$. The net force on the strip is the constant $-f + F_w = -243.35\ \mathrm{N}$, so the skier decelerates uniformly and his speed falls monotonically from $v_A$ to $v_B$; these two values therefore bound the whole passage. Since $v_B > 0$ he crosses the strip: he would need $v_A^2/(2 \times 3.476) = 33.86\ \mathrm{m}$ to be brought to rest, more than the $25.40\ \mathrm{m}$ strip.

**Step 3 — (c) the heat and the wind's work.** $Q = fL = 343.35 \times 25.397 = 8720.0\ \mathrm{J}$ and $W_{wind} = +F_w L = +100 \times 25.397 = +2539.7\ \mathrm{J}$. The check over the whole journey is then $6180.3 + 2539.7 - 8720.0 = 0\ \mathrm{J} = \Delta K$ ✓, and it must be exactly zero, because the skier starts and ends at rest. Note that the heat is *not* $mg(h_1-h_2)$: it is larger than that, by exactly the $2539.7\ \mathrm{J}$ that the wind paid into the journey on top of the gravitational energy released.

**Step 4 — (d) the Newton route.** On the strip the only horizontal forces are the wind and the friction, so the acceleration is constant, $a = (F_w - \mu_k mg)/m = -243.35/70.0 = -3.476\ \mathrm{m/s^2}$. The constant-acceleration relation then gives $v_B^2 = v_A^2 + 2aL$, so

$$L = \frac{v_B^2 - v_A^2}{2a} = \frac{58.86 - 235.44}{2 \times (-3.476)} = 25.397\ \mathrm{m},$$

the same length the energy route gave. The time on the strip is $t = (v_B - v_A)/a = (7.672 - 15.344)/(-3.476) = 2.207\ \mathrm{s}$ (equivalently $t = 2L/(v_A+v_B)$). The average powers are the works divided by that time: $\bar P_{wind} = +2539.7/2.207 = +1151\ \mathrm{W}$ and $\bar P_{fric} = -8720.0/2.207 = -3951\ \mathrm{W}$; equivalently $\bar P = F\bar v$ with $\bar v = (v_A+v_B)/2 = 11.508\ \mathrm{m/s}$, since the acceleration is constant. Check: the net average power is $1151 - 3951 = -2800\ \mathrm{W}$, and $\Delta K/\Delta t = \tfrac12 m(v_B^2-v_A^2)/t = -6180.3/2.207 = -2800\ \mathrm{W}$ ✓.

When must the two routes agree? They agree here because on the only stretch where the net tangential force is not zero, every force is constant, so the work–energy theorem for that stretch *is* the constant-acceleration relation: the two routes are the same equation written twice. They need not agree if that force were not constant. If the wind blew harder as the skier slowed, $a$ would depend on $v$, the relation $v_B^2 = v_A^2 + 2aL$ would be invalid, and the energy route would still work — the wind's work would then have to be integrated over the unknown distance instead. The energy route is also the only one that can treat the two slopes at all: their shape, and therefore their path length, is unknown, and no kinematics can be written for them.

**Step 5 — (e) the counterfactuals.** Without the wind the energy equation is $mg(h_1-h_2) = \mu_k mg L$, so $L = 6180.3/343.35 = 18.00\ \mathrm{m}$. The strip is *shorter* without the wind, and the reason is worth spelling out: the skier starts with $mgh_1 = 8240.4\ \mathrm{J}$ and must finish at rest with $mgh_2 = 2060.1\ \mathrm{J}$, so the friction has to swallow $6180.3\ \mathrm{J}$, and with no wind to make up the difference only $18.00\ \mathrm{m}$ of rough strip can do that. The tailwind pays $100\ \mathrm{N}$ for every metre travelled, so with it the friction must swallow $6180.3 + 2539.7 = 8720.0\ \mathrm{J}$, which takes $25.40\ \mathrm{m}$ of strip. With a headwind of the same strength the wind's work is negative and has to be paid for as well: $mg(h_1-h_2) = (\mu_k mg + F_w)L$, so $L = 6180.3/443.35 = 13.94\ \mathrm{m}$.

**Final answer.** $L = 25.40\ \mathrm{m}$; the skier enters the rough strip at $v_A = 15.34\ \mathrm{m/s}$ and leaves it at $v_B = 7.67\ \mathrm{m/s}$; the strip turns $8720\ \mathrm{J}$ into heat against the wind's work $+2540\ \mathrm{J}$, so the net work over the journey is $0$; $a = -3.476\ \mathrm{m/s^2}$ on the strip, $t = 2.207\ \mathrm{s}$, $\bar P_{wind} = +1151\ \mathrm{W}$ and $\bar P_{fric} = -3951\ \mathrm{W}$; without the wind the strip would be $18.00\ \mathrm{m}$ long, and against the wind $13.94\ \mathrm{m}$.

**The trap.** Treating the wind's work as zero, or as negative because a tailwind 'pushes from behind': the wind pushes in the direction of travel, so $W_{wind} = +F_w L$, and without it the strip would only be $18.00\ \mathrm{m}$ long. The second trap is using the vertical drop where the path length is needed: the vertical drop across the flat strip is zero, which sets the friction work to zero and gives $L = 61.8\ \mathrm{m}$. A third is demanding the shape of the two slopes — gravity's work depends only on the height change, so the shape never enters.

</details>

### 4. Pulling a crate up a rough ramp: least force is not least work

`work-and-energy/HQ-4` &middot; difficulty: hard

Concepts: free-body diagram on a rough incline; work of a force with a fixed direction; work-energy theorem on a constrained path; optimising the pull angle; average power

**Exam link.** Training set (December 2024) Q8 — force balance at constant speed on a slope (the same friction model is used here for work and power)

A crate of mass $m = 150\ \mathrm{kg}$ is dragged $8.00\ \mathrm{m}$ up a rough ramp inclined at $25.0^\circ$ to the horizontal by a rope that makes an angle $\beta = 30.0^\circ$ with the ramp surface. The coefficient of kinetic friction is $\mu_k = 0.450$ and the crate moves at a constant $1.20\ \mathrm{m/s}$ along the ramp. Take $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Find the tension $T$ in the rope, the normal force $N$ and the friction force. Check your answer against the energy budget for the trip.

**(b)** Find the angle $\beta^*$ at which the tension is smallest, the minimum tension, and the work the person does at that angle. Compare this work with the work at $\beta = 30.0^\circ$ and explain why the angle that minimises the force does not minimise the work. State the condition that keeps the crate on the ramp.

**(c)** Instead, the crate is lifted vertically through the same height at the same *vertical* speed. Compare the force, the work and the power required, and explain why a ramp saves force but not work.

<details><summary>Worked solution</summary>

**Route.** Constant speed means $\Delta K = 0$, so the work–energy theorem becomes an energy budget: the work the person does equals the gain in gravitational potential energy plus the energy lost to friction. The tension must be found from a force balance first, because the friction depends on the normal force and the normal force depends on the tension.

**Step 1 — (a).** The rope pulls the crate at $30.0^\circ$ above the ramp, so it has a component $T\sin\beta$ *away* from the ramp:

$$N = mg\cos\theta - T\sin\beta,\qquad f = \mu_k N,$$

and along the ramp (constant speed): $T\cos\beta = mg\sin\theta + f$. Eliminating $f$,

$$T = \frac{mg(\sin\theta + \mu_k\cos\theta)}{\cos\beta + \mu_k\sin\beta} = \frac{(1471.5)(0.4226 + 0.450\times0.9063)}{0.8660 + 0.450\times0.5000} = 1120.1\ \mathrm{N}.$$

Then $N = 1471.5(0.9063) - 1120.1(0.500) = 773.6\ \mathrm{N}$ and $f = 348.1\ \mathrm{N}$. The work done by the person is $W = T\cos\beta\,s = (970.0)(8.00) = 7760\ \mathrm{J}$. Budget check: the gain in potential energy is $mg s\sin\theta = 4975\ \mathrm{J}$ and friction takes $fs = 2785\ \mathrm{J}$; $4975 + 2785 = 7760\ \mathrm{J}$ ✓.

**Step 2 — (b).** $T(\beta) = mg(\sin\theta + \mu_k\cos\theta)/(\cos\beta + \mu_k\sin\beta)$; the denominator is largest when $\tan\beta = \mu_k$, so $\beta^* = \arctan(0.450) = 24.2^\circ$ and $T_{min} = mg(\sin\theta+\mu_k\cos\theta)/\sqrt{1+\mu_k^2} = 1114.4\ \mathrm{N}$. The work at that angle is $T_{min}\cos\beta^*\,s = 8130\ \mathrm{J}$, **larger** than the $7760\ \mathrm{J}$ of (a): a shallower pull presses the crate harder into the ramp ($N = 876.3\ \mathrm{N}$ instead of $773.6\ \mathrm{N}$), so more energy is burnt in friction. The steepest admissible pull is the one that just lifts the crate off the ramp, $N = 0$, which needs $\beta = 90^\circ - \theta = 65.0^\circ$; the condition $N > 0$ (i.e. $\beta < 65.0^\circ$) is what must be checked.

**Step 3 — (c).** Lifting the crate vertically through the same height $h = s\sin\theta = 3.381\ \mathrm{m}$ needs the force $mg = 1471.5\ \mathrm{N}$ and the work $mgh = 4975\ \mathrm{J}$ — the ramp saves no work against gravity, it only spreads that work over a longer distance and a smaller force. At the same vertical speed ($1.20\sin25.0^\circ = 0.507\ \mathrm{m/s}$) the powers are $T\cos\beta\,v = 1164\ \mathrm{W}$ on the ramp against $mg\,v_{vert} = 746\ \mathrm{W}$ for the vertical lift; the extra $418\ \mathrm{W}$ is exactly the friction loss $f v = 348.1 \times 1.20$.

**Final answer.** At $\beta = 30.0^\circ$: $T = 1120\ \mathrm{N}$, $N = 774\ \mathrm{N}$, $f = 348\ \mathrm{N}$ and $W = 7760\ \mathrm{J}$; the tension is smallest at $\beta^* = \arctan\mu_k = 24.2^\circ$ with $T_{min} = 1114\ \mathrm{N}$, but the work there is larger ($8130\ \mathrm{J}$); the vertical lift needs $1472\ \mathrm{N}$ and only $4975\ \mathrm{J}$ of work.

**The trap.** Assuming the ramp saves work: the vertical lift needs $mgh = 4975\ \mathrm{J}$ while the ramp needs $mg s\sin\theta$ *plus* the friction term, so the ramp is worse in work and better only in force. A second trap is taking $N = mg$ on the ramp, which overstates the friction and makes the tension look far too large.

</details>

### 5. Two blocks and one rope: the tension does opposite work on each body

`work-and-energy/HQ-5` &middot; difficulty: hard

Concepts: work of individual forces and their signs; work-energy theorem for a coupled two-body system; Newton's third law and the work of a force pair; internal versus external work; cancellation of the rope's works

**Exam link.** May 2019 Q7 — the signed work done by one force on one body (here the tension's work has opposite signs on the two bodies)

A trolley of mass $m_1 = 12.0\ \mathrm{kg}$ stands on a long rough horizontal floor. It is connected by a light inextensible rope over a small frictionless pulley at the edge of the floor to a crate of mass $m_2 = 5.00\ \mathrm{kg}$ hanging vertically. The floor has a coefficient of kinetic friction $\mu_k = 0.250$. The system is released from rest and the crate falls $3.00\ \mathrm{m}$ before it reaches the floor. Take $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Find the acceleration of the system and the common speed after the crate has fallen $3.00\ \mathrm{m}$.

**(b)** Find the work done by the tension on the trolley and on the crate, the work of friction on the trolley, and the work of gravity on the crate. Check each body's net work against its own change of kinetic energy.

**(c)** Show that the total work done on the two-body system equals the work of gravity on the crate plus the work of friction on the trolley, and explain why the two works of the tension cancel here — and why they would not cancel if the bodies were joined by a spring instead of a rope.

<details><summary>Worked solution</summary>

**Route.** Work out the motion first (the tension is needed before any work can be found), then apply the work–energy theorem to each body separately, then to the system as a whole.

**Step 1 — (a).** Friction on the trolley is $f = \mu_k m_1 g = 0.250(12.0)(9.81) = 29.43\ \mathrm{N}$ and the driving force is $m_2 g = 49.05\ \mathrm{N}$. Treating the two bodies as one system, the internal tensions cancel and $a = (m_2 g - f)/(m_1 + m_2) = 19.62/17.0 = 1.1541\ \mathrm{m/s^2}$, so $v^2 = 2ad = 6.9247$ and $v = 2.631\ \mathrm{m/s}$. The tension follows from the crate: $m_2 g - T = m_2 a$, so $T = 43.28\ \mathrm{N}$ (check on the trolley: $(T - f)/m_1 = 1.1541$ ✓).

**Step 2 — (b).** The trolley moves towards the pulley, so the tension acts along its motion: $W_{T,1} = +Td = +129.84\ \mathrm{J}$. The crate moves down while the tension pulls up: $W_{T,2} = -Td = -129.84\ \mathrm{J}$. Friction on the trolley: $-fd = -88.29\ \mathrm{J}$. Gravity on the crate: $+m_2 g d = +147.15\ \mathrm{J}$. Net work on the trolley: $129.84 - 88.29 = +41.55\ \mathrm{J} = \tfrac12 m_1 v^2$ ✓. Net work on the crate: $147.15 - 129.84 = +17.31\ \mathrm{J} = \tfrac12 m_2 v^2$ ✓.

**Step 3 — (c).** The system's total work is $41.55 + 17.31 = 58.86\ \mathrm{J} = \tfrac12 (m_1+m_2)v^2$, and the external works give the same number: $m_2 g d - f d = 147.15 - 88.29 = 58.86\ \mathrm{J}$ ✓. The two works of the tension cancel because they have equal magnitude $Td$ and opposite signs — and that is special to the rope: an inextensible rope makes both bodies move the *same distance*, so $W_{T,1} + W_{T,2} = Td - Td = 0$. With a spring the two bodies would move *different* distances, the spring would do unequal amounts of work on them, and the sum would equal $-\Delta U_{spring}\ne 0$: if the spring stretches by an extension $x$ (the crate falling away from the trolley, so the connector gets longer) then $\Delta U_{spring}=+\tfrac12 kx^2$ and the sum is $-\tfrac12 kx^2$; a spring that contracts instead gives $+\tfrac12 kx^2$.

**Final answer.** $a = 1.154\ \mathrm{m/s^2}$ and $v = 2.631\ \mathrm{m/s}$; $W_{T,\text{trolley}} = +129.8\ \mathrm{J}$, $W_{T,\text{crate}} = -129.8\ \mathrm{J}$, $W_{fric} = -88.3\ \mathrm{J}$, $W_{grav,crate} = +147.2\ \mathrm{J}$, and the total work on the system is $+58.9\ \mathrm{J} = \tfrac12 (m_1+m_2)v^2$.

**The trap.** Assuming that the tension does the same work on the two bodies — it does exactly the opposite here ($+Td$ on the trolley, $-Td$ on the crate) — or treating 'internal forces cancel, so ignore them' as a general rule; it holds only because the rope makes both bodies move the same distance. A second trap is to use $(m_1+m_2)$ in the friction term: friction acts only on the trolley.

</details>

---

## Potential Energy and Conservative Forces

`potential-energy` &mdash; 5 questions

### 1. A crate, a rough floor and a spring that still feels the friction

`potential-energy/HQ-1` &middot; difficulty: hard

Concepts: splitting a path into a conservative stage and a dissipative stage; the spring stores energy while kinetic friction removes it during the same motion; a quadratic with two algebraic roots and only one physical; checking that the body actually reaches the spring before solving for the compression

**Exam link.** Training set (December 2024) Q6 - an energy-conservation item: the thermal energy generated when a mechanical energy budget is closed with a loss channel; the same budget, here with a spring that stores the energy that friction removes

A crate of mass $m = 4.00\ \mathrm{kg}$ is released from rest at the top of a **smooth** (frictionless) ramp whose foot is a height $H = 1.50\ \mathrm{m}$ above the floor. The floor is horizontal and rough, with kinetic friction coefficient $\mu_k = 0.300$, for the first $L = 4.00\ \mathrm{m}$ of its length. A **horizontal** spring of spring constant $k = 250\ \mathrm{N/m}$ lies on the floor at the end of that rough section, its far end fixed to a wall, so the crate compresses the spring while it is still sliding on the rough floor. Use $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Find the crate's speed where it leaves the ramp.

**(b)** Does the crate actually reach the spring? Show it with a number. If it does, find its speed at the instant it first touches the spring.

**(c)** Find the maximum compression $d$ of the spring. Set up the equation, show **both** algebraic roots, and say which one is physical.

**(d)** How much thermal energy has been generated by the time the crate comes to rest? Show that the energy budget closes.

<details><summary>Worked solution</summary>

**Route.** Split the motion into three stages and, for each, decide which forces do work: the smooth ramp (gravity only — conservative), the rough floor (friction only — non-conservative), and the compression (spring **and** friction, because the spring is horizontal and lying on the rough floor). We use the difference form $\Delta U_g = mg\,\Delta y$, so the choice of zero of potential energy never enters; $g = 9.81\ \mathrm{m/s^2}$.

**(a)** On the ramp the normal force is perpendicular to the displacement and does no work, and gravity is conservative, so $E = K + U$ is conserved:

$$\tfrac12 mv_1^2 = mgH \;\Longrightarrow\; v_1 = \sqrt{2gH} = \sqrt{2(9.81)(1.50)} = \sqrt{29.43} = 5.42\ \mathrm{m/s}.$$

The mass cancels; only the height matters, not the shape or length of the ramp.

**(b)** If the spring were not there, the crate would stop after

$$s_{\text{stop}} = \frac{v_1^2}{2\mu_k g} = \frac{H}{\mu_k} = \frac{1.50}{0.300} = 5.00\ \mathrm{m}.$$

Since $5.00\ \mathrm{m} > L = 4.00\ \mathrm{m}$, the crate **does** reach the spring (it would stop $1.00\ \mathrm{m}$ beyond the spring's end). Energy check: the crate leaves the ramp carrying $mgH = 58.86\ \mathrm{J}$ of gravitational energy, friction can remove only $\mu_k mgL = 11.772\times 4.00 = 47.09\ \mathrm{J}$, so $11.77\ \mathrm{J}$ of kinetic energy is left on arrival at the spring. Hence

$$v_2^2 = v_1^2 - 2\mu_k g L = 2g\left(H - \mu_k L\right) = 2(9.81)(1.50 - 1.200) = 5.886\ \mathrm{m^2/s^2}, \qquad v_2 = 2.43\ \mathrm{m/s}.$$

**(c)** During the compression the crate is still sliding, so kinetic friction still acts, and because the spring force is horizontal the normal force is still $N = mg$, so $f_k = \mu_k mg = 11.772\ \mathrm{N}$. The spring stores $\tfrac12 k d^2$ while friction does the negative work $-f_k d$:

$$\tfrac12 m v_2^2 = \tfrac12 k d^2 + \mu_k mg\,d \;\Longrightarrow\; 11.772 = 125\,d^2 + 11.772\,d,$$

$$125\,d^2 + 11.772\,d - 11.772 = 0,$$

$$d = \frac{-11.772 \pm \sqrt{11.772^2 + 4(125)(11.772)}}{2(125)} = \frac{-11.772 \pm 77.618}{250}.$$

The two algebraic roots are $d_+ = +0.2634\ \mathrm{m}$ and $d_- = -0.3576\ \mathrm{m}$. A negative compression is meaningless, so the physical root is

$$d = 0.263\ \mathrm{m}.$$

**(d)** The crate has given up $mgH = 58.86\ \mathrm{J}$. Some is stored in the spring, $\tfrac12 k d^2 = 125(0.2634)^2 = 8.67\ \mathrm{J}$; the rest became heat:

$$E_{\text{th}} = \mu_k mg (L + d) = 11.772\times(4.00 + 0.2634) = 50.19\ \mathrm{J}.$$

Budget: $8.67 + 50.19 = 58.86\ \mathrm{J} = mgH$ ✓. Note that $E = K + U$ is **not** conserved over the whole path: it is conserved on the smooth ramp, but friction destroys mechanical energy both on the rough floor and during the compression.

**Final answer.** (a) $v_1 = 5.42\ \mathrm{m/s}$. (b) Yes — it would need $5.00\ \mathrm{m}$ of rough floor to stop but has only $4.00\ \mathrm{m}$; it reaches the spring with $v_2 = 2.43\ \mathrm{m/s}$. (c) $d = 0.263\ \mathrm{m}$ (the other root, $-0.358\ \mathrm{m}$, is unphysical). (d) $E_{\text{th}} = 50.2\ \mathrm{J}$, and $8.67\ \mathrm{J}$ stored in the spring: $8.67 + 50.2 = 58.9\ \mathrm{J} = mgH$.

**The trap.** Forgetting that kinetic friction keeps acting while the crate compresses the spring: writing $\tfrac12 mv_2^2 = \tfrac12 kd^2$ gives $d = 0.307\ \mathrm{m}$, 17 % too large, because it credits the spring with energy that friction also removed. The second trap is taking $E = K + U$ as conserved over the whole path (friction is not conservative), and the third is skipping the check in (b) — if the crate had stopped short of the spring there would be no compression at all.

</details>

### 2. The nail in the pendulum: how deep must it be for a full circle?

`potential-energy/HQ-2` &middot; difficulty: hard

Concepts: an impulsive constraint change does no work when the impulse is perpendicular to the velocity; energy conservation about a moving pivot; the radial equation for circular motion and the condition that a string cannot push; a constraint that becomes active only when the tension would be negative

**Exam link.** May 2019 Q11 - a collisions item that asks for the minimum incoming speed so that an equal-mass elastic collision lets a pendulum bob complete a vertical circle (keyed answer D); the same circular-motion condition, here reached through the potential-energy argument

A simple pendulum consists of a bob of mass $m = 0.500\ \mathrm{kg}$ on a massless, inextensible string of length $L = 1.00\ \mathrm{m}$ hanging from a fixed pivot. A small nail is fixed on the vertical line through the pivot, a distance $d$ **below** it. The bob is released from rest with the string at $60^\circ$ to the **downward** vertical, so it starts well above the lowest point and swings down through it. As it swings, the string catches on the nail and the bob then swings about the nail on a circle of radius $L - d$. Use $g = 9.81\ \mathrm{m/s^2}$.

**(a)** The string catches the nail at the lowest point of the first swing. Find the bob's speed at that instant, and explain why catching the nail does not change that speed.

**(b)** Write the energy equation from the catch to the top of the new circle and express the speed $v_t$ at the top in terms of $d$.

**(c)** A string can pull but never push. Use the radial equation at the top of the circle to find the condition on $d$ for the bob to complete the circle, and find the smallest such $d$. Check every other condition you can derive as well.

**(d)** For that smallest $d$, find the speed and the string tension at the top of the circle, and the tension in the string at the bottom just after the catch.

<details><summary>Worked solution</summary>

**Route.** Energy first (to get the speeds), then Newton's second law in the radial direction (to get the tension). The catch is the subtle step: it changes the constraint, not the speed.

**(a)** The bob starts $60^\circ$ from the downward vertical and swings down to the lowest point, a drop of

$$h = L(1 - \cos 60^\circ) = (1.00)(1 - 0.500) = 0.500\ \mathrm{m}.$$

So

$$\tfrac12 m v_b^2 = mgh = mgL(1 - \cos 60^\circ) \;\Longrightarrow\; v_b^2 = 2gL(1 - \cos 60^\circ) = 2(9.81)(1.00)(0.500) = 9.81\ \mathrm{m^2/s^2},$$

$$v_b = 3.13\ \mathrm{m/s}.$$

Catching the nail changes the constraint by an impulsive force that acts **along the string**, i.e. vertically. At the lowest point of the swing the bob's velocity is horizontal, so the impulse is perpendicular to the velocity and does **no** work; only the direction of the constraint changes. Treating the catch as an ordinary collision and throwing away the bob's kinetic energy is therefore wrong.

**(b)** After the catch the bob moves on a circle of radius $r = L - d$ about the nail. From the bottom of that circle to its top the bob rises $2r$, so with $v_b$ from (a),

$$\tfrac12 m v_b^2 = \tfrac12 m v_t^2 + mg(2r) \;\Longrightarrow\; v_t^2 = v_b^2 - 4gr = 2gL(1 - \cos 60^\circ) - 4g(L - d) = gL - 4gL + 4gd = g(4d - 3L).$$

**(c)** At the top of the circle both the tension $T$ and the weight $mg$ point towards the centre (downwards), so the radial equation is

$$T + mg = m\frac{v_t^2}{r}.$$

A string cannot push, so we need $T \ge 0$, i.e. $v_t^2 \ge gr$:

$$g(4d - 3L) \ge g(L - d) \;\Longrightarrow\; 4d - 3L \ge L - d \;\Longrightarrow\; 5d \ge 4L,$$

$$d \ge \tfrac45 L = 0.800\ \mathrm{m}.$$

Other conditions: $v_t^2 \ge 0$ needs $4d - 3L \ge 0$, i.e. $d \ge \tfrac34 L = 0.750\ \mathrm{m}$, which is weaker than $\tfrac45 L$; and we need $d < L$ so the bob is not at the nail. At $d = 0.750\ \mathrm{m}$ the bob would just reach the top with $v_t = 0$, but then $T = mv_t^2/r - mg = -mg < 0$: the string goes slack before that, so the circle is never completed. The binding condition is therefore

$$d_{\min} = \tfrac45 L = 0.800\ \mathrm{m}.$$

**(d)** At $d = 0.800\ \mathrm{m}$: $r = 0.200\ \mathrm{m}$ and

$$v_t^2 = g(4(0.800) - 3(1.00)) = (9.81)(3.20 - 3.00) = 1.962\ \mathrm{m^2/s^2} \;\Longrightarrow\; v_t = 1.40\ \mathrm{m/s},$$

$$T_{\text{top}} = m\frac{v_t^2}{r} - mg = 0 \quad\text{(the string is just taut at the top)}.$$

Consistency check: at the threshold $v_t^2 = gr = (9.81)(0.200) = 1.962\ \mathrm{m^2/s^2}$, which is exactly what makes $T_{\text{top}} = 0$.

At the bottom, just after the catch, the bob is moving fastest and the tension must supply the centripetal acceleration:

$$T_b - mg = m\frac{v_b^2}{r} \;\Longrightarrow\; T_b = mg + \frac{m\,gL}{r} = 4.905 + \frac{(0.500)(9.81)(1.00)}{0.200} = 4.905 + 24.525 = 29.4\ \mathrm{N}.$$

**Final answer.** (a) $v_b = 3.13\ \mathrm{m/s}$, unchanged by the catch (the impulsive force is along the string, perpendicular to the velocity). (b) $v_t^2 = g(4d - 3L)$. (c) $d \ge \tfrac45 L$, so $d_{\min} = 0.800\ \mathrm{m}$ (the energy condition alone, $d \ge \tfrac34 L = 0.750\ \mathrm{m}$, is not enough). (d) $v_t = 1.40\ \mathrm{m/s}$ with $T_{\text{top}} = 0$; $T_{\text{bottom}} = 29.4\ \mathrm{N}$.

**The trap.** Treating the catch of the nail as a collision that destroys the bob's kinetic energy (or leaving the bob at rest on the new circle), which wrecks $v_b$ and hence $d_{\min}$. The second trap is using the energy condition alone and concluding $d_{\min} = \tfrac34 L$: at $d = \tfrac34 L$ the bob does reach the top with zero speed, but the tension there would have to be $-mg$, so the string goes slack and the circle is never completed; the taut-string condition $v_t^2 \ge gr$ is the one that binds. A third trap is measuring the drop from the release point to the bottom with the release angle read off the horizontal: the bob starts $60^\circ$ from the **downward** vertical, so it falls only $L(1 - \cos 60^\circ) = 0.500\ \mathrm{m}$, not the full $L$.

</details>

### 3. The bungee jumper's four energy curves, with numbers attached

`potential-energy/HQ-3` &middot; difficulty: hard

Concepts: two potential energies acting over two different phases of one motion; force from the slope of the potential: the maximum speed is where the net force vanishes; reading an energy landscape: U_g linear, U_s parabolic, K never negative, E flat; a quadratic with two algebraic roots and only one physical

**Exam link.** Training set (December 2024) Q7 — which of four curves is gravitational PE, elastic PE, kinetic energy and total mechanical energy for a bungee jumper (keyed answers A, E, H, L)

A bungee jumper of mass $m = 80.0\ \mathrm{kg}$ steps off a bridge and falls, held by an elastic rope of unstretched length $l_0 = 15.0\ \mathrm{m}$ and spring constant $k = 120\ \mathrm{N/m}$. The rope is **slack** until the jumper has fallen $l_0$; after that it stretches, obeys Hooke's law, and can pull but never push. Air resistance is neglected. Use $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Find the jumper's speed at the instant the rope first becomes taut.

**(b)** Find the maximum downward depth reached (measured from the bridge) and the stretch of the rope there. Show **both** algebraic roots of your equation and say which one is physical.

**(c)** At what depth is the jumper's speed largest, and what is that speed? Use the force, i.e. the slope of the potential energy, to locate it.

**(d)** Sketch the four energy curves against the depth $d$: $U_g$, $U_s$, $K$ and the total $E$. State which is which, and mark the depths at which $K = 0$ and the depth at which $K$ is largest.

<details><summary>Worked solution</summary>

**Route.** Two phases. Phase 1 (free fall, $d \le l_0$): only $U_g$ acts. Phase 2 (the rope stretches): $U_g$ and $U_s$ act, both conservative, so $E = K + U_g + U_s$ is constant throughout. Measure depth $d$ downwards from the bridge and take $U_g = 0$ there, so $U_g = -mg\,d$.

**(a)** Free fall over $l_0 = 15.0\ \mathrm{m}$:

$$v = \sqrt{2g l_0} = \sqrt{2(9.81)(15.0)} = \sqrt{294.3} = 17.2\ \mathrm{m/s}.$$

**(b)** Let $x$ be the stretch of the rope, so the depth is $d = l_0 + x$. From the bridge ($K = 0$, $U_s = 0$) to the lowest point ($K = 0$, $U_s = \tfrac12 kx^2$, $U_g = -mg(l_0+x)$):

$$mg(l_0 + x) = \tfrac12 k x^2 \;\Longrightarrow\; 60\,x^2 - 784.8\,x - 11772 = 0,$$

$$x^2 - 13.08\,x - 196.2 = 0 \;\Longrightarrow\; x = \frac{13.08 \pm \sqrt{13.08^2 + 4(196.2)}}{2} = \frac{13.08 \pm 30.917}{2}.$$

The roots are $x_+ = +22.00\ \mathrm{m}$ and $x_- = -8.92\ \mathrm{m}$. A negative stretch is meaningless, so the physical root is $x = 22.0\ \mathrm{m}$ and the maximum depth is

$$d_{\max} = l_0 + x = 15.0 + 22.0 = 37.0\ \mathrm{m}.$$

**(c)** Downwards positive, the net force on the jumper is $mg - kx$, so it vanishes at

$$x_{\text{eq}} = \frac{mg}{k} = \frac{784.8}{120} = 6.54\ \mathrm{m},$$

i.e. at depth $d = 15.0 + 6.54 = 21.54\ \mathrm{m}$. That is where the **total** potential $U_g + U_s$ has a minimum, and therefore where $K = E - U$ is largest:

$$K_{\max} = mg(l_0 + x_{\text{eq}}) - \tfrac12 k x_{\text{eq}}^2 = 784.8(21.54) - 60(6.54)^2 = 16904.6 - 2566.3 = 14338.3\ \mathrm{J},$$

$$v_{\max} = \sqrt{\frac{2K_{\max}}{m}} = \sqrt{358.46} = 18.9\ \mathrm{m/s}.$$

Note that this is *larger* than the $17.2\ \mathrm{m/s}$ at the moment the rope goes taut: between the taut point and $x_{\text{eq}}$ the rope force is still smaller than the weight, so the jumper is still speeding up.

**(d)** The four curves against $d$: $U_g = -mg\,d$ is a straight line falling linearly; $U_s = 0$ for $d \le l_0 = 15.0\ \mathrm{m}$ and $\tfrac12 k(d-l_0)^2$ beyond, so flat and then a parabola; $K = E - U_g - U_s$ is never negative and is zero at $d = 0$ (the release) and at $d = 37.0\ \mathrm{m}$ (the lowest point), with its peak at $d = 21.54\ \mathrm{m}$; $E$ is a horizontal line. This is the identification asked for in the December 2024 training paper, where the elastic-energy curve is the one that stays flat until the rope goes taut.

**Final answer.** (a) $v = 17.2\ \mathrm{m/s}$. (b) Stretch $x = 22.0\ \mathrm{m}$, maximum depth $d_{\max} = 37.0\ \mathrm{m}$ (the other root, $x = -8.92\ \mathrm{m}$, is unphysical). (c) Largest speed at depth $21.54\ \mathrm{m}$ (stretch $x = mg/k = 6.54\ \mathrm{m}$), $v_{\max} = 18.9\ \mathrm{m/s}$. (d) $U_g$ linear and falling, $U_s$ flat then parabolic from $d = 15.0\ \mathrm{m}$, $K \ge 0$ with zeros at $d = 0$ and $d = 37.0\ \mathrm{m}$ and a peak at $d = 21.54\ \mathrm{m}$, $E$ a horizontal line.

**The trap.** Looking for the maximum speed at the lowest point, where the speed is in fact zero, or where $U_s = U_g$. The speed is largest where the **net** force vanishes, at a stretch $x = mg/k$, which is neither of those. The second trap is starting the elastic energy at the bridge instead of at $d = l_0$: the rope is slack for the first $15.0\ \mathrm{m}$, so $U_s = 0$ there and the maximum depth is $l_0 + x$, not $x$.

</details>

### 4. Conservative or not: the round trip along the same track

`potential-energy/HQ-4` &middot; difficulty: hard

Concepts: a potential energy exists only for conservative forces, and it is defined up to a constant; the equilibrium is a minimum of the total potential, not of one contribution to it; a friction-modified turning point that is a quadratic with two algebraic roots; path independence: the net work of a conservative force around a closed path is zero

**Exam link.** December 2025 Q8 - a work-and-energy item: the work of a non-conservative force (the wind) found from a mechanical-energy budget; the same budget, here used to test whether the force is conservative

A block of mass $m = 2.00\ \mathrm{kg}$ moves on a straight horizontal track. A spring of constant $k = 200\ \mathrm{N/m}$ acts on the block with force $F_s = -kx$: at $x = 0$ the spring is unstretched, it pulls the block back towards $x = 0$ for $x > 0$ and pushes it towards $x = 0$ for $x < 0$, and the track runs on both sides of $x = 0$. A constant horizontal force of magnitude $F_0 = 25.0\ \mathrm{N}$ acts on the block in the $-x$ direction (for instance the pull of a cable whose tension is kept constant). The track is rough, with kinetic friction coefficient $\mu_k = 0.150$ and $N = mg$. The block is given an initial speed $v_0 = 3.00\ \mathrm{m/s}$ in the $+x$ direction at $x = 0$. Use $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Are the spring force and the constant force conservative? Does a potential energy $U(x)$ exist for their sum? Write it down, state the arbitrary constant, find the equilibrium position, and say whether the equilibrium is stable.

**(b)** Find the point where the block first comes to rest. Set up the equation, show **both** roots, and say which one is physical.

**(c)** Compute the work done by each of the three forces up to that point, and the thermal energy generated.

**(d)** The block slides back. Find its speed when it passes $x = 0$ again, and account for the total work over the closed trip $0 \to x_t \to 0$. Explain what the difference between the two tells you about the spring + constant force compared with friction.

<details><summary>Worked solution</summary>

**Route.** Decide first which forces are conservative and therefore which have a potential; then do one energy budget for the outward leg and one for the return leg.

**(a)** The spring force $-kx$ is conservative (it is the gradient of $\tfrac12 kx^2$); a constant force in one dimension is conservative too (it is the gradient of a linear function). Their sum is therefore conservative and a potential exists. With $F_x = -\mathrm{d}U/\mathrm{d}x$ and $F_x = -kx - F_0$,

$$\frac{\mathrm{d}U}{\mathrm{d}x} = kx + F_0 \;\Longrightarrow\; U(x) = \tfrac12 kx^2 + F_0 x + C.$$

$C$ is arbitrary: it is the choice of the zero of potential energy. It shifts $U$ and the total energy $E$ but changes neither the forces, nor any $\Delta U$, nor any speed. The equilibrium is where the net force vanishes,

$$kx_{\text{eq}} + F_0 = 0 \;\Longrightarrow\; x_{\text{eq}} = -\frac{F_0}{k} = -0.125\ \mathrm{m}.$$

Since $U'' = k = 200\ \mathrm{N/m} > 0$ there, $U$ has a **minimum** and the equilibrium is **stable**. This equilibrium at $x = -0.125\ \mathrm{m}$ lies on the far side of $x = 0$: in this trip the block only ever occupies $0 \le x \le 0.191\ \mathrm{m}$, so the equilibrium is a property of the force field, not of the motion. Note that it is not at $x = 0$: at $x = 0$ the spring force vanishes but the constant force still acts.

**(b)** From the start to the turning point the conservative part and friction both do work:

$$\tfrac12 m v_0^2 = \left(\tfrac12 k x_t^2 + F_0 x_t\right) + \mu_k mg\,x_t,$$

$$9.00 = 100\,x_t^2 + (25.0 + 2.943)\,x_t \;\Longrightarrow\; 100\,x_t^2 + 27.943\,x_t - 9.00 = 0,$$

$$x_t = \frac{-27.943 \pm \sqrt{27.943^2 + 4(100)(9.00)}}{200} = \frac{-27.943 \pm 66.187}{200}.$$

The roots are $x_+ = +0.1912\ \mathrm{m}$ and $x_- = -0.4707\ \mathrm{m}$. The block moves in $+x$ from $x = 0$ and stops at $x_+ = +0.191\ \mathrm{m}$; the root $x_-$ lies behind the starting point and is never reached (it is the solution of the same algebraic equation for a block launched in the $-x$ direction).

**(c)** With $U(x_t) = \tfrac12 k x_t^2 + F_0 x_t = 8.437\ \mathrm{J}$:

$$W_{\text{spring+constant}} = -\Delta U = -8.437\ \mathrm{J},\qquad W_{\text{fric}} = -\mu_k mg x_t = -0.563\ \mathrm{J},$$

$$W_{\text{tot}} = -9.000\ \mathrm{J} = \Delta K = 0 - \tfrac12 m v_0^2 \quad\checkmark$$

The thermal energy generated is $0.563\ \mathrm{J}$.

**(d)** On the way back to $x = 0$ the conservative pair does $+8.437\ \mathrm{J}$ and friction does another $-0.563\ \mathrm{J}$, so

$$\Delta K = +7.874\ \mathrm{J} \;\Longrightarrow\; v = \sqrt{\frac{2(7.874)}{2.00}} = 2.81\ \mathrm{m/s}.$$

Over the **closed** trip $0 \to x_t \to 0$ the conservative forces do exactly **zero** net work, because their work depends only on the endpoints (path independence); friction does $-2(0.563) = -1.126\ \mathrm{J}$, because its work depends on the path travelled, not on the endpoints. That $1.126\ \mathrm{J}$ is the thermal energy generated, and it is exactly why the block comes back slower ($2.81\ \mathrm{m/s}$) than it started ($3.00\ \mathrm{m/s}$). This is the precise difference between a conservative force (has a potential, work depends only on the endpoints) and a non-conservative one (has no potential, and the work around a closed path is not zero).

**Final answer.** (a) Both are conservative and so is their sum: $U(x) = \tfrac12 kx^2 + F_0 x + C$, with $C$ arbitrary; equilibrium at $x = -0.125\ \mathrm{m}$, stable because $U'' = k > 0$. (b) $x_t = +0.191\ \mathrm{m}$ (the root $-0.471\ \mathrm{m}$ is behind the start and unreachable). (c) $W_{\text{spring+constant}} = -8.44\ \mathrm{J}$, $W_{\text{fric}} = -0.563\ \mathrm{J}$, total $-9.00\ \mathrm{J} = \Delta K$; thermal energy $0.563\ \mathrm{J}$. (d) $v = 2.81\ \mathrm{m/s}$ at $x = 0$ on the return; over the closed trip the conservative pair does $0\ \mathrm{J}$ and friction does $-1.13\ \mathrm{J}$.

**The trap.** Using $\Delta K = -\Delta U$ for the whole trip, which quietly ignores that friction is not conservative and has no potential energy. The second trap is believing the block returns with its original speed because the spring and the constant force are conservative: over a closed path their net work is indeed zero, but friction has removed $1.13\ \mathrm{J}$, so the return speed is $2.81\ \mathrm{m/s}$, not $3.00\ \mathrm{m/s}$. A third trap is putting the equilibrium at $x = 0$, where the spring force vanishes but the constant force does not.

</details>

### 5. The vertical spring: the equilibrium is not where the spring is unstretched

`potential-energy/HQ-5` &middot; difficulty: hard

Concepts: the total potential is the sum of two contributions, and the equilibrium is a minimum of the sum; the turning points of a quadratic potential are symmetric about the equilibrium, not about the natural length; the largest speed is where the potential is smallest; shifting the zero of potential energy shifts U and E but changes no observable

**Exam link.** May 2019 Q10 - an energy-conservation item: the speed of a mass released between two springs (keyed answer C, $v = \sqrt{(k_1+k_2)(A^2-x^2)/m}$); the same spring-energy bookkeeping, here for one spring with the equilibrium found by minimising the total potential

A mass $m = 0.800\ \mathrm{kg}$ hangs from a vertical spring of constant $k = 150\ \mathrm{N/m}$. Let $x$ be the extension of the spring measured **downwards** from its unstretched length ($x = 0$ is the unstretched length; $x > 0$ is stretched, $x < 0$ compressed). The mass is pulled up so that the spring is compressed by $d_0 = 0.060\ \mathrm{m}$, and released from rest. Use $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Write the total potential energy $U(x)$ of the mass-spring system and explain why the equilibrium position is **not** $x = 0$. Give the equilibrium position and say whether it is stable. (State the zero of potential energy you use, and say why that choice does not affect your answers.)

**(b)** Find the two points between which the mass oscillates. Show that they are symmetric about the equilibrium position.

**(c)** Find the largest speed of the mass and the position at which it occurs.

**(d)** Now choose a different zero for the gravitational potential energy (say, the lowest point of the motion instead of the spring's unstretched position) and show that $E$ and $U$ both change, while the turning points and every speed stay the same.

<details><summary>Worked solution</summary>

**Route.** Build the total potential, locate the equilibrium as a minimum of that total, then read the motion off it: turning points where $U = E$, maximum speed where $U$ is smallest.

**(a)** With $x$ measured downwards, the mass has descended by $x$, so $U_g = -mgx$; the spring stores $U_s = \tfrac12 kx^2$. The total potential is

$$U(x) = \tfrac12 kx^2 - mgx + C.$$

The equilibrium is where the net force vanishes, $F_x = -\mathrm{d}U/\mathrm{d}x = -kx + mg = 0$, i.e.

$$x_{\text{eq}} = \frac{mg}{k} = \frac{0.800(9.81)}{150} = 0.05232\ \mathrm{m}.$$

It is **not** $x = 0$: at $x = 0$ the spring force vanishes but gravity still pulls, so the mass accelerates downwards. Also, $x = 0$ is where $U_s$ alone is smallest, not where the *total* potential is smallest; the two potentials must be added before the equilibrium can be found. Since $U''(x_{\text{eq}}) = k = 150\ \mathrm{N/m} > 0$, $U$ has a minimum there and the equilibrium is **stable**. The constant $C$ is the free choice of the zero of potential energy: it shifts $U$ and $E$ but changes no force, no turning point and no speed.

**(b)** Released from rest at $x_1 = -d_0 = -0.060\ \mathrm{m}$, so that is one turning point ($K = 0$). The other turning point is the other root of $U(x) = U(x_1) = E$:

$$\tfrac12 kx^2 - mgx + C - E = 0 \;\Longrightarrow\; 75\,x^2 - 7.848\,x + (C-E) = 0,$$

whose two roots sum, by Vieta's formula, to $\frac{mg}{k/2} = \frac{2mg}{k} = 0.10464\ \mathrm{m}$. One root is $-0.060\ \mathrm{m}$, so the other is

$$x_2 = 0.10464 + 0.060 = 0.1646\ \mathrm{m}.$$

The two turning points are symmetric about the equilibrium: $\tfrac12(x_1+x_2) = \tfrac12(0.10464) = 0.05232\ \mathrm{m} = x_{\text{eq}}$ ✓.

**(c)** $K(x) = E - U(x)$ is largest where $U$ is smallest, i.e. at $x_{\text{eq}}$. Taking $C = 0$ and $U_g = 0$ at $x = 0$:

$$E = U(-0.060) = \tfrac12(150)(0.060)^2 + 0.800(9.81)(0.060) = 0.270 + 0.471 = 0.741\ \mathrm{J},$$

$$U(x_{\text{eq}}) = \tfrac12(150)(0.05232)^2 - 7.848(0.05232) = 0.2053 - 0.4106 = -0.2053\ \mathrm{J},$$

$$K_{\max} = E - U(x_{\text{eq}}) = 0.946\ \mathrm{J} \;\Longrightarrow\; v_{\max} = \sqrt{\frac{2(0.946)}{0.800}} = 1.54\ \mathrm{m/s}.$$

**(d)** Putting the zero of $U_g$ at the lowest point of the motion ($x_2 = 0.16464\ \mathrm{m}$) shifts $U_g$ by the constant $mg x_2 = 0.800(9.81)(0.16464) = 1.292\ \mathrm{J}$, and therefore shifts $U$ and $E$ by the same amount:

$$E' = 0.741 + 1.292 = 2.033\ \mathrm{J},\qquad U'(x_{\text{eq}}) = -0.2053 + 1.292 = 1.087\ \mathrm{J}.$$

But $K = E - U$ is unchanged ($2.033 - 1.087 = 0.946\ \mathrm{J}$), and the turning points are the solutions of $U(x) = E$, which are equally the solutions of $U'(x) = E'$. So every speed and every turning point is independent of the choice of the zero — only differences of potential energy are observable.

**Final answer.** (a) $U(x) = \tfrac12 kx^2 - mgx + C$; the equilibrium is at $x_{\text{eq}} = mg/k = 0.0523\ \mathrm{m}$ and is stable ($U'' = k > 0$); the zero of $U$ is arbitrary and changes no answer. (b) Turning points at $x_1 = -0.060\ \mathrm{m}$ and $x_2 = +0.165\ \mathrm{m}$, symmetric about $x_{\text{eq}}$ (their sum is $2mg/k = 0.105\ \mathrm{m}$). (c) $v_{\max} = 1.54\ \mathrm{m/s}$ at $x = 0.0523\ \mathrm{m}$. (d) Shifting the zero shifts $U$ and $E$ by the same $1.29\ \mathrm{J}$ ($E: 0.741 \to 2.03\ \mathrm{J}$) and leaves $K$, the turning points and every speed unchanged.

**The trap.** Putting the equilibrium at $x = 0$, the spring's unstretched length, because that is where $U_s$ is smallest, and then taking the oscillation to be symmetric about $x = 0$. The equilibrium is where the **total** potential is smallest, at $x = mg/k = 0.0523\ \mathrm{m}$, so the turning points are symmetric about that point: the mass travels from $-0.060\ \mathrm{m}$ to $+0.165\ \mathrm{m}$, not from $-0.060\ \mathrm{m}$ to $+0.060\ \mathrm{m}$. The second trap is quoting $U$ at a position without stating the zero, as if $U$ were an observable.

</details>

---

## Energy Conservation

`energy-conservation` &mdash; 4 questions

### 1. A bead on a double-hump wire

`energy-conservation/HQ-1` &middot; difficulty: hard

Concepts: potential-energy landscape; turning points and barriers; stable and unstable equilibrium; separatrix and asymptotic approach; force from a height profile

**Exam link.** Training set (December 2024) Q7 - a potential-energy item that asks which of the four energy curves of a bungee jump is which (keys A, E, H, L); the same reading of a potential-energy graph, here for a bead on a wire

A small bead of mass $m = 0.500\ \mathrm{kg}$ slides without friction on a thin wire that lies in a vertical plane. Let $x$ be the horizontal coordinate along the wire, with $x = 0$ at the centre, and put the zero of gravitational potential energy at the lowest point of the wire. The height of the wire above that point is

$$h(x) = \frac{(x^2 - a^2)^2}{4a^3}, \qquad a = 1.00\ \mathrm{m}.$$

The wire therefore has two valleys at $x = \pm a$ (where $h = 0$) and one crest at $x = 0$ (where $h = a/4 = 0.250\ \mathrm{m}$). Use $g = 9.81\ \mathrm{m/s^2}$.

The bead is released from rest at $x_0 = 1.60\ \mathrm{m}$, to the right of the right-hand valley.

(a) Find every equilibrium point of the bead and say which are stable and which are unstable.

(b) Does the bead cross the crest at $x = 0$? Give an energy argument, and if it does, find its speed there.

(c) How far to the left does the bead travel? Where is its speed largest, and what is that speed?

(d) Now release the bead from rest at $x = x_c$, still to the right of the right-hand valley. Find the smallest such $x_c$ for which the bead still reaches the crest. What happens if it is released from slightly closer to the crest than this?

(e) Find the tangential force on the bead when it is at $x = +0.500\ \mathrm{m}$ on its way from the right-hand valley up to the crest, and say whether that force is doing positive or negative work at that instant.

<details><summary>Worked solution</summary>

(a) The only tangential force is the component of gravity along the wire, $F_s = -mg\,\mathrm{d}h/\mathrm{d}s$, with $s$ the arc length measured along the wire. Since $\mathrm{d}h/\mathrm{d}s = (\mathrm{d}h/\mathrm{d}x)/\sqrt{1+(\mathrm{d}h/\mathrm{d}x)^2}$, it vanishes exactly where $\mathrm{d}h/\mathrm{d}x = 0$. Differentiating gives $\mathrm{d}h/\mathrm{d}x = x(x^2 - a^2)/a^3$, so the equilibrium points are $x = 0$ and $x = \pm a$. The curvature $\mathrm{d}^2h/\mathrm{d}x^2 = (3x^2 - a^2)/a^3$ equals $+2.00\ \mathrm{m^{-1}}$ at $x = \pm a$ (a minimum of the height: stable) and $-1.00\ \mathrm{m^{-1}}$ at $x = 0$ (a maximum of the height: unstable); at these points $\mathrm{d}h/\mathrm{d}x = 0$, so $\mathrm{d}^2h/\mathrm{d}s^2 = \mathrm{d}^2h/\mathrm{d}x^2$ and the stability verdicts are the same whichever coordinate is used.

(b) The wire is smooth, so mechanical energy is conserved. Released from rest, the bead carries $E = mg\,h(x_0) = 0.500 \times 9.81 \times 0.6084\ \mathrm{m} = 2.984\ \mathrm{J}$. The crest is a barrier that the bead must climb over, and $mg\,h(0) = 0.500 \times 9.81 \times 0.250\ \mathrm{m} = 1.226\ \mathrm{J} < E$, so the bead does cross it, with speed

$$v(0) = \sqrt{\frac{2\left(E - mg\,h(0)\right)}{m}} = \sqrt{2 \times 9.81 \times (0.6084 - 0.250)\ \mathrm{m}} = 2.65\ \mathrm{m/s}.$$

(c) On the far side the bead climbs until $h$ has grown back to $h(x_0) = 0.6084\ \mathrm{m}$. Solving $(x^2 - a^2)^2 = (x_0^2 - a^2)^2 = (1.56\ \mathrm{m^2})^2$ gives $x^2 - a^2 = \pm 1.56\ \mathrm{m^2}$, i.e. $x^2 = 2.56\ \mathrm{m^2}$ or $x^2 = -0.56\ \mathrm{m^2}$; the second branch has no real root, so the bead stops at $x = -1.60\ \mathrm{m}$. Its speed is largest where $h$ is smallest, that is in the valleys at $x = \pm 1.00\ \mathrm{m}$ where $h = 0$:

$$v_{\max} = \sqrt{\frac{2E}{m}} = \sqrt{\frac{2 \times 2.984\ \mathrm{J}}{0.500\ \mathrm{kg}}} = 3.45\ \mathrm{m/s}.$$

(d) The bead just reaches the crest if $mg\,h(x_c) = mg\,h(0)$, i.e. $(x_c^2 - a^2)^2 = a^4$, so $x_c^2 - a^2 = \pm a^2$ and the algebraic roots are $x_c = \pm \sqrt{2}\,a$ and $x_c = 0$ (a double root). The release point to the right of the valley that just suffices is

$$x_c = \sqrt{2}\,a = 1.414\ \mathrm{m}.$$

At exactly this release the bead reaches the crest only asymptotically: near $x = 0$, $h(x_c) - h(x) = \frac{x^2}{4a^3}(2a^2 - x^2)$, hence $v \approx |x|\sqrt{g/a}$ and the time $\int \mathrm{d}x/(|x|\sqrt{g/a})$ diverges logarithmically. Released from slightly closer to the crest ($x_c < 1.414\ \mathrm{m}$) the bead has too little energy to climb over: it turns round on the right-hand flank, at the turning point where $h(x) = h(x_c)$, and returns to the right-hand valley without ever crossing $x = 0$.

(e) At $x = +0.500\ \mathrm{m}$ the height gradient is $\mathrm{d}h/\mathrm{d}x = x(x^2 - a^2)/a^3 = 0.500(0.250 - 1.00) = -0.375$, so the wire is inclined by $\arctan 0.375 = 20.6^\circ$ to the horizontal and $\mathrm{d}s/\mathrm{d}x = \sqrt{1+0.375^2} = 1.0680$. The tangential force is

$$F_s = -mg\,\mathrm{d}h/\mathrm{d}s = -(0.500)(9.81)(-0.375)/1.0680 = +1.72\ \mathrm{N},$$

i.e. $1.72\ \mathrm{N}$ down the wire towards the right-hand valley; the $x$-component of that force is $+1.61\ \mathrm{N}$. The bead is moving along $-x$ at that instant (it is climbing the right-hand flank towards the crest), so the force is opposite the velocity and does negative work: the bead is slowing down. Note that $-mg\,\mathrm{d}h/\mathrm{d}x = +1.84\ \mathrm{N}$ is not the tangential force: it is the generalised force conjugate to the horizontal coordinate $x$, and it exceeds the tangential force by the factor $\sqrt{1+(\mathrm{d}h/\mathrm{d}x)^2} = 1.068$.

**Final answer.** (a) Stable at $x = \pm 1.00\ \mathrm{m}$, unstable at $x = 0$. (b) It crosses the crest, with $v(0) = 2.65\ \mathrm{m/s}$. (c) It stops at $x = -1.60\ \mathrm{m}$; the speed is largest in the valleys, $v_{\max} = 3.45\ \mathrm{m/s}$ at $x = \pm 1.00\ \mathrm{m}$. (d) $x_c = \sqrt{2}\,a = 1.414\ \mathrm{m}$, reached only asymptotically; released closer in, the bead turns back before the crest. (e) $F_s = +1.72\ \mathrm{N}$ along the wire down towards the right-hand valley (its $x$-component is $+1.61\ \mathrm{N}$), doing negative work.

**The trap.** Confusing the equilibrium points ($x = \pm a$ and $x = 0$) with the turning points, or assuming that because the profile is symmetric the bead stays in the right-hand well: the crest is a barrier, and the bead crosses it because $mg\,h(x_0) = 2.98\ \mathrm{J} > mg\,h(0) = 1.23\ \mathrm{J}$. The second trap is to release at exactly $x_c$ and then say the bead reaches the crest and rests there: it approaches the crest asymptotically (the time diverges), and the crest is an unstable equilibrium, not a resting place. The third trap is to take $-mg\,\mathrm{d}h/\mathrm{d}x$ for the tangential force: with $x$ the horizontal coordinate that is the generalised force conjugate to $x$, and on an inclined wire it overstates the tangential force by the factor $\sqrt{1+(\mathrm{d}h/\mathrm{d}x)^2}$ (here $1.84\ \mathrm{N}$ instead of $1.72\ \mathrm{N}$).

</details>

### 2. A rough strip and a vertical loop

`energy-conservation/HQ-2` &middot; difficulty: hard

Concepts: work done by kinetic friction; loop-the-loop contact condition; loss of contact; projectile motion from a moving release point; minimum launch speed

**Exam link.** May 2019 Q11 - a collisions item that asks for the minimum incoming speed so that an equal-mass elastic collision lets a pendulum bob complete a vertical circle (keyed answer D); the same circular-motion condition, here reached through the energy budget of a rough strip

A small block slides along a horizontal track. The first part of the track is rough, with kinetic friction coefficient $\mu_k = 0.250$, and is $L = 1.20\ \mathrm{m}$ long. At its right-hand end the track continues smoothly into a vertical circular loop of radius $R = 0.400\ \mathrm{m}$, whose lowest point lies at the level of the horizontal track and whose centre is directly above that point; the block runs along the inner side of the loop. Beyond the loop the track is smooth. The block is launched to the right along the rough strip with speed $v_0 = 4.00\ \mathrm{m/s}$ from its left-hand end. Use $g = 9.81\ \mathrm{m/s^2}$ and treat the block as a particle.

(a) What is the block's speed at the bottom of the loop?

(b) The block does not get round the loop. Show this, and find the smallest launch speed $v_{0,\min}$ that would let it complete the loop while staying in contact with the track all the way round.

(c) Find the angle $\theta$, measured from the bottom of the loop, at which the block loses contact with the track, and its speed at that instant.

(d) After leaving the track the block is a projectile. Find the greatest height above the bottom of the loop that it reaches.

(e) Does the block come back down to the bottom of the loop and carry on along the track, or does it strike the loop again first? Justify your answer.

<details><summary>Worked solution</summary>

(a) The strip is at the same height as the bottom of the loop, and friction removes $\mu_k m g L$ from the mechanical energy:

$$v_b^2 = v_0^2 - 2\mu_k g L = 4.00^2 - 2 \times 0.250 \times 9.81 \times 1.20 = 10.114\ \mathrm{m^2/s^2}, \qquad v_b = 3.18\ \mathrm{m/s}.$$

(The strip alone would stop the block after $v_0^2/(2\mu_k g) = 3.26\ \mathrm{m} > L$, so it does reach the loop.)

(b) At angle $\theta$ from the bottom, the inward radial equation for a block on the inside of the loop is $N - mg\cos\theta = m v^2/R$, so $N = m v^2/R + mg\cos\theta$; the track can only push, hence contact is lost when $N = 0$. Staying in contact right at the top ($\theta = 180^\circ$) needs $v_{\mathrm{top}}^2 = gR$, and energy between the bottom and the top gives $v_b^2 = v_{\mathrm{top}}^2 + 4gR = 5gR$. The strip has to be paid for as well:

$$v_{0,\min}^2 = 5gR + 2\mu_k g L = 19.62 + 5.886 = 25.506\ \mathrm{m^2/s^2}, \qquad v_{0,\min} = 5.05\ \mathrm{m/s}.$$

Since $4.00\ \mathrm{m/s} < 5.05\ \mathrm{m/s}$, the block fails to get round. Note that $\sqrt{4gR}$ (reaching the top with zero speed) is not enough; the contact must be maintained all the way round, which is why $\sqrt{5gR}$ is the number that matters.

(c) Energy from the bottom up to angle $\theta$ gives $v^2 = v_b^2 - 2gR(1 - \cos\theta)$. Setting $N = 0$, i.e. $v^2 = -gR\cos\theta$:

$$v_b^2 - 2gR + 2gR\cos\theta = -gR\cos\theta \quad \Rightarrow \quad \cos\theta = \frac{2 - v_b^2/(gR)}{3} = \frac{2 - 2.5775}{3} = -0.1925,$$

so $\theta = 101.1^\circ$ (the single physical root in $0 < \theta < 180^\circ$) and $v = \sqrt{-gR\cos\theta} = 0.869\ \mathrm{m/s}$.

(d) The release point is a height $R(1 - \cos\theta) = 0.4770\ \mathrm{m}$ above the bottom and the velocity is tangent to the circle there: $v_y = v\sin\theta = +0.853\ \mathrm{m/s}$ and $v_x = v\cos\theta = -0.167\ \mathrm{m/s}$. The flight adds $v_y^2/(2g) = 0.0371\ \mathrm{m}$ of height, so the greatest height above the bottom of the loop is

$$H_{\max} = 0.4770 + 0.0371 = 0.514\ \mathrm{m}.$$

(e) With the loop centre as origin the release point is $(0.3925, 0.0770)\ \mathrm{m}$ and the flight is $x(t) = 0.3925 - 0.1673\,t$ and $y(t) = 0.0770 + 0.8528\,t - 4.905\,t^2$. Once it is off the track the block is a free projectile. Its trajectory runs just inside the circle (at the release point the parabola and the circle have the same curvature, which is exactly what the condition $N = 0$ means), and it re-intersects the circle $x^2 + y^2 = R^2$ at $t = 0.348\ \mathrm{s}$, where $(x, y) = (0.3343, -0.2196)\ \mathrm{m}$, that is $0.180\ \mathrm{m}$ above the bottom of the loop. The block therefore lands back on the track well before it could return to the bottom level.

**Final answer.** (a) $v_b = 3.18\ \mathrm{m/s}$. (b) $v_{0,\min} = \sqrt{5gR + 2\mu_k g L} = 5.05\ \mathrm{m/s} > v_0 = 4.00\ \mathrm{m/s}$, so the block does not get round the loop. (c) $\theta = 101.1^\circ$ from the bottom, with $v = 0.869\ \mathrm{m/s}$. (d) $H_{\max} = 0.514\ \mathrm{m}$ above the bottom. (e) It lands back on the track, $0.180\ \mathrm{m}$ above the bottom, at $t = 0.348\ \mathrm{s}$ after leaving it.

**The trap.** Forgetting the friction loss on the strip before the loop, or quoting the textbook launch speed $\sqrt{5gR}$ as if the block started at the loop. The other trap is the contact condition: it is $N = m v^2/R + mg\cos\theta$, not $N = mg\cos\theta$. The wrong number $131.8^\circ$ comes from releasing the block from rest at the top of the loop; this block arrives at the bottom with speed and therefore loses contact much earlier, at $101.1^\circ$.

</details>

### 3. A block that goes up a rough slope, comes back, and finally stops

`energy-conservation/HQ-3` &middot; difficulty: hard

Concepts: friction ledger over several legs; normal force on an incline; climb and return on a rough slope; mechanical energy converted to thermal energy

**Exam link.** Training set (December 2024) Q6 — thermal energy when mechanical energy is converted to heat (key C, 84.2 kJ)

A block of mass $m = 2.00\ \mathrm{kg}$ is released from rest at the top of a smooth slope, a vertical height $H = 1.20\ \mathrm{m}$ above a horizontal floor. At the foot of the slope the floor is rough ($\mu_k = 0.200$) for a distance $\ell = 2.00\ \mathrm{m}$, measured from the foot of the smooth slope to the foot of a second slope. The second slope is rough with the same coefficient, has length $3.00\ \mathrm{m}$ and makes an angle $\theta = 30.0^\circ$ with the horizontal, and rises to the right. So the block slides down the smooth slope, then rightwards along the rough floor, then up the rough slope. Use $g = 9.81\ \mathrm{m/s^2}$.

(a) How fast is the block moving at the foot of the smooth slope, and how fast is it moving at the foot of the rough incline?

(b) Does the block stop on the rough floor before it reaches the incline? How far up the incline does it get, and how high above the floor is that point?

(c) It slides back down the incline. With what speed does it arrive back on the floor, and where does it finally come to rest?

(d) Show that the total thermal energy produced by friction over the whole journey equals the gravitational potential energy the block started with.

<details><summary>Worked solution</summary>

(a) The smooth slope conserves mechanical energy, so at the foot $v_A = \sqrt{2gH} = \sqrt{2 \times 9.81 \times 1.20} = 4.85\ \mathrm{m/s}$. The floor is rough, so $v_B^2 = v_A^2 - 2\mu_k g\ell = 23.544 - 7.848 = 15.696\ \mathrm{m^2/s^2}$, i.e. $v_B = 3.96\ \mathrm{m/s}$.

(b) On the floor alone the block would need $v_A^2/(2\mu_k g) = 6.00\ \mathrm{m} > \ell = 2.00\ \mathrm{m}$ to be stopped, so it reaches the incline. On the incline the normal force is $N = mg\cos\theta$ (not $mg$), so the friction force is $\mu_k mg\cos\theta$ and the deceleration on the way up is $g(\sin\theta + \mu_k\cos\theta) = 9.81(0.500 + 0.1732) = 6.604\ \mathrm{m/s^2}$. Hence

$$L_{\uparrow} = \frac{v_B^2}{2g(\sin\theta + \mu_k\cos\theta)} = \frac{15.696}{13.208} = 1.19\ \mathrm{m},$$

which is less than the $3.00\ \mathrm{m}$ length of the incline, so the block turns round $1.19\ \mathrm{m}$ along it, a height $h_c = L_{\uparrow}\sin\theta = 0.594\ \mathrm{m}$ above the floor.

(c) On the way down friction still opposes the motion but now acts up the slope, so the acceleration down the slope is $g(\sin\theta - \mu_k\cos\theta) = 3.206\ \mathrm{m/s^2}$ and the speed at the foot of the incline is

$$v_C = \sqrt{2 \times 3.206 \times 1.188} = 2.76\ \mathrm{m/s}.$$

On the rough floor this speed needs $v_C^2/(2\mu_k g) = 1.94\ \mathrm{m}$ to be killed, and the floor section is $2.00\ \mathrm{m}$ long, so the block stops $0.058\ \mathrm{m}$ short of the foot of the smooth slope.

(d) The floor does friction over $\ell + 1.94 = 3.94\ \mathrm{m}$ at $f = \mu_k m g = 3.924\ \mathrm{N}$, producing $15.467\ \mathrm{J}$ of heat, and the incline does it over $2 \times 1.188 = 2.38\ \mathrm{m}$ at $\mu_k mg\cos\theta = 3.398\ \mathrm{N}$, producing $8.077\ \mathrm{J}$. The total is $23.54\ \mathrm{J} = mgH$, exactly the potential energy the block started with; the block ends at rest at floor level, so all of it has become thermal energy.

**Final answer.** (a) $v_A = 4.85\ \mathrm{m/s}$ at the slope foot and $v_B = 3.96\ \mathrm{m/s}$ at the incline foot. (b) It reaches the incline; it turns round $L_{\uparrow} = 1.19\ \mathrm{m}$ up it, at a height $h_c = 0.594\ \mathrm{m}$ above the floor. (c) It returns to the floor at $v_C = 2.76\ \mathrm{m/s}$ and stops $1.94\ \mathrm{m}$ from the incline foot, that is $0.058\ \mathrm{m}$ short of the slope foot. (d) Total thermal energy $23.5\ \mathrm{J} = mgH$.

**The trap.** Using $N = mg$ on the incline instead of $N = mg\cos\theta$, and using the vertical drop instead of the distance travelled along the slope when computing friction work. The other trap is to forget that the block comes back: it does not stay on the incline and it does not reach the top of it — it returns to the floor and slides back, so the friction on the floor is charged twice, once on the way out and once on the way back.

</details>

### 4. The system, the string and the cut

`energy-conservation/HQ-4` &middot; difficulty: hard

Concepts: system boundary for a coupled two-block system; work done by a constraint; extended energy theorem; post-cut free fall

**Exam link.** December 2024 Q5 - a block on a rough table pulled over a pulley by a hanging mass, with the block reversing direction (the same two-body constraint and the same friction model; here the question is asked as an energy budget with a cut)

A block A of mass $m_A = 2.00\ \mathrm{kg}$ lies on a horizontal table whose surface has kinetic friction coefficient $\mu_k = 0.100$. A light, inextensible string ties A to a hanging block B of mass $m_B = 4.00\ \mathrm{kg}$ over a frictionless, massless pulley at the table edge. The system is released from rest, and when B has fallen $h = 0.500\ \mathrm{m}$ the string is cut. Assume the table is long enough for A to stop before reaching the edge, and that the floor is far enough below for B to be in free flight throughout. Use $g = 9.81\ \mathrm{m/s^2}$.

(a) Find the speed of both blocks at the instant the string is cut, and the tension in the string just before the cut.

(b) Find the work done by the string tension on B during the descent and the work done by the tension on A. Use them to check the energy balance for the two-block system.

(c) After the cut, A slides on the rough table. How far does it travel before stopping, and what is the total thermal energy produced by friction over the whole history of the two blocks?

(d) After the cut B is in free fall. How far below its starting point is it when its speed has reached $5.00\ \mathrm{m/s}$?

<details><summary>Worked solution</summary>

(a) Taking the direction of B's motion as positive for both blocks, $m_B g - T = m_B a$ for B and $T - \mu_k m_A g = m_A a$ for A, so

$$a = \frac{m_B g - \mu_k m_A g}{m_A + m_B} = \frac{39.24 - 1.962}{6.00} = 6.213\ \mathrm{m/s^2}.$$

Both blocks therefore have $v^2 = 2ah = 6.213\ \mathrm{m^2/s^2}$ at the cut, i.e. $v = 2.49\ \mathrm{m/s}$, and the tension is $T = m_A a + \mu_k m_A g = 12.426 + 1.962 = 14.388\ \mathrm{N}$ (the same value comes from $m_B g - m_B a = 39.24 - 24.852$).

(b) During the descent A moves $0.500\ \mathrm{m}$ in the direction of the tension and B moves $0.500\ \mathrm{m}$ against it, so

$$W_{T,B} = -Th = -7.194\ \mathrm{J}, \qquad W_{T,A} = +Th = +7.194\ \mathrm{J}.$$

The two works cancel exactly, so the tension is internal to the system and cannot change its mechanical energy. The extended energy theorem for the system reads $\Delta K + \Delta U = W_{nc}$ with $W_{nc} = -\mu_k m_A g h = -0.981\ \mathrm{J}$ (friction) and $\Delta U = -m_B g h = -19.62\ \mathrm{J}$, giving $\Delta K = 19.62 - 0.981 = 18.639\ \mathrm{J}$, which is indeed $\frac{1}{2}(m_A + m_B)v^2 = \frac{1}{2} \times 6.00 \times 6.213$.

(c) After the cut A is alone on the rough table, so $x_{\mathrm{stop}} = v^2/(2\mu_k g) = 6.213/1.962 = 3.17\ \mathrm{m}$, and the friction heat is $Q = \mu_k m_A g\,(h + x_{\mathrm{stop}}) = 1.962 \times 3.667 = 7.194\ \mathrm{J}$. This is exactly the magnitude of the tension's work on B: the tension handed A $Th = 7.194\ \mathrm{J}$, of which $0.981\ \mathrm{J}$ was eaten by friction during the descent and the remaining $6.213\ \mathrm{J} = \frac{1}{2}m_A v^2$ was still kinetic energy when the string was cut; that last $6.213\ \mathrm{J}$ turns into heat during the slide to rest.

(d) After the cut B accelerates at $g$, so $v^2 = v_{\mathrm{cut}}^2 + 2gs$. At $v = 5.00\ \mathrm{m/s}$ the fall below the cut is $s = (5.00^2 - 6.213)/(2 \times 9.81) = 0.958\ \mathrm{m}$, so B is $h + s = 0.500 + 0.958 = 1.458\ \mathrm{m}$ below its starting point.

**Final answer.** (a) $v = 2.49\ \mathrm{m/s}$ for both blocks, $T = 14.4\ \mathrm{N}$. (b) $W_{T,B} = -7.19\ \mathrm{J}$ and $W_{T,A} = +7.19\ \mathrm{J}$; the net tension work on the system is zero and $\Delta K = 18.64\ \mathrm{J}$, consistent with $\Delta K + \Delta U = W_{nc}$. (c) A slides $3.17\ \mathrm{m}$ and the total thermal energy is $Q = 7.19\ \mathrm{J}$. (d) B is $1.458\ \mathrm{m}$ below its starting point.

**The trap.** Treating the string as if it did no work on either block: on B the tension does $-7.19\ \mathrm{J}$ of work, and applying $m_B g h = \frac{1}{2}m_B v^2$ to B alone (which would give $v = 3.13\ \mathrm{m/s}$) ignores both the constraint and the friction. The matching trap in (d) is to treat the whole descent as free fall and get $1.274\ \mathrm{m}$; the descent is not free fall because the string and the table hold B back.

</details>

---

## Collisions and Momentum

`collisions` &mdash; 4 questions

### 1. A glancing blow on a moving cart: restitution belongs to the cart's frame

`collisions/HQ-1` &middot; difficulty: hard

Concepts: coefficient of restitution applied to relative speeds, not ground-frame speeds; momentum conservation with a target of finite mass that recoils; impulse-momentum theorem and the average contact force; two-body kinetic-energy loss in terms of the reduced mass

**Exam link.** Summer 2024 Q11 — the velocity of one ball after an oblique impact, found from the other ball's outgoing velocity (here the same normal/tangential bookkeeping, but with a moving target and a coefficient of restitution)

A small steel ball of mass $m = 0.100\,\mathrm{kg}$ flies in with velocity $\vec v_1 = (8.00, -3.00)\,\mathrm{m/s}$ and strikes the smooth flat rear face of a cart of mass $M = 2.00\,\mathrm{kg}$ that is rolling along a straight track in the $+x$ direction at $U = 3.00\,\mathrm{m/s}$. The ball catches the cart from behind and hits the rear face off-centre. The face is smooth (frictionless), so the impulse during the contact is purely along the normal to the face and the ball's $y$ component of velocity is unchanged by the impact. The coefficient of restitution of the contact is $e = 0.60$: the relative speed of separation along the normal is $0.60$ times the relative speed of approach along the normal. The track is horizontal and frictionless, so the cart is free to translate and the ball's push is the only horizontal force acting on it; rotational effects are neglected.

**(a)** Find the cart's velocity and the ball's velocity immediately after the impact, both in the ground frame.

**(b)** The contact lasts $\Delta t = 1.0\times 10^{-3}\,\mathrm{s}$. Find the magnitude of the average contact force and the impulse delivered to the cart.

**(c)** How much kinetic energy is destroyed in the impact? Check your answer against the two-body loss formula $\Delta K = \tfrac{1}{2}\mu(1-e^2)u_{\text{rel},n}^2$, where $\mu = mM/(m+M)$ and $u_{\text{rel},n}$ is the normal component of the relative velocity.

Sign convention: $+x$ is the direction of the cart's motion and $+y$ is perpendicular to the track, upwards. All velocities asked for are ground-frame velocities unless they are explicitly labelled *relative*.

<details><summary>Worked solution</summary>

**(a) The two equations, and the frame they live in.** The contact impulse is along the normal (the $x$ direction), so the ball's tangential component is untouched: $v_{2y} = v_{1y} = -3.00\,\mathrm{m/s}$. The normal direction has two unknowns, the ball's final component $v_{2x}$ and the cart's final speed $U_2$, and two equations.

*The restitution equation.* The coefficient of restitution compares **relative** speeds, so the approach speed is the speed of the ball measured against the face it hits, not against the ground:

$$u_{\text{rel},n} = v_{1x} - U = 8.00 - 3.00 = 5.00\,\mathrm{m/s}.$$

The relative speed of separation must be $e$ times this, and since the ball rebounds off the rear face the relative normal velocity reverses sign:

$$v_{2x} - U_2 = -e\,u_{\text{rel},n} = -0.60 \times 5.00 = -3.00\,\mathrm{m/s}. \qquad (1)$$

*The momentum equation.* No external horizontal force acts on ball-plus-cart during the impact, so

$$m v_{1x} + MU = m v_{2x} + M U_2 \quad\Rightarrow\quad 0.800 + 6.00 = 0.100\,v_{2x} + 2.00\,U_2,\qquad 6.80 = 0.100\,v_{2x} + 2.00\,U_2. \qquad (2)$$

*Solving.* From (1), $v_{2x} = U_2 - 3.00$. Substituting into (2): $6.80 = 0.100(U_2 - 3.00) + 2.00U_2 = 2.10\,U_2 - 0.300$, so

$$U_2 = \frac{7.10}{2.10} = 3.381\,\mathrm{m/s},\qquad v_{2x} = U_2 - 3.00 = 0.381\,\mathrm{m/s}.$$

The ball therefore leaves with $\vec v_2 = (0.381, -3.00)\,\mathrm{m/s}$, a speed of $|v_2| = \sqrt{0.381^2 + 3.00^2} = 3.02\,\mathrm{m/s}$ directed $82.8^\circ$ below the $+x$ axis. The ball arrived at $8.54\,\mathrm{m/s}$, $20.6^\circ$ below $+x$, so it leaves at a little over a third of its original speed, deflected by $62.2^\circ$ from its original direction. The cart has meanwhile been pushed forward, from $3.00$ to $3.381\,\mathrm{m/s}$.

**(b) The impulse and the average contact force.** The only horizontal impulse on the cart is the ball's push:

$$J_x = M(U_2 - U) = 2.00\times(3.381 - 3.00) = 0.762\,\mathrm{N\,s}\quad(\text{along } +x).$$

Newton's third law check: the impulse on the ball is $m(\vec v_2 - \vec v_1) = 0.100\left[(0.381 - 8.00)\hat{x} + 0\,\hat{y}\right] = -0.762\,\mathrm{N\,s}$, equal and opposite, as it must be. The average force over the contact is

$$|F_{\text{av}}| = \frac{|J|}{\Delta t} = \frac{0.762\,\mathrm{N\,s}}{1.0\times 10^{-3}\,\mathrm{s}} = 7.62\times 10^{2}\,\mathrm{N}.$$

**(c) The energy budget.** Before the impact,

$$K_i = \tfrac{1}{2}(0.100)(8.00^2 + 3.00^2) + \tfrac{1}{2}(2.00)(3.00^2) = 3.65 + 9.00 = 12.65\,\mathrm{J}.$$

After the impact,

$$K_f = \tfrac{1}{2}(0.100)(0.381^2 + 3.00^2) + \tfrac{1}{2}(2.00)(3.381^2) = 0.457 + 11.431 = 11.888\,\mathrm{J}.$$

The loss is therefore

$$\Delta K = 12.65 - 11.888 = 0.762\,\mathrm{J}.$$

The reduced-mass formula agrees: $\mu = 0.200/2.100 = 0.09524\,\mathrm{kg}$ and $u_{\text{rel},n} = 5.00\,\mathrm{m/s}$, so $\tfrac{1}{2}(0.09524)(1 - 0.60^2)(5.00)^2 = 0.762\,\mathrm{J}$. Only the *normal* relative motion is destroyed; the tangential relative motion ($-3.00\,\mathrm{m/s}$) is untouched, which is why the tangential energy of the ball is unchanged.

**Final answer.** (a) Cart: $U_2 = 3.38\,\mathrm{m/s}$; ball: $\vec v_2 = (0.381, -3.00)\,\mathrm{m/s}$, i.e. $3.02\,\mathrm{m/s}$ at $82.8^\circ$ below $+x$. (b) Impulse on the cart $0.762\,\mathrm{N\,s}$ along $+x$; average contact force $7.62\times 10^{2}\,\mathrm{N}$ over $1.0\,\mathrm{ms}$. (c) Kinetic energy destroyed $0.762\,\mathrm{J}$ (from $12.65\,\mathrm{J}$ to $11.89\,\mathrm{J}$).

**The trap.** Writing the restitution law with ground-frame speeds ($v_{2x} = e\,v_{1x}$ gives $4.80\,\mathrm{m/s}$) ignores that the law compares *relative* speeds: the approach speed is $8.00 - 3.00 = 5.00\,\mathrm{m/s}$, not $8.00\,\mathrm{m/s}$. The second trap is treating the cart as infinitely massive, so that $U_2 = U$; that gives $v_{2x} = 0$ instead of $0.381\,\mathrm{m/s}$, because the cart really does recoil.

</details>

### 2. A ball dropped on a moving belt: the drift while it bounces to rest

`collisions/HQ-2` &middot; difficulty: hard

Concepts: Galilean transformation between the ground frame and the belt frame; repeated inelastic collisions with a fixed coefficient of restitution; geometric series for the bounce sequence; impulse-momentum theorem and the energy budget for the contact; frictional heating at a slipping contact and the motor's work on the belt

**Exam link.** May 2019 Q9 — an inelastic landing on a pendulum bob, where the new amplitude decides the next stage of the motion (here: a whole infinite series of further inelastic landings)

A conveyor belt runs horizontally at constant speed $U = 2.00\,\mathrm{m/s}$. A small ball of mass $m = 0.200\,\mathrm{kg}$ is released from rest, in the ground frame, from a height $h = 1.00\,\mathrm{m}$ above the belt surface and falls straight down onto the belt. The first contact is brief, $\Delta t = 1.0\times 10^{-3}\,\mathrm{s}$, and does two things at once: the belt is rough enough to bring the ball up to the belt's speed within the contact, so the ball leaves the first contact moving horizontally with the belt at $U$, and the vertical impact is inelastic with coefficient of restitution $e = 0.70$ measured along the vertical. After the first contact the ball already runs with the belt, so from then on it only bounces vertically, with the same $e$ at every bounce. Air resistance is neglected and the belt's speed does not change.

**(a)** Give the ball's velocity immediately after the first contact, in the ground frame and in the belt frame.

**(b)** How long after the release does the bouncing stop, and how far has the ball drifted along the belt, measured in the ground frame, by that time? There are infinitely many bounces; take the limit exactly.

**(c)** Find the magnitude of the average force exerted by the belt on the ball during the first contact.

**(d)** Write the energy budget for the whole episode: how much energy is destroyed in the collisions, and how much energy does the belt's motor supply to the ball?

Sign convention: take $x$ along the belt's direction of motion and $y$ vertically upwards, so every velocity is reported as $(v_x, v_y)$ with $v_y > 0$ upwards; the belt's own velocity is $(U, 0)$. The ball lands with $v_x = 0$.

Use $g = 9.81\,\mathrm{m/s^2}$.

<details><summary>Worked solution</summary>

**(a) The first contact.** The fall speed at the belt is $v_0 = \sqrt{2gh} = \sqrt{2\times 9.81\times 1.00} = 4.4294\,\mathrm{m/s}$ downwards, reached after $t_0 = v_0/g = 0.45152\,\mathrm{s}$. Along the vertical the separation speed is $e$ times the approach speed, so the ball leaves with $v_y = +0.700\times 4.4294 = +3.101\,\mathrm{m/s}$; the grip gives it $v_x = U = 2.00\,\mathrm{m/s}$. In the ground frame

$$\vec v = (2.00, +3.10)\,\mathrm{m/s}.$$

In the belt frame you subtract the belt's velocity, $\vec v{}' = \vec v - (U, 0) = (0, +3.10)\,\mathrm{m/s}$: straight up. Because the belt moves horizontally, the vertical restitution law is identical in the two frames; only the horizontal component changes between them.

**(b) The bounce sequence.** Work in the belt frame, where the ball is a ball bouncing vertically on a floor. Number the first contact as bounce 1: the ball arrives at it with downward speed $v_0$ and leaves at $e v_0$. After the $n$-th bounce the upward speed is $e^n v_0$, and every flight is symmetric (up at $e^n v_0$, down at the same speed), so the gap between bounce $n$ and bounce $n+1$ is $2e^n v_0/g$. The total time is a geometric series:

$$T = \frac{v_0}{g}\left(1 + 2e + 2e^2 + 2e^3 + \cdots\right) = \frac{v_0}{g}\left(1 + \frac{2e}{1-e}\right) = \frac{v_0}{g}\,\frac{1+e}{1-e}.$$

Numerically $T = 0.45152\times\dfrac{1.70}{0.30} = 2.559\,\mathrm{s}$. The series converges because $e < 1$; the bouncing never actually stops at a finite time, and $T$ is the limit.

In the ground frame the ball feels no horizontal force while it is in the air, so it moves forward at $U$ for the whole time $T$ and drifts

$$D = UT = 2.00\times 2.559 = 5.12\,\mathrm{m}.$$

In the belt frame the ball does not move horizontally at all: the whole drift is the belt's motion carried along by the ball.

**(c) The contact force.** The impulse during the first contact is the change of the ball's momentum in that contact. Horizontally the belt has to accelerate the ball from rest to $U$: $J_x = m(U - 0) = 0.400\,\mathrm{N\,s}$. Vertically it has to reverse and damp the fall: $J_y = m\left(3.101 - (-4.429)\right) = m v_0(1+e) = 1.506\,\mathrm{N\,s}$ upwards. Hence

$$|J| = \sqrt{0.400^2 + 1.506^2} = 1.558\,\mathrm{N\,s},\qquad |F_{\text{av}}| = \frac{1.558}{1.0\times 10^{-3}} = 1.56\times 10^{3}\,\mathrm{N}.$$

The impulse points $75.1^\circ$ above the horizontal.

**(d) The energy budget.** Vertically, the ball starts with zero kinetic energy at height $h$ above the belt and ends with zero vertical kinetic energy at belt level, so gravity's contribution $mgh = 0.200\times 9.81\times 1.00 = 1.962\,\mathrm{J}$ is exactly what the vertical collisions destroy. The series confirms it: the loss in bounce $n$ is $\tfrac{1}{2}m(1-e^2)\left(e^{n-1}v_0\right)^2$, and summing over all bounces gives $\tfrac{1}{2}m(1-e^2)v_0^2\sum_{n=1}^{\infty}e^{2(n-1)} = \tfrac{1}{2}mv_0^2 = mgh$.

Horizontally the belt's motor does positive work, but the grip is a *slipping* contact, so the motor's work does not all reach the ball. The ball starts the contact with $v_x = 0$ while the belt surface runs at $U$, so the contact point slides: over the contact the belt advances $U\Delta t$ while the ball advances only $\tfrac{1}{2}U\Delta t$ (a constant friction force gives a constant acceleration), so the relative slip is $\tfrac{1}{2}U\Delta t$. The frictional heat generated there is $Q = F_{\text{fr}}\times\text{slip} = \frac{mU}{\Delta t}\cdot\frac{1}{2}U\Delta t = \tfrac{1}{2}mU^2 = 0.400\,\mathrm{J}$. The result does not depend on the friction profile: the heat is $U\int F_{\text{fr}}\,dt - \Delta K_{\text{ball}} = mU^2 - \tfrac{1}{2}mU^2 = \tfrac{1}{2}mU^2$, whatever the force does during the slip.

The motor's own work follows from the same bookkeeping. The belt's surface runs at $U$ throughout, and the motor must hold the belt at constant speed against the backward push of the ball (the ball is the only load modelled, belt friction and other losses are neglected), so $W_{\text{motor}} = U\cdot J_x = U\cdot mU = mU^2 = 0.800\,\mathrm{J}$. Of that, $\tfrac{1}{2}mU^2 = 0.400\,\mathrm{J}$ ends up as the ball's kinetic energy and $\tfrac{1}{2}mU^2 = 0.400\,\mathrm{J}$ is dissipated as heat at the contact. The ball's total kinetic energy at the end is therefore $0.400\,\mathrm{J}$, all of it horizontal, and the ball is at rest in the belt frame.

The complete budget closes: in = gravity $1.962\,\mathrm{J}$ + motor $0.800\,\mathrm{J}$ = $2.762\,\mathrm{J}$; out = destroyed in the vertical collisions $1.962\,\mathrm{J}$ + destroyed in the slipping grip $0.400\,\mathrm{J}$ + the ball's final kinetic energy $0.400\,\mathrm{J}$ = $2.762\,\mathrm{J}$. The total energy destroyed in the contacts is therefore $mgh + \tfrac{1}{2}mU^2 = 1.962 + 0.400 = 2.362\,\mathrm{J}$ — the horizontal grip destroys energy too, and the motor does twice the work that reaches the ball.

**Final answer.** (a) Ground frame: $\vec v = (2.00, +3.10)\,\mathrm{m/s}$; belt frame: $\vec v{}' = (0, +3.10)\,\mathrm{m/s}$. (b) The bouncing stops at the limit $T = 2.56\,\mathrm{s}$ after the release, and the ball has drifted $D = 5.12\,\mathrm{m}$ along the belt. (c) $|F_{\text{av}}| = 1.56\times 10^{3}\,\mathrm{N}$ during the first contact. (d) The vertical inelasticity destroys $mgh = 1.96\,\mathrm{J}$ and the slipping grip a further $\tfrac{1}{2}mU^2 = 0.400\,\mathrm{J}$, so $2.36\,\mathrm{J}$ is destroyed in the contacts in total; the motor does $mU^2 = 0.800\,\mathrm{J}$ of work on the belt, of which $0.400\,\mathrm{J}$ reaches the ball as kinetic energy.

**The trap.** Treating the ball as if it bounced straight up in the ground frame, so that it stayed where it landed: the belt grips it, so it leaves the first contact moving at $U$ and drifts $5.12\,\mathrm{m}$ while it bounces. The second trap is in the series itself: the *time* between bounces is proportional to $e^n$, but the *energy* lost in each bounce is proportional to $e^{2n}$, and both series have to be summed to their limit ($1 + 2e + 2e^2 + \cdots$ for the time, $1 + e^2 + e^4 + \cdots$ for the energy). A third trap is in (d): counting the motor's work as $\tfrac{1}{2}mU^2 = 0.400\,\mathrm{J}$. That is only the part that reaches the ball; the grip slips (the ball lands with $v_x = 0$ on a belt running at $U$), so the motor does $mU^2 = 0.800\,\mathrm{J}$ and the other $0.400\,\mathrm{J}$ is dissipated as frictional heat at the contact.

</details>

### 3. Oblique elastic impact of unequal masses: the outgoing geometry is not a right angle

`collisions/HQ-3` &middot; difficulty: hard

Concepts: normal/tangential decomposition of an oblique impact; tangential velocity component of each body is unchanged; one-dimensional elastic collision in the normal direction; kinetic-energy split between unequal masses

**Exam link.** Summer 2024 Q11 — an oblique impact between equal masses where the 90° rule misleads; here the masses are unequal, so the rule fails outright

Two smooth hard balls lie on a frictionless horizontal table. Ball A has mass $m_A = 0.200\,\mathrm{kg}$ and moves with speed $u = 10.0\,\mathrm{m/s}$; ball B has mass $m_B = 0.500\,\mathrm{kg}$ and is initially at rest. Ball A strikes B off-centre, and at the moment of contact the line joining the centres of the two balls (the normal) makes an angle $\alpha = 40.0^\circ$ with A's incoming velocity. The collision is perfectly elastic. The contact is smooth (frictionless), so the impulse during the contact is purely along the normal and the tangential velocity component of each ball is unchanged; there is no rotation and no spin.

**(a)** Find the normal and tangential components of each ball's velocity after the collision.

**(b)** Find the speed of each ball after the collision and the direction of each outgoing velocity. B leaves along the normal; give A's angle from the normal, and the angle between the two outgoing velocities.

**(c)** The initial kinetic energy is $10.0\,\mathrm{J}$. How is it shared between the two balls afterwards? Explain the result in terms of what happens separately to the tangential and to the normal component of the energy.

<details><summary>Worked solution</summary>

**Set-up.** Use axes with $\hat{n}$ along the line of centres at contact and $\hat{t}$ perpendicular to it, with A's incoming tangential velocity in the $+\hat{t}$ direction. A's incoming components are

$$u_n = u\cos\alpha = 10.0\cos 40.0^\circ = 7.660\,\mathrm{m/s},\qquad u_t = u\sin\alpha = 10.0\sin 40.0^\circ = 6.428\,\mathrm{m/s}.$$

**The tangential direction.** The impulse is along $\hat{n}$, so no tangential impulse acts on either ball and each keeps its own tangential velocity: $v_{At} = u_t = 6.428\,\mathrm{m/s}$ and $v_{Bt} = 0$ (B was at rest, so it stays at rest tangentially). All of the physics is in the normal direction.

**(a) The normal direction.** Along $\hat{n}$ the collision is nothing but a one-dimensional elastic collision between $m_A$ and $m_B$ with approach speed $u_n$. Momentum along the normal and the relative-velocity reversal give

$$m_A u_n = m_A v_{An} + m_B v_{Bn},\qquad u_n - 0 = -(v_{An} - v_{Bn}),$$

that is, $v_{Bn} - v_{An} = u_n$. Substituting $v_{Bn} = v_{An} + u_n$ into the momentum equation,

$$m_Au_n = (m_A + m_B)v_{An} + m_Bu_n \quad\Rightarrow\quad v_{An} = \frac{m_A - m_B}{m_A + m_B}\,u_n = \frac{0.200 - 0.500}{0.700}\times 7.660 = -3.283\,\mathrm{m/s},$$

and $v_{Bn} = v_{An} + u_n = 4.377\,\mathrm{m/s}$.

So the results are: A has normal component $-3.28\,\mathrm{m/s}$ (it rebounds along the normal) and tangential component $+6.43\,\mathrm{m/s}$; B has normal component $+4.38\,\mathrm{m/s}$ and tangential component $0$.

**(b) Speeds and directions.** $v_A = \sqrt{3.283^2 + 6.428^2} = 7.22\,\mathrm{m/s}$, directed $\tan^{-1}(6.428/(-3.283))$, that is $117.1^\circ$ from $+\hat{n}$ measured towards $+\hat{t}$. A's incoming direction was $40.0^\circ$ from $+\hat{n}$, so A has been deflected by $77.1^\circ$. B leaves at $v_B = 4.38\,\mathrm{m/s}$ along $+\hat{n}$, which is $40.0^\circ$ from A's incoming direction. The angle between the two outgoing velocities is therefore $117.1^\circ$, not $90^\circ$.

*Check:* the equal-mass answer $v_B = u\cos\alpha = 7.66\,\mathrm{m/s}$ would give a final normal momentum of $0.500\times 7.66 = 3.83\,\mathrm{kg\,m/s}$ against an initial $0.200\times 7.66 = 1.53\,\mathrm{kg\,m/s}$, so the right-angle rule cannot be right here.

**(c) The energy split.** $K_A = \tfrac{1}{2}(0.200)(7.218)^2 = 5.21\,\mathrm{J}$ and $K_B = \tfrac{1}{2}(0.500)(4.377)^2 = 4.79\,\mathrm{J}$, and $5.21 + 4.79 = 10.0\,\mathrm{J}$ as required. The lighter ball has $52.1\,\%$ of the energy.

Split the energy by direction. The tangential energy is $\tfrac{1}{2}m_Au_t^2 = 4.13\,\mathrm{J}$; the impulse is normal, so it is untouched, and A keeps all of it while B keeps none (it had none). The normal energy starts at $\tfrac{1}{2}m_Au_n^2 = 5.87\,\mathrm{J}$ and ends as $\tfrac{1}{2}m_Av_{An}^2 = 1.08\,\mathrm{J}$ in A and $\tfrac{1}{2}m_Bv_{Bn}^2 = 4.79\,\mathrm{J}$ in B. In the ground frame the *heavier* ball does take the larger share of the normal energy (B ends with 4.79 J of the 5.87 J that started in A, i.e. 81.6 %), but that is **not** the inverse-mass rule: the rule is a centre-of-mass-frame statement. Since the impulse is purely normal, the normal direction can be treated on its own; go to the frame that moves with the normal component of the centre of mass, $V_{\text{cm},n} = \frac{m_Au_n}{m_A+m_B} = 2.189\,\mathrm{m/s}$. There the two normal momenta are equal and opposite, $m_Av_{An}^* = -1.094\,\mathrm{kg\,m/s}$ and $m_Bv_{Bn}^* = +1.094\,\mathrm{kg\,m/s}$, so $K = p^2/(2m)$ makes the share of the CM energy *inversely* proportional to mass: $K_A^* = 2.99\,\mathrm{J}$ (71.4 %) against $K_B^* = 1.20\,\mathrm{J}$ (28.6 %) of the $4.19\,\mathrm{J}$ of CM-frame normal energy. The *lighter* ball takes the larger share there, as the rule demands. The ground-frame reversal is the cross term of the CM translation, $K = \tfrac{1}{2}m(V_{\text{cm},n} + v^*)^2 = \tfrac{1}{2}mV_{\text{cm},n}^2 + mV_{\text{cm},n}v^* + K^*$: the term $m_AV_{\text{cm},n}v_{An}^* = -2.40\,\mathrm{J}$ is taken from A and the term $m_BV_{\text{cm},n}v_{Bn}^* = +2.40\,\mathrm{J}$ is given to B.

Back in the ground frame, A's untouched tangential energy (4.13 J) is nearly as large as the 4.79 J of normal energy A hands over. The two effects very nearly cancel, and the final split is 52.1 % to the lighter ball against 47.9 % to the heavier one. The lighter ball's slight advantage is the tangential energy it never lost, not any advantage in speed: A actually ends *faster* than B ($7.22$ against $4.38\,\mathrm{m/s}$), but it is the lighter body, so speed alone buys it less energy.

**Final answer.** (a) A: normal $-3.28\,\mathrm{m/s}$, tangential $+6.43\,\mathrm{m/s}$; B: normal $+4.38\,\mathrm{m/s}$, tangential $0$. (b) $v_A = 7.22\,\mathrm{m/s}$ at $117.1^\circ$ from the normal (a deflection of $77.1^\circ$), $v_B = 4.38\,\mathrm{m/s}$ along the normal; the angle between the outgoing velocities is $117.1^\circ$. (c) $K_A = 5.21\,\mathrm{J}$ (52.1 %) and $K_B = 4.79\,\mathrm{J}$ (47.9 %).

**The trap.** Applying the equal-mass rules to unequal masses: the outgoing velocities are perpendicular and the speeds are $u\sin\alpha$ and $u\cos\alpha$ ($6.43$ and $7.66\,\mathrm{m/s}$). That is wrong — it does not even conserve the normal momentum here — because the 90° rule needs equal masses, and the tangential velocity of each ball is its own, not the other ball's. A third path is to call the ground-frame normal split an 'inverse-mass rule': the rule is a centre-of-mass-frame statement, and in that frame the *lighter* ball takes the larger share of the normal energy ($2.99\,\mathrm{J}$ of $4.19\,\mathrm{J}$, i.e. $71.4\,\%$). The ground-frame reversal (81.6 % to the heavier ball) is the cross term of the CM translation, not the rule.

</details>

### 4. A moving shell that ruptures: the energy split has to be done in the centre-of-mass frame

`collisions/HQ-4` &middot; difficulty: hard

Concepts: centre-of-mass frame for a two-body decay; equal and opposite momenta in the CM frame; kinetic energy in momentum form $K = p^2/(2m)$; Galilean transformation of the fragment velocities and of their energies

**Exam link.** Summer 2025 Q12 — the inverse-mass split of the released energy in a two-body reaction (here the parent is moving, so the split must be done in the centre-of-mass frame)

A pressurised steel canister of total mass $M = 1.00\,\mathrm{kg}$ slides along a frictionless horizontal track with velocity $V = 20.0\,\mathrm{m/s}$ along $+x$. It suddenly ruptures into two pieces of masses $m_1 = 0.250\,\mathrm{kg}$ and $m_2 = 0.750\,\mathrm{kg}$ and releases $Q = 100\,\mathrm{J}$ of stored internal energy, all of which becomes kinetic energy of the two fragments. The rupture is instantaneous, so no external impulse acts and the momentum of the canister-plus-fragments system is unchanged. Piece 1 is the lighter piece. The rupture is oriented so that the internal pressure pushes piece 1 in the $+x$ direction relative to the canister's centre of mass, and piece 2 the other way.

**(a)** Find the velocity of each fragment in the ground frame.

**(b)** Find the kinetic energy carried by each fragment in the ground frame and the fraction of the total kinetic energy each one carries. Compare your fractions with the 'the energy splits inversely with mass' rule.

**(c)** Do the two fragments move in opposite directions in the ground frame? Find the condition on $V$ for them to do so.

<details><summary>Worked solution</summary>

**Route.** The inverse-mass energy rule is a statement about the centre-of-mass frame. The parent is moving, so first go to the CM frame, use the rule there, then transform the velocities back.

**Step 1: the CM frame.** The system momentum is $P = MV = 20.0\,\mathrm{kg\,m/s}$, and with no external force the centre of mass moves uniformly at

$$v_{\text{CM}} = \frac{P}{M} = V = 20.0\,\mathrm{m/s}.$$

In that frame the parent is at rest before it ruptures, so momentum conservation forces the two fragments to carry equal and opposite momenta, $p_1^* = p_2^* = p$.

**Step 2: the energy split in the CM frame.** With $K = p^2/(2m)$ at equal momentum, the energy divides inversely with mass: $K_1^* : K_2^* = m_2 : m_1 = 3 : 1$. The parent's CM-frame kinetic energy was zero and all of $Q$ becomes fragment kinetic energy, so $K_1^* + K_2^* = Q$ and

$$K_1^* = \frac{m_2}{M}Q = 75.0\,\mathrm{J},\qquad K_2^* = \frac{m_1}{M}Q = 25.0\,\mathrm{J}.$$

The CM-frame speeds follow from $v^* = p/m$, or directly from $K^* = \tfrac{1}{2}m v^{*2}$:

$$v_1^* = \sqrt{\frac{2K_1^*}{m_1}} = \sqrt{\frac{2\times 75.0}{0.250}} = 24.49\,\mathrm{m/s},\qquad v_2^* = \sqrt{\frac{2K_2^*}{m_2}} = \sqrt{\frac{2\times 25.0}{0.750}} = 8.165\,\mathrm{m/s}.$$

They point in opposite directions (piece 1 forward, piece 2 backward). Check: $m_1v_1^* = 6.124$ and $m_2v_2^* = 6.124\,\mathrm{kg\,m/s}$, equal and opposite, as they must be.

**(a) Back to the ground frame.** Add the CM velocity:

$$v_1 = V + v_1^* = 20.0 + 24.49 = 44.49\,\mathrm{m/s},\qquad v_2 = V - v_2^* = 20.0 - 8.165 = 11.84\,\mathrm{m/s}.$$

Both fragments move forwards. The momentum check is $m_1v_1 + m_2v_2 = 0.250\times 44.49 + 0.750\times 11.84 = 11.12 + 8.88 = 20.0\,\mathrm{kg\,m/s} = MV$.

*Which root?* You do not need the CM frame to see the ambiguity. Momentum conservation and the energy budget alone give two equations for $v_1$ and $v_2$,

$$m_1v_1 + m_2v_2 = MV, \qquad \tfrac{1}{2}m_1v_1^2 + \tfrac{1}{2}m_2v_2^2 = \tfrac{1}{2}MV^2 + Q,$$

and eliminating $v_2$ turns the second into a quadratic in $v_1$:

$$(v_1 - V)^2 = \frac{2m_2Q}{m_1M} \quad\Rightarrow\quad v_1 = V \pm \sqrt{\frac{2m_2Q}{m_1M}} = 20.0 \pm 24.49\,\mathrm{m/s}.$$

The two roots are $v_1 = +44.49$ and $v_1 = -4.49\,\mathrm{m/s}$, with $v_2 = +11.84$ and $+28.16\,\mathrm{m/s}$ respectively. They are the two mirror-image ways the pieces can separate: light piece forward, or light piece backward. Only the first is consistent with the stated direction of the internal impulse, so $v_1 = +44.49\,\mathrm{m/s}$ is the physical root; the other would have the light piece recoiling backwards in the CM frame.

**(b) The ground-frame energy split.**

$$K_1 = \tfrac{1}{2}(0.250)(44.495)^2 = 247.5\,\mathrm{J},\qquad K_2 = \tfrac{1}{2}(0.750)(11.835)^2 = 52.5\,\mathrm{J}.$$

The total is $300.0\,\mathrm{J}$, which is the parent's original kinetic energy $\tfrac{1}{2}MV^2 = 200.0\,\mathrm{J}$ plus the released $Q = 100\,\mathrm{J}$, so the energy budget closes. The shares are $247.5/300.0 = 82.5\,\%$ and $17.5\,\%$, not the $75\,\% / 25\,\%$ that the inverse-mass rule would suggest.

The reason is the cross term in $K = \tfrac{1}{2}m(V \pm v^*)^2 = \tfrac{1}{2}mV^2 \pm mVv^* + K^*$: the CM translation's cross term adds $m_1Vv_1^* = 122.5\,\mathrm{J}$ to the light fragment and subtracts $m_2Vv_2^* = 122.5\,\mathrm{J}$ from the heavy one (the two are equal and opposite because $m_1v_1^* = m_2v_2^*$). The light fragment is carried forward by the CM motion *and* by its own forward recoil, so it gains energy the heavy fragment does not have.

**(c) Do they separate?** Piece 2 moves backwards only if its own recoil beats the CM velocity, i.e.

$$V < v_2^* = \sqrt{\frac{2m_1Q}{m_2M}} = \sqrt{\frac{2\times 0.250\times 100}{0.750\times 1.00}} = 8.165\,\mathrm{m/s}.$$

Here $V = 20.0\,\mathrm{m/s} > 8.165\,\mathrm{m/s}$, so both fragments move forwards and the light one outruns the heavy one. The condition for separation is $V < 8.17\,\mathrm{m/s}$; for $V > 8.17\,\mathrm{m/s}$ the parent is simply too fast for the fragments to separate in the ground frame, even though they fly apart in the CM frame.

**Final answer.** (a) $v_1 = +44.5\,\mathrm{m/s}$ and $v_2 = +11.8\,\mathrm{m/s}$, both along $+x$. (b) $K_1 = 247.5\,\mathrm{J}$ (82.5 %) and $K_2 = 52.5\,\mathrm{J}$ (17.5 %) of the total $300.0\,\mathrm{J}$, against the $75\,\%/25\,\%$ that the inverse-mass rule would give. (c) No: both fragments move forwards. They separate in the ground frame only if $V < \sqrt{2m_1Q/(m_2M)} = 8.17\,\mathrm{m/s}$.

**The trap.** The rule 'the kinetic energy splits inversely with mass' ($75\,\%/25\,\%$) is a centre-of-mass-frame statement and holds only when the parent is at rest. With a moving parent the fragments have *unequal* momenta in the ground frame ($11.1$ against $8.88\,\mathrm{kg\,m/s}$) and the cross term of the CM motion hands $122.5\,\mathrm{J}$ from the heavy fragment to the light one, so the ground-frame split is $82.5\,\%/17.5\,\%$. The second trap is assuming the fragments always fly apart in opposite directions — they only do so if the parent's speed is below $8.17\,\mathrm{m/s}$. A third path is to solve momentum and energy together, get the quadratic $(v_1-V)^2 = 2m_2Q/(m_1M)$, and take either root without checking which one matches the direction of the internal impulse.

</details>

---

## Rotation, Torque and Angular Momentum

`rotation` &mdash; 5 questions

### 1. A cylinder rolling on a cart that is free to move

`rotation/HQ-1` &middot; difficulty: hard

Concepts: rolling without slipping on a moving support; coupled Newton equations for two bodies; static friction as a constraint force; work done by a static friction force; moment of inertia of a solid cylinder

**Exam link.** Training set (December 2024) Q11 - a cylinder rolling down an incline while pulling a hanging mass: the rolling constraint and the energy bookkeeping that depends on it

A uniform solid cylinder of mass $M = 2.00\ \mathrm{kg}$ and radius $R = 0.250\ \mathrm{m}$ stands on the horizontal top of a cart of mass $m = 4.00\ \mathrm{kg}$ that runs on frictionless rollers. The coefficient of static friction between the cylinder and the cart is $\mu_s = 0.30$. A horizontal force $F = 12.0\ \mathrm{N}$ is applied to the cylinder along its axis, so the line of action of the force passes through the cylinder's centre. Take $+x$ along the force; the cylinder rolls without slipping on the moving cart. Use $g = 9.81\ \mathrm{m/s^2}$.

(a) Find the acceleration of the cart, the acceleration of the cylinder's centre of mass, the friction force on the cylinder, and the cylinder's angular acceleration (state the sense).

(b) The friction force is static. Explain in which of the two bodies it does work, how much work it does, and verify the energy balance of the whole system $2.00\ \mathrm{s}$ after the start.

(c) Find the smallest value of $\mu_s$ for which the cylinder keeps rolling without slipping on the cart.

<details><summary>Worked solution</summary>

**Route.** Two coupled Newton equations plus the rolling constraint on a *moving* surface, then a work-energy check.

The cylinder's contact point has the same velocity as the cart's top surface. With $\alpha$ the magnitude of the cylinder's clockwise angular acceleration,

$$v_{\rm contact} = v_{\rm cm} - \alpha R = v_{\rm cart} \quad\Rightarrow\quad a_{\rm cm} - \alpha R = a_{\rm cart}.$$

The applied force passes through the axis and produces no torque about the cylinder's own centre, so only friction does:

$$I\alpha = |f|R, \qquad I = \tfrac{1}{2}MR^2 = 0.0625\ \mathrm{kg\,m^2}.$$

Newton for the two bodies, with $f$ the friction on the cylinder measured along $+x$:

$$Ma_{\rm cm} = F + f, \qquad m a_{\rm cart} = -f.$$

Substituting $a_{\rm cm} = a_{\rm cart} + \alpha R = a_{\rm cart}\left(1 + mR^2/I\right)$ gives

$$a_{\rm cart} = \frac{F}{M + m + MmR^2/I} = \frac{F}{3m+M} = \frac{12.0}{14.0} = 0.857\ \mathrm{m/s^2},$$

and then $a_{\rm cm} = \frac{2m+M}{M}a_{\rm cart} = 4.286\ \mathrm{m/s^2}$, $f = -m a_{\rm cart} = -3.429\ \mathrm{N}$ (backwards) and $\alpha = |f|R/I = 13.71\ \mathrm{rad/s^2}$, clockwise.

(b) A static friction force does no work only when its contact point is at rest in the ground frame. Here the contact point travels with the cart, so the friction on the cylinder does $W_{f,\rm cyl} = f\,\Delta x_{\rm cart} = -3.429 \times 1.714 = -5.878\ \mathrm{J}$, while the reaction on the cart does $+5.878\ \mathrm{J}$. The two cancel, so the system's kinetic-energy gain equals the work of $F$ alone. After $2.00\ \mathrm{s}$ the speeds are $v_{\rm cm} = 8.571\ \mathrm{m/s}$, $v_{\rm cart} = 1.714\ \mathrm{m/s}$ and $\omega = 27.43\ \mathrm{rad/s}$, and

$$K = \tfrac{1}{2}Mv_{\rm cm}^2 + \tfrac{1}{2}I\omega^2 + \tfrac{1}{2}mv_{\rm cart}^2 = 96.98 + 5.88 = 102.86\ \mathrm{J} = F\,\Delta x_{\rm cm} = 12.0 \times 8.571\ \mathrm{J}.$$

(c) $\mu_{s,\min} = |f|/(Mg) = 3.429/19.62 = 0.175 < 0.30$, so the cylinder keeps rolling. Consistency check: for a support fixed to the ground ($m \to \infty$) this gives $a_{\rm cm} \to 2F/3M = 4.00\ \mathrm{m/s^2}$, the standard result for a pulled cylinder.

**Final answer.** $a_{\rm cart} = 0.857\ \mathrm{m/s^2}$ and $a_{\rm cm} = 4.286\ \mathrm{m/s^2}$, both forwards; friction on the cylinder $f = 3.43\ \mathrm{N}$ backwards; $\alpha = 13.71\ \mathrm{rad/s^2}$ clockwise; the friction does $-5.88\ \mathrm{J}$ on the cylinder and $+5.88\ \mathrm{J}$ on the cart, and $\mu_{s,\min} = 0.175$.

**The trap.** Pretending the cart is fixed in the ground frame gives $a_{\rm cm} = 2F/3M = 4.00\ \mathrm{m/s^2}$ and $\alpha = a_{\rm cm}/R = 16.0\ \mathrm{rad/s^2}$, with a friction of $4.00\ \mathrm{N}$; the support moves, so both the rolling constraint and the friction impulse are different. The other trap is the slogan that static friction does no work - it does $-5.88\ \mathrm{J}$ on the cylinder here, because the contact point is carried along by the cart.

</details>

### 2. The force on the pivot of a swinging rod

`rotation/HQ-2` &middot; difficulty: hard

Concepts: moment of inertia of a rod about its end; energy method for a body on a fixed pivot; Newton's second law for the centre of mass; centripetal versus tangential acceleration; reaction force at a bearing

**Exam link.** August 2017 Q9-Q11 - a stick swinging on a pivot: the bearing force (Q9), the torque balance (Q10) and the alpha-versus-angle graph (Q11)

A uniform rod of mass $M = 4.00\ \mathrm{kg}$ and length $L = 1.20\ \mathrm{m}$ is pivoted at one end in a frictionless bearing. It is released from rest when horizontal, so its centre of mass is then at the same height as the pivot. Take $+x$ from the pivot towards the centre of mass at release (so the centre of mass swings towards $-x$ as the rod descends) and $+y$ upwards, and let $\varphi$ be the angle the rod has turned downwards from horizontal, so $\varphi = 0$ at release and $\varphi = 90^\circ$ when the rod hangs straight down. Use $g = 9.81\ \mathrm{m/s^2}$.

(a) Find the angular speed of the rod and the speed of its centre of mass when it reaches the bottom.

(b) Find the force $R$ that the pivot exerts on the rod: its magnitude and direction (a) at the moment of release, (b) when the rod has turned through $45^\circ$, and (c) at the bottom. Give the general expression for $R(\varphi)$.

<details><summary>Worked solution</summary>

**Route.** Energy for the speeds, then Newton's second law for the centre of mass, which is where the bearing force enters.

The pivot is fixed, so its force does no work and $I_O = ML^2/3 = 1.920\ \mathrm{kg\,m^2}$ about the pivot. The centre of mass is at $d = L/2$ from the axis and drops $d\sin\varphi$, so

$$\tfrac{1}{2}I_O\omega^2 = Mg\,d\sin\varphi \quad\Rightarrow\quad \omega^2(\varphi) = \frac{3g\sin\varphi}{L}, \qquad \alpha = \frac{3g\cos\varphi}{2L}.$$

At the bottom, $\omega = \sqrt{3g/L} = 4.952\ \mathrm{rad/s}$ and $v_{\rm cm} = \omega L/2 = 2.971\ \mathrm{m/s}$ (the free end moves twice as fast, at $5.943\ \mathrm{m/s}$).

For the centre of mass, write $\mathbf{u}_r = (\cos\varphi,-\sin\varphi)$ along the rod and $\mathbf{u}_t = (-\sin\varphi,-\cos\varphi)$ along the motion. Then

$$\mathbf{a}_{\rm cm} = -\omega^2 d\,\mathbf{u}_r + \alpha d\,\mathbf{u}_t, \qquad \mathbf{R} + (0,-Mg) = M\mathbf{a}_{\rm cm},$$

which gives, component by component,

$$R_x = -\frac{9Mg}{8}\sin 2\varphi, \qquad R_y = \frac{Mg}{4}\left(10 - 9\cos^2\varphi\right), \qquad |R| = \frac{Mg}{4}\sqrt{100 - 99\cos^2\varphi}.$$

Numerically: at release ($\varphi = 0$) $\omega = 0$ and $\alpha = 3g/2L = 12.26\ \mathrm{rad/s^2}$, so $a_{\rm cm} = (0,-7.358)\ \mathrm{m/s^2}$ and $\mathbf{R} = (0, +9.81\ \mathrm{N})$: purely vertical, magnitude $Mg/4$. At $\varphi = 45^\circ$, $R_x = -44.15\ \mathrm{N}$ and $R_y = +53.96\ \mathrm{N}$, so $|R| = 69.71\ \mathrm{N}$, tilted $39.3^\circ$ from the vertical and leaning towards $-x$, i.e. in the same horizontal direction as the centre of mass's travel (the pivot pushes the centre of mass towards the pivot side). At the bottom ($\varphi = 90^\circ$) $\alpha = 0$ and the only acceleration is the centripetal one, $a_{\rm cm} = \omega^2 d = 3g/2 = 14.72\ \mathrm{m/s^2}$ upwards, so $\mathbf{R} = (0, +98.10\ \mathrm{N}) = (5/2)Mg$ straight up.

**Final answer.** $\omega_{\rm bottom} = 4.952\ \mathrm{rad/s}$ and $v_{\rm cm} = 2.971\ \mathrm{m/s}$; the pivot force is $9.81\ \mathrm{N}$ straight up at release, $69.71\ \mathrm{N}$ at $45^\circ$ ($44.15\ \mathrm{N}$ in $-x$ and $53.96\ \mathrm{N}$ up), and $98.10\ \mathrm{N}$ straight up at the bottom; in general $|R(\varphi)| = \frac{Mg}{4}\sqrt{100-99\cos^2\varphi}$ with $R_x = -\frac{9Mg}{8}\sin 2\varphi$ and $R_y = \frac{Mg}{4}(10-9\cos^2\varphi)$.

**The trap.** Writing the bearing force as $Mg + M a_{\rm cm}$ with a single (tangential) acceleration, or assuming the reaction is vertical. The centre of mass also has a centripetal acceleration $\omega^2 L/2$ towards the pivot, which is why the reaction at the bottom is $(5/2)Mg = 98.1\ \mathrm{N}$ and not $Mg$ or $2Mg$, and why a horizontal component appears in between - the missing centripetal term is exactly the trap of the August 2017 paper.

</details>

### 3. A bullet in a rolling cylinder: two phases

`rotation/HQ-3` &middot; difficulty: hard

Concepts: inelastic collision with a spinning body; linear and angular momentum during an impact; rolling constraint and slip; angular momentum about the contact point; work done by kinetic friction

**Exam link.** May 2017 Q10-Q11 - a bullet embedding in a freely rotating cylinder: angular-momentum bookkeeping in an inelastic impact

A uniform solid cylinder of mass $M = 2.00\ \mathrm{kg}$ and radius $R = 0.150\ \mathrm{m}$ rolls without slipping to the right with speed $v_0 = 6.00\ \mathrm{m/s}$ on a rough horizontal surface (kinetic friction coefficient $\mu_k = 0.40$ is available). A bullet of mass $m = 0.0200\ \mathrm{kg}$ travelling horizontally at $u = 400\ \mathrm{m/s}$ **to the left** strikes the cylinder along a horizontal line through the cylinder's centre and embeds in it. The impact is so fast that the friction impulse from the ground during the collision is negligible.

(a) Find the translational speed and the angular speed of the cylinder immediately after the impact, and say whether the cylinder is still rolling without slipping.

(b) Describe the motion that follows and find the translational speed and the angular speed at the instant rolling without slipping is restored, together with the kinetic energy dissipated by friction during this phase.

(c) Compare the total kinetic energy before the impact with the kinetic energy after the slipping has ended, and account for the difference.

<details><summary>Worked solution</summary>

**Route.** Phase 1 (impact): momentum bookkeeping, energy is *not* conserved. Phase 2 (sliding): angular momentum about the contact point is conserved.

*Phase 1.* Linear momentum along $x$ (the friction impulse during the impact is neglected):

$$Mv_0 - m\,u = (M+m)v_1 \quad\Rightarrow\quad v_1 = \frac{12.0 - 8.0}{2.02} = 1.980\ \mathrm{m/s}.$$

Angular momentum about the cylinder's centre: the bullet's line of motion passes through the centre, so it carries no angular momentum about it, and the friction impulse is neglected, so the spin is unchanged:

$$I\omega_1 = I\omega_0 \quad\Rightarrow\quad \omega_1 = \omega_0 = v_0/R = 40.0\ \mathrm{rad/s} \ \text{(clockwise)}.$$

The rolling condition is therefore broken: the contact point slips backwards at $v_1 - \omega_1 R = 1.980 - 6.000 = -4.020\ \mathrm{m/s}$. Kinetic energy falls from $\tfrac{1}{2}Mv_0^2 + \tfrac{1}{2}m\,u^2 = 1636.0\ \mathrm{J}$ to $\tfrac{1}{2}(M+m)v_1^2 + \tfrac{1}{2}I\omega_1^2 = 21.96\ \mathrm{J}$; the impact is perfectly inelastic.

*Phase 2.* Friction now acts forwards, on the cylinder, opposing the slip: it speeds up the translation and brakes the spin. Take the contact point $P$ as origin. The normal force and the friction act at $P$, and gravity's line of action passes through $P$, so the external torque about $P$ is zero and $L_P$ is conserved:

$$I\omega_1 + (M+m)Rv_1 = I\omega_f + (M+m)Rv_f, \qquad v_f = R\omega_f .$$

Hence $\omega_f = [I\omega_1 + (M+m)Rv_1]/[I + (M+m)R^2] = [0.900 + 0.600]/0.06795 = 22.075\ \mathrm{rad/s}$ and $v_f = R\omega_f = 3.311\ \mathrm{m/s}$; in closed form $v_f = (3Mv_0 - 2m\,u)/(3M + 2m) = 20.0/6.04 = 3.311\ \mathrm{m/s}$. The slip ends after $0.339\ \mathrm{s}$, and that time follows from the friction alone: while the contact point slips, the kinetic friction is $f = \mu_k(M+m)g = 7.93\ \mathrm{N}$, so the translation accelerates at $f/(M+m) = 3.92\ \mathrm{m/s^2}$ and the spin brakes at $fR/I = 52.8\ \mathrm{rad/s^2}$; the contact point's slip therefore closes at $f/(M+m) + fR^2/I = 11.85\ \mathrm{m/s^2}$, so the initial $4.020\ \mathrm{m/s}$ of slip is gone after $4.020/11.85 = 0.339\ \mathrm{s}$, leaving $v_f = 3.311\ \mathrm{m/s}$ and $\omega_f = 22.075\ \mathrm{rad/s}$.

The energy at the end is $\tfrac{1}{2}(M+m)v_f^2 + \tfrac{1}{2}I\omega_f^2 = 16.56\ \mathrm{J}$, so the sliding phase dissipates $21.96 - 16.56 = 5.40\ \mathrm{J}$: friction brakes the spin faster than it accelerates the translation, so the cylinder speeds up while its total kinetic energy falls. Overall $1636.0\ \mathrm{J} \to 16.56\ \mathrm{J}$.

**Final answer.** After the impact $v_1 = 1.980\ \mathrm{m/s}$ and $\omega_1 = 40.0\ \mathrm{rad/s}$ (clockwise), with the contact point slipping backwards at $4.02\ \mathrm{m/s}$; rolling is restored at $v_f = 3.311\ \mathrm{m/s}$ and $\omega_f = 22.08\ \mathrm{rad/s}$ (clockwise), with $5.40\ \mathrm{J}$ dissipated by friction and $16.56\ \mathrm{J}$ of kinetic energy left out of the initial $1636\ \mathrm{J}$.

**The trap.** Conserving kinetic energy through the bullet impact (it is perfectly inelastic: $1636\ \mathrm{J} \to 22\ \mathrm{J}$), or keeping the rolling condition after the impact ($v_1 = \omega_1 R$ is false: the impact leaves a $4.02\ \mathrm{m/s}$ slip), or conserving energy during the sliding phase (friction does negative work there, because it brakes the spin faster than it accelerates the translation).

</details>

### 4. A gyroscope whose spin dies away

`rotation/HQ-4` &middot; difficulty: hard

Concepts: gyroscope precession; angular momentum and external torque; spin decay from pivot friction; validity conditions of the fast-top approximation; nutation

A flywheel is pivoted at one end of its axle: a uniform disc of mass $M = 2.00\ \mathrm{kg}$ and radius $R = 0.200\ \mathrm{m}$ whose centre lies a distance $a = 0.300\ \mathrm{m}$ from the pivot along the axle. The axle is horizontal and the disc is spun up to $\omega_0 = 120\ \mathrm{rad/s}$ about the axle, then released. The pivot's bearing exerts a constant resisting torque $\tau_f = 0.060\ \mathrm{N\,m}$ on the spin. Use $g = 9.81\ \mathrm{m/s^2}$ and the course precession formula

$$\Omega = \frac{F_g\,r}{I\,\omega},$$

which assumes a steady, slow precession with the spin axis horizontal (so $\tau \perp L$ and the spin rate is much larger than the precession rate).

(a) Find the initial precession rate $\Omega_0$ and the time for one precession revolution.

(b) Find the spin rate and the precession rate $20.0\ \mathrm{s}$, $40.0\ \mathrm{s}$ and $60.0\ \mathrm{s}$ after the release.

(c) Find the time at which the fast-top assumption first breaks down (take the breakdown point as $\Omega = \omega$) and the spin rate at that moment. Also give the time at which the ratio $\Omega/\omega$ first reaches $0.1$.

(d) Describe what the gyroscope does after that point, and explain why the precession formula cannot be stretched to cover it.

<details><summary>Worked solution</summary>

**Route.** The precession formula plus the spin's own equation of motion; the hard part is noticing that the formula's validity condition is a moving target.

The disc has $I = \tfrac{1}{2}MR^2 = 0.0400\ \mathrm{kg\,m^2}$ about the axle, so $L_0 = I\omega_0 = 4.800\ \mathrm{kg\,m^2/s}$. The weight $F_g = Mg = 19.62\ \mathrm{N}$ acts at the centre, a distance $a = 0.300\ \mathrm{m}$ from the pivot, and the torque $\tau_g = Mga = 5.886\ \mathrm{N\,m}$ is horizontal and perpendicular to the spin axis, so it turns $\mathbf{L}$ rather than changing its size.

(a) $\Omega_0 = \tau_g/L_0 = 5.886/4.800 = 1.226\ \mathrm{rad/s}$, so one precession revolution takes $T = 2\pi/\Omega_0 = 5.124\ \mathrm{s}$. The validity condition is well satisfied at the start: $\Omega_0/\omega_0 = 0.0102$. This is the rate of an idealised steady precession. The disc is released with the axle horizontal and with no initial precession or nutation velocity, so it does not precess smoothly: its axis dips below the horizontal and the precession rate oscillates instead of sitting at $\Omega_0$, which is why the idealisation has to be tested in (c) and (d).

(b) The bearing torque opposes the spin and has no other effect on it:

$$I\frac{d\omega}{dt} = -\tau_f \quad\Rightarrow\quad \omega(t) = \omega_0 - \frac{\tau_f}{I}t = 120 - 1.50\,t \ \mathrm{rad/s},$$

so the spin reaches zero at $t = 80.0\ \mathrm{s}$. Substituting into $\Omega(t) = \tau_g/[I\omega(t)]$:

$$t = 20.0\ \mathrm{s}:\ \omega = 90.0\ \mathrm{rad/s},\ \Omega = 1.635\ \mathrm{rad/s}; \qquad t = 40.0\ \mathrm{s}:\ \omega = 60.0,\ \Omega = 2.453; \qquad t = 60.0\ \mathrm{s}:\ \omega = 30.0,\ \Omega = 4.905\ \mathrm{rad/s}.$$

The precession speeds up as the spin dies, exactly as $\Omega \propto 1/\omega$ demands.

(c) Setting $\Omega = \omega$ gives $\omega_{\rm crit} = \sqrt{\tau_g/I} = \sqrt{147.15} = 12.13\ \mathrm{rad/s}$, reached at $t = (120 - 12.13)/1.50 = 71.9\ \mathrm{s}$. The milder criterion $\Omega = \omega/10$ is met already at $\omega = 38.36\ \mathrm{rad/s}$, $t = 54.4\ \mathrm{s}$.

(d) After that the axis can no longer be treated as horizontal and the precession can no longer be treated as slow: the gyroscope sags, nutates and falls. The formula says so itself: $\Omega = \tau_g/[I\omega]$ grows as $1/\omega$ and is undefined at $t = 80.0\ \mathrm{s}$, when the spin reaches zero, so it cannot describe the motion that far. The energy bookkeeping says the same thing: the bearing friction works at the rate $\tau_f\omega$, so over the whole spin-down it removes

$$\int_0^{80}\tau_f\left(\omega_0 - \frac{\tau_f}{I}t\right)dt = \tau_f\left[\omega_0 t - \frac{\tau_f}{2I}t^2\right]_0^{80} = 288\ \mathrm{J},$$

which is exactly the whole of the initial spin energy $\tfrac{1}{2}I\omega_0^2 = 288\ \mathrm{J}$: by the time the spin dies the gyroscopic support has been paid for in full, and what is left is the disc still on its pivot, which gravity swings down about it like a physical pendulum. The formula $\Omega = \tau/L$ came from $\mathbf{L}$ being almost parallel to the axle and $\boldsymbol{\tau}$ perpendicular to it; once $\Omega$ is comparable to $\omega$, the angular momentum is no longer almost parallel to the axle and the relation no longer describes the motion.

**Final answer.** $\Omega_0 = 1.226\ \mathrm{rad/s}$ with a precession period of $5.124\ \mathrm{s}$; $\omega(t) = 120 - 1.50\,t\ \mathrm{rad/s}$ and $\Omega(t) = 5.886/[0.0400\,\omega(t)]$, giving $\Omega = 1.635$, $2.453$ and $4.905\ \mathrm{rad/s}$ at $t = 20.0$, $40.0$ and $60.0\ \mathrm{s}$; the fast-top condition fails at $t = 71.9\ \mathrm{s}$ with $\omega = 12.13\ \mathrm{rad/s}$ (and $\Omega/\omega = 0.1$ already at $t = 54.4\ \mathrm{s}$), after which the gyroscope sags, nutates and falls; by the time the spin itself dies at $t = 80.0\ \mathrm{s}$ the bearing has dissipated the whole $288\ \mathrm{J}$ of spin energy, and the precession formula $\Omega = \tau_g/[I\omega]$ diverges as $\omega \to 0$.

**The trap.** Treating $\Omega = \tau/L$ as a constant rate and forgetting that the bearing friction keeps eating the spin: the precession rate grows from $1.23$ to $4.91\ \mathrm{rad/s}$ within a minute, and the formula's own condition $\omega \gg \Omega$ is violated after about $72\ \mathrm{s}$. Taking the lever arm of the weight to be the radius $R$ instead of the pivot-to-centre distance $a$ gives $\Omega = 0.818\ \mathrm{rad/s}$, $33\%$ too small.

</details>

### 5. The yo-yo and the spool: the same body, two geometries

`rotation/HQ-5` &middot; difficulty: hard

Concepts: rolling and unwinding constraints; moment of inertia about the symmetry axis; tension and torque about the centre of mass; work done by a tension applied to a moving contact point; static friction on a driven spool

A spool has mass $M = 0.500\ \mathrm{kg}$, outer radius $R = 0.050\ \mathrm{m}$ and hub radius $r = 0.020\ \mathrm{m}$; its moment of inertia about its symmetry axis is $I = 6.25\times 10^{-4}\ \mathrm{kg\,m^2}$, the same as that of a uniform solid cylinder of radius $R$. A light, inextensible string is wound around the hub. Use $g = 9.81\ \mathrm{m/s^2}$.

(a) *Hanging from the ceiling.* The string is fixed to the ceiling and does not slip on the hub, so the spool unwinds as it falls. Find the acceleration with which the spool descends and the string tension, and show that the tension does no work. After the spool has fallen $0.500\ \mathrm{m}$, find its translational speed, its spin rate, and how the kinetic energy is divided between translation and rotation.

(b) *On a table.* The spool now lies on a rough horizontal table, the string leaves the hub tangentially at the bottom of the hub and is pulled horizontally with a constant force $F = 2.00\ \mathrm{N}$. Assuming the spool rolls without slipping on the table, find the acceleration of the centre, the friction force on the spool and the angular acceleration, and state the minimum coefficient of static friction needed.

<details><summary>Worked solution</summary>

**Route.** Newton plus torque for the centre of mass, with the constraint that the string does not slip on the hub; the same constraint with a different geometry in part (b).

*(a) Ceiling.* The string's contact point on the hub is instantaneously at rest, so $v_{\rm cm} = r\omega$. Translation and rotation about the centre of mass:

$$Mg - T = Ma, \qquad Tr = I\alpha = I\frac{a}{r} \quad\Rightarrow\quad T = \frac{Ia}{r^2}.$$

Hence $a = g/(1 + I/(Mr^2)) = g/(1+3.125) = 8g/33 = 2.378\ \mathrm{m/s^2}$ and $T = M(g-a) = 25Mg/33 = 3.716\ \mathrm{N}$, well below $Mg = 4.905\ \mathrm{N}$. The tension does no work because its point of application (the string on the hub) is instantaneously at rest. After a fall of $h = 0.500\ \mathrm{m}$:

$$v = \sqrt{2ah} = 1.542\ \mathrm{m/s}, \qquad \omega = \frac{v}{r} = 77.11\ \mathrm{rad/s}, \qquad K_{\rm trans} = \tfrac{1}{2}Mv^2 = 0.595\ \mathrm{J}, \qquad K_{\rm rot} = \tfrac{1}{2}I\omega^2 = 1.858\ \mathrm{J},$$

with $K_{\rm rot}/K_{\rm trans} = I/(Mr^2) = 3.125$ and $K_{\rm total} = 2.4525\ \mathrm{J} = Mgh$, as it must be. The result is independent of $R$: only the hub radius enters.

*(b) Table.* Take $+x$ along the pull, $z$ out of the page (counter-clockwise positive). The tension $F$ acts at the bottom of the hub (moment arm $r$, torque $+rF$), the friction $f$ acts at the bottom of the outer rim (moment arm $R$, torque $+Rf$), and the rolling condition is $v_{\rm cm} = R\omega$ with $\omega$ clockwise, so $a = -R\alpha$:

$$Ma = F + f, \qquad I\alpha = rF + Rf, \qquad a = -R\alpha .$$

Solving,

$$a = \frac{FR(R-r)}{I + MR^2} = \frac{2F(R-r)}{3MR} = 1.600\ \mathrm{m/s^2}, \qquad f = -\frac{F(I + MRr)}{I + MR^2} = -\frac{F(R+2r)}{3R} = -1.200\ \mathrm{N},$$

and $\alpha = -32.0\ \mathrm{rad/s^2}$, i.e. $32.0\ \mathrm{rad/s^2}$ clockwise. The check $Ma = 0.800\ \mathrm{N} = F + f$ closes. The energy route agrees: the string's contact point moves at $(R-r)\omega$, so $W_F = F(R-r)\,\Delta\theta = \tfrac{1}{2}(MR^2 + I)\omega^2$. The spool is therefore dragged *towards* the pull while the friction on it points *backwards*; $\mu_{s,\min} = |f|/(Mg) = 1.200/4.905 = 0.245$.

**Final answer.** (a) $a = \frac{8g}{33} = 2.378\ \mathrm{m/s^2}$ downwards and $T = \frac{25Mg}{33} = 3.716\ \mathrm{N}$; after $0.500\ \mathrm{m}$, $v = 1.542\ \mathrm{m/s}$, $\omega = 77.11\ \mathrm{rad/s}$, $K_{\rm trans} = 0.595\ \mathrm{J}$, $K_{\rm rot} = 1.858\ \mathrm{J}$. (b) $a = 1.600\ \mathrm{m/s^2}$ in the pull direction, $f = 1.20\ \mathrm{N}$ backwards, $\alpha = 32.0\ \mathrm{rad/s^2}$ clockwise, and $\mu_{s,\min} = 0.245$.

**The trap.** In (a) treating the spool as falling freely or the tension as $Mg$: the tension is $24\%$ below $Mg$ and the acceleration is $4.1$ times smaller than $g$, because the string's contact point is at rest and all the work goes into rotation. In (b) assuming that friction must push the spool forward: the string pulls *below* the axis, so the spool accelerates towards the pull while the friction on it points backwards.

</details>

---

## Harmonic Motion and Oscillations

`harmonic-motion` &mdash; 5 questions

### 1. A driven oscillator: the resonance peak is not at the natural frequency

`harmonic-motion/HQ-1` &middot; difficulty: hard

Concepts: steady-state amplitude of a driven damped oscillator; the three different 'natural' frequencies: omega_0, omega_d and omega_r; phase lag of the displacement behind the driving force; mean absorbed power and the half-power bandwidth

A laboratory oscillator consists of a block of mass $m = 0.500\ \mathrm{kg}$ on a horizontal frictionless table, attached to a spring of constant $k = 20.0\ \mathrm{N/m}$. A viscous damper acts in parallel with the spring: its force on the block is $F_d = -b\dot x$ with $b = 2.00\ \mathrm{kg/s}$. The block is driven by a force $F(t) = F_0\sin(\omega t)$ with $F_0 = 1.00\ \mathrm{N}$, and $\omega$ is adjustable. Take the spring and the damper to be linear at all speeds, and read the **steady-state** amplitude (i.e. after the transient has died away, which the course workflow calls "skip the transient").

**(a)** Find the driving frequency at which the steady-state displacement amplitude is largest, and the amplitude at that frequency.

**(b)** Find the driving frequency at which the displacement lags the driving force by exactly $90^\circ$, and the amplitude there. Then find the phase lag of the displacement at the frequency found in (a).

**(c)** The mean power absorbed by the oscillator is $\langle P\rangle = \tfrac{1}{2}b\omega^2 A^2$. At what driving frequency is it largest, and what is its maximum value?

**(d)** Find the two driving frequencies at which the amplitude is exactly $1/\sqrt{2}$ of its maximum value. Do the algebra: do **not** assume the two half-power frequencies are symmetric about $\omega_0$.

<details><summary>Worked solution</summary>

**Route.** Work with the steady-state solution $x(t) = A\sin(\omega t - \phi)$ of $m\ddot x + b\dot x + kx = F_0\sin(\omega t)$, i.e.

$$A(\omega) = \frac{F_0}{\sqrt{m^2(\omega^2-\omega_0^2)^2 + b^2\omega^2}},\qquad \tan\phi = \frac{b\omega}{m(\omega_0^2-\omega^2)},$$

with $\omega_0 = \sqrt{k/m} = \sqrt{40} = 6.3246\ \mathrm{rad/s}$, $\alpha = b/(2m) = 2.00\ \mathrm{s^{-1}}$, $\omega_d = \sqrt{\omega_0^2-\alpha^2} = 6.0000\ \mathrm{rad/s}$, and $Q = m\omega_0/b = 1.581$. Here $\phi = \operatorname{atan2}\!\left(b\omega,\,m(\omega_0^2-\omega^2)\right)$ is the **phase lag of the displacement behind the drive**; for $\omega>0$ it lies in $0<\phi<180^\circ$ (for $\omega>\omega_0$ the displacement lags by more than $90^\circ$).

**(a)** Maximising $A$ means minimising $D^2 \equiv m^2(\omega^2-\omega_0^2)^2 + b^2\omega^2$. Then $dD^2/d\omega = 2\omega\left[2m^2(\omega^2-\omega_0^2)+b^2\right] = 0$, so the non-trivial root is

$$\omega_r = \sqrt{\omega_0^2 - \frac{b^2}{2m^2}} = \sqrt{40-8} = \sqrt{32} = 5.6569\ \mathrm{rad/s}.$$

The peak exists because $b^2 = 4.00 < 2mk = 20.0$. Substituting back, $D^2(\omega_r) = b^2\omega_d^2 = 4\times36 = 144$, so

$$A_{\max} = \frac{F_0}{b\omega_d} = \frac{1.00}{2.00\times6.0000} = 0.08333\ \mathrm{m}.$$

**(b)** The lag is exactly $90^\circ$ when the denominator of $\tan\phi$ vanishes, $\omega = \omega_0 = 6.3246\ \mathrm{rad/s}$; there $A = F_0/(b\omega_0) = 0.07906\ \mathrm{m}$, which is 5.1 % below the peak. At the peak frequency $\omega_r$, $\tan\phi = b\omega_r/\left[m(\omega_0^2-\omega_r^2)\right] = 11.3137/4.000 = 2.8284$, so $\phi = 70.53^\circ$.

**(c)** With $u = \omega^2$, $\langle P\rangle = \tfrac12 b\omega^2A^2 = \tfrac12 b F_0^2 u/\left[m^2(u-\omega_0^2)^2 + b^2u\right]$. Setting $\mathrm{d}\langle P\rangle/\mathrm{d}u = 0$ gives $m^2(u-\omega_0^2)\left[-(u+\omega_0^2)\right] = 0$, so the maximum is at $u = \omega_0^2$, i.e. $\omega = \omega_0$ (and $\langle P\rangle \to 0$ as $u \to 0$ and as $u \to \infty$, so it is the global maximum). There

$$\langle P\rangle_{\max} = \frac{F_0^2}{2b} = \frac{1.00}{4.00} = 0.250\ \mathrm{W}.$$

**(d)** The half-power condition is $A = A_{\max}/\sqrt2$, i.e. $D^2(\omega) = 2D^2(\omega_r) = 288$. With $u = \omega^2$:

$$0.25\,(u-40)^2 + 4u = 288\ \Longrightarrow\ u^2 - 64u + 448 = 0\ \Longrightarrow\ u = 56\ \text{ or } u = 8,$$

so $\omega = 7.4833\ \mathrm{rad/s}$ and $\omega = 2.8284\ \mathrm{rad/s}$. The full width is $4.6549\ \mathrm{rad/s}$, whereas the weak-damping formula $\Delta\omega = b/m$ gives $4.00\ \mathrm{rad/s}$ (14 % low): with $Q = 1.58$ the oscillator is not strongly damped, and the two half-power points are not symmetric about $\omega_0$ (their midpoint is $5.156\ \mathrm{rad/s}$).

**Final answer.** (a) $\omega_r = 5.657\ \mathrm{rad/s}$, $A_{\max} = 0.0833\ \mathrm{m}$ at $F_0 = 1.00\ \mathrm N$; (b) $90^\circ$ lag at $\omega_0 = 6.325\ \mathrm{rad/s}$ with $A = 0.0791\ \mathrm m$, and the lag at $\omega_r$ is $70.5^\circ$; (c) $\langle P\rangle_{\max} = 0.250\ \mathrm W$ at $\omega = \omega_0 = 6.325\ \mathrm{rad/s}$; (d) half-power frequencies $2.828\ \mathrm{rad/s}$ and $7.483\ \mathrm{rad/s}$ (full width $4.655\ \mathrm{rad/s}$).

**The trap.** Putting the resonance peak at $\omega_0$ (and its height at $F_0/(b\omega_0)$ or $F_0/(b\omega_r)$): with damping the displacement peak sits at $\omega_r = \sqrt{\omega_0^2-b^2/(2m^2)} = 5.657\ \mathrm{rad/s}$ and its height is $F_0/(b\omega_d) = 0.0833\ \mathrm m$, while $\omega_0$ is where the *power* peaks and where the lag is $90^\circ$. A second trap is using the weak-damping bandwidth $\Delta\omega = b/m = 4.00\ \mathrm{rad/s}$ instead of the exact $4.655\ \mathrm{rad/s}$.

</details>

### 2. A weight dropped on a vertical spring: the equilibrium that is not where you think

`harmonic-motion/HQ-2` &middot; difficulty: hard

Concepts: energy conservation for a mass dropped onto a vertical spring; a quadratic with two algebraic roots and only one physical; the static equilibrium shift mg/k and the amplitude measured from it; the contact motion as simple harmonic motion about the shifted equilibrium

A weight of mass $m = 1.20\ \mathrm{kg}$ is dropped from rest from a height $h = 0.300\ \mathrm m$ above the lower end of a vertical spring of constant $k = 200\ \mathrm{N/m}$ whose upper end is fixed to the ceiling. The spring is ideal (Hooke's law at every compression) and its *relaxed* length is the length it has when it carries no load. Use $g = 9.81\ \mathrm{m/s^2}$.

**(a)** How far does the spring compress at most? Set up the equation, show both algebraic roots, and say which one is physical.

**(b)** Find the tension in the spring at that instant and the net force on the weight there.

**(c)** The weight is **not** attached to the spring. With what speed does it leave the spring on the way back up, and how high above the point where it was released does it rise?

**(d)** While the weight is in contact with the spring, its motion is simple harmonic about an equilibrium that is *not* the relaxed position. Find that equilibrium position (measured downwards from the relaxed position), the amplitude of that SHM, and the greatest speed the weight reaches during the contact. Confirm with an energy calculation that also carries the change in gravitational potential energy.

**(e)** Now suppose the weight is glued to the lower end of the spring so that it cannot leave, and it is again released from rest at the same height. Find the new equilibrium position, the amplitude of the oscillation about it, the period, the maximum speed, and the tension in the spring at the lowest point.

<details><summary>Worked solution</summary>

**Route.** Two ideas are needed: an energy budget that follows the weight *through* the compression, and the fact that a mass on a vertical spring oscillates about the static equilibrium $x_{eq} = mg/k$, not about the relaxed position. Put $x = 0$ at the relaxed position, measured downwards.

**(a)** The weight falls $h + d$ before it stops, so $mg(h+d) = \tfrac12 kd^2$, i.e. $kd^2 - 2mg\,d - 2mgh = 0$. With $mg = 11.772\ \mathrm N$,

$$d = \frac{mg \pm \sqrt{m^2g^2 + 2kmgh}}{k} = \frac{11.772 \pm \sqrt{138.580 + 1412.640}}{200}.$$

The roots are $d = +0.255788\ \mathrm m$ and $d = -0.138068\ \mathrm m$; the second is a negative compression and is rejected.

**(b)** $T = kd = 200\times0.255788 = 51.158\ \mathrm N$. Gravity still pulls down with $mg = 11.772\ \mathrm N$, so the net force on the weight is $51.158-11.772 = 39.386\ \mathrm N$ **upwards**.

**(c)** At the instant the weight leaves, the spring is relaxed again (zero elastic energy) and the weight has fallen exactly $h$ below its release point, so energy gives $v = \sqrt{2gh} = 2.4261\ \mathrm{m/s}$ upwards. It then rises in free flight exactly back to its release point, $0.300\ \mathrm m$ above the relaxed position: it *bounces off* the spring instead of staying on it.

**(d)** The equilibrium of a mass resting on the vertical spring is $x_{eq} = mg/k = 0.058860\ \mathrm m$ below the relaxed position. The contact motion is SHM about that point, with $\omega_0 = \sqrt{k/m} = 12.9099\ \mathrm{rad/s}$, and its amplitude is the distance from the turning point to the equilibrium: $A = d - x_{eq} = 0.255788-0.058860 = 0.196928\ \mathrm m$. Hence the greatest speed during the contact is $A\omega_0 = 2.5423\ \mathrm{m/s}$, reached as the weight passes through $x_{eq}$. Energy check (with the datum at the relaxed position, $E = \tfrac12 kx^2 - mgx$):

$$\tfrac12 m v^2 = \tfrac12 k\left(d^2-x_{eq}^2\right) - mg\left(d-x_{eq}\right) = \tfrac12 k\left(d-x_{eq}\right)^2 = 3.878\ \mathrm J \;\Longrightarrow\; v = 2.5423\ \mathrm{m/s}.$$

**(e)** Glued, the weight starts at $x = -0.300\ \mathrm m$ (spring stretched by $0.300\ \mathrm m$) and the equilibrium is still $x_{eq} = 0.058860\ \mathrm m$, so the amplitude is $A = 0.300 + 0.058860 = 0.358860\ \mathrm m$ - **not** $0.300\ \mathrm m$. The lowest point is $x_{eq}+A = 0.417720\ \mathrm m$ below the relaxed position, where the tension is $k(0.417720) = 83.544\ \mathrm N$. The period is $T = 2\pi\sqrt{m/k} = 0.48669\ \mathrm s$ and the maximum speed is $A\omega_0 = 4.6329\ \mathrm{m/s}$.

**Final answer.** (a) $d = 0.2558\ \mathrm m$ (the root $d = -0.1381\ \mathrm m$ is rejected); (b) spring tension $51.16\ \mathrm N$, net force $39.39\ \mathrm N$ upwards; (c) the weight leaves at $2.426\ \mathrm{m/s}$ and returns to its release height $0.300\ \mathrm m$; (d) equilibrium $0.05886\ \mathrm m$ below the relaxed position, amplitude $0.1969\ \mathrm m$, greatest speed $2.542\ \mathrm{m/s}$; (e) glued: equilibrium $0.05886\ \mathrm m$ below the relaxed position, amplitude $0.3589\ \mathrm m$, period $0.4867\ \mathrm s$, maximum speed $4.633\ \mathrm{m/s}$, tension at the lowest point $83.54\ \mathrm N$.

**The trap.** Treating the maximum compression $d$ as the amplitude of the oscillation. The amplitude is measured from the *shifted* equilibrium $x_{eq} = mg/k$, so it is $d - x_{eq} = 0.197\ \mathrm m$ and not $0.256\ \mathrm m$; for the glued weight it is $h + mg/k = 0.359\ \mathrm m$ and not $h = 0.300\ \mathrm m$. The related trap is forgetting that the weight keeps falling while the spring compresses (using $d = \sqrt{2mgh/k}$ instead of solving the quadratic).

</details>

### 3. Dropping a second block onto an oscillator: the answer depends on the phase

`harmonic-motion/HQ-3` &middot; difficulty: hard

Concepts: perfectly inelastic impact: momentum, not energy, is conserved; the amplitude of the new SHM from the state right after the impact; how the period changes when the oscillating mass changes; the phase dependence of the energy dissipated in a collision

A block of mass $m = 0.500\ \mathrm{kg}$ slides on a frictionless horizontal table and is attached to a spring of constant $k = 100\ \mathrm{N/m}$ whose other end is fixed. It oscillates with amplitude $A = 0.200\ \mathrm m$ about its equilibrium position $x = 0$ (the spring's relaxed position).

**(a)** The block passes through $x = 0$ moving to the right. At that instant an identical second block is dropped vertically onto it, and the two stick together (the impact is instantaneous, so the table exerts no horizontal impulse and the spring force is zero at that instant). Find the amplitude, the period and the greatest speed of the motion **after** the impact, and the mechanical energy dissipated in the collision.

**(b)** Now the second block is dropped onto the first at the instant the first block is at its right-hand turning point ($x = +A$, momentarily at rest). Find the same quantities.

**(c)** Explain the difference between (a) and (b) in terms of the phase of the oscillation, and say which conservation law is used in each step.

<details><summary>Worked solution</summary>

**Route.** Across the impact use **momentum** (it is perfectly inelastic); before and after it use **energy** and the SHM relations. The whole point is that the impact happens at two different phases, so it dissipates different amounts of energy.

Initially $\omega_0 = \sqrt{k/m} = 14.1421\ \mathrm{rad/s}$, $T = 0.44429\ \mathrm s$, $v_{\max} = A\omega_0 = 2.8284\ \mathrm{m/s}$, and $E = \tfrac12 kA^2 = 2.000\ \mathrm J$.

**(a)** At $x = 0$ all the energy is kinetic and the speed is $v_{\max} = 2.8284\ \mathrm{m/s}$. Horizontal momentum across the impact: $mv_{\max} = 2m v'$, so $v' = 1.4142\ \mathrm{m/s}$. The new angular frequency is $\omega' = \sqrt{k/(2m)} = 10.0000\ \mathrm{rad/s}$, so $T' = 0.62832\ \mathrm s$. Right after the impact the system is at $x = 0$ with speed $v'$, hence

$$A' = \frac{v'}{\omega'} = 0.141421\ \mathrm m,\qquad v'_{\max} = A'\omega' = 1.4142\ \mathrm{m/s}.$$

Energy before the impact: $2.000\ \mathrm J$; after: $\tfrac12 (2m)v'^2 = 1.000\ \mathrm J$ (equal to $\tfrac12 kA'^2$). So $1.000\ \mathrm J$ is dissipated in the collision.

**(b)** At the turning point the block is instantaneously at rest, so there is no kinetic energy to dissipate and no momentum change: the amplitude is unchanged, $A' = 0.200\ \mathrm m$, but the period is still $T' = 0.62832\ \mathrm s$ and the new greatest speed is $A'\omega' = 2.000\ \mathrm{m/s}$. The energy is still $2.000\ \mathrm J$ and nothing is dissipated.

**(c)** The difference is entirely a phase effect. At $x = 0$ the oscillator's energy is kinetic, and a perfectly inelastic impact removes the fraction $m/(2m) = 1/2$ of the kinetic energy (the lost energy is $\tfrac12\mu v_{\rm rel}^2$ with $\mu = m/2$), so the amplitude drops. At the turning point the energy is potential and the block is at rest, so the impact costs no energy and the amplitude survives - even though the period changed in both cases.

**Final answer.** (a) $A' = 0.1414\ \mathrm m$, $T' = 0.6283\ \mathrm s$, greatest speed $1.414\ \mathrm{m/s}$, energy dissipated $1.00\ \mathrm J$; (b) $A' = 0.200\ \mathrm m$, $T' = 0.6283\ \mathrm s$, greatest speed $2.00\ \mathrm{m/s}$, energy dissipated $0\ \mathrm J$; (c) momentum is conserved across the impact in both cases, energy only before and after it; the impact at the equilibrium crossing (all energy kinetic) destroys half the energy, the impact at the turning point (all energy potential, block at rest) destroys none.

**The trap.** Conserving mechanical energy across the inelastic impact. That would give $A' = A = 0.200\ \mathrm m$ in case (a), but the correct amplitude is $0.1414\ \mathrm m$; the impact really dissipates $1.00\ \mathrm J$. The mirror-image trap is to think the amplitude is unaffected in case (b) *and* to carry the old period $T = 0.444\ \mathrm s$ over - the mass has doubled, so the period is $\sqrt2\,T = 0.6283\ \mathrm s$ in both cases.

</details>

### 4. A compound pendulum released at 45 degrees: the period and the force on the bearing

`harmonic-motion/HQ-4` &middot; difficulty: hard

Concepts: compound pendulum: moment of inertia about the pivot and the centre-of-gravity distance; the parallel-axis theorem and the equivalent length I/(Md); the finite-amplitude correction to the small-angle period; the angular speed at the bottom of a large swing from energy conservation

**Exam link.** December 2024 Q4 - the 45 degree compound pendulum, where the small-angle period (1.64 s) is a distractor for the finite-amplitude value (1.70 s)

A uniform rod of mass $M = 2.00\ \mathrm{kg}$ and length $L = 1.00\ \mathrm m$ swings in a vertical plane about a frictionless horizontal axis through a point $p = 0.250\ \mathrm m$ above its lower end, so the centre of gravity lies $d = L/2 - p = 0.250\ \mathrm m$ above the axis. The rod is released from rest at an angle $\theta_0 = 45.0^\circ$ from the downward vertical. Use $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Find the moment of inertia $I$ about the axis and the equivalent simple-pendulum length $L_{\rm eff} = I/(Md)$.

**(b)** Find the small-angle period $T_0$ and the true period at $45^\circ$, and state by how many per cent the small-angle value is too small. (The exact period is $T = 4\sqrt{L_{\rm eff}/g}\,K(s)$ with $s = \sin(\theta_0/2)$ and $K(s) = \int_0^{\pi/2}\mathrm d\varphi/\sqrt{1-s^2\sin^2\varphi}$ the complete elliptic integral of the first kind; a series in $\sin(\theta_0/2)$ is acceptable.)

**(c)** Find the force the axis exerts on the rod at the lowest point of the swing. Compare it with the value a small-angle treatment would give, and say which is correct.

<details><summary>Worked solution</summary>

**Route.** The equation of motion is $I\ddot\theta = -Mgd\sin\theta$, so the small-angle period is $2\pi\sqrt{I/(Mgd)}$ and the *same* finite-amplitude factor as for a simple pendulum applies, with $L_{\rm eff} = I/(Md)$ in place of $L$. For the bearing force, take the angular speed at the bottom from energy conservation, not from the small-angle frequency.

**(a)** About its centre the rod has $I_{cm} = \tfrac{1}{12}ML^2 = 0.166667\ \mathrm{kg\,m^2}$, so the parallel-axis theorem gives

$$I = I_{cm} + Md^2 = 0.166667 + 2.00\times0.0625 = 0.291667\ \mathrm{kg\,m^2},\qquad L_{\rm eff} = \frac{I}{Md} = \frac{0.291667}{0.500} = 0.583333\ \mathrm m.$$

**(b)** $T_0 = 2\pi\sqrt{L_{\rm eff}/g} = 2\pi\sqrt{0.583333/9.81} = 1.53216\ \mathrm s$. With $s = \sin(\theta_0/2) = \sin 22.5^\circ = 0.382683$,

$$T = T_0\left[1 + \tfrac14 s^2 + \tfrac{9}{64}s^4 + \tfrac{25}{256}s^6\right] = 1.53216\times1.039934 = 1.59334\ \mathrm s,$$

and the exact elliptic value is $4\sqrt{L_{\rm eff}/g}\,K(s) = 1.59340\ \mathrm s$ (the series is accurate to 0.004 %). The small-angle value is $(1.59340-1.53216)/1.59340 = 3.8\ \%$ too small, so at $45^\circ$ it is no longer usable.

**(c)** Energy from the release point to the bottom gives $\tfrac12 I\omega_b^2 = Mgd(1-\cos\theta_0)$, hence

$$\omega_b^2 = \frac{2Mgd(1-\cos45^\circ)}{I} = 9.8513\ \mathrm{s^{-2}},\qquad \omega_b = 3.1387\ \mathrm{rad/s},$$

which is far below the small-angle value $\sqrt{Mgd/I} = 4.1009\ \mathrm{rad/s}$. The centre of gravity is on a circle of radius $d$, so at the bottom its upward acceleration is $\omega_b^2 d = 2.4628\ \mathrm{m/s^2}$ and the upward force balance on the rod gives

$$F_{axis} - Mg = M\omega_b^2 d\ \Longrightarrow\ F_{axis} = 19.62 + 2.00\times2.4628 = 24.55\ \mathrm N.$$

A small-angle treatment would use $\omega_0$ and obtain $28.03\ \mathrm N$, i.e. 14 % too large; the energy-based value $24.55\ \mathrm N$ is the correct one.

**Final answer.** (a) $I = 0.2917\ \mathrm{kg\,m^2}$, $L_{\rm eff} = 0.5833\ \mathrm m$; (b) $T_0 = 1.532\ \mathrm s$, true period at $45^\circ$ $T = 1.593\ \mathrm s$ (small-angle value $3.8\ \%$ too small); (c) $F_{axis} = 24.5\ \mathrm N$ upwards (the small-angle value $28.0\ \mathrm N$ is wrong).

**The trap.** Using the moment of inertia about the centre of gravity ($0.1667\ \mathrm{kg\,m^2}$) instead of about the pivot, or forgetting that adding the parallel-axis term also changes the distance $d$. The second trap is linearising at $45^\circ$: the period is $1.593\ \mathrm s$, not $1.532\ \mathrm s$. The third is using the small-angle frequency $\omega_0 = \sqrt{Mgd/I}$ in the bearing force instead of the energy-derived $\omega_b$ at the bottom of the large swing.

</details>

### 5. Two blocks and one spring: the relative coordinate, the reduced mass and the mode shapes

`harmonic-motion/HQ-5` &middot; difficulty: hard

Concepts: the relative coordinate and the reduced mass mu = m1 m2/(m1+m2); the two normal modes of a two-body system: a zero-frequency mode and a relative mode; momentum conservation during a spring-driven separation; the split of the spring energy between two unequal masses

Two blocks, $m_1 = 2.00\ \mathrm{kg}$ and $m_2 = 6.00\ \mathrm{kg}$, rest on a frictionless horizontal table and are pushed together by a light spring of constant $k = 300\ \mathrm{N/m}$. The spring is **not** attached to the blocks: it is compressed by $\Delta = 0.100\ \mathrm m$ between them and they are released from rest. The blocks separate the instant the spring reaches its natural length.

**(a)** Find the angular frequency and the period of the relative motion of the two blocks (the oscillation of the spring's extension), and the time after release at which the blocks separate.

**(b)** Find the speed of each block at the instant of separation, and the total kinetic energy then. Check the energy budget explicitly.

**(c)** Find how far each block travels from its release position during the contact, and the ratio of those two distances. Interpret the result in terms of the normal modes of the two-block system.

<details><summary>Worked solution</summary>

**Route.** Do not treat the pair as one mass. Write the two equations of motion, introduce the relative coordinate (the spring's extension) and the centre-of-mass coordinate; they decouple.

**(a)** With $x_1, x_2$ measured in the same direction, $m_1\ddot x_1 = kq$ and $m_2\ddot x_2 = -kq$, where $q = (x_2-x_1) - L_0$ is the extension. Then $\ddot q = \ddot x_2-\ddot x_1 = -kq\left(\tfrac{1}{m_2}+\tfrac{1}{m_1}\right) = -\dfrac{k}{\mu}q$ with the reduced mass

$$\mu = \frac{m_1m_2}{m_1+m_2} = \frac{2.00\times6.00}{8.00} = 1.500\ \mathrm{kg}.$$

So $\omega_{rel} = \sqrt{k/\mu} = \sqrt{200} = 14.1421\ \mathrm{rad/s}$ and $T_{rel} = 0.44429\ \mathrm s$. The relative coordinate starts at a turning point ($q=-\Delta$, $\dot q = 0$), so it reaches $q=0$ after a **quarter** period: the blocks separate at $t = T_{rel}/4 = 0.11107\ \mathrm s$.

**(b)** The relative speed at $q = 0$ is $|\dot q| = \Delta\omega_{rel} = 1.41421\ \mathrm{m/s}$. The total horizontal momentum stays zero, so $m_1v_1 + m_2v_2 = 0$ together with $v_2-v_1 = 1.41421\ \mathrm{m/s}$, giving

$$v_1 = -1.06066\ \mathrm{m/s},\qquad v_2 = +0.353553\ \mathrm{m/s}.$$

The kinetic energy is $\tfrac12(2.00)(1.06066)^2 + \tfrac12(6.00)(0.353553)^2 = 1.125 + 0.375 = 1.500\ \mathrm J$, exactly the spring's initial energy $\tfrac12 k\Delta^2 = 1.500\ \mathrm J$. The energy does **not** split equally: the light block gets three times the kinetic energy of the heavy one.

**(c)** Block 1 travels $\tfrac{m_2}{m_1+m_2}\Delta = 0.0750\ \mathrm m$ and block 2 travels $\tfrac{m_1}{m_1+m_2}\Delta = 0.0250\ \mathrm m$, so the ratio is $3:1 = m_2:m_1$. That is the mode shape of the relative mode: $A_1/A_2 = -m_2/m_1$, so the momentum of the two blocks cancels and the centre of mass stays at rest. The two-block system has two normal modes: a zero-frequency mode (both blocks translating together, which is not excited here because the total momentum is zero) and the relative mode at $\omega_{rel}$. If one instead lumps the blocks into a single mass $m_1+m_2 = 8.00\ \mathrm{kg}$, one gets $\omega = \sqrt{k/8} = 6.12\ \mathrm{rad/s}$ and a relative speed of only $0.612\ \mathrm{m/s}$; splitting that in the momentum ratio $3:1$ gives a kinetic energy of $0.281\ \mathrm J$ instead of $1.500\ \mathrm J$, so the energy check fails and that model is wrong.

**Final answer.** (a) $\omega_{rel} = \sqrt{k/\mu} = 14.14\ \mathrm{rad/s}$ with $\mu = 1.50\ \mathrm{kg}$, $T_{rel} = 0.4443\ \mathrm s$, separation at $t = T_{rel}/4 = 0.1111\ \mathrm s$; (b) $v_1 = 1.06\ \mathrm{m/s}$ backwards and $v_2 = 0.354\ \mathrm{m/s}$ forwards, total kinetic energy $1.50\ \mathrm J = \tfrac12 k\Delta^2$; (c) distances $0.0750\ \mathrm m$ and $0.0250\ \mathrm m$, ratio $3:1 = m_2:m_1$ (the relative normal mode; the centre of mass stays at rest and the second, zero-frequency mode is not excited).

**The trap.** Treating the two blocks as a single mass $m_1+m_2$, which gives $\omega = \sqrt{k/(m_1+m_2)} = 6.12\ \mathrm{rad/s}$ instead of $\sqrt{k/\mu} = 14.14\ \mathrm{rad/s}$ and, with the velocities split in the momentum ratio $3:1$, fails the energy budget (0.281 J instead of 1.50 J). The second trap is assuming the spring's stored energy divides equally between the blocks: equal and opposite forces give equal *momenta*, so the lighter block gets three times the kinetic energy.

</details>

---

## Gravitation

`gravitation` &mdash; 4 questions

### 1. The midpoint that is not a resting place: a binary with comparable masses

`gravitation/HQ-1` &middot; difficulty: hard

Concepts: two-body reduction to the barycentre; Kepler's third law with comparable masses; escape velocity from two fixed sources; saddle point of the gravitational potential

Two stars of **equal mass** $m = 2.00\times10^{30}\ \mathrm{kg}$ are separated by a fixed distance $d = 1.00\times10^{11}\ \mathrm{m}$ and orbit their common centre of mass. Use $G = 6.67\times10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}$.

Treat each star as moving on a circular path about the barycentre. In parts (c) and (d) the stars are held **fixed** while a third, much lighter body is considered (the "fixed sources" model).

**(a)** Find the orbital period $T$ of the system and the distance of each star from the barycentre.

**(b)** Find the speed of each star in its orbit.

**(c)** A spacecraft of negligible mass is held exactly at the barycentre, where the gravitational forces of the two stars cancel each other exactly. Find the speed it must be given in order to escape the pair of stars to infinity, and compare that speed with the orbital speed of a star found in (b). (In this model the escape speed is defined by the energy needed to reach infinity; a trajectory that reaches infinity must of course not pass through a star.)

**(d)** The potential energy of the spacecraft per unit mass is

$$U(x) = -Gm\left(\frac{1}{d/2-x} + \frac{1}{d/2+x}\right),$$

where $x$ is the displacement from the barycentre **along the line joining the stars**. Use this expression to show that the barycentre is an unstable equilibrium point along that line but a stable one perpendicular to it, and state what happens to the spacecraft if it is displaced slightly along the line.

<details><summary>Worked solution</summary>

**Route.** Reduce the two-body problem to the barycentre, use Kepler's third law with the *total* mass $M_1+M_2$, then treat the escape condition as an energy statement with **both** potentials added, and finally examine the curvature of the potential at the barycentre.

**Step 1 - the barycentre and the period.** Equal masses put the barycentre at the midpoint, so each star sits at $r_b = d/2 = 5.00\times10^{10}\ \mathrm{m}$ from it. The relative orbit of the two stars has semi-major axis $d$ about a focus, so Kepler's third law gives the period of the whole system:

$$T = 2\pi\sqrt{\frac{d^3}{G(M_1+M_2)}} = 2\pi\sqrt{\frac{(1.00\times10^{11})^3}{6.67\times10^{-11}\times 4.00\times10^{30}}} = 2\pi\sqrt{3.7481\times10^{12}} = 1.2164\times10^{7}\ \mathrm{s} = 140.8\ \mathrm{days}.$$

**Step 2 - the speed of a star.** Each star moves on a circle of radius $d/2$ with the gravitational pull of its companion providing the centripetal force: $Gm^2/d^2 = m v^2/(d/2)$, so

$$v = \sqrt{\frac{Gm}{2d}} = \sqrt{\frac{6.67\times10^{-11}\times2.00\times10^{30}}{2\times1.00\times10^{11}}} = 2.5826\times10^{4}\ \mathrm{m/s} = 25.8\ \mathrm{km/s},$$

which also equals $2\pi r_b/T$ ✓.

**Step 3 - escape from the barycentre.** The spacecraft is at distance $d/2$ from *each* star, so the two potentials add (they do not cancel, even though the two forces do):

$$U = -\frac{Gm}{d/2} - \frac{Gm}{d/2} = -\frac{4Gm}{d} = -5.336\times10^{9}\ \mathrm{J/kg}.$$

Marginal escape means $E = 0$, i.e. $\tfrac12 v^2 + U = 0$, giving

$$v_{\text{esc}} = \sqrt{\frac{8Gm}{d}} = \sqrt{\frac{8\times6.67\times10^{-11}\times2.00\times10^{30}}{1.00\times10^{11}}} = 1.0331\times10^{5}\ \mathrm{m/s} = 103.3\ \mathrm{km/s},$$

and the ratio to the stellar orbital speed is $v_{\text{esc}}/v = \sqrt{8Gm/d}\big/\sqrt{Gm/2d} = 4.000$.

**Step 4 - is the barycentre stable?** Expand $U$ to second order in $x$:

$$\frac{1}{d/2-x}+\frac{1}{d/2+x} = \frac{d}{(d/2)^2-x^2} = \frac{4}{d}\frac{1}{1-4x^2/d^2} \approx \frac{4}{d}\left(1+\frac{4x^2}{d^2}\right),$$

so $U(x) \approx -\frac{4Gm}{d} - \frac{16Gm}{d^3}x^2$ and therefore $U''(0) = -32Gm/d^3 = -4.27\times10^{-12}\ \mathrm{s^{-2}} < 0$: a **maximum** of $U$ along the axis, so the acceleration $-\mathrm{d}U/\mathrm{d}x$ points *away* from the barycentre and a displaced spacecraft departs exponentially. Perpendicular to the axis both stars are at distance $\sqrt{(d/2)^2+y^2}$, so $U(y) \approx -\frac{4Gm}{d} + \frac{8Gm}{d^3}y^2$ and $U''(0) = +16Gm/d^3 = +2.13\times10^{-12}\ \mathrm{s^{-2}} > 0$: a **minimum**, stable. The barycentre is therefore a saddle point - stable across the line joining the stars, unstable along it.

**Verification.** $T$ from the force balance and from Kepler's third law agree; $\mathrm{d}U/\mathrm{d}x = 0$ at $x = 0$ (zero net force) while $U'' < 0$ (unstable), which is the whole point: the *field* vanishes but the *potential* does not.

**Final answer.** $T = 1.2164\times10^{7}\ \mathrm{s}$ (140.8 days), $r_b = d/2 = 5.00\times10^{10}\ \mathrm{m}$; $v_{\text{star}} = 2.583\times10^{4}\ \mathrm{m/s} = 25.8\ \mathrm{km/s}$; $v_{\text{esc}}(\text{barycentre}) = 1.0331\times10^{5}\ \mathrm{m/s} = 103.3\ \mathrm{km/s} = 4.000\,v_{\text{star}}$; the barycentre is a saddle point: $U''_{x} = -32Gm/d^3 = -4.27\times10^{-12}\ \mathrm{s^{-2}} < 0$ (unstable along the line of the stars), $U''_{y} = +16Gm/d^3 = +2.13\times10^{-12}\ \mathrm{s^{-2}} > 0$ (stable across it).

**The trap.** "The forces of the two stars cancel at the barycentre, so the escape speed there is zero and a spacecraft parked there is in equilibrium forever." The forces cancel, but the two *potentials* add: $U = -4Gm/d$, so the marginal escape speed is $\sqrt{8Gm/d} = 103.3\ \mathrm{km/s}$, four times the orbital speed of a star, and the equilibrium is a saddle, not a well. Two further slips are common: using $M$ instead of $M_1+M_2 = 2M$ in Kepler's third law, and putting each star on a circle of radius $d$ instead of $d/2$; each makes the period or the speed wrong by a factor $\sqrt{2}$.

</details>

### 2. Nine kilometres per second is not a parabola: a ballistic trajectory is an ellipse

`gravitation/HQ-2` &middot; difficulty: hard

Concepts: specific orbital energy and the semi-major axis; angular momentum and the eccentricity of an ellipse; apsis radii and the vis-viva relation; the flat-Earth projectile model as a wrong frame

**Exam link.** December 2024 Q9 - the Earth sits at a focus of the satellite's elliptical orbit

A projectile is launched from the Earth's surface with speed $v_0 = 9.00\ \mathrm{km/s}$ at $45^\circ$ above the local horizontal. Use $M_\oplus = 5.97\times10^{24}\ \mathrm{kg}$, $R_\oplus = 6.37\times10^{6}\ \mathrm{m}$, $G = 6.67\times10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}$ and $g_0 = 9.81\ \mathrm{m/s^2}$. Ignore air resistance and treat the Earth as a point mass.

**(a)** Show that the trajectory is a **bound** orbit, and find its semi-major axis $a$.

**(b)** Find the eccentricity $e$ of the orbit and the two apsis radii of the complete orbit.

**(c)** What is the greatest distance from the Earth's centre that the projectile reaches, and hence its greatest altitude above the surface?

**(d)** At what speed does it hit the ground again?

**(e)** A student treats the flight as a flat-Earth parabola in a constant field $g = 9.81\ \mathrm{m/s^2}$ and obtains a maximum height of $2.06\times10^{3}\ \mathrm{km}$ and an impact speed of $11.0\ \mathrm{km/s}$. Explain why both of those numbers are wrong.

<details><summary>Worked solution</summary>

**Route.** Do not treat the flight as a flat-Earth parabola: in the inverse-square field the trajectory is a conic with the Earth's centre at a focus. Three steps: specific energy gives the semi-major axis, specific angular momentum gives the eccentricity, and the ellipse geometry then gives the apsis radii.

**Step 1 - energy and the semi-major axis.** With $\mu = GM_\oplus = 3.9820\times10^{14}\ \mathrm{m^3/s^2}$ the specific mechanical energy is

$$\varepsilon = \frac{v_0^2}{2} - \frac{\mu}{R_\oplus} = \frac{(9.00\times10^3)^2}{2} - \frac{3.9820\times10^{14}}{6.37\times10^6} = 4.0500\times10^{7} - 6.2512\times10^{7} = -2.2012\times10^{7}\ \mathrm{J/kg}.$$

$\varepsilon < 0$, so the orbit is **bound** (an ellipse). Using $\varepsilon = -\mu/(2a)$:

$$a = -\frac{\mu}{2\varepsilon} = \frac{3.9820\times10^{14}}{4.4023\times10^{7}} = 9.0452\times10^{6}\ \mathrm{m} = 1.420\,R_\oplus.$$

**Step 2 - angular momentum and the eccentricity.** The velocity is $45^\circ$ above the horizontal, so its component perpendicular to the radius vector is $v_0\sin45^\circ$ and the specific angular momentum is $h = R_\oplus v_0\sin45^\circ = 4.0538\times10^{10}\ \mathrm{m^2/s}$. For an ellipse $h^2 = \mu a(1-e^2)$, hence

$$e = \sqrt{1-\frac{h^2}{\mu a}} = \sqrt{1-\frac{(4.0538\times10^{10})^2}{3.9820\times10^{14}\times9.0452\times10^{6}}} = \sqrt{0.54374} = 0.73738,$$

$$r_p = a(1-e) = 2.3754\times10^{6}\ \mathrm{m},\qquad r_a = a(1+e) = 1.57150\times10^{7}\ \mathrm{m}.$$

Note that $r_p < R_\oplus$: the *complete* orbit would dive inside the Earth, where the point-mass model is invalid. The projectile itself never goes there - it flies the outer arc of the ellipse, from the launch point up to the apoapsis and back down to the surface.

**Step 3 - greatest altitude.** The greatest distance from the centre is the apoapsis, $r_a = 1.57150\times10^{7}\ \mathrm{m}$, so the greatest altitude above the surface is $r_a - R_\oplus = 9.3450\times10^{6}\ \mathrm{m} = 9345\ \mathrm{km}$. (At that point the radial velocity is zero but the speed is not: the vis-viva relation gives $v_a = \sqrt{\mu(2/r_a-1/a)} = 2.58\times10^{3}\ \mathrm{m/s}$.)

**Step 4 - the landing speed.** The projectile lands back at $r = R_\oplus$, so its potential energy is exactly what it was at launch and energy conservation gives $\tfrac12 v^2 = \tfrac12 v_0^2$: the landing speed is $v = v_0 = 9.00\ \mathrm{km/s}$, with a different direction but the same magnitude.

**Step 5 - why the flat-Earth answer fails.** The constant-$g$ model assumes a field of $9.81\ \mathrm{m/s^2}$ everywhere; at the apoapsis the real field is only $\mu/r_a^2 = 1.61\ \mathrm{m/s^2}$, so the projectile keeps climbing long after the flat-Earth model says it must have stopped, and it reaches 4.5 times the height the flat-Earth model predicts ($2.06\times10^{3}$ km predicted against $9.345\times10^{3}$ km actual). The flat-Earth impact speed $11.0\ \mathrm{km/s}$ comes from $\sqrt{v_0^2 + 2gh}$, which treats the flat-Earth rise $h$ as a fall *into* the landing point and so adds $mgh$ to the launch kinetic energy; but the projectile lands back on the launch circle, so the field gives back exactly the potential energy it took away and the speed must be unchanged, $v = v_0 = 9.00\ \mathrm{km/s}$. (A correct flat-Earth calculation gives that same $9.00\ \mathrm{km/s}$, because it too conserves energy between the launch and landing heights, so $11.0\ \mathrm{km/s}$ is wrong twice over.)

**Verification.** Direct numerical integration of $\ddot{\vec r} = -\mu\vec r/r^3$ from the launch point reproduces $r_{\max} = 1.57150\times10^{7}\ \mathrm{m}$ to twelve significant figures and an impact speed of $9.000\ \mathrm{km/s}$; the conic equation $r = \ell/(1+e\cos\theta)$ with $\ell = a(1-e^2) = 4.1270\times10^{6}\ \mathrm{m}$ puts the landing point $122.95^\circ$ around the Earth from the launch point.

**Final answer.** Bound ellipse with $a = 9.0452\times10^{6}\ \mathrm{m}$ and $e = 0.73738$, so $r_p = 2.3754\times10^{6}\ \mathrm{m}$ and $r_a = 1.57150\times10^{7}\ \mathrm{m}$; greatest distance from the centre $1.57150\times10^{7}\ \mathrm{m}$, greatest altitude $9.3450\times10^{6}\ \mathrm{m} \approx 9345\ \mathrm{km}$; landing speed $9.00\ \mathrm{km/s}$ (equal to the launch speed); the flat-Earth answers $2.06\times10^{3}\ \mathrm{km}$ and $11.0\ \mathrm{km/s}$ are both wrong.

**The trap.** Treating the flight as a flat-Earth parabola gives $h = v_0^2\sin^2\theta/2g = 2.06\times10^{3}\ \mathrm{km}$, and adding the naive $v = \sqrt{v_0^2+2gh}$ to it gives $11.0\ \mathrm{km/s}$ - a speed that is wrong even in the flat-Earth model, which conserves energy between the launch and landing heights and would give $9.00\ \mathrm{km/s}$. The trajectory is a conic: the field falls from $9.81$ to $1.61\ \mathrm{m/s^2}$ during the flight, so the projectile keeps rising and reaches $9345\ \mathrm{km}$, and since it lands at the same distance from the centre it must land with exactly its launch speed, $9.00\ \mathrm{km/s}$. A second trap is to treat the apoapsis as a stopping point - only the *radial* velocity vanishes there, the speed is still $2.58\ \mathrm{km/s}$.

</details>

### 3. The Roche limit from the tidal gradient: when the planet's pull tears a satellite apart

`gravitation/HQ-3` &middot; difficulty: hard

Concepts: tidal gradient of the gravitational field; self-gravity of a satellite; density scaling of the disruption distance; circular orbit at the disruption distance

A planet of mass $M_p = 5.97\times10^{24}\ \mathrm{kg}$ and radius $R_p = 6.37\times10^{6}\ \mathrm{m}$ is orbited by a spherical satellite of radius $R_s = 5.00\times10^{5}\ \mathrm{m}$ and mean density $\rho_s = 2500\ \mathrm{kg/m^3}$. Use $G = 6.67\times10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}$.

The satellite is held together by its own gravity and is torn apart by the **gradient** of the planet's field, which the course estimates as

$$\Delta g \approx \frac{2GM_p\ell}{r^3}\qquad (\ell \ll r).$$

**(a)** Find the orbital distance $d$ from the planet's centre at which the satellite is pulled apart. State explicitly which length you use for $\ell$ and justify the choice.

**(b)** Check the result numerically: evaluate the tidal acceleration difference and the satellite's own surface gravity at that distance and show that they agree.

**(c)** Show that $d$ does not depend on the satellite's radius at all. What would the disruption distance be for a satellite of the same size but half the density?

**(d)** What would be the speed and the period of the satellite's (hypothetical) circular orbit at the disruption distance?

<details><summary>Worked solution</summary>

**Route.** Compare the *gradient* of the planet's field across the satellite with the satellite's own surface gravity - the gravity that holds it together - and solve for the distance at which the two are equal.

**Step 1 - the disruption condition.** The satellite is held together by its own gravity at its surface, $g_{\text{self}} = Gm_s/R_s^2$ with $m_s = \tfrac43\pi R_s^3\rho_s$. The planet's field differs between the satellite's centre and its near-side surface point, which lies $R_s$ closer to the planet, so the tidal (differential) acceleration is $\Delta g \approx 2GM_pR_s/d^3$. Setting them equal,

$$\frac{2GM_pR_s}{d^3} = \frac{Gm_s}{R_s^2} \quad\Longrightarrow\quad d^3 = \frac{2M_pR_s^3}{m_s} = \frac{2M_pR_s^3}{\tfrac43\pi R_s^3\rho_s} = \frac{3M_p}{2\pi\rho_s},$$

$$d = \left(\frac{3M_p}{2\pi\rho_s}\right)^{1/3}.$$

Writing the planet's mean density $\rho_p = M_p/(\tfrac43\pi R_p^3) = 5514\ \mathrm{kg/m^3}$, this is the useful closed form

$$d = 2^{1/3}R_p\left(\frac{\rho_p}{\rho_s}\right)^{1/3} = 1.2599\,R_p\left(\frac{\rho_p}{\rho_s}\right)^{1/3}.$$

With $\rho_s = 2500\ \mathrm{kg/m^3}$: $d = 1.2599\times6.37\times10^6\times(5514/2500)^{1/3} = 1.0447\times10^{7}\ \mathrm{m} = 10\,447\ \mathrm{km}$, i.e. $1.640\,R_p$ from the centre (an altitude of $4077\ \mathrm{km}$ above the surface).

**Choice of length.** The course's estimate compares the field at a point $\ell$ *nearer* the planet with the field at the centre of the body, i.e. it is the near-side-relative-to-the-centre difference, so $\ell = R_s$. (Taking the full near-side-to-far-side difference, $\ell = 2R_s$, gives a distance larger by $2^{1/3} = 1.26$, namely $1.3162\times10^{7}\ \mathrm{m}$; the numerical prefactor depends on the failure criterion chosen, so the criterion has to be stated.)

**Step 2 - the numerical check.** The satellite's mass is $m_s = \tfrac43\pi(5.00\times10^5)^3\times2500 = 1.3090\times10^{21}\ \mathrm{kg}$, so at $d = 1.0447\times10^{7}\ \mathrm{m}$

$$\Delta g = \frac{2GM_pR_s}{d^3} = \frac{2\times3.9820\times10^{14}\times5.00\times10^{5}}{(1.0447\times10^{7})^3} = 0.3492\ \mathrm{m/s^2},$$

$$g_{\text{self}} = \frac{Gm_s}{R_s^2} = \frac{6.67\times10^{-11}\times1.3090\times10^{21}}{(5.00\times10^5)^2} = 0.3492\ \mathrm{m/s^2},$$

equal, as they must be at the critical distance ✓.

**Step 3 - the radius cancels.** $R_s$ appears only through $m_s = \tfrac43\pi R_s^3\rho_s$, so it cancels in $d^3 = 2M_pR_s^3/m_s$: a 1 m ball of the same density and a 1000 km moon of the same density break up at the *same* distance. What matters is the density contrast. For half the density, $\rho_s = 1250\ \mathrm{kg/m^3}$, the distance grows by $2^{1/3}$: $d' = 1.0447\times10^{7}\times1.2599 = 1.3162\times10^{7}\ \mathrm{m} = 13\,162\ \mathrm{km}$.

**Step 4 - the orbit at that distance.** $v = \sqrt{\mu/d} = \sqrt{3.9820\times10^{14}/1.0447\times10^{7}} = 6.174\times10^{3}\ \mathrm{m/s}$ and $T = 2\pi\sqrt{d^3/\mu} = 2\pi\sqrt{1.1402\times10^{21}/3.9820\times10^{14}} = 1.0632\times10^{4}\ \mathrm{s} = 2.95\ \mathrm{h}$.

**Verification.** $\ell/r = 5.00\times10^5/1.0447\times10^7 = 0.048 \ll 1$, so the tidal expansion is valid, and $d = 1.64\,R_p$ is well outside the planet, where the exterior field law applies.

**Final answer.** $d = \left(3M_p/2\pi\rho_s\right)^{1/3} = 1.2599\,R_p\left(\rho_p/\rho_s\right)^{1/3} = 1.0447\times10^{7}\ \mathrm{m}$ (10 447 km from the centre, $1.640\,R_p$), independent of $R_s$; half density gives $d' = 1.3162\times10^{7}\ \mathrm{m}$; at that distance $v = 6.17\ \mathrm{km/s}$ and $T = 2.95\ \mathrm{h}$.

**The trap.** Using the planet's field $GM_p/d^2$ instead of its gradient $2GM_p\ell/d^3$ turns a $1/d^3$ effect into a $1/d^2$ one and gives a completely different distance, and taking $\ell$ to be the satellite's diameter $2R_s$ instead of its radius changes the answer by $2^{1/3} = 1.26$. The self-gravity to compare with is the *surface* value $Gm_s/R_s^2$ - the central value $Gm_s/R_s^3$ is not a force. The density ratio, not the satellite's size, is what sets the disruption distance.

</details>

### 4. Hohmann transfer: the second burn is a speed-up

`gravitation/HQ-4` &middot; difficulty: hard

Concepts: circular orbital speed; vis-viva on a transfer ellipse; orbital energy and the two-burn budget; Hohmann transfer time

**Exam link.** Training set (December 2024) Q10 - orbital radius from an orbital period (Kepler's third law inverted); the flight time here uses the same third law

A satellite of mass $m$ starts in a circular orbit at altitude $400\ \mathrm{km}$ above the Earth's surface and must be moved to a circular orbit at the geostationary altitude, $h_{\text{geo}} = 3.578\times10^{7}\ \mathrm{m}$ above the surface. Use $M_\oplus = 5.97\times10^{24}\ \mathrm{kg}$, $R_\oplus = 6.37\times10^{6}\ \mathrm{m}$ and $G = 6.67\times10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}$. The two burns are instantaneous (impulsive) and the transfer ellipse touches both circular orbits.

**(a)** Find the orbital speed in each of the two circular orbits.

**(b)** Find the semi-major axis of the transfer ellipse and the speed of the satellite at each end of it.

**(c)** Find the two velocity increments and their total. What is the direction of the second burn, and which of the two increments is the larger?

**(d)** Find the time of flight.

**(e)** Show that the total energy that the two burns add to the satellite equals the increase in its total orbital energy.

<details><summary>Worked solution</summary>

**Route.** A Hohmann transfer is two burns joined by half an ellipse: use the circular speed at each radius, the vis-viva equation on the transfer ellipse for the two transfer speeds, and Kepler's third law with the transfer semi-major axis for the flight time.

**Step 1 - the circular orbits.** With $r_1 = R_\oplus + 4.00\times10^{5} = 6.77\times10^{6}\ \mathrm{m}$ and $r_2 = R_\oplus + 3.578\times10^{7} = 4.215\times10^{7}\ \mathrm{m}$, and $\mu = 3.9820\times10^{14}\ \mathrm{m^3/s^2}$,

$$v_1 = \sqrt{\frac{\mu}{r_1}} = 7.669\times10^{3}\ \mathrm{m/s},\qquad v_2 = \sqrt{\frac{\mu}{r_2}} = 3.074\times10^{3}\ \mathrm{m/s}.$$

Note that the high orbit is **slower**: $v_2 = 0.401\,v_1$.

**Step 2 - the transfer ellipse.** Its apsides are $r_1$ and $r_2$, so $a_t = (r_1+r_2)/2 = 2.446\times10^{7}\ \mathrm{m}$. The vis-viva relation $v^2 = \mu(2/r - 1/a_t)$ gives the two transfer speeds:

$$v_{t1} = \sqrt{\mu\left(\frac{2}{r_1}-\frac{1}{a_t}\right)} = 1.0068\times10^{4}\ \mathrm{m/s},\qquad v_{t2} = \sqrt{\mu\left(\frac{2}{r_2}-\frac{1}{a_t}\right)} = 1.617\times10^{3}\ \mathrm{m/s}.$$

**Step 3 - the two burns.** Both are prograde: $\Delta v_1 = v_{t1}-v_1 = 2.398\times10^{3}\ \mathrm{m/s}$ and $\Delta v_2 = v_2 - v_{t2} = 1.457\times10^{3}\ \mathrm{m/s}$, total $\Delta v = 3.855\ \mathrm{km/s}$. The **first** burn is the larger one for this transfer. The second burn is a **speed-up**, even though the satellite is moving more slowly in the final orbit than in the initial one: on the transfer ellipse it reaches apoapsis at only $1617\ \mathrm{m/s}$, far below the $3074\ \mathrm{m/s}$ needed for a circular orbit at that radius, so it must be accelerated prograde to circularise.

**Step 4 - the time of flight.** The satellite covers half of the transfer ellipse, so the flight time is half its period:

$$T_{\text{tr}} = \pi\sqrt{\frac{a_t^3}{\mu}} = \pi\sqrt{\frac{(2.446\times10^{7})^3}{3.9820\times10^{14}}} = 1.9045\times10^{4}\ \mathrm{s} = 5.29\ \mathrm{h}.$$

**Step 5 - the energy book-keeping.** The specific orbital energy of a circular orbit is $\varepsilon = -\mu/(2r)$, so the change between the two orbits is

$$\Delta\varepsilon = \frac{\mu}{2}\left(\frac{1}{r_1}-\frac{1}{r_2}\right) = 2.4685\times10^{7}\ \mathrm{J/kg}.$$

Each impulsive burn adds $\tfrac12(v_{\text{after}}^2 - v_{\text{before}}^2)$, so the two burns together add

$$\frac12(v_{t1}^2-v_1^2) + \frac12(v_2^2-v_{t2}^2) = \frac{\mu(r_2-r_1)}{2r_1(r_1+r_2)} + \frac{\mu(r_2-r_1)}{2r_2(r_1+r_2)} = \frac{\mu}{2}\left(\frac{1}{r_1}-\frac{1}{r_2}\right) = 2.4685\times10^{7}\ \mathrm{J/kg},$$

which is exactly $\Delta\varepsilon$ ✓. The energy budget closes to the last digit.

**Verification.** The transfer ellipse's periapsis is exactly $r_1$ and its apoapsis exactly $r_2$, so the transfer never dips below the initial orbit; and $v_{t2} = 1617\ \mathrm{m/s} \neq 0$ - the speed at apoapsis is tangential, not zero.

**Final answer.** $v_1 = 7.669\ \mathrm{km/s}$, $v_2 = 3.074\ \mathrm{km/s}$; transfer ellipse $a_t = 2.446\times10^{7}\ \mathrm{m}$ with $v_{t1} = 10.068\ \mathrm{km/s}$ and $v_{t2} = 1.617\ \mathrm{km/s}$; $\Delta v_1 = 2.398\ \mathrm{km/s}$ and $\Delta v_2 = 1.457\ \mathrm{km/s}$ (both prograde, the second is a speed-up), total $\Delta v = 3.855\ \mathrm{km/s}$; flight time $1.9045\times10^{4}\ \mathrm{s} = 5.29\ \mathrm{h}$; burn energy = orbital-energy increase $= 2.4685\times10^{7}\ \mathrm{J/kg}$.

**The trap.** The satellite is slower in the high circular orbit ($v_2 = 0.40\,v_1$), so students expect the second burn to be a braking burn. It is not: on the transfer ellipse the satellite reaches apoapsis at only $1617\ \mathrm{m/s}$, well below the $3074\ \mathrm{m/s}$ required for the circular orbit there, so the second burn is a prograde speed-up of $1.46\ \mathrm{km/s}$. The complementary error is to take the circular speed at each radius as the transfer speed, which would make the transfer ellipse a circle and the total $\Delta v$ appear to be zero.

</details>

---

## Thermodynamics

`thermodynamics` &mdash; 5 questions

### 1. The Otto cycle: compression ratio, efficiency and the Carnot ceiling

`thermodynamics/HQ-1` &middot; difficulty: hard

Concepts: reversible adiabatic relations pV^gamma = const and TV^(gamma-1) = const; first law over a cycle: Q_net = W_net since Delta E_int = 0; Otto-cycle efficiency as a function of compression ratio; Carnot efficiency bound between two reservoir temperatures; sign convention Delta E_int = Q - W with W = work done by the gas

**Exam link.** Dec 2025 Q15 — reading a pV cycle: state-function change over a cycle, signs of heat and work on each leg (the same leg-by-leg bookkeeping used here)

A diatomic ideal gas ($n = 0.050\ \mathrm{mol}$, $\gamma = C_p/C_V = 1.40$, hence $C_V = \tfrac52 R$) is taken around an Otto cycle idealised as two reversible adiabats and two isochores, traversed clockwise on a p–V diagram:

- A $\rightarrow$ B: reversible adiabatic compression from $V_A$ to $V_B = V_A/8$ (compression ratio $r = 8$).
- B $\rightarrow$ C: isochoric heat addition; the temperature rises to $T_C = 2200\ \mathrm{K}$.
- C $\rightarrow$ D: reversible adiabatic expansion back to $V_D = V_A$.
- D $\rightarrow$ A: isochoric heat rejection back to $T_A = 300\ \mathrm{K}$.

State A is fixed at $T_A = 300\ \mathrm{K}$. In words: on the p–V diagram the cycle is a clockwise loop with two vertical isochores and two steep adiabats connecting them.

Use the course convention $\Delta E_{\mathrm{int}} = Q - W$, where $W$ is the work done **by** the gas (expansion: $W > 0$; compression: $W < 0$).

**(a)** Find $T_B$ and $T_D$.

**(b)** Find the heat transferred on B $\rightarrow$ C and on D $\rightarrow$ A, with signs, and state how much heat is rejected.

**(c)** Find the net work per cycle and the efficiency $e = W_{\mathrm{net}}/Q_{\mathrm{in}}$; verify $e = 1 - r^{1-\gamma}$.

**(d)** Compare with the Carnot efficiency between $T_C$ and $T_A$, and explain why the Otto cycle cannot reach it although its maximum and minimum temperatures equal the Carnot reservoir temperatures.

<details><summary>Worked solution</summary>

**Route.** Use $TV^{\gamma-1} = \mathrm{const}$ on the reversible adiabats, $\Delta E_{\mathrm{int}} = nC_V\Delta T$ for an ideal gas (a state function), and the first law $\Delta E_{\mathrm{int}} = Q - W$ leg by leg. Over the full cycle $\Delta E_{\mathrm{int}} = 0$, so $Q_{\mathrm{net}} = W_{\mathrm{net}}$ — that is the closure check.

$T_B = T_A r^{\gamma-1} = 300\cdot 8^{0.4} = 689\ \mathrm{K}$, and $T_D = T_C r^{1-\gamma} = 2200\cdot 8^{-0.4} = 958\ \mathrm{K}$.

The isochoric legs do no work: $Q_{BC} = nC_V(T_C - T_B) = 0.050\cdot\tfrac52\cdot 8.314\cdot(2200 - 689) = +1.57\ \mathrm{kJ}$, and $Q_{DA} = nC_V(T_A - T_D) = -0.683\ \mathrm{kJ}$, i.e. $0.683\ \mathrm{kJ}$ is rejected.

The adiabatic legs have $Q = 0$, so $W = -\Delta E_{\mathrm{int}}$: $W_{AB} = -nC_V(T_B - T_A) = -0.405\ \mathrm{kJ}$ (work done on the gas) and $W_{CD} = -nC_V(T_D - T_C) = +1.29\ \mathrm{kJ}$ (work done by the gas). Hence $W_{\mathrm{net}} = 0.887\ \mathrm{kJ}$. Check: $Q_{BC} + Q_{DA} = 1.570 - 0.683 = 0.887\ \mathrm{kJ} = W_{\mathrm{net}}$ ✓. Efficiency: $e = 0.887/1.570 = 0.565 = 56.5\%$, and $1 - 8^{1-1.40} = 0.565$ ✓.

$e_C(2200\ \mathrm{K}, 300\ \mathrm{K}) = 1 - 300/2200 = 0.864 = 86.4\%$. The Otto cycle stays below it because heat is added at constant volume while the gas warms from $T_B$ to $T_C$ (and rejected while it cools from $T_D$ to $T_A$) — not isothermally at two fixed reservoir temperatures — so the Carnot equality conditions are not met.

Validity: ideal gas, constant $\gamma$, reversible (quasi-static and frictionless) adiabatic legs.

**Final answer.** $T_B = 689\ \mathrm{K}$, $T_D = 958\ \mathrm{K}$; $Q_{BC} = +1.57\ \mathrm{kJ}$, $Q_{DA} = -0.683\ \mathrm{kJ}$ ($0.683\ \mathrm{kJ}$ rejected); $W_{\mathrm{net}} = +0.887\ \mathrm{kJ}$ per cycle; $e = 56.5\%$, versus Carnot $e_C = 86.4\%$ between 2200 K and 300 K.

**The trap.** Quoting $e_C = 1 - T_A/T_C = 86.4\%$ as the cycle's efficiency: the Carnot formula assumes heat exchange only at the two reservoir temperatures, whereas here heat is added and rejected over temperature ranges at constant volume, so $e_{\mathrm{Otto}} < e_C$. Secondary trap: signs — compression work and rejected heat are negative under $\Delta E_{\mathrm{int}} = Q - W$ with $W$ = work done by the gas.

</details>

### 2. Ice and water in an insulated jug: final temperature and the entropy of the universe

`thermodynamics/HQ-2` &middot; difficulty: hard

Concepts: calorimetry with a phase change: sensible heat plus latent heat; equilibrium temperature from an energy balance with a check that the assumed final phase is right; entropy change as a state function: $mc\ln(T_2/T_1)$ and $mL/T$ along a reversible path; entropy of the universe and the second law: $\Delta S_{\mathrm{univ}} \ge 0$; kelvin required inside logarithms and in $Q/T$

**Exam link.** Dec 2024 Q18 — entropy of gas, surroundings and universe (the same $\Delta S_{\mathrm{univ}} = \Delta S_{\mathrm{sys}} + \Delta S_{\mathrm{surr}}$ bookkeeping, here for irreversible mixing with a phase change)

0.400 kg of water at 80.0 °C is poured onto 0.200 kg of ice at 0.00 °C in an insulated, rigid container; neglect the container's heat capacity. Take $c_w = 4186\ \mathrm{J/(kg\cdot K)}$ and $L_f = 334\ \mathrm{kJ/kg}$ for water.

Use $T$ in kelvin everywhere an absolute temperature appears.

**(a)** Show whether all the ice melts, and find the final temperature $T_f$.

**(b)** Find the entropy change of the ice, of the original water, and of the universe. Say which parts of the calculation use a reversible path even though the actual mixing is irreversible.

**(c)** Decide from the sign of $\Delta S_{\mathrm{univ}}$ whether the process is allowed, and comment on the asymmetry: the water's entropy decreases while the universe's increases.

<details><summary>Worked solution</summary>

**Route.** First the energy balance (calorimetry) to fix the final state; then entropy as a state function — each body's $\Delta S$ is evaluated along a convenient reversible path between the same end states, while the actual process is irreversible.

Step 1 — does all the ice melt? Cooling the water to 0 °C releases $m_w c_w(80\,\mathrm{K}) = 0.400\cdot 4186\cdot 80 = 134\ \mathrm{kJ}$; melting all the ice needs $m_i L_f = 0.200\cdot 334 = 66.8\ \mathrm{kJ}$. Since $134 > 66.8$ kJ, all the ice melts and the final state is liquid water at $T_f > 273.15\ \mathrm{K}$.

Step 2 — final temperature: $m_w c_w(T_h - T_f) = m_i L_f + m_i c_w(T_f - T_i)$, so $T_f = \frac{m_w c_w T_h + m_i c_w T_i - m_i L_f}{(m_w + m_i)c_w} = 299.9\ \mathrm{K} = 26.7\ {}^\circ\mathrm{C}$.

Step 3 — entropy. The ice first melts at 273.15 K and then warms as water: $\Delta S_i = \frac{m_i L_f}{273.15} + m_i c_w\ln\frac{T_f}{273.15} = \frac{66800}{273.15} + 0.200\cdot 4186\cdot\ln\frac{299.9}{273.15} = +323\ \mathrm{J/K}$. The original water: $\Delta S_w = m_w c_w\ln\frac{T_f}{T_h} = 0.400\cdot 4186\cdot\ln\frac{299.9}{353.15} = -274\ \mathrm{J/K}$. The reversible-path point: the ice actually melts irreversibly in contact with warmer water, but entropy is a state function, so the reversible path (melt at 273.15 K, then warm reversibly) gives the same $\Delta S_i$.

Step 4 — $\Delta S_{\mathrm{univ}} = 323 - 274 = +49\ \mathrm{J/K} > 0$: allowed and irreversible, as the second law requires for spontaneous heat flow from hot to cold.

Validity: constant $c_w$, no heat loss to container or surroundings, all ice melted (checked in step 1), kelvin inside the logarithms.

**Final answer.** All the ice melts; $T_f = 299.9\ \mathrm{K}$ (26.7 °C); $\Delta S_{\mathrm{ice}} = +323\ \mathrm{J/K}$, $\Delta S_{\mathrm{water}} = -274\ \mathrm{J/K}$, $\Delta S_{\mathrm{univ}} = +49\ \mathrm{J/K} > 0$ (irreversible but allowed).

**The trap.** Evaluating $\Delta S = Q/T$ with one temperature for a body that changes temperature (the water cooling from 80 °C to 26.7 °C needs $\ln(T_f/T_h)$; using $T_h$ or $T_f$ gives $-253$ or $-297\ \mathrm{J/K}$ instead of $-274\ \mathrm{J/K}$), entering Celsius inside a logarithm, and forgetting the latent-heat term $m_i L_f/T_{\mathrm{melt}}$ for the ice. A body's entropy may decrease here — only $\Delta S_{\mathrm{univ}}$ must be non-negative.

</details>

### 3. Two engines in cascade: efficiency composition, entropy generation and the reversible ceiling

`thermodynamics/HQ-3` &middot; difficulty: hard

Concepts: cascade composition of efficiencies: $e_{\mathrm{total}} = 1 - (1-e_1)(1-e_2)$, not $e_1 + e_2$; first law over a cycle for each engine stage, $W = Q_{\mathrm{in}} - Q_{\mathrm{out}}$, with all heat as magnitudes; entropy balance per stage and for the composite: $S_{\mathrm{gen}} = \sum Q_{\mathrm{out}}/T - \sum Q_{\mathrm{in}}/T$; Carnot ceiling between the extreme reservoirs, $e_C = 1 - T_c/T_h$, and the lost work $T_c S_{\mathrm{gen}}$; a cascade of reversible stages attains the extreme-reservoir Carnot limit for any intermediate temperature

**Exam link.** Dec 2024 Q16 — two heat engines coupled in cascade: total work over total heat input, with the trap of adding the individual efficiencies

Two heat engines are coupled in cascade between three reservoirs:

- a hot reservoir at $T_h = 1000\ \mathrm{K}$;
- an intermediate reservoir at $T_m = 450\ \mathrm{K}$;
- a cold reservoir at $T_c = 250\ \mathrm{K}$.

Engine 1 runs between the hot and the intermediate reservoir. During one cycle it absorbs $Q_h = 1000\ \mathrm{J}$ from the hot reservoir and rejects $Q_{c1} = 500\ \mathrm{J}$ to the intermediate reservoir.

Engine 2 runs between the intermediate and the cold reservoir and is driven entirely by that waste heat: in one cycle it absorbs the $500\ \mathrm{J}$ that engine 1 rejects and rejects $Q_{c2} = 300\ \mathrm{J}$ to the cold reservoir.

Use the course sign convention $\Delta E_{\mathrm{int}} = Q - W$, with $W$ the work done **by** the working substance; over a complete cycle $\Delta E_{\mathrm{int}} = 0$, so $W = Q_{\mathrm{in}} - Q_{\mathrm{out}}$ for each stage. All heat quantities are positive magnitudes, every temperature is in kelvin, and each reservoir is large enough that its temperature does not change during a cycle.

In words: the two engines sit in a chain — engine 1 takes heat from the 1000 K reservoir, throws half of it into the 450 K reservoir, and engine 2 takes that 500 J and rejects 300 J of it into the 250 K reservoir; both engines deliver their work to the same output shaft.

**(a)** Find the work and the efficiency of each engine, then the total work delivered and the overall efficiency of the cascade. Show that the cascade efficiency follows the composition rule $e_{\mathrm{total}} = 1 - (1-e_1)(1-e_2)$, and explain why adding the two efficiencies ($0.50 + 0.40 = 0.90$) is the wrong path.

**(b)** Write the entropy balance of engine 1, of engine 2 and of the whole cascade (entropy generated = entropy discharged to the reservoirs minus entropy taken from them; the cascade's external exchanges are only with the 1000 K and 250 K reservoirs). Give the total entropy generated, in $\mathrm{J/K}$, and check that the two routes to it agree.

**(c)** What is the largest total work this cascade could deliver for the same $1000\ \mathrm{J}$ taken from the 1000 K reservoir? By how much does the actual cascade fall short, and show that the shortfall equals $T_c S_{\mathrm{gen}}$.

**(d)** Show that each stage obeys its own Carnot bound ($e_1 \le 1 - T_m/T_h$, $e_2 \le 1 - T_c/T_m$). Then show that a cascade of two *reversible* stages would attain exactly the single-engine ceiling $1 - T_c/T_h$ between the extreme reservoirs, whatever the intermediate temperature is. So what does the intermediate reservoir itself cost the cascade, and what would have to change for the actual cascade to reach that ceiling?

<details><summary>Worked solution</summary>

**Route.** Work per stage from the first law over a cycle ($W = Q_{\mathrm{in}} - Q_{\mathrm{out}}$), efficiency from $W/Q_{\mathrm{in}}$; the cascade's efficiency must be formed from the *total* heat drawn from the outside world and the *total* work delivered. Entropy from the reservoir balance $S_{\mathrm{gen}} = \sum Q_{\mathrm{out}}/T - \sum Q_{\mathrm{in}}/T$, then compare the cascade with the Carnot ceiling of the extreme reservoirs.

**(a)** Engine 1: $W_1 = 1000 - 500 = 500\ \mathrm{J}$, $e_1 = 500/1000 = 0.50$. Engine 2: $W_2 = 500 - 300 = 200\ \mathrm{J}$, $e_2 = 200/500 = 0.40$. Total work $W = 500 + 200 = 700\ \mathrm{J}$. Only engine 1 draws heat from outside the cascade, so the total heat input is $1000\ \mathrm{J}$ and $e_{\mathrm{total}} = 700/1000 = 0.700$. Composition: what escapes the chain is $Q_{c2} = Q_h(1-e_1)(1-e_2)$, hence $e_{\mathrm{total}} = 1 - Q_{c2}/Q_h = 1 - (1-e_1)(1-e_2) = 1 - 0.50\cdot 0.60 = 0.700$ ✓. The sum $0.50 + 0.40 = 0.90$ cannot be done: the two engines do not each get $1000\ \mathrm{J}$ of input. Engine 2's input is engine 1's *waste*, so its 40 % acts on 500 J, not on 1000 J, and the composite's heat input is the 1000 J drawn from the hot reservoir alone.

**(b)** Engine 1 takes 1000 J at 1000 K and discharges 500 J at 450 K: $S_{\mathrm{gen},1} = 500/450 - 1000/1000 = 1.1111 - 1.0000 = +0.1111\ \mathrm{J/K}$. Engine 2 takes 500 J at 450 K and discharges 300 J at 250 K: $S_{\mathrm{gen},2} = 300/250 - 500/450 = 1.2000 - 1.1111 = +0.0889\ \mathrm{J/K}$. Composite: the intermediate reservoir is internal to the cascade, so the external exchanges are 1000 J taken from the 1000 K reservoir and 300 J discharged into the 250 K reservoir, giving $S_{\mathrm{gen,total}} = 300/250 - 1000/1000 = +0.2000\ \mathrm{J/K}$, exactly $0.1111 + 0.0889$ ✓. The intermediate reservoir takes in and gives out the same entropy ($500/450$), so it contributes nothing to the generation.

**(c)** Between the extremes the reversible ceiling is $e_C = 1 - T_c/T_h = 1 - 250/1000 = 0.750$, so $W_{\max} = 1000 \times 0.750 = 750\ \mathrm{J}$. The cascade delivers 700 J and therefore falls $50\ \mathrm{J}$ short. Referenced to the cold reservoir, the lost work is $T_c S_{\mathrm{gen}} = 250\ \mathrm{K} \times 0.2000\ \mathrm{J/K} = 50\ \mathrm{J}$ ✓ — exactly the shortfall.

**(d)** Stage bounds: $1 - T_m/T_h = 1 - 450/1000 = 0.550 \ge e_1 = 0.50$ ✓ and $1 - T_c/T_m = 1 - 250/450 = 0.4444 \ge e_2 = 0.40$ ✓. Now put both stages at their Carnot limits: $e_{\mathrm{total}} = 1 - (1-e_1)(1-e_2) = 1 - (T_m/T_h)(T_c/T_m) = 1 - T_c/T_h = 0.750$, the single-engine ceiling and independent of $T_m$. The intermediate reservoir therefore costs nothing by itself; the whole 50 J gap is the irreversibility of the two stages ($S_{\mathrm{gen}} = 0.2000\ \mathrm{J/K}$), and what that irreversibility looks like in the heat flows is that engine 1 discharges $500\ \mathrm{J}$ where a reversible stage would discharge $Q_h T_m/T_h = 450\ \mathrm{J}$, and engine 2 then discharges $300\ \mathrm{J}$ where it would discharge $450 \times T_c/T_m = 250\ \mathrm{J}$. To reach the ceiling the cascade would have to run both stages reversibly, giving $W_1 = 550\ \mathrm{J}$, $W_2 = 200\ \mathrm{J}$ and $W = 750\ \mathrm{J}$ — the given heat flows are themselves the fingerprint of the irreversibility.

Validity: the first law over each complete cycle, a fixed temperature for each reservoir, and kelvin in every Carnot ratio.

**Final answer.** $W_1 = 500\ \mathrm{J}$ with $e_1 = 0.50$; $W_2 = 200\ \mathrm{J}$ with $e_2 = 0.40$; total work $W = 700\ \mathrm{J}$ and $e_{\mathrm{total}} = 0.700 = 1 - (1-e_1)(1-e_2)$ (not $0.90$); $S_{\mathrm{gen}} = +0.1111$ and $+0.0889\ \mathrm{J/K}$ per stage, $+0.2000\ \mathrm{J/K}$ for the cascade; Carnot ceiling between 1000 K and 250 K is $e_C = 0.750 \Rightarrow W_{\max} = 750\ \mathrm{J}$, a shortfall of $50\ \mathrm{J} = T_c S_{\mathrm{gen}}$.

**The trap.** Adding the two stage efficiencies ($0.50 + 0.40 = 0.90$): engine 2 does not receive the full $1000\ \mathrm{J}$, only engine 1's $500\ \mathrm{J}$ of waste heat, so the stages compose as $e_{\mathrm{total}} = 1 - (1-e_1)(1-e_2) = 0.70$ and the composite's heat input is the $1000\ \mathrm{J}$ drawn from the hot reservoir alone. Second trap: computing $e_2 = 200/1000$ by dividing by the heat taken from the hot reservoir instead of by the $500\ \mathrm{J}$ engine 2 actually receives. Third trap: inserting °C into $1 - T_c/T_h$ — the Carnot ratios need kelvin.

</details>

### 4. One straight line on a p–V diagram: work, heat and path dependence

`thermodynamics/HQ-4` &middot; difficulty: hard

Concepts: work as the signed area under a p–V path, $W = \int p\,dV$ (quasi-static path required); trapezoid work for a straight p–V segment; first law $\Delta E_{\mathrm{int}} = Q - W$ with $W$ = work done by the gas; internal energy is a state function; heat and work are path-dependent; the adiabatic relation $pV^\gamma = \mathrm{const}$ requires a reversible adiabat

**Exam link.** Dec 2024 Q14 — work and heat along each leg of a pV cycle (sign discipline per segment, compression means work done on the gas)

0.300 mol of a diatomic ideal gas ($C_V = \tfrac52 R$, $C_p = \tfrac72 R$, $\gamma = 1.40$) is taken quasi-statically along a straight line on a p–V diagram from state 1, $(p_1, V_1) = (4.00\times 10^5\ \mathrm{Pa},\ 2.00\times 10^{-3}\ \mathrm{m^3})$, to state 2, $(p_2, V_2) = (1.00\times 10^5\ \mathrm{Pa},\ 6.00\times 10^{-3}\ \mathrm{m^3})$ — an expansion. In words: on the p–V diagram the path is a single straight segment sloping downwards; the work is the area under that segment.

Use $\Delta E_{\mathrm{int}} = Q - W$ with $W$ = work done **by** the gas.

**(a)** Find $T_1$ and $T_2$, the work $W_{12}$, $\Delta E_{\mathrm{int},12}$ and the heat $Q_{12}$.

**(b)** Now connect the same two states by a different path: 1 $\rightarrow$ a isochoric cooling at $V_1$ from $p_1$ to $p_2$, then a $\rightarrow$ 2 isobaric expansion at $p_2$ from $V_1$ to $V_2$. Find $W$, $Q$ and $\Delta E_{\mathrm{int}}$ for this path and compare with (a).

**(c)** Could the straight line of (a) be an adiabat? Justify with numbers.

<details><summary>Worked solution</summary>

**Route.** The work is the signed area under the actual path ($W = \int p\,dV$, valid because the path is quasi-static, so the gas pressure equals the plotted pressure at every point). $\Delta E_{\mathrm{int}}$ is a state function: identical for both paths. The first law then gives $Q$ on each path.

Temperatures: $T_1 = p_1V_1/(nR) = 321\ \mathrm{K}$, $T_2 = p_2V_2/(nR) = 241\ \mathrm{K}$.

(a) Straight line: $W_{12} = \tfrac12(p_1 + p_2)(V_2 - V_1) = \tfrac12(5.00\times 10^5)(4.00\times 10^{-3}) = +1000\ \mathrm{J}$ (expansion, so positive). $\Delta E_{\mathrm{int}} = nC_V(T_2 - T_1) = \tfrac52(p_2V_2 - p_1V_1) = \tfrac52(600 - 800)\ \mathrm{J} = -500\ \mathrm{J}$. First law: $Q = \Delta E_{\mathrm{int}} + W = -500 + 1000 = +500\ \mathrm{J}$ — heat is absorbed.

(b) L-shaped path: 1 $\rightarrow$ a isochoric: $W_{1a} = 0$, $Q_{1a} = \Delta E_{1a} = \tfrac52(p_2V_1 - p_1V_1) = \tfrac52(200 - 800)\ \mathrm{J} = -1500\ \mathrm{J}$. a $\rightarrow$ 2 isobaric: $W_{a2} = p_2(V_2 - V_1) = +400\ \mathrm{J}$, $Q_{a2} = nC_p(T_2 - T_a) = \tfrac72(p_2V_2 - p_2V_1) = \tfrac72(600 - 200)\ \mathrm{J} = +1400\ \mathrm{J}$. Totals: $W = +400\ \mathrm{J}$, $Q = -100\ \mathrm{J}$, $\Delta E_{\mathrm{int}} = Q - W = -500\ \mathrm{J}$ — same end states, same $\Delta E_{\mathrm{int}}$, different work and heat: work and heat are path quantities.

(c) No. $Q_{12} = +500\ \mathrm{J} \neq 0$, so heat must be exchanged; also $p_2V_2^\gamma/(p_1V_1^\gamma) = 1.16 \neq 1$, so the end states are not on one adiabat. That relation requires a **reversible** adiabatic path anyway.

Validity: ideal gas, constant heat capacities, quasi-static path.

**Final answer.** $T_1 = 321\ \mathrm{K}$, $T_2 = 241\ \mathrm{K}$; straight path: $W = +1000\ \mathrm{J}$, $\Delta E_{\mathrm{int}} = -500\ \mathrm{J}$, $Q = +500\ \mathrm{J}$; L-shaped path: $W = +400\ \mathrm{J}$, $Q = -100\ \mathrm{J}$, same $\Delta E_{\mathrm{int}} = -500\ \mathrm{J}$; not an adiabat ($Q \neq 0$, $p_2V_2^\gamma/(p_1V_1^\gamma) = 1.16 \neq 1$).

**The trap.** Computing the work on the straight path as $p\Delta V$ with a single endpoint pressure ($p_1\Delta V = +1600\ \mathrm{J}$ or $p_2\Delta V = +400\ \mathrm{J}$) instead of the trapezoid area $\tfrac12(p_1+p_2)\Delta V = +1000\ \mathrm{J}$, and concluding from that that $Q$ is fixed by the end states — $Q$ is path-dependent ($+500\ \mathrm{J}$ versus $-100\ \mathrm{J}$), while $\Delta E_{\mathrm{int}}$ is not.

</details>

### 5. Free expansion into vacuum: temperature unchanged, entropy increased

`thermodynamics/HQ-5` &middot; difficulty: hard

Concepts: first law for free expansion: $Q = W = 0$, so $\Delta E_{\mathrm{int}} = 0$; ideal-gas internal energy depends on temperature alone; entropy of isothermal expansion $\Delta S = nR\ln(V_2/V_1)$ via a reversible path (entropy is a state function); second law: $\Delta S_{\mathrm{univ}} > 0$ for an irreversible process; $pV^\gamma = \mathrm{const}$ requires a reversible adiabat; it fails for free expansion

**Exam link.** Training set (December 2024) Q14 — entropy change of an ideal gas in an isothermal process, $\Delta S = nR\ln(V_f/V_i)$ (the same state-function method, here applied to free expansion)

0.800 mol of a monatomic ideal gas (argon, $M = 39.9\ \mathrm{g/mol}$) at $T_1 = 300\ \mathrm{K}$ occupies half ($V_1 = 20.0\ \mathrm{L}$) of a rigid, insulated container of total volume $V_2 = 40.0\ \mathrm{L}$; the other half is evacuated. A partition between the halves is removed and the gas expands freely into the vacuum.

Use $\Delta E_{\mathrm{int}} = Q - W$ with $W$ = work done **by** the gas.

**(a)** Find $Q$, $W$ and the final temperature $T_2$.

**(b)** Find the final pressure $p_2$ and compare with $p_1$.

**(c)** Find the entropy change of the gas, of the surroundings and of the universe, and state whether the process is allowed. Give the rms speed of the molecules before and after.

**(d)** Explain why the relation $TV^{\gamma-1} = \mathrm{const}$ (or $pV^\gamma = \mathrm{const}$) must not be used here, and why $\Delta S = Q/T = 0$ is not the entropy change of the gas.

<details><summary>Worked solution</summary>

**Route.** Free expansion means expansion against zero external pressure; combine the first law with the ideal-gas property that $E_{\mathrm{int}}$ depends on temperature alone, then compute the entropy as a state function along a reversible path between the same end states.

(a) The container is insulated: $Q = 0$. The gas pushes against a vacuum, so $p_{\mathrm{ext}} = 0$ and $W = \int p_{\mathrm{ext}}\,dV = 0$. Hence $\Delta E_{\mathrm{int}} = 0$, and for an ideal gas $E_{\mathrm{int}}$ depends on temperature alone, so $T_2 = T_1 = 300\ \mathrm{K}$.

(b) $p_1 = nRT_1/V_1 = (0.800\cdot 8.314\cdot 300)/0.0200 = 99.8\ \mathrm{kPa}$; $p_2 = nRT_2/V_2 = 49.9\ \mathrm{kPa} = p_1/2$ (Boyle's law at fixed $T$, as expected for the end states).

(c) Entropy is a state function, so evaluate it along a reversible isothermal expansion at 300 K from 20.0 L to 40.0 L: $\Delta S_{\mathrm{gas}} = nR\ln(V_2/V_1) = 0.800\cdot 8.314\cdot\ln 2 = +4.61\ \mathrm{J/K}$. The surroundings exchange no heat and undergo no change: $\Delta S_{\mathrm{surr}} = 0$. Therefore $\Delta S_{\mathrm{univ}} = +4.61\ \mathrm{J/K} > 0$: irreversible but allowed — entropy is created inside the gas. Microscopically, $T$ is unchanged so $\tfrac12 m\langle v^2\rangle = \tfrac32 k_B T$ and $v_{\mathrm{rms}} = \sqrt{3RT/M} = 433\ \mathrm{m/s}$ both before and after; the entropy rises because the molecules now access twice the volume (more microstates).

(d) $TV^{\gamma-1} = \mathrm{const}$ requires a **reversible** adiabatic path. Here $Q = W = 0$ but the process is irreversible: during the expansion the gas pressure is not equal to an external pressure ($p_{\mathrm{ext}} = 0$), so $pV^\gamma = \mathrm{const}$ fails — numerically $p_2V_2^\gamma/(p_1V_1^\gamma) = 2^{\gamma-1} = 2^{2/3} \approx 1.59 \neq 1$ for a monatomic gas ($\gamma = 5/3$), so the two end states do not lie on a single reversible adiabat — while $T$ stays fixed. Likewise $\Delta S \neq Q/T$: $Q/T$ applies to a reversible isothermal transfer; the actual path is irreversible, which is why $\Delta S_{\mathrm{gas}} = +4.61\ \mathrm{J/K}$ even though $Q = 0$.

Validity: ideal gas (internal energy a function of $T$ only), rigid container (no boundary work of any kind), perfect insulation ($Q = 0$).

**Final answer.** $Q = W = 0$, $T_2 = 300\ \mathrm{K}$; $p_2 = 49.9\ \mathrm{kPa} = p_1/2$; $\Delta S_{\mathrm{gas}} = +4.61\ \mathrm{J/K}$, $\Delta S_{\mathrm{surr}} = 0$, $\Delta S_{\mathrm{univ}} = +4.61\ \mathrm{J/K} > 0$ (irreversible, allowed); $v_{\mathrm{rms}} = 433\ \mathrm{m/s}$ before and after.

**The trap.** Applying $TV^{\gamma-1} = \mathrm{const}$ (it would wrongly predict cooling to about 189 K) or $pV^\gamma = \mathrm{const}$ — both require a reversible adiabat; free expansion is irreversible with $p_{\mathrm{ext}} = 0$. And '$Q = 0 \Rightarrow \Delta S = 0$' confuses the actual irreversible path with the reversible isothermal path ($\Delta S = nR\ln(V_2/V_1)$) that must be used because entropy is a state function.

</details>

---

## Heat Pumps and Refrigerators

`heat-pumps` &mdash; 5 questions

### 1. Heat pump on a cold day: COP duality, Carnot ceiling and lost work

`heat-pumps/HQ-1` &middot; difficulty: hard

Concepts: energy balance of a cyclic machine $Q_h = Q_c + W$ with the all-positive sign convention; heat-pump and refrigerator COPs: $K_P = Q_h/W$, $K_R = Q_c/W$, $K_P = K_R + 1$; Carnot bounds $K_{P,C} = T_h/(T_h - T_c)$, $K_{R,C} = T_c/(T_h - T_c)$, $T$ in kelvin; fraction of Carnot reached by a real machine; lost work $T_c\,\dot S_{gen}$; kelvin versus Celsius inside Carnot ratios

**Exam link.** December 2024 Q13 — a real machine's COP measured against its Carnot bound as a percentage; here the same comparison is applied to a heat pump, with the $K_P = K_R + 1$ duality and the lost-work check added

A heat pump keeps a house supplied at $35.0\,{}^{\circ}\mathrm{C}$ while it is $-10.0\,{}^{\circ}\mathrm{C}$ outdoors. It delivers $\dot Q_h = 8.00\ \mathrm{kW}$ of heat to the house and draws $\dot W = 2.20\ \mathrm{kW}$ of electrical power. Model it as a steady cyclic machine between two reservoirs, with every heat and work rate a positive magnitude: $W$ is supplied to the machine, $Q_c$ is removed from the cold reservoir (outdoor air) and $Q_h$ is delivered to the hot reservoir (the house).

In words, the diagram is: cold reservoir at $T_c$ on the left, hot reservoir at $T_h$ on the right, work $W$ flowing into the machine, heat $Q_c$ leaving the cold side and heat $Q_h$ entering the hot side.

Validity conditions: the machine runs a steady cycle (the working fluid returns to its initial state), the reservoirs are large enough that their temperatures do not change during a cycle, and all powers are in consistent units (here kW). Use absolute temperatures (kelvin) in every Carnot expression.

**(a)** Find $K_P = \dot Q_h/\dot W$, then $\dot Q_c = \dot Q_h - \dot W$ and $K_R = \dot Q_c/\dot W$. Check $K_P = K_R + 1$ explicitly.

**(b)** Find the Carnot bounds $K_{P,C} = T_h/(T_h - T_c)$ and $K_{R,C} = T_c/(T_h - T_c)$ between the same reservoirs, and the fraction of each bound the real machine reaches. Is the device physically possible?

**(c)** How much power would a Carnot heat pump need for the same $8.00\ \mathrm{kW}$ heat delivery, and how much extra power does the real machine use? Verify that the extra power equals $T_c\,\dot S_{gen}$ with $\dot S_{gen} = \dot Q_h/T_h - \dot Q_c/T_c$ (powers in kW, temperatures in kelvin, so $\dot S_{gen}$ in kW/K).

**(d)** Say exactly what goes wrong if $-10.0\,{}^{\circ}\mathrm{C}$ and $35.0\,{}^{\circ}\mathrm{C}$ are inserted directly as the temperatures in the Carnot ratios.

<details><summary>Worked solution</summary>

**Route.** Apply the definitions to the same cycle numbers, then test them against the Carnot ceiling. The sign convention is all-positive magnitudes: $W > 0$ is supplied to the machine and $Q_h = Q_c + W$. Temperatures enter Carnot formulas in kelvin.

Temperatures: $T_h = 35.0 + 273.15 = 308.15\ \mathrm{K}$, $T_c = -10.0 + 273.15 = 263.15\ \mathrm{K}$, lift $T_h - T_c = 45.00\ \mathrm{K}$. This difference is the same in kelvin and °C, but the absolute temperatures are not.

**(a)** $K_P = 8.00/2.20 = 3.64$ (more precisely 3.636). $\dot Q_c = 8.00 - 2.20 = 5.80\ \mathrm{kW}$. $K_R = 5.80/2.20 = 2.64$ (precisely 2.636). Check: $K_R + 1 = 2.636 + 1 = 3.636 = K_P$ ✓ — the heat pump delivers the whole heat lifted from outdoors plus the one unit of work it was given, so its COP exceeds the refrigerator COP of the same machine by exactly 1.

**(b)** $K_{P,C} = 308.15/45.00 = 6.85$; $K_{R,C} = 263.15/45.00 = 5.85$. Fractions of Carnot: $3.636/6.848 = 53.1\%$ for the heat pump and $2.636/5.848 = 45.1\%$ for the refrigerator. Both are below 1, so the machine sits below the reversible ceiling and is physically possible. A real machine must fall short of Carnot: any irreversibility — compressor losses, the throttling valve, heat transfer across a finite temperature difference — generates entropy and pushes the COP below the bound (this course's rule of thumb is about half).

**(c)** Carnot power for the same heat delivery: $\dot W_C = \dot Q_h/K_{P,C} = 8.00/6.848 = 1.17\ \mathrm{kW}$. Extra real power: $2.20 - 1.17 = 1.03\ \mathrm{kW}$. Entropy generation rate: $\dot S_{gen} = \dot Q_h/T_h - \dot Q_c/T_c = 8.00/308.15 - 5.80/263.15 = 3.92\times10^{-3}\ \mathrm{kW/K}$. Then $T_c\,\dot S_{gen} = 263.15 \times 3.92\times10^{-3}\ \mathrm{kW/K} = 1.03\ \mathrm{kW}$ ✓ — the extra power is exactly the lost work (Gouy–Stodola), the price of irreversibility referenced to the cold-reservoir temperature.

**(d)** Inserting the Celsius values directly gives $K_{P,C} = 35/(35 - (-10)) = 35/45 = 0.778 < 1$, impossible for a heat pump since $K_P = \dot Q_h/\dot W = (\dot Q_c + \dot W)/\dot W > 1$ always; and $K_{R,C} = -10/45 = -0.222 < 0$, impossible for any COP. The lift $T_h - T_c = 45\ \mathrm{K}$ is unit-insensitive, but every absolute temperature in a Carnot ratio must be kelvin.

**Final answer.** $K_P = 3.64$, $\dot Q_c = 5.80\ \mathrm{kW}$, $K_R = 2.64 = K_P - 1$ (checked explicitly); Carnot bounds $K_{P,C} = 6.85$ and $K_{R,C} = 5.85$; the real machine reaches $53.1\%$ and $45.1\%$ of them, hence it is possible; Carnot power $1.17\ \mathrm{kW}$, extra real power $1.03\ \mathrm{kW} = T_c\,\dot S_{gen}$ with $\dot S_{gen} = 3.92\times10^{-3}\ \mathrm{kW/K}$; inserting °C directly gives $K_{P,C} = 0.778 < 1$ and $K_{R,C} = -0.222$, both impossible.

**The trap.** Quoting $K_R = K_P = 3.64$: the refrigerator COP of the same machine is smaller by exactly one ($K_R = K_P - 1 = 2.64$) because the heat pump's useful product includes the work itself. Inserting Celsius temperatures into Carnot ratios yields a heat-pump Carnot COP below 1 ($0.778$) or a negative refrigerator COP ($-0.222$), both impossible — only the temperature difference is unit-insensitive.

</details>

### 2. Freezing water with a freezer: sensible heat, latent heat and the COP rate converter

`heat-pumps/HQ-2` &middot; difficulty: hard

Concepts: refrigerator COP $K_R = Q_c/W$ converts electrical power into a cooling rate $\dot Q_c$; heat to remove = sensible heat to the phase-change temperature plus latent heat $mL_f$; the phase change happens at the melting temperature $T_{melt} = 273.15\ \mathrm{K}$; $Q = mL$ needs a complete phase change at constant $T$ and $p$; do not confuse the cooling rate $\dot Q_c$ with the heat dumped $\dot Q_h = \dot Q_c + \dot W$

**Exam link.** December 2025 Q10 — a freezer with a given COP freezes a litre of water from $20\,{}^{\circ}\mathrm{C}$, turning COP and power into a time; same COP-as-rate-converter idea, different mass, start temperature and COP (that paper has no official key, so this is an original analogue)

A freezer is rated at $K_R = 3.00$ and draws $P_{el} = 120\ \mathrm{W}$ of electrical power. You place $0.800\ \mathrm{kg}$ of water at $15.0\,{}^{\circ}\mathrm{C}$ in it and want ice at $0.00\,{}^{\circ}\mathrm{C}$. Take $c_w = 4186\ \mathrm{J/(kg\cdot K)}$ and $L_f = 334\ \mathrm{kJ/kg}$. Treat the freezer as a refrigerator: its useful product is the heat removed from the cold space, $\dot Q_c$, and $K_R = \dot Q_c/\dot W$.

Assume the freezer runs at constant power and its cooling power goes entirely into the water (no heat leak, no container heat capacity). The freezing happens at the melting temperature $T_{melt} = 273.15\ \mathrm{K}$.

**(a)** Find the cooling rate $\dot Q_c$ the freezer actually provides.

**(b)** Find the heat that must be removed from the water: first the sensible heat to cool it from $15.0\,{}^{\circ}\mathrm{C}$ to $0.00\,{}^{\circ}\mathrm{C}$, then the latent heat to freeze it at $0.00\,{}^{\circ}\mathrm{C} = 273.15\ \mathrm{K}$. State the total heat $Q$.

**(c)** Find the time required. Then say what two plausible shortcuts would give: using the latent heat only, and dividing the total heat by the electrical power instead of by the cooling rate. Also say why $\dot Q_h = \dot Q_c + \dot W = 480\ \mathrm{W}$ is the wrong rate to use.

<details><summary>Worked solution</summary>

**Route.** The COP turns electrical power into a cooling rate; the cooling rate then turns a total heat removal into a time. The useful product of a refrigerator is $Q_c$, never $Q_h$ — the heat dumped outdoors (or into the kitchen) is not what freezes the water.

**(a)** $\dot Q_c = K_R P_{el} = 3.00\times 120\ \mathrm{W} = 360\ \mathrm{W} = 0.360\ \mathrm{kW}$. This is the rate at which heat leaves the water.

**(b)** Sensible heat: $Q_{sens} = m c_w \Delta T = 0.800\ \mathrm{kg}\times 4186\ \mathrm{J/(kg\cdot K)}\times 15.0\ \mathrm{K} = 5.02\times10^{4}\ \mathrm{J} = 50.2\ \mathrm{kJ}$. Latent heat at $T_{melt} = 273.15\ \mathrm{K}$: $Q_{lat} = mL_f = 0.800\ \mathrm{kg}\times 334\ \mathrm{kJ/kg} = 267\ \mathrm{kJ}$. Total: $Q = 50.2 + 267 = 317\ \mathrm{kJ}$, precisely $317.4\ \mathrm{kJ}$. $Q = mL$ needs a complete phase change at constant temperature and pressure, and the latent heat is released at the fixed phase-change temperature $273.15\ \mathrm{K}$.

**(c)** $t = Q/\dot Q_c = 317\,432\ \mathrm{J}/360\ \mathrm{W} = 882\ \mathrm{s} = 14.7\ \mathrm{min}$. Shortcut 1 (latent heat only): $267\,200\ \mathrm{J}/360\ \mathrm{W} = 742\ \mathrm{s} = 12.4\ \mathrm{min}$ — it misses the $50.2\ \mathrm{kJ}$ of sensible heat, an underestimate of about $16\%$. Shortcut 2 (divide by the electrical power): $317\,432\ \mathrm{J}/120\ \mathrm{W} = 2645\ \mathrm{s} = 44.1\ \mathrm{min}$ — longer by exactly the factor $K_R = 3$, because it forgets that the electricity buys three units of cooling per unit consumed: of the $480\ \mathrm{W}$ delivered to the kitchen, $360\ \mathrm{W}$ (three quarters) was pumped out of the cold space and only $120\ \mathrm{W}$ (one quarter) is converted work. And $\dot Q_h = \dot Q_c + \dot W = 480\ \mathrm{W}$ is the heat delivered to the kitchen (the hot side), not the cooling rate of the water, so it must not go in the denominator.

Validity: constant COP and power; all cooling power enters the water; $c_w$ constant; the ice ends at $0\,{}^{\circ}\mathrm{C}$.

**Final answer.** $\dot Q_c = 360\ \mathrm{W}$; $Q = 317\ \mathrm{kJ}$ total ($50.2\ \mathrm{kJ}$ sensible from $15.0\,{}^{\circ}\mathrm{C}$ to $0.00\,{}^{\circ}\mathrm{C}$, then $267\ \mathrm{kJ}$ latent at $273.15\ \mathrm{K}$); $t = 882\ \mathrm{s} \approx 14.7\ \mathrm{min}$ (latent-only shortcut: $12.4\ \mathrm{min}$; ignoring the COP: $44.1\ \mathrm{min}$; $480\ \mathrm{W} = \dot Q_h$ is the heat dumped into the kitchen, not the cooling rate).

**The trap.** Using $\dot Q_h = \dot Q_c + \dot W$ as if it were the cooling rate: $480\ \mathrm{W}$ is the heat delivered to the room, not the heat taken from the water. And treating $\mathrm{COP} = 3$ as "300 % efficiency": a COP is not an efficiency and is not bounded by 1 — of the $480\ \mathrm{W}$ delivered to the room, three quarters was pumped out of the cold space and only one quarter is converted electricity.

</details>

### 3. Seasonal SCOP: why COPs must not be averaged

`heat-pumps/HQ-3` &middot; difficulty: hard

Concepts: seasonal energy balance $E_{heat,i} = P_i t_i$ and $E_{el,i} = E_{heat,i}/K_i$; $\mathrm{SCOP} = \sum_i E_{heat}/\sum_i E_{el}$, a ratio of sums over the season; $\mathrm{SCOP}$ equals an electricity-weighted mean of the COPs with weights $w_i = E_{el,i}/\sum_i E_{el}$; Carnot sanity check: a real COP must lie below $K_{P,C} = T_h/(T_h - T_c)$

**Exam link.** Course exercise 5 (Lecture 5), Problem 3 — SCOP from a three-band heating table with COPs read from a graph; the documented trap is averaging the COPs instead of summing energy

A heating season is split into three outdoor-temperature bands. For each band the table gives the heating power the house needs, the hours per year in that band, and the heat-pump COP read from the manufacturer's curve for that band's outdoor and supply temperature:

| Band | Heating power $P_i$ | Hours per year $t_i$ | COP $K_i$ |
|---|---|---|---|
| 1 (cold) | $7.0\ \mathrm{kW}$ | $900\ \mathrm{h}$ | $2.4$ |
| 2 (cool) | $5.0\ \mathrm{kW}$ | $1500\ \mathrm{h}$ | $3.5$ |
| 3 (mild) | $3.0\ \mathrm{kW}$ | $2200\ \mathrm{h}$ | $4.8$ |

Only space heating is counted; power and COP are constant within each band; the bands do not overlap and together cover $4600\ \mathrm{h}$ of the year.

**(a)** For each band find the heat delivered $E_{heat,i} = P_i t_i$ and the electricity used $E_{el,i} = E_{heat,i}/K_i$.

**(b)** Find the seasonal totals and $\mathrm{SCOP} = \sum_i E_{heat,i}/\sum_i E_{el,i}$. As a sanity check, take band 1 to run at $T_c = -3\,{}^{\circ}\mathrm{C} = 270.15\ \mathrm{K}$ outdoors and $T_h = 55\,{}^{\circ}\mathrm{C} = 328.15\ \mathrm{K}$ supply: is the quoted COP 2.4 below the Carnot bound for those temperatures?

**(c)** Find the arithmetic mean $(2.4 + 3.5 + 4.8)/3$, compare it with $\mathrm{SCOP}$, and verify $\mathrm{SCOP} = \sum_i w_i K_i$ with $w_i = E_{el,i}/\sum_i E_{el}$ (the electricity share of each band).

<details><summary>Worked solution</summary>

**Route.** Build the season energy balance band by band, then divide the totals — SCOP is a ratio of sums, not a mean of ratios. The weighting that turns the mean into SCOP is the electricity share, not the hour share or the heat share.

**(a)** Band 1: $E_{heat} = 7.0\times 900 = 6300\ \mathrm{kWh}$; $E_{el} = 6300/2.4 = 2625\ \mathrm{kWh}$. Band 2: $E_{heat} = 5.0\times 1500 = 7500\ \mathrm{kWh}$; $E_{el} = 7500/3.5 = 2142.9\ \mathrm{kWh}$. Band 3: $E_{heat} = 3.0\times 2200 = 6600\ \mathrm{kWh}$; $E_{el} = 6600/4.8 = 1375\ \mathrm{kWh}$.

**(b)** Totals: $E_{heat} = 6300 + 7500 + 6600 = 20400\ \mathrm{kWh}$; $E_{el} = 2625 + 2142.9 + 1375 = 6142.9\ \mathrm{kWh}$. $\mathrm{SCOP} = 20400/6142.9 = 3.32$. Sanity check for band 1: $K_{P,C} = 328.15/(328.15 - 270.15) = 328.15/58.00 = 5.66$, so the quoted COP 2.4 is $2.4/5.66 = 42.4\%$ of the Carnot bound — below 1, hence plausible for a real machine.

**(c)** Arithmetic mean: $(2.4 + 3.5 + 4.8)/3 = 3.57$. This exceeds $\mathrm{SCOP}$ (3.32) by 0.25, about $7.4\%$ relative to SCOP — it is the wrong answer. The correct weighting: $w_1 = 2625/6142.9 = 0.427$, $w_2 = 2142.9/6142.9 = 0.349$, $w_3 = 1375/6142.9 = 0.224$; then $\sum_i w_i K_i = 0.427\times 2.4 + 0.349\times 3.5 + 0.224\times 4.8 = 1.025 + 1.221 + 1.075 = 3.32$ ✓. The cold band consumes the most electricity ($2625\ \mathrm{kWh}$ of the $6142.9\ \mathrm{kWh}$ total): because $E_{el,i} = E_{heat,i}/K_i$, its low COP of 2.4 turns its $6300\ \mathrm{kWh}$ heat demand into $2625\ \mathrm{kWh}$ of electricity, so it carries the largest weight $w_1 = 0.427$ — exactly why averaging the COPs flatters the season.

Validity: constant power and COP within each band; the bands tile the season ($900 + 1500 + 2200 = 4600\ \mathrm{h}$); no standby or warm-up losses counted; the COPs come from the manufacturer's curve, not from the Carnot formula — Carnot is only an upper bound, as band 1's check confirms.

**Final answer.** Band 1: $6300\ \mathrm{kWh}$ heat, $2625\ \mathrm{kWh}$ electricity; band 2: $7500\ \mathrm{kWh}$, $2142.9\ \mathrm{kWh}$; band 3: $6600\ \mathrm{kWh}$, $1375\ \mathrm{kWh}$. Season: $20400\ \mathrm{kWh}$ heat, $6142.9\ \mathrm{kWh}$ electricity, $\mathrm{SCOP} = 3.32$. Band-1 Carnot bound at $-3\,{}^{\circ}\mathrm{C}/55\,{}^{\circ}\mathrm{C}$ is 5.66, so COP 2.4 is $42.4\%$ of Carnot — plausible. Arithmetic mean 3.57 is wrong (exceeds SCOP by 0.25, i.e. $7.4\%$ relative to SCOP); the electricity-weighted mean $\sum_i w_i K_i = 3.32$ ✓.

**The trap.** Averaging the COPs: $(2.4 + 3.5 + 4.8)/3 = 3.57 \neq \mathrm{SCOP}$. The cold period has both the lowest COP and the largest electricity use, so it must carry the largest weight; SCOP weights by electricity share, not by hours or by heat delivered.

</details>

### 4. Heat pump versus gas boiler: break-even plant efficiency and the Carnot plant limit

`heat-pumps/HQ-4` &middot; difficulty: hard

Concepts: gas → power plant → grid → heat pump chain: $\eta(1-f)\cdot\mathrm{SCOP}$ heat per unit gas energy; break-even plant efficiency $\eta = \eta_b/[(1-f)\cdot\mathrm{SCOP}]$ versus a boiler of efficiency $\eta_b$; Carnot limit of a thermal plant $\eta_C = 1 - T_c/T_h$ with $T$ in kelvin; the rejected heat can be district-heating supply, not waste; the conclusion is conditional on $\eta$, $f$, $\mathrm{SCOP}$ and $\eta_b$ — never universal

**Exam link.** Course exercise 5 (Lecture 5), Problem 4 — break-even power-plant efficiency $\eta = 1/[(1-f)\cdot\mathrm{SCOP}]$ for a heat pump versus a gas boiler (official answer $\eta = 0.32$); here with different numbers plus the plant's own Carnot limit

Compare two ways to heat a house with natural gas, starting from one kilowatt-hour of gas in each case. Route A: a gas boiler turns gas into heat with efficiency $\eta_b$. Route B: a gas power plant of efficiency $\eta$ turns gas into electricity, the grid loses a fraction $f$ of it, and a heat pump of seasonal COP $\mathrm{SCOP}$ turns the electricity that arrives into heat.

Take $\mathrm{SCOP} = 3.2$ and grid loss $f = 0.08$.

**(a)** With a 100 % efficient boiler ($\eta_b = 1$), find the plant efficiency at which the two routes deliver the same heat per kWh of gas. A real gas plant runs at $\eta = 0.48$: which route wins, how much heat does each route deliver per kWh of gas, how much gas does each route need per kWh of heat, and for $10\,000\ \mathrm{kWh}$ of heat how many kWh of gas does each route consume?

**(b)** The plant's steam is at $600\,{}^{\circ}\mathrm{C}$ and its cooling water at $20\,{}^{\circ}\mathrm{C}$. Find the plant's Carnot limit $\eta_C = 1 - T_c/T_h$ (kelvin) and the real plant's efficiency as a fraction of that limit. Is the rejected heat necessarily waste?

**(c)** Now take a 95 % efficient boiler ($\eta_b = 0.95$): how does the break-even plant efficiency change, and what is the minimum SCOP the heat pump would need (at $\eta = 0.48$, $f = 0.08$) to beat this boiler? Conclude conditionally.

<details><summary>Worked solution</summary>

**Route.** Follow one kWh of gas along both paths and compare heat delivered per unit gas. The condition for the heat-pump path to win is $\eta(1-f)\cdot\mathrm{SCOP} > \eta_b$; every factor is dimensionless.

**(a)** Break-even: $\eta(1-f)\cdot\mathrm{SCOP} = 1$, so $\eta = 1/((1-0.08)\times 3.2) = 1/2.944 = 0.340$. The real plant at $\eta = 0.48$ clears this with margin, so route B wins. Heat per kWh of gas: boiler $1.00\ \mathrm{kWh}$ heat ($\eta_b = 1$); heat pump $0.48\times 0.92\times 3.2 = 1.41312\ \mathrm{kWh}$ heat, i.e. $1.41\ \mathrm{kWh}$. Gas per kWh of heat: boiler $1/1.00 = 1.00\ \mathrm{kWh}$ gas; heat pump $1/1.41312 = 0.708\ \mathrm{kWh}$ gas. For $10\,000\ \mathrm{kWh}$ of heat: boiler $10\,000\ \mathrm{kWh}$ of gas; heat pump $10\,000/1.41312 = 7076\ \mathrm{kWh}$ of gas, i.e. about $7080\ \mathrm{kWh}$ of gas — $29.2\%$ less gas.

**(b)** $T_h = 600 + 273.15 = 873.15\ \mathrm{K}$; $T_c = 20 + 273.15 = 293.15\ \mathrm{K}$. $\eta_C = 1 - 293.15/873.15 = 0.664$. Real plant as a fraction of its Carnot limit: $0.48/0.664 = 0.723$ — the plant runs at about $72.3\%$ of its Carnot limit, the gap being irreversibility. A real plant must reject heat to a colder reservoir to complete its cycle, but that rejected heat is not necessarily waste: collected, it is district-heating supply, which improves the overall picture of the gas path.

**(c)** $\eta = \eta_b/((1-f)\cdot\mathrm{SCOP}) = 0.95/2.944 = 0.323$: the break-even plant efficiency falls (a worse boiler is easier to beat, because it delivers less heat per kWh of gas). Minimum SCOP at $\eta = 0.48$: $\mathrm{SCOP}_{min} = \eta_b/(\eta(1-f)) = 0.95/(0.48\times 0.92) = 0.95/0.4416 = 2.15$. The actual SCOP 3.2 exceeds 2.15, so the heat pump still wins against the 95 % boiler. Conclusion: conditional — the heat-pump path wins whenever $\eta(1-f)\cdot\mathrm{SCOP} > \eta_b$, assuming it can deliver at a supply temperature the house can actually use.

Validity: the boiler efficiencies as stated (100 % in the official Problem 4, 95 % here as a variant); constant grid-loss fraction; the same useful heat delivered on both paths (same delivery temperature assumed); the plant Carnot limit belongs to exactly these steam and cooling-water temperatures — it is not a universal bound on all gas plants.

**Final answer.** Break-even plant efficiency $\eta = 0.340$ for a 100 % boiler; the real plant at $\eta = 0.48$ wins; $1.41\ \mathrm{kWh}$ heat per kWh gas via the heat pump versus $1.00$ via the boiler; $0.708$ versus $1.00\ \mathrm{kWh}$ gas per kWh heat ($10\,000\ \mathrm{kWh}$ heat: $7076\ \mathrm{kWh}$, about $7080\ \mathrm{kWh}$, versus $10\,000\ \mathrm{kWh}$ of gas, $29.2\%$ less); $\eta_C = 0.664$ for $873.15\ \mathrm{K}/293.15\ \mathrm{K}$, real plant at $72.3\%$ of Carnot; with $\eta_b = 0.95$: break-even plant efficiency $\eta = 0.323$ and $\mathrm{SCOP}_{min} = 2.15$, still beaten by SCOP 3.2.

**The trap.** Comparing against an electricity price or grid mix instead of against gas energy, forgetting the grid loss $f$, or thinking a more efficient boiler is easier to beat — it is the opposite, since a worse boiler delivers less heat per kWh of gas. Also, the plant's Carnot limit belongs to exactly its steam and cooling-water temperatures; it is not a universal bound on every gas plant.

</details>

### 5. The R410a machine: a cycle read off the property diagram, and the throttle hiding in it

`heat-pumps/HQ-5` &middot; difficulty: hard

Concepts: the four states of a vapour-compression cycle and their specific enthalpies: $h_1$ saturated vapour leaving the evaporator, $h_2$ after the compressor, $h_3$ saturated liquid leaving the condenser, $h_4$ after the expansion; the per-kg budget: $Q_c = h_1-h_4$, $W = h_2-h_1$, $Q_h = h_2-h_3$, with the consistency check $Q_c + W = Q_h$; the heat-pump COP $K_{HP} = Q_h/W$, and the mass flow $\dot m = P_h/Q_h$ that delivers a given heat output; a throttling expansion is isenthalpic ($h_4 = h_3$) and therefore irreversible, while an isentropic expansion is a reversible work-producing one; the entropy balance around the cycle: $S_{gen} = Q_h/T_h - Q_c/T_c$, which locates the irreversibility and gives its size

**Exam link.** Course exercise 5 (Lecture 5), Problem 2 — an R410a vapour-compression cycle read off the property diagram: the per-kg heat and work, the COP, and the mass flow needed for 10 kW of delivered heat

A heat pump uses R410a as its working fluid. It pumps heat from a cold reservoir at $T_c = 253\ \mathrm{K}$ to a warm reservoir at $T_h = 313\ \mathrm{K}$. The property diagram of the exercise gives the four states of the cycle:

| State | Where it sits in the cycle | $h$ |
|---|---|---|
| 1 | saturated vapour leaving the evaporator | $415\ \mathrm{kJ/kg}$ |
| 2 | after the compressor | $465\ \mathrm{kJ/kg}$ |
| 3 | saturated liquid leaving the condenser | $265\ \mathrm{kJ/kg}$ |
| 4 | after the expansion valve | $265\ \mathrm{kJ/kg}$ |

The evaporator runs at $253\ \mathrm{K}$ and the condenser at $313\ \mathrm{K}$; the compressor is adiabatic and the expansion takes place in a valve. The machine has to deliver $10\ \mathrm{kW}$ of heat to the warm reservoir.

**(a)** Find the heat extracted from the cold reservoir per kilogram of R410a, the work per kilogram, and the heat delivered per kilogram. Check that the three balance.

**(b)** Find the COP of the machine. The official solution sheet prints $3.9$ - check that against the data you have and say which value the data support.

**(c)** Find the mass flow of R410a needed to deliver $10\ \mathrm{kW}$, the electrical power the compressor must supply, and the rate at which heat is extracted from the cold reservoir. Check the power balance.

**(d)** The exercise asks you to assume that the expansion is isentropic. Look at the data for state 4 and identify the process the numbers actually describe. Then take an entropy balance around the whole cycle and show where the cycle's irreversibility has to sit, and find its size per kilogram of R410a.

**(e)** A student writes: "the expansion valve produces no work, so it is lossless". Explain what is wrong with that conclusion, and name the quantity from (d) that measures the size of the loss.

<details><summary>Worked solution</summary>

**Route.** The four enthalpies give the whole cycle, because every energy transfer of a vapour-compression cycle is a difference of specific enthalpies. The entropy balance then says which part of the cycle is irreversible - and it disagrees with the instruction the exercise gives.

**(a)** Evaporator (state 4 to state 1): the fluid absorbs
$$Q_c = h_1 - h_4 = 415 - 265 = 150\ \mathrm{kJ/kg}.$$
Compressor (state 1 to state 2): the work supplied is
$$W = h_2 - h_1 = 465 - 415 = 50\ \mathrm{kJ/kg}.$$
Condenser (state 2 to state 3): the fluid delivers
$$Q_h = h_2 - h_3 = 465 - 265 = 200\ \mathrm{kJ/kg}.$$
Check: $Q_c + W = 150 + 50 = 200 = Q_h$ ✓ - the heat taken from the cold reservoir plus the work supplied comes out as heat delivered to the warm reservoir.

**(b)** The COP of a heat pump is the heat delivered divided by the work supplied:
$$K_{HP} = \frac{Q_h}{W} = \frac{200}{50} = 4.00.$$
The solution sheet prints $3.9$, which does not follow from the stated enthalpies: $200/50$ is exactly $4.00$. The printed $3.9$ is a rounding inconsistency in the sheet (it would require $Q_h/W = 3.9$, e.g. $Q_h = 195$ with $W = 50$), so the data support $4.00$ and the sheet's own intermediate results $Q_c = 150$, $W = 50$, $Q_h = 200$ support it too.

**(c)** The heat delivered per second is $\dot m Q_h$, so the mass flow needed for $10\ \mathrm{kW}$ is
$$\dot m = \frac{10\ \mathrm{kJ/s}}{200\ \mathrm{kJ/kg}} = 0.0500\ \mathrm{kg/s} = 50.0\ \mathrm{g/s}.$$
The electrical power the compressor must supply is
$$P_{el} = \dot m W = 0.0500 \times 50 = 2.50\ \mathrm{kW},$$
and the rate at which heat is extracted from the cold reservoir is
$$\dot Q_c = \dot m Q_c = 0.0500 \times 150 = 7.50\ \mathrm{kW}.$$
Check: $7.50 + 2.50 = 10.00\ \mathrm{kW}$ ✓, the delivered heat again. In rate terms, $75\%$ of the delivered heat comes from the cold reservoir and $25\%$ from the electrical input.

**(d)** $h_4 = h_3 = 265\ \mathrm{kJ/kg}$: the expansion is *isenthalpic*, which is the signature of a throttling expansion through a valve (a pressure drop at constant enthalpy, with no work and no heat transfer). An isentropic expansion of a refrigerant from the condenser pressure down to the evaporator pressure would give $h_4 < h_3$ and would produce work in an expander; the data therefore describe a throttle, not the isentropic expansion the exercise asks for.

Now take the entropy balance around the working fluid for one complete cycle. The fluid returns to its initial state, so its net entropy change is zero. The compressor and the valve are adiabatic, so the only entropy transfers with the surroundings are the two heat transfers, and they take place at the reservoir temperatures:
$$0 = \underbrace{\frac{+150}{253}}_{\text{evaporator}} + \underbrace{\frac{-200}{313}}_{\text{condenser}} + S_{gen},$$
$$S_{gen} = \frac{200}{313} - \frac{150}{253} = 0.638978 - 0.592885 = +0.0461\ \mathrm{kJ/(kg\,K)}.$$
The generation is positive, so the data are consistent with the second law. And because the model makes both heat transfers reversible (the fluid evaporates at $253\ \mathrm{K}$ and condenses at $313\ \mathrm{K}$, exactly the reservoir temperatures) and the compressor adiabatic, the generation has to sit in the compressor and in the valve. If the compression is taken to be isentropic, as the exercise states, then the valve alone accounts for all of it: a throttle destroys $0.0461\ \mathrm{kJ/(kg\,K)}$ of entropy per kilogram. This is also the quantitative proof that the expansion cannot be isentropic: with an isentropic expansion and an isentropic compression the cycle's entropy generation would be zero, which the numbers $150/253$ and $200/313$ contradict by $+0.0461\ \mathrm{kJ/(kg\,K)}$. At the operating point of (c) this is $0.0461 \times 0.0500 = 2.30\ \mathrm{W/K}$ of entropy production.

**(e)** "No work" is not "no loss". The valve produces no shaft work and transfers no heat, so its energy balance is trivially satisfied - but it lets the refrigerant from the high pressure to the low pressure at constant enthalpy, and that pressure drop at essentially constant temperature is a strongly irreversible process: it is exactly where the $0.0461\ \mathrm{kJ/(kg\,K)}$ of (d) is generated. The quantity that measures the size of the loss is the entropy generation per kilogram, $S_{gen} = +0.0461\ \mathrm{kJ/(kg\,K)}$ (or its rate, $2.30\ \mathrm{W/K}$ at $\dot m = 50.0\ \mathrm{g/s}$). The valve is the machine's throttle: it destroys the ability to do work rather than producing any.

Validity: steady operation; the refrigerant evaporates isothermally at $253\ \mathrm{K}$ and condenses isothermally at $313\ \mathrm{K}$; the compressor and valve are adiabatic; the enthalpy values are those read from the exercise's property diagram; and the expansion is a throttle, as the data require. The two reservoir temperatures bound the machine's COP from above, $K_{HP} \le T_h/(T_h-T_c) = 313/60 = 5.22$, and the $4.00$ obtained lies below that bound.

**Final answer.** $Q_c = 150\ \mathrm{kJ/kg}$, $W = 50\ \mathrm{kJ/kg}$, $Q_h = 200\ \mathrm{kJ/kg}$ (and $Q_c + W = Q_h$). COP $K_{HP} = Q_h/W = 4.00$, not the $3.9$ the sheet prints - the stated enthalpies give exactly $4.00$. For $10\ \mathrm{kW}$ delivered: $\dot m = 0.0500\ \mathrm{kg/s} = 50.0\ \mathrm{g/s}$, compressor power $2.50\ \mathrm{kW}$, heat extracted $7.50\ \mathrm{kW}$ ($7.50 + 2.50 = 10.00\ \mathrm{kW}$ ✓). The expansion is isenthalpic ($h_4 = h_3 = 265\ \mathrm{kJ/kg}$), i.e. a throttle, not the isentropic expansion the exercise assumes. The entropy balance gives $S_{gen} = Q_h/T_h - Q_c/T_c = 200/313 - 150/253 = +0.0461\ \mathrm{kJ/(kg\,K)}$; with an isentropic compressor the valve alone produces it. A valve that does no work is still irreversible - the $0.0461\ \mathrm{kJ/(kg\,K)}$ is the measure of the loss.

**The trap.** Taking the exercise's instruction at face value and treating the expansion as isentropic: the data $h_4 = h_3 = 265\ \mathrm{kJ/kg}$ describe a throttling expansion, and an isentropic expansion would give $h_4 < h_3$. Second trap: reading $3.9$ off the solution sheet instead of dividing the sheet's own $Q_h = 200$ by its own $W = 50$, which gives $4.00$. Third trap: mixing up $Q_c$ and $Q_h$ when forming the COP - a heat pump's COP is $Q_h/W = 4.00$, while $Q_c/W = 3.00$ is the refrigerator's COP, and confusing the two makes the machine look better than it is. Fourth trap: concluding that a device which does no work is lossless; the valve's entropy generation of $0.0461\ \mathrm{kJ/(kg\,K)}$ is exactly where the machine's irreversibility sits.

</details>

---

## Sustainability and Flywheel Energy Storage

`sustainability-flywheels` &mdash; 4 questions

### 1. Sizing a flywheel hoop from an energy target - then checking the stress

`sustainability-flywheels/HQ-1` &middot; difficulty: hard

Concepts: thin-hoop moment of inertia I = m R^2; hoop stress sigma = rho R^2 omega^2 from steady rotation; yield strength governs ductile steel, ultimate strength governs brittle carbon fibre; design iteration: size the radius from the energy target, then verify the stress limit; E_max = m sigma_max/(2 rho) contains neither R nor omega

A student must size a thin-hoop flywheel that stores an energy target $E = 25\,\mathrm{MJ}$ while spinning at $\omega = 450\,\mathrm{rad/s}$. The available rim is $m = 600\,\mathrm{kg}$ of structural steel: density $\rho = 7800\,\mathrm{kg/m^3}$, yield strength $\sigma_d = 250\,\mathrm{MPa}$, ultimate tensile strength $\sigma_u = 400\,\mathrm{MPa}$. Use the lecture's design strategy: (1) choose the radius from the energy requirement, (2) check the resulting hoop stress against the correct strength limit.

Model: an ideal thin hoop ($I = mR^2$), steady rotation about a fixed axis, bearing and windage losses neglected. Sign convention: $\omega > 0$ in the direction of spin; $\sigma > 0$ denotes tension.

**(a)** What radius $R$ is required?

**(b)** What tensile stress does the rim carry at $450\,\mathrm{rad/s}$? Compare it with $\sigma_d$ and $\sigma_u$, and state the failure verdict for this ductile material (yield first: permanent deformation, then unbalance, then burst).

**(c)** At that radius, what is the largest angular speed the steel hoop may take, in $\mathrm{rad/s}$ and in rpm, and what is the corresponding rim speed? The stress equation gives two algebraic roots, $\omega = \pm\sqrt{\sigma_d/(\rho R^2)}$; show both and say which is physical.

**(d)** Could the same $600\,\mathrm{kg}$ hoop at the same radius and $450\,\mathrm{rad/s}$ be built from carbon-fibre laminate ($\sigma_m = 1600\,\mathrm{MPa}$ ultimate, $\rho = 1750\,\mathrm{kg/m^3}$)? Compute the rim stress.

**(e)** How much steel would actually be needed to store $25\,\mathrm{MJ}$ at the yield limit, re-choosing $R$ for $450\,\mathrm{rad/s}$?

<details><summary>Worked solution</summary>

**Route.** The energy equation fixes the geometry; the stress equation then accepts or rejects the material/speed combination. This is exactly the lecture's five-step strategy, and step (2) is the one students most often skip.

**(a)** For a thin hoop, $I = mR^2$, so
$$E = \tfrac12 I\omega^2 = \tfrac12 mR^2\omega^2
\quad\Longrightarrow\quad
R = \sqrt{\frac{2E}{m\omega^2}}
= \sqrt{\frac{2(25\times10^6)}{600\times 450^2}}
= \sqrt{0.4115}\,\mathrm{m} = 0.642\,\mathrm{m}.$$

**(b)** The rim stress at the design speed is
$$\sigma = \rho R^2\omega^2 = 7800\times 0.4115\times 450^2 = 6.50\times10^8\,\mathrm{Pa} = 650\,\mathrm{MPa}.$$
Since $650 > 250\,\mathrm{MPa} = \sigma_d$, the steel yields before this speed is reached; since $650 > 400\,\mathrm{MPa} = \sigma_u$, the rim would in fact fracture. Verdict: **not buildable in structural steel at $450\,\mathrm{rad/s}$**. Because the material is ductile, it yields first, deforms permanently, the wheel goes out of balance, and it can then burst — a violent failure because the stored energy scales as $\omega^2$.

**(c)** The stress limit gives
$$\omega_{\max} = \sqrt{\frac{\sigma_d}{\rho R^2}}
= \sqrt{\frac{250\times10^6}{7800\times 0.4115}}
= 279\,\mathrm{rad/s} = 279\frac{60}{2\pi} = 2.66\times10^3\,\mathrm{rpm}.$$
The corresponding rim speed is $v_{\max} = R\omega_{\max} = 0.642\times 279 = 179\,\mathrm{m/s}$ — equivalently $v_{\max} = \sqrt{\sigma_d/\rho} = \sqrt{250\times10^6/7800} = 179\,\mathrm{m/s}$, which depends on the material alone. Algebraically, $\omega^2 = \sigma_d/(\rho R^2)$ has two roots, $\omega = \pm 279\,\mathrm{rad/s}$; the negative root is the same wheel spinning in the opposite sense, so only $\omega \ge 0$ is physical. Note the trade-off: $v_{\max}$ is set by the material, while $\omega_{\max} \propto 1/R$ — a smaller wheel must spin faster.

**(d)** Carbon fibre is brittle, so the ultimate column governs. Its stress at the same speed and radius is
$$\sigma_{\mathrm{CF}} = \rho R^2\omega^2 = 1750\times 0.4115\times 450^2 = 1.46\times10^8\,\mathrm{Pa} = 146\,\mathrm{MPa} \ll 1600\,\mathrm{MPa} = \sigma_m,$$
so the carbon-fibre design is safe at $450\,\mathrm{rad/s}$. (At its own stress limit, a $600\,\mathrm{kg}$ carbon-fibre hoop would hold $m\sigma_m/(2\rho) = 274\,\mathrm{MJ}$.)

**(e)** Inverting $E_{\max} = m\sigma_d/(2\rho)$,
$$m = \frac{2\rho E}{\sigma_d} = \frac{2(7800)(25\times10^6)}{250\times10^6} = 1560\,\mathrm{kg},$$
with $R = \sqrt{2E/(m\omega^2)} = 0.398\,\mathrm{m}$ at $450\,\mathrm{rad/s}$, where the stress equals exactly $250\,\mathrm{MPa}$. Also decisive: even with any choice of $R$ or $\omega$, $600\,\mathrm{kg}$ of steel at its yield limit stores only $m\sigma_d/(2\rho) = 9.62\,\mathrm{MJ} < 25\,\mathrm{MJ}$ — $E_{\max} = m\sigma_{\max}/(2\rho)$ contains neither $R$ nor $\omega$, so more mass or a stronger material is the only remedy.

**Final answer.** R = 0.642 m; sigma(450 rad/s) = 650 MPa > sigma_d = 250 MPa and > sigma_u = 400 MPa, so structural steel fails at 450 rad/s (yield first, then permanent deformation, unbalance and burst); omega_max = 279 rad/s = 2.66e3 rpm at that radius, with v_max = 179 m/s (roots ±279 rad/s, positive root physical); carbon fibre at 450 rad/s: sigma = 146 MPa << 1600 MPa, safe; steel needs m = 1560 kg (R = 0.398 m at 450 rad/s) to store 25 MJ at its yield limit.

**The trap.** Stopping after part (a): a radius that meets the energy target can still grossly over-stress the rim (650 MPa versus a 250 MPa yield limit). Related traps: using steel's ultimate strength (400 MPa) as the design limit although the ductile material yields at 250 MPa first; using the solid-disc value I = 1/2 m R^2, which changes both R and the stress; and overlooking that E_max = m sigma_max/(2 rho) contains no R or omega.

</details>

### 2. Which rim material stores the most energy per kilogram?

`sustainability-flywheels/HQ-2` &middot; difficulty: hard

Concepts: gravimetric versus volumetric energy density, E/m = sigma_max/(2 rho) and E/V = sigma_max/2; yield strength for ductile materials, ultimate strength for brittle composites; unit conversion J/kg <-> Wh/kg (1 Wh = 3.6 kJ); inverting the size relation, m = 2 rho E/sigma_max; comparison with Li-ion cells and with the lecture's power bank

Compare the maximum gravimetric energy density of three flywheel rim materials, each an ideal thin hoop running at its allowable stress:

* structural steel — ductile, so design to the yield strength: sigma_max = sigma_d = 250 MPa, rho = 7800 kg/m^3;
* aluminium alloy 2014-T6 — ductile: sigma_max = sigma_d = 414 MPa, rho = 2800 kg/m^3;
* carbon-fibre laminate — brittle/composite, so design to the ultimate strength: sigma_max = sigma_m = 1600 MPa, rho = 1750 kg/m^3.

**(a)** For each material, compute the maximum gravimetric energy density $E/m = \sigma_{\max}/(2\rho)$ in J/kg and in Wh/kg ($1\,\mathrm{Wh} = 3.6\,\mathrm{kJ}$), and the volumetric density $E/V = \sigma_{\max}/2$ in MJ/m^3. State explicitly which strength column (yield or ultimate) you used for each material and why.

**(b)** Rank the three materials by energy per kilogram. Compare with typical Li-ion cells (150–300 Wh/kg) and with the lecture's power bank (0.137 MJ/220 g = 623 J/g = 173 Wh/kg; the lecture deck prints 620 J/g).

**(c)** A flywheel must deliver $E_{\text{target}} = 10\,\mathrm{kWh}$ at its stress limit. How many kilograms of each material are required? Which materials can do it with at most 200 kg of rim?

Sign convention: sigma_max > 0 is a tensile allowable stress; all energy densities are positive.

<details><summary>Worked solution</summary>

**Route.** Pick the correct strength column for each material class, apply $E/m = \sigma_{\max}/(2\rho)$, convert units, then invert for mass.

**(a)** Steel and aluminium are ductile: beyond the yield stress the rim deforms permanently and the wheel goes out of balance, so design to $\sigma_d$. Carbon fibre is brittle: it has no yield point and fractures at its ultimate strength, so design to $\sigma_m$.

Steel:
$$E/m = \frac{250\times10^6}{2\times 7800} = 1.60\times10^4\,\mathrm{J/kg} = 4.45\,\mathrm{Wh/kg},\qquad E/V = \frac{250\times10^6}{2} = 125\,\mathrm{MJ/m^3}.$$
Aluminium:
$$E/m = \frac{414\times10^6}{2\times 2800} = 7.39\times10^4\,\mathrm{J/kg} = 20.5\,\mathrm{Wh/kg},\qquad E/V = 207\,\mathrm{MJ/m^3}.$$
Carbon fibre:
$$E/m = \frac{1.6\times10^9}{2\times 1750} = 4.57\times10^5\,\mathrm{J/kg} = 127\,\mathrm{Wh/kg},\qquad E/V = 800\,\mathrm{MJ/m^3}.$$

Cross-check: $(E/V)/\rho$ reproduces each $E/m$ (steel: $1.25\times10^8/7800 = 1.60\times10^4\,\mathrm{J/kg}$ ✓).

**(b)** Ranking by energy per kilogram: carbon fibre (127 Wh/kg) $\gg$ aluminium (20.5 Wh/kg) $>$ steel (4.45 Wh/kg). Aluminium wins over steel because it is both stronger and lighter — its yield strength is higher (414 vs 250 MPa) and its density lower (2800 vs 7800 kg/m^3) — so the density advantage, the larger of the two, dominates: 73.9 vs 16.0 kJ/kg. Volumetrically the order is the same: 800 > 207 > 125 MJ/m^3. All three lie below the Li-ion band (150–300 Wh/kg) and below the power bank (173 Wh/kg); carbon fibre comes closest but still stores less energy per kilogram than a modern Li-ion cell.

**(c)** Invert $E = m\sigma_{\max}/(2\rho)$ to $m = 2\rho E/\sigma_{\max}$, with $E = 10\,\mathrm{kWh} = 3.6\times10^7\,\mathrm{J}$:
Steel: $m = 2(7800)(3.6\times10^7)/(250\times10^6) = 2246\,\mathrm{kg}$.
Aluminium: $m = 2(2800)(3.6\times10^7)/(414\times10^6) = 487\,\mathrm{kg}$.
Carbon fibre: $m = 2(1750)(3.6\times10^7)/(1.6\times10^9) = 78.8\,\mathrm{kg}$.
Only carbon fibre meets the 10 kWh target within 200 kg of rim.

Physical point: even the best flywheel loses to Li-ion on energy per kilogram. Flywheels earn their place on power density and response time (minute to sub-second grid duty), not on energy capacity — which is why the lecture pairs batteries with flywheels rather than replacing one with the other.

**Final answer.** Steel: 1.60e4 J/kg = 4.45 Wh/kg (E/V = 125 MJ/m^3); aluminium: 7.39e4 J/kg = 20.5 Wh/kg (207 MJ/m^3); carbon fibre: 4.57e5 J/kg = 127 Wh/kg (800 MJ/m^3). Rank: carbon fibre >> aluminium > steel; all are below Li-ion cells (150-300 Wh/kg) and the 173 Wh/kg power bank. For 10 kWh at the stress limit: steel 2246 kg, aluminium 487 kg, carbon fibre 78.8 kg - only carbon fibre fits in 200 kg.

**The trap.** Using steel's ultimate strength (400 MPa) as the design limit: steel is ductile and yields at 250 MPa first, so the rim would permanently deform and unbalance long before 400 MPa. Also common: dividing instead of multiplying by 3600 for Wh/kg; quoting E/V (MJ/m^3) when the question asks per kilogram; and concluding that flywheels beat batteries on energy density - they do not, for these numbers.

</details>

### 3. The speed limit of a spinning steel rim

`sustainability-flywheels/HQ-3` &middot; difficulty: hard

Concepts: critical peripheral speed v_max = sqrt(sigma_max/rho) and omega_max = sqrt(sigma_max/(rho R^2)); quadratic omega-squared scaling of rim stress and stored energy; both algebraic roots of omega = +/- sqrt(...), with omega >= 0 physical; stored energy at the stress limit, E = m sigma_max/(2 rho), and ideal power duration

A thin steel-hoop flywheel has mass $m = 100\,\mathrm{kg}$, radius $R = 0.50\,\mathrm{m}$, density $\rho = 7800\,\mathrm{kg/m^3}$ and yield strength $\sigma_d = 250\,\mathrm{MPa}$. It spins about a fixed axis; bearing friction and air drag are neglected, so every result is an ideal upper bound.

**(a)** Find the maximum peripheral speed $v_{\max}$ and the maximum angular velocity $\omega_{\max}$ (in rad/s and rpm). The stress equation $\sigma_d = \rho R^2\omega^2$ gives two algebraic roots for $\omega$; show both and say which is physical and why.

**(b)** How much energy is stored at the limit, in MJ and kWh and per kilogram? Check the result two ways: $E = \tfrac12 mR^2\omega_{\max}^2$ and $E = m\sigma_d/(2\rho)$.

**(c)** Suppose the wheel runs at exactly half the limiting angular speed, $\omega = \omega_{\max}/2$. What are the rim stress and stored energy then? Explain the factor.

**(d)** If the wheel delivered all of its stored energy to a $2.0\,\mathrm{kW}$ load, for how long could it supply power (ideal, no losses)? Comment on the time scale and what it means for flywheels versus batteries for grid duty.

Sign convention: $\omega > 0$ in the spin direction; tensile stress $\sigma > 0$.

<details><summary>Worked solution</summary>

**Route.** The stress limit fixes the fastest safe rim speed; the energy equation then gives the stored energy at that speed. Both scale as $\omega^2$, which is the central trap of this topic.

**(a)** The hoop stress is $\sigma = \rho v^2 = \rho R^2\omega^2$, so at the limit
$$v_{\max} = \sqrt{\frac{\sigma_d}{\rho}} = \sqrt{\frac{250\times10^6}{7800}} = 179\,\mathrm{m/s},\qquad
\omega_{\max} = \frac{v_{\max}}{R} = \frac{179}{0.50} = 358\,\mathrm{rad/s} = 358\frac{60}{2\pi} = 3.42\times10^3\,\mathrm{rpm}.$$
Equivalently $\omega = \pm\sqrt{\sigma_d/(\rho R^2)} = \pm 358\,\mathrm{rad/s}$: the negative root is the same wheel spinning in the opposite sense, so only $\omega \ge 0$ is physical. Note the design trade-off — $v_{\max}$ depends on the material alone, while $\omega_{\max} \propto 1/R$: a smaller wheel must spin faster to reach the same rim speed.

**(b)** At the limit,
$$E = \tfrac12 mR^2\omega_{\max}^2 = \tfrac12(100)(0.50^2)(358^2) = 1.60\times10^6\,\mathrm{J} = 1.60\,\mathrm{MJ} = 0.445\,\mathrm{kWh}.$$
Cross-check: $E = m\sigma_d/(2\rho) = 100(250\times10^6)/(2\times7800) = 1.60\times10^6\,\mathrm{J}$ ✓. Per kilogram: $E/m = 1.60\times10^4\,\mathrm{J/kg} = 4.45\,\mathrm{Wh/kg}$.

**(c)** Stress and stored energy both scale as $\omega^2$: at half speed,
$$\sigma = \tfrac14\sigma_d = 62.5\,\mathrm{MPa},\qquad E = \tfrac14(1.60\,\mathrm{MJ}) = 0.401\,\mathrm{MJ}.$$
Doubling the speed does not double the stress — it quadruples it, and likewise the stored energy. This is exactly why a flywheel's operating speed is set by the material's strength, not by the motor.

**(d)** Ideally, $t = E/P = 1.60\times10^6/(2.0\times10^3) = 801\,\mathrm{s} \approx 13.4\,\mathrm{min}$ — an upper bound with no losses. Real flywheels serve minute-to-sub-second duty (grid shocks, frequency regulation), not hour-scale energy capacity, which is why the lecture pairs batteries with flywheels rather than replacing batteries with them.

**Final answer.** v_max = 179 m/s; omega_max = 358 rad/s = 3.42e3 rpm (roots ±358 rad/s, positive root physical); E = 1.60 MJ = 0.445 kWh; E/m = 1.60e4 J/kg = 4.45 Wh/kg; at half speed sigma = 62.5 MPa and E = 0.401 MJ (both one quarter, from the omega^2 scaling); 2.0 kW load: 801 s = 13.4 min ideal upper bound.

**The trap.** Believing stress grows linearly with omega - it grows as omega^2, so half speed means one-quarter stress and one-quarter energy. Also common: using v = 2 pi R omega or confusing rad/s with rpm; and applying steel's ultimate strength (400 MPa) although the ductile rim yields at 250 MPa first.

</details>

### 4. Unwinding a flywheel to lift a mass: a two-body spin-down

`sustainability-flywheels/HQ-4` &middot; difficulty: hard

Concepts: rotational-translational coupling v = omega r on the axle; energy conservation with two kinetic terms (wheel plus hanging mass); Newton's second law plus tau = I alpha for the coupled wheel-mass system; sign convention: the mass decelerates while rising, so a < 0 and T != mg

A thin steel hoop ($M = 200\,\mathrm{kg}$, $R = 0.60\,\mathrm{m}$, $\rho = 7800\,\mathrm{kg/m^3}$) spins at $\omega_0 = 290\,\mathrm{rad/s}$ about a fixed horizontal axis. A light string is wound without slip on a small axle of radius $r = 0.050\,\mathrm{m}$ fixed to the wheel, and a hanging mass $m = 20.0\,\mathrm{kg}$ is attached; the wheel's spin lifts the mass. Neglect the axle's mass and inertia, the string's mass and stretch, and all losses. The steel's yield strength is $\sigma_d = 250\,\mathrm{MPa}$.

This is a two-body problem: the wheel's rotational kinetic energy is shared between the wheel's remaining spin, the mass's upward motion, and the mass's gravitational potential energy.

Take upward as positive for the mass, and choose the spin sense so that unwinding lifts it; $\omega_0 > 0$, and while the wheel slows down the angular acceleration $\alpha$ is negative.

**(a)** Check the rim stress at $\omega_0$ against the yield strength before doing anything else.

**(b)** The mass is already moving upward at $v_0 = \omega_0 r$ when counting starts. Using energy conservation for wheel plus mass, find the greatest height $h_{\max}$ the mass reaches (instantaneously at rest at the top).

**(c)** When the mass has risen $h = 1000\,\mathrm{m}$, find its speed $v$ and the wheel's angular speed $\omega$. Check with the energy balance (wheel KE + mass KE + gravitational PE = constant). The quadratic in $v$ has two roots; say which sign applies to the ascending pass (the other sign is the later descending pass through the same height).

**(d)** From $T - mg = ma$ for the mass and $-Tr = I\alpha$ with $a = \alpha r$ for the wheel, find the constant deceleration while the mass rises and the string tension $T$. Compare $T$ with $mg$, and find the time to rise 1000 m.

<details><summary>Worked solution</summary>

**Route.** Treat wheel and mass as one system with the no-slip constraint $v = \omega r$; use energy for the state changes and Newton's laws for the tension and timing.

**(a)** Moment of inertia of the hoop: $I = MR^2 = 200\times 0.60^2 = 72\,\mathrm{kg\,m^2}$. Rim stress:
$$\sigma = \rho R^2\omega_0^2 = 7800\times 0.60^2\times 290^2 = 2.36\times10^8\,\mathrm{Pa} = 236\,\mathrm{MPa} < 250\,\mathrm{MPa} = \sigma_d \checkmark$$
The wheel is below yield, though close to it, so the calculation is self-consistent.

**(b)** Initial energy: the wheel holds $E_{\mathrm{wheel}} = \tfrac12 I\omega_0^2 = \tfrac12(72)(290^2) = 3.03\times10^6\,\mathrm{J}$, and the mass is already moving upward at $v_0 = \omega_0 r = 290\times 0.050 = 14.5\,\mathrm{m/s}$, so it carries $E_{\mathrm{mass}} = \tfrac12 mv_0^2 = 2.10\times10^3\,\mathrm{J}$. Total $E_0 = 3.030\times10^6\,\mathrm{J}$. At the highest point everything is potential energy:
$$mgh_{\max} = E_0 \quad\Longrightarrow\quad h_{\max} = \frac{3.030\times10^6}{20.0\times 9.81} = 1.54\times10^4\,\mathrm{m} \approx 15.4\,\mathrm{km}.$$
(Idealised: real wheels have bearing/windage losses and a stress margin.)

**(c)** Between the start and height $h$,
$$E_0 = mgh + \tfrac12 mv^2 + \tfrac12 I\omega^2,\qquad v = \omega r,$$
so
$$\tfrac12\left(m + \frac{I}{r^2}\right)v^2 = E_0 - mgh.$$
With $I/r^2 = 72/0.050^2 = 2.88\times10^4\,\mathrm{kg}$,
$$v^2 = \frac{2\left(3.030\times10^6 - 20.0\times 9.81\times 1000\right)}{20.0 + 2.88\times10^4} = 196.6\,\mathrm{m^2/s^2},$$
so $v = \pm 14.0\,\mathrm{m/s}$ algebraically. The ascending pass takes the positive root, $v = +14.0\,\mathrm{m/s}$; the negative root is the same speed magnitude on the later descending pass through the same height, after the mass has risen to its maximum of 15.4 km. Then $\omega = v/r = 14.0/0.050 = 280\,\mathrm{rad/s}$. Energy check: PE $= 1.962\times10^5\,\mathrm{J}$, mass KE $= 1.97\times10^3\,\mathrm{J}$, wheel KE $= \tfrac12(72)(280.5^2) = 2.83\times10^6\,\mathrm{J}$; sum $\approx 3.030\times10^6\,\mathrm{J} = E_0$ ✓. The rim stress at this speed is $\sigma = \rho R^2\omega^2 = 220\,\mathrm{MPa} < 250\,\mathrm{MPa}$ ✓.

**(d)** The mass slows while rising, so its acceleration is negative. Eliminating $T$ and $\alpha$:
$$a = -\frac{mg}{m + I/r^2} = -\frac{20.0\times 9.81}{2.882\times10^4} = -6.81\times10^{-3}\,\mathrm{m/s^2},$$
and the tension is
$$T = m(g + a) = 20.0(9.81 - 0.00681) = 196.1\,\mathrm{N},$$
which is slightly below $mg = 196.2\,\mathrm{N}$ — not equal, because the mass decelerates. Time to rise 1000 m:
$$t = \frac{v_0 - v}{|a|} = \frac{14.5 - 14.0}{6.81\times10^{-3}} = 70.1\,\mathrm{s}.$$

**Final answer.** sigma(290 rad/s) = 236 MPa < 250 MPa (safe); h_max = 1.54e4 m = 15.4 km; at h = 1000 m: v = +14.0 m/s (positive root on the ascending pass) and omega = 280 rad/s, energy sum = 3.030 MJ; deceleration -6.81e-3 m/s^2, tension T = 196.1 N vs mg = 196.2 N, t = 70.1 s.

**The trap.** Treating the string tension as T = mg (the static value) while the mass accelerates; using v = omega R with the flywheel radius instead of v = omega r on the axle; forgetting the mass's initial kinetic energy 1/2 m v_0^2 at the start; and missing that the mass decelerates while rising, so a < 0 and T < mg.

</details>

---

## Electric Charges and Fields

`electric-charges-fields` &mdash; 5 questions

### 1. Charged sphere above a single infinite charged sheet

`electric-charges-fields/HQ-1` &middot; difficulty: hard

Concepts: infinite charged sheet; uniform electric field; constant-acceleration kinematics; force direction on a negative charge

**Exam link.** course-10062 June 2025 Q20 (papers/course-10062-june2025.md) - a charged particle released above a charged floor (infinite-sheet field plus uniform-field kinematics)

A small polystyrene sphere of mass $m = 2.5\times10^{-9}\,\mathrm{kg}$ carries charge $q = -3.0\,\mathrm{nC}$. It is released from rest at height $h_0 = 12\,\mathrm{cm}$ above a large horizontal insulating sheet carrying uniform surface charge density $\sigma = -4.0\,\mu\mathrm{C/m^2}$. The sheet is large enough to treat as an infinite plane; treat air as vacuum and take $g = 9.81\,\mathrm{m/s^2}$. Use the upward vertical direction as the positive direction.

(a) Find the electric field at the sphere's position: magnitude, direction, and whether it depends on the height above the sheet.
(b) Find the sphere's initial acceleration. State which forces you include and justify any you neglect.
(c) Find the sphere's speed and the time elapsed after it has risen $\Delta h = 10\,\mathrm{cm}$.

<details><summary>Worked solution</summary>

Route: model the sheet as an infinite plane (validity: the sheet is effectively infinite at the sphere's height, the test charge does not disturb $\sigma$, air $\approx$ vacuum). The field of one infinite sheet is $\vec E = \frac{|\sigma|}{2\epsilon_0}$, directed toward the negative sheet, i.e. downward at points above it; it is independent of height, so the acceleration will be constant. Numerically, $E = \frac{4.0\times10^{-6}}{2(8.85\times10^{-12})} = 2.26\times10^5\,\mathrm{N/C}$ downward.

The force on the sphere is $\vec F = q\vec E$: since $q < 0$, it points opposite to $\vec E$, i.e. upward, with magnitude $F_E = |q|E = (3.0\times10^{-9})(2.26\times10^5) = 6.78\times10^{-4}\,\mathrm{N}$. The weight is $mg = (2.5\times10^{-9})(9.81) = 2.45\times10^{-8}\,\mathrm{N}$ downward, only $3.6\times10^{-5}$ of $F_E$, so neglecting gravity changes $a$ by $0.0036\%$ - justified; including it, $a = (F_E - mg)/m$.

With upward positive: $a = +2.71\times10^5\,\mathrm{m/s^2}$, constant. From rest under constant acceleration: $\Delta h = \tfrac12 at^2$ and $v^2 = 2a\Delta h$. For $\Delta h = 0.10\,\mathrm{m}$: $v = \sqrt{2(2.71\times10^5)(0.10)} = 2.33\times10^2\,\mathrm{m/s}$ upward and $t = \sqrt{2(0.10)/(2.71\times10^5)} = 8.59\times10^{-4}\,\mathrm{s}$. The equation $t^2 = \dots$ also gives $t < 0$, which is discarded as it lies before release.

**Final answer.** $E = 2.26\times10^5\,\mathrm{N/C}$ toward the sheet, independent of height; $a = 2.71\times10^5\,\mathrm{m/s^2}$ upward; after rising $10\,\mathrm{cm}$: $v = 2.33\times10^2\,\mathrm{m/s}$ upward, $t = 8.59\times10^{-4}\,\mathrm{s}$.

**The trap.** Using $E = \sigma/\epsilon_0$ - that is the field between two oppositely charged plates; a single infinite sheet gives half as much, $\sigma/(2\epsilon_0)$, so this error doubles the field, the force and the acceleration ($F = 1.36\times10^{-3}\,\mathrm{N}$ and $a = 5.42\times10^5\,\mathrm{m/s^2}$ instead of $6.78\times10^{-4}\,\mathrm{N}$ and $2.71\times10^5\,\mathrm{m/s^2}$); because $v = \sqrt{2a\Delta h}$ grows only as $\sqrt{a}$, the speed is overestimated by $\sqrt{2}$ ($329\,\mathrm{m/s}$ instead of $233\,\mathrm{m/s}$) and the time is underestimated by the same factor ($6.07\times10^{-4}\,\mathrm{s}$ instead of $8.59\times10^{-4}\,\mathrm{s}$). Also, the force on the negatively charged sphere is opposite to $\vec E$ (upward, away from the sheet), not along $\vec E$.

</details>

### 2. Bead on the axis of a charged ring: zero field, nonzero energy

`electric-charges-fields/HQ-2` &middot; difficulty: hard

Concepts: field on the axis of a charged ring; electric potential energy of a pair; energy conservation; multiple roots: speed versus velocity direction

**Exam link.** course-10062 June 2025 Q22 (papers/course-10062-june2025.md) - field-line density read as field strength, and the potential falling along the field (related item: the same field-is-not-potential distinction that this question turns on)

A thin insulating ring of radius $R = 8.0\,\mathrm{cm}$ carries a uniform charge $Q = +12\,\mathrm{nC}$. A small bead of charge $q_0 = -3.0\,\mathrm{nC}$ and mass $m = 1.0\times10^{-6}\,\mathrm{kg}$ is released from rest on the ring's symmetry axis at $z = +15\,\mathrm{cm}$ from the centre. Take $+z$ to point along the axis away from the ring, and choose the zero of potential energy at infinity, $U(\infty) = 0$.

(a) Write down the field on the axis of a uniformly charged ring (state its validity conditions), show that the field at the centre is zero, and find the field and the force on the bead at the release point.
(b) Use energy conservation to find the bead's speed at the centre. Show both algebraic roots of the energy equation and identify the physical one, with the direction of motion.
(c) Find the turning point on the far side of the ring, and the potential energy at the centre.

<details><summary>Worked solution</summary>

Route: for a thin uniform ring, every charge element is the same distance $\sqrt{z^2+R^2}$ from an axial point and transverse components cancel by rotational symmetry, so $E(z) = \frac{kQz}{(z^2+R^2)^{3/2}}$ (validity: thin ring, uniform linear density, field point on the axis; off-axis there is no such closed form). At $z = 0$, $E = 0$ by symmetry (diametrically opposite elements cancel). At the release point $z_0 = 0.15\,\mathrm{m}$: $\sqrt{z_0^2+R^2} = \sqrt{0.15^2+0.08^2} = 0.17\,\mathrm{m}$, so $E(z_0) = \frac{(8.99\times10^9)(12\times10^{-9})(0.15)}{0.17^3} = 3.29\times10^3\,\mathrm{N/C}$ in the $+z$ direction. The bead's force is $\vec F = q_0\vec E = (-3.0\times10^{-9})(3.29\times10^3)\hat z = -9.88\times10^{-6}\,\mathrm{N}\,\hat z$, i.e. $9.88\,\mu\mathrm{N}$ toward the centre.

Energy: the pair energy is $U(z) = \frac{kQq_0}{\sqrt{z^2+R^2}}$ with $U(\infty)=0$. $U(z_0) = \frac{(8.99\times10^9)(12\times10^{-9})(-3.0\times10^{-9})}{0.17} = -1.90\,\mu\mathrm{J}$ and $U(0) = -4.05\,\mu\mathrm{J}$. Conservation, with the bead released from rest: $\tfrac12 mv^2 + U(0) = U(z_0)$, so $\tfrac12 mv^2 = 2.14\,\mu\mathrm{J}$ and $v = \pm\sqrt{2(2.14\times10^{-6})/(1.0\times10^{-6})} = \pm 2.07\,\mathrm{m/s}$. Both signs solve the equation; the speed is the positive root, $2.07\,\mathrm{m/s}$, and the velocity at the centre is in the $-z$ direction (the bead is still moving toward and past the centre).

Turning point: $U(-z) = U(z)$, so the bead reaches $z = -15\,\mathrm{cm}$ where it stops momentarily, then returns - it oscillates between $z = \pm15\,\mathrm{cm}$. Note $U(0) = -4.05\,\mu\mathrm{J} \neq 0$ even though $E(0) = 0$.

**Final answer.** $E(0) = 0$; at $z = +15\,\mathrm{cm}$: $E = 3.29\times10^3\,\mathrm{N/C}$ in $+z$, $F = 9.88\,\mu\mathrm{N}$ toward the centre; at the centre $v = 2.07\,\mathrm{m/s}$ (positive root; moving in $-z$); turning point $z = -15\,\mathrm{cm}$; $U(0) = -4.05\,\mu\mathrm{J} \neq 0$.

**The trap.** Two traps: (1) $E = 0$ at the centre does not mean $U = 0$ there - the potential energy is $-4.05\,\mu\mathrm{J}$, its minimum; (2) the zero field at the centre does not stop the bead: it passes through at $2.07\,\mathrm{m/s}$ and overshoots, since the force vanishes only at that instant. The roots $v = \pm 2.07\,\mathrm{m/s}$ are both algebraic solutions; only the positive root is a speed, and the direction of motion is $-z$.

</details>

### 3. Three charges on an equilateral triangle: field, force and energy

`electric-charges-fields/HQ-3` &middot; difficulty: hard

Concepts: vector superposition of point-charge fields; force on a charge in a field; potential energy of a charge system, pairs counted once

**Exam link.** Training set (December 2024) Q18 - four charges at the corners of a square: field, forces and sign of the potential energy (same idea family: a polygon of charges, superposition plus pairwise energy)

Three point charges sit at the corners of an equilateral triangle of side $a = 30\,\mathrm{cm}$: $q_A = +4.0\,\mathrm{nC}$ at the top corner, $q_B = +4.0\,\mathrm{nC}$ at the bottom-left corner, and $q_C = -6.0\,\mathrm{nC}$ at the bottom-right corner. Treat them as point charges in vacuum.

(a) Find the net electric field at the centre of the triangle: magnitude and direction.
(b) A test charge $q_0 = +1.5\,\mathrm{nC}$ is placed at the centre. Find the force on it.
(c) Find the total potential energy of the three-charge system, counting each pair once.
(d) If all three charges were $+4.0\,\mathrm{nC}$ instead, what would the field at the centre and the system's energy be?

<details><summary>Worked solution</summary>

Route: vector superposition of point-charge fields, then $U$ as a sum over pairs, each pair once. The centre is $r = a/\sqrt{3} = 0.1732\,\mathrm{m}$ from each corner. Field magnitudes: $E_A = E_B = \frac{k(4.0\times10^{-9})}{r^2} = 1.20\times10^3\,\mathrm{N/C}$, directed from each positive corner through the centre and beyond; $E_C = \frac{k(6.0\times10^{-9})}{r^2} = 1.80\times10^3\,\mathrm{N/C}$, directed from the centre toward the negative corner $C$. The fields from $A$ and $B$ have equal magnitude at $120^\circ$ to each other, so their sum has magnitude $1.20\times10^3\,\mathrm{N/C}$ and points along the median toward $C$; adding $C$'s contribution (same direction) gives $E = (1.20 + 1.80)\times10^3 = 3.00\times10^3\,\mathrm{N/C}$ toward $q_C$.

Force on the test charge: $\vec F = q_0\vec E = (1.5\times10^{-9})(3.00\times10^3) = 4.50\times10^{-6}\,\mathrm{N}$ toward $q_C$ (a positive test charge is pushed along $\vec E$; the sign of $q_0$ matters - a negative test charge would be pushed away from $C$).

Energy: three pairs, each separated by $a = 0.30\,\mathrm{m}$, counted once: $U_{AB} = \frac{k(4.0\times10^{-9})^2}{0.30} = +4.79\times10^{-7}\,\mathrm{J}$, $U_{AC} = U_{BC} = \frac{k(4.0\times10^{-9})(-6.0\times10^{-9})}{0.30} = -7.19\times10^{-7}\,\mathrm{J}$. So $U = U_{AB} + U_{AC} + U_{BC} = 4.79\times10^{-7} - 2(7.19\times10^{-7}) = -9.59\times10^{-7}\,\mathrm{J}$.

(d) With three $+4.0\,\mathrm{nC}$ charges the three field contributions at the centre cancel by symmetry, so $E = 0$; but $U = 3\frac{k(4.0\times10^{-9})^2}{0.30} = +1.44\times10^{-6}\,\mathrm{J} \neq 0$.

**Final answer.** $E_{\text{centre}} = 3.00\times10^3\,\mathrm{N/C}$ toward the negative charge $q_C$; $F$ on $q_0 = 4.50\,\mu\mathrm{N}$ toward $q_C$ (reversed if $q_0 < 0$); $U_{\text{system}} = -9.59\times10^{-7}\,\mathrm{J}$; for three $+4.0\,\mathrm{nC}$ charges: $E = 0$ but $U = +1.44\times10^{-6}\,\mathrm{J} \neq 0$.

**The trap.** Adding the three field magnitudes ($4.20\times10^3\,\mathrm{N/C}$) instead of adding components; counting pairs twice or counting only two; dropping the minus signs in the unlike-charge pair energies; and concluding that $E = 0$ at the centre implies $U = 0$ - three equal positive charges give $E = 0$ at the centre but $U > 0$.

</details>

### 4. Charged rod: exact field on the bisector vs the point-charge approximation

`electric-charges-fields/HQ-4` &middot; difficulty: hard

Concepts: field of a continuous charge distribution (integral with limits and symmetry); point-charge approximation and its validity limits; force direction on a negative charge

A thin insulating rod of length $L = 40\,\mathrm{cm}$ carries a uniform charge $Q = +1.2\,\mu\mathrm{C}$ ($\lambda = Q/L$). Point $P$ is on the rod's perpendicular bisector, $z = 10\,\mathrm{cm}$ from the rod's centre.

(a) Set up the integral for the electric field at $P$: choose the integration variable and limits, argue which components cancel, and evaluate the integral. State the validity conditions.
(b) Compare with the point-charge approximation $E = kQ/z^2$: give both values and the percentage error of the approximation.
(c) Say for which distances the point-charge model is valid, and find the force on an electron placed at $P$.

<details><summary>Worked solution</summary>

Route: direct integration of Coulomb's law over the continuous distribution - the rod is not a point charge at this distance. Put the rod on the $x$-axis from $-L/2$ to $+L/2$ and $P$ at $(0,z)$. An element $dq = \lambda\,dx$ at position $x$ is a distance $r = \sqrt{x^2+z^2}$ from $P$ and contributes $dE = k\lambda\,dx/(x^2+z^2)$; the $x$-components cancel pairwise by the left-right symmetry, leaving $dE_z = dE\frac{z}{r} = k\lambda z\,\frac{dx}{(x^2+z^2)^{3/2}}$. Integrating from $-L/2$ to $+L/2$ using $\int\frac{dx}{(x^2+z^2)^{3/2}} = \frac{x}{z^2\sqrt{x^2+z^2}}$ gives $E = \frac{k\lambda L}{z\sqrt{z^2+L^2/4}}$, directed away from the rod ($+z$) since $\lambda > 0$. Validity: thin, uniform, static rod; vacuum; field point on the perpendicular bisector.

Numbers: $\lambda = 3.0\times10^{-6}\,\mathrm{C/m}$, $\sqrt{z^2+L^2/4} = \sqrt{0.10^2+0.20^2} = 0.2236\,\mathrm{m}$, so $E = \frac{(8.99\times10^9)(3.0\times10^{-6})(0.40)}{(0.10)(0.2236)} = 4.82\times10^5\,\mathrm{N/C}$. The point-charge estimate gives $E_{\text{pc}} = \frac{(8.99\times10^9)(1.2\times10^{-6})}{0.10^2} = 1.08\times10^6\,\mathrm{N/C}$, too large by $(E_{\text{pc}}-E)/E = 1.24$, i.e. $124\%$ (the exact value is only $44.7\%$ of the point-charge value). The point-charge model requires $z \gg L$; here $z = L/4$, so it is not valid. Checks: for $z \gg L$ the formula reduces to $kQ/z^2$; as $z \to 0$ it tends to $2k\lambda/z$, the infinite-line field.

Force on an electron at $P$: $\vec F = -e\vec E$, magnitude $F = (1.602\times10^{-19})(4.82\times10^5) = 7.73\times10^{-14}\,\mathrm{N}$, directed toward the rod (opposite to $\vec E$ because the electron is negative).

**Final answer.** $E(P) = \frac{k\lambda L}{z\sqrt{z^2+L^2/4}} = 4.82\times10^5\,\mathrm{N/C}$ away from the rod; the point-charge estimate $1.08\times10^6\,\mathrm{N/C}$ overestimates by $124\%$ and is valid only for $z \gg L$ (here $z = L/4$); force on an electron at $P$: $7.73\times10^{-14}\,\mathrm{N}$ toward the rod.

**The trap.** Treating the rod as a point charge at its centre: at $z = L/4$ that overestimates the field by more than a factor of two - the point-charge model needs $z \gg L$. Also, the field of the positively charged rod points away from the rod, but the force on the electron points toward it.

</details>

### 5. Proton, unknown particle and electron: three possible force directions, and the classical fall into the proton

`electric-charges-fields/HQ-5` &middot; difficulty: hard

Concepts: superposition of Coulomb forces; force on a negative test charge (opposite to the field); a neutral particle exerts no electrostatic force; radial free fall under a 1/r^2 force (degenerate Kepler ellipse); Larmor radiation and the limits of the classical model

**Exam link.** course-10062 June 2025 Q21 (papers/course-10062-june2025.md) - the possible directions of the force on an electron placed between a proton and an unknown elementary particle (related item: the same three-charge direction idea family, worked out here in full and carried on to the fall time)

A proton sits at the point $P = (-a, 0)$ and an unknown elementary particle - a proton, a neutron or an electron - sits at the point $U = (+a, 0)$, with $a = 0.100\,\mathrm{m}$. An electron sits at the point $E = (0, y)$. Treat all three as point charges; the two fixed particles are not moved by the electron. Use $k = 8.988\times10^{9}\,\mathrm{N\,m^2/C^2}$, $e = 1.602\times10^{-19}\,\mathrm{C}$ and $m_e = 9.109\times10^{-31}\,\mathrm{kg}$. Take $+x$ from $P$ towards $U$ and $+y$ away from the line $PU$.

(a) Write the force on the electron due to each of the two fixed particles in vector form. Then, for each of the three possible identities of the unknown particle, give the magnitude and the direction of the net force on the electron at $E = (0, a)$, each direction as an angle from the $+x$ axis.

(b) Repeat the analysis for a general height $E = (0, y)$ with $y > 0$. Find the value of $y$ for which the three possible net-force directions are equally spaced by $45^\circ$, and show that the solution is unique. What is the angle $PEU$ at that position?

(c) The unknown particle is a neutron and the electron is released from rest at the position of part (b). Show that the electron's path is a straight line, and find the time it takes to reach the proton, treating the proton as fixed. Get the answer two ways - an energy integral and a degenerate-ellipse argument - and check that they agree. State the conditions under which the classical result is valid.

(d) Two remarks on the model. (i) A classical electron on this trajectory radiates. Estimate the radiated power at the release point and say whether radiation can be neglected for a separation of this size. (ii) In the quantum description the electron does not follow this path at all. Say in one sentence what replaces it, and why the electron never actually arrives at the proton.

<details><summary>Worked solution</summary>

Route: superposition of Coulomb forces, then a one-dimensional central-force problem.

**(a)** With $q_E = -e$ and $q_P = +e$, the force on the electron from the proton is $\vec F_P = k q_E q_P \frac{\vec r_E - \vec r_P}{|\vec r_E - \vec r_P|^3} = -\frac{k e^2}{(a^2+y^2)^{3/2}}(a, y)$, i.e. directed **towards** $P$: the force on a negative charge is opposite to $\vec E$, and the proton's field points away from the proton, so the force on the electron points towards it. The unknown particle at $U$ contributes $\vec F_U = k q_E q_U \frac{\vec r_E - \vec r_U}{|\vec r_E - \vec r_U|^3} = -\frac{k e q_u}{(a^2+y^2)^{3/2}}(-a, y)$, with $q_u = +e,\ 0,\ -e$ for a proton, a neutron and an electron.

At $y = a$ the common factor is $\frac{k e^2}{(a^2+y^2)^{3/2}} = \frac{2.307\times10^{-28}}{(0.0200)^{3/2}} = 8.157\times10^{-26}\,\mathrm{N/m}$ - it multiplies a length to give a force - and $|\vec r_E - \vec r_P| = \sqrt{2}\,a = 0.1414\,\mathrm{m}$.

* Unknown = **proton** ($q_u = +e$): both fixed charges attract the electron, towards $P$ and towards $U$ respectively, so $\vec F = \frac{k e^2}{(a^2+y^2)^{3/2}}\big[(-a,-y) + (a,-y)\big] = (0,-2y)\frac{k e^2}{(a^2+y^2)^{3/2}}$. At $y = a$ this is $(0,\ -1.63\times10^{-26})\,\mathrm{N}$: **straight down**, angle $-90^\circ$, magnitude $1.63\times10^{-26}\,\mathrm{N}$.

* Unknown = **neutron** ($q_u = 0$): a neutral particle exerts no electrostatic force, so $\vec F = \vec F_P = (-8.16\times10^{-27},\ -8.16\times10^{-27})\,\mathrm{N}$, magnitude $1.15\times10^{-26}\,\mathrm{N}$, directed **towards the proton**, angle $-135^\circ$ (45 degrees below the horizontal).

* Unknown = **electron** ($q_u = -e$): the proton attracts and the unknown electron repels, and here both effects point the same way, so $\vec F = \frac{k e^2}{(a^2+y^2)^{3/2}}\big[(-a,-y) + (-a,y)\big] = (-2a, 0)\frac{k e^2}{(a^2+y^2)^{3/2}}$. At $y = a$ this is $(-1.63\times10^{-26},\ 0)\,\mathrm{N}$: **straight along $-x$**, angle $180^\circ$, magnitude $1.63\times10^{-26}\,\mathrm{N}$.

The three directions $-90^\circ$, $-135^\circ$ and $-180^\circ$ are exactly $45^\circ$ apart; the proton and electron cases give the same magnitude, and the neutron case is smaller by a factor $\sqrt{2}$.

**(b)** The general results are the three formulas above with $y$ free: the proton case is always straight down, the electron case is always straight along $-x$, and the neutron case points at $P$, i.e. at the angle $180^\circ + \arctan(y/a)$ from $+x$. The gap between the first and the third is therefore always $90^\circ$, so the three directions are equally spaced only if the middle one is at $225^\circ$, i.e. $\arctan(y/a) = 45^\circ$, which gives $y = a = 0.100\,\mathrm{m}$. The solution is unique for $y > 0$, because $\arctan(y/a)$ is strictly increasing in $y$.

At that position the angle $PEU$ is a right angle: $\overrightarrow{EP} = (-a,-a)$ and $\overrightarrow{EU} = (a,-a)$ have dot product $-a^2 + a^2 = 0$, so $\angle PEU = 90^\circ$ exactly. The examination item uses this geometry; the generalisation shows that it is the *only* position at which the three possible directions are $45^\circ$ apart.

**(c)** With the unknown particle a neutron, the only force is the proton's, it is central, and the electron starts from rest, so the angular momentum about $P$ is zero at all times and the path is the straight line $EP$. The motion is a radial fall under the Coulomb force. Writing $r$ for the distance to the proton, energy conservation with $v(r_0) = 0$ at $r_0 = \sqrt{2}\,a = 0.1414\,\mathrm{m}$ gives $\tfrac12 m_e v^2 = k e^2\left(\frac{1}{r} - \frac{1}{r_0}\right)$, and therefore $t = \sqrt{\frac{m_e}{2 k e^2}}\int_0^{r_0}\sqrt{\frac{r}{r_0 - r}}\,\mathrm{d}r$. With $r = r_0\sin^2\theta$ the integral becomes $2r_0\int_0^{\pi/2}\sin^2\theta\,\mathrm{d}\theta = \frac{\pi r_0}{2}$, so $t = \frac{\pi}{2}\sqrt{\frac{m_e r_0^3}{2 k e^2}} = \frac{\pi}{2\sqrt{2}}\sqrt{\frac{m_e r_0^3}{k e^2}} = 3.712\times10^{-3}\,\mathrm{s}$.

The same answer comes from the degenerate-orbit argument: released from rest at $r_0$, the Coulomb orbit is a degenerate ellipse with apocentre $r_0$ and pericentre $0$, so its semi-major axis is $a_{\mathrm{orb}} = r_0/2 = 0.0707\,\mathrm{m}$, and Kepler's third law gives $T = 2\pi\sqrt{a_{\mathrm{orb}}^3 m_e/(k e^2)} = 7.424\times10^{-3}\,\mathrm{s}$. The fall from apocentre to pericentre is **half** a period, $T/2 = 3.712\times10^{-3}\,\mathrm{s}$, in agreement with the integral.

Validity: point charges, a fixed proton, and non-relativistic mechanics. The last condition is the one that binds: the speed diverges as the electron reaches the point charge, and it is already $3.1\times10^{6}\,\mathrm{m/s}$ at one Bohr radius ($5.29\times10^{-11}\,\mathrm{m}$), i.e. above $c$, so the result is a statement about the classical model, not about a real electron.

**(d) (i)** At the release point the acceleration is $a_0 = \frac{k e^2}{m_e r_0^2} = 1.266\times10^{4}\,\mathrm{m/s^2}$, so the Larmor power is $P = \frac{2}{3}\frac{k e^2 a_0^2}{c^3} = 9.15\times10^{-46}\,\mathrm{W}$. The fall lasts $3.71\,\mathrm{ms}$, so the energy radiated during it is at most $P t \approx 3.4\times10^{-48}\,\mathrm{J}$, against the $k e^2/r_0 = 1.63\times10^{-27}\,\mathrm{J}$ of kinetic energy the electron gains - a factor of about $2\times10^{21}$. Radiation is therefore negligible at a separation of this size, and (c) is the non-radiating calculation. The estimate is only valid away from the endpoint, where the classical point-charge model itself breaks down and both the radiated power and the speed diverge; at atomic scale the balance is the other way round, since at one Bohr radius the radiation-free fall takes $2.7\times10^{-17}\,\mathrm{s}$ but the radiative collapse takes $1.6\times10^{-11}\,\mathrm{s}$.

**(d) (ii)** Quantum-mechanically the electron's energy in the hydrogen-like state is quantised, so it cannot radiate continuously; it radiates only in discrete transitions and ends in the ground state, and that ground state is a wavefunction of finite extent rather than a point - the Coulomb singularity is cut off at the Bohr radius by the uncertainty principle, so the electron never localises at the proton. The result of (c) is the limit in which radiation is switched off and the electron is a point particle on a trajectory.

**Final answer.** (a) At $E = (0, a)$: unknown = proton $\Rightarrow \vec F = (0,\ -1.63\times10^{-26})\,\mathrm{N}$, straight down, $-90^\circ$; unknown = neutron $\Rightarrow \vec F = (-8.16\times10^{-27},\ -8.16\times10^{-27})\,\mathrm{N}$, towards the proton, $-135^\circ$, $|F| = 1.15\times10^{-26}\,\mathrm{N}$; unknown = electron $\Rightarrow \vec F = (-1.63\times10^{-26},\ 0)\,\mathrm{N}$, straight along $-x$, $180^\circ$. (b) $y = a = 0.100\,\mathrm{m}$, uniquely; there $\angle PEU = 90^\circ$. (c) Straight-line radial fall; $t = \frac{\pi}{2\sqrt{2}}\sqrt{m_e r_0^3/(k e^2)} = 3.71\times10^{-3}\,\mathrm{s}$ (the degenerate ellipse gives $T = 7.424\,\mathrm{ms}$, half of which is the fall). (d) $P_{\mathrm{Larmor}} = 9.15\times10^{-46}\,\mathrm{W}$, negligible here ($3.4\times10^{-48}\,\mathrm{J}$ against $1.63\times10^{-27}\,\mathrm{J}$); quantum-mechanically the electron radiates in discrete transitions and ends in a ground state of finite extent, so it never reaches the proton.

**The trap.** Three traps. (1) The neutron: a neutral particle exerts **no** electrostatic force at all, so the net force is set by the proton alone; assuming the unknown particle is automatically charged deletes the middle direction and destroys the $45^\circ$-spacing result of part (b). (2) The sign of the force on the electron: the proton attracts and an unknown electron repels, and in case (iii) both effects point the same way, so the two forces **add** rather than cancel - a student who assumes 'attraction and repulsion cancel' gets zero and loses the direction. (3) The fall time in part (c): the orbit is a **degenerate ellipse** with semi-major axis $r_0/2$, not $r_0$, and the fall is **half** a period, not a full one; using $a = r_0$ overestimates the time by $2^{3/2} = 2.83$ and using a full period overestimates it by 2. And the speed diverges as the electron reaches the point charge, so the non-relativistic answer is meaningful only for a separation far larger than atomic distances.

</details>

---

## Electric Potential and Currents

`electric-potential-currents` &mdash; 4 questions

### 1. Reading a potential landscape: field, force and turning points

`electric-potential-currents/HQ-1` &middot; difficulty: hard

Concepts: electric potential and potential difference; field as the negative gradient of the potential; energy conversion q Delta V and the sign of the charge

**Exam link.** December 2025 Q19 - potential and potential gradient at the centre of a charged triangle

A proton (charge $q=+e$, mass $m_p=1.67\times10^{-27}\,\mathrm{kg}$) moves along the $x$-axis in a region where the electrostatic potential (zero chosen arbitrarily) is

$$V(x) = 100 - 200x + 50x^2 \quad \mathrm{V}, \qquad x\ \text{in m}.$$

The field is static, so $\mathbf E = -\nabla V$ and energy is conserved. Take $+x$ to the right.

**(a)** Find the field component $E_x$ at $x = 0, 1, 2, 3\,\mathrm{m}$, and state the direction of the field at each point.

**(b)** Find the electric force on the proton at $x = 3\,\mathrm{m}$. What would the force be on an electron at the same point?

**(c)** Show that there is exactly one point where $E_x = 0$, and find the potential there. Is the potential zero where the field is zero?

**(d)** The proton is released from rest at $x = 3\,\mathrm{m}$. Find the two turning points of the motion (show both algebraic roots) and the maximum speed, saying where it occurs.

<details><summary>Worked solution</summary>

**Route.** Differentiate $V$ to get $\mathbf E = -\nabla V$; use $\mathbf F = q\mathbf E$ with the correct sign of the charge; then use energy conservation for the released proton.

**(a)**

$$E_x = -\frac{dV}{dx} = 200 - 100x \quad \mathrm{V/m}.$$

So $E_x(0) = +200\,\mathrm{V/m}$, $E_x(1) = +100\,\mathrm{V/m}$, $E_x(2) = 0$, $E_x(3) = -100\,\mathrm{V/m}$. The field points toward decreasing potential: $+x$ for $x < 2\,\mathrm{m}$ and $-x$ for $x > 2\,\mathrm{m}$.

**(b)** On the proton at $x = 3\,\mathrm{m}$:

$$F_x = qE_x = (1.602\times10^{-19})(-100) = -1.602\times10^{-17}\,\mathrm{N},$$

i.e. toward $-x$. On an electron ($q=-e$) at the same point the force is $+1.602\times10^{-17}\,\mathrm{N}$, toward $+x$. Same field, opposite force — the sign of the charge is decisive.

**(c)** $E_x = 0$ gives $200 - 100x = 0$, so $x = 2.00\,\mathrm{m}$ is the unique root. The potential there is

$$V(2) = 100 - 200(2) + 50(2^2) = -100\,\mathrm{V} \neq 0.$$

So a zero of the field is **not** a zero of the potential: the proton feels no force at $x = 2\,\mathrm{m}$, but the potential there is $-100\,\mathrm{V}$ relative to the chosen zero. (The zero of $V$ itself is arbitrary; only differences are physical.)

**(d)** Released from rest at $x = 3\,\mathrm{m}$, where $V(3) = -50\,\mathrm{V}$,

$$K(x) = -q\bigl(V(x)-V(3)\bigr),\qquad V(x)-V(3) = 150 - 200x + 50x^2 = 50(x-1)(x-3).$$

Turning points ($K=0$): $50(x-1)(x-3) = 0$, so $x = 1\,\mathrm{m}$ and $x = 3\,\mathrm{m}$. Both roots are physical: the proton moves back and forth between them, released from rest at $x=3\,\mathrm{m}$ and coming to rest again at $x=1\,\mathrm{m}$. The speed is largest where $V$ is smallest, at $x = 2\,\mathrm{m}$:

$$K_{\max} = -e\bigl(-100-(-50)\bigr)\,\mathrm{V} = 50\,\mathrm{eV} = 8.01\times10^{-18}\,\mathrm{J},$$

$$v_{\max} = \sqrt{\frac{2K_{\max}}{m_p}} = \sqrt{\frac{2(8.01\times10^{-18})}{1.67\times10^{-27}}} = 9.79\times10^{4}\,\mathrm{m/s} \approx 3.3\times10^{-4}c,$$

so the non-relativistic treatment is consistent. Check: $V(1) = -50\,\mathrm{V} = V(3)$, so $K=0$ at both ends of the swing $\checkmark$.

**Final answer.** E_x(0,1,2,3 m) = (+200, +100, 0, -100) V/m (field toward decreasing V); F on proton at x = 3 m is -1.60e-17 N (toward -x; on an electron, +1.60e-17 N); E_x = 0 only at x = 2.00 m, where V = -100 V != 0; turning points x = 1.00 m and 3.00 m (both physical); v_max = 9.79e4 m/s at x = 2.00 m.

**The trap.** Thinking E = 0 implies V = 0 (here E = 0 at x = 2 m but V = -100 V); dropping the minus sign in E_x = -dV/dx, which sends the proton the wrong way; using +e for an electron, which reverses the force direction.

</details>

### 2. The self-heating resistor: two algebraic roots, one operating point

`electric-potential-currents/HQ-2` &middot; difficulty: hard

Concepts: temperature dependence of resistance; Joule heating at a fixed supply voltage; self-consistent operating point with two algebraic roots

A resistor has resistance $R_0 = 10.0\,\Omega$ at $T_0 = 20.0\,{}^{\circ}\mathrm{C}$ and temperature coefficient $\alpha = 3.90\times10^{-3}\,\mathrm{K^{-1}}$ (linear model). It is connected across a fixed $12.0\,\mathrm{V}$ supply and warms up, losing heat to its surroundings at $P_{\rm out} = h(T-T_{\rm amb})$ with $h = 0.500\,\mathrm{W/K}$ and $T_{\rm amb} = 20.0\,{}^{\circ}\mathrm{C}$. Assume the resistor is ohmic at each temperature and that all electrical power leaves through this thermal link.

**(a)** Write the steady-state energy balance and show that it is a quadratic in $\theta = T - T_0$.

**(b)** Solve the quadratic, show both algebraic roots, and state which root is physical and why. Find the operating temperature, resistance, current and dissipated power.

**(c)** Check that $P = VI = I^2R = V^2/R$ agree at the operating point. Compare with the naive estimate obtained from the cold resistance ($I_0 = 1.20\,\mathrm{A}$, $P_0 = 14.4\,\mathrm{W}$) and explain why it is wrong.

<details><summary>Worked solution</summary>

**Route.** The supply fixes the voltage, so use $P_{\rm el} = V_s^2/R(T)$, not a fixed current. Equate electrical power in to heat out at steady state.

With $\theta = T - T_0$ and $T_{\rm amb} = T_0$,

$$R(\theta) = R_0(1+\alpha\theta),\qquad \frac{V_s^2}{R_0(1+\alpha\theta)} = h\theta.$$

$$144 = 5\theta(1+0.0039\theta)\quad\Longrightarrow\quad 0.0195\,\theta^2 + 5\theta - 144 = 0.$$

The two algebraic roots are

$$\theta = \frac{-5 \pm \sqrt{25 + 4(0.0195)(144)}}{2(0.0195)} = \frac{-5 \pm 6.0193}{0.039},$$

giving $\theta_1 = +26.14\,\mathrm{K}$ and $\theta_2 = -282.5\,\mathrm{K}$.

Root $\theta_2$ is unphysical: it would give $R = 10(1 + 0.0039\times(-282.5)) = -1.02\,\Omega < 0$ — a negative resistance — and lies far outside the range where the linear model about $T_0 = 20\,{}^{\circ}\mathrm{C}$ is valid. The physical root is $\theta_1 = +26.14\,\mathrm{K}$, i.e.

$$T = 46.1\,{}^{\circ}\mathrm{C}.$$

At the operating point:

$$R = 10(1 + 0.0039\times26.14) = 11.02\,\Omega,\qquad I = \frac{12.0}{11.02} = 1.089\,\mathrm{A},$$

$$P = VI = (12.0)(1.089) = 13.07\,\mathrm{W}.$$

Checks: $I^2R = (1.089)^2(11.02) = 13.07\,\mathrm{W}$ and $V^2/R = 144/11.02 = 13.07\,\mathrm{W}$ agree, and the heat leaving is $h\theta = (0.500)(26.14) = 13.07\,\mathrm{W} = P$ $\checkmark$.

The cold-resistance estimate uses $I_0 = 12.0/10.0 = 1.20\,\mathrm{A}$ and $P_0 = I_0^2R_0 = 14.4\,\mathrm{W}$. It is wrong because the supply holds the **voltage** fixed, not the current: as the resistor warms, $R$ rises and the current falls to $1.09\,\mathrm{A}$, so $P = V^2/R$ drops to $13.1\,\mathrm{W}$. (At fixed current, $P = I^2R$ would grow with $R$ — the form must match what is held fixed.)

Validity: linear $R(T)$ near $T_0 = 20\,{}^{\circ}\mathrm{C}$; steady state; all heat leaves through the single linear link (no radiation or other paths); ohmic behaviour at every temperature.

**Final answer.** Physical root: T = 46.1 °C (theta = +26.1 K; the other root theta = -282.5 K gives R = -1.02 Omega < 0 and is unphysical); R = 11.0 Omega; I = 1.09 A; P = 13.1 W. The cold-resistance estimate P = 14.4 W is wrong at fixed voltage.

**The trap.** Using P = I^2R with the cold current 1.20 A (giving 14.4 W): at a fixed supply voltage the current is not fixed, so as R rises with temperature the current falls and P = V^2/R drops. Also, rejecting neither algebraic root: the negative root gives negative resistance and must be discarded.

</details>

### 3. HVDC link: choosing the voltage and counting both cables

`electric-potential-currents/HQ-3` &middot; difficulty: hard

Concepts: resistance of a wire R = rho L / A; Joule heating in transmission lines; the return cable doubles the loss; loss fraction scales as 1 / Delta V^2 at fixed power

An HVDC link delivers $P_0 = 500\,\mathrm{MW}$ at a line voltage $\Delta V_0$ through two identical copper cables, one out and one back, each of length $L = 800\,\mathrm{km}$. Copper resistivity $\rho = 1.68\times10^{-8}\,\Omega\cdot\mathrm{m}$ (taken at $20\,{}^{\circ}\mathrm{C}$, temperature-independent here). In the course's simplified model the source holds $\Delta V_0$ fixed and delivers $P_0$, so the current is $I = P_0/\Delta V_0$ and the cable voltage drop does not feed back on it.

**(a)** At $\Delta V_0 = 600\,\mathrm{kV}$, find the current and the diameter $d$ of each round cable such that the total resistive loss is $4.0\%$ of $P_0$.

**(b)** With that diameter fixed, find the total loss fraction at $\Delta V_0 = 200\,\mathrm{kV}$ and at $1000\,\mathrm{kV}$.

**(c)** What line voltage is needed for the total loss to be $1.0\%$ of $P_0$ with the same cables?

**(d)** What is the total mass of copper in the two cables? (Mass density of copper: $8.80\times10^{3}\,\mathrm{kg/m^3}$.)

Describe the setup in words: two parallel cables run the distance $L$ between source and users; the same current $I$ goes out in one cable and returns in the other.

<details><summary>Worked solution</summary>

**Route.** One cable has resistance $R_c = \rho L/A = 4\rho L/(\pi d^2)$. Both cables carry the same current $I$, so

$$P_{\rm loss} = 2 I^2 R_c,\qquad T_r \equiv \frac{P_{\rm loss}}{P_0} = \frac{2I^2R_c}{P_0} = \frac{8\rho L P_0}{\pi d^2 \Delta V_0^2},$$

where the last step uses $I = P_0/\Delta V_0$. Two traps to avoid: do not put the full supply voltage $\Delta V_0$ across one cable in $P = V^2/R$ — the actual drop across one cable is only $IR_c$ — and do not forget the return cable (a factor of two in the loss).

**(a)** $I = (500\times10^6)/(600\times10^3) = 833\,\mathrm{A}$. With $T_r = 0.040$,

$$d = \sqrt{\frac{8\rho L P_0}{\pi T_r \Delta V_0^2}} = \sqrt{\frac{8(1.68\times10^{-8})(800\times10^3)(500\times10^6)}{\pi(0.040)(600\times10^3)^2}} = 3.45\times10^{-2}\,\mathrm{m}.$$

So $d = 3.45\,\mathrm{cm}$ per cable. Check: $R_c = 4\rho L/(\pi d^2) = 14.4\,\Omega$; drop per cable $IR_c = 12.0\,\mathrm{kV}$, total drop $24.0\,\mathrm{kV} = 4.0\%$ of $600\,\mathrm{kV}$; loss $2I^2R_c = 20.0\,\mathrm{MW} = 4.0\%$ of $P_0$ $\checkmark$.

**(b)** At fixed $d$, $T_r \propto 1/\Delta V_0^2$:

$$T_r(200\,\mathrm{kV}) = 0.040\left(\frac{600}{200}\right)^2 = 0.36 \rightarrow 36\%,\qquad T_r(1000\,\mathrm{kV}) = 0.040\left(\frac{600}{1000}\right)^2 = 0.0144 \rightarrow 1.44\%.$$

**(c)** $T_r = 0.010$: $\Delta V_0 = 600\,\mathrm{kV}\times\sqrt{0.040/0.010} = 1200\,\mathrm{kV} = 1.20\,\mathrm{MV}$.

**(d)** Mass per unit length of one cable:

$$\frac{m}{L} = \rho_m\frac{\pi d^2}{4} = (8.80\times10^3)\frac{\pi(0.03447)^2}{4} = 8.21\,\mathrm{kg/m}.$$

Two cables of $800\,\mathrm{km}$ each: $M = 2(800\times10^3)(8.21) = 1.31\times10^7\,\mathrm{kg} \approx 1.31\times10^4$ tonnes.

**Final answer.** (a) I = 8.33e2 A; d = 3.45 cm per cable (R_c = 14.4 Omega; drop 12.0 kV per cable, total loss 20.0 MW = 4.0%). (b) 36% at 200 kV; 1.44% at 1000 kV. (c) 1.20 MV. (d) 1.31e7 kg of copper (about 13,100 tonnes).

**The trap.** Putting the full supply voltage across one cable in P = (Delta V_0)^2/R_c: the cable drop is only I R_c, not Delta V_0. Also forgetting the return cable, which doubles the loss. At fixed delivered power, raising the voltage cuts the current and the loss quadratically.

</details>

### 4. The tapered copper wire: drift, resistance and the signal-speed trap

`electric-potential-currents/HQ-4` &middot; difficulty: hard

Concepts: current continuity and drift velocity I = n |q| A v_d; resistance of a non-uniform wire by integration; drift speed versus signal speed

A straight copper wire tapers uniformly from diameter $d_1 = 1.00\,\mathrm{mm}$ at one end to $d_2 = 2.00\,\mathrm{mm}$ at the other over a length $L = 10.0\,\mathrm{m}$, carrying a steady current $I = 2.00\,\mathrm{A}$. Copper: $n = 8.3\times10^{28}\,\mathrm{m^{-3}}$, $\rho = 1.68\times10^{-8}\,\Omega\cdot\mathrm{m}$. Assume steady state (no charge piles up anywhere) and uniform resistivity.

**(a)** Explain why the current is the same at every cross-section, and find the electron drift speed at the thin end and at the thick end. Which way do the electrons drift relative to the conventional current?

**(b)** Find the resistance of the tapered wire by integrating $dR = \rho\,dx/A(x)$ along its length. Compare with the value obtained (wrongly) from the mean diameter $1.50\,\mathrm{mm}$.

**(c)** Find the time one electron takes to drift through the whole wire. Compare it with the time the electrical signal needs (take the signal speed as $2\times10^{8}\,\mathrm{m/s}$). What does this say about why a lamp lights immediately after it is switched on?

<details><summary>Worked solution</summary>

**Route.** Current continuity in steady state; $v_d(x) = I/(n|q|A(x))$; integrate $1/A(x)$ for the resistance; integrate $1/v_d(x)$ for the drift transit time.

**(a)** In steady state charge cannot accumulate, so the same current crosses every section: $I(x) = I$. The areas are

$$A_1 = \frac{\pi(1.00\times10^{-3})^2}{4} = 7.85\times10^{-7}\,\mathrm{m^2},\qquad A_2 = \frac{\pi(2.00\times10^{-3})^2}{4} = 3.14\times10^{-6}\,\mathrm{m^2}.$$

$$v_{d,1} = \frac{I}{neA_1} = \frac{2.00}{(8.3\times10^{28})(1.602\times10^{-19})(7.85\times10^{-7})} = 1.92\times10^{-4}\,\mathrm{m/s},$$

$$v_{d,2} = \frac{I}{neA_2} = 4.79\times10^{-5}\,\mathrm{m/s}.$$

Four times the area means four times lower drift speed. The electrons drift **opposite** to the conventional current (their charge is negative).

**(b)** The diameter varies linearly, $d(x) = d_1 + (d_2-d_1)x/L$, so

$$R = \int_0^L \frac{\rho\,dx}{A(x)} = \frac{4\rho}{\pi}\int_0^L \frac{dx}{d(x)^2} = \frac{4\rho}{\pi}\,\frac{L}{d_1d_2},$$

where $\int_0^L dx/(d_1 + (d_2-d_1)x/L)^2 = L/(d_1d_2)$. Hence

$$R = \frac{4(1.68\times10^{-8})}{\pi}\,\frac{10.0}{(1.00\times10^{-3})(2.00\times10^{-3})} = 0.107\,\Omega.$$

The mean-diameter value is $R_{\rm wrong} = 4\rho L/(\pi(1.50\,\mathrm{mm})^2) = 0.0951\,\Omega$, about 11% too low: resistance is governed by $\int dx/A(x)$, not by $1/\langle A\rangle$, and the thin end dominates.

**(c)** The drift transit time is

$$t = \int_0^L \frac{dx}{v_d(x)} = \frac{ne}{I}\int_0^L A(x)\,dx = \frac{ne}{I}\,\frac{\pi}{4}L\left(d_1d_2+\frac{(d_2-d_1)^2}{3}\right) = 1.22\times10^5\,\mathrm{s} \approx 34\,\mathrm{h}.$$

(The mean area is $\frac{\pi}{4}\left(d_1d_2+\frac{(d_2-d_1)^2}{3}\right) = 1.833\times10^{-6}\,\mathrm{m^2}$, **not** the mean of the end areas $\frac{A_1+A_2}{2} = 1.963\times10^{-6}\,\mathrm{m^2}$: for a linear taper $A(x)$ is quadratic in $x$, so the trapezoid estimate of $t$ is 7% too high.)

The signal needs $t_{\rm sig} = L/(2\times10^8) = 5.0\times10^{-8}\,\mathrm{s}$. So an electron crawls — tens of hours to cross 10 m — while the change in the electric field propagates at $\approx 2\times10^8\,\mathrm{m/s}$. That is why the lamp lights immediately: the current starts everywhere essentially at once, and charge is not "used up" by the lamp.

Check: driving 2.00 A through the wire needs $V = IR = 0.214\,\mathrm{V}$ and dissipates $P = I^2R = 0.428\,\mathrm{W}$, plausible for a good conductor.

**Final answer.** (a) The same current I = 2.00 A crosses every section (steady state, no charge accumulation); v_d = 1.92e-4 m/s at the thin end and 4.79e-5 m/s at the thick end; electrons drift opposite the conventional current. (b) R = 0.107 Omega (mean-diameter value 0.095 Omega is wrong). (c) t_drift = 1.22e5 s ~= 34 h versus t_signal = 5.0e-8 s.

**The trap.** Using the mean diameter in R = rho L/A (the thin end dominates; integrate 1/A(x)); assuming one drift speed for the whole wire; taking the mean area as (A1+A2)/2 when integrating A(x) for the drift time (A(x) is quadratic in x for a linear taper, so the trapezoid value overestimates the time by 7%); confusing drift speed (~1e-4 m/s) with signal speed (~1e8 m/s).

</details>

---

## Magnetic Fields and Forces

`magnetic-fields-forces` &mdash; 4 questions

### 1. A bent wire in a field gap: arc length or end-to-end span?

`magnetic-fields-forces/HQ-1` &middot; difficulty: hard

Concepts: magnetic force on a curved current-carrying conductor in a uniform field; endpoint theorem: F = I L_AB x B, only the end-to-end displacement matters; right-hand rule for I l x B; force is perpendicular to the chord, not along it; only the portion of wire inside the field contributes

A stiff wire carries current $I = 5.0\,\mathrm{A}$ and is bent into a quarter circle of radius
$R = 6.0\,\mathrm{cm}$. It enters a uniform field region at point $A$ travelling horizontally to the right,
curves through the field, and leaves at point $B$ travelling vertically upwards. The field region is a
$10\,\mathrm{cm} \times 10\,\mathrm{cm}$ square; the field $\vec B = 0.40\,\mathrm{T}$ points into the page
and exists only inside the square. The arc lies entirely inside the field, with $A = (2\,\mathrm{cm},\ 2\,\mathrm{cm})$
and $B = (8\,\mathrm{cm},\ 8\,\mathrm{cm})$ ($x$ to the right, $y$ up). The lead-in and lead-out wires lie outside
the field.

**(a)** Find the net magnetic force on the wire: magnitude and direction.
**(b)** A student measures the length of wire inside the gap with a string, gets the arc length, and computes
$F = I\ell B$. What value do they get, and why is it not the force?
**(c)** If the current direction is reversed, what happens to the force? What if, with the original current,
the field pointed out of the page instead?

<details><summary>Worked solution</summary>

(**a) Endpoint theorem.** The force on an element is $d\vec F = I\,d\vec l\times\vec B$. With
$\vec B$ uniform over the whole arc and the current steady,
$\vec F = I(\int d\vec l)\times\vec B = I\,\vec L_{AB}\times\vec B$: only the end-to-end displacement of the
in-field portion enters, and the lead wires outside the field contribute nothing. This is valid for any smooth
or bent path in a *uniform* field; in a non-uniform field the integral cannot be collapsed.

$\vec L_{AB} = (0.06\,\hat x + 0.06\,\hat y)\,\mathrm{m}$ and $\vec B = -0.40\,\hat z\,\mathrm{T}$, so
$\vec L_{AB}\times\vec B = -0.024\,\hat x + 0.024\,\hat y\,\mathrm{m\cdot T}$, and
$\vec F = I\,\vec L_{AB}\times\vec B = (-0.12\,\hat x + 0.12\,\hat y)\,\mathrm{N}$. Hence
$|\vec F| = 0.170\,\mathrm{N}$, directed at $135^\circ$ from $+x$ — perpendicular to the chord $AB$ (which runs at
$45^\circ$), rotated $90^\circ$ counter-clockwise by the cross product with the field into the page.

**(b)** The arc length is $\ell = \pi R/2 = 9.43\,\mathrm{cm}$, so the student gets
$F = I\ell B = 5.0\times 0.0943\times 0.40 = 0.189\,\mathrm{N}$. That overcounts: the correct chord length is
$|\vec L_{AB}| = 6\sqrt{2}\,\mathrm{cm} = 8.49\,\mathrm{cm}$, giving $0.170\,\mathrm{N}$. The ratio is
$\ell/|\vec L_{AB}| = \pi/(2\sqrt{2}) = 1.11$, an 11% error. The force does not depend on the shape of the path,
only on its endpoints — the arc-length method is the trap.

**(c)** Reversing the current reverses the force: $\vec F = (+0.12\,\hat x - 0.12\,\hat y)\,\mathrm{N}$, same
magnitude, $315^\circ$ from $+x$. With the original current but the field out of the page, the cross product flips
sign and the force is again reversed. The right-hand rule (thumb along the current, fingers along $\vec B$) fixes
the sense in each case.

**Final answer.** $\vec F = (-0.12\,\hat x + 0.12\,\hat y)\,\mathrm{N}$, i.e. $|\vec F| = 0.170\,\mathrm{N}$ at $135^\circ$ from
$x$ (up and to the left, perpendicular to the end-to-end chord). The arc-length method gives $0.189\,\mathrm{N}$
and is wrong: only the end-to-end displacement enters. Reversing the current or the field reverses the force.

**The trap.** Using the arc length of the bent wire instead of the end-to-end displacement between entry and
exit — valid only for a straight wire, and here it overestimates the force by 11%. A second trap is drawing the
force along the chord: $\vec F = I\vec L\times\vec B$ is perpendicular to $\vec L$, not parallel to it.

</details>

### 2. An electron held in orbit by a nucleus and a magnet together

`magnetic-fields-forces/HQ-2` &middot; difficulty: hard

Concepts: Lorentz force on a moving charge; direction reverses with the sign of q; Coulomb attraction as one of the radial forces; uniform circular motion with two simultaneous radial forces; sign convention; quadratic equation and its unphysical root

**Exam link.** December 2024 Q21 — which uniform or central fields can hold a negative charge in a circular orbit

An electron ($q = -e$, $m = 9.11\times 10^{-31}\,\mathrm{kg}$) moves in a circle of radius
$R = 5.0\,\mathrm{cm}$ around a fixed point charge $Q = +0.15\,\mathrm{nC}$ at the centre, in a uniform magnetic
field perpendicular to the orbital plane. The electron circulates counter-clockwise in the $xy$-plane as seen from $+z$ (with $x$ to the right,
$y$ up and $z$ out of the page), so its velocity at the rightmost point of the orbit points in $+y$, at speed $v = 2.0\times 10^6\,\mathrm{m/s}$. Take inward (toward the centre) as positive, and $B$ positive out of the
page (along $+z$). Use $k = 1/(4\pi\varepsilon_0) = 8.987\times 10^9\,\mathrm{N\cdot m^2/C^2}$.

**(a)** What uniform $\vec B$ (magnitude and direction) holds the electron on this circle?
**(b)** The circulation is reversed (clockwise) with the same speed and radius. What $\vec B$ is needed now?
**(c)** Keep $\vec B$ fixed at the value from (a), directed into the page, and keep $R$ fixed. Find *every* speed
at which a circular orbit of this radius is possible, for either circulation sense (counter-clockwise or
clockwise as seen from $+z$ — the sense fixed by the convention above). Show both algebraic roots
of each quadratic and say which ones are physical.

<details><summary>Worked solution</summary>

(**a)** By the stated convention the electron moves counter-clockwise in the $xy$-plane as seen from $+z$, so
at the rightmost point of the orbit the velocity points upward ($+\hat y$). The Coulomb force on the electron is
attractive, hence inward:
$F_e = k e Q/R^2 = (8.987\times 10^9)(1.602\times 10^{-19})(0.15\times 10^{-9})/(0.050)^2 = 8.64\times 10^{-17}\,\mathrm{N}$.
The required centripetal force is
$m v^2/R = (9.11\times 10^{-31})(2.0\times 10^6)^2/0.050 = 7.29\times 10^{-17}\,\mathrm{N}$.
Since $F_e > mv^2/R$, the magnetic force must act *outward* with
$F_B = F_e - mv^2/R = 1.35\times 10^{-17}\,\mathrm{N}$. For a counter-clockwise-moving *negative* charge, an outward
magnetic force requires $\vec B$ into the page, with
$B = F_B/(ev) = 1.35\times 10^{-17}/((1.602\times 10^{-19})(2.0\times 10^6)) = 4.21\times 10^{-5}\,\mathrm{T}$.
Scalar check with the stated sign convention: $mv^2/R = keQ/R^2 + evB$ gives
$B = (mv^2/R - keQ/R^2)/(ev) = -4.21\times 10^{-5}\,\mathrm{T}$, i.e. into the page. Consistent.

**(b)** Clockwise circulation reverses $\vec v$, so for the same outward magnetic force $\vec B$ must reverse too:
$B = +4.21\times 10^{-5}\,\mathrm{T}$, out of the page. Equivalently, $mv^2/R = keQ/R^2 - evB$.

**(c)** With $\vec B = 4.21\times 10^{-5}\,\mathrm{T}$ into the page fixed:
Counter-clockwise: $\frac{m}{R}v^2 + (eB)v - \frac{keQ}{R^2} = 0$, whose roots are
$v = 2.00\times 10^6\,\mathrm{m/s}$ and $v = -2.37\times 10^6\,\mathrm{m/s}$. The negative root is not a speed; it is the
algebraic shadow of the clockwise solution. Clockwise: $\frac{m}{R}v^2 - (eB)v - \frac{keQ}{R^2} = 0$, whose roots are
$v = 2.37\times 10^6\,\mathrm{m/s}$ and $v = -2.00\times 10^6\,\mathrm{m/s}$; the negative root is not a speed — it
is the algebraic shadow of the counter-clockwise solution. So the two physical answers are
$2.00\times 10^6\,\mathrm{m/s}$ counter-clockwise and $2.37\times 10^6\,\mathrm{m/s}$ clockwise. Traps avoided:
assuming the magnetic force always points inward; dropping the Coulomb term (pure cyclotron gives
$B = 2.27\times 10^{-4}\,\mathrm{T}$, about five times too large); and missing the sign flip for the negative charge.

**Final answer.** (a) $B = 4.2\times 10^{-5}\,\mathrm{T}$ into the page. (b) $4.2\times 10^{-5}\,\mathrm{T}$ out of the page.
(c) $v = 2.00\times 10^6\,\mathrm{m/s}$ counter-clockwise or $2.37\times 10^6\,\mathrm{m/s}$ clockwise; the negative roots
$-2.37\times 10^6\,\mathrm{m/s}$ (counter-clockwise quadratic) and $-2.00\times 10^6\,\mathrm{m/s}$ (clockwise quadratic)
are not speeds, so they are unphysical.

**The trap.** Assuming the magnetic force always supplies (part of) the centripetal force — here it must point
outward because the Coulomb attraction alone exceeds $mv^2/R$. Forgetting the Coulomb term entirely gives the
pure-cyclotron value $2.27\times 10^{-4}\,\mathrm{T}$, about five times too large. And the force direction flips with
the sign of the charge, so the sign convention must be fixed before the algebra.

</details>

### 3. Two stages: velocity selector, then deflection field

`magnetic-fields-forces/HQ-3` &middot; difficulty: hard

Concepts: velocity selector: qE = qvB, so v = E/B independent of mass and charge; energy gain from acceleration through a potential difference: q Delta V = 1/2 m v^2; cyclotron radius in the deflection field: r = mv/(qB); two-stage logic: the accelerator fixes v(m/q), the selector admits only one speed

**Exam link.** December 2024 Q23 — the velocity selector between charged sheets

Singly charged ions ($q = +e$) start from rest and are accelerated through a potential difference
$\Delta V = 1.00\,\mathrm{kV}$. They then pass through a velocity selector with perpendicular fields
$E = 1.0\times 10^4\,\mathrm{V/m}$ and $B_1 = 50\,\mathrm{mT}$, and finally enter a second uniform field
$B_2 = 0.20\,\mathrm{T}$ perpendicular to their velocity, where they execute a semicircle and strike a detector.
All fields are uniform and the motion is non-relativistic.

**(a)** What speed does the selector transmit, and does it depend on the ion's mass or charge?
**(b)** Given the 1.00 kV pre-acceleration, what **mass-to-charge** ratio $m/q$ must the ions have to reach the
detector at all? Give $m$ for $q = +e$. (Equivalently, $q/m = 2.0\times10^{7}\,\mathrm{C/kg}$.)
**(c)** What is the orbit radius in $B_2$, and where does the detector sit relative to the entry slit?
**(d)** Which ions never reach region 2?

<details><summary>Worked solution</summary>

(**a)** Undeflected passage requires the electric and magnetic forces to cancel: $qE = qvB_1$, so
$v = E/B_1 = (1.0\times 10^4)/0.050 = 2.0\times 10^5\,\mathrm{m/s}$. The charge cancels: every species with this speed
passes, regardless of mass or charge magnitude or sign.

**(b)** The accelerator gives $\tfrac12 m v^2 = q\Delta V$, so only ions with
$\frac{m}{q} = \frac{2\Delta V}{v^2} = \frac{2(1000)}{(2.0\times 10^5)^2} = 5.0\times 10^{-8}\,\mathrm{kg/C}$ arrive at the
selector with the speed it transmits. For $q = +e = 1.602\times 10^{-19}\,\mathrm{C}$,
$m = (5.0\times 10^{-8})(1.602\times 10^{-19}) = 8.0\times 10^{-27}\,\mathrm{kg} \approx 4.8\,\mathrm{u}$. The two stages must be
satisfied simultaneously: the accelerator fixes $v(m/q)$, the selector admits only $v = E/B_1$.

**(c)** In the second field,
$r = \frac{mv}{qB_2} = \frac{m}{q}\frac{v}{B_2} = (5.0\times 10^{-8})\frac{2.0\times 10^5}{0.20} = 5.0\times 10^{-2}\,\mathrm{m}$.
The ions complete a semicircle, so the detector sits one diameter from the slit: $2r = 0.10\,\mathrm{m}$.

**(d)** Only ions with $m/q = 5.0\times 10^{-8}\,\mathrm{kg/C}$ reach region 2; every other ion emerges from the
accelerator at a different speed and is absorbed by the selector slits. The selector selects a *speed*, not a
species or a mass.

**Final answer.** $v = 2.0\times 10^5\,\mathrm{m/s}$ (independent of $m$ and $q$); $m/q = 5.0\times 10^{-8}\,\mathrm{kg/C}$
($m \approx 8.0\times 10^{-27}\,\mathrm{kg} \approx 4.8\,\mathrm{u}$ for $q = +e$); $r = 5.0\,\mathrm{cm}$, detector at
$2r = 10.0\,\mathrm{cm}$ from the slit; only ions with that $m/q$ reach region 2.

**The trap.** Using $B_1$ in the radius formula gives $r = 0.20\,\mathrm{m}$ — four times too big: region 2 is governed by
$B_2$ only. Reading the detector position as $r$ instead of $2r$ is a factor-of-two error. Computing $v$ from
$\Delta V$ with an assumed mass is circular: $m/q$ is the unknown. And the selector does not separate ions by
mass — it transmits whichever species happens to have $v = E/B_1$.

</details>

### 4. A current loop as a dipole: torque, energy, and the unstable flip

`magnetic-fields-forces/HQ-4` &middot; difficulty: hard

Concepts: magnetic dipole moment mu = N I A n-hat and the right-hand rule; torque tau = mu x B; theta is the angle between mu and B, not between the loop plane and B; potential energy U = -mu . B; work of turning the loop slowly; stable versus unstable equilibrium: torque vanishes at both 0 and 180 degrees

A flat coil of $N = 80$ turns and area $A = 2.5\times 10^{-4}\,\mathrm{m^2}$ carries $I = 2.0\,\mathrm{A}$ in a uniform
field $\vec B = 0.25\,\mathrm{T}$. The coil's magnetic dipole moment $\vec\mu = NIA\,\hat n$ makes an angle
$\theta = 60^\circ$ with $\vec B$. The turn is slow (no kinetic energy stored) and the current is held constant.

**(a)** Give $\vec\mu$: magnitude and direction (right-hand rule). Find the torque magnitude and direction at
$\theta = 60^\circ$, and state at which angles the torque vanishes and where it is maximal.
**(b)** How much work must an external agent supply to turn the coil slowly from $\theta = 0$ (aligned with the
field) to $\theta = 120^\circ$, and how much work does the field do over the same turn? Give the potential energy
at $\theta = 120^\circ$ relative to $\theta = 0$.
**(c)** The coil is released from rest at $\theta = 120^\circ$. Describe the motion: which way does it swing,
where is it fastest, and can it reach $\theta = 180^\circ$ (the anti-parallel state)?

<details><summary>Worked solution</summary>

(**a)** $\mu = NIA = 80\times 2.0\times 2.5\times 10^{-4} = 4.0\times 10^{-2}\,\mathrm{A\cdot m^2}$, directed along
$\hat n$ by the right-hand rule (curl the fingers along the current; the thumb gives $\hat n$, the loop's "north"
pole). The torque is $\vec\tau = \vec\mu\times\vec B$, with magnitude
$\tau = \mu B\sin\theta = (4.0\times 10^{-2})(0.25)\sin 60^\circ = 8.66\times 10^{-3}\,\mathrm{N\cdot m}$, acting to reduce
$\theta$ (to align $\vec\mu$ with $\vec B$). The torque vanishes at $\theta = 0^\circ$ and $180^\circ$ and is maximal at
$90^\circ$. Crucially, $\theta$ is the angle between $\vec\mu$ (the normal) and $\vec B$ — not the angle between
the loop plane and the field.

**(b)** With the current held constant, $U(\theta) = -\vec\mu\cdot\vec B = -\mu B\cos\theta$. Thus
$U(0) = -1.0\times 10^{-2}\,\mathrm{J}$ and $U(120^\circ) = -(4.0\times 10^{-2})(0.25)\cos 120^\circ = +5.0\times 10^{-3}\,\mathrm{J}$.
The agent's work is $W_{\text{agent}} = \Delta U = +1.5\times 10^{-2}\,\mathrm{J}$ (positive: the agent pushes against the
field's torque), and the field does $W_{\text{field}} = -1.5\times 10^{-2}\,\mathrm{J}$. State the sign convention: work
done *on* the loop by the agent is positive here.

**(c)** Released from rest at $120^\circ$ with $U = +5.0\times 10^{-3}\,\mathrm{J}$, the coil rolls downhill toward
$\theta = 0$, fastest at alignment where $K = U(120^\circ) - U(0) = 1.5\times 10^{-2}\,\mathrm{J}$, then swings past to
$-120^\circ$ and oscillates. It can never reach $180^\circ$, because $U(180^\circ) = +\mu B = +1.0\times 10^{-2}\,\mathrm{J}$
is higher than its starting energy. So although the torque is zero at $180^\circ$, that state is an *unstable*
equilibrium (a ball on a hill), not a destination the coil can settle into from this release point.

**Final answer.** $\mu = 4.0\times 10^{-2}\,\mathrm{A\cdot m^2}$ along $\hat n$ (right-hand rule);
$\tau(60^\circ) = 8.66\times 10^{-3}\,\mathrm{N\cdot m}$ via $\vec\tau = \vec\mu\times\vec B$ (zero at $0^\circ$ and $180^\circ$,
maximal at $90^\circ$); $W_{\text{agent}}(0\to 120^\circ) = +1.5\times 10^{-2}\,\mathrm{J}$, $W_{\text{field}} = -1.5\times 10^{-2}\,\mathrm{J}$;
released from $120^\circ$ it swings toward $0^\circ$ (fastest there) and oscillates between $\pm 120^\circ$, never
reaching $180^\circ$ — zero torque there marks unstable equilibrium.

**The trap.** Using the angle between the loop plane and the field in $\tau = \mu B\sin\theta$ — the angle is
between $\vec\mu$ and $\vec B$. Sign of the work: the agent supplies $+1.5\times 10^{-2}\,\mathrm{J}$ while the field
does $-1.5\times 10^{-2}\,\mathrm{J}$. And zero torque at $180^\circ$ does *not* mean stable equilibrium: it is the
maximum of the potential energy.

</details>

---

## Sources of Magnetic Fields

`sources-magnetic-field` &mdash; 5 questions

### 1. Field on the axis of a loop: exact value, half-maximum point, and the dipole trap

`sources-magnetic-field/HQ-1` &middot; difficulty: hard

Concepts: field on the axis of a current loop; magnetic dipole moment; far-field approximation and its validity limits

A circular loop of radius $R = 12.0\,\mathrm{cm}$ carries a steady current $I = 5.00\,\mathrm{A}$. Point $P$ is on the loop's symmetry axis, $y = 16.0\,\mathrm{cm}$ from the centre. Take $+y$ along the axis in the direction of the loop's magnetic moment $\vec\mu = I\pi R^2\hat n$ (right-hand rule).

(a) Find $\vec B$ at $P$: magnitude and direction. State the validity conditions of the formula you use.

(b) At what distance(s) $y$ from the centre is the axial field magnitude exactly one half of its value at the centre? Show all algebraic roots and say which are physical.

(c) At one of those points, estimate the field with the far-field dipole formula $B \simeq \frac{\mu_0}{4\pi}\frac{2\mu}{y^3}$ and compare with the exact result. Is the approximation justified there?

<details><summary>Worked solution</summary>

Route: integrate the Biot--Savart contribution around a circular loop. By rotational symmetry the transverse components cancel pairwise, so only the axial component survives -- valid for a thin circular loop, steady current, and a field point on the axis (off-axis there is no closed form in this course).

(a) $B(y) = \dfrac{\mu_0 I R^2}{2(R^2+y^2)^{3/2}}$, directed along $+\vec\mu$ on both sides of the loop. With $R^2 + y^2 = 0.120^2 + 0.160^2 = 0.0400\,\mathrm{m^2}$:

$$B = \frac{(4\pi\times10^{-7})(5.00)(0.120)^2}{2(0.0400)^{3/2}} = 5.65\times10^{-6}\,\mathrm{T} = 5.65\,\mu\mathrm{T},$$

in the $+y$ direction, i.e. along $\vec\mu$.

(b) $\dfrac{B(y)}{B(0)} = \dfrac{R^3}{(R^2+y^2)^{3/2}} = \dfrac12 \Rightarrow R^2 + y^2 = 2^{2/3}R^2 \Rightarrow y = \pm R\sqrt{2^{2/3}-1} = \pm 0.09197\,\mathrm{m} = \pm 9.20\,\mathrm{cm}$. Both signs are algebraic roots, and both are physical: the loop is symmetric under $y \to -y$, so the field has the same magnitude and the same direction (along $+\vec\mu$) at $y = +9.20\,\mathrm{cm}$ and at $y = -9.20\,\mathrm{cm}$.

(c) At $y = 9.20\,\mathrm{cm}$, $\mu = I\pi R^2 = 0.2262\,\mathrm{A\,m^2}$:

$$B_{\mathrm{dip}} = 10^{-7}\frac{2(0.2262)}{(0.09197)^3} = 5.82\times10^{-5}\,\mathrm{T} = 58.2\,\mu\mathrm{T},$$

versus the exact value $B(0)/2 = 13.1\,\mu\mathrm{T}$. The dipole formula overestimates by a factor 4.44. The approximation requires $y \gg R$; here $y = 0.77R$, so it is not justified.

**Final answer.** $B(16\,\mathrm{cm}) = 5.65\,\mu\mathrm{T}$ along $+\vec\mu$; $B = B(0)/2$ at $y = \pm 9.20\,\mathrm{cm}$ (both physical, field along $+\vec\mu$ on both sides); dipole estimate at $9.20\,\mathrm{cm}$ is $58.2\,\mu\mathrm{T}$ versus exact $13.1\,\mu\mathrm{T}$ -- not justified since $y = 0.77R$, i.e. not $y \gg R$.

**The trap.** Using the centre formula $B = \mu_0 I/(2R)$ off-axis, or the far-field $1/y^3$ dipole law at $y \sim R$: the dipole estimate at the half-maximum point overshoots by a factor 4.44. The field also does not reverse direction on the far side of the loop -- it is set by the current sense.

</details>

### 2. Field beyond the end of a finite solenoid: integrate, don't idealise

`sources-magnetic-field/HQ-2` &middot; difficulty: hard

Concepts: finite solenoid as a stack of loops; superposition along the axis; ideal-solenoid validity limits

A long solenoid has $N = 400$ turns, length $L = 0.40\,\mathrm{m}$, radius $R = 6.0\,\mathrm{cm}$, and carries $I = 2.50\,\mathrm{A}$. Point $P$ is on the solenoid's axis, at a distance $d = 10.0\,\mathrm{cm}$ beyond one end face.

(a) Model the solenoid as a stack of flat loops: set up the integral for the axial field at $P$ and evaluate it analytically.

(b) Give the numerical value of $B$ at $P$, with direction, and compare it with the ideal-solenoid estimate $B = \mu_0 n I$. Is that estimate legitimate here?

(c) As a check, compute the field at the end face ($d = 0$) and compare it with the field at the centre.

<details><summary>Worked solution</summary>

Route: treat the solenoid as a stack of loops. A slice $dz'$ at position $z'$ contains $n\,dz'$ turns ($n = N/L$) and contributes

$$dB = \frac{\mu_0 (n\,dz') I R^2}{2(R^2+u^2)^{3/2}}, \qquad u = z_P - z',$$

directed along the axis for every slice, so the magnitudes add. Integrating over the winding:

$$B = \frac{\mu_0 n I}{2}\left[\frac{u}{\sqrt{R^2+u^2}}\right]_{u=z_P-L}^{u=z_P}.$$

Validity: a steady current, a thin winding of uniform turn density treated as a continuum (the axial turn spacing $L/N = 1.0\,\mathrm{mm}$ is far below $R = 60\,\mathrm{mm}$), a field point on the axis, and negligible winding thickness.

Numbers: $n = 400/0.40 = 1000\,\mathrm{m^{-1}}$, $z_P = 0.50\,\mathrm{m}$. The bracket is

$$\frac{0.50}{\sqrt{0.060^2+0.50^2}} - \frac{0.10}{\sqrt{0.060^2+0.10^2}} = 0.992877 - 0.857493 = 0.135384,$$

so

$$B = \frac{(4\pi\times10^{-7})(1000)(2.50)}{2}(0.13538) = 2.13\times10^{-4}\,\mathrm{T} = 213\,\mu\mathrm{T},$$

along the axis in the direction of $\vec\mu$ (right-hand rule).

(b) The ideal-solenoid estimate gives $\mu_0 n I = 3.14\,\mathrm{mT}$ -- about $14.8\times$ too large. It is not legitimate here: $B = \mu_0 n I$ describes the deep interior of a long solenoid, far from its ends; $P$ lies outside the winding, $10\,\mathrm{cm}$ beyond it, where the ideal result fails.

(c) End face ($d = 0$, so $z_P = L = 0.40\,\mathrm{m}$): bracket $= \dfrac{0.40}{\sqrt{0.060^2+0.40^2}} - 0 = 0.98894$, giving $B = 1.55\,\mathrm{mT}$. Centre ($z_P = L/2$): bracket $= 2\dfrac{0.20}{\sqrt{0.060^2+0.20^2}} = 1.9157$, giving $B = 3.01\,\mathrm{mT}$. The end face gives $\approx 0.52$ of the centre value, tending to exactly one half for an ideal long solenoid.

**Final answer.** $B_P = 2.13\times10^{-4}\,\mathrm{T} = 213\,\mu\mathrm{T}$ along the axis (direction of $\vec\mu$); the ideal-solenoid value $3.14\,\mathrm{mT}$ overestimates by a factor $14.8$ and is invalid outside the winding; end face $1.55\,\mathrm{mT} \approx \tfrac12 B_{\mathrm{centre}} = 1.50\,\mathrm{mT}$ with $B_{\mathrm{centre}} = 3.01\,\mathrm{mT}$.

**The trap.** Applying $B = \mu_0 n I$ at or beyond the end of the solenoid -- that formula describes the deep interior only; outside the winding the field falls off and must be found by integration. Also dropping the minus sign when substituting the integration bounds.

</details>

### 3. Force on a rectangular loop beside a straight wire

`sources-magnetic-field/HQ-3` &middot; difficulty: hard

Concepts: force between parallel currents; superposition of wire fields over a loop; attraction of parallel currents, repulsion of antiparallel ones

**Exam link.** Training set (December 2024) Q19 -- net force on a square loop beside a straight wire (same force family; the omission of the loop side length was a printed distractor there)

A long straight wire carries $I_1 = 10.0\,\mathrm{A}$ to the right. A rectangular loop **above the wire**, in the plane of the page, carries $i = 4.00\,\mathrm{A}$ **counter-clockwise**. Its sides parallel to the wire are $\ell = 0.40\,\mathrm{m}$ long; its near side is $h_1 = 3.0\,\mathrm{cm}$ from the wire and its far side $h_2 = 13.0\,\mathrm{cm}$ from it.

(a) Find the force on each of the four sides and the net force on the loop: magnitude and direction.

(b) State which current senses attract and which repel, and what happens to the net force if the loop's current is reversed (the wire current is unchanged).

(c) What would a student get who forgets the length $\ell$ of the two long sides, and why is that result not a force?

<details><summary>Worked solution</summary>

Route: the long wire's field at the loop is $\vec B_1 = \dfrac{\mu_0 I_1}{2\pi r}$, out of the page above the wire (right-hand grip). The force on a straight segment is $\vec F = i\,\vec\ell \times \vec B$.

(a) $B(h_1) = \dfrac{\mu_0 I_1}{2\pi h_1} = 6.67\times10^{-5}\,\mathrm{T}$ and $B(h_2) = 1.54\times10^{-5}\,\mathrm{T}$, both out of the page, because the loop sits above a wire carrying current to the right. The loop current is counter-clockwise, so the near (lower) side carries its current to the right, **parallel** to the wire current, and is attracted toward the wire:

$$F_1 = i\ell B(h_1) = (4.00)(0.40)(6.67\times10^{-5}) = 1.067\times10^{-4}\,\mathrm{N} = 106.7\,\mu\mathrm{N}$$

downward (toward the wire). The far side carries current antiparallel to the wire, so it is repelled:

$$F_2 = i\ell B(h_2) = (4.00)(0.40)(1.54\times10^{-5}) = 2.46\times10^{-5}\,\mathrm{N} = 24.6\,\mu\mathrm{N}$$

upward (away). On the two short sides the current runs perpendicular to the wire; each carries a force along the wire of $i\dfrac{\mu_0 I_1}{2\pi}\ln(h_2/h_1) = 1.17\times10^{-5}\,\mathrm{N}$ - the left side pushed to the left and the right side pushed to the right - and the two cancel exactly, because both sides span the same range of heights $h_1$ to $h_2$ and carry opposite current. Net force:

$$F = 106.7\,\mu\mathrm{N} - 24.6\,\mu\mathrm{N} = 82.1\,\mu\mathrm{N}$$

toward the wire. Validity: the wire is long compared with the distances involved, and we use the exact $1/r$ field at each side, so no long-wire approximation is needed at the loop itself.

(b) Parallel (same-direction) currents attract and antiparallel currents repel -- the opposite of like charges. Reversing only the loop current swaps which side is parallel, so the net force reverses: $82.1\,\mu\mathrm{N}$ away from the wire. Reversing both currents leaves the force unchanged.

(c) Forgetting $\ell$ gives $F' = \dfrac{\mu_0 i I_1}{2\pi}\left(\dfrac{1}{h_1} - \dfrac{1}{h_2}\right) = 2.05\times10^{-4}$ -- this is a force per unit length ($\mathrm{N/m}$) mislabeled as a force, and numerically $2.5\times$ the true force. The missing $\ell$ is exactly the unit conversion; a dimensional check catches it.

**Final answer.** $F_1 = 106.7\,\mu\mathrm{N}$ toward the wire (near side), $F_2 = 24.6\,\mu\mathrm{N}$ away (far side), the two short sides $1.17\times10^{-5}\,\mathrm{N}$ each in opposite senses along the wire (they cancel); net $F = 82.1\,\mu\mathrm{N}$ toward the wire. Reversing the loop current reverses the net force to $82.1\,\mu\mathrm{N}$ away; omitting $\ell$ gives $2.05\times10^{-4}$ -- a force per unit length, not a force.

**The trap.** Adding the near-side and far-side forces as if they pointed the same way, using $h_1$ for both sides, or forgetting the side length $\ell$ (the training-paper distractor comes from exactly this omission). Parallel currents attract -- equal currents do not repel like equal charges. One more trap is to misread the loop's current sense: above the wire and running counter-clockwise, the near side is **parallel** to the wire current and is therefore attracted, not repelled.

</details>

### 4. Toroid: field inside the winding, in the hole, and outside

`sources-magnetic-field/HQ-4` &middot; difficulty: hard

Concepts: Ampere's law; toroid field; enclosed current and symmetry

**Exam link.** December 2024 Q22 -- two coaxial solenoids, field at the midpoint (same Ampere's-law family: superposition of symmetric source fields)

A toroid has $N = 800$ turns carrying $I = 3.00\,\mathrm{A}$, with inner radius $a = 6.0\,\mathrm{cm}$ and outer radius $b = 9.0\,\mathrm{cm}$. Find the magnetic field (magnitude and direction) at: (a) $r = 7.5\,\mathrm{cm}$, the mean radius inside the winding; (b) $r = 4.0\,\mathrm{cm}$, in the central hole; (c) $r = 12.0\,\mathrm{cm}$, outside the toroid. (d) What current would produce $B = 8.00\,\mathrm{mT}$ at the mean radius? State the validity conditions and the direction of the field inside the winding.

<details><summary>Worked solution</summary>

Route: Ampère's law, $\oint \vec B\cdot\mathrm d\vec l = \mu_0 I_{\mathrm{enc}}$, with a circular Amperian loop of radius $r$ coaxial with the toroid. By symmetry $\vec B$ is tangential and constant on that loop, so $B\,2\pi r = \mu_0 I_{\mathrm{enc}}$.

(a) For $a < r < b$ the Amperian loop threads all $N$ windings, so $I_{\mathrm{enc}} = NI$:

$$B = \frac{\mu_0 N I}{2\pi r} = \frac{(4\pi\times10^{-7})(800)(3.00)}{2\pi(0.075)} = 6.40\times10^{-3}\,\mathrm{T} = 6.40\,\mathrm{mT},$$

tangential, circulating with the current sense given by the right-hand rule.

(b) For $r < a$ the loop encloses no current ($I_{\mathrm{enc}} = 0$), so $B = 0$: the ideal toroid's field does not penetrate the central hole.

(c) For $r > b$ the loop passes through the winding twice, once with current in each direction, so $I_{\mathrm{enc}} = NI - NI = 0$, hence $B = 0$. The field is confined to the ring (ideal toroid, fringing neglected).

The field is not uniform across the winding: $B(a) = \dfrac{\mu_0 NI}{2\pi a} = 8.00\,\mathrm{mT}$ at the inner edge and $B(b) = 5.33\,\mathrm{mT}$ at the outer edge -- the $1/r$ dependence matters across the $3.0\,\mathrm{cm}$ thickness.

(d) Inverting $B = \dfrac{\mu_0 NI}{2\pi r}$:

$$I = \frac{2\pi r B}{\mu_0 N} = \frac{2\pi(0.075)(8.00\times10^{-3})}{(4\pi\times10^{-7})(800)} = 3.75\,\mathrm{A}.$$

Check: $\dfrac{(4\pi\times10^{-7})(800)(3.75)}{2\pi(0.075)} = 8.00\,\mathrm{mT}$ ✓.

Validity: tightly wound toroid, steady current; the ring formula holds for $a < r < b$, and the ideal result is zero in the hole and outside (fringing neglected).

**Final answer.** $B(7.5\,\mathrm{cm}) = 6.40\,\mathrm{mT}$ tangential inside the winding; $B = 0$ both in the central hole ($r < 6.0\,\mathrm{cm}$) and outside ($r > 9.0\,\mathrm{cm}$); $B(6.0\,\mathrm{cm}) = 8.00\,\mathrm{mT}$, $B(9.0\,\mathrm{cm}) = 5.33\,\mathrm{mT}$ ($1/r$ across the winding); required current for $8.00\,\mathrm{mT}$ at $7.5\,\mathrm{cm}$: $I = 3.75\,\mathrm{A}$.

**The trap.** Applying $B = \mu_0 NI/(2\pi r)$ outside the toroid or in the hole, where it gives a nonzero value but the true field is zero because the net enclosed current is zero; or using the solenoid formula $\mu_0 n I$ for a toroid. The field exists only inside the ring.

</details>

### 5. Hall effect: carrier sign from the voltage polarity, then the density

`sources-magnetic-field/HQ-5` &middot; difficulty: hard

Concepts: Hall effect; Hall voltage sign and carrier type; carrier density from a Hall measurement

A Hall ribbon carries $I = 15.0\,\mathrm{mA}$ to the right ($+x$) in a magnetic field $\vec B = 0.350\,\mathrm{T}$ out of the page ($+z$). The ribbon is $w = 4.0\,\mathrm{mm}$ wide (across $\vec B$, top edge to bottom edge) and $t = 0.50\,\mathrm{mm}$ thick (along $\vec B$). The measured Hall voltage is $V_{\mathrm{top}} - V_{\mathrm{bottom}} = +4.80\,\mathrm{mV}$.

(a) Are the charge carriers electrons or holes? State your sign convention and show the force direction for each carrier type.

(b) Find the carrier density $n$.

(c) Check your result: find the drift velocity, the Hall field, and reconstruct $V_H$ from them.

<details><summary>Worked solution</summary>

Route: Hall equilibrium, $q\,\vec v_d \times \vec B + q\,\vec E_H = 0$, with $I = n|q|v_d\,w t$ and $V_H = E_H w$. Sign convention: $+x$ to the right (current direction), $+y$ upward toward the top edge, $+z$ out of the page ($\vec B$).

(a) Positive carriers (holes) drift to the right, and $\vec v_d \times \vec B = \hat x \times \hat z = -\hat y$, so holes are pushed to the bottom edge -- the bottom becomes positive and $V_{\mathrm{top}} - V_{\mathrm{bottom}} < 0$. The measurement is positive, so the carriers are not holes. Electrons drift to the left and carry $q < 0$, so $q\,\vec v_d$ points right again: electrons are also pushed to the bottom edge, but they make it negative, so $V_{\mathrm{top}} - V_{\mathrm{bottom}} > 0$ -- matching the measurement. The carriers are electrons. (Reversing $\vec B$ or $I$ flips the sign; the polarity depends on the relative orientation of $\vec I$ and $\vec B$, never on the current direction alone.)

(b) $|V_H| = \dfrac{IB}{n e t} \Rightarrow n = \dfrac{IB}{e t |V_H|}$:

$$n = \frac{(15.0\times10^{-3})(0.350)}{(1.602\times10^{-19})(0.50\times10^{-3})(4.80\times10^{-3})} = 1.37\times10^{22}\,\mathrm{m^{-3}}.$$

(c) $v_d = \dfrac{I}{n e w t} = 3.43\,\mathrm{m/s}$; $E_H = v_d B = 1.20\,\mathrm{V/m}$; $V_H = E_H w = (1.20)(4.0\times10^{-3}) = 4.80\,\mathrm{mV}$ -- this reproduces the measurement, so $n$ is consistent. Note that the width cancels in the final formula: using $w$ instead of $t$ would give $n = 1.71\times10^{21}\,\mathrm{m^{-3}}$, an $8\times$ error since $w/t = 8$. Validity: one dominant carrier type, $\vec B \perp \vec I$, classical equilibrium, $\mu_0$ does not enter.

**Final answer.** Carriers are electrons (the bottom edge is negative, so $V_{\mathrm{top}} - V_{\mathrm{bottom}} > 0$); $n = 1.37\times10^{22}\,\mathrm{m^{-3}}$; check: $v_d = 3.43\,\mathrm{m/s}$, $E_H = 1.20\,\mathrm{V/m}$, $V_H = E_H w = 4.80\,\mathrm{mV}$ $\checkmark$.

**The trap.** Reading the sign of $V_H$ as the sign of the carrier charge -- electrons and holes are pushed to the same edge (both $q$ and $\vec v_d$ flip sign), so a positive $V_{\mathrm{top}} - V_{\mathrm{bottom}}$ means electrons here, not positive carriers. Also using the ribbon width instead of the thickness along $\vec B$ (an $8\times$ error in $n$).

</details>

---

## Electromagnetic Induction

`electromagnetic-induction` &mdash; 4 questions

### 1. Sliding rod through a field region: emf pulse, magnetic drag, and heat

`electromagnetic-induction/HQ-1` &middot; difficulty: hard

Concepts: motional emf; Faraday's law; Lenz's law; magnetic drag; energy balance (work = heat)

A pair of horizontal frictionless rails, separated by $\ell = 0.4\,\mathrm{m}$, is closed at $x = 0$ by a fixed connecting wire. A conducting rod of mass $m = 0.6\,\mathrm{kg}$ slides on the rails, completing a rectangular loop whose area grows as the rod moves to the right. A uniform magnetic field $B = 0.5\,\mathrm{T}$, directed into the page, fills the region $0 \le x \le D$ with $D = 1\,\mathrm{m}$, and is zero outside it. The rod starts at $x = 0$ at $t = 0$ with speed $v_0 = 3\,\mathrm{m/s}$ to the right. The loop resistance is $R = 0.2\,\Omega$; the rod and rails are otherwise resistanceless. Neglect self-inductance.

Take $+x$ to the right and choose the surface normal $\hat{\mathbf n}$ into the page; by the right-hand rule the positive circulation is then clockwise as seen on the page. State every sign explicitly.

(a) While the rod is in the field region ($0 < x < D$), find the induced emf, the induced current (magnitude and its direction in the rod), and the magnetic force on the rod. Justify the direction with Lenz's law.

(b) Find the rod's speed $v(x)$ while it is in the field, and its speed as it leaves the field at $x = D$. How long does the crossing take?

(c) Find the total Joule heat produced while the rod crosses the field, and compare it with the rod's loss of kinetic energy.

(d) What are the emf, current, force, and speed for $x > D$ (after the rod has left the field)?

<details><summary>Worked solution</summary>

Route: motional emf from Faraday's law for a moving conductor, Lenz's law for the direction, Newton's second law with the magnetic drag force, and energy conservation. Validity: $\mathbf v$, $\mathbf B$, and the rod are mutually perpendicular, so $\varepsilon = B\ell v$ applies; the field is uniform over the loop area in the field region.

Choose $\hat{\mathbf n}$ into the page, so the flux is $\Phi_m = B\ell x > 0$ while the rod is in the field and $d\Phi_m/dt = B\ell v > 0$. Faraday's law: $\varepsilon = -d\Phi_m/dt = -B\ell v$. The minus sign means the emf drives current opposite to the positive (clockwise) circulation, i.e. counterclockwise: in the rod (the right-hand side of the loop) the current flows upward ($+y$). Lenz check: the flux into the page is increasing, so the induced current must create a field out of the page --- counterclockwise --- agreeing. Numbers at entry ($v = 3\,\mathrm{m/s}$): $\varepsilon = -(0.50)(0.40)(3.0) = -0.600\,\mathrm{V}$ (magnitude $0.6\,\mathrm{V}$), $I = |\varepsilon|/R = 3\,\mathrm{A}$ upward in the rod. The force on the rod is $\vec F = I\vec\ell\times\vec B$: current upward and $\vec B$ into the page give a force to the left, opposing the motion, magnitude $F = B\ell I = B^2\ell^2 v/R = 0.6\,\mathrm{N}$ at entry.

(b) Newton's second law: $m\,dv/dt = -(B^2\ell^2/R)v$. With $dv/dt = v\,dv/dx$, $m\,dv/dx = -B^2\ell^2/R$, a constant, so $v(x) = v_0 - (B^2\ell^2/(mR))x = 3 - 0.333 x$ ($x$ in metres, $v$ in m/s). At $x = D = 1\,\mathrm{m}$: $v(D) = 2.67\,\mathrm{m/s}$ --- the rod is still moving, so it leaves the field. Equivalently $v(t) = v_0 e^{-kt/m}$ with $k = B^2\ell^2/R = 0.2\,\mathrm{kg/s}$, and $x(t) = (mv_0/k)(1-e^{-kt/m}) = 9.0(1-e^{-t/3.0})\,\mathrm{m}$; setting $x = D$ gives $t = (m/k)\ln(v_0/v_D) = 0.353\,\mathrm{s}$. The relation $v(x)$ is linear, so there is a single solution (no root ambiguity).

(c) Heat: $Q = \int I^2 R\,dt = (B^2\ell^2/R)\int v\,dx = (B^2\ell^2/R)\,\bar v\,D = 0.567\,\mathrm{J}$. Kinetic-energy loss: $\Delta K = \tfrac12 m(v_0^2 - v_D^2) = \tfrac12(0.60)(3.0^2 - 2.67^2) = 0.567\,\mathrm{J}$. They agree: the work done against the magnetic drag becomes Joule heat.

(d) For $x > D$ the flux $\Phi_m = B\ell D$ is constant, so $\varepsilon = 0$, $I = 0$, $F = 0$, and the rod coasts at constant speed $2.67\,\mathrm{m/s}$.

**Final answer.** $\varepsilon = -B\ell v$ while crossing (magnitude $0.6\,\mathrm{V} \to 0.533\,\mathrm{V}$); current $3\,\mathrm{A} \to 2.67\,\mathrm{A}$, counterclockwise, upward in the rod; $v(x) = 3 - 0.333 x\,\mathrm{m/s}$, $v(D) = 2.67\,\mathrm{m/s}$; crossing time $0.353\,\mathrm{s}$; heat $0.567\,\mathrm{J} = -\Delta K$; for $x > D$: $\varepsilon = I = F = 0$, $v = 2.67\,\mathrm{m/s}$ constant.

**The trap.** Computing the emf from the total flux $\Phi_m = B\ell D = 0.2\,\mathrm{Wb}$ and calling it $0.20\,\mathrm{V}$ --- the emf is $-d\Phi_m/dt$, not $\Phi_m$; while the rod crosses the field the emf is a pulse set by the speed, and once the rod has left the field the flux is constant and the emf is zero. Also, the induced current opposes the *change* of flux: since the into-the-page flux grows, the induced field points out of the page (current upward in the rod), not opposite to the field itself.

</details>

### 2. Induced electric field of a decaying solenoid

`electromagnetic-induction/HQ-2` &middot; difficulty: hard

Concepts: induced electric field; Faraday's law (integral form); solenoid; non-conservative field

A long solenoid of radius $R = 5\,\mathrm{cm}$ with $n = 1000\,\text{turns/m}$ carries a current $I(t) = I_0 e^{-\alpha t}$ with $I_0 = 2\,\mathrm{A}$ and $\alpha = 4\,\mathrm{s^{-1}}$. Its interior field is $B(t) = \mu_0 n I(t)$ along $+z$ (the solenoid axis), and the exterior field is approximately zero. At $t = 0$ the field is decreasing. Take $+z$ along the solenoid axis (as above), and describe every circulation direction as seen when looking from the $+z$ end of the solenoid back towards the origin.

(a) Using Faraday's law in integral form, find the induced electric field at $t = 0$ on a circle of radius $r = 2\,\mathrm{cm}$ (inside) and on one of radius $r = 10\,\mathrm{cm}$ (outside): magnitude and direction. Verify that the inside and outside expressions give the same value at the boundary $r = R$.

(b) A copper ring of radius $r = 2\,\mathrm{cm}$ and resistance $R_{\text{ring}} = 0.5\,\Omega$ is mounted coaxially inside the solenoid's bore (concentric with its axis). Find the induced emf and current at $t = 0$, with direction.

(c) Explain why the line integral of $\vec E$ between two fixed points depends on the path taken, so the induced field cannot be written as $-\nabla V$ and a "potential difference" between two points of the ring is not defined. Give a number: $\oint \vec E \cdot d\boldsymbol{\ell}$ around the $r = 2\,\mathrm{cm}$ ring.

<details><summary>Worked solution</summary>

Route: Faraday's law in integral form with circular symmetry; the emf-flux relation for a coaxial ring; the meaning of a nonzero circulation. Validity: long solenoid (length $\gg R$), quasi-static change, circular symmetry, $B \approx 0$ outside; the values below are for $t = 0$ (at general time multiply by $e^{-\alpha t}$).

With axial symmetry, $\vec E$ is tangential and constant on a coaxial circle: $\oint \vec E \cdot d\boldsymbol{\ell} = E(2\pi r) = |\pi r_{<}^2\,dB/dt|$, where $r_{<}$ is the smaller of $r$ and $R$. At $t = 0$, $|dB/dt| = \mu_0 n \alpha I_0 = (4\pi\times10^{-7})(1000)(4.0)(2.0) = 0.0101\,\mathrm{T/s}$.

Inside ($r = 0.02\,\mathrm{m} < R$): $E = (r/2)|dB/dt| = 0.000101\,\mathrm{V/m}$. Outside ($r = 0.1\,\mathrm{m} > R$): $E = (R^2/2r)|dB/dt| = 0.000126\,\mathrm{V/m}$. Boundary check: both give $E(R) = (R/2)|dB/dt| = 0.000251\,\mathrm{V/m}$ --- the field is continuous at $r = R$. Direction: $\vec B$ points along $+z$ and is decreasing, so the induced current would try to maintain a $+z$ field; by the right-hand rule (thumb along $+z$, fingers curling in the direction of $\vec E$) $\vec E$ circulates counterclockwise when viewed from the $+z$ side of the solenoid looking towards the origin, tangential to the circle.

(b) emf magnitude: $|\varepsilon| = \pi r^2 |dB/dt| = \pi(0.02)^2(0.0101) = 1.26\times10^{-5}\,\mathrm{V}$ ($12.6\,\mu\mathrm{V}$); $I = |\varepsilon|/R_{\text{ring}} = 2.53\times10^{-5}\,\mathrm{A}$ ($25.3\,\mu\mathrm{A}$), counterclockwise when viewed from the $+z$ side of the solenoid looking towards the origin.

(c) $\oint \vec E \cdot d\boldsymbol{\ell} = 1.26e-05\,\mathrm{V} \neq 0$. A conservative field has zero circulation around every closed path; since this one is nonzero, no scalar potential exists: the integral from one point to another differs for the two arcs of the ring, so a voltmeter connected across two points of the ring reads a value that depends on how its leads are routed --- there is no well-defined "potential difference".

**Final answer.** $E(2\,\mathrm{cm}) = 1.01\times10^{-4}\,\mathrm{V/m}$, $E(10\,\mathrm{cm}) = 1.26\times10^{-4}\,\mathrm{V/m}$, tangential and counterclockwise when viewed from the $+z$ side of the solenoid looking towards the origin, continuous at $R$ ($2.51\times10^{-4}\,\mathrm{V/m}$); ring: $|\varepsilon| = 1.26\times10^{-5}\,\mathrm{V}$, $I = 2.53\times10^{-5}\,\mathrm{A}$; circulation $= 1.26\times10^{-5}\,\mathrm{V} \neq 0$, so no potential difference is defined.

**The trap.** Using $E = (r/2)|dB/dt|$ outside the solenoid --- that formula holds only inside the changing-field region; outside, the flux is fixed at $\pi R^2 B$ so $E \propto 1/r$. Also dropping the sign/direction: the induced current opposes the *change* (here it reinforces the field because the field is decreasing).

</details>

### 3. Pulling a loop out of a field: the emf is a rate of change, not a flux

`electromagnetic-induction/HQ-3` &middot; difficulty: hard

Concepts: Faraday's law; flux versus rate of change of flux; Lenz's law; energy balance (work = heat)

**Exam link.** December 2025 Q23 -- emf = A·dB/dt depends on the area and on dB/dt only, never on the loop's resistance

A rectangular wire loop of height $h = 0.3\,\mathrm{m}$ and width $w = 0.5\,\mathrm{m}$ (the side along the direction of motion), total resistance $R = 0.25\,\Omega$, is pulled out of a uniform magnetic field $B = 0.4\,\mathrm{T}$ directed into the page. At $t = 0$ the loop's leading edge reaches the field boundary with the loop fully inside; an external agent then pulls it at constant speed $v = 2\,\mathrm{m/s}$ until it is completely outside. The field is zero outside the region.

Choose $\hat{\mathbf n}$ into the page, so positive circulation is clockwise.

(a) While the loop is leaving the field, find the flux $\Phi_m(t)$, the induced emf (magnitude, sign, and whether it is constant), and the induced current (magnitude and direction). Explain why the emf is not the flux, and why it is constant even though the flux keeps changing.

(b) Find the force the external agent must apply to keep the speed constant, the work done by the agent during the exit, and the Joule heat produced. Compare with the change in kinetic energy.

(c) What are the emf and current while the loop is wholly inside the field, and after it has left? If the same loop were pushed into the field instead, how would the current direction change?

<details><summary>Worked solution</summary>

Route: flux geometry for a loop crossing a straight field boundary, Faraday's law, Lenz's law for the direction, force on a current-carrying wire, and the mechanical work -- heat energy balance. Validity: uniform field with a straight boundary, constant speed, $v$, $B$, and the vertical wire sides mutually perpendicular so $\varepsilon = B\ell v$ applies while crossing.

While exiting, the area still in the field is $A(t) = h(w - vt)$ for $0 \le t \le w/v$, so $\Phi_m = Bh(w - vt) > 0$ and $d\Phi_m/dt = -Bhv = -0.24\,\mathrm{Wb/s}$. Faraday: $\varepsilon = -d\Phi_m/dt = +0.24\,\mathrm{V}$ --- constant during the whole exit. The positive sign means clockwise circulation: in the trailing (left, still-in-field) vertical side the current flows upward ($+y$). $I = \varepsilon/R = 0.96\,\mathrm{A}$.

The emf is not the flux: the flux at mid-exit is $Bh(w/2) = 0.03\,\mathrm{Wb}$, but the emf is $0.24\,\mathrm{V}$. The emf measures how fast the flux changes ($d\Phi_m/dt$), not how much flux there is. It is constant because the boundary is straight: the area leaves the field at the constant rate $dA/dt = -hv$.

Force on the trailing side: $F_{\text{mag}} = B h I$, directed left (opposing the exit); the agent applies $F = B^2 h^2 v/R = 0.115\,\mathrm{N}$ to the right for $0 < t < 0.25\,\mathrm{s}$ . Work: $W = Fw = 0.0576\,\mathrm{J}$. Heat: $Q = I^2 R t = (0.96)^2(0.25)(0.25) = 0.0576\,\mathrm{J}$ --- equal. The kinetic energy is unchanged ($\Delta K = 0$, since $v$ is constant), so all of the agent's work becomes heat: $W_{\text{agent}} = Q$.

(c) Wholly inside: flux constant $\Rightarrow \varepsilon = 0, I = 0$. Outside: $\Phi_m = 0 \Rightarrow \varepsilon = 0, I = 0$. Pushing the loop in: the into-the-page flux grows, so $d\Phi_m/dt > 0$, $\varepsilon < 0$ --- counterclockwise current, so the current in the entering (left) vertical side flows downward ($-y$) and the magnetic drag on that side is $F = B h I = 0.115\,\mathrm{N}$ to the right (out of the field) --- $I\vec\ell\times\vec B$ with $\vec\ell = -0.3\,\mathrm{m}\,\hat{\mathbf y}$ and $\vec B = -0.4\,\mathrm{T}\,\hat{\mathbf z}$ gives $+0.115\,\mathrm{N}$ along $+x$ --- opposing the leftward motion; the agent must therefore push LEFT, into the field, with $0.115\,\mathrm{N}$. The current direction reverses between entry and exit.

**Final answer.** $\Phi_m(t) = Bh(w - vt)$, $\varepsilon = +0.24\,\mathrm{V}$ constant while exiting ($0 \le t \le 0.25\,\mathrm{s}$), $I = 0.96\,\mathrm{A}$ clockwise (upward in the trailing side); agent force $0.115\,\mathrm{N}$, work $0.0576\,\mathrm{J}$, heat $0.0576\,\mathrm{J}$, $\Delta K = 0$; wholly inside or outside: $\varepsilon = I = 0$; pushing in reverses the current (counterclockwise), and the agent must then push LEFT, into the field, with $0.115\,\mathrm{N}$.

**The trap.** Computing the emf from the flux itself (e.g. $\Phi/t$) instead of from $d\Phi/dt$ --- the flux at mid-exit is $0.03\,\mathrm{Wb}$ but the emf is $0.24\,\mathrm{V}$; and missing that once the loop is wholly inside or wholly outside the flux is constant and the emf is exactly zero.

</details>

### 4. Rotating-coil emf: flux, phase, scaling and the motional-emf route

`electromagnetic-induction/HQ-4` &middot; difficulty: hard

Concepts: rotating-coil emf; Faraday's law; flux-emf phase; rms versus mean rectified value; motional emf versus transformer emf

A coil of $N = 200$ turns rotates at a constant rate in a uniform, time-independent magnetic field. The coil is a square of side $\ell = 0.1000\,\mathrm{m}$, so the area per turn is $A = 1.00\times10^{-2}\,\mathrm{m^2}$. The field has strength $B = 0.200\,\mathrm{T}$ and the coil turns at $f = 2.50\,\mathrm{rev/s}$, so $\omega = 2\pi f = 15.71\,\mathrm{rad/s}$ and the period is $T = 1/f = 0.400\,\mathrm{s}$. At $t = 0$ the coil's normal is parallel to $\vec B$. The rotation axis passes through the centre of the coil, parallel to one pair of its sides, and is perpendicular to $\vec B$.

The ends of the coil are open (no load is connected), so no current flows, no torque acts on the coil and no mechanical work is exchanged; the field is static and self-inductance is neglected.

(a) Write the flux through one turn, $\Phi(t)$, and the flux linkage $N\Phi(t)$, and hence the induced emf $\varepsilon(t) = -N\,\mathrm{d}\Phi/\mathrm{d}t$. Give the emf amplitude $\varepsilon_0$. Then state the phase of the emf relative to the flux: at which instants is $\varepsilon = 0$, at which is $|\varepsilon|$ largest, and does the emf lead or lag the flux, by how much?

(b) Show that $\varepsilon_0 = NBA\omega$, and say exactly how $\varepsilon_0$ changes if (i) the rotation rate, (ii) the field strength, (iii) the number of turns or (iv) the coil area is doubled. What is the frequency of the emf compared with the rotation frequency, and why?

(c) Over one full revolution compute the mean emf $\langle\varepsilon\rangle$, the mean square $\langle\varepsilon^2\rangle$, the rms value $\varepsilon_{\mathrm{rms}}$ and the mean rectified value $\langle|\varepsilon|\rangle$. Explain why $\langle\varepsilon\rangle = 0$ while $\langle\varepsilon^2\rangle \ne 0$, and why the rms value and the mean rectified value are not the same number.

(d) Re-derive the emf amplitude without using flux. Work at the instant when the coil's plane contains $\vec B$ (its normal is then perpendicular to $\vec B$): find the speed of the moving sides, compute the emf of one moving side from the motional-emf integral $\varepsilon_{\mathrm{side}} = \int_{\mathrm{side}}(\vec v \times \vec B)\cdot\mathrm{d}\boldsymbol{\ell}$ for that side, add up the sides that contribute, and show that the total equals $\varepsilon_0$ from (b). Finally, in one sentence each, contrast this emf with the emf in a transformer: in which case do the charges feel a magnetic force, and which case needs a changing magnetic field?

<details><summary>Worked solution</summary>

Route: flux of a rotating coil and Faraday's law for the emf and its phase; the scaling of the amplitude; cycle averages of a sine wave; then an independent motional-emf derivation on the moving conductors, and the contrast with a transformer. Validity: rigid coil turning at constant $\omega$, uniform static field over the whole coil area, and the flux rule applied to a loop of fixed shape; self-inductance is neglected and the circuit is open, so no current flows, no torque acts and there is no energy balance to close.

(a) With $\theta = \omega t$ the angle between the coil normal and $\vec B$ and $\theta(0) = 0$, the flux through one turn is $\Phi(t) = BA\cos(\omega t) = (2.00\times10^{-3}\,\mathrm{Wb})\cos(\omega t)$; the flux linkage is $N\Phi(t) = NBA\cos(\omega t)$, an amplitude of $NBA = 0.400\,\mathrm{Wb}$ (400 Wb-turns). Faraday's law gives $\varepsilon(t) = -N\,\mathrm{d}\Phi/\mathrm{d}t = NBA\omega\sin(\omega t) = (6.28\,\mathrm{V})\sin(15.71\,t)$.

Phase: $\varepsilon = 0$ at $t = 0,\,T/2,\,T$, exactly when the flux is extremal (most or least flux); $|\varepsilon| = \varepsilon_0$ at $t = T/4,\,3T/4$, exactly when the flux crosses zero. Since $\sin(\omega t) = \cos(\omega t - \pi/2)$, the emf waveform is the flux waveform advanced by $\pi/2$: the emf leads the flux by a quarter of a period, $T/4 = 0.100\,\mathrm{s}$.

(b) $\varepsilon_0 = NBA\omega = (200)(0.200)(1.00\times10^{-2})(15.708) = 6.2832\,\mathrm{V} \approx 6.28\,\mathrm{V}$. Every factor enters linearly: doubling the rotation rate (that is, $\omega$, and with it $f$) doubles $\varepsilon_0$; doubling $B$, $N$ or $A$ also doubles it. Nothing else enters --- the amplitude does not depend on the coil's resistance, since no current flows. The emf completes one cycle per revolution, so $f_{\mathrm{emf}} = 1/T = f = 2.50\,\mathrm{Hz}$: the flux runs through one full cosine cycle per turn, and its rate of change through one sine cycle.

(c) The positive and negative half-cycles cancel, so $\langle\varepsilon\rangle = 0$ over a full cycle (a DC instrument on the coil reads zero), while the squares never cancel: $\langle\varepsilon^2\rangle = \varepsilon_0^2\,\langle\sin^2\rangle = \varepsilon_0^2/2 = 19.739\,\mathrm{V^2}$, and $\varepsilon_{\mathrm{rms}} = \sqrt{\langle\varepsilon^2\rangle} = \varepsilon_0/\sqrt{2} = 4.443\,\mathrm{V}$. The mean rectified value is $\langle|\varepsilon|\rangle = \varepsilon_0\,\langle|\sin|\rangle = 2\varepsilon_0/\pi = 4.000\,\mathrm{V}$. The two differ by the form factor of a sine wave, $\varepsilon_{\mathrm{rms}}/\langle|\varepsilon|\rangle = \pi/(2\sqrt{2}) = 1.1107$ (the peak factor is $\varepsilon_0/\varepsilon_{\mathrm{rms}} = \sqrt{2}$): a rectifier-and-DC-meter instrument therefore under-reads an rms-calibrated meter by 10%.

(d) Geometry: the coil is a square of side $\ell = 0.1000\,\mathrm{m}$; the two sides parallel to the rotation axis lie a distance $r = \ell/2 = 0.0500\,\mathrm{m}$ from it, and the other two sides are perpendicular to the axis. Take the instant when the coil's plane contains $\vec B$, so the normal is perpendicular to $\vec B$, the flux is zero and the emf is at its maximum. The sides parallel to the axis move perpendicular to the plane of the coil, hence perpendicular to $\vec B$, at speed $v = \omega r = (15.708)(0.0500) = 0.7854\,\mathrm{m/s}$. The other two sides also move across the field, but their length is along $\vec B$, so the force on their charges is perpendicular to them and they contribute nothing. Each side parallel to the axis is a rod of length $\ell$ moving across the field, so $\varepsilon_{\mathrm{side}} = B\ell v = (0.200)(0.1000)(0.7854) = 0.01571\,\mathrm{V}$. The two sides of a turn are connected in series around the circuit and their emfs add (the side that moves up and the side that moves down drive the current the same way round the loop); with $N$ turns there are $2N = 400$ such sides in series, so $\varepsilon = 2N\varepsilon_{\mathrm{side}} = (400)(0.01571) = 6.2832\,\mathrm{V} = \varepsilon_0$ --- the motional route reproduces the flux route. Note the factor 2: each turn contributes $2B\ell v$, not $B\ell v$.

Transformer: in the rotating coil the charges are pushed by the magnetic force on a moving conductor (a motional emf, $\varepsilon = \oint(\vec v \times \vec B)\cdot\mathrm{d}\boldsymbol{\ell}$), which exists only where the conductor moves; in a transformer the coil is stationary and the emf is produced by the induced electric field of a time-varying flux ($\varepsilon = -\mathrm{d}\Phi/\mathrm{d}t$), which acts on the charges along the whole stationary circuit.

**Final answer.** $\Phi(t) = (2.00\times10^{-3}\,\mathrm{Wb})\cos(\omega t)$ per turn, $N\Phi(t) = (0.400\,\mathrm{Wb})\cos(\omega t)$ (400 Wb-turns), $\varepsilon(t) = (6.28\,\mathrm{V})\sin(15.71\,t)$, $\varepsilon_0 = NBA\omega = 6.28\,\mathrm{V}$; $\varepsilon = 0$ where the flux is extremal, $|\varepsilon| = \varepsilon_0$ where the flux crosses zero, and the emf leads the flux by $T/4 = 0.100\,\mathrm{s}$; $\varepsilon_0$ is linear in $f$, $B$, $N$ and $A$, and $f_{\mathrm{emf}} = f_{\mathrm{rot}} = 2.50\,\mathrm{Hz}$; $\langle\varepsilon\rangle = 0$, $\langle\varepsilon^2\rangle = 19.739\,\mathrm{V^2}$, $\varepsilon_{\mathrm{rms}} = 4.443\,\mathrm{V}$, $\langle|\varepsilon|\rangle = 4.000\,\mathrm{V}$; motional route: $v = \omega r = 0.785\,\mathrm{m/s}$, $\varepsilon_{\mathrm{side}} = 0.0157\,\mathrm{V}$, $2N\varepsilon_{\mathrm{side}} = 6.28\,\mathrm{V} = \varepsilon_0$.

**The trap.** Counting only one moving side per turn in the motional derivation gives $N\varepsilon_{\mathrm{side}} = 3.14\,\mathrm{V}$, half the correct emf --- each turn contributes two sides in series. And do not read the rms value off the mean rectified value: $\varepsilon_{\mathrm{rms}} = \varepsilon_0/\sqrt{2} = 4.443\,\mathrm{V}$ while $\langle|\varepsilon|\rangle = 2\varepsilon_0/\pi = 4.000\,\mathrm{V}$, a form factor $\pi/(2\sqrt{2}) = 1.111$ apart.

</details>

---

## Generators and Electric Motors

`generators-motors` &mdash; 4 questions

### 1. A DC motor winding up a lift: back emf, stall current and the steady lifting speed

`generators-motors/HQ-1` &middot; difficulty: hard

Concepts: DC motor back emf epsilon_mod = NBA omega; motor terminal equation V = epsilon_mod + IR; steady torque tau = NBA I against a load torque; effective multi-coil torque constant K = NBA (single-coil ripple tau = NBA I sin theta); stall current I_stall = V/R; efficiency eta = epsilon_mod / V

A permanent-magnet DC motor has an armature winding of $N = 200$ turns and area $A = 2.00\times 10^{-3}\,\mathrm{m^2}$, in a uniform field $B = 0.250\,\mathrm{T}$. Its winding resistance is $R = 1.00\,\Omega$ and it is supplied from a battery of $V = 12.0\,\mathrm{V}$. The motor drives a winding drum of radius $r = 2.00\,\mathrm{cm}$ that lifts a mass $m = 5.00\,\mathrm{kg}$. Use $g = 9.81\,\mathrm{m/s^2}$.

Model the motor in steady state: while the armature turns at angular speed $\omega$ it generates a back emf $\varepsilon_{\mathrm{mod}} = NBA\omega$ that opposes the battery, so the terminal equation is
$$V = \varepsilon_{\mathrm{mod}} + IR,$$
and the commutator keeps the shaft torque in one sense, with magnitude $\tau = NBA\,I$. (The armature is a distributed, multi-coil winding: coils at different angles keep the total torque nearly constant over a revolution, and the machine's effective torque constant is $K = NBA$, so $\tau = K I$ holds in steady state. A single concentrated coil would instead give a rippling torque $\tau = NBA I |\sin\theta|$ rather than a constant one — see the validity note in the solution.) At standstill ($\omega = 0$) there is no back emf and the motor draws the stall current $I_{\mathrm{stall}} = V/R$. The drum lifts the mass at constant speed, so the shaft torque equals the load torque and the mechanical power is $mgv$ with $v = \omega r$.

Sign convention: take $\omega > 0$ and $I > 0$ in the lifting sense; the back emf opposes the supply, so $\varepsilon_{\mathrm{mod}} \ge 0$ and $I \ge 0$ while the motor lifts.

**(a)** Find the stall current and the stall torque.

**(b)** Show that the motor can lift the $5.00\,\mathrm{kg}$ mass, and find the steady current, the back emf, the angular speed and the lifting speed.

**(c)** Find the mechanical output power, the heating power in the winding, the input power from the battery, and the efficiency. Check that the power balance closes.

**(d)** What is the largest mass the motor can hold steady, and what is its lifting speed then?

<details><summary>Worked solution</summary>

Validity of the model: steady state, negligible friction and iron losses, uniform field, no self-inductance; $\tau = K I$ with $K = NBA$ is the *effective* (multi-coil, revolution-averaged) torque constant of a distributed armature, and the commutator keeps the torque in one sense. This condition is essential, not cosmetic: for a single concentrated coil (course note 12) the instantaneous torque is $NBA I |\sin\theta|$, whose revolution average is only $(2/\pi)NBA I = 0.764\,\mathrm{N\,m}$ at the stall current — below the $0.981\,\mathrm{N\,m}$ load torque of part (b) — so the multi-coil idealisation is what makes parts (b) and (d) possible.

**(a) Stall.** At standstill, $\omega = 0$, so $\varepsilon_{\mathrm{mod}} = 0$ and
$$I_{\mathrm{stall}} = \frac{V}{R} = \frac{12.0\,\mathrm{V}}{1.00\,\Omega} = 12.0\,\mathrm{A}.$$
The effective torque constant is $K = NBA = (200)(0.250\,\mathrm{T})(2.00\times 10^{-3}\,\mathrm{m^2}) = 0.100\,\mathrm{N\,m/A}$, hence
$$\tau_{\mathrm{stall}} = NBA\,I_{\mathrm{stall}} = (0.100)(12.0) = 1.20\,\mathrm{N\,m}.$$

**(b) The $5.00\,\mathrm{kg}$ load.** The load torque on the drum is
$$\tau_L = mgr = (5.00)(9.81)(0.0200) = 0.981\,\mathrm{N\,m} < 1.20\,\mathrm{N\,m},$$
so the motor can hold and lift it. In steady state $\tau = \tau_L$, so
$$I = \frac{\tau_L}{NBA} = \frac{0.981}{0.100} = 9.81\,\mathrm{A},\qquad
\varepsilon_{\mathrm{mod}} = V - IR = 12.0 - (9.81)(1.00) = 2.19\,\mathrm{V}.$$
$$\omega = \frac{\varepsilon_{\mathrm{mod}}}{NBA} = \frac{2.19}{0.100} = 21.9\,\mathrm{rad/s},\qquad
v = \omega r = (21.9)(0.0200) = 0.438\,\mathrm{m/s}.$$

**(c) Power balance.**
$$P_{\mathrm{mech}} = \varepsilon_{\mathrm{mod}} I = (2.19)(9.81) = 21.5\,\mathrm{W}.$$
Independent check: $mgv = (5.00)(9.81)(0.438) = 21.5\,\mathrm{W}$ — the two routes agree.
$$P_{\mathrm{loss}} = I^2R = (9.81)^2(1.00) = 96.2\,\mathrm{W},\qquad
P_{\mathrm{in}} = VI = (12.0)(9.81) = 117.7\,\mathrm{W}.$$
$$P_{\mathrm{mech}} + P_{\mathrm{loss}} = 21.5 + 96.2 = 117.7\,\mathrm{W} = P_{\mathrm{in}}$$ — the balance closes (the last digit is rounding). The efficiency is
$$\eta = \frac{P_{\mathrm{mech}}}{P_{\mathrm{in}}} = \frac{\varepsilon_{\mathrm{mod}}}{V} = \frac{2.19}{12.0} = 0.1825,\quad\text{i.e. } 18.3\%.$$

**(d) Largest holdable mass.** As the load grows, the speed drops and the current approaches the stall current; at the limit $v \to 0$ and $I \to I_{\mathrm{stall}}$, so
$$m_\mathrm{max} = \frac{\tau_{\mathrm{stall}}}{gr} = \frac{1.20}{(9.81)(0.0200)} = 6.12\,\mathrm{kg},$$
and then the lifting speed is zero: the motor can just hold $6.12\,\mathrm{kg}$, not lift it. (A single-coil machine would instead have the revolution-averaged stall torque $(2/\pi)NBA I_\mathrm{stall} = 0.764\,\mathrm{N\,m}$ and would hold only $0.764/(9.81 \times 0.0200) = 3.89\,\mathrm{kg}$ — the multi-coil condition stated at the top is what makes the $6.12\,\mathrm{kg}$ answer possible.) (At no load, $\omega_0 = V/(NBA) = 120\,\mathrm{rad/s}$ and $I \to 0$.)

**Final answer.** I_stall = 12.0 A, tau_stall = 1.20 N m; with the 5.00 kg load: I = 9.81 A, eps_mod = 2.19 V, omega = 21.9 rad/s, v = 0.438 m/s, P_mech = 21.5 W, P_loss = 96.2 W, P_in = 117.7 W, eta = 18.3%; m_max = 6.12 kg at v = 0 m/s (no-load speed omega_0 = 120 rad/s).

**The trap.** Taking I = V/R = 12.0 A as the running current: that is only the stall current at omega = 0. Once the motor spins, eps_mod > 0 and the current is 9.81 A; using 12.0 A overstates the torque (1.20 N m versus the true 0.981 N m). The single-coil torque ripple is the other trap: a one-coil motor gives $\tau = NBA I |\sin\theta|$, whose revolution average is only $(2/\pi)NBA I$, so keeping that factor gives $m_\mathrm{max} = 3.89\,\mathrm{kg}$ and wrongly says the motor cannot lift the load; the model above is a distributed multi-coil armature with effective constant $K = NBA$. The sign trap is writing V = IR - eps_mod: that makes the back emf add to the current and predicts a speed that grows with the load — backwards. The back emf always opposes the supply.

</details>

### 2. The loaded hand generator: rms power, mean braking torque and work per turn

`generators-motors/HQ-2` &middot; difficulty: hard

Concepts: load current I(t) = eps_0 sin(omega t)/R_0: its mean over a cycle is zero, its rms value heats the load; rms versus peak values for average AC power; reaction torque tau_z proportional to sin^2(omega t) at double frequency; dead points: the braking torque vanishes twice per revolution, so the machine cannot self-start; energy balance tau_avg omega = P_avg and work per turn W = tau_avg 2 pi

A hand-cranked generator has a coil of $N = 100$ turns and area $A = 5.00\times 10^{-3}\,\mathrm{m^2}$, rotating at $f = 4.00\,\mathrm{rev/s}$ in a uniform field $B = 0.400\,\mathrm{T}$. Take $t = 0$ when the coil normal is parallel to $\vec B$ (flux maximum). One pole pair, so the emf frequency equals the crank frequency. The coil is connected to a purely resistive load $R_0 = 8.00\,\Omega$.

The emf law is taken as given here - it is derived in the electromagnetic-induction topic. With the coil normal at angle $\theta = \omega t$ to $\vec B$ and $\omega = 2\pi f$, the generated emf is
$$\varepsilon(t) = \varepsilon_0\sin(\omega t),\qquad \varepsilon_0 = NBA\omega,$$
and the load current follows from Ohm's law, $I(t) = \varepsilon(t)/R_0$. The field acts on that current, and the reaction torque on the shaft is
$$\tau_z(t) = NI(t)AB\sin(\omega t) = \frac{N^2B^2A^2\omega}{R_0}\sin^2(\omega t),$$
which by Lenz's law always opposes the crank. Validity: constant crank speed, a purely resistive load, an ideal crank and frictionless bearings, and the coil's own resistance and self-inductance neglected, so that the load is the only energy sink.

**(a)** Write the load current $I(t)$ with numbers inserted. Give its mean over a full cycle and its rms value, and say which of the two belongs in a heating calculation.

**(b)** Find the average power delivered to the load. Compare it with the power $P = \varepsilon^2/R_0$ evaluated at the peak emf, and explain the factor-of-two difference.

**(c)** Find the peak braking torque and its period average, and state the ripple frequency. Does the torque reverse direction every half turn? At which points of the turn does the braking torque vanish, and what does that mean for a generator that has to be started from rest?

**(d)** Find the work the crank must deliver per revolution and the average mechanical power the hand must supply, and check it against the electrical power delivered to the load. Finally: if the crank is turned twice as fast with the same load, by what factor does the average braking torque change, and by what factor does the average power change?

<details><summary>Worked solution</summary>

**Route.** The emf is given; the machine's job is to turn it into (i) the current in the load, (ii) the power that load absorbs, (iii) the reaction torque on the crank, and (iv) the balance between the hand's work and the electrical energy delivered.

**(a)** The angular speed is $\omega = 2\pi f = 8\pi = 25.1\,\mathrm{rad/s}$ and the emf amplitude is
$$\varepsilon_0 = NBA\omega = (100)(0.400)(5.00\times 10^{-3})(25.1327) = 5.03\,\mathrm{V},$$
so the load current is
$$I(t) = \frac{\varepsilon_0}{R_0}\sin(\omega t) = (0.628\,\mathrm{A})\sin(25.1\,t).$$
The current is positive for half the cycle and negative for the other half, so its mean over a cycle is $\langle I\rangle = 0\,\mathrm{A}$: this is an alternating-current load, not a dc one. The rms value is
$$I_{\mathrm{rms}} = \frac{I_0}{\sqrt{2}} = \frac{0.628}{\sqrt{2}} = 0.444\,\mathrm{A}.$$
The rms value is the one that heats the load, because the heating goes as $I^2$ and $\langle I^2\rangle = I_0^2/2$, whereas $\langle I\rangle^2 = 0$. The mean current cannot be used at all.

**(b)** The average power delivered to the load is
$$P_{\mathrm{avg}} = \langle I^2\rangle R_0 = \frac{I_0^2R_0}{2} = \frac{\varepsilon_0^2}{2R_0} = \frac{(5.03)^2}{2(8.00)} = 1.58\,\mathrm{W},$$
equivalently $P_{\mathrm{avg}} = I_{\mathrm{rms}}^2R_0 = (0.444)^2(8.00) = 1.58\,\mathrm{W}$. At the instant of the emf peak the power is $P_{\mathrm{peak}} = \varepsilon_0^2/R_0 = 3.16\,\mathrm{W}$, exactly twice the average, because the power follows $\sin^2(\omega t)$ and $\langle\sin^2\rangle = 1/2$ over a cycle.

**(c)** The peak braking torque is
$$\tau_{\mathrm{max}} = \frac{N^2B^2A^2\omega}{R_0} = \frac{(100)^2(0.400)^2(5.00\times 10^{-3})^2(25.1327)}{8.00} = 0.126\,\mathrm{N\,m}.$$
Since $\langle\sin^2\rangle = 1/2$,
$$\tau_{\mathrm{avg}} = \frac{\tau_{\mathrm{max}}}{2} = 0.0628\,\mathrm{N\,m}.$$
The torque is proportional to $\sin^2(\omega t)$, so it never changes sign: it always brakes and never reverses, and it ripples at twice the crank frequency, $2f = 8.00\,\mathrm{Hz}$. (The current reverses every half turn, but so does $\sin\theta$, so their product keeps its sign.)

The torque vanishes twice per revolution, where the coil normal lies along $\vec B$; these are the machine's dead points. A generator stopped at a dead point produces no torque at all, so the crank has to be pushed through it - it is the kinetic energy of the spinning crank that carries the machine across. Note also where the machine works hardest: the braking torque, the load current and the power delivered are all **in phase**, because $\tau \propto I\sin\theta$ and $I \propto \sin\theta$, so all three peak together at $\omega t = \pi/2$ - a quarter turn from the dead points, where the current is zero and the torque vanishes as well. The braking is therefore strongest exactly when the machine is delivering the most power, and it is weakest (zero) exactly when it is delivering none.

**(d)** The work the crank delivers per revolution is
$$W = \frac{P_{\mathrm{avg}}}{f} = \frac{1.58}{4.00} = 0.395\,\mathrm{J},$$
equivalently $W = \tau_{\mathrm{avg}}(2\pi) = (0.0628)(6.283) = 0.395\,\mathrm{J}$. The average mechanical power the hand must supply is
$$P_{\mathrm{mech}} = \tau_{\mathrm{avg}}\omega = (0.0628)(25.1327) = 1.58\,\mathrm{W},$$
which is exactly the electrical power delivered to the load. With an ideal crank and a purely resistive load the hand's work per turn (0.395 J) is entirely the Joule heat in the load (the same 0.395 J per turn); the field only redirects the hand's work, it supplies none of it.

At twice the crank speed, $\varepsilon_0 \propto \omega$, so $I_0 \propto \omega$ and $P_{\mathrm{avg}} = \varepsilon_0^2/(2R_0) \propto \omega^2$ - the average power quadruples. The torque obeys $\tau_{\mathrm{max}} \propto \omega$, so $\tau_{\mathrm{avg}}$ merely doubles. Cranking faster therefore demands four times the power but only twice the torque, and the work per revolution grows as $W = P_{\mathrm{avg}}/f \propto \omega$: the crank feels stiffer and the energy per turn grows, because the emf is generated faster.

**Final answer.** I(t) = (0.628 A) sin(25.1 t) with mean 0 A over a cycle and I_rms = 0.444 A (the rms value is the one that heats the load); P_avg = 1.58 W, while the peak-emf value eps_0^2/R_0 = 3.16 W is twice the average; tau_max = 0.126 N m, tau_avg = 0.0628 N m, always braking and never reversing, rippling at 8.00 Hz and vanishing twice per turn at the machine's dead points; work per revolution W = 0.395 J = tau_avg 2 pi and P_mech = tau_avg omega = 1.58 W = P_avg; at twice the crank speed tau_avg doubles and P_avg quadruples.

**The trap.** Peak versus rms: inserting the peak emf into $P = \varepsilon^2/R_0$ gives 3.16 W, twice the true average of 1.58 W - the factor 1/2 from $\langle\sin^2\rangle = 1/2$ is missing; equally, using the mean current (0 A) for the heating gives no heating at all. Torque direction: the torque does not flip every half turn; the current reverses then, but the coil has also passed the neutral position, so $\tau \propto \sin^2(\omega t)$ stays $\ge 0$ and the ripple is at 2f, not f. Third trap: reading the mean braking torque as the peak ($\tau_{\mathrm{avg}} = \tau_{\mathrm{max}}/2$), or assuming the generator pulls itself up from rest - the braking torque vanishes twice per revolution, so a crank stopped at a dead point delivers no torque at all.

</details>

### 3. The coasting bar: exponential magnetic braking, stopping distance and the heat bill

`generators-motors/HQ-3` &middot; difficulty: hard

Concepts: motional emf epsilon = B ell v; magnetic braking force F = B^2 ell^2 v / R; velocity-dependent force => exponential decay; energy balance: initial kinetic energy -> heat

A conducting bar of mass $m = 0.300\,\mathrm{kg}$ and length $\ell = 0.50\,\mathrm{m}$ slides on frictionless horizontal rails through a uniform field $B = 0.50\,\mathrm{T}$ perpendicular to the plane of the rails. The rails are closed by a resistor $R = 0.50\,\Omega$. The bar is given an initial speed $v_0 = 3.00\,\mathrm{m/s}$ along the rails and then released; nothing drives it afterwards.

While the bar moves, the loop area grows and the motional emf is $\varepsilon = B\ell v$, driving a current $I = \varepsilon/R$. The field exerts a force $F = I\ell B$ on the bar, and by Lenz's law it opposes the motion:
$$m\frac{dv}{dt} = -\frac{B^2\ell^2}{R}v.$$
Take $+x$ in the direction of $v_0$. Validity: $\ell \perp v \perp B$, uniform $B$, constant $R$, no self-inductance, frictionless rails.

**(a)** Solve for $v(t)$ and give the time constant $\tau$. Does the bar stop at a finite time?

**(b)** Find the total distance travelled before coming to rest, and the time at which the speed has fallen to half of $v_0$.

**(c)** Find the total heat produced in the resistor and compare it with the initial kinetic energy. Also give the initial emf, current, force and power.

<details><summary>Worked solution</summary>

**(a)** Put $k = B^2\ell^2/R = (0.50)^2(0.50)^2/0.50 = 0.125\,\mathrm{kg/s}$. Then
$$\frac{dv}{dt} = -\frac{k}{m}v
\quad\Longrightarrow\quad
v(t) = v_0 e^{-t/\tau},\qquad
\tau = \frac{m}{k} = \frac{0.300}{0.125} = 2.40\,\mathrm{s},$$
so $v(t) = (3.00\,\mathrm{m/s})\,e^{-t/(2.40\,\mathrm{s})}$. The speed approaches zero asymptotically: $v = 0$ only at $t \to \infty$, not at any finite time — but the distance travelled is finite (part b).

**(b)**
$$x(t) = \int_0^t v(t')\,dt' = v_0\tau(1 - e^{-t/\tau}),\qquad
x_\infty = v_0\tau = (3.00)(2.40) = 7.20\,\mathrm{m}.$$
Half speed: $e^{-t/\tau} = 1/2 \Rightarrow t_{1/2} = \tau\ln 2 = (2.40)(0.693) = 1.66\,\mathrm{s}$.

**(c)** Initially:
$$\varepsilon_0 = B\ell v_0 = (0.50)(0.50)(3.00) = 0.750\,\mathrm{V},\quad
I_0 = \frac{\varepsilon_0}{R} = 1.50\,\mathrm{A},$$
$$F_0 = I_0\ell B = (1.50)(0.50)(0.50) = 0.375\,\mathrm{N},\quad
P_0 = F_0v_0 = 1.125\,\mathrm{W}\quad\left(\text{check: }\frac{\varepsilon_0^2}{R} = \frac{0.750^2}{0.50} = 1.125\,\mathrm{W}\right).$$
The heat is
$$Q = \int_0^\infty I^2R\,dt
= \int_0^\infty \frac{B^2\ell^2}{R}v_0^2 e^{-2t/\tau}\,dt
= \frac{B^2\ell^2 v_0^2}{R}\frac{\tau}{2}
= \frac12 m v_0^2.$$
Numerically, $Q = (0.125)(3.00)^2(2.40)/2 = 1.35\,\mathrm{J}$ and $K_0 = \tfrac12(0.300)(3.00)^2 = 1.35\,\mathrm{J}$ — equal. All of the bar's initial kinetic energy ends as heat in the resistor; the magnetic field redirects the energy but supplies none of it.

**Final answer.** v(t) = (3.00 m/s) e^{-t/(2.40 s)} (tau = 2.40 s; rest only as t -> infinity); total distance 7.20 m; t_1/2 = 1.66 s; eps_0 = 0.750 V, I_0 = 1.50 A, F_0 = 0.375 N, P_0 = 1.125 W; total heat Q = 1.35 J = K_0.

**The trap.** Constant force: using the initial force F_0 = 0.375 N as if it stayed constant gives a = F_0/m = 1.25 m/s^2 and stopping distance v_0^2/(2a) = 3.60 m, exactly half the true 7.20 m. The force fades in proportion to the speed and vanishes at rest, so the decay is exponential, not uniform. Also, 'when does it stop' is answered 'only asymptotically': v never reaches zero at finite time even though the total distance is finite.

</details>

### 4. The induction motor: slip, the power split and the limits of the machine

`generators-motors/HQ-4` &middot; difficulty: hard

Concepts: the stator's rotating field turns at the synchronous speed $n_s = 120f/p$, where $p$ is the number of poles; slip $s = (n_s - n)/n_s$, and the frequency of the currents induced in the rotor $f_r = sf$; the rotor emf is proportional to $f_r$, so it stands still at its standstill value and falls to $s$ times that value in running; the air-gap power splits as $P_{gap} = \tau\omega_s$, $P_{mech} = \tau\omega_r = (1-s)P_{gap}$, rotor loss $\tau(\omega_s-\omega_r) = sP_{gap}$; with a lossless stator the efficiency is $\eta = 1-s$; at start $s = 1$, so no mechanical power is developed at all; in motoring $n < n_s$ always; above the field speed the slip is negative and the machine drives as an asynchronous generator

An induction motor is connected to a $50\ \mathrm{Hz}$ AC supply. The stator windings create a rotating magnetic field; the field drags the closed conducting loop in the rotor round, but the rotor always turns more slowly than the field itself. The machine has four poles, and its nameplate says $1395\ \mathrm{rpm}$ at full load. At that operating point the power crossing the air gap from the stator to the rotor is $8.00\ \mathrm{kW}$. In the simplified model used here the stator is lossless and the only losses sit in the rotor (copper and friction); nothing is said about the stator's magnetic circuit.

**(a)** Find the speed $n_s$ at which the stator's field rotates, the slip $s$ at full load, and the frequency $f_r$ of the currents induced in the rotor at full load.

**(b)** The rotor emf is proportional to the frequency of the currents induced in it. Give the rotor's electrical frequency and its induced emf (in units of the standstill emf $E_0$) at standstill, at full load, and at start. Comment on why the rotor emf is not at the supply frequency in steady running.

**(c)** Find the mechanical power developed in the rotor, the power lost in the rotor, and the efficiency of the machine at full load. State the assumption your efficiency rests on, and say what would have to be added to it for a real machine.

**(d)** Derive the relation you used in (c): why is the mechanical power $(1-s)$ times the air-gap power, and not the air-gap power itself? Start from the air-gap power and the torque, and show which speed appears in each power.

**(e)** Give the slip and the mechanical power at start. Explain why a rotor that drives a load can never reach the field speed, and say what changes - in the slip, in the sign of the torque, and in the direction of the power flow - if the rotor is instead driven from outside to a speed above the field speed.

<details><summary>Worked solution</summary>

**Route.** The field's speed comes from the supply frequency and the pole count; everything else follows from the slip, which is the single dimensionless number that characterises the machine.

**(a)** The rotating field's speed is $n_s = 120f/p = 120\times 50/4 = 1500\ \mathrm{rpm}$. The slip is
$$s = \frac{n_s - n}{n_s} = \frac{1500 - 1395}{1500} = 0.0700,$$
i.e. $7.00\%$ of the field speed. The rotor sees the field sweeping past it at the difference speed, so the currents induced in it have frequency
$$f_r = s f = 0.0700 \times 50 = 3.50\ \mathrm{Hz}.$$
The rotor's current frequency is $3.50\ \mathrm{Hz}$, not $50\ \mathrm{Hz}$: the supply frequency belongs to the stator.

**(b)** Standstill ($n = 0$): $s = 1$, so $f_r = f = 50\ \mathrm{Hz}$ and the induced emf is $E_0$, the standstill value. Full load: $f_r = 3.50\ \mathrm{Hz}$ and the induced emf is $E_0\,f_r/f = 0.0700\,E_0$, i.e. $7.00\%$ of its standstill value. Start is the same as standstill: $n = 0$, $s = 1$, $f_r = 50\ \mathrm{Hz}$, emf $= E_0$.

The reason is that the emf is generated by the *slipping* of the field past the rotor conductors, not by the supply: the conductors cut the field lines at the relative speed, which is $s$ times the field speed. In steady running the rotor's own frequency is therefore the slip frequency. (This is also why the rotor's emf is large at start and small in running: the motor works with a large emf and a large current at start, and with a small emf at full load.)

**(c)** The air-gap power is $P_{gap} = 8.00\ \mathrm{kW}$ and the mechanical power developed is $(1-s)$ of it:
$$P_{mech} = (1-s)P_{gap} = 0.9300 \times 8.00 = 7.44\ \mathrm{kW},$$
$$P_{loss,rotor} = s P_{gap} = 0.0700 \times 8.00 = 0.560\ \mathrm{kW}.$$
Check: $7.44 + 0.560 = 8.00\ \mathrm{kW}$ ✓. With a lossless stator the electrical power drawn is the air-gap power, so
$$\eta = \frac{P_{mech}}{P_{gap}} = 1-s = 0.930 \quad (93.0\%).$$
The assumption is that the stator is lossless - no copper loss, no core loss - so the only loss is in the rotor. A real machine would add the stator's copper and iron losses, and the rotor loss would be split between copper loss and friction and windage; the true efficiency is therefore below $93.0\%$.

**(d)** In steady running the torque $\tau$ that the air gap exerts on the rotor is the same torque that the rotor delivers to the shaft (the rotor's own inertia is not accelerating). The air-gap power is the torque multiplied by the speed of the field, because that is the speed at which the field does work on the rotor:
$$P_{gap} = \tau\omega_s.$$
The mechanical power is the same torque multiplied by the rotor's own speed:
$$P_{mech} = \tau\omega_r = \tau\,s\omega_s = (1-s)\,P_{gap}.$$
The difference is the power the rotor has to absorb because the field turns faster than the rotor does:
$$P_{gap} - P_{mech} = \tau(\omega_s - \omega_r) = \tau\,s\,\omega_s = s\,P_{gap},$$
and that is exactly the power dissipated as heat in the rotor conductors and by friction and windage. Numerically with $n_s = 1500\ \mathrm{rpm}$ and $n = 1395\ \mathrm{rpm}$: $\omega_s = 157.08\ \mathrm{rad/s}$, $\omega_r = 146.08\ \mathrm{rad/s}$, and $\tau = P_{gap}/\omega_s = 50.9\ \mathrm{N\,m}$, giving $\tau\omega_r = 7.44\ \mathrm{kW}$ and $\tau(\omega_s-\omega_r) = 0.560\ \mathrm{kW}$ ✓.

**(e)** At start $n = 0$, so $s = 1$ and the mechanical power developed is $(1-s)P_{gap} = 0$: the whole air-gap power is dissipated in the rotor, and the rotor's electrical frequency is the supply frequency $50\ \mathrm{Hz}$.

In motoring the slip must be positive, because the torque the field exerts on the rotor has to point in the direction of rotation, and that is only the case while the field runs ahead of the rotor. So $n < n_s$ always; a rotor cannot reach the field speed, because at $n = n_s$ the slip would vanish, the rotor would no longer cut any field lines, no emf and no current would be induced, no torque would exist, and the machine would be unable to drive a load at all.

If the rotor is driven from outside to $n > n_s$, then $s = (n_s-n)/n_s < 0$ - the rotor now runs ahead of the field. The relative motion has the opposite sense, so the induced emf and the induced current reverse, and so does the electromagnetic torque: it now opposes the rotation and acts as a brake. The machine becomes an asynchronous generator, and the power flow changes: mechanical power is fed in at the shaft and electrical power is delivered at the stator. The loss picture is unchanged in form, with the slip's magnitude: for a rotor at $1530\ \mathrm{rpm}$, $s = -0.0200$, the rotor loss is $|s|P_{gap} = 0.160\ \mathrm{kW}$ and the shaft power is $(1-s)P_{gap} = 8.16\ \mathrm{kW}$, of which $8.00\ \mathrm{kW}$ crosses the air gap and $0.160\ \mathrm{kW}$ is lost in the rotor.

Validity: four poles, $50\ \mathrm{Hz}$ supply, a sinusoidal rotating field, a lossless stator, rotor losses collected into a single term, and steady running (no transient acceleration).

**Final answer.** $n_s = 1500\ \mathrm{rpm}$; slip $s = 0.0700$ ($7.00\%$); rotor frequency $f_r = 3.50\ \mathrm{Hz}$. Rotor emf: standstill $E_0$ at $50\ \mathrm{Hz}$, full load $0.0700\,E_0$ at $3.50\ \mathrm{Hz}$, start $E_0$ at $50\ \mathrm{Hz}$. Air-gap power $8.00\ \mathrm{kW}$ splits into $P_{mech} = 7.44\ \mathrm{kW}$ and rotor loss $0.560\ \mathrm{kW}$; efficiency $\eta = 1-s = 0.930$ ($93.0\%$) for a lossless stator. The split follows from $P_{gap} = \tau\omega_s$, $P_{mech} = \tau\omega_r$, rotor loss $\tau(\omega_s-\omega_r) = sP_{gap}$. At start $s = 1$: no mechanical power, all $8.00\ \mathrm{kW}$ lost in the rotor. A load-driving rotor can never reach $n_s$ (at $s = 0$ there is no induced emf, no current and no torque); driven above $n_s$ the slip turns negative, the torque reverses and the machine generates.

**The trap.** Using the rotor frequency in the synchronous-speed formula, $n_s = 120f_r/p = 120\times 3.50/4 = 105\ \mathrm{rpm}$: the field's speed is set by the supply frequency and the pole count, never by the rotor's frequency. Second trap: assuming that all the air-gap power becomes mechanical power (that would give $\eta = 100\%$); the $sP_{gap}$ share is lost in the rotor, so the efficiency is $1-s = 93.0\%$, not $100\%$. Third trap: writing the slip as $n/n_s$ ($0.930$) instead of $(n_s-n)/n_s$ ($0.0700$) - the slip is the fraction by which the rotor FALLS SHORT of the field, and it is $7\%$ here, not $93\%$.

</details>

---

## Uncertainties and Experimental Method

`uncertainties` &mdash; 4 questions

### 1. When did the trolley pass the marker? The covariance of a fitted intercept and slope

`uncertainties/HQ-1` &middot; difficulty: hard

Concepts: least-squares line fit; uncertainty of the fit parameters; correlation between fit parameters; covariance propagation; reporting convention

A small trolley rolls along a straight track at constant speed. A video camera records its position $x$ at ten equally spaced times. The time stamps are exact (so the least-squares assumption that the uncertainties of the abscissa are negligible is satisfied), but every position reading carries a random scatter of a couple of centimetres.

| $t$ (s) | 0.0 | 0.8 | 1.6 | 2.4 | 3.2 | 4.0 | 4.8 | 5.6 | 6.4 | 7.2 |
|---|---|---|---|---|---|---|---|---|---|---|
| $x$ (m) | 0.231 | 0.943 | 1.634 | 2.282 | 2.986 | 3.621 | 4.340 | 4.996 | 5.712 | 6.355 |

The track carries a marker (a light-gate trigger) whose position is $x_0 = 6.000$ m; its position is known to better than 1 mm, so treat $x_0$ as exact.

**(a)** Fit the data to $x = A + Bt$ by least squares. Report $A$ and $B$ with their uncertainties, and state how strongly the two parameters are correlated (give the correlation coefficient $\rho$).

**(b)** Find the time $t^*$ at which the trolley passed the marker, with its uncertainty. You must use the fact that $A$ and $B$ come out of the *same* fit; do not treat them as independent quantities.

**(c)** Repeat the propagation of (b) as if $A$ and $B$ were independent, and comment on how much the answer changes.

<details><summary>Worked solution</summary>

**Route:** least-squares line fit $\rightarrow$ parameter uncertainties from the residual scatter $\rightarrow$ covariance of the two fitted parameters $\rightarrow$ general covariance propagation to $t^*$.

1. **The fit.** With $N = 10$: $\sum t_i = 36.0$ s, $\sum t_i^2 = 182.4$ s$^2$, $\sum x_i = 33.100$ m, $\sum t_i x_i = 164.0072$ s$\cdot$m, and $D = N\sum t_i^2 - (\sum t_i)^2 = 10\times182.4 - 36.0^2 = 528.0$ s$^2$. The intercept is $A = (\sum t_i^2\sum x_i - \sum t_i\sum t_i x_i)/D = 0.2522$ m and the slope $B = (N\sum t_i x_i - \sum t_i\sum x_i)/D = 0.8494$ m/s.
2. **Parameter uncertainties.** The residuals $r_i = x_i - (A+Bt_i)$ give $\sum r_i^2 = 3.252\times10^{-3}$ m$^2$, so $\sigma_y = \sqrt{\sum r_i^2/(N-2)} = 0.0202$ m. Then $\delta A = \sigma_y\sqrt{\sum t_i^2/D} = 0.0119$ m and $\delta B = \sigma_y\sqrt{N/D} = 0.0028$ m/s.
3. **The correlation.** For a least-squares line, $\mathrm{Cov}(A,B) = -\bar t\,\delta B^2 = -3.6\times(0.002775)^2 = -2.77\times10^{-5}$ m$\cdot$s and $\rho = \mathrm{Cov}/(\delta A\,\delta B) = -0.84$. The intercept and the slope are strongly *anti*-correlated.
4. **Propagation to the crossing time.** $t^* = (x_0-A)/B$ with $\partial t^*/\partial A = -1/B = -1.177$ s/m and $\partial t^*/\partial B = -(x_0-A)/B^2 = -7.967$ s$^2$/m. Including the covariance term,
$$\delta t^* = \sqrt{\Big(\frac{\delta A}{B}\Big)^2 + \Big(\frac{(x_0-A)\,\delta B}{B^2}\Big)^2 + 2\frac{\partial t^*}{\partial A}\frac{\partial t^*}{\partial B}\,\mathrm{Cov}(A,B)} = 0.0128\ \text{s}.$$
The three terms are $1.95\times10^{-4}$ s$^2$, $4.89\times10^{-4}$ s$^2$ and $-5.20\times10^{-4}$ s$^2$: the negative cross term removes almost exactly the size of one positive term, because a larger fitted intercept comes with a smaller fitted slope and the two errors partly cancel in the ratio.
5. **Comparison.** Dropping the covariance term (the "independent parameters" treatment) gives $\delta t^* = \sqrt{1.95\times10^{-4}+4.89\times10^{-4}} = 0.0261$ s, twice the correct value.

**Result:** $A = 0.252 \pm 0.012$ m, $B = 0.8494 \pm 0.0028$ m/s, $\rho(A,B) = -0.84$, $t^* = 6.767 \pm 0.013$ s.

**Final answer.** $A = 0.252 \pm 0.012$ m, $B = 0.8494 \pm 0.0028$ m/s, $\rho(A,B) = -0.84$; the trolley passed the marker at $t^* = 6.767 \pm 0.013$ s (treating $A$ and $B$ as independent would give the wrong value $\pm 0.026$ s).

**The trap.** Propagating to $t^* = (x_0-A)/B$ as if the fitted intercept and slope were independent, or applying the product/quotient rule to them: the two parameters come from one fit and are anti-correlated ($\rho = -0.84$), so their errors partly cancel and the correct uncertainty is $0.013$ s, not $0.026$ s.

</details>

### 2. Two students, one stopwatch: separating a rate error from scatter

`uncertainties/HQ-2` &middot; difficulty: hard

Concepts: random versus systematic uncertainty; standard deviation of the mean; weighted mean; standard score; correcting a known bias

**Exam link.** December 2025 Q5 — systematic versus random uncertainty of three instruments measured against a reference

In a free-fall experiment a ball is dropped from rest through a measured height $h = 1.500$ m, which is treated as exact. Two students each time eight drops with the *same* stopwatch and compare their results. The calibration certificate states that the stopwatch runs $1.0 \pm 0.2$ % fast: it displays $t_{\text{read}} = (1+\varepsilon)\,t_{\text{true}}$ with $\varepsilon = 0.010 \pm 0.002$, where the quoted uncertainty is a standard (1$\sigma$) uncertainty.

Student A's eight readings (s): 0.5540, 0.5600, 0.5615, 0.5565, 0.5590, 0.5550, 0.5625, 0.5555.
Student B's eight readings (s): 0.5545, 0.5610, 0.5635, 0.5570, 0.5630, 0.5550, 0.5655, 0.5565.

**(a)** For each student: the mean of the readings, the standard deviation of the mean, the random uncertainty of $g = 2h/t^2$, and the total uncertainty of $g$ once the stopwatch rate has been corrected. Quote $g \pm \delta g$ for each student.

**(b)** Are the two students' results compatible with each other? Use a standard score.

**(c)** Combine the two students' results into the best estimate of $g$ with a weighted mean. The rate error is the same for both students, so state clearly how you deal with it.

**(d)** What would you have concluded if the known $1\ \%$ rate error had been **left uncorrected** - that is, you reported the raw readings, but you still knew the certificate and its uncertainty? Is the accepted value $g = 9.81$ m/s$^2$ then still compatible with the result?

<details><summary>Worked solution</summary>

**Route:** mean and standard deviation of the mean $\rightarrow$ random part of $g$ $\rightarrow$ correction for the known rate error $\rightarrow$ systematic part of $g$ $\rightarrow$ compatibility test $\rightarrow$ weighted combination.

1. **Scatter.** Student A: $\bar t = 0.5580$ s, $\sigma = 0.003185$ s (Bessel-corrected), $\delta\bar t = \sigma/\sqrt 8 = 0.001126$ s. Student B: $\bar t = 0.5595$ s, $\sigma = 0.004259$ s, $\delta\bar t = 0.001506$ s.
2. **Random part.** $g = 2h/t^2$ gives $\delta g/g = 2\,\delta\bar t/\bar t$ (the factor 2 comes from the square). A: $0.404$ % $\rightarrow$ $\delta g_{\text{rand}} = 0.0397$ m/s$^2$; B: $0.538$ % $\rightarrow$ $0.0526$ m/s$^2$.
3. **Correction.** $t_{\text{true}} = t_{\text{read}}/(1+\varepsilon)$, so $g_{\text{true}} = g_{\text{read}}(1+\varepsilon)^2$: the value moves, not the uncertainty. A: $9.635\times1.0201 = 9.829$ m/s$^2$; B: $9.583\times1.0201 = 9.776$ m/s$^2$.
4. **Systematic part.** Only the uncertainty *of the correction* enters: $\delta g_{\text{syst}}/g = 2\,\delta\varepsilon/(1+\varepsilon) = 0.396$ %, i.e. $\delta g_{\text{syst}} = 0.0389$ m/s$^2$. Combined with the random part: A: $\sqrt{0.0397^2+0.0389^2} = 0.0556$ m/s$^2$ $\rightarrow$ $g_A = 9.83 \pm 0.06$ m/s$^2$; B: $0.0653$ m/s$^2$ $\rightarrow$ $g_B = 9.78 \pm 0.07$ m/s$^2$.
5. **Are the students compatible?** Their difference is $0.0526$ m/s$^2$, with uncertainty $\sqrt{0.0397^2+0.0526^2} = 0.0659$ m/s$^2$ (the rate error is common, so it cancels in the difference). The standard score is $z = 0.80 \le 2$: consistent.
6. **Weighted combination.** Weight by the *random* parts only, $w_i = 1/\delta g_{\text{rand},i}^2$: $w_A = 635.5$, $w_B = 361.1$ (A carries 64 % of the weight). The combined reading gives $g_{\text{read}} = 9.6163$ m/s$^2$, corrected to $9.8096$ m/s$^2$, with $\delta g_{\text{rand}} = 1/\sqrt{w_A+w_B} = 0.0317$ m/s$^2$ and the common systematic $\delta g_{\text{syst}} = 0.0389$ m/s$^2$; total $0.0501$ m/s$^2$. So $g = 9.81 \pm 0.05$ m/s$^2$ and $z = (9.8096-9.81)/0.0501 = -0.01$: fully consistent with the accepted value (against 9.82 m/s$^2$ the score is $-0.21$, the same verdict).
7. **Leaving the rate error uncorrected.** One would report $9.62 \pm 0.05$ m/s$^2$ and obtain $z = -3.9 > 3$: the accepted value would be *rejected*. (Had the rate error not been known at all, the quoted uncertainty would be the random part alone, $\pm 0.03$ m/s$^2$, and the score would be even more extreme, $z = -6.1$: the verdict is the same either way.) The scatter was never the problem — the common rate error was, and sixteen drops cannot average it away.

**Final answer.** $g = 9.81 \pm 0.05$ m/s$^2$ (weighted over the two students, corrected for the 1 % stopwatch rate), standard score $z = -0.01$ against 9.81 m/s$^2$ $\rightarrow$ consistent; without the rate correction the result would be $9.62 \pm 0.05$ m/s$^2$ with $z = -3.9$ $\rightarrow$ rejected.

**The trap.** Treating the 1 % rate error as a random error, so that sixteen drops are assumed to average it away, or adding it to the uncertainty instead of correcting the value: it is systematic and common to both students, and it cancels only in the *difference* of two results. The second trap is using $\delta g/g = \delta\bar t/\bar t$ instead of $2\,\delta\bar t/\bar t$ for $g = 2h/t^2$.

</details>

### 3. Aiming at 45 degrees: the range uncertainty when the first-order rule fails

`uncertainties/HQ-3` &middot; difficulty: hard

Concepts: error propagation; turning point of the model; second-order term; contribution analysis; reporting convention

**Exam link.** Summer 2024 Q2 — ranking the contributions of the different inputs to a propagated uncertainty (continuation of Q1)

A student throws a ball from the ground with a speed $v_0 = 15.0 \pm 0.1$ m/s at a nominal angle of $45^\circ$, on level ground, with no air resistance; take $g = 9.81$ m/s$^2$ as exact. The aiming is poor: the true angle lies somewhere in $45^\circ \pm 5^\circ$ (that interval is a bound, not a Gaussian width), while the speed uncertainty is a standard (1$\sigma$) uncertainty.

**(a)** Compute the range $R = v_0^2\sin 2\theta/g$, and compute the first-order contributions of $v_0$ and of $\theta$ to $\delta R$.

**(b)** The first-order answer of (a) is wrong. Explain why, and compute the actual effect of the aiming error on the range. Give the smallest range that this aiming error allows.

**(c)** Combine the two effects, report $R$ with its uncertainty in the course's convention (noting that one of the two inputs is a bound, not a standard uncertainty), and say which input now dominates.

**(d)** How do the numbers change if the student improves the aiming to $45^\circ \pm 1^\circ$?

<details><summary>Worked solution</summary>

**Route:** projectile model $\rightarrow$ partial derivatives $\rightarrow$ failure of the linearised rule at a maximum $\rightarrow$ second-order term $\rightarrow$ error budget.

1. **Model and value.** $R = v_0^2\sin 2\theta/g$; at $\theta = 45^\circ$, $\sin 2\theta = 1$, so $R = 225/9.81 = 22.936$ m.
2. **First-order contributions.** $\partial R/\partial v_0 = 2v_0\sin 2\theta/g = 3.058$ m per (m/s), so the speed contributes $3.058\times0.1 = 0.306$ m. But $\partial R/\partial\theta = 2v_0^2\cos 2\theta/g = 0$, so the angle contributes $0$ m.
3. **Why that is wrong.** $R(\theta)$ has a *maximum* at $45^\circ$: the curve is flat there, so the first-order term vanishes while the curvature does not. The linearised rule cannot be used here at all: at the maximum $\partial R/\partial\theta = 0$, so the leading change in $R$ is the quadratic term $2R_{\max}\Delta^2$ for every $\Delta\theta \neq 0$, however small. With $\delta\theta = 5^\circ = 0.08727$ rad that term is $0.349$ m, comparable with the speed's own $0.306$ m, so the angle cannot be ignored.
4. **The second-order term.** $R(45^\circ+\Delta) = R_{\max}\cos 2\Delta \simeq R_{\max}(1-2\Delta^2)$, so the range *drops* by $2R_{\max}\Delta^2 = 2\times22.936\times0.08727^2 = 0.349$ m. Exactly: at $40^\circ$ and $50^\circ$, $R = 225\sin 80^\circ/9.81 = 22.587$ m, so the aiming error allows the range to fall to 22.59 m (it can never increase it).
5. **Budget.** The speed contributes $\pm 0.31$ m (1$\sigma$; the course convention keeps two digits because $0.306$ m has leading digit 3). The aiming error is a *bound*, not a standard uncertainty: it can only pull the range down, and at worst by 0.35 m, so from the aim alone $R$ lies in $[22.59, 22.94]$ m. Adding the speed's band gives $R$ in $[22.28, 23.24]$ m about the nominal 22.94 m. The aim is at least as important as the speed and cannot be ignored — exactly the opposite of what the first-order rule suggests, and a naive analysis would have told the student to ignore the angle — but its contribution is a bound, so it is quoted as an interval, not folded into a symmetric $\pm$. (Ranking a bound strictly against a 1$\sigma$ would need a distribution model for the aiming error; the statement above does not.) A symmetric $R \pm \delta R$ is not available here at all: the course convention presupposes that $\delta R$ is a standard uncertainty.
6. **With improved aiming.** The second-order term falls to 0.014 m, i.e. 5 % of the speed's 0.31 m, so the aiming error can now be neglected: $\delta R = \sqrt{0.306^2+0.014^2} = 0.306$ m, which the course convention rounds to $0.31$ m (leading digit 3 keeps two digits), so $R = 22.94 \pm 0.31$ m. What has become negligible is the quadratic term, not the linearisation: the angle's first-order contribution is zero at the maximum for *any* tolerance, so the first-order rule happens to be right here only because the quadratic term it neglects has shrunk below the speed's own uncertainty.

**Final answer.** $R = 22.94$ m nominally; the $45^\circ \pm 5^\circ$ aiming tolerance is a bound, not a standard uncertainty, so the honest report is the interval $R \in [22.28, 23.24]$ m (the aim alone allows the range to fall to 22.59 m) and there is no symmetric $\pm$; the speed contributes $\pm 0.31$ m (1$\sigma$). With the aim improved to $45^\circ \pm 1^\circ$ the aim's bound falls to 0.014 m and the report becomes $R = 22.94 \pm 0.31$ m. A first-order propagation would give $22.94 \pm 0.31$ m and wrongly credit the angle with zero uncertainty.

**The trap.** Using the linearised rule $\delta R = |\partial R/\partial\theta|\,\delta\theta$ at the maximum of $R$: there $\partial R/\partial\theta = 0$, so the angle appears to contribute nothing and the first-order budget comes out at 0.31 m, while the real aiming error is the second-order term $2R_{\max}(\delta\theta)^2 \approx 0.35$ m and is one-sided (the range can only get smaller). The second trap is folding that one-sided bound into a symmetric $\pm$ with the speed's 1$\sigma$: the course's $x \pm \delta x$ presupposes a standard uncertainty, so with a bound the result has to be quoted as an interval.

</details>

### 4. A spring launcher: the dimensionless constant from dimensional analysis and regression

`uncertainties/HQ-4` &middot; difficulty: hard

Concepts: dimensional analysis and natural scales; dimensionless model; least-squares regression and slope uncertainty; propagation through a quotient; standard score

**Exam link.** Summer 2024 Q6 — natural scales (length and time) for a model built from mass, speed, length, gravity and force

A student launches a steel ball with a coil spring. The spring has a stiffness $k = 90.0 \pm 1.8$ N/m and the ball has a mass $m = 50.0 \pm 0.5$ g (both quoted uncertainties are standard). The spring is compressed by $x$ (measured to 0.1 mm) and released from rest; the launch speed $v_0$ is measured from the flight of the ball. The six launches are:

| $x$ (m) | 0.040 | 0.050 | 0.060 | 0.070 | 0.080 | 0.090 |
|---|---|---|---|---|---|---|
| $v_0$ (m/s) | 1.649 | 2.008 | 2.458 | 2.829 | 3.283 | 3.656 |

The $x$-uncertainties are small enough to be neglected in the fit, and the scatter in $v_0$ is random.

**(a)** Use dimensional analysis to find the form of the model $v_0 = f(x,m,k)$: state the natural scales and the dimensionless group, and say what the analysis cannot tell you.

**(b)** Fit $v_0 = A + Bx$ by least squares, report $A$ and $B$ with uncertainties, and test whether $A$ is consistent with zero.

**(c)** Use the fit to determine the dimensionless constant $C$ in $v_0 = C\,x\sqrt{k/m}$, with its uncertainty.

**(d)** An ideal, lossless launcher would have $C = 1$ (energy conservation, $\tfrac12 kx^2 = \tfrac12 m v_0^2$, with the ball leaving the spring at its natural length). Test the measured $C$ against 1 with a standard score and interpret the result.

<details><summary>Worked solution</summary>

**Route:** dimensional analysis $\rightarrow$ natural scales $\rightarrow$ dimensionless group $\rightarrow$ least-squares line $\rightarrow$ propagation to the dimensionless constant $\rightarrow$ standard score.

1. **Dimensions.** $v_0$ [L T$^{-1}$], $x$ [L], $m$ [M], $k$ [M T$^{-2}$]: four variables, three base dimensions, so there is exactly one independent dimensionless group. Solving the dimension equations for the characteristic length and time gives $\lambda = x$ and $\tau = \sqrt{m/k} = \sqrt{0.0500\ \text{kg}/90.0\ \text{N/m}} = 0.02357$ s, and the group is $\pi_1 = v_0/(\lambda/\tau) = v_0\sqrt{m/k}/x$. Hence $v_0 = C\,x\sqrt{k/m}$ with $C$ dimensionless. Dimensional analysis fixes the *form* only: it cannot say anything about the dimensionless constant $C$.
2. **The fit.** $N = 6$, $\sum x_i = 0.390$ m, $\sum x_i^2 = 0.0271$ m$^2$, $D = N\sum x_i^2 - (\sum x_i)^2 = 0.0105$ m$^2$. The intercept is $A = 0.0043$ m/s and the slope $B = 40.66$ s$^{-1}$. The residual scatter is $\sigma_y = \sqrt{\sum r_i^2/(N-2)} = 0.0254$ m/s, so $\delta A = \sigma_y\sqrt{\sum x_i^2/D} = 0.0408$ m/s and $\delta B = \sigma_y\sqrt{N/D} = 0.6076$ s$^{-1}$.
3. **Intercept test.** $z_A = A/\delta A = 0.10$: the intercept is consistent with zero, so the launch speed is proportional to the compression, with no pre-load offset.
4. **The constant.** $C = B\sqrt{m/k} = 40.66\times0.023570 = 0.9584$. Propagating $B$, $m$ and $k$ as independent inputs gives $\delta C/C = \sqrt{(\delta B/B)^2 + \tfrac14(\delta m/m)^2 + \tfrac14(\delta k/k)^2} = \sqrt{0.01493^2 + 0.005^2 + 0.010^2} = 0.0187$, i.e. $\delta C = 0.0179$.
5. **Test.** $z = (0.9584-1)/0.0179 = -2.33$: the grey zone ($2 < |z| \le 3$). The lossless value $C = 1$ is not rejected outright, but it is not supported either; the natural physical cause is a loss in the launcher. Only $C^2 = 0.918$ of the stored spring energy — about 8 % — appears as kinetic energy of the ball.

**Final answer.** $C = 0.958 \pm 0.018$ (dimensionless), i.e. $z = -2.33$ against the lossless value 1 $\rightarrow$ grey zone; about 8 % of the stored spring energy is lost in the launcher. The fitted line is $v_0 = (0.00 \pm 0.04)\ \text{m/s} + (40.7 \pm 0.6)\ \text{s}^{-1}\,x$, with the intercept consistent with zero.

**The trap.** Assuming that dimensional analysis gives the model completely and setting $C = 1$: the analysis fixes only the form $v_0 = C\,x\sqrt{k/m}$, and the data must supply $C$. The second trap is the weight of the input uncertainties: because $C \propto \sqrt{m/k}$, the 2 % uncertainty of $k$ and the 1 % of $m$ enter with half weight each, not in full.

</details>

---
