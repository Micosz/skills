---
name: mp-code-build_issues_then_make_setup_wizard_then_open_pr
description: Implement issues, generate a bash wizard for the manual steps, then write the PR. Use only when the user types this command.
---
<!-- Bundles implement from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **implement**: อ่านไฟล์ [steps/implement/SKILL.md](steps/implement/SKILL.md) (ที่อยู่เต็ม `${CLAUDE_SKILL_DIR}/steps/implement/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน
2. **wizard**: เรียก skill `mattpocock-skills:wizard` (ถ้าไม่เจอ ให้บอกผู้ใช้ติดตั้ง plugin mattpocock-skills)
3. **pr**: เรียก skill `mattpocock-skills:pr` (ถ้าไม่เจอ ให้บอกผู้ใช้ติดตั้ง plugin mattpocock-skills)

กฎ:
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ขั้นที่ให้อ่านไฟล์ ห้ามพยายามเรียก skill ชื่อนั้นแทน ให้อ่านไฟล์ในโฟลเดอร์นี้เท่านั้น
- ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
