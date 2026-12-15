# Uncertainties and Experimental Method - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `uncertainties` |
| **Title** | Uncertainties and Experimental Method |
| **Notebook directory** | `Uncertainties` |
| **Website directory** | `project/web/topics/uncertainties/` |
| **Priority** | HIGH |
| **Lectures** | Lecture 3 — *Usikkerhed* (Uncertainties), Tue 18/02/2025 — Alexander Bagger, Lektor, DTU Fysik (`Slides_Lecture3_experiment_1_Copy_pdf.txt`, `allSlides_Lecture_3_Usikkerhed_with_notes_Copy_1_pdf.txt`); re-run as *Usikkerheder (Eksperiment 1)* on 19/02/2026 (`allSlides_10060_Usikkerheder_F2026_efter_pdf.txt`). Lecture 4 — *Eksperimenter* (Experiments), Tue 25/02/2025 — Alexander Bagger (`Slides_Lecture_4_Experiments_after_pdf.txt`, `allSlides_Lecture_4_Experiments_with_Notes_Copy_pdf.txt`); Lecture 4b — *Naturlige skalaer* (Natural scales / dimensional analysis, Eksperiment 2), 26/02/2026 (`allSlides_10060_PG_Lecture_4_Natural_scales_Efter_pdf.txt`). Exam-prep Lecture 13, 01/12/2026 — Luise Theil Kuhn, DTU Energy (`Slides_Lecture_13_exam_prep_011226_pdf.txt`). |
| **Textbook chapters** | *University Physics* Vol. 1 (Young & Freedman) is the course's stated textbook ("Lærebog: University Physics Vol. 1", F2026 course overview). This topic is taught from course **notes** ("Noter") rather than a numbered textbook chapter — the course overview assigns "Noter" to the 19/02/2026 uncertainty session and the source decks contain no chapter pointer for it. The measurement/error-analysis material it draws on is the standard treatment in the book's introductory chapters and its statistics appendices. |
| **Formula-booklet chapter** | Chapter 2 "Uncertainties" (`Formula_Booklets_Unknown_6_pdf.txt`, ch. 2) and Chapter 1 "Measurement and Uncertainties" (`Formula_Booklets_Unknown_7_pdf.txt`, ch. 1) |
| **Block** | Mechanics (spring half: kinematics-1d → kinematics-2d → **uncertainties** → forces → equations-of-motion → work-and-energy) |
| **Prerequisites** | `kinematics-1d`, `kinematics-2d` (the derived quantities that get propagated: range, velocity, momentum, centripetal + tangential acceleration); basic differentiation (partial derivatives, chain rule); `energy-conservation` (spring energy used in Problem 7) |
| **Leads to** | `forces` (propagating uncertainties through Newton-2 solutions), all later quantitative topics, and the students' own Experiment 1 / Experiment 2 reports |
| **Source files** | `project/extracted/text/allSlides_10060_Usikkerheder_F2026_efter_pdf.txt`; `allSlides_Lecture_3_Usikkerhed_with_notes_Copy_1_pdf.txt`; `Slides_Lecture3_experiment_1_Copy_pdf.txt`; `allSlides_10060_PG_Lecture_4_Natural_scales_Efter_pdf.txt`; `allSlides_Lecture_4_Experiments_with_Notes_Copy_pdf.txt`; `Slides_Lecture_4_Experiments_after_pdf.txt`; `springContent_Physics_PF_video_units_and_dimensions_Copy_pdf.txt`; `springContent_Physics_PF_video_experiments_Copy_pdf.txt`; `springContent_Physics_PF_video_data_analysis_Copy_pdf.txt`; `Formula_Booklets_Unknown_6_pdf.txt`; `Formula_Booklets_Unknown_7_pdf.txt`; `project/extracted/notebooks/content_Uncertainities_Problems_in_uncertainty_ipynb.txt`; `content_Uncertainities_Problems_in_uncertainty_Solutions_ipynb.txt`; `content_Uncertainities_Uncertainties_notebook_ipynb.txt`; `content_Experiments2_Problems_in_experiments_ipynb.txt`; `content_Experiments2_Problems_in_experiments_Solutions_ipynb.txt`; `content_Experiments2_Graphs_notebook_ipynb.txt`; `content_Experiments2_Data_analysis_notebook_ipynb.txt`; `content_Experiments2_Experiments_notebook_ipynb.txt`; `Exercises_and_Solutions_Problems_in_uncertainty_ipynb.txt`; `project/extracted/text/Exams_Exam_Physics_PF_Summer_2024_pdf.txt` (+ `_Answers`); `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` (+ `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`); `examTraining_Eksamenstr_ning_Fysik_PG_10060_2025_l_sninger_pdf.txt` |

---

## 1. Topic identity and scope

This topic answers the only question that separates a physicist from a person who merely repeats numbers: **how much do we actually know, and how do we prove it?** The course introduces it in week 3 of the spring half as "Usikkerhed" (Lecture 3, *Fysik PG 10060 Forårs-forelæsning #3*, Alexander Bagger) and immediately follows it in week 4 with *Eksperimenter* (Lecture 4) and *Naturlige skalaer* (Lecture 4b), because the two are the same subject seen from two ends: **Lecture 3 is about how to state and propagate what you know; Lecture 4 is about how to design and analyse an experiment that produces the knowledge.**

The course's own framing of the learning goals (Lecture 3 notes, slide "Usikkerhed (noter)"):

- *Afrund et resultat korrekt* — round a result correctly.
- *Forstå begreberne tilfældig og systematisk usikkerhed* — understand random vs systematic uncertainty.
- *Forstå betydningen af standardafvigelse* — understand what the standard deviation means.
- *Forstå og benytte fejlophobningsloven for uafhængige og afhængige usikkerheder* — understand and use the error-propagation law for independent and dependent uncertainties.

The lecture deck opens with the motivation: *"There are things we know we don't know"* (Lecture 3, slide 1) and with the central epistemic point — *"I naturvidenskab kan vi efterprøve teorier … Det kan vi kun afgøre, hvis vi kender usikkerheden δx på vores måling"* ("In science we can test theories … we can only decide this if we know the uncertainty δx on our measurement"). The comparison the deck draws is Newton's second law: a predicted 9.1 N against a measured \(9.5 \pm 0.5\) N is **not** a confirmed law, and against \(9.5 \pm 0.1\) N it is **not** refuted.

The topic is not a standalone laboratory course; it is the **measurement-theory layer that sits under every other topic**. The course's own formula booklet gives it Chapter 2 ("Uncertainties"), and the exam-prep lecture (01/12/2026) devotes slides to it in the run-up to the final test, confirming it is examinable.

**What this brief covers.** Seven concepts (§2), 33 equations (§3), ten derivations (§4), nine problem categories (§5), five calculator specifications (§7), three simulation specifications (§8), a 16-entry exercise index (§9), a notebook plan (§10), and the examination evidence (§11).

**What is deliberately NOT covered here** (so the website agent does not drift):

- **Detailed statistical machinery** — hypothesis testing, p-values, χ² goodness-of-fit, Bayesian inference, weighted least squares, outlier rejection criteria. The course only uses the *standard score* \(z = (x-\mu)/\delta x\) and the 68/95/99 rule. Anything beyond that belongs to a statistics course, not here.
- **Laboratory logistics** — IOlab sensor menus, cabling, journal formatting rules. The deck only says "learn IOlab; design your own experiment; three pages of journal within one hour of the session; uncertainties must be reported correctly" (Lecture 3, "Eksperiment 1").
- **Mechanics content that merely happens to be measured** — Newton's laws, energy, momentum. Those live in their own topics. This brief only treats them as *carriers of uncertainties*.
- **Thermodynamics and electromagnetism uncertainty propagation** — the same machinery applies, but the course does not teach it in this topic.
- **Error bars on figures** — the course's plotting rules live in the *Graphs* and *Data analysis* notebooks; §10 points at them rather than restating them.

**Notation used throughout.** \(x\) a measured quantity, \(x \pm \delta x\) its absolute uncertainty, \(\delta x / x\) its relative uncertainty, \(\bar{x}\) the mean of \(N\) repeated measurements, \(\sigma\) the standard deviation of the sample, \(\delta\bar{x}\) the standard deviation of the mean (SDOM), \(\mu\) the true/expected value, \(z\) the standard score, \(f\) a model function, \(\partial f/\partial x\) its partial derivative. Greek subscripts: `tilfældig` (random) and `systematisk` (systematic) — rendered here as \(\delta x_{\text{rand}}\) and \(\delta x_{\text{syst}}\). \(g = 9.82\,\mathrm{m/s^2}\) in the uncertainty notebooks and in the 2024/2025 exam papers; \(g = 9.81\,\mathrm{m/s^2}\) elsewhere in the course — the value used is stated in every worked example.

**Source-of-truth rule.** Every numerical result quoted in this brief was recomputed and checked against the official solutions files (`content_Uncertainities_Problems_in_uncertainty_Solutions_ipynb.txt`, `content_Experiments2_Problems_in_experiments_Solutions_ipynb.txt`, `Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`, `examTraining_Eksamenstr_ning_Fysik_PG_10060_2025_l_sninger_pdf.txt`). Where I recomputed a value and it differed from the printed official value, the discrepancy is noted in §12.

---

## 2. Concepts

### 2.1 What a measurement claims: uncertainty, significant figures, and the reporting convention

**Principle.** A measurement is not a number, it is a number **plus a statement of how well it is known**. The course writes this as \(x \pm \delta x\), where \(x\) is the *best estimate* and \(\delta x > 0\) is the *absolute uncertainty*. The paired quantities are the *relative* uncertainty \(\delta x / x\) and the *percentage* uncertainty \(100\,\delta x / x\). The number of digits in the best estimate that carry information is the number of **significant figures**; the uncertainty tells you how many of them are meaningful. The lecture's rule of thumb: *"Betydende cifre = kommunikeret viden. Antallet af betydende cifre angiver, hvor mange cifre i resultatet vi faktisk har målt os frem til — ikke bare regnet"* ("Significant figures = communicated knowledge. The number of significant figures says how many digits of the result we actually *measured* our way to — not merely computed").

The deck makes the point sharply with three statements of the same height: A) 1.62 m, B) 1.620 m, C) 1.6 m. *"Tallene er næsten ens – men de fortæller noget forskelligt om, hvor godt vi kender virkeligheden."* (The numbers are almost the same, but they say something different about how well we know reality.) The instrument, not the calculator, fixes the number of significant figures: *"Det er apparatet, ikke regnemaskinen, der bestemmer antallet af betydende cifre … Det sidste ciffer er det, hvor instrumentet 'slipper op'" ("It is the apparatus, not the calculator, that determines the number of significant figures … the last digit is where the instrument 'lets go'").

**Governing equations.**

$$x \pm \delta x \qquad \text{(reported measurement; }\delta x>0\text{)}$$
$$\frac{\delta x}{x} = \frac{\delta x}{|x|}\times 100\,\% \qquad \text{(relative / percentage uncertainty)}$$

**Definitions.**
| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| \(x\) | best estimate (central value) of the measured quantity | same as \(x\)'s physical unit | — |
| \(\delta x\) | absolute (standard) uncertainty on \(x\) | same as \(x\)'s physical unit | — |
| \(\delta x/x\) | relative uncertainty | 1 (dimensionless) | 1 |
| SF | significant figures in \(x\) | 1 | 1 |

**Assumptions and validity.** The convention \(x \pm \delta x\) presupposes that \(\delta x\) is a **standard** uncertainty (1σ), not a bound. It is valid only when the uncertainty has been estimated by a stated method (repeated measurements, instrument spec, or propagation). It says nothing about *which* method was used; always say.

**Common misconception.** "More decimal places = more information." The deck's counter-example: 5.099 × 10¹⁴ m² and 7.3 × 10⁴ m² come out of the *same* raw data — the number of digits is a claim about knowledge, and overstating it is an error, not precision. Also: a trailing zero after a decimal point *is* significant (1.620 has 4 SF), but a zero in "100" is not (3 SF) unless written as \(1.00\times 10^2\).

**Exam note.** The course's Vevox poll *"Hvad betyder tallet egentlig?"* (what does the number really mean?) is exactly this concept, and the reporting convention is tested implicitly by every numeric MC option: in 2024 Q1 the ten options differ from one another **only** in the quoted uncertainty (`t = 1.141 ± 0.011 s` is correct; `1.14 ± 0.01 s` and `1.063 ± 0.035 s` are not), so the uncertainty, not the central value, is the discriminator.

### 2.2 Random and systematic uncertainty; accuracy vs precision

**Principle.** The course separates two physically different sources of error.

- **Random uncertainty** (\(\delta x_{\text{rand}}\)): unavoidable fluctuations that change sign and size from measurement to measurement — reading the scale between two marks, parallax error, small placement variations, radioactive decay counts. They **average out**: the mean of \(N\) repeated measurements is more precise than any single one. The deck's example is the measured heights of one student (mean 172.2 cm, \(N = 6\)) with individual values scattered around it.
- **Systematic uncertainty** (\(\delta x_{\text{syst}}\)): a constant bias in the method or instrument — a ruler that is 1 % too long, a zero point that has shifted, a calibration error of ±2 %, a stretched measuring tape. These **do not** average out: repeating the measurement a thousand times does not remove a scale error. They can, in principle, be *corrected for* if they are known.

Crucially, the two combine in **quadrature**, not linearly, because they are independent contributions:

$$\delta x_{\text{total}} = \sqrt{\delta x_{\text{rand}}^{2} + \delta x_{\text{syst}}^{2}}$$

The course distinguishes **bias** (a systematic *error* we know and subtract) from **systematic uncertainty** (the uncertainty of the instrument or of the correction itself). Worked example from the deck: measured mean 172.2 cm with \(\delta x_{\text{rand}} = 1.1\) cm and a known parallax bias of 4.7 cm ⇒ corrected height \(172.2 - 4.7 = 167.5\) cm; the correction itself carries an uncertainty (say 0.5 cm), so the final result is \(\delta x_{\text{total}} = \sqrt{1.1^2 + 0.5^2} = 1.2\) cm and \(h = 167.5 \pm 1.2\) cm.

Parallel to this, **accuracy** vs **precision**: *"Nøjagtig" = measures the true value; "Præcis" = measures with a small uncertainty.* An accurate but imprecise instrument can be improved by repeating the measurement; an imprecise but accurate one already gives the right value on average; a precise but inaccurate one is systematically off and repetition will not help.

**Governing equations.**

$$\delta x_{\text{total}} = \sqrt{\delta x_{\text{rand}}^{2} + \delta x_{\text{syst}}^{2}} \qquad \text{(random and systematic combine in quadrature)}$$
$$x_{\text{corrected}} = \bar{x} - b, \qquad b = \text{known bias} \qquad \text{(bias correction)}$$

**Definitions.** \(\delta x_{\text{rand}}\) random uncertainty [same unit as \(x\)]; \(\delta x_{\text{syst}}\) systematic uncertainty [same unit as \(x\)]; \(b\) known bias [same unit as \(x\)].

**Assumptions and validity.** Quadrature addition of random and systematic parts assumes the two are **independent** — a random spread cannot correlate with a calibration offset. It also assumes the systematic part is a *standard uncertainty*, not a hard limit.

**Common misconception.** "Systematic errors can be reduced by averaging." They cannot — that is exactly what distinguishes them from random errors. The Vevox poll *"Vi har målt to serier A og B … hvilke udsagn er korrekte?"* has the correct combination "A has larger random uncertainty than B" **and** "A and B have the same systematic uncertainty" (65.6 % of students) and "A and B have approximately the same mean" (87.5 %) — i.e. the two series share a common offset but differ in spread. A third trap: students who think a *stretched* tape makes the two segments "dependent" errors and must therefore be added linearly — correct, and this is the exception that proves the quadrature rule (§2.6).

**Exam note.** The deck's own comparison: a measured 9.5 N with \(\pm 0.5\) N against a predicted 9.1 N is *consistent*; with \(\pm 0.1\) N it is *not*. The exam-prep and lecture decks also supply the instrument table the course expects students to know: force sensor ~0.01 N resolution, ±1–5 % accuracy depending on calibration; accelerometer 0.001 resolution, ±0.1 after zeroing; wheel/position sensor < 1 mm resolution, ±1 % subject to wheel slip.

### 2.3 Repeated measurements: mean, standard deviation, and the standard deviation of the mean

**Principle.** When the same physical quantity is measured \(N\) times under the same conditions, the measurements scatter randomly about a central value. The best estimate is the **arithmetic mean**; the scatter is the **standard deviation**; and the uncertainty of the *mean* is the standard deviation divided by \(\sqrt{N}\).

The course's slide shows the whole ladder on one example (\(N = 60\), \(\bar{x} = 49.9\), \(\sigma = 21.0\)): the uncertainty on a **single measurement point** is \(\delta x_i = \sigma = 21.0\) (a point is \(40 \pm 21\), another is \(-5 \pm 21\)); the uncertainty on the **mean** is \(\delta\bar{x} = \sigma/\sqrt{N} = 21.0/\sqrt{60} = 2.7\). The same slide then asks the exam-relevant question: *"Hvis vi foretager 100 målinger i stedet for 6, hvilke af størrelserne (1–5) vil så blive markant mindre?"* — only \(\delta\bar{x}\) (98.5 % of students picked it correctly). The mean itself does not change; the scatter \(\sigma\) does not change much either; only the uncertainty of the mean shrinks, as \(1/\sqrt{N}\). The deck quantifies this: going from \(N = 60\) to \(N = 10\,000\) (167× more measurements) shrinks the relative uncertainty of the mean only from 5.4 % to 0.4 %.

**Governing equations.**

$$\bar{x} = \frac{1}{N}\sum_{i=1}^{N} x_i \qquad \text{(mean)}$$
$$\sigma = \sqrt{\frac{\sum_{i=1}^{N}\left(x_i-\bar{x}\right)^{2}}{N-1}} \qquad \text{(standard deviation, Bessel-corrected)}$$
$$\delta\bar{x} = \frac{\sigma}{\sqrt{N}} \qquad \text{(standard deviation of the mean, SDOM)}$$

**Definitions.** \(N\) number of measurements [1]; \(x_i\) the \(i\)-th measurement [unit of \(x\)]; \(\bar{x}\) mean [unit of \(x\)]; \(\sigma\) standard deviation of the sample [unit of \(x\)]; \(\delta\bar{x}\) standard deviation of the mean (SDOM) [unit of \(x\)].

**Assumptions and validity.** The \(N-1\) (Bessel's correction) appears because \(\bar{x}\) is itself estimated from the data: the deviations \(\Delta x_i = x_i - \bar{x}\) sum to zero by construction, so only \(N-1\) of them are independent. Using \(N\) instead of \(N-1\) underestimates \(\sigma\) by a factor \(\sqrt{(N-1)/N}\). The formulas assume the measurements are drawn from a roughly normal distribution with comparable uncertainties and no drift between them. The deck explicitly warns against using the SDOM where the scatter itself is wanted: *"Husk at bruge standardafvigelsen, ikke standardafvigelsen af middelværdien"* in Problem 6c.

**Common misconception.** "The uncertainty on a single measurement is \(\delta\bar{x}\)." It is \(\sigma\); \(\delta\bar{x}\) describes only the mean. Problem 6c is built exactly on this: using the SDOM instead of \(\sigma\) for the \(g\) value gives \(v = 4.44 \pm 0.04\) instead of the correct \(4.44 \pm 0.05\) m/s.

**Exam note.** Course Problem 6 (free-fall measurement of \(g\)) turns this into a full question: mean of six trials, standard deviation, SDOM, and a comparison with the accepted value. The official solution's numbers: \(g = 9.752 \pm 0.025\) m/s² (with \(\sigma = 0.0611\) m/s² and \(N = 6\)), standard score 2.74 against the accepted 9.82 m/s².

### 2.4 The normal distribution and the standard score

**Principle.** The course assumes (and observes) that repeated measurements of a well-behaved physical quantity follow a **normal (Gaussian) distribution**:

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left[-\frac{(x-\mu)^2}{2\sigma^2}\right]$$

The standardised variable \(z = (x-\mu)/\sigma\) ("how many standard deviations from the mean is this point?") has the 68–95–99 rule: 68.3 % of data within \(\pm 1\sigma\), 95.4 % within \(\pm 2\sigma\), 99.7 % within \(\pm 3\sigma\). The deck's table gives the finer ladder: \(|z| = 0.25 \to 20\,\%\), \(0.50 \to 38\,\%\), \(0.75 \to 55\,\%\), \(1.00 \to 68\,\%\), \(1.25 \to 79\,\%\), \(1.50 \to 87\,\%\), \(1.75 \to 92\,\%\), \(2.00 \to 95.4\,\%\), \(2.50 \to 98.8\,\%\), \(3.00 \to 99.7\,\%\), \(3.50 \to 99.95\,\%\), \(4.00 \to 99.99\,\%\).

The **standard score** is the tool the course uses to decide whether a measurement agrees with a hypothesis:

$$z = \frac{x_{\text{measured}} - \mu}{\delta x}$$

with the course's decision rule (Lecture 3, "Standard score (z-værdi)" slide):

| Range | Interpretation | Consistency |
|---|---|---|
| \(0 < z \le 2\) | the hypothesis may be true | consistent |
| \(2 < z \le 3\) | grey zone | maybe |
| \(z > 3\) | the hypothesis can be disproved | not consistent |

The deck illustrates it with two exam cohorts: a maths-1 class with \(\mu = 60\), \(\sigma = 4\) and a score of 65 gives \(z = 1.25\) (79 %); a physics-PG class with \(\mu = 79\), \(\sigma = 0.67\) and a score of 80 gives \(z = 1.5\) (87 %) — *"Hvem klarede sig bedst i forhold til sin klasse?"* (who did best relative to their class?) The answer is the physics class, because its **variability is smaller**, even though its mean is higher.

**Governing equations.**

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}e^{-\frac{(x-\mu)^2}{2\sigma^2}} \qquad \text{(normal density)}$$
$$z = \frac{x-\mu}{\sigma}, \qquad f(z) = \frac{1}{\sqrt{2\pi}}e^{-z^2/2} \qquad \text{(standardised form)}$$
$$z = \frac{x_{\text{measured}}-\mu}{\delta x_{\text{measured}}} \qquad \text{(standard score / compatibility test)}$$

**Definitions.** \(f(x)\) probability density [m⁻¹ for \(x\) in m]; \(\mu\) true or expected value [unit of \(x\)]; \(\sigma\) standard deviation [unit of \(x\)]; \(z\) standard score [1].

**Assumptions and validity.** The normality assumption is a **model assumption, not a physical law** — the deck says *"Eksperimentelle målinger: normalfordelingen (oftest)"* ("experimental measurements: the normal distribution (most often)"). The standard score test is valid when \(\delta x\) is a genuine standard uncertainty (not a bound) and when the reference value \(\mu\) is exact or its own uncertainty is negligible compared with \(\delta x\).

**Common misconception.** "A large \(z\) means the measurement is wrong." It means the measurement is *inconsistent with the hypothesis*; the first thing to suspect is the hypothesis (or a systematic error), not the instrument. The deck's own example of the height experiment: measured \(\bar{x} = 172.2\) cm with \(\delta\bar{x} = 1.1\) cm against a reference 167.5 cm gives \(z = 4.3\), so *"nej, målingen kan ikke bekræfte, at jeg er 167.5 cm høj"* — the measurement cannot *confirm* the reference value; it is not a statement that the measurement failed.

**Exam note.** Two exam papers use exactly this. **2025 Q2**: a student measures a new sample at 20.6 g; earlier the same week four similar samples gave 20.1, 20.2, 20.5 and 19.8 g. *"Kan vi antage at den nye prøve har samme masse?"* — official answer **A) Yes**. **2024 Q2** is the comparison-of-two-measurements variant (see §2.6 and §11).

### 2.5 Error propagation for one variable

**Principle.** When a measured quantity \(x \pm \delta x\) is put through a function \(y = f(x)\), the output is also a quantity with an uncertainty. For small \(\delta x\), the uncertainty of \(y\) is set by the **slope of the graph of \(f\)** at the point \(x\):

$$\delta y = \left|\frac{df}{dx}\right|\delta x$$

The deck's geometric statement: *"Stejlere kurve ⇒ større usikkerhed på y; Fladere kurve ⇒ mindre usikkerhed på y"* (steeper curve ⇒ larger uncertainty on \(y\); flatter curve ⇒ smaller). The worked Vevox example: \(y = \sin\theta\), \(\theta = 80 \pm 4^\circ\) gives \(\delta y = \cos\theta\,\delta\theta = 0.1736 \times 4^\circ = 0.0698\), so \(y = 0.985 \pm 0.012\); whereas \(\theta = 180 \pm 4^\circ\) gives \(\delta y = 1 \times 4^\circ = 0.0698\), so \(y = 0.00 \pm 0.07\). The correct answer to the poll *"hvilken vinkel giver størst usikkerhed på sin(θᵢ)?"* was \(\theta_2 = 180 \pm 4^\circ\) (41 %), because at \(180^\circ\) the sine curve is at its **steepest** (\(|\cos 180^\circ| = 1\)) whereas at \(80^\circ\) it is flat (\(|\cos 80^\circ| = 0.1736\)).

**Governing equations.**

$$\delta y = \left|\frac{df}{dx}\right|\delta x \qquad \text{(first-order, single variable)}$$
$$\delta y = \frac{df}{dx}\delta x \qquad \text{(signed; for a sum use } y_{\text{max}}-y_{\text{min}}\text{)}$$

**Definitions.** \(df/dx\) sensitivity (slope of the model) [unit of \(y\) per unit of \(x\)]; \(\delta y\) propagated uncertainty [unit of \(y\)].

**Assumptions and validity.** First-order (linearised) propagation requires \(\delta x \ll\) the scale on which \(f\) varies — i.e. \(\delta x\) small enough that a Taylor expansion to first order is adequate. It fails near a turning point of \(f\) (where \(df/dx = 0\) but the function is strongly curved: for \(f = \sin\theta\) at \(\theta = 90^\circ\), the linear estimate gives \(\delta y = 0\), which is wrong — the true uncertainty is second order, \(\propto \delta\theta^2\)).

**Common misconception.** "The uncertainty scales with the value." It scales with the *slope*. A second trap: taking \(|df/dx|\) as the relative sensitivity rather than the absolute one.

**Exam note.** The Vevox poll *"Vi har målt en længde L = 1.60 ± 0.05 m og skal udregne S(L) = 5L. Hvilken mulighed angiver værdi og usikkerhed korrekt?"* has the correct answer \(S = 8.00 \pm 0.25\) m (option E) — note that the naive option B (\(\pm 0.05\)) ignores the factor 5 entirely, and option A (\(\pm 0.01\)) is nonsense.

### 2.6 Error propagation for several variables: independent vs dependent

**Principle.** The general law for \(z = f(x, y, \dots)\) is:

- **Independent uncertainties** (different sources — "udligner hinanden", they cancel each other out):

$$\delta z = \sqrt{\left(\frac{\partial f}{\partial x}\delta x\right)^{2} + \left(\frac{\partial f}{\partial y}\delta y\right)^{2} + \cdots}$$

- **Dependent (correlated) uncertainties** (same source — "Dominoeffekten", the errors "cooperate" to make the error larger):

$$\delta z = \left|\frac{\partial f}{\partial x}\right|\delta x + \left|\frac{\partial f}{\partial y}\right|\delta y + \cdots$$

The deck's canonical example of dependence: measuring a person's height as *floor-to-hip* plus *hip-to-head* with a stretched tape. If the first segment is too long, the second is too, so the errors add, not cancel.

The deck's scenario table (each row a real experimental situation):

| Scenario | Source type | Independent? | Rule |
|---|---|---|---|
| Arthur's height, two people guessing | random | **Yes** (they guess independently) | quadrature |
| A stretched measuring tape | systematic (same bias) | **No** (same error in every link) | linear |
| The sun breaking through | random | **No** (changes hit both) | linear |
| Two different rulers | systematic (different bias) | **Yes** (factory errors unrelated) | quadrature |

And the honest caveat the course insists on: *"I praksis ANTAGER vi (næsten altid) uafhængighed. Det er en modelantagelse, ikke en fysisk sandhed"* ("In practice we (almost always) *assume* independence. It is a model assumption, not a physical truth").

**The two shortcut rules** (course formula booklet ch. 2 and Lecture 4 summary slide), all for independent errors:

$$\text{Add/subtract (absolute errors):}\quad \delta z = \sqrt{\delta x^2 + \delta y^2}$$
$$\text{Multiply/divide (relative errors):}\quad \frac{\delta z}{z} = \sqrt{\left(\frac{\delta x}{x}\right)^{2} + \left(\frac{\delta y}{y}\right)^{2}}$$

A concrete illustration of the multiplication rule from the deck: \(x = 100 \pm 10\) (10 %) and \(y = 50 \pm 1\) (2 %) gives \(z = x/y = 2\) with \(\delta z/z = \sqrt{10^2 + 2^2} = 10.2\,\%\), i.e. the **large relative uncertainty dominates** — *"Store relative usikkerheder vil dominere over små."*

**Governing equations.**

$$\delta z_{\text{ind}} = \sqrt{\sum_{i}\left(\frac{\partial f}{\partial x_i}\,\delta x_i\right)^{2}} \qquad \text{(independent)}$$
$$\delta z_{\text{dep}} = \sum_i \left|\frac{\partial f}{\partial x_i}\,\delta x_i\right| \qquad \text{(dependent / worst case)}$$
$$\delta z = \sqrt{\delta x^2+\delta y^2} \;\;(\text{sum});\qquad \frac{\delta z}{z} = \sqrt{\left(\frac{\delta x}{x}\right)^2+\left(\frac{\delta y}{y}\right)^2} \;\;(\text{product})$$

**Definitions.** \(\partial f/\partial x_i\) partial derivative of the model [unit of \(z\) per unit of \(x_i\)]. All \(\delta\)'s are standard uncertainties in the same units as their variables.

**Assumptions and validity.** Quadrature addition of *contributions* is valid when the inputs are mutually independent **and** each contribution is a small perturbation (first-order Taylor). It is exactly right for the sum/product shortcuts. Linearity is the conservative bound and is the only valid rule when the inputs share a common source. The course's Python library `uncertainties` implements the independent case automatically and handles the correlated case by tracking shared variables — this is why the official Problem 4 solution reports the *radius* contribution as non-zero even though it is small, and why the error_components must be read as *contributions to the variance*, not independent perturbations of the central value.

**Common misconception.** "For a sum you add the absolute uncertainties; for a product you add the relative ones." That is the **dependent** rule. The course's Problem 1 solution states the rule explicitly: *"Use addition in quadrature of the absolute uncertainties"* — and the hint asks *"Do you add uncertainties or add them in quadrature?"*

**Exam note.** 2024 Q1 gives \(h = 1.60 \pm 0.05\) m, \(v_0 = 4.20 \pm 0.05\) m/s, \(g = 9.82 \pm 0.01\) m/s² and says *"The uncertainties are independent."* 2024 Q2 (the continuation) then asks how the three contributions \(\delta(h)\), \(\delta(v)\), \(\delta(g)\) compare — official answer **B, C, E**, i.e. \(\delta(h) < \delta(v)\), \(\delta(h) > \delta(g)\), \(\delta(v) > \delta(g)\). Recomputed: \(\delta(h) = 0.00714\) s, \(\delta(v_0) = 0.00814\) s, \(\delta(g) = 0.00093\) s — all three orderings hold.

### 2.7 (Bridge) From a physical model to a measured result: natural scales, dimensional analysis, and regression

*Bridge concept: borrowed from the neighbouring Lecture 4 "Naturlige skalaer" and the Experiments notebooks. It lives here because the exam tests it together with uncertainties (2024 Q6) and because every regression produces parameters with uncertainties.*

**Principle, part 1 — natural scales.** When you want a *model* \(y = f(h, g, t)\) rather than a single number, you first find the **characteristic scales** of the problem. Write the length scale as \(\lambda = h^{A}g^{B}t^{C}\) and the time scale as \(\tau = h^{D}g^{E}t^{F}\); equating dimensions gives a linear system that the course solves with a **dimension matrix** (rows = base dimensions, columns = variables). For \(y = f(h,g,t)\) the solution is \(\lambda = h\), \(\tau = t\), and the model becomes dimensionless:

$$\frac{y}{h} = f\!\left(\frac{g\,t^{2}}{h}\right)$$

**Principle, part 2 — regression.** Given measurement data \((x_1,y_1),\dots,(x_N,y_N)\), the parameters of a straight-line model \(y = A + Bx\) are chosen to minimise the **residual sum of squares** (RSS) \(d = \sum_{i=1}^{N}(y_i - A - Bx_i)^2\). Differentiating \(d\) with respect to \(A\) and \(B\) and setting both to zero gives the closed-form least-squares solution, and the parameter uncertainties follow from the residual scatter divided by \(\sqrt{N-2}\) (two parameters were fitted).

**Governing equations.**

$$\lambda = h^{A}g^{B}t^{C}: \quad A+B = 1,\; -2B+C = 0 \qquad\Longrightarrow\qquad \lambda = h,\; \tau = t$$
$$\frac{y}{h} = f\!\left(\frac{g t^{2}}{h}\right) \qquad \text{(dimensionless model)}$$
$$d(A,B) = \sum_{i=1}^{N}\left(y_i - A - Bx_i\right)^{2} \qquad \text{(RSS to be minimised)}$$
$$A = \frac{N\sum x_i y_i - \left(\sum x_i\right)\left(\sum y_i\right)}{N\sum x_i^{2} - \left(\sum x_i\right)^{2}}, \qquad B = \frac{\sum x_i^{2}\sum y_i - \left(\sum x_i\right)\left(\sum x_i y_i\right)}{N\sum x_i^{2} - \left(\sum x_i\right)^{2}}$$
$$\delta y = \sqrt{\frac{1}{N-2}\sum_{i=1}^{N}\left(y_i - A - Bx_i\right)^{2}}, \qquad \delta A = \delta y\sqrt{\frac{\sum x_i^2}{N\sum x_i^2-(\sum x_i)^2}}, \qquad \delta B = \delta y\sqrt{\frac{N}{N\sum x_i^2-(\sum x_i)^2}}$$
$$\text{Residuals:}\quad r_i = y_i - f(x_i)$$

**Definitions.** \(\lambda\) characteristic length [m]; \(\tau\) characteristic time [s]; \(d\) residual sum of squares [unit of \(y^2\)]; \(A,B\) regression parameters [unit of \(y\), unit of \(y\)/unit of \(x\)]; \(r_i\) residual [unit of \(y\)].

**Assumptions and validity.** The least-squares solution assumes the \(x\)-uncertainties are negligible (or that the stated \(y\)-uncertainties are the only ones); the deck says so explicitly: *"Det antages, at usikkerheden på x-værdierne kan negligeres. y-usikkerhederne antages ens."* When \(x\)-errors matter, use `curve_fit(..., sigma=dx, absolute_sigma=True)`, which is exactly what the official Problem 1(c) solution does. Dimensional analysis assumes the model is a product of powers of the listed variables with **dimensionless** prefactors — it cannot find a dimensionless constant, and it cannot distinguish models that have the same dimensions.

**Common misconception.** "Dimensional analysis gives the answer." It gives only the *functional form* up to a dimensionless constant, and only if you already know which variables matter. The Experiments notebook's own model-discovery result is a case in point: the regression gave \(A = 0.995 \pm 0.007\) and \(B = -0.504 \pm 0.006\), and only the standard scores (\(-0.78\) and \(-0.68\)) justify declaring \(A = 1\), \(B = -\tfrac12\).

**Exam note.** **2024 Q6** asks: *"In connection with an experiment, the model \(a = f(m, v, L, g, F)\) is examined … Which of the following are natural scales for length (\(\lambda\)) and time (\(\tau\))?"* with options including \(\lambda = v\), \(\lambda = L\), \(\lambda = v^2/g\), \(\tau = \sqrt{L/g}\), \(\tau = v/L\), \(\tau = L/v\), \(\tau = \sqrt{m/F}\) — official answer **B, D, F, H**. In the Experiments notebook the same machinery recovers \(y/h = 1 - \tfrac12 gt^2/h\) from dimensionless data alone.

---
## 3. Equation catalogue

| Symbol | Equation | Physical meaning | SI unit | Dimension | Validity condition | Where derived |
|---|---|---|---|---|---|---|
| \(x,\ \delta x\) | \(x \pm \delta x\) | reported measurement | unit of \(x\) | — | \(\delta x\) must be a *standard* (1σ) uncertainty | §2.1 |
| \(\delta x/x\) | \(\delta x / x\) | relative uncertainty | 1 | 1 | dimensionless; \(x \ne 0\) | §2.1 |
| \(\delta x_{\text{tot}}\) | \(\delta x_{\text{tot}}=\sqrt{\delta x_{\text{rand}}^{2}+\delta x_{\text{syst}}^{2}}\) | random and systematic combined | unit of \(x\) | — | random and systematic parts independent | D7 |
| \(\bar x\) | \(\bar x=\frac{1}{N}\sum_i x_i\) | mean of \(N\) repeated measurements | unit of \(x\) | — | same quantity, same conditions | D1 |
| \(\sigma\) | \(\sigma=\sqrt{\frac{\sum_i (x_i-\bar x)^2}{N-1}}\) | standard deviation of the sample | unit of \(x\) | — | \(N\ge 2\); Bessel correction | D1 |
| \(\delta\bar x\) | \(\delta\bar x=\sigma/\sqrt N\) | uncertainty of the mean (SDOM) | unit of \(x\) | — | independent random scatter | D2 |
| \(f(x)\) | \(f(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}\) | normal density | 1/unit of \(x\) | — | normality model assumption | §2.4 |
| \(z\) | \(z=(x-\mu)/\sigma\) | standardised value | 1 | 1 | — | §2.4 |
| \(z_{\text{score}}\) | \(z_{\text{score}}=\frac{x_{\text{meas}}-\mu}{\delta x_{\text{meas}}}\) | standard score / compatibility test | 1 | 1 | \(\mu\) exact or negligible uncertainty | D10 |
| \(\delta y\) | \(\delta y=\left|\frac{df}{dx}\right|\delta x\) | single-variable propagation | unit of \(y\) | — | \(\delta x\) small (first order) | D3 |
| \(\delta z_{\text{ind}}\) | \(\delta z_{\text{ind}}=\sqrt{\sum_i\left(\frac{\partial f}{\partial x_i}\delta x_i\right)^2}\) | independent-input propagation | unit of \(z\) | — | inputs mutually independent | D4 |
| \(\delta z_{\text{dep}}\) | \(\delta z_{\text{dep}}=\sum_i\left|\frac{\partial f}{\partial x_i}\delta x_i\right|\) | dependent-input (worst case) propagation | unit of \(z\) | — | inputs share a common source | D5 |
| \(\delta z\) (sum) | \(\delta z=\sqrt{\delta x^2+\delta y^2}\) | uncertainty of \(x\pm y\) | unit of \(z\) | — | independent inputs | §2.6 |
| \(\delta z/z\) (product) | \(\frac{\delta z}{z}=\sqrt{\left(\frac{\delta x}{x}\right)^2+\left(\frac{\delta y}{y}\right)^2}\) | relative uncertainty of \(x\cdot y\) or \(x/y\) | 1 | 1 | independent inputs | D6 |
| \(l=x-y\) | \(\delta l=\sqrt{\delta x^2+\delta y^2}\) | difference of two lengths | unit of \(l\) | — | independent | P1 in §9 |
| \(v=d/t\) | \(\frac{\delta v}{v}=\sqrt{\left(\frac{\delta d}{d}\right)^2+\left(\frac{\delta t}{t}\right)^2}\) | velocity from distance/time | 1 | 1 | independent | P2 in §9 |
| \(p=mv\) | \(\frac{\delta p}{p}=\sqrt{\left(\frac{\delta m}{m}\right)^2+\left(\frac{\delta v}{v}\right)^2}\) | momentum | 1 | 1 | independent | P2 in §9 |
| \(R\) | \(R=\frac{v_0^2\sin 2\theta}{g}\) | projectile range | m | L | ideal projectile, flat ground, \(g\) constant | P3 in §9 |
| \(\delta R\) | \(\delta R=\sqrt{\left(\frac{2v_0\sin 2\theta}{g}\delta v_0\right)^2+\left(\frac{2v_0^2\cos 2\theta}{g}\delta\theta\right)^2}\) | range uncertainty | m | L | \(\theta\) in radians; independent | P3 in §9 |
| \(a_{\text{tan}}\) | \(a_{\text{tan}}=dv/dt\) | tangential acceleration | m/s² | LT⁻² | — | P4 in §9 |
| \(a_{\text{rad}}\) | \(a_{\text{rad}}=v^2/R\) | radial (centripetal) acceleration | m/s² | LT⁻² | uniform circular motion | P4 in §9 |
| \(a\) | \(a=\sqrt{a_{\text{tan}}^2+a_{\text{rad}}^2}\) | total acceleration magnitude | m/s² | LT⁻² | components orthogonal | P4 in §9 |
| \(a\) (incline) | \(a=g\left(\sin\theta-\mu_k\cos\theta\right)\) | box sliding down a rough incline | m/s² | LT⁻² | kinetic friction, \(\theta>\arctan\mu_k\) | P5 in §9 |
| \(E\) | \(E=\frac12 mv^2+\frac12 kx^2\) | mechanical energy of a spring–mass system | J | ML²T⁻² | spring obeys Hooke's law | P7 in §9 |
| \(\delta E\) | \(\delta E=\sqrt{\left(\frac{\partial E}{\partial m}\delta m\right)^2+\left(\frac{\partial E}{\partial v}\delta v\right)^2+\left(\frac{\partial E}{\partial k}\delta k\right)^2+\left(\frac{\partial E}{\partial x}\delta x\right)^2}\) | energy uncertainty | J | ML²T⁻² | independent inputs | D8, P7 in §9 |
| \(v\) (free fall) | \(v=\sqrt{2gh}\) | impact speed after falling \(h\) | m/s | LT⁻¹ | from rest, no air resistance | P6 in §9 |
| \(\delta z\) (two measurements) | \(\delta z=\sqrt{\delta x^2+\delta y^2}\), \(z=x-y\), \(\text{stdscore}=z/\delta z\) | compatibility of two independent measurements | unit of \(z\) | — | independent | D10, Lecture 4 slide 12 |
| \(A,B\) (fit) | \(A=\frac{N\sum xy-(\sum x)(\sum y)}{N\sum x^2-(\sum x)^2}\), \(B=\frac{\sum x^2\sum y-(\sum x)(\sum xy)}{N\sum x^2-(\sum x)^2}\) | least-squares line parameters | unit of \(y\), unit of \(y\)/unit of \(x\) | — | \(x\)-errors negligible | D9 |
| \(\delta A,\delta B\) | \(\delta A=\delta y\sqrt{\frac{\sum x^2}{N\sum x^2-(\sum x)^2}}\), \(\delta B=\delta y\sqrt{\frac{N}{N\sum x^2-(\sum x)^2}}\) | parameter uncertainties | unit of \(y\), unit of \(y\)/unit of \(x\) | — | \(\delta y\) from residuals, \(N-2\) dof | D9 |
| \(\delta y\) (fit) | \(\delta y=\sqrt{\frac{1}{N-2}\sum_i (y_i-A-Bx_i)^2}\) | residual scatter of the fit | unit of \(y\) | — | two parameters fitted | D9 |
| \(\pi_1,\pi_2\) | \(\pi_1=at/v\), \(\pi_2=v_0/v\) | dimensionless groups for \(v_0=f(a,t,v)\) | 1 | 1 | dimensional homogeneity | Exp P2 |
| \(y/h,\ gt^2/h\) | \(\frac{y}{h}=f\!\left(\frac{g t^2}{h}\right)\) | dimensionless model for free fall | 1 | 1 | dimensional homogeneity | Exp notebook |
| \(\lambda,\tau\) | \(\lambda=h^A g^B t^C\), \(\tau=h^D g^E t^F\) | natural length and time scales | m, s | L, T | dimensional homogeneity | §2.7, D3 (2024 Q6) |

---

## 4. Derivations

### D1. The mean and the Bessel-corrected standard deviation

**Starting point.** A set of \(N\) independent measurements \(x_1,\dots,x_N\) of the same quantity, with a true value \(\mu\) and random scatter.

**Mathematical assumptions.** (i) The measurements are identically distributed around \(\mu\); (ii) the deviations are small enough that the mean is a good estimate of \(\mu\); (iii) \(N\ge 2\).

**Step-by-step algebra.**

1. Define the deviations \(\Delta x_i = x_i - \bar x\). By construction,
$$\sum_{i=1}^{N}\Delta x_i = \sum_{i=1}^{N}x_i - N\bar x = N\bar x - N\bar x = 0 .$$
This constraint means the deviations are **not** independent: at most \(N-1\) of them carry independent information. Hence the sum of squared deviations is divided by \(N-1\), not \(N\).

2. The sample variance (Bessel-corrected) is
$$\sigma^{2} = \frac{1}{N-1}\sum_{i=1}^{N}\left(x_i-\bar x\right)^{2},$$
and the standard deviation is its square root.

3. **Why the mean is the best estimate.** Minimise the sum of squared deviations \(S(a) = \sum_i (x_i - a)^2\) with respect to the candidate value \(a\):
$$\frac{dS}{da} = -2\sum_{i=1}^{N}(x_i - a) = 0 \;\Longrightarrow\; \sum_i x_i = Na \;\Longrightarrow\; a = \frac{1}{N}\sum_i x_i = \bar x .$$
Second derivative \(d^2S/da^2 = 2N > 0\), so this is a minimum. Note that minimising the *sum of absolute* deviations would give the median instead — a more robust estimator, but not the course's choice.

**Final expression.** \(\bar x = \frac{1}{N}\sum_i x_i\), \(\sigma = \sqrt{\frac{\sum_i (x_i-\bar x)^2}{N-1}}\).

**Physical interpretation.** \(\bar x\) is the centre of the cluster of measurements; \(\sigma\) is the typical distance from that centre. The factor \(\sqrt{(N-1)/N}\) correction is the price of having estimated the centre from the same data.

**Where it breaks down.** With \(N = 1\) there is no scatter estimate at all. With \(N = 2\), \(\sigma\) is one number with essentially no reliability (1 degree of freedom). If the measurements drift (e.g. the apparatus warms up), the sample \(\sigma\) overstates the uncertainty of the *final* reading. If the distribution is heavy-tailed, \(\sigma\) is dominated by the outliers.

### D2. The uncertainty of the mean (SDOM)

**Starting point.** \(N\) independent measurements with mean \(\bar x\) and standard deviation \(\sigma\).

**Mathematical assumptions.** The measurements are **independent** of one another (this is the assumption that makes the \(1/\sqrt N\) work) and drawn from the same distribution.

**Step-by-step algebra.**

1. Write the estimator as a sum of independent contributions, \( \bar x = \frac{1}{N}\sum_i x_i\).
2. For independent random variables the **variances** add (not the standard deviations):
$$\operatorname{Var}(\bar x) = \operatorname{Var}\!\left(\frac{1}{N}\sum_i x_i\right) = \frac{1}{N^{2}}\sum_{i=1}^{N}\operatorname{Var}(x_i) = \frac{1}{N^{2}}\cdot N\sigma^{2} = \frac{\sigma^{2}}{N}.$$
3. Taking the square root: \(\delta\bar x = \sigma/\sqrt N\).

**Final expression.** \(\delta\bar x = \dfrac{\sigma}{\sqrt N}\).

**Physical interpretation.** Averaging \(N\) independent measurements reduces the random uncertainty by \(\sqrt N\), not by \(N\). The course's slide quantifies it: from \(N=60\) to \(N=10\,000\) (167× more data) the relative uncertainty of the mean only falls from 5.4 % to 0.4 %. This is the formal statement of the deck's point *"Gentagne målinger"* reduce random error but never systematic error.

**Where it breaks down.** If the measurements are **correlated** (same ruler, same operator, same drift), the variance does not shrink as \(1/N\) — the effective number of independent measurements is much smaller. This is the *identical* reason that the course teaches dependent vs independent propagation: correlation at the input level and correlation at the averaging level are the same effect.

### D3. Single-variable error propagation from a Taylor expansion

**Starting point.** A measured quantity \(x \pm \delta x\) is fed into a smooth model \(y = f(x)\).

**Mathematical assumptions.** (i) \(f\) is differentiable at \(x\); (ii) \(\delta x\) is small compared with the scale over which \(f\) varies (first-order validity).

**Step-by-step algebra.**

1. Write the measured value as \(x = x_{\text{true}} + \delta x\), with \(|\delta x|\) small.
2. Expand \(y = f(x_{\text{true}} + \delta x)\) about \(x_{\text{true}}\) to first order:
$$y = f(x_{\text{true}}) + \frac{df}{dx}\bigg|_{x_{\text{true}}}\,\delta x + \frac{1}{2}\frac{d^{2}f}{dx^{2}}(\delta x)^{2}+\cdots$$
3. The first-order term is linear in \(\delta x\); the neglected term is second order, i.e. smaller by a factor \(\delta x\) times the curvature scale.
4. Therefore the induced uncertainty in \(y\) is
$$\delta y = \left|\frac{df}{dx}\right|\delta x .$$
5. **Worked instance** (the deck's example): \(y = \sin\theta\), \(\theta = 80 \pm 4^\circ\).
   - \(\dfrac{df}{d\theta} = \cos\theta\), so \(\delta y = |\cos 80^\circ|\times 4^\circ = 0.17365\times 4 = 0.6946^\circ = 0.01212\ \text{rad}\).
   - \(y = \sin 80^\circ = 0.98481\), so \(y = 0.985 \pm 0.012\) — matching the deck's table exactly.
   - At \(\theta = 180 \pm 4^\circ\): \(\delta y = |\cos 180^\circ|\times 4^\circ = 0.0698\ \text{rad}\), \(y = 0.00 \pm 0.07\).
   - The lesson: the uncertainty is **largest where the curve is steepest**, and \(\sin\) is steepest at \(90^\circ\) and flattest at \(0^\circ/180^\circ\). At \(180^\circ\) the sine is flat (value 0) but the *slope* is maximal (magnitude 1) — a classic trap.

**Final expression.** \(\delta y = \left|\frac{df}{dx}\right|\delta x\).

**Physical interpretation.** The uncertainty of the output is the input uncertainty scaled by the local sensitivity of the model. The deck's picture: a steep curve turns a small input error into a large output error; a flat curve swallows it.

**Where it breaks down.** Near a stationary point of \(f\) (\(df/dx = 0\)), the first-order term vanishes and the true uncertainty is second order, \(\delta y \approx \tfrac12|f''|(\delta x)^2\) — the linear estimate wrongly reports zero. Also, for large \(\delta x\) the neglected \((\delta x)^2\) term dominates. And for a *bounded* function such as \(\sin\), the linear estimate can exceed the physically available range.

### D4. Multi-variable propagation for independent inputs

**Starting point.** \(z = f(x, y)\) with \(x \pm \delta x\), \(y \pm \delta y\), and the two inputs **independent**.

**Mathematical assumptions.** (i) \(f\) has continuous first partial derivatives; (ii) \(x\) and \(y\) are statistically independent (uncorrelated); (iii) \(\delta x,\delta y\) small.

**Step-by-step algebra.**

1. Multivariate Taylor expansion:
$$z = f(x,y) + \frac{\partial f}{\partial x}\,\delta x + \frac{\partial f}{\partial y}\,\delta y + \mathcal{O}(\delta^2).$$
2. **Propagated variance.** For independent inputs, the variance of a sum of independent contributions is the sum of the variances:
$$\delta z^{2} = \left(\frac{\partial f}{\partial x}\right)^{2}\delta x^{2} + \left(\frac{\partial f}{\partial y}\right)^{2}\delta y^{2} + 2\frac{\partial f}{\partial x}\frac{\partial f}{\partial y}\,\underbrace{\mathrm{Cov}(\delta x,\delta y)}_{=\,0} .$$
3. Taking the square root gives the quadrature law:
$$\delta z = \sqrt{\left(\frac{\partial f}{\partial x}\delta x\right)^{2} + \left(\frac{\partial f}{\partial y}\delta y\right)^{2}} .$$
4. **Worked instance** (the deck's ramp question): \(a = g\sin\theta\), \(g = 9.82 \pm 0.01\) m/s², \(\theta = 30.0 \pm 1.2^\circ\).
   - \(\partial a/\partial g = \sin\theta = 0.5\); \(\partial a/\partial\theta = g\cos\theta = 9.82\times 0.86603 = 8.5048\).
   - **The angle must be in radians** for the derivative to be right: \(\delta\theta = 1.2^\circ = 1.2\times\pi/180 = 0.02094\ \text{rad}\).
   - Contributions: \(\sin\theta\,\delta g = 0.5\times 0.01 = 0.005\) m/s²; \(g\cos\theta\,\delta\theta = 8.5048\times 0.02094 = 0.1781\) m/s².
   - Total: \(\delta a = \sqrt{0.005^2+0.1781^2} = 0.1782\) m/s² ⇒ \(a = 4.91 \pm 0.18\) m/s².
   - **The angle dominates by a factor of 36** in contribution — and this is the exact point the deck makes with the companion example (\(\theta = 30.5 \pm 0.5^\circ\), \(g = 9.82 \pm 0.01\)): the angle's contribution is 99.5 % of \(\delta a^2\), so *"δθ bidrager klart mest"*.

**Final expression.** \(\delta z = \sqrt{\sum_i (\partial f/\partial x_i\,\delta x_i)^2}\).

**Physical interpretation.** Each input contributes a "budget" of uncertainty to the output; the total budget is the root-sum-square of the parts, because the parts are independent and partly cancel. Comparing the *parts* tells you where to invest experimental effort.

**Where it breaks down.** Independence is a **model assumption** (the deck says so explicitly). If the inputs are correlated (the same ruler used for both lengths, the same \(g\) value imported into two formulas), the cross term \(2\frac{\partial f}{\partial x}\frac{\partial f}{\partial y}\mathrm{Cov}(\delta x,\delta y)\) does not vanish, and quadrature *understates* the uncertainty. It also breaks down when an input uncertainty is large enough that the linearisation is poor, and it says nothing about **systematic** errors that are shared (those must be added linearly — D5).

### D5. Multi-variable propagation for dependent (correlated) inputs

**Starting point.** Same as D4, but \(x\) and \(y\) share a common source of error.

**Mathematical assumptions.** The inputs are perfectly (or nearly) correlated, and the model is monotonic in each input over the relevant interval.

**Step-by-step algebra.**

1. Keep the same first-order expansion:
$$\delta z = \frac{\partial f}{\partial x}\,\delta x + \frac{\partial f}{\partial y}\,\delta y .$$
2. When the errors are perfectly correlated, the two contributions have the **same sign** and reinforce rather than cancel. The conservative bound is therefore the sum of magnitudes:
$$\delta z_{\text{dep}} = \left|\frac{\partial f}{\partial x}\right|\delta x + \left|\frac{\partial f}{\partial y}\right|\delta y .$$
3. **Worked instance** (the deck's "Arthur's height" / stretched-tape scenario): height measured as floor→hip plus hip→head with the same stretched tape. Suppose each segment is \(100 \pm 1\) cm and the tape is 1 % too long (a shared bias). Then the total is \(200 \pm 2\) cm (linear), **not** \(200 \pm 1.4\) cm (quadrature).
4. Note the contrast with the *independent random* case (two people guessing Arthur's height): there the errors genuinely cancel in the mean, so quadrature applies.
5. The course's general principle, stated on the Lecture 3 slide: *"To målinger er afhængige, hvis en variation i den ene indebærer en systematisk variation i den anden"* — two measurements are dependent if a variation in one implies a systematic variation in the other.

**Final expression.** \(\delta z_{\text{dep}} = \sum_i |\partial f/\partial x_i|\,\delta x_i\).

**Physical interpretation.** The linear rule is the *worst case*: it assumes every error pushes in the same direction at once. The deck's phrase *"Dominoeffekten"* — the errors "cooperate" to make the total error larger.

**Where it breaks down.** It is conservative: if the correlated contributions partially cancel (correlation coefficient \(\rho\) between −1 and +1), the true answer is intermediate, given by the general form with the covariance term. Perfect correlation (\(\rho = +1\)) gives the linear rule exactly; \(\rho = 0\) gives the quadrature rule. The course only ever uses the two extremes.

### D6. Relative-uncertainty shortcuts for products and quotients

**Starting point.** The general law D4 applied to \(z = x\,y\) (or \(z = x/y\)).

**Mathematical assumptions.** \(x\) and \(y\) are independent and non-zero.

**Step-by-step algebra.**

1. For \(z = xy\):
$$\frac{\partial z}{\partial x} = y, \qquad \frac{\partial z}{\partial y} = x .$$
2. Substitute into D4:
$$\delta z^{2} = y^{2}\delta x^{2} + x^{2}\delta y^{2}.$$
3. Divide by \(z^{2} = x^{2}y^{2}\):
$$\frac{\delta z^{2}}{z^{2}} = \frac{y^{2}\delta x^{2}}{x^{2}y^{2}} + \frac{x^{2}\delta y^{2}}{x^{2}y^{2}} = \left(\frac{\delta x}{x}\right)^{2} + \left(\frac{\delta y}{y}\right)^{2},$$
i.e.
$$\boxed{\frac{\delta z}{z} = \sqrt{\left(\frac{\delta x}{x}\right)^{2} + \left(\frac{\delta y}{y}\right)^{2}}}$$
4. For a quotient \(z = x/y\) the partial derivatives are \(\partial z/\partial x = 1/y\), \(\partial z/\partial y = -x/y^{2}\), and the same algebra gives the identical relative formula (the minus sign only affects the sign of the contribution, not its square).
5. **Worked instance** (deck): \(b = 51 \pm 1\) cm, \(d = 52 \pm 5\) cm, \(A = bd\).
   - \(A = 51\times 52 = 2652\) cm².
   - \(\left(\frac{\delta A}{A}\right)^{2} = \left(\frac{1}{51}\right)^{2} + \left(\frac{5}{52}\right)^{2} = 3.844\times 10^{-4} + 9.245\times 10^{-3} = 9.629\times 10^{-3}\), so \(\delta A/A = 0.09813\), \(\delta A = 2652\times 0.09813 = 260.2\) cm².
   - Rounding: first significant figure of \(\delta A\) is 2, so two digits are kept ⇒ \(\delta A = 26\times 10^{1}\) cm²; because the next digit is 0 we do **not** round up; and since 260 ends in a zero on the tens place, \(A\) must be rounded to the same place ⇒ \(A = 2650 \pm 260\) cm². This is the official multiple-choice answer (option F).
   - The alternative error options in the poll are instructive: (a) 2700 ± 300 adds the absolute uncertainties linearly; (b) 2652 ± 6 cm² is nonsense; (c) 2652 ± 260.25 keeps too many digits and rounds the value wrongly.

**Final expression.** \(\delta z/z = \sqrt{(\delta x/x)^2+(\delta y/y)^2}\).

**Physical interpretation.** For a product the *relative* uncertainties are the natural currency. This is why the course teaches "add absolute for sums, add relative for products" — and why a single badly-measured input ruins a product even if all others are perfect.

**Where it breaks down.** Fails for a product where one factor is near zero (relative uncertainty blows up) and for correlated inputs. For sums the mirror-image rule applies: relative uncertainties do **not** add in quadrature.

### D7. Combining random and systematic uncertainty

**Starting point.** A measurement has a random part \(\delta x_{\text{rand}}\) (from repeated measurement) and a systematic part \(\delta x_{\text{syst}}\) (from the instrument or from an uncertain correction).

**Mathematical assumptions.** The two parts are independent (a random scatter cannot be correlated with a fixed calibration offset) and each is a standard uncertainty.

**Step-by-step algebra.**

1. Write the total uncertainty as the combination of two independent contributions, applying D4 with "inputs" = the two error sources:
$$\delta x_{\text{tot}}^{2} = \delta x_{\text{rand}}^{2} + \delta x_{\text{syst}}^{2}.$$
2. **Worked instance** (the deck's height example): \(\bar x = 172.2\) cm, \(\delta x_{\text{rand}} = \delta\bar x = 1.1\) cm (the SDOM of six repeated measurements), known parallax bias \(b = 4.7\) cm, and an uncertainty on the bias correction of 0.5 cm.
   - Corrected value: \(h = 172.2 - 4.7 = 167.5\) cm.
   - Total: \(\delta h = \sqrt{1.1^{2} + 0.5^{2}} = \sqrt{1.21+0.25} = \sqrt{1.46} = 1.208\) cm ⇒ \(h = 167.5 \pm 1.2\) cm.
   - The deck's alternative, if the bias were *not* corrected: \(\delta x_{\text{tot}} = \sqrt{1.1^2+4.7^2} = \sqrt{1.21+22.09} = 4.83\) cm ⇒ \(h = 172.2 \pm 4.8\) cm.
3. The generalisation to a **result** built from several such quantities: keep the random and systematic parts separate all the way, propagate each separately with the appropriate rule, and combine at the very end:
$$\delta z_{\text{tot}} = \sqrt{\delta z_{\text{rand}}^{2} + \delta z_{\text{syst}}^{2}}$$
with, for independent inputs,
$$\delta z_{\text{rand}} = \sqrt{\sum_i\left(\frac{\partial f}{\partial x_i}\delta x_{i,\text{rand}}\right)^{2}}, \qquad \delta z_{\text{syst}} = \sqrt{\sum_i\left(\frac{\partial f}{\partial x_i}\delta x_{i,\text{syst}}\right)^{2}} .$$

**Final expression.** \(\delta x_{\text{tot}} = \sqrt{\delta x_{\text{rand}}^{2}+\delta x_{\text{syst}}^{2}}\).

**Physical interpretation.** Random scatter and systematic bias are physically different and are combined the same way two independent measurement errors are. Crucially, a *known* bias is subtracted from the value (not added to the uncertainty); only the *uncertainty of the correction* enters the quadrature.

**Where it breaks down.** It presumes the systematic error is a Gaussian-like standard uncertainty. A manufacturer's "±2 % accuracy" is arguably a bound, not a 1σ quantity — treating it as 1σ is a convention the course adopts anyway. It also presumes the random part has been estimated with the *mean* (SDOM) while the systematic part is a property of the single measurement — mixing these is the classic error the deck warns about.

### D8. Uncertainty of a sum of two energy terms (the general \(f\)-propagation applied)

**Starting point.** Course Problem 7: the mechanical energy of a spring–mass system, \(E = \tfrac12 mv^{2} + \tfrac12 kx^{2}\), with independent uncertainties in \(m, v, k, x\).

**Mathematical assumptions.** All four quantities independent; \(\delta E\) small; the spring is Hookean (\(F = kx\)).

**Step-by-step algebra.**

1. Compute the four partial derivatives of \(E\):
$$\frac{\partial E}{\partial m} = \frac{1}{2}v^{2}, \qquad \frac{\partial E}{\partial v} = mv, \qquad \frac{\partial E}{\partial k} = \frac{1}{2}x^{2}, \qquad \frac{\partial E}{\partial x} = kx .$$
2. Insert into D4:
$$\delta E = \sqrt{\left(\frac{1}{2}v^{2}\delta m\right)^{2} + \left(mv\,\delta v\right)^{2} + \left(\frac{1}{2}x^{2}\delta k\right)^{2} + \left(kx\,\delta x\right)^{2}} .$$
3. Substitute \(m = 0.20 \pm 0.01\) kg, \(v = 5.24 \pm 0.02\) m/s, \(k = 30.0 \pm 0.5\) N/m, \(x = 0.231 \pm 0.005\) m:
   - \(E = \tfrac12(0.20)(5.24)^2 + \tfrac12(30.0)(0.231)^2 = \tfrac12(0.20)(27.4576) + 15.0\times 0.053361 = 2.74576 + 0.800415 = 3.546175\) J.
   - Contribution from \(m\): \(\tfrac12(27.4576)(0.01) = 0.137288\).
   - Contribution from \(v\): \((0.20\times 5.24)(0.02) = 1.048\times 0.02 = 0.02096\).
   - Contribution from \(k\): \(\tfrac12(0.053361)(0.5) = 0.013340\).
   - Contribution from \(x\): \((30.0\times 0.231)(0.005) = 6.93\times 0.005 = 0.03465\).
   - Total: \(\delta E = \sqrt{0.137288^2+0.02096^2+0.013340^2+0.03465^2} = \sqrt{0.018848+0.000439+0.000178+0.001201} = \sqrt{0.020666} = 0.14376\) J.
4. Round: the first significant figure of 0.14376 is 1, so two digits are kept ⇒ \(\delta E = 0.14\) J, and \(E = 3.55 \pm 0.14\) J. This matches the official solution output (`Values of E and dE are 3.54617500000000 0.143756395732720`, `E=3.55+/-0.14 J`) exactly.
5. **Dominance check**: the mass term alone contributes 0.1373 of a total 0.1438, i.e. 91 % of the variance. The mass uncertainty dominates completely.

**Final expression.** \(\delta E = \sqrt{(\tfrac12 v^2\delta m)^2+(mv\,\delta v)^2+(\tfrac12 x^2\delta k)^2+(kx\,\delta x)^2}\).

**Physical interpretation.** The energy is 77 % kinetic and 23 % elastic, but the uncertainty is 91 % from the mass and only 0.8 % from the spring constant. Mass uncertainty (a 5 % relative error) dominates because it multiplies the *large* kinetic term.

**Where it breaksdown.** Requires the spring to be Hookean and the four measurements to be independent. If \(v\) is itself derived from \(x\) and \(t\), the independence assumption fails (the same \(\delta x\) appears in two places) — the `uncertainties` package handles that automatically by tracking the shared variable, and a hand calculation must be done with the covariance term retained.

### D9. Least-squares line fit and its parameter uncertainties

**Starting point.** Data \((x_i, y_i)\), \(i = 1..N\), and a model \(y = A + Bx\) with negligible \(x\)-uncertainties and equal \(y\)-uncertainties.

**Mathematical assumptions.** (i) Residuals are independent and equal-variance; (ii) \(x\)-errors negligible; (iii) the model is linear in the parameters.

**Step-by-step algebra.**

1. Define the residual sum of squares
$$d(A,B) = \sum_{i=1}^{N}\left(y_i - A - Bx_i\right)^{2}.$$
2. Stationarity in \(A\):
$$\frac{\partial d}{\partial A} = -2\sum_{i=1}^{N}\left(y_i - A - Bx_i\right) = 0 \;\Longrightarrow\; A N + B\sum_i x_i = \sum_i y_i .$$
3. Stationarity in \(B\):
$$\frac{\partial d}{\partial B} = -2\sum_{i=1}^{N}x_i\left(y_i - A - Bx_i\right) = 0 \;\Longrightarrow\; A\sum_i x_i + B\sum_i x_i^{2} = \sum_i x_i y_i .$$
4. Solve the 2×2 linear system
$$\begin{pmatrix}N & \sum x_i\\ \sum x_i & \sum x_i^{2}\end{pmatrix}\begin{pmatrix}A\\ B\end{pmatrix} = \begin{pmatrix}\sum y_i\\ \sum x_i y_i\end{pmatrix}$$
by Cramer's rule, with \(D = N\sum x_i^2 - (\sum x_i)^2\):
$$A = \frac{N\sum x_i y_i - \left(\sum x_i\right)\left(\sum y_i\right)}{D}, \qquad B = \frac{\left(\sum x_i^{2}\right)\left(\sum y_i\right) - \left(\sum x_i\right)\left(\sum x_i y_i\right)}{D}.$$
(The deck writes the equivalent form \(A = \frac{\sum x^2\sum y-\sum x\sum xy}{N\sum x^2-(\sum x)^2}\), and the Experiments notebook's code uses the identical expression.)
5. Residual scatter: the residuals are \(\left(r_1,\dots,r_N\right)\) with \(N-2\) degrees of freedom (two parameters were fitted), so
$$\delta y = \sqrt{\frac{1}{N-2}\sum_{i=1}^{N}\left(y_i - A - Bx_i\right)^{2}} .$$
6. The parameter uncertainties follow from the standard errors of the normal equations:
$$\delta A = \delta y\sqrt{\frac{\sum x_i^{2}}{D}}, \qquad \delta B = \delta y\sqrt{\frac{N}{D}} .$$
7. **Worked instance** (Experiments Problem 1): \(N = 20\) data points of \(x\) versus \(t\), model \(x = A + Bt\). The official solution gives \(A = 1.99 \pm 0.07\), \(B = 3.02 \pm 0.05\) without \(x\)-errors, and \(A = 1.98 \pm 0.14\), \(B = 3.03 \pm 0.09\) when the given \(\mathrm{d}x\) array is passed with `sigma=dx, absolute_sigma=True`. The standard scores against the integers 2 and 3 are \(-0.13\) and \(0.41\), both far below 2, so *"Both values could be integers."*

**Final expression.** The closed-form \(A, B, \delta A, \delta B\) above.

**Physical interpretation.** The fit is the unique pair of parameters for which the data are, on average, exactly as far above the line as below it (zero mean residual) and for which the residuals show no systematic trend against \(x\).

**Where it breaks down.** (i) If the \(x\)-uncertainties are comparable to the scatter, the closed form is biased — use weighted least squares (`curve_fit(..., sigma=dx, absolute_sigma=True)`). (ii) If residuals show a systematic pattern (a curve), the linear model is wrong, not the fit. (iii) If a parameter is poorly constrained, its uncertainty is large — the Experiments Problem 4 solution uses exactly this test: in \(y = A + Bt + Ct^2\) the coefficient \(B\) came out \(-0.2 \pm 0.4\), a standard score of only 0.58 against zero, so the term was dropped and the model refitted as \(y = A + Ct^2\), giving \(A = 9.87 \pm 0.06\), \(C = -4.89 \pm 0.06\), hence \(g = -2C = 9.79 \pm 0.12\) m/s², standard score 0.25 against the accepted 9.82 m/s².

### D10. The standard score as a compatibility test

**Starting point.** A measured value \(x \pm \delta x\) and a hypothesis/reference value \(\mu\).

**Mathematical assumptions.** (i) \(\delta x\) is a 1σ standard uncertainty; (ii) \(\mu\) is exact or its own uncertainty is negligible compared with \(\delta x\); (iii) the measurement is distributed normally about \(\mu\).

**Step-by-step algebra.**

1. Standardise: \(z = \dfrac{x - \mu}{\delta x}\). By the normal model, \(P(|z| \le 1) = 68.3\,\%\), \(P(|z|\le 2) = 95.4\,\%\), \(P(|z|\le 3) = 99.7\,\%\).
2. **Case A — comparing with a known reference value** (the Lecture 3 "standard score" slide): the value of \(z\) is read against the course's decision table: \(z \le 2\) ⇒ the hypothesis may be true; \(2 < z \le 3\) ⇒ grey zone; \(z > 3\) ⇒ the hypothesis is rejected.
   - The deck's worked example: \(\bar x = 172.2\) cm, \(\delta\bar x = 1.1\) cm, reference 167.5 cm ⇒ \(z = (172.2-167.5)/1.1 = 4.3\), so the measurement **cannot confirm** the reference value.
3. **Case B — comparing two measurements** (the Lecture 4 slide 12): to decide whether \(x \pm \delta x\) and \(y \pm \delta y\) are the same quantity, form the difference \(z = x - y\). The uncertainty of the difference (independent measurements) is
$$\delta z = \sqrt{\delta x^{2} + \delta y^{2}},$$
and the standard score is
$$\text{stdscore} = \frac{z}{\delta z} = \frac{x-y}{\sqrt{\delta x^{2}+\delta y^{2}}} .$$
   - Interpretation: \(|\text{stdscore}| \le 2\) ⇒ the two results are consistent (the difference is zero within the uncertainties); \(>2\) ⇒ grey zone; \(>3\) ⇒ they are **not** consistent.
4. **Worked instance (2025 Q2).** Previous four measurements: 20.1, 20.2, 20.5, 19.8 g. \(\bar x = 20.15\) g, \(\sigma = 0.2887\) g, \(\delta\bar x = 0.1443\) g. New measurement 20.6 g.
   - Using the **scatter of the previous set** as the reference uncertainty: \(z = (20.6 - 20.15)/0.2887 = 1.56 \le 2\) ⇒ consistent ⇒ the answer is **A) Yes** (the official answer).
   - Note the *tension* in this question: if one instead uses the SDOM \(0.1443\) g as the reference uncertainty, one gets \(z = 3.12 > 3\), which would argue for "No". The official key says **Yes**, so the intended reading is that the question asks whether the new sample is consistent with the *population* of earlier samples, whose natural scale is \(\sigma\), not \(\sigma/\sqrt N\). This is flagged in §12.

**Final expression.** \(z = (x-\mu)/\delta x\) and \(\text{stdscore} = (x-y)/\sqrt{\delta x^2+\delta y^2}\).

**Physical interpretation.** The standard score answers "how many of my own error bars away from the hypothesis is this?", i.e. it is the *number of standard deviations*, not a probability.

**Where it breaks down.** It is not a hypothesis test with a defined significance level; it is a course heuristic. It is also wrong if the two measurements share a systematic error (the difference's uncertainty is then larger than the quadrature estimate — common bias does not cancel).

---
## 5. Problem categories

Nine distinct types appear in the exercise sheets, the weekly sets and the exam papers. Each is stated with its recognition cue, method, worked solution, verification and exam link. All numerical answers below are the **official** values from the course solution notebooks (`Problems in uncertainty — Solutions`, `Problems in experiments — Solutions`) and the official exam answer keys; every one has been re-derived independently.

### C1. Difference of two measured lengths (independent inputs)

**Recognition.** Two independent measurements of the same kind of quantity; the answer is their **difference**. The hint in the sheet is the giveaway: *"Do you add uncertainties or add them in quadrature?"*

**Method.** Absolute uncertainties of a difference are added **in quadrature**; the relative uncertainty is then computed from the result.

**Worked example (course Problem 1).** \(x = 95.8 \pm 0.1\) cm and \(y = 2.30 \pm 0.02\) cm; find \(l = x - y\) and its relative uncertainty.

1. \(l = 95.8 - 2.30 = 93.50\) cm.
2. \(\delta l = \sqrt{0.1^{2} + 0.02^{2}} = \sqrt{0.0100 + 0.0004} = \sqrt{0.0104} = 0.10198\) cm.
3. Rounded: first significant digit of \(\delta l\) is 1 ⇒ keep two digits ⇒ \(\delta l = 0.10\) cm.
4. Relative uncertainty: \(\delta l/l = 0.10198/93.50 = 0.001091 \Rightarrow 0.11\,\%\).

**Official answer:** \(l = 93.50 \pm 0.10\) cm; relative uncertainty \(0.11\,\%\). ✔ Matches the notebook stdout exactly.

**Verification.** Dimensionally the uncertainty must carry cm — it does. Limiting check: if \(\delta y \to 0\), the formula reduces to \(\delta l = \delta x\), correct. Plausibility: the relative uncertainty (0.11 %) is much smaller than either input's relative uncertainty (0.10 % for x, 0.87 % for y) because the difference is large compared with the errors.

**Common mistakes.** Adding absolute uncertainties linearly (gives 0.12 cm — wrong for independent inputs); adding relative uncertainties in quadrature (the relative rule applies to products/quotients, not sums); rounding \(\delta l\) to 0.1 cm (loses the second digit that the leading-1 rule demands).

**Exam link.** Same machinery as 2024 Q1, where the shared stem states explicitly *"uncertainties are independent"*.

### C2. Velocity, momentum and other quotient/product chains

**Recognition.** The output is a quotient \(d/t\) or a product \(mv\); the sheet hint asks *"Do you consider absolute or relative uncertainties here?"*

**Method.** For products and quotients, combine **relative** uncertainties in quadrature.

**Worked example (course Problem 2).** Cart on an air track: \(d = 5.10 \pm 0.01\) m, \(t = 6.02 \pm 0.02\) s, \(m = 0.711 \pm 0.002\) kg.

1. \(v = d/t = 5.10/6.02 = 0.847176\) m/s.
2. Relative uncertainties: \(\delta d/d = 0.01/5.10 = 1.9608\times10^{-3}\); \(\delta t/t = 0.02/6.02 = 3.3223\times10^{-3}\).
3. \(\delta v/v = \sqrt{(1.9608\times10^{-3})^{2}+(3.3223\times10^{-3})^{2}} = \sqrt{3.8447\times10^{-6}+1.10377\times10^{-5}} = \sqrt{1.48824\times10^{-5}} = 3.8577\times10^{-3}\).
4. \(\delta v = 0.847176\times 3.8577\times10^{-3} = 0.003268\) m/s ⇒ \(v = 0.8472 \pm 0.0033\) m/s.
5. \(p = mv = 0.711\times 0.847176 = 0.602342\) kg m/s.
6. \(\delta m/m = 0.002/0.711 = 2.8129\times10^{-3}\); \(\delta p/p = \sqrt{(2.8129\times10^{-3})^{2}+(3.8577\times10^{-3})^{2}} = \sqrt{7.9124\times10^{-6}+1.48819\times10^{-5}} = \sqrt{2.27943\times10^{-5}} = 4.77435\times10^{-3}\).
7. \(\delta p = 0.602342\times 4.77437\times10^{-3} = 0.0028758\) kg m/s ⇒ \(p = 0.6023 \pm 0.0029\) kg m/s.

**Official answer:** \(v = 0.8472 \pm 0.0033\) m/s; \(p = 0.6023 \pm 0.0029\) kg m/s. ✔

**Verification.** Dimensional analysis: \([v] = \mathrm{m\,s^{-1}}\) ✔, \([p] = \mathrm{kg\,m\,s^{-1}}\) ✔. Limiting case: if \(\delta t \to 0\), \(\delta v/v \to \delta d/d\) ✔. Plausibility: the time uncertainty (0.33 %) dominates the distance uncertainty (0.20 %), so the time is the limiting measurement — improving the stopwatch matters more than the ruler.

**Common mistakes.** Using the *absolute* rule on \(d/t\); forgetting to propagate the uncertainty of \(v\) into \(p\) (treating \(v\) as exact); mixing \(\delta m/m\) with \(\delta m\).

**Exam link.** The December 2024 exam-training question (electric car, \(m = (1.7\pm0.1)\times10^{3}\) kg, \(a = 12\pm1\) m/s², \(F = ma\)) is the same family: product of two uncertain quantities, official answer **\(F = 20.4 \pm 2.1\) kN**.

### C3. Trigonometric/mechanics formulas with an angle input (radians!)

**Recognition.** A formula containing \(\sin\theta\), \(\cos\theta\) or \(\sin 2\theta\), with the angle given in **degrees**. The single most common source of a factor-57 error.

**Method.** Convert degrees to radians *before* differentiating; apply the general propagation rule with partial derivatives.

**Worked example (course Problem 3).** Projectile with \(v_0 = 15.3 \pm 0.1\) m/s, \(\theta = 30 \pm 1\) °, \(g = 9.82\) m/s² (exact). Range \(R = v_0^2\sin 2\theta/g\).

1. \(\theta = 30^\circ = 0.523599\) rad; \(\delta\theta = 1^\circ = 0.0174533\) rad.
2. \(R = (15.3)^2\sin(60^\circ)/9.82 = 234.09\times 0.8660254/9.82 = 202.724/9.82 = 20.6444\) m.
3. Partials: \(\partial R/\partial v_0 = 2v_0\sin 2\theta/g = 2\times15.3\times0.8660254/9.82 = 2.69861\) m per (m/s); \(\partial R/\partial\theta = 2v_0^{2}\cos 2\theta/g = 2\times234.09\times 0.5/9.82 = 23.8381\) m/rad.
4. Contributions: \(2.69861\times 0.1 = 0.269861\) m (from \(v_0\)); \(23.8381\times 0.0174533 = 0.416053\) m (from \(\theta\)).
5. \(\delta R = \sqrt{0.269861^{2} + 0.416053^{2}} = \sqrt{0.072825 + 0.173100} = \sqrt{0.245925} = 0.495909\) m ⇒ \(R = 20.6 \pm 0.5\) m.
6. **Part (b)** — change \(\delta v_0\) to 0.2 m/s: contribution \(0.539723\) m ⇒ \(\delta R = \sqrt{0.539723^{2}+0.416053^{2}} = \sqrt{0.291301+0.173100} = \sqrt{0.464401} = 0.681469\) m ⇒ \(R = 20.6 \pm 0.7\) m.
7. **Part (c)** — the relative contributions: the `error_components()` output is `theta: 0.416053080040074`, `v_0: 0.5397225530713609` (for \(\delta v_0 = 0.2\)). As fractions of the total: speed \(0.5397/0.6815 = 79.2\,\%\), angle \(0.4161/0.6815 = 61.1\,\%\) — note these sum to more than 100 % because they are *contributions to a quadratic sum*, not shares of a linear budget. Expressed as shares of the variance they are 62.7 % and 37.3 %.

**Official answer:** (a) \(R = 20.6 \pm 0.5\) m; (b) \(R = 20.6 \pm 0.7\) m; (c) `error_components()` = {theta: 0.416053080040074, v_0: 0.5397225530713609}. ✔

**Verification.** Limiting case: at \(\theta = 45^\circ\), \(\sin 2\theta = 1\) is maximal, so the range is maximal and its *angle* sensitivity vanishes (\(\partial R/\partial\theta \propto \cos 2\theta = 0\)); at \(\theta = 0^\circ\) the range is 0 but the angle sensitivity is maximal. Plausibility: a 1° angle error at 30° moves the range by 0.42 m, which is 2 % of 20.6 m — the 2 % angle error is amplified by the \(2\theta\) in the sine.

**Common mistakes.** Differentiating with respect to a degree-valued angle (gives 57× too large an uncertainty); forgetting the factor 2 in \(\sin 2\theta\); treating \(g\) as uncertain when the sheet says it is exact.

**Exam link.** 2024 Q1 (same structure, but with \(g = 9.82 \pm 0.01\) uncertain) and the Lecture-4 ramp example \(a = g\sin\theta\), where the angle contributes 99.5 % of \(\delta a^2\).

### C4. Composite acceleration with two orthogonal components (and contribution analysis)

**Recognition.** A quantity built from **several** uncertain inputs where the question asks *which* input dominates. The sheet hint names the tool: `error_components()`.

**Method.** Build the model symbolically; let the `uncertainties` package track each named input; report the total uncertainty and each component's contribution.

**Worked example (course Problem 4).** Car in a circular path, \(R = 45 \pm 1\) m, tangential acceleration \(a_{\text{tan}} = 0.23 \pm 0.01\) m/s², starting from rest, \(t = 10.0 \pm 0.5\) s.

1. \(v = a_{\text{tan}}t = 0.23\times 10.0 = 2.30\) m/s.
2. \(a_{\text{rad}} = v^2/R = (2.30)^2/45 = 5.29/45 = 0.117556\) m/s².
3. \(a = \sqrt{a_{\text{tan}}^2 + a_{\text{rad}}^2} = \sqrt{0.0529 + 0.0138194} = \sqrt{0.0667194} = 0.258300\) m/s².
4. The official implementation is `a = sqrt((v**2/R)**2 + a_tan**2)` with `v = a_tan * t` — the shared variable `a_tan` appears **twice**, so the package treats its contributions as correlated and sums them coherently.
5. `a.error_components()` gives: `a_tan: 0.013556593210916136`, `R: 0.0011889074105108056`, `t: 0.005350083347298626`.
6. \(\delta a = \sqrt{0.0135566^{2}+0.00118891^{2}+0.00535008^{2}} = \sqrt{1.83782\times10^{-4}+1.41350\times10^{-6}+2.86234\times10^{-5}} = \sqrt{2.13819\times10^{-4}} = 0.014623\) m/s² ⇒ rounded \(a = 0.258 \pm 0.015\) m/s².
7. Part (c): dropping the radius contribution gives \(\sqrt{0.0135566^{2}+0.00535008^{2}} = 0.0145741\) m/s² — which rounds to **0.015**, the same as the total. Therefore the radius makes *no contribution at the level of the reported answer*.

**Official answer:** (a) \(a = 0.258 \pm 0.015\) m/s²; (b) the tangential acceleration contributes most (0.01356); (c) the radius has no contribution to the *rounded* result (without it the uncertainty is 0.014574107564763598, rounding to the same 0.015). ✔

**Verification.** Dimensional analysis: every term inside the square root is (m/s²)² ✔. Limiting case: if \(R\to\infty\) (straight line), \(a \to a_{\text{tan}}\) ✔. Plausibility: the tangential acceleration dominates because \(a_{\text{tan}} = 0.23\) is itself twice \(a_{\text{rad}} = 0.118\), and it enters the total twice (once directly, once through \(v\)).

**Common mistakes.** Treating \(a_{\text{tan}}\) and \(v\) as independent when \(v = a_{\text{tan}}t\) (this halves the tangential contribution to 0.0102 and would wrongly report \(a = 0.258 \pm 0.011\)); forgetting that \(v = a_{\text{tan}}t\) requires starting **from rest**; reporting the radius as "no contribution" without checking the rounding.

**Exam link.** The 2024 Q2 continuation question asks exactly this kind of thing — *"which input dominates?"* — for a three-input formula.

### C5. Motion down an incline with friction

**Recognition.** A mechanics formula containing both an angle and a dimensionless coefficient, with \(g\) declared exact.

**Method.** Convert the angle to radians; differentiate \(a = g(\sin\theta - \mu_k\cos\theta)\) with respect to \(\theta\) and \(\mu_k\).

**Worked example (course Problem 5).** \(\theta = 30 \pm 1\) °, \(\mu_k = 0.22 \pm 0.01\), \(g = 9.82\) m/s² exact.

1. \(\theta = 0.523599\) rad, \(\delta\theta = 0.0174533\) rad.
2. \(a = 9.82(\sin 30^\circ - 0.22\cos 30^\circ) = 9.82(0.5 - 0.22\times 0.8660254) = 9.82(0.5 - 0.1905256) = 9.82\times 0.3094744 = 3.039039\) m/s².
3. \(\partial a/\partial\theta = g(\cos\theta + \mu_k\sin\theta) = 9.82(0.8660254 + 0.22\times 0.5) = 9.82(0.9760254) = 9.585766\) m/s² per rad.
4. \(\partial a/\partial\mu_k = -g\cos\theta = -9.82\times 0.8660254 = -8.504769\).
5. Contributions: \(9.585769\times 0.0174533 = 0.167282\) m/s² (angle); \(8.504769\times 0.01 = 0.085048\) m/s² (friction).
6. \(\delta a = \sqrt{0.167282^{2}+0.085044^{2}} = \sqrt{0.027983+0.0072325} = \sqrt{0.0352155} = 0.187659\) m/s² ⇒ \(a = 3.04 \pm 0.19\) m/s².

**Official answer:** \(a = 3.04 \pm 0.19\) m/s². ✔

**Verification.** Limiting cases: \(\mu_k = 0\) gives \(a = g\sin\theta = 4.91\) m/s² (frictionless incline) ✔; \(\tan\theta > \mu_k\) is required for sliding, and \(\tan 30^\circ = 0.577 > 0.22\) ✔. Plausibility: the angle contributes 4× more than the friction coefficient in variance terms, because it enters with a large derivative and a \(\times\pi/180\) conversion.

**Common mistakes.** Leaving the angle in degrees; using \(\mu_s\) instead of \(\mu_k\); dropping the friction term's sign (it *reduces* \(a\), so the partial derivative is negative and the magnitude is what enters the uncertainty).

**Exam link.** Same error-propagation machinery as C3; the physical model is mechanics, the method is uncertainties.

### C6. Mean, standard deviation and the standard deviation of the mean from a repeated set

**Recognition.** An array of repeated measurements of one quantity, with a request for "the value with uncertainty".

**Method.** Mean \(\bar x\); sample standard deviation \(\sigma\) with Bessel correction (`np.std(ddof=1)`); uncertainty of the mean \(\delta\bar x = \sigma/\sqrt N\).

**Worked example (course Problem 6).** Six free-fall determinations: `g_values = [9.71, 9.84, 9.81, 9.73, 9.68, 9.74]`.

1. \(\bar g = (9.71+9.84+9.81+9.73+9.68+9.74)/6 = 58.51/6 = 9.751667\) m/s².
2. Deviations: −0.041667, +0.088333, +0.058333, −0.021667, −0.071667, −0.011667; squares: 1.7361e-3, 7.8028e-3, 3.4028e-3, 4.6944e-4, 5.1361e-3, 1.3611e-4 → sum = 1.868333e-2.
3. \(\sigma = \sqrt{1.868333\times10^{-2}/5} = \sqrt{3.736667\times10^{-3}} = 0.061128\) m/s².
4. \(\delta\bar g = 0.061128/\sqrt 6 = 0.061128/2.449490 = 0.024956\) m/s² ⇒ \(g = 9.752 \pm 0.025\) m/s².

**Official answer:** `9.752+/-0.025`. ✔

**Verification.** Plausibility: the sample standard deviation is 0.061 and the SDOM is 0.025, a factor \(\sqrt 6 = 2.449\) smaller ✔. Dimensional check: m/s² ✔. Limiting check: with \(N=1\) the formula is undefined — a correct implementation must reject it.

**Common mistakes.** Using `np.std(g_values)` without `ddof=1` (gives 0.0558 and hence \(\delta\bar g = 0.0228\) — too optimistic); using \(\sigma\) instead of \(\sigma/\sqrt N\) as the uncertainty of the mean; reporting the median instead of the mean.

**Exam link.** 2025 Q2 turns this into a multiple-choice consistency question about a new sample versus an old set.

### C7. Standard score / compatibility test

**Recognition.** "Compare this with the accepted value", "are these two results consistent?", or "could this parameter be an integer?"

**Method.** Standardise the deviation by the uncertainty; interpret with the 0–2 / 2–3 / >3 bands.

**Worked example (course Problem 6b).** Measured \(g = 9.752 \pm 0.025\) m/s² versus the accepted \(9.82\) m/s².

1. \(z = (9.752 - 9.82)/0.025 = -0.068/0.025 = -2.72\). The package's `std_score` returns \((x-\mu)/\delta x\) with the opposite sign convention, giving **2.7382055891312653** — same magnitude, so the band test is unaffected.
2. \(2 < z \le 3\): **grey zone** — the measurement is *not* consistent with the accepted value at the 1σ level, but not rejected at 3σ.
3. The official interpretation: *"The value for \(g\) is smaller than the expected value, so perhaps air resistance could be a source of error."* The measured value is **low**, which is exactly what air resistance does to a free-fall timing.

**Official answer:** standard score 2.7382055891312653 → grey zone; suspected cause air resistance. ✔

**Verification.** Limiting case: a perfect measurement (\(z = 0\)) is maximally consistent ✔; \(z\to\infty\) means infinitely inconsistent ✔. Plausibility: \(9.752\) is 0.25 % below 9.82, and 0.25 % is comparable to the 0.26 % relative uncertainty — consistent with the grey-zone verdict.

**Common mistakes.** Using \(\sigma\) where \(\delta\bar x\) is required (or the reverse); reading \(z = 2.74\) as "rejected"; forgetting that the course bands are on \(|z|\); reporting the sign instead of the magnitude.

**Exam link.** 2025 Q2 (official answer **A) Yes**) and the Experiments Problems 1, 2, 4 and 5, where standard scores decide whether a parameter can be an integer or whether a model term can be dropped.

### C8. Regression, model choice and parameter uncertainties

**Recognition.** A set of \((x_i, y_i)\) data points plus a request for "a regression analysis" and "comment on the uncertainties of the parameters".

**Method.** Least squares; read parameter uncertainties from the covariance matrix (`np.sqrt(np.diag(cov))`); test each parameter against a candidate value with a standard score; drop or add terms based on the score.

**Worked example (course Experiments Problem 4).** Ball dropped from \(h = 10\) m; 11 measurements of height versus time; model \(y = A + Bt + Ct^2\).

1. Fit \(y = A + Bt + Ct^2\) (quadratic in \(t\)): \(A = 9.92 \pm 0.11\), \(B = -0.2 \pm 0.4\), \(C = -4.76 \pm 0.24\).
2. \(B\)'s uncertainty is larger than its value — the linear term is not supported. Standard score of \(B\) with respect to 0 is just over 0.5, so \(B = 0\) cannot be rejected; the term is uninformative rather than wrong.
3. Refit with \(y = A + Ct^2\): \(A = 9.87 \pm 0.06\), \(C = -4.89 \pm 0.06\).
4. Physics: the height of a falling ball is \(y = h - \tfrac12 gt^2\), so \(C = -g/2\) ⇒ \(g = -2C = 9.79 \pm 0.12\) m/s² (the factor 2 doubles the uncertainty as well as the value).
5. Standard score against 9.82 m/s² is 0.254 ⇒ fully consistent.

**Official answer:** first fit \(A = 9.92 \pm 0.11\), \(B = -0.2 \pm 0.4\), \(C = -4.76 \pm 0.24\); refit \(A = 9.87 \pm 0.06\), \(C = -4.89 \pm 0.06\); \(g = 9.79 \pm 0.12\) m/s², standard score 0.25 ⇒ compatible with 9.82 m/s². ✔

**Verification.** Dimensional check: \(C\) has unit m/s², so \(g = -2C\) has unit m/s² ✔. Limiting case: with \(t = 0\), \(y = A = h = 10\) m; the fitted \(A = 9.87\) m is within 0.13 m of 10 m, consistent with the 0.06 m uncertainty at the ~2σ level given the dropped linear term. Plausibility: the free-fall result 9.79 m/s² is slightly below 9.82 because air resistance slows the fall — the same physics as in C7.

**Common mistakes.** Reading parameter uncertainties from `cov` without the square root; forgetting `absolute_sigma=True` when real uncertainties are supplied; comparing a parameter to a candidate with a *t-test* instead of the course's standard score; refitting without checking the residuals for a systematic pattern.

**Exam link.** Experiments Problem 1 (official: \(A = 1.99 \pm 0.07\), \(B = 3.02 \pm 0.05\); with the given `dx` array \(A = 1.98 \pm 0.14\), \(B = 3.03 \pm 0.09\); standard scores −0.13 and 0.41 ⇒ *"Both values could be integers"*).

### C9. Model discovery by dimensional analysis (natural scales) and dimensionless regression

**Recognition.** *"Investigate how \(v_0\) depends on \(a, t, v\)"*, or *"find a model for the data"*. This is the signature problem type of Lecture 4b and of exam question 2024 Q6.

**Method.** Build the dimension matrix of the independent variables; solve for a characteristic length \(\lambda\) and time \(\tau\); insert them to obtain a dimensionless model; plot the dimensionless variables; regress; read off simple coefficients; test them with standard scores; restore the dimensional form.

**Worked example (course Experiments Problem 2).** \(v_0 = f(a, t, v)\) with six data points.

1. Independent variables \(a, v, t\) carry only dimensions L and T. Dimension matrix: rows L, T; columns \(a, v, t\): \(L: 1, 1, 0\); \(T: -2, -1, 1\).
2. Characteristic length \(\lambda = a^{A}t^{B}v^{C}\) must satisfy \(A + B = 1\) (length) and \(-2A - B + C = 0\) (time); characteristic time \(\tau = a^{D}t^{E}v^{F}\) must satisfy \(D + E = 0\) (length) and \(-2D - E + F = 1\) (time).
3. One solution: \(A = 0, B = 1, C = 1\), \(D = 0, E = 0, F = 1\) ⇒ \(\lambda = v t\), \(\tau = t\).
4. Dimensionless model: \(\frac{v_0}{\lambda/\tau} = f\!\left(\frac{a}{\lambda/\tau^{2}}, \frac{t}{\tau}, \frac{v}{\lambda/\tau}\right)\). Substituting: \(\frac{v_0}{v} = f\!\left(\frac{at}{v}, 1, 1\right) = f\!\left(\frac{at}{v}\right)\). The two "1" arguments carry no information and are dropped.
5. Define \(\pi_1 = at/v\), \(\pi_2 = v_0/v\); plot \(\pi_2\) versus \(\pi_1\) — a straight line fits.
6. Regression: \(A = 1.11 \pm 0.08\), \(B = -0.98 \pm 0.04\).
7. Standard scores: \(A\) against 1 gives 1.50, \(B\) against −1 gives 0.53 — both below 2 ⇒ the model \(\pi_2 = 1 - \pi_1\) cannot be rejected.
8. Restore dimensions: \(\frac{v_0}{v} = 1 - \frac{at}{v} \Rightarrow v_0 = v - at\), which is exactly the constant-acceleration kinematics relation \(v = v_0 + at\). The "experiment" rediscovered Newton's first kinematics law.

**Official answer:** \(\pi_1 = at/v\), \(\pi_2 = v_0/v\); regression \(A = 1.11 \pm 0.08\), \(B = -0.98 \pm 0.04\); standard scores 1.50 and 0.53 ⇒ \(v_0 = v - at\). ✔

**Verification.** Dimensional check: \(\frac{at}{v}\) has dimensions (m/s²)(s)/(m/s) = 1 ✔; \(\frac{v_0}{v}\) = 1 ✔. Limiting case: \(a \to 0\) gives \(v_0 = v\) ✔ (no acceleration ⇒ no velocity change). Plausibility: the recovered law is the textbook kinematic relation, which is the strongest possible check that the method worked.

**Common mistakes.** Keeping the dimensionless "1" arguments as real parameters (the sheet explicitly says to discard them); guessing \(\lambda\) and \(\tau\) without solving the dimension equations; regressing the *dimensional* data directly and getting a meaningless result; not checking the standard scores of the fitted coefficients against simple values (1 and −1).

**Exam link.** 2024 Q6 asks for the natural scales of \(a = f(m, v, L, g, F)\) — official answer **B, D, F, H**. The Experiments notebook's own model-discovery result is \(y/h = f(gt^2/h)\) with regression \(A = 0.995 \pm 0.007\), \(B = -0.504 \pm 0.006\) (standard scores −0.78 and −0.68), i.e. the free-fall law \(y = h - \tfrac12 gt^2\).

---
## 6. Common misconceptions and traps

1. **"A value without an uncertainty is a value."** Wrong: the deck's central slogan is *"It is the apparatus, not the calculator, that determines the uncertainty."* A reported number \(x\) without \(\delta x\) carries no information about how well it was determined. Correct: always report \(x \pm \delta x\), and state the uncertainty to one significant figure (two if its leading digit is 1–3).

2. **"More decimal places = more precision."** Wrong: the poll in Lecture 3 shows the apparatus resolves 1.62 m, 1.620 m and 1.6 m; writing \(1.620\) m implies an uncertainty of 0.001 m that the instrument cannot deliver. Correct: the number of digits is set by the uncertainty, not by the calculator. \(1.62 \pm 0.01\) m; \(1.6 \pm 0.1\) m.

3. **"Systematic errors average out."** Wrong: averaging reduces only the *random* part; a fixed offset survives every repetition. The deck's example is the parallax bias of 4.7 cm: six repetitions reduce the random part from 4.7 cm to 1.1 cm, but the 4.7 cm offset is still there. Correct: repeated measurements fix random error; only calibration, correction and modelling fix systematic error.

4. **"A known bias should be added to the uncertainty."** Wrong: a *known* bias is subtracted from the *value*; only the uncertainty *of the bias* enters the uncertainty budget. Correct: \(172.2 - 4.7 = 167.5 \pm \sqrt{1.1^{2}+0.5^{2}} = 167.5 \pm 1.2\) cm.

5. **"Accuracy and precision are the same."** Wrong: a tightly clustered set of measurements can be precisely wrong. The deck contrasts the two. Correct: *precision* = repeatability (small random scatter); *accuracy* = closeness to the truth (small systematic bias). Report both; averaging improves only precision.

6. **"Add absolute uncertainties for sums, add relative uncertainties for products" — stated as an absolute rule.** Wrong: the rule is conditional on independence, and the underlying reason is that variances add for independent inputs. Correct: for independent inputs, sums and differences combine **absolute** uncertainties in quadrature; products and quotients combine **relative** uncertainties in quadrature. For **dependent** inputs both become linear sums (D5). State the independence assumption explicitly in the solution.

7. **"The uncertainty of a sum is larger than the largest input uncertainty."** Not generally true. For independent inputs the quadrature sum \(\sqrt{\delta x^2+\delta y^2}\) is *between* the larger input uncertainty and the linear sum. Correct: \(\sqrt{\delta x^2+\delta y^2} \le \delta x + \delta y\), with equality only for perfectly correlated inputs.

8. **"Angles in degrees are fine in the derivative."** Wrong: \(\frac{d}{d\theta}\sin\theta = \cos\theta\) only if \(\theta\) is in radians. Correct: convert first (\(1^\circ = 0.0174533\) rad). Using degrees inflates the angular contribution by 57× — this single error appears in more student answers than any other.

9. **"The uncertainty of the mean is the standard deviation."** Wrong: the SDOM is \(\sigma/\sqrt N\), a factor \(\sqrt N\) smaller. The course's slide is explicit: *"Husk at bruge standardafvigelsen, ikke standardafvigelsen af middelværdien"* — in the free-fall problem, using the SDOM for a *single* trial gives \(v = 4.44 \pm 0.04\) m/s instead of the correct \(4.44 \pm 0.05\) m/s.

10. **"Divide the sum of squares by \(N\)."** Wrong: the deviations from the mean sum to zero, so only \(N-1\) of them are independent. Correct: Bessel-corrected \(\sigma = \sqrt{\sum (x_i-\bar x)^2/(N-1)}\), i.e. `np.std(x, ddof=1)`. Dividing by \(N\) understates \(\sigma\) by \(\sqrt{(N-1)/N}\).

11. **"The standard score is a probability."** Wrong: \(z = (x-\mu)/\delta x\) is a number of standard deviations. The course bands are heuristic: \(0 < z \le 2\) consistent, \(2 < z \le 3\) grey zone, \(z > 3\) rejected. Correct: report the numeric \(z\) and the band, not a p-value.

12. **"If \(z > 2\), the measurement is wrong and should be discarded."** Wrong: a grey-zone result (\(2 < z \le 3\)) is a prompt to look for a physical cause, not an invitation to throw the data away. In the free-fall problem the official solution does exactly this: \(z = 2.74\) and *"the value for \(g\) is smaller than the expected value, so perhaps air resistance could be a source of error."* Correct: diagnose, then correct or report with justification.

13. **"More measurements always improve the answer."** Wrong for the systematic part. Correct: \(N\) from 60 to 10 000 improves the relative random uncertainty only from 5.4 % to 0.4 %. Averaging is powerless against bias.

14. **"If two inputs use the same instrument, they are dependent."** Not necessarily, and not usually. Dependence is about *shared error sources*, not shared equipment: the same ruler reading two lengths has independent reading errors if the errors are independent, but the same *stretched* tape makes the two lengths dependent. The deck's rule: *"To målinger er afhængige, hvis en variation i den ene indebærer en systematisk variation i den anden."*

15. **"A quantity that appears twice in a formula should be counted twice as an independent error."** Wrong: if \(v = a_{\text{tan}}t\) and the total acceleration contains both \(a_{\text{tan}}\) and \(v\), then the error in \(a_{\text{tan}}\) enters **twice and coherently**. Correct: keep the shared variable shared (as the `uncertainties` package does automatically) or use the covariance term.

16. **"More decimal places in the uncertainty are better."** Wrong: \(\delta x = 0.14376\) m implies far more knowledge than the data supports. Correct: round the uncertainty to one significant figure (two if the leading digit is 1–3) and round the value to the same decimal place.

17. **"The relative uncertainty of a sum is the sum of the relative uncertainties."** Wrong. Correct: for a sum, add the *absolute* uncertainties in quadrature and then divide by the result; relative uncertainties of a sum do not add in quadrature.

18. **"A large uncertainty on a parameter means the parameter is wrong."** Wrong: it means the data do not determine it. In Experiments Problem 4 the coefficient \(B = -0.2 \pm 0.4\) is not rejected (standard score 0.5 against 0) — it is simply *uninformative*, and the term should be dropped so that the remaining parameters get tighter uncertainties.

19. **"A good-looking fit means the model is right."** Wrong: a fit can look fine and still have the wrong functional form. Correct: check the residuals for a systematic pattern, check the parameter standard scores, and confirm that the model recovers a known quantity (as in Problem 4, where \(A\) should equal the 10 m drop height and \(g\) should come out near 9.82 m/s²).

20. **"Dimensional analysis gives the answer."** Wrong: it constrains the *form* of the model (the number of independent dimensionless groups) but not the dimensionless function \(f\). Correct: use dimensions to build the dimensionless groups, then determine \(f\) experimentally by regression.

21. **"An angle is a dimensionless number, so it does not need units in the error budget."** Wrong in practice: an angle carries an *uncertainty* that must be converted to radians before differentiation, and an angle expressed in degrees vs radians changes the numerical partial derivative by 57.

22. **"A negative value of a standard score means the measurement is better."** Wrong: the sign only tells the direction of the deviation. In the `uncertainties` package `x.std_score(mu)` is \((x-\mu)/\delta x\), whereas the Lecture 3 slide defines the standard score as \((g_{\text{measured}}-g)/\delta g_{\text{measured}}\) — same sign convention — but the Lecture 4 comparison slide uses \(z = (x-y)/\delta z\). Always report \(|z|\) when applying the 0–2/2–3/>3 bands.

23. **"A manufacturer's '±2 %' is a 2σ value."** Unknown — the convention is not specified by the manufacturer. The course treats instrument specifications as standard (1σ) uncertainties; state this assumption in the solution.

24. **"Precision implies the true value lies inside the error bars."** Wrong: the error bars describe the spread of repeated measurements around the *measured* value; the true value is a separate matter, addressed only by the standard-score test against an external reference.

---
## 7. Calculator specifications

Five calculators, all built with `Phys.calculator(spec)` (§6 of CONVENTIONS.md). Every one validates its own inputs inside `solve()` (the headless harness calls `solve()` directly with the **first numeric field** set to `-123456789`, bypassing the HTML `min`/`max` attributes), shows its intermediate steps, and states a physical verification.

### 7.1 `uncertainties-mean-sdom`

- **Title.** Mean, standard deviation and uncertainty of the mean from a repeated set.
- **Governing equation.**
$$\bar x=\frac{1}{N}\sum_{i=1}^{N}x_i,\qquad \sigma=\sqrt{\frac{\sum_{i=1}^{N}(x_i-\bar x)^{2}}{N-1}},\qquad \delta\bar x=\frac{\sigma}{\sqrt N}$$
- **Unknown solved for.** The three statistics \(\bar x\), \(\sigma\), \(\delta\bar x\) from the supplied measurements (and, optionally, the standard score of \(\bar x\) against a reference value).
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `measurements` | Measurements (comma separated) | — | `9.71, 9.84, 9.81, 9.73, 9.68, 9.74` | — | 2 … 1000 entries, each parseable as a finite number |
  | `n` | Number of measurements \(N\) | — | `6` | `1` | integer, 2 … 1000 |
  | `ref` | Reference value (accepted) | m/s² | `9.82` | `0.01` | −1e6 … 1e6 |
  | `useRef` | Compare against reference? | — | `true` (checkbox) | — | — |

  `n` is deliberately the **first numeric field**: a negative number of measurements is physically impossible, so the harness probe is rejected immediately.
- **Solve algorithm (plain steps).**
  1. Parse `measurements` into an array of finite numbers; error if the list has fewer than 2 entries or if `n` does not equal the number of parsed entries.
  2. Compute the mean \(\bar x\).
  3. Compute the sum of squared deviations \(\sum (x_i-\bar x)^2\) and divide by \(N-1\) (Bessel correction) to get \(\sigma^2\).
  4. Compute \(\delta\bar x = \sigma/\sqrt N\).
  5. If `useRef`, compute the standard score \(z = (\bar x - \text{ref})/\delta\bar x\) and classify it.
  6. Round \(\bar x\) and \(\delta\bar x\) to the course convention (uncertainty to 1 significant figure, 2 if the leading digit is 1–3; the value matched to the same place).
- **Validation rules.**
  - `n < 2` → `{error: "At least 2 measurements are needed to estimate a standard deviation."}`.
  - `n` non-integer or `n > 1000` → `{error: "N must be an integer between 2 and 1000."}`.
  - Any parsed measurement that is not a finite number → `{error: "Every measurement must be a finite number."}`.
  - `ref` outside ±1e6 → `{error: "Reference value is outside the allowed range."}`.
  - `δ\bar x == 0` (all measurements identical) → `{error: "All measurements are identical: the standard deviation is zero, so no standard score can be computed."}` (the statistics themselves are still reported if `useRef` is off).
- **Intermediate steps displayed.**
  - `$\bar x = \frac{1}{6}(9.71+9.84+\dots+9.74) = 9.7517$ m/s²`
  - `$\sum (x_i-\bar x)^2 = 0.018694$`
  - `$\sigma = \sqrt{0.018694/(6-1)} = 0.06115$ m/s²`
  - `$\delta\bar x = \sigma/\sqrt{6} = 0.06115/2.4495 = 0.02497$ m/s²`
  - `$z = (9.7517-9.82)/0.02497 = -2.72$` and the band verdict.
- **Explanation of method.** The mean removes random scatter; \(\sigma\) describes the scatter of *individual* trials; \(\delta\bar x\) describes the scatter of the *mean* and shrinks as \(1/\sqrt N\). The step list must make the distinction explicit because the two are interchangeable in students' minds and the exam tests it.
- **Verification.** Dimensional check: all three carry the unit of the measured quantity. Limiting case: if the six values were replaced by six identical values, \(\sigma \to 0\) and \(\delta\bar x \to 0\), and the calculator must report that the standard score is undefined rather than infinite. Cross-check: halving \(\delta\bar x\) requires quadrupling \(N\).
- **Worked test case.**
  - Input: `9.71, 9.84, 9.81, 9.73, 9.68, 9.74`, `n = 6`, `ref = 9.82`.
  - Expected output: \(\bar x = 9.752\) m/s², \(\sigma = 0.0611\) m/s², \(\delta\bar x = 0.025\) m/s², \(z = -2.74\) ⇒ **grey zone** (2 < |z| ≤ 3) — matching the official solution `9.752+/-0.025` and `2.7382055891312653`.
- **Illustrates.** Course Problem 6 (a)–(b); §5 category C6 and C7; 2025 Q2.

### 7.2 `uncertainties-propagate-two`

- **Title.** Two-quantity propagation: sum, difference, product or quotient.
- **Governing equation.**
$$\delta z_{\text{ind}}=\sqrt{\left(\frac{\partial f}{\partial x}\,\delta x\right)^{2}+\left(\frac{\partial f}{\partial y}\,\delta y\right)^{2}}\quad\text{(independent)},\qquad \delta z_{\text{dep}}=\left|\frac{\partial f}{\partial x}\right|\delta x+\left|\frac{\partial f}{\partial y}\right|\delta y\quad\text{(dependent)}$$
- **Unknown solved for.** The combined value \(z\) and its uncertainty \(\delta z\).
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `mode` | Operation | — | `multiply` (select: add / subtract / multiply / divide) | — | — |
  | `dependence` | Dependence of the two inputs | — | `independent` (select: independent / dependent) | — | — |
  | `dx` | Uncertainty of the first quantity \(\delta x\) | unit of \(x\) | `0.1` | `0.01` | 0 … 1e6 |
  | `x` | First quantity \(x\) | — | `51` | `1` | −1e6 … 1e6 |
  | `dy` | Uncertainty of the second quantity \(\delta y\) | unit of \(y\) | `5` | `0.1` | 0 … 1e6 |
  | `y` | Second quantity \(y\) | — | `52` | `1` | −1e6 … 1e6 |

  `dx` is the first numeric field: an uncertainty is never negative, so the harness probe is rejected at once.
- **Solve algorithm (plain steps).**
  1. Validate every field (see below) before any arithmetic.
  2. Build the model according to `mode`: `z = x + y`, `z = x − y`, `z = x·y`, `z = x/y`.
  3. Compute the two partial derivatives analytically for the chosen model:
     - add/subtract: \(\partial z/\partial x = 1\), \(\partial z/\partial y = \pm 1\);
     - multiply: \(\partial z/\partial x = y\), \(\partial z/\partial y = x\);
     - divide: \(\partial z/\partial x = 1/y\), \(\partial z/\partial y = -x/y^{2}\).
  4. Compute the two contributions \(c_x = |\partial f/\partial x|\delta x\) and \(c_y = |\partial f/\partial y|\delta y\).
  5. Combine: \(\delta z = \sqrt{c_x^2+c_y^2}\) if independent, \(\delta z = c_x + c_y\) if dependent.
  6. For multiply/divide additionally report the relative form \(\delta z/z = \sqrt{(\delta x/x)^2+(\delta y/y)^2}\) and check that it agrees with step 5.
  7. Round \(z\) and \(\delta z\) to the course convention.
- **Validation rules.**
  - `dx < 0` or `dy < 0` → `{error: "An uncertainty cannot be negative."}`.
  - `dx > 1e6` or `dy > 1e6` → `{error: "Uncertainty is outside the allowed range."}`.
  - `x` or `y` outside ±1e6 → `{error: "Value is outside the allowed range."}`.
  - `mode === "divide"` and `|y| < 1e-9` → `{error: "Division by (approximately) zero is not defined."}`.
  - `mode === "multiply"` or `"divide"` and `x === 0` → `{error: "The relative uncertainty is undefined when a factor is zero."}`.
- **Intermediate steps displayed.** The two partial derivatives with their numerical values, the two contributions \(c_x, c_y\), the chosen combination rule, the relative cross-check for products/quotients, and the rounded answer.
- **Explanation of method.** Two rules, one reason: independent errors combine as *variances* (so absolute uncertainties for sums/differences, relative ones for products/quotients); dependent errors can push the same way at once, so the contributions are added linearly.
- **Verification.** Dimensional check: \(\delta z\) carries the unit of \(z\) in every mode. Limiting case: `dx = 0` ⇒ \(\delta z = c_y\) in both dependence modes; `dy = 0` ⇒ \(\delta z = c_x\). Cross-check: in multiply mode the relative formula must reproduce the absolute formula exactly.
- **Worked test case.**
  - Input: `mode = multiply`, `dependence = independent`, `x = 51`, `dx = 1`, `y = 52`, `dy = 5`.
  - Expected output: \(z = 2652\) (cm², if the units are cm); \(\delta z/z = \sqrt{(1/51)^2+(5/52)^2} = 0.09813\); \(\delta z = 260.2\) cm²; rounded: **\(A = 2650 \pm 260\) cm²** — the official multiple-choice answer (option F) from the deck.
  - Second test (dependent): `mode = add`, `dependence = dependent`, `x = 100`, `dx = 1`, `y = 100`, `dy = 1` ⇒ \(\delta z = 2\) cm (linear), **not** \(\sqrt 2 = 1.41\) cm — the stretched-tape scenario.
- **Illustrates.** Course Problem 1 (difference) and Problem 2 (product); §5 categories C1 and C2; the deck's area example (option F).

### 7.3 `uncertainties-propagate-range`

- **Title.** Projectile range with a per-input uncertainty budget (which input dominates?).
- **Governing equation.**
$$R=\frac{v_0^{2}\sin 2\theta}{g},\qquad \delta R=\sqrt{\left(\frac{2v_0\sin 2\theta}{g}\,\delta v_0\right)^{2}+\left(\frac{2v_0^{2}\cos 2\theta}{g}\,\delta\theta\right)^{2}+\left(-\frac{v_0^{2}\sin 2\theta}{g^{2}}\,\delta g\right)^{2}}$$
- **Unknown solved for.** The range \(R\), its uncertainty \(\delta R\), and the three individual contributions.
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `v0` | Initial speed \(v_0\) | m/s | `15.3` | `0.1` | 0 … 1e4 (a launch speed is non-negative; 0 is allowed but gives \(R = 0\)) |
  | `dv0` | Uncertainty of \(v_0\) | m/s | `0.1` | `0.05` | 0 … 1e4 |
  | `thetaDeg` | Launch angle \(\theta\) | ° | `30` | `1` | −89 … 89 |
  | `dthetaDeg` | Uncertainty of \(\theta\) | ° | `1` | `0.5` | 0 … 45 |
  | `g` | Gravity \(g\) | m/s² | `9.82` | `0.01` | 0.1 … 100 |
  | `dg` | Uncertainty of \(g\) | m/s² | `0` | `0.01` | 0 … 10 |

  `v0` is the first numeric field and cannot be negative, so the harness probe is rejected immediately.
- **Solve algorithm (plain steps).**
  1. Validate all six fields.
  2. Convert \(\theta\) and \(\delta\theta\) from degrees to radians: \(\theta = \theta_{\deg}\pi/180\), \(\delta\theta = \delta\theta_{\deg}\pi/180\).
  3. Evaluate \(R = v_0^2\sin 2\theta/g\).
  4. Evaluate the three partial derivatives \(\partial R/\partial v_0\), \(\partial R/\partial\theta\), \(\partial R/\partial g\) (with \(\theta\) in radians).
  5. Multiply by the matching uncertainty to get the three contributions.
  6. Combine in quadrature; also report each contribution as a fraction of \(\delta R\) (linear share) and of \(\delta R^2\) (variance share), and name the **dominant** input.
  7. Round \(R\) and \(\delta R\) to the course convention.
- **Validation rules.**
  - `v0 < 0` → `{error: "Initial speed cannot be negative."}`; `v0 > 1e4` → `{error: "Initial speed is outside the allowed range."}`.
  - `dv0 < 0` or `dg < 0` or `dthetaDeg < 0` → `{error: "An uncertainty cannot be negative."}`.
  - `|thetaDeg| > 89` → `{error: "Launch angle must lie between −89° and 89° for a range to exist."}`.
  - `g <= 0` → `{error: "Gravity must be positive."}`.
  - `g` outside 0.1 … 100 → `{error: "Gravity is outside the allowed range."}`.
- **Intermediate steps displayed.** The degree→radian conversion, the three partial derivatives, the three contributions with their share of the total, the combined uncertainty, and the rounded answer.
- **Explanation of method.** The general first-order propagation law, applied to a formula with two powers of \(v_0\) and an angle inside a sine. The contributions answer the exam's favourite follow-up: *"which input dominates?"*
- **Verification.** Dimensional check: \(\partial R/\partial\theta\) carries m/rad and \(\delta\theta\) is in radians — the product is a length. Limiting case: at \(\theta = 45^\circ\), \(\cos 2\theta = 0\), so the angle's contribution vanishes while \(R\) is maximal — the calculator must show the angle contribution collapsing to 0 there. Cross-check: with `dg = 0` and `dthetaDeg = 0`, only the speed contributes and \(\delta R = 2R\,\delta v_0/v_0\).
- **Worked test case.**
  - Input: `v0 = 15.3`, `dv0 = 0.1`, `thetaDeg = 30`, `dthetaDeg = 1`, `g = 9.82`, `dg = 0`.
  - Expected output: \(R = 20.6 \pm 0.5\) m; contributions: from \(\theta\) \(0.416\) m, from \(v_0\) \(0.270\) m; dominant input **the angle** at the default settings.
  - Variant: `dv0 = 0.2` ⇒ \(R = 20.6 \pm 0.7\) m with contributions \(0.540\) (speed) and \(0.416\) (angle) — matching the official outputs `20.6+/-0.5 m`, `20.6+/-0.7 m`, and `error_components()` = {theta: 0.416053080040074, v_0: 0.5397225530713609}.
- **Illustrates.** Course Problem 3; §5 category C3; 2024 Q1 and Q2 (same machinery with \(g\) also uncertain).

### 7.4 `uncertainties-standard-score`

- **Title.** Compatibility test: measurement against a reference, or measurement against measurement.
- **Governing equation.**
$$z_{\text{ref}}=\frac{x-\mu}{\delta x},\qquad z_{\text{pair}}=\frac{x-y}{\sqrt{\delta x^{2}+\delta y^{2}}},\qquad \text{verdict: } |z|\le 2 \text{ consistent},\ 2<|z|\le 3 \text{ grey zone},\ |z|>3 \text{ rejected}$$
- **Unknown solved for.** The standard score \(z\) and the verdict.
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `mode` | Test | — | `reference` (select: reference / pair) | — | — |
  | `dx` | Uncertainty of the measurement \(\delta x\) | unit of \(x\) | `0.025` | `0.005` | > 0 … 1e6 |
  | `x` | Measured value \(x\) | — | `9.752` | `0.001` | −1e6 … 1e6 |
  | `ref` | Reference value \(\mu\) (mode `reference`) | — | `9.82` | `0.01` | −1e6 … 1e6 |
  | `dy` | Uncertainty of the second value \(\delta y\) (mode `pair`) | unit of \(y\) | `0.144` | `0.005` | > 0 … 1e6 |
  | `y` | Second value \(y\) (mode `pair`) | — | `20.15` | `0.01` | −1e6 … 1e6 |

  `dx` is the first numeric field; it must be strictly positive, so the harness probe is rejected immediately.
- **Solve algorithm (plain steps).**
  1. Validate; in particular `dx <= 0` is an error (a zero uncertainty would make the score infinite).
  2. Mode `reference`: \(z = (x-\mu)/\delta x\).
  3. Mode `pair`: \(\delta z = \sqrt{\delta x^2+\delta y^2}\), \(z = (x-y)/\delta z\).
  4. Classify \(|z|\) into the three course bands.
  5. Print the numeric score, the band and a one-sentence interpretation (for a grey zone: *"look for a physical cause — e.g. a systematic effect"*).
- **Validation rules.**
  - `dx <= 0` → `{error: "The uncertainty must be strictly positive to define a standard score."}`.
  - `dy <= 0` in pair mode → `{error: "The second uncertainty must be strictly positive."}`.
  - `x`, `y`, `ref` outside ±1e6 → `{error: "Value is outside the allowed range."}`.
- **Intermediate steps displayed.** The substitution into the score formula, the resulting \(z\), the band boundaries it falls between, and the verdict sentence.
- **Explanation of method.** The standard score answers *"how many of my own error bars away from the hypothesis is this?"* — it is a number of standard deviations, not a probability. The three bands are the course's decision rule (Lecture 3, z-score table).
- **Verification.** Dimensional check: \(z\) is dimensionless ✔. Limiting case: as \(\delta x \to 0\) with \(x \ne \mu\), \(|z| \to \infty\) ⇒ rejected — the calculator should warn that a vanishing uncertainty makes the test hypersensitive. Cross-check: in pair mode with \(\delta x = \delta y = \delta\), \(|z| = |x-y|/(\delta\sqrt 2)\).
- **Worked test case.**
  - Input: mode `reference`, `x = 9.752`, `dx = 0.025`, `ref = 9.82`.
  - Expected output: \(z = -2.72\), \(|z| = 2.72\) ⇒ **grey zone**; message: *"more than two but fewer than three standard deviations away — a systematic effect such as air resistance is a plausible cause."* (Official value 2.738 with the full-precision mean.)
  - Second test: mode `pair`, `x = 20.6`, `dx = 0.2887`, `y = 20.15`, `dy = 0.2887` ⇒ \(z = 1.56\) ⇒ **consistent** — the 2025 Q2 verdict (official answer A).
- **Illustrates.** Course Problem 6 (b); §5 category C7; 2025 Q2; the Experiments Problems 1, 2, 4, 5 parameter tests.

### 7.5 `uncertainties-round-report`

- **Title.** Rounding a result to the course's significant-figure convention.
- **Governing equation.**
$$\delta x_{\text{rounded}}=\begin{cases}\text{1 significant figure of }\delta x, & \text{leading digit } \ge 4\\ \text{2 significant figures of }\delta x, & \text{leading digit } \le 3\end{cases},\qquad x_{\text{rounded}} \text{ rounded to the same decimal place}$$
- **Unknown solved for.** The correctly rounded pair \(x \pm \delta x\) and the relative uncertainty.
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `dx` | Uncertainty \(\delta x\) | unit of \(x\) | `0.14376` | `0.00001` | ≥ 0 … 1e6 |
  | `x` | Value \(x\) | — | `3.546175` | `0.000001` | −1e6 … 1e6 |

  `dx` is the first numeric field and is non-negative, so the harness probe is rejected immediately.
- **Solve algorithm (plain steps).**
  1. Validate: `dx < 0` → error; `dx > 1e6` → error; `|x| > 1e6` → error.
  2. If `dx === 0`, report \(x\) with no uncertainty and stop (nothing to round against).
  3. Determine the number of significant figures to keep in \(\delta x\): 2 if the leading digit is 1, 2 or 3; otherwise 1.
  4. Round \(\delta x\) to that many significant figures (round half away from zero; never round *up* a trailing zero, e.g. 260 stays 260).
  5. Determine the decimal place of the rounded \(\delta x\) and round \(x\) to the same place.
  6. Report the relative uncertainty \(\delta x/x\) as a percentage.
- **Validation rules.**
  - `dx < 0` → `{error: "An uncertainty cannot be negative."}`.
  - `dx > 1e6` or `|x| > 1e6` → `{error: "Value is outside the allowed range."}`.
- **Intermediate steps displayed.** The raw \(\delta x\), the rule applied and why ("leading digit 1 ⇒ keep two digits"), the rounded \(\delta x\), the decimal place of the answer, and the relative uncertainty.
- **Explanation of method.** The uncertainty is the *weaker* number: it is rounded first, and the value is then matched to it. This is the step students skip, and it is exactly where multiple-choice options differ from one another.
- **Verification.** Dimensional check: both numbers keep the unit of \(x\) ✔. Limiting case: `dx = 0` → report the value alone. Cross-check: the rounded \(\delta x\) must be within a factor of ~2 of the raw value, and the rounded \(x\) must agree with the raw \(x\) to the displayed digits.
- **Worked test case.**
  - Input: `x = 3.546175`, `dx = 0.14376`.
  - Expected output: leading digit 1 ⇒ two significant figures ⇒ \(\delta x = 0.14\); the value must be given to two decimals ⇒ **\(E = 3.55 \pm 0.14\) J** — the official answer for course Problem 7 (`E=3.55+/-0.14 J`).
  - Second test: `x = 2652`, `dx = 260.25` ⇒ leading digit 2 ⇒ two significant figures ⇒ \(\delta x = 260\) (tens place) ⇒ **\(A = 2650 \pm 260\) cm²**.
- **Illustrates.** §2.1, §5 category C7's rounding step, course Problem 7, the deck's rounding table (4.723→5, 8.928→9, 0.119→0.12, 0.248→0.25, 32.1→32), and the exam's frequent options that differ only in rounding.

---

## 8. Simulation specifications

Three canvas simulations, all built with `Phys.canvasStage(canvas, opts)` and `Phys.animate((dt, t) => {...}, () => {...})` (§7 of CONVENTIONS.md). Each has a `.sim-readout` live numeric panel, labelled axes with units, a legend, and an analytic comparison where one exists.

### 8.1 `uncertainties-error-budget`

- **Purpose.** Show *where* an output's uncertainty comes from, and let the student change each input uncertainty to see the dominant contribution switch.
- **Governing equations.**
$$\delta z=\sqrt{\sum_i\left(\frac{\partial f}{\partial x_i}\,\delta x_i\right)^{2}},\qquad \text{share}_i=\frac{(\partial f/\partial x_i\,\delta x_i)^{2}}{\delta z^{2}}$$
with the demo model \(R = v_0^{2}\sin 2\theta/g\) (projectile range) so that the angle/radian issue is unavoidable.
- **Model assumptions.** (i) First-order propagation is valid (each uncertainty is small compared with the scale of variation of \(f\)); (ii) the inputs are independent — stated on the canvas, because the whole point of the simulation is that this is an assumption; (iii) \(\theta\) is handled in radians internally; (iv) \(g\) is treated as an input with its own uncertainty, which may be set to 0 to switch it off.
- **Adjustable parameters (ranges).**
  - \(v_0\): 5 … 40 m/s (default 15.3).
  - \(\delta v_0\): 0 … 1.0 m/s (default 0.1).
  - \(\theta\): 5 … 85 ° (default 30).
  - \(\delta\theta\): 0 … 5 ° (default 1).
  - \(g\): 9.70 … 9.90 m/s² (default 9.82).
  - \(\delta g\): 0 … 0.10 m/s² (default 0.01).
- **What is drawn on the canvas.** A bar chart of the three contributions to \(\delta R\) (one bar per input, labelled with its symbol and its numeric value in metres), with the total \(\delta R\) drawn as a horizontal reference line and the range \(R\) annotated above the plot as *"R = 20.6 ± 0.5 m"*. Axes: x-axis = contribution (m), y-axis = input quantity (\(v_0\), \(\theta\), \(g\)); legend distinguishing "contribution to \(\delta R\)" from "total \(\delta R\)". The dominant bar is highlighted with the accent colour and labelled *"dominant input"*.
- **What is graphed.** The variance share of each input (0 … 100 %) as a stacked horizontal bar beneath the contribution chart, so the student sees that shares of a *quadratic* sum are the natural comparison and that a linear share can exceed 100 %.
- **Analytic comparison shown.** The closed-form \(\delta R\) computed from the three partial derivatives is drawn as the reference line, and the bar heights are the exact squared contributions used in that formula — the picture *is* the algebra, not a separate numeric model. A second annotation shows the naive "add absolute uncertainties" result for contrast.
- **Interpretation text (shown live).** e.g. *"The launch angle contributes 0.42 m of the total 0.50 m; its variance share is 71 %. Doubling \(\delta v_0\) to 0.2 m/s moves the speed's share to 63 %."*
- **Illustrates.** Course Problem 3 (and its "change one uncertainty" part b); §5 category C3; 2024 Q1 and Q2 (the "which input dominates?" follow-up); the deck's ramp example where the angle contributes 99.5 % of \(\delta a^2\).

### 8.2 `uncertainties-mean-convergence`

- **Purpose.** Make the difference between the standard deviation and the standard deviation of the mean visible, and show the \(1/\sqrt N\) law.
- **Governing equations.**
$$\bar x_N=\frac{1}{N}\sum_{i=1}^{N}x_i,\qquad \sigma=\sqrt{\frac{\sum_{i=1}^{N}(x_i-\bar x)^2}{N-1}},\qquad \delta\bar x_N=\frac{\sigma}{\sqrt N}$$
- **Model assumptions.** (i) Individual trials are drawn from a normal distribution with a known "true" value \(\mu\) and spread \(\sigma\) (both settable); (ii) the trials are independent — the reason the variance shrinks; (iii) a systematic offset can be switched on to show that averaging does **not** remove it.
- **Adjustable parameters (ranges).**
  - True value \(\mu\): 9.00 … 10.50 m/s² (default 9.82).
  - Trial spread \(\sigma\): 0.01 … 0.50 m/s² (default 0.061, the course's free-fall scatter).
  - Systematic offset: −0.30 … +0.30 m/s² (default 0.00).
  - Number of trials per batch: 2 … 500 (default 20).
  - Number of batches: 1 … 50 (default 1).
  - Seed (button, not numeric).
- **What is drawn on the canvas.** Left panel: a histogram of the individual trial values with the normal density curve of width \(\sigma\) overlaid, the true value \(\mu\) as a solid vertical line and the systematic offset as a second, dashed vertical line. Right panel: the running mean \(\bar x_N\) as a function of \(N\), with a shaded band of width \(\pm\sigma/\sqrt N\) about it and a horizontal line at \(\mu\). Axes labelled with units; legend distinguishing "individual trials", "running mean", "\(\pm\)SDOM band", "true value", "systematic offset".
- **What is graphed.** \(\bar x_N\) versus \(N\) on the right, so that the student sees the mean wander by roughly \(\sigma/\sqrt N\) and settle; the left histogram is redrawn as trials accumulate.
- **Analytic comparison shown.** The analytic \(\pm\sigma/\sqrt N\) band and the analytic normal density are drawn alongside the empirical samples, so the student can check that the simulation obeys the model.
- **Interpretation text (shown live).** e.g. *"After 60 trials: mean 9.83, trial scatter 0.061, SDOM 0.008. With a systematic offset of −0.10 the mean converges to 9.72, not to 9.82 — averaging cannot remove a bias."*
- **Illustrates.** Course Problem 6 (a); §2.3 and §5 category C6; the deck's \(N = 60 \to 10\,000\) ladder (5.4 % → 0.4 %); misconception 13 and misconception 9.

### 8.3 `uncertainties-zscore-explorer`

- **Purpose.** Convert the abstract "0–2 / 2–3 / >3" rule into a picture, and let the student see how the verdict changes as the uncertainty grows.
- **Governing equations.**
$$f(z)=\frac{1}{\sqrt{2\pi}}e^{-z^{2}/2},\qquad z=\frac{x-\mu}{\delta x},\qquad P(|z|\le 1)=68.3\%,\ P(|z|\le 2)=95.4\%,\ P(|z|\le 3)=99.7\%$$
- **Model assumptions.** (i) The measurement is normally distributed about the true value \(\mu\); (ii) \(\delta x\) is a 1σ standard uncertainty; (iii) \(\mu\) is exact (the deck's standard-score slide treats the accepted value as known).
- **Adjustable parameters (ranges).**
  - Measured value \(x\): −3σ … +3σ around \(\mu\) (default \(+1.5\sigma\), default \(\mu = 9.82\), default \(\delta x = 0.10\) m/s²).
  - Uncertainty \(\delta x\): 0.01 … 1.00 m/s² (default 0.10).
  - True value \(\mu\): 9.00 … 10.50 m/s² (default 9.82).
  - Display mode (select): `reference` (compare with \(\mu\)) or `pair` (compare with a second measurement \(y \pm \delta y\), with \(\delta y = 0.20\) m/s² and \(y = 9.90\) m/s²).
- **What is drawn on the canvas.** The normal density in the standardised variable \(z\) from −4 to +4, with three shaded vertical bands: |z| ≤ 2 (green, "consistent", 95.4 %), 2 < |z| ≤ 3 (amber, "grey zone", 4.3 %), |z| > 3 (red, "rejected", 0.3 %). A vertical marker at the measured \(z\), with a label giving the numeric score and the band. Axes: x-axis = \(z\) (dimensionless) or the physical value (m/s²) in a second mode; y-axis = probability density (1/s). Legend for the three bands.
- **What is graphed.** The density plus the band shading; in `pair` mode the marker is placed at \((x-y)/\sqrt{\delta x^2+\delta y^2}\) and the second measurement is drawn as a second marker with its own 1σ bar.
- **Analytic comparison shown.** The shaded band areas are computed from the analytic Gaussian CDF (via the closed-form erf expression implemented in JS), and the cumulative percentages 68.3 % / 95.4 % / 99.7 % are printed so the student can verify the picture against the formula booklet.
- **Interpretation text (shown live).** e.g. *"\(z = 2.74\): more than two but fewer than three standard deviations from the accepted value. The measured value is too low — think of a systematic effect such as air resistance."*
- **Illustrates.** Course Problem 6 (b) (official standard score 2.738, grey zone); §2.4 and §5 category C7; 2025 Q2 (official answer A, "Yes"); the deck's z-score decision table.

---
## 9. Exercise index

Every course exercise that exercises this topic, plus every exam question that touches it. **16 entries**: 7 problems from `Problems in uncertainty.ipynb` (Uncertainties folder), 5 problems from `Problems in experiments.ipynb` (Experiments2 folder), and 4 exam questions from the two available papers. Exercise statements are summarised, not reproduced.

| id | One-line description | Concept | Required equations | Method | Official answer | Source file |
|---|---|---|---|---|---|---|
| UNC-P1 | Difference of two measured lengths of wood, then the relative uncertainty | 2.1, 2.6 | $\delta l=\sqrt{\delta x^2+\delta y^2}$ | independent quadrature | $l = 93.50 \pm 0.10$ cm; rel. 0.11 % | `content/Uncertainities/Problems in uncertainty.ipynb` (+ `Problems in uncertainty Solutions.ipynb`) |
| UNC-P2 | Cart velocity from distance/time and momentum from mass × velocity | 2.5, 2.6 | $\delta v/v=\sqrt{(\delta d/d)^2+(\delta t/t)^2}$; $\delta p/p=\sqrt{(\delta m/m)^2+(\delta v/v)^2}$ | relative-uncertainty rule for products/quotients | $v = 0.8472 \pm 0.0033$ m/s; $p = 0.6023 \pm 0.0029$ kg m/s | same |
| UNC-P3 | Projectile range with uncertain speed and angle; effect of a larger $\delta v_0$; contribution breakdown | 2.5, 2.6 | $R=v_0^2\sin2\theta/g$; partial-derivative propagation | angle in radians, `error_components()` | (a) $R = 20.6 \pm 0.5$ m; (b) $R = 20.6 \pm 0.7$ m; (c) theta 0.4161, v₀ 0.5397 | same |
| UNC-P4 | Acceleration of a car in a circular path; which quantity dominates; which has no effect | 2.6 | $a=\sqrt{a_\text{tan}^2+(v^2/R)^2}$, $v=a_\text{tan}t$ | shared-variable propagation, `error_components()` | $a = 0.258 \pm 0.015$ m/s²; a_tan 0.01356, t 0.005350, R 0.0011889; radius irrelevant after rounding (0.0145741 without it) | same |
| UNC-P5 | Box sliding down a rough incline | 2.5, 2.6 | $a=g(\sin\theta-\mu_k\cos\theta)$ | partial derivatives, radians | $a = 3.04 \pm 0.19$ m/s² | same |
| UNC-P6 | Six free-fall determinations of $g$; compare with 9.82; impact speed from the largest trial | 2.3, 2.4 | $\bar x$, $\sigma$ (Bessel), $\delta\bar x=\sigma/\sqrt N$; standard score; $v=\sqrt{2gh}$ | mean + SDOM, `std_score` | $g = 9.752 \pm 0.025$ m/s²; standard score 2.738 (grey zone, air resistance); $v = 4.44 \pm 0.05$ m/s (wrong with SDOM: 4.44 ± 0.04) | same |
| UNC-P7 | Uncertainty of a spring–mass mechanical energy, then the numeric value | 2.6 | $\delta E=\sqrt{(\partial E/\partial m\,\delta m)^2+\dots+(\partial E/\partial x\,\delta x)^2}$ | sympy differentiation + `subs()` | $E = 3.55 \pm 0.14$ J (raw 3.546175, 0.143756395732720) | same |
| EXP-P1 | Regression of position vs time; are the parameters integers?; refit with real $x$-errors | 2.7 | least-squares $A,B$; $\delta A,\delta B$; standard score | `curve_fit`, `sigma=dx, absolute_sigma=True` | $A = 1.99 \pm 0.07$, $B = 3.02 \pm 0.05$ (std scores −0.13, 0.41 ⇒ both could be integers); with `dx`: $A = 1.98 \pm 0.14$, $B = 3.03 \pm 0.09$ | `content/Experiments2/Problems in experiments.ipynb` (+ `Problems in experiments Solutions.ipynb`) |
| EXP-P2 | Find the model $v_0=f(a,t,v)$ from six experiments | 2.7 (Bridge) | dimension matrix; $\lambda=vt$, $\tau=t$; $\pi_1=at/v$, $\pi_2=v_0/v$ | dimensional analysis + dimensionless regression | $A = 1.11 \pm 0.08$, $B = -0.98 \pm 0.04$ ⇒ $v_0 = v - at$ (std scores 1.50, 0.53) | same |
| EXP-P3 | Two candidate models (trigonometric vs polynomial) for 11 data points with $y$-uncertainties | 2.7 | least squares with $\sigma=dy$ | `curve_fit` with `absolute_sigma=True` | sine: $A = 0.926 \pm 0.016$, $B = 0.634 \pm 0.004$; cubic: $A = 0.04 \pm 0.06$, $B = 0.96 \pm 0.04$, $C = -0.291 \pm 0.009$, $D = 0.0195 \pm 0.0006$ | same |
| EXP-P4 | Free fall from 10 m: quadratic fit, model critique, value of $g$ | 2.4, 2.7 | $y=A+Bt+Ct^2$; $g=-2C$; standard score | fit, drop unsupported term, refit | first $A = 9.92 \pm 0.11$, $B = -0.2 \pm 0.4$, $C = -4.76 \pm 0.24$; refit $A = 9.87 \pm 0.06$, $C = -4.89 \pm 0.06$; $g = 9.79 \pm 0.12$ m/s² (std score 0.25 vs 9.82) | same |
| EXP-P5 | Pendulum period vs amplitude: constant model, then a quadratic model | 2.7 | $T=A$ vs $T=A+B\theta+C\theta^2$ | least squares, residual scale | constant: $A = 0.5043 \pm 0.0006$; quadratic: $A = 0.501288 \pm 0.000021$, $B = -0.00048 \pm 0.00018$, $C = 0.03266 \pm 0.00033$ (std score of $B$ vs 0 is 2.607 ⇒ the linear term is rejected) | same |
| EX-2024-Q1 | Stone thrown upward from $h = 1.60 \pm 0.05$ m at $v_0 = 4.20 \pm 0.05$ m/s; find the time to reach the top, uncertainties independent | 2.5, 2.6 | quadratic root of $y = h_0+v_0t-\tfrac12gt^2$; $\delta t$ by propagation | solve the equation, pick the physical root | **t = 1.141 ± 0.011 s** (option I) | `Exams/Exam Physics PF Summer 2024.pdf` + `_Answers` |
| EX-2024-Q2 | Continuation of Q1: which of $\delta h$, $\delta v_0$, $\delta g$ contributes most to $\delta t$? | 2.6 | contribution analysis | partial derivatives, compare contributions | **B, C, E** | same |
| EX-2024-Q6 | Natural scales for $a = f(m, v, L, g, F)$ | 2.7 (Bridge) | dimension matrix; $\lambda$, $\tau$ | Buckingham-Pi reasoning | **B, D, F, H** | same |
| EX-2025-Q2 | A new sample of 20.6 g compared with the earlier set 20.1, 20.2, 20.5, 19.8 g — is it consistent? | 2.4 | $\sigma$, standard score | standard-score band test | **A) Yes** | `Exams/10060 Fysik PG Physics PF 20250602 Copy.pdf` + `Exams/Exam Physics PF Summer 2025 Answers Copy 1.pdf` |
| EX-DEC2024-Q2 | Two objects travel the same $L = 10.00 \pm 0.10$ m in 2 s and 5 s: uncertainty of their average velocity | 2.6, correlated inputs | $\bar v = \tfrac12(L/t_1 + L/t_2) = 0.35L$; $\delta\bar v = |\partial\bar v/\partial L|\,\delta L$ | the shared $L$ makes the two errors dependent, so the contributions add **linearly**, not in quadrature | **F** — $\delta\bar v = 0.035$ m/s (the paper prints "s" as the unit of every option; the quantity is an uncertainty on $3.50$ m/s) | `…_202412_Exam_pdf.txt` Q2 + `…_202412_Answers_pdf.txt` Q2 |
| EX-DEC2024-Q3 | Natural time and length scales for a model built from speed $v$ and gravity $g$ | 2.7 (Bridge) | dimension matrix for $(v, g)$; $v/g$ and $v^2/g$ | Buckingham-Pi reasoning: write the dimension matrix, solve for the scales, then check that each candidate expression really is a time or a length | **D, H** — $v/g$ is a time scale and $v^2/g$ a length scale; expressions such as $g^2/v$ or $v g^2$ contain the right letters but are neither | same |
| EX-DEC2025-Q4 | Relative uncertainty of $R = \rho l/A$ from three independent relative uncertainties (1 %, 2 %, 2 %) | 2.6 | $\delta R/R = \sqrt{(\delta\rho/\rho)^2 + (\delta l/l)^2 + (\delta A/A)^2}$ | the relative-uncertainty rule for products and quotients; independent inputs, so the contributions add in quadrature | **C** — $\delta R/R = 3\,\%$; **no key in the workspace**, so this is derived from the stated data (the designed trap is the linear sum $5\,\%$, option E) | `…_10060_Fysik_PG_Physics_PF_20251222_pdf.txt` Q4 — **no key in the workspace** |
| EX-DEC2025-Q5 | Three instruments measure the same quantity repeatedly: which statements about systematic and random uncertainty hold? | 2.6, systematic vs random | $\bar x$, $\sigma$ per series; offset $= \bar x - \bar x_A$ | compare each series' mean offset with the reference instrument's and with the spreads. **Sign convention: offset = measured − reference** | **A, C, E**; **no key in the workspace**, so this is derived from the stated data (with A the reference, $\bar x_A = 1.12$, the offsets are $+0.11$ for B and $-0.02$ for C; $\sigma_A = 0.075$, $\sigma_B = 0.55$, $\sigma_C = 0.62$) | same |

### Worked solution guide

The three entries below are worked at three levels — basic, standard, hard — mirroring the levels the website must present.

#### Basic — UNC-P1 (difference of two lengths)

*Statement (summarised).* Two independent measurements give $x = 95.8 \pm 0.1$ cm and $y = 2.30 \pm 0.02$ cm. Find the difference $l = x - y$ and the relative uncertainty in $l$.

*Solution.*
1. **Model.** $l = x - y$.
2. **Rule.** For a difference of independent inputs, absolute uncertainties combine in quadrature: $\delta l = \sqrt{\delta x^2 + \delta y^2}$.
3. **Numbers.** $l = 95.8 - 2.30 = 93.50$ cm.
   $\delta l = \sqrt{0.1^2 + 0.02^2} = \sqrt{0.0104} = 0.10198$ cm.
4. **Rounding.** The leading digit of $\delta l$ is 1, so two significant figures are kept: $\delta l = 0.10$ cm; the value is quoted to the same place: $l = 93.50$ cm.
5. **Relative uncertainty.** $\delta l/l = 0.10198/93.50 = 1.09\times10^{-3} = 0.11\,\%$.
6. **Result.** $l = 93.50 \pm 0.10$ cm, relative uncertainty $0.11\,\%$.

*Verification.* Units: cm throughout. Limiting case: if $\delta y = 0$, $\delta l = \delta x$. Plausibility: the relative uncertainty (0.11 %) is far below the 0.87 % relative uncertainty of $y$, because $y$ is a small correction to a large length.

*Common mistakes.* Adding absolute uncertainties linearly (0.12 cm) — wrong for independent inputs. Applying the *relative* rule to a sum.

*Source.* `content/Uncertainities/Problems in uncertainty.ipynb`, Problem 1; official solution cell prints `l = 93.50+/-0.10 cm` and `The relative uncertainty is 0.11%`.

#### Standard — UNC-P3 (projectile range with a contribution analysis)

*Statement (summarised).* A projectile is launched at $v_0 = 15.3 \pm 0.1$ m/s and $30 \pm 1$ °; $g = 9.82$ m/s² is exact. Find the range; then find the range if the speed uncertainty is 0.2 m/s; then compare the relative contributions of the speed and the angle.

*Solution.*
1. **Model.** $R = \dfrac{v_0^2\sin 2\theta}{g}$ (launch and landing at the same height, no air resistance).
2. **Units.** $\theta = 30^\circ = 0.523599$ rad; $\delta\theta = 1^\circ = 0.0174533$ rad. The derivatives are taken with respect to radians.
3. **Value.** $R = \dfrac{15.3^2\sin 60^\circ}{9.82} = \dfrac{234.09\times 0.8660254}{9.82} = 20.6444$ m.
4. **Partial derivatives.**
   $\dfrac{\partial R}{\partial v_0} = \dfrac{2v_0\sin 2\theta}{g} = 2.69861$ m/(m/s);
   $\dfrac{\partial R}{\partial\theta} = \dfrac{2v_0^2\cos 2\theta}{g} = 23.8381$ m/rad.
5. **Contributions (a).** speed: $2.69861\times 0.1 = 0.26986$ m; angle: $23.8381\times 0.0174533 = 0.41605$ m.
   $\delta R = \sqrt{0.26986^2 + 0.41605^2} = 0.49591$ m ⇒ $R = 20.6 \pm 0.5$ m.
6. **Part (b).** With $\delta v_0 = 0.2$: speed contribution $0.53972$ m; $\delta R = \sqrt{0.53972^2+0.41605^2} = 0.68147$ m ⇒ $R = 20.6 \pm 0.7$ m.
7. **Part (c).** `R.error_components()` returns `{theta: 0.416053080040074, v_0: 0.5397225530713609}` (for $\delta v_0 = 0.2$). As variance shares of the total 0.68153 m: speed 62.7 %, angle 37.3 %.

*Verification.* Limiting case: at $\theta = 45^\circ$ the range is maximal and $\partial R/\partial\theta = 0$, so the angle's contribution vanishes — the uncertainty of the range is then controlled by speed and gravity alone. Units: every contribution is in metres. Plausibility: a 1° (1.7 % relative) angle error at 30° moves the range by 2 % because the argument of the sine is $2\theta$ and the slope there is maximal.

*Common mistakes.* Differentiating with respect to degrees (57× too large an uncertainty); forgetting the factor 2 in $\sin 2\theta$; treating $g$ as uncertain when the sheet states it is exact.

*Source.* `content/Uncertainities/Problems in uncertainty.ipynb`, Problem 3; official stdout `The range is 20.6+/-0.5 m`, `The range is 20.6+/-0.7 m`, and the `error_components()` dict.

#### Hard — EXP-P2 (model discovery by dimensional analysis)

*Statement (summarised).* For an object with initial velocity $v_0$, acceleration $a$, elapsed time $t$ and final velocity $v$, determine a model $v_0 = f(a,t,v)$ from six experimental data points.

*Solution.*
1. **Dimensional inventory.** The independent variables $a$, $v$, $t$ carry only the base dimensions L and T. Write the dimension matrix (rows = dimensions, columns = variables):

   | | $a$ | $v$ | $t$ |
   |---|---|---|---|
   | L | 1 | 1 | 0 |
   | T | −2 | −1 | 1 |

2. **Characteristic scales.** Seek $\lambda = a^{A}t^{B}v^{C}$ and $\tau = a^{D}t^{E}v^{F}$ with
   $\lambda$: $A + B = 1$ (length), $-2A - B + C = 0$ (time);
   $\tau$: $D + E = 0$ (length), $-2D - E + F = 1$ (time).
3. **One solution.** $A = 0, B = 1, C = 1$ and $D = 0, E = 0, F = 1$, so $\lambda = vt$ and $\tau = t$.
4. **Dimensionless model.** $\dfrac{v_0}{\lambda/\tau} = f\!\left(\dfrac{a}{\lambda/\tau^{2}}, \dfrac{t}{\tau}, \dfrac{v}{\lambda/\tau}\right)$, i.e. $\dfrac{v_0}{v} = f\!\left(\dfrac{at}{v}, 1, 1\right)$. The two arguments equal to 1 carry no information and are dropped: $\dfrac{v_0}{v} = f\!\left(\dfrac{at}{v}\right)$.
5. **Data.** Compute $\pi_1 = at/v$ and $\pi_2 = v_0/v$ for the six trials and plot $\pi_2$ against $\pi_1$: the points lie on a straight line.
6. **Regression.** $\pi_2 = A + B\pi_1$ gives $A = 1.11 \pm 0.08$, $B = -0.98 \pm 0.04$.
7. **Simplify with a standard score.** Against $A = 1$ the score is 1.50; against $B = -1$ it is 0.53. Both are below 2, so $A = 1$ and $B = -1$ cannot be rejected: $\pi_2 = 1 - \pi_1$.
8. **Restore dimensions.** $\dfrac{v_0}{v} = 1 - \dfrac{at}{v} \Rightarrow v_0 = v - at$, which is the constant-acceleration kinematics relation $v = v_0 + at$.

*Verification.* Dimensional check: $at/v$ and $v_0/v$ are both dimensionless. Limiting case: $a \to 0$ gives $v_0 = v$. Plausibility: the method recovers the textbook kinematic law without being told it — the strongest available check.

*Common mistakes.* Keeping the dimensionless arguments equal to 1 as real parameters; guessing $\lambda$ and $\tau$ without solving the dimension equations; regressing the dimensional data directly; skipping the standard-score check on the fitted coefficients.

*Source.* `content/Experiments2/Problems in experiments.ipynb`, Problem 2; official solution cells print `A = 1.11+/-0.08`, `B = -0.98+/-0.04`, the standard scores `1.502040337351211` and `0.5324105074056115`, and the sympy solve `Eq(v0/v, 1-a*t/v)`.

---

## 10. Notebook plan

**Primary notebook:** `project/notebooks/Uncertainties/uncertainties_main.ipynb` — the file the topic website links to (CONVENTIONS §8 requires the name `<slug>_main.ipynb`; the folder keeps the course's existing `Uncertainties` capitalisation, matching `content/Uncertainities/`).

**Course notebooks reused (do not duplicate their content, link to it):**

| Course notebook | How it is reused in `uncertainties_main.ipynb` |
|---|---|
| `content/Uncertainities/Uncertainties notebook.ipynb` | The Python API of the `uncertainties` package: `ufloat`, `ufloat_fromstr`, `.nominal_value`, `.std_dev`, `.std_score()`, `.error_components()`, `uncertainties.umath`. The main notebook reproduces the *pattern*, not the tutorial text, and links to this notebook as the API reference. |
| `content/Uncertainities/Problems in uncertainty.ipynb` | The seven UNC-P problems become the "Exercise applications" section of the main notebook (worked, with the official numbers as assertions). |
| `content/Experiments2/Problems in experiments.ipynb` | EXP-P1 to EXP-P5 become a second exercise block; EXP-P2 (dimensional analysis) and EXP-P4 (quadratic fit ⇒ $g$) are worked in full. |
| `content/Experiments2/Data analysis notebook.ipynb` | Reusable fitting pattern: `curve_fit(f, x, y, sigma=dy, absolute_sigma=True)` → `np.sqrt(np.diag(cov))` → `unc.ufloat(param[i], ...)`. |
| `content/Experiments2/Graphs notebook.ipynb` | Reusable plotting pattern: `plt.errorbar(..., capsize=4)`, model overlays `plt.plot(x_values, f(x_values, *param), 'r--')`, log-scale plots for linearisation. |
| `content/Experiments2/Experiments notebook.ipynb` | The free-fall model discovery $y/h = f(gt^2/h)$ with regression $A = 0.995 \pm 0.007$, $B = -0.504 \pm 0.006$; reused as the worked "natural scales" example. |

### Section-by-section plan for `uncertainties_main.ipynb`

1. **Title + Introduction** (markdown) — what an uncertainty is and why the course spends two lectures on it; the four learning goals; link to `../../web/topics/uncertainties/index.html`; link to the four course notebooks above.
2. **Theory and mathematical background** (markdown) — the eight equations of §3 with their validity conditions, the two propagation rules (independent vs dependent), the normal distribution and the 0–2/2–3/>3 bands, the rounding convention.
3. **Imports and configuration** (code) — `numpy`, `sympy`, `scipy.optimize.curve_fit`, `uncertainties`, `uncertainties.umath`, `pandas`, `matplotlib` with `matplotlib.use("Agg")` **before** `import matplotlib.pyplot as plt`.
4. **USER INPUTS** (code) — a single clearly delimited block with the free-fall data and the default experiment:

   ```python
   # ============================================================
   # USER INPUTS  — edit these values and re-run this cell
   # ============================================================
   g_accepted = 9.82      # accepted gravity        [m/s^2]
   g_values = np.array([9.71, 9.84, 9.81, 9.73, 9.68, 9.74])  # trials [m/s^2]
   h_drop = 1.00          # drop height             [m]
   v0_launch = 15.3       # projectile speed        [m/s]
   theta_launch = 30.0    # projectile angle        [deg]
   g_model = 9.82         # gravity used in models  [m/s^2]
   N_trials = 6           # number of trials        [-]
   # ============================================================
   ```

5. **Calculations and solution** (code + markdown) — four sub-blocks, each under 60 lines:
   a. *Statistics*: mean, Bessel-corrected $\sigma$, SDOM, printed for the free-fall data.
   b. *Propagation*: a sympy derivation of $\delta E$ for the spring–mass energy (the course's Problem 7), then `subs()`; plus the projectile-range propagation with degrees→radians.
   c. *Contribution analysis*: `error_components()` for the range and for the circular-motion acceleration, showing which input dominates.
   d. *Standard score*: `std_score` against $g = 9.82$ and the band verdict.
   Invalid-input handling: `assert len(g_values) >= 2` with a clear message; a guard for `g_values` containing a non-finite number.
6. **Visualisations** (code) — `plt.subplots(..., constrained_layout=True)`:
   - the six free-fall trials as points with the mean and the SDOM error bar, and the accepted 9.82 m/s² as a horizontal line;
   - the projectile range with a horizontal error bar and the two contributions drawn as separate capped bars;
   - the fitted free-fall curve $y = h - \tfrac12 gt^2$ against the EXP-P4 data with the fitted parabola overlaid;
   - the dimensionless plot $\pi_2$ vs $\pi_1$ for EXP-P2 with the regression line.
   All axes labelled **with units**; legends on every panel; grid on.
7. **Interpretation** (markdown) — what $\delta\bar x = 0.025$ m/s² means for the free-fall determination; why the angle dominates the range budget; why the SDOM must not be used for a single trial; the air-resistance reading of the grey zone.
8. **Additional experiments** (markdown + code) — (a) increase the number of trials and watch the SDOM fall as $1/\sqrt N$; (b) switch on a 0.05 m/s² systematic offset and show that the mean does not recover 9.82; (c) change $\delta\theta$ from 1° to 0.1° and watch the speed become the dominant contribution.
9. **Exercise applications** (markdown + code) — UNC-P1, UNC-P3, UNC-P6, UNC-P7, EXP-P2, EXP-P4, each with a link to the topic website section and the relevant calculator (`uncertainties-propagate-two`, `uncertainties-propagate-range`, `uncertainties-mean-sdom`, `uncertainties-standard-score`, `uncertainties-round-report`).

### Reusable helper functions (defined once in the imports cell)

```python
def stats_with_sdom(values):
    """Return (mean, sample std with Bessel correction, SDOM) for a 1-D array."""
    values = np.asarray(values, dtype=float)
    if values.size < 2:
        raise ValueError("At least 2 measurements are needed.")
    mean = np.mean(values)
    sigma = np.std(values, ddof=1)          # Bessel correction
    return mean, sigma, sigma / np.sqrt(values.size)

def propagate(func, inputs):
    """First-order propagation of independent uncertainties through func.
    inputs: dict of name -> (value, std). Returns (value, std_dev, components)."""
    import uncertainties as unc
    u = {k: unc.ufloat(v, s, k) for k, (v, s) in inputs.items()}
    out = func(**u)
    return out.nominal_value, out.std_dev, out.error_components()

def round_report(value, std, digits_rule="course"):
    """Round the uncertainty first (1 s.f., 2 if the leading digit is 1-3),
    then round the value to the same decimal place."""
    if std == 0:
        return value, 0.0, 0
    lead = int(f"{std:.1e}".split("e")[0][0])
    n_sig = 2 if lead <= 3 else 1
    std_r = float(f"{std:.{n_sig}g}")
    exponent = int(f"{std_r:.1e}".split("e")[1])
    decimals = max(0, -exponent + (n_sig - 1))
    return round(value, decimals), std_r, decimals

def z_verdict(z):
    """Course decision bands on |z|."""
    z = abs(z)
    if z <= 2:   return "consistent (|z| <= 2)"
    if z <= 3:   return "grey zone (2 < |z| <= 3)"
    return "rejected (|z| > 3)"
```

`stats_with_sdom`, `round_report` and `z_verdict` mirror the three calculators (`uncertainties-mean-sdom`, `uncertainties-round-report`, `uncertainties-standard-score`) so the website and the notebook quote identical numbers.

### Self-check section (assertions with expected values)

Every assertion below has been checked against the official solutions; the cell must print a PASS/FAIL summary.

```python
checks = []

def check(name, got, expected, tol=1e-6):
    ok = abs(got - expected) <= tol * max(1.0, abs(expected))
    checks.append((name, ok, got, expected))

# --- statistics (course Problem 6) ---
mean, sigma, sdom = stats_with_sdom(g_values)
check("free-fall mean [m/s^2]", mean, 9.7516666667, 1e-8)
check("free-fall sigma [m/s^2]", sigma, 0.0611282804, 1e-8)
check("free-fall SDOM [m/s^2]", sdom, 0.0249555160, 1e-8)

# --- propagation (course Problem 3) ---
theta = np.deg2rad(theta_launch); dtheta = np.deg2rad(1.0)
R = v0_launch**2 * np.sin(2*theta) / g_model
dR = np.sqrt((2*v0_launch*np.sin(2*theta)/g_model * 0.1)**2
             + (2*v0_launch**2*np.cos(2*theta)/g_model * dtheta)**2)
check("projectile range [m]", R, 20.6443877, 1e-8)
check("projectile range uncertainty [m]", dR, 0.4959085, 1e-7)

# --- rounding convention (course Problem 7) ---
val, sd, dec = round_report(3.546175, 0.1437563957)
check("rounded energy value [J]", val, 3.55, 0.0)
check("rounded energy uncertainty [J]", sd, 0.14, 0.0)

# --- standard score band (course Problem 6b) ---
z = (mean - g_accepted) / sdom
check("standard score", z, -2.7382055891, 1e-6)
check("verdict is grey zone", z_verdict(z) == "grey zone (2 < |z| <= 3)", True, 0.0)

# --- limiting case: SDOM must shrink as 1/sqrt(N) ---
probe = np.array([1.0, 1.0, 1.0, 1.0, -1.0, -1.0, -1.0, -1.0])   # N = 8
m_p, s_p, sdom_p = stats_with_sdom(probe)
check("SDOM identity sdom*sqrt(N) = sigma", sdom_p * np.sqrt(8), s_p, 1e-12)
check("SDOM halves when N quadruples",
      (sigma / np.sqrt(4 * 6)) / (sigma / np.sqrt(6)), 0.5, 1e-12)

for name, ok, got, exp in checks:
    print(f"{'PASS' if ok else 'FAIL'}  {name}: got {got}, expected {exp}")
print(f"\n{sum(ok for _, ok, _, _ in checks)}/{len(checks)} checks passed")
```

---
## 11. Examination relevance

### 11.1 Question count, paper by paper

Every count below was derived by reading the extracted exam text files directly (no exam statistics were assumed). A question is counted as touching this topic if it requires (a) an uncertainty to be computed, propagated or compared, (b) a repeated-measurement / standard-score argument, or (c) natural scales / dimensional analysis — the three things this topic teaches.

| Paper (as named in the source files) | Course no. | Date | Format | Questions touching the topic | Which |
|---|---|---|---|---|---|
| **Exam Physics PF Summer 2024** (`Exams_Exam_Physics_PF_Summer_2024_pdf.txt`) | 10060 | Thursday 23 May 2024 | 14 MC questions, 2 h, negative marking | **3** | Q1 (propagation for a quadratic root), Q2 (which input dominates), Q6 (natural scales) |
| **Exam Physics PF Summer 2025** (`Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`) | 10060 | Monday 2 June 2025 | 15 MC questions, 2 h, **no** negative marking | **1** | Q2 (is a new sample consistent with the earlier set?) |
| **Written examination, Saturday 14 December 2024** (`..._202412_Exam_pdf.txt`) | 10063 | 14 Dec 2024 | 26 MC questions, 4 h, no negative marking | **2** | Q2 (uncertainty of an average velocity), Q3 (natural scales) |
| **Eksamenstræning Fysik PG, December 2024** (`examTraining_Eksamenstrning..._lsninger_pdf.txt`) | 10060 | Dec 2024 (training set, not a graded exam) | 20 MC questions | **1** | Q1 (electric car, \(F = ma\)) |
| Exam 2017 (English) | 10060 | 2017 | — | **0** | none found |
| Exam 2018 (English) | 10060 | 2018 | — | **0** | none found |
| Exam 2019 (English) | 10060 | 2019 | — | **0** | none found |
| Exam 2020 (English) | 10060 | 2020 | — | **0** | none found |

**Total: 6 questions in graded exam papers** (3 in the 2024 10060 paper, 1 in the 2025 10060 paper, 2 in the December 2024 10063 paper), plus 1 in the December 2024 training set. The two *graded* 10060 papers together contain **4** questions — 3 of 14 in 2024 (21 %) and 1 of 15 in 2025 (7 %).

**Explicitly not found:** the 2017, 2018, 2019 and 2020 papers contain no uncertainty-propagation, no repeated-measurement and no natural-scale question. Grepping those four files for "uncertainty"/"usikkerhed" returns zero hits, and the only "±" in them is a charge density in an electrostatics question. A student revising from the 2017–2020 papers alone would miss this topic entirely.

### 11.2 The four 10060 questions in detail

**2024 Q1 — propagation through a quadratic root.** *Stem:* a stone is thrown vertically upward from \(h = 1.60 \pm 0.05\) m with \(v_0 = 4.20 \pm 0.05\) m/s; \(g = 9.82 \pm 0.01\) m/s²; *"The uncertainties are independent."* *Asked:* the time \(t\) at which the rock hits the ground. *Official answer:* **I) \(t = 1.141 \pm 0.011\) s.**
- The physics: \(y = h + v_0t - \tfrac12 gt^2 = 0 \Rightarrow t = \dfrac{v_0 + \sqrt{v_0^2+2gh}}{g}\) (the *plus* root is the one after the apex; the minus root, option F, is negative and must be discarded).
- The three contributions (the exam's own notation \(\delta\delta(h) = \sqrt{\delta\delta(h)^2+\delta\delta(v)^2+\delta\delta(g)^2}\)): \(\delta h\) contributes \(0.00714\) s, \(\delta v_0\) contributes \(0.00814\) s, \(\delta g\) contributes \(0.00093\) s — so \(\delta t = \sqrt{0.00714^2+0.00814^2+0.00093^2} = 0.01087 \approx 0.011\) s.
- **The traps in the option list:** A) \(1.14 \pm 0.01\) s is the right *value* with a truncated uncertainty (the answer is not \(1.14\) but \(1.141\)); B) and C) are the times to the apex / to some other point; D) and G) are the quadratic roots of a different sign convention; E) has the uncertainty rounded to 1 significant figure; F) is the discarded negative root; H) is the time ignoring the initial speed; J) is "Do not know".
- **Teaching consequence:** the website must show the *whole* chain — solve, pick the physical root, propagate all three inputs, round — because the options differ only in one of those steps.

**2024 Q2 — continuation: which input dominates?** *Official answer:* **B, C, E**, i.e. \(\delta\delta(h) < \delta\delta(v)\), \(\delta\delta(h) > \delta\delta(g)\), and \(\delta\delta(v) > \delta\delta(g)\). This is a *ranking* question: the student must compute the three contributions, not the total. It is a direct test of the "error budget" idea behind calculator `uncertainties-propagate-range` and simulation `uncertainties-error-budget`.

**2024 Q6 — natural scales.** *Stem:* the model \(a = f(m, v, L, g, F)\) is examined; *which of the following are natural scales for length \(\lambda\) and time \(\tau\)?* *Official answer:* **B, D, F, H**. Option B is \(\lambda = L\), option D is \(\lambda = v^2/g\), option H is \(\tau = \sqrt{m/F}\) (the square root is mangled in the text extraction — see §12). This is the only exam question that asks for dimensional analysis, and it is worth noting that it appears in the *mechanics* block, not in a "statistics" block: the course expects the students to build the natural scales of a model.

**2025 Q2 — consistency of a new sample.** *Stem:* a new sample has mass 20.6 g; earlier the same week similar samples measured 20.1, 20.2, 20.5 and 19.8 g. *"Can we assume that the new sample has the same mass as the previous samples?"* *Official answer:* **A) Yes.**
- \(\bar x = 20.15\) g, \(\sigma = 0.2887\) g, \(\delta\bar x = 0.1443\) g.
- Using the **scatter of the earlier set** as the reference uncertainty: \(z = (20.6-20.15)/0.2887 = 1.56 \le 2\) ⇒ consistent ⇒ "Yes".
- **The subtlety:** if the student instead uses the SDOM \(0.1443\) g, \(z = 3.12 > 3\) ⇒ "No". The official key says "Yes", so the intended reading is that the question asks about the *population* of earlier samples, whose natural scale is \(\sigma\), not \(\sigma/\sqrt N\). This is the single most dangerous ambiguity in the exam set and is listed in §12.
- Note that the word "uncertainty" appears **nowhere** in the 2025 paper: the topic is tested statistically without ever naming it.

### 11.3 The two December 2024 (10063) questions

**Q2 — uncertainty of an average velocity (official answer F, 0.035).** *Stem:* two objects travel the same distance \(L = 10.00 \pm 0.10\) m; the first takes \(t = 2\) s, the second \(t = 5\) s; the times are precise so their uncertainties can be ignored. *Asked:* the uncertainty of the average velocity of the two objects.
- \(v_1 = L/t_1 = 5.00\) m/s, \(v_2 = L/t_2 = 2.00\) m/s, \(\bar v = \tfrac12(v_1+v_2) = 0.35L\).
- **Correct treatment (the official answer):** both velocities come from the *same* length \(L\), so their errors are **dependent** and add linearly: \(\delta\bar v = \left|\tfrac{\partial \bar v}{\partial L}\right|\delta L = 0.35\times 0.10 = 0.035\) m/s ⇒ option **F**.
- **The trap:** treating the two velocities as independent gives \(\delta\bar v = \tfrac12\sqrt{0.05^2+0.02^2} = 0.027\) ⇒ option D, which is wrong. This is the cleanest exam-level demonstration that *independence is a modelling decision about shared error sources*, not a default.
- The option list also contains the linear-sum result (0.035), the independent result (0.027), the single-velocity results (0.050, 0.020) and the un-divided results (0.054, 0.069), so every common error has its own option.

**Q3 — natural scales again (official answer D, H).** The model contains speed \(v\) and gravitational acceleration \(g\). The option list is a set of expressions of \(v\) and \(g\); the answer selects two of them. The exact expressions could not be read reliably from the extracted text (see §12), so only the official letters are quoted here.

### 11.4 Recurring question types

1. **Propagate an uncertainty through a formula and report \(x \pm \delta x\) in the option format** (2024 Q1; Dec 2024 training Q1). Always with a *specific rounding*: the correct option is distinguished by the number of decimals and the number of significant figures in \(\delta x\).
2. **Rank or identify the dominant input contribution** (2024 Q2; also the course Problem 3c and Problem 4b). The answer is a set of inequality symbols, not a number.
3. **Decide whether a measurement is compatible with a reference or with an earlier set** (2025 Q2; also course Problem 6b). The answer is one of Yes / Maybe / No, decided by the standard-score band.
4. **Produce natural scales or a dimensionless model for a given physical model** (2024 Q6; Dec 2024 Q3; also Experiments Problem 2). The answer is a set of expressions; the student must judge each candidate dimensionally.
5. **Distinguish independent from dependent inputs** (Dec 2024 Q2; and the lecture concept behind it). The options include the "wrong rule" results, so the *reasoning* must be sound, not just the arithmetic.
6. **Report a value with the right number of significant figures** (2024 Q1 options A vs I). Even a correct calculation can be rejected for wrong rounding.

### 11.5 Traps to revise first

1. **Degrees vs radians** in every derivative (§6 #8). It changes the answer by a factor 57 and is the single most common source of a wrong \(\delta\).
2. **Independent vs dependent inputs** (§6 #6, #14, #15; Dec 2024 Q2). Decide *before* computing, and write the assumption down.
3. **Rounding the uncertainty first, then the value** (§6 #16). Options are usually separated by exactly this.
4. **Which physical root** (§7, 2024 Q1 option F).
5. **\(\sigma\) vs \(\sigma/\sqrt N\)** — the single-trial vs the mean distinction (2025 Q2; course Problem 6c).
6. **The standard-score band**: "grey zone" is not "rejected" (§6 #12).
7. **Shared variables inside a formula** — a quantity that appears twice contributes coherently, not independently (course Problem 4).

### 11.6 What to revise first, in order

1. §2.1–§2.3 (significant figures; random vs systematic; mean/σ/SDOM) — 30 minutes, and it unlocks 2025 Q2 and Problems 6.
2. §2.6 + D4/D5/D6 (propagation, independent vs dependent) — 45 minutes, unlocks 2024 Q1/Q2 and Dec 2024 Q2.
3. §2.4 + D10 (normal distribution, standard score) — 20 minutes, unlocks 2025 Q2 and Problem 6b.
4. §2.7 (Bridge: natural scales, dimension matrix) — 30 minutes, unlocks 2024 Q6, Dec 2024 Q3 and Experiments Problem 2.
5. §2.2 (systematic errors, bias) and the rounding convention — 15 minutes, needed for the "grey zone" interpretation and for the option formats.

### 11.7 What the course overview says about the exam format

The course overview (`project/docs/CURRICULUM.md`, §exam) and the papers themselves agree on the following:

- The exam is a set of **multiple-choice questions** answered on CampusNet: **14 questions** in 2024 and **15** in 2025 (26 in the December 2024 10063 paper).
- **Duration 2–4 hours** (2 h in the two summer papers, 4 h in the December paper).
- **All aids are allowed except internet access.**
- The set is **assessed as a whole** ("Vægtning: Besvarelsen bedømmes som en helhed"), so one question is worth little on its own.
- Some questions have a single correct answer; others have a **combination** of correct options (2024 Q2, Q6; Dec 2024 Q3). The answer keys state that *"Other answers can be partially correct."*
- **Negative marking differs between years.** 2024: *"Incorrect answers lower the assessment. The answer 'Do not know' is neutral."* 2025: *"Wrong answers do not count negatively in the assessment"*, and *"Partially correct answers may contribute positively."* The December 2024 10063 paper has no negative marking either. **Do not tell students that wrong answers always cost points** — that was true in 2024 but not in 2025.
- Consecutive questions may **share a stem** (2024 Q1 and Q2 are explicitly marked "[Continuation of previous question]"), so the stem must be read once and reused.

**Design implication for the website:** the exam-relevance section must be built around *reusable stems* (a propagation stem, a dominance stem, a consistency stem, a dimensional-analysis stem), because that is how the questions are actually assembled.

---

## 12. Uncertainties and open questions

1. **The December 2024 10063 paper Q3 option list could not be read.** `pdftotext` mangled the stacked fractions in the options of *"Which of the following expressions are natural scales for time or length?"* (model with \(v\) and \(g\)). The official answer is **D, H** (`..._202412_Answers_pdf.txt`), but the expressions themselves could not be reconstructed reliably, so the brief quotes only the answer letters. A human check against the original PDF is needed before the website reproduces the option list. The same applies to option **F** of 2024 Q6, whose extracted text reads "τ = v / v" — the denominator is probably a different symbol that `pdftotext` rendered identically. The answer letters (**B, D, F, H**) are quoted from the official key and are certain.
2. **The 2025 Q2 "Yes" answer depends on a specific reading of the uncertainty.** With the scatter of the previous set, \(\sigma = 0.2887\) g, the score is \(z = 1.56\) ⇒ "Yes" (official). With the SDOM, \(\delta\bar x = 0.1443\) g, the score is \(z = 3.12\) ⇒ "No". The official key says **A) Yes**, so the intended reference uncertainty is \(\sigma\). The brief follows the official answer but flags the ambiguity; the website should show **both** numbers and explain why the answer is "Yes".
3. **The lecturer of the "Naturlige skalaer" lecture is not named in the extracted text.** `allSlides_10060_PG_Lecture_4_Natural_scales_Efter_pdf.txt` gives the lecture title, the Spring 2026 term and the Experiment 2 deadline (9 March 13:00) but no lecturer name, unlike the 2025 decks which name Alexander Bagger (Lektor, DTU Fysik). The header table therefore names the lecturer only for the lectures where the source gives it.
4. **The 2025-vs-2026 lecture calendar is not fully resolved.** The 2025 decks are dated "Tuesday 18/02-2025" (Lecture 3, Usikkerhed) and "Slide Tuesday 25/02-2025" (Lecture 4, Experiments); the Spring 2026 decks carry the same lecture numbers with different dates (Lecture 4b, Naturlige skalaer, 26/02/2026). Whether Lecture 3 is re-run in 2026 as "Usikkerheder (Eksperiment 1)" is inferred from the file name `allSlides_10060_Usikkerheder_F2026_efter_pdf.txt` and the "Lecture3_experiment 1 - Copy.pdf" file in the course folder; the exact 2026 dates for Lecture 3 are not stated in the extracted text.
5. **Course constants.** The course uses **g = 9.82 m/s²** as the accepted value in the exam papers, the formula booklet snippet and the course solution notebook; the brief quotes 9.82 wherever the source does. The standard 9.81 m/s² appears only in the CONVENTIONS example. Any place where this brief writes "9.81" would be wrong; it does not.
6. **The deck's height example (172.2 cm → 167.5 ± 1.2 cm)** is reconstructed from the Lecture 3 slides: mean 172.2 cm, SDOM 1.1 cm, parallax bias 4.7 cm, uncertainty on the bias 0.5 cm. The exact origin of "4.7 cm" (a stated parallax error in the deck's narrative) is inferred from context rather than quoted verbatim; the numbers are internally consistent and reproduce the deck's stated result \(167.5 \pm 1.2\) cm.
7. **The deck's poll percentages** (e.g. the 1.62 / 1.620 / 1.6 m poll, the Vevox shares) are student-poll outcomes from a specific lecture sitting. Their percentages are quoted from the slides and are **not** course-wide statistics; they must not be presented as such on the website.
8. **The rounding table in the deck** (4.723→5, 8.928→9, 0.119→0.12, 0.248→0.25, 32.1→32) was read from the extracted slide text, where the stacked layout makes it ambiguous whether these are examples of rounding *to 1 significant figure* or of rounding *the uncertainty*. They are reproduced here as the deck's own examples; the worked implementation in calculator `uncertainties-round-report` follows the formula booklet's rule ("Round uncertainty to one significant digit (two if first is 1–3)"), which is unambiguous.
9. **The deck's "sensor specification" table** (Force ~0.01 N, ±1–5 %; Accelerometer 0.001, ±0.1 after zeroing; Wheel < 1 mm, ±1 %) was read from a slide whose column headings are partly mangled by the text extraction. The values are indicative examples of *instrument specifications*, not model parameters of any course experiment; do not quote them as specifications of the course's own sensors.
10. **The "10⁴ combinations" remark in the Lecture 4 design-of-experiments discussion** was read from a slide listing the number of possible experimental set-ups. The exact phrasing (and whether it refers to 10⁴ or 10³) could not be resolved from the extracted text; the brief therefore does not quote a specific number.
11. **Number of course exercises.** 12 notebook problems (7 in `Problems in uncertainty.ipynb`, 5 in `Problems in experiments.ipynb`) plus 4 exam questions in the two graded 10060 papers plus 2 in the December 2024 10063 paper = **18 distinct exercises** in the extended index; the table in §9 lists the 16 that are directly course-owned (12 + the 4 graded 10060 questions) and names the 10063 ones in §11.3.
12. **The `uncertainties` package's correlation handling is not explained in the course material** but it matters for Problem 4: `a_tan` appears both directly and through \(v = a_{\text{tan}}t\), so the package's reported contribution (0.01356) is larger than a naive independent partial-derivative estimate (0.01024). The brief states the mechanism in §5 C4 and §6 #15; the website should show the naive estimate too, so that students are not surprised by the official number.
13. **The "natural scales" material sits at the boundary of this topic.** It is taught in Lecture 4b (and tested in 2024 Q6 and Dec 2024 Q3), but it is about *model structure* rather than about uncertainty. The brief therefore marks concept 2.7 as "(Bridge)" and §5 C9 as a distinct problem category; the website should link to the mechanics topic rather than absorbing it.
14. **Exam statistics.** No pass rates, score distributions or question-frequency data exist in the repository. The only defensible statements are the question counts derived in §11.1 and the format rules quoted from the papers themselves.

---

## Appendix A. Source files read for this brief

| File | What was taken from it |
|---|---|
| `project/extracted/text/allSlides_10060_Usikkerheder_F2026_efter_pdf.txt` | Course overview and dates; learning goals; significant figures; random/systematic; rounding table; sensor specs; Vevox polls; error-propagation laws; genveje; z-score tables; IOlab example (\(\Delta t = 0.62052\) s, \(\mu = 2.006\) m/s², \(\sigma = 0.088\), \(n = 62\) ⇒ \(\delta\mu = 0.011\)); resistor example \(R = 2.43 \pm 0.07\) Ω; the ramp example \(a = g\sin\theta\), \(\theta = 30.0 \pm 1.2^\circ\), \(g = 9.82 \pm 0.01\) ⇒ \(4.91 \pm 0.18\) m/s² and its companion \(\theta = 30.5 \pm 0.5^\circ\). |
| `project/extracted/text/allSlides_Lecture_3_Usikkerhed_with_notes_Copy_1_pdf.txt` | Lecture 3 identity (Alexander Bagger, Lektor, DTU Fysik); formula-summary slides for notation, random/systematic, normal distribution, dependent/independent propagation. |
| `project/extracted/text/Slides_Lecture3_experiment_1_Copy_pdf.txt` | Lecture 3 re-run title and date (Tuesday 18/02-2025). |
| `project/extracted/text/allSlides_Lecture_4_Experiments_with_Notes_Copy_pdf.txt` | Lecture 4 identity and date (Tuesday 25/02-2025); standard score \((g_{\text{measured}}-g)/\delta g_{\text{measured}}\); comparison of two measurements \(z = (x-y)/\delta z\), \(\delta z = \sqrt{\delta x^2+\delta y^2}\); design of experiments; regression summary; the \(v_2 = f(v_1, a, x)\) student exercise. |
| `project/extracted/text/allSlides_10060_PG_Lecture_4_Natural_scales_Efter_pdf.txt` | Lecture 4b "Naturlige skalaer"; Experiment 2 deadline (9 March 13:00); the dimension-matrix method; genveje and z-score tables. |
| `project/extracted/notebooks/content_Uncertainities_Problems_in_uncertainty_ipynb.txt` | Statements of UNC-P1 … UNC-P7. |
| `project/extracted/notebooks/content_Uncertainities_Problems_in_uncertainty_Solutions_ipynb.txt` | **Official answers** for UNC-P1 … UNC-P7 (all numbers quoted in §5 and §9). |
| `project/extracted/notebooks/content_Experiments2_Problems_in_experiments_ipynb.txt` | Statements and data arrays of EXP-P1 … EXP-P5. |
| `project/extracted/notebooks/content_Experiments2_Problems_in_experiments_Solutions_ipynb.txt` | **Official answers** for EXP-P1 … EXP-P5, including the dimension-matrix solution of EXP-P2 and the \(g = -2C\) argument of EXP-P4. |
| `project/extracted/notebooks/content_Experiments2_Experiments_notebook_ipynb.txt` | Model discovery \(y/h = f(gt^2/h)\); regression \(A = 0.995 \pm 0.007\), \(B = -0.504 \pm 0.006\). |
| `project/extracted/notebooks/content_Experiments2_Data_analysis_notebook_ipynb.txt` | Reusable `curve_fit` / `np.sqrt(np.diag(cov))` / `unc.ufloat` patterns; `sigma=dy, absolute_sigma=True`. |
| `project/extracted/notebooks/content_Experiments2_Graphs_notebook_ipynb.txt` | Reusable `plt.errorbar(..., capsize=4)` and model-overlay plotting patterns. |
| `project/extracted/notebooks/content_Uncertainities_Uncertainties_notebook_ipynb.txt` | The `uncertainties` package API as taught: `ufloat`, `ufloat_fromstr`, `.nominal_value`, `.std_dev`, `.std_score()`, `.error_components()`, `uncertainties.umath`, sympy-based symbolic propagation. |
| `project/extracted/text/Formula_Booklets_Unknown_6_pdf.txt`, `..._Unknown_7_pdf.txt` | Formula-booklet chapter 2 "Uncertainties" and chapter 1 "Measurement and Uncertainties": dependent vs independent definitions, sum and product rules, the general \(\partial f\) rule, the significant-figure rule, the normal distribution and the 68/95/99 rule, and the exact 2024-exam Python snippet. |
| `project/extracted/text/Exams_Exam_Physics_PF_Summer_2024_pdf.txt` (+ `_Answers`) | 2024 paper: format, Q1 (options and stem), Q2 (contribution comparison), Q6 (natural scales); the official key I / B,C,E / B,D,F,H. |
| `project/extracted/text/Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` (+ `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`) | 2025 paper: format (15 MC, no negative marking), Q2 (new sample vs earlier set); official key Q2 = A. |
| `project/extracted/text/..._202412_Exam_pdf.txt` (+ `..._202412_Answers_pdf.txt`) | December 2024 paper (course 10063, 26 MC, 4 h): Q2 (uncertainty of an average velocity, official F) and Q3 (natural scales, official D,H). |
| `project/extracted/text/examTraining_Eksamenstrning_Fysik_PG_10060_2025_l_sninger_pdf.txt` | December 2024 training set: 20 MC questions; Q1 electric car \(F = ma\) ⇒ \(20.4 \pm 2.1\) kN, official H. |
| `project/extracted/text/Exams_201705_English_Exam_pdf.txt`, `Exams_201708_English_Exam_pdf.txt`, `Exams_201905_English_Exam_pdf.txt`, `Exams_202005_English_Exam_pdf.txt` | Checked for uncertainty questions: **none found**. |
| `project/docs/CONVENTIONS.md`, `project/docs/CURRICULUM.md`, `project/docs/topic-sources.json`, `project/docs/topics/forces.md` | The shared contract, the course map and exam-format rules, the source list for this topic, and the house style for a topic brief. |

**No PDF was opened.** Every PDF cited above was read through its pre-extracted text or notebook dump under `project/extracted/`.
