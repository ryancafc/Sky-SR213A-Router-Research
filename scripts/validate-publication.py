#!/usr/bin/env python3
"""Validate this text-only publication; no network or router access."""
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'evidence/publication-checks.json'
ALLOWED_SUFFIXES = {'.md', '.json', '.py', '.sh'}
FORBIDDEN_PATTERNS = {
    'MAC-format identifier': re.compile(r'(?i)\b(?:[0-9a-f]{2}:){5}[0-9a-f]{2}\b'),
    'IPv4 address': re.compile(r'(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])'),
    'private key marker': re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    'common access token': re.compile(r'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16})\b'),
    'personal filesystem path': re.compile(r'/(?:var/)?home/[^\s/`"<>]+/'),
    'literal credential assignment': re.compile(r'(?i)\b(?:password|passwd|psk|access_token|refresh_token)\s*[:=]\s*[\'\"][^<\s\'\"]{6,}[\'\"]'),
}

def slug(text):
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    text = text.replace('`', '').lower().strip()
    return ''.join(c for c in text if c in ' -_' or unicodedata.category(c)[0] in 'LN').replace(' ', '-')

errors=[]
files=[]
texts={}
for path in sorted(ROOT.rglob('*')):
    if '.git' in path.relative_to(ROOT).parts:
        continue
    if path.is_symlink():
        errors.append({'file':str(path.relative_to(ROOT)),'error':'symlinks are not publication inputs'})
        continue
    if not path.is_file():
        continue
    rel=path.relative_to(ROOT).as_posix()
    if path.suffix not in ALLOWED_SUFFIXES:
        errors.append({'file':rel,'error':'file type is outside text allowlist'})
        continue
    try:
        text=path.read_text(encoding='utf-8')
    except UnicodeError:
        errors.append({'file':rel,'error':'not UTF-8 text'})
        continue
    if '\0' in text:
        errors.append({'file':rel,'error':'contains NUL'})
    files.append(path)
    texts[path]=text
    # Regex definitions in this validator are code, not user identifier values.
    if path != Path(__file__).resolve():
        for name,pattern in FORBIDDEN_PATTERNS.items():
            for line_number,line in enumerate(text.splitlines(),1):
                if pattern.search(line):
                    errors.append({'file':rel,'line':line_number,'error':name})
    if path.suffix=='.json':
        try:json.loads(text)
        except json.JSONDecodeError as error:errors.append({'file':rel,'error':str(error)})
    if path.suffix=='.py':
        try:ast.parse(text,filename=rel)
        except SyntaxError as error:errors.append({'file':rel,'error':str(error)})
    if path.suffix=='.sh':
        result=subprocess.run(['bash','-n',str(path)],capture_output=True,text=True)
        if result.returncode:errors.append({'file':rel,'error':result.stderr})

sources=json.loads((ROOT/'evidence/sources.json').read_text())['sources']
ids={source['id'] for source in sources}
if len(ids)!=len(sources):errors.append({'error':'duplicate source IDs'})
observations=json.loads((ROOT/'evidence/observations.json').read_text())['observations']
for observation in observations:
    if not observation.get('confidence') or not observation.get('scope'):
        errors.append({'observation':observation.get('id'),'error':'missing confidence/scope'})
    for source_id in observation.get('sources',[]):
        if source_id not in ids:errors.append({'observation':observation['id'],'error':'unknown source '+source_id})

link_count=0
for path,text in texts.items():
    if path.suffix!='.md':continue
    for source_id in re.findall(r'\bS\d{2}\b',text):
        if source_id not in ids:errors.append({'file':str(path.relative_to(ROOT)),'error':'unknown source '+source_id})
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',text):
        if target.startswith(('http://','https://','mailto:')):continue
        link_count+=1
        filename,_,anchor=target.partition('#')
        dest=(path.parent/filename).resolve() if filename else path
        if not dest.is_relative_to(ROOT) or not dest.is_file():
            errors.append({'file':str(path.relative_to(ROOT)),'error':'missing/escaping link','target':target})
        elif anchor and dest.suffix=='.md':
            headings={slug(line.lstrip('#').strip()) for line in dest.read_text().splitlines() if line.startswith('#')}
            if anchor.lower() not in headings:errors.append({'file':str(path.relative_to(ROOT)),'error':'missing heading anchor','target':target})

result={'status':'passed' if not errors else 'failed','date':'2026-11-28','files_checked':len(files),
        'source_records':len(sources),'observations_checked':len(observations),'local_links_checked':link_count,
        'allowed_formats':'UTF-8 Markdown, JSON, Python and shell scripts only',
        'checks':['relative links and explicit anchors','JSON parse','source IDs and observation confidence/scope','Python syntax','bash syntax','identifier/token/path patterns','text-only file allowlist'],
        'manual_review':'Original prose and sanitized metadata reviewed; no raw router payloads, firmware, vendor source archives or example configuration identifiers selected.',
        'limits':'No runtime target compatibility, firmware build/boot or router-network test; pattern scan does not prove arbitrary data is anonymous.',
        'errors':errors,
        'manifest_excluding_this_report':[{'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'size_bytes':p.stat().st_size} for p in files if p!=REPORT]}
REPORT.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({key:result[key] for key in ['status','files_checked','source_records','observations_checked','local_links_checked','errors']},indent=2))
sys.exit(1 if errors else 0)
