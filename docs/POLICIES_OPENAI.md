<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# OpenAI privacy policies and terms compared with the ChatGPT application

Documents: `policies/openai/`. Matrices and diffs: `policies/openai/comparison/`.

# Part 1. Privacy policies

## Which policy governs which build

South African users fall under OpenAI's rest-of-world privacy policy. Three versions governed the period (policy_versions_register.csv):

| App build | Rest-of-world policy in force | Also in force (reference) |
|---|---|---|
| 1.2025.007 (Jan 2025), 1.2025.035 (Feb 2025) | 23 June 2023 | Europe 4 November 2024 |
| 1.2025.238 (31 Aug 2025) | 27 June 2025 | Europe 4 November 2024 |
| 1.2026.111 (Apr 2026) | 6 February 2026 | US 1 April 2026; Europe 6 February 2026 |
| 1.2026.314 (Nov 2026) | 6 February 2026 | US 10 September 2026; Europe 24 August 2026 |

Through April 2026 the app links to openai.com/privacy/. In November 2026 it links to openai.com/policies/privacy-policy/. The regional versions are published at openai.com/policies/row-privacy-policy/, /us-privacy-policy/ and /eu-privacy-policy/.

## Findings

**1. The January and February 2025 apps were governed by a policy written in June 2023.** That policy does not mention:
* audio or video content
* precise location
* contact uploads
* identity or age verification
* memory
* connected services
* shopping

By then the apps already carried microphone and camera access, voice mode, contacts access, Persona identity verification and memory.

**2. The June 2025 policy (for the August 2025 app)** adds audio and video content, optional precise location, and identity or age information. It still does not mention contact uploads, although contacts permission has been in every build since January 2025. It does not mention shopping either, although the August 2025 app carries checkout code and retailer addresses.

**3. The February 2026 policy (for the April and November 2026 apps)** adds:
* contact uploads, including telling users when contacts who are not users join
* age estimation, verification vendors, and teen and parent account linking
* memory, connected services, the Atlas browser, and shopping providers

**4. Advertising.**
* *What the 2026 apps carry.* From April 2026 the app requests the Google advertising ID and contains an in-app advertising interface (sponsored ads, ad history, ad personalization).
* *What the South African policy says.* The rest-of-world policy in force for both 2026 builds (6 February 2026) describes no advertising. It states that OpenAI does not process personal data for "targeted advertising" purposes, a term it defines by reference to US state privacy laws.
* *Where advertising is described:*
  * the US policy, from 1 April 2026 (Free and Go users). That version also still carries the same "no targeted advertising" sentence, which the 18 May 2026 revision removes.
  * the European policy, only from 24 August 2026
* *The result for South African users.* The policy governing them never describes the advertising machinery shipped in the app.

**5. Never described, in any of the ten versions, in any region:**
* sending SMS, or reading text messages as the interface requests
* placing calls and reading phone state
* reading other apps' notifications
* reading other apps' screen content (accessibility service; assistant screenshots and screen structure)
* calendar access
* Bluetooth and NFC
* session replay
* biometric or selfie capture
* bank-account linking
* health data: no policy body mentions it; the pages link to a separate Health Privacy Notice
* the voice-recording training toggle
* any analytics or monitoring vendor by name (Segment, Statsig, Datadog, Sentry, Bitdrift); all versions refer only to "web analytics" as a category

**6. No version mentions South Africa or POPIA.**

## Files

| File | Content |
|---|---|
| capability_vs_policy_all_versions.csv | 30 capabilities or data types against all 10 versions, with the matching passage where one exists |
| policy_topic_matrix_counts.csv | Mentions of 38 topics in each version |
| diffs/ | Sentence-level changes between successive versions: rest of world 2023 to 2025 to 2026; US April to May to September 2026; Europe 2024 to February 2026 to June 2026 to August 2026 |
| policy_versions_register.csv | Versions, dates, URLs, and the builds each governs |

# Part 2. Terms of Use and related terms

## Which terms govern South African users

South Africa is a supported country (help article, captured 17 and 21 November 2026). South African users are bound by OpenAI's rest-of-world Terms of Use (terms_register.csv):

| App builds | Terms of Use in force | Contracting entity |
|---|---|---|
| 1.2025.007, 1.2025.035, 1.2025.238 | 11 December 2024 | OpenAI, L.L.C. (Delaware) |
| 1.2026.111, 1.2026.314 | 1 January 2026 | OpenAI OpCo, LLC (Delaware) |

The Terms incorporate the Service Terms and the Sharing & Publication Policy. They state that the Privacy Policy "does not form part of these Terms".

## Findings

**1. The consumer Terms did not change while the app was transformed.** The 1 January 2026 Terms are word-for-word the 11 December 2024 Terms, except for the contracting entity and the dates (diffs/ROW_ToU_2024-12-11_to_2026-01-01.md). Over the same period the app gained:
* precise location, payments and default-assistant status (August 2025)
* the advertising ID, in-app advertising, an accessibility service, age verification and parental controls (April 2026)
* 43 Health Connect permissions, SMS sending, calls, a notification listener, other apps' screen content, bank linking and a second session-replay SDK (November 2026)

**2. The Terms say nothing about the app's capabilities.**
* The rest-of-world Terms do not mention advertising, health data, SMS, calls, notifications or screen content.
* The Service Terms of 13 November 2026 address health only for ChatGPT for Healthcare (an Enterprise product), not consumer Health Connect access.
* Advertising appears only in the Sign in with ChatGPT developer terms of November 2026, which refer to users' "OpenAI Ads accounts".

**3. What the Terms do provide.**
* *Age:* minimum age 13; users under 18 need a parent's or legal guardian's permission.
* *Content:* OpenAI may use content to "provide, maintain, develop, and improve" its services, with a training opt-out by help-center article.
* *Disputes:*
  * mandatory individual arbitration before National Arbitration and Mediation, under the US Federal Arbitration Act
  * a class-action waiver
  * California law, with exclusive jurisdiction of the San Francisco courts
  * an opt-out from arbitration only within 30 days of account creation or of an update
* *Liability:* capped at the greater of the fees paid in the previous 12 months or USD 100.

**4. South African law is absent.** No document mentions South Africa, POPIA or the Consumer Protection Act. European users, by contrast, contract with OpenAI Ireland Ltd under separate Terms.

**5. The European Terms** changed in substance once, on 29 April 2025 (32 word-level changes, including a statement on automated systems and human review of content), and only minimally on 16 January 2026.

## Files

| File | Content |
|---|---|
| terms_register.csv | Every document, with date, file, official URL and role |
| terms_topic_matrix.csv | 23 topics across the consumer, European, service, sharing and Sign in with ChatGPT terms |
| diffs/ | Word-level comparisons: rest-of-world Terms; European Terms (two steps); Sign in with ChatGPT Terms; Business Terms against the Services Agreement; the two supported-country captures (no substantive change) |
