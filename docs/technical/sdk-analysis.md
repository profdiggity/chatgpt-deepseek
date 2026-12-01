<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Embedded SDKs and native libraries

The SDK inventory was developed by examining package names and class identifiers in the extracted DEX, resource strings, Android manifests and native objects of the dated application builds. This method can identify embedded code and likely software roles, but it does not establish that every class was loaded or every available collector initialized.

## ChatGPT

The five-build [SDK count table](../../data/secondary_inventories/2026-11-30/chatgpt/sdk_class_counts_by_build.csv) covers Segment, Sentry, Statsig, Datadog, Bitdrift, RevenueCat, Stripe, Plaid, Very Good Security, Health Connect, Firebase, Google Play Services, Auth0 and other families. Among the clearest developments:

- **Segment** analytics and **Sentry** diagnostics are present throughout; Exodus detects both tracker signatures.
- **RevenueCat** supports subscription and entitlement logic. **Statsig** and **Datadog** provide experiment/configuration and observability capabilities.
- **Stripe** enters the visible inventory in 2025. **Plaid** and a small **Very Good Security** namespace appear in the 2026 November inventory. Their roles should be assessed against Wallet terms and payment notices.
- **Bitdrift** appears in November, with 53 matching class identifiers and `libcapture.so`. This supports a device logging/session observability capability, not a claim that entire screen sessions were uploaded.
- **Health Connect** integration is supported by specific permission declarations and record-read method identifiers; use is user- and feature-dependent.
- The early builds include **Krisp noise-reduction** and LiveKit/Jingle peer-connection native libraries; later builds change the audio/media library set.

Individual [August](../../data/secondary_inventories/2026-11-30/chatgpt/1_2025_238/) and [November](../../data/secondary_inventories/2026-11-30/chatgpt/1_2026_314/) CSVs retain the complete reported class-family table, permission list and native library names.

## DeepSeek

The five-build [SDK count table](../../data/secondary_inventories/2026-11-30/deepseek/sdk_class_counts_by_build.csv) includes ByteDance AppLog, ByteDance APM, MobTech/FlyVerify, Tencent/WeChat OpenSDK, Google Firebase, Google Billing, Shumei and hCaptcha. Notable features:

- **Shumei** anti-fraud (`SM SDK`) appears in the first build. Its Chinese disclosure specifies device identifiers, network characteristics, app package/version data and running processes.
- **Volcengine** analytics and application performance monitoring code persists across all releases. Its SDK disclosures distinguish marketing/analytics purposes from diagnostics.
- **MobTech/FlyVerify** and carrier-authentication references are added from the 1.4.1 period.
- **Tencent LiteAV/TRTC** and native media components expand in 2.8.0, with microphone permission having appeared earlier.
- **WeChat** integration is a distinct identity/login pathway, rather than evidence that WeChat received every user's information.

Use the [named Chinese SDK disclosure table](../../data/secondary_inventories/2026-11-30/deepseek/disclosed_sdk_data_categories.csv) to distinguish the developer's explicit data statements from our class observations. Its official source is the [third-party information-sharing list](https://cdn.deepseek.com/policies/zh-CN/third-party-info-sharing-list.html).

## Interpretation

**Class identifiers are not active user counts or tracker counts.** Their value is to identify concrete software components, document change across releases and prioritize instrumented testing. The next pass should focus on telemetry payload redaction, device identifiers, payment and health boundaries, identity/phone-number verification, SDK initialization timing, and authenticated deep-link handling.
