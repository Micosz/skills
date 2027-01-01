<!-- mattpocock/skills, MIT: LICENSE-mattpocock -->

Create exercise folders that pass `pnpm ai-hero-cli internal lint`, then `git commit`.
- Section `exercises/XX-name/`, exercise `XX.YY-name/` inside; dash-case.
- Each exercise has 1+ of `problem/` (TODOs), `solution/`, `explainer/` (concepts, no TODOs). Stub default: `explainer/`.
- Each subfolder: non-empty `readme.md` (stub: `# Title` + description), no broken links. Code needs `main.ts` (>1 line); readme-only is fine.
- Lint also rejects `.gitkeep`, `speaker-notes.md`, `pnpm run exercise` in readmes, and no `problem/`, `explainer/` or `explainer.1/`.

Steps: parse plan (sections, exercises, variants), `mkdir -p`, stub readmes, lint, fix until pass.
Move/renumber: `git mv`, keep order, re-lint.
Example: "05.02 Short-term Memory (explainer + problem + solution)" -> `mkdir -p exercises/05-memory-skill-building/05.02-short-term-memory/{explainer,problem,solution}`, each readme `# Short-term Memory`.
