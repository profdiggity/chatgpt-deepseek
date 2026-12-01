<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->
# ChatGPT Android

**Sean O'Brien | Ivy Cyber LLC | 30 November 2026**

**Printable report:** [PDF](../pdf/chatgpt-android-privacy-2026.pdf) · **Full report:** [HTML](../html/chatgpt-android-privacy-2026.html)

## Executive summary

IVY CYBER / TECHNICAL APPLICATION REPORT ChatGPT Android Privacy and security profile across five retained builds, January 2025 to November 2026 Sean O'Brien  |  Ivy Cyber LLC 30 November 2026  |  IC-CG-2026-11 https://ivycyber.com  |  sean@ivycyber.com What this report establishes A source-linked inventory of changing Android capabilities, compiled SDKs and feature-specific disclosures. The package does not establish that a listed component transmitted user data. Release series 5 Exact APK versions Final permission requests 85 November 2026 package Final exported 31 Manifest entry points GPG: 2E12848899B2F463409B95A82C83959AD748331E  |  Original Ivy Cyber research: CC0 1.0 Universal. External sources retain rights.

## Key findings and limits

The ChatGPT Android package expanded from a conversation application into a broader assistant integrating health, payments, telephony and other device services.

In the static code record, Segment and Sentry remain identifiable across releases. Later builds include Bitdrift observability, Stripe, Plaid and VGS-related configuration. Each provides a testable lead but not a measured claim of transmitted personal information.

The comprehensive November 2026 report records 138 components, while the CSV inventory has 135 rows; exported count is 31 in both. The repository retains both and identifies the discrepancy as unresolved.

## Five-release chronology

| Release | Period | Permissions | Components | Exported |
| --- | --- | --- | --- | --- |
| 1.2025.007 | 2025-01 | 23 | 58 | 11 |
| 1.2025.035 | 2025-02 | 23 | 57 | 11 |
| 1.2025.238 | 2025-08-31 | 31 | 102 | 19 |
| 1.2026.111 | 2026-04 | 31 | 107 | 23 |
| 1.2026.314 | 2026-11 | 85 | 138 † | 31 |

Permission totals reflect requested Android capabilities, not access grants. Version 1.2026.314 is the canonical November 2026 sample, not 1.2026.321.

### What changed most

January and February 2025 are supporting baselines; August 2025 and April 2026 show progressive expansion, while the November 2026 package has a pronounced increase in permission requests and DEX classes. Feature growth should be interpreted alongside permission prompts and policy notices.

## Telemetry, health and payments

### Telemetry and crash diagnostics

Segment and Sentry are recognized by Exodus in the retained scanner evidence. Package-level analysis also identifies further libraries including Statsig, RevenueCat, Firebase, Datadog and later Bitdrift. A class identifier, even one associated with recording, cannot demonstrate continuous conversation capture.

### Health and sensitive information

The November build declares 43 Health Connect-related permissions. Identified methods include record reading and aggregation. Appropriate testing would compare system permission prompts, account consent screens, provider policies and actual network payloads using synthetic records. [R2, R5]

### Payment and account integrations

RevenueCat appears early; Stripe and Plaid code are identifiable in later builds. The November configuration references verygoodproxy.com . This is a configuration reference rather than proof of a connection. Wallet notices provide additional context for tokenization and transaction-related processing.

The November package requests SEND_SMS and CALL_PHONE but not READ_SMS or READ_CALL_LOG. The absence of these two permissions matters when interpreting telephony-related UI strings.

## Security configuration and provider duties

### Manifest surfaces

Exported components increase from 11 to 31 between the sampled January 2025 and November 2026 releases. Authentication, assistants, sharing, health and payments-related entry points merit targeted validation. Export does not equal exploitability.

### Android security controls

Earlier APKs permitted Android backup while later samples disabled it. The November network-security base configuration disallows cleartext traffic, and individual service domains should be examined in their context.

### Policy questions for end-users

| Capability | What the policies can clarify | What must still be tested |
| --- | --- | --- |
| Health Connect | Purpose, retention, control and model-improvement rules | Which data are obtained and when |
| Wallet / payment | Service providers, tokens and transaction sharing | Observed roles and payloads |
| Observability SDK | Diagnostics collection, redaction, sharing | Initialization, fields, consent and upload |
| App-to-app entry points | Authentication/session and user choice | Input validation and effective permissions |

The US, European and rest-of-world policies may differ. Cite the applicable version and feature notice for each timeframe, not an undated contemporary URL.

## Testing plan and defensible conclusions

- Obtain original packages and verify SHA-256 before rebuilding manifests and component inventories.
- Run static class and native-library identification with exact release coordinates.
- Exercise Health Connect and Wallet features using synthetic accounts, empty profiles and explicit user consent.
- Capture network activity under controlled conditions; distinguish background diagnostic traffic and user-initiated feature flows.
- Audit exported components with safe synthetic intents and session-state validation.
- Reconcile component counting and report both the full registration count and the exact rule used.
- Check policy language for the tested feature, jurisdiction and installation date.
See the detailed report ChatGPT Five-Build Security and Privacy Investigation and associated source tables.

## Evidence and references

- R1 Ivy Cyber, ChatGPT: Android Privacy and Security Investigation , detailed report .
- R2 Ivy Cyber, Privacy policies, terms and disclosure crosswalk , source review .
- R3 Ivy Cyber, Build inventory , version-specific counts .
- R4 Ivy Cyber, Component discrepancy , 135 versus 138 .
- R5 Ivy Cyber, Findings register , CG-series claims .
### How to cite

O'Brien S, ChatGPT Android: Privacy and Security Profile, 2025–2026 , Ivy Cyber LLC (30 November 2026), https://github.com/profdiggity/chatgpt-deepseek.


Original research and visualizations: CC0 1.0 Universal. Third-party works retain applicable rights.
