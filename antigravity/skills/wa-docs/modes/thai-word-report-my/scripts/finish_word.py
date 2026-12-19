#!/usr/bin/env python3
"""Insert and verify real U+200B Thai word boundaries in a saved DOCX."""
import argparse
from collections import defaultdict
from copy import deepcopy
from pathlib import Path
import re
import sys
import tempfile
from zipfile import ZipFile

from lxml import etree as E

from format_thai import (
    DOCUMENT, MARK, W, XML_SPACE, THAI, alignment, dictionary_breaks,
    marker_run, publish_copy, read_xml, style_chain, text_of, value,
)

SKIP_STYLE = re.compile(r"heading|title|cover|byline|details|author|toc|table\s*of\s*figures|bibliogr|reference|code|หัวเรื่อง|สารบัญ", re.I)
TRANSPARENT = {W + s for s in ("bookmarkStart", "bookmarkEnd", "proofErr", "commentRangeStart", "commentRangeEnd")}
SKIP_ANCESTORS = {W + s for s in ("txbxContent", "ins", "del", "moveFrom", "moveTo", "hyperlink", "fldSimple")}
REVISION = {W + s for s in ("ins", "del", "moveFrom", "moveTo", "pPrChange", "rPrChange")}


def body_groups(root, styles_root):
    styles = {s.get(W + "styleId"): s for s in styles_root.findall(W + "style") if s.get(W + "type") == "paragraph"}
    default = next((k for k, s in styles.items() if s.get(W + "default") in ("1", "true")), "Normal")
    groups = []
    depth = 0
    for p in root.find(W + "body").iter(W + "p"):
        ancestors = {e.tag for e in p.iterancestors()}
        if ancestors & SKIP_ANCESTORS:
            continue
        chain = list(style_chain(p, styles, default))
        names = " ".join(k + " " + (value(s, W + "name") or "") for k, s in chain)
        properties = [p.find(W + "pPr"), *(s.find(W + "pPr") for _, s in chain if s is not None)]
        align = next((v for v in map(alignment, properties) if v), None)
        centered_prose = W + "tc" in ancestors or "caption" in names.lower()
        eligible = (not SKIP_STYLE.search(names)
                    and not any(value(pr, W + "outlineLvl") not in {None, "9"} for pr in properties)
                    and (centered_prose or align not in {"center", "right", "end"})
                    and not any(e.tag in REVISION for e in p.iter()))
        group = []
        for child in p:
            if child.tag in TRANSPARENT:
                continue
            if child.tag != W + "r":
                if group:
                    groups.append(group)
                    group = []
                # Complex fields sometimes have their delimiters inside a link
                # or inline content control. Their visible field result is opaque.
                for fld in child.iter(W + "fldChar"):
                    kind = fld.get(W + "fldCharType")
                    depth = max(0, depth + (kind == "begin") - (kind == "end"))
                continue
            rp = child.find(W + "rPr")
            skip_run = rp is not None and (
                any(rp.find(W + k) is not None for k in ("vanish", "webHidden"))
                or re.search("code|hyperlink", value(rp, W + "rStyle") or "", re.I)
            )
            for node in child:
                if node.tag == W + "rPr":
                    continue
                if node.tag == W + "t" and eligible and not skip_run and depth == 0:
                    if node.text:
                        group.append(node)
                    continue
                if group:
                    groups.append(group)
                    group = []
                if node.tag == W + "fldChar":
                    kind = node.get(W + "fldCharType")
                    depth = max(0, depth + (kind == "begin") - (kind == "end"))
        if group:
            groups.append(group)
    return [g for g in groups if any(THAI.search(n.text) or MARK in n.text for n in g)]


def is_standalone(node):
    run = node.getparent()
    fonts = run.find(W + "rPr/" + W + "rFonts")
    proof = run.find(W + "rPr/" + W + "noProof")
    return (node.text == MARK
            and len(run) == 2 and run[0].tag == W + "rPr"
            and fonts is not None
            and all(fonts.get(W + k) == "Arial" for k in ("ascii", "hAnsi", "cs"))
            and proof is not None and proof.get(W + "val", "1") not in {"0", "false", "off"}
            and value_lang(run) == "th-TH")


def value_lang(run):
    lang = run.find(W + "rPr/" + W + "lang")
    return lang.get(W + "bidi") if lang is not None else None


def rewrite_run(run, replacements):
    props = run.find(W + "rPr")
    pending = []

    def flush():
        if pending:
            part = E.Element(W + "r", attrib=dict(run.attrib))
            if props is not None:
                part.append(deepcopy(props))
            part.extend(pending)
            pending.clear()
            run.addprevious(part)

    for child in run:
        if child.tag == W + "rPr":
            continue
        if child not in replacements:
            pending.append(deepcopy(child))
            continue
        for piece in replacements[child]:
            if piece == MARK:
                flush()
                run.addprevious(marker_run(run))
            elif piece:
                text = deepcopy(child)
                text.text = piece
                if piece[0].isspace() or piece[-1].isspace():
                    text.set(XML_SPACE, "preserve")
                pending.append(text)
    flush()
    run.getparent().remove(run)


def plan(root, styles, node_path, apply):
    groups = body_groups(root, styles)
    strings = ["".join(n.text for n in group) for group in groups]
    positions = dictionary_breaks(strings, node_path)
    stats = dict(stored=0, standalone=0, missing=0, malformed=0, duplicates=0)
    replacements = defaultdict(dict)
    for group, original, cuts in zip(groups, strings, positions):
        cuts = set(cuts)
        stats["missing"] += len(cuts)
        start = 0
        for node in group:
            s = node.text
            count = s.count(MARK)
            stats["stored"] += count
            standalone = count and is_standalone(node)
            stats["standalone"] += count if standalone else 0
            stats["malformed"] += 0 if standalone else count
            pieces = []
            last = 0
            touched = bool(count and not standalone)
            for i, ch in enumerate(s):
                offset = start + i
                if offset not in cuts and ch != MARK:
                    continue
                if i > last:
                    pieces.append(s[last:i])
                duplicate = ch == MARK and offset > 0 and original[offset - 1] == MARK
                if duplicate:
                    stats["duplicates"] += 1
                else:
                    pieces.append(MARK)
                touched |= duplicate or offset in cuts
                last = i + int(ch == MARK)
            if touched and apply:
                pieces.append(s[last:])
                replacements[node.getparent()][node] = pieces
            start += len(s)
    if apply:
        for run, changes in replacements.items():
            rewrite_run(run, changes)
    return stats


def read_parts(source):
    with ZipFile(source) as package:
        root = read_xml(package, DOCUMENT)
        if root.find(W + "body") is None:
            raise ValueError("Unsupported WordprocessingML document.")
        styles = read_xml(package, "word/styles.xml") if "word/styles.xml" in package.namelist() else E.Element("styles")
    return root, styles


def verify(source, node_path=None):
    root, styles = read_parts(source)
    return plan(root, styles, node_path, False)


def pending(stats):
    return stats["missing"] + stats["malformed"] + stats["duplicates"]


def finish(source, destination, node_path=None):
    if destination.suffix.lower() != ".docx" or destination.exists():
        raise ValueError("Choose a new .docx output name.")
    root, styles = read_parts(source)
    before = [text_of(p).replace(MARK, "") for p in root.iter(W + "p")]
    initial = plan(root, styles, node_path, True)
    if before != [text_of(p).replace(MARK, "") for p in root.iter(W + "p")]:
        raise ValueError("The visible paragraph text changed.")
    if not pending(initial):
        # The input archive itself has passed the check.
        publish_copy(source, destination)
        return initial
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        staged = Path(tmp) / "checked.docx"
        xml = E.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
        with ZipFile(source) as original, ZipFile(staged, "w") as out:
            out.comment = original.comment
            for entry in original.infolist():
                out.writestr(entry, xml if entry.filename == DOCUMENT else original.read(entry))
        final = verify(staged, node_path)
        if pending(final) or final["stored"] != initial["stored"] + initial["missing"] - initial["duplicates"]:
            raise ValueError(f"The saved Word file failed the U+200B check: {final}.")
        publish_copy(staged, destination)
    return final


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("output", type=Path, nargs="?")
    cli.add_argument("--check", action="store_true", help="audit saved XML without editing; exit 1 for incomplete marking")
    cli.add_argument("--node")
    args = cli.parse_args()
    if bool(args.output) == args.check:
        cli.error("Specify an output copy, or use --check with the input only.")
    try:
        stats = verify(args.source, args.node) if args.check else finish(args.source, args.output, args.node)
    except (ValueError, OSError) as e:
        cli.exit(1, str(e) + "\n")
    print("U+200B " + " ".join(f"{k}={v}" for k, v in stats.items()))
    if args.check and pending(stats):
        sys.exit(1)


if __name__ == "__main__":
    main()
