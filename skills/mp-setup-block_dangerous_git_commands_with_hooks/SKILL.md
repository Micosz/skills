---
name: mp-setup-block_dangerous_git_commands_with_hooks
description: Add Claude Code hooks that block git push, reset --hard, clean, branch -D and similar (git-guardrails-claude-code). Use only when the user types this command.
---
skill นี้ไม่ได้มากับ plugin (อยู่ในโฟลเดอร์ misc ของ repo mattpocock/skills ซึ่งบางตัวยังทำไม่เสร็จ)
ให้อ่านไฟล์ ~/.claude/plugins/marketplaces/mattpocock/skills/misc/git-guardrails-claude-code/SKILL.md แล้วทำตามคำสั่งในไฟล์นั้นทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน
ถ้าไม่เจอไฟล์ ให้บอกผู้ใช้ให้รัน: claude plugin marketplace update mattpocock

ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ให้ขั้นแรก
