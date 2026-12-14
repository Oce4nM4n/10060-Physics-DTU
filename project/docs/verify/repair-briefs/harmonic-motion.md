# Repair brief — harmonic-motion

Generated from the independent verifier's report (`verify:harmonic-motion`, verdict FAIL).

**Work through every finding below.** For each one: decide REAL or REJECT, and say why in
your final report. If REAL, apply the fix (or a better one you can defend). If you reject one,
say so explicitly with the evidence — do not silently skip it.

Do NOT edit any file outside the ones named in the ownership section of your task prompt.
Do NOT open any PDF. Read only `project/extracted/text/*.txt`, `project/extracted/notebooks/*.txt`
and the files inside this repository.

## Finding 1 — MAJOR / physics

- **location:** project/web/topics/harmonic-motion/index.html lines 841-867, .callout.derivation "Derivation - steady-state amplitude and phase", steps 2, 4, 6 and 7 (step 1 at line 844-845)
- **problem:** The phasor derivation mixes the two complex conventions and then contradicts itself. Step 1 writes the drive as Im{F0 e^{iwt}}, but step 2 seeks x(t) = Re{Atilde e^{iwt}} with Atilde = A e^{+i phi} and step 3 differentiates with Re. Because the drive is Im and the response is Re, the amplitude equation of step 4, "Atilde(k - m w^2 + ibw) = F0", is missing the factor -i (in the Re convention the drive F0 sin(wt) = Re{-i F0 e^{iwt}}, so the correct right-hand side is -i F0). Step 6 then states "phi = arg(k - m w^2 + ibw)", which contradicts step 2 (Atilde = A e^{+i phi}) and step 5 (Atilde = F0/(k - m w^2 + ibw), whose argument is -arg(k - m w^2 + ibw)). Finally step 7 gives the steady state as x(t) = A cos(wt + phi): for the stated drive F0 sin(wt) the correct steady state is x(t) = A sin(wt - phi), so step 7 is 90 degrees out of phase with the drive and also contradicts step 6's own sentence "the displacement lags the drive by 0 < phi < pi/2". The page's own F14 block (line 1514: "phase lag of x behind the drive"), its calculator (line 3866, phi = atan2(bw, m(w0^2 - w^2))) and its simulation (index.html line 4529: "The drive is a SINE, F = F0 sin(wt), so the steady response is x = A sin(wt - delta)") all use the correct sin convention, so the page contradicts itself between its derivation and everything else. (The same error is in the brief, docs/topics/harmonic-motion.md lines 210 and 965, which state the steady state as A cos(wt + phi); the brief is the source, but the built page is the deliverable.)
- **fix:** Replace steps 2-7 with the Im-consistent chain: step 2 "Seek x(t) = Im{Atilde e^{iwt}} with the complex amplitude Atilde = A e^{-i phi}."; step 3 "Then xdot = Im{iw Atilde e^{iwt}} and xddot = Im{-w^2 Atilde e^{iwt}}."; step 4 unchanged ("-mw^2 Atilde + ibw Atilde + k Atilde = F0, i.e. Atilde(k - mw^2 + ibw) = F0"); step 5 "Therefore Atilde = F0/(k - mw^2 + ibw) = A e^{-i phi}."; step 6 "Magnitude: A = F0/sqrt((k - mw^2)^2 + b^2 w^2) = F0/sqrt(m^2(w0^2 - w^2)^2 + b^2 w^2). Phase: phi = arg(k - mw^2 + ibw) = atan2(bw, m(w0^2 - w^2)), so tan phi = bw/[m(w0^2 - w^2)]. Watch the quadrant: for w < w0 the displacement lags the drive by 0 < phi < pi/2; at w = w0, phi = pi/2; for w > w0, phi > pi/2."; step 7 "Full solution: x(t) = A sin(wt - phi) + A0 e^{-alpha t} cos(wd t + phi0). With b > 0 the transient dies out, leaving the steady state." (also update docs/topics/harmonic-motion.md lines 210 and 965, which carry the same A cos(wt + phi) error)

## Finding 2 — MAJOR / notebook

- **location:** project/notebooks/Harmonic Motion/harmonic-motion_resonance.ipynb - cell 1 (markdown, section 2.3 "A note on the course formula"), cell 8 (print "course omega_r = ..."), cell 29 (print "omega_r (slide) vs measured peak ...") and cell 30 (print "... (documentation: 22.36 / 4.4710 / 0.200)")
- **problem:** The notebook asserts that the website calculator quotes the weak-damping form: "Lecture 7 (slide 47) and the website calculator quote omega_r = sqrt(omega_0^2 - b^2/(4m^2)) = omega_d, the damped natural frequency", and cell 30 prints the calculator's "documentation" as "22.36 / 4.4710 / 0.200". Both claims are false about the website: the calculator driven-oscillator-amplitude computes and prints "Resonance omega_r = sqrt(omega0^2 - b^2/2m^2) = 4.4699 rad/s" (index.html line 3892) and the website's F15 formula block (index.html line 1550) gives omega_r = sqrt(omega0^2 - b^2/(2m^2)) = 4.4699 rad/s, i.e. the exact displacement peak; the brief's calculator specification (docs/topics/harmonic-motion.md line 919) documents "omega_r = 4.4699 rad/s (a shift of about 0.050 % below omega0)". The notebook therefore builds a whole "note on the course formula" and a "slide check" (cell 29: "omega_r (slide) vs measured peak = 4.4710 vs 4.4700 rad/s", "peak amplitude (slide: F0/(b w_r))") around a formula the website does not use, and a student who compares the notebook with the calculator gets two different omega_r values (4.4710 vs 4.4699) with no explanation. The notebook's own correct results (omega_peak = 4.4699, A_max = F0/(b w_d), Q, bandwidth) are unaffected, so this is a misattribution rather than a wrong simulation.
- **fix:** Cell 1 (section 2.3): replace the paragraph with "The website's formula F15 and its calculator driven-oscillator-amplitude both give the exact displacement peak omega_r = sqrt(omega_0^2 - b^2/(2m^2)) = 4.4699 rad/s here. The damped natural frequency omega_d = sqrt(omega_0^2 - b^2/(4m^2)) = 4.4710 rad/s is the weak-damping approximation to it; the two differ by b^2/(8 m^2 omega_0^2) = 0.025 % for the parameters of this notebook, and the measured peak is compared with both below." Cell 8: print "omega_d (damped natural frequency) = ... (sqrt(w0^2 - b^2/4m^2))" instead of "course omega_r = ..." and add "website omega_r (exact peak) = sqrt(w0^2 - b^2/2m^2) = 4.4699 rad/s". Cell 29: change "omega_r (slide) vs measured peak = 4.4710 vs 4.4700 rad/s" to "omega_r (website, exact) vs measured peak = 4.4699 vs 4.4700 rad/s" and "peak amplitude (slide: F0/(b w_r))" to "peak amplitude F0/(b omega_d) = 2.2366 m". Cell 30: change "(documentation: 22.36 / 4.4710 / 0.200)" to "(documentation: 22.36 / 4.4699 / 0.200)".

## Finding 3 — MINOR / calculator

- **location:** project/web/topics/harmonic-motion/index.html line 3724 (error text of the physical-pendulum-period calculator, calc-slot-3)
- **problem:** The validation message mis-states the parallel-axis theorem and names the wrong axis: "By the parallel-axis theorem a body's inertia about an axis through its centre of gravity is at least m.d^2, so these inputs are inconsistent." The theorem gives I(pivot) = I_cm + m.d^2 with I_cm >= 0, so it is the inertia ABOUT THE PIVOT that must be at least m.d^2; the inertia about the centre of gravity is I_cm = I - m.d^2 >= 0, which is certainly not "at least m.d^2". The conclusion (inputs inconsistent) is correct; the stated reason is not.
- **fix:** Replace the last sentence with: "By the parallel-axis theorem the inertia about the pivot is I = I_cm + m.d^2 with I_cm >= 0, so I must be at least m.d^2 = 1.12500 kg m^2; these inputs are therefore inconsistent." (code: error: "The moment of inertia about the pivot (I = " + num(I, "kg m^2", 5) + ") is smaller than m.d^2 = " + num(md2, "kg m^2", 5) + ". By the parallel-axis theorem the inertia about the pivot is I = I_cm + m.d^2 with I_cm >= 0, so I must be at least m.d^2; these inputs are therefore inconsistent.")

## Finding 4 — MINOR / calculator

- **location:** project/web/topics/harmonic-motion/index.html lines 3748-3751 (warning text of the physical-pendulum-period calculator)
- **problem:** "I = 1.41667 kg m^2 is larger than m.d^2 = 1.125 kg m^2. This is perfectly normal: it means that part of the mass lies further than d from the axis" draws the wrong inference. I > m.d^2 means I_cm = I - m.d^2 > 0, i.e. the mass is distributed about the centre of gravity instead of being concentrated at it; it does not require any mass to lie further than d from the axis (a uniform disc of radius R < d whose centre of gravity is at distance d has I = m d^2 + (1/2) m R^2 > m d^2 with every mass element closer than d to the axis). The 2017 parenthetical (the horizontal rod's centre of gravity is at L = 1.00 m, beyond d = 0.75 m) is true as a geometric fact but is not the reason I > m.d^2; the actual reason is I_cm = 7/24 mL^2 = 0.29167 kg m^2.
- **fix:** Replace with: "I = 1.41667 kg m^2 is larger than m.d^2 = 1.125 kg m^2. This is perfectly normal: the parallel-axis theorem gives I = I_cm + m.d^2, so I - m.d^2 = I_cm = 0.29167 kg m^2 > 0, i.e. the mass is distributed around the centre of gravity rather than concentrated at it (for the 2017 two-rod geometry I_cm = (7/24) mL^2). The inputs are accepted and the period is computed from them."

## Finding 5 — MINOR / notebook

- **location:** project/notebooks/Harmonic Motion/harmonic-motion_main.ipynb - cell 2 (constant G_SOURCE) and cell 28 (CH8-P5 header comment and the g_ch8 assignment)
- **problem:** Both comments assert that the chapter-8 official solutions print g = 9.82 m/s^2: cell 2 has "G_SOURCE = 9.82  # m/s^2  - the value printed in the chapter-8 solutions and the Dec-2024 exam" and cell 28 has "(official solution: d = 0.12 m; that solution prints g = 9.82 m/s^2)" plus "g_ch8 = G_SOURCE  # m/s^2, the value printed in the official solution". The extracted chapter-8 solution file (project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_8_solutions_Physics_pdf.txt, 394 lines) prints no value of g at all - the only decimals in the entire file are "5.0 m", "131.8" and "0.12 m", and grep for 9.8/9,8/9.81/9.82 returns nothing. Only the Dec-2024 exam prints 9.82, so the claim is false for the chapter-8 part (the numerical answers are unaffected: d = 0.1161 m with g = 9.81 and 0.1162 m with g = 9.82, both rounding to the official 0.12 m).
- **fix:** Cell 2: "G_SOURCE = 9.82    # m/s^2  - the value printed in the Dec-2024 exam; the chapter-8 solutions print no value of g". Cell 28: "#          (official solution: d = 0.12 m; that solution prints no value of g, so g = 9.82 is used here as the course default)" and "g_ch8 = G_SOURCE      # m/s^2, course default (the official solution prints no g value)".

## Finding 6 — MINOR / notebook

- **location:** project/notebooks/Harmonic Motion/harmonic-motion_resonance.ipynb - cell 1 (markdown), section 2.2 "The steady state", versus section 2.4 "The transient" in the same cell
- **problem:** Section 2.2 writes "Write the driving force as the real part of a complex exponential, F0 sin(wt) = Re{F0 e^{iwt}} (up to a constant phase). Then x(t) = Re{X e^{iwt}}" and derives (k - m w^2 + ibw) X = F0, i.e. the Re convention; section 2.4 then states the full solution as x(t) = A sin(wt - phi) + e^{-alpha t}[...], i.e. the Im convention. As written the displayed equality is false (F0 sin(wt) = Im{F0 e^{iwt}}), and a reader who carries the Re convention through ends up with the steady state x = A cos(wt - phi), a quarter cycle away from the sin-drive response that the notebook actually integrates (rhs_forced uses F0*np.sin(omega*t)) and that section 2.4 quotes. The final formulas A(w) and phi(w) are correct for both conventions, so this is a convention slip rather than a wrong formula.
- **fix:** Replace the two sentences with: "Write the driving force as the imaginary part of a complex exponential, F0 sin(wt) = Im{F0 e^{iwt}}. Then x(t) = Im{X e^{iwt}} and (k - m w^2 + ibw) X = F0, so X = F0/(k - m w^2 + ibw) = A e^{-i phi}." (the resulting A(w), phi(w) and the section 2.4 solution x(t) = A sin(wt - phi) + ... are then consistent).

## Finding 7 — NIT / content

- **location:** project/web/topics/harmonic-motion/index.html line 1719 (F20, definition list)
- **problem:** The dimension of the prefactor is given as "T K^{-alpha}", where K is not defined anywhere on the page (and "T" collides with the period). The correct dimension follows from T = C k^{alpha}: [C] = [T_period][k]^{-alpha} = M^{-alpha} T^{1+2 alpha} with [k] = M T^{-2}.
- **fix:** Replace the dd with: "prefactor - dimension [C] = [T][k]^{-alpha_exp} = M^{-alpha_exp} T^{1+2 alpha_exp} (with [k] = M T^{-2})".

## Finding 8 — NIT / content

- **location:** project/web/topics/harmonic-motion/index.html lines 1396-1405 (F10, worked example)
- **problem:** The same symbol m carries two different meanings inside one worked example: first "each of mass m and length L ... total mass 2m" (per-rod mass), then "With the calculator's numbers m = 2.000 kg, I = 1.41667 kg m^2, d = 0.750 m" (the calculator's TOTAL mass). A reader who carries m = 1 kg from the first part into the second gets I = 17/12 mL^2 = 1.4167 kg m^2 for the wrong m. The numbers themselves are right (I = 17/12 m_rod L^2, d = 3L/4, total mass 2 m_rod, T = 2 pi sqrt(17L/(18g)), T0 = 1.9495 s, L_eff = 0.94445 m).
- **fix:** Write the first half with a separate symbol, e.g. "a vertical rod and a horizontal rod, each of mass m_rod and length L, hung from A: I = (1/3) m_rod L^2 + (1/12 + 1) m_rod L^2 = (17/12) m_rod L^2; centre of gravity at d = [m_rod(L/2) + m_rod L]/(2 m_rod) = 3L/4; total mass 2 m_rod; hence T = 2 pi sqrt(17L/(18g))", and keep m for the total mass in the second half.

## Finding 9 — NIT / notebook

- **location:** project/notebooks/Harmonic Motion/harmonic-motion_resonance.ipynb - cell 13 (sweep loop and print block) and cell 32 (first two comment lines)
- **problem:** Duplicated statements: in cell 13 the loop body computes "recent_i = t_i > t_i[-1] - 4.0; raw_peak_to_peak[i] = peak_to_peak(x_i[recent_i]) / 2.0" twice in a row, and the block afterwards computes and prints the raw-error line twice; cell 32 opens with two nearly identical comments, "# Self-check, part 1a: the two checks of the topic brief plus the resonance data." and "# Self-check, part 1: the two checks of the topic brief plus the resonance data." Harmless at run time but it is copy-paste residue in a teaching notebook.
- **fix:** Delete the second "recent_i = ...; raw_peak_to_peak[i] = ..." pair in the cell 13 loop and the duplicated "raw_error = ...; print(...)" pair after it; delete the duplicate "# Self-check, part 1a:" comment line in cell 32.

## Finding 10 — NIT / content

- **location:** project/notebooks/Harmonic Motion/harmonic-motion_resonance.ipynb - cell 1 (markdown), section 2.3
- **problem:** omega_peak = sqrt(omega_0^2 - b^2/(2m^2)) = sqrt(omega_0^2 - 2 alpha^2) is annotated "(the radicand must be positive; this is the underdamped case)", which is loose: a displacement-amplitude peak exists only while b^2 < 2mk, which is STRICTER than the underdamped condition b^2 < 4mk. Between 2mk <= b^2 < 4mk the free system still oscillates but A(w) has no maximum. The notebook's own cell 21 ("require the underdamped regime (b^2 < 2mk; here 0.01 < 10)") and the section 8.1 loop (which skips b with b^2 >= 2mk) state the correct condition, so the text contradicts the code.
- **fix:** Change the parenthetical to: "(the radicand must be positive, i.e. b^2 < 2mk; this is stricter than the underdamped condition b^2 < 4mk - between the two the free system still oscillates but A(w) has no maximum)".


### Cards without a status label (16 of 21)

* card 3 — `$$\omega_0 = \sqrt{\frac{k}{m}},\qquad T = 2\pi\sqrt{\frac{m}{k}},\qquad f = \frac{1}{2\pi}\sqrt{\frac{k}{m}}$$`
* card 4 — `$$x(t) = A\cos(\omega t + \phi),\qquad v(t) = -A\omega\sin(\omega t + \phi),\qquad a(t) = -A\omega^2\cos(\omega t+\phi) `
* card 5 — `$$A = \sqrt{x_0^2 + \left(\frac{v_0}{\omega}\right)^2},\qquad \phi = \operatorname{atan2}\!\left(-\frac{v_0}{\omega A},\`
* card 6 — `$$U = \tfrac{1}{2}kx^2,\qquad W_{\text{spring},A\to B} = -\tfrac{1}{2}k\,(x_B^2 - x_A^2)$$`
* card 7 — `$$E = \tfrac{1}{2}kx^2 + \tfrac{1}{2}mv^2 = \tfrac{1}{2}kA^2,\qquad |v| = \pm\sqrt{\frac{k}{m}\left(A^2 - x^2\right)},\q`
* card 10 — `$$I\ddot{\theta} = -mgd\sin\theta \;\Rightarrow\; \ddot{\theta}+\frac{mgd}{I}\theta = 0,\qquad T_{\text{phys}} = 2\pi\sq`
* card 11 — `$$\tau = -\kappa\theta,\qquad \ddot{\theta}+\frac{\kappa}{I}\theta = 0,\qquad T_{\text{tors}} = 2\pi\sqrt{\frac{I}{\kapp`
* card 12 — `$$m\ddot x + b\dot x + kx = 0,\qquad \alpha \equiv \frac{b}{2m},\qquad \omega_d = \sqrt{\omega_0^2-\alpha^2},\qquad x(t)`
* card 13 — `$$\dot E = -b\dot x^{\,2} \le 0,\qquad Q = \frac{m\omega_0}{b} = \frac{\sqrt{km}}{b}$$`
* card 14 — `$$m\ddot x + b\dot x + kx = F_0\sin(\omega t),\qquad A = \frac{F_0}{\sqrt{m^2(\omega^2-\omega_0^2)^2 + b^2\omega^2}},\qq`
* card 16 — `$$k_{\text{eff}} = k_1 + k_2 \;\;(\text{parallel}),\qquad k_{\text{eff}} = \frac{k_1k_2}{k_1+k_2} \;\;(\text{series})$$`
* card 17 — `$$mg(h+d) = \tfrac{1}{2}kd^2 \;\Rightarrow\; d = \frac{mg + \sqrt{m^2g^2 + 2kmgh}}{k}$$`
* card 18 — `$$v = \sqrt{2gR(1-\cos\theta)},\qquad T_{\text{string}} = mg(3-2\cos\theta)$$`
* card 19 — `$$v_{\text{top}}^2 = g(L-d),\qquad v_{\text{top}}^2 = g(4d-2L) \;\Rightarrow\; d = \tfrac{3}{5}L$$`
* card 20 — `$$\ln T = \ln C + \alpha_{\text{exp}}\ln k \quad\Longleftrightarrow\quad T = C\,k^{\alpha_{\text{exp}}}$$`
* card 21 — `$$\text{Euler: } x_{n+1}=x_n+v_n\Delta t,\quad v_{n+1}=v_n-\frac{k}{m}x_n\Delta t \qquad \text{Euler–Cromer: } v_{n+1}=v`

## Status-label gaps (contract: `project/docs/CONVENTIONS.md` §5)

`project/tools/check_status_labels.py --slug <slug>` reports the equation
cards below as carrying **no** status classification. Every equation must be
identifiable as one of: a fundamental law, a derived formula under stated
assumptions, an approximation valid only in a regime, a mathematical identity
used in a derivation, or a definition.

For each card: read the topic brief `project/docs/topics/<slug>.md` (its
equation catalogue names the status of every equation), then insert
`<p><strong>Status:</strong> LABEL (reason).</p>` as the **FIRST child** of
the card's `<div class="f-meta">` block.

* Never re-label a card that already has a status.
* Use the label wording the brief uses for that equation. The dialects in use
  are, for example, `\textbf{FUNDAMENTAL LAW}`, `**FUNDAMENTAL LAW**`,
  `[\text{DEFINITION}]`, `[\text{DEFINITION / DERIVED FORMULA UNDER ASSUMPTIONS}]`,
  `\text{[FUNDAMENTAL LAW: ...]}` and a table column reading
  `— (fundamental law)` / `— (definition)` / `— (mathematical identity)` /
  `— (empirical law)`. Match the dialect of THIS brief, not another topic's.
* Verify with
  `cd /Users/ayushman/02-Resources/Physics && .venv/bin/python -I project/tools/check_status_labels.py --slug <slug>`
  and report the final `gaps` count (it must be 0).
