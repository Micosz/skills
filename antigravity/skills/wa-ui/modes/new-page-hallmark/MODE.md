---
name: new-page-hallmark
description: สร้างหน้าเว็บใหม่ให้ดูเหมือนนักออกแบบทำ ไม่ใช่หน้าตาจืดๆ แบบที่ AI ชอบทำ (ใช้กับหน้าใหม่เท่านั้น)
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

## ทำอะไร
1. ใช้กับงานสร้างหน้าใหม่เท่านั้น ถ้าเป็นหน้าที่มีอยู่แล้ว ให้แนะนำโหมด `rebuild-page-hallmark` (`~/.gemini/config/plugins/wa/skills/wa-ui/modes/rebuild-page-hallmark/MODE.md`) หรือโหมด `fix-ai-look-unslop` (`~/.gemini/config/plugins/wa/skills/wa-ui/modes/fix-ai-look-unslop/MODE.md`) แทน
2. อ่าน `~/.gemini/config/plugins/wa/vendors/hallmark/SKILL.md` แล้วทำตามขั้นตอนทั้งหมดโดยใช้สิ่งที่ผู้ใช้อยากสร้างเป็นโจทย์ (ไฟล์ `references/` และ `scripts/` ของ Hallmark อยู่ใต้ `~/.gemini/config/plugins/wa/vendors/hallmark/`)
