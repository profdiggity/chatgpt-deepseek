<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# DeepSeek: SDK Disclosures, Carrier Agreements and Regulatory Filings

Android privacy and security source addendum | 21 November 2026

Published by Ivy Cyber | Author: Sean O'Brien | sean@ivycyber.com

Research: github.com/profdiggity/chatgpt-deepseek

## Executive assessment

The new material adds unusually specific first-party disclosures about DeepSeek's Android data collection and its external SDK suppliers. It confirms that the software integrates separate components for fraud control, telemetry, carrier authentication and Tencent services. The vendor documentation can now be compared against a preserved five-build Android code inventory, rather than inferred solely from generic privacy-policy wording.

The most sensitive disclosed fields are device and advertising identifiers, application package and running-process information, motion-sensor readings, IP/network metadata and user input. They merit different analysis depending on whether an SDK is installed, invoked during a feature, or observed transmitting data. January 2025 regulator findings provide an independent historical example of actual transfers to Volcano Engine.

## Android evidence across five releases

| Release | Code | Perm. | Comp. | Exported | Classes | Hosts |
| --- | --- | --- | --- | --- | --- | --- |
| 1.0.7 | 36 | 7 | 17 | 4 | 8,704 | 31 |
| 1.4.1 | 110 | 10 | 22 | 5 | 11,680 | 52 |
| 1.7.5 | 172 | 11 | 27 | 5 | 12,669 | 56 |
| 2.0.1 | 206 | 12 | 27 | 5 | 12,710 | 56 |
| 2.8.0 | 298 | 23 | 39 | 10 | 15,744 | 60 |

Counts are taken from archived 01_manifest/summary.json and curated_service_hosts.csv for each build. The host figures are static candidates, not connection counts or data-volume measurements.

## Named SDKs and data categories

| Third party | Purpose | Disclosed data categories |
| --- | --- | --- |
| WeChat Open SDK | WeChat sign-in | Authorization parameters (AppID, code and access token) |
| SM SDK / Shumei | Fraud and risk control on registration and sign-in | Hardware/environment, Android ID, OAID, network/IP, app packages and running processes |
| Growth marketing kit SDK | Analytics and user acquisition | App details, device parameters, IP, operator, MCC/MNC, hardware and OS |
| Application performance monitoring SDK | Performance, device state and troubleshooting | Android ID, CPU/threads, battery, network traffic, IP, user ID and operator |
| Number Authentication SDK | Phone number one-click sign-in | Phone number, SIM, IP, operator, device type and OS |
| Unicom One-Click Login | Phone number one-click sign-in | Phone number, device version, model, selected SIM and IP |
| Tianyi Account SDK | Phone number one-click sign-in | Phone number, IP, network and device information |
| Second Test / FlyVerify SDK | Phone number one-click sign-in | Phone number, OAID, UUID, IDFV, available memory/storage, Wi-Fi/network information |
| Tencent HTTPDNS SDK | Carrier-aware name resolution | IP, network type, operator, system properties, device model/OS |

The Chinese sharing list identifies the providers and scope shown here. Version-specific class namespace counts and representative DEX evidence are retained in the machine-readable matrix. Carrier providers can be represented by bundled URLs or native integration even when their Java code is not counted under a uniquely mapped namespace.

## Material privacy and security observations

### Device identification and process information

Shumei's disclosed anti-fraud inputs include Android ID and OAID, detailed device information, IP and connectivity, plus application package names and running processes. DeepSeek's December 2025 personal-information inventory separately includes accelerometer/gyroscope sensor data and running processes for operations and safety. The exact data fields transmitted by a given app version remain a runtime question; these disclosures establish a strong, testable collection specification.

### Two separate Volcengine functions

DeepSeek's marketing analytics SDK and application-performance monitoring SDK have different stated purposes. The first lists device/system attributes and operator details for analytics. The second lists battery, running threads, network traffic, user IDs and network context for monitoring. An Exodus Pangle signature should not be treated as proof that the app displayed ads or transmitted the same fields to an ad network. The Korean regulator's 2025 findings about Volcano data transfers are a separate, much stronger historical evidence source.

### Phone-number authentication and separate consent

China Unicom's independently accessible policy explains one-click login and phone-number verification, while the provider agreement delegates use of the host application to that application's separate terms. The privacy notice describes separate authorization before SDK invocation and both basic and expandable device/network fields. China Mobile, Tianyi/China Telecom and FlyVerify appear in DeepSeek's SDK list with distinct provider details. Those providers should be tested only in relevant authentication contexts, without assuming every user's device uses each carrier route.

### App permissions versus disclosure table

The April 2026 Chinese permission page lists CAMERA, RECORD_AUDIO and external/media storage permissions, split into six entries or groups. Android 2.8.0 declares 23 manifest permission requests, including routine network, audio/foreground-service and device-specific entries. The two numbers use different categories and do not establish an undisclosed dangerous-permission total. The manifest inventory is authoritative for what the APK requests; the vendor table describes selected user-facing permission purposes.

### Audio, content and training

The user-input inventory explicitly includes text, pictures, files and voice. It also describes prompts and outputs for model training and service optimization. Microphone permission appears in build 1.7.5 and remains in later releases. These facts support examining voice uploads and training controls during dynamic testing; they do not by themselves establish that voiceprint biometrics are extracted.

### Cookie and payment scope

DeepSeek's February 2026 English privacy policy states that its cookie and payment-data categories do not apply to the DeepSeek App. The July 2026 cookie policy describes web cookies, including Shumei-associated identifiers. Those statements can coexist because they concern different interfaces. The research should avoid treating website cookies as proof of the Android app's storage or telemetry mechanics.

### Model and regulatory filings

The Chinese model disclosure lists three filing numbers and links to CAC regulatory announcement pages. Those announcements describe a filing process, not a privacy impact assessment, security certification or approval of the Android binaries. The same model document describes MIT-licensed model weights and inference tooling, which does not establish the application itself is Free/Libre and Open Source Software (FLOSS).

### Historical network and cleartext tests

The historical January 2025 research record and the April 2025 Korean regulator findings should be retained as historical findings. The app's network-security resources and literal HTTP addresses should be retested across releases to resolve the tension between manifest flags and the effective XML configuration. A connection export should associate each hostname and IP with the specific tested release and app action.

## Research crosswalk: CIS Controls v8.1

These are assessment references extracted from the user-supplied CIS Controls Navigator workbook, not a vendor certification or a legal conclusion. The workbook has a nonstandard style definition, so the worksheet XML was read directly and the original XLSX retained.

| Safeguard | Title | Application in this study |
| --- | --- | --- |
| 2.1 | Establish and Maintain a Software Inventory | SDK and native library inventory |
| 3.2 | Establish and Maintain a Data Inventory | Information categories in vendor notices |
| 3.4 | Enforce Data Retention | Retention of logs, identifiers and conversations |
| 3.7 | Establish and Maintain a Data Classification Scheme | Classification of device and user information |
| 3.10 | Encrypt Sensitive Data in Transit | HTTP endpoint and cleartext network configuration |
| 8.2 | Collect Audit Logs | Analytics SDK logging |
| 8.5 | Collect Detailed Audit Logs | Detailed network capture |
| 16.6 | Establish and Maintain a Severity Rating System and Process for Application Vulnerabilities | Security findings prioritization |
| 16.11 | Leverage Vetted Modules or Services for Application Security Components | Embedded authentication and fraud SDKs |
| 16.12 | Implement Code-Level Security Checks | Android static and dynamic analysis |
| 18.4 | Validate Security Measures | Network test validation |

## Carrier policies, contract provenance and retrieval

China Unicom has a readable user agreement and a readable SDK privacy policy, while its protocol2 endpoint functions primarily as an image-based selection page. Tianyi's detail.do endpoint displays the two agreement labels, but the linked show.do pages were not fully retrievable as searchable text. The research register preserves all three URLs rather than asserting their unseen contents. An independent eLawCN repost reproduces a Chinese DeepSeek user agreement effective September 5, 2025, on a page published in November 2025. It is secondary evidence.

## Follow-up testing priorities

- Capture Shumei device and process fields after cold launch and sign-in; distinguish no-account from authenticated behavior.
- Compare Volcengine analytics and APM calls under identical prompts, voice use and app closure.
- Verify consent screens and network requests for each carrier-login SDK in a permitted test region.
- Inspect first-run TLS, HTTP, QUIC, DNS and local storage with repeatable test profiles; preserve traffic logs as PCAPNG.
- Capture the dynamically rendered Tianyi agreements and save original-language HTML/PDF with dated SHA-256 checksums.
## Publication information

Ivy Cyber LLC | Sean O'Brien | sean@ivycyber.com | Research date: 21 November 2026. GPG: 2E12848899B2F463409B95A82C83959AD748331E. Research analysis is released under CC0 1.0 Universal. Third-party PDFs, installers, website content and the CIS workbook retain their respective rights.

ivycyber.com  |  Public GPG key
