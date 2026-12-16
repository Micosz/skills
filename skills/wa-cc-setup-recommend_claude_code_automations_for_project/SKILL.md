---
name: wa-cc-setup-recommend_claude_code_automations_for_project
description: Anthropic: analyze this codebase and recommend hooks, subagents, skills, plugins and MCP servers. Use only when the user types this command.
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

## ทำอะไร
เรียก skill `claude-code-setup:claude-automation-recommender` แล้วทำตามทั้งหมด
ถ้าไม่เจอ skill นี้ ให้บอกผู้ใช้ติดตั้ง: `claude plugin install claude-code-setup@anthropic-plugin-directory`

ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ต่อให้ skill นั้น
