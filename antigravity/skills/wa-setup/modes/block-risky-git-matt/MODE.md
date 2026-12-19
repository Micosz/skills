---
name: block-risky-git-matt
description: ติดตั้ง hook ให้ Antigravity ไม่ยอมรันคำสั่ง git อันตราย เช่น push, reset --hard, branch -D (คำสั่งที่ทำโค้ดหายหรือส่งขึ้นเซิร์ฟเวอร์)
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

<!-- Adapted from mattpocock/skills (MIT, see LICENSE-mattpocock) for Gemini Antigravity -->

# Setup Git Guardrails (สำหรับ Gemini Antigravity)

ติดตั้ง `PreToolUse` hook ใน Antigravity เพื่อดักและบล็อกคำสั่ง `git` อันตรายก่อนที่ `run_command` จะทำงาน:
- `git push` (ทุกรูปแบบรวมถึง `--force`)
- `git reset --hard`
- `git clean -f` / `git clean -fd`
- `git branch -D`
- `git checkout .` / `git restore .`

## ขั้นตอน

### 1. ถามขอบเขตการติดตั้ง (Scope)
ถามผู้ใช้ว่าจะติดตั้งสำหรับ:
- **เฉพาะโปรเจกต์นี้** (`.agents/hooks.json` และ `.agents/hooks/block-dangerous-git.sh`) หรือ
- **ทุกโปรเจกต์ในเครื่องนี้** (`~/.gemini/config/hooks.json` และ `~/.gemini/config/hooks/block-dangerous-git.sh`)

### 2. คัดลอกสคริปต์ Hook
คัดลอกสคริปต์จาก `~/.gemini/config/plugins/wa/skills/wa-setup/modes/block-risky-git-matt/scripts/block-dangerous-git.sh` ไปยังโฟลเดอร์ปลายทางที่เลือก แล้วรัน `chmod +x` ให้รันได้

### 3. เพิ่มลงใน `hooks.json` ของ Antigravity
อ่านไฟล์ `hooks.json` เดิมก่อน (ถ้ามี) เพื่อรวม (merge) โดยไม่ทับ hook อื่น แล้วเพิ่ม entry `block-dangerous-git` ตามรูปแบบของ Antigravity:

```json
{
  "block-dangerous-git": {
    "PreToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "type": "command",
            "command": "./hooks/block-dangerous-git.sh"
          }
        ]
      }
    ]
  }
}
```

### 4. ทดสอบสคริปต์
```bash
echo '{"toolCall":{"name":"run_command","args":{"CommandLine":"git reset --hard"}}}' | <path-to-block-dangerous-git.sh>
```
ตรวจว่าผลลัพธ์ได้ `{"decision": "deny", ...}` และ exit code เป็น `0`
