Retrospective: suggest improvements to the agent's **environment**.
1. Run `~/.gemini/config/plugins/wa/vendors/mattpocock/writing-for-agents/SKILL.md`.
2. Read the session's primary sources (logs on this machine). Default: current session.
3. Find candidates:
   - **Navigation**: slow to find files? hidden dependencies? add a pointer.
   - **Automated checks**: could lint/types/tests have caught the mistake? Read the repo's own check scripts + CI first; an unwired or broken check is the finding. No pre-commit and no CI running checks is itself a finding.
   - **Coding standards**: reviewer missed something? Mechanical rule (syntax, banned API, import, location): build the cheapest deterministic check, not a written rule. `CODING_STANDARDS.md` only for judgement calls.
   - **Global AGENTS.md**: too big? move to standards or checks.
   - **Tool economy**: expensive calls, token-heavy CLI/MCP.
   - **No-ops**: instructions that change nothing.
   - **Information access**: missing logs, read-only service access.
4. Present by severity.

Implementer has the most context pressure; the reviewer only reads a diff, so standards belong to review.
`CLAUDE.md`/`AGENTS.md`: always loaded, keep to pointers. `CODING_STANDARDS.md`: read at review; over 1,000 lines, point to docs. Docs: reuse first. Skills: for docs (description is loaded) or user commands.
