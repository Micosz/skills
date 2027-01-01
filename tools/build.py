#!/usr/bin/env python3
"""Rebuild router SKILL.md files, the wa-help catalog, plugin.json and the README command list.
Run from the repo root after adding, removing or editing a mode: python3 tools/build.py"""
import glob, json, os, re

OWN = {"my": "ของเรา", "matt": "Matt Pocock", "unslop": "Unslop", "hallmark": "Hallmark",
       "hairline": "Hairline", "egm": "Google EGM", "claude": "Anthropic"}
RT = {
    "wa-help": ("ช่วยเหลือ", "ไม่รู้จะใช้คำสั่งไหน เล่างานที่จะทำ แล้วจะแนะนำคำสั่งและโหมดที่ตรงให้"),
    "wa-interview": ("คุยอย่างเดียว", "ให้ Claude ซักถามเราจนเรื่องชัด ไม่เขียน spec ไม่สร้าง issue ไม่แก้โค้ด"),
    "wa-plan": ("วางแผนครบสาย", "ซักถาม แล้วเขียน spec แตกเป็น issue, ค้นคว้าก่อนวางแผน, ทำต้นแบบลองไอเดีย, คัดแยก issue"),
    "wa-arch": ("ออกแบบโครงสร้างระบบ", "เขียนเอกสารออกแบบระบบแล้วให้ AI ตัวใหม่รีวิว (EGM) ปรับโครงสร้างโค้ด และวาดแผนภาพระบบทั่วไปหรือ AWS ด้วย draw.io"),
    "wa-ui": ("หน้าตาเว็บและภาพประกอบ", "ทำเว็บอลังการ 3D และ scroll animation (ค่าเริ่มต้น) หรือแบบเรียบ แก้ รื้อ ให้คะแนนหน้าเว็บ (Hallmark, Unslop) และวาดภาพลายเส้นที่ขยับตามเมาส์ (Hairline)"),
    "wa-code": ("เขียนโค้ดและแก้บั๊ก", "เขียนโค้ดตาม issue หรือ spec จนเป็น PR แก้บั๊ก และรีวิวแผนหรือโค้ดตั้งแต่ต้นจนจบ"),
    "wa-optimize": ("ปรับโปรเจกต์", "ทำให้เร็วและเบาลง ลบโค้ดที่ไม่ใช้ ตรวจความปลอดภัยเฉพาะโฟลเดอร์ที่เสี่ยง และจัดโฟลเดอร์ วิเคราะห์ก่อนแล้วถามครั้งเดียว"),
    "wa-docs": ("เอกสาร", "รายงาน Word ภาษาไทย, README ทุกโฟลเดอร์, ตรวจเอกสารกับโค้ดว่าตรงกัน, สรุปส่งต่องาน"),
    "wa-learn": ("เรียนรู้", "ให้ Claude สอนเรื่องที่อยากรู้ หรือสร้างแบบฝึกหัด"),
    "wa-setup": ("ตั้งค่าโปรเจกต์", "ตั้ง hook กันคำสั่ง git อันตราย, ตรวจโค้ดก่อน commit, แนะนำ automation"),
}
EXTRA = {"wa-ui": "\n## ค่าเริ่มต้น\n- สร้างหน้าเว็บใหม่หรือเพิ่มลูกเล่นให้หน้าเดิม โดยผู้ใช้ไม่ได้บอกแนว ให้ใช้ `new-page-wow-my` เลย ไม่ต้องถาม\n- ใช้โหมด Hallmark เมื่อผู้ใช้ขอแบบเรียบ หรือขอรื้อหรือให้คะแนนหน้า และใช้โหมด Unslop เมื่อขอแก้หน้าที่ดูเหมือน AI ทำ\n- dashboard, ฟอร์ม หรือหน้าที่ใช้ทำงานทุกวัน ให้เสนอแบบเรียบก่อน เพราะ 3D จะเกะกะ\n- หนึ่งหน้าใช้แนวเดียว ห้ามใช้ `new-page-wow-my` ร่วมกับ Hallmark หรือ Unslop\n",
         "wa-code": "\n## รีวิวและส่งงาน\n- ถ้าขอรีวิวอย่างเดียวให้ใช้ `review-end-to-end-my` อ่านอย่างเดียว กฎสร้าง branch และ PR ใช้เฉพาะงานที่ลงมือแก้\n- ทุกโหมดที่ส่ง PR ให้ใช้ [ขั้นตอนรีวิว](modes/review-end-to-end-my/MODE.md) ในจุด code-review เดิม หรือก่อนส่ง PR หากไม่มีจุดนั้น ตรวจครั้งเดียวต่อ diff และทวนเฉพาะส่วนที่แก้เพิ่ม\n- 1 issue ต่อ 1 branch และ 1 PR ใส่ `Closes #เลข issue` ในคำอธิบาย PR ถ้าได้มาหลาย issue ให้ทำทีละ PR ยกเว้นโหมด `spec-to-pr-parallel-matt` ที่รวมทั้ง spec เป็น PR เดียวและใส่ Closes ให้ครบทุก issue\n- แตก branch ก่อนแก้โค้ด ถ้าขั้นไหนบอกให้ commit ลง branch ปัจจุบัน หมายถึง branch นี้ ห้าม commit ลง branch หลัก\n- commit ย่อยๆ ทีละขั้นที่ใช้ได้ ห้าม force push\n- เปิด PR แล้วหยุดรอให้ผู้ใช้ตรวจ ห้าม approve หรือ merge เอง เมื่อผู้ใช้สั่ง merge ให้ใช้ `gh pr merge --squash --delete-branch`\n",
         "wa-interview": "\n## กฎของคำสั่งนี้\n- แค่คุย ห้ามแก้โค้ด ห้ามเขียน spec ห้ามสร้าง issue (ยกเว้นโหมด `with-glossary-matt` ที่จดศัพท์ลง GLOSSARY.md และ ADR ได้ และโหมดแบบสอบถามที่สร้างไฟล์แบบสอบถามได้)\n- คุยจบแล้ว ให้สรุปสิ่งที่ตกลงกันได้ แล้วบอกว่าถ้าจะทำต่อ ใช้ `/wa-plan` ได้\n- ถ้าผู้ใช้ไม่ได้ระบุโหมด ใช้ `until-plan-clear-matt` เป็นค่าเริ่มต้น\n"}
LANG = """## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้
"""
ORDER = list(RT)
assert sorted(ORDER) == sorted(os.listdir("skills")), "router list and skills/ differ"

def modes(r):
    out = []
    for f in sorted(glob.glob(f"skills/{r}/modes/*/MODE.md")):
        m = f.split("/")[3]
        d = re.search(r"^description: (.*)$", open(f).read(), re.M).group(1)
        d = re.sub(r" Use (only )?when the user types this command.*$", "", d)
        out.append((m, OWN[m.rsplit("-", 1)[1]], d))
    return out

for r in ORDER:
    t, w = RT[r]; ms = modes(r)
    if not ms:
        continue  # wa-optimize has no modes: its SKILL.md is written by hand
    rows = "\n".join(f"| `{m}` | {o} | {d} |" for m, o, d in ms)
    open(f"skills/{r}/SKILL.md", "w").write(f"""---
name: {r}
description: >-
  {t}: {w} บอกสิ่งที่จะทำต่อท้ายคำสั่งได้เลย จะเลือกโหมดที่ตรงให้ Use only when the user types this command.
---

{LANG}{EXTRA.get(r, '')}
## เลือกโหมด
1. อ่านสิ่งที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) แล้วเลือกโหมดที่ตรงที่สุดจากตารางข้างล่าง
2. ถ้าชัดว่าโหมดไหน (หรือมีโหมดเดียว) ให้บอกผู้ใช้หนึ่งบรรทัดว่าใช้โหมดอะไรเพราะอะไร แล้วทำต่อเลย
3. ถ้าไม่ชัด หรือผู้ใช้ไม่ได้พิมพ์อะไร ให้แสดงตัวเลือก 2–4 โหมดที่น่าจะใช่ (อธิบายภาษาไทยสั้นๆ) แล้วถามว่าจะเอาอันไหน
4. ผู้ใช้พิมพ์ชื่อโหมดมาตรงๆ ได้ เช่น `/{r} {ms[0][0]} ...`
5. พอเลือกแล้ว ให้อ่าน `${{CLAUDE_SKILL_DIR}}/modes/<โหมด>/MODE.md` แล้วทำตามทั้งหมด โดยส่งสิ่งที่ผู้ใช้พิมพ์ต่อให้

| โหมด | ของ | ทำอะไร |
|---|---|---|
{rows}
""")

extra = open("tools/catalog_extra.md").read().rstrip()
top = "| คำสั่ง | ใช้ตอน |\n|---|---|\n" + "\n".join(f"| `/{r}` | **{RT[r][0]}:** {RT[r][1]} |" for r in ORDER)
sec = "\n".join(f"\n### /{r} = {RT[r][0]}\n\n| โหมด | ของ | ทำอะไร |\n|---|---|---|\n" + "\n".join(f"| `{m}` | {o} | {d} |" for m, o, d in modes(r)) for r in ORDER if modes(r))
body = (f"มีคำสั่ง {len(ORDER)} ตัว พิมพ์คำสั่งตามด้วยสิ่งที่อยากทำ แล้วมันจะเลือกโหมดให้เอง เช่น `/wa-ui แก้หน้า landing ให้ดูไม่เหมือน AI ทำ`\n\n"
        "- **แค่อยากคุยให้เรื่องชัด:** `/wa-interview`\n- **อยากให้วางแผนครบจนได้ spec และ issue:** `/wa-plan`\n"
        "- **Ponytail แยกไว้ต่างหาก ไม่อยู่ใน wa-:** มันเปิดตัวเองทุก session ใช้คำสั่งของมันตรงๆ เช่น `/ponytail:ponytail-review`\n\n"
        f"{top}\n\n{extra}\n\n## โหมดทั้งหมด\n{sec}\n")
cat = glob.glob("skills/wa-help/modes/*/CATALOG.md")[0]
open(cat, "w").write("# รายการคำสั่ง wa-\n\n" + body)
readme = open("README.md").read()
marker = "<!-- commands -->"
head = readme.split(marker)[0] if marker in readme else readme[:readme.index("มีคำสั่ง")]
open("README.md", "w").write(head.rstrip() + "\n\n" + marker + "\n\n" + body)
p = ".claude-plugin/plugin.json"; d = json.load(open(p))
d["skills"] = [f"./skills/{x}" for x in sorted(ORDER)]
json.dump(d, open(p, "w"), indent=2, ensure_ascii=False); open(p, "a").write("\n")
print("built", len(ORDER), "commands,", sum(len(modes(r)) for r in ORDER), "modes")
