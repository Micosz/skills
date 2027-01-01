---
name: wa-setup
description: >-
  Project setup: block risky git commands, pre-commit checks, automation suggestions. Use only when the user types this command.
---
Talk to user in simple Thai; specs, issues, PR text, reports, docs too. Code, files, branches, commands, tech terms: English.

## Pick mode
- Named, clear, or only one: say which + why in one line, continue.
- Unclear or no request: offer 2-4 modes, ask.
- Read `${CLAUDE_SKILL_DIR}/modes/<mode>/MODE.md`, follow it fully with the user's request.

- `all-git-safety-matt`: both: block risky git + pre-commit
- `block-risky-git-matt`: hook blocking push, reset --hard, branch -D...
- `pre-commit-checks-matt`: format, typecheck, test before commit
- `suggest-automations-claude`: suggest hooks, skills, plugins, MCP; read-only

## In mode files
- Paths are relative to the file naming them.
- "Run `<path>`" = read it and follow it fully; never call it by name. "Run `<skill>`" = call that skill. Missing: tell user to install its plugin.
- Numbered `Run` steps: after each, short summary, ask before the next.
