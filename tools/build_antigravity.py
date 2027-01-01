#!/usr/bin/env python3
"""Rebuild the Gemini Antigravity plugin bundle in antigravity/ from skills/.
Run from the repo root after editing skills/ (right after tools/build.py):
  python3 tools/build_antigravity.py"""
import glob, json, os, re, shutil, stat

DEST = "antigravity"
PLUGIN_REF = "~/.gemini/config/plugins/wa"
assert os.path.isdir("skills") and os.path.isdir(f"{DEST}/vendors"), "Run from repo root with antigravity/vendors present"

if os.path.exists(f"{DEST}/skills"):
    shutil.rmtree(f"{DEST}/skills")
shutil.copytree("skills", f"{DEST}/skills")

mp_wanted = {
    "diagnosing-bugs", "pr", "wizard", "research", "prototype", "domain-modeling",
    "tdd", "code-review", "codebase-design", "setup-matt-pocock-skills",
    "grilling", "writing-for-agents",
}

def rewrite_mp_skill_calls(text):
    text = re.sub(
        r'Call the Skill tool twice, for "grilling" and "domain-modeling"\.',
        f'Read and follow both `{PLUGIN_REF}/vendors/mattpocock/grilling/SKILL.md` and `{PLUGIN_REF}/vendors/mattpocock/domain-modeling/SKILL.md`.',
        text,
    )
    text = re.sub(
        r'call the Skill tool twice, for "grilling" and "domain-modeling"',
        f'read and follow both `{PLUGIN_REF}/vendors/mattpocock/grilling/SKILL.md` and `{PLUGIN_REF}/vendors/mattpocock/domain-modeling/SKILL.md`',
        text,
    )
    def repl_single(m):
        sk = m.group(1)
        if sk in mp_wanted:
            return f'read and follow `{PLUGIN_REF}/vendors/mattpocock/{sk}/SKILL.md`'
        return m.group(0)
    text = re.sub(r'[Cc]all(?:s)? the Skill tool with [`"\']([a-z0-9-]+)[`"\']', repl_single, text)
    text = text.replace(
        "tell the user to run `/setup-matt-pocock-skills`",
        f"read `{PLUGIN_REF}/vendors/mattpocock/setup-matt-pocock-skills/SKILL.md` (or default to the local-markdown tracker)",
    )
    return text.replace("${CLAUDE_SKILL_DIR}", ".")

for root, _, files in os.walk(DEST):
    if root.startswith(f"{DEST}/vendors/mattpocock"):
        for name in files:
            if name.endswith(".md"):
                path = os.path.join(root, name)
                with open(path) as source:
                    content = source.read()
                if not content.strip():
                    raise ValueError(f"Empty vendor file: {path}")
                rewritten = rewrite_mp_skill_calls(content)
                if rewritten != content:
                    with open(path, "w") as target:
                        target.write(rewritten)
    if "/steps/" in root:
        for f in files:
            if f.endswith(".md"):
                fp = os.path.join(root, f)
                with open(fp) as source:
                    content = source.read()
                if not content.strip():
                    raise ValueError(f"Empty source: {fp}")
                with open(fp, "w") as target:
                    target.write(rewrite_mp_skill_calls(content))

def write_mode(skill, mode, desc, body):
    fp = f"{DEST}/skills/{skill}/modes/{mode}/MODE.md"
    open(fp, "w").write(f"""---
name: {mode}
description: {desc}
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

{body.strip()}
""")

egm_modes = [
    ("wa-arch", "auto-review-loop-egm", "EGM แบบอัตโนมัติ: รีวิวแล้วแก้วนซ้ำไปเรื่อยๆ จนเอกสารออกแบบผ่าน (ใช้ token เยอะ)", "egm-review-loop"),
    ("wa-arch", "design-doc-egm", "ออกแบบระบบแบบ EGM ของ Google ครบทั้งสาย: ระดมไอเดีย → เขียนเอกสารออกแบบ (design doc) → ให้ AI ตัวใหม่ที่ไม่รู้บริบทรีวิว → แก้ตาม ถ้าเคยเริ่มไว้แล้วจะทำต่อจากขั้นที่ค้าง (EGM = Elephant-Goldfish Model ช้าง = ตัวที่รู้เรื่องเยอะ ปลาทอง = ตัวที่ไม่รู้อะไรเลย)", "egm"),
    ("wa-arch", "quick-check-egm", "EGM แบบย่อ 5 ขั้น สำหรับงานเล็ก เช่นแก้ spec นิดหน่อย refactor (จัดโค้ดใหม่โดยไม่เปลี่ยนการทำงาน) หรือแก้บั๊ก", "egm-lite"),
    ("wa-docs", "check-docs-match-code-egm", "ตรวจว่าเอกสารออกแบบกับโค้ดจริงยังตรงกันไหม (drift = เอกสารกับโค้ดค่อยๆ เพี้ยนออกจากกัน) ได้รายงานจุดที่ไม่ตรง", "egm-drift-report"),
    ("wa-docs", "write-folder-readmes-egm", "เขียนไฟล์ README.md (ไฟล์อธิบายว่าโฟลเดอร์นี้มีอะไร) ให้ทุกโฟลเดอร์ในส่วนของโปรเจกต์ที่เลือก", "egm-bootstrap"),
]
for sk, md, desc, egm_sk in egm_modes:
    write_mode(sk, md, desc, f"""## ทำอะไร
1. อ่าน `{PLUGIN_REF}/vendors/egm/docs/antigravity.md` เพื่อดูวิธีเรียก Goldfish subagent (`invoke_subagent` ด้วย `TypeName: "research"`) และ path ของไฟล์ใน Antigravity
2. อ่าน `{PLUGIN_REF}/vendors/egm/skills/{egm_sk}/SKILL.md` แล้วทำตามขั้นตอนทั้งหมด (ไฟล์ `agents/`, `resources/` และ `skills/` อื่นๆ ของ EGM อยู่ใต้ `{PLUGIN_REF}/vendors/egm/`)
3. นำข้อความหรืองานที่ผู้ใช้ระบุมาใช้เป็นโจทย์ตั้งต้น""")

write_mode("wa-ui", "new-page-hallmark",
    "สร้างหน้าเว็บใหม่ให้ดูเหมือนนักออกแบบทำ ไม่ใช่หน้าตาจืดๆ แบบที่ AI ชอบทำ (ใช้กับหน้าใหม่เท่านั้น)",
    f"""## ทำอะไร
1. ใช้กับงานสร้างหน้าใหม่เท่านั้น ถ้าเป็นหน้าที่มีอยู่แล้ว ให้แนะนำโหมด `rebuild-page-hallmark` (`{PLUGIN_REF}/skills/wa-ui/modes/rebuild-page-hallmark/MODE.md`) หรือโหมด `fix-ai-look-unslop` (`{PLUGIN_REF}/skills/wa-ui/modes/fix-ai-look-unslop/MODE.md`) แทน
2. อ่าน `{PLUGIN_REF}/vendors/hallmark/SKILL.md` แล้วทำตามขั้นตอนทั้งหมดโดยใช้สิ่งที่ผู้ใช้อยากสร้างเป็นโจทย์ (ไฟล์ `references/` และ `scripts/` ของ Hallmark อยู่ใต้ `{PLUGIN_REF}/vendors/hallmark/`)""")

write_mode("wa-ui", "rebuild-page-hallmark",
    "รื้อโครงหน้าเว็บเดิมแล้วออกแบบใหม่ทั้งหน้า แต่เก็บเนื้อหาและแบรนด์ไว้เหมือนเดิม",
    f"""## ทำอะไร
1. ตรวจว่าผู้ใช้ระบุ path ของหน้าเว็บที่จะรื้อออกแบบใหม่หรือยัง ถ้ายังไม่ได้ระบุให้ถามก่อน
2. อ่าน `{PLUGIN_REF}/vendors/hallmark/SKILL.md` และ `{PLUGIN_REF}/vendors/hallmark/references/redesign.md` แล้วรันโหมด `redesign <path>` ตามขั้นตอนของ Hallmark ทั้งหมด""")

write_mode("wa-ui", "score-page-hallmark",
    "ให้คะแนนหน้าเว็บเดิมว่าดูเหมือน AI ทำตรงไหนบ้าง ได้รายงานอย่างเดียว ไม่แก้ไฟล์",
    f"""## ทำอะไร
1. ตรวจว่าผู้ใช้ระบุ path ของหน้าเว็บที่จะตรวจหรือยัง ถ้ายังไม่ได้ระบุให้ถามก่อน
2. อ่าน `{PLUGIN_REF}/vendors/hallmark/SKILL.md` และ `{PLUGIN_REF}/vendors/hallmark/references/redesign.md` แล้วรันโหมด `audit <path>` (รวมถึงรัน `node ~/.gemini/config/plugins/wa/vendors/hallmark/scripts/sloplint.mjs` ถ้ามี Node) โดยไม่แก้ไขไฟล์ของผู้ใช้
3. สรุปผลการตรวจเป็นภาษาไทย เรียงลำดับจากเรื่องที่ควรแก้ก่อน""")

write_mode("wa-ui", "new-page-full-flow-my",
    "สายออกแบบหน้าเว็บใหม่ครบในคำสั่งเดียว: Hallmark สร้างหน้า → ถามว่าเอาภาพ Hairline ไหม → Hallmark ตรวจซ้ำ",
    f"""## ทำอะไร ตามลำดับ
1. **สร้างหน้า:** อ่านและทำตาม `{PLUGIN_REF}/vendors/hallmark/SKILL.md` เพื่อออกแบบและสร้างหน้าใหม่ตามสิ่งที่ผู้ใช้อยากได้
2. **ภาพประกอบ (ถามก่อน):** ถามผู้ใช้ว่าอยากได้ภาพลายเส้นขยับตามเมาส์ (Hairline) ไว้ตรงไหน (เช่น hero) ถ้าเอา ให้อ่านและทำตาม `{PLUGIN_REF}/skills/wa-ui/modes/line-art-from-idea-hairline/MODE.md` โดยใช้สีและฟอนต์เดียวกับที่ Hallmark เลือกไว้ แล้วนำภาพไปวางในหน้า
3. **ตรวจซ้ำ:** ทำตามโหมด `audit <path ของหน้า>` ของ `{PLUGIN_REF}/vendors/hallmark/SKILL.md` (และ `references/redesign.md`) แล้วแก้เฉพาะจุดที่ไม่ผ่าน

กฎ:
- จบแต่ละขั้นให้สรุปสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป ขั้นที่บอกว่าถามก่อน ถ้าผู้ใช้ไม่เอาให้ข้าม
- ใช้ทิศทางดีไซน์เดียวตลอดทั้งงาน ห้ามให้ skill ดีไซน์สองตัวตัดสินใจทับกันในหน้าเดียว""")

write_mode("wa-ui", "fix-ai-look-unslop",
    "แก้หน้าเว็บเดิมที่ดูเหมือน AI ทำ (เช่นไล่สีม่วง เงาเรือง emoji เต็มไปหมด) ให้มีเอกลักษณ์ โดยไม่ต้องรื้อทั้งหน้า",
    f"""## ทำอะไร
อ่าน `{PLUGIN_REF}/vendors/unslop/SKILL.md` (ไฟล์อ้างอิงเพิ่มเติมอยู่ที่ `{PLUGIN_REF}/vendors/unslop/references/`) แล้วทำตามขั้นตอนทั้งหมดกับหน้าเว็บที่ผู้ใช้ระบุ (ถ้ายังไม่ระบุหน้า ให้ถามก่อน)""")

write_mode("wa-ui", "fix-page-full-flow-my",
    "สายแก้หน้าเว็บเดิมครบในคำสั่งเดียว: Unslop แก้หน้าที่ดูเหมือน AI ทำ → ถามว่าเอาภาพ Hairline ไหม",
    f"""## ทำอะไร ตามลำดับ
1. **แก้หน้าเดิม:** อ่านและทำตาม `{PLUGIN_REF}/vendors/unslop/SKILL.md` กับหน้าเว็บที่ผู้ใช้ระบุ (ถ้าไม่ได้ระบุ ให้ถามก่อน)
2. **ภาพประกอบ (ถามก่อน):** ถามว่าอยากได้ภาพลายเส้น Hairline ไหม ถ้าเอา ให้อ่านและทำตาม `{PLUGIN_REF}/skills/wa-ui/modes/line-art-from-idea-hairline/MODE.md` ให้เข้ากับทิศทางที่ Unslop เลือก แล้ววางลงในหน้า

ห้ามใช้ Hallmark กับหน้านี้ในรอบเดียวกัน เพราะจะเลือกทิศทางดีไซน์ทับกับ Unslop ถ้าผู้ใช้อยากรื้อทั้งหน้า ให้แนะนำโหมด `rebuild-page-hallmark` (`{PLUGIN_REF}/skills/wa-ui/modes/rebuild-page-hallmark/MODE.md`) แทน

กฎ:
- จบแต่ละขั้นให้สรุปสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป ขั้นที่บอกว่าถามก่อน ถ้าผู้ใช้ไม่เอาให้ข้าม
- ใช้ทิศทางดีไซน์เดียวตลอดทั้งงาน""")

write_mode("wa-code", "find-fix-bug-to-pr-matt",
    "หาสาเหตุบั๊กทีละขั้น แก้ แล้วเขียนเทสต์กันบั๊กกลับมา (regression test) แล้วเขียน PR",
    f"""ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **diagnosing-bugs:** อ่านและทำตาม `{PLUGIN_REF}/vendors/mattpocock/diagnosing-bugs/SKILL.md`
2. **pr:** อ่านและทำตาม `{PLUGIN_REF}/vendors/mattpocock/pr/SKILL.md`

กฎ:
- ถ้าไฟล์ skill เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ใช้ข้อความที่ผู้ใช้พิมพ์มาเป็นโจทย์ของขั้นแรก""")

write_mode("wa-code", "issues-to-pr-matt",
    "เขียนโค้ดตาม issue หรือ spec แบบเขียนเทสต์ก่อน (TDD) แล้วรีวิวโค้ด แล้วเขียนคำอธิบาย PR (pull request = คำขอรวมโค้ดเข้า branch หลัก)",
    f"""<!-- Bundles implement, pr from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **implement:** อ่านและทำตาม `{PLUGIN_REF}/skills/wa-code/modes/issues-to-pr-matt/steps/implement/SKILL.md`
2. **pr:** อ่านและทำตาม `{PLUGIN_REF}/vendors/mattpocock/pr/SKILL.md`

กฎ:
- ถ้าไฟล์ใน steps/ หรือ vendors/ เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ใช้ข้อความที่ผู้ใช้พิมพ์มาเป็นโจทย์ของขั้นแรก""")

write_mode("wa-code", "issues-to-pr-secure-check-matt",
    "เขียนโค้ดตาม issue → ตรวจช่องโหว่ความปลอดภัย (security review) → เขียน PR",
    f"""<!-- Bundles implement, pr from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **implement:** อ่านและทำตาม `{PLUGIN_REF}/skills/wa-code/modes/issues-to-pr-secure-check-matt/steps/implement/SKILL.md`
2. **security-review:** อ่านและทำตาม `{PLUGIN_REF}/vendors/security-review/SKILL.md`
3. **pr:** อ่านและทำตาม `{PLUGIN_REF}/vendors/mattpocock/pr/SKILL.md`

กฎ:
- ถ้าไฟล์ใน steps/ หรือ vendors/ เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ใช้ข้อความที่ผู้ใช้พิมพ์มาเป็นโจทย์ของขั้นแรก""")

write_mode("wa-code", "issues-to-pr-with-setup-guide-matt",
    "เขียนโค้ดตาม issue → ทำสคริปต์ถามตอบ (wizard) พาเราทำขั้นตอนที่คนต้องทำเอง เช่นใส่ API key → เขียน PR",
    f"""<!-- Bundles implement, wizard, pr from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **implement:** อ่านและทำตาม `{PLUGIN_REF}/skills/wa-code/modes/issues-to-pr-with-setup-guide-matt/steps/implement/SKILL.md`
2. **wizard:** อ่านและทำตาม `{PLUGIN_REF}/vendors/mattpocock/wizard/SKILL.md` (ไฟล์ `template.sh` อยู่ในโฟลเดอร์เดียวกัน)
3. **pr:** อ่านและทำตาม `{PLUGIN_REF}/vendors/mattpocock/pr/SKILL.md`

กฎ:
- ถ้าไฟล์ใน steps/ หรือ vendors/ เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ใช้ข้อความที่ผู้ใช้พิมพ์มาเป็นโจทย์ของขั้นแรก""")

write_mode("wa-code", "spec-to-pr-parallel-matt",
    "ทำทั้ง spec ทีเดียว โดยแบ่งงานให้ AI ผู้ช่วยหลายตัว (subagent) ทำพร้อมกันบน branch เดียว แล้วเขียน PR",
    f"""<!-- Bundles implement-spec, pr from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **implement-spec:** อ่านและทำตาม `{PLUGIN_REF}/skills/wa-code/modes/spec-to-pr-parallel-matt/steps/implement-spec/SKILL.md` (บน Antigravity ให้แตก subagent ด้วยเครื่องมือ `invoke_subagent` โดยใช้ `TypeName: "self"`)
2. **pr:** อ่านและทำตาม `{PLUGIN_REF}/vendors/mattpocock/pr/SKILL.md`

กฎ:
- ถ้าไฟล์ใน steps/ หรือ vendors/ เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ใช้ข้อความที่ผู้ใช้พิมพ์มาเป็นโจทย์ของขั้นแรก""")

write_mode("wa-plan", "topic-then-spec-matt",
    "ค้นข้อมูลจากแหล่งที่เชื่อถือได้พร้อมอ้างอิง → ซักถามเรื่องแผน → เขียน spec (เอกสารบอกว่าต้องสร้างอะไร)",
    f"""<!-- Bundles research, grill-me, to-spec from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **research:** อ่านและทำตาม `{PLUGIN_REF}/vendors/mattpocock/research/SKILL.md` (บน Antigravity สามารถใช้ `invoke_subagent` หรือ `search_web` ค้นจากแหล่งข้อมูลปฐมภูมิพร้อมอ้างอิง)
2. **grill-me:** อ่านและทำตาม `{PLUGIN_REF}/skills/wa-plan/modes/topic-then-spec-matt/steps/grill-me/SKILL.md`
3. **to-spec:** อ่านและทำตาม `{PLUGIN_REF}/skills/wa-plan/modes/topic-then-spec-matt/steps/to-spec/SKILL.md`

กฎ:
- ถ้าไฟล์ใน steps/ หรือ vendors/ เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ใช้ข้อความที่ผู้ใช้พิมพ์มาเป็นโจทย์ของขั้นแรก""")

write_mode("wa-plan", "try-idea-prototype-matt",
    "ซักถามเรื่องที่ยังตัดสินใจเรื่องดีไซน์ไม่ได้ แล้วทำต้นแบบทิ้งได้ (prototype) มาลองดูก่อน",
    f"""<!-- Bundles grill-me, prototype from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **grill-me:** อ่านและทำตาม `{PLUGIN_REF}/skills/wa-plan/modes/try-idea-prototype-matt/steps/grill-me/SKILL.md`
2. **prototype:** อ่านและทำตาม `{PLUGIN_REF}/vendors/mattpocock/prototype/SKILL.md` (ไฟล์ `LOGIC.md` และ `UI.md` อยู่ในโฟลเดอร์เดียวกัน)

กฎ:
- ถ้าไฟล์ใน steps/ หรือ vendors/ เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ใช้ข้อความที่ผู้ใช้พิมพ์มาเป็นโจทย์ของขั้นแรก""")

write_mode("wa-setup", "suggest-automations-claude",
    "อ่านโปรเจกต์แล้วแนะนำว่าควรเพิ่ม Rule, Hook (คำสั่งที่รันเองอัตโนมัติ), Subagent, Skill, Plugin หรือ MCP Server อะไรใน Antigravity (อ่านอย่างเดียว)",
    f"""## ทำอะไร
อ่าน `{PLUGIN_REF}/vendors/automation-recommender/SKILL.md` แล้ววิเคราะห์โปรเจกต์ปัจจุบันเพื่อแนะนำการตั้งค่าสำหรับ **Gemini Antigravity** (อ่านอย่างเดียว ห้ามแก้ไฟล์เอง)""")

agy_hook_script = """#!/usr/bin/env python3
import json
import re
import sys

try:
    payload = json.load(sys.stdin)
except Exception:
    print(json.dumps({"decision": "allow"}))
    sys.exit(0)

args = (payload.get("toolCall") or {}).get("args") or {}
cmd = args.get("CommandLine") or (payload.get("tool_input") or {}).get("command") or ""

patterns = [
    (r"\\bgit\\s+push\\b", "git push"),
    (r"\\bgit\\s+reset\\s+--hard\\b", "git reset --hard"),
    (r"\\bgit\\s+clean\\s+-[a-zA-Z]*f", "git clean -f"),
    (r"\\bgit\\s+branch\\s+-D\\b", "git branch -D"),
    (r"\\bgit\\s+checkout\\s+\\.(?:\\s|$)", "git checkout ."),
    (r"\\bgit\\s+restore\\s+\\.(?:\\s|$)", "git restore ."),
]

for regex, label in patterns:
    if re.search(regex, cmd):
        print(json.dumps({
            "decision": "deny",
            "reason": f"BLOCKED by git guardrails hook: '{cmd}' matches restricted command '{label}'. Ask the user to run it manually if intended."
        }))
        sys.exit(0)

print(json.dumps({"decision": "allow"}))
"""

for m_dir in ["block-risky-git-matt", "all-git-safety-matt"]:
    sc_path = f"{DEST}/skills/wa-setup/modes/{m_dir}/scripts/block-dangerous-git.sh"
    open(sc_path, "w").write(agy_hook_script)
    os.chmod(sc_path, os.stat(sc_path).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

git_guardrails_body = f"""# Setup Git Guardrails (สำหรับ Gemini Antigravity)

ติดตั้ง `PreToolUse` hook ใน Antigravity เพื่อดักและบล็อกคำสั่ง `git` อันตรายก่อนที่ `run_command` จะทำงาน:
- `git push` (ทุกรูปแบบรวมถึง `--force`)
- `git reset --hard`
- `git clean -f` / `git clean -fd`
- `git branch -D`
- `git checkout .` / `git restore .`

## ขั้นตอน

### 1. ถามขอบเขตการติดตั้ง (Scope)
ถามผู้ใช้ว่าจะติดตั้งสำหรับ:
- **เฉพาะโปรเจกต์นี้** (`.agents/hooks.json` และ `.agents/hooks/block-dangerous-git.sh`) หรือ
- **ทุกโปรเจกต์ในเครื่องนี้** (`~/.gemini/config/hooks.json` และ `~/.gemini/config/hooks/block-dangerous-git.sh`)

### 2. คัดลอกสคริปต์ Hook
คัดลอกสคริปต์จาก `{PLUGIN_REF}/skills/wa-setup/modes/block-risky-git-matt/scripts/block-dangerous-git.sh` ไปยังโฟลเดอร์ปลายทางที่เลือก แล้วรัน `chmod +x` ให้รันได้

### 3. เพิ่มลงใน `hooks.json` ของ Antigravity
อ่านไฟล์ `hooks.json` เดิมก่อน (ถ้ามี) เพื่อรวม (merge) โดยไม่ทับ hook อื่น แล้วเพิ่ม entry `block-dangerous-git` ตามรูปแบบของ Antigravity:

```json
{{
  "block-dangerous-git": {{
    "PreToolUse": [
      {{
        "matcher": "run_command",
        "hooks": [
          {{
            "type": "command",
            "command": "./hooks/block-dangerous-git.sh"
          }}
        ]
      }}
    ]
  }}
}}
```

### 4. ทดสอบสคริปต์
```bash
echo '{{"toolCall":{{"name":"run_command","args":{{"CommandLine":"git reset --hard"}}}}}}' | <path-to-block-dangerous-git.sh>
```
ตรวจว่าผลลัพธ์ได้ `{{"decision": "deny", ...}}` และ exit code เป็น `0`"""

write_mode("wa-setup", "block-risky-git-matt",
    "ติดตั้ง hook ให้ Antigravity ไม่ยอมรันคำสั่ง git อันตราย เช่น push, reset --hard, branch -D (คำสั่งที่ทำโค้ดหายหรือส่งขึ้นเซิร์ฟเวอร์)",
    "<!-- Adapted from mattpocock/skills (MIT, see LICENSE-mattpocock) for Gemini Antigravity -->\n\n" + git_guardrails_body)

precommit_orig = open("skills/wa-setup/modes/pre-commit-checks-matt/MODE.md").read()
precommit_part = precommit_orig.split("# Setup Pre-Commit Hooks", 1)[1]
write_mode("wa-setup", "all-git-safety-matt",
    "ตั้งค่าความปลอดภัยครบในคำสั่งเดียว: บล็อกคำสั่ง git อันตราย → ตั้งตรวจโค้ดก่อน commit",
    "<!-- Adapted from mattpocock/skills (MIT, see LICENSE-mattpocock) for Gemini Antigravity -->\n\nทำ 2 ส่วนนี้ตามลำดับ จบส่วนแรกให้สรุปสั้นๆ แล้วถามผู้ใช้ก่อนทำส่วนที่สอง\n\n# ส่วนที่ 1\n\n" + git_guardrails_body + "\n\n# ส่วนที่ 2\n\n# Setup Pre-Commit Hooks" + precommit_part)

OWN = {"my": "ของเรา", "matt": "Matt Pocock", "unslop": "Unslop", "hallmark": "Hallmark",
       "hairline": "Hairline", "egm": "Google EGM", "claude": "Antigravity Setup"}
RT = {
    "wa-help": ("ช่วยเหลือ", "ไม่รู้จะใช้คำสั่งไหน เล่างานที่จะทำ แล้วจะแนะนำคำสั่งและโหมดที่ตรงให้"),
    "wa-interview": ("คุยอย่างเดียว", "ให้ AI ซักถามเราจนเรื่องชัด ไม่เขียน spec ไม่สร้าง issue ไม่แก้โค้ด"),
    "wa-plan": ("วางแผนครบสาย", "ซักถาม แล้วเขียน spec แตกเป็น issue, ค้นคว้าก่อนวางแผน, ทำต้นแบบลองไอเดีย, คัดแยก issue"),
    "wa-arch": ("ออกแบบโครงสร้างระบบ", "เขียนเอกสารออกแบบระบบแล้วให้ AI ตัวใหม่รีวิว (EGM) ปรับโครงสร้างโค้ด และวาดแผนภาพระบบทั่วไปหรือ AWS ด้วย draw.io"),
    "wa-ui": ("หน้าตาเว็บและภาพประกอบ", "ทำเว็บอลังการ 3D และ scroll animation (ค่าเริ่มต้น) หรือแบบเรียบ แก้ รื้อ ให้คะแนนหน้าเว็บ (Hallmark, Unslop) และวาดภาพลายเส้นที่ขยับตามเมาส์ (Hairline)"),
    "wa-code": ("เขียนโค้ดและแก้บั๊ก", "เขียนโค้ดตาม issue หรือ spec จนเป็น PR แก้บั๊ก และรีวิวแผนหรือโค้ดตั้งแต่ต้นจนจบ"),
    "wa-optimize": ("ปรับโปรเจกต์", "ทำให้เร็วและเบาลง ลบโค้ดที่ไม่ใช้ ตรวจความปลอดภัยเฉพาะโฟลเดอร์ที่เสี่ยง และจัดโฟลเดอร์ วิเคราะห์ก่อนแล้วถามครั้งเดียว"),
    "wa-docs": ("เอกสาร", "รายงาน Word ภาษาไทย, README ทุกโฟลเดอร์, ตรวจเอกสารกับโค้ดว่าตรงกัน, สรุปส่งต่องาน"),
    "wa-learn": ("เรียนรู้", "ให้ AI สอนเรื่องที่อยากรู้ หรือสร้างแบบฝึกหัด"),
    "wa-setup": ("ตั้งค่าโปรเจกต์", "ตั้ง hook กันคำสั่ง git อันตราย, ตรวจโค้ดก่อน commit, แนะนำการตั้งค่า Antigravity"),
}
EXTRA = {
    "wa-ui": "\n## ค่าเริ่มต้น\n- สร้างหน้าเว็บใหม่หรือเพิ่มลูกเล่นให้หน้าเดิม โดยผู้ใช้ไม่ได้บอกแนว ให้ใช้ `new-page-wow-my` เลย ไม่ต้องถาม\n- ใช้โหมด Hallmark เมื่อผู้ใช้ขอแบบเรียบ หรือขอรื้อหรือให้คะแนนหน้า และใช้โหมด Unslop เมื่อขอแก้หน้าที่ดูเหมือน AI ทำ\n- dashboard, ฟอร์ม หรือหน้าที่ใช้ทำงานทุกวัน ให้เสนอแบบเรียบก่อน เพราะ 3D จะเกะกะ\n- หนึ่งหน้าใช้แนวเดียว ห้ามใช้ `new-page-wow-my` ร่วมกับ Hallmark หรือ Unslop\n",
    "wa-code": "\n## รีวิวและส่งงาน\n- ถ้าขอรีวิวอย่างเดียวให้ใช้ `review-end-to-end-my` อ่านอย่างเดียว กฎสร้าง branch และ PR ใช้เฉพาะงานที่ลงมือแก้\n- ทุกโหมดที่ส่ง PR ให้ใช้ [ขั้นตอนรีวิว](modes/review-end-to-end-my/MODE.md) ในจุด code-review เดิม หรือก่อนส่ง PR หากไม่มีจุดนั้น ตรวจครั้งเดียวต่อ diff และทวนเฉพาะส่วนที่แก้เพิ่ม\n- 1 issue ต่อ 1 branch และ 1 PR ใส่ `Closes #เลข issue` ในคำอธิบาย PR ถ้าได้มาหลาย issue ให้ทำทีละ PR ยกเว้นโหมด `spec-to-pr-parallel-matt` ที่รวมทั้ง spec เป็น PR เดียวและใส่ Closes ให้ครบทุก issue\n- แตก branch ก่อนแก้โค้ด ถ้าขั้นไหนบอกให้ commit ลง branch ปัจจุบัน หมายถึง branch นี้ ห้าม commit ลง branch หลัก\n- commit ย่อยๆ ทีละขั้นที่ใช้ได้ ห้าม force push\n- เปิด PR แล้วหยุดรอให้ผู้ใช้ตรวจ ห้าม approve หรือ merge เอง เมื่อผู้ใช้สั่ง merge ให้ใช้ `gh pr merge --squash --delete-branch`\n",
    "wa-interview": "\n## กฎของคำสั่งนี้\n- แค่คุย ห้ามแก้โค้ด ห้ามเขียน spec ห้ามสร้าง issue (ยกเว้นโหมด `with-glossary-matt` ที่จดศัพท์ลง GLOSSARY.md และ ADR ได้ และโหมดแบบสอบถามที่สร้างไฟล์แบบสอบถามได้)\n- คุยจบแล้ว ให้สรุปสิ่งที่ตกลงกันได้ แล้วบอกว่าถ้าจะทำต่อ ใช้ `/wa-plan` ได้\n- ถ้าผู้ใช้ไม่ได้ระบุโหมด ใช้ `until-plan-clear-matt` เป็นค่าเริ่มต้น\n"
}
LANG = """## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้
"""

for sk in RT:
    sk_ref = f"{PLUGIN_REF}/skills/{sk}"
    for m_fp in glob.glob(f"{DEST}/skills/{sk}/modes/*/MODE.md"):
        txt = open(m_fp).read()
        txt = txt.replace("${CLAUDE_SKILL_DIR}", sk_ref)
        txt = txt.replace("($ARGUMENTS)", "(ข้อความที่ผู้ใช้พิมพ์ต่อท้ายคำสั่ง)")
        txt = txt.replace("$ARGUMENTS", "ข้อความที่ผู้ใช้พิมพ์ต่อท้ายคำสั่ง")
        txt = txt.replace("`hallmark:hallmark` หรือ `unslop:unslop`", "โหมด Hallmark หรือ Unslop")
        txt = re.sub(r" ?Use only when the user types this command\.?", "", txt)
        txt = txt.replace("ให้ Claude สอน", "ให้ AI สอน")
        open(m_fp, "w").write(txt)

def get_modes(r):
    out = []
    for f in sorted(glob.glob(f"{DEST}/skills/{r}/modes/*/MODE.md")):
        m = os.path.basename(os.path.dirname(f))
        d = re.search(r"^description:\s*(.*)$", open(f).read(), re.M).group(1).strip()
        d = re.sub(r" ?Use (only )?when the user types this command.*$", "", d)
        out.append((m, OWN[m.rsplit("-", 1)[1]], d))
    return out

for r, (t, w) in RT.items():
    ms = get_modes(r)
    if not ms:
        # Standalone skill (e.g. wa-optimize) written by hand in skills/<r>/SKILL.md
        fp = f"{DEST}/skills/{r}/SKILL.md"
        txt = open(fp).read()
        txt = re.sub(
            r'^(description:\s*)"([^"]+)"$',
            lambda m: f'{m.group(1)}"{m.group(2)} Use when the user types `/{r}` or `{r}`."',
            txt,
            count=1,
            flags=re.M,
        )
        txt = txt.replace("สิ่งที่ผู้ใช้พิมพ์มา: $ARGUMENTS", "สิ่งที่ผู้ใช้พิมพ์มา: ข้อความที่ผู้ใช้พิมพ์ต่อท้ายคำสั่ง")
        txt = txt.replace("$ARGUMENTS", "ข้อความที่ผู้ใช้พิมพ์ต่อท้ายคำสั่ง")
        txt = txt.replace(
            "ถ้าไม่มีโค้ดหรือ git ให้ใช้ในที่นี้ ให้บอกผู้ใช้ว่าคำสั่งนี้ใช้ใน Claude Code",
            "ถ้าไม่มีโค้ดหรือ git ใน workspace นี้ ให้บอกผู้ใช้ตรงๆ",
        )
        txt = txt.replace(
            "ใช้ `claude-security` สแกนเฉพาะโฟลเดอร์เหล่านั้นแบบ low ทีละโฟลเดอร์ ถ้าไม่มีหรือรันไม่ได้ ให้อ่านไฟล์ในโฟลเดอร์นั้นเอง และบอกในสรุป",
            f"ตรวจเฉพาะโฟลเดอร์เหล่านั้นแบบเจาะจงทีละโฟลเดอร์ (ใช้ SonarQube MCP ถ้าเปิดอยู่ หรืออ่านไฟล์ในโฟลเดอร์นั้นตามแนวทางใน `{PLUGIN_REF}/vendors/security-review/SKILL.md`) และบอกในสรุปว่าตรวจด้วยวิธีไหน",
        )
        txt = txt.replace(
            "ถ้ามี `security-review` ให้ใช้เช็กว่าการแก้ไม่ได้สร้างช่องโหว่ใหม่",
            f"ให้อ่านและทำตาม `{PLUGIN_REF}/vendors/security-review/SKILL.md` เพื่อเช็กว่าการแก้ไม่ได้สร้างช่องโหว่ใหม่",
        )
        txt = txt.replace(
            "| `code-review` |",
            f"| `code-review` (`{PLUGIN_REF}/vendors/mattpocock/code-review/SKILL.md`) |",
        )
        open(fp, "w").write(txt)
        continue
    rows = "\n".join(f"| `{m}` | {o} | {d} |" for m, o, d in ms)
    trigger = (
        f"Use when the user types `/{r}` or `{r}`, or asks which `wa-` command/skill to use."
        if r == "wa-help"
        else f"Use when the user types `/{r}` or `{r}`."
    )
    open(f"{DEST}/skills/{r}/SKILL.md", "w").write(f"""---
name: {r}
description: >-
  {t}: {w} บอกสิ่งที่จะทำต่อท้ายคำสั่งได้เลย จะเลือกโหมดที่ตรงให้ {trigger}
---

{LANG}{EXTRA.get(r, '')}
## เลือกโหมด
1. อ่านสิ่งที่ผู้ใช้พิมพ์ตามหลังคำสั่ง `{r}` (หรือ `/{r}`) แล้วเลือกโหมดที่ตรงที่สุดจากตารางข้างล่าง
2. ถ้าชัดว่าโหมดไหน (หรือมีโหมดเดียว) ให้บอกผู้ใช้หนึ่งบรรทัดว่าใช้โหมดอะไรเพราะอะไร แล้วทำต่อเลย
3. ถ้าไม่ชัด หรือผู้ใช้ไม่ได้พิมพ์อะไรต่อท้าย ให้แสดงตัวเลือก 2–4 โหมดที่น่าจะใช่ (อธิบายภาษาไทยสั้นๆ) แล้วถามว่าจะเอาอันไหน
4. ผู้ใช้พิมพ์ชื่อโหมดมาตรงๆ ได้ เช่น `/{r} {ms[0][0]} ...` หรือ `{r} {ms[0][0]} ...`
5. พอเลือกโหมดได้แล้ว ให้อ่านไฟล์ `{PLUGIN_REF}/skills/{r}/modes/<โหมด>/MODE.md` (อยู่ในโฟลเดอร์ `modes/<โหมด>/MODE.md` ข้างไฟล์ `SKILL.md` นี้) แล้วทำตามทั้งหมด โดยส่งสิ่งที่ผู้ใช้ขอไปให้โหมดนั้น

| โหมด | ของ | ทำอะไร |
|---|---|---|
{rows}
""")

# Sync personal rules/micosz.md -> antigravity/rules/AGENTS.md (always-on plugin rule)
if os.path.isfile("rules/micosz.md"):
    os.makedirs(f"{DEST}/rules", exist_ok=True)
    shutil.copy2("rules/micosz.md", f"{DEST}/rules/AGENTS.md")

total_modes = sum(len(get_modes(r)) for r in RT)
extra = open("tools/catalog_extra.md").read().rstrip()
extra = extra.replace("Claude Code", "Gemini Antigravity").replace("ให้ Claude ", "ให้ AI ")
top = "| คำสั่ง | ใช้ตอน |\n|---|---|\n" + "\n".join(f"| `/{r}` (หรือ `{r}`) | **{RT[r][0]}:** {RT[r][1]} |" for r in RT)
sec = "\n".join(f"\n### /{r} = {RT[r][0]}\n\n| โหมด | ของ | ทำอะไร |\n|---|---|---|\n" + "\n".join(f"| `{m}` | {o} | {d} |" for m, o, d in get_modes(r)) for r in RT if get_modes(r))
cat_body = (
    f"# รายการคำสั่ง wa- (สำหรับ Gemini Antigravity)\n\n"
    f"มีคำสั่ง {len(RT)} ตัว พิมพ์คำสั่งตามด้วยสิ่งที่อยากทำในช่องแชตได้เลย เช่น `/wa-ui แก้หน้า landing ให้ดูไม่เหมือน AI ทำ` หรือ `wa-ui แก้หน้า landing ให้ดูไม่เหมือน AI ทำ`\n\n"
    f"- **แค่อยากคุยให้เรื่องชัด:** `/wa-interview`\n"
    f"- **อยากให้วางแผนครบจนได้ spec และ issue:** `/wa-plan`\n\n"
    f"{top}\n\n{extra}\n\n## โหมดทั้งหมด\n{sec}\n"
)
open(f"{DEST}/skills/wa-help/modes/find-which-skill-to-use-my/CATALOG.md", "w").write(cat_body)
open(f"{DEST}/README.md", "w").write(
    "# wa — Micosz's Skills Plugin for Gemini Antigravity\n\n"
    "ชุดคำสั่ง `wa-` (和) และกฎส่วนตัว (`rules/AGENTS.md`) ของ Micosz แปลงเป็น Native Global Plugin สำหรับ **Gemini Antigravity** "
    f"รวมทั้ง {len(RT)} คำสั่ง {total_modes} โหมด และรวม upstream dependencies (Matt Pocock, Google EGM, Hallmark, Unslop, Hairline, Antigravity Setup) ไว้ในตัวเรียบร้อย ไม่ต้องพึ่งพา Claude Code CLI\n\n"
    "## ติดตั้ง\nรัน `./install-antigravity.sh` จาก root ของ repo นี้ ระบบจะคัดลอกปลั๊กอินไปไว้ที่ `~/.gemini/config/plugins/wa/` (Global ใช้ได้กับทุกโปรเจกต์)\n\n"
    + cat_body
)
pj_path = f"{DEST}/plugin.json"
pj = json.load(open(pj_path))
pj["description"] = (
    f"ชุดคำสั่ง wa- และกฎส่วนตัวของ Micosz สำหรับ Gemini Antigravity (คุยภาษาไทย ครบทั้ง {len(RT)} คำสั่ง {total_modes} โหมด): "
    "ช่วยเหลือ ซักถาม วางแผน ออกแบบระบบ (EGM) ออกแบบ UI/3D/ภาพลายเส้น (Wow 3D, Hallmark, Unslop, Hairline) "
    "เขียนโค้ด/แก้บั๊ก ปรับโปรเจกต์ให้เร็วและปลอดภัย (wa-optimize) ทำเอกสาร/รายงาน Word ไทย เรียนรู้ และตั้งค่าโปรเจกต์"
)
json.dump(pj, open(pj_path, "w"), indent=2, ensure_ascii=False)
open(pj_path, "a").write("\n")
print("built antigravity/:", len(RT), "commands,", total_modes, "modes, rules:", os.path.isfile(f"{DEST}/rules/AGENTS.md"))
