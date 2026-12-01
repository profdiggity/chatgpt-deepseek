<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# ChatGPT Android builds compared with every OpenAI privacy policy in force, January 2025 to November 2026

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
* *What the 2026 apps carry.* From April 2026 the app requests the Google advertising ID and contains an in-app advertising interface (sponsored ads, ad history, ad personalisation).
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
