<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# DeepSeek policies, terms and app-store disclosures

Prepared by Ivy Cyber | 21 November 2026 | Android static investigation

**Important:** These are published policy documents, not technical proof that any particular app sent a given field to a particular server. The original policies are linked rather than reproduced wholesale. The dates listed below are the dates *shown by the documents reviewed on 21 November 2026*, not necessarily those that governed a historical APK at the time it first shipped.

## Primary English-language privacy policy (updated 10 February 2026)

Official source: https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html

- Controller: Hangzhou DeepSeek Artificial Intelligence Co., Ltd.
- States that user text, voice, uploaded files, photos, feedback and chat histories may be processed as inputs to the service.
- Describes automatic collection of device, connection, IP-address, application-use and diagnostic information, with location estimated from IP. It expressly distinguishes IP-based approximate location from precise GPS location.
- Describes service providers for analytics, safety monitoring, communications, search and support. The policy is categorical rather than an exhaustive named list.
- States that service inputs and outputs may be used to improve models and services, and describes a model-training opt-out.
- States that personal data is directly collected, processed and stored in the People's Republic of China. This is the company's representation about its data handling, not a measurement of traffic or physical endpoint geography.
- Describes privacy rights and a support channel at privacy@deepseek.com. It states its service is not aimed at children.
- Explicitly says the general cookies/similar-technology and open-platform payment categories in the policy do not apply to the DeepSeek App. Avoid treating all website/platform disclosures as app-specific.

## English-language terms of use (updated 27 March 2026)

Official source: https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html

- Applies to the DeepSeek service across apps and other delivery mechanisms, and refers to additional feature-specific terms.
- Primarily intended for adults; users under 18 require guardian involvement/consent.
- Describes potentially shareable conversation links and associated third-party access risk.
- Includes restrictions on unauthorized security testing and reverse engineering; note the contractual language without treating its enforceability as resolved.
- Addresses user inputs, outputs and limits of AI-generated information.

## Chinese-language documents add practical detail

Privacy policy: https://cdn.deepseek.com/policies/zh-CN/deepseek-privacy-policy.html (10 February 2026)

Third-party list: https://cdn.deepseek.com/policies/zh-CN/third-party-info-sharing-list.html (date not shown on page)

Permissions: https://cdn.deepseek.com/policies/zh-CN/app-permissions.html (27 April 2026)

Personal information list: https://cdn.deepseek.com/policies/zh-CN/collected-personal-information.html (22 December 2025)

Chinese terms: https://cdn.deepseek.com/policies/zh-CN/deepseek-terms-of-use.html (5 September 2025)

The Chinese-language third-party list names the suppliers and stated functions of WeChat Open SDK (login), Shumei anti-fraud, Volcengine analytics and application performance monitoring, three Chinese mobile network operator single-tap login SDKs, Fly/秒验 login and Tencent HTTPDNS. It discusses classes of device identifiers, network and phone information that individual partners may process. The list acknowledges that versions may differ.

The Chinese-language Android permission list includes CAMERA, RECORD_AUDIO and media-related permissions, which aligns better with Android 2.8.0 than 1.4.1. Neither version declares Android precise-location permissions in this sample. The policy's IP-based location statement therefore should not be misread as evidence of Android GPS access.

The reviewed sharing list names Tencent WeChat and HTTPDNS functions, but does not separately describe the Tencent LiteAV/TRTC real-time media family seen in the 2.8.0 binary. This is a question to direct to the developer, not proof that an omitted SDK processes personal data.

## App-store disclosures

Android listing: https://play.google.com/store/apps/details?id=com.deepseek.chat

The Google Play listing visible on 21 November 2026 identifies seven categories of potentially collected data, notes that device/other IDs may be shared, and says data is encrypted in transit. These are developer-supplied statements rather than the result of an independent store privacy audit. The cleartext-compatible APK network-security configuration requires separate runtime testing before drawing conclusions about whether the declared encryption promise was fulfilled on a given run.

iOS listing: https://apps.apple.com/us/app/deepseek-ai-assistant/id6737597349

The iOS listing is included solely to show what a separate platform discloses. No iOS binary was examined, and the Android app's permissions and SDKs cannot be attributed to iOS.

## Historical wording and chronology

A publicly available English policy dated 14 February 2025 appears at https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy-2025-02-14.html. Its existence is useful when investigating changes over time, but it cannot establish the policy a particular user actually saw at install or during a previous login. The actual versions reviewed here were supplied as Android files and have not been executed.

## Unresolved disclosure questions for the operator

1. Does the Android 2.8.0 Tencent LiteAV/TRTC implementation connect to Tencent-operated endpoints, and what classes of audio or call metadata, if any, are processed there?
2. How do HTTP URL literals for anti-abuse and one-click-login services relate to the app's public claim of encryption in transit? Is all production use of those SDK paths HTTPS?
3. Which specific third-party components are enabled by region, account state, app version and consent?
4. When an account opts out of model training, how are inputs already processed, third-party diagnostic logs and retention handled?
5. Which data flows, including SDK telemetry, leave the user's region, and which services are located in mainland China?

All findings above are based on static evidence or attributed public policy text, not a live network capture.
