# Repair brief — electromagnetic-induction

Generated from the independent verifier's report (`verify:electromagnetic-induction`, verdict FAIL).

**Work through every finding below.** For each one: decide REAL or REJECT, and say why in
your final report. If REAL, apply the fix (or a better one you can defend). If you reject one,
say so explicitly with the evidence — do not silently skip it.

Do NOT edit any file outside the ones named in the ownership section of your task prompt.
Do NOT open any PDF. Read only `project/extracted/text/*.txt`, `project/extracted/notebooks/*.txt`
and the files inside this repository.

## Finding 1 — MAJOR / physics

- **location:** project/web/topics/electromagnetic-induction/index.html, #formulas, lines 1094-1098 and lines 1302-1305
- **problem:** The hand-generator worked example is stated with the coil area as A = 20x10^-3 m^2 and then evaluates |eps_0| = 200 x 0.25 x 20x10^-3 x 31.4 = 3.14 V and eps_0 = 200 x 0.25 x 20x10^-3 x 2 pi x 5.0 = 3.14 V. Those substitutions evaluate to 31.4 V and 31.416 V respectively - the stated answer is a factor of 10 below its own stated arithmetic, so the worked example does not follow from its own substitution. Verified in Python: 200*0.25*20e-3*31.4 = 31.4 V (claimed 3.14 V); 200*0.25*20e-3*2*pi*5.0 = 31.4159 V (claimed 3.14 V). The correct area is 20 cm^2 = 2.0x10^-3 m^2, which is what the page itself uses in the theory callout (line 864: A = 20 cm^2) and what the brief (docs/topics/electromagnetic-induction.md line 481) and the source allSlides_Lecture_12_part1_pdf.txt line 519 use. This is the only pair of 26 numerical worked examples in #formulas that fails; the other 24 reproduce to 3 s.f.
- **fix:** In both blocks replace the area with 2.0x10^-3 m^2. Line 1094-1098 becomes: <p><strong>Worked example:</strong> a coil rotating at $f = 5.0\,\mathrm{Hz}$ with $N = 200$, $B = 0.25\,\mathrm{T}$, $A = 2.0\times10^{-3}\,\mathrm{m^2}$: $\omega = 2\pi\times5.0 = 31.4\,\mathrm{rad/s}$ and $|\varepsilon_0| = 200\times0.25\times2.0\times10^{-3}\times31.4 = 3.14\,\mathrm{V} \approx 3.1\,\mathrm{V}$ (official answer, Lecture 12 part-1 deck).</p>  Line 1302-1305 becomes: <p><strong>Worked example:</strong> $N = 200$, $B = 0.25\,\mathrm{T}$, $A = 2.0\times10^{-3}\,\mathrm{m^2}$, $f = 5.0\,\mathrm{Hz}$: $\varepsilon_0 = 200\times0.25\times2.0\times10^{-3}\times2\pi\times5.0 = 3.14\,\mathrm{V} \approx 3.1\,\mathrm{V}$ (official answer).</p>

## Finding 2 — MINOR / physics

- **location:** project/web/topics/electromagnetic-induction/index.html, #formulas 'Rearrangements' block, line 947
- **problem:** The page writes $\Phi_m = \oint \mathbf B\cdot d\mathbf A$ as a rearrangement of the flux definition. The \oint (closed-contour) symbol is wrong for a surface integral over an open surface bounded by the loop; over a closed surface it would denote the flux that is identically zero by Gauss's law for magnetism, so the displayed statement contradicts the correct definition given a few lines earlier.
- **fix:** Replace with $\Phi_m = \int_S \mathbf B\cdot d\mathbf A$ is the same statement.

## Finding 3 — MINOR / content

- **location:** project/web/topics/electromagnetic-induction/index.html, line 863-865 (#theory 'Exam emphasis'), line 1098, line 2231-2232 and line 2234-2235 (#simulations 8.1)
- **problem:** The numbers N = 200, B = 0.25 T, A = 20 cm^2, 5.0 rev/s and eps_0 = 3.1 V are attributed to the 'week-6 exercise sheet' / 'week-6 hand-generator exercise' and called an 'official answer'. They are not there: Exercises_and_Solutions_Exercises_EM_week6_w_solutions_pdf.txt Exercise 1 is entirely symbolic (flux, emf, current and torque in r, omega, B, R0 - no numbers), and grepping that file for 'haandgenerator/haandgenerator', '0,25', '3,1', '200 ', '20 cm' returns nothing. The numbers come from project/extracted/text/allSlides_Lecture_12_part1_pdf.txt lines 514-519 ('Handgeneratorens spaending ... N = 200, B = 0,25 T, A = 20 cm2 . 5,0 omgange pr. sekund ... eps0 = (200)(0,25 T)(2,0e-3 m2)(31,4 rad/s) = 3,1 V'), i.e. the 'Generatorer og elektromotorer' deck. The page's own exercises section already attributes these numbers correctly to that deck under the id EM-LECT12-HANDGEN (lines 2767-2772), so the page contradicts itself.
- **fix:** Replace the attribution with the real one: at line 863 'The hand generator of the Lecture 12 part-1 deck (Generatorer og elektromotorer) is the reference: ...'; at line 1098 '(official answer, Lecture 12 part-1 hand generator)'; at line 2231 'the official $3.1\,\mathrm{V}$ of the Lecture 12 part-1 hand-generator slide (EM-LECT12-HANDGEN)'; at line 2234 'Lecture 12 hand generator (EM-LECT12-HANDGEN, eps_0 = 3.1 V and its torque part)'.

## Finding 4 — MINOR / linking

- **location:** project/web/topics/electromagnetic-induction/index.html, line 2427, line 2440 and line 2576
- **problem:** Three cross-references point at content that does not exist. Line 2427: 'the quoted 22.9 s cannot be reproduced exactly - see the uncertainties at the end of the page'. Line 2440: 'including the cases where the source itself is inconsistent (see the note at the end of this page)'. Line 2576: 'the sheet writes 2.238e-3 t^2 V (see the caveat at the end of this page)'. The page has exactly seven sections (overview, theory, formulas, problems, calculators, simulations, exercises) and ends with the exercises list followed by the <script> block; there is no uncertainties, note or caveat section, and grepping the whole file for 'end of the page'/'end of this page' finds only these three pointers. Each of the three points is also where a caveat genuinely belongs (the unreproducible tube time, the inconsistent official answers, and the reconstructed magnet formula), so the broken pointers hide exactly the caveats the reader needs.
- **fix:** Add a final subsection to #exercises (e.g. <h3>Caveats and uncertainties</h3>) that contains (a) the 22.9 s tube value with its not-reproducible explanation, (b) the 29.24 and 29.22 source inconsistencies, (c) the magnet B(z) bracket reconstruction and the 0.22 T sheet value, and change the three pointers to '<a href="#exercises">caveats at the end of the page</a>'; or, if the section is not added, delete the three parenthetical pointers and state the caveat inline at each site.

## Finding 5 — MINOR / content

- **location:** project/docs/topics/electromagnetic-induction.md (the brief), section 12 'Uncertainties and open questions', item 3, line 865
- **problem:** The brief's uncertainty item 3 is itself arithmetically wrong. It claims 'The sheet's 2.238x10^-3 V s^-2 coefficient is three times pi(0.025 m)^2 x 0.38 T/s = 7.46x10^-4'. The sheet's own line (project/extracted/text/opgave-transcripts/20261118__Opgaver_fra_forelsningen-3.md line 18) reads |E| = pi*(0.025 m)^2*0.38 T/s*3t^2 = 2.238e-3 (V/s) t^2, so the coefficient of t^2 is pi r^2 * 3 * 0.38 = pi(0.025)^2*1.14 = 2.2384e-3, exactly the sheet's value. Comparing the t^2 coefficient against pi r^2*0.38 drops the factor 3. The sheet's emf coefficient therefore DOES follow from the stated radius, and the brief's caveat is wrong. The delivered page does not repeat the error (it correctly writes pi(0.025)^2*1.14 t^2 = 2.24e-3 t^2 V at line 2080), which makes the brief's item 3 a live trap for anyone who copies it - and the page's dangling '(see the caveat at the end of this page)' at line 2576 is exactly where that caveat was meant to land.
- **fix:** Replace brief item 3 with: 'Weekly problem set, 18 November 2026, opg. 29.22: the sheet never states R; R = 0.39 ohm is implied by the sheet's own working (2.238e-3/5.739e-3 = 0.39 ohm), and the sheet prints the unit of the emf coefficient as V/s where V is meant. The sheet's emf coefficient 2.238e-3 V s^-2 t^2 is consistent with the stated radius (pi*(0.025 m)^2 * 3*0.38 T/s = 2.238e-3); the statement was reconstructed by transcription.'

## Finding 6 — MINOR / notebook

- **location:** project/notebooks/Electromagnetism/electromagnetic-induction_main.ipynb, cell 35 (markdown, section 9 'Exercise applications'), the 'Source files' table
- **problem:** The table maps WPS-20261118-29.2/-29.22 to allSlides_20261118_Opgaver_fra_forel_sningen_pdf.txt and WPS-20261126-29.24/-29.36 to allSlides_20261126_Opgaver_fra_forel_sningen_pdf.txt, and states that 'The text extractions live in project/extracted/text/'. Both of those extraction files are empty (3 bytes and 2 bytes respectively - the source PDFs are image-only), so a reader who follows the citation finds nothing and cannot check the notebook's quoted official answers. The content actually lives in project/extracted/text/opgave-transcripts/ (20261118__Opgaver_fra_forelsningen-2.md holds 29.2 and -3.md holds 29.22; 20261126__Opgaver_fra_forelsningen-1.md holds 29.24 and -2.md holds 29.36). The web page cites the transcripts correctly, so the notebook is the inconsistent one.
- **fix:** Replace the two rows with: | WPS-20261118-29.2 | `opgave-transcripts/20261118__Opgaver_fra_forelsningen-2.md` (transcript; the PDF text extraction `allSlides_20261118_Opgaver_fra_forel_sningen_pdf.txt` is empty) | and | WPS-20261118-29.22 | `opgave-transcripts/20261118__Opgaver_fra_forelsningen-3.md` | and | WPS-20261126-29.24 | `opgave-transcripts/20261126__Opgaver_fra_forelsningen-1.md` | and | WPS-20261126-29.36 | `opgave-transcripts/20261126__Opgaver_fra_forelsningen-2.md` |

## Finding 7 — MINOR / linking

- **location:** project/web/topics/electromagnetic-induction/index.html, #exercises 'Sources' paragraph, lines 2441-2449
- **problem:** The Sources paragraph names only two of the four transcript files that carry the quoted official answers: it cites opgave-transcripts/20261118__Opgaver_fra_forelsningen-2.md (which holds opg. 29.2) and opgave-transcripts/20261126__Opgaver_fra_forelsningen-1.md (which holds opg. 29.24). The page also quotes opg. 29.22 (answer 0.0132 A, lines 2551-2567) and opg. 29.36 (answer 1.02e-4 V/m, lines 2587+), which live in 20261118__Opgaver_fra_forelsningen-3.md and 20261126__Opgaver_fra_forelsningen-2.md respectively - files the Sources paragraph never names. A reader cannot find the two quoted answers from the page's own source list.
- **fix:** Extend the sentence to name all four: 'opgave-transcripts/20261118__Opgaver_fra_forelsningen-2.md (opg. 29.2), opgave-transcripts/20261118__Opgaver_fra_forelsningen-3.md (opg. 29.22), opgave-transcripts/20261126__Opgaver_fra_forelsningen-1.md (opg. 29.24) and opgave-transcripts/20261126__Opgaver_fra_forelsningen-2.md (opg. 29.36) are the transcripts of the weekly problem sets of 18 and 26 November 2026'.

## Finding 8 — MINOR / content

- **location:** project/web/topics/electromagnetic-induction/index.html, #overview exam table, line 200
- **problem:** The exam table row reads 'May 2017, Aug 2017, May 2019, Dec 2020 (combined exam-and-answer compilation)'. The 2020 sitting was in May: project/docs/exams/papers/202005.md line 10 records 'Stated exam date | Saturday, 16 May 2020', and project/docs/exams/papers/combined.md line 38 lists the section as 'EXAM 2020 | Exams_202005_English_Exam_pdf.txt | 10018 Physics 1 | May 2020 | 18 MCQ'. The other dates in the same table (14 Dec 2024, 22 Dec 2025, 2 Jun 2025) are correct.
- **fix:** Change the cell to 'May 2017, Aug 2017, May 2019, May 2020 (combined exam-and-answer compilation)'.

## Finding 9 — NIT / simulation

- **location:** project/web/topics/electromagnetic-induction/index.html, inline script, generator simulation, lines 3670-3671
- **problem:** The numeric-vs-analytic torque comparison is only first-order accurate. The numeric current iN comes from the midpoint emf (lines 3667-3668 use thetaMid), but tauN and tauA are evaluated at the end-of-step angle genTheta, so the two sides of the comparison are sampled at different times. Measured by replaying the page's own integration loop in Node at the defaults: max emf residual 0.0041 %, max torque residual 0.7936 % (about 190x the emf residual). Evaluating both sides at thetaMid drops the torque residual to 0.0041 %, i.e. the same order as the emf. The governing equations and the analytic solution are otherwise correct.
- **fix:** Replace lines 3670-3671 with: const tauN = GP.N * Math.abs(iN * A * GP.B * Math.sin(thetaMid)); const tauA = tmax * Math.sin(thetaMid) * Math.sin(thetaMid);

## Finding 10 — NIT / numerics

- **location:** project/web/topics/electromagnetic-induction/index.html, #problems table line 2006 and worked-solution callout line 2084
- **problem:** The opg. 29.22 current coefficient is given as 5.738x10^-3 t^2 A in the problems table and in the worked-solution callout, but the exercises entry (line 2562) and the sheet itself (opgave-transcripts/20261118__Opgaver_fra_forelsningen-3.md line 26) say 5.739x10^-3. With the sheet's implied R = 0.39 ohm the value is 2.2384e-3/0.39 = 5.7395e-3, so 5.738e-3 is a rounding slip and the page quotes two different 4-digit values for the same quantity.
- **fix:** Use 5.739\times10^{-3}\,t^2\,\mathrm{A} in both places (line 2006 and line 2084).


---

## Additional finding from the GLOBAL verifier (`verify:global`)

[MINOR] content @ /Users/ayushman/02-Resources/Physics/project/web/topics/thermodynamics/index.html lines 231-238; /Users/ayushman/02-Resources/Physics/project/web/topics/electric-potential-currents/index.html lines 211-218; /Users/ayushman/02-Resources/Physics/project/web/topics/electromagnetic-induction/index.html line 32 (badge "5 questions in 3 papers") and lines 205-212; against /Users/ayushman/02-Resources/Physics/project/web/index.html line 224 ("All eight graded papers analysed in this workspace")
PROBLEM: The site reports exam counts against two different populations. The homepage, exam-analysis.md §3.3/§4.2, and the energy-conservation / gravitation pages use the canonical corpus of the eight graded sittings plus the 20-question training set = 166 items / 164 physics questions. Three topic pages instead count the ninth paper (the 4 h course-10062 paper of 2 June 2025, which exam-analysis.md §3.2 deliberately excludes): thermodynamics says "the nine full papers in the repository ... 30 thermodynamics questions out of the 168 physics questions in them (171 items in all)"; electric-potential-currents says "3 questions in 3 of the 9 graded papers - 3 of the 168 physics questions in them (171 items in all)"; electromagnetic-induction badges itself "5 questions in 3 papers" where the analysis matrix gives 3 questions in 2 papers (Dec 2024 Q26, Dec 2025 Q23, Dec 2025 Q24). Each of the three pages does explain the difference in a parenthetical, but the phrase "nine papers" therefore denotes two different sets on the same site (energy-conservation line 145: "Counts: 9 papers, 166 questions in total" versus thermodynamics line 231: "the nine full papers in the repository ... 171 items in all"), and the homepage's flat "All eight graded papers analysed in this workspace" does not mention the ninth paper that three pages have analysed. A student comparing a topic badge with the homepage totals cannot reconcile them.
FIX: Pick one denominator for the public site. Either (a) state the course-10062 paper on the homepage and in exam-analysis.md §3.3 as a tenth source with its 25 items and 23 physics questions, so 171 items / 168 physics questions becomes the site-wide total, or (b) keep the analysis's canonical corpus and rewrite the three pages to it. In case (b): thermodynamics -> "24 thermodynamics questions in the eight graded sittings ... 29 in the eight graded sittings plus the training set" (drop the 30/168/171 figures); electric-potential-currents -> "2 questions in 2 of the 8 graded papers ... 2 of the 146 graded physics questions"; electromagnetic-induction -> change the badge to "3 questions in 2 papers". Whichever is chosen, name the population in each badge so that "nine papers" never means two different things.

