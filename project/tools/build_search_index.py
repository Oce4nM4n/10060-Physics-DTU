#!/usr/bin/env python3
"""Build the site-wide search index for the DTU 10060 Physics ecosystem.

Reads every page under project/web/ and emits project/web/search-index.json
plus project/docs/search-index-report.json.

Deterministic, standard-library only, no new dependencies.
"""
from __future__ import annotations

import html as ihtml
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
DOCS = ROOT / "project" / "docs"

INDEX_PATH = WEB / "search-index.json"
REPORT_PATH = DOCS / "search-index-report.json"

MAX_BODY = 600
MAX_TITLE = 120
MAX_SUBTITLE = 160


# --------------------------------------------------------------------------- #
# small text helpers
# --------------------------------------------------------------------------- #
def clean(text: str) -> str:
    """Decode entities, strip tags, collapse whitespace."""
    text = ihtml.unescape(text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace(" ", " ")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def cap(s: str, n: int) -> str:
    s = clean(s)
    return (s[: n - 1] + "…") if len(s) > n else s


def esc_for_js(s: str) -> str:
    return s.replace("\\", "\\\\").replace("`", "\\`")


# --------------------------------------------------------------------------- #
# formula card helpers
# --------------------------------------------------------------------------- #
# A formula card looks like:
#   <div class="formula">
#     <div class="co-title">Human readable name</div>        (optional)
#     <div class="f-eq">$$ ... $$</div>
#     <dl>...</dl>                                           (optional term definitions)
#     <div class="f-meta">interpretation / assumptions / ...</div>  (optional)
#   </div>
_LAW_LABEL = re.compile(r"\\textbf\{([^}]*)\}")

# Exercise id suffixes (after the topic slug) that are NOT calculators:
# E1, E2, PE-01, ch7-p1, etc. Used to distinguish renamed calculator divs
# (forces-atwood-machine, gravitation-force-between-masses) from exercise
# anchor divs when broadening calculator extraction beyond the calc- prefix.
_EXERCISE_SUFFIX_RE = re.compile(
    r"^(E\d+|PE-\d+|ch\d+-p\d+|CH\d+-P\d+|JUN\d{4}-\d+-Q\d+|DEC\d{4}-Q\d+|TRAIN-\d{4}-Q\d+|EMW\d+-EX\d+)"
)


def _is_calculator_id(slug: str, id_val: str | None) -> bool:
    """True if `id_val` identifies a calculator div.

    Matches ids starting with ``calc-`` (the legacy convention) or
    topic-qualified descriptive names (``forces-atwood-machine``,
    ``gravitation-force-between-masses``) that some topic pages were renamed
    to. Exercise anchor ids (``{slug}-E1``, ``{slug}-PE-01``) are excluded.
    """
    if not id_val:
        return False
    if id_val.startswith("calc-"):
        return True
    prefix = slug + "-"
    if id_val.startswith(prefix):
        suffix = id_val[len(prefix):]
        return not bool(_EXERCISE_SUFFIX_RE.match(suffix))
    return False


def _next_element_sibling(node: Node, tag: str) -> Node | None:
    """First following sibling of `node` with the given tag, or None."""
    parent = node.parent
    if parent is None:
        return None
    siblings = parent.children
    idx = siblings.index(node)
    for sib in siblings[idx + 1 :]:
        if sib.tag == tag:
            return sib
    return None


def _law_type(equation: str) -> str:
    m = _LAW_LABEL.search(equation or "")
    return m.group(1).strip() if m else ""


def _strip_law_label(equation: str) -> str:
    return _LAW_LABEL.sub("", equation or "").strip()


# --------------------------------------------------------------------------- #
# page classification
# --------------------------------------------------------------------------- #
def page_kind(rel: str) -> str:
    parts = Path(rel).parts
    if len(parts) == 1 and parts[0] == "index.html":
        return "homepage"
    if parts[0] == "topics" and len(parts) == 3:
        return "topic"
    if parts[0] == "exercises" and len(parts) == 2:
        return "exercises_index"
    if parts[0] == "exams" and len(parts) == 2:
        return "exams_index"
    if parts[0] == "exam-mode" and len(parts) == 2:
        return "exam_mode"
    if parts[0] == "hard-questions" and len(parts) == 2:
        return "hard_questions_index"
    if parts[0] == "tools" and len(parts) == 2:
        return "tools_index"
    if parts[0] == "knowledge-graph.html":
        return "knowledge_graph"
    if parts[0] == "cheatsheets" and len(parts) == 2:
        return "cheatsheet"
    if parts[0] == "quick-recaps" and len(parts) == 2:
        return "quick_recap"
    if parts[0] == "glossary" and len(parts) == 2:
        return "glossary"
    if parts[0] == "notebooks":
        if parts[1] == "index.html":
            return "notebooks_index"
        return "notebook_page"
    return "other"


# --------------------------------------------------------------------------- #
# lightweight DOM walker built on html.parser
# --------------------------------------------------------------------------- #
class Node:
    __slots__ = ("tag", "attrs", "children", "text", "parent", "depth")

    def __init__(self, tag, attrs, parent, depth):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []
        self.text = ""
        self.parent = parent
        self.depth = depth

    def get(self, key, default=""):
        return self.attrs.get(key, default)

    def classes(self):
        return self.get("class", "").split()

    def has_class(self, *names):
        cs = set(self.classes())
        return any(n in cs for n in names)

    def id(self):
        return self.get("id")

    def _matches(self, n, tag, cls):
        if tag is not None:
            if callable(tag):
                if not tag(n):
                    return False
            elif n.tag != tag:
                return False
        if cls is not None and not n.has_class(cls):
            return False
        return True

    def find_all(self, tag=None, cls=None):
        out = []
        stack = [self]
        while stack:
            n = stack.pop()
            stack.extend(n.children)
            if n is self:
                continue
            if self._matches(n, tag, cls):
                out.append(n)
        return out

    def find(self, tag=None, cls=None):
        for x in self.find_all(tag, cls):
            return x
        return None

    def text_content(self):
        parts = []
        stack = [self]
        while stack:
            n = stack.pop()
            stack.extend(reversed(n.children))
            if n.text:
                parts.append(n.text)
        return "".join(parts)


class DomParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {}, None, 0)
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.stack[-1], len(self.stack))
        self.stack[-1].children.append(node)
        self.stack.append(node)

    def handle_endtag(self, tag):
        if len(self.stack) > 1:
            self.stack.pop()

    def handle_data(self, data):
        self.stack[-1].text += data


def parse(html: str) -> Node:
    p = DomParser()
    p.feed(html)
    return p.root


# --------------------------------------------------------------------------- #
# per-page extractors
# --------------------------------------------------------------------------- #
def meta_of(root: Node) -> dict:
    out = {}
    for m in root.find_all("meta"):
        name = m.get("name") or m.get("property")
        if name:
            out[name] = m.get("content", "")
    return out


def headings(root: Node):
    """Yield (level, text) for h1-h3 in document order."""
    out = []
    for hn in root.find_all(lambda n: n.tag and re.fullmatch(r"h[123]", n.tag)):
        out.append((int(hn.tag[1]), clean(hn.text_content())))
    return out


def text_snippet(root: Node, start_node: Node, end_node: Node, max_chars: int = MAX_BODY) -> str:
    """Collect text nodes between start_node (exclusive) and end_node (exclusive)
    walking the DOM in document order."""
    # flatten all text-bearing nodes in document order
    ordered = []

    def walk(n):
        ordered.append(n)
        for c in n.children:
            walk(c)

    walk(root)
    i_start = ordered.index(start_node) if start_node in ordered else -1
    i_end = ordered.index(end_node) if end_node in ordered else len(ordered)
    if i_start < 0:
        i_start = 0
    parts = []
    for n in ordered[i_start + 1:i_end]:
        t = clean(n.text)
        if t:
            parts.append(t)
    return clean(" ".join(parts))[:max_chars]


def extract_topic(root: Node, rel: str, slug: str, items: list, by_slug: dict):
    meta = meta_of(root)
    title = meta.get("topic-title") or slug
    summary = meta.get("topic-summary") or ""
    priority = meta.get("topic-priority") or ""
    lectures = meta.get("topic-lectures") or ""
    chapters = meta.get("topic-chapters") or ""

    items.append({
        "id": f"topic:{slug}",
        "type": "topic",
        "title": cap(title, MAX_TITLE),
        "subtitle": cap(summary, MAX_SUBTITLE),
        "topic": slug,
        "url": rel,
        "anchor": "",
        "body": f"{summary}. Priority: {priority}. Lectures: {lectures}. Source chapters: {chapters}".strip(),
        "tags": [slug, "topic", priority.lower()] if priority else [slug, "topic"],
        "level": "",
        "meta": {"priority": priority, "lectures": lectures, "chapters": chapters},
    })

    # sections from h2/h3
    heads = headings(root)
    for idx, (lvl, txt) in enumerate(heads):
        if not txt:
            continue
        end = heads[idx + 1] if idx + 1 < len(heads) else None
        # find the actual DOM nodes for boundary
        # locate heading node
        hnode = None
        for hn in root.find_all(lambda n: n.tag and re.fullmatch(r"h[123]", n.tag) and clean(n.text_content()) == txt):
            hnode = hn
            break
        body = ""
        if hnode is not None:
            # collect following siblings' text until next heading of same/higher level
            body_parts = []
            node = hnode
            while True:
                node = _next_in_order(root, node)
                if node is None:
                    break
                if node is not hnode and node.tag and re.fullmatch(r"h[123]", node.tag):
                    if int(node.tag[1]) <= lvl:
                        break
                    continue
                t = clean(node.text)
                if t:
                    body_parts.append(t)
            body = clean(" ".join(body_parts))[:MAX_BODY]
        items.append({
            "id": f"section:{slug}:{idx}",
            "type": "section",
            "title": cap(txt, MAX_TITLE),
            "subtitle": "",
            "topic": slug,
            "url": rel,
            "anchor": "",
            "body": body,
            "tags": [slug, "section"],
            "level": "",
            "meta": {"heading_level": lvl},
        })

    # formula cards - each formula is indexed by human-readable name, the
    # equation itself, its defined terms and its plain-English explanation
    # (interpretation, assumptions, when to use, common mistakes). This is what
    # makes formulae searchable and explainable from the search page.
    for f in root.find_all(cls="formula"):
        co = f.find(cls="co-title")
        feq = f.find(cls="f-eq")
        fmeta = f.find(cls="f-meta")
        name = clean(co.text_content()) if co else ""
        equation_raw = clean(feq.text_content()) if feq else ""
        equation = _strip_law_label(equation_raw)
        law_type = _law_type(equation_raw)
        explanation = clean(fmeta.text_content()) if fmeta else ""
        terms: list[str] = []
        for dl in f.find_all("dl"):
            for dt in dl.find_all("dt"):
                dd = _next_element_sibling(dt, "dd")
                term = clean(dt.text_content())
                val = clean(dd.text_content()) if dd else ""
                terms.append(term + (" = " + val if val else ""))
        title = name or equation or "Formula"
        body_parts = []
        if equation:
            body_parts.append(equation)
        if explanation:
            body_parts.append(explanation)
        if terms:
            body_parts.append("Terms: " + "; ".join(terms))
        items.append({
            "id": f"formula:{slug}:{len([i for i in items if i['type']=='formula' and i['topic']==slug])}",
            "type": "formula",
            "title": cap(title, MAX_TITLE),
            "subtitle": cap(law_type, 80),
            "topic": slug,
            "url": rel,
            "anchor": "",
            "body": clean(" | ".join(body_parts))[:MAX_BODY],
            "tags": [slug, "formula"] + ([law_type.lower()] if law_type else []),
            "level": "",
            "meta": {
                "name": name,
                "equation": equation,
                "explanation": explanation,
                "terms": terms,
                "law_type": law_type,
            },
        })

    # simulations
    for sim in root.find_all(cls="sim"):
        head = sim.find(cls="sim-head")
        title = clean(head.text_content()) if head else sim.id() or "Simulation"
        body = ""
        readout = sim.find(cls="sim-readout")
        legend = sim.find(cls="sim-legend")
        for x in (readout, legend):
            if x:
                t = clean(x.text_content())
                if t:
                    body += (t + " ")
        items.append({
            "id": f"sim:{slug}:{sim.id() or 'sim'}",
            "type": "simulation",
            "title": cap(title, MAX_TITLE),
            "subtitle": "",
            "topic": slug,
            "url": rel,
            "anchor": sim.id() or "",
            "body": body.strip()[:MAX_BODY],
            "tags": [slug, "simulation"],
            "level": "",
            "meta": {},
        })

    # calculators - look for a calculator section; match legacy calc- ids and
    # topic-qualified descriptive names (forces-atwood-machine,
    # gravitation-force-between-masses, ...). Exercise anchor ids are excluded.
    # Simulation divs (class="sim") are handled separately and excluded here,
    # so orbit-simulator / energy-explorer / tides are not double-counted.
    for calc in root.find_all(lambda n: not n.has_class("sim") and _is_calculator_id(slug, n.id())):
        title = clean(calc.text_content())[:80] or calc.id()
        items.append({
            "id": f"calc:{slug}:{calc.id()}",
            "type": "calculator",
            "title": cap(title, MAX_TITLE),
            "subtitle": "",
            "topic": slug,
            "url": rel,
            "anchor": calc.id(),
            "body": clean(calc.text_content())[:MAX_BODY],
            "tags": [slug, "calculator"],
            "level": "",
            "meta": {},
        })

    # exercises on the topic page: record the marker ids so central-table
    # records can deep-link to the topic page (official answer).  Exercises
    # live in tables on some topics and in lists/rows on others; every marker
    # span carries an id.  Key by (slug, eid) so identical exercise ids in
    # different topics cannot hijack each other's deep link.
    for eid_span in root.find_all("span"):
        if not eid_span.has_class("ex-id"):
            continue
        eid = clean(eid_span.text_content())
        anchor = eid_span.id() or eid
        key = (slug, eid)
        if eid and key not in TOPIC_EXERCISE_ROWS:
            TOPIC_EXERCISE_ROWS[key] = (slug, rel, anchor)


_BADGE_PRIORITY = re.compile(r"badge-(high|medium|low)\b", re.I)
_EXAM_RELEVANCE = re.compile(r"Exam relevance:\s*([^·]+)", re.I)
_EXAM_COUNT = re.compile(
    r"(?:Exam relevance:\s*|Exams?:\s*)(\d+)\s*questions?\s*in\s*(\d+)\s*papers", re.I
)


def _cheatsheet_exam_meta(root):
    """Return (priority, exam_relevance) extracted from a cheatsheet page's
    visible badges and sidebar-foot, or ("", "") when absent.

    Every cheatsheet carries a priority badge (badge-high / badge-medium /
    badge-low) and an "Exam relevance: ..." / "Exams: N questions in M papers"
    line, so exam revision can surface high-yield cheatsheets from search."""
    priority = ""
    exam_relevance = ""
    for b in root.find_all(cls="badge"):
        m = _BADGE_PRIORITY.search(b.get("class", ""))
        if m:
            priority = clean(b.text_content()).upper()
            if priority in ("HIGH", "MEDIUM", "LOW"):
                break
    # exam relevance lives in the sidebar-foot paragraph; scope to that node so
    # we don't swallow the rest of the flattened page text.
    foot = root.find(cls="sidebar-foot")
    if foot:
        text = clean(foot.text_content())
        m = _EXAM_COUNT.search(text)
        if m:
            exam_relevance = f"{m.group(1)} questions in {m.group(2)} papers"
        else:
            m = _EXAM_RELEVANCE.search(text)
            if m:
                exam_relevance = re.sub(r"\s*(HIGH|MEDIUM|LOW)\s*$", "", m.group(1).strip())
    return priority, exam_relevance


def _next_in_order(root, node):
    """Return the next node in pre-order traversal after `node`."""
    # if node has children, return first child
    if node.children:
        return node.children[0]
    # otherwise walk up to find a sibling
    cur = node
    while cur is not root:
        parent = cur.parent
        siblings = parent.children
        idx = siblings.index(cur)
        if idx + 1 < len(siblings):
            return siblings[idx + 1]
        cur = parent
    return None


def extract_exercises_index(root: Node, rel: str, items: list):
    """Central exercise table: one record per .ex-row (525)."""
    count = 0
    for tr in root.find_all("tr"):
        if not tr.has_class("ex-row"):
            continue
        topic = tr.get("data-topic", "")
        category = tr.get("data-category", "")
        level = tr.get("data-level", "")
        block = tr.get("data-block", "")
        exam = tr.get("data-exam", "")
        family = tr.get("data-family", "")
        # description cell
        desc = ""
        for td in tr.find_all("td"):
            if td.has_class("ex-desc"):
                desc = clean(td.text_content())
                break
        eid_span = None
        for s in tr.find_all("span"):
            if s.has_class("ex-idx-id") or s.has_class("ex-id"):
                eid_span = s
                break
        eid = clean(eid_span.text_content()) if eid_span else ""
        # deep-link to the topic-page row (official answer) when one exists;
        # key by (topic, eid) so identical ids in different topics cannot
        # hijack each other's link, and use the span's actual id attribute.
        anchor = ""
        deep = TOPIC_EXERCISE_ROWS.get((topic, eid))
        if deep:
            anchor = deep[2]
        title = eid or (desc[:70] if desc else f"Exercise {count}")
        items.append({
            "id": f"exercise:{topic}:{eid or count}",
            "type": "exercise",
            "title": cap(title, MAX_TITLE),
            "subtitle": category,
            "topic": topic,
            "url": "exercises/index.html" if not deep else deep[1],
            "anchor": anchor,
            "body": desc[:MAX_BODY],
            "tags": [topic, "exercise", category, level, block, family],
            "level": level,
            "meta": {"central": True, "block": block, "category": category,
                     "level": level, "exam": exam, "family": family,
                     "deep_link": bool(deep)},
        })
        count += 1
    return count


def extract_hard_questions(root: Node, rel: str, items: list):
    count = 0
    # each question is wrapped; find by hq-problem divs, get wrapper id
    for prob in root.find_all(cls="hq-problem"):
        # find the wrapper id - look at ancestors for an id like ...-hq-N
        anchor = ""
        node = prob
        while node is not None:
            if node.id() and re.search(r"-hq-\d+$", node.id()):
                anchor = node.id()
                break
            node = node.parent
        meta = prob.find(cls="hq-meta")
        title = anchor or f"hard-question-{count}"
        body_parts = [clean(prob.text_content())]
        items.append({
            "id": f"hard_question:{anchor or count}",
            "type": "hard_question",
            "title": cap(title, MAX_TITLE),
            "subtitle": clean(meta.text_content()) if meta else "",
            "topic": anchor.rsplit("-hq-", 1)[0] if anchor else "",
            "url": rel,
            "anchor": anchor,
            "body": clean(" ".join(body_parts))[:MAX_BODY],
            "tags": ["hard", "exam"],
            "level": "hard",
            "meta": {},
        })
        count += 1
    return count


def _find_next_sibling_with_class(node, cls):
    cur = node
    while cur.parent is not None:
        siblings = cur.parent.children
        idx = siblings.index(cur)
        for sib in siblings[idx + 1:]:
            if sib.has_class(cls):
                return sib
        cur = cur.parent
    return None


def extract_exams_index(root: Node, rel: str, items: list):
    count = 0
    for card in root.find_all(cls="type-card"):
        h3 = card.find("h3")
        title = clean(h3.text_content()) if h3 else f"exam-card-{count}"
        body = clean(card.text_content())[:MAX_BODY]
        items.append({
            "id": f"exam:{count}",
            "type": "exam",
            "title": cap(title, MAX_TITLE),
            "subtitle": "",
            "topic": "",
            "url": rel,
            "anchor": "",
            "body": body,
            "tags": ["exam"],
            "level": "",
            "meta": {},
        })
        count += 1

    # traps
    trap_section = None
    for cand in root.find_all(lambda n: n.id() == "traps"):
        trap_section = cand
        break
    if trap_section:
        body = clean(trap_section.text_content())[:MAX_BODY]
        items.append({
            "id": "exam:traps",
            "type": "exam",
            "title": "Exam traps and pitfalls",
            "subtitle": "",
            "topic": "",
            "url": rel,
            "anchor": "traps",
            "body": body,
            "tags": ["exam", "trap"],
            "level": "",
            "meta": {"kind": "trap"},
        })
    return count


def extract_exam_mode(root: Node, rel: str, items: list):
    """Index the Exam Day Kit sections and every topic exam card separately,
    so a search for a trap, formula or trigger deep-links to the exact card."""
    count = 0
    for sec in root.find_all("section"):
        sid = sec.id()
        if not sid or sid == "cards":
            continue
        h2 = sec.find("h2")
        title = clean(h2.text_content()) if h2 else sid
        body = clean(sec.text_content())[:MAX_BODY]
        items.append({
            "id": f"exam_mode:kit:{sid}",
            "type": "exam_mode",
            "title": cap(title, MAX_TITLE),
            "subtitle": "Exam Day Kit — in-exam companion",
            "topic": "",
            "url": rel,
            "anchor": sid,
            "body": body,
            "tags": ["exam", "exam_mode", "in-exam", sid],
            "level": "",
            "meta": {"kind": "kit"},
        })
        count += 1
    for card in root.find_all(cls="ecard"):
        slug = card.get("data-slug", "")
        anchor = card.id() or (f"card-{slug}" if slug else "")
        if not anchor:
            continue
        h3 = card.find("h3")
        title = clean(h3.text_content()) if h3 else slug
        raw = card.get("data-search") or card.text_content()
        body = clean(raw)[:MAX_BODY]
        items.append({
            "id": f"exam_mode:card:{slug or anchor}",
            "type": "exam_mode",
            "title": cap(title + " — exam card", MAX_TITLE),
            "subtitle": "Triggers, formulas, traps and 60-second check",
            "topic": slug,
            "url": rel,
            "anchor": anchor,
            "body": body,
            "tags": ["exam", "exam_card", slug] if slug else ["exam", "exam_card"],
            "level": "",
            "meta": {"kind": "card", "slug": slug},
        })
        count += 1
    return count


def extract_tools_index(root: Node, rel: str, items: list):
    count = 0
    for row in root.find_all(cls="fn-row"):
        name_el = row.find(cls="fn-name")
        sig_el = row.find(cls="fn-sig")
        title = clean(name_el.text_content()) if name_el else f"function-{count}"
        body_parts = []
        if sig_el:
            body_parts.append(clean(sig_el.text_content()))
        body_parts.append(clean(row.text_content()))
        items.append({
            "id": f"tool:{title or count}",
            "type": "tool",
            "title": cap(title, MAX_TITLE),
            "subtitle": "",
            "topic": "",
            "url": rel,
            "anchor": "",
            "body": clean(" ".join(body_parts))[:MAX_BODY],
            "tags": ["tool", "library"],
            "level": "",
            "meta": {},
        })
        count += 1
    return count


def extract_notebooks_index(root: Node, rel: str, items: list):
    """The notebooks hub itself: one record per notebook card, deep-linked to
    its card on the hub page (url is the hub page and anchor is the card id),
    like the other index pages index themselves. This makes
    notebooks/index.html reachable through site search."""
    count = 0
    for unit in root.find_all(cls="nb-card"):
        title_el = unit.find("h3") or unit.find(cls="nb-topic")
        title = clean(title_el.text_content()) if title_el else f"notebook-{count}"
        body = clean(unit.text_content())[:MAX_BODY]
        anchor = unit.id() or ""
        items.append({
            "id": f"notebook:{count}",
            "type": "notebook",
            "title": cap(title, MAX_TITLE),
            "subtitle": "",
            "topic": "",
            "url": rel,
            "anchor": anchor,
            "body": body,
            "tags": ["notebook"],
            "level": "",
            "meta": {},
        })
        count += 1
    return count


def extract_notebook_page(root: Node, rel: str, items: list):
    title_el = root.find("h1")
    title = clean(title_el.text_content()) if title_el else "Notebook"
    desc = ""
    for m in root.find_all("meta"):
        if m.get("name") == "description":
            desc = m.get("content", "")
    body = (desc + " " + clean(root.text_content()))[:MAX_BODY]
    items.append({
        "id": f"notebookpage:{rel}",
        "type": "notebook",
        "title": cap(title, MAX_TITLE),
        "subtitle": cap(desc, MAX_SUBTITLE),
        "topic": "",
        "url": rel,
        "anchor": "",
        "body": body,
        "tags": ["notebook"],
        "level": "",
        "meta": {},
    })


def _link_text(a: Node) -> str:
    """Visible label of a link. The sidebar brand splits its name and its
    sub-title across two spans (`sb-title`, `sb-sub`); join them with a
    separator instead of concatenating them, so the brand reads
    "DTU 10060 Physics — Learning ecosystem" rather than
    "DTU 10060 PhysicsLearning ecosystem"."""
    spans = [c for c in a.children
             if c.tag == "span"
             and ("sb-title" in c.classes() or "sb-sub" in c.classes())]
    if len(spans) == 2:
        return clean(spans[0].text_content()) + " — " + clean(spans[1].text_content())
    return clean(a.text_content())


def extract_knowledge_graph(root: Node, rel: str, items: list):
    count = 0
    # nodes are links; collect distinct node labels
    seen = set()
    for a in root.find_all("a"):
        txt = _link_text(a)
        if txt and txt not in seen and len(txt) > 1:
            seen.add(txt)
            items.append({
                "id": f"graph:{count}",
                "type": "graph_node",
                "title": cap(txt, MAX_TITLE),
                "subtitle": "",
                "topic": "",
                "url": rel,
                "anchor": "",
                "body": "Knowledge-graph node: " + txt,
                "tags": ["knowledge-graph"],
                "level": "",
                "meta": {},
            })
            count += 1
    return count


def extract_homepage(root: Node, rel: str, items: list):
    meta = meta_of(root)
    items.append({
        "id": "topic:homepage",
        "type": "topic",
        "title": "DTU 10060 Physics — homepage",
        "subtitle": cap(meta.get("description", ""), MAX_SUBTITLE),
        "topic": "",
        "url": rel,
        "anchor": "",
        "body": clean(root.text_content())[:MAX_BODY],
        "tags": ["homepage"],
        "level": "",
        "meta": {},
    })


def extract_simple_page(root: Node, rel: str, kind: str, items: list):
    """Generic extraction for cheatsheet / quick-recap / glossary pages: one
    record per page, titled from the h1 (falling back to the meta description)
    with the visible text as the searchable body."""
    meta = meta_of(root)
    desc = meta.get("description", "")
    title_el = root.find("h1")
    title = clean(title_el.text_content()) if title_el else (desc or Path(rel).stem)
    body = (desc + " " + clean(root.text_content()))[:MAX_BODY]
    page_meta = {}
    if kind == "cheatsheet":
        priority, exam_relevance = _cheatsheet_exam_meta(root)
        if priority:
            page_meta["priority"] = priority
        if exam_relevance:
            page_meta["exam_relevance"] = exam_relevance
    items.append({
        "id": f"{kind}:{rel}",
        "type": kind,
        "title": cap(title, MAX_TITLE),
        "subtitle": cap(desc, MAX_SUBTITLE),
        "topic": "",
        "url": rel,
        "anchor": "",
        "body": body,
        "tags": [kind],
        "level": "",
        "meta": page_meta,
    })


# --------------------------------------------------------------------------- #
# anchor verification
# --------------------------------------------------------------------------- #
_id_cache = {}

# eid -> (topic_slug, topic_page_rel) for deep-linking exercise records to the
# topic-page row that carries the official answer.
TOPIC_EXERCISE_ROWS = {}


def anchor_exists(rel: str, anchor: str) -> bool:
    if not anchor:
        return True
    path = WEB / rel
    if not path.exists():
        return False
    if str(path) not in _id_cache:
        text = path.read_text(encoding="utf-8", errors="replace")
        ids = set(re.findall(r'id\s*=\s*["\']([^"\']+)["\']', text))
        ids.update(re.findall(r"id='([^']+)'", text))
        _id_cache[str(path)] = ids
    return anchor in _id_cache[str(path)]


# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #
def main():
    # Topic pages must be visited before the central exercise index so that
    # TOPIC_EXERCISE_ROWS is populated when central rows are deep-linked.
    html_files = sorted(
        WEB.rglob("*.html"),
        key=lambda p: (0 if page_kind(p.relative_to(WEB).as_posix()) == "topic" else 1,
                       p.as_posix()))
    items = []
    counts = {}
    pages_skipped = []
    anchors_checked = 0
    anchors_dropped = 0
    dropped_examples = []

    for path in html_files:
        rel = path.relative_to(WEB).as_posix()
        kind = page_kind(rel)
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            pages_skipped.append(f"{rel}: {exc}")
            continue
        root = parse(text)

        n_before = len(items)
        if kind == "homepage":
            extract_homepage(root, rel, items)
        elif kind == "topic":
            slug = Path(rel).parts[1]
            extract_topic(root, rel, slug, items, {})
        elif kind == "exercises_index":
            extract_exercises_index(root, rel, items)
        elif kind == "hard_questions_index":
            extract_hard_questions(root, rel, items)
        elif kind == "exams_index":
            extract_exams_index(root, rel, items)
        elif kind == "exam_mode":
            extract_exam_mode(root, rel, items)
        elif kind == "tools_index":
            extract_tools_index(root, rel, items)
        elif kind == "notebooks_index":
            extract_notebooks_index(root, rel, items)
        elif kind == "notebook_page":
            extract_notebook_page(root, rel, items)
        elif kind == "knowledge_graph":
            extract_knowledge_graph(root, rel, items)
        elif kind in ("cheatsheet", "quick_recap", "glossary"):
            extract_simple_page(root, rel, kind, items)
        else:
            pages_skipped.append(rel)
            continue
        # stamp each record from this page with its page kind
        for it in items[n_before:]:
            it["kind"] = kind

    # verify anchors and URLs
    verified_items = []
    url_exists_cache = {}
    for it in items:
        anchors_checked += 1
        path = WEB / it["url"]
        if str(path) not in url_exists_cache:
            url_exists_cache[str(path)] = path.exists()
        url_ok = url_exists_cache[str(path)]
        if not url_ok:
            pages_skipped.append(f"{it['url']} (url missing on disk)")
            continue
        anchor = it["anchor"]
        if anchor and not anchor_exists(it["url"], anchor):
            anchors_dropped += 1
            if len(dropped_examples) < 8:
                dropped_examples.append(f"{it['url']}#{anchor} ({it['type']})")
            anchor = ""
        it["anchor"] = anchor
        verified_items.append(it)

    # tally counts from the verified items (single source of truth)
    counts = {}
    for it in verified_items:
        counts[it["type"]] = counts.get(it["type"], 0) + 1

    # unique ids
    seen_ids = set()
    for it in verified_items:
        base = it["id"]
        k = base
        n = 1
        while k in seen_ids:
            k = f"{base}#{n}"
            n += 1
        seen_ids.add(k)
        it["id"] = k

    index = {
        "version": 1,
        "generated": datetime.now(timezone.utc).isoformat(),
        "counts": dict(sorted(counts.items())),
        "items": verified_items,
    }
    INDEX_PATH.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")

    report = {
        "generated": index["generated"],
        "files_parsed": len(html_files),
        "records": len(verified_items),
        "counts_by_type": dict(sorted(counts.items())),
        "bytes": INDEX_PATH.stat().st_size,
        "anchors_checked": anchors_checked,
        "anchors_dropped": anchors_dropped,
        "dropped_examples": dropped_examples,
        "pages_skipped": pages_skipped,
        "notes": [
            "exercise count targets 525 central-table records plus topic-page rows (dedup by id)",
            "hard_question target 95; tool target 81",
        ],
    }
    REPORT_PATH.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")

    print(f"parsed {len(html_files)} html files -> {len(verified_items)} records")
    print(f"counts: {counts}")
    print(f"bytes: {INDEX_PATH.stat().st_size}")
    print(f"anchors checked {anchors_checked}, dropped {anchors_dropped}")
    if dropped_examples:
        print("dropped examples:", dropped_examples)
    print(f"wrote {INDEX_PATH}")
    print(f"wrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
