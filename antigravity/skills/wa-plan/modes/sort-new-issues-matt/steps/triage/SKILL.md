Move issues through triage roles. External PRs too if the tracker config says so: a PR = issue + code, same roles. Resolve bare `#42` per config.
Read when needed: `AGENT-BRIEF.md` (writing briefs), `OUT-OF-SCOPE.md` (rejections).

**Roles**: exactly 1 category + 1 state each. Conflict: ask first. Real label names may differ; mapping unknown: read `~/.gemini/config/plugins/wa/vendors/mattpocock/setup-matt-pocock-skills/SKILL.md` or default to local markdown.
- Category: `bug`, `enhancement`
- State: `needs-triage`, `needs-info` (waiting on reporter), `ready-for-agent` (fully specified; PR: brief attached, agent continues the diff), `ready-for-human` (PR: ready to merge), `wontfix`
- Flow: unlabeled -> `needs-triage` -> any other; `needs-info` -> `needs-triage` on reply. Maintainer can override; question odd moves.

**Show what needs attention**: oldest first, counts + one line each: unlabeled; `needs-triage`; `needs-info` with reporter activity since last notes. Include external PRs only, tag `[PR]`/`[issue]`. A named PR is always triaged. Let maintainer pick.

**Triage one**
1. **Context**: read all (body, comments, labels, author, dates, diff) + prior notes; don't re-ask. Explore code with glossary + ADRs. Check (a) already built? search by concept, say where; (b) rejected before? `.out-of-scope/*.md`.
2. **Recommend** category + state, why, short code summary. Wait.
3. **Verify**: reproduce the bug / check out and test the PR. Report confirmed (code path), failed, or too little detail (`needs-info`).
4. **Grill if needed**: run `~/.gemini/config/plugins/wa/vendors/mattpocock/grilling/SKILL.md` + `~/.gemini/config/plugins/wa/vendors/mattpocock/domain-modeling/SKILL.md`; update `GLOSSARY.md`/ADRs as decisions land.
5. **Apply**:
   - `ready-for-agent`: post brief
   - `ready-for-human`: same + why not delegable
   - `needs-info`: `## Triage Notes`, **What we've established so far:** (all resolved points), **What we still need from you (@reporter):** specific questions
   - `wontfix`, close: already built = say where, no `.out-of-scope/`; bug = polite reason; enhancement = write `.out-of-scope/`, link it
   - `needs-triage`: label, optional progress note

**Direct order** ("move #42 to ready-for-agent"): confirm changes, act, skip grilling; `ready-for-agent` without grilling: ask if they want a brief.
**Resume**: read notes, check for answers, show updated picture.
