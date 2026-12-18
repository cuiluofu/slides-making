#!/usr/bin/env bash
# 用法：bash build_slides.sh talks/2026-12-ai-wish
set -euo pipefail
cd "$(dirname "$0")"
D="${1:?用法：bash build_slides.sh talks/<目录>}"
command -v npx >/dev/null || { echo "没有 npx：改用 VS Code，Ctrl+Shift+P → Marp: Export Slide Deck → HTML"; exit 1; }
npx -y @marp-team/marp-cli@latest --no-stdin "$D/slides.md" --theme-set themes/qdu.css --html -o "$D/slides.html"
echo "生成：$D/slides.html"
xdg-open "$D/slides.html" >/dev/null 2>&1 &
