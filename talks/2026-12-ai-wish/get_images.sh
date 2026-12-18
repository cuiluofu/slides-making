#!/usr/bin/env bash
# 下载配图到 img/，下载失败的图会从 slides.md 里自动删掉（不会留空框）
cd "$(dirname "$0")"
F=https://commons.wikimedia.org/wiki/Special:FilePath
get() { [ -s "img/$1" ] && { echo "已有 img/$1"; return; }
  curl -fsSL -A "Mozilla/5.0 (ppt-sop slides)" --max-time 30 -o "img/$1" "$F/$2" && echo "OK   img/$1" || { rm -f "img/$1"; echo "FAIL img/$1"; }; }
get tesla.jpg     "Tesla_auto_bots.jpg?width=1200"
get ema.jpg       "Yushima_tenmangu_ema.jpg?width=1200"
get mco.jpg       "Mars_Climate_Orbiter_2.jpg?width=1200"
get dsky.jpg      "Apollo_Guidance_Computer_%28NASM%29.JPG?width=1200"
get waterfall.svg "Waterfall_model.svg"
get unix-pipe.svg "Pipeline.svg"
python3 - <<'PY'
import os, re
s = open("slides.md", encoding="utf-8").read()
lines = s.split("\n"); out = []; i = 0
while i < len(lines):
    m = re.fullmatch(r"!\[\]\((img/[^)]+)\)", lines[i])
    if not m: out.append(lines[i]); i += 1; continue
    group = []
    while i < len(lines) and re.fullmatch(r"!\[\]\((img/[^)]+)\)", lines[i]):
        group.append(lines[i]); i += 1
    caption = lines[i] if i < len(lines) and lines[i].strip() else None
    if caption is not None: i += 1
    keep = [g for g in group if os.path.exists(g[4:-1])]
    for g in group:
        if g not in keep: print("删掉缺失的图：", g[4:-1])
    if keep:
        out += keep
        if caption is not None: out.append(caption)
open("slides.md", "w", encoding="utf-8").write("\n".join(out))
PY
