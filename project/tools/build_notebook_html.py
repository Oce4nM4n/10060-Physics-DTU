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
import re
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

# --------------------------------------------------------------------------
# Post-processing of the HTML nbconvert writes.
#
# Two things are wrong with nbconvert's output as it stands.
#
# 1. IT DEPENDS ON A CDN.  The template pulls MathJax 2.7.7 and require.js
#    from cdnjs.cloudflare.com.  Every other page of this site is
#    self-contained - it works from file:// with no network - so the notebook
#    pages would be the odd ones out.  KaTeX is already vendored for the rest
#    of the site, and KaTeX can render everything in these notebooks, so the
#    MathJax block is replaced with the vendored KaTeX.
#
#    require.js is only needed for ipywidgets, and no notebook here uses a
#    widget, so its script tag is removed as well.
#
# 2. ITS LINKS ARE WRONG FOR THE PUBLISHED LOCATION.  A notebook lives at
#    project/notebooks/<topic>/ and links to the topic website as
#    "../../web/topics/<slug>/index.html", which is correct there.  The
#    published page lives one level up, at project/web/notebooks/<topic>/,
#    where the same path resolves to project/web/web/topics/... - a 404.
#    The published copy gets the "web/" segment dropped.
# --------------------------------------------------------------------------

MATHJAX_BLOCK = re.compile(
    r"<!-- Load mathjax -->.*?<!-- End of mathjax configuration -->", re.S)

REQUIRE_TAG = re.compile(
    r'<script src="https://cdnjs\.cloudflare\.com/ajax/libs/require\.js/'
    r'[^"]*"></script>')

# Only href attributes are rewritten: the text of a link is prose and must
# not be touched.
HREF_WEB_PREFIX = re.compile(r'(href=")(\.\./\.\./web/)')

# The preserved course notebooks carry their stored outputs, and one of them
# (Gravitation) contains an HTML widget that pulls the Font Awesome icon font
# from a CDN.  The notebook itself is the student's archive and is left
# exactly as it is; but the PUBLISHED page has to work offline like every
# other page of this site, so the external asset tags are stripped from the
# rendered HTML.  The icon glyphs are the only thing that is lost, and the
# page is perfectly readable without them.
EXTERNAL_SCRIPT = re.compile(
    r"""<script\b[^>]*\bsrc\s*=\s*["']https?://[^"']*["'][^>]*>\s*</script>""",
    re.I)
EXTERNAL_LINK = re.compile(
    r"""<link\b[^>]*\bhref\s*=\s*["']https?://[^"']*["'][^>]*>""",
    re.I)

# A heading, with the id attribute first (the shape nbconvert writes) and the
# "anchor-link" paragraph mark it puts inside the heading.
HEADING_RE = re.compile(
    r'(?P<pre><h(?P<level>[1-6])\s+id=")'
    r'(?P<id>[^"]+)'
    r'(?P<post>"[^>]*>)'
    r'(?P<text>(?:(?!</h(?P=level)>).)*?)'
    r'(?P<anchor>(?P<apre><a[^>]*?href=")#(?P<anchorid>[^"]+)(?P<apost>"))?'
    r'</h(?P=level)>',
    re.S)

KATEX_BLOCK = r"""<!-- Maths is rendered with the vendored KaTeX.
     nbconvert's template pulls MathJax from a CDN, which would make the
     notebook pages the only pages on this site that need a network
     connection to be readable.  KaTeX is already vendored for the rest of
     the site, so the notebook pages use it too. -->
<link rel="stylesheet" href="@@REL@@/assets/vendor/katex/katex.min.css">
<script defer src="@@REL@@/assets/vendor/katex/katex.min.js"></script>
<script defer src="@@REL@@/assets/vendor/katex/auto-render.min.js"></script>
<script>
  window.addEventListener("DOMContentLoaded", function () {
    if (typeof renderMathInElement !== "function") return;
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "\\[", right: "\\]", display: true},
        {left: "$", right: "$", display: false},
        {left: "\\(", right: "\\)", display: false}
      ],
      ignoredTags: ["script", "noscript", "style", "textarea", "pre",
                    "code", "option"]
    });
  });
</script>
<!-- End of mathjax configuration -->"""


def dedupe_heading_ids(raw: str) -> tuple[str, int]:
    """Make every heading id on the page unique.

    nbconvert turns a markdown heading into

        <h4 id="Problem">Problem<a class="anchor-link" href="#Problem">¶</a></h4>

    and the preserved course notebooks have several headings with the same
    text ("Problem", "Solution"), so the published page carries the same id
    several times.  An id must be unique in a document: a link to it can only
    reach the first element that carries it, so every link to the second
    "Problem" silently lands on the first one.

    The first occurrence keeps its id; later ones become "Problem-2",
    "Problem-3" and so on.  Each heading's own anchor link is moved with it,
    so the paragraph mark still points at its own heading.
    """
    counts: dict[str, int] = {}
    renamed = 0

    def repl(m: re.Match) -> str:
        nonlocal renamed
        old = m.group("id")
        counts[old] = counts.get(old, 0) + 1
        n = counts[old]
        new = old if n == 1 else "%s-%d" % (old, n)
        if n > 1:
            renamed += 1
        out = m.group("pre") + new + m.group("post") + m.group("text")
        if m.group("anchorid"):
            out += (m.group("apre") + "#" + new + m.group("apost"))
        out += "</h%s>" % m.group("level")
        return out

    out = HEADING_RE.sub(repl, raw)
    return out, renamed


def _title_of(raw: str) -> str:
    """Best effort title for the page: the first h1, else the <title>."""
    m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    if m:
        return re.sub(r"<[^>]+>", " ", m.group(1)).strip()
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return re.sub(r"<[^>]+>", " ", m.group(1)).strip() if m else "Notebook"


def _esc_attr(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def wrap_in_shell(raw: str, rel: str) -> tuple[str, bool]:
    """Wrap nbconvert's output in the shared site shell.

    Adds the topbar (mobile) / sticky sidebar (desktop), a back link to the
    notebook's topic page, the theme toggle and the search chrome, then loads
    physics.js so theme toggle, ⌘K search and the sticky section index work
    exactly like on the topic pages. Idempotent: a page that already carries
    the shell is returned unchanged.
    """
    if "class=\"notebook-page\"" in raw:
        return raw, False

    # physics.css once, right before the closing head tag.
    if "</head>" in raw:
        raw = raw.replace("</head>",
                          '<link rel="stylesheet" href="%s/assets/css/physics.css">\n</head>' % rel, 1)
    else:
        return raw, False

    title = _title_of(raw)
    m = re.search(r'href="([^"]*/topics/([^/]+?)/index\.html)"', raw)
    if m:
        topic_url, topic_label = m.group(1), m.group(2).replace("-", " ").title()
    else:
        topic_url, topic_label = rel + "/index.html", "Topic page"

    body_start = raw.find("<body")
    if body_start < 0:
        return raw, False
    body_end = raw.find(">", body_start)
    if body_end < 0:
        return raw, False
    body_open = body_end + 1
    raw = raw[:body_start] + '<body class="notebook-page">' + raw[body_end + 1:]

    open_shell = (
        '<div class="topbar">\n'
        '  <button class="menu-btn" type="button" aria-label="Open navigation">&#9776;</button>\n'
        '  <span class="tb-title">%s — Notebook</span>\n'
        '  <span class="spacer"></span>\n'
        '  <a class="btn btn-sm" href="%s">← %s</a>\n'
        '  <button class="btn btn-sm theme-toggle" type="button">Theme</button>\n'
        '</div>\n'
        '<div class="scrim"></div>\n'
        '<div class="layout">\n'
        '  <nav class="sidebar" aria-label="Notebook navigation">\n'
        '    <a class="sidebar-brand" href="%s/index.html">\n'
        '      <span class="sb-title">DTU 10060 Physics</span>\n'
        '      <span class="sb-sub">Learning ecosystem</span>\n'
        '    </a>\n'
        '    <h5>Notebook</h5>\n'
        '    <ul>\n'
        '      <li><a href="%s/notebooks/index.html">Notebook hub</a></li>\n'
        '      <li><a href="%s">%s</a></li>\n'
        '      <li><a href="%s/index.html">All topics</a></li>\n'
        '      <li><a href="%s/search.html">Search</a></li>\n'
        '    </ul>\n'
        '  </nav>\n'
        '  <div class="content"><div class="wrap">\n'
    ) % (_esc_attr(title), topic_url, _esc_attr(topic_label),
         rel, rel, topic_url, _esc_attr(topic_label), rel, rel)

    close_shell = (
        '</div></div>\n'
        '<script src="%s/assets/js/physics.js"></script>\n'
        '<script>Phys.initChrome({ themeKey: "phys-theme" });</script>\n'
    ) % rel

    close_pos = raw.rfind("</body>")
    if close_pos < 0:
        return raw, False
    new = raw[:body_open] + open_shell + raw[body_open:close_pos] + close_shell + raw[close_pos:]
    return new, True


def postprocess(out: Path) -> dict:
    """Make one converted notebook page self-contained and correctly linked.

    Returns a small report so the caller can fail loudly if a replacement
    did not happen: a page that still points at the CDN would look fine in
    a diff and still break offline.
    """
    raw = out.read_text(encoding="utf-8")

    # The site root is project/web; the page is somewhere below
    # project/web/notebooks, so the relative prefix is computed rather than
    # assumed.
    rel = os.path.relpath(ROOT / "project" / "web", out.parent)
    rel = rel.replace(os.sep, "/")

    # The replacement is passed as a function, not as a string: re.sub
    # interprets backslash escapes in a string replacement, so the "\\[" and
    # "\\(" in the delimiter list would arrive in the page as "\[" and "(" -
    # and a plain "(" delimiter turns every parenthesised phrase in the
    # notebooks into a piece of broken mathematics.
    block = KATEX_BLOCK.replace("@@REL@@", rel)
    new, n_math = MATHJAX_BLOCK.subn(lambda _m: block, raw)
    new, n_require = REQUIRE_TAG.subn("", new)
    new, n_links = HREF_WEB_PREFIX.subn(r"\1../../", new)
    new, n_ext_script = EXTERNAL_SCRIPT.subn("", new)
    new, n_ext_link = EXTERNAL_LINK.subn("", new)
    new, n_dup = dedupe_heading_ids(new)

    # Wrap in the shared site shell (topbar/sidebar, topic back link,
    # theme toggle, search chrome, physics.js).
    new, wrapped = wrap_in_shell(new, rel)

    if n_math != 1:
        raise ValueError("%s: expected exactly one MathJax block, found %d"
                         % (out.name, n_math))
    if new != raw:
        tmp = out.with_suffix(out.suffix + ".tmp")
        tmp.write_text(new, encoding="utf-8")
        os.replace(tmp, out)

    return {
        "katex": n_math,
        "requireRemoved": n_require,
        "linksFixed": n_links,
        "externalAssetsRemoved": n_ext_script + n_ext_link,
        "duplicateIdsFixed": n_dup,
    }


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

    # Make the page self-contained and correctly linked.  This runs on the
    # file nbconvert wrote, so a failure here is a failure of the build.
    post = {"katex": 0, "requireRemoved": 0, "linksFixed": 0,
            "externalAssetsRemoved": 0, "duplicateIdsFixed": 0}
    if out.exists() and not errors:
        try:
            post = postprocess(out)
        except Exception as exc:  # noqa: BLE001
            errors.append("post-processing failed: %s" % exc)

    return {
        "notebook": str(nb.relative_to(ROOT)),
        "html": str(out.relative_to(ROOT)) if out.exists() else None,
        "ipynb_copy": str(ipynb_copy.relative_to(ROOT)),
        "figuresCopied": figures_copied,
        "postprocessed": post,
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

    # A --slug run is a repair of one notebook, not a survey of the corpus, so
    # it writes its own report and leaves the aggregate alone - otherwise the
    # 48-notebook summary would silently shrink to the one page that was
    # rebuilt.
    report_path = REPORT
    if args.slug:
        report_path = REPORT.with_name("notebook-html-report.%s.json" % args.slug)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps({"results": results}, indent=2), encoding="utf-8")
    print("report -> " + str(report_path.relative_to(ROOT)))
    return 0 if npass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
