#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Validate GitHub-ready Ivy Cyber research files. No network access or dependencies."""
import sys, hashlib, re, urllib.parse
from pathlib import Path
root=Path(__file__).resolve().parents[1]
forbidden={'.apk','.xapk','.dex','.pcap','.pcapng','.har','.jks','.keystore','.p12','.pfx','.pem','.key'}
manifest=root/'SHA256SUMS.txt'
if not manifest.exists():sys.exit('Missing SHA256SUMS.txt')
issues=[];seen=set();tracked={}
for line in manifest.read_text('utf8').splitlines():
    if not line.strip():continue
    sha,sep,path=line.partition('  ')
    if not sep or not re.fullmatch('[0-9a-f]{64}',sha):issues.append('Bad checksum line: '+line[:100]);continue
    target=(root/path).resolve()
    if root.resolve() not in target.parents:issues.append('Unsafe path: '+path);continue
    if not target.is_file():issues.append('Missing file: '+path);continue
    if target.suffix.lower() in forbidden:issues.append('Prohibited extension: '+path)
    if path in seen:issues.append('Duplicate manifest path: '+path)
    seen.add(path);tracked[path]=sha
    if hashlib.sha256(target.read_bytes()).hexdigest()!=sha:issues.append('Hash mismatch: '+path)
for p in root.rglob('*'):
    if not p.is_file() or p.name=='SHA256SUMS.txt':continue
    rel=p.relative_to(root).as_posix()
    if rel not in tracked:issues.append('Untracked file: '+rel)
    if p.suffix.lower() in forbidden:issues.append('Forbidden extension: '+rel)
    if p.suffix.lower()!='.md':continue
    txt=p.read_text('utf8','replace')
    for m in re.finditer(r'(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)',txt):
        url=m.group(1).strip()
        if url.startswith(('http:','https:','mailto:','#','data:')):continue
        if rel.startswith('policies/') and url.startswith('htts://'):continue  # original archived third-party text; not edited
        url=urllib.parse.unquote(url.split('#',1)[0].split('?',1)[0])
        if url and not (p.parent/url).exists():issues.append('Broken Markdown link: '+rel+' -> '+url)
if issues:
    print('\n'.join(issues[:80]));sys.exit(f'FAILED ({len(issues)} issues)')
print('PASS:',len(tracked),'files verified, Markdown links resolved, no forbidden file extensions, no untracked files')
