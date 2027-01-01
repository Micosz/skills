Plan work too big for one session as a shared **map** of decision tickets on the tracker; resolve them until the way to the **destination** (spec, decision, in-place change) is clear. Tracker or labels unknown: read `~/.gemini/config/plugins/wa/vendors/mattpocock/setup-matt-pocock-skills/SKILL.md` or default to local markdown. See its "Wayfinding operations"; none = local markdown.

**Plan, don't do.** Output decisions, not deliverables, unless the map's Notes say otherwise. Urge to build = map is done, hand off.
**Use names**: for humans call maps/tickets by title (linked), never bare ids.

## Map
One issue labelled `wayfinder:map`, tickets are child issues. An index: gist + link; detail lives only in the ticket. Open tickets are queried, not listed.
```markdown
## Destination
<1-2 lines>
## Notes
<domain; skills to use; preferences>
## Decisions so far
- [<closed ticket title>](link): <one-line gist>
## Not yet specified
<in-scope fog>
## Out of scope
<ruled-out work + why>
```

## Tickets
Body: `## Question` + the decision to resolve, sized to one 100K-token session. One label `wayfinder:<type>`, never triage labels. Answer goes in a comment; link assets.
- **Claim** first: assign to the driving dev. Unassigned = free.
- **Blocking**: native links, else body text. **Frontier** = open, unblocked, unclaimed.
- Types (HITL = needs the live human, never answer for them; AFK = agent alone):
  - `research` AFK: outside facts; subagent runs `~/.gemini/config/plugins/wa/vendors/mattpocock/research/SKILL.md`
  - `prototype` HITL: how it looks/behaves; run `~/.gemini/config/plugins/wa/vendors/mattpocock/prototype/SKILL.md`, link it
  - `grilling` HITL, default: run `~/.gemini/config/plugins/wa/vendors/mattpocock/grilling/SKILL.md` + `~/.gemini/config/plugins/wa/vendors/mattpocock/domain-modeling/SKILL.md`
  - `task` HITL/AFK: manual work that unblocks a decision (signup, access, moving data); agent does it or gives a precise checklist; record resulting facts

**Fog**: question sharp now (even if blocked) = ticket. Not sharp = "Not yet specified", loose, not pre-sliced. Resolving tickets turns fog into tickets.
**Out of scope**: beyond the destination. Close the ticket, one line + why there, not in Decisions. Returns only as a new effort.

## Chart (given a loose idea)
1. Name the destination: run grilling + domain-modeling.
2. Grill breadth-first for open decisions and first steps. No fog = no map needed; stop, ask how to proceed.
3. Create the map.
4. Create sharp tickets, then a second pass for blockers and cross-refs with real ids.
5. Each `research` ticket: fresh parallel subagent, findings on branch `research/<name>`, linked from the ticket; push, no PR.
6. Stop; resolve nothing by hand.

## Work (given a map, ticket optional)
Max 1 ticket per session, except research.
1. Load the map only.
2. Named ticket, else first in frontier. Claim.
3. Resolve by its label type. Fetch related tickets and Notes' skills as needed. In doubt: grilling + domain-modeling.
4. Comment the answer, close, add to Decisions so far.
5. Add new tickets, move cleared fog, rule out of scope, fix invalidated parts.

Others may edit the tracker at the same time.
