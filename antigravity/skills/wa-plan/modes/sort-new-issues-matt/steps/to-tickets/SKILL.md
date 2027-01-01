Split a plan/spec/conversation into **tickets**: vertical slices, each naming what **blocks** it. Tracker or labels unknown: read `~/.gemini/config/plugins/wa/vendors/mattpocock/setup-matt-pocock-skills/SKILL.md` or default to local markdown.
1. **Context**: use the conversation; fetch any given ref fully with comments.
2. **Explore** if not done. Glossary terms, ADRs. Look for prefactoring: make the change easy, then make the easy change.
3. **Slice**: each is narrow but COMPLETE through all layers (schema, API, UI, tests), demoable alone, fits one fresh context. Prefactoring first. Set blockers.
   **Wide refactor** (one mechanical change breaking call sites everywhere): expand-contract. Add new form beside old; migrate in batches by package/folder, each blocked by expand, CI green; delete old, blocked by all batches. Batches can't stay green: shared integration branch + final integrate-and-verify ticket, green only there.
4. **Ask user**: numbered list of title, blocked by, what it delivers. Granularity right? Blockers right? Merge/split? Repeat until approved.
5. **Publish**, blockers first:
   - Local: one file per ticket `.scratch/<feature>/issues/<NN>-<slug>.md`, from `01`.
   - Real tracker: one issue per ticket, native blocking links if available, else "Blocked by". From an existing issue: make them sub-issues. Label `ready-for-agent` unless told otherwise.
   - Never close or edit the parent.

Work any ticket whose blockers are done.

Local file: `# <NN>: <Title>`, **What to build**, **Blocked by** (or "None (can start immediately)"), **Status:** ready-for-agent, `- [ ]` criteria.
Issue: `## Parent` (if any), `## What to build`, `## Acceptance criteria` (`- [ ]`), `## Blocked by` (omit if native).
What to build = end-to-end behavior from the user's view, not layer by layer. No file paths or code snippets (they go stale), except a prototype snippet that states a decision better than prose (state machine, reducer, schema, type): inline only the key part, note its origin.
