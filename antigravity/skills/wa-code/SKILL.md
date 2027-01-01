---
name: wa-code
description: >-
  Code issues or a spec into a PR, fix bugs, review plans or code end to end. Use when the user types `/wa-code` or `wa-code`.
---
Talk to user in simple Thai; specs, issues, PR text, reports, docs too. Code, files, branches, commands, tech terms: English.

- Review only: `review-end-to-end-my`; branch/PR rules below don't apply.
- Before every PR run `modes/review-end-to-end-my/MODE.md` once per diff (in place of any code-review step); recheck only later fixes.
- Branch first; "current branch" = that branch, never main. 1 issue = 1 branch = 1 PR with `Closes #N`; several issues: one PR at a time. `spec-to-pr-parallel-matt`: one PR closing all.
- Small working commits, no force push.
- Open PR, then stop. Never approve or merge. User orders merge: `gh pr merge --squash --delete-branch`.

## Pick mode
- Named, clear, or only one: say which + why in one line, continue.
- Unclear or no request: offer 2-4 modes, ask.
- Read `~/.gemini/config/plugins/wa/skills/wa-code/modes/<mode>/MODE.md`, follow it fully with the user's request.

- `find-fix-bug-to-pr-matt`: diagnose, fix, regression test, PR
- `issues-to-pr-matt`: default: issue/spec, TDD, review, PR
- `issues-to-pr-secure-check-matt`: same + security review
- `issues-to-pr-with-setup-guide-matt`: same + wizard for manual steps (API keys etc.)
- `review-end-to-end-my`: review a plan/diff/PR, read-only
- `spec-to-pr-parallel-matt`: whole spec with parallel subagents, 1 PR
- `ts-tests-to-shoehorn-matt`: replace `as` in TS tests with shoehorn

## In mode files
- Paths are relative to the file naming them.
- "Run `<path>`" = read it and follow it fully; never call it by name. "Run `<skill>`" = call that skill. Missing: say so.
- Numbered `Run` steps: after each, short summary, ask before the next.
- Subagents: `invoke_subagent`, `TypeName: "self"` (`"research"` for read-only).
