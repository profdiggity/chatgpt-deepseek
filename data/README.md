<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Datasets and provenance

**Primary source:** The November 21 research dataset remains under `chatgpt/`, `deepseek/`, `comparison/`, and `network/` without rearranging version directories.

**Secondary source:** Later cross-check datasets from November 30 are stored under `secondary_inventories/2026-11-30/` for independent analysis. They are NOT a replacement for the primary tables. The only root-level added CSVs and tables are catalog summaries that accompanied the newer reports. Data users should cite the specific record and method.

The reported ChatGPT November 2026 component count discrepancy (135 individual rows versus 138 registrations in a separate report) remains unresolved and visible in [`DATA_ISSUES.md`](DATA_ISSUES.md).

## How the original directories relate

- `chatgpt/<version>/` and `deepseek/<version>/`: primary per-build exported manifest, SDK, host-candidate, native-library and feature tables. Some identical files occur in multiple version folders because the fact that a feature persisted is itself evidence; these are **not redundant version records**.
- `comparison/`: canonical period and package-hash crosswalks.
- `historical/`: retained transfer-era snapshots of several comparison tables. Some are byte-identical to the versions in `comparison/`; cite `comparison/` for current navigation and use `historical/` to check the original packaging context.
- `network/`: the dated January 2025 DeepSeek investigation and screenshots. It is **not** a fresh packet capture or a modern transfer-volume dataset.
- `secondary_inventories/`: later code- and version-specific cross-checks, including the separate DeepSeek 1.4.1 code 107. These do not silently replace primary analysis.
- `policies/`: additional author-made crosswalks. Original third-party policy texts belong under [`../policies/`](../policies/).

The separate third-party scanner evidence under [`../scanner_records/`](../scanner_records/) and the original issuer records under [`../policies/`](../policies/) retain their source-specific attribution and rights.
