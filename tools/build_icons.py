#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成站点图标子集样式 assets/icons.css。

做两件事：
1. 扫描 5 个页面里用到的 <i class="fa-solid|fa-regular|fa-brands fa-xxx">，
   映射到 Font Awesome CSS 中的码点；
2. 用 fontTools 对三个字体做子集，连同精简 CSS 以 base64 内嵌进 assets/icons.css。

新增图标后重新运行即可（依赖：pip install fonttools brotli）：
    python tools/build_icons.py
字体/样式源码取自 assets/fontawesome/（Font Awesome Free 6.5.2，仅构建时读取，页面不加载）。
"""
import base64
import collections
import json
import os
import re
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["index.html", "project.html", "experience.html", "contact.html", "bhm.html"]
FAMILIES = {
    "solid": {"src": "assets/fontawesome/webfonts/fa-solid-900.woff2", "name": "FA Subset Solid", "weight": 900},
    "regular": {"src": "assets/fontawesome/webfonts/fa-regular-400.woff2", "name": "FA Subset Regular", "weight": 400},
    "brands": {"src": "assets/fontawesome/webfonts/fa-brands-400.woff2", "name": "FA Subset Brands", "weight": 400},
}


def collect_icons():
    used = collections.defaultdict(set)
    for page in PAGES:
        html = open(os.path.join(ROOT, page), encoding="utf-8").read()
        for m in re.finditer(r"<i\b([^>]*)>", html):
            cm = re.search(r'class="([^"]*)"', m.group(1))
            if not cm:
                continue
            cls = cm.group(1).split()
            fam = "brands" if "fa-brands" in cls else ("regular" if "fa-regular" in cls else "solid")
            icons = [t for t in cls if t.startswith("fa-") and t not in ("fa-solid", "fa-regular", "fa-brands")]
            if len(icons) != 1:
                raise SystemExit("无法识别的图标 class: %r (%s)" % (cls, page))
            used[fam].add(icons[0][3:])
    return used


def codepoint_map():
    css = open(os.path.join(ROOT, "assets/fontawesome/css/all.min.css"), encoding="utf-8").read()
    cp = {}
    for m in re.finditer(r'([^{}]+)\{content:"\\([0-9a-fA-F]+)"\}', css):
        for name in re.findall(r"\.fa-([a-z0-9-]+):(?:before|after)", m.group(1)):
            cp[name] = m.group(2)
    return cp


def subset_font(family, unicodes, out):
    fam = FAMILIES[family]
    cmd = [
        "python", "-m", "fontTools.subset", os.path.join(ROOT, fam["src"]),
        "--unicodes=" + ",".join(sorted(set("U+" + u.upper() for u in unicodes))),
        "--flavor=woff2", "--output-file=" + out,
        "--no-hinting", "--desubroutinize", "--drop-tables+=DSIG",
    ]
    subprocess.run(cmd, check=True)
    return open(out, "rb").read()


def main():
    used = collect_icons()
    cp = codepoint_map()
    missing = [(f, i) for f, icons in used.items() for i in icons if i not in cp]
    if missing:
        raise SystemExit("Font Awesome CSS 中找不到这些图标: %s" % missing)

    lines = [
        "/*! Font Awesome Free 6.5.2 (subset to icons used on this site) | Icons: CC BY 4.0, Fonts: SIL OFL 1.1 | https://fontawesome.com/license/free */"
    ]
    tmp = tempfile.mkdtemp(prefix="icons-build-")
    for fam in ("solid", "regular", "brands"):
        if not used[fam]:
            continue
        f = FAMILIES[fam]
        data = subset_font(fam, [cp[i] for i in used[fam]], os.path.join(tmp, fam + ".woff2"))
        b64 = base64.b64encode(data).decode("ascii")
        print("%-7s %2d icons -> %d B woff2" % (fam, len(used[fam]), len(data)))
        lines.append(
            '@font-face{font-family:"%s";font-style:normal;font-weight:%d;font-display:block;src:url(data:font/woff2;base64,%s) format("woff2")}'
            % (f["name"], f["weight"], b64)
        )
    lines.append(
        ".fa-solid,.fa-regular,.fa-brands{display:inline-block;font-style:normal;font-variant:normal;line-height:1;"
        "text-rendering:auto;-moz-osx-font-smoothing:grayscale;-webkit-font-smoothing:antialiased}"
    )
    for fam in ("solid", "regular", "brands"):
        if not used[fam]:
            continue
        f = FAMILIES[fam]
        lines.append('.fa-%s{font-family:"%s";font-weight:%d}' % (fam, f["name"], f["weight"]))
    for fam in ("solid", "regular", "brands"):
        for icon in sorted(used[fam]):
            lines.append('.fa-%s:before{content:"\\%s"}' % (icon, cp[icon]))

    out_path = os.path.join(ROOT, "assets/icons.css")
    open(out_path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("written %s (%d B)" % (out_path, os.path.getsize(out_path)))


if __name__ == "__main__":
    main()
