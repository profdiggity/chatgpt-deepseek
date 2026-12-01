<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# ChatGPT and DeepSeek compared, by period

Source table: `data/comparison/comparison_by_period.csv`.

| | Jan 2025 | Aug/Sep 2025 | Apr 2026 | Nov 2026 |
|---|---|---|---|---|
| Builds (ChatGPT / DeepSeek) | 1.2025.007 / 1.0.7 | 1.2025.238 / 1.4.1 | 1.2026.111 / 2.0.1 | 1.2026.314 / 2.8.0 |
| Declared permissions | 23 / 7 | 31 / 10 | 31 / 12 | 85 / 23 |
| Third-party SDK families | 10 / 4 | 13 / 6 | 12 / 6 | 14 / 7 |
| Third-party organizations in code | 12 / 4 | 25 / 10 | 23 / 10 | 32 / 10 |
| Exported components | 11 / 4 | 19 / 5 | 23 / 5 | 31 / 10 |
| Cleartext HTTP | disallowed / permitted | disallowed / permitted | disallowed / permitted | disallowed / permitted |
| Certificate pinning | none / none | none / none | none / none | none / none |
| Exodus signatures | Segment, Sentry / ByteDance code | same | same | same |

## Different risks, not one scale of risk

**DeepSeek's application stayed comparatively small, growing from 7 to 23 permissions.** Its risks lie elsewhere:
* *SDKs:* every version bundles ByteDance's analytics and performance monitoring and Shumei's device fingerprinting.
* *Shumei:* DeepSeek's own Chinese disclosure says Shumei collects device identifiers and the names of installed applications.
* *Device identifiers:* its code reads the advertising identifier and the hardware serial number in every version, and the IMEI in 2025.
* *Transport:* every version permits unencrypted HTTP, including a plain-HTTP address for the fingerprinting service.
* *Network:* the January 2025 analysis found about 30 per cent of traffic going to servers in mainland China, with more routed through servers in Germany owned by Alibaba's Taobao, and connections to TikTok, Tencent and ByteDance.

**ChatGPT's application began larger and grew far faster.**
* *Constant core:* United States analytics, experimentation, session replay and monitoring.
* *By November 2026:*
  * health data (43 Health Connect permissions)
  * sending text messages and placing calls
  * reading other apps' notifications
  * receiving screenshots of other apps when invoked as the assistant
  * precise location and the advertising identifier
  * in-app advertising with ad history and personalization
  * payments and bank linking
  * a second session-replay service

**The difference.** DeepSeek's risk is concentrated in device fingerprinting, hardware identifiers and weak transport settings tied to Chinese service providers. ChatGPT's lies in the breadth of personal data it is equipped to reach and in the advertising and analytics infrastructure around it.

## Disclosures

Neither developer's policies describe what its application is built to do.

* *OpenAI.* The policy that governs users outside the United States and Europe never describes SMS, calls, notification or screen access, session replay or bank linking. From April 2026 it denied processing for "targeted advertising" while the app carried an ad-personalization interface.
* *DeepSeek.* Its English policy is less specific than its Chinese disclosures. Neither language mentions the IMEI or serial number that the code reads.
* *Contracts.* Both developers' terms point users to their home legal systems: California law and United States arbitration for OpenAI, the law of mainland China and the courts of Hangzhou for DeepSeek.
