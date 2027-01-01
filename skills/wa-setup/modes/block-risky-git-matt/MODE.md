<!-- mattpocock/skills, MIT: LICENSE-mattpocock -->

# Git guardrails
PreToolUse hook blocking `git push` (all), `reset --hard`, `clean -f`, `branch -D`, `checkout .`, `restore .`.
1. Ask scope: project (`.claude/`) or all projects (`~/.claude/`).
2. Copy `scripts/block-dangerous-git.sh` to `<scope>/hooks/`, `chmod +x`.
3. Merge into `<scope>/settings.json`, keep other settings. Command path: project `"\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-git.sh"`, global `"~/.claude/hooks/block-dangerous-git.sh"`:
```json
{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"<path>"}]}]}}
```
4. Ask about adding/removing patterns; edit the copy.
5. Test: `echo '{"tool_input":{"command":"git push origin main"}}' | <script>` must exit 2 with BLOCKED on stderr.
