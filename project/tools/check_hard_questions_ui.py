#!/usr/bin/env python3
"""Drive the hard-question page in a real browser and check what it does.

WHY
---
The hard-question page is the only page of the site with its own
controls: a free-text search, a topic filter, a "show every solution"
switch and a reset button.  ``check_pages_browser.py`` opens every page and
looks at the console, the network, the maths and the structure - it does
not *use* the controls.  A control that silently does nothing passes every
other gate, and a student who types "friction" and gets all 92 questions
back has no way to know that the search is broken.

This script opens the page in headless Chromium and exercises every
control, checking the DOM after each step:

  1. on load, every question is visible and the status line agrees with
     the number of cards in the document;
  2. a search term narrows the set, and the status number equals the
     number of cards that are actually visible;
  3. a topic filter shows that topic's questions and hides every other;
  4. a topic NAME is findable with the search box (the brief requires it);
  5. a search that matches nothing shows the empty-state callout;
  6. "show every solution" opens every solution and the switch opens them
     back;
  7. reset clears the search, the topic, the switch and closes the
     solutions.

It also checks that every ``#topic-<slug>`` anchor that the topic pages
link to exists on the page, because those links were added to the topic
pages and a broken one would be invisible to the link checker.

RUN IT WITH THE GLOBAL PYTHON
------------------------------
Playwright is not in the project virtual environment (and no new dependency
may be added), so this script has to run with an interpreter that already
has it:

    /opt/homebrew/bin/python3 project/tools/check_hard_questions_ui.py
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
PAGE = WEB / "hard-questions" / "index.html"
REPORT = ROOT / "project" / "docs" / "hard-questions-ui-check.json"

LAUNCH_ARGS = [
    "--disable-background-timer-throttling",
    "--disable-backgrounding-occluded-windows",
    "--disable-renderer-background-throttling",
]


def count(page) -> dict:
    """What the page is showing right now."""
    return page.evaluate("""() => {
      const cards = [...document.querySelectorAll('.hq-card')];
      const vis = cards.filter(c => !c.hidden);
      const secs = [...document.querySelectorAll('.hq-section')];
      const visSec = secs.filter(s => !s.hidden);
      const dets = [...document.querySelectorAll('details.hq-solution')];
      const openDets = dets.filter(d => d.open);
      const status = document.getElementById('hq-status');
      const empty = document.getElementById('hq-empty');
      return {
        total: cards.length,
        visible: vis.length,
        visibleSections: visSec.length,
        sections: secs.length,
        solutions: dets.length,
        openSolutions: openDets.length,
        status: status ? status.textContent.trim() : '',
        statusVisible: status ? status.textContent.match(/\\d+/g) : [],
        emptyOn: empty ? empty.className.indexOf(' on') !== -1 : false,
        visibleTopics: [...new Set(vis.map(c => c.getAttribute('data-topic')))].sort(),
      };
    }""")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default=str(REPORT))
    args = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright is not installed for this interpreter; run it with "
              "/opt/homebrew/bin/python3", file=sys.stderr)
        return 2

    problems: list[str] = []
    steps: list[dict] = []

    def record(name: str, ok: bool, detail: str) -> None:
        steps.append({"step": name, "ok": ok, "detail": detail})
        print("  %-42s %s" % (name, "ok" if ok else "FAIL: " + detail))
        if not ok:
            problems.append("%s: %s" % (name, detail))

    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=LAUNCH_ARGS)
        page = browser.new_page(viewport={"width": 1400, "height": 950})
        console: list[str] = []
        page.on("console", lambda m: console.append(m.text)
                if m.type == "error" else None)
        page.on("pageerror", lambda e: console.append("uncaught: %s" % e))
        page.goto(PAGE.resolve().as_uri(), wait_until="load")
        page.wait_for_timeout(300)

        # ---- 1. the initial state ------------------------------------
        st = count(page)
        record("initial: every question visible",
               st["visible"] == st["total"] and st["total"] > 0,
               "%d of %d cards visible" % (st["visible"], st["total"]))
        record("initial: every topic section visible",
               st["visibleSections"] == st["sections"] and st["sections"] > 0,
               "%d of %d sections visible"
               % (st["visibleSections"], st["sections"]))
        record("initial: status agrees with the DOM",
               st["statusVisible"] and int(st["statusVisible"][0]) == st["visible"],
               "status says %r" % st["status"])
        record("initial: every solution closed",
               st["openSolutions"] == 0,
               "%d of %d solutions open"
               % (st["openSolutions"], st["solutions"]))

        # ---- 2. the search box ---------------------------------------
        page.fill("#hq-search", "friction")
        page.wait_for_timeout(120)
        st = count(page)
        record("search 'friction': narrows the set",
               0 < st["visible"] < st["total"],
               "%d of %d cards visible" % (st["visible"], st["total"]))
        record("search 'friction': status agrees with the DOM",
               st["statusVisible"] and int(st["statusVisible"][0]) == st["visible"],
               "status says %r" % st["status"])
        record("search 'friction': the hidden sections go with it",
               st["visibleSections"] < st["sections"],
               "%d of %d sections visible"
               % (st["visibleSections"], st["sections"]))

        # ---- 3. a search that matches nothing ------------------------
        page.fill("#hq-search", "zzzzzznotathing")
        page.wait_for_timeout(120)
        st = count(page)
        record("search with no hit: everything hidden",
               st["visible"] == 0, "%d cards visible" % st["visible"])
        record("search with no hit: the empty state appears",
               st["emptyOn"], "hq-empty class = %r" % ("on" if st["emptyOn"] else "off"))

        # ---- 4. the topic filter -------------------------------------
        page.fill("#hq-search", "")
        page.select_option("#hq-topic", "thermodynamics")
        page.wait_for_timeout(120)
        st = count(page)
        record("topic filter: only that topic is shown",
               st["visibleTopics"] == ["thermodynamics"],
               "visible topics: %r" % (st["visibleTopics"],))
        record("topic filter: the status agrees with the DOM",
               st["statusVisible"] and int(st["statusVisible"][0]) == st["visible"],
               "status says %r" % st["status"])

        # ---- 5. a topic NAME is findable with the search box --------
        page.select_option("#hq-topic", "")
        page.fill("#hq-search", "thermodynamics")
        page.wait_for_timeout(120)
        st = count(page)
        record("search by topic name: finds that topic",
               "thermodynamics" in st["visibleTopics"] and st["visible"] > 0,
               "visible topics: %r" % (st["visibleTopics"],))

        # ---- 6. the solution switch ----------------------------------
        page.fill("#hq-search", "")
        page.wait_for_timeout(120)
        page.check("#hq-open")
        page.wait_for_timeout(120)
        st = count(page)
        record("show every solution: every solution opens",
               st["solutions"] > 0 and st["openSolutions"] == st["solutions"],
               "%d of %d solutions open"
               % (st["openSolutions"], st["solutions"]))
        page.uncheck("#hq-open")
        page.wait_for_timeout(120)
        st = count(page)
        record("show every solution: unchecking closes them again",
               st["openSolutions"] == 0,
               "%d solutions still open" % st["openSolutions"])

        # ---- 7. reset ------------------------------------------------
        page.fill("#hq-search", "friction")
        page.select_option("#hq-topic", "rotation")
        page.check("#hq-open")
        page.wait_for_timeout(120)
        page.click("#hq-reset")
        page.wait_for_timeout(120)
        st = count(page)
        record("reset: every question is visible again",
               st["visible"] == st["total"],
               "%d of %d cards visible" % (st["visible"], st["total"]))
        record("reset: every solution is closed again",
               st["openSolutions"] == 0,
               "%d solutions still open" % st["openSolutions"])
        record("reset: the search box is empty",
               page.input_value("#hq-search") == "",
               "search box holds %r" % page.input_value("#hq-search"))
        record("reset: the topic filter is back to all",
               page.input_value("#hq-topic") == "",
               "topic filter holds %r" % page.input_value("#hq-topic"))

        # ---- 8. the anchors the topic pages link to ------------------
        # The fragment is "topic-<slug>" and the element id is the same
        # string without the leading "#", so that is what is compared here.
        anchors = page.evaluate(
            "() => [...document.querySelectorAll('.hq-section')].map(s => s.id)")
        missing = []
        for tp in sorted((WEB / "topics").glob("*/index.html")):
            slug = tp.parent.name
            if ("topic-%s" % slug) not in anchors:
                missing.append(slug)
        record("every topic page's #topic-<slug> anchor exists",
               not missing, "missing: %r" % (missing,))

        # ---- 9. no console noise -------------------------------------
        record("no console error", not console, "; ".join(console[:3]))

        browser.close()

    report = {
        "tool": "project/tools/check_hard_questions_ui.py",
        "method": "the hard-question page is opened in headless Chromium and "
                  "every control is exercised; the DOM is read back after each "
                  "step and compared with what the status line claims",
        "run": {"date": time.strftime("%Y-%m-%d"),
                "driver": "headless Chromium driven by "
                          "project/tools/check_hard_questions_ui.py"},
        "steps": steps,
        "problems": problems,
        "verdict": "PASS" if not problems else "FAIL",
    }
    out = Path(args.report)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")

    print("\n%d step(s), %d problem(s)" % (len(steps), len(problems)))
    print("report -> %s" % (out.relative_to(ROOT) if out.is_relative_to(ROOT)
                            else out))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
