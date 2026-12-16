---
name: wa-design-score-webpage-hallmark
description: ให้คะแนนหน้าเว็บเดิมว่าดูเหมือน AI ทำตรงไหนบ้าง ได้รายงานอย่างเดียว ไม่แก้ไฟล์ Use only when the user types this command.
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

## ทำอะไร
เรียก skill `hallmark:hallmark` ด้วย argument `audit <path>` โดย path มาจาก $ARGUMENTS ถ้าผู้ใช้ไม่ได้ให้ path ให้ถามก่อน
สรุปผลเป็นภาษาไทย เรียงจากเรื่องที่ควรแก้ก่อน
ถ้าไม่เจอ skill นี้ ให้บอกผู้ใช้ติดตั้ง: `claude plugin marketplace add Nutlope/hallmark` แล้ว `claude plugin install hallmark@hallmark`
