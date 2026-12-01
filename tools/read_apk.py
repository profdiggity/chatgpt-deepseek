#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Offline APK/XAPK member and heuristic URL inventory. No app execution."""
import argparse,hashlib,re,zipfile,io,csv,sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--csv',type=Path,help='write raw candidate URLs with source member')
a=p.parse_args()
if not a.file.is_file():p.error('Input does not exist')
print('Input SHA256:',hashlib.sha256(a.file.read_bytes()).hexdigest())
urlpat=re.compile(rb'https?://[A-Za-z0-9._:%/-]{4,250}')
found=[]
def scan_apk(buf,label):
  try: z=zipfile.ZipFile(io.BytesIO(buf))
  except zipfile.BadZipFile:print('Not a ZIP APK:',label,file=sys.stderr);return
  names=z.namelist();dex=[n for n in names if re.fullmatch(r'classes\d*\.dex',n)];lib=[n for n in names if n.startswith('lib/') and n.endswith('.so')]
  print(label, 'dex=',len(dex),'native_libraries=',len(lib),'manifest=', 'AndroidManifest.xml' in names)
  for name in names:
    if not (name.endswith('.dex') or name.startswith('res/') or name.endswith('.xml') or name.endswith('.so')):continue
    try:data=z.read(name)
    except Exception:continue
    for m in urlpat.findall(data):
      try:s=m.decode('ascii').rstrip('.,;)')
      except UnicodeDecodeError:continue
      found.append((label,name,s))
with zipfile.ZipFile(a.file) as outer:
  members=[n for n in outer.namelist() if n.lower().endswith('.apk')]
  if members:
    for n in members:scan_apk(outer.read(n),n)
  else:scan_apk(a.file.read_bytes(),a.file.name)
print('Raw URL occurrences:',len(found), '(includes examples, documentation, and false positives)')
if a.csv:
  a.csv.parent.mkdir(parents=True,exist_ok=True)
  with a.csv.open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(['apk_member','source_file','raw_url_candidate']);w.writerows(found)
  print('Wrote',a.csv)
