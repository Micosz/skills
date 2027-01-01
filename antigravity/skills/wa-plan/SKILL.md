---
name: wa-plan
description: >-
  Plan features: interview, spec, issues; research first, prototype, triage, split big projects. Use when the user types `/wa-plan` or `wa-plan`.
---
Talk to user in simple Thai; specs, issues, PR text, reports, docs too. Code, files, branches, commands, tech terms: English.

## Pick mode
- Named, clear, or only one: say which + why in one line, continue.
- Unclear or no request: offer 2-4 modes, ask.
- Read `~/.gemini/config/plugins/wa/skills/wa-plan/modes/<mode>/MODE.md`, follow it fully with the user's request.

- `feature-to-spec-and-issues-matt`: default for a feature: interview, spec, issues
- `sort-new-issues-matt`: triage incoming issues, split into tickets
- `spec-issues-plus-glossary-matt`: same as feature + glossary and ADRs
- `split-big-project-matt`: too big for one session: decision map, then issues
- `topic-then-spec-matt`: unfamiliar topic: research, interview, spec
- `try-idea-prototype-matt`: unsure design: interview, throwaway prototype

## In mode files
- Paths are relative to the file naming them.
- "Run `<path>`" = read it and follow it fully; never call it by name. "Run `<skill>`" = call that skill. Missing: say so.
- Numbered `Run` steps: after each, short summary, ask before the next.
- Subagents: `invoke_subagent`, `TypeName: "self"` (`"research"` for read-only).
