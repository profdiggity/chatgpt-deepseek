<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Android application inspection, 2025-2026

The historical data transcribed in [`builds.csv`](../../data/builds.csv) comes from the version-specific inventories in the supplied November 2026 study. It is not a fresh verification of the original APK bytes. See the version-specific extracted data tables for original source keys and footnotes.

## ChatGPT Android

- Sampled principal releases: **1.2025.007 (code 2500706)**, **1.2025.238 (2523809)**, **1.2026.111 (2611126)** and **1.2026.314 (2631431)**. **1.2025.035 (2503514)** was supplementary.
- Manifest-declared permission counts in principal samples: **23, 31, 31, 85**. November 2026 includes **43 Health Connect permissions** and SEND_SMS but *not* unrestricted READ_SMS or READ_CALL_LOG. These counts do not establish records read, data transmitted or a feature activated.
- Version-specific component counts: **58, 102, 107, 135**; exported components **11, 19, 23, 31**. Export declarations require validation, not assumption of exploitability. The November specimen's research inventory identifies nineteen exported entries with no separately declared permission protection; it excludes the separately protected WhatsApp sticker provider.
- Identified packaged libraries include **Segment, Statsig, Sentry, Datadog, Firebase, Persona and RevenueCat**, with **Stripe** in 2025, and **Plaid, Very Good Security (VGS) and Bitdrift** in November 2026. Identity, payment, crash reporting and telemetry are *not automatically advertising tracking*. The presence of a recording-capable SDK does not prove that a user's screen or chat was recorded.
- November resource analysis identified **five WebView JavaScript bridge classes** and **17 related call sites**, not 17 independent bridge implementations. No unrestricted universal file-URL access was identified in the inspected samples.
- January and February 2025 builds permitted Android backup; inspected later builds disabled it. Backup eligibility does not establish exactly what was backed up.
- November 2026 network-security configuration disallows ordinary cleartext traffic at base level. Entries including `verygoodproxy.com`, `localhost` and emulator `10.0.2.2` do not establish provider connections or cleartext exceptions. Lack of identified certificate pinning is not proof of broken TLS.
- Exodus Privacy identified **Segment and Sentry** signatures in studied packages; such signatures have version- and scanner-specific limits.
- Google Play Data safety disclosures should not be retroactively applied to old builds or assumed equivalent to raw manifests.

The comprehensive five-build ChatGPT inventory separately reports **138** components in 1.2026.314. The public datasets preserve both source counts and document their differing extraction methodology under [`DATA_ISSUES.md`](../../data/DATA_ISSUES.md).

## DeepSeek Android

- Principal samples: **1.0.7 (36)**, **1.4.1 (110)**, **2.0.1 (206)** and **2.8.0 (298)**. **1.7.5 (172)** intermediate, and 1.4.1 **code 107** supplementary. Code 107 and 110 must not be merged.
- Declared permissions: **7, 10, 11, 12, 23** across Jan 2025 / Sep 2025 / Feb 2026 / Apr 2026 / Nov 2026 principal-plus-intermediate sequence. Component counts: **17, 22, 27, 27, 39**; exported: **4, 5, 5, 5, 10**.
- Curated candidate host strings: **31, 52, 56, 56, 60**, derived from static inventories, **not observed connections**. There is *no comparable ChatGPT host-string series* using the same procedure, so n/c does not mean zero.
- Components associated with **ByteDance AppLog**, monitoring, **Shumei**, Tencent/WeChat, and later **MobTech FlyVerify** were identified. Exodus labeled a ByteDance-related signature **Pangle** in some reports; code-namespace inspection found AppLog/performance-monitoring classes, which does not independently demonstrate Pangle ad activity.
- DeepSeek disclosed a domestic-language supplier/SDK list including Tencent-related services, Shumei, Volcengine and carrier-authentication services; it describes possible scenarios and information classes, not proof every vendor received data in each sample.
- The inspected network-security configuration permitted cleartext traffic in several versions; an HTTP fingerprinting endpoint string was present. **No plaintext transfer is established without corresponding captured traffic.** Debug trust anchors alone do not prove production TLS bypass.

## Comparative interpretation

Increasing permission counts do not rank privacy quality: feature expansion, Android API changes, manifest mergers and optional integrations influence counts. Permissions, SDK signatures, configuration, observed traffic and contractual processing all require distinct evidence. The archive does not contain all original APK specimens or full extracts, and no iOS-equivalent comparison was performed.

**Sources:** `obrien_android_static_comparison_2026`, `obrien_android_static_method_2026`, relevant Exodus Privacy reports and `android_network_security_2026`. See [`relevant-sources.bib`](../../bibliography/relevant-sources.bib).
