#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Render the self-contained report HTML files into printable A4 PDFs.

Optional local dependency: weasyprint. Reports are already included as PDFs.
"""
from pathlib import Path
try:
    from weasyprint import HTML
except ImportError:
    raise SystemExit('Install WeasyPrint locally to regenerate PDFs (no remote services required).')
root=Path(__file__).resolve().parents[1]
inp=root/'reports/html'
for p in sorted(inp.glob('*-2026.html')):
    dest=root/'reports/pdf'/f'{p.stem}.pdf'
    data=p.read_text(encoding='utf8')
    # PDFs link to repository paths on GitHub, not temporary local file:// paths.
    data=data.replace('href="../../','href="https://github.com/profdiggity/chatgpt-deepseek/blob/main/')
    HTML(string=data,base_url=str(inp.resolve())+'/').write_pdf(dest, pdf_tags=True)
    print('Rendered',dest.relative_to(root))
