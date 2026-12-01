<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# ChatGPT: Privacy Policies, Terms and Android Implementation

# Ivy Cyber  |  Sean O'Brien  |  21 November 2026

A jurisdiction-aware comparison of 10 privacy policies and 16 terms or related documents against five Android builds. Principal technical dates: 31 August 2025 and November 2026. Original versions and deep technical inventories remain preserved in the accompanying analysis archive.

## Executive findings

•  The source record must be read as three privacy-policy tracks: United States, Europe, and rest of world. Each Android release may be used in multiple jurisdictions; a US notice should not silently be assigned to a South African or European user.

•  The consumer Terms of Use reserve broad rights to use user-submitted content to maintain and improve the service while providing a model-training opt-out mechanism. The central content-use and opt-out clauses are already present in the December 2024 terms and remain in January 2026. The revision date alone is not evidence of newly introduced training.

•  The principal 2026 disclosure shift concerns advertising and marketing. Later US/EU policies expand treatment of ad engagement, marketing partners and advertising personalization. The Android app adds advertising-related controls and permission declarations, but SDK inventory does not itself show Google AdMob or demonstrate an advertising data transfer.

•  The November 2026 Android package requests 85 permissions, including 43 Health Connect permissions, and adds substantial payment/financial and observability components. The general policy should be read with the November Health and Wallet notices and applicable Wallet Terms rather than on its own.

•  The November Service Terms address third-party Apps, Wallet and related integrations. The two Sign in with ChatGPT terms are developer-integration contracts; OpenAI business agreements and their security-measures schedule have a different product scope from consumer ChatGPT.

•  OpenAI privacy policies and terms identify categories and responsibilities, but do not map every embedded Segment, Sentry, Statsig, Datadog or Bitdrift telemetry field to a recipient. That implementation-specific question is the priority for the planned network study.

## 1. The governing documents by release and region

The table identifies the closest supplied official documents for each release and jurisdiction. The terms apply by user location and product, not merely by APK publication date. “ROW” means rest of world or the applicable general consumer track.

| Android build | Privacy-policy references | Consumer terms |
| --- | --- | --- |
| Jan–Feb 2025 | Europe P07; ROW P10 | Europe T05; ROW T02 |
| 31 Aug 2025 | Europe P07; ROW P09 | Europe T04; ROW T02 |
| Apr 2026 | US P03; Europe P06; ROW P08 | Europe T03; ROW T01 |
| Nov 2026 | US P01; Europe P04; ROW P08 | Europe T03; ROW T01; T11 for features |

The full five-build source map, including 1.2025.007, 1.2025.035, 1.2025.238, 1.2026.111 and 1.2026.314, is in 02_registers/five_build_jurisdictional_source_map.csv. The June 2023 privacy PDF has an incorrect date in its filename: its printed updated date is June 23, 2023 (P10).

## 2. Consumer Terms of Use: rights, content and safeguards

### Model improvement, content and opt-out

Both the December 2024 and January 2026 rest-of-world consumer terms define user inputs and outputs as “Content,” reserve rights to use Content to operate and improve services, and describe an opt-out from model training. The European terms also describe model-improvement and opt-out controls. These clauses cannot answer whether individual audio recordings were actually transmitted or whether a user had selected a particular preference; those are distinct empirical questions. Source anchors: T02 p4, T01 p4, T04 pp5–6, T03 pp5–6.

### Minimum age and parental permission

The rest-of-world and European consumer terms impose a minimum age of 13 or the applicable higher local threshold, and require parental or guardian permission for users under 18. Later app builds contain age assurance and guardian-linking interface strings, warranting comparison between the legal condition and the enrollment and verification data collected by the implementation. Sources: T02/T01 p2; T04/T03 p3.

### Third-party services and downloaded applications

Consumer terms warn that OpenAI services may incorporate third-party software, products, services or outside outputs. This does not list the recipients of Android analytics, distinguish each data processor, or replace a user-facing feature permission. SDK presence, legal terms and real traffic remain complementary evidence. Sources: T02/T01 p3; T04/T03 p5.

### What changed in Europe

The April 2025 European terms revise moderation/transparency language and add a specific UK breach-of-contract provision compared with December 2024. The January 2026 European edition continues the main age, content, and opt-out framework. These changes are important in their own right but do not, without a particular clause, establish a shift in Android tracking. Sources: T05, T04 and T03; 02_registers/revision_findings.csv.

## 3. Privacy policy revisions and Android data practices

### Advertising is the most visible 2026 disclosure shift

The April US privacy policy describes ads for Free and Go users, while the May revision broadens marketing-partner disclosures and related choices. The September US policy addresses advertising-interest/engagement histories and in-app browser information; the August European policy explains contextual and personalized advertising, including previous interactions and chat context, with separate legal bases. These categories must not be collapsed into a claim that private conversations are sold to advertisers. Sources: P03, P02, P01 and P04.

The app evidence shows advertising-ID permissions from April 2026, advertising strings and settings, and instrumentation for first-party or third-party analytics. None of those artifacts by itself establishes use of a particular advertising network. Network investigation should distinguish ad-targeting events from diagnostics, subscription, login, and content delivery.

### Contacts, precise location and device profiling

Later policies explicitly discuss connecting device contacts and checking which contacts use OpenAI services; that language should not be read back into the June 2025 edition. Precise location permission and maps/Places SDKs appear in the August 2025 app onward. Policies distinguish approximate IP-based location from optional device-location signals, while app-level visibility queries expand the set of external apps with which ChatGPT can interact. Sources: P09, P08, P01 and P04; Android manifest and SDK tables.

### Health Connect and sensitive personal records

Version 1.2026.314 contains 43 Health Connect read-related declarations, including history and background capabilities, as well as related APIs. General consumer privacy policies cannot by themselves specify the treatment of every health datatype. The separate Health Privacy Notice dated November 19, 2026 addresses connected accounts, records and related controls. It distinguishes synchronized source records from information produced or discussed in conversations. These distinctions should be matched to consent settings and actual feature behavior. Supplemental URL in source index.

### Wallet, payments and linked financial services

The later package contains Stripe, Plaid and Very Good Security-related integration evidence alongside financial redirects. The November 13 Service Terms refer expressly to separate ChatGPT Wallet Terms and a Wallet Privacy Notice. Those feature documents describe eligibility, card approval/tokenization, transaction metadata and sharing with merchants or payment-service providers. This is more specific than the general consumer policy and should be used when analyzing Wallet capabilities. Sources: T11 pp9–10, P01; supplemental Wallet URLs.

### User communications, phone privileges and screen access

Version 1.2026.314 requests SEND_SMS and telephone-related permissions, along with screen/assistant and notification-related capabilities. The canonical 2026 manifest does not request READ_SMS or READ_CALL_LOG. Broad privacy-policy language about content and device use cannot tell investigators which SMS action, accessibility pathway or screen capture is used in a session; that question belongs to focused feature and security testing.

## 4. Service Terms, developer sign-in and business agreements

### The Service Terms add feature-specific obligations

The November 13, 2026 Service Terms address ChatGPT Apps, third-party applications, Wallet and related features. They expressly warn that third-party Apps may not have been developed or verified by OpenAI and make separate feature terms relevant. They are a cross-product layer, not a definitive inventory of an Android SDK’s recipients. Source: T11, especially the sections on Apps and Wallet.

### Sign in with ChatGPT terms govern external app developers

The September 29 and November 4, 2026 Sign in with ChatGPT documents impose requirements on developers who connect outside apps to ChatGPT accounts. They address privacy notices, security, authorization and background use; the November edition separately introduces a ChatGPT Ads scope. Their appearance in a source collection does not mean all ordinary ChatGPT logins are covered by this separate developer contract. Sources: T12 pp2–3; T13 pp3–5.

### Business agreements and the OSA security schedule

The archived 2023 Business Terms, May 2025 business agreement, and December 2025 Services Agreement address APIs and business products, not ordinary individual ChatGPT use by default. The attached security-measures schedule is an OSA annex. It can support analysis of contractual business controls, but should not be presented as a universal consumer-app promise concerning mobile telemetry or third-party SDKs. Sources: T06–T10.

### Other supporting documents

The 2022 sharing/publication policy concerns public posting and demonstrations of generated content; it is not a telemetry-consent notice. The 2026 country-availability pages state where ChatGPT/API access is supported; they do not establish where servers are located or which corporate operators receive data. Sources: T14–T16.

## 5. Publication corrections to the source register

•  Use https://openai.com/policies/row-terms-of-use/ for the current general/non-European consumer terms. At review time the generic https://openai.com/policies/terms-of-use/ displayed the Europe version.

•  Use the regional privacy-policy URLs exactly as supplied: current US, Europe, and ROW homepages and their individually dated revisions. The PDFs are preserved with original filenames and separate document dates.

•  Keep business, developer-sign-in, supported-country, publication and contract-security materials in separately labeled tracks, not as if every clause governed all consumer app sessions.

•  The 2026-10-07 and 2026-10-21 Wayback snapshots of SIWC link to the September 29 text; the 2026-11-04 document is a separate update. Do not assume the snapshot date is a new effective date.

•  The raw PDF filenames and verified SHA-256 hashes appear in official_source_register.csv; literal submitted URLs are preserved in user_url_reconciliation.csv, including duplicates.

## 6. Evidence-led research priorities

•  Capture per-SDK initialization and payload fields for Segment, Sentry, Statsig, Datadog and Bitdrift, with identifier and session-replay redaction checks.

•  Measure advertising and ad-interest events separately from first-party product analytics, subscription operations, and model-training choices.

•  Test optional contact sync, precise location, and in-app browser features with clean permission states and synthetic data.

•  For Health and Wallet, use separate consent scenarios and preserve the exact feature-specific terms and privacy notices shown to the user.

•  Preserve source date, jurisdiction, and product scope next to each factual claim; the source register and page-index files support this.

## 7. Source register and evidence trail

The full 26-document register lists effective/updated dates, the official hyperlinks, scope, SHA-256, and PDF page counts. The clause/page index is an audit aid: keyword contexts are not treated as proof of legal consequences. The 16-topic policy–Android matrix links each disclosure to observable capabilities and the next empirical test.

| Track | Source IDs | Scope |
| --- | --- | --- |
| US privacy | P01–P03 | April, May and September 2026 |
| Europe privacy | P04–P07 | November 2024 through August 2026 |
| ROW privacy | P08–P10 | June 2023 through February 2026 |
| Consumer terms | T01–T05 | ROW and Europe, 2024–2026 |
| Business/OSA | T06–T10 | Enterprise and API agreements and annexes |
| Service/developer | T11–T13 | Service Terms; two SIWC terms revisions |
| Other | T14–T16 | Sharing policy; country availability |

### Official reference links

P01  US  2026-09-10  Official document

P02  US  2026-05-18  Official document

P03  US  2026-04-01  Official document

P04  EU/EEA/UK/CH  2026-08-24  Official document

P05  EU/EEA/UK/CH  2026-06-04  Official document

P06  EU/EEA/UK/CH  2026-02-06  Official document

P07  EU/EEA/UK/CH  2024-11-04  Official document

P08  ROW/general  2026-02-06  Official document

P09  ROW/general  2025-06-27  Official document

P10  ROW/general  2023-06-23  Official document

T01  ROW/general  2026-01-01  Official document

T02  ROW/general  2024-12-11  Official document

T03  EU/EEA/UK/CH  2026-01-16  Official document

T04  EU/EEA/UK/CH  2025-04-29  Official document

T05  EU/EEA/UK/CH  2024-12-11  Official document

T06  API / business / developer  2023-11-14  Official document

T07  API / business / developer  2025-05-01  Official document

T08  API / business / developer  2025-12-01 published; effective 2026-01-01  Official document

T09  API / business / developer  2026-01-01 PDF version  Official document

T10  API / business / developer  Version 111124  Official document

T11  Feature-specific, mixed product scope  2026-11-13  Official document

T12  Third-party apps using SIWC  2026-09-29  Official document

T13  Third-party apps using SIWC  2026-11-04  Official document

T14  All products, publication policy  2022-11-14  Official document

T15  Product supported-country listing  2026-11-17 snapshot  Official document

T16  Product supported-country listing  2026-11-21 live copy  Official document

Additional feature sources:

ChatGPT Wallet Terms (effective 12 November 2026)

ChatGPT Wallet Privacy Notice (effective 12 November 2026)

Health Privacy Notice (updated 19 November 2026)

## Publisher and licensing

Ivy Cyber | Sean O'Brien | ivycyber.com | sean@ivycyber.com | GPG 2E12848899B2F463409B95A82C83959AD748331E

Original analytical prose and indexing: CC0 1.0 Universal. Third-party policies, terms, app binaries and supporting documents retain their own rights. Investigation includes only static Android evidence and documentary sources; empirical traffic measurement will be reported separately.
