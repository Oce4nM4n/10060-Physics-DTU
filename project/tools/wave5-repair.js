/* Wave 5: apply the wave-3 verification findings to the topic pages.
 *
 * WHY A REPAIR WAVE
 * -----------------
 * The wave-3 verifiers found real defects - wrong physics, invented exam
 * statistics, broken calculators - in the pages that the wave-2 build
 * workflow produced.  Every defect is filed per topic in
 * project/docs/verify/<slug>.md, with the location, the problem, the reason
 * and the exact fix.
 *
 * THE EDIT-ONLY CONTRACT  (this is the important part)
 * ----------------------------------------------------
 * The upstream model provider is unreliable: an agent whose request is
 * interrupted is retried, and a retried BUILD agent restarts its page from a
 * skeleton - which destroys the finished page.  A retried REPAIR agent that
 * only ever calls Edit cannot do that: at worst it applies half of its
 * edits, which is a page that is still complete and still readable.
 *
 * So every agent in this wave must:
 *   * use the Edit tool ONLY - never Write, never "rewrite the page";
 *   * touch only project/web/topics/<its-slug>/index.html and, where a
 *     finding names it, the matching notebook;
 *   * apply each finding as a separate, small, surgical Edit;
 *   * re-read the region after editing to confirm the replacement landed;
 *   * verify the result with the project's own gates.
 *
 * The agent's final report is a JSON object listing what it fixed and what
 * it could not.
 */

export const meta = {
  name: 'physics-wave5-repair',
  description: 'Apply the wave-3 verification findings to the topic pages, one agent per topic',
  phases: [
    { title: 'Repair', detail: 'one Edit-only agent per topic applies its findings' },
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
    notes: { type: 'string' },
  },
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
d. Apply one small Edit per finding. After each Edit, confirm it landed.
e. When all findings are handled, run the project's own gates on your page:
     cd ${ROOT} && node project/tools/calc_harness.js project/web/topics/${slug}/index.html
     cd ${ROOT} && .venv/bin/python -I project/tools/check_calculator_defaults.py
     cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py
   check_links.py is repo-wide and may report errors in OTHER agents' pages;
   only your own page matters to you. Report that you saw them.
f. If a finding names a notebook of this topic, edit the notebook and
   re-execute it:
     cd ${ROOT} && .venv/bin/python -I project/tools/run_notebooks.py --slug ${slug}

REPORT
Return a JSON object with:
  slug, applied[] (severity, location, summary), failed[] (severity,
  location, reason - use this when a finding could not be applied or was
  itself wrong), notes (a short paragraph).`,
      { label: `repair:${slug}`, phase: 'Repair', schema: FINDING_SCHEMA }
    )
  )
);

const clean = results.filter(Boolean);
const applied = clean.flatMap((r) => r.applied || []);
const failed = clean.flatMap((r) => r.failed || []);
log(`applied ${applied.length} finding(s); ${failed.length} could not be applied`);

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
