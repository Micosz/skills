---
name: mp-session-summarize_for_handoff_then_retro
description: Compact this session into a handoff doc, then run a retro on the agent setup. Use only when the user types this command.
---
ตัวรวม (pipeline) ของชุด skill จาก mattpocock/skills ทำตามลำดับนี้ทีละขั้น:

1. handoff
2. retro

กฎ:
- เรียกแต่ละ skill ตามชื่อ (ถ้าติดตั้งแบบ plugin ชื่อจะเป็น mattpocock-skills:<ชื่อ>)
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ถ้าหา skill ที่ต้องใช้ไม่เจอ ให้หยุดและบอกผู้ใช้ว่ายังไม่ได้ติดตั้ง mattpocock/skills
- ส่งต่อข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
