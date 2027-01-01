# Agent brief
Comment posted at `ready-for-agent`. It is the contract; the original thread is context. Issue = build it; PR = what is left to do on the diff.
- **Durable**: may wait weeks. Name interfaces, types, signatures, config shapes, behavior. No file paths, line numbers, or assumed structure.
- **What, not how**: "`SkillConfig` accepts optional `schedule: CronExpression`", not "add a field on line 42".
- **Testable criteria**, each checkable alone: "`gh issue list --label needs-triage` returns classified issues", not "works correctly".
- **Explicit out of scope.**

```markdown
## Agent Brief
**Category:** bug / enhancement
**Summary:** one line
**Current behavior:** what happens now (PR: state of the diff + gaps)
**Desired behavior:** result, with edge cases and errors
**Key interfaces:**
- `TypeName`/`fn()`/config: what changes and why
**Acceptance criteria:**
- [ ] specific, testable
**Out of scope:**
- what not to touch
```
