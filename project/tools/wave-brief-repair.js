export const meta = {
  name: 'physics-brief-repair',
  description: 'Repair the structural defects in the topic briefs: duplicate section headings and empty placeholder sections',
  phases: [{ title: 'Repair', detail: 'one agent per structurally defective brief' }],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const DOCS = `${ROOT}/project/docs`

const SLUGS = [
  'kinematics-1d', 'kinematics-2d', 'uncertainties', 'forces', 'equations-of-motion',
  'work-and-energy', 'potential-energy', 'energy-conservation', 'collisions', 'rotation',
  'harmonic-motion', 'gravitation', 'thermodynamics', 'heat-pumps',
  'sustainability-flywheels', 'electric-charges-fields', 'electric-potential-currents',
  'magnetic-fields-forces', 'sources-magnetic-field', 'electromagnetic-induction',
  'generators-motors',
]

const SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'file', 'defects', 'sectionsBefore', 'sectionsAfter', 'bytes', 'notes'],
  properties: {
    slug: { type: 'string' },
    file: { type: 'string' },
    defects: { type: 'array', items: { type: 'string' } },
    sectionsBefore: { type: 'number' },
    sectionsAfter: { type: 'number' },
    bytes: { type: 'number' },
    notes: { type: 'string' },
  },
}

phase('Repair')

// args.only: optional list of slugs to restrict this run to.
// The harness delivers args in several different shapes depending on how the
// call was serialised:
//   ["a","b"]                       - a real array
//   "a,b"                           - a comma-separated string
//   {item:"a"} / {a:"b"}            - an array flattened into an object
//   '{"only":["a","b"]}'            - the whole args object as a JSON string
// Collect every string leaf so all of them resolve to the same list.
function collectStrings(v, out) {
  if (v == null) return out
  if (Array.isArray(v)) { v.forEach(x => collectStrings(x, out)); return out }
  if (typeof v === 'object') {
    Object.keys(v).forEach(k => {
      // "item" is a wrapper key the harness adds, not a slug.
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
    try { const p = JSON.parse(s); if (p && typeof p === 'object') return p; } catch (e) {}
  }
  if (s.startsWith('{')) {
    try { const p = JSON.parse(s); if (p && typeof p === 'object') return p; } catch (e) {}
  }
  return {}
}
const ARGS = parseArgObject(args)
const WANT = new Set(parseList(ARGS.only))
const SKIP = new Set(parseList(ARGS.skip))
const TARGETS = SLUGS.filter(s => (!WANT.size || WANT.has(s)) && !SKIP.has(s))
log(`brief-repair targets=${TARGETS.length}: ${TARGETS.join(', ')}`)

// One agent per brief. The agent decides which topics are defective by reading
// the file; the deterministic structure check is run afterwards by the caller.
const results = await parallel(TARGETS.map((slug) => () => agent(
`You are the STRUCTURE REPAIRER for the DTU 10060 Physics (PG) learning ecosystem at ${ROOT}.

FILE YOU OWN (edit it, and ONLY it):
  ${DOCS}/topics/${slug}.md

THE BRIEF'S CONTRACT: it must contain EXACTLY these twelve top-level sections, in this
order, each with real content underneath it:
  ## 1. Topic identity and scope
  ## 2. Concepts
  ## 3. Equation catalogue
  ## 4. Derivations
  ## 5. Problem categories
  ## 6. Common misconceptions and traps
  ## 7. Calculator specifications
  ## 8. Simulation specifications
  ## 9. Exercise index
  ## 10. Notebook plan
  ## 11. Examination relevance
  ## 12. Uncertainties and open questions
plus a header table above section 1.

A KNOWN DEFECT you must look for: some authors first wrote all twelve headings as an
empty skeleton and then appended the real section bodies. The result is a file where
a heading appears twice (once empty, once with content) and/or where a body sits
orphaned below the skeleton with no heading above it. Read the file and find out what
is actually there - do not assume.

REPAIR PROCEDURE:
1. Read the whole file. Map every top-level "## N." heading to its body, and note
   where each body really belongs.
2. Produce a file in which each of the twelve sections appears EXACTLY ONCE, in
   numerical order, with its real content directly underneath it. Use the Edit tool
   for surgical moves: replace the empty skeleton heading plus its stray content with
   the heading followed by the content. Keep every word of real content - you are
   REARRANGING, not rewriting, and not summarising. Do not delete physics.
3. If a section heading is missing entirely but its body exists somewhere in the file,
   insert the heading immediately above that body.
4. If a section is genuinely MISSING or EMPTY - no body anywhere - you MUST write it,
   not stub it. Go to the raw sources for this topic and write the section properly:
     - ${ROOT}/project/extracted/text/*.txt        (pdftotext output of the slides,
       lecture notes, exercise sheets and solutions - NEVER open a PDF)
     - ${ROOT}/project/extracted/notebooks/*.txt    (the course notebooks)
     - ${ROOT}/project/docs/topic-sources.json     (which files belong to this topic)
   Use narrow greps, e.g.
     cd ${ROOT} && ls project/extracted/text | grep -i "<keyword>" | head -20
     cd ${ROOT} && grep -n "<pattern>" project/extracted/text/<file>.txt | head -30
   Write the section with the same depth and structure as the sections that are
   already good - real equations, real derivations, real specifications with field
   tables and worked test cases, real exercise ids with the official answers taken
   from the official solution sheets. The section must be at least 400 characters of
   substance, and it must contain no placeholders.
   Use ${ROOT}/project/docs/topics/kinematics-1d.md as the depth reference - it is a
   complete brief for a comparable topic. NEVER reproduce a whole copyrighted
   exercise sheet or exam paper; write original prose, quote only the official
   answers, and cite the source file.
5. Never leave two sections with the same number. Never leave a body with no heading
   above it. Do not remove "### N.M" sub-headings - they belong to their section.
6. Do NOT change any formula, number, unit, sign convention or official answer that
   is already in the file. You are fixing structure and filling genuine gaps. If you
   find a physics error, REPORT it in your notes, do not silently change it.
7. The file must end with a complete section 12. It must never contain a
   "<!--CONTINUE-->" marker, a TODO, a FIXME, or a "PHYSICS_EOF" heredoc delimiter.

VERIFY BEFORE REPORTING:
  cd ${ROOT} && .venv/bin/python -I project/tools/check_briefs.py
  -> your topic's row must read "ok" (no missing sections, no thin sections).
  The checker is a hard gate: it requires all twelve sections, each with at least
  400 characters of body, numbered 1..12 with no duplicates.

Call the StructuredOutput tool with a report describing what you moved and what you
filled in. Then STOP.`,
  { label: `brief-repair:${slug}`, phase: 'Repair', schema: SCHEMA, effort: 'high' }
)))

const ok = results.filter(Boolean)
log(`briefs checked: ${ok.length}/${TARGETS.length}`)

return {
  checked: ok.length,
  total: TARGETS.length,
  repaired: ok.filter(r => r.defects.length).map(r => ({ slug: r.slug, defects: r.defects })),
  clean: ok.filter(r => !r.defects.length).map(r => r.slug),
  notes: ok.map(r => ({ slug: r.slug, notes: r.notes })).filter(x => x.notes),
}
