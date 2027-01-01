# `.out-of-scope/`
Records rejected **enhancements** (issues and PRs) so the reason survives and repeats are caught. Never for bugs or already-built features.
- One file per concept, kebab-case (`dark-mode.md`): `# Concept`, decision, `## Why this is out of scope`, `## Prior requests` (`- #42: "title"`). Readable prose; code if useful.
- Reason is substantive and durable: scope, technical limit, strategy. "Too busy" is a deferral, not a rejection.
- **Triage**: read all; match by concept ("night theme" = `dark-mode.md`). Match: show maintainer the earlier reason, ask if it holds. Confirm = add to Prior requests, close. Reconsider = update/delete file, triage normally. Distinct = triage normally.
- **Reject**: append to matching file or create one, comment with reason + file, close as `wontfix`.
- Mind changed: delete the file; leave old issues closed.
