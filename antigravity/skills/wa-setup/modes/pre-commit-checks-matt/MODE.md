<!-- mattpocock/skills, MIT: LICENSE-mattpocock -->

# Pre-commit checks
1. Package manager from lockfile (npm/pnpm/yarn/bun; default npm).
2. Dev deps: `husky lint-staged prettier`.
3. `npx husky init` (adds `prepare: "husky"`).
4. `.husky/pre-commit`, no shebang: `npx lint-staged`, `npm run typecheck`, `npm run test`, one per line. Use detected manager; omit missing scripts and tell user.
5. `.lintstagedrc`: `{"*": "prettier --ignore-unknown --write"}`
6. No Prettier config: `.prettierrc` = `{"useTabs":false,"tabWidth":2,"printWidth":80,"singleQuote":false,"trailingComma":"es5","semi":true,"arrowParens":"always"}`
7. Verify: hook executable, files and `prepare` exist, `npx lint-staged` works.
8. Commit changed files: `Add pre-commit hooks (husky + lint-staged + prettier)`. This also tests the hook.
