---
name: wa-mp-debug-find_and_fix_bug_then_open_pr
description: Diagnose and fix a bug with a regression test, then write the PR. Use only when the user types this command.
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสาร, แบบสอบถาม, บทเรียน
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้
- ถ้าไฟล์ใน steps/ หรือ skill ที่เรียกใช้เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย

ตัวรวม (pipeline) ของชุด skill จาก mattpocock/skills ทำตามลำดับนี้ทีละขั้น:

1. diagnosing-bugs
2. pr

กฎ:
- เรียกแต่ละ skill ตามชื่อ (ถ้าติดตั้งแบบ plugin ชื่อจะเป็น mattpocock-skills:<ชื่อ>)
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ถ้าหา skill ที่ต้องใช้ไม่เจอ ให้หยุดและบอกผู้ใช้ว่ายังไม่ได้ติดตั้ง mattpocock/skills
- ส่งต่อข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
