#!/usr/bin/env python3
from pathlib import Path
import json, re, sys
ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT/'plugins'/'academic-paper-one-stop-plugin'
errors=[]
required=[ROOT/'README.md',ROOT/'CODEX_INSTALL.md',ROOT/'GITHUB_UPLOAD.md',ROOT/'.agents/plugins/marketplace.json',PLUGIN/'.codex-plugin/plugin.json']
for p in required:
    if not p.is_file(): errors.append(f'Missing: {p.relative_to(ROOT)}')
name_re=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
for skill in (PLUGIN/'skills').iterdir():
    if not skill.is_dir(): continue
    sm=skill/'SKILL.md'
    oy=skill/'agents'/'openai.yaml'
    if not sm.is_file(): errors.append(f'Missing SKILL.md: {skill.name}'); continue
    if not oy.is_file(): errors.append(f'Missing agents/openai.yaml: {skill.name}')
    text=sm.read_text(encoding='utf-8')
    m=re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m: errors.append(f'Invalid frontmatter: {skill.name}'); continue
    fm=m.group(1)
    nm=re.search(r'^name:\s*(.+)$', fm, re.M)
    if not nm: errors.append(f'Missing name: {skill.name}'); continue
    name=nm.group(1).strip()
    if name != skill.name: errors.append(f'Name/folder mismatch: {skill.name} vs {name}')
    if len(name)>64 or not name_re.match(name): errors.append(f'Invalid skill name: {name}')
    if not re.search(r'^description:\s*\S+', fm, re.M): errors.append(f'Missing description: {skill.name}')
    if 'display_name:' not in oy.read_text(encoding='utf-8'): errors.append(f'Missing Chinese display_name: {skill.name}')
for jf in [ROOT/'.agents/plugins/marketplace.json',PLUGIN/'.codex-plugin/plugin.json',ROOT/'manifest.json']:
    try: json.loads(jf.read_text(encoding='utf-8'))
    except Exception as e: errors.append(f'Invalid JSON {jf.relative_to(ROOT)}: {e}')
link_re=re.compile(r'\[[^\]]+\]\(([^)]+)\)')
for md in ROOT.rglob('*.md'):
    txt=md.read_text(encoding='utf-8')
    for target in link_re.findall(txt):
        if target.startswith(('http://','https://','#','mailto:','<')): continue
        target=target.split('#',1)[0]
        if not target: continue
        p=(md.parent/target).resolve()
        try: p.relative_to(ROOT.resolve())
        except ValueError: errors.append(f'Link escapes repo: {md.relative_to(ROOT)} -> {target}'); continue
        if not p.exists(): errors.append(f'Broken link: {md.relative_to(ROOT)} -> {target}')
if errors:
    print('Validation failed:')
    for e in errors: print(' -',e)
    sys.exit(1)
print(f'Validation passed. Skills: {len(list((PLUGIN/"skills").iterdir()))}; Markdown: {len(list(ROOT.rglob("*.md")))}')
