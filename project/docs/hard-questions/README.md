# Hard Questions

The hardest questions in every topic of DTU 10060 Physics (PG), written
as original multi-step problems with complete worked solutions.

*Topics:* 8 &nbsp;&nbsp; *Questions:* 37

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

**(b)** Find the shortest corridor length for which the $12.0\ \mathrm{m/s}$ top speed actually binds, i.e. for which the robot must spend a non-zero time cruising at the top speed.

**(c)** Show that no motion allowed by the specifications can cover $24.0\ \mathrm{m}$ in less time than your answer to (a).

<details><summary>Worked solution</summary>

**Route.** Within each phase the acceleration is constant, so the constant-$a$ equations apply *phase by phase*; velocity and position are continuous at the phase boundaries, the acceleration is not. The shortest-time profile is 'accelerate as hard as possible, then brake as hard as possible', with a cruise phase only if the top speed is reached. So the first job is to check whether the top speed is reachable at all.

**Step 1 - is the top speed reachable in 24.0 m?** Reaching $v_{\max} = 12.0\ \mathrm{m/s}$ at $a = 2.0\ \mathrm{m/s^2}$ takes $t = v_{\max}/a = 6.0\ \mathrm{s}$ and covers $\tfrac12 v_{\max} t = 36.0\ \mathrm{m} > 24.0\ \mathrm{m}$. The limit therefore cannot be reached: the profile is triangular (accelerate, then brake) with no cruise phase.

**Step 2 - the peak speed.** Let $v_p$ be the peak speed and let $b = 4.0\ \mathrm{m/s^2}$ be the braking deceleration. Then $t_1 = v_p/a = v_p/2$ and $t_2 = v_p/b = v_p/4$, and the distance is the area under the $v$-$t$ graph:

$$\Delta x = \tfrac12 v_p t_1 + \tfrac12 v_p t_2 = \frac{v_p^2}{2a} + \frac{v_p^2}{2b} = \frac{v_p^2}{4} + \frac{v_p^2}{8} = \frac{3v_p^2}{8} = 24.0\ \mathrm{m}.$$

Hence $v_p^2 = 64.0\ \mathrm{m^2/s^2}$ and $v_p = 8.00\ \mathrm{m/s}$, which is indeed below the $12.0\ \mathrm{m/s}$ limit.

**Step 3 - the times.** $t_1 = 8.00/2.0 = 4.00\ \mathrm{s}$, $t_2 = 8.00/4.0 = 2.00\ \mathrm{s}$, so $T = 6.00\ \mathrm{s}$.

**Step 4 - (b) when the limit binds.** The limit binds when the triangular peak reaches $12.0\ \mathrm{m/s}$, i.e. when $\tfrac38 v_{\max}^2 = \tfrac38 \times 144 = 54.0\ \mathrm{m}$. For exactly $54.0\ \mathrm{m}$ the cruise phase has zero duration; above that length it is positive.

**Step 5 - (c) the optimality proof.** Let any admissible run last $T$ s. At time $t$ its speed cannot exceed $a t$ (it started from rest and can accelerate at most at $a$) and cannot exceed $b(T-t)$ (it must still be able to stop at $b$). So $v(t) \le \min\{at,\, b(T-t)\}$ and therefore

$$\Delta x \le \int_0^T \min\{at,\, b(T-t)\}\,dt = \frac{a t_*^2}{2} + \frac{b\,(T-t_*)^2}{2}, \qquad t_* = \frac{bT}{a+b} = \frac{2T}{3},$$

which for $a = 2.0$ and $b = 4.0\ \mathrm{m/s^2}$ gives $\Delta x \le 2T^2/3$. Covering $24.0\ \mathrm{m}$ therefore needs $2T^2/3 \ge 24.0\ \mathrm{m}$, i.e.

$$T \ge \sqrt{\frac{3 \times 24.0}{2}} = 6.00\ \mathrm{s}.$$

The profile of steps 2-3 has $v(t) = \min\{2t,\, 4(6.0-t)\}$ exactly, so it attains the bound: $6.00\ \mathrm{s}$ is the minimum.

*Checks.* The area under the $v$-$t$ graph is $\tfrac12 \times 8.00 \times 4.00 + \tfrac12 \times 8.00 \times 2.00 = 16.0 + 8.0 = 24.0\ \mathrm{m}$ ✓, and the phase ratio $t_1/t_2 = b/a = 2.00$ is reproduced by $4.00/2.00$ ✓. Units: $[v_p] = \sqrt{\mathrm{m^2/s^2}} = \mathrm{m/s}$ ✓.

**Final answer.** (a) $T_{\min} = 6.00\ \mathrm{s}$: 4.00 s accelerating to a peak of $8.00\ \mathrm{m/s}$, then 2.00 s braking, with no cruise phase; (b) $54.0\ \mathrm{m}$; (c) every admissible motion satisfies $T \ge 6.00\ \mathrm{s}$.

**The trap.** Applying the course's trapezoidal result $L = v_{\max}T - \tfrac34 v_{\max}^2/a$ with $v_{\max} = 12.0\ \mathrm{m/s}$ gives $T = 6.50\ \mathrm{s}$. That expression assumes a non-zero cruise phase, which needs $54.0\ \mathrm{m}$ of track; in $24.0\ \mathrm{m}$ the robot never reaches $12.0\ \mathrm{m/s}$ (reaching it alone would need $36.0\ \mathrm{m}$), so the cruise term must be dropped.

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

**Exam link.** May 2017 Q3 - a planet's radius from a free-fall timing over a known drop height

A uniform spherical body of radius $R = 6.37 \times 10^{6}\ \mathrm{m}$ has a surface gravitational acceleration $g = 9.81\ \mathrm{m/s^2}$. Inside it, the gravitational acceleration points towards the centre and has magnitude $(g/R)\,x$, where $x$ is the distance from the centre. A stone is released from rest at the surface and falls down an evacuated tunnel that runs along a diameter.

**(a)** Find the speed of the stone when it reaches the centre.

**(b)** Find the time it takes to reach the centre.

**(c)** Follow the stone through to the far surface: what is its speed there, and how long does the whole trip from one surface to the other take?

**(d)** A student treats $g$ as constant over the whole diameter. What speed and what time does that give for the trip to the centre, and by what factors do they differ from (a) and (b)?

<details><summary>Worked solution</summary>

**Route.** The acceleration is a function of position, so *none* of the constant-$a$ equations is valid over the trip. Use the chain rule (the step the course exercise set supplies in `Exercises_and_Solutions_Problems_in_chapter_3_Physics_pdf.txt`, Problem 12):

$$a = \frac{dv}{dt} = \frac{dv}{dx}\frac{dx}{dt} = v\frac{dv}{dx} \quad\Longrightarrow\quad a\,dx = v\,dv,$$

with $x$ measured from the centre along the tunnel. The stone moves in the $-x$ direction, so $v < 0$ and $a = -\frac{g}{R}x$.

**Step 1 - (a) the speed at the centre.** Integrate from the surface ($x = R$, $v = 0$) to the centre ($x = 0$, $v = v_c$):

$$\int_R^0 -\frac{g}{R}x\,dx = \int_0^{v_c} v\,dv \quad\Longrightarrow\quad -\frac{g}{R}\left[\frac{x^2}{2}\right]_R^0 = \frac{v_c^2}{2} \quad\Longrightarrow\quad \frac{gR}{2} = \frac{v_c^2}{2}.$$

So $v_c = \sqrt{gR} = \sqrt{9.81 \times 6.37 \times 10^6} = 7.905 \times 10^3\ \mathrm{m/s} = 7.91\ \mathrm{km/s}$.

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

**Exam link.** Summer 2024 Q4 — the kinematic criterion for a car to turn (the acceleration must have a component perpendicular to the velocity)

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

**(d)** For which value of the hanging mass $m$ would the system be exactly on the threshold of slipping?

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

**(d)** At the threshold the system is in static equilibrium with the friction at its maximum and directed down the slope:

$$mg = Mg\sin\theta + \mu_s Mg\cos\theta \;\Longrightarrow\; m = M(\sin\theta + \mu_s\cos\theta) = 4.0(0.5 + 0.35\times 0.86603) = 3.212\,\mathrm{kg}.$$

Check: $m_c g = 31.51\,\mathrm{N}$, so the friction needed is $31.51 - 19.62 = 11.89\,\mathrm{N} = \mu_s Mg\cos\theta$ exactly.

**Final answer.** (a) A static state would need $T = 34.34\,\mathrm{N}$ and $f_s = 14.72\,\mathrm{N}$ down the slope, but only $\mu_s n = 11.89\,\mathrm{N}$ is available, so the system moves. (b) $m$ descends and $M$ is dragged up the slope. (c) $a = 0.829\,\mathrm{m/s^2}$ and $T = 31.4\,\mathrm{N}$. (d) $m = 3.21\,\mathrm{kg}$.

**The trap.** Reading the picture and assuming that the block on the incline slides *down* the slope, so that the kinetic friction acts up the slope. Friction follows the *relative* sliding, and here the hanging mass is heavy enough to drag the incline block upwards. A second trap is to skip the static-friction check and then use the maximum static friction $f = \mu_s n$ during the motion instead of $f_k = \mu_k n$: the acceleration then comes out as $0.376\,\mathrm{m/s^2}$ and the tension as $33.0\,\mathrm{N}$ instead of $31.4\,\mathrm{N}$.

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

**(d) Numerical frequency.** The eigenvalues have argument $\arctan(\omega_0\Delta t)$, so the scheme advances the phase by $\arctan(\omega_0\Delta t)$ per step instead of $\omega_0\Delta t$. The numerical angular frequency is therefore

$$\omega_{\mathrm{num}} = \frac{\arctan(\omega_0\Delta t)}{\Delta t} = \frac{\arctan(0.1)}{0.01} = 3.161224\ \mathrm{rad/s},$$

i.e. 0.033 % below $\omega_0 = 3.162278\ \mathrm{rad/s}$ (numerical period 1.987580 s against the exact 1.986918 s; the period measured from the descending zero crossings of the Euler orbit is 1.987580 s). Because the turning points of the discrete orbit do not fall exactly on the sample instants, the sampled $\max|x| = 0.164334\ \mathrm{m}$ falls 0.30 % short of the envelope $0.164831\ \mathrm{m}$.

**Final answer.** $E(10.00\ \mathrm{s})/E(0) = 2.7169$ (energy more than doubles); sampled $\max|x| = 0.16433\ \mathrm{m}$ (envelope $0.16483\ \mathrm{m}$); largest step for a 1 % amplitude growth: $\Delta t \le 1.99\times10^{-4}\ \mathrm{s}$; numerical frequency $\omega_{\mathrm{num}} = 3.16122\ \mathrm{rad/s}$ instead of $3.16228\ \mathrm{rad/s}$.

**The trap.** Halving $\Delta t$ does not make explicit Euler correct — it only halves the error: the growth is *secular*, so at $\Delta t = 0.01\ \mathrm{s}$ the energy has nonetheless more than doubled after 10 s and every smaller fixed step keeps the same qualitative runaway. The related error is to read '$\Delta E \ge 0$' as 'Euler is conservative'; it is the opposite (Euler–Cromer gives $E(10)/E(0) = 0.99363$, $\max|x| = 0.100012\ \mathrm{m}$), and the fix is the scheme, not the step size.

</details>

### 2. Throwing a ball far enough against quadratic air drag

`equations-of-motion/HQ-2` &middot; difficulty: hard

Concepts: quadratic air resistance and terminal velocity; coupled first-order system for planar motion; event detection for touchdown; root-finding on the launch speed; convergence and tolerance checks

**Exam link.** December 2024 training set Q8 — air-drag force on a skier sliding at constant speed (265 N): the same drag law in its force-balance limit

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

**(d) Two checks.** (i) The same launch speed in a vacuum would carry the ball $29.44\ \mathrm{m}$ — more than the 25.00 m actually achieved. This is the right sign and a sensible size: drag can only shorten the range, and it costs 4.44 m (15 %) here. (ii) The largest speed along the trajectory is $16.7379\ \mathrm{m/s}$, reached at launch; it stays well below the terminal speed $v_\infty = 32.26\ \mathrm{m/s}$, so the ball never approaches terminal velocity — this is a genuine projectile flight modified by drag, not a body falling at its terminal speed. The Reynolds number, $\mathrm{Re} = \rho v d/\mu = 1.20\times16.74\times0.0400/1.81\times10^{-5} = 4.44\times10^{4}$, is comfortably in the quadratic regime.

*(Trap note: writing the vertical equation as $\dot v_y = -g - \beta v\,v_x$ — using the horizontal speed in the vertical drag term — is the classic slip here. With that mistake the same launch lands at 22.69 m and one would have to launch at 17.94 m/s, 7.2 % too fast.)*

**Final answer.** $v_0 = 16.738\ \mathrm{m/s}$ at $35.0^\circ$ (flight time $2.0778\ \mathrm{s}$), with $\beta = 9.4248\times10^{-3}\ \mathrm{m^{-1}}$ and $v_\infty = 32.26\ \mathrm{m/s}$; drag demands $9.37\ \%$ more launch speed than the vacuum value $15.305\ \mathrm{m/s}$.

**The trap.** Writing the vertical drag term with the *horizontal* speed, $\dot v_y = -g-\beta v v_x$, instead of the vertical one: the drag force is $-\tfrac{1}{2}\rho Ac\,v\,\vec v$, so both components get the same factor $\beta v$ built from the total speed, and the wrong version underestimates the drag (it lands at 22.69 m instead of 25.00 m). A second trap is forgetting that the ball must land on the ground at $y=0$, not at the launch height $y_0 = 2.00\ \mathrm{m}$ — the latter gives a smaller $v_0$ and a shorter flight.

</details>

### 3. Driven damped oscillator: where is the resonance, and by how much does the response lag?

`equations-of-motion/HQ-3` &middot; difficulty: hard

Concepts: damped and driven oscillator; steady-state response and transfer function; phase lag and the atan2 branch; displacement resonance vs the 90-degree phase frequency; transient versus steady state in a numerical integration

**Exam link.** Course quiz 9 (Exams/all quizzes.pdf, 'Equations of motion') — numerical simulation of a dynamical system rather than a closed-form solution

A mass $m = 0.400\ \mathrm{kg}$ is mounted on a spring of stiffness $k = 16.0\ \mathrm{N/m}$ with a viscous damper $b = 0.80\ \mathrm{kg/s}$, and is driven by a horizontal force $F(t) = F_0\cos(\omega t)$ with $F_0 = 0.80\ \mathrm{N}$. The spring and the damper are the only forces besides the drive (there is no gravity along the line of motion).

**(a)** Write the equation of motion and its first-order form. Identify the undamped natural frequency $\omega_0$, the damping rate $\gamma$, the damped frequency $\omega_d$ and the time constant of the transient.

**(b)** Show that once the transient has died away the motion is $x(t) = \hat A(\omega)\cos(\omega t - \delta)$, and derive $\hat A(\omega)$ and the phase lag $\delta$. Evaluate $\hat A$ and $\delta$ for $\omega = 4.00\ \mathrm{rad/s}$.

**(c)** Find the drive frequency at which the steady-state **displacement** amplitude is largest, and the largest amplitude itself. Then find the frequency at which the phase lag is exactly $\pi/2$, and compare the two frequencies.

**(d)** Check (b) and (c) numerically. Integrate the first-order system with a stated tolerance, run long enough for the transient to be negligible, and (i) measure the steady-state amplitude and phase lag at $\omega = 4.00\ \mathrm{rad/s}$; (ii) sweep the drive frequency and locate the peak of the amplitude. State what limits the accuracy of the located peak and how you improved it.

<details><summary>Worked solution</summary>

**(a) Equation of motion.** Newton's second law gives $m\ddot x = F_0\cos(\omega t) - b\dot x - kx$, i.e.

$$\ddot x = \frac{F_0\cos(\omega t) - b\dot x - kx}{m},$$

with the first-order form $\dot x = v$, $\dot v = (F_0\cos(\omega t) - bv - kx)/m$ and initial data $x(0) = 0$, $\dot x(0) = 0$.

$$\omega_0 = \sqrt{k/m} = \sqrt{40} = 6.324555\ \mathrm{rad/s},\qquad \gamma = \frac{b}{2m} = 1.000\ \mathrm{s^{-1}},$$

$$\omega_d = \sqrt{\omega_0^2-\gamma^2} = \sqrt{39} = 6.244998\ \mathrm{rad/s}.$$

The homogeneous solution carries the factor $e^{-\gamma t}$, so the transient time constant is $1/\gamma = 1.00\ \mathrm{s}$; after about $5/\gamma = 5\ \mathrm{s}$ it is down to 0.7 % of its initial size.

**(b) Steady state.** Put $x = \hat A\cos(\omega t-\delta)$ into $m\ddot x + b\dot x + kx = F_0\cos\omega t$. With $\omega_0^2 = k/m$ and $\gamma = b/(2m)$ the equation reads $\ddot x + 2\gamma\dot x + \omega_0^2 x = (F_0/m)\cos\omega t$, and matching the coefficients of $\cos(\omega t-\delta)$ and $\sin(\omega t-\delta)$ gives

$$\hat A\cos\delta = \frac{F_0/m}{\omega_0^2-\omega^2},\qquad \hat A\sin\delta = \frac{F_0/m}{2\gamma\omega} = \frac{F_0/m}{(b/m)\omega},$$

so

$$\hat A(\omega) = \frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2 + (b\omega/m)^2}},\qquad \delta(\omega) = \operatorname{atan2}\!\left(\frac{b\omega}{m},\,\omega_0^2-\omega^2\right).$$

The use of $\operatorname{atan2}$ matters: $\delta$ passes smoothly through $\pi/2$ as $\omega$ passes $\omega_0$, which a plain $\arctan(b\omega/(m(\omega_0^2-\omega^2)))$ would get wrong. At $\omega = 4.00\ \mathrm{rad/s}$: $\omega_0^2-\omega^2 = 40-16 = 24\ \mathrm{s^{-2}}$, $b\omega/m = 0.80\times4.00/0.400 = 8.00\ \mathrm{s^{-2}}$, $F_0/m = 2.00\ \mathrm{m/s^2}$, hence

$$\hat A = \frac{2.00}{\sqrt{24^2+8^2}} = \frac{2.00}{\sqrt{640}} = 0.0790569\ \mathrm{m},\qquad \delta = \arctan(8/24) = 0.321751\ \mathrm{rad} = 18.435^\circ .$$

**(c) Resonance and the 90° lag.** Maximising $\hat A$ means minimising $D(\omega) = (\omega_0^2-\omega^2)^2 + (b\omega/m)^2$: $D'(\omega) = -4\omega(\omega_0^2-\omega^2) + 2b^2\omega/m^2 = 0$ gives, for $\omega \neq 0$,

$$\omega_{\mathrm{res}} = \sqrt{\omega_0^2 - \frac{b^2}{2m^2}} = \sqrt{40 - \frac{0.64}{0.32}} = \sqrt{38} = 6.164414\ \mathrm{rad/s},$$

which exists because $b^2 = 0.64 < 2m^2\omega_0^2 = 12.8$. Then $\hat A_{\max} = 2.00/\sqrt{(40-38)^2 + (0.80\times6.164414/0.400)^2} = 2.00/\sqrt{4+152} = 0.160128\ \mathrm{m}$. The phase lag is exactly $\pi/2$ when $\omega_0^2-\omega^2 = 0$, i.e. at $\omega = \omega_0 = 6.324555\ \mathrm{rad/s}$, *not* at the resonance. The two frequencies differ by 2.53 %, and at the resonance the lag is only $\operatorname{atan2}(12.3288,\,2) = 1.409976\ \mathrm{rad} = 80.786^\circ$.

**(d) Numerical check.** I integrated the first-order system with `solve_ivp` (RK45), $\texttt{atol} = \texttt{rtol} = 10^{-10}$, to $t = 60\ \mathrm{s}$ and fitted the samples on $t\in[30,60]\ \mathrm{s}$ (30 time constants, so the transient is down to $e^{-30}\approx9\times10^{-14}$) to $x(t) = A\cos\omega t + B\sin\omega t$.

(i) At $\omega = 4.00\ \mathrm{rad/s}$ the fit gives an amplitude of $0.07905694\ \mathrm{m}$ and a lag of $0.321751\ \mathrm{rad}$ — both agreeing with the analytic values of (b) to 8 digits.

(ii) Sweeping the drive frequency over $\omega\in[4,8]\ \mathrm{rad/s}$ on a grid of $\Delta\omega = 0.05\ \mathrm{rad/s}$ puts the sampled peak at $\omega = 6.15\ \mathrm{rad/s}$ with $\hat A = 0.160112\ \mathrm{m}$. The *amplitude* is already good to 0.01 % of the true maximum, but the *position* of the peak is only good to half a grid spacing (0.025 rad/s), because the resonance curve is flat near its top: it varies by only about $10^{-4}$ in relative terms over $\pm0.015\ \mathrm{rad/s}$ (from 0.160128 m at the peak down to 0.160111 m at the edges of that interval). Refining the grid to $\Delta\omega = 0.01\ \mathrm{rad/s}$ moves the peak to 6.16, and a local scan with $\Delta\omega = 0.005$ around the analytic value reproduces $\omega_{\mathrm{res}} = 6.1644\ \mathrm{rad/s}$ and $\hat A_{\max} = 0.160128\ \mathrm{m}$ — the limit is the grid resolution of the sweep, not the accuracy of the integrator. (The slow beat between the transient at $\omega_d$ and the steady state at $\omega$, of period $1/|\omega-\omega_d| = 0.445\ \mathrm{s}$ at $\omega = 4$, is why the amplitude must be measured from a late window rather than from the first cycles.)

**Final answer.** $\hat A(4.00\ \mathrm{rad/s}) = 0.079057\ \mathrm{m}$ with lag $\delta = 0.32175\ \mathrm{rad} = 18.43^\circ$; displacement resonance at $\omega_{\mathrm{res}} = 6.1644\ \mathrm{rad/s}$ (2.53 % below $\omega_0 = 6.3246\ \mathrm{rad/s}$) with $\hat A_{\max} = 0.16013\ \mathrm{m}$; the phase lag reaches $90^\circ$ only at $\omega = \omega_0 = 6.3246\ \mathrm{rad/s}$.

**The trap.** Putting the resonance at $\omega_0$: the displacement resonance of a damped oscillator sits at $\sqrt{\omega_0^2-b^2/(2m^2)} = 6.1644\ \mathrm{rad/s}$, while $\omega_0 = 6.3246\ \mathrm{rad/s}$ is the frequency of the $90^\circ$ phase lag (at the resonance the lag is only 80.79°) — the two are different numbers and the damping shifts the amplitude peak, not the lag. A second trap is measuring the amplitude in the first few cycles, where the transient at $\omega_d$ beats against the steady state and the envelope of the early motion is not the steady-state amplitude.

</details>

### 4. The apex of a thrown ball in linear drag: an exact integral

`equations-of-motion/HQ-4` &middot; difficulty: hard

Concepts: linear (Stokes) drag and terminal velocity; separation of variables for a linear ODE; closed-form apex time and height; asymmetry of the rising and falling legs; physical bounds used to audit a numerical answer

**Exam link.** December 2024 training set Q13 — work done against a drag force over a 1 km fall (answer 4.2 K): the same drag-does-negative-work idea with a velocity-dependent drag law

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

$$t_{\mathrm{return}} = 1.8269468\ \mathrm{s},$$

so the descent takes $1.8269468-0.7528029 = 1.0741439\ \mathrm{s}$ while the ascent took only $0.7528029\ \mathrm{s}$. The two halves are not symmetric because the drag is asymmetric in time: on the way up the body is moving at up to 12.0 m/s, far above the 8.175 m/s terminal speed, so the drag is strong and the upward velocity is killed quickly; on the way down the body never exceeds the terminal speed, so the drag is weak and the fall back is slower than the rise.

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

**(c) Period at $R_0 = 2.0$.** I integrated $\ddot R = 2R^{-13} - R^{-7}$ from $(R,\dot R) = (2.0, 0)$ with `solve_ivp` (DOP853), $\texttt{atol} = \texttt{rtol}$ as in the table and a step cap $\texttt{max\_step}$. The period is measured from the *inner* turning points: a non-terminal event on $\dot R = 0$ with $\texttt{direction} = +1$ (the crossings from inward to outward motion, which are spaced by exactly one period) fires at $T/2,\,3T/2,\,\ldots$, and the period is the mean spacing of those event times over $T\in[0,4000]$ (162 turning points, i.e. about 160 cycles). The inner turning points are used deliberately: the event function $\dot R = 0$ is also satisfied at $t=0$, where the atom is released from rest, so a *terminal* event with $\texttt{direction} = -1$ stops the integration immediately and reports a zero period. The convergence table reads

| tol | max_step 1.0 | 0.5 | 0.1 |
|---|---|---|---|
| $10^{-10}$ | 24.6131983 | 24.6132085 | 24.6132053 |
| $10^{-12}$ | 24.6132058 | 24.6132058 | 24.6132059 |
| $10^{-13}$ | 24.6132059 | 24.6132059 | 24.6132059 |

so $T = 24.6132$ in dimensionless units, i.e. $24.6132/4.07184 = 6.04$ times the small-oscillation period. As a conservation check, $E = \tfrac{1}{2}\dot R^2 + U(R)$ is constant to $1.4\times10^{-13}$ over 200 time units.

**(d) Why so long, and where the period doubles.** The energy of the released atom is $U(2.0) = \frac{1}{6\cdot2^{12}} - \frac{1}{6\cdot2^{6}} = -2.56348\times10^{-3}$, only 6.2 % of the well depth $|U_{\min}| = 1/24$. Solving $U(R) = U(2.0)$ gives the turning points $R_{\max} = 2.0$ and $R_{\min} = (64/63)^{1/6} = 1.0026282$, so the atom swings the full length of the well, from the nearly flat tail right down to $R\approx1$ and back: 80 % of the half period (9.89 s out of 12.31 s) is spent between $R=2.0$ and $R=1.5$, where the potential changes slowly, and only the final steep plunge is fast. A Hookean spring is amplitude-independent, but this anharmonic potential is not — and as $R_0\to\infty$ the period grows without bound.

Finally, root-finding the measured period on $R_0$ (bisection on $T(R_0) - 2T_{\mathrm{LJ}} = T(R_0) - 8.1436838$, with $T(1.13) = 4.075834$ and $T(1.5) = 8.417613$ bracketing the root) gives

$$R_0 = 1.485795\quad\bigl(U(R_0) = -0.0140516\bigr).$$

**(Trap note: the equilibrium distance of the 12–6 potential is $2^{1/6} = 1.122462$, not 1.1244; the course's own solutions notebook prints 1.1244, which is 0.17 % high.)**

**Final answer.** $R_{\mathrm{eq}} = 2^{1/6} = 1.122462$ with $U_{\min} = -1/24 = -0.0416667$; $\omega_{\mathrm{LJ}} = 1.54308$, $T_{\mathrm{LJ}} = 4.07184$; released from $R_0 = 2.0$ the dimensionless period is $24.6132$ (6.04 times $T_{\mathrm{LJ}}$), and the period doubles at $R_0 = 1.4858$.

**The trap.** Two wrong paths: quoting the equilibrium separation as $1.1244$ — the analytic minimum of the 12–6 potential is $2^{1/6} = 1.122462$, and 1.1244 (the value printed in the course's own solutions notebook) is 0.17 % high — and assuming the period is amplitude-independent as it is for a Hookean spring. At $R_0 = 2.0$ the period is 6.04 times the small-oscillation value, because the atom spends most of its time in the flat tail of the well; a third trap is confusing the time-unit conversion $1/k_t = \sqrt{24} = 4.899$ with the dimensionless frequency $\omega_{\mathrm{LJ}} = 1.54308$.

</details>

---

## Work, Energy and Power

`work-and-energy` &mdash; 5 questions

### 1. A spring-loaded block on a rough incline: how far up does it travel?

`work-and-energy/HQ-1` &middot; difficulty: hard

Concepts: spring work and elastic energy; static versus kinetic friction; work-energy theorem with gravity and friction; quadratic energy balance and its two roots; validity conditions

**Exam link.** May 2019 Q10 — spring energy converted into kinetic energy (here the same physics is done with an energy budget instead of solving the ODE)

A light spring is anchored at the foot of a rough incline and is attached to a block of mass $m = 2.00\ \mathrm{kg}$. The spring constant is $k = 400\ \mathrm{N/m}$. The block is held at the anchor point with the spring compressed by $x_0 = 0.150\ \mathrm{m}$ (measured from the spring's unstretched length) and is then released from rest. The incline makes an angle $\theta = 30.0^\circ$ with the horizontal. The coefficients of friction are $\mu_s = 0.300$ (static) and $\mu_k = 0.200$ (kinetic). Take $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Does the block break loose? Justify your answer with numbers and state the condition that has to be checked.

**(b)** How far up the incline does the block travel before it stops for the first time? Give the distance measured along the incline and state the spring's extension at that moment.

**(c)** The block slides back down. Find its speed at the instant it passes the spring's unstretched length on the way down.

**(d)** Check your model: show that the block really does pass the unstretched length on the way up (otherwise it would stop while the spring is still compressed and (b) would have a different answer), and show that the friction force is the same on the way down as on the way up and that the block does not stop before it reaches the unstretched length.

<details><summary>Worked solution</summary>

**Route.** Two phases: first the spring pushes the block up the incline to a turning point, then the block slides back down. Because the incline is straight and every force is constant, one energy equation per phase is enough — no kinematics needed. The subtlety is that the distance the block travels is *not* the spring's final extension.

**Step 1 — (a) does it break loose?** At release the spring pushes along the incline with $F_s = kx_0 = 400(0.150) = 60.0\ \mathrm{N}$, the downslope weight component is $mg\sin\theta = (2.00)(9.81)(0.500) = 9.81\ \mathrm{N}$, and the normal force is $N = mg\cos\theta = (2.00)(9.81)(0.8660) = 16.99\ \mathrm{N}$, so the largest static friction available is $\mu_s N = 0.300(16.99) = 5.10\ \mathrm{N}$. The net up-slope driving force is $60.0 - 9.81 - 5.10 = +45.1\ \mathrm{N} > 0$: **the block breaks loose** and from then on $\mu_k$ applies. The condition to check is $kx_0 > mg\sin\theta + \mu_s mg\cos\theta$; had the spring been weaker the block would have stayed where it was.

**Step 2 — (b) the turning point.** Let $S$ be the distance travelled up the incline from the release point and $X = S - x_0$ the spring's extension at the turning point (positive = stretched). The spring's work is $\tfrac12 k(x_0^2 - X^2)$, gravity's is $-mg\sin\theta\,S$ and friction's is $-\mu_k mg\cos\theta\,S$; the kinetic energy is zero at both ends, so

$$\tfrac12 k\left(x_0^2 - (S-x_0)^2\right) = \left(mg\sin\theta + \mu_k mg\cos\theta\right)S .$$

The bracket on the right is $B = 9.81 + 3.398 = 13.208\ \mathrm{N}$, so $\tfrac12 k(2x_0 S - S^2) = BS$, i.e. $S(kx_0 - B) - \tfrac12 k S^2 = 0$, i.e. $S\left[(kx_0 - B) - \tfrac12 k S\right] = 0$. The two algebraic roots are $S = 0$ (the release point itself: the block has not moved) and $S = 2x_0 - 2B/k = 0.300 - 0.06604 = 0.23396\ \mathrm{m}$. Only the second is physical. So the block travels $S = 0.234\ \mathrm{m}$ up the incline and the spring ends stretched by $X = 0.23396 - 0.150 = 0.08396\ \mathrm{m}$.

**Step 3 — (c) the way back.** On the way down the stretched spring pulls the block down the incline, gravity also helps, and friction still opposes the motion (it acts up the incline). From the turning point to $x = 0$:

$$\tfrac12 mv^2 = \tfrac12 kX^2 + mg\sin\theta\,X - \mu_k mg\cos\theta\,X = 1.4098 + 0.8236 - 0.2853 = 1.9481\ \mathrm{J},$$

so $v = \sqrt{2(1.9481)/2.00} = 1.396\ \mathrm{m/s}$.

**Step 4 — (d) checks.** (i) $S = 0.234\ \mathrm{m} > x_0 = 0.150\ \mathrm{m}$, so the block does pass the unstretched length; equivalently the spring's stored energy at release, $\tfrac12 kx_0^2 = 4.50\ \mathrm{J}$, exceeds the $Bx_0 = 1.98\ \mathrm{J}$ needed to push the block the first $x_0 = 0.150\ \mathrm{m}$. (ii) The spring and the weight both act along the incline, so $N = mg\cos\theta = 16.99\ \mathrm{N}$ on the way down as well and $f = \mu_k N = 3.40\ \mathrm{N}$; the downslope drive $mg\sin\theta = 9.81\ \mathrm{N} > f$, so the block cannot stop before it reaches $x = 0$.

**Final answer.** $S = 0.234\ \mathrm{m}$ up the incline (spring stretched $0.0840\ \mathrm{m}$ at the turning point); on the way back the block passes the unstretched length with $v = 1.40\ \mathrm{m/s}$.

**The trap.** Writing the gravity and friction work over the spring's final extension $X$ instead of over the distance actually travelled $S = X + x_0$ gives $X = 0.121\ \mathrm{m}$ and $S = 0.271\ \mathrm{m}$ instead of $0.0840\ \mathrm{m}$ and $0.234\ \mathrm{m}$: the block travels further than the spring's final extension because it started with the spring compressed. The second trap is taking $N = mg$ on the incline, which overstates the friction by a factor $1/\cos\theta$.

</details>

### 2. A block dropped on a moving conveyor belt: friction does not always do negative work

`work-and-energy/HQ-2` &middot; difficulty: hard

Concepts: work of kinetic friction; laboratory frame versus the frame of the sliding surface; Newton's third law and the work of a force pair; average power; energy balance for a driven belt

**Exam link.** May 2020 Q13 — an inclined conveyor belt (asked there as a force problem; the same set-up is asked here as a work-and-energy question)

A horizontal conveyor belt runs at a constant speed $v_b = 2.50\ \mathrm{m/s}$ to the right. A block of mass $m = 3.00\ \mathrm{kg}$ is dropped onto the belt at $t = 0$ with zero horizontal velocity (the belt is long enough that the block never reaches its end). The coefficient of kinetic friction between the block and the belt is $\mu_k = 0.300$. Take $g = 9.81\ \mathrm{m/s^2}$.

**(a)** How long does the block slide relative to the belt, and what distance does it cover (i) relative to the belt surface and (ii) relative to the ground?

**(b)** While the block slides, find the work done by the friction force (i) on the block and (ii) on the belt. Are the two works equal and opposite? Why not?

**(c)** Find the average power that the friction force delivers to the block during the sliding phase, and the average power it delivers to the belt.

**(d)** The belt is driven by a motor that keeps it at constant speed. How much extra work must the motor do during the sliding phase compared with a belt running empty, and how much of the block's kinetic energy ends up as heat?

<details><summary>Worked solution</summary>

**Route.** The block slides on the belt until it reaches the belt's speed. Everything can be done with the work–energy theorem, but the displacements must be taken in the right frame: the work of a force is computed with the displacement of the *point of application*, so the same friction force does different amounts of work on the block and on the belt.

**Step 1 — (a) the sliding phase.** While the block slides, $N = mg = 29.43\ \mathrm{N}$ and $f = \mu_k N = 8.829\ \mathrm{N}$, so the block accelerates at $a = f/m = \mu_k g = 2.943\ \mathrm{m/s^2}$ to the right. It stops sliding relative to the belt when its speed equals $v_b$:

$$t = \frac{v_b}{a} = \frac{2.50}{2.943} = 0.8495\ \mathrm{s}.$$

In that time the belt surface travels $v_b t = 2.1237\ \mathrm{m}$ and the block travels $\tfrac12 a t^2 = 1.0618\ \mathrm{m}$ (ground frame). The relative sliding distance is the difference, $s_{rel} = 2.1237 - 1.0618 = 1.0618\ \mathrm{m}$.

**Step 2 — (b) the two works.** On the block, the friction force points forward (the belt drags it forward) and the block's displacement is forward, so $W_{block} = +f(1.0618) = +9.375\ \mathrm{J}$. On the belt, the friction force points backwards while the belt's surface moves forwards, so $W_{belt} = -f(2.1237) = -18.750\ \mathrm{J}$. The two works are **not** equal and opposite: they would be only if the two contact points moved the same distance, and here they do not. Their sum is $-9.375\ \mathrm{J} = -\mu_k N s_{rel}$, the energy converted into heat — the frame-independent statement. This is the sense in which kinetic friction always does negative work: it does negative work *in the frame in which the surface it slides on is at rest*.

**Step 3 — (c) the powers.** $P_{avg} = W/\Delta t$: to the block, $9.375/0.8495 = +11.04\ \mathrm{W}$ (equivalently $f\bar v = f v_b/2$); to the belt, $-18.750/0.8495 = -22.07\ \mathrm{W}$ (equivalently $-f v_b$).

**Step 4 — (d) the motor and the heat.** The belt's speed is constant, so its kinetic energy does not change and the motor's work must cancel the work the block does on the belt: $W_{motor} = +18.750\ \mathrm{J}$ more than for an empty belt. The block's kinetic energy grows by $\tfrac12 m v_b^2 = 9.375\ \mathrm{J}$, and $18.750 - 9.375 = 9.375\ \mathrm{J}$ is dissipated as heat. Check: $\mu_k N s_{rel} = 8.829 \times 1.0618 = 9.375\ \mathrm{J}$ ✓.

**Final answer.** $t_{slip} = 0.849\ \mathrm{s}$, $s_{rel} = 1.062\ \mathrm{m}$; $W_{block} = +9.38\ \mathrm{J}$, $W_{belt} = -18.75\ \mathrm{J}$; $P_{block} = +11.0\ \mathrm{W}$, $P_{belt} = -22.1\ \mathrm{W}$; the motor does $18.75\ \mathrm{J}$ of extra work and $9.38\ \mathrm{J}$ ends up as heat.

**The trap.** Writing the work of friction on the block as $-\mu_k N s$ with a minus sign, because 'friction always does negative work'. That is the work in the frame where the surface is at rest. In the ground frame the belt drags the block forwards, so friction does **positive** work on the block ($+9.375\ \mathrm{J}$) and the block does negative work on the belt ($-18.750\ \mathrm{J}$); only their sum ($-9.375\ \mathrm{J}$) is the negative quantity that appears in the energy balance.

</details>

### 3. The sled that cannot get back to where it started

`work-and-energy/HQ-3` &middot; difficulty: hard

Concepts: path independence of the work of gravity; path dependence of the work of friction; energy budget over a multi-stage route; thermal energy as the missing term; normal force on a slope

**Exam link.** Training set 2025 Q6 — the thermal energy generated by a ski jumper (an energy budget with a dissipation channel)

A block of mass $m = 3.00\ \mathrm{kg}$ is released from rest at the top of a rough slope and slides down onto a horizontal rough shelf, then up a second rough slope, where it comes to rest. All the surfaces have the same coefficient of kinetic friction $\mu_k = 0.250$. The first slope makes an angle $\alpha = 40.0^\circ$ with the horizontal and the vertical drop from the release point to the shelf is $h = 6.00\ \mathrm{m}$. The shelf is $L = 10.0\ \mathrm{m}$ long, and the second slope makes an angle $\beta = 25.0^\circ$ with the horizontal. Take $g = 9.81\ \mathrm{m/s^2}$.

**(a)** Find the block's speed at the foot of the first slope and its speed at the foot of the second slope.

**(b)** Find the height $h'$ above the shelf at which the block stops on the second slope.

**(c)** The block clearly cannot return to its starting height. Show how far short it falls and how much energy has been converted into heat, and explain why gravity's work over the whole journey does not make the block 'come back'.

**(d)** How would your answer to (b) change if the shelf were frictionless?

<details><summary>Worked solution</summary>

**Route.** One energy equation for the whole journey is enough, because the work of gravity depends only on the height change, while the work of friction depends on the *path*. Friction on a slope is $-\mu_k N s$ with $N = mg\cos\theta$ — not $mg$ — and $s$ is the *slope length*, not the vertical drop.

**Step 1 — (a) the speeds.** On the first slope the path length is $s_1 = h/\sin\alpha = 9.334\ \mathrm{m}$ and $N = mg\cos\alpha$, so $W_{fric,1} = -0.250(3.00)(9.81)(0.7660)(9.334) = -52.61\ \mathrm{J}$, while gravity does $+mgh = +176.58\ \mathrm{J}$. The block reaches the shelf with $K = 123.97\ \mathrm{J}$, so $v_1 = 9.09\ \mathrm{m/s}$. On the shelf $W_{fric} = -0.250(3.00)(9.81)(10.0) = -73.58\ \mathrm{J}$, so $K = 50.40\ \mathrm{J}$ and $v_2 = 5.80\ \mathrm{m/s}$.

**Step 2 — (b) the stopping height.** Over the whole journey the kinetic energy is zero at the start and at the end, so

$$mg(h - h') - \mu_k mg\cos\alpha\,\frac{h}{\sin\alpha} - \mu_k mg L - \mu_k mg\cos\beta\,\frac{h'}{\sin\beta} = 0,$$

i.e. $h(1 - \mu_k\cot\alpha) - \mu_k L = h'(1 + \mu_k\cot\beta)$. With $\cot\alpha = 1.1918$ and $\cot\beta = 2.1445$: $h' = (6.00 - 1.7876 - 2.50)/1.5361 = 1.115\ \mathrm{m}$.

**Step 3 — (c) the shortfall and the heat.** The block stops $h - h' = 4.885\ \mathrm{m}$ below its release height. The energy converted into heat is $E_{th} = mgh - mgh' = 143.77\ \mathrm{J}$, and the three friction losses add up to it: $52.61 + 73.58 + 17.59 = 143.77\ \mathrm{J}$ ✓. Gravity's work over the journey is not the whole story: gravity's work is path-independent, but friction's work is not, so a *closed* route can only return the block to its start with less mechanical energy than it started with, never with the same energy.

**Step 4 — (d) a frictionless shelf.** The $L$ term drops out: $h' = (6.00 - 1.7876)/1.5361 = 2.742\ \mathrm{m}$, i.e. the block gets back halfway, but still not to its starting height, because the two slopes themselves dissipate energy.

**Final answer.** $v_1 = 9.09\ \mathrm{m/s}$, $v_2 = 5.80\ \mathrm{m/s}$; the block stops at $h' = 1.115\ \mathrm{m}$ above the shelf, i.e. $4.885\ \mathrm{m}$ below its release height, and $143.8\ \mathrm{J}$ has been converted into heat (with a frictionless shelf, $h' = 2.742\ \mathrm{m}$).

**The trap.** Using $N = mg$ on the slopes instead of $mg\cos\theta$, or using the *vertical* drop instead of the *slope length* $s = h/\sin\theta$ in the friction term. The deeper trap is assuming the block must come back to its starting height: gravity's work is path-independent but friction's is not, so a closed route can only return the block with less energy than it started with.

</details>

### 4. Pulling a crate up a rough ramp: least force is not least work

`work-and-energy/HQ-4` &middot; difficulty: hard

Concepts: free-body diagram on a rough incline; work of a force with a fixed direction; work-energy theorem on a constrained path; optimising the pull angle; average power

**Exam link.** Training set 2025 Q8 — force balance at constant speed on a slope (the same friction model is used here for work and power)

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

**Step 3 — (c).** The system's total work is $41.55 + 17.31 = 58.86\ \mathrm{J} = \tfrac12 (m_1+m_2)v^2$, and the external works give the same number: $m_2 g d - f d = 147.15 - 88.29 = 58.86\ \mathrm{J}$ ✓. The two works of the tension cancel because they have equal magnitude $Td$ and opposite signs — and that is special to the rope: an inextensible rope makes both bodies move the *same distance*, so $W_{T,1} + W_{T,2} = Td - Td = 0$. With a spring the two bodies would move *different* distances, the spring would do unequal amounts of work on them, and the sum would equal $-\Delta U_{spring} = +\tfrac12 k x^2 \ne 0$.

**Final answer.** $a = 1.154\ \mathrm{m/s^2}$ and $v = 2.631\ \mathrm{m/s}$; $W_{T,\text{trolley}} = +129.8\ \mathrm{J}$, $W_{T,\text{crate}} = -129.8\ \mathrm{J}$, $W_{fric} = -88.3\ \mathrm{J}$, $W_{grav,crate} = +147.2\ \mathrm{J}$, and the total work on the system is $+58.9\ \mathrm{J} = \tfrac12 (m_1+m_2)v^2$.

**The trap.** Assuming that the tension does the same work on the two bodies — it does exactly the opposite here ($+Td$ on the trolley, $-Td$ on the crate) — or treating 'internal forces cancel, so ignore them' as a general rule; it holds only because the rope makes both bodies move the same distance. A second trap is to use $(m_1+m_2)$ in the friction term: friction acts only on the trolley.

</details>

---

## Potential Energy and Conservative Forces

`potential-energy` &mdash; 5 questions

### 1. A crate, a rough floor and a spring that still feels the friction

`potential-energy/HQ-1` &middot; difficulty: hard

Concepts: splitting a path into a conservative stage and a dissipative stage; the spring stores energy while kinetic friction removes it during the same motion; a quadratic with two algebraic roots and only one physical; checking that the body actually reaches the spring before solving for the compression

**Exam link.** December 2024 training Q6 — the thermal energy generated when a mechanical energy budget is closed with a loss channel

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

**Exam link.** May 2019 Q11 — the minimum speed for a pendulum bob to complete a vertical circle with a taut string (keyed answer D)

A simple pendulum consists of a bob of mass $m = 0.500\ \mathrm{kg}$ on a massless, inextensible string of length $L = 1.00\ \mathrm{m}$ hanging from a fixed pivot. A small nail is fixed on the vertical line through the pivot, a distance $d$ **below** it. The bob is released from rest with the string horizontal. As it swings down, the string catches on the nail and the bob then swings about the nail on a circle of radius $L - d$. Use $g = 9.81\ \mathrm{m/s^2}$.

**(a)** The string catches the nail at the lowest point of the first swing. Find the bob's speed at that instant, and explain why catching the nail does not change that speed.

**(b)** Write the energy equation from the catch to the top of the new circle and express the speed $v_t$ at the top in terms of $d$.

**(c)** A string can pull but never push. Use the radial equation at the top of the circle to find the condition on $d$ for the bob to complete the circle, and find the smallest such $d$. Check every other condition you can derive as well.

**(d)** For that smallest $d$, find the speed and the string tension at the top of the circle, and the tension in the string at the bottom just after the catch.

<details><summary>Worked solution</summary>

**Route.** Energy first (to get the speeds), then Newton's second law in the radial direction (to get the tension). The catch is the subtle step: it changes the constraint, not the speed.

**(a)** From the release (string horizontal) to the lowest point the bob falls a height $L$, so

$$\tfrac12 m v_b^2 = mgL \;\Longrightarrow\; v_b = \sqrt{2gL} = \sqrt{2(9.81)(1.00)} = 4.43\ \mathrm{m/s}.$$

Catching the nail changes the constraint by an impulsive force that acts **along the string**, i.e. vertically. At the lowest point of the swing the bob's velocity is horizontal, so the impulse is perpendicular to the velocity and does **no** work; only the direction of the constraint changes. Treating the catch as an ordinary collision and throwing away the bob's kinetic energy is therefore wrong.

**(b)** After the catch the bob moves on a circle of radius $r = L - d$ about the nail. From the bottom of that circle to its top the bob rises $2r$, so with $v_b$ from (a),

$$\tfrac12 m v_b^2 = \tfrac12 m v_t^2 + mg(2r) \;\Longrightarrow\; v_t^2 = v_b^2 - 4gr = 2gL - 4g(L-d) = g(4d - 2L).$$

**(c)** At the top of the circle both the tension $T$ and the weight $mg$ point towards the centre (downwards), so the radial equation is

$$T + mg = m\frac{v_t^2}{r}.$$

A string cannot push, so we need $T \ge 0$, i.e. $v_t^2 \ge gr$:

$$g(4d - 2L) \ge g(L - d) \;\Longrightarrow\; 4d - 2L \ge L - d \;\Longrightarrow\; 5d \ge 3L,$$

$$d \ge \tfrac35 L = 0.600\ \mathrm{m}.$$

Other conditions: $v_t^2 \ge 0$ needs $4d - 2L \ge 0$, i.e. $d \ge L/2 = 0.500\ \mathrm{m}$, which is weaker than $3L/5$; and we need $d < L$ so the bob is not at the nail. At $d = 0.500\ \mathrm{m}$ the bob would just reach the top with $v_t = 0$, but then $T = mv_t^2/r - mg = -mg < 0$: the string goes slack before that, so the circle is never completed. The binding condition is therefore

$$d_{\min} = \tfrac35 L = 0.600\ \mathrm{m}.$$

**(d)** At $d = 0.600\ \mathrm{m}$: $r = 0.400\ \mathrm{m}$ and

$$v_t^2 = g(4(0.600) - 2(1.00)) = 3.924\ \mathrm{m^2/s^2} \;\Longrightarrow\; v_t = 1.98\ \mathrm{m/s},$$

$$T_{\text{top}} = m\frac{v_t^2}{r} - mg = 0 \quad\text{(the string is just taut at the top)}.$$

At the bottom, just after the catch, the bob is moving fastest and the tension must supply the centripetal acceleration:

$$T_b - mg = m\frac{v_b^2}{r} \;\Longrightarrow\; T_b = mg + \frac{m(2gL)}{r} = 4.905 + \frac{2(0.500)(9.81)(1.00)}{0.400} = 29.4\ \mathrm{N}.$$

**Final answer.** (a) $v_b = 4.43\ \mathrm{m/s}$, unchanged by the catch (the impulsive force is along the string, perpendicular to the velocity). (b) $v_t^2 = g(4d - 2L)$. (c) $d \ge \tfrac35 L$, so $d_{\min} = 0.600\ \mathrm{m}$ (the energy condition alone, $d \ge L/2$, is not enough). (d) $v_t = 1.98\ \mathrm{m/s}$ with $T_{\text{top}} = 0$; $T_{\text{bottom}} = 29.4\ \mathrm{N}$.

**The trap.** Treating the catch of the nail as a collision that destroys the bob's kinetic energy (or leaving the bob at rest on the new circle), which wrecks $v_b$ and hence $d_{\min}$. The second trap is using the energy condition alone and concluding $d_{\min} = L/2$: at $d = L/2$ the bob does reach the top with zero speed, but the tension there would have to be $-mg$, so the string goes slack and the circle is never completed; the taut-string condition $v_t^2 \ge gr$ is the one that binds.

</details>

### 3. The bungee jumper's four energy curves, with numbers attached

`potential-energy/HQ-3` &middot; difficulty: hard

Concepts: two potential energies acting over two different phases of one motion; force from the slope of the potential: the maximum speed is where the net force vanishes; reading an energy landscape: U_g linear, U_s parabolic, K never negative, E flat; a quadratic with two algebraic roots and only one physical

**Exam link.** December 2024 training Q7 — which of four curves is gravitational PE, elastic PE, kinetic energy and total mechanical energy for a bungee jumper (keyed answers A, E, H, L)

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

**Exam link.** December 2025 Q8 — the work of a non-conservative force (the wind) found from a mechanical-energy budget

A block of mass $m = 2.00\ \mathrm{kg}$ moves on a straight horizontal track. A spring of constant $k = 200\ \mathrm{N/m}$ connects the block to a wall at $x = 0$; at $x = 0$ the spring is unstretched, and for $x > 0$ it pulls the block back towards $x = 0$. A constant horizontal force of magnitude $F_0 = 25.0\ \mathrm{N}$ acts on the block in the $-x$ direction (for instance the pull of a cable whose tension is kept constant). The track is rough, with kinetic friction coefficient $\mu_k = 0.150$ and $N = mg$. The block is given an initial speed $v_0 = 3.00\ \mathrm{m/s}$ in the $+x$ direction at $x = 0$. Use $g = 9.81\ \mathrm{m/s^2}$.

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

Since $U'' = k = 200\ \mathrm{N/m} > 0$ there, $U$ has a **minimum** and the equilibrium is **stable**. Note that it is not at $x = 0$: at $x = 0$ the spring force vanishes but the constant force still acts.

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

**Exam link.** May 2019 Q10 — the speed of a mass released between two springs (keyed answer C, $v = \sqrt{(k_1+k_2)(A^2-x^2)/m}$)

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

## Collisions and Momentum

`collisions` &mdash; 4 questions

### 1. A glancing blow on a moving cart: restitution belongs to the cart's frame

`collisions/HQ-1` &middot; difficulty: hard

Concepts: coefficient of restitution applied to relative speeds, not ground-frame speeds; momentum conservation with a target of finite mass that recoils; impulse-momentum theorem and the average contact force; two-body kinetic-energy loss in terms of the reduced mass

**Exam link.** Summer 2024 Q11 — an oblique impact in which only the vector momentum is conserved (here the same normal/tangential bookkeeping, but with a moving target and a coefficient of restitution)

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

The ball therefore leaves with $\vec v_2 = (0.381, -3.00)\,\mathrm{m/s}$, a speed of $|v_2| = \sqrt{0.381^2 + 3.00^2} = 3.02\,\mathrm{m/s}$ directed $82.8^\circ$ below the $+x$ axis. The ball arrived at $8.54\,\mathrm{m/s}$, $20.6^\circ$ below $+x$; it leaves at a third of the speed and almost perpendicular to its original direction. The cart has meanwhile been pushed forward, from $3.00$ to $3.381\,\mathrm{m/s}$.

**(b) The impulse and the average contact force.** The only horizontal impulse on the cart is the ball's push:

$$J_x = M(U_2 - U) = 2.00\times(3.381 - 3.00) = 0.762\,\mathrm{N\,s}\quad(\text{along } +x).$$

Newton's third law check: the impulse on the ball is $m(\vec v_2 - \vec v_1) = 0.100\left[(0.381 - 8.00)\hat{x} + 0\,\hat{y}\right] = -0.762\,\mathrm{N\,s}$, equal and opposite, as it must be. The average force over the contact is

$$|F_{\text{av}}| = \frac{|J|}{\Delta t} = \frac{0.762\,\mathrm{N\,s}}{1.0\times 10^{-3}\,\mathrm{s}} = 7.62\times 10^{2}\,\mathrm{N}.$$

**(c) The energy budget.** Before the impact,

$$K_i = \tfrac{1}{2}(0.100)(8.00^2 + 3.00^2) + \tfrac{1}{2}(2.00)(3.00^2) = 3.65 + 9.00 = 12.65\,\mathrm{J}.$$

After the impact,

$$K_f = \tfrac{1}{2}(0.100)(0.381^2 + 3.00^2) + \tfrac{1}{2}(2.00)(3.381^2) = 0.457 + 11.431 = 11.888\,\mathrm{J}.$$

The loss is therefore

$$\Delta K = 12.65 - 11.89 = 0.762\,\mathrm{J}.$$

The reduced-mass formula agrees: $\mu = 0.200/2.100 = 0.09524\,\mathrm{kg}$ and $u_{\text{rel},n} = 5.00\,\mathrm{m/s}$, so $\tfrac{1}{2}(0.09524)(1 - 0.60^2)(5.00)^2 = 0.762\,\mathrm{J}$. Only the *normal* relative motion is destroyed; the tangential relative motion ($-3.00\,\mathrm{m/s}$) is untouched, which is why the tangential energy of the ball is unchanged.

**Final answer.** (a) Cart: $U_2 = 3.38\,\mathrm{m/s}$; ball: $\vec v_2 = (0.381, -3.00)\,\mathrm{m/s}$, i.e. $3.02\,\mathrm{m/s}$ at $82.8^\circ$ below $+x$. (b) Impulse on the cart $0.762\,\mathrm{N\,s}$ along $+x$; average contact force $7.62\times 10^{2}\,\mathrm{N}$ over $1.0\,\mathrm{ms}$. (c) Kinetic energy destroyed $0.762\,\mathrm{J}$ (from $12.65\,\mathrm{J}$ to $11.89\,\mathrm{J}$).

**The trap.** Writing the restitution law with ground-frame speeds ($v_{2x} = e\,v_{1x}$ gives $4.80\,\mathrm{m/s}$) ignores that the law compares *relative* speeds: the approach speed is $8.00 - 3.00 = 5.00\,\mathrm{m/s}$, not $8.00\,\mathrm{m/s}$. The second trap is treating the cart as infinitely massive, so that $U_2 = U$; that gives $v_{2x} = 0$ instead of $0.381\,\mathrm{m/s}$, because the cart really does recoil.

</details>

### 2. A ball dropped on a moving belt: the drift while it bounces to rest

`collisions/HQ-2` &middot; difficulty: hard

Concepts: Galilean transformation between the ground frame and the belt frame; repeated inelastic collisions with a fixed coefficient of restitution; geometric series for the bounce sequence; impulse-momentum theorem and the energy budget for the contact

**Exam link.** May 2019 Q9 — an inelastic landing whose outcome decides the next stage of the motion (here: a whole infinite series of further inelastic landings)

A conveyor belt runs horizontally at constant speed $U = 2.00\,\mathrm{m/s}$. A small ball of mass $m = 0.200\,\mathrm{kg}$ is released from rest, in the ground frame, from a height $h = 1.00\,\mathrm{m}$ above the belt surface and falls straight down onto the belt. The first contact is brief, $\Delta t = 1.0\times 10^{-3}\,\mathrm{s}$, and does two things at once: the belt is rough enough to grip the ball completely, so the ball leaves the first contact moving horizontally with the belt at $U$, and the vertical impact is inelastic with coefficient of restitution $e = 0.70$ measured along the vertical. After the first contact the ball already runs with the belt, so from then on it only bounces vertically, with the same $e$ at every bounce. Air resistance is neglected and the belt's speed does not change.

**(a)** Give the ball's velocity immediately after the first contact, in the ground frame and in the belt frame.

**(b)** How long after the release does the bouncing stop, and how far has the ball drifted along the belt, measured in the ground frame, by that time? There are infinitely many bounces; take the limit exactly.

**(c)** Find the magnitude of the average force exerted by the belt on the ball during the first contact.

**(d)** Write the energy budget for the whole episode: how much energy is destroyed in the collisions, and how much energy does the belt's motor supply to the ball?

Use $g = 9.81\,\mathrm{m/s^2}$.

<details><summary>Worked solution</summary>

**(a) The first contact.** The fall speed at the belt is $v_0 = \sqrt{2gh} = \sqrt{2\times 9.81\times 1.00} = 4.429\,\mathrm{m/s}$ downwards, reached after $t_0 = v_0/g = 0.4515\,\mathrm{s}$. Along the vertical the separation speed is $e$ times the approach speed, so the ball leaves with $v_y = +0.700\times 4.429 = +3.101\,\mathrm{m/s}$; the grip gives it $v_x = U = 2.00\,\mathrm{m/s}$. In the ground frame

$$\vec v = (2.00, +3.10)\,\mathrm{m/s}.$$

In the belt frame you subtract the belt's velocity, $\vec v{}' = \vec v - (U, 0) = (0, +3.10)\,\mathrm{m/s}$: straight up. Because the belt moves horizontally, the vertical restitution law is identical in the two frames; only the horizontal component changes between them.

**(b) The bounce sequence.** Work in the belt frame, where the ball is a ball bouncing vertically on a floor. After the $n$-th bounce the upward speed is $e^{n-1}v_0$, and every flight is symmetric (up at $e^{n-1}v_0$, down at the same speed), so the gap between bounce $n$ and bounce $n+1$ is $2e^n v_0/g$. The total time is a geometric series:

$$T = \frac{v_0}{g}\left(1 + 2e + 2e^2 + 2e^3 + \cdots\right) = \frac{v_0}{g}\left(1 + \frac{2e}{1-e}\right) = \frac{v_0}{g}\,\frac{1+e}{1-e}.$$

Numerically $T = 0.4515\times\dfrac{1.70}{0.30} = 2.559\,\mathrm{s}$. The series converges because $e < 1$; the bouncing never actually stops at a finite time, and $T$ is the limit.

In the ground frame the ball feels no horizontal force while it is in the air, so it moves forward at $U$ for the whole time $T$ and drifts

$$D = UT = 2.00\times 2.559 = 5.12\,\mathrm{m}.$$

In the belt frame the ball does not move horizontally at all: the whole drift is the belt's motion carried along by the ball.

**(c) The contact force.** The impulse during the first contact is the change of the ball's momentum in that contact. Horizontally the belt has to accelerate the ball from rest to $U$: $J_x = m(U - 0) = 0.400\,\mathrm{N\,s}$. Vertically it has to reverse and damp the fall: $J_y = m\left(3.101 - (-4.429)\right) = m v_0(1+e) = 1.506\,\mathrm{N\,s}$ upwards. Hence

$$|J| = \sqrt{0.400^2 + 1.506^2} = 1.558\,\mathrm{N\,s},\qquad |F_{\text{av}}| = \frac{1.558}{1.0\times 10^{-3}} = 1.56\times 10^{3}\,\mathrm{N}.$$

The impulse points $75.1^\circ$ above the horizontal.

**(d) The energy budget.** Vertically, the ball starts with zero kinetic energy at height $h$ above the belt and ends with zero vertical kinetic energy at belt level, so gravity's contribution $mgh = 0.200\times 9.81\times 1.00 = 1.962\,\mathrm{J}$ is exactly what the vertical collisions destroy. The series confirms it: the loss in bounce $n$ is $\tfrac{1}{2}m(1-e^2)\left(e^{n-1}v_0\right)^2$, and summing over all bounces gives $\tfrac{1}{2}m(1-e^2)v_0^2\sum_{n=1}^{\infty}e^{2(n-1)} = \tfrac{1}{2}mv_0^2 = mgh$.

Horizontally the belt's motor does positive work on the ball: the grip accelerates it from rest to $U$, so the motor supplies $\tfrac{1}{2}mU^2 = 0.400\,\mathrm{J}$ of new kinetic energy. That energy is *not* destroyed; it is created out of the motor's work. The ball's total kinetic energy at the end is therefore $0.400\,\mathrm{J}$, all of it horizontal, and the ball is at rest in the belt frame.

**Final answer.** (a) Ground frame: $\vec v = (2.00, +3.10)\,\mathrm{m/s}$; belt frame: $\vec v{}' = (0, +3.10)\,\mathrm{m/s}$. (b) The bouncing stops at the limit $T = 2.56\,\mathrm{s}$ after the release, and the ball has drifted $D = 5.12\,\mathrm{m}$ along the belt. (c) $|F_{\text{av}}| = 1.56\times 10^{3}\,\mathrm{N}$ during the first contact. (d) $1.96\,\mathrm{J}$ is destroyed in the collisions and $0.400\,\mathrm{J}$ is supplied by the belt's motor.

**The trap.** Treating the ball as if it bounced straight up in the ground frame, so that it stayed where it landed: the belt grips it, so it leaves the first contact moving at $U$ and drifts $5.12\,\mathrm{m}$ while it bounces. The second trap is in the series itself: the *time* between bounces is proportional to $e^n$, but the *energy* lost in each bounce is proportional to $e^{2n}$, and both series have to be summed to their limit ($1 + 2e + 2e^2 + \cdots$ for the time, $1 + e^2 + e^4 + \cdots$ for the energy).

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

Split the energy by direction. The tangential energy is $\tfrac{1}{2}m_Au_t^2 = 4.13\,\mathrm{J}$; the impulse is normal, so it is untouched, and A keeps all of it while B keeps none (it had none). The normal energy starts at $\tfrac{1}{2}m_Au_n^2 = 5.87\,\mathrm{J}$ and ends as $\tfrac{1}{2}m_Av_{An}^2 = 1.08\,\mathrm{J}$ in A and $\tfrac{1}{2}m_Bv_{Bn}^2 = 4.79\,\mathrm{J}$ in B. In the normal direction the *heavier* ball takes the larger share, exactly as the inverse-mass rule says; but A's untouched tangential energy (4.13 J) is nearly as large as the 4.79 J of normal energy A hands over. The two effects very nearly cancel, and the final split is 52.1 % to the lighter ball against 47.9 % to the heavier one. The lighter ball's slight advantage is the tangential energy it never lost, not any advantage in speed: A ends slower than B ($7.22$ against $4.38\,\mathrm{m/s}$ — no, wait: A ends *faster*, $7.22$ against $4.38\,\mathrm{m/s}$, but it is the lighter body, so its energy is smaller for the same speed).

**Final answer.** (a) A: normal $-3.28\,\mathrm{m/s}$, tangential $+6.43\,\mathrm{m/s}$; B: normal $+4.38\,\mathrm{m/s}$, tangential $0$. (b) $v_A = 7.22\,\mathrm{m/s}$ at $117.1^\circ$ from the normal (a deflection of $77.1^\circ$), $v_B = 4.38\,\mathrm{m/s}$ along the normal; the angle between the outgoing velocities is $117.1^\circ$. (c) $K_A = 5.21\,\mathrm{J}$ (52.1 %) and $K_B = 4.79\,\mathrm{J}$ (47.9 %).

**The trap.** Applying the equal-mass rules to unequal masses: the outgoing velocities are perpendicular and the speeds are $u\sin\alpha$ and $u\cos\alpha$ ($6.43$ and $7.66\,\mathrm{m/s}$). That is wrong — it does not even conserve the normal momentum here — because the 90° rule needs equal masses, and the tangential velocity of each ball is its own, not the other ball's.

</details>

### 4. A moving shell that ruptures: the energy split has to be done in the centre-of-mass frame

`collisions/HQ-4` &middot; difficulty: hard

Concepts: centre-of-mass frame for a two-body decay; equal and opposite momenta in the CM frame; kinetic energy in momentum form $K = p^2/(2m)$; Galilean transformation of the fragment velocities and of their energies

**Exam link.** Summer 2025 Q12 — the kinetic-energy split of a two-body decay (here the parent is moving, so the split must be done in the centre-of-mass frame)

A pressurised steel canister of total mass $M = 1.00\,\mathrm{kg}$ slides along a frictionless horizontal track with velocity $V = 20.0\,\mathrm{m/s}$ along $+x$. It suddenly ruptures into two pieces of masses $m_1 = 0.250\,\mathrm{kg}$ and $m_2 = 0.750\,\mathrm{kg}$ and releases $Q = 100\,\mathrm{J}$ of stored internal energy, all of which becomes kinetic energy of the two fragments. The rupture is instantaneous, so no external impulse acts and the momentum of the canister-plus-fragments system is unchanged. Piece 1 is the lighter piece.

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

**(b) The ground-frame energy split.**

$$K_1 = \tfrac{1}{2}(0.250)(44.49)^2 = 247.5\,\mathrm{J},\qquad K_2 = \tfrac{1}{2}(0.750)(11.84)^2 = 52.5\,\mathrm{J}.$$

The total is $300.0\,\mathrm{J}$, which is the parent's original kinetic energy $\tfrac{1}{2}MV^2 = 200.0\,\mathrm{J}$ plus the released $Q = 100\,\mathrm{J}$, so the energy budget closes. The shares are $247.5/300.0 = 82.5\,\%$ and $17.5\,\%$, not the $75\,\% / 25\,\%$ that the inverse-mass rule would suggest.

The reason is the cross term in $K = \tfrac{1}{2}m(V \pm v^*)^2 = \tfrac{1}{2}mV^2 \pm mVv^* + K^*$: the CM translation's cross term adds $m_1Vv_1^* = +122.5\,\mathrm{J}$ to the light fragment and removes $m_2Vv_2^* = -122.5\,\mathrm{J}$ from the heavy one (the two are equal and opposite because $m_1v_1^* = m_2v_2^*$). The light fragment is carried forward by the CM motion *and* by its own forward recoil, so it gains energy the heavy fragment does not have.

**(c) Do they separate?** Piece 2 moves backwards only if its own recoil beats the CM velocity, i.e.

$$V < v_2^* = \sqrt{\frac{2m_1Q}{m_2M}} = \sqrt{\frac{2\times 0.250\times 100}{0.750\times 1.00}} = 8.165\,\mathrm{m/s}.$$

Here $V = 20.0\,\mathrm{m/s} > 8.165\,\mathrm{m/s}$, so both fragments move forwards and the light one outruns the heavy one. The condition for separation is $V < 8.17\,\mathrm{m/s}$; for $V > 8.17\,\mathrm{m/s}$ the parent is simply too fast for the fragments to separate in the ground frame, even though they fly apart in the CM frame.

**Final answer.** (a) $v_1 = +44.5\,\mathrm{m/s}$ and $v_2 = +11.8\,\mathrm{m/s}$, both along $+x$. (b) $K_1 = 247.5\,\mathrm{J}$ (82.5 %) and $K_2 = 52.5\,\mathrm{J}$ (17.5 %) of the total $300.0\,\mathrm{J}$, against the $75\,\%/25\,\%$ that the inverse-mass rule would give. (c) No: both fragments move forwards. They separate in the ground frame only if $V < \sqrt{2m_1Q/(m_2M)} = 8.17\,\mathrm{m/s}$.

**The trap.** The rule 'the kinetic energy splits inversely with mass' ($75\,\%/25\,\%$) is a centre-of-mass-frame statement and holds only when the parent is at rest. With a moving parent the fragments have *unequal* momenta in the ground frame ($11.1$ against $8.88\,\mathrm{kg\,m/s}$) and the cross term of the CM motion hands $122.5\,\mathrm{J}$ from the heavy fragment to the light one, so the ground-frame split is $82.5\,\%/17.5\,\%$. The second trap is assuming the fragments always fly apart in opposite directions — they only do so if the parent's speed is below $8.17\,\mathrm{m/s}$.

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
4. **Propagation to $t^*$.** $t^* = (x_0-A)/B$ with $\partial t^*/\partial A = -1/B = -1.177$ s/m and $\partial t^*/\partial B = -(x_0-A)/B^2 = -7.967$ s$^2$/m. Including the covariance term,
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

**(d)** What would you have concluded if the rate error had been ignored? Is the accepted value $g = 9.81$ m/s$^2$ then still compatible with the result?

<details><summary>Worked solution</summary>

**Route:** mean and standard deviation of the mean $\rightarrow$ random part of $g$ $\rightarrow$ correction for the known rate error $\rightarrow$ systematic part of $g$ $\rightarrow$ compatibility test $\rightarrow$ weighted combination.

1. **Scatter.** Student A: $\bar t = 0.5580$ s, $\sigma = 0.003185$ s (Bessel-corrected), $\delta\bar t = \sigma/\sqrt 8 = 0.001126$ s. Student B: $\bar t = 0.5595$ s, $\sigma = 0.004259$ s, $\delta\bar t = 0.001506$ s.
2. **Random part.** $g = 2h/t^2$ gives $\delta g/g = 2\,\delta\bar t/\bar t$ (the factor 2 comes from the square). A: $0.404$ % $\rightarrow$ $\delta g_{\text{rand}} = 0.0397$ m/s$^2$; B: $0.538$ % $\rightarrow$ $0.0526$ m/s$^2$.
3. **Correction.** $t_{\text{true}} = t_{\text{read}}/(1+\varepsilon)$, so $g_{\text{true}} = g_{\text{read}}(1+\varepsilon)^2$: the value moves, not the uncertainty. A: $9.635\times1.0201 = 9.829$ m/s$^2$; B: $9.583\times1.0201 = 9.776$ m/s$^2$.
4. **Systematic part.** Only the uncertainty *of the correction* enters: $\delta g_{\text{syst}}/g = 2\,\delta\varepsilon/(1+\varepsilon) = 0.396$ %, i.e. $\delta g_{\text{syst}} = 0.0389$ m/s$^2$. Combined with the random part: A: $\sqrt{0.0397^2+0.0389^2} = 0.0556$ m/s$^2$ $\rightarrow$ $g_A = 9.83 \pm 0.06$ m/s$^2$; B: $0.0653$ m/s$^2$ $\rightarrow$ $g_B = 9.78 \pm 0.07$ m/s$^2$.
5. **Are the students compatible?** Their difference is $0.0526$ m/s$^2$, with uncertainty $\sqrt{0.0397^2+0.0526^2} = 0.0659$ m/s$^2$ (the rate error is common, so it cancels in the difference). The standard score is $z = 0.80 \le 2$: consistent.
6. **Weighted combination.** Weight by the *random* parts only, $w_i = 1/\delta g_{\text{rand},i}^2$: $w_A = 635.5$, $w_B = 361.1$ (A carries 64 % of the weight). The combined reading gives $g_{\text{read}} = 9.6163$ m/s$^2$, corrected to $9.8096$ m/s$^2$, with $\delta g_{\text{rand}} = 1/\sqrt{w_A+w_B} = 0.0317$ m/s$^2$ and the common systematic $\delta g_{\text{syst}} = 0.0389$ m/s$^2$; total $0.0501$ m/s$^2$. So $g = 9.81 \pm 0.05$ m/s$^2$ and $z = (9.8096-9.81)/0.0501 = -0.01$: fully consistent with the accepted value (against 9.82 m/s$^2$ the score is $-0.21$, the same verdict).
7. **Ignoring the rate error.** One would report $9.62 \pm 0.05$ m/s$^2$ and obtain $z = -3.9 > 3$: the accepted value would be *rejected*. The scatter was never the problem — the common rate error was, and sixteen drops cannot average it away.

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

**(c)** Combine the two effects, report $R$ with its uncertainty in the course's convention, and say which input now dominates.

**(d)** How do the numbers change if the student improves the aiming to $45^\circ \pm 1^\circ$?

<details><summary>Worked solution</summary>

**Route:** projectile model $\rightarrow$ partial derivatives $\rightarrow$ failure of the linearised rule at a maximum $\rightarrow$ second-order term $\rightarrow$ error budget.

1. **Model and value.** $R = v_0^2\sin 2\theta/g$; at $\theta = 45^\circ$, $\sin 2\theta = 1$, so $R = 225/9.81 = 22.936$ m.
2. **First-order contributions.** $\partial R/\partial v_0 = 2v_0\sin 2\theta/g = 3.058$ m per (m/s), so the speed contributes $3.058\times0.1 = 0.306$ m. But $\partial R/\partial\theta = 2v_0^2\cos 2\theta/g = 0$, so the angle contributes $0$ m.
3. **Why that is wrong.** $R(\theta)$ has a *maximum* at $45^\circ$: the curve is flat there, so the first-order term vanishes while the curvature does not. The linearised rule needs $\delta\theta$ to be small compared with the scale on which $R$ varies; here $\delta\theta = 5^\circ = 0.0873$ rad is not, so the uncertainty is genuinely second order.
4. **The second-order term.** $R(45^\circ+\Delta) = R_{\max}\cos 2\Delta \simeq R_{\max}(1-2\Delta^2)$, so the range *drops* by $2R_{\max}\Delta^2 = 2\times22.936\times0.0873^2 = 0.349$ m. Exactly: at $40^\circ$ and $50^\circ$, $R = 225\sin 80^\circ/9.81 = 22.587$ m, so the aiming error allows the range to fall to 22.59 m (it can never increase it).
5. **Budget.** The speed contributes 0.306 m and the aiming error 0.349 m (one-sided, so this term is a bound-like contribution), giving $\delta R = \sqrt{0.306^2+0.349^2} = 0.464$ m, i.e. $R = 22.9 \pm 0.5$ m. The aiming error is now the *largest* contributor — exactly the opposite of what the first-order rule suggests, and a naive analysis would have told the student to ignore the angle.
6. **With $45^\circ \pm 1^\circ$.** The second-order term falls to 0.014 m, $\delta R = 0.306$ m and $R = 22.9 \pm 0.3$ m; now the first-order rule is good enough, because the angle term is genuinely negligible.

**Final answer.** $R = 22.9 \pm 0.5$ m for a $45^\circ \pm 5^\circ$ launch (first-order propagation would give $22.9 \pm 0.3$ m and wrongly credit the angle with zero uncertainty); the aiming error alone allows the range to drop to 22.59 m.

**The trap.** Using the linearised rule $\delta R = |\partial R/\partial\theta|\,\delta\theta$ at the maximum of $R$: there $\partial R/\partial\theta = 0$, so the angle appears to contribute nothing and the first-order uncertainty comes out a factor 1.5 too small. The true effect is second order, $2R(\delta\theta)^2$, and it is one-sided (the range can only get smaller).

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
