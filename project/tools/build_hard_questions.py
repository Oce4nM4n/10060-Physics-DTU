#!/usr/bin/env python3
"""Build the Hard Questions site from project/docs/hard-questions/*.json.

WHAT
----
The question-generation agents write one JSON file per topic into
``project/docs/hard-questions/``.  This tool validates those files and renders
them into a single static page:

    project/web/hard-questions/index.html          (the interactive site)
    project/docs/hard-questions/README.md           (the Markdown rendering)

The page is plain HTML + the shared ``assets/css/physics.css`` + the shared
``assets/js/physics.js`` + the vendored KaTeX.  There is no build step and no
runtime dependency beyond what the rest of the ecosystem already uses.

THE MARKDOWN SUBSET
-------------------
The questions are written as Markdown strings with LaTeX inline (``$x$``) and
display (``$$x$$``) math.  A tiny converter lives here rather than as a
JavaScript library, so that the rendered page is deterministic and works from
``file://``.

Order of operations for the inline pass:

    1. code spans      `` `x` ``   -> placeholder
    2. links           [t](u)      -> placeholder (label processed recursively)
    3. math            $..$ $$..$$ -> placeholder
    4. HTML escape the remaining text
    5. emphasis        **bold**  *italic*

Math is extracted *before* emphasis, because LaTeX is full of ``*``, ``_`` and
``{}``;  and the remaining text is escaped *before* emphasis, so the emphasis
markers are the only markup left standing.

Every ``<`` in text content is written as ``<`` -- in HTML text content a
``<`` followed by an ASCII letter starts a tag, and a bare ``<`` followed by a
space or digit is a parse error in several validators.

USAGE
-----
    .venv/bin/python -I project/tools/build_hard_questions.py [--check]

``--check`` validates the JSON and the Markdown conversion and writes nothing.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path("/Users/ayushman/02-Resources/Physics")
SRC_DIR = ROOT / "project/docs/hard-questions"
OUT_PAGE = ROOT / "project/web/hard-questions/index.html"
OUT_README = ROOT / "project/docs/hard-questions/README.md"

# The 21 topic slugs of the ecosystem, in the order the site lists them.
SLUGS = [
    "kinematics-1d", "kinematics-2d", "forces", "equations-of-motion",
    "work-and-energy", "potential-energy", "energy-conservation", "collisions",
    "rotation", "harmonic-motion", "gravitation", "thermodynamics",
    "heat-pumps", "sustainability-flywheels", "electric-charges-fields",
    "electric-potential-currents", "magnetic-fields-forces",
    "sources-magnetic-field", "electromagnetic-induction", "generators-motors",
    "uncertainties",
]

# A control character in a decoded string is never intentional: JSON turns
# "\\t", "\\b", "\\f", "\\r" and "\\u00xx" into control characters, so a
# LaTeX command written with a single backslash ("\\times", "\\theta",
# "\\text", "\\tan") is silently destroyed before the page is built.  The
# page must never show that damage.
_CTRL = re.compile(r"[\x00-\x09\x0b-\x1f\x7f]")

# In the JSON *source* a literal backslash must be doubled.  These are the
# escapes JSON itself defines; anything else after a single backslash is a
# malformed escape (and a strict JSON parser would reject the file).
_VALID_JSON_ESCAPES = re.compile(r'["\\/bfnrt]|u[0-9a-fA-F]{4}')

REQUIRED = ("id", "title", "difficulty", "concepts", "examLink", "problem",
            "solution", "answer", "commonTrap")


# --------------------------------------------------------------------------
# Markdown
# --------------------------------------------------------------------------

def _scan_math(text: str):
    """Split ``text`` into alternating ('text', s) / ('math', s) segments."""
    out = []
    buf = []
    i, n = 0, len(text)
    while i < n:
        if text.startswith("$$", i):
            j = text.find("$$", i + 2)
            if j > 0:
                out.append(("text", "".join(buf)))
                buf = []
                out.append(("math", text[i:j + 2]))
                i = j + 2
                continue
        if text.startswith("\\[", i):
            j = text.find("\\]", i + 2)
            if j > 0:
                out.append(("text", "".join(buf)))
                buf = []
                out.append(("math", text[i:j + 2]))
                i = j + 2
                continue
        if text.startswith("\\(", i):
            j = text.find("\\)", i + 2)
            if j > 0:
                out.append(("text", "".join(buf)))
                buf = []
                out.append(("math", text[i:j + 2]))
                i = j + 2
                continue
        if text[i] == "$":
            j = text.find("$", i + 1)
            if j > i + 1 and "\n" not in text[i:j] \
                    and not text[i + 1].isspace() and not text[j - 1].isspace():
                out.append(("text", "".join(buf)))
                buf = []
                out.append(("math", text[i:j + 1]))
                i = j + 1
                continue
        buf.append(text[i])
        i += 1
    out.append(("text", "".join(buf)))
    return out


def _inline(text: str, depth: int = 0) -> str:
    """Inline Markdown -> HTML for one text segment (no math inside)."""
    tokens: list[str] = []

    # 1. code spans
    def code_sub(m):
        tokens.append("<code>%s</code>" % html.escape(m.group(1), quote=False))
        return "\x00%d\x00" % (len(tokens) - 1)

    text = re.sub(r"`([^`\n]+)`", code_sub, text)

    # 2. links
    def link_sub(m):
        label = m.group(1)
        url = m.group(2).strip()
        inner = _inline(label, depth + 1) if depth < 3 else html.escape(label)
        tokens.append('<a href="%s">%s</a>' % (html.escape(url, quote=True), inner))
        return "\x00%d\x00" % (len(tokens) - 1)

    text = re.sub(r"\[([^\]\n]*)\]\(([^)\s]+)\)", link_sub, text)

    # 3. escape, then emphasis
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text, flags=re.S)
    text = re.sub(r"__(.+?)__", r"<strong>\1</strong>", text, flags=re.S)
    text = re.sub(r"(?<![\*\w])\*([^*\n]+?)\*(?![\*\w])", r"<em>\1</em>", text)
    text = re.sub(r"(?<![\w_])_([^_\n]+?)_(?![\w_])", r"<em>\1</em>", text)

    # 4. put the tokens back
    text = re.sub(r"\x00(\d+)\x00", lambda m: tokens[int(m.group(1))], text)
    return text


def _md_inline(text: str) -> str:
    """Inline Markdown including math (the public entry point).

    Math is lifted out into placeholders first, so that emphasis markers
    (``**bold**`` / ``*italic*``) may safely *span* an inline formula: the
    emphasis regexes then see one contiguous string and the formula is put
    back inside the <strong>/<em> element it belongs to.  Splitting on math
    first (the old behaviour) left the markers of an emphasised span that
    contained a formula stranded in the HTML as literal asterisks.
    """
    math_tokens: list[str] = []
    parts = []
    for kind, seg in _scan_math(text):
        if kind == "math":
            math_tokens.append(html.escape(seg, quote=False))
            parts.append("\x01%d\x01" % (len(math_tokens) - 1))
        else:
            parts.append(seg)
    out = _inline("".join(parts))
    return re.sub("\x01(\\d+)\x01", lambda m: math_tokens[int(m.group(1))], out)


_UL = re.compile(r"^\s*[-*+]\s+(.*)$")
_OL = re.compile(r"^\s*(\d+)[.)]\s+(.*)$")
_H = re.compile(r"^(#{1,6})\s+(.*)$")
_HR = re.compile(r"^\s*([-*_])\s*(\1\s*){2,}$")


def md_to_html(md: str) -> str:
    """Convert a Markdown string to an HTML fragment."""
    md = md.replace("\r\n", "\n").replace("\r", "\n")
    lines = md.split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]

        # fenced code
        if line.strip().startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>%s</code></pre>"
                       % html.escape("\n".join(buf), quote=False))
            continue

        # display math block (possibly several lines)
        if line.strip().startswith("$$"):
            buf = [line]
            i += 1
            while i < n and "$$" not in "".join(buf[-1:]) + lines[i]:
                buf.append(lines[i])
                i += 1
            if i < n:
                buf.append(lines[i])
                i += 1
            block = "\n".join(buf).strip()
            out.append('<div class="hq-math">%s</div>'
                       % html.escape(block, quote=False))
            continue

        # horizontal rule
        if _HR.match(line):
            out.append("<hr>")
            i += 1
            continue

        # heading
        m = _H.match(line)
        if m:
            lvl = min(len(m.group(1)) + 2, 6)
            out.append("<h%d>%s</h%d>" % (lvl, _md_inline(m.group(2)), lvl))
            i += 1
            continue

        # blockquote
        if line.lstrip().startswith(">"):
            buf = []
            while i < n and lines[i].lstrip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append('<blockquote>%s</blockquote>'
                       % md_to_html("\n".join(buf)))
            continue

        # list
        mu, mo = _UL.match(line), _OL.match(line)
        if mu or mo:
            ordered = mo is not None
            tag = "ol" if ordered else "ul"
            items = []
            while i < n:
                mm = _OL.match(lines[i]) if ordered else _UL.match(lines[i])
                other = _UL.match(lines[i]) if ordered else _OL.match(lines[i])
                if mm:
                    items.append([mm.group(2) if ordered else mm.group(1)])
                    i += 1
                elif other:
                    break
                elif lines[i].strip() and lines[i].startswith((" ", "\t")) and items:
                    items[-1].append(lines[i].strip())
                    i += 1
                elif not lines[i].strip():
                    # a blank line ends the list unless the next line continues it
                    if i + 1 < n and ((_UL.match(lines[i + 1]) or _OL.match(lines[i + 1]))
                                      and bool(_UL.match(lines[i + 1])) != ordered):
                        i += 1
                        continue
                    break
                else:
                    break
            parts = []
            for it in items:
                parts.append("<li>%s</li>" % _md_inline(" ".join(it)))
            out.append("<%s>%s</%s>" % (tag, "".join(parts), tag))
            continue

        # table
        if line.strip().startswith("|") and i + 1 < n and \
                re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append("<table class=\"hq-table\"><thead><tr>%s</tr></thead><tbody>%s"
                       "</tbody></table>"
                       % ("".join("<th>%s</th>" % _md_inline(c) for c in head),
                          "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % _md_inline(c)
                                                         for c in r) for r in rows)))
            continue

        # paragraph
        if not line.strip():
            i += 1
            continue
        buf = []
        while i < n and lines[i].strip() and not _UL.match(lines[i]) \
                and not _OL.match(lines[i]) and not _H.match(lines[i]) \
                and not _HR.match(lines[i]) and not lines[i].strip().startswith("```") \
                and not lines[i].lstrip().startswith(">"):
            buf.append(lines[i])
            i += 1
        out.append("<p>%s</p>" % _md_inline(" ".join(buf)))

    return "\n".join(out)


def unmatched_math(text: str) -> list[str]:
    """Dollar signs that are not part of a recognised math span.

    A ``$`` that never closes (or that would close a span containing
    whitespace) is usually a missing ``$...$`` delimiter around a piece of
    LaTeX, which renders as literal source instead of as maths.  Each hit is
    returned with a little context so it can be found and repaired.
    """
    hits = []
    for kind, seg in _scan_math(text):
        if kind != "text":
            continue
        for m in re.finditer(r"\$", seg):
            i = m.start()
            hits.append(seg[max(0, i - 35):i + 35].replace("\n", " "))
    return hits


def md_to_text(md: str) -> str:
    s = re.sub(r"\$\$.+?\$\$", " ", md, flags=re.S)
    s = re.sub(r"\$[^$\n]+\$", " ", s)
    s = re.sub(r"\\[()\[\]]", " ", s)
    s = re.sub(r"[*_`>#|]", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------

def _lone_backslash(raw: str) -> tuple[int, str] | None:
    """The first lone backslash in a JSON source, if there is one.

    A literal backslash inside a JSON string has to be written ``\\``.  A
    single backslash that is not one of JSON's own escapes is a malformed
    escape; a single backslash that *is* one of them (``\\t``, ``\\b``,
    ``\\f``, ``\\r``, ``\\u00xx``) is even worse, because it decodes to a
    control character that silently destroys the LaTeX command it belonged to.
    """
    for i, ch in enumerate(raw):
        if ch != "\\":
            continue
        if i and raw[i - 1] == "\\":
            continue
        if _VALID_JSON_ESCAPES.match(raw, i + 1):
            # A valid JSON escape.  It is still worth reporting when it is one
            # of the ones that produces a control character, because that is
            # how a LaTeX command gets destroyed.
            if raw[i + 1] in "bfrt":
                return i, raw[max(0, i - 30):i + 30]
            if raw[i + 1] == "u" and int(raw[i + 2:i + 6], 16) < 0x20:
                return i, raw[max(0, i - 30):i + 30]
            continue
        return i, raw[max(0, i - 30):i + 30]
    return None


def load_topics() -> tuple[dict, list[str], list[str]]:
    """Load and validate every question file.

    Returns ``(topics, problems, warnings)``.  A problem means the file is
    malformed and the page must not be written; a warning means the file is
    readable but something in it will not render as intended (an unmatched
    ``$``, for instance).
    """
    topics: dict = {}
    problems: list[str] = []
    warnings: list[str] = []
    if not SRC_DIR.is_dir():
        return topics, ["missing directory %s" % SRC_DIR]

    for path in sorted(SRC_DIR.glob("*.json")):
        slug = path.stem
        raw = path.read_text(encoding="utf-8")
        lone = _lone_backslash(raw)
        if lone:
            problems.append("%s: a LaTeX command is written with a single "
                            "backslash at byte %d (near %r); in JSON a literal "
                            "backslash must be doubled, otherwise json.loads "
                            "turns it into a control character"
                            % (path.name, lone[0], lone[1]))
            continue
        try:
            data = json.loads(raw)
        except Exception as exc:  # pragma: no cover - defensive
            problems.append("%s: unreadable JSON (%s)" % (path.name, exc))
            continue
        if not isinstance(data, dict):
            problems.append("%s: top level is not an object" % path.name)
            continue
        questions = data.get("questions")
        if not isinstance(questions, list) or not questions:
            problems.append("%s: 'questions' is missing or empty" % path.name)
            continue
        if data.get("topic") != slug:
            problems.append("%s: 'topic' is %r, expected %r"
                            % (path.name, data.get("topic"), slug))
        title = data.get("title") or slug
        clean = []
        for k, q in enumerate(questions):
            if not isinstance(q, dict):
                problems.append("%s: question %d is not an object" % (path.name, k))
                continue
            missing = [r for r in REQUIRED if r not in q]
            if missing:
                problems.append("%s: question %d is missing %s"
                                % (path.name, k, ", ".join(missing)))
                continue
            if q.get("difficulty") != "hard":
                problems.append("%s: question %d has difficulty %r"
                                % (path.name, k, q.get("difficulty")))
            if not isinstance(q.get("concepts"), list):
                problems.append("%s: question %d: 'concepts' is not a list"
                                % (path.name, k))
            qid = str(q.get("id") or "")
            if not qid.startswith(slug + "/"):
                problems.append("%s: question %d has id %r, expected it to start "
                                "with %r" % (path.name, k, qid, slug + "/"))
            if not str(q.get("problem") or "").strip():
                problems.append("%s: question %d has an empty problem"
                                % (path.name, k))
            if not str(q.get("solution") or "").strip():
                problems.append("%s: question %d has an empty solution"
                                % (path.name, k))
            for field, value in q.items():
                if not isinstance(value, str):
                    continue
                bad = _CTRL.search(value)
                if bad:
                    problems.append("%s: %s %s contains the control character "
                                    "%r at offset %d - a JSON escape has turned "
                                    "a LaTeX command into a control character"
                                    % (path.name, q.get("id"), field,
                                       bad.group(0), bad.start()))
            for field in ("problem", "solution", "answer", "commonTrap"):
                for ctx in unmatched_math(str(q.get(field) or "")):
                    warnings.append("%s: %s %s has an unmatched '$' near ...%s..."
                                    % (path.name, q.get("id"), field, ctx))
            clean.append(q)
        topics[slug] = {"slug": slug, "title": title, "questions": clean}

    return topics, problems, warnings


# --------------------------------------------------------------------------
# Page
# --------------------------------------------------------------------------

def slug_anchor(slug: str) -> str:
    return "topic-" + slug


def search_haystack(slug: str, q: dict, topic_title: str = "") -> str:
    """What the page's search box matches a question against.

    The field is labelled "Search problems, concepts and answers", so all
    three have to be in here; the topic's own name has to be too.  A student
    who types "induction" is looking for the electromagnetic-induction
    questions, and those questions talk about emf, Faraday's law and Lenz's
    law without ever using the word "induction" - so without the topic name
    the search returns nothing at all.  The slug is added with and without
    its hyphens, because a student may type either.
    """
    concepts = q.get("concepts") or []
    return " ".join([
        str(q.get("title") or ""),
        " ".join(str(c) for c in concepts),
        md_to_text(str(q.get("problem") or "")),
        md_to_text(str(q.get("answer") or "")),
        topic_title,
        slug,
        slug.replace("-", " "),
    ]).lower()


def card_html(slug: str, q: dict, index: int, topic_title: str = "") -> str:
    qid = str(q.get("id") or ("%s/HQ-%d" % (slug, index)))
    anchor = qid.replace("/", "-").lower()
    concepts = q.get("concepts") or []
    chips = "".join("<li>%s</li>" % _md_inline(str(c)) for c in concepts)
    exam = q.get("examLink")
    exam_html = ""
    if exam:
        exam_html = ('<p class="hq-exam"><strong>Exam link.</strong> %s</p>'
                     % _md_inline(str(exam)))
    search = search_haystack(slug, q, topic_title)

    return """
      <article class="hq-card" id="{anchor}" data-topic="{slug}" data-search="{search}">
        <div class="hq-card-head">
          <div class="hq-id">{qid}</div>
          <h3>{title}</h3>
          <div class="hq-meta">
            <span class="badge badge-high">hard</span>
            <span class="badge badge-info">{nconcepts} key concepts</span>
          </div>
          <ul class="hq-concepts">{chips}</ul>
          {exam}
        </div>
        <div class="hq-problem">
          {problem}
        </div>
        <details class="hq-solution">
          <summary><span class="hq-sum-label">Show the worked solution</span></summary>
          <div class="hq-solution-body">
            <div class="hq-solution-md">{solution}</div>
            <div class="hq-answer">
              <span class="hq-box-label">Final answer</span>
              <div class="hq-answer-body">{answer}</div>
            </div>
            <div class="hq-trap">
              <span class="hq-box-label">The trap</span>
              <div class="hq-trap-body">{trap}</div>
            </div>
          </div>
        </details>
      </article>""".format(
        anchor=html.escape(anchor, quote=True),
        slug=html.escape(slug, quote=True),
        search=html.escape(search, quote=True),
        qid=html.escape(qid, quote=False),
        title=_md_inline(str(q.get("title") or "")),
        nconcepts=len(concepts),
        chips=chips,
        exam=exam_html,
        problem=md_to_html(str(q.get("problem") or "")),
        solution=md_to_html(str(q.get("solution") or "")),
        answer=_md_inline(str(q.get("answer") or "")),
        trap=_md_inline(str(q.get("commonTrap") or "")),
    )


CSS = """
/* Page-scoped tweaks only; every selector is prefixed with body.hq-index so
   the shared stylesheet (assets/css/physics.css) is never overridden for the
   other pages in the ecosystem. */
body.hq-index .hq-toolbar {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: .7rem .9rem;
  align-items: end;
  background: var(--bg-soft);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: .9rem 1rem;
  margin: 1rem 0 1.1rem;
}
body.hq-index .hq-toolbar .field label { font-size: .78rem; }
body.hq-index .hq-toolbar .field input[type="search"],
body.hq-index .hq-toolbar .field select { font-size: .88rem; }
body.hq-index .hq-toolbar .hq-search { grid-column: 1 / -1; }
body.hq-index .hq-toolbar .hq-actions {
  grid-column: 1 / -1; display: flex; gap: .6rem; flex-wrap: wrap; align-items: center;
}
body.hq-index .hq-status { margin: .3rem 0 1.1rem; font-size: .9rem; }
body.hq-index .hq-status strong { color: var(--accent-text); font-size: 1.05rem; }
body.hq-index .hq-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1rem 1.1rem 1.1rem;
  margin: 0 0 1rem;
}
body.hq-index .hq-card-head { border-bottom: 1px solid var(--border); padding-bottom: .6rem; margin-bottom: .8rem; }
body.hq-index .hq-id { font-family: var(--mono); font-size: .78rem; color: var(--text-faint); }
body.hq-index .hq-card h3 { margin: .18rem 0 .45rem; font-size: 1.12rem; line-height: 1.32; }
body.hq-index .hq-meta { display: flex; gap: .45rem; flex-wrap: wrap; margin-bottom: .5rem; }
body.hq-index .hq-concepts {
  list-style: none; display: flex; flex-wrap: wrap; gap: .35rem .5rem;
  padding: 0; margin: .2rem 0 .55rem;
}
body.hq-index .hq-concepts li {
  font-size: .76rem; color: var(--text-soft);
  background: var(--bg-sunk); border: 1px solid var(--border);
  border-radius: 999px; padding: .12rem .58rem;
}
body.hq-index .hq-exam { font-size: .84rem; color: var(--text-soft); margin: 0 0 .2rem; }
body.hq-index .hq-problem p { line-height: 1.62; }
body.hq-index .hq-math { margin: .8rem 0; overflow-x: auto; }
body.hq-index .hq-math .katex-display { margin: .35rem 0; }
body.hq-index .hq-solution { margin-top: .9rem; border-top: 1px dashed var(--border); padding-top: .7rem; }
body.hq-index .hq-solution > summary {
  cursor: pointer; font-weight: 680; color: var(--accent-text);
  list-style: none; display: inline-flex; align-items: center; gap: .45rem;
  font-size: .92rem;
}
body.hq-index .hq-solution > summary::-webkit-details-marker { display: none; }
body.hq-index .hq-solution > summary::before {
  content: "\\25B8"; display: inline-block; transition: transform .15s ease;
}
body.hq-index .hq-solution[open] > summary::before { transform: rotate(90deg); }
body.hq-index .hq-solution-body { margin-top: .8rem; }
body.hq-index .hq-answer, body.hq-index .hq-trap {
  margin-top: .9rem; padding: .7rem .85rem; border-radius: 8px;
  border-left: 4px solid var(--accent);
  background: var(--bg-soft);
}
body.hq-index .hq-trap { border-left-color: var(--warn, #c47f16); }
body.hq-index .hq-box-label {
  display: block; font-size: .72rem; letter-spacing: .06em; text-transform: uppercase;
  color: var(--text-faint); margin-bottom: .25rem; font-weight: 700;
}
body.hq-index .hq-answer-body { font-weight: 600; }
body.hq-index .hq-table { width: 100%; border-collapse: collapse; margin: .8rem 0; font-size: .9rem; }
body.hq-index .hq-table th, body.hq-index .hq-table td {
  border: 1px solid var(--border); padding: .35rem .55rem; text-align: left;
}
body.hq-index .hq-cov td { font-size: .88rem; }
body.hq-index .hq-card[hidden] { display: none; }
body.hq-index .hq-section[hidden] { display: none; }
body.hq-index .hq-empty { display: none; }
body.hq-index .hq-empty.on { display: block; }
@media (max-width: 640px) {
  body.hq-index .hq-toolbar { grid-template-columns: 1fr 1fr; }
  body.hq-index .hq-toolbar .hq-search { grid-column: 1 / -1; }
}
"""


def build_page(topics: dict) -> str:
    order = [s for s in SLUGS if s in topics]
    extra = [s for s in sorted(topics) if s not in SLUGS]
    order += extra
    total = sum(len(topics[s]["questions"]) for s in order)

    nav = "".join(
        '<li><a href="#%s">%s <span class="hq-nav-n">%d</span></a></li>'
        % (slug_anchor(s), html.escape(topics[s]["title"], quote=False),
           len(topics[s]["questions"]))
        for s in order)

    sections = []
    for s in order:
        t = topics[s]
        cards = "".join(card_html(s, q, i + 1, t["title"])
                        for i, q in enumerate(t["questions"]))
        sections.append("""
      <section class="hq-section" id="{anchor}" data-topic="{slug}">
        <div class="section-head">
          <h2>{title}</h2>
          <p class="section-sub">{n} hard question{plural}. <a href="../topics/{slug}/index.html">open the topic page</a></p>
        </div>
        {cards}
      </section>""".format(
            anchor=slug_anchor(s), slug=html.escape(s, quote=True),
            title=html.escape(t["title"], quote=False),
            n=len(t["questions"]),
            plural="" if len(t["questions"]) == 1 else "s",
            cards=cards))

    cov_rows = "".join(
        "<tr><td><a href=\"#%s\">%s</a></td><td>%d</td><td><code>%s</code></td></tr>"
        % (slug_anchor(s), html.escape(topics[s]["title"], quote=False),
           len(topics[s]["questions"]), html.escape(s, quote=False))
        for s in order)

    opts = "".join('<option value="%s">%s</option>'
                   % (html.escape(s, quote=True),
                      html.escape(topics[s]["title"], quote=False))
                   for s in order)

    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hard Questions &mdash; DTU 10060 Physics</title>
<meta name="description" content="The hardest questions in every DTU 10060 Physics (PG) topic, written as original multi-step problems with complete worked solutions, the final answer and the trap each one is designed to catch.">
<link rel="stylesheet" href="../assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="../assets/css/physics.css">
<style>{css}</style>
</head>
<body class="hq-index">

<div class="topbar">
  <button class="menu-btn" type="button" aria-label="Open navigation">&#9776;</button>
  <span class="tb-title">Hard Questions</span>
  <span class="spacer"></span>
  <button class="btn btn-sm theme-toggle" type="button">Theme</button>
</div>

<div class="scrim"></div>

<div class="layout">
  <nav class="sidebar" aria-label="Hard questions navigation">
    <a class="sidebar-brand" href="../index.html">
      <span class="sb-title">DTU 10060 Physics</span>
      <span class="sb-sub">Learning ecosystem</span>
    </a>
    <h5>On this page</h5>
    <ul>
      <li><a href="#how-to-use">How to use these questions</a></li>
      <li><a href="#coverage">Coverage</a></li>
      <li><a href="#questions">All questions</a></li>
    </ul>
    <h5>Topics</h5>
    <ul>{nav}</ul>
    <h5>Related</h5>
    <ul>
      <li><a href="../index.html">All topics</a></li>
      <li><a href="../exercises/index.html">Exercise index</a></li>
      <li><a href="../exams/index.html">Exam papers</a></li>
    </ul>
    <div class="sidebar-foot">
      <p>Questions: <span class="badge badge-info">{total}</span></p>
      <p>Topics: <span class="badge badge-info">{ntopics}</span></p>
    </div>
  </nav>

  <main class="content">
    <div class="wrap">
      <div class="page-head">
        <div class="breadcrumb"><a href="../index.html">Home</a> / Hard Questions</div>
        <div class="eyebrow">ALL {ntopics} TOPICS &middot; {total} QUESTIONS</div>
        <h1>Hard Questions</h1>
        <p class="lede">The hardest questions in every topic of the course, written
          from scratch as multi-step problems: each one needs a model, a method and
          a number, and none of them can be answered by dropping a value into a
          single formula. Every question has a complete worked solution, the final
          answer on its own, and the plausible wrong path it is designed to catch.</p>
        <div class="pill-row">
          <span class="badge badge-high">{total} hard questions</span>
          <span class="badge badge-info">{ntopics} topics</span>
          <span class="badge badge-medium">full worked solutions</span>
          <span class="badge badge-low">original prose</span>
        </div>
      </div>

      <div class="section-index">
        <h4>On this page</h4>
        <ol>
          <li><a href="#how-to-use">How to use these questions</a></li>
          <li><a href="#coverage">Coverage</a></li>
          <li><a href="#questions">All questions</a></li>
        </ol>
      </div>

      <section id="how-to-use">
        <h2>How to use these questions</h2>
        <div class="callout note">
          <div class="co-title">What these are, and what they are not</div>
          <p>These are <strong>original problems</strong>, written for this
            ecosystem. No exam paper, exercise sheet or solution document is
            reproduced here. Where a question is modelled on something the course
            has actually asked, the <strong>Exam link</strong> line names the
            paper and the question number so you can go back to the original
            material &mdash; the full statements stay in the course folders and in
            <code>project/extracted/text/</code>.</p>
          <p>Each question gives you the full data you need, so you can work it
            from this page alone. Read the problem, write your own solution, and
            only then open the worked solution. The worked solution shows the
            <em>route</em> &mdash; which model, which method, why &mdash; and not
            just the arithmetic, so it is worth reading even when your number
            came out right.</p>
          <p>The <strong>Final answer</strong> box holds the result on its own,
            with units, so you can check your own answer against it. The
            <strong>trap</strong> box names the specific wrong path the question
            is designed to punish &mdash; usually a sign error, a wrong model, or
            a missing condition. Read it after you have tried.</p>
        </div>
        <div class="callout warning">
          <div class="co-title">The bar these questions are written to</div>
          <p>A question earns its place here only if it <strong>cannot be
            answered by substitution</strong>. Each one needs at least two of:
            choosing the right model; setting up a conservation law with more
            than one body; handling a transient or a regime change; solving for
            an unknown that appears on both sides; checking a limit or a validity
            condition; propagating an uncertainty; or reading a graph and
            interpreting what it implies.</p>
          <p>The numbers are all checkable and the constants are the course ones
            (<code>g = 9.81 m/s&sup2;</code> unless a problem says otherwise).
            Where a problem has more than one algebraic root, the solution shows
            all of them and says which one is physical.</p>
        </div>
      </section>

      <section id="coverage">
        <h2>Coverage</h2>
        <p>One file per topic lives in <code>project/docs/hard-questions/</code>,
          and this page is generated from those files by
          <code>project/tools/build_hard_questions.py</code>.</p>
        <div class="table-wrap">
          <table class="hq-cov">
            <thead><tr><th>Topic</th><th>Questions</th><th>Slug</th></tr></thead>
            <tbody>{cov_rows}</tbody>
          </table>
        </div>
      </section>

      <section id="questions">
        <h2>All questions</h2>

        <div class="hq-toolbar">
          <div class="field hq-search">
            <label for="hq-search">Search problems, concepts and answers</label>
            <input type="search" id="hq-search" placeholder="e.g. angular momentum, friction, Carnot">
          </div>
          <div class="field">
            <label for="hq-topic">Topic</label>
            <select id="hq-topic">
              <option value="">All topics</option>
              {opts}
            </select>
          </div>
          <div class="hq-actions">
            <label class="hq-check"><input type="checkbox" id="hq-open"> Show every solution</label>
            <button class="btn btn-sm" type="button" id="hq-reset">Reset</button>
            <a class="btn btn-sm" href="../exercises/index.html">Exercise index</a>
          </div>
        </div>
        <p class="hq-status" id="hq-status"></p>
        <div class="hq-empty callout warning" id="hq-empty">No question matches that search.</div>

{sections}
      </section>
    </div>
  </main>
</div>

<script src="../assets/vendor/katex/katex.min.js"></script>
<script src="../assets/vendor/katex/auto-render.min.js"></script>
<script src="../assets/js/physics.js"></script>
<script>
(function () {{
  "use strict";
  var cards = Array.prototype.slice.call(document.querySelectorAll(".hq-card"));
  var sections = Array.prototype.slice.call(document.querySelectorAll(".hq-section"));
  var fSearch = document.getElementById("hq-search");
  var fTopic = document.getElementById("hq-topic");
  var fOpen = document.getElementById("hq-open");
  var fReset = document.getElementById("hq-reset");
  var status = document.getElementById("hq-status");
  var empty = document.getElementById("hq-empty");
  var TOTAL = {total};

  function apply() {{
    var q = (fSearch.value || "").trim().toLowerCase();
    var topic = fTopic.value || "";
    var shown = 0, shownTopics = 0;

    for (var i = 0; i < cards.length; i++) {{
      var c = cards[i];
      var okTopic = !topic || c.getAttribute("data-topic") === topic;
      var okText = !q || (c.getAttribute("data-search") || "").indexOf(q) !== -1;
      var vis = okTopic && okText;
      c.hidden = !vis;
      if (vis) shown++;
    }}
    for (var s = 0; s < sections.length; s++) {{
      var sec = sections[s];
      var any = false;
      var kids = sec.querySelectorAll(".hq-card");
      for (var k = 0; k < kids.length; k++) {{
        if (!kids[k].hidden) {{ any = true; break; }}
      }}
      sec.hidden = !any;
      if (any) shownTopics++;
    }}
    status.innerHTML = "Showing <strong>" + shown + "</strong> of " + TOTAL +
      " hard questions across " + shownTopics + " topic" +
      (shownTopics === 1 ? "" : "s") + ".";
    empty.className = shown === 0 ? "hq-empty callout warning on" : "hq-empty callout warning";
  }}

  fSearch.addEventListener("input", apply);
  fTopic.addEventListener("change", apply);
  fOpen.addEventListener("change", function () {{
    var open = fOpen.checked;
    for (var i = 0; i < cards.length; i++) {{
      var d = cards[i].querySelector("details.hq-solution");
      if (d) d.open = open;
    }}
  }});
  fReset.addEventListener("click", function () {{
    fSearch.value = "";
    fTopic.value = "";
    fOpen.checked = false;
    var ds = document.querySelectorAll("details.hq-solution");
    for (var i = 0; i < ds.length; i++) ds[i].open = false;
    apply();
  }});

  apply();
}}());
Phys.initChrome({{ themeKey: "phys-theme" }});
</script>
</body>
</html>
""".format(css=CSS, nav=nav, total=total, ntopics=len(order), opts=opts,
           cov_rows=cov_rows, sections="".join(sections))


def build_readme(topics: dict) -> str:
    order = [s for s in SLUGS if s in topics]
    order += [s for s in sorted(topics) if s not in SLUGS]
    total = sum(len(topics[s]["questions"]) for s in order)

    out = ["# Hard Questions", "",
           "The hardest questions in every topic of DTU 10060 Physics (PG), written",
           "as original multi-step problems with complete worked solutions.",
           "",
           "*Topics:* %d &nbsp;&nbsp; *Questions:* %d" % (len(order), total),
           "",
           "This file is generated from `project/docs/hard-questions/*.json` by",
           "`project/tools/build_hard_questions.py`.  The interactive version of",
           "the same material is `project/web/hard-questions/index.html`.",
           "",
           "No exam paper, exercise sheet or solution document is reproduced:",
           "every problem is original prose written for this ecosystem, and the",
           "*Exam link* line names the paper and question number when a question is",
           "modelled on something the course has actually asked.",
           "",
           "---",
           ""]
    for s in order:
        t = topics[s]
        out.append("## %s" % t["title"])
        out.append("")
        out.append("`%s` &mdash; %d question%s"
                   % (s, len(t["questions"]), "" if len(t["questions"]) == 1 else "s"))
        out.append("")
        for i, q in enumerate(t["questions"], 1):
            out.append("### %d. %s" % (i, q.get("title") or q.get("id")))
            out.append("")
            out.append("`%s` &middot; difficulty: %s" % (q.get("id"), q.get("difficulty")))
            out.append("")
            concepts = q.get("concepts") or []
            if concepts:
                out.append("Concepts: " + "; ".join(str(c) for c in concepts))
                out.append("")
            if q.get("examLink"):
                out.append("**Exam link.** %s" % q["examLink"])
                out.append("")
            out.append(str(q.get("problem") or ""))
            out.append("")
            out.append("<details><summary>Worked solution</summary>")
            out.append("")
            out.append(str(q.get("solution") or ""))
            out.append("")
            out.append("**Final answer.** %s" % (q.get("answer") or ""))
            out.append("")
            out.append("**The trap.** %s" % (q.get("commonTrap") or ""))
            out.append("")
            out.append("</details>")
            out.append("")
        out.append("---")
        out.append("")
    return "\n".join(out)


_CARD_RE = re.compile(
    r'<article class="hq-card" id="([^"]*)" data-topic="([^"]*)" '
    r'data-search="([^"]*)">')


def check_search(page: str) -> list[str]:
    """Every card must be findable by searching its own topic name.

    This is checked on the RENDERED page, not on the function that builds
    the haystack, so it is an independent guard: if someone later edits the
    haystack and drops the topic name, this still fails.  The card's topic
    has to be searchable both as the slug and with the hyphens turned into
    spaces, because a student may type either.
    """
    problems = []
    cards = _CARD_RE.findall(page)
    for anchor, slug, raw in cards:
        hay = html.unescape(raw).lower()
        if slug.lower() not in hay:
            problems.append("%s: the search text does not contain the topic "
                            "name %r, so searching for the topic finds "
                            "nothing" % (anchor, slug))
        elif slug.lower().replace("-", " ") not in hay:
            problems.append("%s: the search text does not contain %r"
                            % (anchor, slug.lower().replace("-", " ")))
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="validate only; write nothing")
    args = ap.parse_args()

    topics, problems, warnings = load_topics()
    if problems:
        print("VALIDATION PROBLEMS (%d):" % len(problems))
        for p in problems:
            print("  -", p)
    else:
        print("validation: %d topic file(s) OK" % len(topics))
    if warnings:
        print("WARNINGS (%d) -- these will not render as intended:" % len(warnings))
        for w in warnings:
            print("  !", w)

    missing = [s for s in SLUGS if s not in topics]
    if missing:
        print("not yet written (%d): %s" % (len(missing), ", ".join(missing)))

    total = sum(len(topics[s]["questions"]) for s in topics)
    print("questions: %d" % total)

    if problems:
        print("ABORT  fix the validation problems above before writing the page")
        return 1
    if not topics:
        print("ABORT  no question files to build from")
        return 1

    if args.check:
        # The page is rendered in memory (nothing is written) so that the
        # search check can look at what the student will actually get.
        page_problems = check_search(build_page(topics))
        if page_problems:
            print("PAGE PROBLEMS (%d):" % len(page_problems))
            for p in page_problems:
                print("  -", p)
            return 1
        print("search check: every card is findable by its topic name")
        return 0

    page = build_page(topics)
    OUT_PAGE.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT_PAGE.with_suffix(".html.tmp")
    tmp.write_text(page, encoding="utf-8")
    os.replace(tmp, OUT_PAGE)
    print("wrote  project/web/hard-questions/index.html (%d chars)" % len(page))

    readme = build_readme(topics)
    tmp = OUT_README.with_suffix(".md.tmp")
    tmp.write_text(readme, encoding="utf-8")
    os.replace(tmp, OUT_README)
    print("wrote  project/docs/hard-questions/README.md (%d chars)" % len(readme))

    return 0


if __name__ == "__main__":
    sys.exit(main())
