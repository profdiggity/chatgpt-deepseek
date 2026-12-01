<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->
# DeepSeek Android

**Sean O'Brien | Ivy Cyber LLC | 30 November 2026**

**Printable report:** [PDF](../pdf/deepseek-android-privacy-2026.pdf) · **Full report:** [HTML](../html/deepseek-android-privacy-2026.html)

## Executive summary

IVY CYBER / TECHNICAL APPLICATION REPORT DeepSeek Android Privacy, SDK ecosystem and dated regulatory findings across six preserved packages Sean O'Brien  |  Ivy Cyber LLC 30 November 2026  |  IC-DS-2026-11 https://ivycyber.com  |  sean@ivycyber.com What this report establishes A version-aware account of anti-fraud services, telemetry, carrier authentication, real-time media, policy disclosures and historically established transfers. Preserved packages 6 Includes separate 1.4.1 builds Latest permissions 23 Version 2.8.0 Historical finding PIPC April 2025 regulatory record GPG: 2E12848899B2F463409B95A82C83959AD748331E  |  Original Ivy Cyber research: CC0 1.0 Universal. External sources retain rights.

## Key findings and independently verified history

DeepSeek's Android builds expanded their fraud-prevention, phone authentication and real-time media capabilities while retaining extensive third-party service code.

South Korea's PIPC provides separate historical evidence that DeepSeek transferred particular information to Beijing Volcano Engine Technology in early 2025 and subsequently took remedial steps. This finding is stronger than SDK presence alone but must not be projected automatically onto late-2026 releases. [R1]

The September 2025 1.4.1 code-107 standalone APK and code-110 XAPK have distinct manifests, hashes and component counts. All six analyzed packages remain separate in the public inventories.

## Six preserved Android packages

| Release | Period | Permissions | Components | Exported |
| --- | --- | --- | --- | --- |
| 1.0.7 (36) | 2025-01 | 7 | 17 | 4 |
| 1.4.1 (107) | 2025-09 | 9 | 19 | 5 |
| 1.4.1 (110) | 2025-09 | 10 | 22 | 5 |
| 1.7.5 (172) | 2026-02 | 11 | 27 | 5 |
| 2.0.1 (206) | 2026-04 | 12 | 27 | 5 |
| 2.8.0 (298) | 2026-11 | 23 | 39 | 10 |

Six sample packages represent five named versions. Code 107 and code 110 are both 1.4.1 and must not be merged. This chart shows declared permissions, not observed usage.

### Critical chronology

Microphone permission appears by 1.7.5 (code 172), not first in 2.8.0. The November package retains microphone access and adds Bluetooth/real-time media-related functionality including Tencent LiteAV. Earlier versions already include Shumei and ByteDance software families.

## SDKs and service relationships

### Fraud prevention and application telemetry

Shumei anti-fraud classes and native libraries appear in the inventories. ByteDance AppLog and application-performance monitoring are also present. These are different from the network evidence reported by PIPC and should be treated as distinct evidence layers. [R1, R4]

### Carrier authentication

FlyVerify/MobTech and Chinese mobile-carrier service references appear in later builds. A package may contain multiple authentication paths; code and URL literals alone do not prove that each was exercised or sent specific user identifiers.

### Real-time media and sharing

Version 2.8.0 includes Tencent LiteAV and additional audio/media-related native libraries. Expanded exported share, login and callback surfaces warrant validation, without alleging a successful exploit.

| SDK or service family | Static or document finding | Unanswered question |
| --- | --- | --- |
| Shumei | Fraud/risk code and official Chinese SDK disclosure | Actual fields sent during risk checks |
| Volcengine / ByteDance | AppLog and APM class/native evidence | Event payloads and runtime recipients |
| Carrier login | FlyVerify and carrier endpoint strings | When a user chooses carrier auth |
| Tencent LiteAV | November real-time audio/video code | Feature-triggered audio data and consent |

## Transport security and policy specifics

### Cleartext configuration

Retained compiled XML sets cleartextTrafficPermitted="true" at the base level in the examined DeepSeek builds; several later manifest settings also state usesCleartextTraffic="false" . Direct transport tests are needed to identify effective behavior for particular requests. Source inspection recovered early obfuscated XML resource names as well as later readable paths.

### HTTP strings

Static string inventories contain http://fp-it-tracker.fengkongcloud.com/v3/tracker and an HTTP China Mobile pretoken route. A string in a binary is not a captured request, but it supplies a concrete transport-verification target.

### Chinese third-party disclosures

The Chinese SDK list describes Shumei risk assessment, Volcengine analytics/performance services and carrier verification providers. Its specificity raises a real transparency and accountability question for users who consult only the shorter international consumer policy. The current Chinese list must not be assumed to describe every historic installed build.

Do not turn host lists into claims about traffic volumes, geographic data transfer percentages or unverified processor activity. [R3]

## Regulatory corroboration and remedies

South Korea's Personal Information Protection Commission identified transfers of user input and device/network/application information to Volcano Engine, along with transparency and legal-basis issues during its examination. The regulator reported DeepSeek stopped transferring user inputs to Volcano on 10 April 2025. This date is a remediation milestone, not proof that every other data practice stopped. [R1]

### Questions for South African accountability

- Which responsible party determines collection and retention purposes?
- What disclosure identifies independent processors, the data categories and recipient countries?
- Can a data subject determine whether an embedded service actually receives information?
- Which records could substantiate an access, objection or deletion request?
Legal conclusions require application of POPIA's relevant duties to a particular processing operation. This report does not determine that all DeepSeek processing violates POPIA.

## Source references and next steps

- R1 South Korea PIPC, April 2025 examination findings .
- R2 DeepSeek, Chinese third-party information-sharing list (date-specific interpretation required).
- R3 Ivy Cyber, five-release investigation and source register .
- R4 Ivy Cyber, six sample package versions and SDK inventories .
- R5 Ivy Cyber, historical regulatory synthesis .
### Recommended citation

O'Brien S, DeepSeek Android: Privacy, SDKs and Historical Regulatory Findings , Ivy Cyber LLC (30 November 2026), https://github.com/profdiggity/chatgpt-deepseek.

### Verification priorities

Controlled transport tests of identified HTTP routes; SDK initialization and data-category confirmation; safe intent-validation of exported components; policy provenance and cross-border disclosure review.


Original research and visualizations: CC0 1.0 Universal. Third-party works retain applicable rights.
