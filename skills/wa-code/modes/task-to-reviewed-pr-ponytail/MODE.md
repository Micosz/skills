---
name: task-to-reviewed-pr-ponytail
description: รับงานหนึ่งชิ้น → สร้าง branch → เขียนโค้ดและเทสต์ → เปิด PR บน GitHub → รีวิวและแก้วนซ้ำจนสะอาด (สูงสุด 10 รอบ) Use only when the user types this command.
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

## ทำอะไร
skill `ponytail:ponytail-task-to-pr` ถูกตั้งให้คนสั่งเอง Claude เรียกผ่านชื่อไม่ได้ ให้ทำแบบนี้แทน:
1. หาโฟลเดอร์ version ใหม่สุดใน `~/.claude/plugins/cache/ponytail/ponytail/` (เรียกว่า PLUGIN_ROOT)
2. อ่าน `PLUGIN_ROOT/skills/ponytail-task-to-pr/SKILL.md` แล้วทำตามทั้งหมด
3. ในไฟล์นั้น ให้แทน `${CLAUDE_PLUGIN_ROOT}` ด้วย PLUGIN_ROOT และ `${CLAUDE_SKILL_DIR}/modes/task-to-reviewed-pr-ponytail` ด้วย `PLUGIN_ROOT/skills/ponytail-task-to-pr` ไฟล์อื่นที่อ้างถึงอยู่ใต้ PLUGIN_ROOT
4. ถ้าไม่เจอโฟลเดอร์ ให้บอกผู้ใช้ติดตั้ง: `claude plugin install ponytail@ponytail`

ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง ($ARGUMENTS) ต่อให้ skill นั้น
