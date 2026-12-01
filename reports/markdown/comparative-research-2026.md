<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->
# ChatGPT vs. DeepSeek

**Sean O'Brien | Ivy Cyber LLC | 30 November 2026**

**Printable report:** [PDF](../pdf/comparative-research-2026.pdf) · **Full report:** [HTML](../html/comparative-research-2026.html)

## Executive summary

IVY CYBER / COMPARATIVE RESEARCH ChatGPT vs. DeepSeek A comparative Android privacy and security investigation Sean O'Brien  |  Ivy Cyber LLC 30 November 2026  |  IC-COMP-2026-11 https://ivycyber.com  |  sean@ivycyber.com What this report establishes A dated comparison of 11 Android installation samples and three distinct evidence layers: provider disclosures, packaged software, and independently observed or regulator-established practices. Android samples 11 Five ChatGPT and six DeepSeek Study span 2025–26 Versioned comparison Evidence classes 6+ Distinct validation categories GPG: 2E12848899B2F463409B95A82C83959AD748331E  |  Original Ivy Cyber research: CC0 1.0 Universal. External sources retain rights.

## Executive findings

The two Android applications became more capable across the observed period, but their bundles expose distinct technical ecosystems and documentary disclosure strategies.

| Question | ChatGPT | DeepSeek |
| --- | --- | --- |
| Version evolution | Broad expansion into health, payment and assistant workflows | Fraud prevention, carrier login and later real-time media |
| Recognized scanner families | Segment and Sentry signatures | Pangle signature in examined later builds |
| Independent behavioral evidence | This package primarily documents static features and disclosures | Korean regulator identified historical transfers to Volcano Engine |
| Disclosure granularity | Consumer policies plus Health/Wallet feature notices | English consumer policies plus granular Chinese SDK sharing list |

Installed code and URLs are candidate capabilities. They do not alone demonstrate network transfers or POPIA violations. Independent regulator findings have narrower dates and recipients. [R1–R3]

## Longitudinal Android evolution

Number of Android permission requests per retained installation package. Both applications' totals refer to manifest requests, not user grants or observed accesses. DeepSeek 1.4.1 code 107 and code 110 are separate specimens.

### ChatGPT progression

| Release | Period | Permissions | Components | Exported |
| --- | --- | --- | --- | --- |
| 1.2025.007 | 2025-01 | 23 | 58 | 11 |
| 1.2025.035 | 2025-02 | 23 | 57 | 11 |
| 1.2025.238 | 2025-08-31 | 31 | 102 | 19 |
| 1.2026.111 | 2026-04 | 31 | 107 | 23 |
| 1.2026.314 | 2026-11 | 85 | 138 † | 31 |

† The November component number of 138 is the comprehensive study total; a separate inventory holds 135 component rows and awaits reconciliation.

### DeepSeek progression

| Release | Period | Permissions | Components | Exported |
| --- | --- | --- | --- | --- |
| 1.0.7 (36) | 2025-01 | 7 | 17 | 4 |
| 1.4.1 (107) | 2025-09 | 9 | 19 | 5 |
| 1.4.1 (110) | 2025-09 | 10 | 22 | 5 |
| 1.7.5 (172) | 2026-02 | 11 | 27 | 5 |
| 2.0.1 (206) | 2026-04 | 12 | 27 | 5 |
| 2.8.0 (298) | 2026-11 | 23 | 39 | 10 |

Two 1.4.1 builds retain separate codes (107 and 110), source packages and analyses.

## SDKs, permissions and exposure

### ChatGPT's broader feature surface

Segment and Sentry signatures appear across the analyzed releases. The November build contains Bitdrift-related classes and libcapture.so , as well as Plaid/Stripe integrations and health-related permissions. These are compiled capabilities; a separate feature-level test would be necessary to establish particular diagnostic or health data transfers. [R4–R5]

### DeepSeek's supporting ecosystem

ByteDance/Volcengine telemetry, Shumei risk-management components and carrier authentication code appear in the versioned inventories. The later 2.8.0 release adds Tencent LiteAV real-time media functionality. The Chinese SDK-sharing list names purposes and data categories that are more granular than the general policy alone. [R2, R5]

Exported Android components deserve entry-point and intent-validation checks, but their existence does not mean they are exploitable. Plain-HTTP literals and network-security settings similarly require transport tests.

## Historical processing and legal accountability

Independent corroboration matters most when the research asks whether data subjects can verify what providers say.

| Evidence | What it supports | What remains open |
| --- | --- | --- |
| PIPC April 2025 examination | Historical DeepSeek transfer of user inputs and device/network/application details to Volcano Engine | Whether and how later versions behaved |
| DeepSeek Chinese SDK list | Names operator families, purposes and declared data categories | Version-specific runtime data movement |
| ChatGPT 2026 policy notices | Feature-specific descriptions of health and financial integrations | Exercise of permissions, exact recipients and retention |
| Android APK manifest and code | Declared capability and identifiable implementations | Observed collection, permission grants and transmitted payloads |

### A repeatable POPIA analysis

For each challenged processing operation: identify the responsible party; the relevant legal duty; the operation and purpose; the contemporaneous evidence; and a practicable route to explanation, access, objection or other remedy. Those links should be demonstrated, not inferred from company nationality or SDK labels.

Snapshot dates, effective dates, language tracks and covered product types should be preserved. A 2026 disclosure should not be silently presented as the notice given to a January 2025 user.

## Research boundaries and next tests

Re-run original APK manifests and code inventories for exact version codes. Resolve the ChatGPT 135/138 component divergence. [R4–R5]

Capture controlled, consented feature flows with clean test accounts and synthetic data, separating first-party and vendor traffic.

Preserve the policy edition, applicable jurisdiction and publication/capture date for each legal claim. [R2]

Treat the PIPC finding as evidence about its investigated historical practices, including reported remediation on 10 April 2025. [R1]

### Public research and reproducibility

The public repository includes source hash records, derived manifests, component/SDK tables, evidence registers, original analytical reports and documented limitations. Proprietary APKs, unredacted traffic and sensitive user information are not bundled. Independent researchers can inspect the method and request the same public sources without assuming the report is a new capture.

This work identifies concrete accountability questions, not a universal finding that either application violates South African law.

## Primary sources and citation guidance

- R1 South Korea PIPC examination findings, 24 April 2025. Primary official source . Historical processing and remediation only.
- R2 Ivy Cyber, Privacy policies, terms and disclosure crosswalk , repository edition .
- R3 Ivy Cyber, Evidence method , repository protocol .
- R4 Ivy Cyber, Build inventory , 11 Android samples . Counts are static manifest/DEX attributes.
- R5 Ivy Cyber, Findings register , 32 categorized findings .
### Recommended citation

O'Brien S, ChatGPT vs. DeepSeek: A Comparative Study of AI Privacy: Comparative Findings , Ivy Cyber LLC (30 November 2026), https://github.com/profdiggity/chatgpt-deepseek.

### Source and scope notes

- Counts come from data/builds.csv and are tagged by exact package version.
- Original data releases and individual report documents are retained separately in data/ and reports/markdown/ .
- Original Ivy Cyber analysis is CC0. External privacy-policy transcriptions and source quotations are not dedicated CC0.
- This edition is a public research snapshot, not a live service audit.

Original research and visualizations: CC0 1.0 Universal. Third-party works retain applicable rights.
