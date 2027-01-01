<!-- Adapted from mattpocock/skills (MIT, see LICENSE-mattpocock) -->
# Git guardrails
Antigravity PreToolUse hook blocking `git push` (all), `reset --hard`, `clean -f`, `branch -D`, `checkout .`, `restore .`.
1. Ask scope: project (`.agents/`) or all projects (`~/.gemini/config/`).
2. Copy `scripts/block-dangerous-git.sh` to `<scope>/hooks/`, `chmod +x`.
3. Merge into `<scope>/hooks.json`, keep other hooks:
```json
{"block-dangerous-git":{"PreToolUse":[{"matcher":"run_command","hooks":[{"type":"command","command":"./hooks/block-dangerous-git.sh"}]}]}}
```
4. Test: `echo '{"toolCall":{"name":"run_command","args":{"CommandLine":"git reset --hard"}}}' | <script>` must print `"decision": "deny"`, exit 0.
