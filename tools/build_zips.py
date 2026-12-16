#!/usr/bin/env python3
"""Pack each wa- command as a ZIP for upload to claude.ai (Customize > Skills > Upload a skill).
claude.ai rules: the ZIP holds the skill folder at its top level, the folder name equals `name`,
and the description is at most 200 characters. Run from the repo root: python3 tools/build_zips.py"""
import os, re, shutil, zipfile

NOTE = """
## ใช้บน claude.ai
- ถ้าเห็น `${CLAUDE_SKILL_DIR}` ที่ไม่ถูกแทนค่า ให้แทนด้วยโฟลเดอร์ที่ไฟล์ SKILL.md นี้อยู่
- โหมดที่ต้องใช้ skill ของ plugin อื่น (ชื่อแบบ `mattpocock-skills:...`, `hallmark:hallmark`, `unslop:unslop`, `egm:...`) หรือต้องใช้ git, GitHub หรือโค้ดในเครื่อง ถ้าทำไม่ได้ในที่นี้ ให้บอกผู้ใช้เป็นภาษาไทยว่าโหมดนี้ใช้ใน Claude Code แล้วเสนอโหมดอื่นที่ทำได้แทน
"""
out = "dist/claude-ai"
shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
for name in sorted(os.listdir("skills")):
    src = f"skills/{name}"
    text = open(f"{src}/SKILL.md").read()
    desc = re.search(r"^description: (.*)$", text, re.M).group(1)
    desc = re.sub(r" ?บอกสิ่งที่จะทำต่อท้ายคำสั่งได้เลย จะเลือกโหมดที่ตรงให้", "", desc)
    desc = re.sub(r" ?Use only when the user types this command\.?", "", desc).strip()
    assert len(desc) <= 200, (name, len(desc))
    text = re.sub(r"^description: .*$", "description: " + desc.replace("\\", "\\\\"), text, count=1, flags=re.M)
    text = text.replace("\n## เลือกโหมด", NOTE + "\n## เลือกโหมด", 1)
    with zipfile.ZipFile(f"{out}/{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(src):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for f in files:
                p = os.path.join(root, f); arc = os.path.relpath(p, "skills")
                if arc == f"{name}/SKILL.md": z.writestr(arc, text)
                else: z.write(p, arc)
    print(f"{name}.zip  description {len(desc)} chars")
