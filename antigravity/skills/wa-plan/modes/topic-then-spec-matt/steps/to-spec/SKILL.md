Turn the conversation + code knowledge into a spec. No interview; synthesize. Tracker or labels unknown: read `~/.gemini/config/plugins/wa/vendors/mattpocock/setup-matt-pocock-skills/SKILL.md` or default to local markdown.
1. Explore the repo if not done. Use glossary terms, respect ADRs.
2. Pick test seams: existing over new, highest possible, fewest (ideal 1). Confirm with user.
3. Write the spec, publish to the tracker with label `ready-for-agent`.

Sections:
- **Problem Statement**, **Solution**: user's view
- **User Stories**: long numbered list covering everything: `As an <actor>, I want <feature>, so that <benefit>`
- **Implementation Decisions**: modules, interfaces, clarifications, architecture, schema, API contracts, interactions. No file paths or code snippets (they go stale), except a prototype snippet that states a decision better than prose (state machine, reducer, schema, type): inline only the key part, note its origin.
- **Testing Decisions**: what a good test is (external behavior only), modules tested, prior art
- **Out of Scope**
- **Further Notes**
