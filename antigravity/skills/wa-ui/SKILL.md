---
name: wa-ui
description: >-
  Web UI: wow 3D/scroll pages (default), clean pages, fix, rebuild or score pages (Hallmark, Unslop), line art that follows the mouse (Hairline). Use when the user types `/wa-ui` or `wa-ui`.
---
Talk to user in simple Thai; specs, issues, PR text, reports, docs too. Code, files, branches, commands, tech terms: English.

- New page or added effects, no style given: `new-page-wow-my`, don't ask.
- Hallmark modes: clean look, rebuild, score. Unslop modes: page looks AI-made.
- Dashboard, form, daily-work page: offer clean first.
- One style per page: never mix wow, Hallmark, Unslop.

## Pick mode
- Named, clear, or only one: say which + why in one line, continue.
- Unclear or no request: offer 2-4 modes, ask.
- Read `~/.gemini/config/plugins/wa/skills/wa-ui/modes/<mode>/MODE.md`, follow it fully with the user's request.

- `fix-ai-look-unslop`: fix a page that looks AI-made, no rebuild
- `fix-page-full-flow-my`: Unslop fix, then optional Hairline art
- `line-art-from-idea-hairline`: interactive isometric line art from an idea
- `line-art-from-svg-hairline`: interactive line art from an SVG
- `new-page-full-flow-my`: clean new page + optional Hairline + audit
- `new-page-hallmark`: clean new page
- `new-page-wow-my`: default: 3D, scroll animation, wow
- `rebuild-page-hallmark`: redesign a whole page, keep content and brand
- `score-page-hallmark`: audit a page, report only

## In mode files
- Paths are relative to the file naming them.
- "Run `<path>`" = read it and follow it fully; never call it by name. "Run `<skill>`" = call that skill. Missing: say so.
- Numbered `Run` steps: after each, short summary, ask before the next.
- Subagents: `invoke_subagent`, `TypeName: "self"` (`"research"` for read-only).
