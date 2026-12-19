---
name: topic-then-spec-matt
description: ค้นข้อมูลจากแหล่งที่เชื่อถือได้พร้อมอ้างอิง → ซักถามเรื่องแผน → เขียน spec (เอกสารบอกว่าต้องสร้างอะไร)
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

<!-- Bundles research, grill-me, to-spec from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **research:** อ่านและทำตาม `~/.gemini/config/plugins/wa/vendors/mattpocock/research/SKILL.md` (บน Antigravity สามารถใช้ `invoke_subagent` หรือ `search_web` ค้นจากแหล่งข้อมูลปฐมภูมิพร้อมอ้างอิง)
2. **grill-me:** อ่านและทำตาม `~/.gemini/config/plugins/wa/skills/wa-plan/modes/topic-then-spec-matt/steps/grill-me/SKILL.md`
3. **to-spec:** อ่านและทำตาม `~/.gemini/config/plugins/wa/skills/wa-plan/modes/topic-then-spec-matt/steps/to-spec/SKILL.md`

กฎ:
- ถ้าไฟล์ใน steps/ หรือ vendors/ เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ใช้ข้อความที่ผู้ใช้พิมพ์มาเป็นโจทย์ของขั้นแรก
