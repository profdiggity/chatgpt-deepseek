<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# ChatGPT: Android Privacy and Security Investigation

Five-build examination | January 2025 to November 2026

Sean O’Brien  |  Ivy Cyber  |  21 November 2026

## Executive findings

Across five Android releases, ChatGPT developed from a comparatively narrow conversation client into a much broader assistant with integrations for voice, payments, app-to-app sharing, and health information. The most revealing changes are not only the size of the application but the number of distinct systems it can reach and the accompanying shifts in OpenAI’s published privacy terms.

The August 31, 2025 and November 2026 snapshots are the principal comparison. Three additional builds provide a release-by-release trail for identifying when permissions and SDK families appeared. The complete original installers, independent scanner PDFs, decoded manifests, native-library inventories, and indexed code strings are preserved in the evidence archive.

| Version | Period | Permission requests | Components | Exported | Classes |
| --- | --- | --- | --- | --- | --- |
| 1.2025.007 | Jan 2025 | 23 | 58 | 11 | 28,814 |
| 1.2025.035 | Feb 2025 | 23 | 57 | 11 | 29,877 |
| 1.2025.238 | 31 Aug 2025 | 31 | 102 | 19 | 41,833 |
| 1.2026.111 | Apr 2026 | 31 | 107 | 23 | 45,409 |
| 1.2026.314 | Nov 2026 | 85 | 138 | 31 | 94,723 |

The counts are reported from the retained Android manifest analyses. The November application requests 85 platform permissions and defines an additional application-specific permission. The comprehensive analysis reports 138 component registrations and 31 exported components; a separate component inventory has 135 rows. The difference requires source-level reconciliation before the registration total can be treated as independently reproduced.

## 1. Persistent analytics and monitoring

Segment and Sentry appear in every examined APK and are the two tracker families identified by Exodus Privacy. That is not the complete third-party software picture. The class inventories also contain Statsig, RevenueCat, Firebase, and Datadog, while the latest package adds Bitdrift. The question for a privacy review is more precise than a tracker count: what events and identifiers are collected, what payload is attached, and whether prompts or other sensitive content can enter a diagnostic or replay stream.

The November package contains 53 Bitdrift class identifiers and the native library libcapture.so. This is meaningful evidence of an observability or session-capture implementation. It warrants targeted inspection of redaction and capture triggers. It should not be assumed to be continuously recording the screen or uploading conversations without a feature-level test.

## 2. Sensitive device access and user choices

Early builds declare camera, microphone, approximate location, contacts, calendar, and screen-capture-related services. Precise location and biometrics appear by August 2025. April 2026 introduces an advertising identifier permission; November adds broad Health Connect access, an expanded telephony surface, notification-related functionality, and assist-structure access. These are distinct capabilities with different Android consent and eligibility rules.

The November Health Connect integration has 43 read-related permission declarations, including history and background access. Compiled HealthConnectManager methods include readRecords and aggregation. OpenAI’s November Health notice describes connected health data and the choices available to users, but those choices should be tested against actual permission screens and data flows. Importantly, the notice distinguishes synced health records from conversations derived from that information when discussing model improvement.

The November manifest requests SEND_SMS, CALL_PHONE, and MANAGE_OWN_CALLS. Compiled method references include sendTextMessage and sendMultipartTextMessage. The package does not request READ_SMS or READ_CALL_LOG. The functionality deserves a direct consent and flow review, particularly because some interface strings discuss reading messages even though the corresponding permission is absent from this inspected build.

## 3. Payments, identity, and a new tokenization surface

RevenueCat is present throughout the period. Stripe enters the visible SDK inventory by August 2025, and the November release contains Plaid account-linking code together with references to Very Good Security (VGS). The November network-security configuration names verygoodproxy.com, alongside development addresses, and explicitly disallows cleartext traffic at the base level. A domain entry is configuration, not a recorded connection; its presence nevertheless gives investigators a concrete name to check when tracing the payment flow.

OpenAI’s Wallet Privacy Notice, effective November 12, 2026, offers the most useful feature-specific policy account. It describes card details being collected by a service provider and OpenAI receiving tokenized credentials and limited card information. It also describes merchant, payment-network, and security-related disclosures. The policy explains the commercial purpose behind several of the software integrations more clearly than a generic privacy policy can.

## 4. Advertising and identity data

An Android advertising-ID permission appears from the April 2026 build onward, and later app strings mention sponsored content, personalization, and ad-history controls. The code inventory does not establish that Google AdMob is bundled, and an AD_ID permission should not be mistaken for evidence of a particular advertising SDK. Instead, the investigation should compare first-party personalization and measurement mechanisms with the advertising disclosures made in OpenAI’s 2026 consumer privacy policies.

Those policies distinguish ad personalization for Free and Go users from the separate use of conversations for model improvement. The privacy question is whether the controls, notices, and data boundaries are implemented in ways users can understand. The application’s event, telemetry, and configuration code offers a practical starting point for testing that question.

## 5. Android security posture

The original January and February 2025 manifests allow Android backup; the August build and subsequent releases set allowBackup to false. From November 2026, a dedicated network-security resource explicitly disables cleartext traffic by default. These are useful defensive settings, although they do not settle the security of cached content, user-selected exports, or any individual third-party SDK connection.

The exported-component inventory expands to 31 in November. It includes authentication and payment return activities, assistant-related services, an SMS/telecom integration surface, Health Connect rationale handlers, and a WhatsApp sticker provider. The sticker provider has an explicit WhatsApp read-permission protection; other entries are intended as externally callable activities but still need validation of incoming parameters. No unverified exploit is asserted.

## 6. Network destinations and static provenance

Source code contains OpenAI backends and account services, plus analytics, billing, identity-verification, and payment-provider addresses. For November, the curated review contains 54 host references across different evidence strengths. Documentation pages, development or sandbox domains, policy links, SDK templates, and likely service destinations are individually labeled in ENDPOINT_REVIEW_BY_BUILD.csv. The archive also retains unfiltered URL strings and native-library references.

This distinction is important to the forthcoming dynamic investigation. A list of hostname strings answers which services may be supported by an APK; it does not by itself answer how many bytes left a device, which hosts were contacted, or where a receiving server was physically located. The earlier documented January 2025 DeepSeek network observations remain a valid historical source record, but are not substituted for ChatGPT network traces.

## 7. Privacy policies and product claims

For the early 2025 releases, the December 2024 consumer terms and archived November 2024 privacy materials provide the historical baseline. The August 2025 build is paired with the June 27, 2025 rest-of-world privacy revision. The April 2026 and November 2026 applications are compared with dated 2026 policies, including jurisdiction-specific US and European editions. This avoids the error of projecting a later advertising or health disclosure backward onto a 2025 application.

The general policy describes personal data categories and recipient roles. The separate Health and Wallet notices go further in describing connected records and financial credentials. Neither the broad consumer policy nor the named business/API subprocessor list provides an exhaustive map from each Android SDK to the precise data it handles. That is the documentary gap the code and later packet capture are positioned to examine.

## 8. Findings to prioritize in the next investigation

F01  Segment and Sentry telemetry. Determine collected fields and prompt/PII redaction; scanner matches do not show runtime events

F02  Bitdrift native session telemetry. Test session capture scope, scrubbing, event pipeline and opt-outs

F03  Health Connect broad read surface. Review consent granularity and data segregation against supplemental notice

F04  Payment/identity data flows. Map payment data processors, tokenization and fraud signals

F05  SMS send and calling functions. Investigate user initiation and background behavior; no inbox-read permission

F06  Location expansion. Map prompt triggers, GPS vs IP, third-party recipients and notice

F07  Assistant/screen content and notification hooks. Boundary between screen/device information and model input

F08  Advertising and identification. Check use of ad identifier and settings; avoid calling it Google Ads SDK evidence

F09  Auth redirect and deep-link entry points. Check URL verification, parameters, token binding and redirect validation

F10  WhatsApp sticker provider. Verify grant enforcement and shared URI scope; no exploit established

F11  Backup settings. Review exclusions and local token/attachment handling

F12  Network-security configuration. Inspect TLS/pinning behavior, developer trust anchors; config not a connection log

## Methods and source integrity

We rechecked the SHA-256 of all five original XAPK distributions and their internal base APKs. The manifests and class inventories were reconciled to the supplied five-build extraction. These checks connect the reported release labels to specific application bytes and to their independent Exodus and VirusTotal records. Machine-readable data and source files in this package permit independent re-analysis.

## Referenced policies and public sources

POL-01  Archived November 4, 2024 policy  Official source

POL-02  Rest-of-world terms effective December 11, 2024  Official source

POL-03  Rest-of-world revision June 27, 2025  Official source

POL-04  US privacy policy April 1, 2026  Official source

POL-05  Rest-of-world consumer terms effective January 1, 2026  Official source

POL-06  US revision September 10, 2026  Official source

POL-07  Europe revision August 24, 2026  Official source

POL-09  Health Privacy Notice updated November 19, 2026  Official source

POL-10  Wallet Privacy Notice effective November 12, 2026  Official source

POL-12  Named OpenAI subprocessors (Oct 14, 2026)  Official source

POL-14  ChatGPT Google Play Data safety  Official source

### Publication and licensing

Published by Ivy Cyber. Author: Sean O’Brien. Contact: sean@ivycyber.com  |  ivycyber.com

GPG: 2E12848899B2F463409B95A82C83959AD748331E

Original Ivy Cyber reporting and analytical tables: CC0 1.0 Universal. Application binaries, external scanner documents, and third-party policy text remain separately licensed.
