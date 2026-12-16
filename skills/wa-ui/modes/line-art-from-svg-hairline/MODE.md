---
name: line-art-from-svg-hairline
description: แปลงไฟล์รูปเวกเตอร์ (SVG) ที่มีอยู่ เช่นโลโก้หรือไอคอน ให้เป็นภาพลายเส้นแบบ Hairline ที่ขยับตามเมาส์ Use only when the user types this command.
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

<!-- Adapted from lucasmarkes/hairline skills/hairline-adopt (MIT) -->
# Hairline: adopt a drawing

The person has a drawing and wants it alive, as a Hairline figure. This skill reads the drawing, rebuilds its object as solids on Hairline's engine, and gives it a gesture. It never animates the SVG itself, and it never traces it: the drawing gives the identity, and the figure is built new, with its proportions and its parts.

## What it needs

- One `.svg` file: an icon, a logo, an illustration. Given several, make one figure at a time: ask which comes first.
- Optionally, what the pointer should do to it. Without it, the concepts propose the gesture.

## What to do

Invoke โหมด `line-art-from-idea-hairline` (อ่านและทำตาม `${CLAUDE_SKILL_DIR}/modes/line-art-from-idea-hairline/MODE.md`) with the file's path and, after it, whatever the person said about the gesture, in their words. Its step 0 reads the drawing and fixes the object and its parts; its concepts then keep them and differ in the gesture, or, when the gesture was given, in the form and the read-out. Everything after that, the build, the check and the hand-over, is that skill's.

## What to say

When you offer the concepts, say first, in one line, what you read the drawing as and which of its parts you kept. If the person corrects the reading, read it again their way before any concept is built.

If the drawing is a mark that belongs to someone else, say so at hand-over: the page shows another company's mark, and it is theirs to publish or not.
