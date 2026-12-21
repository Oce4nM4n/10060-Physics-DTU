/* Verify-only variant of wave3-verify.js.
 *
 * WHY A SEPARATE SCRIPT
 * ---------------------
 * wave3-verify.js runs VERIFY -> REPAIR -> RECHECK.  The repair agent in that
 * pipeline may reach for the Write tool, and the upstream model provider
 * interrupts and RETRIES agents: a retried agent that writes a file replaces a
 * finished page with its own skeleton.  For topics whose pages are complete
 * and not owned by anyone else, the safe order is
 *
 *     verify -> collect the findings -> repair them with the Edit-only
 *     wave5-repair.js -> re-verify
 *
 * which is exactly what this script exists for.  It runs the SAME
 * verification criteria and the SAME output schema as wave3-verify.js, so
 * project/tools/collect_verify_findings.py reads its results unchanged.
 *
 * args.only:     the slugs to verify (array or comma-separated string)
 * args.global:   'true' to also run the global verifier
 */

export const meta = {
  name: 'physics-verify-only',
  description: 'Independent verification of topic pages only - no repair phase',
  phases: [
    { title: 'Verify', detail: 'one independent verifier per topic' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd();
const DOCS = `${ROOT}/project/docs`;
const WEB = `${ROOT}/project/web`;
const NBDIR = `${ROOT}/project/notebooks`;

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
];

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
};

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
};

/* The harness does not always deliver an array for args.only - it may arrive as
 * a comma-separated string, an array flattened into an object ({item:"a"}), or
 * the whole args object as a string.  Collect every string leaf so all of the
 * shapes resolve to the same list. */
function collectStrings(v, out) {
  if (v == null) return out;
  if (Array.isArray(v)) { v.forEach((x) => collectStrings(x, out)); return out; }
  if (typeof v === 'object') {
    Object.keys(v).forEach((k) => {
      if (k === 'item') { collectStrings(v[k], out); return; }
      if (typeof v[k] === 'string' || typeof v[k] === 'number') out.push(String(v[k]));
      else collectStrings(v[k], out);
    });
    return out;
  }
  String(v).split(',').forEach((s) => { const t = s.trim(); if (t) out.push(t); });
  return out;
}
function parseList(v) {
  const raw = collectStrings(v, []);
  const seen = new Set();
  return raw.filter((s) => { if (seen.has(s)) return false; seen.add(s); return true; });
}
function parseArgObject(raw) {
  if (!raw) return {};
  if (typeof raw === 'object') return raw;
  const s = String(raw).trim();
  if ((s.startsWith('"') && s.endsWith('"')) || (s.startsWith('{') && s.endsWith('}'))) {
    try { const p = JSON.parse(s); if (p && typeof p === 'object') return p; } catch (e) { /* fall through */ }
  }
  return {};
}

const ARGS = parseArgObject(args);
const WANT = new Set(parseList(ARGS.only));
const RUN_GLOBAL = String(ARGS.global || '') === 'true';

let SELECTED = TOPICS.slice();
if (WANT.size) SELECTED = SELECTED.filter((t) => WANT.has(t[0]));
log(`verify-only selected=${SELECTED.length}: ${SELECTED.map((t) => t[0]).join(', ')}`
    + (RUN_GLOBAL ? ' (global verifier included)' : ''));

phase('Verify');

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
   paths; no leftover LaTeX delimiters ($$ or stray \\frac) in the visible text; no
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
    { label: `verify:${slug}`, phase: 'Verify', schema: VERIFY_SCHEMA, effort: 'max' })
);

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
  { label: 'verify:global', phase: 'Verify', schema: VERIFY_SCHEMA, effort: 'max' });

const [topicResults, globalResult] = await Promise.all([
  parallel(topicJobs),
  RUN_GLOBAL ? globalJob() : Promise.resolve(null),
]);

const verified = topicResults.filter(Boolean);
const all = verified.concat(globalResult ? [globalResult] : []);
log(`${all.length} verifier(s) finished; ${all.reduce((n, v) => n + ((v.findings || []).length), 0)} finding(s)`);

return {
  verified: verified.map((v) => ({
    slug: v.slug, verdict: v.verdict, findings: (v.findings || []).length,
  })),
  global: globalResult ? { verdict: globalResult.verdict, findings: (globalResult.findings || []).length } : null,
  findings: all.flatMap((v) => (v.findings || []).map((f) => ({ slug: v.slug, ...f }))),
};
