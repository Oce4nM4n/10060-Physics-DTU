/* Wave 7: close the remaining STRUCTURAL gaps in the topic pages.
 *
 * WHY A SEPARATE WAVE
 * -------------------
 * Wave 6 (the "wave D" repair wave) applied the wave-B verification findings.
 * The deterministic checker project/tools/check_topic_structure.py then
 * reported three things that are NOT verification findings, because they are
 * about the shape of the page rather than about the physics:
 *
 *   1. gravitation: <section id="formulas"> is never closed, so #problems,
 *      #calculators, #simulations and #exercises all end up nested inside it
 *      in the DOM;
 *   2. thermodynamics: four equation cards in #formulas carry no variable
 *      list, which CONVENTIONS.md section 5 requires of every .formula block;
 *   3. thermodynamics: #problems has standard- and hard-level worked examples
 *      but no basic-level one, and CONVENTIONS.md section 5 requires all three
 *      levels.
 *
 * THE EDIT-ONLY CONTRACT  (unchanged from wave 5 and 6)
 * ---------------------------------------------------
 * The upstream model provider interrupts and retries agents.  A retried BUILD
 * agent restarts its page from a skeleton and destroys the finished page; a
 * retried agent that only ever calls Edit cannot.  So:
 *   * Edit tool ONLY - never Write;
 *   * touch only project/web/topics/<its-slug>/index.html;
 *   * apply each change as a separate, small, surgical Edit;
 *   * re-read the region after editing to confirm the replacement landed.
 *
 * THE EDITS MUST NOT DISTURB THE WAVES BEFORE THEM
 * -------------------------------------------------
 * Wave 6 may still be editing the same page.  So every agent READS THE
 * CURRENT FILE FIRST and makes its own edits against what it finds there.
 */

export const meta = {
  name: 'physics-wave7-structure',
  description: 'Close the remaining structural gaps (unclosed sections, missing variable lists, missing difficulty levels)',
  phases: [
    { title: 'Structure', detail: 'one Edit-only agent per topic' },
  ],
};

const ROOT = process.env.PHYSICS_ROOT || process.cwd();

const RESULT_SCHEMA = {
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
    notes: { type: 'string' },
  },
};

/* ------------------------------------------------ per-slug extra instructions */
const EXTRAS = {
  'gravitation': `
EXTRA TASK 1 - CLOSE THE UNCLOSED SECTION (this is the only defect):
  The page opens <section id="formulas"> and never closes it.  Every
  <section> after it (#problems, #calculators, #simulations, #exercises) is
  therefore nested inside #formulas in the DOM, and the whole page ends with
  one unclosed <div>.  The fix is ONE line: insert

        </section>

  immediately BEFORE the line that opens <section id="problems">, so that
  #formulas is a sibling of #problems and the sections are siblings of each
  other again.  Do NOT re-indent anything, do NOT move any content, do NOT
  change a single word of prose or any number.  Verify afterwards with
  .venv/bin/python -I project/tools/check_topic_structure.py and confirm that
  gravitation no longer appears in the issue list and that the three worked
  examples that live at the end of #problems (the ones whose formula block
  begins with \\textbf{Basic}, \\textbf{Standard} and \\textbf{Hard}) are still
  inside #problems, not inside #formulas.

EXTRA TASK 2 - NOTHING ELSE.  Do not add, remove or rewrite any content on
  this page.  The other findings in project/docs/verify/gravitation.md are the
  job of the wave-6 agent and have already been applied.`,

  'thermodynamics': `
EXTRA TASK 1 - GIVE EVERY EQUATION CARD ITS VARIABLE LIST:
  CONVENTIONS.md section 5 requires EVERY .formula block to contain a <dl>
  that defines each variable with its symbol, its meaning, its SI unit and its
  SI dimension.  Some of the equation cards in #formulas do not have one.
  Find them: they are the <div class="formula"> blocks in <section id="formulas">
  that contain a <div class="f-eq"> with the equation but no <dl> after it.
  For EACH such card, insert a <dl> between the </div> that closes the f-eq
  div and the <div class="f-meta"> that follows it, in the page's own style:

        <dl>
          <dt>\\(p_1\\)</dt><dd>first pressure [Pa] [M L<sup>&minus;1</sup>T<sup>&minus;2</sup>]</dd>
          <dt>\\(V_1\\)</dt><dd>first volume [m&sup3;] [L&sup3;]</dd>
          ...
        </dl>

  Rules for the variable list:
    * define EVERY symbol that appears in the equation, and no others;
    * give the SI unit and the SI dimension, exactly as the neighbouring cards
      on the page do (the page uses \\(x\\) in <dt> and [unit] [dimension] in
      <dd>, with &minus; for a minus sign and &sup2;/&sup3; for the powers);
    * the variable must be one the surrounding text actually uses;
    * do not change the equation, the interpretation, the assumptions or any
      number.
  The summary cards that bundle several equations into one f-eq are a
  different kind of block: if such a card repeats the variables of the
  individual cards, it may keep its current form - say so in your report
  instead of inventing a new list for it.  The checker only insists on a
  variable list for a card that introduces an equation on its own.

EXTRA TASK 2 - ADD THE MISSING BASIC-LEVEL WORKED EXAMPLE:
  CONVENTIONS.md section 5 requires the problem guides to include worked
  examples at three levels: basic, standard and hard.  This page has the
  standard- and hard-level ones but no basic-level one.
  Add ONE basic-level worked example to <section id="problems">, in the same
  style as the standard and hard ones on the page.  It must:
    * be a genuinely basic problem of this topic, drawn from the course
      material if there is one (the exercise sheets, the weekly problem sets,
      the exam papers).  Read the source files in project/extracted/text/ -
      never open a PDF - and the brief project/docs/topics/thermodynamics.md;
    * be solved completely, with the algebra, the substitutions with units and
      the final numerical result, and an interpretation of the answer;
    * state the assumptions it makes;
    * carry the level in its heading or its label, so that the word "basic"
      actually appears next to it - follow the convention the standard and
      hard examples on this page already use;
    * not repeat a question the standard and hard examples already use.
  Every number must be verified by you: recompute it with
  .venv/bin/python (numpy/scipy/sympy are installed) and, where the course
  material prints an official answer, quote the official answer as printed
  and check that your derivation reproduces it.  If you cannot find a source
  question, write an original basic example built on the page's own formulas
  and say in your report that it is original - do NOT invent an exam question
  and do NOT invent exam statistics.
  Never reproduce a whole copyrighted exercise sheet: write original prose that
  teaches the same method and cite the source file.`,

  'electromagnetic-induction': `
EXTRA TASK - NOTHING TO DO.  The unclosed <div class="formula"> on this page
  has already been repaired.  Read project/web/topics/electromagnetic-induction/index.html,
  confirm that
    .venv/bin/python -I project/tools/check_topic_structure.py
  no longer lists electromagnetic-induction, and then report "nothing to do"
  with that confirmation.  Do not change anything else on the page.`,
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

log(`closing the structural gaps on ${slugs.length} topic(s): ${slugs.join(', ')}`);

const results = await parallel(
  slugs.map((slug) => () =>
    agent(
      `You are closing STRUCTURAL gaps in ONE topic page of a static physics
course website.

SLUG: ${slug}
PAGE: ${ROOT}/project/web/topics/${slug}/index.html

The project contract is ${ROOT}/project/docs/CONVENTIONS.md section 5 ("Topic
website template").  Read the parts of it that your task below refers to.

ABSOLUTE RULES
1. Use the Edit tool ONLY. Never use Write. Never rewrite the whole file.
2. You own ONLY ${ROOT}/project/web/topics/${slug}/index.html.
   Never touch physics.css, physics.js, project/docs/ or another topic's
   directory.
3. Never open a PDF. Read only from project/extracted/text/*.txt and
   project/extracted/notebooks/*.txt if you need to check a number.
4. Every number you write must be verified by you first - recompute it with
   the project's Python (.venv/bin/python) or with Node.  Never invent exam
   statistics.
5. Keep the page's markup conventions and its indentation.  The shared
   stylesheet and script are not yours to change.  LaTeX is written with
   $...$, $$...$$, \\(...\\) and \\[...\\] delimiters.
6. The file may have been edited by another agent while you were reading it.
   If an Edit fails because the text has changed, READ the region again and
   re-apply your change against the current text - do not give up and do not
   overwrite anything.

METHOD
a. Read the task below.
b. Read the CURRENT page around every place you have to change.
c. Apply one small Edit per change.  After each Edit, confirm it landed.
d. Run the project's own gate on your page:
     cd ${ROOT} && .venv/bin/python -I project/tools/check_topic_structure.py
     cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py
     cd ${ROOT} && .venv/bin/python -I project/tools/check_topic_exercises.py
   check_links.py and check_topic_exercises.py are repo-wide and may report
   errors in OTHER pages; only your own page matters to you.  Report what you
   saw.

REPORT
Return a JSON object with:
  slug, applied[] (severity, location, summary), failed[] (severity, location,
  reason), notes (a short paragraph that says what you changed and what the
  gate printed for your page).${EXTRAS[slug] || ''}`,
      { label: `structure7:${slug}`, phase: 'Structure', schema: RESULT_SCHEMA }
    )
  )
);

const clean = results.filter(Boolean);
const applied = clean.flatMap((r) => r.applied || []);
const failed = clean.flatMap((r) => r.failed || []);
log(`applied ${applied.length}; ${failed.length} could not be applied`);

return {
  repaired: clean.map((r) => ({
    slug: r.slug,
    applied: (r.applied || []).length,
    failed: (r.failed || []).length,
  })),
  applied,
  failed,
  notes: clean.map((r) => `${r.slug}: ${r.notes}`),
};
