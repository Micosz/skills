Find **deepening** refactors: shallow modules -> deep ones, for testability and AI navigation.
Run `~/.gemini/config/plugins/wa/vendors/mattpocock/codebase-design/SKILL.md`; use its terms exactly (module, interface, depth, seam, adapter, leverage, locality), never component/service/API/boundary. Domain names from `GLOSSARY.md`; don't reopen `docs/adr/` decisions.

1. **Explore**. User's direction wins; else find hot spots in `git log --oneline`; scattered = wider. Read glossary + ADRs. Fresh subagent walks the code for friction: concept spread over many small modules; interface as complex as implementation; functions split only for tests while bugs sit in the calls; leaks across seams; untested or hard to test. **Deletion test**: would deleting it concentrate complexity (good) or just move it?
2. **Report**: read `HTML-REPORT.md`; write `<tmpdir>/architecture-review-<timestamp>.html` (`$TMPDIR`, `/tmp`, `%TEMP%`), open it, give the full path. Per candidate: files, problem, solution, benefits (locality, leverage, tests), before/after diagram, strength (`Strong`, `Worth exploring`, `Speculative`). End with the top pick + why. ADR conflict: only if worth reopening, marked. No interfaces yet. Ask which to explore.
3. **Grill** the pick: run `~/.gemini/config/plugins/wa/vendors/mattpocock/grilling/SKILL.md` + `~/.gemini/config/plugins/wa/vendors/mattpocock/domain-modeling/SKILL.md`: constraints, dependencies, module shape, behind the seam, surviving tests. As decisions land:
   - new or sharper term: update `GLOSSARY.md` (create if needed)
   - rejected for a lasting reason: offer an ADR
   - alternative interfaces: `~/.gemini/config/plugins/wa/vendors/mattpocock/codebase-design/SKILL.md`, design-it-twice
