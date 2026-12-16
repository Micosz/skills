---
name: teach-me-a-topic-matt
description: ให้ Claude สอนเรื่องที่อยากรู้ต่อเนื่องหลาย session และถ้างงตรงไหน จะอธิบายใหม่ให้ง่ายขึ้น Use only when the user types this command.
---
<!-- Bundles teach, wait-what from mattpocock/skills (MIT, see LICENSE-mattpocock) -->

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสาร, แบบสอบถาม, บทเรียน
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้
- ถ้าไฟล์ใน steps/ หรือ skill ที่เรียกใช้เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย

ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **teach**: อ่านไฟล์ [steps/teach/SKILL.md](steps/teach/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/modes/teach-me-a-topic-matt/steps/teach/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน
2. **wait-what** (ใช้เมื่อผู้ใช้งง): อ่านไฟล์ [steps/wait-what/SKILL.md](steps/wait-what/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/modes/teach-me-a-topic-matt/steps/wait-what/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน

กฎ:
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ขั้นที่ให้อ่านไฟล์ ห้ามพยายามเรียก skill ชื่อนั้นแทน ให้อ่านไฟล์ในโฟลเดอร์นี้เท่านั้น
- ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
