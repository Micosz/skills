---
name: new-page-hallmark
description: สร้างหน้าเว็บใหม่ให้ดูเหมือนนักออกแบบทำ ไม่ใช่หน้าตาจืดๆ แบบที่ AI ชอบทำ (ใช้กับหน้าใหม่เท่านั้น) Use only when the user types this command.
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

## ทำอะไร
เรียก skill `hallmark:hallmark` โดยส่งสิ่งที่ผู้ใช้อยากสร้าง ($ARGUMENTS) เป็น prompt
ใช้กับงานใหม่เท่านั้น ถ้าเป็นหน้าที่มีอยู่แล้ว ให้แนะนำ โหมด `rebuild-page-hallmark` (อ่านและทำตาม `${CLAUDE_SKILL_DIR}/modes/rebuild-page-hallmark/MODE.md`) หรือ โหมด `fix-ai-look-unslop` (อ่านและทำตาม `${CLAUDE_SKILL_DIR}/modes/fix-ai-look-unslop/MODE.md`) แทน
ถ้าไม่เจอ skill นี้ ให้บอกผู้ใช้ติดตั้ง: `claude plugin marketplace add Nutlope/hallmark` แล้ว `claude plugin install hallmark@hallmark`
