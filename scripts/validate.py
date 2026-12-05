#!/usr/bin/env python3
"""Validates the profile: links, anchors, alt text, SVG safety/size, workflows. Exit 1 on any failure."""
import glob, os, re, sys, xml.dom.minidom as md
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.chdir(ROOT)
errors, warns = [], []
readme = open('README.md', encoding='utf-8').read()

# 1. local references exist
refs = re.findall(r'(?:src|srcset|href)="([^"]+)"', readme)
for r in refs:
    if r.startswith(('http://', 'https://', '#', 'mailto:')):
        continue
    if not os.path.exists(r):
        errors.append(f'missing file: {r}')

# 2. in-page anchors resolve
ids = set(re.findall(r'id="([^"]+)"', readme))
for a in {r[1:] for r in refs if r.startswith('#')}:
    if a not in ids:
        errors.append(f'anchor #{a} has no matching id')

# 3. every <img> has alt
for tag in re.findall(r'<img\b[^>]*>', readme):
    if 'alt=' not in tag:
        errors.append(f'img without alt: {tag[:80]}')

# 4. unused assets (info only)
used = {r for r in refs}
allsvg = glob.glob('assets/**/*.svg', recursive=True)
unused = [f for f in allsvg if f not in used]
if unused:
    warns.append(f'{len(unused)} asset(s) not referenced in README (fine if intentional): ' + ', '.join(sorted(unused))[:300])

# 5. SVG checks
total = 0
for f in allsvg:
    s = open(f, encoding='utf-8').read()
    total += len(s.encode())
    try:
        md.parseString(s)
    except Exception as e:
        errors.append(f'{f}: invalid XML ({e})')
    for bad in ('<script', 'foreignObject', 'onload=', 'javascript:'):
        if bad in s:
            errors.append(f'{f}: contains forbidden "{bad}" (GitHub strips/blocks it)')
    if re.search(r'(?:href|src)="https?://', s) or 'url(http' in s:
        errors.append(f'{f}: external resource reference (blocked by GitHub image proxy)')
    if os.path.getsize(f) > 150_000:
        warns.append(f'{f}: large SVG ({os.path.getsize(f)//1024} KB)')

# 6. workflows
for wf in glob.glob('.github/workflows/*.yml'):
    t = open(wf).read()
    if 'permissions: {}' not in t or 'contents: write' not in t:
        errors.append(f'{wf}: expected minimal permissions block')
    try:
        import yaml
        yaml.safe_load(t)
    except ImportError:
        pass
    except Exception as e:
        errors.append(f'{wf}: YAML error {e}')

print(f'README references checked: {len(refs)} | SVG files: {len(allsvg)} | total SVG weight: {total//1024} KB')
for w in warns: print('WARN ', w)
for e in errors: print('ERROR', e)
print('RESULT:', 'FAIL' if errors else 'PASS')
sys.exit(1 if errors else 0)
