---
name: design-doc-egm
description: ออกแบบระบบแบบ EGM ของ Google ครบทั้งสาย: ระดมไอเดีย → เขียนเอกสารออกแบบ (design doc) → ให้ AI ตัวใหม่ที่ไม่รู้บริบทรีวิว → แก้ตาม ถ้าเคยเริ่มไว้แล้วจะทำต่อจากขั้นที่ค้าง (EGM = Elephant-Goldfish Model ช้าง = ตัวที่รู้เรื่องเยอะ ปลาทอง = ตัวที่ไม่รู้อะไรเลย)
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

## ทำอะไร
1. อ่าน `~/.gemini/config/plugins/wa/vendors/egm/docs/antigravity.md` เพื่อดูวิธีเรียก Goldfish subagent (`invoke_subagent` ด้วย `TypeName: "research"`) และ path ของไฟล์ใน Antigravity
2. อ่าน `~/.gemini/config/plugins/wa/vendors/egm/skills/egm/SKILL.md` แล้วทำตามขั้นตอนทั้งหมด (ไฟล์ `agents/`, `resources/` และ `skills/` อื่นๆ ของ EGM อยู่ใต้ `~/.gemini/config/plugins/wa/vendors/egm/`)
3. นำข้อความหรืองานที่ผู้ใช้ระบุมาใช้เป็นโจทย์ตั้งต้น
