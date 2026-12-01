<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# DeepSeek: Privacy Policies, Terms and Android Implementation

Historical policy crosswalk and regulatory evidence  |  21 November 2026  |  Ivy Cyber  |  Sean O’Brien

## Document chronology and jurisdiction

| Document | Publication/effective date | Role in comparison |
| --- | --- | --- |
| English privacy policy | 14 Feb 2025 | 2025 policy baseline for September build |
| Chinese consumer agreement | 5 Sep 2025 | Chinese-language consumer terms |
| English + Chinese privacy policies | 10 Feb 2026 | 2026 policy for later builds |
| English Terms of Use | 27 Mar 2026 | English-language consumer terms |
| Chinese SDK sharing list | Current list | Detailed SDK/personal-data recipients |
| Google Play Data safety | Current listing | Developer-supplied application disclosure |

## Most consequential policy and implementation comparisons

### Controller and territory

Earlier policy: 2025 English policy names Hangzhou DeepSeek as controller and specifies storage in China

Later policy or supplementary disclosure: 2026 English policy again says personal data is directly collected, processed and stored in PRC

Android or independent finding: All builds contain DeepSeek first-party endpoints, plus separate support SDKs

Research implication: Controller location is distinct from the location of each individual endpoint.  Sources: D01 D02

### Device and network identifiers

Earlier policy: Device model, operating system, IP address, unique IDs, diagnostic logs and network details expressly listed

Later policy or supplementary disclosure: Same categories continued in 2026

Android or independent finding: ByteDance AppLog/APM, Shumei and the carrier login SDKs are present in the relevant APKs

Research implication: Test exact fields collected during fresh installation and sign-in.  Sources: D01 D02 D04

### App and process inventories

Earlier policy: General policy emphasizes device/network information, without an itemized SDK-level installed-app disclosure

Later policy or supplementary disclosure: Chinese third-party SDK list specifies app package/version and running process information for Shumei

Android or independent finding: Shumei class identifiers and libsmsdk.so persist in each build

Research implication: SDK-specific disclosure is more granular than the general policy.  Sources: D04

### User input and prompts

Earlier policy: Inputs, chat history and uploaded files expressly included; model improvement uses interactions

Later policy or supplementary disclosure: Later policy discusses voice/photo inputs and states no extraction of biometric identifiers

Android or independent finding: Prompt content is handled in centralized “cloud” services; 1.7.5 adds RECORD_AUDIO; 2.8.0 includes Tencent media stack

Research implication: Separate stored audio content from biometric identification claims.  Sources: D01 D02

### Model training

Earlier policy: 2025 policy describes using inputs and usage to develop/train models

Later policy or supplementary disclosure: 2026 policy expands or clarifies opt-out choices

Android or independent finding: No Android manifest permission alone settles backend training treatment

Research implication: Capture in-app setting and test with synthetic prompts.  Sources: D01 D02 D03

### Subprocessors and SDK transparency

Earlier policy: General service-provider categories without complete vendor-level matrix

Later policy or supplementary disclosure: Chinese SDK list names Shumei, Volcengine, WeChat, carrier SDKs, MobTech/FlyVerify and Tencent HTTPDNS

Android or independent finding: Named SDKs or related domains are present in various builds; not every component is present from launch

Research implication: Current list expressly says historical app versions can differ.  Sources: D01 D04

### International transfers

Earlier policy: 2025 policy identifies storage on PRC servers

Later policy or supplementary disclosure: 2026 policy makes processing/storage in PRC explicit

Android or independent finding: Vendor and server geography cannot be inferred from national company ownership alone

Research implication: Independent regulator documented particular historical transfers.  Sources: D01 D02 R01

### Children and age

Earlier policy: 2025 policy says services not aimed under 14 and calls for guardian participation for ages 14–17

Later policy or supplementary disclosure: 2026 policy says services are not aimed at children and does not knowingly process their data

Android or independent finding: APK has no special universal child-monitoring bypass evidenced in the manifest

Research implication: Do not conflate app-store Teen rating with verified parental controls.  Sources: D01 D02

### Advertising disclosures

Earlier policy: General policy discusses device identifiers, service providers, model improvement, without device-level tracker inventory

Later policy or supplementary disclosure: Google Play current page states device/other IDs may be shared; Chinese SDK list names growth marketing kit

Android or independent finding: Exodus Pangle signature in four scanned versions; ByteDance AppLog has separate identifiers

Research implication: Scanner signature not a network-contact measurement.  Sources: X01 X02 X03 X04 D04 D07

### Carrier authentication

Earlier policy: General policy describes login/linked providers in broad terms

Later policy or supplementary disclosure: Chinese list names China Mobile, China Unicom, China Telecom and MobTech one-click verification SDKs

Android or independent finding: 1.4.1 adds FlyVerify; carrier endpoints and HTTP pretoken route in strings

Research implication: Test carrier path only on consented synthetic SIM/device profiles.  Sources: D01 D04 R03

### Performance and telemetry

Earlier policy: Policy explicitly permits diagnostics and security monitoring

Later policy or supplementary disclosure: Chinese list itemizes CPU, thread, battery, network traffic and user ID in Volcengine APM

Android or independent finding: libapminsighta/b.so and libvolc_log.so found across versions

Research implication: Log payload and third-party destination per SDK, not only vendor names.  Sources: D01 D04

### Fraud prevention

Earlier policy: General policy permits detecting misuse and fraud

Later policy or supplementary disclosure: Chinese list names Shumei device/app/process enumeration during registration/login

Android or independent finding: libsm sdk and fengkongcloud endpoints appear across builds, including literal HTTP tracker

Research implication: Use reproducible capture to determine fields and transport.  Sources: D04 R01

### Voice and real-time media

Earlier policy: 2025 policy predates version 2.8.0 features

Later policy or supplementary disclosure: 2026 policy includes voice/photo content disclosures

Android or independent finding: Tencent LiteAV/TRTC present in 2.8.0, microphone permission since 1.7.5

Research implication: Capture recording, permission prompt, endpoint, and backend processing separately.  Sources: D02 D03

### Deletion and retention

Earlier policy: 2025 policy describes rights and retention tied to account and legal needs

Later policy or supplementary disclosure: 2026 continues rights and data retention clauses

Android or independent finding: Static APK cannot establish server deletion or model data erasure

Research implication: Perform user-facing workflow audit and subject-access request when authorized.  Sources: D01 D02

### Terms vs privacy policy

Earlier policy: Sep 2025 Chinese terms contain usage restrictions and refer to privacy policy

Later policy or supplementary disclosure: Mar 2026 English terms add specific current language about inputs, outputs and restrictions

Android or independent finding: Android package version proves capabilities, not contractual acceptance

Research implication: Avoid assuming these two language editions are identical.  Sources: D05 D06

### Regulator findings

Earlier policy: Korean regulator found third-party transfers and insufficient early transparency in 2025

Later policy or supplementary disclosure: DeepSeek said prompt-data transfer to Volcano stopped on 10 Apr 2025

Android or independent finding: Corroborates historical privacy investigation while separate from supplied January contact list

Research implication: Quote regulator’s dated findings precisely; do not generalize to 2026.  Sources: R01 R02

## DeepSeek’s Chinese third-party list, translated summaries

Translations below summarize the named data categories and purposes of the Chinese-language list. They are research translations, not official English contractual versions. This list is explicit that current SDK arrangements can differ from earlier app versions.

| SDK / operator | Personal information disclosed | Purpose |
| --- | --- | --- |
| WeChat Open SDK / Shenzhen Tencent Computer Systems | Authorization parameters: AppID, code, access_token | WeChat login |
| SM SDK / Beijing Shumei Shidai Technology | Device settings/environment, Android ID/OAID/IDFV, network/IP, app packages/versions and running processes | Risk control / anti-fraud at registration and login |
| Growth marketing kit SDK / Beijing Volcengine Technology | Device identifiers, app info, device hardware/system, operator, MCC/MNC, IP | Data analytics |
| Application performance monitoring SDK / Beijing Volcengine Technology | Android ID, CPU/threads, battery, network traffic, user ID, IP and operator | Performance monitoring and device diagnostics |
| Number authentication SDK / China Mobile | Phone number, SIM state, network type, IP, hardware model | One-click carrier sign-in |
| Unicom one-click login SDK / China Unicom | Phone number, device version/model, chosen SIM and IP | One-click carrier sign-in |
| Tianyi account authentication SDK / China Telecom | Phone number, IP, network/device information | One-click carrier sign-in |
| FlyVerify SDK / MobTech / Shanghai Zhangzhitao | Phone number, OAID/UUID, model, memory, storage, Wi-Fi, network/operator info | One-click phone login |
| Tencent HTTPDNS Android SDK / Tencent Cloud Computing (Beijing) | IP, network type, operator, model, system settings | Mobile domain-name resolution |

## Regulatory evidence in chronological context

South Korea’s PIPC stated in April 2025 that DeepSeek had transferred user-input text and device, network and application information to Volcano and had not initially provided sufficient cross-border disclosures or valid legal basis for Korean users. The agency says that DeepSeek ended prompt-input transfers to Volcano on April 10. That is a finding about historical service operation, not an inference from embedded APK endpoints. [R01]

The February 2025 AP investigation independently confirmed China Mobile-related login code links. Separate historical capture records identify contacts attributed to Tencent, TikTok, ByteDance, Taobao and Cloudflare. These sources are preserved as complementary, not interchangeable, kinds of evidence. [R03]

## Source register

[D01] DeepSeek privacy policy, English, 14 February 2025: Official source  contemporary privacy disclosure for September 2025 build; earliest verified English historical page

[D02] DeepSeek privacy policy, English, 10 February 2026: Official source  2026 policy for later builds

[D03] DeepSeek privacy policy, Chinese, 10 February 2026: Official source  jurisdiction-specific wording and voice handling

[D04] DeepSeek third-party information-sharing list, Chinese: Official source  identified SDK operators, categories, scenarios and recipients; current listing may differ for historical builds

[D05] DeepSeek user agreement, Chinese, 5 September 2025: Official source  historical Chinese-language consumer agreement

[D06] DeepSeek Terms of Use, English, 27 March 2026: Official source  English current agreement for late-2026 period

[D07] DeepSeek Google Play listing and developer Data safety: Official source  developer-supplied current disclosure

[R01] South Korea PIPC status examination findings, April 2025: Official source  independent regulator investigation documenting transferred information

[R02] South Korea PIPC interim DeepSeek update, February 2025: Official source  interim regulator findings and app-store suspension

[R03] Associated Press: DeepSeek and China Mobile code review, 5 February 2025: Official source  independent researcher verification of China Mobile sign-in linkage

[R04] Yonhap, April 24 2025, PIPC findings: Official source  news corroboration of regulator findings

[R05] WIRED, early 2025 DeepSeek privacy reporting: Official source  secondary journalism discussing contemporary third-party concerns

[X01] Exodus 1.4.1, versionCode 110: Official source  Pangle static signature; base APK hash matched

[X02] Exodus 1.7.5, versionCode 172: Official source  Pangle static signature; base APK hash matched

[X03] Exodus 2.0.1, versionCode 206: Official source  Pangle static signature; base APK hash matched

[X04] Exodus 2.8.0, versionCode 298: Official source  Pangle static signature; base APK hash matched in supplied capture

## Publisher and licensing

Ivy Cyber  |  Sean O’Brien  |  ivycyber.com  |  sean@ivycyber.com

GPG: 2E12848899B2F463409B95A82C83959AD748331E

Original Ivy Cyber reporting and analytical compilation: CC0 1.0 Universal. Source applications, third-party scanner reports, and referenced publications retain their respective rights.
