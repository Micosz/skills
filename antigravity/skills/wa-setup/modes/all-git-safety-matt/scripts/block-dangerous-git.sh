#!/usr/bin/env python3
import json
import re
import sys

try:
    payload = json.load(sys.stdin)
except Exception:
    print(json.dumps({"decision": "allow"}))
    sys.exit(0)

args = (payload.get("toolCall") or {}).get("args") or {}
cmd = args.get("CommandLine") or (payload.get("tool_input") or {}).get("command") or ""

patterns = [
    (r"\bgit\s+push\b", "git push"),
    (r"\bgit\s+reset\s+--hard\b", "git reset --hard"),
    (r"\bgit\s+clean\s+-[a-zA-Z]*f", "git clean -f"),
    (r"\bgit\s+branch\s+-D\b", "git branch -D"),
    (r"\bgit\s+checkout\s+\.(?:\s|$)", "git checkout ."),
    (r"\bgit\s+restore\s+\.(?:\s|$)", "git restore ."),
]

for regex, label in patterns:
    if re.search(regex, cmd):
        print(json.dumps({
            "decision": "deny",
            "reason": f"BLOCKED by git guardrails hook: '{cmd}' matches restricted command '{label}'. Ask the user to run it manually if intended."
        }))
        sys.exit(0)

print(json.dumps({"decision": "allow"}))
