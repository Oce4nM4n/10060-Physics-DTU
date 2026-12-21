/* Wave 6: apply the wave-B verification findings (and the exercise-id splits)
 * to the topic pages, one Edit-only agent per topic.
 *
 * WHY A SECOND REPAIR WAVE
 * ------------------------
 * The wave-5 repair agents (waves A, B and C) ran CONCURRENTLY with the
 * wave-B verifiers.  So a finding in project/docs/verify/<slug>.md may
 * already have been fixed by the time the wave-6 agent reads the page: the
 * verifier's line numbers refer to an older state of the file.
 *
 * Therefore every wave-6 agent must CHECK BEFORE IT APPLIES.  A finding
 * whose offending text is no longer on the page is reported as
 * ALREADY_FIXED and nothing is changed for it.  Only findings that are
 * still demonstrably wrong on the page are edited.
 *
 * THE EDIT-ONLY CONTRACT  (unchanged from wave 5)
 * ----------------------------------------------
 * The upstream model provider interrupts and retries agents.  A retried
 * BUILD agent restarts its page from a skeleton and destroys the finished
 * page; a retried agent that only ever calls Edit cannot.  So:
 *   * Edit tool ONLY - never Write;
 *   * touch only project/web/topics/<its-slug>/index.html and, where a
 *     finding names it, the matching notebook;
 *   * apply each finding as a separate, small, surgical Edit;
 *   * re-read the region after editing to confirm the replacement landed.
 *
 * THE EXERCISE-ID SPLITS
 * ----------------------
 * Seven topic pages showed exercise ids in a grouped form ("E20 & E21",
 * "CH6-P7(a)", "K3-P01a-d", "EX-2019-Q1/3/4").  The central exercise index
 * (project/docs/exercise-data.json, built from the briefs) lists one id per
 * exercise, so the grouped forms broke the page-to-brief traceability that
 * project/tools/check_topic_exercises.py enforces.  Four of the pages carry
 * a required id split; they are listed in EXTRAS below and are done by the
 * same agent that owns that page, so no two agents ever write the same file.
 */

export const meta = {
  name: 'physics-wave6-repair',
  description: 'Apply the wave-B verification findings and the exercise-id splits, one agent per topic',
  phases: [
    { title: 'Repair', detail: 'one Edit-only agent per topic' },
  ],
};

const ROOT = process.env.PHYSICS_ROOT || process.cwd();

const FINDING_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'applied', 'failed', 'notes'],
  properties: {
    slug: { type: 'string' },
    applied: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['severity', 'location', 'summary'],
        properties: {
          severity: { type: 'string' },
          location: { type: 'string' },
          summary: { type: 'string' },
        },
      },
    },
    failed: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['severity', 'location', 'reason'],
        properties: {
          severity: { type: 'string' },
          location: { type: 'string' },
          reason: { type: 'string' },
        },
      },
    },
    alreadyFixed: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['severity', 'location', 'reason'],
        properties: {
          severity: { type: 'string' },
          location: { type: 'string' },
          reason: { type: 'string' },
        },
      },
    },
    notes: { type: 'string' },
  },
};

/* ------------------------------------------------ per-slug extra instructions */
const EXTRAS = {
  'forces': `
EXTRA TASK - EXERCISE ID SPLIT (required, do this too):
  The exercise list entry whose id span reads "CH6-P7(a)" must carry the id
  "CH6-P7", because the course brief (project/docs/topics/forces.md) lists
  this exercise under the single id CH6-P7 (parts a and b together - the
  entry's own body answers both).  Change the span's id attribute AND its
  visible text from "CH6-P7(a)" to "CH6-P7", and update the prose in the
  callout near the end of the theory section that lists the six worked
  solutions ("The full worked solutions for CH6-P7(a), CH5-P1, ...") so it
  says CH6-P7.  The table row above already reads CH6-P7 - do not change it.
  Check that no other place on the page still displays "CH6-P7(a)" as an
  exercise identifier (a prose mention of part (a) of a question is fine).`,

  'gravitation': `
EXTRA TASK - EXERCISE ID SPLIT (required, do this too):
  The single exercise list entry whose id span reads "E20 & E21" covers two
  DIFFERENT exercises - E20 (a piece of chalk chalked at a point 2 m above
  the Earth's surface, and the orbital speed that would need) and E21 (two
  galaxies 2.5e6 light years apart orbiting their common centre of mass).
  Split it into TWO separate list items:
    * the first with the id span id="E20" and the visible text "E20",
      covering the chalk problem only;
    * the second with the id span id="E21" and the visible text "E21",
      covering the galactic-orbit problem only.
  Each item keeps the page's existing markup shape (div.ex-head with the
  ex-id and ex-title spans, the badge span, div.ex-body, and a details /
  summary "Worked solution guide" block).  Move the E20 bullet and its
  answer into the first item's guide and the E21 bullets (including the
  "Verify E21" bullet) into the second item's guide; the shared "Official
  answers" paragraph may be split in the same way, one answer sentence per
  item.  Both items must remain readable on their own.  Do not change any
  number - the existing text is already verified.  Check that the ids
  "E20" and "E21" each appear exactly once as an id span.`,

  'harmonic-motion': `
EXTRA TASK - EXERCISE ID SPLIT (required, do this too):
  Three exercise list entries carry grouped ids.  Split each into separate
  list items, one per exercise id:
    * "L7-NUM-1 / L7-NUM-2" - two numerical exercises: L7-NUM-1 is the
      Euler-versus-Euler-Cromer energy test, L7-NUM-2 is the other half of
      that pair; read the existing body text and the brief
      (project/docs/topics/harmonic-motion.md section 9) to see exactly what
      each of the two asks, then give each its own item with its own
      concept, equations and official answer;
    * "L7-NUM-4 / L7-NUM-5" - two numerical exercises about the nonlinear
      spring; split them the same way;
    * "EX-2017-Q8 / EX-2017-Q9" - two May-2017 exam questions about the
      compound pendulum: EX-2017-Q8 is the moment of inertia of the rod
      system and EX-2017-Q9 is its period.  The existing body already gives
      both answers (I = 17/12 m L^2, option C, and
      T = 2 pi sqrt(17 L / 18 g), option B); give each question its own item
      with its own answer.
  Use the brief (project/docs/topics/harmonic-motion.md) as the authority on
  what each id asks and what its official answer is; the page's existing
  text must stay consistent with it.  Each new item keeps the page's
  markup shape (div.ex-head with the ex-id and ex-title spans, the badge
  span, div.ex-body, and any details block).  Do not change any number.`,

  'kinematics-1d': `
EXTRA TASK - EXERCISE ID SPLITS (required, do this too):
  a) In the exam table (section 9.2, "Exam-derived items with no
     exercise-sheet counterpart"), the single row whose id cell reads
     "EX-2019-Q1/3/4" covers THREE DIFFERENT May-2019 exam questions with
     three different answers.  Replace it with THREE rows, ids
     "EX-2019-Q1", "EX-2019-Q3" and "EX-2019-Q4", each with its own
     question text, official answer and link.  The authoritative content is
     in project/docs/topics/kinematics-1d.md section 9.1:
       EX-2019-Q1 - the GPS-tracked wolf: on which marked points of the
         v-t graph is the velocity zero? Answer B - points A, E and H.
       EX-2019-Q3 - the same wolf graph: over which intervals is the
         acceleration approximately constant? Answer C - intervals D-E and
         G-H.
       EX-2019-Q4 - the same wolf graph: at which point (time label) is the
         animal furthest from its start? Answer B - point E.
     The paper file is project/extracted/text/Exams_201905_English_Exam_pdf.txt
     and the key is Exams_201905_English_Answers_pdf.txt.  Keep the table's
     existing five-column shape (id, paper, question, official answer,
     links to).
  b) The worked-solution list entry whose id span reads "K3-P01a-d" (an en
     dash between the a and the d) covers four sub-questions.  Replace that
     single span with four spans, in this order:
       <span class="ex-id" id="K3-P01a">K3-P01a</span>
       <span class="ex-id" id="K3-P01b">K3-P01b</span>
       <span class="ex-id" id="K3-P01c">K3-P01c</span>
       <span class="ex-id" id="K3-P01d">K3-P01d</span>
     so that every sub-item has its own id, exactly as the exercise table
     above already does.  Leave the surrounding title, badge and body text
     alone, and make sure the anchors that link to this entry (the table
     rows for K3-P01a ... K3-P01d use href="#ex-k3-p01") still resolve.
  Do not change any number.`,

  'thermodynamics': `
EXTRA TASK - RE-CHECK THE EARLIER SIMULATION AUDIT:
  An earlier, deeper audit of this page's three simulations is filed at
  project/docs/verify/thermodynamics-simulations.md (22 findings, including
  two CRITICAL ones).  It was written against an OLDER state of the page and
  several of its findings have already been fixed - for example the Carnot
  adiabatic legs now carry the 1/V factor, the Carnot leg indices are
  0-based, the canvases have width and height attributes, and the p-V
  "Start pressure" control has become a "Diagram pressure reference".
  Read that file, check EVERY finding against the CURRENT page, apply the
  ones that are still wrong, and report the rest as already fixed.  Pay
  particular attention to the ones that are about visible output rather
  than code structure: the Carnot legend's dash style against how the
  adiabatic legs are actually drawn, the read-out wording ("work BY the
  gas, forward" when the cycle runs backwards), the legend entries that
  omit or misdescribe what is drawn, the "Reset" buttons that restore only
  one control, the Maxwell-Boltzmann band label and the three
  characteristic-speed labels that can be drawn off-canvas or overlap, the
  T-S inset axis that is labelled T without a unit, and the p-V read-out
  that says "trapezoid, 2000 points" for a 2001-point sum.  These are
  user-visible polish items: fix them so the read-out matches what the
  code actually does.  Do not change any physics constant.`,
};

/* --------------------------------------------------------------- the slugs */
function collectStrings(x) {
  if (typeof x === 'string') return [x];
  if (Array.isArray(x)) return x.flatMap(collectStrings);
  if (x && typeof x === 'object') return Object.values(x).flatMap(collectStrings);
  return [];
}
function parseList(x) {
  if (Array.isArray(x)) return x.map(String).filter(Boolean);
  const s = collectStrings(x);
  if (s.length === 1 && /^\s*\[/.test(s[0])) {
    try {
      const v = JSON.parse(s[0]);
      if (Array.isArray(v)) return v.map(String).filter(Boolean);
    } catch (e) { /* fall through */ }
  }
  return s.filter(Boolean);
}

const raw = typeof args === 'undefined' ? [] : parseList(args);
const slugs = raw.filter((s) => /^[a-z0-9][a-z0-9-]*$/.test(s));

if (!slugs.length) {
  log('no slugs given; nothing to repair');
  return { repaired: [], note: 'no slugs supplied' };
}

log(`repairing ${slugs.length} topic(s): ${slugs.join(', ')}`);

const results = await parallel(
  slugs.map((slug) => () =>
    agent(
      `You are repairing ONE topic page in a static physics course website.

SLUG: ${slug}
PAGE: ${ROOT}/project/web/topics/${slug}/index.html
FINDINGS FILE: ${ROOT}/project/docs/verify/${slug}.md

Read the findings file FIRST, in full. It lists every defect an independent
verifier found in your page, with the location, the problem, the evidence and
the suggested fix.

CHECK BEFORE YOU APPLY - THIS IS ESSENTIAL
The verifier read the page at some earlier moment, and another agent may
have edited it since (repair waves A, B and C ran at the same time as that
verification).  So for EVERY finding:
  1. Read the region the finding names in the CURRENT page.
  2. Decide whether the defect is still there.
  3. If the offending text is gone or now correct, do NOT touch it.  List it
     under "alreadyFixed" with a one-line reason.
  4. If the defect is still there, recompute any disputed number yourself and
     apply a small, surgical Edit.
Never "fix" something that is no longer broken.

ABSOLUTE RULES
1. Use the Edit tool ONLY. Never use Write. Never rewrite the whole file.
   (The upstream provider interrupts and retries agents; a retried agent that
   only calls Edit can never destroy the page, but one that calls Write will
   replace your page with a skeleton.)
2. You own ONLY:
     ${ROOT}/project/web/topics/${slug}/index.html
   and, only if a finding explicitly names a notebook file of this topic,
   that notebook. Never touch any other file. Never touch physics.css,
   physics.js, project/docs/ or another topic's directory.
3. Never open a PDF. Read only from project/extracted/text/*.txt and
   project/extracted/notebooks/*.txt if you need to check a number.
4. Every number you write must be verified by you first - recompute it with
   the project's Python (.venv/bin/python) or with Node. If a finding's
   suggested fix is itself wrong, keep the page's own correct content, fix
   the error, and say so in the report.
5. Never invent exam statistics. The authoritative counts are in
   ${ROOT}/project/docs/exams/exam-analysis.md (section 4.1 master table and
   section 4.2 arithmetic) and ${ROOT}/project/docs/exams/papers/*.md.
   If a finding says the page contains invented or wrong exam counts,
   replace them with the counts from that analysis, and name the corpus the
   counts came from.
6. Keep the page's markup conventions: the shared stylesheet and script are
   not yours to change. LaTeX is written with $...$, $$...$$, \\(...\\) and
   \\[...\\] delimiters.
7. When a finding is about the physics, check the SIGN CONVENTION and state
   it in the text wherever a sign matters.

METHOD
a. Read the findings file.
b. For each finding, Read the exact region of the page it names.
c. Recompute any number that the finding disputes.
d. Apply one small Edit per live finding. After each Edit, confirm it landed.
e. Do the extra task for this topic below, if there is one.
f. When all findings are handled, run the project's own gates on your page:
     cd ${ROOT} && node project/tools/calc_harness.js project/web/topics/${slug}/index.html
     cd ${ROOT} && .venv/bin/python -I project/tools/check_calculator_defaults.py
     cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py
     cd ${ROOT} && .venv/bin/python -I project/tools/check_topic_exercises.py
   check_links.py and check_topic_exercises.py are repo-wide and may report
   errors in OTHER agents' pages; only your own page matters to you. Report
   that you saw them.
g. If a finding names a notebook of this topic, edit the notebook and
   re-execute it:
     cd ${ROOT} && .venv/bin/python -I project/tools/run_notebooks.py --slug ${slug}

REPORT
Return a JSON object with:
  slug, applied[] (severity, location, summary), failed[] (severity,
  location, reason - use this when a finding could not be applied or was
  itself wrong), alreadyFixed[] (severity, location, reason - the findings
  that were no longer defects on the current page), notes (a short
  paragraph).${EXTRAS[slug] || ''}`,
      { label: `repair6:${slug}`, phase: 'Repair', schema: FINDING_SCHEMA }
    )
  )
);

const clean = results.filter(Boolean);
const applied = clean.flatMap((r) => r.applied || []);
const failed = clean.flatMap((r) => r.failed || []);
const stale = clean.flatMap((r) => r.alreadyFixed || []);
log(`applied ${applied.length}; ${stale.length} already fixed; ${failed.length} could not be applied`);

return {
  repaired: clean.map((r) => ({
    slug: r.slug,
    applied: (r.applied || []).length,
    alreadyFixed: (r.alreadyFixed || []).length,
    failed: (r.failed || []).length,
  })),
  applied,
  failed,
  alreadyFixed: stale,
  notes: clean.map((r) => `${r.slug}: ${r.notes}`),
};
