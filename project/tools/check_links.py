"""Structural and link checker for the topic websites.

Scans every project/web/topics/<slug>/index.html plus the homepage and reports:
  * relative href/src targets that do not exist on disk
  * internal #anchor links that have no matching id
  * missing or malformed <meta name="topic-..."> tags
  * missing KaTeX / physics.css / physics.js references
  * leftover placeholder text and unrendered LaTeX delimiters
  * sections required by the topic-page contract that are absent

Run with:  .venv/bin/python -I project/tools/check_links.py
Exit code 0 when no errors, 1 otherwise.  Warnings never fail the run.
"""

from __future__ import annotations

import html as htmllib
import json
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
TOPICS = WEB / "topics"

REQUIRED_META = ["topic-title", "topic-slug", "topic-priority", "topic-summary"]
REQUIRED_SECTIONS = ["overview", "theory", "formulas", "problems", "calculators", "simulations"]
# A topic page lives in project/web/topics/<slug>/ - TWO levels below the web
# root - so the shared assets are at ../../assets/... and the homepage at
# ../../index.html.  The one-level form (../assets/...) resolves to
# project/web/topics/assets/... which does not exist.
REQUIRED_ASSETS = [
    "../../assets/css/physics.css",
    "../../assets/js/physics.js",
]
WRONG_DEPTH = re.compile(r"""["']\.\./(?:assets/|index\.html)""")

# The curriculum's topic list.  A link to one of these that has not been built
# yet is a concurrency artefact, not a defect: the other topic's agent is
# writing it right now.  It is reported as a warning so the final completeness
# gate can catch it, but it does not fail the link check.
TOPIC_SLUGS = [
    "kinematics-1d", "kinematics-2d", "uncertainties", "forces", "equations-of-motion",
    "work-and-energy", "potential-energy", "energy-conservation", "collisions", "rotation",
    "harmonic-motion", "gravitation", "thermodynamics", "heat-pumps",
    "sustainability-flywheels", "electric-charges-fields", "electric-potential-currents",
    "magnetic-fields-forces", "sources-magnetic-field", "electromagnetic-induction",
    "generators-motors",
]
TOPIC_SIBLING_RE = re.compile(r"^\.\./([a-z0-9][a-z0-9-]*)/index\.html$")

# Elements whose id is created at RUNTIME by physics.js.  Phys.calculator builds
# its panel with el("div", {class:"calc", id: spec.id}) and physics.js adds the
# matching "-eq" span, so an <a href="#some-calc-id"> written in the page's own
# text resolves correctly in the browser even though the id never appears in
# the static HTML.  Collecting them from the page's scripts lets the anchor
# check reflect what the browser actually does.
RUNTIME_ID_RE = re.compile(r"""\bid\s*:\s*["']([^"']+)["']""")

PLACEHOLDERS = [
    "lorem ipsum", "todo", "tbd", "coming soon", "placeholder",
    "xxx", "fixme", "your text here", "add content",
]
# physics.js configures KaTeX auto-render with the delimiters $$...$$,
# \[...\], $...$ and \(...\), so ALL of those are legitimately rendered at
# runtime.  A "leak" is a $ delimiter that has no partner - that is what
# actually fails to render.  The old check flagged every bare "$$", which
# fired 1159 false positives on correct pages.
DISPLAY_MATH = re.compile(r"\$\$.*?\$\$", re.S)

# A published page must not need the network: every script and stylesheet it
# loads has to be vendored.  An ordinary external hyperlink in prose is fine -
# a student may want to read the Wikipedia article - but a <script src> or a
# <link href> pointing at a CDN means the page breaks offline.
CDN_ASSET_RE = re.compile(
    r"""<(?:script|link)\b[^>]*\b(?:src|href)\s*=\s*["'](https?://[^"']+)["']""",
    re.I)

HREF_RE = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", re.I)
ID_RE = re.compile(r"""\bid\s*=\s*["']([^"']+)["']""", re.I)
META_RE = re.compile(r"""<meta\s+name\s*=\s*["']([^"']+)["']\s+content\s*=\s*["']([^"']*)["']""", re.I)
SECTION_RE = re.compile(r"""<section[^>]*\bid\s*=\s*["']([^"']+)["']""", re.I)
CLASS_RE = re.compile(r"""class\s*=\s*["']([^"']*)["']""", re.I)


def strip_tags(s: str) -> str:
    """Remove markup, but keep the text a browser would actually show.

    The tag pattern deliberately requires the '<' to be followed by a letter,
    '/', '!' or '?' - exactly the characters the HTML5 tokenizer treats as the
    start of a tag.  A bare "<" followed by a space or a digit is ordinary text
    in a browser, and physics prose uses it constantly ("mg < T < Mg", "v < v0").
    Matching those as tags used to delete the rest of the line up to the next
    ">", which swallowed the closing '$' of an inline formula and produced
    bogus "unpaired '$' delimiter" warnings.
    """
    s = re.sub(r"<script\b.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style\b.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"</?[A-Za-z][^>]*>", " ", s)
    s = re.sub(r"<[!/][^>]*>", " ", s)
    return htmllib.unescape(s)


# --- stray '<' detection ---------------------------------------------------
# Shared with project/tools/fix_lt_entities.py: the same tokenizer walk finds
# every '<' that a browser would parse as an unknown tag.
KNOWN_TAGS = set("""
a abbr address area article aside audio b base bdi bdo blockquote body br
button canvas caption cite code col colgroup data datalist dd del details
dfn dialog div dl dt em embed fieldset figcaption figure footer form h1 h2 h3
h4 h5 h6 head header hgroup hr html i iframe img input ins kbd label legend
li link main map mark menu meta meter nav noscript object ol optgroup option
output p param picture pre progress q rp rt ruby s samp script search section
select slot small source span strong style sub summary sup table tbody td
template textarea tfoot th thead time title tr track u ul var video wbr
svg desc clippath lineargradient radialgradient mask pattern image tspan
path circle rect line polygon polyline text g defs symbol use marker ellipse
stop
""".split())
_TAG_NAME_RE = re.compile(r"</?([A-Za-z][A-Za-z0-9]*)")
_SKIP_RE = re.compile(r"<(script|style)\b[^>]*>.*?</\1\s*>", re.S | re.I)
_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)


def find_stray_lt(raw: str) -> list[int]:
    """Offsets of every '<' that a browser would parse as an unknown tag."""
    skip = [(m.start(), m.end()) for m in _SKIP_RE.finditer(raw)]
    skip += [(m.start(), m.end()) for m in _COMMENT_RE.finditer(raw)]

    def in_skip(i: int) -> bool:
        return any(a <= i < b for a, b in skip)

    out: list[int] = []
    i = 0
    n = len(raw)
    while i < n:
        j = raw.find("<", i)
        if j < 0:
            break
        if in_skip(j):
            i = j + 1
            continue
        if raw.startswith("<!", j):
            k = raw.find(">", j)
            i = (k + 1) if k >= 0 else n
            continue
        m = _TAG_NAME_RE.match(raw, j)
        if m and m.group(1).lower() in KNOWN_TAGS:
            k = raw.find(">", m.end())
            i = (k + 1) if k >= 0 else n
            continue
        out.append(j)
        i = j + 1
    return out


def static_html(raw: str) -> str:
    """HTML with scripts, styles and comments removed.

    IDs and classes inside inline JavaScript (for example
    ``const id = "potential-energy-gravity-speed"``) are not elements and must
    not count as page ids for duplicate-id or anchor checks.
    """
    raw = re.sub(r"<script\b.*?</script\s*>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<style\b.*?</style\s*>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<!--.*?-->", " ", raw, flags=re.S)
    return raw


def check_common(path: Path, errors: list[str], warnings: list[str], *,
                 prose: bool = True) -> dict:
    """Checks that apply to EVERY page of the site, topic or central.

    ``prose`` is False for pages that legitimately contain source code - the
    rendered notebooks, whose code cells hold Python.  A '<' in a code cell
    and a '$' in a shell command are correct there, so the prose-only checks
    (stray '<', placeholder words, unpaired '$') are skipped; the structural
    checks (link targets, anchors, duplicate ids) always run.

    Returns the ids and the runtime ids so a caller can add its own
    page-specific checks.
    """
    rel = path.relative_to(ROOT)
    raw = path.read_text(encoding="utf-8", errors="replace")
    static = static_html(raw)
    ids = set(ID_RE.findall(static))
    sections = {s.lower() for s in SECTION_RE.findall(raw)}

    # ---- stray '<' in text content ---------------------------------------
    # A '<' followed by a letter starts a TAG in HTML, so "$v_2<v_3<v_1$"
    # is parsed as an unknown element and swallows the rest of the line.
    # The comparison operator has to be written as an HTML entity.
    strays = find_stray_lt(raw) if prose else []
    if strays:
        sample = raw[max(0, strays[0] - 40):strays[0] + 40].replace("\n", " ")
        # "&" + "lt;" so that this source line itself never contains a bare
        # "<" that a reader (or a rewriter) could mistake for markup.
        entity = "&" + "lt;"
        errors.append(
            f"{rel}: {len(strays)} stray '<' character(s) in text content "
            f"(first: {sample!r}) - a browser reads these as unknown tags; "
            f"write '{entity}' instead"
        )

    # ids that physics.js will create at runtime from the page's own specs
    runtime_ids = set()
    for m in RUNTIME_ID_RE.finditer(raw):
        rid = m.group(1)
        if rid:
            runtime_ids.add(rid)
            runtime_ids.add(rid + "-eq")

    # ---- asset + relative link targets ------------------------------------
    for target in HREF_RE.findall(static):
        if target.startswith(("http://", "https://", "mailto:", "data:", "javascript:")):
            continue
        if target.startswith("#"):
            anchor = target[1:]
            if anchor and anchor not in ids and anchor not in runtime_ids:
                errors.append(f"{rel}: dangling internal anchor {target}")
            continue
        filepart = target.split("#", 1)[0].split("?", 1)[0]
        if not filepart:
            continue
        # A URL may percent-encode spaces ("Work%20and%20Energy").  The browser
        # decodes that to a space before touching the file system, so the
        # checker has to decode it too, otherwise a perfectly working link to
        # a folder with a space in its name looks broken.
        filepart = urllib.parse.unquote(filepart)
        resolved = (path.parent / filepart).resolve()
        if not resolved.exists():
            # Notebook links and sibling-topic links are produced concurrently by
            # other agents; a missing target there is a warning, not an error.
            if "/notebooks/" in filepart:
                warnings.append(f"{rel}: notebook target not present yet: {target}")
                continue
            m = TOPIC_SIBLING_RE.match(filepart)
            if m and m.group(1) in TOPIC_SLUGS:
                warnings.append(f"{rel}: topic target not present yet: {target}")
                continue
            errors.append(f"{rel}: missing link target does not exist: {target}")

    # ---- content smells ----------------------------------------------------
    if prose:
        text = strip_tags(raw)
        low = text.lower()
        for p in PLACEHOLDERS:
            if re.search(rf"\b{re.escape(p)}\b", low):
                warnings.append(f"{rel}: possible placeholder text {p!r}")
        # Unpaired $ delimiters are the real rendering failure.  Remove the
        # well-formed display-math regions first, then look for a stray '$'.
        residual = DISPLAY_MATH.sub(" ", text)
        residual = re.sub(r"\\\[.*?\\\]", " ", residual, flags=re.S)
        residual = re.sub(r"\\\(.*?\\\)", " ", residual, flags=re.S)
        stray = residual.count("$")
        if stray % 2 == 1:
            warnings.append(f"{rel}: odd number of unpaired '$' delimiters ({stray}) "
                            f"- some math will not render")
        if "\\frac" in text and "katex" not in raw.lower():
            warnings.append(f"{rel}: literal \\frac with no KaTeX")

    # ---- the page must not need the network --------------------------------
    for m in CDN_ASSET_RE.finditer(raw):
        errors.append(
            f"{rel}: loads {m.group(1)} from the network - every script and "
            f"stylesheet has to be vendored so the page works offline"
        )

    # ---- duplicate ids -----------------------------------------------------
    # Two elements with the same id make every link to that id jump to the
    # first one, so the second is unreachable.
    seen: set[str] = set()
    for m in ID_RE.finditer(static):
        value = m.group(1)
        if value in seen:
            errors.append(f"{rel}: duplicate id {value!r} - links to it are ambiguous")
        seen.add(value)

    return {
        "file": str(rel),
        "bytes": len(raw.encode("utf-8")),
        "sections": sorted(sections),
        "ids": len(ids),
        "runtime_ids": len(runtime_ids),
    }


def check_page(path: Path, errors: list[str], warnings: list[str]) -> dict:
    """The topic-page contract: meta tags, the seven sections, the shared
    assets, and at least one calculator and one simulation."""
    rel = path.relative_to(ROOT)
    raw = path.read_text(encoding="utf-8", errors="replace")
    info = check_common(path, errors, warnings)
    ids = set(ID_RE.findall(static_html(raw)))
    sections = {s.lower() for s in SECTION_RE.findall(raw)}

    # ---- meta tags ---------------------------------------------------------
    metas = {m[0].lower(): m[1] for m in META_RE.findall(raw)}
    for key in REQUIRED_META:
        if key not in metas:
            errors.append(f"{rel}: missing <meta name=\"{key}\">")
        elif not metas[key].strip():
            errors.append(f"{rel}: <meta name=\"{key}\"> has empty content")
    summary = metas.get("topic-summary", "")
    if len(summary) > 180:
        warnings.append(f"{rel}: topic-summary is {len(summary)} chars (>180)")

    # ---- required sections -------------------------------------------------
    for sec in REQUIRED_SECTIONS:
        if sec not in sections:
            warnings.append(f"{rel}: no <section id=\"{sec}\">")

    # ---- shared assets -----------------------------------------------------
    for asset in REQUIRED_ASSETS:
        if asset not in raw:
            errors.append(f"{rel}: does not reference {asset}")
    if "katex" not in raw.lower():
        errors.append(f"{rel}: no KaTeX reference")
    # A one-level-deep asset/homepage reference resolves to a path that does
    # not exist, so the page renders with no CSS, no KaTeX and no physics.js.
    for m in WRONG_DEPTH.finditer(raw):
        errors.append(
            f"{rel}: wrong relative depth {m.group(0)} - a topic page lives two "
            f"levels below the web root, use ../../assets/... and ../../index.html"
        )

    n_calc = len(re.findall(r"Phys\.calculator\s*\(", raw))
    n_sim = len(re.findall(r"""class\s*=\s*["'][^"']*\bsim\b""", raw))
    if n_calc == 0:
        errors.append(f"{rel}: no Phys.calculator( ) call found")
    if n_sim == 0:
        errors.append(f"{rel}: no simulation element found")

    info["calculators"] = n_calc
    info["simulations"] = n_sim
    return info



def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    pages: list[dict] = []

    home = WEB / "index.html"
    if not home.exists():
        errors.append("project/web/index.html is missing")
    else:
        raw = home.read_text(encoding="utf-8", errors="replace")
        static_home = static_html(raw)
        for target in HREF_RE.findall(static_home):
            if target.startswith(("http://", "https://", "mailto:", "data:", "javascript:")):
                continue
            filepart = target.split("#", 1)[0].split("?", 1)[0]
            if not filepart:
                continue
            filepart = urllib.parse.unquote(filepart)
            if not (WEB / filepart).resolve().exists():
                errors.append(f"project/web/index.html: missing link target: {target}")
        if "ecosystem-data.js" not in raw:
            errors.append("project/web/index.html: does not reference assets/js/ecosystem-data.js")

    if not TOPICS.exists():
        errors.append("project/web/topics does not exist")
    else:
        for d in sorted(TOPICS.iterdir()):
            if not d.is_dir():
                continue
            idx = d / "index.html"
            if not idx.exists():
                warnings.append(f"project/web/topics/{d.name}: index.html not built yet")
                continue
            pages.append(check_page(idx, errors, warnings))

    # ---- the central pages -------------------------------------------------
    # The homepage, the exercise index, the exam-training page and the
    # notebook hub are part of the deliverable too, so they get the same
    # stray-'<', dangling-anchor, missing-target and duplicate-id checks as
    # the topic pages.  They have no topic meta tags and no calculators, so
    # only the common checks apply.
    for rel_path in ("index.html", "exercises/index.html", "exams/index.html",
                     "exam-mode/index.html", "notebooks/index.html",
                     "tools/index.html"):
        p = WEB / rel_path
        if not p.exists():
            warnings.append(f"project/web/{rel_path}: not built yet")
            continue
        info = check_common(p, errors, warnings)
        raw = p.read_text(encoding="utf-8", errors="replace")
        if "katex" not in raw.lower() and rel_path != "index.html":
            warnings.append(f"project/web/{rel_path}: no KaTeX reference")
        info["kind"] = "central"
        pages.append(info)

    # ---- the standalone visual cheatsheets ---------------------------------
    # These pages are self-contained (their own CSS and, in one case, inline
    # SVG), so they do not load KaTeX.  They are linked from the topic pages
    # and quick recaps, and their own navigation links must resolve.
    for rel_path in ("cheatsheets/thermodynamics_cheat_sheet.html",
                     "cheatsheets/electricity_relationships_cheatsheet.html"):
        p = WEB / rel_path
        if not p.exists():
            warnings.append(f"project/web/{rel_path}: not present")
            continue
        info = check_common(p, errors, warnings)
        info["kind"] = "cheatsheet"
        pages.append(info)

    # ---- the rendered notebooks --------------------------------------------
    # These were invisible to the checker until now, and that is how 53
    # notebook -> topic links were broken for months without anybody
    # noticing: the sweep stopped at the 26 pages above.  A rendered notebook
    # is prose AND source code, so the prose-only checks are skipped, but the
    # link targets, the anchors, the duplicate ids and the offline rule all
    # apply.  The notebook hub itself is already in the list above.
    nbdir = WEB / "notebooks"
    if nbdir.is_dir():
        for p in sorted(nbdir.rglob("*.html")):
            if p.parent == nbdir:
                # project/web/notebooks/index.html - the hub, already checked.
                continue
            info = check_common(p, errors, warnings, prose=False)
            raw = p.read_text(encoding="utf-8", errors="replace")
            if "katex" not in raw.lower():
                errors.append(f"{p.relative_to(ROOT)}: no KaTeX reference")
            info["kind"] = "notebook"
            pages.append(info)

    report = {
        "pages": len(pages),
        "errors": errors,
        "warnings": warnings,
        "details": pages,
    }
    out = ROOT / "project" / "docs" / "link-check-report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"pages checked : {len(pages)}")
    print(f"errors        : {len(errors)}")
    for e in errors:
        print("  ERROR  " + e)
    print(f"warnings      : {len(warnings)}")
    for w in warnings[:80]:
        print("  warn   " + w)
    if len(warnings) > 80:
        print(f"  ... and {len(warnings) - 80} more warnings")
    print("report -> " + str(out.relative_to(ROOT)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
