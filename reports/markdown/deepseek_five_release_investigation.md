<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# DeepSeek: Android App Privacy and Security Investigation

Five releases, January 2025 to November 2026  |  21 November 2026  |  Ivy Cyber  |  Sean O’Brien

## Executive summary

DeepSeek’s Android app relies on a centralized “cloud” model and incorporates extensive supporting code for analytics, anti-fraud checks, login, payments and communications. Ivy Cyber examined five releases of com.deepseek.chat using original Android APK/XAPK packages, independent Exodus and VirusTotal records, company disclosures and historical network evidence. The examination follows the changes from version 1.0.7 through 2.8.0, while retaining both distinct 1.4.1 packages in the technical archive.

The earliest package already contains ByteDance AppLog and APM components, Shumei anti-fraud code and WeChat integration. In subsequent releases, MobTech/FlyVerify and carrier authentication are added. The November 2026 package incorporates Tencent LiteAV real-time media and substantially more Android permissions. Four Exodus reports identify Pangle’s code signature, though Exodus does not establish that an advertising transaction occurred.

The historical concerns extend beyond static APK strings. In April 2025, South Korea’s privacy regulator documented transfers of DeepSeek user-input, application, device and network information to Beijing Volcano Engine Technology, along with shortcomings in transparency and consent. Its conclusions independently strengthen the early investigation and give the app’s third-party relationships a concrete evidentiary context. [R01]

## Verified build chronology

| Release | Code | Perm. | Comp. | Exported | DEX classes |
| --- | --- | --- | --- | --- | --- |
| 1.0.7 (Jan 2025) | 36 | 7 | 17 | 4 | 8704 |
| 1.4.1 (Sep 2025) | 110 | 10 | 22 | 5 | 11680 |
| 1.7.5 (Feb 2026) | 172 | 11 | 27 | 5 | 12669 |
| 2.0.1 (Apr 2026) | 206 | 12 | 27 | 5 | 12710 |
| 2.8.0 (Nov 2026) | 298 | 23 | 39 | 10 | 15744 |

A second 1.4.1 package (versionCode 107, standalone APK) is also preserved and analyzed. Its core SDK stack is similar; it declares nine permissions and 19 components, compared with ten and 22 in the code-110 XAPK that matches Exodus. The two samples have different SHA-256 hashes and are never merged as identical binaries.

## Findings at a glance

- DS-01 | Historical third-party transfer confirmed by regulator. PIPC documented DeepSeek transfers of prompts and device/network/application information to Volcano.
- DS-02 | HTTP tracking route embedded from first APK. http://fp-it-tracker.fengkongcloud.com/v3/tracker appears in APK strings.
- DS-03 | Manifest and network-security policy discrepancy. Recent manifests state cleartext false; XML base-config sets true.
- DS-04 | Shumei potentially collects app/process inventory. DeepSeek lists app package/version and running processes in SM SDK disclosure.
- DS-05 | Expanded microphone and Tencent real-time media. RECORD_AUDIO appears by 1.7.5; Tencent LiteAV is bundled in 2.8.0.
- DS-06 | Phone authentication network services. FlyVerify class family appears from 1.4.1; carrier endpoints are embedded.
- DS-07 | Independent Exodus Pangle match. Exodus reports Pangle for 1.4.1, 1.7.5, 2.0.1 and 2.8.0.
- DS-08 | Volcengine analytics and APM persist. ByteDance AppLog/APM classes and libapminsight/volc_log across all builds.
- DS-09 | Early Android backup enabled. 1.0.7 application allowBackup=true; later builds false.
- DS-10 | Exported callback activity and share receiver. WXEntryActivity and ShareResultReceiver exported in later builds.
- DS-11 | Newer exported sharing surface. 2.8.0 ShareProxyActivity accepts many MIME types; third-party app shares.
- DS-12 | Custom-scheme authentication link. 2.8.0 contains com.deepseek.chat://authorized_android and dpsk://chat routes.
## Software components and privacy significance

| SDK family | 1.0.7 | 1.4.1 | 1.7.5 | 2.0.1 | 2.8.0 |
| --- | --- | --- | --- | --- | --- |
| ByteDance AppLog | 15 | 15 | 21 | 21 | 21 |
| ByteDance APM | 30 | 30 | 30 | 30 | 30 |
| MobTech / FlyVerify | 0 | 506 | 505 | 505 | 505 |
| Tencent LiteAV/TRTC | 0 | 0 | 0 | 0 | 652 |
| WeChat OpenSDK | 217 | 217 | 217 | 217 | 217 |
| Shumei anti-fraud | 188 | 188 | 197 | 198 | 193 |
| hCaptcha | 0 | 4 | 5 | 5 | 5 |

Counts are matched DEX class identifiers, not trackers, user records or transmissions. Shumei also ships native libsmsdk.so; ByteDance monitoring includes libapminsighta.so, libapminsightb.so and libvolc_log.so. Tencent’s real-time media additions in 2.8.0 include libliteavsdk.so and related audio processing libraries. The included appendix retains SHA-256 hashes for every native library.

## Network architecture and transport

The application bundles first-party DeepSeek domains alongside distinct services from Shumei, Volcengine/ByteDance, Chinese mobile carriers, MobTech, Tencent, Google and hCaptcha. The endpoint archive associates each candidate with the APK member, DEX string index or native-library source. It also preserves documentation and false-positive strings outside the curated service inventory.

| Build | Curated hosts | Literal HTTP records | Method refs |
| --- | --- | --- | --- |
| 1.0.7_APK | 31 | 6 | 32 |
| 1.4.1_XAPK | 52 | 7 | 46 |
| 1.7.5 | 56 | 7 | 50 |
| 2.0.1 | 56 | 7 | 49 |
| 2.8.0 | 60 | 44 | 74 |

The 2025–2026 builds include the HTTP anti-fraud address http://fp-it-tracker.fengkongcloud.com/v3/tracker and an HTTP China Mobile pretoken URL beginning http://crbt.i139.cn:8181/. The manifest in later builds says usesCleartextTraffic=false, while the referenced network-security XML sets cleartextTrafficPermitted=true at the base level. This discrepancy merits direct transport testing. It is not necessary to infer a request from the URL alone.

Operator location, hosting country and byte share are separate measures. The January 27, 2025 contact record identifies infrastructure associated with Tencent, TikTok, ByteDance, Taobao and Cloudflare. Its contacts column gives connection/contact counts, not transferred bytes. The contemporaneous research and news reporting are retained as independent historical evidence, with the first-party table available in CSV format.

## Policy and third-party disclosures

DeepSeek’s February 14, 2025 English policy identifies device identifiers, IP addresses, logs, inputs and chat history. It states that data are stored on servers in the People’s Republic of China and describes model-improvement processing. The February 10, 2026 policy adds more explicit language concerning voice/photo inputs and available privacy choices. [D01–D03]

DeepSeek’s Chinese-language SDK-sharing list is especially informative. It names Shumei as collecting device identifiers, network and application/process information for fraud prevention; Volcengine as handling analytics and performance telemetry; and multiple carrier authentication providers. The list states that the current roster may differ from historical releases, which our version-specific SDK evidence confirms. [D04]

The terms cannot be treated as one unchanged document across jurisdictions. A Chinese-language user agreement bears a September 5, 2025 date, while the currently available English terms are updated March 27, 2026. Both discuss obligations and service rules, but the research crosswalk keeps them separate and checks applicable edition dates. [D05–D06]

## Historical independent review and regulator findings

The South Korean Personal Information Protection Commission investigated DeepSeek in early 2025, conducting technical analysis with KISA. Its April findings say DeepSeek sent device, network and application details and user input to Volcano, without sufficient cross-border legal basis or disclosure at launch. The agency also addressed retention, model-training choices and children’s information. DeepSeek said it ended the user-input transfer to Volcano on April 10, 2025. [R01]

The Associated Press reported independent expert review of the DeepSeek login code’s connections with China Mobile in February 2025. That corroborates a carrier-authentication relationship, but the investigators cautioned that the code alone did not show every login route was used. [R03]

## Security and disclosure priorities

- Inspect the plain-HTTP service routes in a clean device profile and record both request bodies and TLS/QUIC metadata.
- Determine which Shumei identifiers and application/process fields are gathered during registration and login, and whether those flows match the SDK list.
- Exercise exported WeChat and share/redirect activities with synthetic intents; verify validation, grants, and state tokens.
- Compare microphone and Tencent media behavior before and after granting permissions, including any voice audio sent to service providers.
- Record per-app and background traffic separately while preserving the 2025 regulator and reported capture findings as distinct historical evidence.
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
