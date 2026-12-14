"""Fail the build if any page's inline JavaScript throws.

WHY
---
A topic page is a static HTML file with one inline <script> block.  Two failure
modes are invisible to a link check and to a visual inspection of the source:

  1. a SYNTAX error in the script (for example the same ``const`` declared
     twice in one scope).  The browser refuses to run the whole block, so the
     page shows its markup but NO calculator, NO simulation and NO rendered
     maths - while the HTML still looks perfect in a text editor.
  2. a REFERENCE error raised while the script's own code runs at load time
     (for example reading a variable that was never declared in that scope).

Both are caught by project/tools/calc_harness.js, which evaluates the page's
scripts in a sandbox and reports whatever the evaluation threw.  This tool runs
that harness over EVERY page of the site and turns any thrown error into a
build failure.

Run with:
    .venv/bin/python -I project/tools/check_script_errors.py           # report only
    .venv/bin/python -I project/tools/check_script_errors.py --json

Exit code 0 when no page throws, 1 otherwise.  The report is written to
project/docs/script-error-report.json.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
HARNESS = ROOT / "project" / "tools" / "calc_harness.js"
REPORT = ROOT / "project" / "docs" / "script-error-report.json"

# Pages whose JavaScript is not expected to build calculators are still
# checked - the harness reports page errors for every page it loads.
SKIP_DIRS = {"vendor"}


def check_page(path: Path) -> dict:
    rel = path.relative_to(ROOT)
    # A rendered notebook is not a topic page: it has no calculators and its
    # inline scripts are matplotlib output, not physics code.  Only its
    # script errors are interesting.
    is_topic = "topics" in path.relative_to(WEB).parts
    try:
        p = subprocess.run(["node", str(HARNESS), str(path), "--json"],
                           cwd=ROOT, capture_output=True, text=True, timeout=180)
        data = json.loads(p.stdout)
    except Exception as exc:
        return {"file": str(rel), "errors": [f"harness failed: {exc}"],
                "calculators": 0, "ok": False}
    errs = data.get("pageErrors") or []
    calcs = data.get("calculators") or []
    failed = [c.get("id") for c in calcs if c.get("status") not in ("ok", None)]
    if not is_topic:
        failed = []
    return {
        "file": str(rel),
        "errors": [f"block {e.get('block')}: {e.get('message')}" for e in errs],
        "calculators": len(calcs),
        "failedCalculators": failed,
        "ok": not errs and not failed,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true",
                    help="print the report as JSON on stdout")
    ap.add_argument("--exclude", action="append", default=[],
                    help="substring of a path to skip; repeatable")
    args = ap.parse_args()

    pages = []
    for p in sorted(WEB.rglob("*.html")):
        rel = p.relative_to(WEB)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if any(x in rel.as_posix() for x in args.exclude):
            continue
        pages.append(p)

    rows = [check_page(p) for p in pages]
    bad = [r for r in rows if not r["ok"]]
    total_calcs = sum(r["calculators"] for r in rows)

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({
        "pagesChecked": len(rows),
        "calculatorsTotal": total_calcs,
        "pagesWithErrors": len(bad),
        "pages": rows,
    }, indent=2), encoding="utf-8")

    if args.json:
        print(json.dumps({"pagesChecked": len(rows), "bad": bad}, indent=2))
    else:
        for r in bad:
            print(f"ERROR  {r['file']}")
            for e in r["errors"]:
                print(f"         {e}")
            if r.get("failedCalculators"):
                print(f"         calculators not ok: "
                      f"{', '.join(r['failedCalculators'])}")
        print(f"\n{len(rows) - len(bad)}/{len(rows)} page(s) run clean, "
              f"{total_calcs} calculator(s) captured")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
