<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Evidence-preserving merge record — 30 November 2026

## Canonical source

`chatgpt-deepseek_repository_2026-11-21.zip` is the authoritative repository layout and primary evidence dataset. This reconstruction **preserves its directory names and source bytes** except for generated manifests, README/NOTICE/CITATION refreshes, and the removal of its embedded `.git/` metadata.

## Source materials added

`Ivy_Cyber_ChatGPT_DeepSeek_Clean_Publication_2026-11-30.zip` contributes redesigned Ivy Cyber branding, governance and license metadata, bibliography, supplementary source registers, comparison reports (PDF, offline HTML and Markdown), verification tools, and distinctly named secondary analysis tables.

**Why secondary inventories are separate:** In particular the November 2026 ChatGPT component-count inventories report 135 and 138 under different counting conventions. This merge does **not** override the original data with later derived tables. The later set is located in `data/secondary_inventories/2026-11-30/` for reconciliation.

## Preserved from the original

- `data/chatgpt/`, `data/deepseek/`, and `data/comparison/` remain in their original paths.
- The historical January 2025 captures and notebooks remain under `data/network/`.
- `policies/openai`, `policies/deepseek`, `policies/carriers`, and `policies/regulators` preserve their own language and time structure, including original PDFs and translations.
- `scanner_records/`, `scripts/`, `capture_protocol/` and `ted-rall/` remain available in the original organization.

## Deliberately excluded or changed

- **609 `.git/` contents** from the original ZIP: excluded to avoid copying local repository history and potential internal configuration. This archive contains no initialized Git repository.
- The original generated `SHA256SUMS` was superseded by a fresh checksum index after the merge.
- Draft third-party full-text Markdown copies from the newer `sources/transcriptions/` were not added over the more authoritative original policy/version archive. Existing original Markdown policy records remain included.
- Reports from unrelated AI-toy investigations remain outside this ChatGPT–DeepSeek research repository.

## Merge accounting

- Files retained from original source: **478**
- Additional non-identical files added from November 30 source: **357**
- All original source files remain in the input archives; the input ZIPs were not altered.

**This merge is a publication candidate, not proof that every research claim or historical interpretation has been independently re-tested.** Confirm the rights and exact rendering of third-party originals before publication.
