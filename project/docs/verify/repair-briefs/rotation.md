# Repair brief — rotation

Generated from the independent verifier's report (`verify:rotation`, verdict FAIL).

**Work through every finding below.** For each one: decide REAL or REJECT, and say why in
your final report. If REAL, apply the fix (or a better one you can defend). If you reject one,
say so explicitly with the evidence — do not silently skip it.

Do NOT edit any file outside the ones named in the ownership section of your task prompt.
Do NOT open any PDF. Read only `project/extracted/text/*.txt`, `project/extracted/notebooks/*.txt`
and the files inside this repository.

## Finding 1 — MAJOR / content

- **location:** project/web/topics/rotation/index.html, lines 1938-1943 (theory/problems "Exam advice" callout for problem category 5) and lines 2944-2947 (exercise ch10-p5, "Official answer" paragraph)
- **problem:** The page asserts that the official Chapter 10 Problem 5 solution is wrong: "the extracted text of the official solution prints final radicals \(\sqrt{2FL/(3MR\ldots)}\) that are inconsistent with its own energy equation ... Follow the Newton chain - the printed radical fails its own energy check", and repeats it in the exercise entry as "the printed radicals in the official file carry a typographical inconsistency". This is false. The extracted official solution (project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_10_solutions_Physics_pdf.txt, Problem 5) prints, with the 2/R as a detached prefactor of the radical (a pdftotext -layout artefact), omega = (2/R)*sqrt(FL/3M) for (a) and omega = (2/R)*sqrt(2FL/3M) for (b). Squaring gives omega^2 = 4FL/3MR^2 and 8FL/3MR^2, which satisfy the official energy equation FL = (3/4)MR^2*omega^2 (and 2FL = (3/4)MR^2*omega^2 for (b)) exactly, and match the official Newton chain printed alongside it (a: a = 2F/3M, f = F/3 backwards; b: a = 4F/3M, f = F/3 forwards; "(b) is a factor sqrt(2) larger than in (a)"). The page's own exercise entry three lines below writes the official answer as omega = (2/R)sqrt(FL/3M) = sqrt(4FL/3MR^2) - i.e. it states the value it simultaneously calls inconsistent. The claim is therefore self-contradictory and teaches students to distrust a correct official solution (a MAJOR content/physics error; it is prose, not one of the 34 display equations, which are all correct).
- **fix:** Delete the caveat at lines 1938-1943 and replace it with: "Note: the official solution prints \(\omega = \tfrac{2}{R}\sqrt{FL/3M}\) for (a) and \(\omega = \tfrac{2}{R}\sqrt{2FL/3M}\) for (b); the 2 is the prefactor of the radical, so these are \(\sqrt{4FL/3MR^2}\) and \(\sqrt{8FL/3MR^2}\), consistent with the energy equation \(FL = \tfrac{3}{4}MR^2\omega^2\)." Then delete the sentence "Note: the printed radicals in the official file carry a typographical inconsistency; see the caveat in the theory section." at lines 2945-2947 and leave the (already correct) official-answer line at 2943-2945 as it is.

## Finding 2 — MINOR / calculator

- **location:** project/web/topics/rotation/index.html, calcMOI.solve - plate branch lines 3341-3343, rod branch lines 3344-3346, and the step text on line 3373
- **problem:** cLabel is assigned only for the five named shapes (lines 3327-3340). The plate and rod branches set formula and Icm but never set cLabel, so the user-facing step renders as "Shape formula used: $I_{\rm cm} = \tfrac{1}{12}M((2R)^2 + b^2)$ (shape factor $c = $)." - an empty LaTeX expression in the middle of a visible step. Reproduced by calling solve() directly with shape='plate'/'rod'.
- **fix:** Add `cLabel = "\\tfrac{1}{3}+\\tfrac{b^2}{12R^2}";` to the plate branch and `cLabel = "\\tfrac{1}{3}";` to the rod branch (rod: I_cm = (1/12)M(2R)^2 = (1/3)MR^2). Alternatively, omit the "(shape factor ...)" parenthetical for shapes that have no single shape factor.

## Finding 3 — MINOR / calculator

- **location:** project/web/topics/rotation/index.html, calcMOI.solve "through-end" branch lines 3358-3362 (dNote text) versus the shape table at line 359
- **problem:** For shape = "plate" the "through-end" option silently sets d = R and applies the parallel-axis theorem, giving I = I_cm + MR^2 = 0.1933 + 0.5 = 0.6933 kg·m^2 (M = 2 kg, R = 0.5 m, b = 0.4 m). The number is correct for the axis perpendicular to the plate through the midpoint of a b-edge, but the note only says "the 'end' axis overrides the entered d: the shift is the body's half-length, d = R = ...", so the axis is never identified. The page's own shape table (line 359, "Rectangular plate, sides a, b | along one edge of length a | (1/3)Ma^2") gives 0.667 kg·m^2 for the same body, so a reader comparing the calculator with the page's table sees two different numbers with no explanation of the difference in axis.
- **fix:** Extend dNote for the plate case to: "For a plate this is the axis perpendicular to the plate through the midpoint of a b-edge - parallel to the centre-of-mass axis and offset by R along the 2R direction. It is NOT the in-plane axis along an edge of length a (that one is (1/3)Ma^2)."

## Finding 4 — MINOR / content

- **location:** project/web/topics/rotation/index.html, lines 173-182 ("Ranked by frequency (real papers)") versus the per-paper table at lines 156-178
- **problem:** The six category counts are 5 + 4 + 4 + 3 + 3 + 3 = 22, but the table immediately above (and project/docs/exams/exam-analysis.md section 4.1/4.2) establish 17 real-paper rotation questions (17 + 2 training = 19). The page never says the categories overlap. Moreover 2017 May Q12 is double-counted: it is inside the "5" ("the 2017 May bullet-into-cylinder trio Q10-Q12") and the brief (project/docs/topics/rotation.md section 11, line 1310) classifies Q12 under the omega/alpha-as-a-function-of-angle-or-time category ("2017 May Q12, 2017 Aug Q11, 2020 Q14"), which is the page's last category of 3. The remaining five counts (4, 4, 3, 3, 3) are the brief's counts, which include non-real-paper items (2025 training Q11 x3, exam-prep Q11, Ch11 P2), so the heading "(real papers)" does not describe them either.
- **fix:** Either make it a partition of the 17 real-paper questions or state the overlap. Concretely: (a) change the first count to 4 by replacing "the 2017 May bullet-into-cylinder trio Q10-Q12" with "the 2017 May bullet-into-cylinder pair Q10-Q11" (Q12 belongs to the omega(theta) category), and (b) change the heading to "Ranked by frequency (real papers; the categories overlap - a question can be tagged in more than one, so the counts sum to 22 over 17 questions)". Alternatively, add "(categories overlap - 22 tags over 17 questions)" immediately after the heading and remove Q12 from the trio list.

## Finding 5 — NIT / calculator

- **location:** project/web/topics/rotation/index.html, calcRolling field defaults lines 3478-3482 (v = 4.55, vmax = 4.70, g = 9.81, H = 1.80)
- **problem:** The rolling calculator's default inputs are v = 4.55 m/s, vmax = 4.70 m/s, g = 9.81 m/s^2, H = 1.80 m, which is a different measurement interval from the page's own Ch10 Problem 4 worked example (speed interval [4.40, 4.70] m/s with g = 9.82 m/s^2, giving c in [0.60, 0.83] and the official answers B and E). The calculator's default therefore does not reproduce the official multiple-choice result it is meant to illustrate (it gives c in [0.599, 0.706] instead). The numeric results it does return are correct for the inputs given; this is only a defaults mismatch.
- **fix:** Set the field defaults to { key: "v", label: "Speed at the bottom", unit: "m/s", value: 4.40, ... }, { key: "vmax", ..., value: 4.70, ... } and { key: "g", label: "Gravitational acceleration", unit: "m/s^2", value: 9.82, ... } so the default reproduces the official Ch10 P4 answers (B and E, c in [0.60, 0.83]).

