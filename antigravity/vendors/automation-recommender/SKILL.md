---
name: antigravity-automation-recommender
description: อ่านโครงสร้างโปรเจกต์แล้วแนะนำการตั้งค่าอัตโนมัติสำหรับ Gemini Antigravity (Rules, Hooks, Subagents, Skills, Plugins และ MCP Servers) แบบอ่านอย่างเดียว
---

# Antigravity Automation Recommender

วิเคราะห์ codebase ของโปรเจกต์ปัจจุบันแบบ **อ่านอย่างเดียว (Read-only — ห้ามสร้างหรือแก้ไฟล์เอง)** แล้วแนะนำการปรับแต่ง Gemini Antigravity ที่เหมาะกับเทคโนโลยีและเวิร์กโฟลว์ของโปรเจกต์นี้เป็นภาษาไทย

## ขั้นตอนที่ 1: สำรวจโปรเจกต์
1. ตรวจไฟล์ manifest และภาษา/เฟรมเวิร์กที่ใช้ (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `pom.xml`, `docker-compose.yml`, `.github/workflows/*` ฯลฯ)
2. ตรวจการตั้งค่า Antigravity ที่มีอยู่แล้วในโปรเจกต์และเครื่อง (เช่น `GEMINI.md`, `AGENTS.md`, `.agents/rules/`, `.agents/skills/`, `.agents/hooks.json`, `~/.gemini/config/plugins/`) เพื่อไม่แนะนำซ้ำ
3. อ่านแนวคิดตัวอย่างจาก `~/.gemini/config/plugins/wa/vendors/automation-recommender/references/` ได้ตามต้องการ แต่ต้องแปลงรูปแบบให้เป็นของ **Gemini Antigravity** เสมอ (ห้ามแนะนำ `.claude/settings.json` หรือ `claude plugin install`)

## ขั้นตอนที่ 2: แนะนำ 1–2 รายการที่คุ้มค่าที่สุดในแต่ละหมวดของ Antigravity
1. **Rules (`GEMINI.md` / `AGENTS.md` / `.agents/rules/*.md`):** กฎของโปรเจกต์ ข้อตกลงสถาปัตยกรรม คำสั่ง test/lint ที่ควรรันเสมอ
2. **Hooks (`.agents/hooks.json`):** คำสั่งอัตโนมัติบน `PreToolUse` / `PostToolUse` (เช่น `matcher: "run_command"` หรือ `"edit_file|write_file"` เพื่อกันคำสั่งอันตรายหรือรัน formatter/linter)
3. **Subagents (`.agents/agents/<name>.md` หรือ `invoke_subagent`):** ผู้ช่วยเฉพาะทาง เช่น security reviewer, test runner, migration checker
4. **Skills (`.agents/skills/<name>/SKILL.md`):** ขั้นตอนงานซ้ำๆ ของทีม เช่น deploy runbook, DB migration, release checklist
5. **Plugins & MCP Servers (`mcp_config.json` / Agent Marketplace):** ใช้ `search_marketplace` เช็กปลั๊กอินที่มีใน Antigravity Marketplace จริงสำหรับ stack ของโปรเจกต์ (เช่นฐานข้อมูล, คลาวด์, Figma, Linear, Notion, SonarQube, Chrome DevTools ฯลฯ)

ปิดท้ายด้วยการบอกผู้ใช้ว่าโหมดนี้เป็นแบบอ่านอย่างเดียว หากต้องการให้สร้างรายการไหนให้บอกได้เลย
