Read-only: no branch, edit, commit or PR here. Inside a coding flow, hand findings back to implement to fix, then recheck same scope.
1. Get goal and base from request/issue/spec. Diff includes related new files. Plan: compare with current system. Goal missing something essential: ask precisely.
2. Is the problem real? Existing code or a smaller complete fix? Give alternatives + trade-offs.
3. Trace each behavior: entry, callers, conditions, state changes, result/side effects, including old code around the diff. Check caller contracts and project rules.
4. Try to break it by risk: empty, repeated, concurrent, fails midway. Do tests hit the real path or mock past the fault? Separate read from run.
5. Report by severity: file:line or plan section, trigger, impact, evidence, smallest fix. Nothing found: say what was checked and limits. Verdict + main reason: ship / fix first / redesign / drop.
