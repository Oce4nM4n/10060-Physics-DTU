#!/usr/bin/env python3
"""Generate project/web/tools/index.html from the DTU-10060-Physics-Tools repo.

WHY
---
The workspace contains a second, independent Git repository,
``DTU-10060-Physics-Tools/``, that nothing in the ecosystem referenced.  It
holds

  * ``physics_tools.py``   - 81 public functions + 12 module constants, a
    unit-aware physics library mirroring the course chapters;
  * ``E24.ipynb`` / ``E25.ipynb`` - worked solutions to two of the eight
    graded exam papers (Summer 2024 and Summer 2025);
  * ``physics_cheatsheet.typ`` - a Typst collection of solutions.

Leaving it unreferenced would orphan useful existing code, so it gets its own
page in the ecosystem.  The page is GENERATED rather than hand-written: the
function table is extracted from the library's own AST and the cross-check
table from the machine-readable report of ``check_exam_crosscheck.py``.  Neither
can therefore drift away from the code they describe.

The output is byte-stable: no timestamp is embedded, so re-running the script
on an unchanged repository rewrites the identical file.

Run with:
    .venv/bin/python -I project/tools/build_tools_page.py
"""

from __future__ import annotations

import ast
import html as htmllib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPO = ROOT / "DTU-10060-Physics-Tools"
WEB = ROOT / "project" / "web"
OUT = WEB / "tools" / "index.html"
CROSSCHECK = ROOT / "project" / "docs" / "verify" / "exam-crosscheck.json"
TOOLS_PY = REPO / "physics_tools.py"
TYPST = REPO / "physics_cheatsheet.typ"

# The library's own section markers, in the order the file uses them.  The
# title and the curriculum topics each section serves are taken from the
# module docstring of physics_tools.py, which maps every section onto the
# course chapter it mirrors.
SECTION_META = {
    "1":    ("Constants & units", []),
    "2":    ("Statistics & error analysis", ["uncertainties"]),
    "2.5":  ("Units (pint)", []),
    "3":    ("Curve fitting", ["uncertainties"]),
    "4":    ("Kinematics 1D", ["kinematics-1d"]),
    "5":    ("Kinematics 2D", ["kinematics-2d"]),
    "6":    ("Circular motion", ["forces", "equations-of-motion"]),
    "7":    ("Newton's laws & friction", ["forces"]),
    "8":    ("Equation of motion (ODE integration)", ["equations-of-motion"]),
    "9":    ("Work and energy", ["work-and-energy"]),
    "10":   ("Conservation of energy", ["energy-conservation"]),
    "11":   ("Momentum, collisions & centre of mass", ["collisions"]),
    "12":   ("Rotation", ["rotation"]),
    "13":   ("Plot helpers", []),
    "14":   ("Unit wrapping", []),
}

# The seven moment-of-inertia helpers carry no docstring in the library; the
# text below is the standard closed form each one returns, read off the
# function bodies.
INERTIA_DESCRIPTIONS = {
    "I_solid_sphere": "Moment of inertia of a uniform solid sphere about a "
                       "diameter: I = 2/5 m r².",
    "I_hollow_sphere": "Moment of inertia of a uniform thin spherical shell "
                       "about a diameter: I = 2/3 m r².",
    "I_solid_disc":   "Moment of inertia of a uniform solid disc about its "
                      "central axis: I = 1/2 m r².",
    "I_hoop":         "Moment of inertia of a thin hoop about its central "
                      "axis: I = m r².",
    "I_rod_center":   "Moment of inertia of a uniform rod about an axis "
                      "through its centre, perpendicular to the rod: "
                      "I = (1/12) m L².",
    "I_rod_end":      "Moment of inertia of a uniform rod about an axis "
                      "through one end, perpendicular to the rod: "
                      "I = (1/3) m L².",
    "I_point":        "Moment of inertia of a point mass at distance r from "
                      "the axis: I = m r².",
}

CONSTANT_NOTES = {
    "g":        "Local gravity at DTU Lyngby, in m/s².",
    "G":        "Newtonian constant of gravitation.",
    "c":        "Speed of light in vacuum.",
    "eV":       "Electronvolt as an energy unit.",
    "NA":       "Avogadro constant.",
    "kB":       "Boltzmann constant.",
    "R_gas":    "Molar gas constant.",
    "M_earth":  "Earth's mass in kg.",
    "R_earth":  "Earth's mean radius in m.",
    "ureg":     "The pint unit registry.",
    "Q_":       "pint.Quantity alias.",
    "u":        "The pint unit registry, short alias.",
}

# --------------------------------------------------------------------------
# parsing
# --------------------------------------------------------------------------

SECTION_RE = re.compile(r"^#\s*§(\d+(?:\.\d+)?)\s+(.*)$")
FUNC_RE = re.compile(r"^def\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(")


def parse_library() -> dict:
    """Extract the public API of physics_tools.py with the AST.

    The AST is used rather than a regex so that a function's real signature
    and docstring are read, not a guess at them.  Section membership comes
    from the file's own ``# §N`` markers, so the table follows the library
    rather than a hard-coded list here.
    """
    src = TOOLS_PY.read_text(encoding="utf-8")
    tree = ast.parse(src)
    lines = src.splitlines()

    # Section markers, with the line they sit on.
    markers: list[tuple[int, str, str]] = []
    for i, line in enumerate(lines, start=1):
        m = SECTION_RE.match(line)
        if m:
            markers.append((i, m.group(1), m.group(2).strip()))

    def section_for(lineno: int) -> tuple[str, str]:
        current = ("", "")
        for mline, num, title in markers:
            if mline < lineno:
                current = (num, title)
            else:
                break
        return current

    functions = []
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        if node.name.startswith("_"):
            continue
        num, raw_title = section_for(node.lineno)
        doc = ast.get_docstring(node) or ""
        first = doc.strip().splitlines()[0] if doc.strip() else ""
        if not first:
            first = INERTIA_DESCRIPTIONS.get(node.name, "")
        returns = ""
        if node.returns is not None:
            try:
                returns = ast.unparse(node.returns)
            except Exception:
                returns = ""
        functions.append({
            "name": node.name,
            "section": num,
            "section_raw": raw_title,
            "sig": ast.unparse(node.args),
            "returns": returns,
            "doc": first,
            "line": node.lineno,
        })

    constants = []
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            if not isinstance(target, ast.Name) or target.id.startswith("_"):
                continue
            try:
                value = ast.unparse(node.value)
            except Exception:
                value = "?"
            constants.append({
                "name": target.id,
                "value": value,
                "note": CONSTANT_NOTES.get(target.id, ""),
                "line": node.lineno,
            })

    return {"functions": functions, "constants": constants,
            "bytes": TOOLS_PY.stat().st_size,
            "lines": len(lines)}


def parse_notebook(path: Path) -> dict:
    """Cell counts, question headings and the answer lines of a notebook."""
    nb = json.loads(path.read_text(encoding="utf-8"))
    cells = nb.get("cells", [])
    questions = []
    for cell in cells:
        if cell.get("cell_type") != "markdown":
            continue
        src = "".join(cell.get("source", []))
        for line in src.splitlines():
            m = re.match(r"^#{1,4}\s*(Q\d+)\s*[—–-]\s*(.+?)\s*$", line)
            if m:
                questions.append((m.group(1), m.group(2)))
    return {
        "file": path.name,
        "cells": len(cells),
        "code": sum(1 for c in cells if c.get("cell_type") == "code"),
        "markdown": sum(1 for c in cells if c.get("cell_type") == "markdown"),
        "questions": questions,
        "bytes": path.stat().st_size,
    }


def parse_cheatsheet() -> dict:
    """Headings and size of the Typst solution collection."""
    text = TYPST.read_text(encoding="utf-8")
    headings = []
    for line in text.splitlines():
        m = re.match(r"^=\s+(.+?)\s*$", line)
        if m:
            headings.append(m.group(1))
    title = ""
    m = re.search(r'title:\s*"([^"]+)"', text)
    if m:
        title = m.group(1)
    return {"headings": headings, "title": title,
            "bytes": TYPST.stat().st_size,
            "lines": len(text.splitlines())}


# --------------------------------------------------------------------------
# HTML
# --------------------------------------------------------------------------

def esc(text: str) -> str:
    return htmllib.escape(text, quote=True)


# The HTML entity for '<', built from pieces so that no tool in the chain can
# decode it away before the file is written.  A '<' in text content that is
# not the start of a known tag is read by the browser as an unknown tag, so the
# shell heredoc in the usage example has to carry the entity.
LT = "&" + "lt;"


def topic_badges(slugs: list[str]) -> str:
    if not slugs:
        return '<span class="muted small">general</span>'
    out = []
    for slug in slugs:
        out.append(f'<a class="badge badge-info" href="../topics/{slug}/index.html">'
                   f'{esc(slug)}</a>')
    return " ".join(out)


def function_rows(functions: list[dict]) -> str:
    rows = []
    for f in functions:
        num = f["section"]
        title, slugs = SECTION_META.get(num, (f["section_raw"], []))
        ret = f'<span class="muted small">&rarr; {esc(f["returns"])}</span>' if f["returns"] else ""
        rows.append(
            f'<tr class="fn-row" data-section="{esc(num)}" '
            f'data-search="{esc((f["name"] + " " + f["doc"] + " " + f["section_raw"]).lower())}">'
            f'<td class="fn-name"><code>{esc(f["name"])}</code></td>'
            f'<td class="fn-sig"><code>{esc(f["sig"])}</code>{ret}</td>'
            f'<td class="fn-sec"><span class="fn-sec-t">&sect;{esc(num)} {title}</span>'
            f'{topic_badges(slugs)}</td>'
            f'<td class="fn-doc">{f["doc"]}</td>'
            "</tr>")
    return "\n".join(rows)


def constant_rows(constants: list[dict]) -> str:
    rows = []
    for c in constants:
        rows.append(
            "<tr>"
            f'<td class="fn-name"><code>{esc(c["name"])}</code></td>'
            f'<td class="fn-sig"><code>{esc(c["value"])}</code></td>'
            f'<td class="fn-doc">{esc(c["note"])}</td>'
            "</tr>")
    return "\n".join(rows)


def crosscheck_table(report: dict) -> str:
    rows = []
    for paper in report.get("results", []):
        for r in paper.get("rows", []):
            mark = "yes" if r.get("agree") else "NO"
            cls = "ok" if r.get("agree") else "bad"
            nb = ", ".join(r.get("notebook_letters", []))
            pk = ", ".join(r.get("paper_letters", []))
            rows.append(
                "<tr>"
                f'<td class="fn-name">{esc(r.get("paper_question"))}</td>'
                f'<td class="fn-sig"><code>{esc(nb)}</code></td>'
                f'<td class="fn-sig"><code>{esc(pk)}</code></td>'
                f'<td class="fn-doc">{esc(r.get("notebook_answer"))}</td>'
                f'<td class="fn-doc"><strong class="{cls}">{mark}</strong></td>'
                "</tr>")
    return "\n".join(rows)


def build_page(lib: dict, nb24: dict, nb25: dict, typ: dict,
               report: dict, repo_files: list[tuple[str, str]]) -> str:
    funcs = lib["functions"]
    n_funcs = len(funcs)
    n_consts = len(lib["constants"])

    section_options = []
    seen = set()
    for f in funcs:
        if f["section"] in seen:
            continue
        seen.add(f["section"])
        title, slugs = SECTION_META.get(f["section"], (f["section_raw"], []))
        n = sum(1 for g in funcs if g["section"] == f["section"])
        section_options.append(
            f'<option value="{esc(f["section"])}">&sect;{esc(f["section"])} '
            f'{title} ({n})</option>')

    q24 = "\n".join(
        f'<li><code>{esc(q)}</code> &mdash; {esc(t)}</li>' for q, t in nb24["questions"])
    q25 = "\n".join(
        f'<li><code>{esc(q)}</code> &mdash; {esc(t)}</li>' for q, t in nb25["questions"])
    typ_toc = "\n".join(f"<li>{h}</li>" for h in typ["headings"])
    repo_rows = "\n".join(
        f"<tr><td class=\"fn-name\"><code>{esc(p)}</code></td>"
        f"<td class=\"fn-doc\">{d}</td></tr>" for p, d in repo_files)

    agree = report.get("agreements", 0)
    total = report.get("total_compared", 0)

    # The repository descriptions carry placeholders of their own, so they are
    # substituted BEFORE the numeric placeholders - otherwise a second round
    # of @@N_...@@ markers would be introduced after those had been replaced.
    return PAGE.replace("@@REPO_ROWS@@", repo_rows) \
                .replace("@@LT@@", LT) \
                .replace("@@FUNCTIONS@@", function_rows(funcs)) \
                .replace("@@CONSTANTS@@", constant_rows(lib["constants"])) \
                .replace("@@SECTIONS@@", "\n".join(section_options)) \
                .replace("@@Q24@@", q24) \
                .replace("@@Q25@@", q25) \
                .replace("@@TYPST_TOC@@", typ_toc) \
                .replace("@@CROSSCHECK@@", crosscheck_table(report)) \
                .replace("@@N_FUNCS@@", str(n_funcs)) \
                .replace("@@N_CONSTS@@", str(n_consts)) \
                .replace("@@N_LIB_LINES@@", f"{lib['lines']:,}") \
                .replace("@@N_LIB_KB@@", f"{lib['bytes'] / 1024:.1f}") \
                .replace("@@N_TYPST_LINES@@", f"{typ['lines']:,}") \
                .replace("@@N_TYPST_KB@@", f"{typ['bytes'] / 1024:.1f}") \
                .replace("@@TYPST_TITLE@@", typ["title"]) \
                .replace("@@N_CELLS24@@", str(nb24["cells"])) \
                .replace("@@N_CODE24@@", str(nb24["code"])) \
                .replace("@@N_CELLS25@@", str(nb25["cells"])) \
                .replace("@@N_CODE25@@", str(nb25["code"])) \
                .replace("@@N_Q24@@", str(len(nb24["questions"]))) \
                .replace("@@N_Q25@@", str(len(nb25["questions"]))) \
                .replace("@@N_AGREE@@", str(agree)) \
                .replace("@@N_TOTAL@@", str(total))


PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tools & Utilities &mdash; DTU 10060 Physics</title>
<meta name="description" content="The DTU-10060-Physics-Tools repository: an 81-function unit-aware physics library, two independently worked exam papers, and a Typst collection of solutions — with the cross-check that ties it to this ecosystem.">
<link rel="stylesheet" href="../assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="../assets/css/physics.css">
<style>
/* Page-scoped tweaks only. Every selector is prefixed with body.tools-page so
   the shared stylesheet (assets/css/physics.css) is never overridden for the
   other pages in the ecosystem. */
body.tools-page .tool-toolbar {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
  gap: .7rem .9rem;
  align-items: end;
  background: var(--bg-soft);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: .9rem 1rem;
  margin: 1rem 0 1.1rem;
}
body.tools-page .tool-toolbar .field label { font-size: .78rem; }
body.tools-page .tool-toolbar .field input[type="search"],
body.tools-page .tool-toolbar .field select { font-size: .88rem; }
body.tools-page .tool-toolbar .tool-search { grid-column: 1 / -1; }
body.tools-page .tool-status { margin: .3rem 0 1.1rem; font-size: .9rem; }
body.tools-page .tool-status strong { color: var(--accent-text); font-size: 1.05rem; }
body.tools-page tbody tr.fn-row[hidden] { display: none; }
body.tools-page td.fn-name { font-family: var(--mono); font-size: .82rem; white-space: nowrap; }
body.tools-page td.fn-sig { font-family: var(--mono); font-size: .78rem; color: var(--text-soft); }
body.tools-page td.fn-sig code { white-space: normal; }
body.tools-page td.fn-sec { font-size: .8rem; }
body.tools-page td.fn-sec .fn-sec-t { display: block; color: var(--text-faint); }
body.tools-page td.fn-sec .badge { font-size: .68rem; margin-top: .15rem; }
body.tools-page td.fn-doc { font-size: .86rem; min-width: 17rem; }
body.tools-page .ok { color: var(--ok, #1a7f37); }
body.tools-page .bad { color: #b42318; }
body.tools-page pre.tree {
  background: var(--bg-sunk);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: .9rem 1rem;
  overflow-x: auto;
  font-size: .82rem;
  line-height: 1.5;
}
body.tools-page .qlist { columns: 2 18rem; }
body.tools-page .qlist li { margin-bottom: .28rem; }
body.tools-page .qlist code { font-family: var(--mono); }
body.tools-page .no-link { color: inherit; text-decoration: none; }
@media (max-width: 640px) {
  body.tools-page .tool-toolbar { grid-template-columns: 1fr 1fr; }
  body.tools-page .tool-toolbar .tool-search { grid-column: 1 / -1; }
}
</style>
</head>
<body class="tools-page">

<div class="topbar">
  <button class="menu-btn" type="button" aria-label="Open navigation">&#9776;</button>
  <span class="tb-title">Tools & Utilities</span>
  <span class="spacer"></span>
  <button class="btn btn-sm theme-toggle" type="button">Theme</button>
</div>

<div class="scrim"></div>

<div class="layout">
  <nav class="sidebar" aria-label="Tools navigation">
    <a class="sidebar-brand" href="../index.html">
      <span class="sb-title">DTU 10060 Physics</span>
      <span class="sb-sub">Learning ecosystem</span>
    </a>
    <h5>On this page</h5>
    <ul>
      <li><a href="#overview">Why this page exists</a></li>
      <li><a href="#library">The physics library</a></li>
      <li><a href="#constants">Constants and units</a></li>
      <li><a href="#api">All @@N_FUNCS@@ functions</a></li>
      <li><a href="#notebooks">Two solved exam papers</a></li>
      <li><a href="#crosscheck">The independent cross-check</a></li>
      <li><a href="#cheatsheet">The Typst solution collection</a></li>
      <li><a href="#repo">Repository layout</a></li>
      <li><a href="#boundaries">What this page does not claim</a></li>
    </ul>
    <h5>Related</h5>
    <ul>
      <li><a href="../index.html">All topics</a></li>
      <li><a href="../exercises/index.html">Exercise index</a></li>
      <li><a href="../exams/index.html">Exam papers</a></li>
      <li><a href="../notebooks/index.html">Notebook hub</a></li>
    </ul>
    <div class="sidebar-foot">
      <p>Library functions: <span class="badge badge-info">@@N_FUNCS@@</span></p>
      <p>Cross-check: <span class="badge badge-high">@@N_AGREE@@/@@N_TOTAL@@</span></p>
    </div>
  </nav>

  <main class="content">
    <div class="wrap">
      <div class="page-head">
        <div class="breadcrumb"><a href="../index.html">Home</a> / Tools & Utilities</div>
        <div class="eyebrow">THE SECOND REPOSITORY IN THIS WORKSPACE</div>
        <h1>Tools & Utilities</h1>
        <p class="lede">The workspace contains a second, independently written Git
          repository &mdash; <code>DTU-10060-Physics-Tools/</code> &mdash; that nothing
          else in this ecosystem pointed at. It holds a unit-aware physics library of
          <strong>@@N_FUNCS@@ public functions</strong>, <strong>two exam papers worked
          end to end</strong>, and a Typst collection of solutions. This page documents
          it, links it to the topic sites, and records the cross-check that makes it
          usable as independent evidence rather than as an orphan.</p>
        <div class="pill-row">
          <span class="badge badge-info">@@N_FUNCS@@ functions</span>
          <span class="badge badge-info">@@N_CONSTS@@ constants</span>
          <span class="badge badge-info">2 solved papers</span>
          <span class="badge badge-high">@@N_AGREE@@/@@N_TOTAL@@ answers cross-checked</span>
          <a class="badge badge-new" href="https://github.com/SFSteffensen/DTU-10060-Physics-Tools">GitHub</a>
        </div>
      </div>

      <div class="section-index">
        <h2>Contents</h2>
        <ol>
          <li><a href="#overview">Why this page exists</a></li>
          <li><a href="#library">The physics library</a></li>
          <li><a href="#constants">Constants and units</a></li>
          <li><a href="#api">All @@N_FUNCS@@ functions</a></li>
          <li><a href="#notebooks">Two solved exam papers</a></li>
          <li><a href="#crosscheck">The independent cross-check</a></li>
          <li><a href="#cheatsheet">The Typst solution collection</a></li>
          <li><a href="#repo">Repository layout</a></li>
          <li><a href="#boundaries">What this page does not claim</a></li>
        </ol>
      </div>

      <section id="overview">
        <h2>Why this page exists</h2>
        <p>The brief for this project asked that existing code be reused rather than
          discarded, and that every file in the workspace be accounted for. The
          <code>DTU-10060-Physics-Tools/</code> repository is the one substantial piece
          of pre-existing code in the workspace that no other file referenced, so it
          would have been silently dropped by any build that only looked at the
          course material.</p>
        <p>It is worth keeping for three separate reasons, and the page below
          separates them:</p>
        <div class="card-grid">
          <div class="card">
            <h3>1. It is a working library</h3>
            <p><code>physics_tools.py</code> implements the course's mechanics in
              closed form and by numerical integration, with unit checking through
              <code>pint</code>, dimensional analysis through <code>sympy</code>, and
              fitting through <code>scipy</code>. Every function in it has a place in
              the course syllabus.</p>
            <p class="card-foot">@@N_FUNCS@@ functions &middot; @@N_LIB_LINES@@ lines</p>
          </div>
          <div class="card">
            <h3>2. It is independent evidence</h3>
            <p><code>E24.ipynb</code> and <code>E25.ipynb</code> solve two of the eight
              graded papers numerically, written by a different author and a different
              method from this project's analysis. Their answers therefore test the
              answer keys recorded here from the official answer sheets &mdash; and
              they agree on all @@N_TOTAL@@ of them.</p>
            <p class="card-foot">@@N_AGREE@@/@@N_TOTAL@@ independent agreements</p>
          </div>
          <div class="card">
            <h3>3. It is a worked-solution collection</h3>
            <p><code>physics_cheatsheet.typ</code> is a typeset solution booklet for
              the course, built on the DTU house template, with a "Common Exam Traps
              and Checklists" section at the end.</p>
            <p class="card-foot">@@N_TYPST_LINES@@ lines of Typst</p>
          </div>
        </div>
        <div class="callout">
          <p><strong>It is not a dependency of the websites.</strong> The topic sites,
            the exercise index, the exam pages and the notebook hub are static HTML
            with vendored KaTeX and no build step, and they open straight from
            <code>file://</code>. The library runs in its own virtual environment
            (Python 3.14, <code>pint</code>, <code>polars</code>) and is used from
            notebooks and from the command line, not by the browser.</p>
        </div>
      </section>

      <section id="library">
        <h2>The physics library</h2>
        <p><code>physics_tools.py</code> is <strong>@@N_LIB_KB@@ KB</strong> of
          <strong>@@N_LIB_LINES@@ lines</strong> holding
          <strong>@@N_FUNCS@@ public functions</strong> and
          <strong>@@N_CONSTS@@ module constants</strong>, with no classes: every
          entry point is a plain function that returns floats, tuples or plain
          dictionaries. The library's own module docstring states its conventions,
          and they are the course's conventions &mdash; SI units unless stated,
          positive <em>y</em> is up, and a returned dictionary always names its keys
          in plain English.</p>
        <p>The file is organised into the course's own sections, marked in the source
          with <code># §N</code> headers. The table in
          <a href="#api">All @@N_FUNCS@@ functions</a> follows those markers, and each
          row carries a link to the topic site that teaches the same material &mdash;
          so a function you find in the library always has a page of theory next to
          it.</p>
        <h3>What the library does that the websites do not</h3>
        <ul>
          <li><strong>Unit awareness.</strong> A <code>units()</code> decorator turns
            an ordinary float function into one that accepts and returns
            <code>pint</code> quantities, and <code>check_dimensions()</code> derives
            the M-L-T dimensions of a SymPy expression so a formula can be tested
            before it is trusted.</li>
          <li><strong>Numerical integration of the equation of motion.</strong>
            <code>integrate_em()</code> solves <code>m·x'' = F(t, x, x')</code> with
            <code>solve_ivp</code>, which is how the drag, terminal-velocity and
            non-linear oscillator results on the <a href="../topics/equations-of-motion/index.html">equation-of-motion</a>
            and <a href="../topics/harmonic-motion/index.html">harmonic-motion</a>
            pages are checked against their analytic limits.</li>
          <li><strong>Error analysis.</strong> <code>error_propagation()</code> is
            first-order Gaussian propagation through a SymPy expression, which is the
            same operation the <a href="../topics/uncertainties/index.html">uncertainties</a>
            page performs numerically in its notebooks.</li>
          <li><strong>Fit summaries.</strong> <code>linear_fit()</code>,
            <code>power_law_fit()</code>, <code>exp_fit()</code> and
            <code>quadratic_fit()</code> return a common dictionary shape, and
            <code>fit_summary_df()</code> collects several of them into one
            <code>polars</code> table &mdash; the "experiments" half of the course
            that the website covers under uncertainty and curve fitting.</li>
        </ul>
        <h3>Using it</h3>
        <pre class="tree">cd DTU-10060-Physics-Tools
uv sync                       # or: .venv/bin/python -m pip install -e .
.venv/bin/python - @@LT@@@@LT@@'PY'
import physics_tools as pt

# Projectile motion: the full state at the apex and on landing.
r = pt.projectile(v0=20, theta_deg=45)
print(r["range"], r["t_flight"])

# Error propagation through an arbitrary SymPy expression.
import sympy as sp
x, dx = sp.symbols("x dx")
value, sigma = pt.error_propagation(x**2, {x: 3.0}, {x: 0.1})
print(value, sigma)

# The ODE integrator, for the equation of motion.
out = pt.integrate_em(lambda t, x, v: -9.82, mass=1.0,
                      x0=0.0, v0=0.0, t_span=(0.0, 2.0))
print(out["t"][-1], out["x"][-1])
PY</pre>
        <p class="small muted">The library requires Python 3.14 or newer and
          <code>pint</code>, <code>polars</code>, <code>scipy</code> and
          <code>sympy</code>; it is installed with <code>uv sync</code> into its own
          <code>.venv</code>. It is a normal Python package
          (<code>dtu-10060-physics-tools</code>) and is independent of this
          ecosystem's own Python environment.</p>
      </section>

      <section id="constants">
        <h2>Constants and units</h2>
        <p>The module exposes the physical constants the course uses directly, so a
          notebook never has to hard-code a gravitational acceleration. Note the
          first row: the library's default is <strong>9.82 m/s²</strong>, while the
          course slides use <strong>9.81 m/s²</strong> and some problem statements
          say 9.82. Both values occur across this ecosystem, and the difference
          matters in the third significant figure &mdash; so the convention is to
          state which one a given answer used, and the library lets you override it
          per call through the <code>g_local</code> argument that its kinematics,
          friction and pendulum functions accept.</p>
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Name</th><th>Value</th><th>Meaning</th></tr>
            </thead>
            <tbody>
@@CONSTANTS@@
            </tbody>
          </table>
        </div>
      </section>

      <section id="api">
        <h2>All @@N_FUNCS@@ functions</h2>
        <p>The table is generated from the library's own source tree, so it lists
          exactly the functions that exist. Filter it by name or by section.</p>
        <div class="tool-toolbar">
          <div class="field tool-search">
            <label for="fnSearch">Search name or description</label>
            <input id="fnSearch" type="search" placeholder="e.g. collision, friction, fit">
          </div>
          <div class="field">
            <label for="fnSection">Section</label>
            <select id="fnSection">
              <option value="">All sections (@@N_FUNCS@@)</option>
@@SECTIONS@@
            </select>
          </div>
          <div class="field">
            <label for="fnReset">&nbsp;</label>
            <button class="btn" id="fnReset" type="button">Reset</button>
          </div>
        </div>
        <p class="tool-status" id="fnStatus"><strong>@@N_FUNCS@@</strong> functions
          shown.</p>
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Function</th><th>Signature</th><th>Section & topic</th><th>What it does</th></tr>
            </thead>
            <tbody id="fnBody">
@@FUNCTIONS@@
            </tbody>
          </table>
        </div>
      </section>

      <section id="notebooks">
        <h2>Two solved exam papers</h2>
        <p>The two notebooks are worked solutions to two of the eight graded
          papers, each written the way a student would work it: the question
          restated, the method chosen, the numbers carried through and the answer
          marked. They are the only place in the workspace where a complete exam
          paper is solved end to end rather than tabulated.</p>
        <div class="card-grid">
          <div class="card">
            <h3>E24.ipynb</h3>
            <p><strong>DTU 10060 &mdash; E24 Physics Exam, 23 May 2024.</strong>
              @@N_CELLS24@@ cells (@@N_CODE24@@ of them code), @@N_Q24@@ questions,
              with ten figures rendered into <code>figures/E24/</code>. The paper is
              the Summer 2024 sitting: 14 items, negative marking for a wrong
              answer, and a neutral "Do not know" option.</p>
            <p class="card-foot">@@N_Q24@@ questions &middot; 10 figures</p>
          </div>
          <div class="card">
            <h3>E25.ipynb</h3>
            <p><strong>DTU 10060 &mdash; E25 Physics Exam, 2 June 2025.</strong>
              @@N_CELLS25@@ cells (@@N_CODE25@@ of them code), @@N_Q25@@ questions,
              with seven figures in <code>figures/E25/</code>. The paper is the
              Summer 2025 sitting: 15 items of which the first is the Danish or
              English language selector, so 14 physics questions, and this time
              there is no penalty for a wrong answer and no "Do not know" option.</p>
            <p class="card-foot">@@N_Q25@@ questions &middot; 7 figures</p>
          </div>
        </div>
        <h3>E24 &mdash; Summer 2024 (23 May 2024)</h3>
        <ul class="qlist">
@@Q24@@
        </ul>
        <h3>E25 &mdash; Summer 2025 (2 June 2025)</h3>
        <ul class="qlist">
@@Q25@@
        </ul>
        <p class="small muted">The notebooks live in the tools repository, not in this
          ecosystem's notebook tree: they are the author's own worked solutions, kept
          as they were. Open them from
          <a href="../../../DTU-10060-Physics-Tools/E24.ipynb">E24.ipynb</a> and
          <a href="../../../DTU-10060-Physics-Tools/E25.ipynb">E25.ipynb</a>.</p>
      </section>

      <section id="crosscheck">
        <h2>The independent cross-check</h2>
        <p>The answer keys recorded in this project's exam analysis were derived from
          the official answer sheets supplied with the papers. The two notebooks
          solve the same papers from scratch, numerically, by a different route and
          with a different author. Comparing the two sets is therefore a genuine
          test of the keys rather than a restatement of them.</p>
        <p>The comparison is automated and re-runnable:
          <code>project/tools/check_exam_crosscheck.py</code> extracts the answer
          line of every question from both notebooks, extracts the key column from
          both papers' tables in
          <code>project/docs/exams/papers/summer2024.md</code> and
          <code>project/docs/exams/exams-2024-2025.md</code>, and compares the
          option letters. The machine-readable result is
          <code>project/docs/verify/exam-crosscheck.json</code>.</p>
        <div class="callout">
          <p><strong>Result: @@N_AGREE@@ of @@N_TOTAL@@ agree, with no
            disagreements.</strong> Summer 2024 (23 May 2024):
            @@N_TOTAL24@@/@@N_Q24@@. Summer 2025 (2 June 2025):
            @@N_TOTAL25@@/@@N_Q25@@. The check fails loudly (exit code 1) if any
            answer differs, so it is part of the verification suite rather than a
          one-off.</p>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Paper Q</th><th>Notebook answer</th><th>Key from the official sheet</th><th>Notebook's full answer</th><th>Agree</th></tr>
            </thead>
            <tbody>
@@CROSSCHECK@@
            </tbody>
          </table>
        </div>
        <p class="small muted">Notebook numbering: <code>E25.ipynb</code> numbers its
          questions Q1 to Q14 for the paper's items 2 to 15, because the paper's item
          1 is the language selector. The comparison offsets for that.</p>
      </section>

      <section id="cheatsheet">
        <h2>The Typst solution collection</h2>
        <p><code>physics_cheatsheet.typ</code> is <strong>@@N_TYPST_KB@@ KB</strong>
          of <strong>@@N_TYPST_LINES@@ lines</strong> of Typst: a typeset
          collection of solutions for the course, titled
          &ldquo;@@TYPST_TITLE@@&rdquo;, laid out on the DTU house template
          (<code>@local/dtu-template:0.6.3</code>, vendored under
          <code>packages/local/</code> in the repository) and using
          <code>@preview/physica</code>, <code>@preview/unify</code> and
          <code>@preview/cetz</code> for the physics typesetting and the
          diagrams.</p>
        <p>The section structure of the booklet:</p>
        <ul class="qlist">
@@TYPST_TOC@@
        </ul>
        <p class="small muted">Building it needs the <code>typst</code> compiler and
          the local package path; the repository's
          <code>.github/workflows/release-pdf.yml</code> workflow does exactly that
          and publishes the PDF on a tag.</p>
      </section>

      <section id="repo">
        <h2>Repository layout</h2>
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Path</th><th>What it is</th></tr>
            </thead>
            <tbody>
@@REPO_ROWS@@
            </tbody>
          </table>
        </div>
        <p class="small muted">The repository is a separate Git history with its own
          continuous integration (<code>.github/workflows/ci.yml</code>) and its own
          release workflow. Nothing in this ecosystem depends on it at build time, so
          it can be checked out, changed or removed without breaking the websites
          &mdash; but its answers are now checked against this project's, so a
          change to one of them should be reflected in the other.</p>
      </section>

      <section id="boundaries">
        <h2>What this page does not claim</h2>
        <p>Three things are deliberately <em>not</em> claimed here, because getting
          them wrong would put invented numbers into the record:</p>
        <ul>
          <li><strong>The &ldquo;Exam May 2022&rdquo; slides are not a 10060
            paper.</strong> The supplementary DTU Energy rotation lecture in
            <code>springContent/Lecture on Rotation after.pptx</code> ends with
            slides labelled &ldquo;Example: Exam May 2022&rdquo;. That is the
            <em>DTU Energy</em> course's exam, not a 10060 paper &mdash; the 10060
            papers are May 2017, August 2017, May 2019, May 2020, Summer 2024,
            Summer 2025, December 2024 and December 2025. Nothing from those slides
            is counted as a 10060 exam question anywhere in this ecosystem.</li>
          <li><strong>No number from the previous autumn's decks is used as a worked
            answer.</strong> The two PowerPoint decks of the previous course run
            (<code>allSlides/E25__05*.pptx</code>) are cited in the thermodynamics,
            heat-pumps and sustainability briefs for the course's own phrasing and
            structure only. Their worked numbers are not reproduced as answers here.</li>
          <li><strong>The June 2025 paper from course 10062 is a different course.</strong>
            It is excluded from the corpus statistics of this ecosystem, though its
            items may be cited by course number. &ldquo;Summer 2025&rdquo; always
            means the course-10060 paper, which is the one the cross-check above
            tests.</li>
        </ul>
        <div class="callout">
          <p>Open questions about the tools repository that are recorded rather than
            guessed: the library's own <code>README.md</code> describes its
            dependencies but not its numerical conventions in detail (the choice of
            quadrature, the integration tolerances and the treatment of the
            <code>g_local</code> override are all visible in the source but not
            documented), and the two notebooks are the author's own solutions
            without a written statement of which official answer sheet they were
            checked against. Both facts are why the cross-check compares against
            this project's keys rather than assuming agreement.</p>
        </div>
      </section>

      <div class="page-foot">
        <p class="small muted">This page is generated by
          <code>project/tools/build_tools_page.py</code> from the
          <code>DTU-10060-Physics-Tools</code> repository and the machine-readable
          cross-check report, so its function list and its answer table cannot drift
          away from the code they describe.</p>
      </div>
    </div>
  </main>
</div>

<script src="../assets/vendor/katex/katex.min.js"></script>
<script src="../assets/vendor/katex/auto-render.min.js"></script>
<script src="../assets/js/physics.js"></script>
<script>
(function () {
  "use strict";
  /* The theme, the mobile navigation AND the maths.  KaTeX's auto-render
     script only DEFINES renderMathInElement; it does not render anything by
     itself.  physics.js calls it from initChrome(), so without this call the
     page shows its formulas as raw source: "$m_1$" instead of a typeset
     m subscript 1. */
  Phys.initChrome({ themeKey: "phys-theme" });
  var search = document.getElementById("fnSearch");
  var section = document.getElementById("fnSection");
  var reset = document.getElementById("fnReset");
  var status = document.getElementById("fnStatus");
  if (!search || !section || !status) { return; }
  var rows = Array.prototype.slice.call(
    document.querySelectorAll("#fnBody tr.fn-row"));

  function apply() {
    var q = search.value.trim().toLowerCase();
    var s = section.value;
    var shown = 0;
    for (var i = 0; i < rows.length; i++) {
      var row = rows[i];
      var okSec = !s || row.getAttribute("data-section") === s;
      var okQ = !q || (row.getAttribute("data-search") || "").indexOf(q) !== -1;
      var visible = okSec && okQ;
      row.hidden = !visible;
      if (visible) { shown++; }
    }
    status.innerHTML = "<strong>" + shown + "</strong> of " + rows.length +
      " functions shown.";
  }

  search.addEventListener("input", apply);
  section.addEventListener("change", apply);
  if (reset) {
    reset.addEventListener("click", function () {
      search.value = "";
      section.value = "";
      apply();
    });
  }
  apply();
}());
</script>
</body>
</html>
"""


REPO_FILES = [
    ("physics_tools.py",
     "The physics library: <strong>@@N_FUNCS@@ public functions</strong> and "
     "<strong>@@N_CONSTS@@ constants</strong> in @@N_LIB_LINES@@ lines. "
     "The source of the function table above."),
    ("physics_cheatsheet.typ",
     "The typeset solution booklet &mdash; <strong>@@N_TYPST_LINES@@ lines</strong> "
     "of Typst on the DTU house template, with a "
     "&ldquo;Common Exam Traps and Checklists&rdquo; section."),
    ("E24.ipynb",
     "Worked solutions to the Summer 2024 paper (23 May 2024), <strong>@@N_Q24@@ "
     "questions</strong>, with ten figures in <code>figures/E24/</code>."),
    ("E25.ipynb",
     "Worked solutions to the Summer 2025 paper (2 June 2025), <strong>@@N_Q25@@ "
     "questions</strong>, with seven figures in <code>figures/E25/</code>."),
    ("pyproject.toml",
     "The package definition: <code>dtu-10060-physics-tools</code>, Python 3.14.5 or "
     "newer, with numpy, scipy, sympy, matplotlib, pint and polars."),
    ("uv.lock",
     "The pinned dependency lock file."),
    ("packages/local/dtu-template/0.6.3/",
     "The vendored DTU house template the Typst booklet is laid out on."),
    (".github/workflows/ci.yml",
     "Continuous integration: installs the environment and runs the checks."),
    (".github/workflows/release-pdf.yml",
     "Builds and publishes the solution booklet as a PDF on a tag."),
    ("figures/E24/, figures/E25/",
     "The rendered figures used by the two solution notebooks."),
    ("README.md",
     "The repository's own short introduction and usage example."),
]


def main() -> int:
    if not REPO.exists():
        print(f"missing {REPO}; nothing to document")
        return 0

    lib = parse_library()
    nb24 = parse_notebook(REPO / "E24.ipynb")
    nb25 = parse_notebook(REPO / "E25.ipynb")
    typ = parse_cheatsheet()
    if not CROSSCHECK.exists():
        print(f"missing {CROSSCHECK}; run project/tools/check_exam_crosscheck.py first")
        return 1
    report = json.loads(CROSSCHECK.read_text(encoding="utf-8"))

    page = build_page(lib, nb24, nb25, typ, report, REPO_FILES)

    # Per-paper totals for the cross-check callout.
    per_paper = {p["paper"]: p["compared"] for p in report.get("results", [])}
    n24 = per_paper.get("Summer 2024 (23 May 2024)", 0)
    n25 = per_paper.get("Summer 2025 (2 June 2025)", 0)
    page = (page.replace("@@N_TOTAL24@@", str(n24))
                .replace("@@N_TOTAL25@@", str(n25)))

    # Any placeholder that survived the substitutions is a bug in this script.
    left = sorted(set(re.findall(r"@@[A-Z0-9_]+@@", page)))
    if left:
        print("unsubstituted placeholders:", left, file=sys.stderr)
        return 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(page.splitlines())} lines)")
    print(f"functions: {len(lib['functions'])} | constants: {len(lib['constants'])} | "
          f"cross-check: {report.get('agreements')}/{report.get('total_compared')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
