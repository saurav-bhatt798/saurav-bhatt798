#!/usr/bin/env python3
"""Writes docs/preview.html: every SVG shown on GitHub-light and GitHub-dark backgrounds (open locally in a browser)."""
import glob, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
files = sorted(glob.glob('assets/**/*.svg', recursive=True))
cells = ''.join(f'<figure><figcaption>{f}</figcaption><div class="l"><img src="../{f}" alt="{f}"></div><div class="d"><img src="../{f}" alt="{f}"></div></figure>' for f in files)
open('docs/preview.html', 'w', encoding='utf-8').write(f'''<!doctype html><meta charset="utf-8"><title>Grand Line asset preview</title>
<style>body{{font:14px system-ui;margin:20px;background:#888}}figure{{margin:0 0 28px}}figcaption{{font-weight:600;margin-bottom:6px}}
.l,.d{{padding:14px;display:inline-block;vertical-align:top;max-width:46%}}.l{{background:#fff}}.d{{background:#0d1117}}img{{max-width:100%;height:auto}}</style>
<h1>Asset preview: GitHub light (left) and dark (right)</h1>{cells}''')
print('docs/preview.html written')
