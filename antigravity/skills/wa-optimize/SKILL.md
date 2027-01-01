---
name: wa-optimize
description: >-
  Optimize a project: faster/smaller, remove dead code, security check of risky folders, tidy folders. Analyzes, asks once, then does it. Use when the user types `/wa-optimize` or `wa-optimize`.
---
Talk and write PR text/reports in simple Thai; code, files, branches, commands, tech terms in English.
Survey -> ask once -> do only what was chosen -> check -> report. No code or git here: say so.

## 1. Survey, no edits
Structure, language, framework, project rules, build/test commands. List features that must survive; check the build passes; note uncommitted work. Look for signs of A-C; score risky folders (3B).

## 2. Ask once
One multi-select message. Each option: recommended or not, short reason from this project, quota low/high.
- **A. Faster/smaller**: slow spots, memory, unused code
- **B. Security of risky folders**: name them + why
- **C. Tidy folders/files**: scattered, duplicate, hard to find; outline moves

Same message: fitting helper skills that exist here (names may have a prefix): `wa-arch` (before; tangled code, huge files), `ponytail-mode` (during; least code), `simplify` (after; many edits, duplicates), `run` (check; app runs here), `~/.gemini/config/plugins/wa/vendors/mattpocock/code-review/SKILL.md` (check; critical parts, few tests).
- User already said what: preselect it, ask only the unclear.
- "Just do it" or away: recommended low-quota items only; never move files.
- Ask again only if a feature would be lost, quota exceeds the estimate, unsure deletions, or overwriting an installed app.

## 3. Do
Order C, A, B. Always:
- Code may be rewritten or deleted; features, looks, animations all stay.
- Separate branch, project's + user's git rules, never touch uncommitted work.
- One commit per topic; build + test after each.
- Forks: only edit the project's own parts, keep folder layout.
- Nothing worth fixing: say so.

### A. Faster/smaller
Measure first, several runs, in a test copy, note the method: memory, CPU idle/active, startup, build size. Highest gain first:
- work nobody sees (rendering/animating while hidden or minimized)
- full redraw for a small change
- child processes, timers, listeners, connections never closed
- oversized images, endless caches
- polling where events exist
- unused files, code, images, packages: search everywhere incl. string and config names before deleting
- duplicates that truly get shorter and clearer merged

No gain and not simpler: revert.

### B. Security
Risk signs: reachable server/port; login, permission, tokens; external files/data; commands, files, links or DB fed by input; updaters that install.
1. Pick 1-3 riskiest folders, as narrow as possible.
2. Check each: SonarQube MCP if on, else read the files per `~/.gemini/config/plugins/wa/vendors/security-review/SKILL.md`. Say in the report which.
3. Whole project: leaked secrets, vulnerable packages (`npm audit` or equivalent).
4. Fix confirmed issues.

Never without asking: whole-project scan, higher level, over 3 folders, `attack-surface-analysis`. Public repo: no unfixed vulnerability details on GitHub, tell the user directly.

### C. Tidy
Priority: project rules > framework/build needs > language convention > general. Read official docs for the version in use first:
- React: by feature or type, max 3-4 levels https://legacy.reactjs.org/docs/faq-structure.html
- Next.js: https://nextjs.org/docs/app/getting-started/project-structure
- Python: `src/` or flat https://packaging.python.org/discussions/src-layout-vs-flat-layout/
- Go: start small, `internal/`, `cmd/` for several programs https://go.dev/doc/modules/layout
- Maven: https://maven.apache.org/guides/introduction/introduction-to-the-standard-directory-layout.html
- Others: search official docs

General: files edited together stay close; small = flat, many features = by feature; one style; root only README, LICENSE, config, required files; no empty or `misc` folders; no build output, cache, logs, real `.env` in git.
1. Show before/after tree + moves/deletes. **Always wait for OK.**
2. `git mv` in groups, commits separate from code edits.
3. Fix every old path (imports, project files, config, scripts, CI, README), search for leftovers.
4. Short tree in README.

Real secret in git: tell user to rotate it; history keeps it.

## 4. Check
Build, tests, chosen skills; fix real problems. `~/.gemini/config/plugins/wa/vendors/security-review/SKILL.md` (covers only the diff, doesn't replace B). A: remeasure the same way. Walk the feature list in the real app where possible.

## 5. Report
Open PR, then short: measured before/after only; changes per task; folders security-checked and not; skills used, untested, found but unfixed.
Ask before overwriting or closing the user's running app unless told; keep the old one until they confirm.
