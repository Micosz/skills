"""Build the ten Codex entry points and their private resources in dist/codex."""
import re
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[1]
bundle = root / "antigravity"
dest = root / "dist/codex"
if dest.exists():
    shutil.rmtree(dest)
shutil.copytree(bundle / "skills", dest / "skills")
shutil.copytree(bundle / "vendors", dest / "wa-resources/vendors")
shutil.copy2(root / "rules/micosz.md", dest / "wa-resources/micosz.md")

# Nested SKILL.md files would also be discovered as independent commands.
for step in (dest / "skills").glob("*/modes/*/steps/*/SKILL.md"):
    step.rename(step.with_name("STEP.md"))

for path in dest.rglob("*.md"):
    text = path.read_text()
    if not text.strip():
        raise ValueError(f"Empty file: {path}")
    text = text.replace("~/.gemini/config/plugins/wa/vendors", "~/.codex/wa-resources/vendors")
    text = text.replace("~/.gemini/config/plugins/wa/skills", "~/.codex/skills")
    if "wa-resources" in path.parts:
        path.write_text(text)
        continue
    text = re.sub(r"(steps/[^/\s]+)/SKILL.md", r"\1/STEP.md", text)
    text = re.sub(r"^1\. อ่าน .*?/egm/docs/antigravity.md.*$",
                  "1. ใช้ผู้รีวิวบริบทใหม่เมื่อมีเครื่องมือและได้รับอนุญาต หากทำไม่ได้ให้แจ้งข้อจำกัดและแยกตรวจตามเกณฑ์เดิม", text, flags=re.M)
    text = re.sub(r" \(บน Antigravity .*?\)", "", text)
    if path.parent.name in {"block-risky-git-matt", "all-git-safety-matt"} and path.name == "MODE.md":
        before, _, hooks = text.partition("# Setup Git Guardrails")
        after = hooks.partition("# ส่วนที่ 2")[2]
        text = before + "ตรวจการตั้งค่า hook ที่ Codex รุ่นนี้รองรับจากเอกสารทางการก่อน เลือกขอบเขตกับผู้ใช้ เก็บค่าเดิมและทดสอบด้วยข้อมูลจำลอง หากไม่มี hook ที่รองรับให้แจ้งข้อจำกัด ห้ามเขียนค่าให้ agent อื่น\n" + after
    text = text.replace("Gemini Antigravity", "Codex").replace("Antigravity", "Codex")
    if path.name == "SKILL.md":
        name = path.parent.name
        text = text.replace(f"Use when the user types `/{name}`", f"Use when the user types `${name}`, `/{name}`")
        text = text.replace("## ภาษา", "## Codex\nใช้เครื่องมือที่มีใน Codex สำหรับงานนี้ อ่านไฟล์ประกอบตาม path ที่ระบุ ใช้ subagent เมื่อได้รับอนุญาต หากขั้นตอนไหนต้องใช้เครื่องมือที่ไม่มีให้บอกข้อจำกัด\n\n## ภาษา", 1)
    path.write_text(text)
entries = list((dest / "skills").rglob("SKILL.md"))
if len(entries) != 10 or any(p.parent.parent != dest / "skills" for p in entries):
    raise ValueError("Unexpected Codex entry points")
print("Built", len(entries), "Codex skills in", dest)
