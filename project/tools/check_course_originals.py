#!/usr/bin/env python3
"""Check the preserved course notebooks in "Course Originals/" without touching
the shared notebook-test-report.json.

WHY A SEPARATE TOOL
--------------------
``run_notebooks.py`` deliberately skips ``Course Originals/``: those notebooks
were preserved verbatim from the student's own archive and may reference course
data files that do not live in this repository.  They are still worth checking,
but the check must not overwrite the authoritative full-run report, so this
tool runs the same nbconvert command and writes its own report.

Exit code 0 when every notebook executes without an error output, 1 otherwise.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NBDIR = ROOT / "project" / "notebooks"
ORIGINAL_DIR = NBDIR / "Course Originals"
PY = ROOT / ".venv" / "bin" / "python"
REPORT = ROOT / "project" / "docs" / "course-originals-test-report.json"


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
        p = subprocess.run(cmd, capture_output=True, text=True,
                           timeout=timeout + 120, env=env)
    except subprocess.TimeoutExpired:
        return {"notebook": str(nb.relative_to(ROOT)), "status": "TIMEOUT",
                "seconds": round(time.time() - t0, 1),
                "errors": ["execution exceeded %ds" % timeout]}

    errors: list[str] = []
    try:
        out = json.loads(p.stdout)
        for i, cell in enumerate(out.get("cells", [])):
            for o in cell.get("outputs", []):
                if o.get("output_type") == "error":
                    errors.append("cell %d: %s: %s" % (i, o.get("ename"), o.get("evalue")))
    except Exception:
        pass
    if p.returncode != 0 and not errors:
        errors.append("nbconvert exit code %d: %s" % (p.returncode, (p.stderr or "")[-400:]))
    return {"notebook": str(nb.relative_to(ROOT)),
            "status": "PASS" if not errors else "FAIL",
            "seconds": round(time.time() - t0, 1),
            "errors": errors}


def main() -> int:
    if not ORIGINAL_DIR.exists():
        print("no Course Originals directory")
        return 0
    nbs = sorted(ORIGINAL_DIR.rglob("*.ipynb"))
    if not nbs:
        print("no course-original notebooks")
        return 0
    results = []
    for nb in nbs:
        r = run_one(nb, 300)
        results.append(r)
        print("%-6s %6.1fs  %s" % (r["status"], r["seconds"], r["notebook"]))
        for e in r["errors"][:2]:
            print("       " + e[:160])
    npass = sum(1 for r in results if r["status"] == "PASS")
    print("\n%d/%d course-original notebooks passed" % (npass, len(results)))
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({"scope": "course-originals", "results": results},
                                 indent=2) + "\n", encoding="utf-8")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 0 if npass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
