"""Render every project notebook to a self-contained HTML page.

Students should be able to READ a notebook (with its outputs and figures) in a
browser without installing Jupyter.  This converts each notebook in
project/notebooks/ to HTML under project/web/notebooks/, executing it first so
the page shows real numbers and real plots.

Run with:
    .venv/bin/python -I project/tools/build_notebook_html.py            # all
    .venv/bin/python -I project/tools/build_notebook_html.py --slug forces
    .venv/bin/python -I project/tools/build_notebook_html.py --no-exec

Exit code 0 when every notebook converted, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NBDIR = ROOT / "project" / "notebooks"
WEBNB = ROOT / "project" / "web" / "notebooks"
PY = ROOT / ".venv" / "bin" / "python"
REPORT = ROOT / "project" / "docs" / "notebook-html-report.json"
# The course notebooks preserved verbatim from the student's own archive. They
# are rendered with their stored outputs rather than re-executed: they may
# reference course data files that do not live in this repository, and their
# original outputs are the thing worth preserving.
ORIGINAL_DIR = NBDIR / "Course Originals"


def convert(nb: Path, out: Path, execute: bool, timeout: int) -> dict:
    env = dict(os.environ)
    env["MPLBACKEND"] = "Agg"
    env["PYTHONPATH"] = str(ROOT)
    env["JUPYTER_PATH"] = str(ROOT / ".venv" / "share" / "jupyter")

    out.parent.mkdir(parents=True, exist_ok=True)

    # Keep the static site self-contained: the .ipynb is copied next to its
    # rendered .html so the homepage and the notebook hub can link to both.
    ipynb_copy = out.with_suffix(".ipynb")
    shutil.copy2(nb, ipynb_copy)

    # A notebook may link to PNG files that live in a sibling "figures"
    # folder - a markdown cell like ![](figures/energy_landscape.png).
    # nbconvert keeps such a link as a RELATIVE path, so the folder has to
    # be deployed next to the rendered HTML; without this every one of those
    # images is a broken reference in the browser.  matplotlib's own inline
    # outputs are base64-embedded and do not need this.
    figures_src = nb.parent / "figures"
    figures_dst = out.parent / "figures"
    figures_copied = 0
    if figures_src.is_dir():
        if figures_dst.exists():
            shutil.rmtree(figures_dst)
        shutil.copytree(figures_src, figures_dst)
        figures_copied = len(list(figures_dst.glob("*.png")))

    # Work in a scratch directory so nbconvert can never write an
    # ".executed.ipynb" back into project/notebooks/ (which would then be
    # picked up by the next run's rglob and executed again).
    with tempfile.TemporaryDirectory(prefix="nbhtml-") as scratch:
        tmp = Path(scratch) / (nb.stem + ".executed.ipynb")
        t0 = time.time()
        errors: list[str] = []

        if execute:
            cmd = [str(PY), "-m", "jupyter", "nbconvert",
                   "--to", "notebook", "--execute",
                   f"--ExecutePreprocessor.timeout={timeout}",
                   "--output", str(tmp),
                   str(nb)]
            try:
                p = subprocess.run(cmd, capture_output=True, text=True,
                                   timeout=timeout + 120, env=env)
                if p.returncode != 0:
                    errors.append(f"execute failed: {p.stderr[-600:]}")
                else:
                    # nbconvert writes errors into the output notebook; detect them.
                    try:
                        data = json.loads(tmp.read_text(encoding="utf-8"))
                        for i, cell in enumerate(data.get("cells", [])):
                            for o in cell.get("outputs", []):
                                if o.get("output_type") == "error":
                                    errors.append(
                                        f"cell {i}: {o.get('ename')}: {o.get('evalue')}")
                    except Exception as exc:  # pragma: no cover
                        errors.append(f"could not inspect executed notebook: {exc}")
            except subprocess.TimeoutExpired:
                errors.append(f"execution exceeded {timeout}s")

        source = tmp if (execute and tmp.exists() and not errors) else nb
        hcmd = [str(PY), "-m", "jupyter", "nbconvert",
                "--to", "html", "--output", str(out.resolve()), str(source)]
        try:
            h = subprocess.run(hcmd, capture_output=True, text=True, timeout=180, env=env)
            if h.returncode != 0:
                errors.append(f"html conversion failed: {h.stderr[-600:]}")
            elif not out.exists():
                # nbconvert may have appended .html to the requested name
                produced = out.with_name(out.name + ".html")
                if produced.exists():
                    produced.replace(out)
                else:
                    errors.append("html conversion produced no file")
        except subprocess.TimeoutExpired:
            errors.append("html conversion timed out")

    return {
        "notebook": str(nb.relative_to(ROOT)),
        "html": str(out.relative_to(ROOT)) if out.exists() else None,
        "ipynb_copy": str(ipynb_copy.relative_to(ROOT)),
        "figuresCopied": figures_copied,
        "status": "PASS" if not errors and out.exists() else "FAIL",
        "seconds": round(time.time() - t0, 1),
        "errors": errors,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", default=None)
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--no-exec", action="store_true",
                    help="convert without executing (outputs will be empty)")
    args = ap.parse_args()

    if not NBDIR.exists():
        print("no notebooks directory")
        return 0

    nbs = sorted(NBDIR.rglob("*.ipynb"))
    if args.slug:
        nbs = [n for n in nbs if n.stem.startswith(args.slug)]
    if not nbs:
        print("no notebooks matched")
        return 0

    print(f"converting {len(nbs)} notebook(s), execute={not args.no_exec}\n")
    results = []
    for nb in nbs:
        rel = nb.relative_to(NBDIR)
        out = WEBNB / rel.with_suffix(".html")
        # Preserved course originals keep their stored outputs.
        execute = (not args.no_exec) and (ORIGINAL_DIR not in nb.parents)
        r = convert(nb, out, execute, args.timeout)
        results.append(r)
        mark = r["status"]
        print(f"{mark:<6s} {r['seconds']:6.1f}s  {rel}")
        for e in r["errors"]:
            print("       " + e.replace("\n", "\n       "))

    npass = sum(1 for r in results if r["status"] == "PASS")
    print(f"\n{npass}/{len(results)} notebooks converted")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({"results": results}, indent=2), encoding="utf-8")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 0 if npass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
