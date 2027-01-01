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
    text = re.sub(r"^Read `\S+/egm/docs/antigravity\.md`.*$",
                  "Use fresh-context reviewer subagents if available and allowed; else say so and check each criterion separately yourself.", text, flags=re.M)
    text = re.sub(r"^- Subagents: `invoke_subagent`.*$",
                  "- Use Codex tools; subagents only if allowed. Needed tool missing: say so.", text, flags=re.M)
    if path.parent.name == "block-risky-git-matt" and path.name == "MODE.md":
        text = ("<!-- Adapted from mattpocock/skills (MIT, see LICENSE-mattpocock) -->\n"
                "Check official docs for hooks this Codex version supports. Ask scope, keep existing config, test with fake input. "
                "No supported hook: say so. Never write config for another agent.\n")
    text = text.replace("Gemini Antigravity", "Codex").replace("Antigravity", "Codex")
    if path.name == "SKILL.md":
        name = path.parent.name
        old = f"Use when the user types `/{name}`"
        assert old in text, path
        text = text.replace(old, f"Use when the user types `${name}`, `/{name}`")
    path.write_text(text)
entries = list((dest / "skills").rglob("SKILL.md"))
if len(entries) != 10 or any(p.parent.parent != dest / "skills" for p in entries):
    raise ValueError("Unexpected Codex entry points")
print("Built", len(entries), "Codex skills in", dest)
