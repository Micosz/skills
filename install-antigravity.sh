#!/usr/bin/env bash
# Install Micosz's wa- skills plugin into this computer's Gemini Antigravity (~/.gemini/config/plugins/wa).
# Safe to run again: refreshes the wa plugin globally across all workspaces.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
TARGET="$HOME/.gemini/config/plugins/wa"

mkdir -p "$HOME/.gemini/config/plugins"
rm -rf "$TARGET"
cp -R "$HERE/antigravity" "$TARGET"

echo "== ติดตั้งปลั๊กอิน wa สำหรับ Gemini Antigravity เรียบร้อยแล้ว"
echo "  ตำแหน่ง: $TARGET"
[ -f "$TARGET/rules/AGENTS.md" ] && echo "  กฎส่วนตัว: $TARGET/rules/AGENTS.md"
ls "$TARGET/skills" | grep '^wa-' | sed 's/^/  \//'
echo
echo "ใช้งานได้กับทุกโปรเจกต์ทันที พิมพ์ /wa-help หรือ wa-help ในช่องแชตได้เลย"
echo "หมายเหตุ: โหมดรายงาน Word ไทยต้องมี Python (python-docx, lxml) และ Node ตอนใช้งาน Agent จะเตรียมให้เอง"
