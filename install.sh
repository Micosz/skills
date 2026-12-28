#!/usr/bin/env bash
# Install Micosz's rules on this computer. Skills come from the claude.ai account, so they are not copied here.
# --terminal also installs the wa- skills and plugins locally, for the claude command in a terminal,
# which does not load account skills. In the desktop app that makes every skill show up twice.
# Safe to run again.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
export PATH="$HOME/.local/bin:$PATH"
echo "== ติดตั้งกฎส่วนตัวที่ ~/.claude/micosz.md"
mkdir -p "$HOME/.claude"
cp "$HERE/rules/micosz.md" "$HOME/.claude/micosz.md"
# Import from CLAUDE.md instead of replacing it, so this computer's own rules stay.
grep -qF '@micosz.md' "$HOME/.claude/CLAUDE.md" 2>/dev/null || printf '\n@micosz.md\n' >> "$HOME/.claude/CLAUDE.md"
echo "  ✓ CLAUDE.md เรียกใช้ micosz.md แล้ว"

if [ "${1:-}" != "--terminal" ]; then
  echo
  echo "เสร็จแล้ว เปิด session ใหม่ แล้วล็อกอินบัญชี Claude เดิมเพื่อใช้คำสั่ง wa-"
  exit 0
fi

command -v claude >/dev/null || { echo "ไม่เจอคำสั่ง claude ติดตั้ง Claude Code CLI ก่อน: https://docs.claude.com/en/docs/claude-code"; exit 1; }

echo "== เพิ่ม marketplace"
for m in mattpocock/skills DietrichGebert/ponytail heydamir/unslop google/elephant-goldfish-model Nutlope/hallmark; do
  claude plugin marketplace add "$m" >/dev/null 2>&1 && echo "  ✓ $m" || echo "  ! เพิ่ม $m ไม่ได้"
done

echo "== ติดตั้ง plugin"
for p in mattpocock-skills@mattpocock ponytail@ponytail unslop@heydamir egm@egm hallmark@hallmark; do
  claude plugin install "$p" 2>&1 | tail -1 || echo "  ! ติดตั้ง $p ไม่ได้"
done
claude plugin install claude-code-setup@anthropic-plugin-directory 2>/dev/null | tail -1 \
  || claude plugin install claude-code-setup@claude-plugins-official 2>&1 | tail -1 \
  || echo "  ! ติดตั้ง claude-code-setup ไม่ได้ ลองหาใน /plugin"

echo "== คัดลอกคำสั่ง wa- ไปที่ ~/.claude/skills"
mkdir -p "$HOME/.claude/skills"
rm -rf "$HOME/.claude/skills"/wa-*
cp -R "$HERE"/skills/wa-* "$HOME/.claude/skills/"
ls "$HOME/.claude/skills" | grep '^wa-' | sed 's/^/  \//'

echo
echo "เสร็จแล้ว เปิด session ใหม่ใน Claude Code แล้วพิมพ์ /wa-help"
echo "หมายเหตุ: โหมดรายงาน Word ไทยต้องมี Python (python-docx, lxml) และ Node ตอนใช้งาน Claude จะเตรียมให้เอง"
