#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Convert *provided original* PDFs to raw Markdown draft transcriptions.

Requires: pip install pymupdf

Preserves original source PDF hash and per-page offsets. No OCR, no fabricated text.
Every converted file is THIRD-PARTY TEXT and NOT CC0 by default.
Before publishing, check copyright/fair use and manually compare against the PDF.
"""
import argparse,hashlib,re,csv
from pathlib import Path

def safe(s):return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:80]
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--input-dir',type=Path,required=True)
 p.add_argument('--output-dir',type=Path,required=True)
 p.add_argument('--register',type=Path,help='Optional 00_PDF_INVENTORY.csv for hash-validated source identification')
 args=p.parse_args()
 try:import fitz
 except ImportError:raise SystemExit('Install PyMuPDF with: python3 -m pip install pymupdf')
 pdfs=sorted(args.input_dir.rglob('*.pdf'))
 if not pdfs:raise SystemExit('No PDF files found under input directory')
 registered={}
 if args.register and args.register.exists():
  with args.register.open(encoding='utf-8-sig',newline='') as f:
   for r in csv.DictReader(f):registered[r['sha256']]=r
 args.output_dir.mkdir(parents=True,exist_ok=True)
 for i,src in enumerate(pdfs,1):
  data=src.read_bytes();h=hashlib.sha256(data).hexdigest();rec=registered.get(h)
  if args.register and not rec:
   print('UNREGISTERED source, review before publish:',src.name,h)
  with fitz.open(stream=data,filetype='pdf') as d:
   if not d.page_count:print('SKIP empty',src);continue
   pages=[]
   for j,page in enumerate(d,1):
    content=page.get_text(sort=True).strip()
    pages.append((j,content))
  title=src.stem
  front=[f'# {title}', '',f'- **Original PDF:** `{src.name}`',f'- **Source PDF SHA-256:** `{h}`',f'- **Original PDF pages:** {len(pages)}',f'- **Source register status:** {"matched" if rec else "unregistered"}', '- **Publisher and document date:** Verify using the original PDF or primary website.', '- **Transcription method:** PyMuPDF text extraction, sorted reading order; not OCR.', '- **Verification:** UNREVIEWED. Manually compare headings, footnotes, tables, links, ordering, non-Latin text and any graphics with the PDF.', '- **Copyright:** Third-party source text is NOT CC0. Public release requires a separate rights/fair-use decision.', '', '---', '']
  for j,content in pages:
   front.extend([f'<!-- Source PDF page {j} -->','',content if content else '[Page has no extractable text: review visually; no OCR performed.]',''])
  dest=args.output_dir/(safe(src.stem)+'-'+h[:12]+'.md')
  if dest.exists():raise SystemExit('Refusing to overwrite: '+str(dest))
  dest.write_text('\n'.join(front),encoding='utf-8')
  print('WROTE',dest,'chars',sum(len(x) for _,x in pages),'pages',len(pages))
if __name__=='__main__':main()
