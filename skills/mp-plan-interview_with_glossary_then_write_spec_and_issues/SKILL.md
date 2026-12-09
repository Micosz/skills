---
name: mp-plan-interview_with_glossary_then_write_spec_and_issues
description: Like the plan pipeline, but also updates GLOSSARY.md and ADRs while grilling. Use only when the user types this command.
---
ตัวรวม (pipeline) ของชุด skill จาก mattpocock/skills ทำตามลำดับนี้ทีละขั้น:

1. grill-with-docs
2. to-spec
3. to-tickets

กฎ:
- เรียกแต่ละ skill ตามชื่อ (ถ้าติดตั้งแบบ plugin ชื่อจะเป็น mattpocock-skills:<ชื่อ>)
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ถ้าหา skill ที่ต้องใช้ไม่เจอ ให้หยุดและบอกผู้ใช้ว่ายังไม่ได้ติดตั้ง mattpocock/skills
- ส่งต่อข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
