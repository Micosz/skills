Implement a whole spec + tickets on one **integration branch**; close every ticket the tracker's way. Tracker or labels unknown: read `~/.gemini/config/plugins/wa/vendors/mattpocock/setup-matt-pocock-skills/SKILL.md` or default to local markdown.
Tickets are a task graph; the **frontier** = unblocked tickets. Delegate all hands-on work, debugging too, to fresh-context subagents, in background and parallel. Talk to them sparsely via pointers (spec, tickets, notes, commits).
1. Read spec + tickets, build the graph.
2. Optional: exploration subagent saves markdown notes outside the repo for the others.
3. Create the integration branch. PR wanted or tracker closes by PR: open a draft after the first merge in 5, closing spec + tickets.
4. One fresh implementer per ticket, own worktree + branch. It confirms its base is the integration branch (else resets onto it), runs `~/.gemini/config/plugins/wa/vendors/mattpocock/tdd/SKILL.md`, merges the integration tip before reporting done.
5. Each finish: a merger subagent merges it into the integration branch.
6. New frontier: start more implementers.
7. All done: run `../../../review-end-to-end-my/MODE.md` on the integration branch; one fresh implementer fixes all findings.
8. Draft PR: rewrite body (keep closing refs), comment the review report, mark ready. No PR: close tickets, report the branch.
9. Remove the worktrees.
