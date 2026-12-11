---
name: mp-design-interview_then_build_throwaway_prototype
description: Grill on a design question, then build a throwaway prototype to answer it. Use only when the user types this command.
---
<!-- Bundles grill-me from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **grill-me**: อ่านไฟล์ [steps/grill-me/SKILL.md](steps/grill-me/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/steps/grill-me/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน
2. **prototype**: เรียก skill `mattpocock-skills:prototype` (ถ้าไม่เจอ ให้บอกผู้ใช้ติดตั้ง plugin mattpocock-skills)

กฎ:
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ขั้นที่ให้อ่านไฟล์ ห้ามพยายามเรียก skill ชื่อนั้นแทน ให้อ่านไฟล์ในโฟลเดอร์นี้เท่านั้น
- ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
