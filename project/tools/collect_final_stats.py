"""Collect the final delivery statistics for the DTU 10060 Physics ecosystem.

Everything printed here is read from the files on disk - nothing is typed in by
hand, so the final summary cannot drift from the build.

Run with:
    .venv/bin/python -I project/tools/collect_final_stats.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
NBDIR = ROOT / "project" / "notebooks"
DOCS = ROOT / "project" / "docs"

SECTIONS = ["overview", "theory", "formulas", "problems", "calculators",
            "simulations", "exercises"]


def main() -> None:
    rows = []
    for d in sorted((WEB / "topics").iterdir()):
        p = d / "index.html"
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8")
        present = [k for k in SECTIONS if f'id="{k}"' in s]
        rows.append({
            "slug": d.name,
            "bytes": p.stat().st_size,
            "sections": f"{len(present)}/7",
            "missingSections": [k for k in SECTIONS if k not in present],
            "fEq": len(re.findall(r'class="f-eq"', s)),
            "canvases": len(re.findall(r"<canvas", s)),
            "tables": len(re.findall(r"<table", s)),
            "equations": len(re.findall(r"\$\$", s)) // 2,
        })

    counts = json.loads((DOCS / "interactive-counts.json").read_text(encoding="utf-8"))
    ex = json.loads((DOCS / "exercise-data.json").read_text(encoding="utf-8"))
    cov = json.loads((DOCS / "exam-coverage.json").read_text(encoding="utf-8"))

    nbs = sorted(p for p in NBDIR.rglob("*.ipynb")
                 if "Course Originals" not in p.parts)
    originals = sorted((NBDIR / "Course Originals").glob("*.ipynb"))

    nb_test = json.loads((DOCS / "notebook-test-report.json").read_text(encoding="utf-8"))
    links = json.loads((DOCS / "link-check-report.json").read_text(encoding="utf-8"))
    scripts = json.loads((DOCS / "script-error-report.json").read_text(encoding="utf-8"))
    calcs = json.loads((DOCS / "calculator-defaults-report.json").read_text(encoding="utf-8"))

    print("TOPIC WEBSITES")
    print(f"  {len(rows)} topic pages")
    print(f"  sections 7/7 on {sum(1 for r in rows if r['sections'] == '7/7')} of them")
    print(f"  total bytes {sum(r['bytes'] for r in rows):,}")
    print(f"  display equations {sum(r['equations'] for r in rows):,}")
    print(f"  formula cards {sum(r['fEq'] for r in rows):,}")
    print(f"  canvases {sum(r['canvases'] for r in rows)}")

    print("\nINTERACTIVES")
    tot_c = counts["totals"].get("calculators", 0)
    tot_s = counts["totals"].get("simulations", 0)
    print(f"  calculators {tot_c}, simulations {tot_s}")

    print("\nNOTEBOOKS")
    print(f"  built {len(nbs)}, preserved course originals {len(originals)}")
    # The notebook report must come from a FULL run.  A partial (--slug) run
    # writes its own file, so this report is only ever the full one; the scope
    # field is checked anyway so a hand-edited or stale file is visible.
    scope = nb_test.get("scope", "unknown")
    executed = len(nb_test.get("results", []))
    if scope != "all":
        print(f"  WARNING: notebook-test-report.json has scope {scope!r}, not 'all' - "
              f"re-run project/tools/run_notebooks.py without --slug")
    print(f"  executed: {executed} "
          f"(pass {sum(1 for r in nb_test.get('results', []) if r['status'] == 'PASS')})"
          + ("" if scope == "all" else f"  [scope {scope}]"))

    print("\nEXERCISES AND EXAMS")
    print(f"  exercises {ex['total']} across {len(ex['perTopicCount'])} topics")
    print(f"  graded papers analysed {cov['totals'].get('gradedPapers')} "
          f"({cov['totals'].get('gradedQuestions')} questions)")

    print("\nGATES")
    print(f"  link check: {links.get('pages')} pages, "
          f"{len(links.get('errors', []))} errors, {len(links.get('warnings', []))} warnings")
    print(f"  script check: {scripts['pagesChecked']} pages, "
          f"{scripts['pagesWithErrors']} with errors, {scripts['calculatorsTotal']} calculators")
    print(f"  calculator defaults: {calcs.get('calculators')} calculators, "
          f"{len(calcs.get('degenerate', []))} degenerate, "
          f"{len(calcs.get('warningOnDefaults', []))} with a 'Physical check' note")

    print("\nPER TOPIC")
    print(f"  {'slug':<30} {'bytes':>8} {'sec':>5} {'f-eq':>5} {'cv':>4} {'tbl':>4} {'eq':>5}")
    for r in rows:
        print(f"  {r['slug']:<30} {r['bytes']:>8,} {r['sections']:>5} "
              f"{r['fEq']:>5} {r['canvases']:>4} {r['tables']:>4} {r['equations']:>5}")
        if r["missingSections"]:
            print(f"      MISSING SECTIONS: {r['missingSections']}")


if __name__ == "__main__":
    main()
