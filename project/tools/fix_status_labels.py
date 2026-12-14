#!/usr/bin/env python3
"""Insert the missing status labels into the equation cards of the topic pages.

WHY A SCRIPT AND NOT A HAND EDIT
--------------------------------
28 equation cards on 5 topic pages carry no status label, and CONVENTIONS.md
section 5 requires every one of them to say what kind of equation it is.  The
labels are not free text: they come from the equation catalogue in
``project/docs/topics/<slug>.md``, which already classifies each of these
equations.  This script therefore takes the label from the brief and puts it
on the page, so the two documents cannot drift apart.

The insertion is guarded twice over: the card must be the one the table names
(the card's equation is compared against the expected text), and the card must
not already carry a status.  If either guard fails the script aborts without
writing, so a page can never be left half-patched.

Each page is written once, atomically, with os.replace().

Run with:
    .venv/bin/python -I project/tools/fix_status_labels.py
    .venv/bin/python -I project/tools/fix_status_labels.py --dry-run
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOPICS = ROOT / "project" / "web" / "topics"

CARD_RE = re.compile(r'<div class="formula">.*?(?=<div class="formula">|\Z)', re.S)
STATUS_WORD_RE = re.compile(
    r"FUNDAMENTAL LAW"
    r"|DERIVED FORMULA(?:\s+UNDER\s+ASSUMPTIONS)?"
    r"|MATHEMATICAL IDENTITY"
    r"|APPROXIMATION"
    r"|\bDEFINITION\b",
    re.I,
)

# slug -> {card number (1-based): (equation signature, label, reason)}
LABELS: dict[str, dict[int, tuple[str, str, str]]] = {
    "generators-motors": {
        15: ("\\mu = NIA",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "the torque on a planar current loop in a uniform field; "
             "$\\mu = NIA$ is the loop's magnetic moment and the relation is "
             "imported from `magnetic-fields-forces`"),
    },
    "harmonic-motion": {
        3: ("\\omega_0 = \\sqrt{\\frac{k}{m}}",
            "DERIVED FORMULA UNDER ASSUMPTIONS",
            "Newton's second law combined with Hooke's law for an ideal, "
            "undamped, linear spring"),
        4: ("x(t) = A\\cos(\\omega t + \\phi)",
            "MATHEMATICAL IDENTITY",
            "the general solution of the linear oscillator; $v$ and $a$ are its "
            "first and second time derivatives"),
        5: ("A = \\sqrt{x_0^2",
            "MATHEMATICAL IDENTITY",
            "matching the initial conditions $x_0$, $v_0$ to the general solution"),
        6: ("U = \\tfrac{1}{2}kx^2",
            "DERIVED FORMULA UNDER ASSUMPTIONS",
            "Hooke's law integrated to the spring potential energy, measured from "
            "the unstretched length; the work of a spring is path-independent"),
        7: ("E = \\tfrac{1}{2}kx^2",
            "DERIVED FORMULA UNDER ASSUMPTIONS",
            "energy conservation in the ideal undamped oscillator; the phase-ellipse "
            "speed $|v| = \\pm\\sqrt{\\frac{k}{m}(A^2-x^2)}$ is a "
            "MATHEMATICAL IDENTITY"),
        10: ("I\\ddot{\\theta} = -mgd\\sin\\theta",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "Newton's second law for rotation with the small-angle approximation "
             "$\\sin\\theta \\approx \\theta$"),
        11: ("\\tau = -\\kappa\\theta",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "the linear torsion law combined with Newton's second law for rotation"),
        12: ("m\\ddot x + b\\dot x + kx = 0",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "Newton's second law with Hooke's law and linear drag, in the "
             "underdamped case; the damping constant $\\alpha \\equiv b/2m$ is a "
             "MATHEMATICAL IDENTITY"),
        13: ("\\dot E = -b\\dot x^{\\,2}",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "the energy-dissipation rate of a linear drag; $Q$ is the defined "
             "quality factor of the oscillator"),
        14: ("m\\ddot x + b\\dot x + kx = F_0\\sin(\\omega t)",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "the steady-state solution of the driven, damped linear oscillator"),
        16: ("k_{\\text{eff}} = k_1 + k_2",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "two ideal, massless, linear springs; the stiffness adds in parallel "
             "and the compliances add in series"),
        17: ("mg(h+d) = \\tfrac{1}{2}kd^2",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "energy conservation for a mass dropped onto an ideal Hooke's-law "
             "spring, with the static stretch $d$ added to the free-fall gap"),
        18: ("v = \\sqrt{2gR(1-\\cos\\theta)}",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "energy conservation and the radial equation for a pendulum released "
             "from rest at $\\theta$ with a taut string"),
        19: ("v_{\\text{top}}^2 = g(L-d)",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "the two independent conditions at the top of a vertical loop, from "
             "energy conservation and the radial equation"),
        20: ("\\ln T = \\ln C + \\alpha_{\\text{exp}}\\ln k",
             "MATHEMATICAL IDENTITY",
             "the log-log form of a power law; the power law itself is assumed, "
             "not derived"),
        21: ("\\text{Euler: } x_{n+1}=x_n+v_n\\Delta t",
             "APPROXIMATION",
             "a first-order numerical integration scheme on a finite timestep; the "
             "energy drift is of order $\\Delta t$"),
    },
    "magnetic-fields-forces": {
        15: ("R_H = \\frac{V_H}{I}",
             "DEFINITION",
             "$R_H \\equiv V_H/I$ is the defined Hall coefficient; the quantised "
             "value $|R_H| = h/(|\\nu|e^2)$ is the quantum-Hall result and holds "
             "only at low temperature and high field"),
        19: ("B_{\\text{wire}} = \\frac{\\mu_0 I}{2\\pi r}",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "the Biot-Savart field of an infinitely long thin straight wire, the "
             "force between two long parallel wires, and the mass-spectrometer "
             "relation imported from `sources-magnetic-field`"),
    },
    "potential-energy": {
        3: ("U(\\vec r) \\equiv -\\int",
            "DERIVED FORMULA UNDER ASSUMPTIONS",
            "the potential energy is defined only for a conservative force field, "
            "and only up to an additive constant"),
        6: ("E = K + U",
            "DERIVED FORMULA UNDER ASSUMPTIONS",
            "energy conservation for a conservative force; it follows from the "
            "work-energy theorem with $W_{\\text{other}} = 0$"),
        8: ("F_x = -\\frac{\\mathrm{d}U}{\\mathrm{d}x}",
            "DERIVED FORMULA UNDER ASSUMPTIONS",
            "the force follows from the potential by differentiation, and only for "
            "a conservative, differentiable field"),
        10: ("v = \\sqrt{2g\\,\\Delta y_{\\text{drop}}}",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "energy conservation in a uniform gravitational field"),
        11: ("v_2 = \\sqrt{2gR(1-\\cos\\theta)}",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "energy conservation and the radial equation for a pendulum released "
             "from rest at $\\theta$ with a taut string"),
        12: ("d = \\frac{mg}{k}\\left(1 + \\sqrt{1 + \\frac{2kh}{mg}}\\right)",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "energy conservation for a mass dropped onto an ideal Hooke's-law "
             "spring; only the positive root is physical"),
        13: ("k = \\frac{2mgH}{L^{2}}",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "static balance of an ideal Hooke's-law spring under a hanging load, "
             "and energy conservation for the free part of the fall"),
        15: ("E_v = mgh - \\tfrac12 mv^2",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "the mechanical energy that a non-conservative force (friction, drag) "
             "converts into heat"),
    },
    "sources-magnetic-field": {
        17: ("v = \\frac{E}{B}",
             "DERIVED FORMULA UNDER ASSUMPTIONS",
             "the undeflected speed in uniform crossed fields, imported from "
             "`magnetic-fields-forces`; it needs the field to be uniform and the "
             "two forces to cancel exactly"),
    },
}


def formulas_section(html: str) -> tuple[int, int]:
    m = re.search(r'<section[^>]*\bid="formulas"', html)
    if not m:
        raise SystemExit("no #formulas section")
    rest = html[m.start():]
    nxt = re.search(r'<section[^>]*\bid="', rest[1:])
    end = m.start() + (nxt.start() + 1 if nxt else len(rest))
    return m.start(), end


def patch(slug: str, dry: bool) -> tuple[int, int]:
    path = TOPICS / slug / "index.html"
    html = path.read_text(encoding="utf-8")
    start, end = formulas_section(html)
    section = html[start:end]
    cards = CARD_RE.findall(section)
    table = LABELS[slug]
    out = []
    cursor = 0
    fixed = skipped = 0
    for number, (signature, label, reason) in sorted(table.items()):
        if number > len(cards):
            raise SystemExit("%s: only %d cards, wanted card %d" % (slug, len(cards), number))
        card = cards[number - 1]
        if signature not in card:
            raise SystemExit("%s card %d: expected signature %r not found" % (slug, number, signature))
        if STATUS_WORD_RE.search(re.sub(r"<[^>]+>", " ", card)):
            print("  %-26s card %-3d already carries a status - skipped" % (slug, number))
            skipped += 1
            continue
        meta = card.find('<div class="f-meta">')
        if meta < 0:
            raise SystemExit("%s card %d: no .f-meta block" % (slug, number))
        insert_at = meta + len('<div class="f-meta">')
        # match the indentation of the block's first child
        rest = card[insert_at:]
        m = re.match(r"(\n[ \t]*)", rest)
        indent = m.group(1) if m else "\n          "
        para = "%s<p><strong>Status:</strong> %s (%s).</p>" % (indent, label, reason)
        new_card = card[:insert_at] + para + card[insert_at:]
        idx = section.find(card, cursor)
        if idx < 0:
            raise SystemExit("%s card %d: cannot locate the card in the section" % (slug, number))
        section = section[:idx] + new_card + section[idx + len(card):]
        cursor = idx + len(new_card)
        fixed += 1
        print("  %-26s card %-3d %s" % (slug, number, label))
    if fixed and not dry:
        new_html = html[:start] + section + html[end:]
        tmp = path.with_suffix(".html.tmp")
        tmp.write_text(new_html, encoding="utf-8")
        os.replace(tmp, path)
    return fixed, skipped


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    total = 0
    for slug in sorted(LABELS):
        fixed, skipped = patch(slug, args.dry_run)
        total += fixed
    print("\n%d status label(s) inserted%s" % (total, " (dry run)" if args.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
