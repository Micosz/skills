#!/usr/bin/env python3
"""Pack each wa- command as a ZIP for upload to claude.ai (Customize > Skills > Upload a skill).
claude.ai rules: the ZIP holds the skill folder at its top level, the folder name equals `name`,
the description is at most 200 characters, and the ZIP holds exactly one SKILL.md,
so the bundled Matt steps (steps/<name>/SKILL.md) are packed as steps/<name>/STEP.md. Run from the repo root: python3 tools/build_zips.py"""
import os, re, shutil, zipfile

NOTE = """- On claude.ai: unreplaced `${CLAUDE_SKILL_DIR}` = this file's folder. Mode needs a missing plugin skill, git, GitHub or local code: say it works in Claude Code, offer a mode that works here.
"""
out = "dist/claude-ai"
shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
for name in sorted(os.listdir("skills")):
    src = f"skills/{name}"
    text = open(f"{src}/SKILL.md").read()
    desc = re.search(r"^description: (?:>-\n  )?(.*)$", text, re.M).group(1)
    desc = re.sub(r" ?Use only when the user types this command\.?", "", desc).strip()
    assert len(desc) <= 200, (name, len(desc))
    text = re.sub(r"^description: (?:>-\n  )?.*$", lambda _: "description: >-\n  " + desc.strip(chr(34)), text, count=1, flags=re.M)
    if name != "wa-optimize":  # its SKILL.md already says this
        assert "## In mode files\n" in text, name
        text = text.rstrip() + "\n" + NOTE
    with zipfile.ZipFile(f"{out}/{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(src):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for f in files:
                p = os.path.join(root, f); arc = os.path.relpath(p, "skills")
                if arc == f"{name}/SKILL.md":
                    z.writestr(arc, text); continue
                in_steps = "/steps/" in arc
                if in_steps and f == "SKILL.md":
                    arc = arc[: -len("SKILL.md")] + "STEP.md"
                if f.endswith(".md"):
                    body = open(p).read()
                    body = re.sub(r"(steps/[\w-]+)/SKILL\.md", r"\1/STEP.md", body)
                    z.writestr(arc, body)
                else:
                    z.write(p, arc)
    print(f"{name}.zip  description {len(desc)} chars")
