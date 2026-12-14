"""Execute every notebook in project/notebooks/ headlessly and report results.

Run with:
    .venv/bin/python -I project/tools/run_notebooks.py            # all
    .venv/bin/python -I project/tools/run_notebooks.py --slug forces   # one topic
    .venv/bin/python -I project/tools/run_notebooks.py --timeout 600

Exit code 0 if every notebook executes cleanly, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NBDIR = ROOT / "project" / "notebooks"
PY = ROOT / ".venv" / "bin" / "python"
REPORT = ROOT / "project" / "docs" / "notebook-test-report.json"
# The course notebooks that were preserved verbatim from the student's own
# archive. They are kept with their original outputs and may reference course
# data files that do not live in this repository, so they are not re-executed
# by default.
ORIGINAL_DIR = NBDIR / "Course Originals"


def run_one(nb: Path, timeout: int) -> dict:
    env = dict(os.environ)
    env["MPLBACKEND"] = "Agg"
    env["PYTHONPATH"] = str(ROOT)
    env["JUPYTER_PATH"] = str(ROOT / ".venv" / "share" / "jupyter")
    t0 = time.time()
    cmd = [
        str(PY), "-m", "jupyter", "nbconvert",
        "--to", "notebook", "--execute",
        "--stdout", "--allow-errors",
        f"--ExecutePreprocessor.timeout={timeout}",
        str(nb),
    ]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 120, env=env)
    except subprocess.TimeoutExpired:
        return {
            "notebook": str(nb.relative_to(ROOT)),
            "status": "TIMEOUT",
            "seconds": round(time.time() - t0, 1),
            "errors": [f"execution exceeded {timeout}s"],
        }

    dt = round(time.time() - t0, 1)
    errors: list[str] = []
    # nbconvert writes errors into the output notebook; with --allow-errors the
    # process still exits 0, so parse the stdout notebook for error outputs.
    try:
        out = json.loads(p.stdout)
        for i, cell in enumerate(out.get("cells", [])):
            for o in cell.get("outputs", []):
                if o.get("output_type") == "error":
                    errors.append(
                        f"cell {i}: {o.get('ename')}: {o.get('evalue')}"
                        + ("\n      " + "\n      ".join(o.get("traceback", [])[-4:]) if o.get("traceback") else "")
                    )
    except Exception:
        pass

    if p.returncode != 0 and not errors:
        errors.append("nbconvert exit code %d: %s" % (p.returncode, (p.stderr or "")[-800:]))

    return {
        "notebook": str(nb.relative_to(ROOT)),
        "status": "PASS" if not errors else "FAIL",
        "seconds": dt,
        "errors": errors,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", default=None, help="only notebooks whose name starts with this slug")
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--save", action="store_true", help="write executed notebooks back in place")
    ap.add_argument("--include-originals", action="store_true",
                    help="also execute the preserved course notebooks in 'Course Originals/' "
                         "(they are archived with their original outputs and may reference "
                         "course data files that are not in this repository)")
    args = ap.parse_args()

    if not NBDIR.exists():
        print("no notebooks directory")
        return 0

    nbs = sorted(NBDIR.rglob("*.ipynb"))
    if not args.include_originals:
        nbs = [n for n in nbs if ORIGINAL_DIR not in n.parents]
    if args.slug:
        nbs = [n for n in nbs if n.stem.startswith(args.slug)]
    if not nbs:
        print("no notebooks matched")
        return 0

    print("executing %d notebook(s), timeout %ds each\n" % (len(nbs), args.timeout))
    results = []
    for nb in nbs:
        r = run_one(nb, args.timeout)
        results.append(r)
        mark = "PASS" if r["status"] == "PASS" else r["status"]
        print("%-6s %6.1fs  %s" % (mark, r["seconds"], r["notebook"]))
        for e in r["errors"]:
            print("       " + e.replace("\n", "\n       "))

    npass = sum(1 for r in results if r["status"] == "PASS")
    print("\n%d/%d notebooks passed" % (npass, len(results)))
    # A --slug run must NOT overwrite the full-run report: project/tools/
    # collect_final_stats.py reads that file to print the headline "executed"
    # count, and a one-notebook run would silently turn "29" into "1".
    # Partial runs therefore write their own slug-specific file.
    report = REPORT if not args.slug else REPORT.with_name(
        "notebook-test-report.%s.json" % args.slug)
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(json.dumps({
        "scope": "all" if not args.slug else "slug:%s" % args.slug,
        "results": results,
    }, indent=2))
    print("report -> " + str(report.relative_to(ROOT)))
    return 0 if npass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
