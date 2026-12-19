---
name: improve-code-structure-matt
description: สแกนโค้ดหาจุดที่โครงสร้างควรปรับให้ดีขึ้น ทำรายงานเป็นหน้าเว็บ แล้วแตกจุดที่เราเลือกเป็น issue (งานย่อยบน GitHub)
---
<!-- Bundles improve-codebase-architecture, to-tickets from mattpocock/skills (MIT, see LICENSE-mattpocock) -->

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสาร, แบบสอบถาม, บทเรียน
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้
- ถ้าไฟล์ใน steps/ หรือ skill ที่เรียกใช้เขียนเป็นภาษาอังกฤษ ให้ทำตามเนื้อหา แต่สื่อสารกับผู้ใช้เป็นภาษาไทย

ตัวรวม (pipeline) ทำตามลำดับนี้ทีละขั้น:

1. **improve-codebase-architecture**: อ่านไฟล์ [steps/improve-codebase-architecture/SKILL.md](steps/improve-codebase-architecture/SKILL.md) (ที่อยู่เต็ม `~/.gemini/config/plugins/wa/skills/wa-arch/modes/improve-code-structure-matt/steps/improve-codebase-architecture/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน
2. **to-tickets**: อ่านไฟล์ [steps/to-tickets/SKILL.md](steps/to-tickets/SKILL.md) (ที่อยู่เต็ม `~/.gemini/config/plugins/wa/skills/wa-arch/modes/improve-code-structure-matt/steps/to-tickets/SKILL.md`) แล้วทำตามทั้งหมด ไฟล์อื่นที่มันอ้างถึงอยู่ในโฟลเดอร์เดียวกัน

กฎ:
- จบแต่ละขั้นให้สรุปผลสั้นๆ แล้วถามผู้ใช้ก่อนไปขั้นถัดไป
- ขั้นที่ให้อ่านไฟล์ ห้ามพยายามเรียก skill ชื่อนั้นแทน ให้อ่านไฟล์ในโฟลเดอร์นี้เท่านั้น
- ส่งข้อความที่ผู้ใช้พิมพ์ตามหลังคำสั่ง (ข้อความที่ผู้ใช้พิมพ์ต่อท้ายคำสั่ง) ให้ขั้นแรก
