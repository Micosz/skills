#!/usr/bin/env python3
"""Apply Thai word wrapping to the body of a Word document without retyping it."""
import argparse
from bisect import bisect_left
from copy import deepcopy
import errno
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

from lxml import etree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
WORD_2023 = "http://schemas.microsoft.com/office/word/2023/wordml/word16du"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
DOCUMENT = "word/document.xml"
MARK = "\u200b"
THAI = re.compile("[ก-ฮ]")
RICH_FIELD = {W + name for name in ("fldChar", "fldSimple", "instrText", "ins", "del", "moveFrom", "moveTo", "pPrChange", "rPrChange")}
SCOPE_HEADING = re.compile(r"^(?:(?:\d+\.)+\s*)?(?:เอกสารอ้างอิง|บรรณานุกรม|references|bibliography)(?:\s*\(.*\))?$", re.I)
PROTECTED_STYLE = re.compile(r"heading|title|subtitle|toc|bibliograph|reference|code|หัวเรื่อง|สารบัญ", re.I)
AFTER_JC = {W + name for name in ("textDirection", "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange")}
THAI_ALIGN = {"both", "thaiDistribute", "distribute"}


def read_xml(z, name):
    return ET.fromstring(z.read(name), parser=ET.XMLParser(resolve_entities=False, no_network=True))


def value(parent, path):
    element = parent.find(path) if parent is not None else None
    return element.get(W + "val") if element is not None else None


def text_of(p):
    return "".join(t.text or "" for t in p.iter(W + "t"))


def style_chain(p, styles, default):
    key = value(p, W + "pPr/" + W + "pStyle") or default
    visited = set()
    while key and key not in visited:
        visited.add(key)
        style = styles.get(key)
        if style is None:
            yield key, None
            break
        yield key, style
        key = value(style, W + "basedOn")


def alignment(props):
    if props is not None:
        align = value(props, W + "jc")
        if align is None:
            align = value(props, MC + "AlternateContent/" + MC + "Choice/" + W + "jc")
        return align
    return None


def inspect_paragraph(p, chain, in_references, in_field, doc_alignment, selected, captions):
    props = p.find(W + "pPr")
    names = " ".join(key + " " + (value(s, W + "name") or "") for key, s in chain)
    inherited_props = [s.find(W + "pPr") for _, s in chain if s is not None]
    align = next((a for a in map(alignment, [props, *inherited_props]) if a), doc_alignment)
    if not THAI.search(text_of(p)):
        return "skip • no Thai"
    if in_field or any(e.tag in RICH_FIELD for e in p.iter()):
        return "skip • field or revision"
    if in_references:
        return "skip • references"
    if re.search(r"caption|คำอธิบายภาพ|คำอธิบายรูป", names, re.I):
        return "caption" if captions and selected is not False else "skip • caption"
    if PROTECTED_STYLE.search(names) or any(value(pr, W + "outlineLvl") not in {None, "9"} for pr in [props, *inherited_props]):
        return "skip • heading or special style"
    if align in {"center", "right", "end"}:
        return "skip • centered or right aligned"
    if selected is False:
        return "skip • outside selection"
    if selected or align in THAI_ALIGN:
        return "body"
    return "review • select explicitly to justify"


def plain_groups(p):
    group = []
    for run in p:
        eligible = run.tag == W + "r" and len(run.findall(W + "t")) == 1
        if eligible:
            props = run.find(W + "rPr")
            eligible = all(c.tag in {W + "rPr", W + "t"} for c in run) and not any(
                props is not None and props.find(W + k) is not None
                for k in ("vanish", "webHidden")
            ) and not re.search(r"code|hyperlink", value(props, W + "rStyle") or "", re.I)
        if eligible:
            group.append(run)
        elif group:
            yield group
            group = []
    if group:
        yield group


def set_body_alignment(p):
    props = p.find(W + "pPr")
    if props is None:
        props = ET.Element(W + "pPr")
        p.insert(0, props)
    # Keep an existing compatibility rule. Otherwise place jc in schema order.
    for alt in props.findall(MC + "AlternateContent"):
        if next(alt.iter(W + "jc"), None) is not None:
            return False
    current = props.find(W + "jc")
    index = next((i for i, node in enumerate(props) if node.tag in AFTER_JC), len(props))
    if current is not None:
        index = props.index(current)
        props.remove(current)
    alt = ET.Element(MC + "AlternateContent", nsmap={"mc": MC[1:-1], "w16du": WORD_2023})
    choice = ET.SubElement(alt, MC + "Choice", Requires="w16du")
    ET.SubElement(choice, W + "jc", {W + "val": "thaiDistribute"})
    fallback = ET.SubElement(alt, MC + "Fallback")
    ET.SubElement(fallback, W + "jc", {W + "val": "both"})
    props.insert(index, alt)
    return True


def marker_run(source):
    mark = ET.Element(W + "r")
    props = ET.SubElement(mark, W + "rPr")
    ET.SubElement(props, W + "rFonts", {W + k: "Arial" for k in ("ascii", "hAnsi", "cs")})
    ET.SubElement(props, W + "noProof")
    for k in ("sz", "szCs"):
        size = source.find(W + "rPr/" + W + k)
        if size is not None:
            props.append(deepcopy(size))
    ET.SubElement(props, W + "lang", {W + "bidi": "th-TH"})
    ET.SubElement(mark, W + "t").text = MARK
    return mark


def add_breaks(runs, indices):
    offset = 0
    for run in runs:
        original = run.find(W + "t").text or ""
        end = offset + len(original)
        cuts = [i - offset for i in indices[bisect_left(indices, offset):bisect_left(indices, end)]]
        offset = end
        if not cuts:
            continue
        start = 0
        for cut in [*cuts, len(original)]:
            if start < cut:
                fragment = deepcopy(run)
                t = fragment.find(W + "t")
                t.text = original[start:cut]
                if t.text[0].isspace() or t.text[-1].isspace():
                    t.set(XML_SPACE, "preserve")
                run.addprevious(fragment)
            if cut < len(original):
                run.addprevious(marker_run(run))
            start = cut
        run.getparent().remove(run)


def parse_selection(spec):
    if spec is None:
        return None
    numbers = set()
    for item in spec.split(","):
        match = re.fullmatch(r"(\d+)(?:-(\d+))?", item.strip())
        if not match:
            raise ValueError("--paragraphs expects numbers or ranges such as 2,5-7")
        start = int(match[1])
        end = int(match[2] or start)
        if start < 1 or start > end:
            raise ValueError("invalid paragraph range: " + item)
        numbers.update(range(start, end + 1))
    return numbers


def dictionary_breaks(strings, node):
    if not strings:
        return []
    if not node:
        bundled = Path(sys.executable).parent.parent.parent / "node/bin/node"
        node = str(bundled) if bundled.is_file() else shutil.which("node")
    if not node:
        raise ValueError("Pass --node with the bundled Node executable.")
    helper = Path(__file__).with_name("word_breaks.cjs")
    output = subprocess.check_output([node, str(helper)], input=json.dumps(strings).encode("utf8"))
    return json.loads(output)


def publish_staged(staged, target):
    try:
        os.link(staged, target)
    except OSError as exc:
        if exc.errno not in {errno.ENOTSUP, errno.EPERM, errno.EXDEV, errno.ENOSYS}:
            raise
        with target.open("xb"):
            pass
        try:
            os.replace(staged, target)
        except OSError:
            target.unlink(missing_ok=True)
            raise


def publish_copy(source, target):
    # Even an unchanged output must be independent of a document the user edits.
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        staged = Path(tmp) / "result.docx"
        shutil.copyfile(source, staged)
        publish_staged(staged, target)


def process(args):
    selection = parse_selection(args.paragraphs)
    if not args.list and (args.output is None or args.output.suffix.lower() != ".docx"):
        raise ValueError("supply a new .docx output path or use --list")
    if not args.list and args.output.exists():
        raise ValueError("output exists; choose a new file name")
    with ZipFile(args.source) as archive:
        root = read_xml(archive, DOCUMENT)
        body = root.find(W + "body")
        if body is None:
            raise ValueError("unsupported WordprocessingML body")
        styles_root = read_xml(archive, "word/styles.xml") if "word/styles.xml" in archive.namelist() else ET.Element("styles")
        styles = {s.get(W + "styleId"): s for s in styles_root.findall(W + "style") if s.get(W + "type") == "paragraph"}
        default = next((k for k, s in styles.items() if s.get(W + "default") in ("1", "true")), "Normal")
        doc_alignment = value(styles_root, W + "docDefaults/" + W + "pPrDefault/" + W + "pPr/" + W + "jc")
        todo = []
        groups = []
        paragraphs = 0
        field_depth = 0
        references = False
        for block in body:
            # Long fields (e.g. a TOC) can span paragraphs.
            in_field = field_depth > 0
            for field in block.iter(W + "fldChar"):
                kind = field.get(W + "fldCharType")
                field_depth = max(0, field_depth + (kind == "begin") - (kind == "end"))
            if block.tag != W + "p":
                continue
            paragraphs += 1
            chain = list(style_chain(block, styles, default))
            raw = text_of(block).replace(MARK, "").strip()
            if SCOPE_HEADING.fullmatch(raw):
                references = True
            elif any(re.search(r"heading\s*1\b", key + " " + (value(s, W + "name") or ""), re.I) for key, s in chain):
                references = False
            selected = None if selection is None else paragraphs in selection
            kind = inspect_paragraph(block, chain, references, in_field, doc_alignment, selected, args.captions)
            if args.list:
                print(f"{paragraphs:4}  {kind:39}  {raw[:76]}")
            elif kind in {"body", "caption"}:
                todo.append((kind, block))
                groups.extend(plain_groups(block))
        if selection and max(selection) > paragraphs:
            raise ValueError(f"document has only {paragraphs} top-level body paragraphs")
        if args.list:
            return
        before = [text_of(p).replace(MARK, "") for p in body.iter(W + "p")]
        strings = ["".join(text_of(r) for r in runs) for runs in groups]
        boundaries = dictionary_breaks(strings, args.node)
        added = sum(map(len, boundaries))
        for runs, cuts in zip(groups, boundaries):
            if cuts:
                add_breaks(runs, cuts)
        changed = sum(set_body_alignment(p) for kind, p in todo if kind == "body" and not args.breaks_only)
        if before != [text_of(p).replace(MARK, "") for p in body.iter(W + "p")]:
            raise ValueError("visible text changed; output was not saved")
        target = args.output
        with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
            staged = Path(tmp) / "document.docx"
            if changed or added:
                replacement = ET.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
                with ZipFile(staged, "w") as out:
                    out.comment = archive.comment
                    for info in archive.infolist():
                        out.writestr(info, replacement if info.filename == DOCUMENT else archive.read(info))
            else:
                shutil.copyfile(args.source, staged)
            publish_staged(staged, target)
        print(f"Selected paragraphs: {len(todo)} | new word breaks: {added} | alignments changed: {changed}")
        print(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path, nargs="?")
    parser.add_argument("--list", action="store_true", help="list top-level paragraph numbers, selection status and first words")
    parser.add_argument("--paragraphs", help="replace the automatic body selection, e.g. 2,4-6; structural protections still apply")
    parser.add_argument("--captions", action="store_true", help="also mark caption word boundaries, keeping caption alignment")
    parser.add_argument("--breaks-only", action="store_true", help="add word boundaries while keeping all alignments")
    parser.add_argument("--node", help="path to a Node executable with Thai ICU support")
    args = parser.parse_args()
    try:
        process(args)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    main()
