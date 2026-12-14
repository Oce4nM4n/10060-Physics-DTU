"""Check that every notebook follows the nine-section structure of CONVENTIONS.md §8.

WHY THIS FILE WAS REWRITTEN
---------------------------
The first version searched the concatenated text of a notebook for nine
regexes.  Six of those regexes are ordinary English words - "solution",
"plot", "figure", "experiments", "exercise", "interpretation" - and physics
prose uses all of them.  The checker therefore found "Calculations and
solution" inside the sentence "...the analytic solution of the five
equations is..." near the top of the notebook, concluded that the section
was out of order, and reported 69 errors against 19 notebooks that were in
fact in perfect order.

The fix is to detect sections from STRUCTURAL MARKERS, never from prose.
A marker is one of exactly three things, and the corpus was MEASURED
before these rules were written (see the vocabulary census in the git
history of this file):

  * a markdown HEADING          "## 5. Calculations and solution"
  * a banner comment in code    "# 3. Imports and configuration"
                               "# USER INPUTS  - edit these values ..."
  * the leading DOCSTRING of a code cell
                               "Imports and configuration for the ..."

Prose that happens to contain the word "solution" can no longer be mistaken
for a section: every section pattern is ANCHORED at the start of the
marker text, and the marker text is a title, not a sentence.

The imports section is additionally recognised STRUCTURALLY: a notebook
that has no "imports and configuration" label at all still has a first code
cell that imports something, and that cell IS the imports section.  Using
the labelled marker when it exists and the structural fallback otherwise
covers both house styles without guessing.

WHAT IT CHECKS
--------------
  * the canonical primary notebook <slug>_main.ipynb exists for every topic;
  * no stray near-duplicate name (kinematics_1d_main.ipynb next to
    kinematics-1d_main.ipynb) that would confuse the hub and the readers;
  * the nine required sections are present, in order;
  * the USER INPUTS block is present, near the beginning, and every variable in
    it carries a unit comment;
  * matplotlib.use("Agg") comes before pyplot is imported;
  * no code cell is longer than 60 lines;
  * a self-check cell exists that reports PASS/FAIL;
  * sympy is used at least once;
  * the notebook links to its topic website.

Run with:
    .venv/bin/python -I project/tools/check_notebooks.py
    .venv/bin/python -I project/tools/check_notebooks.py --slug forces

Exit code 0 when every notebook passes, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NBROOT = ROOT / "project" / "notebooks"
REPORT = ROOT / "project" / "docs" / "notebook-structure-report.json"

# slug -> (directory name, title)
#
# The Electromagnetism block of the course shares ONE notebook directory:
# four consecutive topics are taught as one unit, so their notebooks live
# together rather than in four near-identical folders.
TOPICS = {
    "kinematics-1d": ("Kinematics", "Kinematics in One Dimension"),
    "kinematics-2d": ("Kinematics", "Kinematics in Two Dimensions"),
    "uncertainties": ("Uncertainties", "Uncertainties and Experimental Method"),
    "forces": ("Forces", "Forces and Newton's Laws"),
    "equations-of-motion": ("Equations of Motion", "Equations of Motion and Numerical Simulation"),
    "work-and-energy": ("Work and Energy", "Work, Energy and Power"),
    "potential-energy": ("Work and Energy", "Potential Energy and Conservative Forces"),
    "energy-conservation": ("Energy Conservation", "Energy Conservation"),
    "collisions": ("Collisions", "Collisions and Momentum"),
    "rotation": ("Rotation", "Rotation, Torque and Angular Momentum"),
    "harmonic-motion": ("Harmonic Motion", "Harmonic Motion and Oscillations"),
    "gravitation": ("Gravitation", "Gravitation"),
    "thermodynamics": ("Thermodynamics", "Thermodynamics"),
    "heat-pumps": ("Thermodynamics", "Heat Pumps and Refrigerators"),
    "sustainability-flywheels": ("Sustainability", "Sustainability and Flywheel Energy Storage"),
    "electric-charges-fields": ("Electromagnetism", "Electric Charges and Fields"),
    "electric-potential-currents": ("Electromagnetism", "Electric Potential and Currents"),
    "magnetic-fields-forces": ("Electromagnetism", "Magnetic Fields and Forces"),
    "sources-magnetic-field": ("Electromagnetism", "Sources of Magnetic Fields"),
    "electromagnetic-induction": ("Electromagnetism", "Electromagnetic Induction"),
    "generators-motors": ("Electromagnetism", "Generators and Electric Motors"),
}

# --- section detection ------------------------------------------------------
# Every pattern is ANCHORED at the start of the marker text.  That single
# rule is what stops "Relation to the course exercises" (front matter)
# from being read as the exercise-applications section, and what stops
# "The analytic solution is..." from being read as the calculations
# section.
SECTION_SPECS = [
    ("title/introduction", r"(?i)^title and introduction\b|^introduction\b|^overview\b"
                           r"|^what this (topic|notebook)\b|^what this notebook does\b"),
    ("theory", r"(?i)^theory\b|mathematical background$|physical background$"),
    ("imports/config", r"(?i)^imports? and (configuration|setup)\b|^imports? and config\b"
                       r"|^setup and conventions\b"),
    ("USER INPUTS", r"(?i)^user\s*inputs\b"),
    ("calculations/solution", r"(?i)^calculations? and solutions?\b|^calculations?$"
                             r"|^worked (solution|example)\b"),
    ("visualisations", r"(?i)^visualisations?\b|^visualizations?\b"),
    ("interpretation", r"(?i)^interpretation\b"),
    ("additional experiments", r"(?i)^(?:additional|further) experiments\b"
                               r"|^experiments? to try\b|^variations? to try\b"),
    ("exercise applications", r"(?i)^exercise applications?\b|^course exercises\b"),
]

# A banner comment inside a code cell.  The section number is OPTIONAL,
# because the corpus uses both house styles:
#
#     # 3. Imports and configuration      (numbered)
#     # USER INPUTS  - edit these ...      (unnumbered)
#     # --- Imports and configuration ----  (rule-wrapped)
#
# The text must start with a letter, which keeps the self-check lines
# ("# 1 -- a single point charge reproduces ...") out.
BANNER_RE = re.compile(r"^\s*#\s*(?:(\d+(?:\.\d+)?[a-z]?)[.)]?\s+)?([A-Za-z].*)$")

# A rule line - "# ====..." or "# ----..." - carries no title.
RULE_RE = re.compile(r"^\s*#\s*[=\-=*_~]{4,}\s*$")

# The leading docstring of a code cell.
DOCSTRING_RE = re.compile(r'^\s*(?:[rubfRUBF]{0,2})("""|\'\'\')')

# An import statement, used for the structural imports-section fallback.
IMPORT_RE = re.compile(r"^\s*(?:import\s+\w|from\s+[\w.]+\s+import\s)")

MAX_CODE_LINES = 60
USER_INPUTS_MAX_CELL = 12


def cell_source(cell: dict) -> str:
    src = cell.get("source", "")
    return "".join(src) if isinstance(src, list) else src


def cell_text(cell: dict) -> str:
    """Source plus any stream output (so a printed PASS counts as evidence)."""
    txt = cell_source(cell)
    for o in cell.get("outputs") or []:
        if o.get("output_type") == "stream":
            t = o.get("text", "")
            txt += "\n" + ("".join(t) if isinstance(t, list) else t)
    return txt


def headings_of(cell: dict) -> list[tuple[int, str]]:
    """[(level, text), ...] for every ATX heading in a markdown cell."""
    if cell.get("cell_type") != "markdown":
        return []
    out = []
    for line in cell_source(cell).splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            out.append((len(m.group(1)), m.group(2).strip()))
    return out


def clean_marker(text: str) -> str:
    """Strip the decoration around a marker so the section patterns can match.

    Removes a leading section number ("5. ", "5.1 "), leading and trailing
    rule characters ("--- Imports and configuration ---"), and whitespace.
    """
    t = text.strip()
    t = re.sub(r"^\d+(?:\.\d+)?[a-z]?[.)]?\s+", "", t)
    t = re.sub(r"^[-=*_~#\s]+", "", t)
    t = re.sub(r"[-=*_~#\s]+$", "", t)
    return t.strip()


def leading_docstring(cell: dict) -> str | None:
    """The first line of a code cell's leading docstring, if it has one."""
    if cell.get("cell_type") != "code":
        return None
    src = cell_source(cell).lstrip()
    m = DOCSTRING_RE.match(src)
    if not m:
        return None
    quote = m.group(1)
    body = src[len(m.group(0)):]
    end = body.find(quote)
    if end > 0:
        body = body[:end]
    first = body.strip().splitlines()
    return first[0].strip() if first and first[0].strip() else None


def marker_stream(cells: list[dict]) -> list[tuple[int, int, str, str]]:
    """Every section marker in the notebook, in document order.

    Returns [(cell_index, offset, text, kind), ...] where kind is
    "heading", "banner" or "docstring".  The text is already cleaned of
    the leading section number and of any rule decoration.
    """
    out: list[tuple[int, int, str, str]] = []
    for i, c in enumerate(cells):
        if c.get("cell_type") == "markdown":
            for off, (level, text) in enumerate(headings_of(c)):
                if level > 3:
                    continue
                clean = clean_marker(text)
                if clean and clean[0].isalpha():
                    out.append((i, off, clean, "heading"))
        else:
            src = cell_source(c)
            for off, line in enumerate(src.splitlines()):
                if RULE_RE.match(line):
                    continue
                m = BANNER_RE.match(line)
                if not m:
                    continue
                clean = clean_marker(m.group(2))
                if clean and clean[0].isupper():
                    out.append((i, off, clean, "banner"))
            doc = leading_docstring(c)
            if doc:
                clean = clean_marker(doc)
                if clean and clean[0].isalpha():
                    out.append((i, 0, clean, "docstring"))
    return out


def first_import_cell(cells: list[dict]) -> int | None:
    """The index of the first code cell that imports something."""
    for i, c in enumerate(cells):
        if c.get("cell_type") != "code":
            continue
        for line in cell_source(c).splitlines():
            if IMPORT_RE.match(line):
                return i
    return None


def find_sections(cells: list[dict]) -> tuple[dict[str, tuple[int, int, str]], list[str]]:
    """Locate each of the nine sections.

    Returns (found, problems) where found maps a section label to
    (cell_index, offset_within_cell, evidence).  The FIRST structural
    marker that matches wins, so a later mention cannot move a section
    earlier than it really is.

    `problems` lists the sections that could not be located at all.
    """
    found: dict[str, tuple[int, int, str]] = {}
    problems: list[str] = []

    # The title is the first level-1 heading of the notebook.
    for i, c in enumerate(cells):
        for level, text in headings_of(c):
            if level == 1:
                found["title/introduction"] = (i, 0, text)
                break
        if "title/introduction" in found:
            break

    markers = marker_stream(cells)
    for label, pattern in SECTION_SPECS:
        if label == "title/introduction":
            continue
        rx = re.compile(pattern)
        for cell_i, off, text, kind in markers:
            if rx.match(text):
                found[label] = (cell_i, off, f"{kind}: {text}")
                break

    # The imports section: prefer the labelled marker, fall back to the
    # first code cell that actually imports something.
    if "imports/config" not in found:
        cell_i = first_import_cell(cells)
        if cell_i is not None:
            found["imports/config"] = (cell_i, 0,
                                       "structural: first code cell with an import")

    for label, _ in SECTION_SPECS:
        if label not in found:
            problems.append(label)

    return found, problems


def check_notebook(path: Path, slug: str) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []
    stats: dict = {}
    try:
        nb = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return [f"{path.name}: cannot be parsed as JSON ({exc})"], [], stats

    cells = nb.get("cells", [])
    if not cells:
        return [f"{path.name}: has no cells"], [], stats
    stats["cells"] = len(cells)

    joined = "\n".join(cell_text(c) for c in cells)
    code_cells = [c for c in cells if c.get("cell_type") == "code"]

    # --- the nine sections, present and in order --------------------------
    found, missing = find_sections(cells)
    for label in missing:
        errors.append(f"{path.name}: missing required section {label!r}")

    order = [(label, found[label]) for label, _ in SECTION_SPECS
             if label in found]
    for (la, a), (lb, b) in zip(order, order[1:]):
        if b[:2] < a[:2]:
            errors.append(
                f"{path.name}: section {lb!r} appears before {la!r} "
                f"(cell {b[0]} vs cell {a[0]})")
    stats["sectionsFound"] = len(found)
    stats["sectionOrder"] = [
        {"section": la, "cell": a[0], "evidence": a[2]} for la, a in order]

    # --- USER INPUTS block ------------------------------------------------
    # The block is introduced by the BANNER of CONVENTIONS.md §8, which may
    # be numbered ("# 4. USER INPUTS -- edit these values ...").  A helper
    # cell that merely mentions "the USER INPUTS state" in prose is not
    # the block.
    ui_cell = None
    ui_banner = None
    for i, c in enumerate(cells):
        if c.get("cell_type") != "code":
            continue
        for line in cell_source(c).splitlines():
            m = re.match(r"^\s*#\s{0,3}(?:\d+[a-z]?\.?\s+)?USER\s*INPUTS\b",
                         line, re.I)
            if m:
                ui_cell = (i, c)
                ui_banner = line
                break
        if ui_cell:
            break
    if ui_cell is None:
        errors.append(f"{path.name}: no labelled USER INPUTS code block")
    else:
        idx, cell = ui_cell
        # "Near the beginning" is a POSITIONAL requirement, best stated
        # relative to the rest of the notebook: the block must come before
        # the calculations, and it must not be buried past the halfway
        # point.  A fixed cell index is wrong - a notebook with a long
        # theory section legitimately puts the block in cell 13.
        calc_cell = found.get("calculations/solution", (None,))[0]
        if calc_cell is not None and idx > calc_cell:
            errors.append(
                f"{path.name}: the USER INPUTS block is in cell {idx}, after "
                f"the calculations section (cell {calc_cell}) - the reader "
                f"meets the results before the inputs")
        elif idx > len(cells) // 2:
            errors.append(
                f"{path.name}: the USER INPUTS block is in cell {idx} of "
                f"{len(cells)} - it must be near the beginning")
        elif idx > USER_INPUTS_MAX_CELL:
            warnings.append(
                f"{path.name}: the USER INPUTS block is in cell {idx} "
                f"(the convention suggests cell {USER_INPUTS_MAX_CELL} or "
                f"earlier), though it still precedes the calculations")
        body = cell_source(cell)
        # The banner must use the em dash prescribed by CONVENTIONS.md §8:
        #   # USER INPUTS  — edit these values and re-run this cell
        # An ASCII hyphen or a double hyphen is a deviation from that exact
        # style, and the same line is copied verbatim into the rendered
        # notebook pages served from project/web/notebooks/.
        sep = re.match(r"^\s*#\s{0,3}(?:\d+[a-z]?\.?\s+)?USER\s*INPUTS(.*)$",
                       ui_banner, re.I).group(1)
        if sep.strip() and "—" not in sep.split("edit these values")[0]:
            errors.append(
                f"{path.name}: the USER INPUTS banner uses an ASCII hyphen; "
                f"CONVENTIONS.md section 8 prescribes the em dash "
                f"('# USER INPUTS  — edit these values and re-run this cell')")
        assign = re.findall(r"^\s*([A-Za-z_]\w*)\s*=\s*[^=\n]", body, re.M)
        assign = [a for a in assign if not a.startswith("_")]
        missing_units = [a for a in assign if not re.search(
            rf"(?m)^\s*{re.escape(a)}\s*=\s*[^#\n]*#", body)]
        if missing_units:
            warnings.append(
                f"{path.name}: {len(missing_units)} USER INPUTS variable(s) "
                f"without a unit comment: {', '.join(missing_units[:8])}")
        stats["userInputs"] = len(assign)
        stats["userInputsCell"] = idx

    # --- Agg before pyplot ------------------------------------------------
    # Look for the actual IMPORT STATEMENT, not the bare word "pyplot":
    # the comment "matplotlib.use('Agg') must precede pyplot" contains
    # "pyplot" several hundred characters BEFORE the real import, which
    # made a correct notebook look broken.
    agg = joined.find("matplotlib.use")
    m = re.search(r"(?m)^\s*(?:import\s+matplotlib\.pyplot|"
                  r"from\s+matplotlib\s+import\s+pyplot)", joined)
    pyplot = m.start() if m else -1
    if agg < 0:
        errors.append(f"{path.name}: matplotlib.use(\"Agg\") is never called")
    elif pyplot >= 0 and pyplot < agg:
        errors.append(
            f"{path.name}: pyplot is imported before matplotlib.use(\"Agg\") "
            f"(pyplot at {pyplot}, Agg at {agg})")
    stats["agg"] = agg
    stats["pyplot"] = pyplot

    # --- cell length ------------------------------------------------------
    for c in code_cells:
        n = len(cell_source(c).splitlines())
        if n > MAX_CODE_LINES:
            warnings.append(
                f"{path.name}: a code cell has {n} lines (the convention caps "
                f"code cells at about {MAX_CODE_LINES})")
            break

    # --- self-check -------------------------------------------------------
    if not re.search(r"(?i)self[- ]check", joined):
        warnings.append(f"{path.name}: no self-check section found")
    if not re.search(r"(?i)PASS", joined):
        warnings.append(f"{path.name}: no PASS/FAIL summary found")

    # --- sympy ------------------------------------------------------------
    if "sympy" not in joined:
        warnings.append(
            f"{path.name}: sympy is never used (the convention asks for at "
            f"least one symbolic derivation where the topic has derivable formulas)")

    # --- link to the topic website ---------------------------------------
    if f"web/topics/{slug}" not in joined and f"topics/{slug}" not in joined:
        warnings.append(f"{path.name}: no link back to the topic website")

    stats["codeCells"] = len(code_cells)
    stats["markdownCells"] = len(cells) - len(code_cells)
    return errors, warnings, stats


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", action="append", help="check only this topic slug")
    args = ap.parse_args()
    slugs = args.slug or list(TOPICS)

    errors: list[str] = []
    warnings: list[str] = []
    report: dict = {}

    # --- stray near-duplicate names --------------------------------------
    canonical = {f"{slug}_main.ipynb" for slug in TOPICS}
    # "Course Originals" holds the pre-existing course notebooks: they are
    # source material that this project reuses, not deliverables of it, so
    # they are not held to the nine-section convention.
    all_nb = sorted(p for p in NBROOT.rglob("*.ipynb")
                    if "Course Originals" not in p.parts)
    # Compare the STEM of both sides with the "_main" suffix removed from
    # each, so "kinematics_1d_main" is recognised as a near-duplicate of
    # "kinematics-1d_main".
    canon_stems = {re.sub(r"[^a-z0-9]", "", c[:-len("_main.ipynb")])
                   for c in canonical}
    strays = [p for p in all_nb if p.name not in canonical
              and re.sub(r"[^a-z0-9]", "", re.sub(r"_main$", "", p.stem))
              in canon_stems]
    for p in strays:
        errors.append(
            f"{p.relative_to(ROOT)}: near-duplicate of a canonical notebook name "
            f"(differ only in '-' vs '_') - rename it to "
            f"'{p.stem.replace('_', '-')}_<topic>.ipynb' or merge it into the "
            f"canonical notebook")

    for slug in slugs:
        dirname = TOPICS[slug][0]
        main_nb = NBROOT / dirname / f"{slug}_main.ipynb"
        if not main_nb.exists():
            # the agent may have put it in a differently spelled directory
            hits = [p for p in all_nb if p.name == f"{slug}_main.ipynb"]
            if not hits:
                errors.append(f"{slug}: the primary notebook {slug}_main.ipynb "
                              f"does not exist")
                continue
            main_nb = hits[0]
            warnings.append(f"{slug}: the primary notebook is in "
                            f"{main_nb.parent.name!r}, expected {dirname!r}")
        e, w, s = check_notebook(main_nb, slug)
        errors += e
        warnings += w
        report[slug] = {"file": str(main_nb.relative_to(ROOT)),
                        "stats": s, "errors": e, "warnings": w}

    extras = [p for p in all_nb
              if p.name not in canonical and p not in strays]
    for p in extras:
        slug = None
        for s, (d, _t) in TOPICS.items():
            if p.name.startswith(s + "_"):
                slug = s
                break
        e, w, s = check_notebook(p, slug or p.stem)
        errors += e
        warnings += w
        report[str(p.relative_to(ROOT))] = {"file": str(p.relative_to(ROOT)),
                                            "stats": s, "errors": e, "warnings": w}

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({
        "notebooksChecked": len(report),
        "errors": errors,
        "warnings": warnings,
        "details": report,
    }, indent=2), encoding="utf-8")

    for slug, rec in report.items():
        st = rec["stats"]
        print(f"  {slug:<52s} cells={st.get('cells', 0):>3d} "
              f"sections={st.get('sectionsFound', 0)}/9 "
              f"{'ERRORS' if rec['errors'] else 'ok'}")
    print()
    if warnings:
        print(f"{len(warnings)} warning(s):")
        for w in warnings:
            print("  " + w)
    if errors:
        print(f"\n{len(errors)} ERROR(S):")
        for e in errors:
            print("  " + e)
        print("\nreport -> " + str(REPORT.relative_to(ROOT)))
        return 1
    print("no structural errors")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
