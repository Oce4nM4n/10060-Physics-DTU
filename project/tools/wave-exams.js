export const meta = {
  name: 'physics-exam-analysis',
  description: 'Analyse every DTU 10060 exam paper, training set and quiz, then synthesise a cross-paper examination analysis',
  phases: [
    { title: 'Papers', detail: 'one agent per paper: question-by-question topic, difficulty and trap' },
    { title: 'Synthesis', detail: 'one agent writes project/docs/exams/exam-analysis.md from all paper analyses' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const TXT = `${ROOT}/project/extracted/text`
const OUT = `${ROOT}/project/docs/exams/papers`

const DECODE = `DECODING RULE (critical - get this right):
  The papers were extracted with \`pdftotext -layout\`, which mangles fractions, radicals,
  subscripts and superscripts. The rule recovered and VALIDATED against the official answer
  keys is: a stacked fraction puts its NUMERATOR on the line ABOVE the option text and its
  DENOMINATOR on the line BELOW it (or the denominator sits inline after the "=" sign).
  Applying this rule to a known question must reproduce the official answer letter exactly -
  if it does not, your decoding is wrong: try the alternative reading and pick the one that
  reproduces the official answer.
  Other known mangles: "sqrt" may appear as a bare radical sign with the radicand on the next
  line; "m/s2" means m/s^2; "kg m2" means kg*m^2; "ohm" may print as "W" or "0hm";
  a lone ")" often means a superscript minus; "S" in an options list may be "5".
  ALWAYS cross-check against the official answer key. If a question's options cannot be
  decoded unambiguously even after that, SAY SO in the "issues" list and record the question
  text as best you can - never guess an answer.`

const PAPERS = [
  {
    key: '201705',
    title: 'Physics 1 (10018) — May 2017 exam, English (+ Danish)',
    files: [
      'Exams_201705_English_Exam_pdf.txt',
      'Exams_201705_English_Answers_extra_pdf.txt',
      '10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_201705_Dansk_Eksamen_pdf.txt',
      '10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_201705_Dansk_L_sningsforslag_pdf.txt',
    ],
  },
  {
    key: '201708',
    title: 'Physics 1 (10018) — August 2017 exam, English (+ Danish)',
    files: [
      'Exams_201708_English_Exam_pdf.txt',
      'Exams_201708_English_Answers_extra_pdf.txt',
      '10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_201708_Dansk_Eksamen_pdf.txt',
      '10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_201708_Dansk_L_sningsforslag_pdf.txt',
    ],
  },
  {
    key: '201905',
    title: 'Physics 1 (10018) — May 2019 exam, English',
    files: ['Exams_201905_English_Exam_pdf.txt', 'Exams_201905_English_Answers_pdf.txt'],
  },
  {
    key: '202005',
    title: 'Physics 1 (10018) — May 2020 exam, English',
    files: ['Exams_202005_English_Exam_pdf.txt'],
  },
  {
    key: 'summer2024',
    title: '10060 Physics (PG) — Summer 2024 exam',
    files: [
      'Exams_Exam_Physics_PF_Summer_2024_pdf.txt',
      'Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt',
    ],
  },
  {
    key: 'summer2025',
    title: '10060 Physics (PG) — 2 June 2025 exam (two extractions of the same paper + answer key)',
    files: [
      'Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt',
      '10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202506_Exam_Copy_pdf.txt',
      'Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt',
      '10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202506_Answers_pdf.txt',
    ],
    note: 'Two extractions of the SAME 2 June 2025 paper exist (16-page and 26-page). Read BOTH and merge into one question list; if the 26-page version has more questions, say so explicitly. Note that the answer key says "Question 2: A ... Question 15: H" and that question 13 has a multi-answer key ("B,C,F,I").',
  },
  {
    key: 'dec2024',
    title: '10060 Physics (PG) — December 2024 exam',
    files: [
      '10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202412_Exam_pdf.txt',
      '10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202412_Answers_pdf.txt',
    ],
  },
  {
    key: 'dec2025',
    title: '10060 Physics (PG) — 22 December 2025 exam (most recent paper in the workspace)',
    files: ['10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_10060_Fysik_PG_Physics_PF_20251222_pdf.txt'],
  },
  {
    key: 'examstraening2025',
    title: 'Eksamenstræning Fysik PG 10060 2025 (exam-training set) + official solutions',
    files: [
      'examTraining_Eksamenstr_ning_Fysik_PG_10060_2025_Copy_pdf.txt',
      'examTraining_Eksamenstr_ning_Fysik_PG_10060_2025_l_sninger_pdf.txt',
    ],
  },
  {
    key: 'examtraining2025',
    title: 'Exam training Physics PF 10060 2025 + 10062 2025 solutions',
    files: [
      'examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt',
      'examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt',
    ],
    note: 'The solution file is labelled for course 10062 but is the only solution key available for this training set. Say clearly in the notes that the solution key comes from a different course code.',
  },
  {
    key: 'examstraening2024',
    title: 'Eksamenstræning 10060 2024 (autumn) + official solution',
    files: [
      'fallContent_eksamentr_ning_10060_2024_pdf.txt',
      'fallContent_eksamenstr_ning_10060_2024_l_sning_pdf.txt',
    ],
  },
  {
    key: 'combined',
    title: 'Combined exams and solutions (course handout)',
    files: ['Exercises_and_Solutions_Combined_exams_and_solutions_pdf.txt'],
  },
  {
    key: 'examprep',
    title: 'Lecture 13 — exam preparation (011226)',
    files: ['Slides_Lecture_13_exam_prep_011226_pdf.txt'],
    note: 'This is a LECTURE, not a paper. Extract what it says about exam format, permitted aids, question style and the topics the lecturer flags as examinable. Do not invent question counts for it.',
  },
  {
    key: 'quizzes-glossary',
    title: 'Course quiz index + physics glossary (ordliste)',
    files: [
      'Exams_all_quizzes_pdf.txt',
      'examTraining_ordliste_fysik_pdf.txt',
      'examTraining_Table_of_Contents_html.txt',
    ],
    note: 'The quiz index lists the course quizzes in order (Kinematics 1d, Kinematics 2d, Uncertainties, Newton\'s laws, Application of Newton\'s laws, Energy and work, Momentum and collisions, Rotation of rigid bodies, Equations of motion). Map each quiz to the course topic slug it belongs to. The glossary is a Danish-English term list - record the terms that a student must be able to define, and give the English term for each.',
  },
]

const PAPER_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['key', 'title', 'date', 'questionCount', 'physicsQuestions', 'hasAnswerKey',
             'answerKeyCoverage', 'topicsCovered', 'topicCounts', 'questionTable', 'issues', 'notes'],
  properties: {
    key: { type: 'string' },
    title: { type: 'string' },
    date: { type: 'string' },
    questionCount: { type: 'number' },
    physicsQuestions: { type: 'number' },
    hasAnswerKey: { type: 'boolean' },
    answerKeyCoverage: { type: 'string' },
    topicsCovered: { type: 'array', items: { type: 'string' } },
    topicCounts: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['topic', 'count'],
        properties: { topic: { type: 'string' }, count: { type: 'number' } },
      },
    },
    questionTable: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['q', 'topic', 'concept', 'difficulty', 'answer', 'trap'],
        properties: {
          q: { type: 'string' },
          topic: { type: 'string' },
          concept: { type: 'string' },
          difficulty: { type: 'string' },
          answer: { type: 'string' },
          trap: { type: 'string' },
        },
      },
    },
    issues: { type: 'array', items: { type: 'string' } },
    notes: { type: 'string' },
  },
}

phase('Papers')

const paperResults = await parallel(PAPERS.map(p => () => agent(
`You are an exam analyst for DTU 10060 Physics (PG) / 10018 Physics 1 at ${ROOT}.

YOUR TASK: analyse this exam source in full, question by question:
  ${p.title}

FILE YOU OWN (create it, and ONLY it):
  ${OUT}/${p.key}.md

READ THESE EXTRACTED TEXT FILES (read ONLY these - never open a PDF):
${p.files.map(f => `  ${TXT}/${f}`).join('\n')}

${DECODE}
${p.note ? '\nSPECIAL NOTE FOR THIS SOURCE: ' + p.note + '\n' : ''}
ALSO READ (for context, quick scan):
  ${ROOT}/project/docs/CURRICULUM.md   - section 2 lists the 21 course topics with their slugs.
  Use those EXACT slugs when naming the topic of a question:
  kinematics-1d, kinematics-2d, uncertainties, forces, equations-of-motion, work-and-energy,
  potential-energy, energy-conservation, collisions, rotation, harmonic-motion, gravitation,
  thermodynamics, heat-pumps, sustainability-flywheels, electric-charges-fields,
  electric-potential-currents, magnetic-fields-forces, sources-magnetic-field,
  electromagnetic-induction, generators-motors
  If a question does not fit any of them, use "other" and say so in the notes.

THE FRAGMENT FILE MUST CONTAIN:
# ${p.title}

## 1. Source and provenance
The original file paths, the language(s), the stated exam date, the number of pages the paper
claims, the exam duration if stated, and whether an answer key exists.

## 2. Format
Time allowed, number of questions, whether multiple choice, how many options per question,
whether any question has multiple correct answers, any stated aids/formulas, and how the
marking works if stated.

## 3. Question-by-question table
| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
One row per question. Difficulty: EASY / MEDIUM / HARD. Correct answer: the official letter
if a key exists, otherwise "no key - derived" or "no key". The trap: the specific wrong
reasoning the options are designed to catch, in one line.

## 4. Worked reasoning for the questions you could not decode
For every question whose options you could not decode unambiguously, write out what the
question asks, the raw extracted option text, and the reading you settled on with your
justification.

## 5. Topic distribution
A table: topic slug | number of questions | which questions. Then the topic-count summary.
Only count what you actually read.

## 6. Recurring traps and question types
The patterns: which concept is repeatedly tested, which distractor type is common
(dimensional-analysis distractors, sign errors, unit conversions, factor-of-2,
plug-and-chug without checking, limit-case errors).

## 7. Issues and limitations
Anything that could not be inspected, any question with no answer key, any decoding you are
unsure about, any figure whose meaning you had to infer. Document it - never silently skip.

## 8. Notes for the ecosystem
What this paper implies for the learning websites: which topic websites need an extra
calculator, which simulation would demonstrate a recurring question, which concepts are
under-taught.

Rules:
- Count only what you actually read. NEVER invent a question count, a topic frequency or an
  exam statistic.
- Write ORIGINAL prose. Do NOT paste the copyrighted paper or solution document verbatim -
  paraphrase each question as a one-line "what is being asked", not as a full transcript.
- Numbers must match the official answer key exactly.
- Do NOT edit any other file.

When done, call the StructuredOutput tool with a report describing what you wrote.

Then STOP.`,
  { label: `exam:${p.key}`, phase: 'Papers', schema: PAPER_SCHEMA, effort: 'max' }
)))

const done = paperResults.filter(Boolean)
log(`papers analysed: ${done.length}/${PAPERS.length}`)

phase('Synthesis')

const digest = done.map(r => {
  const counts = (r.topicCounts || []).map(t => `${t.topic}:${t.count}`).join(', ')
  return `- ${r.key} | ${r.title} | date ${r.date} | ${r.physicsQuestions}/${r.questionCount} physics questions | key: ${r.answerKeyCoverage} | topics: ${counts}`
}).join('\n')

const SYNTH_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['file', 'bytes', 'sections', 'papersCovered', 'questionTotal', 'topicCoverage',
             'topTraps', 'gaps', 'issues'],
  properties: {
    file: { type: 'string' },
    bytes: { type: 'number' },
    sections: { type: 'array', items: { type: 'string' } },
    papersCovered: { type: 'array', items: { type: 'string' } },
    questionTotal: { type: 'number' },
    topicCoverage: { type: 'array', items: { type: 'string' } },
    topTraps: { type: 'array', items: { type: 'string' } },
    gaps: { type: 'array', items: { type: 'string' } },
    issues: { type: 'array', items: { type: 'string' } },
  },
}

const synthesis = await agent(
`You are the lead exam analyst for the DTU 10060 Physics (PG) learning ecosystem at ${ROOT}.

YOUR TASK: synthesise every per-paper analysis into ONE examination reference document.

FILE YOU OWN (create it, and ONLY it):
  ${ROOT}/project/docs/exams/exam-analysis.md

READ FIRST:
  1. ${ROOT}/project/docs/exams/exams-2024-2025.md  - an existing careful analysis of the
     Summer 2024 and Summer 2025 papers. It establishes the fraction-decoding rule and a
     house style. Reuse the style, keep its content, and make sure the numbers in your
     synthesis agree with it (if they disagree, resolve it and note the resolution).
  2. ${ROOT}/project/docs/CURRICULUM.md  - the 21 topics, their slugs, priorities and blocks.
  3. ALL the per-paper fragments in ${OUT}/  (one .md per source, ${done.length} of them).
     These contain the question-by-question tables you must draw on.
  4. ${ROOT}/project/docs/CONVENTIONS.md - the shared contract (obey the physics-accuracy and
     no-invented-statistics rules).

PER-PAPER DIGEST (from the agents' structured reports):
${digest}

THE DOCUMENT MUST HAVE THESE SECTIONS:

# Examination Analysis — DTU 10060 Physics (PG)

## 1. Scope and method
Which sources were analysed, how the questions were read and decoded, the decoding rule,
what could not be inspected, and the explicit statement that every count below is derived
from text actually read (no statistics were invented).

## 2. Exam format
What the papers and the exam-prep lecture say about: duration, question count, multiple-choice
structure, option counts, multiple-correct questions, permitted aids, and whether the exam
covers BOTH semesters. Quote the course overview where it states the format. If sources
disagree, say so.

## 3. Master paper inventory
| Source | Date | Language | Questions | Physics questions | Answer key | Coverage |
One row per analysed source, including the training sets, the combined handout and the quiz
index. Mark clearly which are past papers and which are training material.

## 4. Topic coverage across all papers
| Topic slug | Title | Priority | Papers appearing in | Total questions | Representative questions |
Counts must be sums of the per-paper tables - show the arithmetic. Use "not found in the
examined papers" for topics with no count, never 0-as-a-statistic without the note.

## 5. Recurring question types
For each recurring type: how it is phrased, the physics it tests, the standard trap, and
which papers show it. This is the section students revise from.

## 6. The traps that cost marks
A numbered list, each with: the wrong belief, why it is wrong, the correct reasoning, and
the specific exam question where it is caught (paper + question number).

## 7. Answers and solution keys - where to find them
Which papers have an official key, which do not, and what a student should do when no key
exists (derive it, then verify by dimensional analysis and a limiting case).

## 8. Cross-reference to the topic websites
For each of the 21 topics: which exam questions it should be revised against, and a
recommendation (revise-first / standard / light) justified by the actual counts.

## 9. The course quizzes
The nine quizzes in order, what each covers, which topic website and notebook each belongs
with, and how the quiz list maps onto the curriculum blocks.

## 10. Glossary and exam vocabulary
The terms from ordliste_fysik that a student must be able to define, with English terms and
the topic each belongs to.

## 11. Gaps, limitations and open questions
Everything that could not be inspected or could not be decoded, every place where a paper
lacks a key, and any disagreement between sources. Be specific and honest.

LENGTH: 400-900 lines of dense, specific, correct content. Every count traceable to the
per-paper fragments. Write ORIGINAL prose - never reproduce a copyrighted paper or solution
document verbatim; summarise questions in your own words and cite the paper by name and
question number. NEVER invent an exam statistic.

When done, call the StructuredOutput tool with a report describing what you wrote.

Then STOP.`,
  { label: 'exam:synthesis', phase: 'Synthesis', schema: SYNTH_SCHEMA, effort: 'max' })

return {
  papers: done.length,
  papersFailed: PAPERS.map(p => p.key).filter(k => !done.find(r => r.key === k)),
  synthesis,
}
