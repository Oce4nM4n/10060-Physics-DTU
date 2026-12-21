export const meta = {
  name: 'physics-wave3-verify',
  description: 'Independent verification of every topic website and notebook: physics accuracy, calculator results, notebook execution, then repair and recheck',
  phases: [
    { title: 'Verify', detail: 'one independent verifier per topic + one global verifier' },
    { title: 'Repair', detail: 'fix the findings the verifier reported' },
    { title: 'Recheck', detail: 'confirm the repairs actually work' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const DOCS = `${ROOT}/project/docs`
const WEB = `${ROOT}/project/web`
const NBDIR = `${ROOT}/project/notebooks`

const TOPICS = [
  ['kinematics-1d', 'Kinematics', 'Kinematics in One Dimension'],
  ['kinematics-2d', 'Kinematics', 'Kinematics in Two Dimensions'],
  ['uncertainties', 'Uncertainties', 'Uncertainties and Experimental Method'],
  ['forces', 'Forces', "Forces and Newton's Laws"],
  ['equations-of-motion', 'Equations of Motion', 'Equations of Motion and Numerical Simulation'],
  ['work-and-energy', 'Work and Energy', 'Work, Energy and Power'],
  ['potential-energy', 'Work and Energy', 'Potential Energy and Conservative Forces'],
  ['energy-conservation', 'Energy Conservation', 'Energy Conservation'],
  ['collisions', 'Collisions', 'Collisions and Momentum'],
  ['rotation', 'Rotation', 'Rotation, Torque and Angular Momentum'],
  ['harmonic-motion', 'Harmonic Motion', 'Harmonic Motion and Oscillations'],
  ['gravitation', 'Gravitation', 'Gravitation'],
  ['thermodynamics', 'Thermodynamics', 'Thermodynamics'],
  ['heat-pumps', 'Thermodynamics', 'Heat Pumps and Refrigerators'],
  ['sustainability-flywheels', 'Sustainability', 'Sustainability and Flywheel Energy Storage'],
  ['electric-charges-fields', 'Electromagnetism', 'Electric Charges and Fields'],
  ['electric-potential-currents', 'Electromagnetism', 'Electric Potential and Currents'],
  ['magnetic-fields-forces', 'Electromagnetism', 'Magnetic Fields and Forces'],
  ['sources-magnetic-field', 'Electromagnetism', 'Sources of Magnetic Fields'],
  ['electromagnetic-induction', 'Electromagnetism', 'Electromagnetic Induction'],
  ['generators-motors', 'Electromagnetism', 'Generators and Electric Motors'],
]

const FINDING = {
  type: 'object',
  additionalProperties: false,
  required: ['severity', 'category', 'location', 'problem', 'fix'],
  properties: {
    severity: { type: 'string', enum: ['CRITICAL', 'MAJOR', 'MINOR', 'NIT'] },
    category: { type: 'string', enum: ['physics', 'numerics', 'calculator', 'simulation', 'notebook', 'html', 'content', 'linking'] },
    location: { type: 'string', description: 'file and, where possible, the anchor id or line' },
    problem: { type: 'string' },
    fix: { type: 'string', description: 'the exact correction, with the corrected value or code' },
  },
}

const VERIFY_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'siteFile', 'siteBytes', 'formulasChecked', 'formulasCorrect',
             'calculatorsTotal', 'calculatorsPassing', 'notebookFiles', 'notebooksPassing',
             'findings', 'verdict', 'notes'],
  properties: {
    slug: { type: 'string' },
    siteFile: { type: 'string' },
    siteBytes: { type: 'number' },
    formulasChecked: { type: 'number' },
    formulasCorrect: { type: 'number' },
    calculatorsTotal: { type: 'number' },
    calculatorsPassing: { type: 'number' },
    harnessOutput: { type: 'string' },
    notebookFiles: { type: 'array', items: { type: 'string' } },
    notebooksPassing: { type: 'number' },
    notebookOutput: { type: 'string' },
    findings: { type: 'array', items: FINDING },
    verdict: { type: 'string', enum: ['PASS', 'PASS_WITH_MINOR', 'FAIL'] },
    notes: { type: 'string' },
  },
}

const REPAIR_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'findingsAddressed', 'findingsRemaining', 'filesChanged', 'verification', 'notes'],
  properties: {
    slug: { type: 'string' },
    findingsAddressed: { type: 'number' },
    findingsRemaining: { type: 'number' },
    filesChanged: { type: 'array', items: { type: 'string' } },
    verification: { type: 'string', description: 'the exact output of the re-run harness and notebook execution' },
    notes: { type: 'string' },
  },
}

const RECHECK_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'fixedConfirmed', 'stillBroken', 'verdict'],
  properties: {
    slug: { type: 'string' },
    fixedConfirmed: { type: 'number' },
    stillBroken: { type: 'array', items: FINDING },
    verdict: { type: 'string', enum: ['PASS', 'PASS_WITH_MINOR', 'FAIL'] },
  },
}

phase('Verify')

// args.only: optional list of slugs to restrict this run to.
// args.skip: optional list of slugs to EXCLUDE.
// args.skipGlobal: 'true' to run only the per-topic verifiers (used while the
//   central pages - homepage, exams, exercises - are still being written by
//   their own agents; the global verifier would otherwise report the
//   half-written central pages as broken).
//
// The harness does not always deliver an array for args.only - it may arrive as
// a comma-separated string, an array flattened into an object ({item:"a"}), or
// the whole args object may arrive as a string.  Collect every string leaf so
// all of the shapes resolve to the same list.
function collectStrings(v, out) {
  if (v == null) return out
  if (Array.isArray(v)) { v.forEach(x => collectStrings(x, out)); return out }
  if (typeof v === 'object') {
    Object.keys(v).forEach(k => {
      if (k === 'item') { collectStrings(v[k], out); return }
      if (typeof v[k] === 'string' || typeof v[k] === 'number') out.push(String(v[k]))
      else collectStrings(v[k], out)
    })
    return out
  }
  String(v).split(',').forEach(s => { const t = s.trim(); if (t) out.push(t) })
  return out
}
function parseList(v) {
  const raw = collectStrings(v, [])
  const seen = new Set()
  return raw.filter(s => { if (seen.has(s)) return false; seen.add(s); return true })
}
function parseArgObject(raw) {
  if (!raw) return {}
  if (typeof raw === 'object') return raw
  const s = String(raw).trim()
  if (s.startsWith('"') && s.endsWith('"')) {
    try { const p = JSON.parse(s); if (p && typeof p === 'object') return p; } catch (e) { /* fall through */ }
  }
  if (s.startsWith('{')) {
    try { const p = JSON.parse(s); if (p && typeof p === 'object') return p; } catch (e) { /* fall through */ }
  }
  return {}
}

const ARGS = parseArgObject(args)
const WANT = new Set(parseList(ARGS.only))
const SKIP = new Set(parseList(ARGS.skip))
const SKIP_GLOBAL = String(ARGS.skipGlobal || '') === 'true'

let SELECTED = TOPICS.slice()
if (WANT.size) SELECTED = SELECTED.filter(t => WANT.has(t[0]))
if (SKIP.size) SELECTED = SELECTED.filter(t => !SKIP.has(t[0]))
log(`wave3 selected=${SELECTED.length}: ${SELECTED.map(t => t[0]).join(', ')}`
    + (SKIP_GLOBAL ? ' (global verifier skipped)' : ''))

const topicJobs = SELECTED.map(([slug, dir, title]) => () =>
  agent(`You are an INDEPENDENT VERIFIER for the DTU 10060 Physics (PG) learning ecosystem at
${ROOT}. You did NOT build this material. Your job is to find what is wrong with it, not to
praise it. A finding you can prove is worth more than a page of praise.

TOPIC UNDER TEST: **${title}** (slug \`${slug}\`)

READ:
  1. ${DOCS}/topics/${slug}.md          - the brief (the specification)
  2. ${WEB}/topics/${slug}/index.html    - the built website (the deliverable)
  3. ${NBDIR}/${dir}/${slug}*.ipynb      - the built notebook(s)
  4. ${DOCS}/CONVENTIONS.md              - the contract the deliverables must meet
  5. The topic's raw sources, listed for this slug in ${DOCS}/topic-sources.json, as TEXT
     under ${ROOT}/project/extracted/text/*.txt. NEVER open a PDF.
  6. ${DOCS}/exams/exam-analysis.md if it exists - for exam-claim cross-checks.

DO ALL OF THIS:

A. PHYSICS ACCURACY (the most important part).
   Extract every display equation from the website's #theory and #formulas sections.
   For AT LEAST 12 of them (more for a rich topic), independently check:
     - the equation is the correct physics (not just plausible);
     - the symbols match the definitions the page gives;
     - the SI unit and SI dimension stated for every quantity are correct;
     - the validity conditions stated are the real ones;
     - the equation is labelled correctly as FUNDAMENTAL LAW / DERIVED FORMULA UNDER
       ASSUMPTIONS / APPROXIMATION / MATHEMATICAL IDENTITY;
     - the page states the sign convention wherever a sign matters;
     - the source used g = 9.81 m/s^2 (or says what it used).
   Re-derive at least three of the page's derivations from the stated starting point and
   check each intermediate step. Use sympy or plain algebra in the project venv if useful:
       cd ${ROOT} && .venv/bin/python -I -c "..."
   Recompute EVERY worked numerical example on the page with Python and check the final
   number to 3 significant figures. A worked example whose stated answer does not follow
   from its own stated substitution is a MAJOR finding even if the physics is right.

B. CALCULATORS.
   Run:  cd ${ROOT} && node project/tools/calc_harness.js ${WEB}/topics/${slug}/index.html
   Then, for EACH calculator on the page, extract its test case from the page and recompute
   the expected answer INDEPENDENTLY in Python. Compare. A calculator that returns a
   plausible but wrong number is a CRITICAL finding.
   Check that each calculator: (i) solves for a declared unknown, (ii) rejects the harness
   invalid probe rather than returning a number, (iii) shows the intermediate steps, (iv)
   states the method, (v) has no hard-coded answer.
   Check the units of the returned result string are correct and that the SI dimensions work.

C. SIMULATIONS.
   For each simulation: read the JS. Confirm the governing equations implemented match the
   equations the page states. Confirm the integration uses a fixed timestep (not raw
   variable dt), that the analytic comparison plotted really is the analytic solution of
   the same model, and that the adjustable parameters actually change the behaviour.
   Confirm the canvas is cleared each frame and the axes are labelled with units.

D. NOTEBOOK.
   Run:  cd ${ROOT} && .venv/bin/python -I project/tools/run_notebooks.py --slug ${slug}
   Every notebook must PASS. Then read the notebook and check:
     - it has the nine sections required by CONVENTIONS.md section 8;
     - the USER INPUTS block is present, near the top, clearly delimited, with units;
     - the self-check assertions are MEANINGFUL (they assert physics, not
       "len(x) > 0"), and they actually run;
     - every plot has a title, axis labels WITH units, legend and grid;
     - matplotlib.use("Agg") comes before pyplot;
     - the notebook does not merely restate the website - it computes something;
     - if the brief names an existing course notebook, the useful parts were preserved.
   If the notebook imports a local module, check it exists.

E. STRUCTURE AND LINKS.
   Confirm: the required <meta> tags; a non-empty topic-summary; all seven required
   sections present; KaTeX + physics.css + physics.js referenced with the right relative
   paths; no leftover LaTeX delimiters ($$ or stray \frac) in the visible text; no
   placeholder text; every internal anchor resolves; the notebook link points at
   ../../notebooks/${dir}/${slug}_main.ipynb.

RULES:
- Never open a PDF. Read only extracted .txt.
- Do NOT edit any file. You are a VERIFIER. Report, do not fix.
- Be concrete: every finding must name the file, the location, what is wrong, and the
  exact corrected value or code. "This section could be clearer" is NOT a finding.
- Do not invent exam statistics. If a page claims a count, check it against
  ${DOCS}/exams/exam-analysis.md or the per-paper fragments in ${DOCS}/exams/papers/.
- If something could not be checked, say so in the notes rather than silently passing it.

VERDICT: PASS (no MAJOR or CRITICAL findings), PASS_WITH_MINOR (only MINOR/NIT), FAIL
(any MAJOR or CRITICAL finding).

Call the StructuredOutput tool with your report. Then STOP.`,
    { label: `verify:${slug}`, phase: 'Verify', schema: VERIFY_SCHEMA, effort: 'max' }
  )
)

const globalJob = () => agent(`You are the GLOBAL VERIFIER for the DTU 10060 Physics (PG)
learning ecosystem at ${ROOT}. You did NOT build this material.

YOUR TASK: check the parts that no single-topic verifier can see.

READ:
  ${WEB}/index.html
  ${WEB}/assets/js/ecosystem-data.js
  ${DOCS}/CURRICULUM.md
  ${DOCS}/exams/exam-analysis.md (if it exists)
  every ${WEB}/topics/<slug>/index.html (all of them)

CHECK:
1. Run the deterministic checker:
       cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py
   Report every ERROR and every warning that indicates a real problem.
2. Homepage integrity: every topic the curriculum defines (21) has a website; every
   website appears in ecosystem-data.js; the stats the homepage displays match the
   ecosystem data; the exam claims in the homepage #exams section are supported by
   ${DOCS}/exams/exam-analysis.md - if the homepage says "14-15 multiple-choice questions"
   or "negative marking", check that the analysis actually supports it, and flag it if not.
3. Cross-topic consistency: the SAME physical quantity or relation must not be stated
   with conflicting values across two topic pages (e.g. two different gravitational
   constants, two different definitions of "reduced mass", conflicting sign conventions,
   a formula that contradicts another topic's formula). Read the pages and compare.
   This is the highest-value check you do - a contradiction between two pages is a
   MAJOR finding, because a student will trust one of them.
4. Cross-topic links: every ../<other-slug>/index.html link must point at a topic that
   exists and is the semantically right one (a "rotation" link must not point at
   "collisions"). Verify each related-topic link's target actually covers the topic
   the link text promises.
5. Notebook reachability: every link of the form ../../notebooks/<dir>/<slug>_main.ipynb
   must point at a file that exists, and that notebook must be the one for that topic.
6. Consistency with the curriculum: the 21 slugs on the pages, in CURRICULUM.md, in
   ecosystem-data.js and in the briefs must be the same set - report any slug that
   appears in one place and not another.

RULES:
- Never open a PDF.
- Do NOT edit any file. Report only.
- Every finding must name the file, the location, the problem, and the exact fix.
- Do not invent exam statistics.

Call the StructuredOutput tool with your report. Then STOP.`,
  { label: 'verify:global', phase: 'Verify', schema: VERIFY_SCHEMA, effort: 'max' })

const [topicResults, globalResult] = await Promise.all([
  parallel(topicJobs),
  SKIP_GLOBAL ? Promise.resolve(null) : globalJob(),
])

const verified = topicResults.filter(Boolean)
const globalVerdict = globalResult || null
log(`verified ${verified.length}/${SELECTED.length} topics`)

// ---------------------------------------------------------------------------
// Phase 2+3: repair, then recheck - a pipeline so each topic is fixed and
// re-verified independently.
// ---------------------------------------------------------------------------
phase('Repair')

const DIR_OF = Object.fromEntries(TOPICS.map(([slug, dir]) => [slug, dir]))
const toFix = verified.filter(v => v.verdict === 'FAIL' || (v.findings || []).length)

if (toFix.length === 0) {
  log('nothing to repair')
  return {
    verified: verified.map(v => ({ slug: v.slug, verdict: v.verdict, findings: v.findings.length })),
    global: globalVerdict ? { verdict: globalVerdict.verdict, findings: (globalVerdict.findings || []).length } : null,
    repaired: [],
  }
}

const repaired = await pipeline(toFix, (v) => agent(`You are the REPAIR ENGINEER for the DTU 10060
Physics (PG) learning ecosystem at ${ROOT}.

TOPIC: **${v.slug}**

An independent verifier produced these findings about your material. Fix every one of
them that is real and fixable, and say which ones you rejected and why.

FINDINGS:
${(v.findings || []).map((f, i) => `${i + 1}. [${f.severity}/${f.category}] ${f.location}\n   PROBLEM: ${f.problem}\n   FIX:     ${f.fix}`).join('\n')}

FILES YOU MAY EDIT (and ONLY these):
  ${WEB}/topics/${v.slug}/index.html
  ${NBDIR}/${DIR_OF[v.slug]}/${v.slug}*.ipynb
NEVER edit ${WEB}/assets/css/physics.css, ${WEB}/assets/js/physics.js, ${DOCS}/, or another
topic's directory. Do not change the physics to make a test pass - if a test was wrong,
fix the test or the physics consistently and say which you did.

THE EDIT-ONLY CONTRACT  (the upstream model provider interrupts and retries
agents, and a retried agent that rewrites a whole file can destroy work that
is already correct):
  * Use the Edit tool ONLY.  Never use Write on a file you do not create from
    scratch.  Never rewrite a whole page or notebook.
  * Apply each finding as a separate, small, surgical Edit.
  * After each Edit, re-read the region to confirm the replacement landed.
  * If an Edit fails because the text changed under you, READ the region again
    and re-apply against the current text - do not give up and do not
    overwrite anything.

PROCESS:
1. Read the findings and the files. For each finding, decide: real-and-fixable,
   real-but-ambiguous, or not-a-real-finding. Note the decision.
2. Fix the real ones. For physics findings, re-derive and recompute - do not trust the
   verifier's corrected number blindly; verify it yourself against the raw source.
3. After fixing, RE-RUN both checks and paste their exact output:
       cd ${ROOT} && node project/tools/calc_harness.js ${WEB}/topics/${v.slug}/index.html
       cd ${ROOT} && .venv/bin/python -I project/tools/run_notebooks.py --slug ${v.slug}
   Both must pass. If a notebook fails, fix the notebook.
4. If you changed a worked example's answer, make sure the surrounding text (the
   substitution shown, the units, the significant figures) is consistent with the new
   value.

Call the StructuredOutput tool with your report. Then STOP.`,
  { label: `repair:${v.slug}`, phase: 'Repair', schema: REPAIR_SCHEMA, effort: 'max' }),
  (rep, v) => agent(`You are the RECHECKER for the DTU 10060 Physics (PG) learning ecosystem
at ${ROOT}. You did NOT build or repair this material.

TOPIC: **${v.slug}**

A repair agent claims to have fixed these findings:
${(v.findings || []).map((f, i) => `${i + 1}. [${f.severity}] ${f.location} — ${f.problem}`).join('\n')}

Your job: confirm each fix ACTUALLY works, and that the repair did not break anything
that was previously correct.

DO THIS:
1. cd ${ROOT} && node project/tools/calc_harness.js ${WEB}/topics/${v.slug}/index.html
   -> every calculator must report status ok.
2. cd ${ROOT} && .venv/bin/python -I project/tools/run_notebooks.py --slug ${v.slug}
   -> every notebook must PASS.
3. For each finding above, open the file and check the fix is really present and
   really correct. Recompute one affected number yourself in Python.
4. Check for regressions: did the repair break a different formula, a different
   calculator's test case, or the notebook's self-checks? Run the checks and read the
   surrounding content.
5. If the repair engineer's fix introduced a NEW error, report it as a stillBroken finding.

VERDICT: PASS (all findings fixed, nothing broken), PASS_WITH_MINOR, FAIL.

Call the StructuredOutput tool with your report. Then STOP.`,
  { label: `recheck:${v.slug}`, phase: 'Recheck', schema: RECHECK_SCHEMA, effort: 'max' }))

const repairs = repaired.filter(Boolean)

return {
  verified: verified.map(v => ({
    slug: v.slug, verdict: v.verdict,
    findings: (v.findings || []).length,
    critical: (v.findings || []).filter(f => f.severity === 'CRITICAL').length,
    major: (v.findings || []).filter(f => f.severity === 'MAJOR').length,
  })),
  global: globalVerdict ? {
    verdict: globalVerdict.verdict,
    findings: (globalVerdict.findings || []).length,
    items: (globalVerdict.findings || []).slice(0, 20),
  } : null,
  repaired: repairs.map(r => r.repair ? r.repair : r),
}
