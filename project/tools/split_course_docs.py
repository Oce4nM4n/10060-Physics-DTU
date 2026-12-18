#!/usr/bin/env python3
"""Split the course materials into per-chapter plain text.

Everything here reads the ALREADY-EXTRACTED .txt files under
project/extracted/text/ - no PDF is opened (RULE 0).

Produces, under project/extracted/text/books/<slug>/:

    <nn>-<slug>.txt   one file per chapter/section
    _index.json       book metadata, chapter list, section list
    _briefs/NN.md     the per-chapter brief handed to the tutor thread

Books handled:
    physics-10060-summary   Formula_Booklets_Unknown_7_pdf.txt  (17 chapters)
    formula-booklet-4/5/6   Formula_Booklets_Unknown_{4,5,6}_pdf.txt
    course-notes            the 11 noter_*.html notes (1 unit each)

Chapters are cut at LINE offsets, not page boundaries: several booklet
sections share a printed page, and a page boundary would silently merge them.
"""
import json
import os
import re
import unicodedata
from pathlib import Path

ROOT = Path(os.environ.get("PHYSICS_ROOT", Path(__file__).resolve().parents[2]))
TEXT = ROOT / "project/extracted/text"
OUT = TEXT / "books"


def slugify(text, maxlen=60):
    text = unicodedata.normalize("NFKD", text)
    text = text.replace("—", "-").replace("–", "-").replace("’", "").replace("'", "")
    text = re.sub(r"[^0-9A-Za-z]+", "-", text).strip("-").lower()
    if len(text) > maxlen:
        text = text[:maxlen].rstrip("-")
    return text


def strip_lf(txt):
    """Collapse the dot-leader noise the .txt extraction leaves in TOC lines."""
    txt = re.sub(r"(?:\.\s*){4,}", " … ", txt)
    txt = re.sub(r"[ \t]+", " ", txt)
    return txt.strip()


# a leader is 4+ dots (any spacing) or a wide gap before a trailing page number
LEADER_RE = re.compile(r"(?:\.\s*){4,}|\S {3,}\S")


def norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def line_index(raw):
    """[(offset, text, page_index)] for the whole document."""
    out = []
    off = 0
    page = 0
    for line in raw.split("\n"):
        text = line
        if "\f" in text:
            text = text.replace("\f", "")
            page += 1
        out.append((off, text, page))
        off += len(line) + 1
    return out


def find_seq(lines, targets, start_at=0):
    """For each target, find its line offset by scanning forward.

    A target is (title, key) where key is the section/chapter number for
    numbered documents (the body heading is "7  Kinematics") and None
    otherwise (the body heading is just "Kinematics").

    Returns [(title, offset)] in document order.  Scanning forward (rather
    than searching the whole document each time) keeps same-page siblings
    apart: the second title is found after the first.
    """
    found = []
    pos = start_at
    for title, key in targets:
        want = norm(title)
        hit = None
        for idx in range(pos, len(lines)):
            got = norm(lines[idx][1])
            if got == want:
                hit = idx
                break
            if key is not None:
                kn = norm(str(key))
                if got == f"{kn} {want}" or got.startswith(f"{kn} {want}"):
                    hit = idx
                    break
        if hit is None:
            found.append((title, None))
            continue
        found.append((title, lines[hit][0]))
        pos = hit + 1
    return found


# ---------------------------------------------------------------------------
# TOC parsing
# ---------------------------------------------------------------------------
def toc_entries(lines, max_toc_pages=3, numbered=False):
    """[(title, printed_page, key)] from the document's table of contents.

    Two leader styles occur in this corpus:
      * dot leaders  - "Kinematics . . . . . . . . . 12"
      * blank leaders - "Kinematics                        12"
    Both are accepted; the numbered form additionally accepts "3.1 Title ... 9",
    whose key is "3.1" and whose page is the trailing number.

    The TOC is a CONTIGUOUS block of entry lines.  It ends at the first
    non-blank line that is not an entry - that line is the first line of the
    body.  A bare number is a page footer, not an entry: it is skipped without
    ending the block, because booklets 4 and 5 put their TOC on page 0 and
    booklet 6's TOC runs onto page 1 with a footer in between.

    Returns (entries, body_start_offset): the body begins right after the last
    table-of-contents line, so the heading search cannot match a TOC line.
    """
    entries = []  # (key, title, page, offset)
    started = False
    for off, line, page in lines:
        if page >= max_toc_pages:
            continue
        s = strip_lf(line)
        if not s:
            continue                       # blank lines do not end the block
        if re.fullmatch(r"\d{1,4}", s):
            continue                       # page footer
        if re.search(r"\S+\s+Contents\s*$", s):
            continue                       # running page header ("... Contents")
        m = None
        key = title = None
        pg = 0
        if numbered:
            m = re.match(r"^(\d{1,2})\.(\d{1,2})\s*(.+?)\s+(\d{1,4})$", s)
            if m:
                key = f"{m.group(1)}.{m.group(2)}"
                title = m.group(3).strip(" …")
                pg = int(m.group(4))
            else:
                m = re.match(r"^(\d{1,2})\.?\s*(.+?)\s+(\d{1,4})$", s)
                if m:
                    key = m.group(1)
                    title = m.group(2).strip(" …")
                    pg = int(m.group(3))
        else:
            m = re.match(r"^(.+?)\s+(\d{1,4})$", s)
            if m:
                key = None
                title = m.group(1).strip(" …")
                pg = int(m.group(2))
        if m:
            if len(title) >= 2:
                entries.append((key, title, pg, off))
                started = True
            continue
        if started:
            break                          # the TOC block has ended
    out, seen = [], set()
    last_off = -1
    for key, title, pg, off in entries:
        if title.lower().startswith("table of c"):
            continue
        if norm(title) in seen:
            continue
        seen.add(norm(title))
        out.append((title, pg, key))
        last_off = max(last_off, off)
    return out, last_off + 1


# ---------------------------------------------------------------------------
# 10060 Physics summary (Unknown-7)
# ---------------------------------------------------------------------------
SUM_CH_RE = re.compile(r"^\s{0,14}(\d{1,2})\s{2,}([A-Z][A-Za-z][^\n]{2,70})\s*$")


def split_summary():
    src = TEXT / "Formula_Booklets_Unknown_7_pdf.txt"
    raw = src.read_text(encoding="utf-8")
    pages = raw.split("\f")
    lines = line_index(raw)

    toc, body_start = toc_entries(lines, max_toc_pages=8, numbered=True)
    ch_toc = [(t, pg, k) for t, pg, k in toc if k is not None and "." not in str(k)]
    secs = {}
    for t, pg, key in toc:
        if key is not None and "." in str(key):
            secs.setdefault(str(key).split(".")[0], []).append([key, t, pg])

    body_line = 0
    while body_line < len(lines) and lines[body_line][0] < body_start:
        body_line += 1

    found = find_seq(lines, [(t, k) for t, pg, k in ch_toc], start_at=body_line)
    chapters = []
    for (title, off), (_, pg, _) in zip(found, ch_toc):
        if off is None:
            continue
        chapters.append({"number": len(chapters) + 1, "title": title,
                         "offset": off, "toc_page": pg, "sections": []})
    for k, c in enumerate(chapters):
        c["number"] = k + 1
        c["sections"] = secs.get(str(k + 1), [])

    return {
        "slug": "physics-10060-summary",
        "title": "10060 Physics Summary",
        "publisher": "DTU (student-compiled)",
        "source": "Formula Booklets/Unknown-7.pdf",
        "chapters": chapters,
    }


# ---------------------------------------------------------------------------
# Formula booklets 4 / 5 / 6
# ---------------------------------------------------------------------------
def split_formula_booklet(n):
    """Split by the booklet's own table-of-contents entries.

    Unknown-4 and Unknown-5 are Halliday-chapter formula sheets; Unknown-6 is a
    numbered topic list.  Every TOC entry title reappears as a standalone
    heading line in the body, so the body decides where a section starts.
    """
    src = TEXT / f"Formula_Booklets_Unknown_{n}_pdf.txt"
    raw = src.read_text(encoding="utf-8")
    pages = raw.split("\f")
    lines = line_index(raw)

    numbered = (n == 6)
    # booklet 6's contents run onto the page the body starts on, so the body
    # start is taken from the last TOC line rather than a page boundary
    toc, body_start = toc_entries(lines, max_toc_pages=3, numbered=numbered)

    # the numbered booklet's TOC also lists subsections ("1.1 ..."); keep them
    # as the section spine of the chapter they belong to
    secs = {}
    top = []
    for t, pg, k in toc:
        if numbered and k is not None and re.match(r"^\d{1,2}\.\d{1,2}", norm(str(k))):
            secs.setdefault(str(k).split(".")[0], []).append([str(k), t, pg])
        else:
            top.append((t, pg, k))

    body_line = 0
    while body_line < len(lines) and lines[body_line][0] < body_start:
        body_line += 1

    titles = [(t, k) for t, _, k in top]
    found = find_seq(lines, titles, start_at=body_line)

    chapters = []
    for (title, off), (_, pg, k) in zip(found, top):
        if off is None:
            continue
        chapters.append({"number": len(chapters) + 1, "title": title,
                         "offset": off, "toc_page": pg, "sections": [],
                         "supers": []})
    for k, c in enumerate(chapters):
        c["sections"] = secs.get(str(k + 1), [])

    # A heading with no content of its own (booklet 4's "Formulas", which is a
    # super-heading over the formula chapters) becomes a part-header of the
    # chapter that follows it, instead of a chapter of its own.
    keep = []
    pending = []
    for k, c in enumerate(chapters):
        end = chapters[k + 1]["offset"] if k + 1 < len(chapters) else len(raw)
        if end - c["offset"] < 50:
            pending.append({"title": c["title"], "offset": c["offset"]})
            continue
        c["supers"] = pending
        pending = []
        keep.append(c)
    for k, c in enumerate(keep):
        c["number"] = k + 1

    return {
        "slug": f"formula-booklet-{n}",
        "title": f"Physics Formula Booklet {n}",
        "publisher": "DTU 10060 (Ioannis Karras / student-compiled)",
        "source": f"Formula Booklets/Unknown-{n}.pdf",
        "chapters": keep,
    }


# ---------------------------------------------------------------------------
# Course notes (the 11 noter_*.html notes)
# ---------------------------------------------------------------------------
NOTE_FILES = [
    ("noter_01_temperatur_og_varme_Copy_html.txt", "01", "Termodynamik 1 — Temperatur og varme",
     "thermodynamics"),
    ("noter_02_kinetisk_gasteori_Copy_html.txt", "02", "Termodynamik 2 — Kinetisk gasteori",
     "thermodynamics"),
    ("noter_03_foerste_hovedsaetning_Copy_1_html.txt", "03",
     "Termodynamik 3 — Første hovedsætning", "thermodynamics"),
    ("noter_04_anden_hovedsaetning_Copy_html.txt", "04",
     "Termodynamik 4 — Anden hovedsætning", "thermodynamics"),
    ("noter_05_varmepumper_html.txt", "05", "Varmepumper", "heat-pumps"),
    ("noter_06_gravitation_Copy_html.txt", "06", "Gravitation", "gravitation"),
    ("noter_07_ladning_og_felt_html.txt", "07", "Elektriske ladninger og felter",
     "electric-charges-fields"),
    ("noter_08_potential_stroem_og_resistans_html.txt", "08",
     "Elektrisk potentiale, strøm og modstand", "electric-potential-currents"),
    ("noter_09_magnetiske_kraefter_og_felter_html.txt", "09",
     "Magnetiske kræfter og felter", "magnetic-fields-forces"),
    ("noter_10_magnetfeltet_fra_en_stroem_v2_html.txt", "10",
     "Magnetfeltet fra en strøm", "sources-magnetic-field"),
    ("noter_12_generatorer_og_elektromotorer_v10_html.txt", "12",
     "Generatorer og elektromotorer", "generators-motors"),
]


def note_toc_line(raw):
    """The note's own table of contents: the last non-empty line before 'Pensum'."""
    lines = raw.split("\n")
    idx = None
    for i, l in enumerate(lines):
        if "Pensum" in l:
            idx = i
            break
    if idx is None:
        return ""
    for i in range(idx - 1, -1, -1):
        if lines[i].strip():
            return lines[i].strip()
    return ""


def note_sections(raw):
    """[[number, title, page]] for the note's sections.

    The body headings (" 1 Newtons gravitationslov") give the best titles; the
    note's own table of contents is used as a fallback and to catch sections
    whose body heading was not recovered.
    """
    heads = []
    for m in re.finditer(r"^\s{0,4}(\d{1,2})\s{1,3}([^.\n=]{2,70})\s*$", raw, re.M):
        title = m.group(2).strip()
        if "\u00b7" in title or "=" in title:      # a formula, not a heading
            continue
        heads.append((int(m.group(1)), title))

    toc = note_toc_line(raw)
    toc_secs = []
    if toc:
        marks = list(re.finditer(r"(?:^|\s)(\d{1,2})\s", toc))
        for k, m in enumerate(marks):
            end = marks[k + 1].start() if k + 1 < len(marks) else len(toc)
            t = toc[m.end():end].strip(" .")
            if t:
                toc_secs.append((int(m.group(1)), t))

    secs = list(heads)
    covered = {n for n, _ in secs}
    for n, t in toc_secs:
        if n not in covered:
            secs.append((n, t))
    return [[n, t, None] for n, t in sorted(secs)]


def split_notes():
    prefix = "10060_Physics_Polytechnical_Foundation_Spring_2026_1232026_624_PM_"
    chapters = []
    for fname, num, title, topic in NOTE_FILES:
        p = TEXT / (prefix + fname)
        if not p.exists():
            print(f"  !! missing note file: {p.name}")
            continue
        raw = p.read_text(encoding="utf-8")
        secs = note_sections(raw)
        chapters.append({
            "number": int(num),
            "title": title,
            "topic": topic,
            "file": p.name,
            "characters": len(raw),
            "sections": secs,
        })
    return {
        "slug": "course-notes",
        "title": "10060 Physics Course Notes (noter)",
        "publisher": "DTU 10060",
        "source": "allSlides/noter_*.html",
        "single_file": True,
        "chapters": chapters,
    }


# ---------------------------------------------------------------------------
def write_book(book):
    outdir = OUT / book["slug"]
    outdir.mkdir(parents=True, exist_ok=True)
    briefs = outdir / "_briefs"
    briefs.mkdir(parents=True, exist_ok=True)

    if book.get("single_file"):
        index = {"book": book["title"], "publisher": book["publisher"],
                 "source_pdf": book["source"], "slug": book["slug"],
                 "chapter_count": len(book["chapters"]), "chapters": []}
        for ch in book["chapters"]:
            src = TEXT / ch["file"]
            raw = src.read_text(encoding="utf-8")
            fname = f"{ch['number']:02d}-{slugify(ch['title'])}.txt"
            header = [
                "=" * 78,
                f"BOOK      : {book['title']} ({book['publisher']})",
                f"CHAPTER   : {ch['number']} - {ch['title']}",
                f"SOURCE    : {book['source']}  ->  {ch['file']}",
                "=" * 78,
            ]
            (outdir / fname).write_text("\n".join(header) + "\n" + raw, encoding="utf-8")
            index["chapters"].append({
                "number": ch["number"], "title": ch["title"], "file": fname,
                "printed_first_page": None, "printed_last_page": None,
                "pdf_first_page": None, "pdf_last_page": None,
                "characters": len(raw) + len("\n".join(header)),
                "sections": [{"number": a, "title": b, "page": c}
                             for a, b, c in ch["sections"]],
            })
        (outdir / "_index.json").write_text(
            json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        total = sum(c["characters"] for c in index["chapters"])
        print(f"{book['slug']:28s} chapters={len(index['chapters']):3d}  chars={total:>9,}")
        return index

    src = TEXT / {
        "physics-10060-summary": "Formula_Booklets_Unknown_7_pdf.txt",
        "formula-booklet-4": "Formula_Booklets_Unknown_4_pdf.txt",
        "formula-booklet-5": "Formula_Booklets_Unknown_5_pdf.txt",
        "formula-booklet-6": "Formula_Booklets_Unknown_6_pdf.txt",
    }[book["slug"]]
    raw = src.read_text(encoding="utf-8")
    pages = raw.split("\f")
    # absolute offset of each page start
    page_off, acc = [], 0
    for p in pages:
        page_off.append(acc)
        acc += len(p) + 1

    index = {"book": book["title"], "publisher": book["publisher"],
             "source_pdf": book["source"], "slug": book["slug"],
             "chapter_count": len(book["chapters"]), "chapters": []}
    problems = []
    chs = book["chapters"]
    def start_of(ch):
        # a super-heading ("Formulas") belongs to the chapter that follows it
        supers = ch.get("supers") or []
        return supers[0]["offset"] if supers else ch["offset"]

    for k, ch in enumerate(chs):
        supers = ch.get("supers") or []
        start = start_of(ch)
        end = start_of(chs[k + 1]) if k + 1 < len(chs) else len(raw)
        body = raw[start:end]
        # find the page this chapter starts on, for the header
        pno = max(i for i, o in enumerate(page_off) if o <= start) if start else 0
        pno_end = max(i for i, o in enumerate(page_off) if o <= max(end - 1, start))
        text = body.strip() + "\n"
        fname = f"{ch['number']:02d}-{slugify(ch['title'])}.txt"
        header = [
            "=" * 78,
            f"BOOK      : {book['title']} ({book['publisher']})",
            f"CHAPTER   : {ch['number']} - {ch['title']}",
            f"PAGES     : extracted pages {pno}-{pno_end}",
            f"SOURCE PDF: {book['source']}",
        ]
        if supers:
            header.append("PART OF   : " + " / ".join(s["title"] for s in supers))
        if ch["sections"]:
            header.append("SECTIONS  :")
            for num, title, page in ch["sections"]:
                header.append(f"    {num} {title}".rstrip() +
                              (f"   (p.{page})" if page else ""))
        header.append("=" * 78)
        (outdir / fname).write_text("\n".join(header) + "\n" + text, encoding="utf-8")
        index["chapters"].append({
            "number": ch["number"], "title": ch["title"], "file": fname,
            "printed_first_page": pno, "printed_last_page": pno_end,
            "pdf_first_page": pno + 1, "pdf_last_page": pno_end + 1,
            "characters": len(text) + len("\n".join(header)),
            "sections": [{"number": a, "title": b, "page": c}
                         for a, b, c in ch["sections"]],
        })
    (outdir / "_index.json").write_text(
        json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    total = sum(c["characters"] for c in index["chapters"])
    print(f"{book['slug']:28s} chapters={len(index['chapters']):3d}  chars={total:>9,}")
    return index


if __name__ == "__main__":
    write_book(split_summary())
    for n in (4, 5, 6):
        write_book(split_formula_booklet(n))
    write_book(split_notes())
