"""Build the central knowledge graph of the course.

The graph is *derived*, never asserted: every node and every edge is read from
files that are already on disk, and every authored statement (the cross-topic
concepts and their evidence terms) is checked against the text of the topic
pages before it is allowed into the output.

Inputs
------
project/docs/topic-sources.json     topic metadata, source files, course notebooks
project/docs/exercise-data.json     525 course exercises with topic + concept
project/docs/exam-coverage.json     the eight graded sittings + the training set
project/docs/interactive-counts.json runtime counts of calculators/simulations
project/web/topics/<slug>/index.html the 21 topic pages (text, formula blocks)
project/web/assets/js/ecosystem-data.js  the published "related" relation

Outputs
-------
project/docs/knowledge-graph.json   machine-readable nodes + edges
project/docs/knowledge-graph.md     human-readable central knowledge graph
project/docs/knowledge-graph.dot    Graphviz source of the topic/concept graph

Run with:  .venv/bin/python -I project/tools/build_knowledge_graph.py
"""

from __future__ import annotations

import html
import io
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "project" / "docs"
WEB = ROOT / "project" / "web"
NBDIR = ROOT / "project" / "notebooks"

# --------------------------------------------------------------------------
# The prerequisite DAG.  It is the ASCII diagram of
# project/docs/CURRICULUM.md section 2 ("Cross-topic prerequisite edges"),
# written out so that it can be checked, asserted and rendered.  Each edge is
# "prerequisite -> dependent".
# --------------------------------------------------------------------------
# The prerequisite edges are NOT authored here: they live in
# project/docs/prerequisites.json, which is the single machine-readable
# source shared by this builder, build_index.py and check_prerequisites.py.
PREREQ_FILE = DOCS / "prerequisites.json"
PREREQUISITES = [tuple(e) for e in json.loads(PREREQ_FILE.read_text(encoding="utf-8"))["edges"]]

# --------------------------------------------------------------------------
# The cross-topic concepts.  This is the only authored part of the graph, and
# it is *evidence-checked*: a topic is only said to teach a concept when one
# of the topic's own theory headings is about that concept, and is only said
# to apply it when one of its cheatsheet rows or problem-solving guides is.
# The builder prints the matching section titles, so every claim can be
# audited against the page it came from.
#
# "titles" are regexes matched against the section headings of the topic page.
# They are deliberately specific: a bare "potential" would match "potential
# energy", a bare "first law" would match "Newton's first law", and a bare
# "strain" would match "constraints".
# --------------------------------------------------------------------------
CONCEPTS = [
    dict(id="kinematics", name="Kinematics — motion described without forces",
         desc="Position, displacement, velocity and acceleration as functions of time, "
              "including the constant-acceleration relations and free fall.",
         titles=[r"kinematic", r"position, displacement and distance",
                 r"average velocity", r"instantaneous velocity",
                 r"instantaneous acceleration", r"motion with constant acceleration",
                 r"free fall", r"relative motion", r"projectile motion",
                 r"projectile trajectory"]),
    dict(id="vectors", name="Vector algebra and components in the plane",
         desc="Components, magnitudes, dot and cross products, and the change of basis "
              "needed to add two planar vectors.",
         titles=[r"vectors?, components", r"vectors? and the net force",
                 r"vector field", r"unit vector", r"dot product", r"cross product"]),
    dict(id="newton-laws", name="Newton's laws and free-body diagrams",
         desc="Force as an interaction, the three laws, and the free-body diagram "
              "as the tool that turns a situation into an equation.",
         titles=[r"Newton's first law", r"Newton's second law", r"Newton's third law",
                 r"free-body diagram", r"net force", r"equilibrium of concurrent forces",
                 r"connected bodies and constraints", r"force as an interaction"]),
    dict(id="inverse-square", name="Inverse-square fields: gravity and electrostatics",
         desc="The same mathematical form, F = k q1 q2 / r^2, used for both the "
              "gravitational and the Coulomb force; the field as the source of force.",
         titles=[r"universal gravitation", r"gravitational field", r"Coulomb's law",
                 r"electrostatics versus gravitation"]),
    dict(id="work-power", name="Work and power",
         desc="The work of a constant and of a variable force, the sign convention, "
              "and power as the rate of doing work.",
         titles=[r"work of a (?:constant|varying) force", r"rotational work",
                 r"\bpower\b", r"does no work", r"energy/heat balance",
                 r"energy balance"]),
    dict(id="energy", name="Energy, the work-energy theorem and conservation",
         desc="Kinetic and potential energy, the work-energy theorem, and the "
              "conservation of mechanical energy in an isolated system.",
         titles=[r"kinetic energy", r"work.energy theorem",
                 r"conservation of (?:mechanical )?energy", r"energy conservation",
                 r"energy ledger", r"extended energy theorem", r"escape velocity",
                 r"energy split", r"energy-density limit",
                 r"energy density as the currency", r"gravitational potential energy",
                 r"potential energy"]),
    dict(id="potential-energy", name="Potential energy and conservative forces",
         desc="Path independence, U as a state function, and the shape of U for the "
              "gravitational, elastic and electric interactions.",
         titles=[r"conservative", r"potential energy", r"energy landscape",
                 r"gradient relation", r"force from potential"]),
    dict(id="momentum", name="Linear momentum, impulse and collisions",
         desc="Momentum and its conservation, the impulse-momentum theorem, and "
              "elastic/inelastic outcome classification.",
         titles=[r"linear momentum", r"impulse", r"collision", r"centre of mass",
                 r"coefficient of restitution"]),
    dict(id="circular-motion", name="Circular motion and orbits",
         desc="Uniform circular motion, centripetal acceleration, and the relation "
              "between the linear and angular descriptions; orbits as the large-scale case.",
         titles=[r"circular motion", r"circular orbit", r"centripetal", r"\borbit",
                 r"Kepler", r"satellite", r"conical pendulum", r"banked"]),
    dict(id="rotation", name="Rotation: moment of inertia, torque and angular momentum",
         desc="The rotational Newton law, the parallel-axis theorem, work and energy "
              "in rotation, and angular momentum conservation.",
         titles=[r"angular kinematics", r"moment of inertia", r"\btorque\b",
                 r"angular momentum", r"rolling without slipping", r"precession",
                 r"rotational kinetic energy", r"rotating hoop", r"rotational dynamics"]),
    dict(id="oscillations", name="Harmonic oscillation and the spring oscillator",
         desc="Hooke's law, the SHM condition, the solution of the oscillator "
              "equation, and the energy of an oscillator.",
         titles=[r"\bSHM\b", r"harmonic", r"oscillat", r"Hooke", r"pendulum",
                 r"restoring force"]),
    dict(id="damping-resonance", name="Damping, resonance and the quality factor",
         desc="Damped oscillations, the resonance peak of the driven oscillator, and "
              "the bandwidth/quality-factor relation.",
         titles=[r"\bdamp", r"resonan", r"quality factor", r"forced oscillat",
                 r"driven oscillator"]),
    dict(id="numerical", name="Numerical integration and non-dimensional analysis",
         desc="Turning Newton's law into a differential equation and integrating it "
              "with Euler or Runge-Kutta steps; scaling a model into dimensionless form.",
         titles=[r"numerical", r"\bEuler\b", r"Runge", r"integrat", r"dimensionless",
                 r"nonlinear", r"root.finding", r"first-order reformulation",
                 r"state, the dynamics function"]),
    dict(id="uncertainty", name="Uncertainty, significant figures and error propagation",
         desc="Random and systematic uncertainty, repeated measurements, and "
              "propagating uncertainties through a calculation.",
         titles=[r"uncertain", r"significant figure", r"standard deviation",
                 r"error propagation", r"normal distribution", r"standard score",
                 r"\bregression\b", r"propagat", r"accuracy vs precision"]),
    dict(id="temperature", name="Temperature, thermal equilibrium and expansion",
         desc="Thermal equilibrium and the zeroth law, the ideal-gas thermometer, "
              "thermal expansion and thermal stress.",
         titles=[r"thermal equilibrium", r"\btemperature\b", r"thermal expansion",
                 r"heat capacity", r"phase change", r"heat transport", r"thermal stress"]),
    dict(id="kinetic-gas", name="Kinetic theory and the ideal gas",
         desc="The molecular model, pressure and temperature from molecular motion, "
              "and the Maxwell speed distribution.",
         titles=[r"kinetic theory", r"ideal gas", r"Boltzmann", r"Maxwell",
                 r"\bmolecular\b", r"combined gas law"]),
    dict(id="first-law", name="The first law of thermodynamics",
         desc="Internal energy, heat and work, and the process-work bookkeeping on "
              "p-V diagrams.",
         titles=[r"first law of thermodynamics", r"internal energy",
                 r"thermodynamic process", r"p.V diagram", r"four-process table"]),
    dict(id="second-law", name="The second law, entropy and the Carnot limit",
         desc="Entropy as a state function, the second law, reversible and "
              "irreversible processes, and the Carnot efficiency.",
         titles=[r"second law, engines", r"\bentropy\b", r"\bCarnot\b", r"reversib",
                 r"irreversib"]),
    dict(id="heat-pump", name="Heat engines, refrigerators and heat pumps",
         desc="The two-reservoir energy balance, the coefficients of performance, "
              "and their duality.",
         titles=[r"heat pump", r"refrigerator", r"coefficient of performance",
                 r"\bCOP\b", r"\bSCOP\b", r"enthalpy", r"vapour.compression",
                 r"two-reservoir", r"engines, Carnot"]),
    dict(id="flywheel", name="Flywheel energy storage and sustainability",
         desc="Volumetric and gravimetric energy density, the critical rotation "
              "speed, and the materials/energy trade-off.",
         titles=[r"flywheel", r"energy density", r"critical peripheral speed",
                 r"gravimetric", r"Young's modulus", r"\byield\b", r"\bstrain\b"]),
    dict(id="electrostatics", name="Electrostatics: charge, Coulomb's law and fields",
         desc="Charge quantization and conservation, Coulomb's law, superposition, "
              "the electric field and field lines.",
         # "the induced electric field" is Faraday's law, not electrostatics,
         # so the lookbehind keeps the induction topics out of this concept.
         titles=[r"Coulomb", r"(?<!induced )electric field", r"field lines",
                 r"quantization", r"charge distribution", r"charged partic",
                 r"Electric charge,"]),
    dict(id="potential", name="Electric potential, potential difference and capacitance",
         desc="Potential as a field integral, the potential of point charges and "
              "continuous distributions, and the field as a gradient.",
         titles=[r"electric potential(?! energy)", r"potential difference",
                 r"Potential of point charges", r"field as the negative gradient",
                 r"gradient of the potential", r"capacitor", r"capacitance"]),
    dict(id="current", name="Current, resistivity and Ohm's law",
         desc="Current density, drift, resistivity, Ohm's law, and power in a "
              "resistor.",
         titles=[r"\bcurrent\b(?!-course)", r"current density", r"drift velocity",
                 r"resistiv", r"\bOhm\b", r"Joule", r"current-carrying",
                 r"current element", r"current loop", r"induced current"]),
    dict(id="magnetic-field", name="The magnetic field as a vector field",
         desc="The field of a current element, the field of a long wire, a loop "
              "and a solenoid.",
         titles=[r"magnetic field", r"Biot", r"Amp[eè]re", r"solenoid", r"toroid",
                 r"current loop", r"magnetic dipole", r"long straight wire"]),
    dict(id="magnetic-force", name="The magnetic force and charged-particle motion",
         desc="The Lorentz force, that it does no work, and the resulting circular "
              "and helical trajectories; the Hall effect as a carrier probe.",
         titles=[r"magnetic force", r"Lorentz", r"velocity selector", r"helic",
                 r"\bHall\b", r"does no work", r"crossed electric and magnetic",
                 r"trajectories in a uniform magnetic field",
                 r"force between two parallel currents", r"reaction force"]),
    dict(id="induction", name="Electromagnetic induction and Faraday's law",
         desc="Magnetic flux, Faraday's law, Lenz's law, the motional emf and the "
              "eddy-current energy balance.",
         titles=[r"Faraday", r"Lenz", r"magnetic flux", r"motional emf",
                 r"induced (?:current|emf|electric field)", r"eddy", r"inductio"]),
    dict(id="em-machines", name="Generators and electric motors",
         desc="The rotating-coil generator, the reaction torque, back-emf and the "
              "energy balance of a motor.",
         titles=[r"generator", r"\bmotor\b", r"back.emf", r"commutator",
                 r"reaction torque", r"torque ripple", r"induction motor",
                 r"rotating.coil"]),
]

TEXT_TAGS = re.compile(r"<[^>]+>")
FORMULA_BLOCK = re.compile(r'<div class="formula">(.*?)</div>\s*(?=<div class="formula">'
                            r'|<div class="callout|</section>)', re.S)
FEQ_BLOCK = re.compile(r'<div class="f-eq">(.*?)</div>', re.S)


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def page_text(html_src: str) -> str:
    """Plain text of a topic page: tags removed, entities unescaped, LaTeX kept."""
    t = TEXT_TAGS.sub(" ", html_src)
    t = html.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    return t


H2_OR_H3 = re.compile(r"<h2[^>]*>(.*?)</h2>|<h3[^>]*>(.*?)</h3>", re.S)


def section_titles(html_src: str) -> list:
    """The content sections of a topic page, each with the <h2> it sits under.

    Every topic page uses the same four-level skeleton:

        <h2>Overview</h2>  <h2>Theory</h2>
        <h2>Formula cheatsheet</h2>  <h2>Problem-solving guides</h2>

    (gravitation calls the last one "Problem categories").  The <h2> is the
    scope marker that the concept matcher needs: a heading under *Theory*
    says the topic **teaches** the concept, a heading under the cheatsheet or
    the guides says the topic **applies** it.  The Overview block is
    navigation and carries no claim, so it is dropped.
    """
    i = html_src.find("<h2>Overview</h2>")
    j = html_src.find("<h2>Calculators</h2>")
    body = html_src[i:j] if i >= 0 and j > i else html_src
    out = []
    scope = ""
    for m in H2_OR_H3.finditer(body):
        raw = m.group(1) if m.group(1) is not None else m.group(2)
        t = html.unescape(re.sub(r"<[^>]+>", "", raw))
        t = re.sub(r"\s+", " ", t)
        t = t.replace("\\(", "").replace("\\)", "").replace("\\$", "").strip()
        if m.group(1) is not None:
            scope = t
        else:
            out.append((scope, t))
    return out


def scope_role(scope: str) -> str:
    """Map an <h2> scope to 'teaches', 'applies' or '' (ignore)."""
    if scope == "Theory":
        return "teaches"
    if scope.startswith("Formula") or scope.startswith("Problem"):
        return "applies"
    return ""


def norm_eq(tex: str) -> str:
    t = re.sub(r"\\qquad\s*\[\\text\{[^}]*\}[^\]]*\]", "", tex)
    t = re.sub(r"\\text\{[^}]*\}", "", t)
    t = t.replace("\\dfrac", "\\frac").replace("\\tfrac", "\\frac")
    t = re.sub(r"\\[!,;: ]", "", t)
    return re.sub(r"\s+", "", t)


def load_related() -> dict:
    """The published "related topics" relation, read out of ecosystem-data.js."""
    src = (WEB / "assets" / "js" / "ecosystem-data.js").read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r'"slug"\s*:\s*"([^"]+)"(.*?)(?=\n    \},)', src, re.S):
        slug, body = m.group(1), m.group(2)
        rel = re.search(r'"related"\s*:\s*\[(.*?)\]', body, re.S)
        if rel:
            out[slug] = re.findall(r'"([^"]+)"', rel.group(1))
    return out


# --------------------------------------------------------------------------
# The published HTML page.  It lives in the web tree so the graph is one
# click away from the homepage, and it is written from the same data as the
# Markdown, so the two can never disagree.
# --------------------------------------------------------------------------
BLOCK_FILL = {
    "Mechanics": "#dce9f7",
    "Thermal physics and sustainability": "#fbe6c8",
    "Electromagnetism": "#d9f0e2",
}
BLOCK_STROKE = {
    "Mechanics": "#3f6ea5",
    "Thermal physics and sustainability": "#b5721a",
    "Electromagnetism": "#2c7a4b",
}


def short_lines(title: str, width: int = 20, max_lines: int = 3) -> list:
    """Break a topic title into at most `max_lines` lines of `width` chars."""
    words = title.split()
    lines, cur = [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][:width - 1] + "…"
    return lines


def prereq_svg(slugs, topic_meta, prereq_edges, width_box=168, height_box=34):
    """Lay the curriculum prerequisite graph out as a layered DAG.

    The layer of a topic is one more than the deepest layer of its
    prerequisites, so every arrow points to the right.  The output is plain
    SVG, so the page needs no graphviz and no JavaScript to draw it.
    """
    preds = defaultdict(list)
    succs = defaultdict(list)
    for a, b in prereq_edges:
        preds[b].append(a)
        succs[a].append(b)

    layer: dict[str, int] = {}

    def depth(s):
        if s in layer:
            return layer[s]
        layer[s] = 0 if not preds[s] else 1 + max(depth(p) for p in preds[s])
        return layer[s]

    for s in slugs:
        depth(s)

    by_layer = defaultdict(list)
    for s in slugs:
        by_layer[layer[s]].append(s)

    gap_x, gap_y, pad = 210, 50, 26
    xs, ys = {}, {}
    for lay in sorted(by_layer):
        members = by_layer[lay]
        for i, s in enumerate(members):
            xs[s] = pad + lay * gap_x
            ys[s] = pad + i * gap_y + (gap_y - height_box) / 2
    n_layers = len(by_layer)
    height = pad * 2 + max(len(v) for v in by_layer.values()) * gap_y
    width = pad * 2 + (n_layers - 1) * gap_x + width_box

    out = []
    out.append('<svg viewBox="0 0 %d %d" width="100%%" height="%d" '
               'role="img" aria-label="Curriculum prerequisite graph" '
               'class="kg-svg" xmlns="http://www.w3.org/2000/svg">' % (width, height, height))
    out.append('<defs><marker id="kg-arrow" viewBox="0 0 10 10" refX="9" refY="5" '
               'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
               '<path d="M 0 0 L 10 5 L 0 10 z" fill="#6b7280"/></marker></defs>')
    out.append('<style>'
               '.kg-edge { stroke: #6b7280; stroke-width: 1.5; fill: none; }'
               '.kg-node { stroke-width: 1.4; rx: 8; }'
               '.kg-label { font: 600 12px -apple-system, "Segoe UI", Roboto, sans-serif;'
               ' fill: #16202b; }'
               '.kg-sub { font: 10px -apple-system, "Segoe UI", Roboto, sans-serif;'
               ' fill: #55606d; }'
               '</style>')
    for a, b in prereq_edges:
        x1 = xs[a] + width_box
        y1 = ys[a] + height_box / 2
        x2 = xs[b]
        y2 = ys[b] + height_box / 2
        dx = max(30, (x2 - x1) * 0.45)
        out.append('<path class="kg-edge" d="M %.1f %.1f C %.1f %.1f %.1f %.1f %.1f %.1f" '
                   'marker-end="url(#kg-arrow)"/>' % (x1, y1, x1 + dx, y1, x2 - dx, y2, x2, y2))
    for s in slugs:
        m = topic_meta[s]
        fill = BLOCK_FILL.get(m["block"], "#eef1f5")
        stroke = BLOCK_STROKE.get(m["block"], "#6b7280")
        out.append('<rect class="kg-node" x="%.1f" y="%.1f" width="%d" height="%d" '
                   'fill="%s" stroke="%s"/>' % (xs[s], ys[s], width_box, height_box, fill, stroke))
        lines = short_lines(m["title"])
        base = ys[s] + height_box / 2 - (len(lines) - 1) * 7 + 4
        for i, ln in enumerate(lines):
            out.append('<text class="kg-label" x="%.1f" y="%.1f" text-anchor="middle">%s</text>'
                       % (xs[s] + width_box / 2, base + i * 14, html.escape(ln)))
    out.append("</svg>")
    return "\n".join(out), width, height


def write_html(path: Path, slugs, topic_meta, concept_cov, concepts, coverage,
               evidence_rows, node_counts, edge_counts, prereq_edges, related):
    esc = html.escape
    H = []
    A = H.append

    A('<!DOCTYPE html>')
    A('<html lang="en">')
    A("<head>")
    A('<meta charset="utf-8">')
    A('<meta name="viewport" content="width=device-width, initial-scale=1">')
    A("<title>Central knowledge graph &mdash; DTU 10060 Physics</title>")
    A('<meta name="description" content="The prerequisite graph, the '
      'cross-topic concept map, the exam coverage matrix and the evidence '
      'behind every concept claim for the DTU 10060 Physics (PG) ecosystem.">')
    A('<link rel="stylesheet" href="assets/css/physics.css">')
    # The knowledge graph quotes the formulas that link one topic to the
    # next, so it needs KaTeX.  The CSS link has to come before the page's
    # own <style> block so that the page's rules win any conflict.
    A('<link rel="stylesheet" href="assets/vendor/katex/katex.min.css">')
    A("<style>")
    A("body.kg .kg-svg { display: block; height: auto; max-width: 100%; }")
    A("body.kg .kg-wrap { overflow-x: auto; border: 1px solid var(--border);"
      " border-radius: var(--radius); padding: .8rem; background: var(--bg-soft); }")
    A("body.kg table.kg-matrix { font-size: .78rem; }")
    A("body.kg table.kg-matrix th.kg-rot { writing-mode: vertical-rl;"
      " text-orientation: mixed; height: 190px; padding: .3rem .1rem; }")
    A("body.kg td.kg-t { background: var(--accent-soft); color: var(--accent-text);"
      " font-weight: 700; text-align: center; }")
    A("body.kg td.kg-a { background: var(--info-soft); color: var(--info);"
      " text-align: center; }")
    A("body.kg td.kg-none { color: var(--text-faint); text-align: center; }")
    A("body.kg .kg-key { display: flex; gap: 1.1rem; flex-wrap: wrap;"
      " font-size: .84rem; color: var(--text-soft); margin: .5rem 0 .2rem; }")
    A("body.kg .kg-key b { display: inline-block; width: 1.5rem; height: 1.5rem;"
      " line-height: 1.5rem; text-align: center; border-radius: 4px; }")
    A("</style>")
    A("</head>")
    A('<body class="kg">')
    A('<div class="topbar">')
    A('  <button class="menu-btn" type="button" aria-label="Open navigation">☰</button>')
    A('  <span class="tb-title">Central knowledge graph</span>')
    A('  <span class="spacer"></span>')
    A('  <button class="btn btn-sm theme-toggle" type="button">Theme</button>')
    A("</div>")
    A('<div class="scrim"></div>')
    A('<div class="layout">')
    A('  <nav class="sidebar" aria-label="Page navigation">')
    A('    <a class="sidebar-brand" href="index.html">')
    A('      <span class="sb-title">DTU 10060 Physics</span>')
    A('      <span class="sb-sub">Learning ecosystem</span>')
    A("    </a>")
    A("    <h5>On this page</h5>")
    A("    <ul>")
    for sid, label in (("census", "Census"), ("prereq", "Prerequisite graph"),
                       ("concepts", "Concept map"), ("bridges", "The bridges"),
                       ("exams", "Exam coverage"), ("resources", "Resources"),
                       ("evidence", "Evidence")):
        A('      <li><a href="#%s">%s</a></li>' % (sid, label))
    A("    </ul>")
    A('    <div class="sidebar-foot">')
    A("      <p>Generated by <code>project/tools/build_knowledge_graph.py</code> "
      "from the real topic pages, the exercise index and the exam coverage "
      "table. Nothing on this page is typed in by hand.</p>")
    A("    </div>")
    A("  </nav>")
    A('  <main class="content">')
    A('    <div class="wrap">')
    A('      <div class="breadcrumb"><a href="index.html">Home</a> &rsaquo; '
      'Central knowledge graph</div>')
    A('      <div class="page-head">')
    A('        <h1>Central knowledge graph</h1>')
    A('        <p class="lede">How the 21 topics of DTU 10060 Physics fit '
      "together: which topic has to come first, which body of physics is "
      "shared across topics, and which exam question reaches which topic. "
      "Every claim on this page is checked against the files on disk.</p>")
    A("      </div>")

    # ---------------- census ---------------------------------------------
    A('      <section id="census">')
    A("        <h2>1. Census</h2>")
    A('        <div class="table-wrap"><table><caption>Nodes</caption><thead><tr>'
      '<th>node type</th><th>count</th></tr></thead><tbody>')
    for k in sorted(node_counts):
        A("          <tr><td>%s</td><td>%d</td></tr>" % (esc(k), node_counts[k]))
    A("          <tr><td><strong>total</strong></td><td><strong>%d</strong></td></tr>"
      % sum(node_counts.values()))
    A("        </tbody></table></div>")
    A('        <div class="table-wrap"><table><caption>Edges</caption><thead><tr>'
      '<th>edge type</th><th>count</th></tr></thead><tbody>')
    for k in sorted(edge_counts):
        A("          <tr><td>%s</td><td>%d</td></tr>" % (esc(k), edge_counts[k]))
    A("          <tr><td><strong>total</strong></td><td><strong>%d</strong></td></tr>"
      % sum(edge_counts.values()))
    A("        </tbody></table></div>")
    A("      </section>")

    # ---------------- prerequisite graph --------------------------------
    svg, _w, _h = prereq_svg(slugs, topic_meta, prereq_edges)
    A('      <section id="prereq">')
    A("        <h2>2. The curriculum prerequisite graph</h2>")
    A("        <p>Read left to right. An arrow means <em>you need the topic "
      "on the left before the topic on the right makes sense</em>. The edges "
          "are the ones recorded in <code>project/docs/prerequisites.json</code> "
          "and checked against the diagram in <code>project/docs/CURRICULUM.md</code>.</p>")
    A('        <div class="kg-wrap">')
    A(svg)
    A("        </div>")
    A('        <div class="table-wrap"><table><caption>The %d prerequisite edges'
      "</caption><thead><tr><th>prerequisite</th><th>&rarr;</th><th>topic</th>"
      "</tr></thead><tbody>" % len(prereq_edges))
    for a, b in prereq_edges:
        A('          <tr><td><a href="topics/%s/index.html">%s</a></td><td>&rarr;</td>'
          '<td><a href="topics/%s/index.html">%s</a></td></tr>'
          % (esc(a), esc(topic_meta[a]["title"]), esc(b), esc(topic_meta[b]["title"])))
    A("        </tbody></table></div>")
    A("      </section>")

    # ---------------- concept matrix ------------------------------------
    A('      <section id="concepts">')
    A("        <h2>3. Cross-topic concept map</h2>")
    A("        <p>A concept is a body of physics that more than one topic "
          "touches. The footprint is computed from the pages themselves: a "
          "section heading under <code>Theory</code> means the topic "
          "<strong>teaches</strong> the concept, a heading under the formula "
          "cheatsheet or the problem-solving guides means the topic "
          "<strong>applies</strong> it. The Overview block is navigation and "
          "is ignored.</p>")
    A('        <div class="kg-key">'
      '<span><b style="background:var(--accent-soft);color:var(--accent-text)">T</b> teaches</span>'
      '<span><b style="background:var(--info-soft);color:var(--info)">A</b> applies</span>'
      '<span><b style="background:transparent;color:var(--text-faint)">·</b> not present</span>'
      "</div>")
    A('        <div class="kg-wrap"><table class="kg-matrix"><caption>'
      "Concept &times; topic</caption><thead><tr><th>concept</th>")
    for s in slugs:
        A('<th class="kg-rot">%s</th>' % esc(topic_meta[s]["title"]))
    A("</tr></thead><tbody>")
    for c in sorted(concepts, key=lambda c: -len(concept_cov[c["id"]]["topics"])):
        cv = concept_cov[c["id"]]
        A("          <tr><th>%s</th>" % esc(c["name"]))
        for s in slugs:
            if s in cv["topics"]:
                A('<td class="kg-t" title="teaches">T</td>')
            elif s in cv["applies"]:
                A('<td class="kg-a" title="applies">A</td>')
            else:
                A('<td class="kg-none">&middot;</td>')
        A("</tr>")
    A("        </tbody></table></div>")
    A("      </section>")

    # ---------------- bridges -------------------------------------------
    cross = [c for c in concepts if concept_cov[c["id"]]["crossTopic"]]
    crossblock = [c for c in cross if concept_cov[c["id"]]["crossBlock"]]
    A('      <section id="bridges">')
    A("        <h2>4. The bridges</h2>")
    A("        <p>%d of the %d concepts are taught by more than one topic, and "
          "%d of them cross a block boundary &mdash; those are the bridges the "
          "course itself uses to link the mechanics half to the thermal and "
          "electromagnetic halves.</p>" % (len(cross), len(concepts), len(crossblock)))
    A('        <div class="table-wrap"><table><caption>Concepts that cross a '
      "block boundary</caption><thead><tr><th>concept</th><th>blocks</th>"
      "<th>taught by</th><th>exam items</th></tr></thead><tbody>")
    for c in sorted(crossblock, key=lambda c: c["name"]):
        cv = concept_cov[c["id"]]
        A("          <tr><td>%s</td><td>%s</td><td>%s</td><td>%d</td></tr>" % (
            esc(c["name"]), ", ".join(esc(b) for b in cv["blocks"]),
            ", ".join('<a href="topics/%s/index.html">%s</a>'
                      % (esc(s), esc(topic_meta[s]["title"])) for s in cv["topics"]),
            cv["examItems"]))
    A("        </tbody></table></div>")
    A("      </section>")

    # ---------------- exam coverage -------------------------------------
    papers = list(coverage["papers"].items())
    A('      <section id="exams">')
    A("        <h2>5. Exam coverage matrix</h2>")
    A("        <p>How many items of each graded paper sit on each topic. The "
          "counts come from the analysed papers; the course-10062 paper is a "
          "<em>different course</em> and is deliberately excluded.</p>")
    A('        <div class="table-wrap"><table><thead><tr><th>topic</th>')
    for k, p in papers:
        A("<th>%s</th>" % esc(p.get("name", k)))
    A("<th>total</th></tr></thead><tbody>")
    for s in slugs:
        cells, total = [], 0
        for k, p in papers:
            n = sum(1 for q in p.get("questions", []) if q["slug"] == s)
            cells.append(str(n) if n else "&middot;")
            total += n
        A('          <tr><td><a href="topics/%s/index.html">%s</a></td>'
          % (esc(s), esc(topic_meta[s]["title"])))
        A("<td>" + " | ".join(cells) + "</td><td>%d</td></tr>" % total)
    A("        </tbody></table></div>")
    A("      </section>")

    # ---------------- resources -----------------------------------------
    A('      <section id="resources">')
    A("        <h2>6. Resources</h2>")
    A('        <div class="table-wrap"><table><thead><tr><th>topic</th>'
      "<th>exercises</th><th>exam items</th><th>formula blocks</th>"
      "<th>calculators</th><th>simulations</th><th>source files</th>"
      "<th>course notebooks reused</th></tr></thead><tbody>")
    for s in slugs:
        m = topic_meta[s]
        built = sorted(p.relative_to(NBDIR).as_posix() for p in NBDIR.rglob("%s_*.ipynb" % s))
        A('          <tr><td><a href="topics/%s/index.html">%s</a></td>'
          "<td>%d</td><td>%d</td><td>%d</td><td>%d</td><td>%d</td><td>%d</td>"
          "<td>%d</td></tr>" % (
              esc(s), esc(m["title"]), m["exercises"], m["examItems"], m["formulas"],
              m["calculators"], m["simulations"], len(m["sources"]),
              len(m["courseNotebooks"])))
    A("        </tbody></table></div>")
    A("      </section>")

    # ---------------- evidence ------------------------------------------
    A('      <section id="evidence">')
    A("        <h2>7. Evidence</h2>")
    A("        <p>Every concept claim in the matrix above comes from a real "
          "heading on a real page. The table lists those headings, so the "
          "claim can be checked against the page it came from.</p>")
    A("        <details><summary>Show all %d evidence rows</summary>" % len(evidence_rows))
    A('        <div class="table-wrap"><table><thead><tr><th>concept</th>'
      "<th>topic</th><th>relation</th><th>matching headings</th></tr></thead><tbody>")
    for cid, slug, role, matched in evidence_rows:
        A("          <tr><td>%s</td><td><a href=\"topics/%s/index.html\">%s</a></td>"
          "<td>%s</td><td>%s</td></tr>" % (
              esc(cid), esc(slug), esc(topic_meta[slug]["title"]), esc(role),
              esc("; ".join(matched[:6]) + (" …" if len(matched) > 6 else ""))))
    A("        </tbody></table></div>")
    A("        </details>")
    A("      </section>")

    A("    </div>")
    A("  </main>")
    A("</div>")
    A('<script src="assets/vendor/katex/katex.min.js"></script>')
    A('<script src="assets/vendor/katex/auto-render.min.js"></script>')
    A('<script src="assets/js/physics.js"></script>')
    A("<script>")
    A('(function () { "use strict";')
    A('  Phys.initChrome({ themeKey: "phys-theme" });')
    A('  var links = Array.prototype.slice.call(document.querySelectorAll(".sidebar a"));')
    A('  var secs = links.map(function (a) { return document.querySelector(a.getAttribute("href")); });')
    A('  function onScroll() {')
    A('    var best = 0, bestTop = -1e9;')
    A('    secs.forEach(function (sec, i) {')
    A('      if (!sec) return;')
    A('      var t = sec.getBoundingClientRect().top - 120;')
    A('      if (t <= 0 && t > bestTop) { bestTop = t; best = i; }')
    A('    });')
    A('    links.forEach(function (a, i) { a.classList.toggle("active", i === best); });')
    A("  }")
    A('  window.addEventListener("scroll", onScroll, { passive: true });')
    A("  onScroll();")
    A("})();")
    A("</script>")
    A("</body>")
    A("</html>")

    path.write_text("\n".join(H), encoding="utf-8")


def main() -> int:
    sources = read_json(DOCS / "topic-sources.json")
    exercises = read_json(DOCS / "exercise-data.json")
    coverage = read_json(DOCS / "exam-coverage.json")
    counts = read_json(DOCS / "interactive-counts.json")
    related = load_related()

    # the JSON keeps the curriculum order; do not sort it away
    slugs = list(sources.keys())
    nodes = []
    edges = []

    def node(nid, ntype, label, **attrs):
        n = {"id": nid, "type": ntype, "label": label}
        n.update(attrs)
        nodes.append(n)
        return nid

    def edge(src, dst, etype, **attrs):
        e = {"source": src, "target": dst, "type": etype}
        e.update(attrs)
        edges.append(e)

    # ---- topics ---------------------------------------------------------
    per_topic_ex = defaultdict(list)
    for r in exercises["exercises"]:
        per_topic_ex[r["topic"]].append(r)

    exam_items = []          # (paper_key, question number, slug)
    for pkey, paper in coverage["papers"].items():
        for q in paper.get("questions", []):
            exam_items.append((pkey, q["n"], q["slug"]))

    topic_meta = {}
    for slug in slugs:
        meta = sources[slug]
        page = WEB / "topics" / slug / "index.html"
        src = page.read_text(encoding="utf-8")
        text = page_text(src)
        formulas = [norm_eq(e) for m in FEQ_BLOCK.finditer(src)
                    for e in re.findall(r"\$\$(.+?)\$\$", m.group(1), re.S)]
        formulas = [f for f in formulas if f]
        inter = counts["perTopic"].get(slug, {})
        n_exam = sum(1 for _, _, s in exam_items if s == slug)
        topic_meta[slug] = {
            "title": meta.get("title", slug),
            "block": meta.get("block", ""),
            "priority": meta.get("priority", ""),
            "notebookDir": meta.get("notebookDir", ""),
            "sources": meta.get("sources", []),
            "courseNotebooks": meta.get("notebooks", []),
            "calculators": inter.get("calculators", 0),
            "calculatorIds": inter.get("calculatorIds", []),
            "simulations": inter.get("simulations", 0),
            "formulas": len(formulas),
            "exercises": len(per_topic_ex[slug]),
            "examItems": n_exam,
            "pageBytes": len(src.encode("utf-8")),
            "text": text,
            "sections": section_titles(src),
        }
        node("topic:" + slug, "topic", meta.get("title", slug), slug=slug,
             block=meta.get("block", ""), priority=meta.get("priority", ""),
             exercises=len(per_topic_ex[slug]), examItems=n_exam,
             formulas=len(formulas), calculators=inter.get("calculators", 0),
             simulations=inter.get("simulations", 0),
             sources=len(meta.get("sources", [])),
             courseNotebooks=len(meta.get("notebooks", [])))

    # ---- prerequisite and related edges ---------------------------------
    for a, b in PREREQUISITES:
        assert a in topic_meta and b in topic_meta, (a, b)
        edge("topic:" + a, "topic:" + b, "prerequisite")
    for slug, rel in related.items():
        if slug not in topic_meta:
            continue
        for other in rel:
            if other in topic_meta:
                edge("topic:" + slug, "topic:" + other, "related")

    # ---- concepts, evidence-checked -------------------------------------
    # A concept is credited to a topic only when a real heading of that page
    # is about it.  Headings under <h2>Theory</h2> give a "teaches" edge;
    # headings under the cheatsheet or the problem-solving guides give an
    # "applies" edge.  Nothing is asserted by hand.
    concept_topics = defaultdict(list)
    concept_applies = defaultdict(list)
    evidence_rows = []
    for c in CONCEPTS:
        cid = "concept:" + c["id"]
        node(cid, "concept", c["name"], key=c["id"], description=c["desc"])
        for slug in slugs:
            hits = {"teaches": [], "applies": []}
            for scope, title in topic_meta[slug]["sections"]:
                role = scope_role(scope)
                if not role:
                    continue
                for pat in c["titles"]:
                    if re.search(pat, title, re.I):
                        hits[role].append(title)
                        break
            for role, rel in (("teaches", "teaches"), ("applies", "applies")):
                matched = hits[role]
                if not matched:
                    continue
                if role == "teaches":
                    concept_topics[c["id"]].append(slug)
                else:
                    concept_applies[c["id"]].append(slug)
                edge("topic:" + slug, cid, rel,
                     evidence="; ".join(matched[:6]),
                     sections=len(matched))
                evidence_rows.append((c["id"], slug, role, matched))

    # ---- exercises ------------------------------------------------------
    for r in exercises["exercises"]:
        nid = "exercise:" + r["uid"]
        node(nid, "exercise", r["id"], topic=r["topic"], concept=r.get("concept", ""),
             source=r.get("source", ""), equations=r.get("equations", ""))
        edge(nid, "topic:" + r["topic"], "exercises")

    # ---- exam items -----------------------------------------------------
    paper_names = {k: v.get("name", k) for k, v in coverage["papers"].items()}
    for pkey, n, slug in exam_items:
        nid = "exam:%s-Q%d" % (pkey, n)
        graded = coverage["papers"][pkey].get("graded", False)
        node(nid, "examItem", "%s Q%d" % (paper_names.get(pkey, pkey), n),
             paper=pkey, paperName=paper_names.get(pkey, pkey), number=n,
             graded=graded, topic=slug)
        if slug in topic_meta:
            edge(nid, "topic:" + slug, "covers")

    # ---- resources ------------------------------------------------------
    for slug, meta in topic_meta.items():
        for s in meta["sources"]:
            sid = "source:" + s
            node(sid, "source", Path(s).name, path=s)
            edge("topic:" + slug, sid, "derived-from")
        for nb in meta["courseNotebooks"]:
            nid = "courseNotebook:" + nb
            node(nid, "courseNotebook", Path(nb).name, path=nb)
            edge("topic:" + slug, nid, "reuses")
        for cid in meta["calculatorIds"]:
            nid = "calculator:" + cid
            node(nid, "calculator", cid, slug=slug)
            edge("topic:" + slug, nid, "provides")
    # built notebooks
    for p in sorted(NBDIR.rglob("*.ipynb")):
        rel = p.relative_to(NBDIR)
        if "Course Originals" in rel.parts:
            kind = "originalNotebook"
        else:
            kind = "notebook"
        slug = rel.name.split("_")[0]
        nid = "%s:%s" % (kind, rel.as_posix())
        node(nid, kind, rel.name, path=rel.as_posix(), topic=slug)
        if slug in topic_meta:
            edge("topic:" + slug, nid, "provides")

    # ---- uncertainties applies to every topic ----------------------------
    for slug in slugs:
        if slug != "uncertainties":
            edge("topic:uncertainties", "topic:" + slug, "method-applies-to")

    # ---- statistics -----------------------------------------------------
    node_counts = Counter(n["type"] for n in nodes)
    edge_counts = Counter(e["type"] for e in edges)

    # coverage per concept
    concept_cov = {}
    for c in CONCEPTS:
        sl = concept_topics[c["id"]]
        ex = sum(topic_meta[s]["exercises"] for s in sl)
        it = sum(topic_meta[s]["examItems"] for s in sl)
        blocks = sorted({topic_meta[s]["block"] for s in sl})
        concept_cov[c["id"]] = {
            "topics": sl, "exercises": ex, "examItems": it, "blocks": blocks,
            "crossTopic": len(sl) > 1, "crossBlock": len(blocks) > 1,
            "applies": concept_applies[c["id"]],
            "appliedIn": len(concept_applies[c["id"]]),
        }

    graph = {
        "generatedBy": "project/tools/build_knowledge_graph.py",
        "inputs": {
            "topic-sources.json": (DOCS / "topic-sources.json").stat().st_size,
            "exercise-data.json": (DOCS / "exercise-data.json").stat().st_size,
            "exam-coverage.json": (DOCS / "exam-coverage.json").stat().st_size,
            "interactive-counts.json": (DOCS / "interactive-counts.json").stat().st_size,
            "ecosystem-data.js": (WEB / "assets" / "js" / "ecosystem-data.js").stat().st_size,
        },
        "stats": {
            "nodes": dict(node_counts),
            "nodesTotal": len(nodes),
            "edges": dict(edge_counts),
            "edgesTotal": len(edges),
            "topics": len(slugs),
            "concepts": len(CONCEPTS),
        },
        "topics": {s: {k: v for k, v in m.items() if k not in ("text", "sections")}
                   for s, m in topic_meta.items()},
        "concepts": concept_cov,
        "prerequisites": [list(p) for p in PREREQUISITES],
        "nodes": nodes,
        "edges": edges,
    }
    (DOCS / "knowledge-graph.json").write_text(
        json.dumps(graph, indent=1, ensure_ascii=False), encoding="utf-8")

    # ---- Markdown --------------------------------------------------------
    L = []
    A = L.append
    A("# Central knowledge graph — DTU 10060 Physics (PG)\n")
    A("This file is **generated** by `project/tools/build_knowledge_graph.py`; do not edit "
      "it by hand. The machine-readable form is `project/docs/knowledge-graph.json`, and "
      "`project/docs/knowledge-graph.dot` is the Graphviz source of the topic/concept "
      "graph.\n")
    A("Every number below is read from disk at build time. The only authored inputs are "
      "the prerequisite list and the concept list, and both are checked: a topic is "
      "credited with a concept only when the concept's evidence patterns really occur in "
      "that topic's page, and every prerequisite endpoint must be a real topic.\n")

    A("## 1. Census\n")
    A("| node type | count |\n|---|---|")
    for k in sorted(node_counts):
        A("| %s | %d |" % (k, node_counts[k]))
    A("| **total** | **%d** |\n" % len(nodes))
    A("| edge type | count |\n|---|---|")
    for k in sorted(edge_counts):
        A("| %s | %d |" % (k, edge_counts[k]))
    A("| **total** | **%d** |\n" % len(edges))

    A("## 2. The topic graph\n")
    A("The 21 topics in three blocks, with the prerequisite edges of "
      "`project/docs/CURRICULUM.md` §2 and the published *related* relation of "
      "`project/web/assets/js/ecosystem-data.js`.\n")
    A("| topic | block | priority | prerequisites | related | exercises | exam items | "
      "formulas | calc | sim | sources |\n|---|---|---|---|---|---|---|---|---|---|---|")
    prereq_of = defaultdict(list)
    for a, b in PREREQUISITES:
        prereq_of[b].append(a)
    for slug in slugs:
        m = topic_meta[slug]
        A("| `%s` | %s | %s | %s | %s | %d | %d | %d | %d | %d | %d |" % (
            slug, m["block"], m["priority"],
            ", ".join("`%s`" % x for x in prereq_of.get(slug, [])) or "—",
            ", ".join("`%s`" % x for x in related.get(slug, [])) or "—",
            m["exercises"], m["examItems"], m["formulas"], m["calculators"],
            m["simulations"], len(m["sources"])))
    A("")

    A("## 3. Cross-topic concepts\n")
    A("A concept is a body of physics that more than one topic teaches. The footprint "
      "is **computed**, not asserted: the builder reads the section headings of every "
      "topic page together with the `<h2>` block they sit in.  A heading under "
      "`<h2>Theory</h2>` gives a **teaches** edge (the topic explains that concept); a "
      "heading under the formula cheatsheet or the problem-solving guides gives an "
      "**applies** edge (the topic uses it, usually in a worked example).  The Overview "
      "block is navigation and is ignored.  Every pattern is anchored to wording the "
      "pages actually use, so \"Amp\" no longer matches \"example\" and \"strain\" no "
      "longer matches \"constraints\".\n")
    A("| concept | taught by | applied in | blocks | exercises | exam items | cross-topic | cross-block |\n"
      "|---|---|---|---|---|---|---|---|")
    for c in sorted(CONCEPTS, key=lambda c: -len(concept_topics[c["id"]])):
        cv = concept_cov[c["id"]]
        A("| **%s** | %s | %s | %s | %d | %d | %s | %s |" % (
            c["name"], ", ".join("`%s`" % s for s in cv["topics"]) or "—",
            ", ".join("`%s`" % s for s in cv["applies"]) or "—",
            ", ".join(cv["blocks"]) or "—", cv["exercises"], cv["examItems"],
            "yes" if cv["crossTopic"] else "no", "yes" if cv["crossBlock"] else "no"))
    A("")
    A("### 3.1 Concept descriptions\n")
    for c in CONCEPTS:
        cv = concept_cov[c["id"]]
        A("- **%s** — %s" % (c["name"], c["desc"]))
        A("  Taught by: %s. Applied in: %s. Exam items reachable: %d. "
          "Exercises reachable: %d." % (
              ", ".join("`%s`" % s for s in cv["topics"]) or "—",
              ", ".join("`%s`" % s for s in cv["applies"]) or "—",
              cv["examItems"], cv["exercises"]))
    A("")

    A("## 4. The bridges\n")
    cross = [c for c in CONCEPTS if concept_cov[c["id"]]["crossTopic"]]
    crossblock = [c for c in cross if concept_cov[c["id"]]["crossBlock"]]
    A("- %d of %d concepts are taught by more than one topic." % (len(cross), len(CONCEPTS)))
    A("- %d concepts cross a block boundary — these are the bridges the course itself "
      "uses to link the mechanics half to the thermal and electromagnetic halves." % len(crossblock))
    for c in sorted(crossblock, key=lambda c: c["name"]):
        cv = concept_cov[c["id"]]
        A("  - **%s**: %s" % (c["name"], ", ".join(cv["blocks"])))
    A("")
    A("### 4.1 Concepts with no exam coverage\n")
    nocov = [c for c in CONCEPTS if concept_cov[c["id"]]["examItems"] == 0]
    if nocov:
        for c in nocov:
            A("- **%s** — taught by %s, but no graded item in the corpus sits on a topic "
              "that teaches it." % (c["name"],
                                    ", ".join("`%s`" % s for s in concept_cov[c["id"]]["topics"])))
    else:
        A("None — every concept reaches at least one graded item.")
    A("")

    A("## 5. Exam coverage matrix\n")
    papers = list(coverage["papers"].items())
    A("| topic | " + " | ".join(p.get("name", k) for k, p in papers) + " | total |")
    A("|---" * (len(papers) + 2) + "|")
    for slug in slugs:
        cells = []
        total = 0
        for k, p in papers:
            n = sum(1 for q in p.get("questions", []) if q["slug"] == slug)
            cells.append(str(n) if n else "·")
            total += n
        A("| `%s` | %s | %d |" % (slug, " | ".join(cells), total))
    A("")

    A("## 6. Resources\n")
    A("| topic | source files | course notebooks (reused) | built notebooks | "
      "calculators | simulations | formula blocks |\n|---|---|---|---|---|---|---|")
    for slug in slugs:
        m = topic_meta[slug]
        built = sorted(p.relative_to(NBDIR).as_posix() for p in NBDIR.rglob("%s_*.ipynb" % slug))
        A("| `%s` | %d | %d | %d | %d | %d | %d |" % (
            slug, len(m["sources"]), len(m["courseNotebooks"]), len(built),
            m["calculators"], m["simulations"], m["formulas"]))
    A("")

    A("## 7. Evidence table\n")
    A("Every (concept, topic) pair the builder found, with the headings that justify "
      "it.  `teaches` means the heading is a theory section of that page; `applies` "
      "means it is a cheatsheet row or a problem-solving guide.  The matching headings "
      "are listed, so every claim in the tables above can be checked against the page "
      "it came from.\n")
    A("| concept | topic | relation | matching sections |\n|---|---|---|---|")
    for cid, slug, role, matched in evidence_rows:
        A("| %s | `%s` | %s | %s |" % (
            cid, slug, role,
            "; ".join(matched[:4]) + (" ..." if len(matched) > 4 else "")))
    A("")
    (DOCS / "knowledge-graph.md").write_text("\n".join(L), encoding="utf-8")

    # ---- Graphviz --------------------------------------------------------
    D = []
    D.append("digraph knowledge {")
    D.append('  graph [rankdir=LR, fontname="Helvetica", labelloc=t, '
             'label="DTU 10060 Physics — central knowledge graph"];')
    D.append('  node [fontname="Helvetica", fontsize=10, style=filled];')
    D.append('  edge [fontname="Helvetica", fontsize=8];')
    blocks = defaultdict(list)
    for slug in slugs:
        blocks[topic_meta[slug]["block"]].append(slug)
    for bname, members in blocks.items():
        D.append('  subgraph "cluster_%s" {' % re.sub(r"\W+", "_", bname))
        D.append('    label="%s"; style=dashed; color=grey60;' % bname)
        for slug in members:
            D.append('    "topic:%s" [shape=box, fillcolor="#dce9f7"];' % slug)
        D.append("  }")
    for c in CONCEPTS:
        sl = concept_topics[c["id"]]
        if len(sl) > 1:
            D.append('  "concept:%s" [shape=ellipse, fillcolor="#fbe6c8"];' % c["id"])
    for a, b in PREREQUISITES:
        D.append('  "topic:%s" -> "topic:%s" [label="prereq"];' % (a, b))
    for c in CONCEPTS:
        for slug in concept_topics[c["id"]]:
            D.append('  "topic:%s" -> "concept:%s" [label="teaches", color=grey50];'
                     % (slug, c["id"]))
    for c in CONCEPTS:
        for slug in concept_applies[c["id"]]:
            if slug in concept_topics[c["id"]]:
                continue
            D.append('  "topic:%s" -> "concept:%s" [label="applies", style=dashed, '
                     'color=grey70];' % (slug, c["id"]))
    D.append("}")
    (DOCS / "knowledge-graph.dot").write_text("\n".join(D) + "\n", encoding="utf-8")

    write_html(WEB / "knowledge-graph.html", slugs, topic_meta, concept_cov,
               CONCEPTS, coverage, evidence_rows, node_counts, edge_counts,
               PREREQUISITES, related)
    print("knowledge graph: %d nodes, %d edges, %d topics, %d concepts" % (
        len(nodes), len(edges), len(slugs), len(CONCEPTS)))
    print("  concept coverage: %d cross-topic, %d cross-block, %d with no exam item" % (
        len(cross), len(crossblock), len(nocov)))
    print("  -> project/docs/knowledge-graph.json")
    print("  -> project/docs/knowledge-graph.md")
    print("  -> project/docs/knowledge-graph.dot")
    print("  -> project/web/knowledge-graph.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
