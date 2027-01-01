#!/usr/bin/env python3
"""Rebuild the Gemini Antigravity plugin bundle in antigravity/ from skills/.
Run from the repo root after editing skills/ (right after tools/build.py):
  python3 tools/build_antigravity.py"""
import glob, json, os, re, shutil, stat
from build import CMD, catalog, readme_list, router

DEST = "antigravity"
REF = "~/.gemini/config/plugins/wa"
V = f"{REF}/vendors"
assert os.path.isdir("skills") and os.path.isdir(f"{DEST}/vendors"), "Run from repo root with antigravity/vendors present"

shutil.rmtree(f"{DEST}/skills", ignore_errors=True)
shutil.copytree("skills", f"{DEST}/skills")


def read(p): return open(p).read()
def write(p, t): open(p, "w").write(t)


def sub(text, old, new):
    assert old in text, f"Text to adapt not found: {old}"
    return text.replace(old, new)


def vendor(m):
    p = f"{V}/mattpocock/{m.group(1)}/SKILL.md"
    assert os.path.isfile(p.replace(REF, DEST)), p
    return f"`{p}`"


# Skills of Claude plugins -> the bundled copies
for p in glob.glob(f"{DEST}/skills/**/*.md", recursive=True):
    t = read(p)
    assert t.strip(), f"Empty source: {p}"
    t = re.sub(r"`mattpocock-skills:([a-z-]+)`", vendor, t)
    t = t.replace("`hallmark:hallmark`", f"`{V}/hallmark/SKILL.md`").replace("`unslop:unslop`", f"`{V}/unslop/SKILL.md`")
    t = t.replace("tell user to run `/setup-matt-pocock-skills`",
                  f"read `{V}/mattpocock/setup-matt-pocock-skills/SKILL.md` or default to local markdown")
    write(p, t)


def mode(skill, name, change):
    p = f"{DEST}/skills/{skill}/modes/{name}/MODE.md"
    write(p, change(read(p)).strip() + "\n")


for skill, name, egm in [
    ("wa-arch", "auto-review-loop-egm", "egm-review-loop"), ("wa-arch", "design-doc-egm", "egm"),
    ("wa-arch", "quick-check-egm", "egm-lite"), ("wa-docs", "check-docs-match-code-egm", "egm-drift-report"),
    ("wa-docs", "write-folder-readmes-egm", "egm-bootstrap")]:
    assert os.path.isfile(f"{DEST}/vendors/egm/skills/{egm}/SKILL.md"), egm
    mode(skill, name, lambda _: f"""Read `{V}/egm/docs/antigravity.md`: how to start reviewer subagents, and paths.
Run `{V}/egm/skills/{egm}/SKILL.md`. Other EGM files are under `{V}/egm/`.""")
mode("wa-code", "issues-to-pr-secure-check-matt", lambda t: sub(t, "`security-review`", f"`{V}/security-review/SKILL.md`"))
mode("wa-setup", "suggest-automations-claude", lambda _: f"Run `{V}/automation-recommender/SKILL.md` for Gemini Antigravity. Read-only.")

agy_hook_script = """#!/usr/bin/env python3
import json
import re
import sys

try:
    payload = json.load(sys.stdin)
except Exception:
    print(json.dumps({"decision": "allow"}))
    sys.exit(0)

args = (payload.get("toolCall") or {}).get("args") or {}
cmd = args.get("CommandLine") or (payload.get("tool_input") or {}).get("command") or ""

patterns = [
    (r"\\bgit\\s+push\\b", "git push"),
    (r"\\bgit\\s+reset\\s+--hard\\b", "git reset --hard"),
    (r"\\bgit\\s+clean\\s+-[a-zA-Z]*f", "git clean -f"),
    (r"\\bgit\\s+branch\\s+-D\\b", "git branch -D"),
    (r"\\bgit\\s+checkout\\s+\\.(?:\\s|$)", "git checkout ."),
    (r"\\bgit\\s+restore\\s+\\.(?:\\s|$)", "git restore ."),
]

for regex, label in patterns:
    if re.search(regex, cmd):
        print(json.dumps({
            "decision": "deny",
            "reason": f"BLOCKED by git guardrails hook: '{cmd}' matches restricted command '{label}'. Ask the user to run it manually if intended."
        }))
        sys.exit(0)

print(json.dumps({"decision": "allow"}))
"""

sc = f"{DEST}/skills/wa-setup/modes/block-risky-git-matt/scripts/block-dangerous-git.sh"
write(sc, agy_hook_script)
os.chmod(sc, os.stat(sc).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
mode("wa-setup", "block-risky-git-matt", lambda _: """<!-- Adapted from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
# Git guardrails
Antigravity PreToolUse hook blocking `git push` (all), `reset --hard`, `clean -f`, `branch -D`, `checkout .`, `restore .`.
1. Ask scope: project (`.agents/`) or all projects (`~/.gemini/config/`).
2. Copy `scripts/block-dangerous-git.sh` to `<scope>/hooks/`, `chmod +x`.
3. Merge into `<scope>/hooks.json`, keep other hooks:
```json
{"block-dangerous-git":{"PreToolUse":[{"matcher":"run_command","hooks":[{"type":"command","command":"./hooks/block-dangerous-git.sh"}]}]}}
```
4. Test: `echo '{"toolCall":{"name":"run_command","args":{"CommandLine":"git reset --hard"}}}' | <script>` must print `"decision": "deny"`, exit 0.""")

for r, c in CMD.items():
    p = f"{DEST}/skills/{r}/SKILL.md"
    trigger = f" Use when the user types `/{r}` or `{r}`" + (", or asks which `wa-` command to use." if r == "wa-help" else ".")
    if c["modes"]:
        write(p, router(r, c["en"] + trigger, f"{REF}/skills/{r}/modes", "Missing: say so.",
                        '- Subagents: `invoke_subagent`, `TypeName: "self"` (`"research"` for read-only).\n'))
        continue
    t = read(p)  # wa-optimize, written by hand
    t = re.sub(r"^(description: >-\n  .*)$", lambda m: m.group(1) + trigger, t, count=1, flags=re.M)
    assert trigger in t
    t = sub(t, "No code or git here: say to use Claude Code.", "No code or git here: say so.")
    t = sub(t, "Run `claude-security` on each, level low. Unavailable: read the files yourself, say so in the report.",
            f"Check each: SonarQube MCP if on, else read the files per `{V}/security-review/SKILL.md`. Say in the report which.")
    t = sub(t, "`security-review` if available", f"`{V}/security-review/SKILL.md`")
    t = sub(t, "`code-review` (check;", f"`{V}/mattpocock/code-review/SKILL.md` (check;")
    write(p, t)

write(f"{DEST}/skills/wa-help/modes/find-which-skill-to-use-my/CATALOG.md", catalog())
os.makedirs(f"{DEST}/rules", exist_ok=True)
shutil.copy2("rules/micosz.md", f"{DEST}/rules/AGENTS.md")  # always-on plugin rule

total = sum(len(c["modes"]) for c in CMD.values())
body = readme_list(lambda r: f"`/{r}` (หรือ `{r}`)").replace("Claude Code", "Gemini Antigravity").replace("ให้ Claude ", "ให้ AI ")
write(f"{DEST}/README.md",
    "# wa — Micosz's Skills Plugin for Gemini Antigravity\n\n"
    "ชุดคำสั่ง `wa-` (和) และกฎส่วนตัว (`rules/AGENTS.md`) ของ Micosz แปลงเป็น Native Global Plugin สำหรับ **Gemini Antigravity** "
    f"รวมทั้ง {len(CMD)} คำสั่ง {total} โหมด และรวม upstream dependencies (Matt Pocock, Google EGM, Hallmark, Unslop, Hairline, Antigravity Setup) ไว้ในตัวเรียบร้อย ไม่ต้องพึ่งพา Claude Code CLI\n\n"
    "## ติดตั้ง\nรัน `./install-antigravity.sh` จาก root ของ repo นี้ ระบบจะคัดลอกปลั๊กอินไปไว้ที่ `~/.gemini/config/plugins/wa/` (Global ใช้ได้กับทุกโปรเจกต์)\n\n" + body)
pj_path = f"{DEST}/plugin.json"
pj = json.load(open(pj_path))
pj["description"] = f"Micosz's wa- commands and rules for Gemini Antigravity ({len(CMD)} commands, {total} modes, replies in Thai)."
json.dump(pj, open(pj_path, "w"), indent=2, ensure_ascii=False)
open(pj_path, "a").write("\n")
print("built antigravity/:", len(CMD), "commands,", total, "modes")
