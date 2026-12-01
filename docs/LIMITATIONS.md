<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Limitations and gaps

## ChatGPT

1. *No network capture.* No ChatGPT build has yet been captured; data flows are inferred from code, manifests, policies and store declarations.
2. *Play Data safety.* Held only as a transcription of the November 2026 declaration.
3. *Usage Policies.* OpenAI's Usage Policies are not included.
4. *Sub-processors.* OpenAI's sub-processor list is an October 2026 extract that covers API and business products.
5. *iOS.* The iOS application was not examined.
6. *SMS reading.* Build 1.2026.314 contains interface text requesting SMS access to read text messages but does not declare the READ_SMS permission.

## DeepSeek

1. *Network evidence.* The only network evidence is the January 2025 analysis of 1.0.7, preserved as screenshots, the author's contemporaneous publication and journalists' verification. No packet capture file survives, and later builds have not yet been captured.
2. *Exodus.* No Exodus report exists for the exact January 2025 build. The January 2025 Exodus page shows build 38 of 1.0.7 with 8 permissions.
3. *Chinese documents.* DeepSeek's Chinese-language documents are included as supplementary evidence; the international English documents, held in every version for the study period, govern users outside China.

4. *Korea.* The Korean-language policy of 28 March 2025 is not held.
5. *iOS.* The iOS application was not examined.
6. *Embedded key.* Attributing the hard-coded AppKey and AppSecret to MobTech is an inference from the key format and the bundled SDK.
7. *Translations.* The Chinese translations are the author's.

## Both applications

1. *Static evidence.* Static evidence shows capability and configuration, not observed use.
2. *Intermediate builds.* Builds between sampled periods are not analyzed.
3. *Exodus coverage.* Exodus recognizes only known tracker signatures, so its counts understate both applications' SDK footprints.
4. *Hostnames.* Hostnames found in code may include documentation, defaults or fallbacks.
