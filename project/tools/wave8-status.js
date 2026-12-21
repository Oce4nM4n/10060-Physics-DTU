/* Wave 8: the two cross-cutting gaps the wave-3 verification left open.
 *
 * WHY A SEPARATE WAVE
 * -------------------
 * Wave 3 (project/tools/wave3-verify.js) verified each topic page with one
 * independent agent, then repaired each topic with an Edit-only agent.  Two
 * things did NOT get repaired by wave 3:
 *
 *   1. THE GLOBAL VERIFIER'S FINDINGS.  Wave 3 runs 21 topic verifiers plus
 *      one global verifier, but its repair pipeline is built from the TOPIC
 *      results only (`toFix` comes from `topicResults`).  The global
 *      verifier's findings were reported and then dropped.  Six of them
 *      touch topic pages and are real defects - including a MAJOR physics
 *      error on sources-magnetic-field, where the page prints the
 *      DEC2024-Q24 distractor `I = 2Bl/mg` as the official answer instead of
 *      `I = 2mg/(Bl)`.
 *
 *   2. THE STATUS-LABEL GAP.  CONVENTIONS.md section 5 ("Clearly
 *      distinguish") requires every equation to be identifiable as a
 *      fundamental law, a derived formula under stated assumptions, an
 *      approximation valid only in a regime, a mathematical identity used in
 *      a derivation, or a definition.  The new gate
 *      project/tools/check_status_labels.py reports 30 of the 427 equation
 *      cards with no such label, concentrated in harmonic-motion (16) and
 *      potential-energy (8).
 *
 * THE EDIT-ONLY CONTRACT  (unchanged from wave 5, 6 and 7)
 * -------------------------------------------------------
 * The upstream model provider interrupts and retries agents.  A retried BUILD
 * agent restarts its page from a skeleton and destroys the finished page; a
 * retried agent that only ever calls Edit cannot.  So:
 *   * Edit tool ONLY - never Write;
 *   * touch only project/web/topics/<its-slug>/index.html;
 *   * apply each change as a separate, small, surgical Edit;
 *   * re-read the region after editing to confirm the replacement landed.
 *
 * CHECK BEFORE YOU APPLY
 * -----------------------
 * Wave 3's repair agents may still have edited the same page, and a wave-3
 * repair may already have fixed part of what is described here.  Every agent
 * reads the CURRENT file and fixes only what is demonstrably still wrong; a
 * defect that is already gone is reported as ALREADY_FIXED and nothing is
 * changed for it.
 *
 * THE EXAM POPULATION
 * -------------------
 * Several pages report their exam counts against two different populations.
 * The canonical one - the one project/docs/exams/exam-analysis.md section 3.3
 * and section 4 use, and the one every other page uses - is the eight graded
 * course-10060 sittings (146 items, 144 of them physics questions) plus the
 * 20-question training set = 164 distinct physics questions, 162 of them
 * mapped onto the 21 topic slugs.  The June 2025 course-10062 paper is a
 * DIFFERENT course and is deliberately excluded (exam-analysis.md section 3.2
 * and section 11 row 20), although its items may still be CITED by course
 * number in a problem guide.  Citing an item is fine; counting it in the
 * corpus statistics is not.
 */
export const meta = {
  name: 'physics-wave8-status',
  description: 'Apply the global verifier findings and give every equation card a status label',
  phases: [
    { title: 'Status', detail: 'one Edit-only agent per topic' },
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
  'collisions': `
EXTRA TASK - DECEMBER 2024 IS LEFT UNCLASSIFIED BY THE EXAM RULE:
  In the "Negative marking changes the strategy" callout (around line 221) the
  text says "Summer 2025 on there is no penalty for a wrong answer and no
  "Do not know" option at all".  December 2024 sits chronologically BETWEEN
  Summer 2024 and Summer 2025, so "Summer 2025 on" leaves it unclassified: a
  reader would assume the 26-item December 2024 paper penalises wrong answers
  and carries "Do not know", which project/docs/exams/exam-analysis.md section
  2.2 states is false.
  Replace that clause with:

        in Summer 2025, December 2024 and December 2025 there is no penalty for a
        wrong answer and no "Do not know" option at all

  Keep the rest of the sentence, the markup and the indentation; only that
  clause changes.  Do not change anything else on the page.`,

  'electromagnetic-induction': `
EXTRA TASK 1 - THE EXAM BADGE COUNTS A PAPER THAT IS NOT IN THE CORPUS:
  Two places on this page count exam items against the June 2025 course-10062
  paper, which project/docs/exams/exam-analysis.md section 3.2 and section 11
  row 20 deliberately EXCLUDE - that paper is a different course, so "Summer
  2025" always means the course-10060 paper, and no corpus statistic changes.
  The canonical corpus is the eight graded 10060 sittings (146 items, 144 of
  them physics questions) plus the 20-question training set = 164 distinct
  physics questions.

  (a) The badge near the top of the page reads
        <span class="badge badge-info">Exams: 5 questions in 3 papers</span>
      Change it to
        <span class="badge badge-info">Exams: 3 questions in 2 papers</span>
      The analysis matrix in exam-analysis.md section 4 counts 3 induction
      questions: December 2024 Q26, December 2025 Q23 and December 2025 Q24.

  (b) The paragraph under the exam table ("Total: 5 induction questions across
      3 of the course papers examined (December 2024, December 2025 and the
      June 2025 course-10062 paper).") and the parenthetical after it rest on a
      false statement about project/docs/exams/exams-2024-2025.md: that file
      covers ONLY the two summer papers - its scope statement says "the two
      most recent 10060 multiple-choice papers in the workspace - Summer 2024
      and Summer 2025", "Two papers, 29 numbered items" - and it lists
      electromagnetic-induction among the topics with NO direct evidence in
      those two papers.  It mentions no December 2024 or December 2025 induction
      item at all, so it cannot have tagged them.

      Replace that whole paragraph with this, which states the same count
      honestly and names the population:

        <p><strong>Total: 3 induction questions across 2 of the course papers
           examined (December 2024 and December 2025).</strong> No frequency
           beyond this count is claimed. (The count comes from
           <code>project/docs/exams/exam-analysis.md</code> section 4, which
           analyses the eight graded course-10060 sittings plus the 20-question
           training set - 146 graded items, 144 of them physics questions, 164
           distinct physics questions in all. The June 2025 course-10062 paper
           is a different course and is deliberately excluded from that corpus;
           it contains two further induction questions, Q24 and Q25, which are
           cited by course number in this page's problem guides but are not
           counted in the badge above.)</p>

      If the page's problem guides cite those two course-10062 questions, KEEP
      those citations - citing an item by course number is allowed; counting it
      in the corpus statistics is not.  Do not delete them.
      Do not change anything else on the page.`,

  'heat-pumps': `
EXTRA TASK - THE EXAM-RELEVANCE CALLOUT STATES THE OLD EXAM RULE:
  In the "Exam relevance" callout the parenthesis

        (4 hours, 14&ndash;15 items, negative marking, &ldquo;Do not know&rdquo; neutral)

  is the stale rule.  December 2024 has 26 items and December 2025 has 24,
  neither with negative marking, and the two summer sittings ran for 2 h, not
  4 h.  project/docs/CONVENTIONS.md section 3 and
  project/docs/exams/exam-analysis.md section 2.2 give the corrected rule, and
  this page's own table 20 lines below lists the December 2024 and December
  2025 heat-pump items - so the page currently contradicts itself.
  Replace that parenthesis with:

        (the item count varies from 14 to 26 across the eight graded sittings;
         the papers up to and including Summer 2024 penalise wrong answers and
         give every item a neutral &ldquo;Do not know&rdquo; option, while
         Summer 2025, December 2024 and December 2025 do not penalise wrong
         answers and carry no &ldquo;Do not know&rdquo; option, though a
         partially correct combination of options can score positively; the two
         summer sittings ran for 2 h and every other graded sitting for 4 h)

  Keep the markup and the surrounding sentences; only that parenthetical
  changes.  Do not change anything else on the page.  changes.  Do not change anything else on the page.
EXTRA TASK 2 - THE COP SYMBOLS DIFFER FROM THE THERMODYNAMICS PAGE:
  This page writes the two coefficients of performance as K_R and K_P.
  The thermodynamics page (project/web/topics/thermodynamics/index.html)
  writes the SAME two quantities as K_ref and K_HP.  A reader who moves
  between the two pages sees an unexplained change of symbol for one physical
  quantity.

  Add ONE paragraph immediately after the page's "Definitions." paragraph in
  the theory section - the one that reads

        <p><strong>Definitions.</strong> $K_R$ &mdash; refrigerator coefficient of
           performance [1, dimensionless]; $K_P$ &mdash; heat-pump coefficient of
           performance, written COP on data sheets [1, dimensionless].</p>

  The new paragraph:

        <p><strong>Notation.</strong> This page writes the two coefficients of
           performance as $K_R$ and $K_P$; the thermodynamics page writes the
           same two quantities as <code>K<sub>ref</sub></code> and
           <code>K<sub>HP</sub></code> &mdash; so
           <code>K<sub>R</sub> = K<sub>ref</sub></code> and
           <code>K<sub>P</sub> = K<sub>HP</sub></code>.</p>

  Do NOT rename any symbol anywhere.  Do not change any equation, any number,
  any calculator, any simulation or any other word of the page.  If the page
  already carries a notation sentence, report it as ALREADY_FIXED and change
  nothing.
`,

  'magnetic-fields-forces': `
EXTRA TASK - A CURRENT IS LABELLED AS A FORCE:
  In the Category 5.4 worked-examples table the "Hard" row reads

        <strong>B</strong> - $F = 2mg/(Bl)$; the lower pulley carries two strands

  2mg/(Bl) is a CURRENT (A), not a force (N); the force in the balance is
  F = BIl = 2mg.  As written the row teaches a student that a force equals
  2mg/(Bl).  The other two places on the page that quote this answer (the
  exam-relevance table and the exercise table) already have it right as
  "2mg/(Bl)".
  Change that cell to:

        <strong>B</strong> - $I = 2mg/(Bl)$, so the magnetic force
        $F = BIl = 2mg$; the lower pulley carries two strands

  Do not change anything else on the page.`,

  'sources-magnetic-field': `
EXTRA TASK - THE OFFICIAL ANSWER IS PRINTED AS ITS OWN INVERSE:
  Two places on this page give the December 2024 Q24 answer as "I = 2Bl/mg".
  That is the INVERSE of the correct answer: 2Bl/mg has units of A^-1
  (T*m / (kg*m/s^2) = 1/A), not amperes.  The extracted paper text confirms
  that option B is I = 2mg/(Bl) and option C is 2Bl/mg - the page has printed
  the distractor as the key.  The correct balance is B*I*l = 2mg (the lower
  pulley carries two strands, so the tension is 2mg), giving I = 2mg/(Bl),
  which has units of A.
  Change BOTH:
    - around line 2019:
        official answer <strong>B) \\(I = 2Bl/mg\\)</strong>
      becomes
        official answer <strong>B) \\(I = 2mg/(Bl)\\)</strong>
    - around line 4398:
        <strong>B)</strong> $I = 2Bl/mg$
      becomes
        <strong>B)</strong> $I = 2mg/(Bl)$

  Read the surrounding text first: if it also states the balance, keep it; if
  it states a balance in the wrong direction, correct that too and report it.
  Do not change anything else on the page.`,

  'thermodynamics': `
EXTRA TASK - THE EXAM STATISTICS USE A SECOND, WIDER POPULATION:
  This page leads with "Across the nine full papers in the repository there are
  30 thermodynamics questions out of the 168 physics questions in them (171
  items in all, three of them administrative language selectors), about 18 %".
  Those figures count the June 2025 course-10062 paper, which
  project/docs/exams/exam-analysis.md section 3.2 and section 11 row 20
  deliberately EXCLUDE - that paper is a DIFFERENT course, so every count in
  the analysis, and on every other page of this site, uses the canonical
  corpus: the eight graded course-10060 sittings (146 items, 144 of them
  physics questions) plus the 20-question training set = 164 distinct physics
  questions, 162 of them mapped onto the 21 topic slugs.

  The authoritative per-topic numbers, from the analysis's own per-paper
  matrix (section 4):
    thermodynamics   3 + 3 + 4 + 4 + 0 + 0 + 6 + 4 = 24 in the eight graded
                     sittings, plus 5 in the training set = 29 in all.
    heat-pumps       5 in the eight graded sittings, 0 in the training set.

  Replace the paragraph so that the CANONICAL count is the headline.  The
  paragraph already contains the correct statement ("The canonical corpus of
  exam-analysis.md covers the eight graded sittings plus the 20-question
  training set and holds 164 distinct physics questions (166 items including
  administrative ones), of which this topic accounts for 29 - 24 in the graded
  papers and 5 in the training set"), so keep that and replace only the
  leading sentence, e.g.:

        <p>Across the eight graded course papers there are <strong>24
           thermodynamics questions out of the 144 physics questions in them</strong>
           (146 graded items in all) - and <strong>29 in all</strong>, about
           18 % of the 164 distinct physics questions, once the 20-question
           training set is added. The canonical corpus of
           <em>exam-analysis.md</em> covers the eight graded sittings plus the
           training set and holds 164 distinct physics questions (166 items
           including administrative ones), of which this topic accounts for 29 -
           24 in the graded papers and 5 in the training set; the June 2025
           course-10062 paper has no row in that analysis, and its six
           thermodynamics items (Q14-Q19) are cited by course number in the
           problem guides below without being counted here. The counts below
           were produced by reading every question in every paper, not by
           keyword matching.</p>

  The table caption underneath reads "Thermodynamics questions per paper (all
  nine full papers in the repository; counts read from the papers themselves)".
  Its "nine" means something different from the analysis's "nine sources" (the
  analysis's ninth source is the TRAINING SET, which this table does not have
  a row for).  Rewrite the caption so the population is unambiguous, e.g.:

        <caption>Thermodynamics questions per paper (the eight graded
        course-10060 papers, plus the June 2025 course-10062 paper of a
        different course, which is excluded from the corpus counts; the training
        set is counted below the table; counts read from the papers
        themselves)</caption>

  Keep the table's 10062 row and keep the citations of those questions in the
  problem guides - citing an item by course number is fine; counting it in the
  corpus statistics is not.  Do not change any other number on the page.  the corpus statistics is not.  Do not change any other number on the page.
EXTRA TASK 2 - THE COP SYMBOLS DIFFER FROM THE HEAT-PUMPS PAGE:
  This page writes the two coefficients of performance as K_ref and K_HP.
  The heat-pumps page (project/web/topics/heat-pumps/index.html) writes the
  SAME two quantities as K_R and K_P.  A reader who moves between the two
  pages sees an unexplained change of symbol for one physical quantity.

  Add ONE paragraph to the f-meta of the FIRST COP card in the page's theory
  section - the card whose f-eq reads

      $$K_{\\text{ref}} = \\frac{Q_c}{W}, \\qquad K_{\\text{HP}} = \\frac{Q_h}{W} = K_{\\text{ref}} + 1 = \\frac{1}{e}$$

  (there are two copies of that card, one in the theory section and one in
  the formula cheatsheet; put the note in the THEORY one, as the first
  <p> of its <div class="f-meta">).  The paragraph:

      <p><strong>Notation.</strong> This page writes the two coefficients of
         performance as <code>K<sub>ref</sub></code> and
         <code>K<sub>HP</sub></code>; the heat-pumps page writes the same two
         quantities as <code>K<sub>R</sub></code> and <code>K<sub>P</sub></code>
         - so <code>K<sub>ref</sub> = K<sub>R</sub></code> and
         <code>K<sub>HP</sub> = K<sub>P</sub></code>.</p>

  Do NOT rename any symbol anywhere.  Do not change any equation, any number,
  any calculator, any simulation or any other word of the page.  If the page
  already carries a notation sentence, report it as ALREADY_FIXED and change
  nothing.
`,

  'electric-potential-currents': `
EXTRA TASK - THE EXAM STATISTICS USE A SECOND, WIDER POPULATION:
  This page says "Counting it, the topic accounts for 3 questions in 3 of the 9
  graded papers - 3 of the 168 physics questions in them (171 items in all,
  three of them administrative language selectors), about 1.8 %".  Those figures
  count the June 2025 course-10062 paper, which
  project/docs/exams/exam-analysis.md section 3.2 and section 11 row 20
  deliberately EXCLUDE - that paper is a DIFFERENT course, so every count in
  the analysis, and on every other page of this site, uses the canonical
  corpus: the eight graded course-10060 sittings (146 items, 144 of them
  physics questions) plus the 20-question training set = 164 distinct physics
  questions.

  The authoritative per-topic numbers, from the analysis's own per-paper
  matrix (section 4):
    electric-potential-currents   1 in December 2024 and 1 in December 2025 =
                                   2 questions in 2 of the 8 graded papers,
                                   and 0 in the training set.

  Replace that sentence so the canonical count is the headline, e.g.:

        Counting it, the topic accounts for <strong>2 questions in 2 of the 8
        graded papers</strong> - 2 of the 144 graded physics questions, and 2 of
        the 164 distinct physics questions in the corpus, about 1.2 %.

  The paragraph already continues with the correct statement ("The corpus of
  exam-analysis.md covers the eight graded sittings plus the 20-question
  training set and holds 164 distinct physics questions (166 items including
  administrative ones), of which this slug accounts for 2; the June 2025
  course-10062 Q22 has no row in that analysis") - keep it.

  The June 2025 course-10062 Q22 is a BOUNDARY item: the analysis files it
  under electric-charges-fields, not here.  Keep the sentence that cites it and
  keep the sentence that explains why it belongs to this topic as well - but
  make clear it is not counted in the corpus statistics.  Do not change any
  other number on the page.`,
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

log(`applying the global findings and the status-label gap on ${slugs.length} topic(s): ${slugs.join(', ')}`);

const results = await parallel(
  slugs.map((slug) => () =>
    agent(
      `You are closing two cross-cutting gaps in ONE topic page of a static
physics course website.

SLUG: ${slug}
PAGE: ${ROOT}/project/web/topics/${slug}/index.html
BRIEF: ${ROOT}/project/docs/topics/${slug}.md

The project contract is ${ROOT}/project/docs/CONVENTIONS.md - read section 5
("Topic website template") and its "Clearly distinguish" paragraph, which is
what your main task is about.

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
7. CHECK BEFORE YOU APPLY.  Another repair wave may already have fixed part of
   what is described here.  Fix only what is demonstrably still wrong on the
   page as it is NOW; report anything already correct as ALREADY_FIXED and
   change nothing for it.

MAIN TASK - GIVE EVERY EQUATION CARD AN EXPLICIT STATUS CLASSIFICATION:
  CONVENTIONS.md section 5 ("Clearly distinguish") requires a reader to be
  able to tell, for every equation, whether it is
    * a FUNDAMENTAL LAW                (Newton's second law, Coulomb's law)
    * a DERIVED FORMULA UNDER ASSUMPTIONS  (v^2 = v_0^2 + 2 a dx for CONSTANT
                                     acceleration)
    * an APPROXIMATION                 (valid only in a regime: sin t ~ t for
                                     small t, point-charge field for r >> R)
    * a MATHEMATICAL IDENTITY           (an identity used in a derivation)
    * a DEFINITION                      (the definition of a quantity)

  FIND THE GAPS:
    - Read the page's <section id="formulas">.
    - Split it into the <div class="formula"> blocks (the cards).
    - For each card take its FULL text - the .f-eq equation plus the .f-meta
      paragraphs - and check whether one of those words appears.
    - A card with none of them is a gap.  Some pages put the label inline in
      the equation as \\qquad \\text{(FUNDAMENTAL LAW - ...)}; that counts, and
      you do NOT add a second label to those cards.
    - The gate tells you exactly which cards are missing:
        cd ${ROOT} && .venv/bin/python -I project/tools/check_status_labels.py --slug ${slug}
      It prints the card number and the equation of every gap.  Run it FIRST
      and again at the end.

  CLASSIFY EACH GAP FROM THE BRIEF:
    - The topic's brief is ${ROOT}/project/docs/topics/${slug}.md and it
      carries a classification for essentially every equation.  Match each gap
      card to its equation in the brief and take the BRIEF's classification for
      it.
    - The briefs use several dialects - "\\textbf{FUNDAMENTAL LAW}",
      "**FUNDAMENTAL LAW**", "[\\text{DEFINITION}]",
      "\\text{[FUNDAMENTAL LAW: ...]}", and a table column reading
      "- (fundamental law)" / "- (definition)" / "- (mathematical identity)" /
      "- (empirical law)".  All of these count.
    - If the brief's label is one of the five above, use it.
    - If the brief's label is "empirical law" (Coulomb friction and the like),
      write "DERIVED FORMULA UNDER ASSUMPTIONS (empirical law - ...)" and say
      so in your report.
    - If the brief gives no classification for that equation, classify it
      yourself from the physics and say in your report that the brief was
      silent.
    - The reason after the label must state the assumption or regime, e.g.
      "(constant force)", "(spherical, non-rotating Earth)", "(small angles)".
      Never write a bare label with no reason.

  WRITE IT IN:
    Insert a paragraph as the FIRST child of the card's <div class="f-meta">,
    in the page's own style:

      <p><strong>Status:</strong> FUNDAMENTAL LAW (Newton's second law).</p>

    Where a card bundles several equations that the brief classifies
    differently, list them one by one with the page's existing badge markup,
    e.g.

      <p><strong>Status:</strong> Q1 <span class="badge badge-high">FUNDAMENTAL LAW</span>
         (the definition of a conservative force); Q3 <span class="badge badge-medium">DERIVED</span>
         (it holds iff Q1 holds).</p>

  RULES FOR THIS TASK:
    * Do NOT change the equation, the variable list, the interpretation, the
      assumptions, the worked example, any number or any other word of the
      page.
    * Do NOT re-label a card that already carries a classification.
    * Do NOT invent a classification that contradicts the brief.  If the
      brief's label and the page's existing text disagree, keep the brief's
      label and REPORT the disagreement instead of editing the prose.
    * If you find a card whose EXISTING label contradicts the brief, do not
      change it - report it clearly, with the card number and both texts, and
      put it in your notes.

${EXTRAS[slug] || 'EXTRA TASK - NONE.  This page has no additional finding beyond the status-label gap above.  Do only the status-label work and change nothing else.'}

METHOD
a. Read the task above.
b. Read the CURRENT page around every place you have to change.
c. Apply one small Edit per change.  After each Edit, confirm it landed.
d. Run the project's own gates on your page:
     cd ${ROOT} && .venv/bin/python -I project/tools/check_status_labels.py --slug ${slug}
     cd ${ROOT} && .venv/bin/python -I project/tools/check_topic_structure.py
     cd ${ROOT} && node project/tools/calc_harness.js ${ROOT}/project/web/topics/${slug}/index.html
   check_topic_structure.py and calc_harness.js are repo-wide and may report
   problems in OTHER pages; only your own page matters to you.  Report what you
   saw.

REPORT
  Call the StructuredOutput tool with:
    slug          - ${slug}
    applied       - one entry per change you actually made: severity, location
                    (file and the line or the card number), summary.
    failed        - one entry per change you could not make or rejected:
                    severity, location, reason.
    notes         - what you checked, what you left alone and why, and any
                    disagreement between a brief and a page that you did not
                    edit.
  Then STOP.`,
      { label: `status:${slug}`, phase: 'Status', schema: RESULT_SCHEMA, effort: 'max' }),
  ));

const repaired = results.filter(Boolean);

return {
  repaired: repaired.map((r) => ({
    slug: r.slug,
    applied: (r.applied || []).length,
    failed: (r.failed || []).length,
  })),
  totalApplied: repaired.reduce((n, r) => n + (r.applied || []).length, 0),
  totalFailed: repaired.reduce((n, r) => n + (r.failed || []).length, 0),
};
