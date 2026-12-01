<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# ChatGPT: Privacy Policies and Terms Across Five Android Releases

Historical policies, supplemental notices and Android capability comparison

Sean O’Brien  |  Ivy Cyber  |  21 November 2026

## What changed between the releases

The policy record has to be dated alongside the Android packages. In 2025 the consumer policy concentrated on account details, prompts and media, device data, location and broad classes of service providers. By 2026 the application and its governing documents addressed advertising, bank/payment functions, and highly sensitive health information. The latest supplement notices provide details the general policy alone cannot.

## Policy and terms timeline

| Build | Period | Privacy source | Terms / usage |
| --- | --- | --- | --- |
| 1.2025.007 | Jan 2025 | Archived Nov 2024 policy | Dec 11, 2024 terms |
| 1.2025.035 | Feb 2025 | Archived Nov 2024 policy | Dec 11, 2024 terms |
| 1.2025.238 | 31 Aug 2025 | June 27, 2025 ROW policy | Dec 11, 2024 terms |
| 1.2026.111 | Apr 2026 | April 1, 2026 US policy (other jurisdictions separately) | Jan 1, 2026 terms |
| 1.2026.314 | Nov 2026 | Sep 10 US / Aug 24 Europe; Health Nov 19; Wallet Nov 12 | Jan 1, 2026 terms; Nov 20 usage rules |

## 2025: core data collection and third-party disclosures

The December 2024 rest-of-world Terms set a minimum age and require parental or guardian consent for minors under 18. They allow OpenAI to use content to operate, maintain, develop and improve services and provide a model-training opt-out process. The relevant privacy policies describe prompts, uploads, account information, device identifiers, approximate IP-based location and optional GPS information, together with categories of vendors and other recipients.

Those general disclosures fit a consumer app that contains voice capture, file upload, subscription handling, analytics and crash-reporting integrations. They do not tell a reader exactly what events or device identifiers Segment, Sentry, Statsig, Firebase, Datadog or RevenueCat would receive. A service-provider category is not a vendor-specific implementation inventory.

## 2026: advertising, location and choice of data controls

The April and September US policies explain new advertising purposes for Free and Go users, including ad-interest and engagement information. The precise question for the Android review is not simply whether an advertising identifier permission exists; it is whether the implementation separates ad targeting, first-party analytics, other marketing sharing and model-improvement controls. The presence of AD_ID and in-app ad strings makes this a testable issue.

The later policy also describes data from outside advertisers or partners, which is distinct from handing over the content of a private conversation to an advertiser. Reporting should preserve the policy’s categories rather than treating all ad-related processing as interchangeable. Likewise, optional precise location from the device is different from approximate location inferred from an IP address.

## Health: synchronized records versus derived conversations

The Health Privacy Notice updated November 19, 2026 explicitly addresses linked Health Connect accounts, connected medical sources and sensitive personal records. It states that data synchronized directly from connected health accounts are not used to train foundation models or target ads. The notice also states that conversations drawing on connected records or derived content may be used to improve models depending on users’ settings. This distinction matters when evaluating the 43 Android permission requests.

The mobile integration contains references to reading and aggregating Health Connect records. The next empirical questions are whether permission selection is granular, whether background/history permissions are actually requested, and how long data persists after disconnection. OpenAI’s live help content supplies a view of the controls, but it is a living document and should not be mistaken for a frozen copy of the APK’s release-day user interface.

## Wallet: a separate account of sensitive payments

The Wallet Privacy Notice effective November 12, 2026 says a service provider receives card data through a secure form, while OpenAI receives a tokenized credential and limited card details. It further describes merchant transaction details, device and fraud signals, and disclosures to issuers, networks, merchants and their providers. These terms are highly relevant to Stripe, Plaid, financial redirection and VGS references in the late-2026 app, but they do not identify a particular SDK request from a specific user session.

## Data controllers, country scope and the named subprocessor list

The US and European consumer policies have distinct jurisdictional framing. For a South African end-user analysis, use the rest-of-world documents when available and the regional texts for contrast, not as if a single US notice governed every user. The named subprocessor list also has an explicit API/business-product scope; it should be used to compare transparency and vendor roles, not as a complete consumer Android SDK register.

## Policy-to-capability review matrix

C01  User prompts and uploaded media. Media/photo/audio permissions, content upload and OpenAI endpoints. Disclosed: Policy explicitly covers user-provided prompts, uploaded audio/files and training choices. Research check: Record content type, model improvement control state, transit and retention for synthetic test inputs.

C02  Analytics and monitoring. Segment, Sentry in all builds; Statsig, Datadog; Bitdrift later. Disclosed: Vendors typically described by role, not a complete per-SDK collection table. Research check: Document each SDK initialisation, event types, identifiers, payload redaction and retention.

C03  Subscription and financial data. RevenueCat; Stripe (Aug onward); Plaid and VGS (Nov). Disclosed: General policy covers payments; November Wallet notice gives tokenization and fraud detail. Research check: Separate payment/identity flows from routine chat events; verify VGS role and transaction routes.

C04  Contacts and app visibility. READ_CONTACTS; expanding <queries> target package visibility. Disclosed: Disclosure says contacts uploaded when user chooses to connect them. Research check: Test whether device package visibility is read, and whether contacts are accessed absent explicit sync.

C05  Precise and approximate location. ACCESS_FINE_LOCATION from Aug; location APIs and local search. Disclosed: Policy describes approximate IP location and optional device GPS. Research check: Test consent timing, SDK recipient, whether precise location used for personalized local responses.

C06  Ad-related data. AD_ID declared from Apr; in-app ad strings and controls; no proven bundled Google AdMob. Disclosed: Policies mention ad history/interests and advertiser inputs for Free and Go. Research check: Compare ad personalization opt-outs, device AD_ID access, first-party analytics and advertiser data.

C07  Connected health. 43 Health Connect read-related permissions, manager.readRecords, history/background. Disclosed: Notice separates synced records from model training; derived conversations may follow settings. Research check: Test selection granularity, background read, reuse outside Health, deletion timing and consent UI.

C08  SMS and telephony. SEND_SMS, CALL_PHONE, MANAGE_OWN_CALLS, phone state; SmsManager methods. Disclosed: No clear standalone SMS flow in general policy. Research check: Check SMS initiation/purpose and user confirmation; do not claim SMS inbox read.

C09  Screen content and assistant. Assistant structure, media projection, voice service, notification listener. Disclosed: Broad personal content classification; feature-specific screens matter. Research check: Inspect screen sharing content boundaries and notification access; record opt-in.

C10  Wallet card tokenization. VGS network config domain, Stripe/Plaid code and native UI. Disclosed: Notice says service provider receives card data, OpenAI gets tokenized credential and limited details. Research check: Check external partner designation, tokenization path and consent/merchant sharing.

C11  Children and age assurance. Age verification and guardian linking strings in newer builds. Disclosed: General terms constrain age; changing in-app enforcement may matter. Research check: Check age screen and data minimization during verification.

C12  International processing. OpenAI & vendor service addresses in code; no traffic geo inference. Disclosed: Policies describe cross-border processing and vendor categories. Research check: Use actual future packet captures and policy roles to identify transfer paths; preserve historic source accounts.

## Primary dated source register

POL-01  Archived November 4, 2024 policy (2025-01 to 2025-02). View source

POL-02  Rest-of-world terms effective December 11, 2024 (2025-01 to 2025-08). View source

POL-03  Rest-of-world revision June 27, 2025 (2025-08). View source

POL-04  US privacy policy April 1, 2026 (2026-04). View source

POL-05  Rest-of-world consumer terms effective January 1, 2026 (2026-04 to 2026-11). View source

POL-06  US revision September 10, 2026 (2026-11). View source

POL-07  Europe revision August 24, 2026 (2026-11). View source

POL-08  Update effective November 20, 2026 (2026-11). View source

POL-09  Health Privacy Notice updated November 19, 2026 (2026-11). View source

POL-10  Wallet Privacy Notice effective November 12, 2026 (2026-11). View source

POL-11  Health in ChatGPT help (2026-11). View source

POL-12  Named OpenAI subprocessors (Oct 14, 2026) (2026-11). View source

POL-13  Named OpenAI subprocessors, April 30, 2025 (2025-04). View source

POL-14  ChatGPT Google Play Data safety (2026-11). View source

POL-15  Consumer data handling and providers (2026-11). View source

These links are references to external copyrighted materials, rather than a reproduced full-text policy archive. User-controlled consent screens and current dynamic behavior should be documented during the planned device captures.

### Publication and licensing

Published by Ivy Cyber. Author: Sean O’Brien. Contact: sean@ivycyber.com  |  ivycyber.com

GPG: 2E12848899B2F463409B95A82C83959AD748331E

Original Ivy Cyber reporting and analytical tables: CC0 1.0 Universal. Application binaries, external scanner documents, and third-party policy text remain separately licensed.
