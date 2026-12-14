# Repair brief — sustainability-flywheels

Generated from the independent verifier's report (`verify:sustainability-flywheels`, verdict FAIL).

**Work through every finding below.** For each one: decide REAL or REJECT, and say why in
your final report. If REAL, apply the fix (or a better one you can defend). If you reject one,
say so explicitly with the evidence — do not silently skip it.

Do NOT edit any file outside the ones named in the ownership section of your task prompt.
Do NOT open any PDF. Read only `project/extracted/text/*.txt`, `project/extracted/notebooks/*.txt`
and the files inside this repository.

## Finding 1 — MAJOR / physics

- **location:** /Users/ayushman/02-Resources/Physics/project/web/topics/sustainability-flywheels/index.html, lines 2199-2200 (exercise E8 instructor drill, step 3 of the solution in <ol> inside #guide-e8)
- **problem:** The solution guide inverts a strength comparison. The same paragraph computes sigma = rho*R^2*omega^2 = 7800*0.5*160000 = 6.24e8 Pa = 624 MPa, then states: 'It is even below the 400 MPa ultimate strength, so the disc would not even be at the fracture limit - it would have yielded and gone out of balance.' 624 MPa is ABOVE the course table's steel ultimate strength sigma_m = 400 MPa (source: project/extracted/text/allSlides_Efter_10060_Flywheel_F13_pdf.txt, table row 'Staal 20 250 400 7.8', reproduced on the page at line 473). The conclusion is therefore wrong in the one respect the drill teaches: a ductile rim that is pushed past its ultimate strength fractures, it does not merely yield and go out of balance. The companion notebook cell 34 (same drill, same numbers) states only 'NOT buildable in structural steel' against the 250 MPa yield and is correct, so the page contradicts its own notebook. (Secondary wording slip in the same sentence: the body is a thin hoop/ring - the drill's own step 1 uses E = 1/2 mR^2 omega^2 - yet it is called 'the disc'.)
- **fix:** Replace the sentence with: 'It is even above the 400 MPa ultimate strength, so the rim would fracture rather than merely yield.' (i.e. change 'below' to 'above', 'the disc' to 'the rim', and 'would not even be at the fracture limit - it would have yielded and gone out of balance' to 'would reach the fracture limit and burst'). The same sentence exists in the brief at project/docs/topics/sustainability-flywheels.md line 1157 and should be corrected there too.

## Finding 2 — MAJOR / physics

- **location:** /Users/ayushman/02-Resources/Physics/project/web/topics/sustainability-flywheels/index.html, lines 467-468 (course material table caption and column head '$Y$ [$10^{11}$ N/m^2]'); /Users/ayushman/02-Resources/Physics/project/notebooks/Sustainability/sustainability-flywheels_main.ipynb, code cell 2 (comment 'Its Young's modulus is quoted as "ca. 7-15" in units of 1e11 N/m^2 ... the midpoint 1.0e12 Pa is used here') and code cell 3 (COURSE_MATERIALS: Aluminium youngs=7.0e11, Carbon fibre youngs=1.0e12, Nylon 6/6 youngs=3.0e10)
- **problem:** The Young's-modulus column of the reproduced course material table is given the wrong unit: the source column is in units of 10^10 N/m^2, not 10^11 N/m^2. Proof from the same slide (project/extracted/text/allSlides_Efter_10060_Flywheel_F13_pdf.txt, which gives F = 5000 N, A = 8e-5 m^2, L = 1 m and the resulting delta-L column 0.3 / 0.9 / 0.6 / 21 mm): steel delta-L = FL/(YA) = 5000/(Y*8e-5) = 0.3125 mm => Y = 2.0e11 Pa; aluminium 0.893 mm => Y = 7.0e10 Pa; carbon fibre 0.568 mm => Y ~ 1.1e11 Pa; nylon 6/6 20.8 mm => Y = 3.0e9 Pa. Only the 10^10 reading reproduces the slide's own delta-L column for every material; the 10^11 reading is off by 10x for all four. The page is also internally inconsistent: its own rim-expansion calculator default (line 2454) is 2.0e11 Pa, which is 20 x 10^10, not 20 x 10^11 = 2.0e12. Independent physical check: the 10^11 reading implies 2.0 TPa for steel, 700 GPa for aluminium and 30 GPa for nylon - 700 GPa exceeds any metal (diamond ~1100 GPa) and contradicts aluminium 2014-T6 (~70 GPa), CFRP laminate (70-150 GPa) and nylon 6/6 (~2.8 GPa). As printed, the table states impossible material properties, and the notebook hard-codes three of them (7.0e11, 1.0e12, 3.0e10) while its steel value (2.0e11) is right - which is why no printed output number is currently wrong, since only the steel Y is ever used in a computation.
- **fix:** Website: change the caption to '$Y$ in units of $10^{10}\ \mathrm{N/m^2}$' and the column head to '$Y$ [$10^{10}$ N/m^2]'. Notebook cell 2 comment: 'Its Young's modulus is quoted as "ca. 7-15" in units of 1e10 N/m^2, i.e. as a RANGE (0.7-1.5e11 Pa); the midpoint 1.1e11 Pa is used here'. Notebook cell 3: "Aluminium 2014-T6": youngs=7.0e10, "Carbon fibre": youngs=1.1e11, "Nylon 6/6": youngs=3.0e9 (steel stays 2.0e11).

## Finding 3 — MINOR / content

- **location:** /Users/ayushman/02-Resources/Physics/project/web/topics/sustainability-flywheels/index.html, line 467 (table caption); /Users/ayushman/02-Resources/Physics/project/notebooks/Sustainability/sustainability-flywheels_main.ipynb, markdown cell 0 ('Note on the course's own material table ... the fifth column has a mangled unit in the extraction and its physical meaning could not be determined, so it is not used anywhere in this notebook')
- **problem:** Both statements are false. The fifth column of the source slide (counting Materiale) is the density column, whose unit is plainly 10^3 kg/m^3 in the extraction ('[1111 33 kg/m3]' with values 7.8 / 2.8 / 1.75 / 1.15), and it is used everywhere: E/m = sigma/(2 rho), v_max = sqrt(sigma/rho), every calculator input and both simulators. The notebook hard-codes exactly those values (rho = 7800, 2800, 1750, 1150). If 'fifth column' instead means the delta-L data column, its unit is equally identifiable (10^-3 m = mm) and its values are what pin the Y-column unit (see the previous finding). Either reading makes the sentence wrong.
- **fix:** Delete the sentence from the website caption and the notebook introduction, or replace it with an accurate one, e.g. 'The slide's last column, delta-L = FL/(YA) in mm, is reproduced only as a consistency check on the Y column.'

## Finding 4 — MINOR / simulation

- **location:** /Users/ayushman/02-Resources/Physics/project/web/topics/sustainability-flywheels/index.html, line 2969 (state read of 'sim2-rho'), lines 3269 and 3276 (listener list and reset); sim2 block spans lines 2945-3306
- **problem:** The 'Density (kg/m^3)' input of simulator 2 (flywheel-geometry-comparison) is a dead control: within the whole sim2 block the identifier appears only in the state() read (line 2969), the input-listener array (line 3269) and the reset (line 3276). integrate(), drawLeft(), drawRight(), readout() and drawGraph() never read it, so moving the density slider changes no number and no pixel. The simulator therefore fails the requirement that adjustable parameters actually change behaviour.
- **fix:** Either remove the control (and its entries in the listener array at line 3269 and the reset at line 3276), or make it live, e.g. in readout() add 'material volume V = m/rho = ... m^3' and 'volumetric density E/V = ... MJ/m^3' using numOf('sim2-rho', 7800).

## Finding 5 — MINOR / simulation

- **location:** /Users/ayushman/02-Resources/Physics/project/web/topics/sustainability-flywheels/index.html, lines 3479-3489 (sim3 readout, 'Official Theme Day 1 check (recomputed - official, machine precision)'), with energyDensity defined at line 3343 and the OFFICIAL table with evPub/emPub strings at lines 3321-3323
- **problem:** The check is tautological and can never fail. energyDensity(o) returns {ev: o.sigma/2, em: o.sigma/(2*o.rho)} and the check then computes dEv = dd.ev - o.sigma/2 and dEm = dd.em - o.sigma/(2*o.rho), i.e. the computed value minus the identical expression, so both are exactly 0 by construction. The published official values (evPub '7.50e+08', '2.50e+08', '5.00e+08'; emPub '95 541', '92 593', '263 158') are printed next to the result but never parsed or compared, so the read-out claims a machine-precision agreement with the course solution that it never actually tests.
- **fix:** Compare against the published strings: const offEv = parseFloat(o.evPub); const offEm = parseFloat(o.emPub.replace(/\s+/g, "")); const dEv = dd.ev - offEv; const dEm = dd.em - offEm; const okEv = Math.abs(dEv) <= 1e-6*Math.abs(offEv); const okEm = Math.abs(dEm) <= 1e-6*Math.abs(offEm); (and report Phys.fmt(dEv) / Phys.fmt(dEm) unconditionally instead of forcing '0').

## Finding 6 — MINOR / content

- **location:** /Users/ayushman/02-Resources/Physics/project/web/topics/sustainability-flywheels/index.html, line 2177 (E7 guide callout: 'The sheet carries a 2018 date, so it is a re-used course problem from an earlier year')
- **problem:** The transcript the page itself cites for this exercise (project/extracted/text/opgave-transcripts/20261202__Opgaver_fra_forelsningen-4.md, listed in the page's own source table at line 1973) is headed 'Opgave 15, Maj 2019' and contains no 2018 date anywhere. The '10/1 - 2018' side-header note belongs to different sheets (20260930__Opgaver_fra_forelsningen-1.md and -2.md), and 'Opgave 13, Maj 2018' in 20261202__Opgaver_fra_forelsningen-2.md is a different exercise. The page asserts a date the cited source does not carry.
- **fix:** Replace 'The sheet carries a 2018 date, so it is a re-used course problem from an earlier year.' with 'The sheet is headed "Opgave 15, Maj 2019", i.e. a re-used course problem from an earlier year.'

## Finding 7 — NIT / notebook

- **location:** /Users/ayushman/02-Resources/Physics/project/notebooks/Sustainability/sustainability-flywheels_main.ipynb, code cell 16 (figure P3a/P3b)
- **problem:** CONVENTIONS.md section 8 requires every plot to have axis labels with units. The two bar panels of P3 have a title, a y-axis label with units and a legend, but no x-axis label at all (the categorical tick labels are the material names). All other six figures in the notebook label both axes.
- **fix:** Add axes[0].set_xlabel('material [-]') and axes[1].set_xlabel('material [-]') in code cell 16.

