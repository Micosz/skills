---
name: wa-arch
description: >-
  System design: design docs with AI review (EGM), code structure improvements, draw.io system/AWS diagrams. Use only when the user types this command.
---
Talk to user in simple Thai; specs, issues, PR text, reports, docs too. Code, files, branches, commands, tech terms: English.

## Pick mode
- Named, clear, or only one: say which + why in one line, continue.
- Unclear or no request: offer 2-4 modes, ask.
- Read `${CLAUDE_SKILL_DIR}/modes/<mode>/MODE.md`, follow it fully with the user's request.

- `auto-review-loop-egm`: EGM: auto review-and-fix loop on a design doc (many tokens)
- `design-doc-egm`: full EGM: ideas, design doc, fresh-AI review, fixes; resumes
- `draw-architecture-my`: draw/edit system or AWS diagram in draw.io
- `improve-code-structure-matt`: find structure problems, report, tickets
- `quick-check-egm`: short EGM for small specs, refactors, bug fixes

## In mode files
- Paths are relative to the file naming them.
- "Run `<path>`" = read it and follow it fully; never call it by name. "Run `<skill>`" = call that skill. Missing: tell user to install its plugin.
- Numbered `Run` steps: after each, short summary, ask before the next.
