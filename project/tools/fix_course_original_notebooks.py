#!/usr/bin/env python3
"""Repair the three preserved course notebooks that did not execute.

WHY
---
``project/tools/check_course_originals.py`` executes the 19 notebooks kept
verbatim in ``project/notebooks/Course Originals/``.  Three of them failed:

  * ``physics_python_cheatsheet.ipynb`` used ``um.pi`` from
    ``uncertainties.umath``.  That constant was removed in uncertainties 3.x
    (the module now exports only the 40 functions), so the cell raised
    ``AttributeError: module 'uncertainties.umath' has no attribute 'pi'``.
    The fix is ``np.pi``: pi is exact, so it never needed an uncertainty.
  * ``Uncertainties-notebook.ipynb`` and ``Data-analysis-notebook.ipynb`` read
    measurement CSV files that belong to the course material and are therefore
    NOT in this repository.  They referred to them as ``data/<name>.csv``,
    relative to the notebook's own folder, which does not exist either.

THE FIX
-------
The two data notebooks get a small ``course_data()`` helper that looks for the
file in the places it may live (a ``data/`` folder beside the notebook, or the
course content folders at the top of the project).  For a student who still has
the course folder the notebook therefore runs unchanged; for anyone else it
fails with a message that says exactly what is missing and where it was looked
for, instead of a bare ``FileNotFoundError``.

Nothing is fabricated: when the measurement file is genuinely absent the
notebook still stops, it just explains why.

Run with:
    .venv/bin/python -I project/tools/fix_course_original_notebooks.py [--check]

``--check`` only reports what would change.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ORIG = ROOT / "project" / "notebooks" / "Course Originals"

CHEATSHEET = ORIG / "physics_python_cheatsheet.ipynb"
UNCERTAINTIES = ORIG / "Uncertainties-notebook.ipynb"
DATA_ANALYSIS = ORIG / "Data-analysis-notebook.ipynb"

HELPER_SOURCE = '''\
# ─── Locate the course measurement file ───────────────────────────────────────
# The CSV files that came with the course live outside this repository (the
# "data/" folder of the course material).  This helper looks for the file in
# the places it may live, so the notebook runs for a student who still has the
# course folder, and fails with a clear message for anyone who does not.
import pathlib

def course_data(filename):
    here = pathlib.Path.cwd()
    roots = [here, *here.parents]
    for root in roots:
        for sub in ("data", "springContent", "fallContent", "content"):
            candidate = root / sub / filename
            if candidate.is_file():
                return candidate
    raise FileNotFoundError(
        "the measurement file %r is not in this repository - it belongs to the "
        "course material.  Put it in a 'data' folder beside this notebook (or "
        "in springContent/, fallContent/ or content/ at the top of the project) "
        "and run the cell again." % filename)

'''


def cell_id(seed: str) -> str:
    return hashlib.sha1(seed.encode("utf-8")).hexdigest()[:8]


def source_of(cell: dict) -> str:
    src = cell.get("source", "")
    return src if isinstance(src, str) else "".join(src)


def set_source(cell: dict, text: str) -> None:
    """Keep the nbformat style: a list of lines, each ending in \\n."""
    lines = text.splitlines(keepends=True)
    cell["source"] = lines


def write_atomic(path: Path, data: dict) -> None:
    text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def patch_cheatsheet(nb: dict) -> int:
    changed = 0
    for cell in nb["cells"]:
        if cell.get("cell_type") != "code":
            continue
        src = source_of(cell)
        if "um.pi" not in src:
            continue
        new = src.replace("um.pi", "np.pi")
        set_source(cell, new)
        changed += 1
    return changed


def patch_data_notebook(nb: dict, filename: str) -> int:
    """Insert the helper and point the two read_csv calls at it."""
    changed = 0
    cells = nb["cells"]
    first_read = None
    for i, cell in enumerate(cells):
        if cell.get("cell_type") != "code":
            continue
        if "read_csv" in source_of(cell):
            first_read = i
            break
    if first_read is None:
        return 0

    has_ids = any("id" in c for c in cells)
    helper = {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": HELPER_SOURCE.splitlines(keepends=True),
    }
    if has_ids:
        helper["id"] = cell_id("course_data::" + filename)
    cells.insert(first_read, helper)
    changed += 1

    for cell in cells:
        if cell.get("cell_type") != "code":
            continue
        src = source_of(cell)
        if "read_csv" not in src or "course_data(" in src:
            continue
        new = src.replace('pd.read_csv("data/%s")' % filename,
                          'pd.read_csv(course_data("%s"))' % filename)
        if new == src:
            # the call may be split over several lines or use a different
            # quoting style; fall back to a regex on the argument
            import re
            new = re.sub(r'pd\.read_csv\(\s*(["\'])data/%s\1' % re.escape(filename),
                         'pd.read_csv(course_data("%s")' % filename, src)
            new = new.replace('data/%s")' % filename, '%s"))' % filename) \
                     .replace("data/%s')" % filename, "%s'))" % filename)
        if new != src:
            set_source(cell, new)
            changed += 1
    return changed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="report what would change and write nothing")
    args = ap.parse_args()

    jobs = [
        (CHEATSHEET, lambda nb: patch_cheatsheet(nb), "uncertainties.umath.pi"),
        (UNCERTAINTIES,
         lambda nb: patch_data_notebook(nb, "20230627-101440_Therm.csv"),
         "course_data() helper for the Thermometer CSV"),
        (DATA_ANALYSIS,
         lambda nb: patch_data_notebook(nb, "20230802-125155_Wheel.csv"),
         "course_data() helper for the wheel CSV"),
    ]

    total = 0
    for path, patch, what in jobs:
        if not path.exists():
            print("MISSING %s" % path, file=sys.stderr)
            return 1
        nb = json.loads(path.read_text(encoding="utf-8"))
        changed = patch(nb)
        total += changed
        print("%-38s %s (%d cell(s))" % (path.name, what, changed))
        if changed and not args.check:
            write_atomic(path, nb)

    print("\n%d cell(s) %s" % (total, "would change" if args.check else "changed"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
