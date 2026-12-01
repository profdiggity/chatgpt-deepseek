<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Release quality and evidence-preservation audit

**Edition:** 30 November 2026  
**Repository:** `profdiggity/chatgpt-deepseek`  
**Sole named original research author:** Sean O'Brien, Ivy Cyber LLC

## Automated quality checks completed

- **Research scope:** 5 ChatGPT releases and 6 DeepSeek installation specimens, including both code-107 and code-110 variants of DeepSeek 1.4.1; the 32-entry findings register remains intact.
- **PDFs:** 19 report PDFs, **118 A4 pages** total. Every report has a corresponding self-contained HTML and editable Markdown edition. All 19 PDFs were checked for readable text, metadata identifying the author, internal bookmarks, tagged PDF structure, and page bounds.
- **Visual review:** All report covers and representative interior pages were rendered. The comparative report's originally overlapping ChatGPT/DeepSeek side-by-side tables were replaced by legible full-width print tables. The figure labels were clarified; no primary evidence was rewritten to make them match.
- **Provenance:** **258 pre-existing policy, scanner, original screenshot and historic-network source files** were compared byte-for-byte against the baseline archive and remained unchanged.
- **Code:** The original Android analysis scripts compile. Private `/tmp` paths were replaced with explicit local file arguments, and old `exec`/`eval`-based classifier loading was replaced with normal local imports/literal parsing. Untrusted pickle input remains dangerous and must not be used.
- **License:** Original project tools, documentation and compilations are AGPL-3.0-or-later; original report editions are CC0 1.0; third-party texts, scanners, screenshots and original compiled XML retain their source rights. The Ivy Cyber logo is not dedicated to CC0.
- **Security/privacy screening:** Automated text checks found no embedded private key block, GitHub token, AWS access key or OpenAI API secret matching the tested formats. Source screenshot thumbnails were reviewed for obvious publication-risk content. This is not a conclusive forensic privacy assessment.
- **Public format:** No APK/XAPK, raw packet captures, private intermediate pickle files, Git database or Python bytecode is included. No report HTML requests runtime scripts, fonts or graphics from external CDNs.
- **Integrity:** The offline repository verification, local navigation checks and dataset consistency checks pass. Exact SHA-256 checksums are supplied in `SHA256SUMS.txt` for reproducibility.

## What was reorganized

The original November 21 research layout was preserved. The primary evidence remains in `data/`, `policies/`, `scanner_records/`, `scripts/`, `capture_protocol/`, `ted-rall/` and their established subdirectories. Later research tables remain in `data/secondary_inventories/` rather than overwriting the primary extraction records.

Presentation-only source work affected **42 files**, **24 paths were introduced**, and **5 packaging-only paths were replaced or retired**, relative to the 30 November AGPL/CC0 baseline. This does not represent additional experimental observations. See `CHANGELOG.md` for a readable summary.

## Outstanding scientific and rights decisions

1. **ChatGPT 1.2026.314 components:** the comprehensive inventory reports 138 registrations, while a second row-by-row inventory has 135. The actual original installer must be reprocessed with one counting rule to reconcile them. The discrepancy is retained in `data/DATA_ISSUES.md`, and it should not be described as independently resolved.
2. **Third-party full-text exhibits:** each policy print, archive transcription, scanner PDF and third-party screenshot requires its own publication-rights and proportionality decision. A scholarly purpose and Markdown conversion do not automatically establish fair use. This release retains the user's archival evidence but does not assert ownership of it.
3. **Sensitive visible content:** the original historic screenshot set and the separate Ted Rall video/screenshot evidence should receive a final owner-approved manual check for information not apparent from file-name and thumbnail inspection. Original evidence has not been altered or selectively retouched.
4. **Source-level reproduction:** the original APK/XAPK packages are private and not in this repository. The versioned data, checksum records and scripts support a repeatable workflow, but the checks in this release are **not** a substitute for running the Android analyzers again on the original binaries.
5. **Policy date alignment:** historical issuer statements have different jurisdictions, effective dates and capture times. Use the policy version register and quote the exact retained dated document; current issuer pages may have changed.

**Assessment:** The public repository's organization, report presentation, local links, licensing notices and structural integrity have been checked. The specific third-party publication rights and unresolved empirical points above remain matters for the publisher, not automated test results.
