#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Show normalized study build versions and their declared capabilities."""
import csv
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/'data/builds.csv'
with DATA.open(newline='',encoding='utf-8') as f:
    rows=list(csv.DictReader(f))
for app in sorted({r['application'] for r in rows}):
    print('\n'+app)
    print(f"{'Version':<16} {'Code':<10} {'Period':<15} {'Perms':>6} {'Comp':>6} {'Export':>7}")
    for r in rows:
        if r['application']==app:
            print(f"{r['version_name']:<16} {r['version_code']:<10} {r['study_period']:<15} {r['requested_permissions']:>6} {r['manifest_components']:>6} {r['exported_components']:>7}")
