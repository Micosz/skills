---
name: wa-learn
description: >-
  Teach the user a topic, or make coding exercises. Use when the user types `/wa-learn` or `wa-learn`.
---
Talk to user in simple Thai; specs, issues, PR text, reports, docs too. Code, files, branches, commands, tech terms: English.

## Pick mode
- Named, clear, or only one: say which + why in one line, continue.
- Unclear or no request: offer 2-4 modes, ask.
- Read `~/.gemini/config/plugins/wa/skills/wa-learn/modes/<mode>/MODE.md`, follow it fully with the user's request.

- `make-exercises-matt`: exercise folders with problems, solutions, explainers
- `teach-me-a-topic-matt`: teach over many sessions

## In mode files
- Paths are relative to the file naming them.
- "Run `<path>`" = read it and follow it fully; never call it by name. "Run `<skill>`" = call that skill. Missing: say so.
- Numbered `Run` steps: after each, short summary, ask before the next.
- Subagents: `invoke_subagent`, `TypeName: "self"` (`"research"` for read-only).
