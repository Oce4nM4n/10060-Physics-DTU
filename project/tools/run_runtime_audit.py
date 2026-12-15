#!/usr/bin/env python3
"""Drive the browser-side runtime audit in headless Chromium and save the result.

WHY
---
``project/tools/runtime_check.js`` audits what a student actually gets on a
topic page: the seven sections, the rendered maths, the calculators (mounted,
solved, with steps and a method, and rejecting an out-of-range input) and the
simulations (a painted canvas, a read-out, and a control that really changes
the picture).

THE PAGE IS THE TOP-LEVEL DOCUMENT
----------------------------------
The audit page ``project/web/_qa/runtime_audit.html`` loads every topic into a
hidden same-origin iframe.  That works in a foreground browser tab, but a
hidden iframe is not painted, and a browser does not hand animation frames to
a frame it is not painting.  The simulations are painted from an animation
loop, so inside a hidden iframe they cannot be judged: the first version of
this script timed out after 900 s because every page was waiting for frames
that never came.

This script therefore opens one topic page at a time as the TOP-LEVEL
document, injects the checker into it and calls ``RUNTIME_CHECK.auditCurrent()``.
The page is really rendered, the animation frames really run, and the
simulation checks mean what they say.  The per-page frame count is written
into the report so this can be verified.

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

    /opt/homebrew/bin/python3 project/tools/run_runtime_audit.py

The project virtual environment is not needed: the script uses nothing but
the standard library and Playwright.

    /opt/homebrew/bin/python3 project/tools/run_runtime_audit.py --slugs forces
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
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
TOOLS = ROOT / "project" / "tools"
CHECK_JS = ROOT / "project" / "tools" / "runtime_check.js"
REPORT = ROOT / "project" / "docs" / "runtime-audit.json"

# Chromium is told not to throttle timers or background the renderer: the
# audit depends on animation frames arriving at a steady rate.
LAUNCH_ARGS = [
    "--disable-background-timer-throttling",
    "--disable-backgrounding-occluded-windows",
    "--disable-renderer-backgrounding",
    "--disable-features=CalculateNativeWinOcclusion",
]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Serve project/web, and map /tools/<file> onto project/tools/<file>.

    The QA harness under project/web/_qa/ loads the browser-side checker
    from ../../tools/runtime_check.js, so the checker has to be reachable
    under /tools/ exactly as project/tools/serve.py makes it.
    """

    def translate_path(self, path):
        clean = path.split("?", 1)[0].split("#", 1)[0]
        if clean.startswith("/tools/"):
            rest = urllib.parse.unquote(clean[len("/tools/"):])
            parts = [p for p in rest.split("/")
                     if p and p not in (os.curdir, os.pardir)
                     and os.path.dirname(p) == ""]
            if parts:
                candidate = TOOLS.joinpath(*parts)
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--slugs", default="",
                    help="comma-separated slugs; the default is every topic")
    ap.add_argument("--report", default=str(REPORT),
                    help="where to write the report")
    args = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright is not installed for this interpreter; run it with "
              "/opt/homebrew/bin/python3", file=sys.stderr)
        return 2

    httpd, port = serve()
    base = "http://127.0.0.1:%d" % port
    print("serving project/web on %s" % base)

    slugs = [s.strip() for s in args.slugs.split(",") if s.strip()]
    detail = []

    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=LAUNCH_ARGS)
            page = browser.new_page(viewport={"width": 1280, "height": 900})
            if not slugs:
                # read the canonical list out of the checker itself
                page.goto(base + "/_qa/runtime_audit.html", wait_until="load")
                slugs = page.evaluate("window.RUNTIME_CHECK.SLUGS")
            for slug in slugs:
                t0 = time.time()
                url = "%s/topics/%s/index.html" % (base, slug)
                page.goto(url, wait_until="load")
                # the topic page mounts its calculators and its simulation
                # from its own scripts; wait until at least one calculator is
                # in the DOM before the checker starts looking.
                page.wait_for_function(
                    "document.querySelectorAll('.calc').length > 0", timeout=30000)
                page.add_script_tag(path=str(CHECK_JS))
                result = page.evaluate(
                    "async () => await window.RUNTIME_CHECK.auditCurrent()")
                result["slug"] = result.get("slug") or slug
                result["seconds"] = round(time.time() - t0, 1)
                detail.append(result)
                print("  %-28s %-6s frames=%-4s %s"
                      % (slug, "clean" if not result["problems"] else "PROBLEM",
                         result.get("frames"),
                         ("; ".join(result["problems"])[:160]) if result["problems"] else ""))
            browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()

    report = {
        "tool": "project/tools/runtime_check.js",
        "page": "project/web/_qa/runtime_audit.html",
        "method": "every topic page is opened as the top-level document, its "
                  "calculators are solved on their defaults and on an "
                  "out-of-range input, its simulation controls are perturbed, "
                  "its canvases are sampled for painted pixels, its KaTeX is "
                  "counted and its exercise ids are counted",
        "run": {
            "date": time.strftime("%Y-%m-%d"),
            "driver": "headless Chromium driven by "
                      "project/tools/run_runtime_audit.py; the site is served "
                      "by an http.server thread inside the same process "
                      "(the sandbox blocks cross-process loopback).  Each "
                      "topic page is the top-level document, because a hidden "
                      "iframe is not painted and therefore gets no animation "
                      "frames - the simulations are painted from an animation "
                      "loop and could not be judged inside one.",
            "frames": "the number of animation frames the browser actually "
                      "delivered to the page in 400 ms; the simulation checks "
                      "are only run when this is at least 3",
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
    print("report -> %s" % out.relative_to(ROOT) if out.is_relative_to(ROOT) else out)
    return 1 if report["problems"] else 0


if __name__ == "__main__":
    sys.exit(main())
