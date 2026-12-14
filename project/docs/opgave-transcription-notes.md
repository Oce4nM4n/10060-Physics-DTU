# Weekly Problem Sets — Vision Transcription Notes

Generated from the vision-transcription passes that turned the 14 image-only
`allSlides/2026XXXX - Opgaver fra forelæsningen.pdf` weekly problem sets into
`project/extracted/text/opgave-transcripts/*.md`.

## Method

1. Every PDF page was rendered to JPEG at 2000 px (`sips`) so the handwriting is
   legible to a vision model. Tesseract OCR had already failed on these pages
   ("Fiwhing the electric Field at Pf Sow dy"), which is why a vision pass was
   used instead.
2. One agent per two pages. The upstream provider rejects any request carrying
   more than eight images and images persist in an agent's context, so a small
   chunk is the only reliable size — a five-page chunk repeatedly died at the
   image cap.
3. Each agent read each image exactly once and wrote a markdown transcript
   containing, per problem: the statement, **Given**, **Find**, the solution
   *as written on the sheet* in LaTeX, the boxed final answer, and a
   `*Figure:*` description whenever a sketch carries the meaning.

## Result

* **35 of 35 scanned pages transcribed** (no page left uninspected).
* 7 636 words, **42 problems** with their worked solutions.
* 14 pages carry a figure description.

## Transcription policy

* Numbers, units and decimal commas are preserved exactly as written.
* Where the handwriting is genuinely illegible the transcriber wrote
  `[illegible]` rather than guessing.
* Where the **sheet itself** is internally inconsistent, the value was
  transcribed as written and the inconsistency was flagged here — the
  transcript is a record of the sheet, not a correction of it.

## Flagged issues, by week

### 20260909

* 20260909 (side 9): arket indeholder KUN overskriften "Opgave 18.58" og løsningen — ingen opgavetekst, ingen "Given/Find"-linjer, ingen talværdier for n, R eller M (bortset fra pile-noteringen 30,1 g/mol). Given/Find-linjerne er derfor rekonstrueret udelukkende ud fra det skrevne arbejde, uden at opfinde nye oplysninger.

### 20260916

* 20260916: siden er en fortrappingsside — kun delene c) og d) af Opgave 19.38 findes; delene a) og b) mangler på arket.
* 20260916: efter "Opgave 19.38" i overskriften står et ord der er overstreget og ikke læsbart [ulæseligt, overstreget].
* 20260916: i ln(V_a/V_c) er nævnerens indeks noget utydeligt i håndskriften (kunne være 'c' eller 'e'); er læst som V_c, da delforløbet ca går fra c til a.
* 20260916: i d) ab-linjen står der tilsyneladende ingen R-faktor (3,25 · 3/2 (T_b - T_a)), i modsætning til bc-linjen (3,25 · 3/2 R (T_c - T_b)); er transskriberet som skrevet, og ordet 'altså' understreget under 3,25 · 3/2 er noteret.
* 20260916: 'I det samlede proces er ΔU = 0' er transskriberet ordret, selv om den danske formulering er lidt grammatisk skæv (formuleringen står sådan på arket).
* 20260916: ingen numeriske værdier for T_a, T_b, T_c, V_a, V_c står på arket — kun symbolerne.

### 20260930

* 20260930 page 3 contains only the solution to "Question 17" (no problem statement on this sheet) — it is a continuation page; the physical setup (states 1, 2, 3 and what defines them) is not recoverable from this image alone.
* On 20260930 page 3 the final result is written as ΔS = -(1/8) n c_p ln(2), while the preceding line gives T_1/T_3 = 2^(-1/6), which would yield -(1/6). I transcribed the denominator as 8 exactly as it appears on the sheet (it does not look like a 6), but this may be a handwriting/authoring inconsistency in the original.

### 20261007

* The subscripts on the forces in 20261007 (F_B, F_C, m_A, m_B, m_C, r_AB) are small handwritten letters; I read them as B and C, but A/B/C labelling of the bodies is inferred from the notation only, since no figure appears on the page.
* 20261007 page 2: the value of G is used symbolically (no numeric value written down), so it is not stated on the sheet.

### 20261104

* 20261104 (Opg 27.14): the reference to "point b" ("F to be directed towards point b") refers to a figure in the original textbook problem, but no figure appears on this page, so no figure description was given.
* 20261104 (Opg 27.14): in the fraction for B there is a crossed-out exponent ("10^-22 19") before the 1,6·10^-19 C factor; it appears the writer corrected 10^-22 to 10^-19. Transcribed as 10^-19.
* 20261104 (Opg 27.14): the letter used for the charge magnitude is ambiguous — written as "1q_1" (a magnitude-one charge times q subscript 1); transcribed literally as 1 q_1.

### 20261111

* 20261111 (Exercise 27.46): the final unit is written as "electrons / 3 m" with the 3 in an odd position (looks like the exponent was written before the m rather than as a superscript after it). Rendered as electrons/m^3, which is the physically consistent reading of the exponent; the magnitude 3,7·10^28 is consistent with it.

### 20261118

* Page 20261118 (Opg 29.22): the handwritten value "0,38 T/s" in the emf expression and "0,38 T/s t^3" in the time equation is clear; the "t^3" and the underbrace "d/dt(t^3)" pointing at the "3 t^2" factor were rendered as an underbrace in LaTeX. The resistance R is used but never stated on this page (it is implied to be 0.39 Ohm from I = E/R).

### 20261126

* Page 20261126 (Opg 29.24): the final numerical line reads "= 3.0 m/s (2.4 T)(0.015 m)^2 / 0.6 Ohm = 6.48e-3 N", but substituting the written values gives 2.7e-3 N, not 6.48e-3 N. The numbers are transcribed exactly as written and were not corrected; one of the digits (likely the length, possibly 0.045 m rather than 0.015 m, or the resistance/velocity) may be misread or miscalculated on the sheet. The digit string "0,015" was legible but the printed result is inconsistent with it.
* Page 20261126 (Opg 29.24): the drawn figure is a schematic 3-D bar/loop with a hatched left region of height l and width x, labelled B above, and a rightward arrow labelled v; it is described in words in a "*Figure:*" line rather than reproduced. No genuine illegibility was encountered in the figure labels.
* 20261126 page: the sheet is a continuation of 'Opg 29.36' whose problem statement is on a previous page; only the worked solution appears here, so the 'Given/Find' block was reconstructed from the solution and flagged as such in the transcript text.
* 20261126 page: the text introduces the solenoid radius as capital R in the prose ('with R the radius of the solenoid') but the working then uses lowercase r for the integration radius - transcribed as written, not corrected.
* 20261126 page: the units 'V/m' in the final answer are written with the 'm' underlined; transcribed as \text{V/m}. The value 36 (dI/dt) carries no explicit unit on the sheet, so none was added.
* 20261126 page: the small first sketch (circle with a dashed radius labelled R) is drawn very small; the label is read as R from the accompanying sentence.

### 20261202

* 20261202 page: the character inside the vertical ellipse of the figure is unclear (looks like 'n' or 'h'); transcribed as an apparent h with an [unclear] note, since h is the height used in the solution.
* 20261202 page: the arrow next to the y-axis label appears to point downward while the axis is annotated 'positiv'; the direction is ambiguous, so the figure description avoids asserting it.
* 20261202 page: the problem statement for Opgave 4 is not present on this page - the sheet opens directly with 'For at finde v₀ bruger vi det skrifti bast', so the Given/Find lines were inferred from the solution.

### general

* Both pages are solution sheets only — the actual problem statements are not written on them, so the "Given/Find" lines were reconstructed from the working (v0 = 1,41e6 m/s and d = 10 cm for 27.14; the Hall quantities for 27.46).
* Page 1 (Opgave 18.2): the sheet contains only the solution working — there is no explicit problem statement text, no figure, and no explicit 'Find' line, so the Given/Find lines were reconstructed strictly from the numbers and quantities appearing in the handwritten equations (T1 = 310 K, P2/P1 = 2, V2/V1 = 2 in part a; p, V, T, R and a molar mass of 4.00 g/mol in part b).
* Page 1, part b: the handwritten values are internally inconsistent as written — n = 0.01038 mol multiplied by 4.00 g/mol gives 0.04152 g, but the sheet states 0.04335 g (which would require n ≈ 0.01084 mol). Transcribed as written without correction, per instructions.
* Page 1, part b: the molar mass 4.00 g/mol appears only as an implicit factor in the final line 'm = n · 4,00 g/mol'; the sheet does not state which substance it refers to, so it is listed only as 'molarmasse 4.00 g/mol'.
* Page 1 header shows the date '08/24' and a circled page number 3; page 2 header shows the title 'Ideal gas' and a circled page number 7 with no date, so the two pages appear to come from different lecture handouts, not one continuous set.
* Page 2, part c: there is a small handwritten annotation 'atoms' written in tiny script just below/near the '10^6 atoms' line; it appears to belong to the previous line's '10^6 atoms' and is therefore rendered as part of that line rather than as separate content. The exact subscript intent of 'N_1 joule' is rendered as N_{1 joule}.
* Page 2: no figure is present on either page, so no '*Figure:*' lines were required.
* Page 1 header reads "Exercise 21.9.6 Modified" with "10/24"; page 2 reads "Exercise 21.12" with "08/24" and a circled "3" (likely sub-question 3). No full problem statements appear on either sheet — only the worked solutions, so the "Given/Find" lines and the problem headings were reconstructed from the numbers and working present on the pages.
* Page 1: the last line of the solution writes r-hat_1 = (1/sqrt(x^2+y^2)) [x; y] = [0,38; 0,92]; the final result is a dimensionless unit vector, so the boxed answer carries no unit (no unit given on the sheet).
* Page 1: the exact placement of point P relative to vertex c in the top figure is slightly ambiguous (P drawn just above/at c), and whether the 5 cm side is a–c was inferred from the side labels 5/12/13 and the subsequent cosine law; handwriting of the vertex labels is faint.
* Page 2: no figure present; part (b) contains only "Newton's 3. law applies so F = 0,6 N" and the statement of what is asked for part (b) is not written on the sheet.
* Both pages are numbered in the sheet's own header (10/3-21, circled 2) and transcribed as such.
* Page 1 (Exercise 23.19): the problem sheet gives only the two charges; the locations of points A and B exist solely in a small hand-drawn triangle figure. The figure's labels 0,08 / 0,06 / 0,05 / 0,05 carry no written units (they were read as metres from the solution's use of 0.05 m, 0.08 m and 0.06 m). The placement of A (midpoint of the base between the charges) is my reading of a cramped hand sketch.
* Page 1: in part (c) the handwritten charge used in W = q(V_B - V_A) appears to be 3,0·10⁻⁹ rather than q₁ = 2,0·10⁻⁹. This was transcribed exactly as written (not corrected); the written result 1,4·10⁻⁷ J follows from 3,0·10⁻⁹.
* Page 1: the last digit of the density-style coefficient is clear (8,988·10⁹ N·m²/C²), but the tiny unit symbols are faint; rendered as N·m²/C².
* Page 2: no figure; all data is written in text. The line "Take I = 20 A and remember q = -1,6·10⁻¹⁹ C" is transcribed as prose.
* Page 2: the sheet gives no explicit "find" sentence; the two quantities actually computed (n_e and v_d) are listed under "Find" for structure.
* Page 1 carries only a handwritten worked solution for "Exercise 20.44" (parts a-d); no printed problem statement exists on the sheet, so the Given/Find lines were reconstructed from the working rather than transcribed.
* Page 1 part d): the denominator is read as "4190 J/kgK · 0.14 K", but 1.70e9/(4190·0.14) = 2.90e6 kg, not the 1.01e6 kg written on the sheet (that result corresponds to ΔT ≈ 0.40 K). The sheet may have a corrected denominator or the digit reading is uncertain.
* Page 1 part d): the crossed-out intermediate value (read as 8.75·10^5 kg) is uncertain/hard to read.
* Page 1 part d) margin note: the two expressions are read as V-dot = 10^14/8.85 m^3 and V = 10^14/8.85 m^3; the exponents, the dot over V, and the unit are not clearly legible.
* Page 2, "We might be tempted to do" line: the two temperature subscripts are unclear (read as T_1 and T_2, possibly T_n/T_c); the arrow annotation is rendered as a plain left arrow.
* Page 2, entropy integral line: the symbol immediately after "ΔS =" is scribbled out/crossed out and is illegible (transcribed as [crossed out]); it appears to have been an integral sign replaced by "S_2 - S_1".
* No figures, field lines or circuit sketches were present on either page, so no *Figure:* descriptions were written.
* Page 7 (Opg 13.29): the values as written are not mutually consistent. Read as M = 1.5e15 kg, r = 6e8 m, the sheet's v = 4.08 m/s and T = 926 s do not follow from sqrt(GM/r) and 2*pi*r/v. One or more digits/exponents (most likely the exponent on M and/or on r, and possibly the s-value) may have been misread; a consistent reading would require e.g. M = 1.5e30 kg with r = 6e8 m (giving v = 4.08e5 m/s) or M = 1.5e24 kg with r = 6e6 m. Transcribed exactly as read, with a note added in the file.
* Page 7: '2,6 timer' was transcribed verbatim. 'timer' is Danish plural of 'time' (hour), so it most likely means 2.6 hours = ~9240 s, which matches 2*pi*r/v only under the alternative exponent reading above; if 'timer' means a 50-minute class period the number does not match 926 s.
* Page 7: the header at top right ('1013-21') and the circled page number 7 are transcribed as seen; the meaning of the header code is unclear.
* Page 7 has no written problem statement (only the solution), so the Given/Find lines were reconstructed from the quantities appearing in the solution and flagged as such.
* Page 9: '12,018 years' uses the comma as a thousands separator (12 018 years, Sedna's period), not a decimal comma; it was kept as written and flagged in a note.
* Page 9: the problem statement is only 'Find T_sedna'; no numerical values for T_earth, a_earth or a_sedna appear on the page, so the Given line lists symbols only.
* Neither page contains a written problem statement — both are worked-solution sheets only (Exercise 28.12 and Exercise 28.30 from Ch. 28, sources of magnetic fields). The "Given" and "Find" lines were reconstructed strictly from values and quantities that appear in the handwritten solution; this is flagged in each file.
* Page 2: a small geometry sketch accompanies the sin(theta) factor. Its labels are legible ('8,2cm' over a division bar with '2' beneath, '2,90cm', '8,00cm') but the exact arrangement of the wire, the arrow and the two distances could not be resolved with certainty from the sketch alone; I described the labels and their placement rather than inferring a geometry. The same sketch also shows '8,2cm/2', a quantity that is not used anywhere in the written calculation.
* Page 2: the symbol mu_0 in the first line's numerator appears struck through (over-written); I transcribed the intended final form as mu_0, matching the numerical line below it.
* Page 2: the '2' under the '8,2cm' division bar could alternatively be part of the label '8,2 cm/2' or a stray marking; transcribed as written.
* Page 3: the second denominator is written as '4*pi*10^-7 T*m/A * 0,60 A' with '0,60 A' written as part of the same fraction line — transcribed literally.
* No figures on page 3; no fabricated diagrams were added to either file.
* Both pages are continuation pages (headers "Opg 29.22 / 10/24" and "Opg 29.24 / 11/26") containing only the handwritten solutions; the original problem statements and given values were on the preceding pages and are therefore not transcribed. Each file states this explicitly at the top.
* Page 2 (forelsningen-2.jpg) is a continuation: it only contains the tail of the solution to Opgave 13 (May 2018) — the heading text reads "Opave 13, Maj 2018" and the page refers to figure "N2" from the previous page, which is not on this sheet. The Given/Find values are therefore not on this page and were marked as carried over from the previous page.
* On page 2 the heading is written "Opave 13" (not "Opgave 13"); I transcribed it as written.
* Page 3 (forelsningen-3.jpg): the angular-momentum line is transcribed as "L = r x mv = (1/2) m v = (1/2) m sqrt(2gh)" — the factor L appears to be omitted in the handwritten chain, and it is unclear whether a handwritten "L" was actually intended after "mv" (it could not be read clearly). The written final value 0.1991 rad/s does not follow numerically from the written numbers (m = 2.0 kg, h = 1.8 m, M = 12 kg, L = 4 m), but both were transcribed verbatim without correction.
* Page 3: the ball's mass "m = 2.0 kg" uses a decimal point on the sheet (unlike h = 1,8 m which uses a Danish decimal comma); both were kept as written, with the comma normalised to a point inside LaTeX.
* Page 3: the pivot position in the sketch is slightly left of the drawn rod's midpoint, but the written solution uses the centre-of-mass formulas (ML^2/12 and mL^2/4), so the figure was described as "approximately at the centre" without inventing extra detail.
* Page 1 (Opg 28.45): the label "b)" is written above a struck-through "a&" (an apparent correction on the sheet); this is noted in the transcript.
* Page 1 (Opg 28.45): the sheet gives no written problem statement, only the givens B = 91.4 T and the three sub-parts (a) r = 0,02 m; b) R = 0,42 m, N = 100; c) L = 0,32 m, N = 40000) embedded in the working. The problem statement was reconstructed minimally from the sheet content and flagged as such.
* Page 2 (Opg 29.2): no problem statement appears on the sheet at all; the 'Given/Find' lines were reconstructed from the numbers appearing in the written working, and this is noted in the transcript.
* Page 2 (Opg 29.2): the middle term of the second flux line, Phi_{-Bi} = - [illegible] - . cos 90 degrees = 0 Wb, is genuinely unclear (it looks like two short vertical strokes or dashes between minus signs, possibly a struck-out or never-completed entry). Marked [illegible]; the intended term is presumably the same magnitude as the Phi_{+Bi} line times cos 90 degrees.
* Page 2 (Opg 29.2): the small inserted word above the a) prose ('perpendicular') is placed ambiguously between 'phi the' and 'angle'; transcribed as 'the [perpendicular] angle'.
* Page 2 (Opg 29.2): the flux symbols carry overbars (mean flux) and are subscripted +B, Bi and -Bi; the subscript mix between '+B' and 'Bi' is as written on the sheet and may be inconsistent.
* The page is a written solution sheet ("Opgave 15, Maj 2019") with no separate statement, no Given/Find list and no diagram/figure; the prose on the sheet was used as the problem statement and the working as the solution.
* In the final line the numerator is written very tightly as "40,0,5^2"; I read it as 40,0 * 0,5^2 (mass 40,0 kg, wheel radius 0,5 m in I = 1/2 M R^2). A plausible alternative reading is "40,0 * 0,15^2".
* The last factor in the denominator reads as "0,15" (the lever arm from the wheel centre to the axe blade) and was transcribed that way. Note that with the transcribed numbers (1/2 * 40,0 * 0,5^2 * 6*pi / (0,6 * 120 * 0,15)) the result is about 8,7 s, not the 2,6 s written on the sheet; 2,6 s is reproduced only if that denominator factor is 0,5. The written answer was transcribed verbatim and not corrected.
* Number/unit labels for the given quantities (which value is the wheel radius vs. the lever arm) are inferred from where they appear in the formula, since the sheet does not label them explicitly.
* Both pages are dated "10/1 · 2018" in the header (not 2026 as the task context suggested); transcribed as written.
* Page 1 Question 14: the sheet gives P1 and V1 but the stated result T = 277 K implies an unstated value of n (moles); the value n was not written on the sheet and was not invented.
* Page 1 Question 15: the symbol for the adiabatic index is written as a curly gamma that could be read as a latin script; transcribed as \\gamma. No numerical value for gamma or for T1 was given on the sheet, so the final answer is left in symbolic form as written.
* Page 2 Question 16: the connection between state 4 and state 1 in the p-V sketch is unclear/ambiguous in the handwriting — the curve appears to run between 1 and 2 and another stroke runs from 4 downward. The figure description states this uncertainty rather than inventing a path. Point 4's role (appears to sit on the isobar line through 3) is therefore only partly determined.
* Page 2 Question 16: the subscripts on the third set of lines were read as 3->1 (Q_31, W_31); the final answer is consistent with the given P_3 = P_1, so the reading is likely correct, but a 3->4 reading cannot be fully excluded from the handwriting alone.
* Page 2: no problem statement text is present on either page — both pages contain only the handwritten solution working, so the "Given/Find" lines were derived strictly from the written data and the written target of the calculation.

## Known consequence for the topic briefs

Fourteen of the transcripts are **solution-only sheets**: the handwritten
working is present but the printed problem statement is not, so the
"Given"/"Find" lines in those transcripts were reconstructed from the
working. Those exercises are still usable, but a brief that quotes a
reconstructed Given must say so. The autumn briefs cite the transcripts and
mark such entries as *weekly problem set (statement reconstructed)*.

Three sheets were continuation pages (a single part of a multi-part exercise).
They are flagged in the transcript itself.
