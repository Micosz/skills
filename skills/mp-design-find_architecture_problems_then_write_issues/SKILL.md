---
name: mp-design-find_architecture_problems_then_write_issues
description: Scan the codebase for architecture improvements, then turn the chosen one into issues. Use only when the user types this command.
---
<!-- Bundles improve-codebase-architecture, to-tickets from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **improve-codebase-architecture**: อ่านไฟล์ [steps/improve-codebase-architecture/SKILL.md](steps/improve-codebase-architecture/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/steps/improve-codebase-architecture/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน
2. **to-tickets**: อ่านไฟล์ [steps/to-tickets/SKILL.md](steps/to-tickets/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/steps/to-tickets/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน

กฎ:
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ขั้นที่ให้อ่านไฟล์ ห้ามพยายามเรียก skill ชื่อนั้นแทน ให้อ่านไฟล์ในโฟลเดอร์นี้เท่านั้น
- ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
