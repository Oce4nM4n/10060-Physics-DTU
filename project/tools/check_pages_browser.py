#!/usr/bin/env python3
"""Open every published page in a real browser and report what is wrong with it.

WHY
---
Most of the gates in this project read files.  They are good at catching a
broken link, a missing section or a formula KaTeX refuses - but they cannot
see what the browser actually does.  Three classes of defect need a browser:

  1. a JavaScript error at load time.  The page's markup is perfect, the
     link check passes, and the student sees a page whose calculators never
     mount;
  2. an asset that 404s in the browser but whose file exists on disk (a
     wrong relative path that happens to resolve for the link checker);
  3. maths that was never rendered, so the student sees ``$$x = 2$$`` instead
     of the equation.

This tool drives headless Chromium over EVERY HTML file under
``project/web`` and checks all three, plus broken images and leftover
placeholder text.  The report is written to
``project/docs/page-browser-check.json``.

THE SERVER RUNS INSIDE THIS PROCESS
-----------------------------------
The sandbox blocks loopback connections between processes, so the
``http.server`` thread is started in the same interpreter that opens the
browser.  The port is chosen by the operating system and printed.

RUN IT WITH THE GLOBAL PYTHON
------------------------------
Playwright is not in the project virtual environment (and no new dependency
may be added), so this script has to run with an interpreter that already has
it:

    /opt/homebrew/bin/python3 project/tools/check_pages_browser.py

The project virtual environment is not needed: the script uses nothing but
the standard library and Playwright.

    /opt/homebrew/bin/python3 project/tools/check_pages_browser.py --only index.html
"""

from __future__ import annotations

import argparse
import http.server
import json
import os
import socketserver
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
REPORT = ROOT / "project" / "docs" / "page-browser-check.json"

LAUNCH_ARGS = [
    "--disable-background-timer-throttling",
    "--disable-backgrounding-occluded-windows",
    "--disable-renderer-backgrounding",
    "--disable-features=CalculateNativeWinOcclusion",
]

# The probe runs inside the page.  It is deliberately written as one
# expression so it can be handed to page.evaluate() unchanged.
PROBE = r"""
() => {
  const problems = [];

  // Code cells are source, not prose: a "{" inside a Python f-string is not
  // a placeholder, and a LaTeX string inside a code cell is not unrendered
  // maths.  Every text node is therefore classified by its nearest
  // enclosing code/pre/script ancestor, not by its immediate parent.
  const SKIP = 'code, pre, script, style, annotation, textarea, .katex';
  const inSkipped = (node) => {
    const p = node.parentElement;
    return !!(p && p.closest && p.closest(SKIP));
  };

  // ---- leftover placeholder text -------------------------------------
  // Only the prose counts, so the visible text is collected from the text
  // nodes that are not inside a code cell.
  let prose = '';
  const pw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let pn;
  while ((pn = pw.nextNode())) {
    if (inSkipped(pn)) continue;
    prose += (pn.nodeValue || '') + '\n';
  }
  for (const token of ['{{', '}}', 'Lorem ipsum', 'PLACEHOLDER', 'FIXME', 'TODO']) {
    if (prose.includes(token)) {
      problems.push('the visible text still contains the placeholder ' + JSON.stringify(token));
    }
  }

  // ---- maths that was never rendered ---------------------------------
  // KaTeX replaces the source with .katex elements, so a surviving $...$
  // in the visible text is an equation the student cannot read.
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const rawMath = [];
  let node;
  while ((node = walker.nextNode())) {
    if (inSkipped(node)) continue;
    const t = node.nodeValue || '';
    if (/\$\$/.test(t) || /\$[^$\n]{1,300}\$/.test(t)) {
      rawMath.push(t.trim().slice(0, 120));
      if (rawMath.length >= 5) break;
    }
  }
  if (rawMath.length) {
    problems.push(rawMath.length + ' run(s) of unrendered maths are still visible, e.g. ' + JSON.stringify(rawMath[0]));
  }

  // ---- KaTeX errors ---------------------------------------------------
  const katexErrors = document.querySelectorAll('.katex-error');
  if (katexErrors.length) {
    problems.push(katexErrors.length + ' maths span(s) failed to render (KaTeX error)');
  }

  // ---- broken images ---------------------------------------------------
  const broken = [...document.images].filter(i => i.complete && i.naturalWidth === 0);
  if (broken.length) {
    problems.push(broken.length + ' image(s) did not load, e.g. ' + JSON.stringify(broken[0].getAttribute('src')));
  }

  // ---- empty structural sections --------------------------------------
  const empty = [...document.querySelectorAll('section, article')]
    .filter(el => el.offsetParent !== null)
    .filter(el => {
      const h = el.querySelector('h1, h2, h3');
      return !!h && !(el.innerText || '').replace(h.innerText, '').trim();
    })
    .map(el => el.querySelector('h1, h2, h3').innerText.trim());
  if (empty.length) {
    problems.push(empty.length + ' section(s) are empty, e.g. ' + JSON.stringify(empty[0]));
  }

  return {
    problems,
    katex: document.querySelectorAll('.katex').length,
    katexErrors: katexErrors.length,
    images: document.images.length,
    brokenImages: broken.length,
    title: document.title,
  };
}
"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Serve project/web, and map /tools/<file> onto project/tools/<file>."""

    def translate_path(self, path):
        clean = path.split("?", 1)[0].split("#", 1)[0]
        if clean.startswith("/tools/"):
            rest = os.path.basename(clean[len("/tools/"):])
            candidate = ROOT / "project" / "tools" / rest
            if candidate.is_file():
                return str(candidate)
        return super().translate_path(path)

    def log_message(self, *args):  # noqa: D102 - silence the access log
        pass


def serve() -> tuple[socketserver.TCPServer, int]:
    handler = lambda *a, **kw: QuietHandler(*a, directory=str(WEB), **kw)  # noqa: E731
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def page_list(only: str) -> list[str]:
    """Every published page, as a URL path relative to project/web."""
    out = []
    for path in sorted(WEB.rglob("*.html")):
        rel = path.relative_to(WEB)
        if rel.parts and rel.parts[0] == "_qa":
            # The QA harness is a test page, not a published page.
            continue
        s = str(rel).replace(os.sep, "/")
        if only and only not in s:
            continue
        out.append(s)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="",
                    help="only pages whose path contains this string")
    ap.add_argument("--report", default=str(REPORT),
                    help="where to write the report")
    ap.add_argument("--file-url", action="store_true",
                    help="open the pages as file:// URLs instead of over HTTP; "
                         "this proves the site works with no server and no "
                         "network, which is how a student is meant to use it")
    args = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright is not installed for this interpreter; run it with "
              "/opt/homebrew/bin/python3", file=sys.stderr)
        return 2

    httpd = None
    base = ""
    if args.file_url:
        print("opening the pages as file:// URLs")
    else:
        httpd, port = serve()
        base = "http://127.0.0.1:%d" % port
        print("serving project/web on %s" % base)

    pages = page_list(args.only)
    detail = []
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=LAUNCH_ARGS)
            for rel in pages:
                problems = []
                console = []
                failed = []
                page = browser.new_page(viewport={"width": 1280, "height": 900})
                page.on("console", lambda m: console.append(m.text)
                        if m.type == "error" else None)
                page.on("pageerror", lambda e: console.append("uncaught: %s" % e))
                page.on("requestfailed",
                        lambda r: failed.append("%s (%s)"
                                                % (r.url, r.failure)))
                page.on("response", lambda r: failed.append("%s -> %d"
                                                           % (r.url, r.status))
                        if r.status >= 400 else None)
                try:
                    if args.file_url:
                        url = (WEB / rel).resolve().as_uri()
                    else:
                        url = "%s/%s" % (base, rel)
                    page.goto(url, wait_until="load")
                    page.wait_for_timeout(350)
                    result = page.evaluate(PROBE)
                except Exception as exc:  # noqa: BLE001 - report, do not crash
                    result = {"problems": ["the page did not load: %s" % exc],
                              "katex": 0, "katexErrors": 0, "images": 0,
                              "brokenImages": 0, "title": ""}
                finally:
                    page.close()

                # The probe's own findings come first, then the console and
                # the network.
                problems = list(result.get("problems") or [])
                for text in console:
                    problems.append("console error: %s" % text[:200])
                for text in failed:
                    problems.append("request failed: %s" % text[:200])
                detail.append({
                    "page": rel,
                    "title": result.get("title", ""),
                    "katex": result.get("katex", 0),
                    "katexErrors": result.get("katexErrors", 0),
                    "images": result.get("images", 0),
                    "problems": problems,
                })
                print("  %-52s %s" % (rel, "clean" if not problems
                                      else "PROBLEM: " + problems[0][:120]))
            browser.close()
    finally:
        if httpd is not None:
            httpd.shutdown()
            httpd.server_close()

    report = {
        "tool": "project/tools/check_pages_browser.py",
        "method": "every published page under project/web is opened in headless "
                  "Chromium; the console, the network, the rendered maths, the "
                  "images and the structural sections are checked",
        "run": {
            "date": time.strftime("%Y-%m-%d"),
            "driver": "headless Chromium driven by "
                      "project/tools/check_pages_browser.py; the site is served "
                      "by an http.server thread inside the same process "
                      "(the sandbox blocks cross-process loopback)",
        },
        "pages": len(detail),
        "clean": sum(1 for r in detail if not r["problems"]),
        "problems": sum(len(r["problems"]) for r in detail),
        "detail": detail,
    }
    out = Path(args.report)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")

    print("\npages   : %s" % report["pages"])
    print("clean   : %s" % report["clean"])
    print("problems: %s" % report["problems"])
    print("report -> %s" % (out.relative_to(ROOT) if out.is_relative_to(ROOT)
                            else out))
    return 1 if report["problems"] else 0


if __name__ == "__main__":
    sys.exit(main())
