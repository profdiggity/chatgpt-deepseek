<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# ChatGPT: SDK, Native Library and Network Endpoint Audit

Code-level assessment across five Android releases

Sean O’Brien  |  Ivy Cyber  |  21 November 2026

## What the packages contain

These APKs contain substantially more third-party code than a simple chat user interface would suggest. The SDK inventory is built from compiled DEX class descriptors and native-library names, supplemented by app-declared configuration and URL strings. Namespaces may be reduced or renamed by the build system, so a smaller class count is not proof that a vendor relationship ended.

## SDK namespace class counts

| Family | Jan 25 | Feb 25 | Aug 25 | Apr 26 | Nov 26 |
| --- | --- | --- | --- | --- | --- |
| Segment | 33 | 33 | 32 | 33 | 63 |
| Sentry | 452 | 489 | 559 | 654 | 815 |
| Statsig | 207 | 236 | 284 | 57 | 3 |
| Datadog | 2 | 2 | 51 | 53 | 46 |
| Bitdrift | 0 | 0 | 0 | 0 | 53 |
| RevenueCat | 834 | 836 | 1720 | 2 | 11 |
| Stripe | 0 | 0 | 650 | 106 | 165 |
| Plaid | 0 | 0 | 0 | 0 | 1087 |
| Very Good Security | 0 | 0 | 0 | 0 | 2 |
| Health Connect | 0 | 0 | 0 | 0 | 6 |
| Google Firebase | 19 | 19 | 18 | 20 | 25 |
| Google Play Services | 203 | 205 | 185 | 40 | 91 |
| Auth0 | 24 | 24 | 25 | 11 | 0 |
| OkHttp | 1 | 1 | 1 | 1 | 4 |
| Ktor | 46 | 45 | 83 | 1 | 37 |
| GMS MLKit | 7 | 7 | 7 | 7 | 8 |

Segment and Sentry are the only two tracker families matched by the supplied Exodus reports across all five builds. This is a scanner classification, not a privacy score. Statsig experimentation, Datadog diagnostics, Firebase installations/messaging, billing, and identity verification should each be evaluated on their own data-flow terms.

## Native libraries: microphone processing and session observability

1.2025.007: libandroidx.graphics.path.so, libimage_processing_util_jni.so, libkrisp-audio-sdk.so, libkrisp_noise_cancellation.so, liblkjingle_peerconnection_so.so, libpairipcore.so, librenderscript-toolkit.so, libsentry-android.so, libsentry.so, libsurface_util_jni.so

1.2025.035: libandroidx.graphics.path.so, libimage_processing_util_jni.so, libkrisp-audio-sdk.so, libkrisp_noise_cancellation.so, liblkjingle_peerconnection_so.so, libpairipcore.so, librenderscript-toolkit.so, libsentry-android.so, libsentry.so, libsurface_util_jni.so

1.2025.238: libandroidx.graphics.path.so, libimage_processing_util_jni.so, libkrisp-audio-sdk.so, libkrisp_noise_cancellation.so, liblkjingle_peerconnection_so.so, libpairipcore.so, librenderscript-toolkit.so, libsentry-android.so, libsentry.so, libsurface_util_jni.so

1.2026.111: libandroidx.graphics.path.so, libdatastore_shared_counter.so, libimage_processing_util_jni.so, liblkjingle_peerconnection_so.so, libpairipcore.so, librenderscript-toolkit.so, libsentry-android.so, libsentry.so, libsmpl_afe.so, libsurface_util_jni.so

1.2026.314: libandroidx.graphics.path.so, libcapture.so, libdatastore_shared_counter.so, libimage_processing_util_jni.so, liblkjingle_peerconnection_so.so, libopenai_xplat_export.so, liborbit_characters_jni.so, libpl_droidsonroids_gif.so, librenderscript-toolkit.so, libsentry-android.so, libsentry.so, libsurface_util_jni.so

The January-through-August binaries include Krisp noise-reduction libraries and a LiveKit/Jingle peer-connection library. The later packages retain peer-connection code but change their native audio processing stack. November includes libcapture.so, associated in compiled code with Bitdrift, and libopenai_xplat_export.so. Those native assets should be included when tracing voice and diagnostic capabilities; relying on the Java/Kotlin package tree alone would miss them.

## Direct service references versus documentation and test strings

The endpoint tables below are exact host references from DEX strings and resources with a review-level classification. They are not an HTTP request log. Domains used only as example strings or links to vendor documentation have been kept distinct from service-address candidates.

### August 2025: reviewed host evidence

| Hostname | Operator / family | Evidence class | URL literals |
| --- | --- | --- | --- |
| ab.chatgpt.com | OpenAI | candidate service | 1 |
| android.chat.openai.com | OpenAI | candidate service | 5 |
| api.openai.com | OpenAI | candidate service | 4 |
| api.revenuecat.com | RevenueCat | SDK service candidate | 1 |
| api.segment.io | Segment | SDK service candidate | 0 |
| api.stripe.com | Stripe | SDK service candidate | 4 |
| auth.openai.com | OpenAI | candidate service | 4 |
| cdn.openai.com | OpenAI | content delivery candidate | 10 |
| chat.openai.com | Unclassified / infer manually | unclassified candidate | 0 |
| chatgpt.com | Unclassified / infer manually | unclassified candidate | 3 |
| cloudflare-dns.com | Cloudflare | candidate infrastructure | 1 |
| console.statsig.com | Unclassified / infer manually | unclassified candidate | 1 |
| datadoghq.com | Unclassified / infer manually | unclassified candidate | 0 |
| docs.sentry.io | Sentry | documentation | 2 |
| docs.stripe.com | Stripe | documentation | 2 |
| errors.stripe.com | Stripe | SDK service candidate | 1 |
| help.openai.com | OpenAI | policy/UX link | 7 |
| hooks.stripe.com | Stripe | SDK service candidate | 4 |
| m.stripe.com | Unclassified / infer manually | unclassified candidate | 1 |
| o33249.ingest.sentry.io | Sentry | SDK service candidate | 1 |
| openai.com | Unclassified / infer manually | unclassified candidate | 2 |
| pay.stripe.com | Unclassified / infer manually | unclassified candidate | 0 |
| platform.openai.com | OpenAI | documentation | 1 |
| q.stripe.com | Unclassified / infer manually | unclassified candidate | 1 |
| r.stripe.com | Unclassified / infer manually | unclassified candidate | 1 |
| realtime.chatgpt.com | OpenAI | candidate service | 2 |
| segment.io | Unclassified / infer manually | unclassified candidate | 0 |
| stripe.com | Unclassified / infer manually | unclassified candidate | 5 |
| support.stripe.com | Stripe | documentation or marketing | 1 |

### November 2026: reviewed host evidence

| Hostname | Operator / family | Evidence class | URL literals |
| --- | --- | --- | --- |
| ab.chatgpt.com | OpenAI | candidate service | 1 |
| analytics.plaid.com | Plaid | SDK service candidate | 1 |
| android.chat.openai.com | OpenAI | candidate service | 6 |
| api.bitdrift.io | Bitdrift | SDK service candidate | 0 |
| api.openai-staging.com | OpenAI | test or staging | 1 |
| api.openai.com | OpenAI | candidate service | 7 |
| api.revenuecat.com | RevenueCat | SDK service candidate | 1 |
| api.segment.io | Segment | SDK service candidate | 0 |
| api.stripe.com | Stripe | SDK service candidate | 29 |
| app.chatgpt.com | OpenAI | possible endpoint or link | 0 |
| auth.openai.com | OpenAI | candidate service | 4 |
| aw.api.openai.com | OpenAI | candidate service | 2 |
| bzr.openai.com | OpenAI | candidate service | 1 |
| cdn.openai.com | OpenAI | content delivery candidate | 33 |
| cdn.platform.openai.com | OpenAI | content delivery candidate | 1 |
| chat.openai.com | Unclassified / infer manually | unclassified candidate | 0 |
| chatgpt-staging.com | OpenAI | test or staging | 2 |
| chatgpt.com | Unclassified / infer manually | unclassified candidate | 31 |
| click.openai.com | Unclassified / infer manually | unclassified candidate | 0 |
| cloudflare-dns.com | Cloudflare | candidate infrastructure | 1 |
| codex-cloud-backend.chatgpt.com | OpenAI | candidate service | 1 |
| codex-cloud-environments.chatgpt.com | OpenAI | candidate service | 1 |
| datadoghq.com | Unclassified / infer manually | unclassified candidate | 0 |
| docs.sentry.io | Sentry | documentation | 2 |
| docs.stripe.com | Stripe | documentation | 2 |
| errors.stripe.com | Stripe | SDK service candidate | 1 |
| help.openai.com | OpenAI | policy/UX link | 43 |
| hooks.stripe.com | Stripe | SDK service candidate | 4 |
| link.openai.com | Unclassified / infer manually | unclassified candidate | 0 |
| m.stripe.com | Unclassified / infer manually | unclassified candidate | 1 |
| multiplayer-u0.api.openai.com | Unclassified / infer manually | unclassified candidate | 0 |
| o33249.ingest.sentry.io | Sentry | SDK service candidate | 1 |
| ogimg.chatgpt.com | Unclassified / infer manually | unclassified candidate | 1 |
| openai.buf.dev | OpenAI / Buf | documentation | 0 |
| openai.com | Unclassified / infer manually | unclassified candidate | 15 |
| plaid.com | Plaid | documentation or marketing | 2 |
| platform.openai.com | OpenAI | documentation | 2 |
| ppm.stripe.com | Unclassified / infer manually | unclassified candidate | 1 |
| privacy.openai.com | OpenAI | policy/UX link | 1 |
| production.plaid.com | Plaid | SDK service candidate | 1 |
| q.stripe.com | Unclassified / infer manually | unclassified candidate | 1 |
| r.openai.com | Unclassified / infer manually | unclassified candidate | 0 |
| r.stripe.com | Unclassified / infer manually | unclassified candidate | 1 |
| realtime.chatgpt.com | OpenAI | candidate service | 0 |
| s.openai.com | Unclassified / infer manually | unclassified candidate | 0 |
| sandbox.plaid.com | Plaid | test or sandbox | 1 |
| segment.io | Unclassified / infer manually | unclassified candidate | 0 |
| status.stripe.com | Stripe | documentation or marketing | 1 |
| stripe.com | Unclassified / infer manually | unclassified candidate | 5 |
| support.stripe.com | Stripe | documentation or marketing | 1 |
| tt.chatgpt.com | Unclassified / infer manually | unclassified candidate | 0 |
| u.email.openai.com | Unclassified / infer manually | unclassified candidate | 0 |
| verygoodproxy.com | Very Good Security | configuration-only | 0 |
| www.chatgpt.com | Unclassified / infer manually | unclassified candidate | 0 |

## Higher-value paths for subsequent traffic matching

The November binary includes android.chat.openai.com backend API paths, api.openai.com authentication and account endpoints, OpenAI real-user-monitoring routes under aw.api.openai.com, and SDK-event routes under bzr.openai.com. Third-party candidates include api.stripe.com, api.revenuecat.com, Sentry ingestion, Plaid analytics, and api.bitdrift.io. Some are embedded only as hostname strings rather than complete URL literals; the source table records that distinction.

The network-security resource names verygoodproxy.com and Android emulator or loopback addresses 10.0.2.2, 10.0.1.1 and localhost. The base setting is cleartextTrafficPermitted=false. This is not an allowlist of contacted hosts and does not, by itself, identify TLS pinning or a particular card-data route.

## Advertising and tracking classifications

A declaration of com.google.android.gms.permission.AD_ID in April 2026 and November 2026 provides access to the advertising identifier under the applicable Android framework rules. The inspected namespace map does not substantiate claims that Google AdMob or a separate mobile attribution SDK is bundled. App text that discusses ads remains relevant evidence of product features, but should not be relabeled as an advertising-SDK match.

## How to read the raw exports

ENDPOINT_REVIEW_BY_BUILD.csv records manual operator classification and the exact count of direct URL literals per host. endpoints_direct_literals.csv includes the literal strings; host_string_hits.csv contains standalone references; native_embedded_urls.csv identifies the APK split and native library where a URL occurs. SDK_FAMILY_COUNTS_PER_BUILD.csv and all_sdk_namespace_prefixes.csv provide code-level context. Values in these files describe static occurrences, not event frequencies or data volume.

## Referenced policies and public sources

POL-12  Named OpenAI subprocessors (Oct 14, 2026)  Official source

POL-13  Named OpenAI subprocessors, April 30, 2025  Official source

POL-15  Consumer data handling and providers  Official source

### Publication and licensing

Published by Ivy Cyber. Author: Sean O’Brien. Contact: sean@ivycyber.com  |  ivycyber.com

GPG: 2E12848899B2F463409B95A82C83959AD748331E

Original Ivy Cyber reporting and analytical tables: CC0 1.0 Universal. Application binaries, external scanner documents, and third-party policy text remain separately licensed.
