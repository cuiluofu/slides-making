#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
npx @marp-team/marp-cli@latest slides.md -o slides.html \
  --allow-local-files --theme-set ../../themes/qdu.css
python3 - <<'PY'
import re, pathlib
p = pathlib.Path("slides.html"); s = p.read_text()
s, n = re.subn(r'<a href="(?!#)', '<a target="_blank" rel="noopener" href="', s)
p.write_text(s); print(f"已改 {n} 个链接为新标签页打开")
PY
