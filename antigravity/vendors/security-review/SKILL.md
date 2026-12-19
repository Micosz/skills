---
name: security-review
description: Security audit of recent code changes on the current branch before opening a PR.
---

# Security Review (Antigravity)

ตรวจสอบความปลอดภัยของโค้ดที่เพิ่งแก้ไขใน branch ปัจจุบันอย่างละเอียดก่อนเปิด PR:

1. **รวบรวมการเปลี่ยนแปลง:** รัน `git status` และ `git diff` (เทียบกับ base branch เช่น `main` หรือ `HEAD~1` ตามงานที่ทำ) เพื่อดูไฟล์และบรรทัดที่เปลี่ยนทั้งหมด
2. **ตรวจหาช่องโหว่สำคัญ:**
   - **Secrets & Credentials:** API keys, tokens, รหัสผ่าน, private keys หรือค่าลับที่หลุดในโค้ด, config, test fixtures หรือ logs
   - **Injection:** SQL/NoSQL injection, command injection (`shell=True`, string interpolation ใน shell), path traversal, SSRF, XSS, template injection
   - **Authn & Authz:** จุดที่ลืมเช็กสิทธิ์, IDOR, privilege escalation, session/JWT validation ที่อ่อนแอ, CORS เปิดกว้างเกินจำเป็น
   - **Data Validation & Error Handling:** การรับ input จากภายนอกโดยไม่ validate, deserialization ที่ไม่ปลอดภัย, error/stack trace ที่เปิดเผยข้อมูลระบบ
   - **Dependencies & Config:** แพ็กเกจใหม่ที่มีความเสี่ยง, debug flags ที่เปิดค้าง, insecure defaults
3. **รายงานและแก้ไข:**
   - จัดกลุ่มสิ่งที่พบตามความรุนแรง (`Critical`, `High`, `Medium`, `Low`) เป็นภาษาไทย พร้อมระบุไฟล์และบรรทัด (`file:line`) และแนวทางแก้
   - หากพบช่องโหว่จริง (`Critical` / `High` / `Medium`) ให้ถามผู้ใช้หรือแก้ไขพร้อมรันเทสต์ยืนยันและ commit เพิ่มก่อนไปขั้นเปิด PR
