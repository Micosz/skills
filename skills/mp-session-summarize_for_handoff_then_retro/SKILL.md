---
name: mp-session-summarize_for_handoff_then_retro
description: Compact this session into a handoff doc, then run a retro on the agent setup. Use only when the user types this command.
---
<!-- Bundles handoff, retro from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **handoff**: อ่านไฟล์ [steps/handoff/SKILL.md](steps/handoff/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/steps/handoff/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน
2. **retro**: อ่านไฟล์ [steps/retro/SKILL.md](steps/retro/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/steps/retro/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน

กฎ:
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ขั้นที่ให้อ่านไฟล์ ห้ามพยายามเรียก skill ชื่อนั้นแทน ให้อ่านไฟล์ในโฟลเดอร์นี้เท่านั้น
- ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
