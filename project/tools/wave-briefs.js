export const meta = {
  name: 'physics-topic-briefs',
  description: 'Write one complete curriculum brief per physics topic (concepts, equations, derivations, problem categories, calculator + simulation specs, exercise index)',
  phases: [
    { title: 'Briefs', detail: 'one analysis agent per topic, writes project/docs/topics/<slug>.md' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const DOCS = `${ROOT}/project/docs`

// slug | notebook dir | title | priority | block | extra source files to read
const TOPICS = [
  ['kinematics-1d', 'Kinematics', 'Kinematics in One Dimension', 'HIGH', 'Mechanics', []],
  ['kinematics-2d', 'Kinematics', 'Kinematics in Two Dimensions', 'HIGH', 'Mechanics', []],
  ['uncertainties', 'Uncertainties', 'Uncertainties and Experimental Method', 'HIGH', 'Mechanics', []],
  ['forces', 'Forces', "Forces and Newton's Laws", 'HIGH', 'Mechanics', []],
  ['equations-of-motion', 'Equations of Motion', 'Equations of Motion and Numerical Simulation', 'HIGH', 'Mechanics', []],
  ['work-and-energy', 'Work and Energy', 'Work, Energy and Power', 'HIGH', 'Mechanics', []],
  ['potential-energy', 'Work and Energy', 'Potential Energy and Conservative Forces', 'HIGH', 'Mechanics', []],
  ['energy-conservation', 'Energy Conservation', 'Energy Conservation', 'MEDIUM', 'Mechanics', []],
  ['collisions', 'Collisions', 'Collisions and Momentum', 'HIGH', 'Mechanics', []],
  ['rotation', 'Rotation', 'Rotation, Torque and Angular Momentum', 'HIGH', 'Mechanics', []],
  ['harmonic-motion', 'Harmonic Motion', 'Harmonic Motion and Oscillations', 'HIGH', 'Mechanics', []],
  ['gravitation', 'Gravitation', 'Gravitation', 'MEDIUM', 'Mechanics', ['noter']],
  ['thermodynamics', 'Thermodynamics', 'Thermodynamics', 'HIGH', 'Thermal physics', ['noter']],
  ['heat-pumps', 'Thermodynamics', 'Heat Pumps and Refrigerators', 'HIGH', 'Thermal physics', ['noter']],
  ['sustainability-flywheels', 'Sustainability', 'Sustainability and Flywheel Energy Storage', 'MEDIUM', 'Thermal physics', ['noter']],
  ['electric-charges-fields', 'Electromagnetism', 'Electric Charges and Fields', 'HIGH', 'Electromagnetism', ['noter']],
  ['electric-potential-currents', 'Electromagnetism', 'Electric Potential and Currents', 'HIGH', 'Electromagnetism', ['noter']],
  ['magnetic-fields-forces', 'Electromagnetism', 'Magnetic Fields and Forces', 'HIGH', 'Electromagnetism', ['noter']],
  ['sources-magnetic-field', 'Electromagnetism', 'Sources of Magnetic Fields', 'HIGH', 'Electromagnetism', ['noter']],
  ['electromagnetic-induction', 'Electromagnetism', 'Electromagnetic Induction', 'HIGH', 'Electromagnetism', ['noter']],
  ['generators-motors', 'Electromagnetism', 'Generators and Electric Motors', 'HIGH', 'Electromagnetism', ['noter']],
]

// ---------------------------------------------------------------------------
// args.only: a topic slug, a comma-separated string of slugs, or an array.
// args.group: 'mech' (11 mechanics topics) | 'em' (10 electromagnetism+thermal)
// ---------------------------------------------------------------------------
function parseList(v) {
  if (!v) return []
  if (Array.isArray(v)) return v.map(s => String(s).trim()).filter(Boolean)
  return String(v).split(',').map(s => s.trim()).filter(Boolean)
}
const GROUPS = {
  mech: ['kinematics-1d', 'kinematics-2d', 'uncertainties', 'forces', 'equations-of-motion',
    'work-and-energy', 'potential-energy', 'energy-conservation', 'collisions', 'rotation',
    'harmonic-motion'],
  em: ['gravitation', 'thermodynamics', 'heat-pumps', 'sustainability-flywheels',
    'electric-charges-fields', 'electric-potential-currents', 'magnetic-fields-forces',
    'sources-magnetic-field', 'electromagnetic-induction', 'generators-motors'],
}
const wantOnly = parseList(args && args.only)
const wantGroup = (args && args.group) || ''
const want = new Set(wantOnly.length ? wantOnly : (GROUPS[wantGroup] || []))
const SELECTED = TOPICS.filter(t => !want.size || want.has(t[0]))

const SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'file', 'bytes', 'sections', 'conceptCount', 'equationCount',
             'derivationCount', 'problemCategories', 'calculatorSpecs', 'simulationSpecs',
             'exerciseCount', 'officialAnswersChecked', 'issues', 'uncertainties'],
  properties: {
    slug: { type: 'string' },
    file: { type: 'string' },
    bytes: { type: 'number' },
    sections: { type: 'array', items: { type: 'string' } },
    conceptCount: { type: 'number' },
    equationCount: { type: 'number' },
    derivationCount: { type: 'number' },
    problemCategories: { type: 'array', items: { type: 'string' } },
    calculatorSpecs: { type: 'array', items: { type: 'string' } },
    simulationSpecs: { type: 'array', items: { type: 'string' } },
    exerciseCount: { type: 'number' },
    officialAnswersChecked: { type: 'number' },
    issues: { type: 'array', items: { type: 'string' } },
    uncertainties: { type: 'array', items: { type: 'string' } },
  },
}

phase('Briefs')

const results = await parallel(SELECTED.map(([slug, dir, title, priority, block, extra]) => () => agent(
`You are a senior university physics lecturer analysing course material for the DTU 10060
Physics (PG) learning ecosystem at ${ROOT}.

YOUR TASK: write the complete curriculum brief for **${title}** (slug \`${slug}\`).

FILE YOU OWN (create it, and ONLY it):
  ${DOCS}/topics/${slug}.md

=====================================================================
WORKING METHOD - THIS IS THE PART THAT MATTERS
=====================================================================
You have a limited budget of about 45 tool calls. You do NOT have time to read every
source file from beginning to end, and you do NOT need to. Work like a lecturer with a
deadline:

1. FIRST CALL (or second): create the output file with the header table and the section
   headings, plus whatever you can already write. A file on disk that is half-finished is
   far more valuable than a perfect plan you never write down.
2. Then fill ONE section at a time, appending it to the file as soon as you finish it.
   Use the Write tool for the first chunk and then append with Bash:
       cat >> ${DOCS}/topics/${slug}.md <<'PHYSICS_EOF'
       ...the section text...
       PHYSICS_EOF
   (the quoted delimiter stops the shell from expanding $ or backticks in your LaTeX)
3. For each section, identify the 1-3 MOST relevant source files and extract only the
   lines you need with narrow commands:
       grep -n "pattern" file.txt | head -30
       sed -n '120,180p' file.txt
   Reading a whole 3000-line deck to find one formula is what makes agents run out of
   room. Do not do it.
4. If you are running short on room: STOP researching, and write the sections you can
   still write well. A complete section 7-12 with real numbers beats a beautiful
   section 2 with no specifications.
5. If the file already exists when you start (another agent may have written it), READ it
   first, then COMPLETE or IMPROVE it - do not start over from a blank page. Never leave
   a section missing or empty.

PRIORITY ORDER (finish these first, they are what the website and notebook builders
consume): sections 7, 8, 9, 10, 11, 12, then 4, 5, 3, 2, 1.

=====================================================================
READ FIRST, IN THIS ORDER
=====================================================================
  1. ${DOCS}/CONVENTIONS.md   - the shared contract (physics-accuracy rules, design system,
     calculator/simulation APIs, notebook rules). Obey it.
  2. ${DOCS}/CURRICULUM.md    - the curriculum map and the full source-material manifest.
  3. ${DOCS}/topic-sources.json  - THIS IS YOUR SOURCE LIST. Read the entry for "${slug}".
     It gives "sources" (text extractions of your slides / exercise sheets / official
     solutions / notes) and "notebooks" (text dumps of the course's existing notebooks for
     your topic). These are the ground truth. You do not need to read ALL of them - pick
     the most relevant few.
  4. ${DOCS}/topics/forces.md  - a REFERENCE BRIEF for style and depth. It is only a style
     guide (it covers sections 1-2); you must produce the COMPLETE structure below.

IMPORTANT RULES:
- NEVER open a PDF. Every PDF is already extracted to plain text under
  ${ROOT}/project/extracted/text/. Read ONLY those .txt files and the .txt notebook dumps.
  (Reading a PDF makes the harness send page images and can kill the agent.)
- The official-solutions files are the authority on numerical answers. Check every number
  you quote against them.
- pdftotext mangles subscripts, superscripts and stacked fractions. Reconstruct the
  intended mathematics from context and cross-check against the solutions. A stacked
  fraction puts the NUMERATOR on the line above and the DENOMINATOR on the line below.
- g = 9.81 m/s^2 unless the source states otherwise; say which you used.
- Do NOT invent exam statistics. Only state counts you actually derived, and name the paper.
- Do NOT reproduce whole copyrighted exercise or exam documents. Summarise and re-derive.
${extra.includes('noter') ? `- The Danish HTML notes (noter-*.html, dex-*.html) are listed in your
  sources. Their LaTeX survives extraction intact - prefer them to the PDF decks whenever a
  formula is ambiguous. They are in DANISH; translate the physics, keep the numbers exact.
- ALSO read ${ROOT}/project/extracted/text/opgave-transcripts/*.md - all 35 pages of the
  handwritten weekly exercise sets of the autumn course have now been transcribed by a vision
  pass, one file per scanned page. Each transcript gives the problem, the Given, the Find and
  the solution AS WRITTEN on the sheet, in LaTeX. Fold the relevant ones into your exercise
  index and note them as "weekly problem set".
  Two caveats you must respect:
    (a) 14 of the 35 transcripts are SOLUTION-ONLY sheets - the printed problem statement is
        not on the page, so their Given/Find lines were reconstructed from the working. When
        you use such an exercise, mark it "weekly problem set (statement reconstructed)".
    (b) Where the transcriber flagged that the SHEET ITSELF is arithmetically inconsistent,
        do not "fix" the sheet. Quote the sheet's value, and say in section 12 that the sheet
        is inconsistent. Read ${DOCS}/opgave-transcription-notes.md for the full list of
        flagged issues before you quote any weekly-problem-set number. If a number you want to
        use is flagged, use the value the sheet shows and note the discrepancy.` : ''}

=====================================================================
THE BRIEF MUST HAVE EXACTLY THESE SECTIONS, in this order
=====================================================================
# ${title} - Topic Brief

A header table with: Slug | Title | Notebook directory | Website directory | Priority |
Lectures (with real dates/lecturer where the source gives them) | Textbook chapters |
Formula-booklet chapter | Block | Prerequisites | Leads to | Source files (the ones you read)

## 1. Topic identity and scope
What the topic is, why it exists in the course, what the course's own lecture deck says
about it, and explicitly what is NOT covered (so the website agent does not drift).

## 2. Concepts
One subsection per concept. For EACH concept give:
- **Principle.** The physics, stated from first principles.
- **Governing equations.** Display LaTeX for every equation, each tagged as
  FUNDAMENTAL LAW / DERIVED FORMULA UNDER ASSUMPTIONS / APPROXIMATION /
  MATHEMATICAL IDENTITY.
- **Definitions.** Every quantity: symbol, meaning, SI unit, SI dimension.
- **Assumptions and validity.** When the formula holds and when it does not.
- **Common misconception.** The specific wrong belief students hold.
- **Exam note.** The course's actual trap or question type, with the source.
Order concepts so each one only uses earlier ones. Mark any that is a "(Bridge)" concept
borrowed from a neighbouring topic. Aim for 4-7 concepts; depth beats breadth here.

## 3. Equation catalogue
A table: symbol | equation | physical meaning | SI unit | dimension | validity condition |
where derived (section number). Include EVERY equation the topic needs, including
rearrangements that the exercise sheets actually ask for.

## 4. Derivations
One subsection per important derivation. For EACH: Starting point (which law/equation) |
Mathematical assumptions | Step-by-step algebra with the intermediate steps written out |
Final expression | Physical interpretation | Where the derivation breaks down.
Derive, do not merely state. At least 6 derivations for a rich topic, fewer only if the
topic genuinely has fewer.

## 5. Problem categories
One subsection per DISTINCT problem type found in the exercise sheets, the weekly problem
sets and the exam papers. For EACH: **Recognition** (how to spot it, what is given, what is
asked) | **Method** (which equations, why, what assumptions, analytic vs numeric) |
**Solution steps** (numbered, with the algebra and the substitutions) | **Verification**
(dimensional analysis, limiting case, plausibility) | **Common mistakes** | **Exam link**
(which exam questions and exercises use it). Include at least one worked numerical example
per category with the official answer.

## 6. Common misconceptions and traps
A numbered list, each with the wrong belief, why it is wrong, and the correct statement.

## 7. Calculator specifications
3-5 calculators. For EACH give: id (kebab-case) | title | the governing equation in LaTeX |
the exact input fields (key, label, unit, default value, step, allowed range) | what unknown
it solves for | the solve algorithm in plain steps | the validation rules | the intermediate
steps it must display | the explanation of the method | a verification (dimensional check or
limiting case) | a worked test case with the expected answer. These become the website's
Phys.calculator specs, so be precise enough to implement without re-reading the source.
State the RANGE of every numeric field and what error to return for an out-of-range value.

## 8. Simulation specifications
2-3 simulations. For EACH give: id | purpose | the governing equations in LaTeX | the model
assumptions | the adjustable parameters with ranges | what is drawn on the canvas (axes,
vectors, labels, legend) | what is graphed | the analytic comparison that must be shown |
the interpretation text | which exercises/exam questions it illustrates. These become the
website's Phys.canvasStage specs.

## 9. Exercise index
Every course exercise for this topic. A table first (id | one-line description | concept |
required equations | method | official answer | source file), then a worked solution guide
for the representative ones (basic / standard / hard). Use ORIGINAL prose - never paste a
copyrighted exercise or exam document. Cite the source file for each.

## 10. Notebook plan
What the topic's notebook(s) must contain: the sections, which existing course notebook to
reuse and how (name the file), the reusable helper functions, the plots, and the specific
self-check assertions with their expected values (e.g. "numerical projectile range is within
1 % of the analytic value").

## 11. Examination relevance
Which exam papers and how many questions touch this topic (count them yourself from the
exam text files - name each paper), the recurring question types, the traps, and what to
revise first. If a topic was NOT found in the exams, say so explicitly rather than inventing
a frequency. Also state what the course overview says about exam format.

## 12. Uncertainties and open questions
Anything you could not determine, any number you are unsure of, any figure whose meaning you
had to infer, and anything you flagged as uncertain.

LENGTH AND QUALITY: aim for 300-500 lines of dense, specific, correct content. Every
sentence must be information a student or a website agent can act on. No filler, no
"etc.", no placeholder text. NEVER end the file with a marker like <!--CONTINUE--> - if you
run long, prioritise completing sections 7-12 over elaborating section 2.

When done, call the StructuredOutput tool with a report describing what you wrote.

Then STOP. Do not build the website or notebook - other agents do that.`,
  { label: `brief:${slug}`, phase: 'Briefs', schema: SCHEMA, effort: 'max' }
)))

const ok = results.filter(Boolean)
log(`briefs written: ${ok.length}/${SELECTED.length}`)

return {
  group: wantGroup || (wantOnly.length ? wantOnly.join(',') : 'all'),
  selected: SELECTED.map(t => t[0]),
  written: ok.length,
  total: SELECTED.length,
  briefs: ok.map(r => ({
    slug: r.slug,
    bytes: r.bytes,
    concepts: r.conceptCount,
    equations: r.equationCount,
    derivations: r.derivationCount,
    categories: r.problemCategories.length,
    calculators: r.calculatorSpecs.length,
    simulations: r.simulationSpecs.length,
    exercises: r.exerciseCount,
    officialAnswers: r.officialAnswersChecked,
    issues: r.issues.length,
    uncertainties: r.uncertainties.length,
  })),
  failed: SELECTED.map(t => t[0]).filter(s => !ok.find(r => r.slug === s)),
}
