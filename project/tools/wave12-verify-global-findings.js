export const meta = {
  name: 'physics-hard-questions-global-verification',
  description: 'Adversarially verify the overlap findings the global critic reported about the hard-questions set: one verifier per pair, told to refute',
  phases: [
    { title: 'Verify', detail: 'one adversarial verifier per overlap pair, three at a time' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const DOCS = `${ROOT}/project/docs`
const HQ = `${DOCS}/hard-questions`

/* The overlap findings the global critic reported in its second pass.  Each
   one names two questions in two different topic files and claims that they
   test the same physics.  A verifier reads BOTH questions and tries to
   refute the claim.  `args.only` may name a subset of the ids. */
const FINDINGS = [
  {
    id: 'G-overlap-heat-pumps-thermodynamics',
    slugA: 'heat-pumps',
    idA: 'HQ-1',
    slugB: 'thermodynamics',
    idB: 'HQ-3',
    finding:
      "Two topics ask substantially the same question with different numbers: heat-pumps/HQ-1 (examLink 'December 2024 Q13 - a real machine's COP measured against its Carnot bound as a percentage') and thermodynamics/HQ-3 (examLink 'Dec 2024 Q17 - a heat pump used as a refrigerator: $K_{ref} = K_{HP} - 1$, the COP duality used here') both ask for the COP of a real heat pump, the COP duality K_HP = K_ref + 1, the Carnot ceiling on that COP, and the lost-work (exergy) check, in the same four-part structure. Cross-topic Jaccard token similarity 0.373, the second-highest pair in the set.",
    fix:
      "Keep the fuller four-part version in one topic and retune the other. Because the thermodynamic framing (Carnot bound + lost work) belongs to thermodynamics/HQ-3, the heat-pumps/HQ-1 version should either drop the Carnot/lost-work parts and ask only the seasonal/multi-part COP bookkeeping that thermodynamics does not cover, or the two questions should be merged into a single thermodynamics/HQ-3 and replaced in heat-pumps by a genuinely different heat-pump question (e.g. defrosting/backup-heater heat balances, or a heat-pump-assisted district-heating network).",
  },
  {
    id: 'G-overlap-driven-oscillator',
    slugA: 'equations-of-motion',
    idA: 'HQ-3',
    slugB: 'harmonic-motion',
    idB: 'HQ-1',
    finding:
      "Near-duplicate: both ask the same two things about a driven damped spring-mass oscillator - the frequency at which the steady-state amplitude peaks (which is not the natural frequency) and the phase lag of the response at that driving frequency. equations-of-motion/HQ-3 reaches it by numerical simulation (its examLink explicitly says 'numerical simulation of a dynamical system rather than a closed-form solution'), harmonic-motion/HQ-1 by the analytic steady-state amplitude expression. The physics content tested is identical; only the route differs.",
    fix:
      "Keep one of the two and make the other a different question. Either move the numerical-simulation version out of equations-of-motion (it does not test any equations-of-motion-specific idea) or make harmonic-motion/HQ-1 ask something the simulator cannot, e.g. the transient build-up versus the steady state, the half-power bandwidth and Q factor, or the behaviour at exact resonance with small damping.",
  },
  {
    id: 'G-overlap-loaded-generator',
    slugA: 'electromagnetic-induction',
    idA: 'HQ-4',
    slugB: 'generators-motors',
    idB: 'HQ-2',
    finding:
      "Near-duplicate: both model a coil rotating in a uniform magnetic field with a resistive load and ask for the same quantities - the induced emf as a function of time, the peak/rms current in the load, the average (or rms) electrical power delivered, and the braking torque the electromagnetic interaction exerts on the rotating coil. The two topics therefore test each other rather than covering distinct physics; only the framing (laboratory generator versus rotating coil) differs.",
    fix:
      "Split the content so the induction topic owns the emf/faraday-law half and the generators-motors topic owns the machine half. For example electromagnetic-induction/HQ-4 could ask only about emf, self-induction and the shape of the induced emf (including the difference between motional emf and transformer emf, or the effect of a slotted core), while generators-motors/HQ-2 keeps the loaded-machine power and torque analysis.",
  },
  {
    id: 'G-overlap-rough-route',
    slugA: 'energy-conservation',
    idA: 'HQ-3',
    slugB: 'work-and-energy',
    idB: 'HQ-3',
    finding:
      "Near-duplicate, the highest cross-topic similarity pair in the set (Jaccard 0.382): both pose a multi-stage rough-slope route in which a block/sled goes up an incline, crosses a rough horizontal shelf, and either returns down a second slope or fails to return, with the task being to track the mechanical-to-thermal conversion over the whole route and find where the motion stops. The energy-conservation/HQ-3 examLink 'Eksamenstraening 2024 Q6 - thermal energy when mechanical energy is converted to heat (key C, 84.2 kJ)' and work-and-energy/HQ-3 examLink 'Training set 2025 Q6 - an energy balance with a dissipation channel, mgh = 1/2 mv^2 + E_thermal (the same bookkeeping, here over a multi-stage route)' both point at the same exam lineage.",
    fix:
      "Give the two questions different physical content. energy-conservation/HQ-3 could be re-cut around a genuinely conservation-law-specific idea (e.g. a system where the non-conservative work must be supplied by a spring, or a closed-cycle loop that returns to its start height so that the net energy change must be zero), while work-and-energy/HQ-3 keeps the rough-route dissipation bookkeeping.",
  },
  {
    id: 'G-overlap-tension-work',
    slugA: 'energy-conservation',
    idA: 'HQ-4',
    slugB: 'work-and-energy',
    idB: 'HQ-5',
    finding:
      "Near-duplicate: both ask for the work done by the tension in a two-body rope-over-pulley system, with the key point being that the tension does positive work on one body and negative work on the other. energy-conservation/HQ-4 (examLink 'Summer 2024 Q12 - a falling box spinning a massive pulley, where the constraint splits energy between translation and rotation (key C, omega proportional to square root of y)') and work-and-energy/HQ-5 (examLink 'May 2019 Q7 - the signed work done by one force on one body (here the tension's work has opposite signs on the two bodies)') test the same signed-work insight in the same pulley topology.",
    fix:
      "Change the energy-conservation/HQ-4 topology so it no longer reduces to a two-block rope system - e.g. make the two bodies move along different paths (one on a frictionless table, one hanging), or add a third element (a spring or a second pulley) so that the energy partition cannot be read off the work-and-energy version. Keep work-and-energy/HQ-5 as the canonical signed-tension-work question.",
  },
]

const VERDICT_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['findingId', 'refuted', 'reason', 'recommendedAction'],
  properties: {
    findingId: { type: 'string' },
    refuted: { type: 'boolean' },
    reason: { type: 'string' },
    recommendedAction: {
      type: 'string',
      enum: ['refute-no-action', 'rewrite-in-A', 'rewrite-in-B', 'rewrite-both', 'merge-into-B'],
    },
  },
}

const PARSE_ARGS = (raw) => {
  if (raw == null) return {}
  if (typeof raw === 'object') return raw
  if (typeof raw !== 'string') return {}
  const out = {}
  for (const part of raw.split(/[&,\s]+/)) {
    if (!part) continue
    const eq = part.indexOf('=')
    if (eq < 0) continue
    const key = part.slice(0, eq)
    let value = part.slice(eq + 1)
    if (value.startsWith('"') && value.endsWith('"')) value = value.slice(1, -1)
    out[key] = value
  }
  return out
}

const ARGS = PARSE_ARGS(args)
const WANT = new Set(String(ARGS.only || '').split(/[,\s]+/).filter(Boolean))
const SELECTED = WANT.size ? FINDINGS.filter(f => WANT.has(f.id)) : FINDINGS
const CHUNK = Math.max(1, parseInt(String(ARGS.chunk || '3'), 10) || 3)

const VERIFY_PROMPT = (f) => `You are an ADVERSARIAL VERIFIER.  A global critic reviewed the
hard-questions set for the DTU 10060 Physics (PG) ecosystem at ${ROOT} and
reported ONE overlap finding.  Your job is to REFUTE it.  Read the relevant
files yourself and check.

THE FINDING (id: ${f.id}):

${f.finding}

THE PROPOSED FIX:

${f.fix}

THE TWO QUESTIONS TO READ IN FULL:
  ${HQ}/${f.slugA}.json  - question id "${f.slugA}/${f.idA}"
  ${HQ}/${f.slugB}.json  - question id "${f.slugB}/${f.idB}"

THE CONTRACT every question must meet:
  ${DOCS}/HARD-QUESTIONS-BRIEF.md
THE PHYSICS RULES:
  ${DOCS}/CONVENTIONS.md

Work out whether the finding is REAL.  Refute it (refuted=true) if:
  * the two questions do NOT actually test the same physics - e.g. they ask for
    different physical quantities, or they need different equations, or they
    differ in difficulty or in the exam item they are built on;
  * the two questions are deliberately parallel views of one idea and the brief
    does not forbid it (the brief is the contract; read it before deciding);
  * the proposed fix would make one of the questions easier, or would break
    its link to an exam item that really does test it;
  * the critic's description of either question is inaccurate.
Verify it (refuted=false) if the two questions genuinely test the same physics
to the point that practising one prepares the student for the other.

Then choose the recommendedAction:
  'refute-no-action'   - the finding is refuted; change nothing.
  'rewrite-in-A'       - the finding is real; rewrite ${f.slugA}/${f.idA} so it
                          stops duplicating ${f.slugB}/${f.idB}.
  'rewrite-in-B'       - the finding is real; rewrite ${f.slugB}/${f.idB} so it
                          stops duplicating ${f.slugA}/${f.idA}.
  'rewrite-both'       - the finding is real and both questions should change.
  'merge-into-B'       - the finding is real and ${f.slugA}/${f.idA} should be
                          merged into ${f.slugB}/${f.idB} and dropped.

If the finding is real, say in \`reason\` exactly WHAT a student would learn
from one question but not from the other, and what the rewritten question must
therefore ask instead.  If it is refuted, quote the evidence you actually
looked at.

Never open a PDF.  Do not modify any file.

Return the structured payload: findingId, refuted, reason, recommendedAction.`

phase('Verify')

const verdicts = []
for (let i = 0; i < SELECTED.length; i += CHUNK) {
  const batch = SELECTED.slice(i, i + CHUNK)
  log(`verifying ${batch.map(f => f.id).join(', ')}`)
  const got = await parallel(batch.map((f) => () => agent(VERIFY_PROMPT(f), {
    label: `verify:${f.id}`,
    phase: 'Verify',
    schema: VERDICT_SCHEMA,
  })))
  for (const v of got) if (v) verdicts.push(v)
}

return {
  checked: SELECTED.length,
  verdicts,
  refuted: verdicts.filter(v => v.refuted).length,
  confirmed: verdicts.filter(v => !v.refuted).length,
}
