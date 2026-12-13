#!/usr/bin/env python3
"""Assemble a self-contained, non-commercial CC BY-NC-SA 4.0 adaptation."""
from pathlib import Path
import shutil, sys, re

upstream, dest = map(Path, sys.argv[1:3])
here = Path(__file__).resolve().parent
for name in ("src", "styles", "res"):
    shutil.copytree(upstream / name, dest / name, dirs_exist_ok=True)
shutil.copyfile(upstream / "license", dest / "license")
html = (upstream / "index.html").read_text(encoding="utf-8")
html = html.replace('<html lang="en">', '<html lang="zh-CN">')
html = html.replace("<title>Ordinal Pringles</title>", "<title>序数薯片 · Ordinal Pringles 中文版</title>")
html = html.replace("</head>", '    <link rel="stylesheet" href="styles/zh.css">\n    <script defer src="src/zh.js"></script>\n</head>', 1)
credit = '''<div class="centeredTexts" id="zhCredits" style="margin:1rem;color:#a8a8a8;font-size:.8rem">
    非官方简体中文汉化 · 原作者 <a href="https://github.com/FlamemasterNXF/ordinal-pringles" target="_blank" rel="noopener">FlamemasterNXF</a>
    · <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a>
    · <a href="guide.html" target="_blank" rel="noopener">中文玩法指南</a>
    · <a href="https://github.com/Anchen0823/OrdinalPringles-zh" target="_blank" rel="noopener">汉化源码</a>
</div>'''
html = html.replace('<div class="centeredTexts" id="versionText"', credit + '\n        <div class="centeredTexts" id="versionText"', 1)
(dest / "index.html").write_text(html, encoding="utf-8")
shutil.copyfile(here / "zh.js", dest / "src/zh.js")
shutil.copyfile(here / "zh.css", dest / "styles/zh.css")
shutil.copyfile(here / "guide.html", dest / "guide.html")
# Prevent a null first-launch save from being passed to Object.keys(null).
saving = dest / "src/data/saving.js"
s = saving.read_text(encoding="utf-8")
assert "if (savedata !== undefined) unpackSave(data, savedata)" in s
s = s.replace("if (savedata !== undefined) unpackSave(data, savedata)",
              "if (savedata !== null && savedata !== undefined) unpackSave(data, savedata)")
s = s.replace('if (typeof data === "object") {', 'if (data !== null && typeof data === "object") {', 1)
saving.write_text(s, encoding="utf-8")
# The stand-alone site does not need to send a Galaxy cloud handshake to itself.
cloud = dest / "src/data/cloud.js"
s = cloud.read_text(encoding="utf-8").replace("function initializeCloudSaving() {",
              "function initializeCloudSaving() {\n    if (window.top === window.self) return;")
cloud.write_text(s, encoding="utf-8")
(dest / ".nojekyll").touch()
# Verify every local stylesheet, script and favicon referenced by the page.
for resource in re.findall(r'(?:src|href)="((?:src|styles|res)/[^"]+)"', html):
    assert (dest / resource).is_file(), resource
print("Assembled all upstream source, styles, resources and Chinese localization.")
