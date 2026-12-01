<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# DeepSeek: Historical Privacy Policies and Terms of Use

# English and Chinese documentary crosswalk | January 2025 to November 2026

Ivy Cyber  |  Sean O'Brien  |  21 November 2026

Research repository: github.com/profdiggity/chatgpt-deepseek

## Why this source history matters

The earliest DeepSeek Android investigation dates to January 2025. DeepSeek was already publishing a privacy policy in December 2024 and consumer terms dated 20 January 2025. Later policies changed descriptions of analytics, advertising partners, model-training opt-outs, cross-border transfers and certain SDK data categories. This addendum records which company statements are relevant to each Android build, using dates printed in the documents and separately recording when archived copies were captured.

## Document chronology for the research

| Research period | English documents | Chinese documents |
| --- | --- | --- |
| January 2025 / 1.0.7 | 5 Dec 2024 Privacy Policy; 20 Jan 2025 Terms | 5 Dec 2024 隐私政策; 20 Jan 2025 用户协议 |
| September 2025 / 1.4.1 | 4 Jul 2025 Privacy Policy; 28 Apr 2025 Terms | 29 May 2025 隐私政策; 5 Sep 2025 用户协议 |
| November 2026 / 2.8.0 | 10 Feb 2026 Privacy; 27 Mar 2026 Terms; 16 Jul 2026 Cookies | 10 Feb 2026 隐私政策; 5 Sep 2025 用户协议 shown on live page; supporting SDK and permission lists |

## Material changes with privacy implications

### December 2024: broad technical and advertising disclosures

The English December 2024 policy expressly referred to keystroke patterns and advertising or measurement partners. The Chinese text describes Android ID/OAID, running processes, device sensors and clipboard-based attribution analysis. Those are contemporaneous policy statements. They should be distinguished from what the 1.0.7 APK independently shows and from the observed January research record.

### February to April 2025: revised disclosures and regulatory scrutiny

The 14 February 2025 English policy no longer contains the older keystroke-pattern and advertiser language. Later 2025 texts introduced more explicit opt-out provisions. The Korean PIPC separately documented transfers of device, network, application and user-input data to Volcano Engine and identified remediation steps. These regulator findings establish activity that cannot be inferred simply from an APK string.

### Mid-2025: the two languages are not identical templates

The July 2025 English policy and May 2025 Chinese policy should each be cited on their own terms. The Chinese policy explains one-click mobile-number processing, clipboard collection when pasting, OAID and process data, whereas the English presentation describes personal-data categories more generally.

### 2026: SDK transparency and data categories

The current Chinese third-party list names SM anti-fraud and Volcengine SDKs and their data categories, including device identifiers, app package names and running processes. The Chinese application-permission notice is a separate record. The English cookie policy lists ishumei cookies lasting 400 days on DeepSeek web domains, not necessarily the Android app.

### Model training, open weights, and the client

The model disclosure discusses publicly available model weights and inference tooling. That assertion must not be applied automatically to the Android application. The 2026 Terms describe an in-product opt-out from the use of inputs and outputs to improve models, while the privacy policy discusses broader purposes and related transfers.

## Verified historical source links

### January 2025 (English and Chinese)

- EN-P01 · English · Privacy policy · 2024-12-05: Official or archived source
- ZH-P01 · Chinese · Privacy policy · 2024-12-05: Official or archived source
- EN-T01 · English · Terms of Use · 2025-01-20: Official or archived source
- ZH-T01 · Chinese · User agreement · 2025-01-20: Official or archived source
### 2025 revisions relevant to September

- EN-P02 · English · Privacy policy · 2025-02-14: Official or archived source
- EN-P03 · English · Privacy policy · 2025-04-28: Official or archived source
- EN-T02 · English · Terms of Use · 2025-04-28: Official or archived source
- ZH-P02 · Chinese · Privacy policy · 2025-05-29: Official or archived source
- EN-P04 · English · Privacy policy · 2025-07-04: Official or archived source
- ZH-T02 · Chinese · User agreement · 2025-09-05: Official or archived source
### Later 2025 and November 2026

- EN-P05 · English · Privacy policy · 2025-12-22: Official or archived source
- EN-P06 · English · Privacy policy · 2026-02-10: Official or archived source
- ZH-P03 · Chinese · Privacy policy · 2026-02-10: Official or archived source
- EN-T03 · English · Terms of Use · 2026-03-27: Official or archived source
- EN-C01 · English · Cookie policy · 2026-07-16: Official or archived source
### Supporting Chinese SDK, data, and permission disclosures

- ZH-D01 · Chinese · Third-party SDK information-sharing list · undated: Official or archived source
- ZH-D02 · Chinese · Personal-information collection inventory · 2025-12-22: Official or archived source
- ZH-D03 · Chinese · Android/iOS permission-use table · 2026-04-27: Official or archived source
- ZH-M01 · Chinese · Model mechanisms/training disclosures · undated: Official or archived source
## Research notes

- An archive date is not the publication date: the original document may have been revised between preserved snapshots.
- The current Chinese SDK-sharing list describes present integrations and should not be used to claim every historical APK contained the same code.
- The April 2025 PIPC record is independent regulatory evidence; it should be considered alongside, not replaced by, the January historical traffic account.
- The English PDF supplied as “Terms of Use 2026-03-26.pdf” prints “Last Update: March 27, 2026” in its body.
- The full, dated source register and original user-supplied PDFs are preserved in the adjoining historical_policy_terms folder.
## Publisher

Ivy Cyber | Sean O'Brien | sean@ivycyber.com | ivycyber.com

GPG: 2E12848899B2F463409B95A82C83959AD748331E

Original analysis and index: CC0 1.0 Universal. Supplied policies, public-sector reports and original binaries remain third-party materials.
