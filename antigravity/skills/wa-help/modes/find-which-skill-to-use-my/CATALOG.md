# wa- commands

## /wa-help
Unsure which wa- command to use: recommends one for the task.
- `find-which-skill-to-use-my`: recommend a command

## /wa-interview
Talk only: interview the user until an idea is clear. No spec, issues or code.
- `decide-then-questionnaire-matt`: interview, then a questionnaire for someone who knows the rest
- `until-plan-clear-matt`: default: interview until the plan is clear
- `with-glossary-matt`: interview + record terms in GLOSSARY.md and ADRs

## /wa-plan
Plan features: interview, spec, issues; research first, prototype, triage, split big projects.
- `feature-to-spec-and-issues-matt`: default for a feature: interview, spec, issues
- `sort-new-issues-matt`: triage incoming issues, split into tickets
- `spec-issues-plus-glossary-matt`: same as feature + glossary and ADRs
- `split-big-project-matt`: too big for one session: decision map, then issues
- `topic-then-spec-matt`: unfamiliar topic: research, interview, spec
- `try-idea-prototype-matt`: unsure design: interview, throwaway prototype

## /wa-arch
System design: design docs with AI review (EGM), code structure improvements, draw.io system/AWS diagrams.
- `auto-review-loop-egm`: EGM: auto review-and-fix loop on a design doc (many tokens)
- `design-doc-egm`: full EGM: ideas, design doc, fresh-AI review, fixes; resumes
- `draw-architecture-my`: draw/edit system or AWS diagram in draw.io
- `improve-code-structure-matt`: find structure problems, report, tickets
- `quick-check-egm`: short EGM for small specs, refactors, bug fixes

## /wa-ui
Web UI: wow 3D/scroll pages (default), clean pages, fix, rebuild or score pages (Hallmark, Unslop), line art that follows the mouse (Hairline).
- `fix-ai-look-unslop`: fix a page that looks AI-made, no rebuild
- `fix-page-full-flow-my`: Unslop fix, then optional Hairline art
- `line-art-from-idea-hairline`: interactive isometric line art from an idea
- `line-art-from-svg-hairline`: interactive line art from an SVG
- `new-page-full-flow-my`: clean new page + optional Hairline + audit
- `new-page-hallmark`: clean new page
- `new-page-wow-my`: default: 3D, scroll animation, wow
- `rebuild-page-hallmark`: redesign a whole page, keep content and brand
- `score-page-hallmark`: audit a page, report only

## /wa-code
Code issues or a spec into a PR, fix bugs, review plans or code end to end.
- `find-fix-bug-to-pr-matt`: diagnose, fix, regression test, PR
- `issues-to-pr-matt`: default: issue/spec, TDD, review, PR
- `issues-to-pr-secure-check-matt`: same + security review
- `issues-to-pr-with-setup-guide-matt`: same + wizard for manual steps (API keys etc.)
- `review-end-to-end-my`: review a plan/diff/PR, read-only
- `spec-to-pr-parallel-matt`: whole spec with parallel subagents, 1 PR
- `ts-tests-to-shoehorn-matt`: replace `as` in TS tests with shoehorn

## /wa-optimize
Optimize a project: faster/smaller, remove dead code, security check of risky folders, tidy folders. Asks once first.

## /wa-docs
Docs: Thai Word reports, folder READMEs, check docs against code, handoff and retro.
- `check-docs-match-code-egm`: report where design docs and code differ
- `handoff-and-retro-matt`: handoff doc for the next session + retrospective
- `thai-word-report-my`: Thai report as Word .docx
- `write-folder-readmes-egm`: README.md for every folder in a chosen area

## /wa-learn
Teach the user a topic, or make coding exercises.
- `make-exercises-matt`: exercise folders with problems, solutions, explainers
- `teach-me-a-topic-matt`: teach over many sessions

## /wa-setup
Project setup: block risky git commands, pre-commit checks, automation suggestions.
- `all-git-safety-matt`: both: block risky git + pre-commit
- `block-risky-git-matt`: hook blocking push, reset --hard, branch -D...
- `pre-commit-checks-matt`: format, typecheck, test before commit
- `suggest-automations-claude`: suggest hooks, skills, plugins, MCP; read-only

Not wa-: Ponytail (`/ponytail:ponytail-review` etc.) runs by itself every session.
