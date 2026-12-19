---
name: spec-to-pr-parallel-matt
description: ทำทั้ง spec ทีเดียว โดยแบ่งงานให้ AI ผู้ช่วยหลายตัว (subagent) ทำพร้อมกันบน branch เดียว แล้วเขียน PR
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

<!-- Bundles implement-spec, pr from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **implement-spec:** อ่านและทำตาม `~/.gemini/config/plugins/wa/skills/wa-code/modes/spec-to-pr-parallel-matt/steps/implement-spec/SKILL.md` (บน Antigravity ให้แตก subagent ด้วยเครื่องมือ `invoke_subagent` โดยใช้ `TypeName: "self"`)
2. **pr:** อ่านและทำตาม `~/.gemini/config/plugins/wa/vendors/mattpocock/pr/SKILL.md`

กฎ:
- ถ้าไฟล์ใน steps/ หรือ vendors/ เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ใช้ข้อความที่ผู้ใช้พิมพ์มาเป็นโจทย์ของขั้นแรก
