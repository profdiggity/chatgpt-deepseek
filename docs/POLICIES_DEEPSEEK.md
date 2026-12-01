<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# DeepSeek privacy policies and terms compared with the DeepSeek application

Documents: `policies/deepseek/` (organized by document, language and version; see `policies/README.md`), carrier SDK policies in `policies/carriers/`, regulator records in `policies/regulators/`. Version register: `policies/deepseek/DeepSeek_policy_versions_register.csv`. Matrices and diffs: `policies/deepseek/comparison/`.

## Versions in force for each build

See DeepSeek_policy_versions_register.csv.

| DeepSeek build | Privacy Policy (English) | Terms of Use (English) | Chinese documents held |
|---|---|---|---|
| 1.0.7 (27 Jan 2025) | 5 Dec 2024 | 20 Jan 2025 | third-party sharing list and app-permissions page as captured in Jan 2025 (author screenshots) |
| 1.4.1 (Sep 2025) | 4 Jul 2025 | 28 Apr 2025 | Privacy Policy of 29 May 2025 and User Agreement of 5 Sep 2025 (both archived by elawcn.com) |
| 1.7.5 (Feb 2026) | 10 Feb 2026 | 28 Apr 2025 | Privacy Policy and User Agreement current |
| 2.0.1 (Apr 2026) | 10 Feb 2026 | 27 Mar 2026 | as above; app-permissions page of 27 Apr 2026 |
| 2.8.0 (Nov 2026) | 10 Feb 2026 | 27 Mar 2026 | Privacy Policy 10 Feb 2026; collected-information list 22 Dec 2025; app-permissions page 27 Apr 2026; current third-party sharing list |

Intermediate English privacy versions: 14 February 2025, 28 April 2025 and 22 December 2025. The Chinese texts were translated by the author.

## Findings

**1. The January 2025 app ran under the December 2024 policy.** That policy:
* listed "keystroke patterns or rhythms" among the technical information collected
* said advertising, measurement and other partners share information with DeepSeek, including "mobile identifiers for advertising" and hashed email addresses and phone numbers
* allowed sharing with "advertising or analytics partners"
* addressed users aged 14 to 18, who should agree with a guardian, and said it did not actively collect from children under 14

The January 2025 code calls the advertising-ID client, the serial number and the IMEI. The policy had no training opt-out, and neither did the app.

**2. February 2025** (after the Garante's order of 30 January 2025).
* *Removed:* keystroke patterns, and the advertising-partner language.
* *Added:* the EEA, Swiss and UK supplemental clause.
* *Children:* the policy now says the services are "not aimed at children under the age of 14". From July 2025 that becomes "not aimed at children".

**3. April 2025.**
* *Training opt-out:* added, along with the statement that DeepSeek does "not engage in targeted advertising", sell data or profile.
* *Korea:* the version carried a Korea-specific clause with a table naming recipients and processors, among them Beijing Volcano Engine (device information including identifiers, brand, model, OS, resolution, disk, memory and CPU) and Intercom (United States).
* *Removed by July 2025:* the Korea clause and its recipient table were gone from the English policy by the July 2025 version.

**4. July 2025 to February 2026.**
* *Changes:*
  * the EU and UK representative, Prighter (from July 2025)
  * voice and photo inputs and the public-sharing warning (from December 2025)
  * the cookies-policy link
* *What the English policy names:* "device identifiers" generally. It names no SDK vendor.
* *Storage:* it says data is collected, processed and stored in the People's Republic of China.

**5. The Chinese privacy policy is more specific than the English one, and has been since at least May 2025.** The Chinese version of 29 May 2025, in force for the September 2025 app, already named Android ID, OAID and IDFV, and clipboard collection on paste. It also described an in-product training opt-out ("Data for Optimizing Experience"). The English policy of 4 July 2025, in force at the same time, said only "device identifiers". The February 2026 versions keep the same split.

**5a. The February 2026 Chinese policy compared with the English one of the same date.**
* *It names:*
  * Android ID, OAID and IDFV
  * device sensor data (accelerometer, gyroscope)
  * running-process information
  * clipboard collection when pasting
* *It states* that the services mainly serve adults, that minors under 18 should use them with a guardian, and that DeepSeek does not actively collect from children under 14.
* *The Chinese third-party sharing list* names:
  * *Shumei (Beijing Shumei Shidai):* device basic information, identifiers (Android ID, OAID, IDFV), network information, and installed-application package names and running processes, for risk control
  * *Volcano Engine:* device identifiers, device parameters, operator codes and IP address, for data analysis
  * *Tencent:* the WeChat SDK
  * *MobTech and the carriers:* China Mobile, China Unicom and China Telecom, for one-tap login

  None of this is in the English policy, and the app links these pages only in Chinese.

**6. Compared with the app code, across all versions.**
* *Not disclosed:* the hardware serial number and the IMEI appear in no policy, English or Chinese. The IMEI is called in 2025 builds; the serial number in every build.
* *Disclosed, but only in Chinese or in the Korea table:* Android ID, OAID, installed-application data and the SDK vendors.
* *Disclosed generally:* storage in China, training on content, and corporate-group sharing.
* *Missing from every version:* no version mentions South Africa or POPIA.

**7. Terms of Use** (20 January 2025, 28 April 2025, 27 March 2026; Chinese 5 September 2025; UK "DSeek" 27 March 2026).
* *Governing law:* every version applies the law of mainland China.
* *Disputes:* a lawsuit goes to the court where Hangzhou DeepSeek's registered office is located.
* *Age:* minors under 18 must read the terms with a guardian.
* *Additions:* the March 2026 version adds a clause on the public sharing of dialogues and anti-crawling measures.
* *South African law:* no version mentions South Africa, POPIA or the Consumer Protection Act.

**8. Carrier login SDK policies** (third_party_sdk_policies/; the author's translations).
* *China Unicom:* its authentication service policy says the one-tap login SDK collects device model, operating-system version, network and Wi-Fi status, carrier name, SIM status, IP address and the mobile phone number.
* *China Telecom:* its Tianyi account SDK privacy policy was updated on 16 December 2025, effective 24 December 2025.
* *Where these SDKs sit.* DeepSeek's Chinese third-party list points to these carrier policies. They govern the MobTech FlyVerify and carrier login kits in builds 1.4.1 to 2.8.0.

## Files

| File | Content |
|---|---|
| deepseek_capability_vs_policy.csv | 31 data types or practices against 10 documents, with matching passages |
| deepseek_terms_topic_matrix.csv | 15 topics across five versions of the terms |
| diffs/ | Sentence-level changes between successive English privacy policies and terms |

## Regulatory filings in China

DeepSeek's Chinese model disclosure (`policies/deepseek/privacy_policy/zh/ and related zh folders`) lists three filings with the Cyberspace Administration of China. The announcements are in `policies/regulators/china_cac/`.

| Filing | Name | Number |
|---|---|---|
| Generative AI service filing | DeepSeek Chat | Beijing-DeepseekChat-202404280016 |
| Deep-synthesis algorithm filing, technical supporter | DeepSeek Large Language Model Algorithm | 网信算备110108970550101240011 |
| Deep-synthesis algorithm filing, service provider | DeepSeekChat Q&A Algorithm | 网信算备330105747635301240017 |

## Korea

Korea's Personal Information Protection Commission examined DeepSeek in early 2025 (`policies/regulators/`). It documented the transfer of user-input data and device, network and application information to Beijing Volcano Engine.
