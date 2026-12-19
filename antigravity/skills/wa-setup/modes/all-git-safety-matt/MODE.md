---
name: all-git-safety-matt
description: ตั้งค่าความปลอดภัยครบในคำสั่งเดียว: บล็อกคำสั่ง git อันตราย → ตั้งตรวจโค้ดก่อน commit
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ: คำถาม คำตอบ สรุป และการขออนุญาต
- งานที่เขียนให้ผู้ใช้อ่านเป็นภาษาไทย: spec, issue, ticket, คำอธิบาย PR, รายงาน, เอกสารออกแบบ
- ชื่อในโค้ด ชื่อไฟล์ ชื่อ branch คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษตามปกติ
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

<!-- Adapted from mattpocock/skills (MIT, see LICENSE-mattpocock) for Gemini Antigravity -->

ทำ 2 ส่วนนี้ตามลำดับ จบส่วนแรกให้สรุปสั้นๆ แล้วถามผู้ใช้ก่อนทำส่วนที่สอง

# ส่วนที่ 1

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

# ส่วนที่ 2

# Setup Pre-Commit Hooks

## What This Sets Up

- **Husky** pre-commit hook
- **lint-staged** running Prettier on all staged files
- **Prettier** config (if missing)
- **typecheck** and **test** scripts in the pre-commit hook

## Steps

### 1. Detect package manager

Check for `package-lock.json` (npm), `pnpm-lock.yaml` (pnpm), `yarn.lock` (yarn), `bun.lockb` (bun). Use whichever is present. Default to npm if unclear.

### 2. Install dependencies

Install as devDependencies:

```
husky lint-staged prettier
```

### 3. Initialize Husky

```bash
npx husky init
```

This creates `.husky/` dir and adds `prepare: "husky"` to package.json.

### 4. Create `.husky/pre-commit`

Write this file (no shebang needed for Husky v9+):

```
npx lint-staged
npm run typecheck
npm run test
```

**Adapt**: Replace `npm` with detected package manager. If repo has no `typecheck` or `test` script in package.json, omit those lines and tell the user.

### 5. Create `.lintstagedrc`

```json
{
  "*": "prettier --ignore-unknown --write"
}
```

### 6. Create `.prettierrc` (if missing)

Only create if no Prettier config exists. Use these defaults:

```json
{
  "useTabs": false,
  "tabWidth": 2,
  "printWidth": 80,
  "singleQuote": false,
  "trailingComma": "es5",
  "semi": true,
  "arrowParens": "always"
}
```

### 7. Verify

- [ ] `.husky/pre-commit` exists and is executable
- [ ] `.lintstagedrc` exists
- [ ] `prepare` script in package.json is `"husky"`
- [ ] `prettier` config exists
- [ ] Run `npx lint-staged` to verify it works

### 8. Commit

Stage all changed/created files and commit with message: `Add pre-commit hooks (husky + lint-staged + prettier)`

This will run through the new pre-commit hooks: a good smoke test that everything works.

## Notes

- Husky v9+ doesn't need shebangs in hook files
- `prettier --ignore-unknown` skips files Prettier can't parse (images, etc.)
- The pre-commit runs lint-staged first (fast, staged-only), then full typecheck and tests
