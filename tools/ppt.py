#!/usr/bin/env python3
"""汇报幻灯片小工具，只用标准库，Windows / macOS / Linux 通用。

  python tools/ppt.py new  <名字>      新建 talks/<名字>/（从模板复制 index.md）
  python tools/ppt.py pack <目录>      打包 AGENTS.md + RULES.md + index.md 给 AI
  python tools/ppt.py fetch <目录>     下载 slides.md 里的网图到 img/，并改成本地路径

<目录> 可以写 talks/2026-11-rpc，也可以只写 2026-11-rpc。
"""
import argparse
import hashlib
import mimetypes
import re
import shutil
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (ppt-sop)"
IMG_RE = re.compile(r"!\[[^\]]*\]\((https?://[^)\s]+)\)")

try:  # Windows 控制台输出中文
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def talk_dir(arg: str) -> Path:
    for p in (Path(arg), ROOT / "talks" / arg):
        if (p / "index.md").is_file():
            return p.resolve()
    sys.exit(f"找不到汇报目录（需含 index.md）：{arg}")


def cmd_new(a):
    d = ROOT / "talks" / a.name
    if d.exists():
        sys.exit(f"已存在：{d}")
    (d / "img").mkdir(parents=True)
    (d / "figs").mkdir()
    shutil.copy(ROOT / "template" / "index.md", d / "index.md")
    print(f"已创建 {d.relative_to(ROOT)}：写 index.md；论文放 paper.pdf；截图放 figs/")


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def cmd_pack(a):
    d = talk_dir(a.talk)
    figs = sorted(f.name for f in (d / "figs").glob("*")) if (d / "figs").is_dir() else []
    imgs = sorted(f.name for f in (d / "img").glob("*")) if (d / "img").is_dir() else []
    has_pdf = (d / "paper.pdf").is_file()
    parts = [
        "# 打包给 AI 的材料",
        f"汇报目录：talks/{d.name}",
        f"paper.pdf：{'有，请另外上传' if has_pdf else '没有'}",
        f"figs/：{', '.join(figs) or '（空）'}",
        f"img/：{', '.join(imgs) or '（空）'}",
        "\n=== AGENTS.md ===\n" + read(ROOT / "AGENTS.md"),
        "\n=== RULES.md ===\n" + read(ROOT / "RULES.md"),
        "\n=== index.md ===\n" + read(d / "index.md"),
    ]
    out = d / "_pack.md"
    out.write_text("\n".join(parts), encoding="utf-8")
    print(f"已生成 {out.relative_to(ROOT)}，上传给 AI" + ("，并附上 paper.pdf" if has_pdf else ""))


def local_name(url: str, content_type: str) -> str:
    name = Path(urllib.parse.urlparse(url).path).name or "image"
    if not Path(name).suffix:
        name += mimetypes.guess_extension(content_type) or ".img"
    return f"{hashlib.sha1(url.encode()).hexdigest()[:8]}-{name}"


def cmd_fetch(a):
    d = talk_dir(a.talk)
    s = d / "slides.md"
    if not s.is_file():
        sys.exit(f"没有 {s.relative_to(ROOT)}")
    text = read(s)
    urls = sorted(set(IMG_RE.findall(text)))
    if not urls:
        print("没有需要下载的网图")
        return
    (d / "img").mkdir(exist_ok=True)
    fails = 0
    for url in urls:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                data, ctype = r.read(), r.headers.get_content_type()
            name = local_name(url, ctype)
            (d / "img" / name).write_bytes(data)
            text = text.replace(f"]({url})", f"](img/{name})")
            print(f"OK   img/{name}")
        except Exception as e:
            fails += 1
            print(f"FAIL {url}（{e}）—— 保留网络链接，请换图源或改占位符")
    s.write_text(text, encoding="utf-8")
    sys.exit(1 if fails else 0)


def main():
    ap = argparse.ArgumentParser(description="汇报幻灯片小工具")
    sub = ap.add_subparsers(required=True)
    p = sub.add_parser("new", help="新建汇报目录"); p.add_argument("name"); p.set_defaults(f=cmd_new)
    p = sub.add_parser("pack", help="打包给 AI"); p.add_argument("talk"); p.set_defaults(f=cmd_pack)
    p = sub.add_parser("fetch", help="下载网图"); p.add_argument("talk"); p.set_defaults(f=cmd_fetch)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
