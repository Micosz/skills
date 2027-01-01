#!/usr/bin/env python3
"""Rebuild router SKILL.md files, the wa-help catalog, plugin.json and the README command list
from tools/commands.json ("en" is what the AI reads, "th" is for the README).
Run from the repo root after adding, removing or renaming a mode: python3 tools/build.py"""
import glob, json, os

OWN = {"my": "ของเรา", "matt": "Matt Pocock", "unslop": "Unslop", "hallmark": "Hallmark",
       "hairline": "Hairline", "egm": "Google EGM", "claude": "Anthropic"}
CMD = json.load(open("tools/commands.json"))
LANG = ("Talk to user in simple Thai; specs, issues, PR text, reports, docs too. "
        "Code, files, branches, commands, tech terms: English.")
EXTRA = {
    "wa-ui": """
- New page or added effects, no style given: `new-page-wow-my`, don't ask.
- Hallmark modes: clean look, rebuild, score. Unslop modes: page looks AI-made.
- Dashboard, form, daily-work page: offer clean first.
- One style per page: never mix wow, Hallmark, Unslop.
""",
    "wa-code": """
- Review only: `review-end-to-end-my`; branch/PR rules below don't apply.
- Before every PR run `modes/review-end-to-end-my/MODE.md` once per diff (in place of any code-review step); recheck only later fixes.
- Branch first; "current branch" = that branch, never main. 1 issue = 1 branch = 1 PR with `Closes #N`; several issues: one PR at a time. `spec-to-pr-parallel-matt`: one PR closing all.
- Small working commits, no force push.
- Open PR, then stop. Never approve or merge. User orders merge: `gh pr merge --squash --delete-branch`.
""",
    "wa-interview": """
- Talk only: no code, spec or issues. Allowed files: glossary/ADRs in `with-glossary-matt`, the questionnaire.
- End: summarize decisions; to continue, suggest `/wa-plan`.
- No mode given: `until-plan-clear-matt`.
"""}


def router(name, desc, modes_dir, missing, extra_rules=""):
    """The SKILL.md of one command; build_antigravity.py uses it too."""
    rows = "\n".join(f"- `{m}`: {d['en']}" for m, d in CMD[name]["modes"].items())
    return f"""---
name: {name}
description: >-
  {desc}
---
{LANG}
{EXTRA.get(name, '')}
## Pick mode
- Named, clear, or only one: say which + why in one line, continue.
- Unclear or no request: offer 2-4 modes, ask.
- Read `{modes_dir}/<mode>/MODE.md`, follow it fully with the user's request.

{rows}

## In mode files
- Paths are relative to the file naming them.
- "Run `<path>`" = read it and follow it fully; never call it by name. "Run `<skill>`" = call that skill. {missing}
- Numbered `Run` steps: after each, short summary, ask before the next.
{extra_rules}"""


def catalog():
    return "# wa- commands\n" + "".join(
        f"\n## /{r}\n{c['en']}\n" + "".join(f"- `{m}`: {d['en']}\n" for m, d in c["modes"].items())
        for r, c in CMD.items()) + "\nNot wa-: Ponytail (`/ponytail:ponytail-review` etc.) runs by itself every session.\n"


def readme_list(prefix=lambda r: f"`/{r}`"):
    top = "| คำสั่ง | ใช้ตอน |\n|---|---|\n" + "\n".join(f"| {prefix(r)} | **{c['th_title']}:** {c['th']} |" for r, c in CMD.items())
    sec = "\n".join(f"\n### /{r} = {c['th_title']}\n\n| โหมด | ของ | ทำอะไร |\n|---|---|---|\n"
                    + "\n".join(f"| `{m}` | {OWN[m.rsplit('-', 1)[1]]} | {d['th']} |" for m, d in c["modes"].items())
                    for r, c in CMD.items() if c["modes"])
    return f"{top}\n\n{open('tools/catalog_extra.md').read().rstrip()}\n\n## โหมดทั้งหมด\n{sec}\n"


def main():
    assert sorted(CMD) == sorted(os.listdir("skills")), "commands.json and skills/ differ"
    for r, c in CMD.items():
        found = {f.split("/")[3] for f in glob.glob(f"skills/{r}/modes/*/MODE.md")}
        assert found == set(c["modes"]), (r, found ^ set(c["modes"]))
        if c["modes"]:  # wa-optimize has no modes: its SKILL.md is written by hand
            open(f"skills/{r}/SKILL.md", "w").write(router(
                r, c["en"] + " Use only when the user types this command.", "${CLAUDE_SKILL_DIR}/modes",
                "Missing: tell user to install its plugin."))
    open("skills/wa-help/modes/find-which-skill-to-use-my/CATALOG.md", "w").write(catalog())
    marker = "<!-- commands -->"
    head, found, _ = open("README.md").read().partition(marker)
    assert found, "README marker missing"
    open("README.md", "w").write(
        head + marker + f"\n\nมีคำสั่ง {len(CMD)} ตัว พิมพ์คำสั่งตามด้วยสิ่งที่อยากทำ แล้วมันจะเลือกโหมดให้เอง เช่น `/wa-ui แก้หน้า landing ให้ดูไม่เหมือน AI ทำ`\n\n"
        "- **แค่อยากคุยให้เรื่องชัด:** `/wa-interview`\n- **อยากให้วางแผนครบจนได้ spec และ issue:** `/wa-plan`\n"
        "- **Ponytail แยกไว้ต่างหาก ไม่อยู่ใน wa-:** มันเปิดตัวเองทุก session ใช้คำสั่งของมันตรงๆ เช่น `/ponytail:ponytail-review`\n\n"
        + readme_list())
    p = ".claude-plugin/plugin.json"; d = json.load(open(p))
    d["skills"] = [f"./skills/{x}" for x in sorted(CMD)]
    json.dump(d, open(p, "w"), indent=2, ensure_ascii=False); open(p, "a").write("\n")
    print("built", len(CMD), "commands,", sum(len(c["modes"]) for c in CMD.values()), "modes")


if __name__ == "__main__":
    main()
