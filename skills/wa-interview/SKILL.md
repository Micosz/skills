---
name: wa-interview
description: >-
  Talk only: interview the user until an idea is clear. No spec, issues or code. Use only when the user types this command.
---
Talk to user in simple Thai; specs, issues, PR text, reports, docs too. Code, files, branches, commands, tech terms: English.

- Talk only: no code, spec or issues. Allowed files: glossary/ADRs in `with-glossary-matt`, the questionnaire.
- End: summarize decisions; to continue, suggest `/wa-plan`.
- No mode given: `until-plan-clear-matt`.

## Pick mode
- Named, clear, or only one: say which + why in one line, continue.
- Unclear or no request: offer 2-4 modes, ask.
- Read `${CLAUDE_SKILL_DIR}/modes/<mode>/MODE.md`, follow it fully with the user's request.

- `decide-then-questionnaire-matt`: interview, then a questionnaire for someone who knows the rest
- `until-plan-clear-matt`: default: interview until the plan is clear
- `with-glossary-matt`: interview + record terms in GLOSSARY.md and ADRs

## In mode files
- Paths are relative to the file naming them.
- "Run `<path>`" = read it and follow it fully; never call it by name. "Run `<skill>`" = call that skill. Missing: tell user to install its plugin.
- Numbered `Run` steps: after each, short summary, ask before the next.
