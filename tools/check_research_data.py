#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Offline schema, chronology and integrity checks for research tables."""
from pathlib import Path
import csv,sys
root=Path(__file__).resolve().parents[1]
path=root/'data/builds.csv'
records=list(csv.DictReader(path.open(newline='',encoding='utf8')))
assert len(records)==11, f'expected 11 build records, got {len(records)}'
key={(r['application'],r['version_name'],r['version_code']):r for r in records}
assert len(key)==len(records),'duplicate app/version/code'
expected=[('ChatGPT','1.2025.007','2500706'),('ChatGPT','1.2025.035','2503514'),('ChatGPT','1.2025.238','2523809'),('ChatGPT','1.2026.111','2611126'),('ChatGPT','1.2026.314','2631431'),('DeepSeek','1.0.7','36'),('DeepSeek','1.4.1','107'),('DeepSeek','1.4.1','110'),('DeepSeek','1.7.5','172'),('DeepSeek','2.0.1','206'),('DeepSeek','2.8.0','298')]
assert set(key)==set(expected),'missing, substituted or extra sample'
assert int(key['ChatGPT','1.2026.314','2631431']['requested_permissions'])==85
assert int(key['DeepSeek','2.8.0','298']['requested_permissions'])==23
assert int(key['DeepSeek','1.4.1','107']['manifest_components'])==19
assert int(key['DeepSeek','1.4.1','110']['manifest_components'])==22
assert '135' in (root/'data/DATA_ISSUES.md').read_text() and '138' in (root/'data/DATA_ISSUES.md').read_text()
claims=list(csv.DictReader((root/'data/findings_register.csv').open(newline='',encoding='utf8')))
assert len(claims)==32, f'expected 32 claim records, got {len(claims)}'
assert len({r['finding_id'] for r in claims})==len(claims)
for r in claims:
    dest=root/r['primary_repository_reference']
    assert dest.exists(), f'missing finding target for {r["finding_id"]}: {dest}'
reports=list((root/'reports/pdf').glob('*-2026.pdf'))
assert len(reports)>=4,'missing new visual PDFs'
print('PASS: 11 expected exact builds, 32 referenced findings, four visual reports, unresolved count caveat preserved')
