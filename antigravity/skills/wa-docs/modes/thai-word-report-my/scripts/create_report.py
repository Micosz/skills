#!/usr/bin/env python3
"""Create an editable Word report from prepared content. See SKILL.md for examples."""
import argparse
from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Twips
from lxml import etree

from finish_word import finish

ASSETS = Path(__file__).resolve().parents[1] / "assets"
STARTERS = {"report": "starter.docx", "paper": "paper.docx"}
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
GEOMETRY = {"type", "pgSz", "pgMar", "lnNumType", "pgNumType", "cols", "vAlign", "titlePg", "textDirection", "bidi", "rtlGutter", "docGrid"}
TEXT_ROLES = {"h1", "h2", "h3", "p", "item", "caption", "ref", "wide"}


def load_starter(profile):
    doc = Document(ASSETS / STARTERS[profile])
    prototypes = {}
    for paragraph in doc.paragraphs:
        p = paragraph._p
        anchor = p.find(qn("w:bookmarkStart"))
        if anchor is not None:
            role = anchor.get(qn("w:name")).removeprefix("wr_")
            prototypes[role] = (p.find(qn("w:pPr")), p.find(qn("w:r") + "/" + qn("w:rPr")))
        p.getparent().remove(p)
    return doc, prototypes


def paragraph(doc, prototypes, role, text):
    pp, rp = prototypes[role]
    p = doc.add_paragraph()
    if pp is not None:
        p._p.insert(0, deepcopy(pp))
    for index, line in enumerate(validate_text(text).split("\n")):
        if index:
            p.add_run().add_break()
        run = p.add_run(line)
        if rp is not None:
            run._r.insert(0, deepcopy(rp))
    return p


def compact_break(p):
    # Break-only paragraphs should contribute at most one point of vertical space.
    gap = p.paragraph_format
    gap.space_before = gap.space_after = Pt(0)
    gap.line_spacing = Pt(1)


def layout_from(source):
    with ZipFile(source) as z:
        root = etree.fromstring(z.read("word/document.xml"), parser=etree.XMLParser(resolve_entities=False, no_network=True))
    body = root.find(W + "body")
    if body is None:
        raise ValueError("Use a standard .docx reference for the page layout.")
    sections, breaks = [], []
    has_content = False
    for block in body:
        if block.tag == W + "sectPr":
            sections.append(block)
            continue
        if block.tag != W + "p":
            has_content = True
            continue
        props = block.find(W + "pPr")
        before = props.find(W + "pageBreakBefore") if props is not None else None
        if before is not None and before.get(W + "val") not in {"0", "false", "off"} and has_content:
            breaks.append("page")
        for br in block.iter(W + "br"):
            if br.get(W + "type") in {"page", "column"}:
                breaks.append(br.get(W + "type"))
        end = props.find(W + "sectPr") if props is not None else None
        if end is not None:
            sections.append(end)
            breaks.append("section")
        has_content = has_content or any((n.text or "").strip() for n in block.iter(W + "t")) or next(block.iter(W + "drawing"), None) is not None
    if not sections or breaks.count("section") + 1 != len(sections):
        raise ValueError("The reference has an unsupported section structure; use the Documents template workflow.")
    return sections, breaks


def apply_geometry(section, source):
    dest = section._sectPr
    inherited_page = [deepcopy(node) for node in dest if etree.QName(node).localname in {"pgSz", "pgMar"} and source.find(node.tag) is None]
    for child in list(dest):
        if etree.QName(child).localname in GEOMETRY:
            dest.remove(child)
    for child in source:
        if etree.QName(child).localname in GEOMETRY:
            dest.append(deepcopy(child))
    for node in inherited_page:
        slot = dest.get_or_add_pgSz() if node.tag == W + "pgSz" else dest.get_or_add_pgMar()
        dest.replace(slot, node)


def column_count(section):
    cols = section._sectPr.find(qn("w:cols"))
    return int(cols.get(qn("w:num"), "1")) if cols is not None else 1


def set_columns(section, count):
    if type(count) is not int or count < 1 or count > 2:
        raise ValueError("Use one or two columns.")
    cols = section._sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols")
        section._sectPr.append(cols)
    for child in list(cols):
        cols.remove(child)
    cols.set(qn("w:num"), str(count))
    cols.set(qn("w:equalWidth"), "1")
    if cols.get(qn("w:space")) is None:
        cols.set(qn("w:space"), "720")


def available_width(section):
    cols = section._sectPr.find(qn("w:cols"))
    widths = [int(c.get(qn("w:w"))) for c in cols.findall(qn("w:col")) if c.get(qn("w:w"))] if cols is not None else []
    if widths:
        return Twips(min(widths))
    count = column_count(section)
    gap = int(cols.get(qn("w:space"), "720")) if cols is not None else 0
    usable = section.page_width.twips - section.left_margin.twips - section.right_margin.twips
    return Twips((usable - gap * (count - 1)) // count)


def validate_text(value):
    if not isinstance(value, str):
        raise ValueError("Paragraphs and table cells use text strings.")
    return value


def table_block(doc, rows):
    if not isinstance(rows, list) or not rows or not isinstance(rows[0], list) or not rows[0]:
        raise ValueError("Supply table rows, starting with the column labels.")
    size = len(rows[0])
    if any(not isinstance(r, list) or len(r) != size for r in rows):
        raise ValueError("Every table row must have the same number of cells.")
    table = doc.add_table(rows=len(rows), cols=size)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    width = available_width(doc.sections[-1]).twips // size
    for col in table.columns:
        col.width = Twips(width)
    for row_index, values in enumerate(rows):
        row = table.rows[row_index]
        if row_index == 0:
            row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
        for cell, value in zip(row.cells, values):
            cell.width = Twips(width)
            p = cell.paragraphs[0]
            r = p.add_run(validate_text(value))
            r.font.size = Pt(14)
            r.bold = r.font.cs_bold = row_index == 0
            size_cs = OxmlElement("w:szCs")
            size_cs.set(qn("w:val"), "28")
            r._r.get_or_add_rPr().append(size_cs)


def describe_layout(source):
    sections, breaks = layout_from(source)
    print(f"{len(sections)} section(s); {len(breaks)+1} content region(s)")
    for i, s in enumerate(sections, 1):
        cols = s.find(W + "cols")
        num = cols.get(W + "num", "1") if cols is not None else "1"
        print(f"  section {i}: {num} column(s)")
    print("Explicit boundaries: " + (", ".join(breaks) or "none"))


def short_column_layout(blocks):
    """Give short prose a visible second column at a paragraph boundary."""
    prose = {"p", "item", "h1", "h2", "ref"}
    if len(blocks) < 2 or any(not isinstance(b, list) or len(b) != 2 or not isinstance(b[0], str) or b[0] not in prose or not isinstance(b[1], str) for b in blocks):
        return blocks
    # Long or illustrated documents flow using Word's columns. For a short
    # page, prefer a heading near the halfway point and keep it with its text.
    weights = [len(text) + 25 for _, text in blocks]
    total = sum(weights)
    if total > 1600:
        return blocks
    candidates = []
    consumed = 0
    for index, (role, _) in enumerate(blocks[1:], 1):
        consumed += weights[index - 1]
        if blocks[index - 1][0] not in {"h1", "h2"}:
            penalty = 0 if role in {"h1", "h2"} else total * 0.08
            candidates.append((abs(consumed - total / 2) + penalty, index))
    if not candidates:
        return blocks
    _, cut = min(candidates)
    return [*blocks[:cut], ["column"], *blocks[cut:]]


def build(spec, destination, columns, layout_path, node, profile=None):
    if not isinstance(spec, dict) or not isinstance(spec.get("blocks", []), list):
        raise ValueError("Supply an object with a list of content blocks.")
    if destination.suffix.lower() != ".docx" or destination.exists():
        raise ValueError("Choose a new .docx output name.")
    if not (spec.get("title") or spec.get("blocks")):
        raise ValueError("Supply a title or at least one content block.")
    profile = profile or spec.get("profile") or "report"
    if profile not in STARTERS:
        raise ValueError("Unknown report profile.")
    doc, prototypes = load_starter(profile)
    sections, boundaries = layout_from(layout_path) if layout_path else ([], [])
    if profile == "paper" and not sections and columns is None:
        columns = 2
    if sections:
        apply_geometry(doc.sections[0], sections[0])
        if columns is not None:
            set_columns(doc.sections[0], columns)
    title = validate_text(spec.get("title", ""))
    authors = spec.get("authors", [])
    if isinstance(authors, str):
        authors = [authors]
    if not isinstance(authors, list):
        raise ValueError("Authors may be a name or a list of names.")
    author = "    ".join(validate_text(name) for name in authors)
    details = validate_text(spec.get("details", ""))
    cover = profile == "report" and spec.get("cover", False)
    if profile == "report" and not cover and not sections:
        doc.sections[0].different_first_page_header_footer = False
    if title:
        paragraph(doc, prototypes, "title", title)
    if spec.get("subtitle"):
        paragraph(doc, prototypes, "subtitle", spec["subtitle"])
    if author:
        if cover:
            paragraph(doc, prototypes, "byline_label", "จัดทำโดย")
            for person in authors:
                paragraph(doc, prototypes, "byline", person)
        else:
            paragraph(doc, prototypes, "byline", author)
    if details:
        paragraph(doc, prototypes, "details", details)
    if cover and doc.paragraphs and (spec.get("abstract") or spec.get("blocks")):
        doc.add_page_break()
    if spec.get("abstract"):
        paragraph(doc, prototypes, "abstract_heading", "บทคัดย่อ")
        abstract = spec["abstract"]
        for part in ([abstract] if isinstance(abstract, str) else abstract):
            paragraph(doc, prototypes, "abstract", part)
    if spec.get("keywords"):
        keywords = spec["keywords"]
        if isinstance(keywords, list):
            keywords = ", ".join(validate_text(k) for k in keywords)
        paragraph(doc, prototypes, "keywords", "คำสำคัญ  " + validate_text(keywords))
    if not sections and columns == 2:
        section = doc.add_section(WD_SECTION_START.CONTINUOUS) if doc.paragraphs else doc.sections[0]
        if profile == "paper" and len(doc.sections) > 1:
            compact_break(doc.paragraphs[-1])
        set_columns(section, 2)

    next_boundary = 0
    current_section = 0
    blocks = spec.get("blocks", [])
    if columns == 2 and not sections:
        blocks = short_column_layout(blocks)
    for block in blocks:
        if not isinstance(block, list) or not block or not isinstance(block[0], str):
            raise ValueError("Each block starts with a role, e.g. [\"p\", \"…\"].")
        role, *items = block
        if role == "next" and not items and sections:
            if next_boundary >= len(boundaries):
                raise ValueError("The reference has fewer explicit breaks than the content.")
            kind = boundaries[next_boundary]
            next_boundary += 1
            if kind == "section":
                current_section += 1
                section = doc.add_section()
                apply_geometry(section, sections[current_section])
                if columns is not None:
                    set_columns(section, columns)
            else:
                doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE if kind == "page" else WD_BREAK.COLUMN)
        elif role in TEXT_ROLES and len(items) == 1:
            paragraph(doc, prototypes, role if role in prototypes else "p", items[0])
        elif role == "table" and len(items) == 1:
            table_block(doc, items[0])
        elif role == "image" and len(items) in {1, 2}:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = len(items) == 2
            p.add_run().add_picture(str(Path(items[0]).resolve()), width=available_width(doc.sections[-1]))
            if len(items) == 2:
                paragraph(doc, prototypes, "caption", items[1])
        elif role == "page" and not items and not sections:
            doc.add_page_break()
        elif role == "column" and not items and not sections and column_count(doc.sections[-1]) > 1:
            boundary = doc.add_paragraph()
            compact_break(boundary)
            boundary.add_run().add_break(WD_BREAK.COLUMN)
        elif role == "section" and len(items) == 2 and not sections and items[1] in {"newPage", "continuous"}:
            sec = doc.add_section(WD_SECTION_START.NEW_PAGE if items[1] == "newPage" else WD_SECTION_START.CONTINUOUS)
            set_columns(sec, items[0])
        else:
            raise ValueError(f"Unrecognized block or invalid arguments for {role!r}.")
    if sections and next_boundary != len(boundaries):
        raise ValueError(f"Use one [\"next\"] block for each explicit reference boundary ({len(boundaries)} total).")
    props = doc.core_properties
    props.title = title[:255]
    props.author = ", ".join(authors)[:255]
    props.created = props.modified = datetime.now(timezone.utc)
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        draft = Path(temp) / "draft.docx"
        doc.save(draft)
        stats = finish(draft, destination, node)
    print(f"{destination} | {profile} | {len(doc.sections)} section(s) | {stats['standalone']} verified U+200B")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("content", type=Path, nargs="?", help="UTF-8 JSON content plan")
    p.add_argument("output", type=Path, nargs="?")
    p.add_argument("--columns", type=int, choices=[1, 2])
    p.add_argument("--profile", choices=STARTERS, help="report (CS301) or paper (CS374); default report")
    p.add_argument("--layout-from", type=Path, help="adopt page geometry and explicit boundaries from a DOCX")
    p.add_argument("--inspect-layout", type=Path, help="show reference boundaries and stop")
    p.add_argument("--node", help="Node runtime with Intl.Segmenter('th')")
    args = p.parse_args()
    if args.inspect_layout:
        describe_layout(args.inspect_layout)
        return
    if not args.content or not args.output:
        p.error("Supply a content file and output path, or --inspect-layout.")
    try:
        build(json.loads(args.content.read_text(encoding="utf-8-sig")), args.output, args.columns, args.layout_from, args.node, args.profile)
    except (ValueError, OSError, TypeError) as exc:
        p.exit(1, str(exc) + "\n")


if __name__ == "__main__":
    main()
