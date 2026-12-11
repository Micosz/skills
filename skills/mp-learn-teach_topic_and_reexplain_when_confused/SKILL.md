---
name: mp-learn-teach_topic_and_reexplain_when_confused
description: Teach me a topic over sessions; re-explain with wait-what when I get confused. Use only when the user types this command.
---
<!-- Bundles teach, wait-what from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **teach**: อ่านไฟล์ [steps/teach/SKILL.md](steps/teach/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/steps/teach/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน
2. **wait-what** (ใช้เมื่อผู้ใช้งง): อ่านไฟล์ [steps/wait-what/SKILL.md](steps/wait-what/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/steps/wait-what/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน

กฎ:
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ขั้นที่ให้อ่านไฟล์ ห้ามพยายามเรียก skill ชื่อนั้นแทน ให้อ่านไฟล์ในโฟลเดอร์นี้เท่านั้น
- ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
