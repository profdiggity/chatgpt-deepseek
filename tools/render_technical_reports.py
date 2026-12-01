#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Regenerate the locally branded Ivy Cyber technical reports from their Markdown sources.

This script is intentionally offline and never fetches external resources.
Dependencies (offline-installed): markdown-it-py, beautifulsoup4 and WeasyPrint.
Use --html-only when PDF rendering support is not installed.
"""
from __future__ import annotations
import argparse, base64, html, re, urllib.parse
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
SERIES = {"chatgpt": "CHATGPT / ANDROID PRIVACY", "deepseek": "DEEPSEEK / ANDROID PRIVACY"}
FEATURED = {"comparative-research-2026", "chatgpt-android-privacy-2026", "deepseek-android-privacy-2026", "privacy-policies-accountability-2026"}
GITHUB = 'https://github.com/profdiggity/chatgpt-deepseek/blob/main/'
CSS = '''
/* Ivy Cyber | Original project design, CC0 1.0 */
@page { size: A4; margin: 18mm 16.5mm 19mm;
 @top-left {content: "IVY CYBER  /  TECHNICAL RESEARCH";font-size:7.5pt;font-weight:bold;color:#227452;letter-spacing:1.1px;}
 @top-right {content: "CHATGPT vs. DEEPSEEK  ·  2026";font-size:7pt;color:#637a70;}
 @bottom-left {content: "ivycyber.com   ·   Sean O'Brien   ·   CC0 original research";font-size:7pt;color:#53705f;}
 @bottom-right {content: "PAGE " counter(page);font-size:7pt;color:#53705f;}
}
@page:first {margin:0;@top-left {content:none;} @top-right {content:none;} @bottom-left {content:none;} @bottom-right {content:none;}}
* {box-sizing:border-box;}
html,body {margin:0;color:#20352e;background:#fff;font-family:'Liberation Sans','DejaVu Sans',Arial,sans-serif;font-size:9.8pt;line-height:1.51;}
a {color:#125e41;text-decoration:none;border-bottom:1px dotted #3e9b6c;overflow-wrap:anywhere;}
.cover {position:relative;width:210mm;height:297mm;background:linear-gradient(135deg,#0e3026,#17694b);color:#fff;padding:26mm 23mm;page-break-after:always;overflow:hidden;}
.cover::after {content:"";position:absolute;right:-46mm;bottom:-46mm;width:175mm;height:175mm;border:22mm solid rgba(200,255,215,.10);border-radius:50%;}
.cover-logo {display:block;width:109mm;height:auto;max-height:24mm;object-fit:contain;object-position:left center;}
.cover-kicker {font-size:10pt;letter-spacing:2.8px;font-weight:bold;color:#90e7b6;margin:48mm 0 11mm;text-transform:uppercase;}
.cover h1 {color:#fff;font-size:35pt;letter-spacing:-1pt;line-height:1.10;max-width:165mm;margin:0 0 13mm;font-weight:750;}
.cover-rule {width:32mm;height:1.5mm;background:#84e9ae;border-radius:2mm;margin:0 0 12mm;}
.cover-standfirst {font-size:15pt;line-height:1.45;color:#ddf4e4;max-width:156mm;margin:0;}
.cover-bottom {position:absolute;bottom:22mm;left:23mm;right:23mm;z-index:2;border-top:1px solid rgba(255,255,255,.35);padding-top:8mm;}
.cover-bottom .author{font-size:13pt;font-weight:bold;margin:0 0 3mm;color:#fff;}
.cover-bottom .meta{font-size:9pt;line-height:1.8;color:#cbead9;}
.cover-note {font-size:7.7pt;line-height:1.5;color:#bedacd;margin-top:6mm;}
.body-head {display:flex;align-items:center;justify-content:space-between;border-bottom:2px solid #65b48a;margin:0 0 8mm;padding:0 0 3mm;}
.body-head img {max-width:43mm;max-height:16mm;}
.body-head .edition {font-size:8pt;color:#537662;text-align:right;}
.content {max-width:100%;}
h1,h2,h3,h4,h5 {color:#18543b;line-height:1.23;break-after:avoid;page-break-after:avoid;}
h1 {font-size:21pt;letter-spacing:-.4pt;margin:17pt 0 11pt;}
h2 {font-size:16pt;letter-spacing:-.35pt;margin:23pt 0 9pt;padding-bottom:6pt;border-bottom:1.5pt solid #3fa376;}
h3 {font-size:12.5pt;margin:17pt 0 8pt;}
h4 {font-size:10.5pt;margin:14pt 0 6pt;}
p {margin:0 0 9pt;orphans:3;widows:3;}
ul,ol {margin:3pt 0 11pt;padding-left:17pt;}
li {margin:0 0 5pt;break-inside:avoid;}
li p {margin:0 0 5pt;}
strong {color:#184e38;}
blockquote {border-left:3pt solid #34976a;background:#f0f6f1;margin:12pt 0;padding:10pt 12pt;break-inside:avoid;}
blockquote p:last-child {margin-bottom:0;}
.table-wrap {margin:10pt 0 13pt;}
table {width:100%;border-collapse:collapse;table-layout:auto;min-width:0;font-size:8.05pt;line-height:1.42;margin:0 0 13pt;}
thead {display:table-header-group;}
tr {break-inside:avoid;}
th {background:#165b41;color:white;font-weight:700;text-align:left;}
thumb, th,td {vertical-align:top;}
th,td {padding:6pt 7pt;border-bottom:0.6pt solid #d4e4d8;overflow-wrap:anywhere;word-break:normal;}
tbody tr:nth-child(even){background:#eff5f0;}
table.wide {font-size:7.25pt;line-height:1.3;}
table.wide th,table.wide td {padding:5pt 4pt;}
code {font-size:8.25pt;color:#125a42;overflow-wrap:anywhere;word-break:break-word;}
pre {white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word;background:#edf4ee;border-left:3pt solid #7fc29d;padding:12pt;font-size:8pt;line-height:1.4;}
pre code {font-size:8pt;color:#183d2b;}
hr {border:0;border-top:1pt solid #d0e2d5;margin:16pt 0;}
img {max-width:100%;height:auto;}
@media screen and (max-width:850px) {html,body{max-width:100vw;overflow-x:hidden;} .cover{width:100%;height:auto;min-height:90vh;padding:35px 24px;} .cover-kicker{margin:64px 0 25px;} .cover h1{font-size:29pt;} .cover-standfirst{font-size:13pt;} .cover-bottom{position:static;margin-top:80px;} .body-head{flex-wrap:wrap;} main{padding:24px 18px;} table{display:block;overflow-x:auto;} }
.subtitle {display:block;color:#527563;font-size:11pt;margin-bottom:13pt;}
.note {color:#567664;font-size:8.2pt;}
'''  # CSS stays bundled with the generated offline HTML.


def title_and_body(md: str) -> tuple[str, str, str]:
    md = re.sub(r'<!--.*?-->', '', md, flags=re.S).strip()
    lines = md.splitlines()
    first = next((i for i,l in enumerate(lines) if l.startswith('#')), 0)
    title = re.sub(r'^#{1,6}\s*', '', lines[first]).strip() if lines else 'Technical research report'
    title = re.sub(r'\s+', ' ',title).strip('*')
    # keep all authored statements, but remove the duplicated first heading from body
    lines.pop(first)
    lead=''
    section = re.search(r'(?im)^#{2,3}\s+(Executive findings|Executive summary|Overview|Summary|Introduction|Scope)\s*\n', '\n'.join(lines))
    if section:
        after='\n'.join(lines)[section.end():]
        for para in re.split(r'\n\s*\n', after):
            para=para.strip()
            if len(para)>110 and not para.startswith(('|','#','-', '*', '>')):
                lead=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1', re.sub(r'[*_`]+','',para))
                break
    if lead:
        complete = re.split(r'(?<=[.!?])\s+',lead,maxsplit=1)[0]
        if complete and len(complete) <= 360:
            lead=complete
        elif len(lead)>360:
            lead='Documented Android app evidence, historical disclosures and independently checkable technical findings.'
    if not lead:
        lead='Documented Android app evidence, source references, technical methods and the limits of the findings.'
    return title,'\n'.join(lines).strip(),lead


def make_html(src:Path,white_logo:str,dark_logo:str) -> str:
    from markdown_it import MarkdownIt
    from bs4 import BeautifulSoup
    title,md,lead=title_and_body(src.read_text('utf-8'))
    parser=MarkdownIt('default', {'html':False, 'linkify':False}).enable('table')
    body=parser.render(md)
    soup=BeautifulSoup(body, 'html.parser')
    for table in soup.select('table'):
        if len(table.select('thead th')) >= 7: table['class']= ['wide']
    # References to repository files in the HTML/PDF must resolve from GitHub, not local preview paths.
    for a in soup.select('a[href]'):
        url=a['href']
        if url.startswith(('#','https://','http://','mailto:','data:')):continue
        target=(src.parent/urllib.parse.unquote(url.split('#')[0])).resolve()
        if target.is_relative_to(ROOT) and target.exists():
            a['href']=GITHUB+target.relative_to(ROOT).as_posix()
    for img in soup.select('img[src]'):
        url=img['src']; target=(src.parent/urllib.parse.unquote(url.split('#')[0])).resolve()
        if not url.startswith(('http:','https:','data:')) and target.is_relative_to(ROOT) and target.exists():
            img['src']='data:image/png;base64,'+base64.b64encode(target.read_bytes()).decode('ascii')
    prefix = 'DEEPSEEK / ANDROID PRIVACY' if 'deepseek' in src.stem else 'CHATGPT / ANDROID PRIVACY'
    if 'privacy_terms' in src.stem or 'policy' in src.stem or 'ota' in src.stem or 'historical' in src.stem:
        prefix='PRIVACY POLICIES / SOURCE REVIEW'
    ident='IC-'+re.sub(r'[^A-Za-z0-9]+','-',src.stem).upper()[:45]
    wh=html.escape(white_logo); dk=html.escape(dark_logo)
    return f'''<!doctype html>
<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="author" content="Sean O'Brien"><meta name="description" content="Ivy Cyber original research report. Source: {html.escape(src.name)}">
<title>{html.escape(title)} | Ivy Cyber</title><style>{CSS}</style></head><body>
<section class="cover">
  <img class="cover-logo" alt="Ivy Cyber" src="data:image/png;base64,{wh}">
  <div class="cover-kicker">{prefix}</div>
  <h1>{html.escape(title)}</h1><div class="cover-rule"></div>
  <p class="cover-standfirst">{html.escape(lead)}</p>
  <div class="cover-bottom"><p class="author">Sean O'Brien  <span style="color:#95e3b6">|</span>  Ivy Cyber LLC</p>
  <p class="meta">Research report, November 2026  ·  {ident}<br>ivycyber.com  ·  sean@ivycyber.com<br>GPG: 2E12848899B2F463409B95A82C83959AD748331E</p>
  <p class="cover-note">Original Ivy Cyber research: CC0 1.0 Universal. External publications, vendor materials and quoted sources retain their respective rights.</p></div>
</section>
<main><div class="body-head"><img alt="Ivy Cyber" src="data:image/png;base64,{dk}">
 <span class="edition">TECHNICAL EVIDENCE SERIES<br>ORIGINAL RESEARCH</span></div>
<div class="content">{str(soup)}</div>
<hr><p class="note">Original report text: {html.escape(src.name)} · The data are dated static observations unless specifically identified as independent dynamic or regulatory evidence. The author does not treat code presence as proof of transmission.</p>
</main></body></html>'''


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--html-only',action='store_true',help='Generate offline HTML without PDFs')
    ap.add_argument('--only',nargs='*',help='Specific Markdown stems')
    args=ap.parse_args()
    if not args.html_only:
        from weasyprint import HTML
    wh=base64.b64encode((ROOT/'assets/ivy-cyber-logo-white.png').read_bytes()).decode('ascii')
    dk=base64.b64encode((ROOT/'assets/ivy-cyber-logo-dark.png').read_bytes()).decode('ascii')
    files=[p for p in sorted((ROOT/'reports/markdown').glob('*.md')) if p.stem not in FEATURED and (args.only is None or p.stem in args.only)]
    for md in files:
        content=make_html(md,wh,dk)
        h=ROOT/'reports/html'/f'{md.stem}.html';h.write_text(content,encoding='utf-8')
        if not args.html_only:
            out=ROOT/'reports/pdf'/f'{md.stem}.pdf'
            HTML(string=content,base_url=str((ROOT/'reports/html').resolve())+'/').write_pdf(out, pdf_tags=True,full_fonts=False)
            print(out.relative_to(ROOT),out.stat().st_size,'bytes')
        else:print(h.relative_to(ROOT))

if __name__ == '__main__':
    main()
