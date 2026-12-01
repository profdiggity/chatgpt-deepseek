#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Verify the Ted Rall evidence files against evidence/SHA256SUMS."""
import hashlib, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent / "evidence"
ok = True
for line in (root / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split(maxsplit=1)
    path = root / "original" / "2025-07-02" / name.strip()
    actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else "missing"
    status = "OK" if actual == digest else "FAIL"
    ok &= status == "OK"
    print(f"{status}  {name.strip()}")
sys.exit(0 if ok else 1)
