#!/usr/bin/env python3
"""把 talks/<名>/slides.md 编译成同目录下的 slides.html。在仓库根目录运行：
    python3 tools/build.py 2026-12-ocean-cooling
    python3 tools/build.py            # 不给名字：编译最近改过的那一份
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TALKS = ROOT / "talks"
THEME = ROOT / "themes" / "qdu.css"


def pick(name):
    if name:
        d = TALKS / name
        if not (d / "slides.md").is_file():
            sys.exit(f"找不到 {d / 'slides.md'}")
        return d
    cands = [p.parent for p in TALKS.glob("*/slides.md")]
    if not cands:
        sys.exit("talks/ 下没有任何 slides.md")
    return max(cands, key=lambda d: (d / "slides.md").stat().st_mtime)


def marp_cmd():
    if shutil.which("marp"):
        return ["marp"]
    npx = shutil.which("npx")
    if npx:
        return [npx, "--yes", "@marp-team/marp-cli@latest"]
    sys.exit("没找到 marp 或 npx：先安装 Node.js（自带 npx）")


def main():
    d = pick(sys.argv[1] if len(sys.argv) > 1 else None)
    src, out = d / "slides.md", d / "slides.html"
    cmd = marp_cmd() + [str(src), "--theme-set", str(THEME), "--html", "-o", str(out)]
    print("编译", src.relative_to(ROOT), "→", out.relative_to(ROOT))
    r = subprocess.run(cmd, cwd=ROOT)
    if r.returncode:
        sys.exit(r.returncode)
    print("完成：", out)


if __name__ == "__main__":
    main()
