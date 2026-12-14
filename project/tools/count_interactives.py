"""Count the REAL number of calculators and simulations on every topic page.

WHY
---
A topic page does not have to call ``Phys.calculator(...)`` once per
calculator.  Several pages build their five calculators from an ARRAY of
specs:

    const calc = Phys.calculator(spec);        // once, inside a forEach

A static search for the string ``Phys.calculator(`` then counts ONE where the
page really has FIVE, and the homepage's "Calculators: 66" tile and the
manifest's per-topic table both under-report.

The only honest count is the RUNTIME count: project/tools/calc_harness.js
loads the page in a sandbox, captures every ``Phys.calculator(spec)`` call as
it happens and evaluates it.  This tool runs that harness in its JSON mode for
every topic page and stores the result.

The output is written to project/docs/interactive-counts.json and is read by
project/tools/build_index.py and project/tools/build_manifest.py, so the
numbers on the homepage and in the manifest are the ones the browser actually
produces.

Run with:
    .venv/bin/python -I project/tools/count_interactives.py
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOPICS = ROOT / "project" / "web" / "topics"
HARNESS = ROOT / "project" / "tools" / "calc_harness.js"
OUT = ROOT / "project" / "docs" / "interactive-counts.json"


def count_page(slug: str) -> dict:
    page = TOPICS / slug / "index.html"
    if not page.exists():
        return {"slug": slug, "calculators": 0, "simulations": 0,
                "calculatorIds": [], "error": "page not built"}
    try:
        p = subprocess.run(["node", str(HARNESS), str(page), "--json"],
                           cwd=ROOT, capture_output=True, text=True, timeout=180)
        data = json.loads(p.stdout)
    except Exception as exc:
        return {"slug": slug, "calculators": 0, "simulations": 0,
                "calculatorIds": [], "error": str(exc)[:200]}

    calcs = data.get("calculators", [])
    raw = page.read_text(encoding="utf-8", errors="replace")
    # Simulations are static <div class="sim"> blocks, each with its own
    # canvas, so they can be counted from the source.
    sims = raw.count('class="sim"') + raw.count("class='sim'")
    return {
        "slug": slug,
        "calculators": len(calcs),
        "calculatorIds": [c.get("id") for c in calcs],
        "failedCalculators": [c.get("id") for c in calcs
                              if c.get("status") not in ("ok", None)],
        "simulations": sims,
        "pageErrors": data.get("pageErrors", []),
    }


def main() -> int:
    if not TOPICS.is_dir():
        print("no topics directory")
        return 1
    slugs = sorted(p.name for p in TOPICS.iterdir() if p.is_dir())
    rows = []
    for slug in slugs:
        r = count_page(slug)
        rows.append(r)
        print(f"  {slug:30s} calculators={r['calculators']:2d} "
              f"simulations={r['simulations']:2d}"
              + (f"  ERROR: {r['error']}" if r.get("error") else ""))

    total_c = sum(r["calculators"] for r in rows)
    total_s = sum(r["simulations"] for r in rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"perTopic": {r["slug"]: r for r in rows},
                               "totals": {"calculators": total_c,
                                          "simulations": total_s}},
                              indent=2), encoding="utf-8")
    print(f"\ntotals: {total_c} calculators, {total_s} simulations")
    print("report -> " + str(OUT.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
