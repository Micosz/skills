#!/usr/bin/env python3
"""Pack Ponytail's main skills (MIT, DietrichGebert/ponytail) as ZIPs for claude.ai upload.
Reads the newest Ponytail installed in Claude Code. The main skill is renamed ponytail-mode,
because the name "ponytail" is taken by the locally installed plugin.
Run from the repo root: python3 tools/build_ponytail_zips.py"""
import glob, os, re, zipfile

root = sorted(glob.glob(os.path.expanduser("~/.claude/plugins/cache/ponytail/ponytail/*/")),
              key=lambda p: [int(x) for x in re.findall(r"\d+", p.rstrip("/").split("/")[-1])])[-1]
LICENSE = open(root + "LICENSE").read()
LANG = """
## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ คำตอบยังต้องสั้นและตรงตามกฎของ Ponytail
- ชื่อในโค้ด ชื่อไฟล์ คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้
"""
SKILLS = {
    "ponytail": ("ponytail-mode", "โหมด Ponytail: แก้งานด้วยโค้ดน้อยที่สุดที่ยังแก้ได้ครบ และตอบสั้นอ่านรอบเดียวเข้าใจ ใช้เมื่อผู้ใช้พูดว่า ponytail, ทำแบบง่ายสุด หรือบ่นว่าโค้ดเยอะเกิน ระดับ lite, full, ultra"),
    "ponytail-review": ("ponytail-review", "รีวิวโค้ดแบบ Ponytail: ถูกไหม ปลอดภัยไหม รับโหลดจริงได้ไหม มีเทสต์ไหม เร็วพอไหม และทุกบรรทัดจำเป็นไหม อธิบายเป็นภาษาง่าย ใช้เมื่อผู้ใช้ขอรีวิวโค้ด PR หรือ commit"),
}
out = "dist/claude-ai/ponytail"; os.makedirs(out, exist_ok=True)
for src, (name, desc) in SKILLS.items():
    assert len(desc) <= 200, (name, len(desc))
    t = open(f"{root}skills/{src}/SKILL.md").read()
    fm_end = t.index("\n---", 4)
    body = t[fm_end + 4:]
    head = f"---\nname: {name}\ndescription: {desc}\nlicense: MIT\n---\n<!-- From DietrichGebert/ponytail (MIT, see LICENSE-ponytail) -->\n{LANG}"
    with zipfile.ZipFile(f"{out}/{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{name}/SKILL.md", head + body)
        z.writestr(f"{name}/LICENSE-ponytail", LICENSE)
    print(f"{name}.zip from Ponytail {root.rstrip('/').split('/')[-1]}, description {len(desc)} chars")
