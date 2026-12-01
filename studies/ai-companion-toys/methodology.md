<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Methods and boundaries of the November 2026 AI-toy investigation

The **11 November 2026 original study** compared three Android companion applications associated with AI-enabled toys: Zigma (`com.eurocat.zigma`), Tuya Smart (`com.tuya.smart`) and Smile World (`com.smile.ai`). Original static reports are at [`reports/`](reports/), underlying extraction tables in [`evidence/android/`](evidence/android/), policy/source material in [`evidence/`](evidence/) and the combined endpoint candidates in [`data/embedded_endpoint_comparison.csv`](data/embedded_endpoint_comparison.csv).

The author inspected app permissions, components/exported interfaces, native libraries, DEX class identifiers, known SDK markers, extracted endpoint/URL strings and contemporaneous policies, manuals and app-store representations. Smile World 1.0.1 (code 2) and Tuya Smart 7.12.6 (code 872) are identified by their archived manifest summaries. Zigma's archival tables identify its package and component signatures. Cross-app static-code overlap supports but does not establish a common backend or identical runtime practice.

**Evidence boundaries:** No live packets, microphone recordings, child conversation transcripts, actual training-data flows or iOS binary analyses are included. No original proprietary APK installers are redistributed. The supplied vendor-page PDFs and privacy policies establish documentary claims rather than actual conduct. Raw host candidates are not records of outbound connections.

The **17 November 2026 NBC News investigation** is a separate journalistic test. Its reporters tested three toys; NBC identifies Sean O'Brien's work as an examination of the associated companion applications. The archive print has 26 pages and is preserved under `evidence/journalism/`, with corresponding claim-level source notes. Do not attribute NBC's conversational outputs to the static APK audit, or vice versa.

**Future reproducibility:** Repeat static analysis with independently authorized matching installer hashes; capture controlled network metadata using adult researchers or synthetic speech; verify app-to-toy pairings, vendors and model routes directly; document permissions and consent; cross-check cross-border, storage and deletion disclosures. Do not publish children's voice data or identifying device tokens. The recommended protocol is prospective and was **not** represented as already completed in this release.
