---
name: wa-code
description: >-
  เขียนโค้ดและแก้บั๊ก: เขียนโค้ดตาม issue หรือ spec จนเป็น PR และแก้บั๊ก บอกสิ่งที่จะทำต่อท้ายคำสั่งได้เลย จะเลือกโหมดที่ตรงให้ Use when the user types `/wa-code` or `wa-code`.
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

## กฎ Git และ PR
- 1 issue ต่อ 1 branch และ 1 PR ใส่ `Closes #เลข issue` ในคำอธิบาย PR ถ้าได้มาหลาย issue ให้ทำทีละ PR ยกเว้นโหมด `spec-to-pr-parallel-matt` ที่รวมทั้ง spec เป็น PR เดียวและใส่ Closes ให้ครบทุก issue
- แตก branch ก่อนแก้โค้ด ถ้าขั้นไหนบอกให้ commit ลง branch ปัจจุบัน หมายถึง branch นี้ ห้าม commit ลง branch หลัก
- commit ย่อยๆ ทีละขั้นที่ใช้ได้ ห้าม force push
- เปิด PR แล้วหยุดรอให้ผู้ใช้ตรวจ ห้าม approve หรือ merge เอง เมื่อผู้ใช้สั่ง merge ให้ใช้ `gh pr merge --squash --delete-branch`

## เลือกโหมด
1. อ่านสิ่งที่ผู้ใช้พิมพ์ตามหลังคำสั่ง `wa-code` (หรือ `/wa-code`) แล้วเลือกโหมดที่ตรงที่สุดจากตารางข้างล่าง
2. ถ้าชัดว่าโหมดไหน (หรือมีโหมดเดียว) ให้บอกผู้ใช้หนึ่งบรรทัดว่าใช้โหมดอะไรเพราะอะไร แล้วทำต่อเลย
3. ถ้าไม่ชัด หรือผู้ใช้ไม่ได้พิมพ์อะไรต่อท้าย ให้แสดงตัวเลือก 2–4 โหมดที่น่าจะใช่ (อธิบายภาษาไทยสั้นๆ) แล้วถามว่าจะเอาอันไหน
4. ผู้ใช้พิมพ์ชื่อโหมดมาตรงๆ ได้ เช่น `/wa-code find-fix-bug-to-pr-matt ...` หรือ `wa-code find-fix-bug-to-pr-matt ...`
5. พอเลือกโหมดได้แล้ว ให้อ่านไฟล์ `~/.gemini/config/plugins/wa/skills/wa-code/modes/<โหมด>/MODE.md` (อยู่ในโฟลเดอร์ `modes/<โหมด>/MODE.md` ข้างไฟล์ `SKILL.md` นี้) แล้วทำตามทั้งหมด โดยส่งสิ่งที่ผู้ใช้ขอไปให้โหมดนั้น

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `find-fix-bug-to-pr-matt` | Matt Pocock | หาสาเหตุบั๊กทีละขั้น แก้ แล้วเขียนเทสต์กันบั๊กกลับมา (regression test) แล้วเขียน PR |
| `issues-to-pr-matt` | Matt Pocock | เขียนโค้ดตาม issue หรือ spec แบบเขียนเทสต์ก่อน (TDD) แล้วรีวิวโค้ด แล้วเขียนคำอธิบาย PR (pull request = คำขอรวมโค้ดเข้า branch หลัก) |
| `issues-to-pr-secure-check-matt` | Matt Pocock | เขียนโค้ดตาม issue → ตรวจช่องโหว่ความปลอดภัย (security review) → เขียน PR |
| `issues-to-pr-with-setup-guide-matt` | Matt Pocock | เขียนโค้ดตาม issue → ทำสคริปต์ถามตอบ (wizard) พาเราทำขั้นตอนที่คนต้องทำเอง เช่นใส่ API key → เขียน PR |
| `spec-to-pr-parallel-matt` | Matt Pocock | ทำทั้ง spec ทีเดียว โดยแบ่งงานให้ AI ผู้ช่วยหลายตัว (subagent) ทำพร้อมกันบน branch เดียว แล้วเขียน PR |
| `ts-tests-to-shoehorn-matt` | Matt Pocock | เฉพาะ TypeScript: เปลี่ยนไฟล์เทสต์ที่ใช้ `as` บังคับชนิดข้อมูล (type assertion) ไปใช้ไลบรารี shoehorn ซึ่งปลอดภัยกว่า |
