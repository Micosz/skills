---
name: design-doc-egm
description: ออกแบบระบบแบบ EGM ของ Google ครบทั้งสาย: ระดมไอเดีย → เขียนเอกสารออกแบบ (design doc) → ให้ AI ตัวใหม่ที่ไม่รู้บริบทรีวิว → แก้ตาม ถ้าเคยเริ่มไว้แล้วจะทำต่อจากขั้นที่ค้าง (EGM = Elephant-Goldfish Model ช้าง = ตัวที่รู้เรื่องเยอะ ปลาทอง = ตัวที่ไม่รู้อะไรเลย) Use only when the user types this command.
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

## ทำอะไร
skill `egm:egm` ถูกตั้งให้คนสั่งเอง Claude เรียกผ่านชื่อไม่ได้ ให้ทำแบบนี้แทน:
1. หาโฟลเดอร์ version ใหม่สุดใน `~/.claude/plugins/cache/egm/egm/` (เรียกว่า PLUGIN_ROOT)
2. อ่าน `PLUGIN_ROOT/skills/egm/SKILL.md` แล้วทำตามทั้งหมด
3. ในไฟล์นั้น ให้แทน `${CLAUDE_PLUGIN_ROOT}` ด้วย PLUGIN_ROOT และ `${CLAUDE_SKILL_DIR}/modes/design-doc-egm` ด้วย `PLUGIN_ROOT/skills/egm` ไฟล์อื่นที่อ้างถึงอยู่ใต้ PLUGIN_ROOT
4. ถ้าไม่เจอโฟลเดอร์ ให้บอกผู้ใช้ติดตั้ง: `claude plugin install egm@egm`

ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ต่อให้ skill นั้น
