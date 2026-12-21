"""Check every topic page against the structural contract in CONVENTIONS.md §5.

WHY
---
The topic verifiers are language models; they can tell you that a page "looks
complete", but they cannot count reliably across 21 pages.  This tool does the
counting, deterministically, for the parts of the contract that are countable
FROM THE SOURCE FILE.

WHAT IS CHECKED HERE AND WHAT IS NOT
------------------------------------
Three parts of the contract are RUNTIME properties: a calculator panel is
mounted and works, a simulation canvas is actually painted, KaTeX has
rendered.  Those are checked by project/tools/runtime_check.js, which loads
every page in a real browser.  This file deliberately does not duplicate them;
it checks the things that are visible in the source:

  * the HTML is well formed: every <section> and every block container is
    closed, and nothing is closed that was never opened;
  * the seven required sections, present and non-empty;
  * the required <meta> tags, present, non-empty and not template placeholders;
  * the relative paths to KaTeX, physics.css and physics.js;
  * the theory callouts (derivation / assumption / warning / exam);
  * the formula cards: one per important equation, each with a variable list,
    plus a quick-reference table;
  * the problem guides: the five labelled parts, the three difficulty levels
    and a reasonable number of problem categories;
  * the calculators: at least two panels, built with Phys.calculator, each
    spec declaring fields, steps and a method;
  * the simulations: a canvas, adjustable parameters, governing equations;
  * the exercise rows (an id and a source);
  * the notebook link.

WHAT THE PAGES ACTUALLY LOOK LIKE
---------------------------------
The pages are written by different agents, so they do not share one markup
shape.  This checker therefore matches the SHAPE THE CONTRACT DESCRIBES, not
one particular shape:

  * a calculator panel is mounted at run time by Phys.calculator(spec); the
    static file holds only a placeholder <div id="calc-...">.  The spec may be
    an object literal (Phys.calculator({...})) or a named object handed to a
    helper (mountCalc(spec, "calc-slot-1")), and the solve function may be a
    "solve:" key or a "solve(values) { ... }" method;
  * the canvas ids are not standardised ("pj-canvas", "sho-scene",
    "sim1-canvas", ...), so a canvas is recognised by the element, not by its
    id;
  * adjustable parameters may be <input type="range">, <input type="number">,
    a <select>, or inputs created at run time;
  * the exercise tables come in several shapes (a 7-column table, a 4-column
    table, a list with <span class="ex-id">), so an exercise id is recognised
    both as an ex-id span and as the first cell of a table row;
  * the sources are cited in a table column, as a prose note, or as the file
    name of the official text, so the citation is matched loosely.

Run with:
    .venv/bin/python -I project/tools/check_topic_structure.py
    .venv/bin/python -I project/tools/check_topic_structure.py --json

Exit code 0 when every page satisfies the contract, 1 otherwise.  The report is
written to project/docs/topic-structure-report.json.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
TOPICS = WEB / "topics"
REPORT = ROOT / "project" / "docs" / "topic-structure-report.json"

SECTIONS = ["overview", "theory", "formulas", "problems", "calculators",
            "simulations", "exercises"]
METAS = ["topic-title", "topic-slug", "topic-priority", "topic-summary",
         "topic-lectures", "topic-chapters"]
CALLOUTS = ["derivation", "assumption", "warning", "exam"]
GUIDE_PARTS = ["Problem recognition", "Method selection", "Solution",
               "Verification", "Exam advice"]
LEVELS = ["basic", "standard", "hard"]

# The containers whose nesting has to balance.  A <section> that is never
# closed swallows every section after it into the DOM, and an unclosed <div>
# nests the rest of the page one level deeper than the stylesheet expects.
BLOCK_TAGS = ["section", "div", "table", "dl", "ul", "ol", "details"]
BLOCK_RE = re.compile(r"<(/?)(" + "|".join(BLOCK_TAGS) + r")\b[^>]*>", re.I)


def section(s: str, sid: str) -> str:
    """Return the inner HTML of <section id="...">, nested sections included."""
    m = re.search(r'<section[^>]*id="' + re.escape(sid) + r'"[^>]*>', s)
    if not m:
        return ""
    depth = 0
    pos = m.end()
    while True:
        t = re.search(r"<(/?)section\b[^>]*>", s[pos:], re.I)
        if not t:
            return s[m.end():]
        depth += -1 if t.group(1) else 1
        pos += t.end()
        if depth == 0:
            return s[m.end():pos]


def strip_tags(s: str) -> str:
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def plain(html: str) -> str:
    """The visible text of a markup fragment."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip()


def balance_errors(s: str) -> list[str]:
    """Report unbalanced block tags.

    The script and style blocks are blanked first (keeping the line count, so
    that the reported line numbers still point at the right place), because
    their contents are not markup.
    """
    def blank(m: re.Match) -> str:
        return re.sub(r"[^\n]", " ", m.group(0))

    body = re.sub(r"<script\b.*?</script>", blank, s, flags=re.S | re.I)
    body = re.sub(r"<style\b.*?</style>", blank, body, flags=re.S | re.I)

    stack: list[tuple[str, int]] = []
    errors: list[str] = []
    for m in BLOCK_RE.finditer(body):
        name = m.group(2).lower()
        line = body[:m.start()].count("\n") + 1
        if m.group(1):  # a closing tag
            if stack and stack[-1][0] == name:
                stack.pop()
            else:
                top = stack[-1] if stack else ("-", 0)
                errors.append(f"</{name}> on line {line} closes nothing "
                              f"(the innermost open element is <{top[0]}> "
                              f"from line {top[1]})")
                if stack:
                    stack.pop()
        else:
            if m.group(0).rstrip().endswith("/>"):
                continue
            stack.append((name, line))
    for name, line in stack:
        errors.append(f"<{name}> opened on line {line} is never closed")
    return errors


def div_cards(html: str, css_class: str) -> list[str]:
    """Split a markup fragment into the <div class="css_class"> cards it holds."""
    out: list[str] = []
    pos = 0
    open_re = re.compile(r"<div\b[^>]*class=\"[^\"]*\b" + re.escape(css_class) +
                         r"\b[^\"]*\"[^>]*>", re.I)
    tag_re = re.compile(r"<(/?)div\b[^>]*>", re.I)
    while True:
        m = open_re.search(html, pos)
        if not m:
            return out
        depth = 1
        p = m.end()
        while depth > 0:
            t = tag_re.search(html, p)
            if not t:
                p = len(html)
                break
            depth += -1 if t.group(1) else 1
            p = t.end()
        out.append(html[m.start():p])
        pos = p


def check_page(path: Path) -> dict:
    slug = path.parent.name
    s = path.read_text(encoding="utf-8")
    problems: list[str] = []

    # --- HTML well formedness
    for err in balance_errors(s):
        problems.append("HTML is not well formed: " + err)

    # --- sections
    sec = {k: section(s, k) for k in SECTIONS}
    for k, v in sec.items():
        if not v:
            problems.append(f"section #{k} missing")
        elif len(strip_tags(v)) < 400:
            problems.append(f"section #{k} is nearly empty ({len(strip_tags(v))} chars)")

    # --- meta tags
    metas = {}
    for name in METAS:
        m = re.search(r'<meta\s+name="' + re.escape(name) + r'"\s+content="([^"]*)"', s)
        if not m:
            problems.append(f'<meta name="{name}"> missing')
            metas[name] = ""
        else:
            metas[name] = m.group(1)
            if not m.group(1).strip():
                problems.append(f'<meta name="{name}"> is empty')
    summary = metas.get("topic-summary", "")
    if len(summary) > 180:
        problems.append(f"topic-summary is {len(summary)} chars (> 180)")
    if re.search(r"TOPIC NAME|TOPIC-SLUG|HIGH\|MEDIUM\|LOW|One sentence",
                 summary + metas.get("topic-title", "")):
        problems.append("a meta tag still holds the template placeholder")
    priority = metas.get("topic-priority", "")
    if priority and priority not in ("HIGH", "MEDIUM", "LOW"):
        problems.append(f'topic-priority is "{priority}" (must be HIGH, MEDIUM or LOW)')
    if metas.get("topic-slug") and metas["topic-slug"] != slug:
        problems.append(f'topic-slug is "{metas["topic-slug"]}" but the page lives in "{slug}"')

    # --- asset paths
    for want in ["../../assets/vendor/katex/katex.min.js",
                 "../../assets/vendor/katex/auto-render.min.js",
                 "../../assets/css/physics.css",
                 "../../assets/js/physics.js"]:
        if want not in s:
            problems.append(f"does not reference {want}")

    # --- theory callouts
    theory = sec["theory"]
    for c in CALLOUTS:
        if f"callout {c}" not in theory and f"callout {c}" not in s:
            problems.append(f"no .callout.{c} anywhere on the page")

    # --- formula cards
    formulas = sec["formulas"]
    cards = div_cards(formulas, "formula")
    if len(cards) < 5:
        problems.append(f"only {len(cards)} .formula card(s)")
    no_vars = [i for i, c in enumerate(cards)
               if not re.search(r"<(dl|table|ul)\b", c)]
    if no_vars:
        problems.append(f"{len(no_vars)} formula card(s) define no variables "
                        f"(no <dl>, <table> or <ul>): card {no_vars[0]}"
                        + (f" and {len(no_vars) - 1} more" if len(no_vars) > 1 else ""))
    if "table-wrap" not in formulas:
        problems.append("no quick-reference table in #formulas")

    # --- problem guides
    problems_s = sec["problems"]
    low = problems_s.lower()
    for part in GUIDE_PARTS:
        if part.lower() not in low:
            problems.append(f"#problems does not contain the part '{part}'")
    for lvl in LEVELS:
        if not re.search(r"\b" + lvl + r"\b", low):
            problems.append(f"#problems has no '{lvl}' level")
    n_cat = len(re.findall(r"<h3\b", problems_s, re.I))
    if n_cat < 3:
        problems.append(f"#problems has only {n_cat} problem categories (at least 3)")

    # --- calculators
    calc_s = sec["calculators"]
    # A calculator panel is mounted into an empty placeholder <div id="..."></div>;
    # the panel itself is built at run time by Phys.calculator.  Older pages
    # used ids starting with "calc-", newer ones use descriptive semantic ids
    # (coulomb-force, gravitation-force-between-masses, ...), so count every
    # empty id-bearing placeholder inside #calculators.
    n_panels = len(re.findall(
        r'<div\b[^>]*\bid="calc-slot[^"]*"[^>]*>'
        r'|<div\b[^>]*\bid="[^"]+"[^>]*>\s*</div\s*>', calc_s, re.I))
    if n_panels < 2:
        problems.append(f"only {n_panels} calculator placeholder(s) in #calculators "
                        f"(at least 2 required)")
    if "Phys.calculator(" not in s:
        problems.append("no Phys.calculator( call: the calculators are not built")
    # The spec may be an object literal or a named object; the solve function
    # may be a "solve:" key or a "solve(values) { ... }" method.
    for key, pattern in (("fields:", r"\bfields\s*:"),
                         ("steps:", r"\bsteps\s*:"),
                         ("method:", r"\bmethod\s*:"),
                         ("solve", r"\bsolve\s*:|\bsolve\s*\(\s*\w*\s*\)\s*\{")):
        if not re.search(pattern, s):
            problems.append(f"no calculator spec declares a '{key}'")

    # --- simulations
    sim_s = sec["simulations"]
    n_sim = len(re.findall(r"<canvas\b", sim_s))
    if n_sim < 1:
        problems.append("no simulation canvas in #simulations")
    adjustable = (re.search(r'type="range"', sim_s) or re.search(r'type="number"', sim_s)
                  or re.search(r'type="select"', sim_s)
                  or re.search(r'createElement\("input"\)', s))
    if not adjustable:
        problems.append("no adjustable parameter (no range/number/select input)")
    if "governing" not in sim_s.lower() and "equation" not in sim_s.lower():
        problems.append("#simulations never states the governing equations")

    # --- exercises
    ex_s = sec["exercises"]
    n_ex = len(re.findall(r'class="[^"]*\bex-id\b', ex_s))
    n_ex += len(re.findall(r"<tr[^>]*>\s*<t[dh][^>]*>(.*?)</t[dh]>", ex_s, re.S))
    if n_ex < 5:
        problems.append(f"only {n_ex} exercise id(s) in #exercises")
    if not (re.search(r"source", ex_s, re.I) or re.search(r"official", ex_s, re.I)
            or re.search(r"\.txt", ex_s)):
        problems.append("#exercises never cites a source")

    # --- notebook link
    if not re.search(r'href="[^"]*_main\.ipynb"', s):
        problems.append("no link to the topic notebook (*_main.ipynb)")

    return {
        "slug": slug,
        "bytes": path.stat().st_size,
        "sections": {k: len(strip_tags(v)) for k, v in sec.items()},
        "formulaCards": len(cards),
        "simulations": n_sim,
        "calculators": n_panels,
        "exerciseRows": n_ex,
        "summaryChars": len(summary),
        "problems": problems,
        "ok": not problems,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    rows = [check_page(p) for p in sorted(TOPICS.glob("*/index.html"))]
    bad = [r for r in rows if not r["ok"]]
    REPORT.write_text(json.dumps({"pages": len(rows), "bad": len(bad), "detail": rows},
                                 indent=2), encoding="utf-8")
    if args.json:
        print(json.dumps({"pages": len(rows), "bad": [r["slug"] for r in bad]}, indent=2))
    else:
        for r in bad:
            print(f"ISSUE {r['slug']}")
            for p in r["problems"]:
                print(f"        {p}")
        print(f"\n{len(rows) - len(bad)}/{len(rows)} topic page(s) satisfy the structural contract")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
