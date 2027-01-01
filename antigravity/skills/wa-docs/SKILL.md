---
name: wa-docs
description: >-
  Docs: Thai Word reports, folder READMEs, check docs against code, handoff and retro. Use when the user types `/wa-docs` or `wa-docs`.
---
Talk to user in simple Thai; specs, issues, PR text, reports, docs too. Code, files, branches, commands, tech terms: English.

## Pick mode
- Named, clear, or only one: say which + why in one line, continue.
- Unclear or no request: offer 2-4 modes, ask.
- Read `~/.gemini/config/plugins/wa/skills/wa-docs/modes/<mode>/MODE.md`, follow it fully with the user's request.

- `check-docs-match-code-egm`: report where design docs and code differ
- `handoff-and-retro-matt`: handoff doc for the next session + retrospective
- `thai-word-report-my`: Thai report as Word .docx
- `write-folder-readmes-egm`: README.md for every folder in a chosen area

## In mode files
- Paths are relative to the file naming them.
- "Run `<path>`" = read it and follow it fully; never call it by name. "Run `<skill>`" = call that skill. Missing: say so.
- Numbered `Run` steps: after each, short summary, ask before the next.
- Subagents: `invoke_subagent`, `TypeName: "self"` (`"research"` for read-only).
