#!/usr/bin/env node
/* Render every maths span handed to it with the VENDORED KaTeX and report
 * the ones that fail.
 *
 *   node project/tools/katex_render.js <spans.json>
 *
 * `spans.json` is a JSON array of
 *      { "where": "<file>:<field>", "source": "<the maths source>" }
 * and the output on stdout is a JSON array of the failures:
 *      { "where": "...", "source": "...", "error": "..." }
 *
 * The KaTeX build used here is the one that ships with the site
 * (project/web/assets/vendor/katex/katex.min.js), so a span that renders
 * here renders in the browser.  A span that fails here is a span the
 * student would read as LaTeX source.
 */
'use strict'

const fs = require('fs')
const path = require('path')

const ROOT = path.resolve(__dirname, '..', '..')
const KATEX = path.join(ROOT, 'project', 'web', 'assets', 'vendor', 'katex', 'katex.min.js')

function main() {
  const file = process.argv[2]
  if (!file) {
    console.error('usage: katex_render.js <spans.json>')
    process.exit(2)
  }
  if (!fs.existsSync(KATEX)) {
    console.error('vendored KaTeX not found at ' + KATEX)
    process.exit(2)
  }
  const katex = require(KATEX)
  const spans = JSON.parse(fs.readFileSync(file, 'utf8'))
  const failures = []
  for (const span of spans) {
    let source = span.source
    let displayMode = false
    // Strip the delimiters: the checker hands over the maths itself.
    if (source.startsWith('$$') && source.endsWith('$$')) {
      source = source.slice(2, -2)
      displayMode = true
    } else if (source.startsWith('\\[') && source.endsWith('\\]')) {
      source = source.slice(2, -2)
      displayMode = true
    } else if (source.startsWith('\\(') && source.endsWith('\\)')) source = source.slice(2, -2)
    else if (source.startsWith('$') && source.endsWith('$')) source = source.slice(1, -1)
    try {
      katex.renderToString(source, { displayMode: displayMode })
    } catch (err) {
      failures.push({
        where: span.where,
        source: span.source,
        error: String((err && err.message) ? err.message : err).split('\n')[0],
      })
    }
  }
  process.stdout.write(JSON.stringify(failures, null, 1))
}

main()
