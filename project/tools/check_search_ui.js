/* ==========================================================================
   DTU 10060 Physics — search UI verifier.

   Checks the generated search index (project/web/search-index.json) and the
   search UI files (project/web/search.html, project/web/assets/js/search.js,
   project/web/assets/css/physics.css, project/web/assets/js/physics.js).

   Usage:
     node project/tools/check_search_ui.js
     node project/tools/check_search_ui.js --json

   Exit code 0 when everything checks out, 1 otherwise.
   ========================================================================== */
"use strict";

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..", "..");
const WEB = path.join(ROOT, "project", "web");
const INDEX_PATH = path.join(WEB, "search-index.json");

// Expected record counts, as produced by project/tools/build_search_index.py.
const EXPECTED_COUNTS = {
  topic: 22, section: 825, formula: 665, simulation: 63, calculator: 123,
  exercise: 525, hard_question: 95, tool: 81, notebook: 96, exam: 16,
  exam_mode: 30, graph_node: 30, cheatsheet: 27, quick_recap: 21, glossary: 1
};

const problems = [];
let checks = 0;

function check(cond, msg) {
  checks++;
  if (!cond) problems.push(msg);
}

// Id attribute values present in an HTML file (regex-based, no parser).
function idsInFile(rel) {
  const p = path.join(WEB, rel);
  let text = "";
  try {
    text = fs.readFileSync(p, "utf8");
  } catch (e) {
    return null; // signals missing file
  }
  const ids = new Set();
  const re = /id\s*=\s*["']([^"']+)["']/g;
  let m;
  while ((m = re.exec(text)) !== null) ids.add(m[1]);
  return ids;
}

function main() {
  // --- 1. The UI files exist -------------------------------------------
  const uiFiles = [
    "search.html",
    "assets/js/search.js",
    "assets/js/physics.js",
    "assets/css/physics.css"
  ];
  uiFiles.forEach((f) => {
    check(fs.existsSync(path.join(WEB, f)), "missing UI file: " + f);
  });

  // --- 2. JavaScript syntax -------------------------------------------
  ["assets/js/search.js", "assets/js/physics.js"].forEach((f) => {
    try {
      require("child_process").execSync("node --check " + path.join(WEB, f),
        { stdio: "pipe" });
    } catch (e) {
      check(false, "JS syntax error in " + f + ": " + e.message);
    }
  });

  // --- 3. Load the index ----------------------------------------------
  let index;
  try {
    index = JSON.parse(fs.readFileSync(INDEX_PATH, "utf8"));
  } catch (e) {
    check(false, "cannot parse search-index.json: " + e.message);
    printReport();
    process.exit(1);
  }

  const items = index.items || [];
  check(Array.isArray(items), "search-index.json has no items array");

  // --- 4. Counts by type ----------------------------------------------
  const counts = {};
  items.forEach((it) => {
    counts[it.type] = (counts[it.type] || 0) + 1;
  });
  Object.keys(EXPECTED_COUNTS).forEach((t) => {
    check((counts[t] || 0) === EXPECTED_COUNTS[t],
      `count mismatch for ${t}: expected ${EXPECTED_COUNTS[t]}, got ${counts[t] || 0}`);
  });
  // No surprise types.
  Object.keys(counts).forEach((t) => {
    if (!(t in EXPECTED_COUNTS)) problems.push("unexpected record type: " + t);
  });

  // --- 5. Unique ids --------------------------------------------------
  const ids = items.map((it) => it.id);
  const dups = [...new Set(ids.filter((id, i) => ids.indexOf(id) !== i))];
  check(dups.length === 0, "duplicate record ids: " + dups.slice(0, 10).join(", "));

  // --- 6. Per-record checks -------------------------------------------
  const idCache = {};
  let anchorChecked = 0;
  let anchorDropped = 0;

  items.forEach((it) => {
    check(it.id && String(it.id).trim(), "record with empty id: " + JSON.stringify(it));
    check(it.title && String(it.title).trim(), "empty title: " + it.id);
    check(typeof it.url === "string" && it.url.trim(), "empty url: " + it.id);
    check(typeof it.body === "string", "body not a string: " + it.id);
    check(typeof it.tags === "object" && Array.isArray(it.tags), "tags not an array: " + it.id);

    // Body must not contain real HTML elements. LaTeX math (which legitimately
    // uses < and >, e.g. $Q_C < W$) is allowed; only actual tags are flagged.
    const body = it.body || "";
    check(!/<[a-zA-Z][^>]*>/.test(body) && !/<\/[a-zA-Z]+\s*>/.test(body),
      "body contains HTML markup: " + it.id);

    const rel = it.url;
    if (!fs.existsSync(path.join(WEB, rel))) {
      problems.push("missing url " + rel + " (" + it.id + ")");
    } else {
      if (!idCache[rel]) idCache[rel] = idsInFile(rel);
      const anchor = it.anchor;
      if (anchor) {
        anchorChecked++;
        if (!idCache[rel] || !idCache[rel].has(anchor)) {
          anchorDropped++;
          problems.push("missing anchor " + rel + "#" + anchor + " (" + it.id + ")");
        }
      }
    }
  });

  check(anchorDropped === 0, `${anchorDropped}/${anchorChecked} anchors failed to resolve`);

  printReport();
  process.exit(problems.length ? 1 : 0);
}

function printReport() {
  console.log("== search UI verification ==");
  console.log(`checks run: ${checks}`);
  if (problems.length) {
    console.log(`PROBLEMS (${problems.length}):`);
    problems.forEach((p) => console.log("  - " + p));
  } else {
    console.log("all checks pass");
  }
}

main();
