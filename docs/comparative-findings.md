<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Comparative findings

The client-side expansion is significant for both applications, but the two apps do not expand in identical ways.

| Evidence item | ChatGPT, Jan 2025 | ChatGPT, Nov 2026 | DeepSeek, Jan 2025 | DeepSeek, Nov 2026 |
|---|---:|---:|---:|---:|
| Permission requests | 23 | 85 | 7 | 23 |
| Manifest component registrations | 58 | 138 | 17 | 39 |
| Explicitly exported components | 11 | 31 | 4 | 10 |
| Unique DEX class identifiers | 28,814 | 94,723 | 8,704 | 15,744 |
| Health Connect declarations | 0 | 43 | 0 | 0 |

Source: [build register](../data/builds.csv). The 2026 ChatGPT total of 138 comes from the later five-build reconciliation. A version-specific first-pass report counted 135. See [source reconciliation](source-reconciliation.md).

## ChatGPT

Five application samples show a migration toward broader assistant functions. The newer app includes Health Connect read-related permissions, Plaid and Stripe financial integrations, Bitdrift observability code including native `libcapture.so`, and a larger exported service surface. The 2026.314 sample requests `SEND_SMS` and `CALL_PHONE`, but **not** `READ_SMS` or `READ_CALL_LOG`. Its `verygoodproxy.com` domain-security entry is relevant to payment or tokenization workflows but does not establish actual use. Independent Exodus reports identify Segment and Sentry across all five inspected releases.

## DeepSeek

The five releases and two 1.4.1 variants contain ByteDance/Volcengine monitoring components, Shumei anti-fraud code, Tencent WeChat SDKs and carrier authentication components. Microphone access first appears in **1.7.5**; the November 2.8.0 release adds the larger Tencent LiteAV/TRTC real-time media stack. Android backup is enabled in the earliest sample and disabled later. The embedded HTTP anti-fraud URL and a carrier pretoken URL warrant transport testing because the network-security resource permits cleartext in its base policy.

## Comparison of published disclosures

The policy and terms collections show that a single app store description cannot stand in for the full disclosure record. DeepSeek's Chinese SDK list is more granular about named processors and personal information types than its general English consumer privacy policy. OpenAI has separate product and jurisdictional notices, including later Health and Wallet notices, but the available consumer notices do not enumerate every embedded SDK field or telemetry event.

## Independent historic findings

The South Korean regulator documented that DeepSeek sent user inputs and device, application and network information to Volcano Engine in its earlier service implementation. It also documented remediation, including a reported April 10, 2025 cutoff for new user-input transfers. These are dated regulatory findings about particular practices, not extrapolations from the later APK's class table.

## Interpretive rule

A legal or policy conclusion requires a specific data operation, responsible party, applicable rule and supportable evidence. A capability or third-party software label alone is not proof of a particular transfer or breach. The four evidence layers in this repository permit those questions to be asked using the same standard for both providers.
