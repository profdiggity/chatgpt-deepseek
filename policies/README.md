<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Policies, terms and disclosures

This directory holds every privacy policy, terms document and related disclosure that governed the ChatGPT and DeepSeek Android applications during the study period (January 2025 to November 2026). Files are named by publisher, document, region or language, and the version date stated in the document.

## Coverage by build

### ChatGPT

OpenAI publishes separate privacy policies for the United States, Europe (EEA, Switzerland, UK) and the rest of the world. The rest-of-world documents govern users elsewhere, including South Africa.

| ChatGPT build | Privacy Policy (rest of world) | Privacy Policy (US) | Privacy Policy (Europe) | Terms of Use (rest of world) | Terms of Use (Europe) |
|---|---|---|---|---|---|
| 1.2025.007 (Jan 2025) | 2023-06-23 | (rest-of-world policy applied) | 2024-11-04 | 2024-12-11 | 2024-12-11 |
| 1.2025.035 (Feb 2025) | 2023-06-23 | (rest-of-world policy applied) | 2024-11-04 | 2024-12-11 | 2024-12-11 |
| 1.2025.238 (31 Aug 2025) | 2025-06-27 | (rest-of-world policy applied) | 2024-11-04 | 2024-12-11 | 2025-04-29 |
| 1.2026.111 (Apr 2026) | 2026-02-06 | 2026-04-01 | 2026-02-06 | 2026-01-01 | 2026-01-16 |
| 1.2026.314 (Nov 2026) | 2026-02-06 | 2026-09-10 | 2026-08-24 | 2026-01-01 | 2026-01-16 |

**Status: complete.** All ten privacy policy versions and all five Terms of Use versions are held, in:
* `openai/privacy_policy/{rest_of_world,united_states,europe}/`
* `openai/terms_of_use/{rest_of_world,europe}/`

Also held:
* *Feature notices* (Health Privacy Notice, 19 November 2026; ChatGPT Wallet Privacy Notice, 12 November 2026) and help articles: `openai/feature_notices_and_help/`
* *Related terms* (Service Terms, Sharing and Publication Policy, Sign in with ChatGPT Terms): `openai/related_terms/`
* *Business terms:* `openai/business_terms/`
* *Supported-countries captures:* `openai/supported_countries/`

### DeepSeek

DeepSeek publishes international English documents (en-US), Chinese documents (zh-CN) and, from 2026, UK-branded "DSeek" documents (en-UK).

| DeepSeek build | Privacy Policy (English) | Terms of Use (English) |
|---|---|---|
| 1.0.7 (27 Jan 2025) | 2024-12-05 | 2025-01-20 |
| 1.4.1 (Sep 2025) | 2025-07-04 | 2025-04-28 |
| 1.7.5 (Feb 2026) | 2026-02-10 | 2025-04-28 |
| 2.0.1 (Apr 2026) | 2026-02-10 | 2026-03-27 |
| 2.8.0 (Nov 2026) | 2026-02-10 | 2026-03-27 |

**English: complete.** Every English privacy policy version (2024-12-05, 2025-02-14, 2025-04-28, 2025-07-04, 2025-12-22, 2026-02-10) and every English Terms of Use version (2025-01-20, 2025-04-28, 2026-03-27) is held.
* *Where:* `deepseek/privacy_policy/en/` and `deepseek/terms_of_use/en/`
* *Sources:*
  * Markdown captures made by the Open Terms Archive project, each beginning with its archive record and snapshot link, with a PDF rendering beside each
  * official PDFs where available (privacy 2025-02-14 and 2026-02-10; terms 2026-03-27)
  * PDF renderings of the archive captures, in `deepseek/archive_captures/`

**Chinese documents** (supplementary; the international English documents govern users outside China):
* privacy policies of 2025-05-29 (archived by China Internet Legal Network, elawcn.com) and 2026-02-10
* user agreement of 2025-09-05
* the author's English translations of all of these

**Also held:**

| Document | Versions | Location |
|---|---|---|
| Cookies Policy (English) | 2025-03-21, 2025-12-22, 2026-07-16 | `deepseek/cookies_policy/en/` |
| Open Platform Terms (English) | 2025-01-20, 2026-03-27, 2026-04-29 | `deepseek/open_platform_terms/en/` |
| Model and training disclosures | English, and Chinese with translation | `deepseek/model_disclosure/` |
| Chinese collected-personal-information list | 2025-12-22 | `deepseek/sdk_and_permission_disclosures/zh/` (with translations) |
| Chinese app-permissions page | 2026-04-27 | same |
| Chinese third-party sharing list | current | same |
| UK "DSeek" Terms, Cookies Policy and Open Platform Terms | 2026 | `deepseek/uk_dseek/` |

January 2025 captures of the Chinese third-party sharing list and app-permissions page are in `../data/network/deepseek_2025-01-27/` (06.jpg to 09.jpg).

### Third parties and regulators

* `carriers/`: China Unicom and China Telecom one-tap login SDK agreements and privacy policies, with the author's translations.
* `regulators/`: Korea's Personal Information Protection Commission findings on DeepSeek (April 2025), and Cyberspace Administration of China filing announcements.

## Registers

`deepseek/registers/` holds:
* an index of every DeepSeek version with its archive link
* the documents in force for each DeepSeek build
* a clause-count matrix across the six English privacy policies
* the bilingual link registers

## Comparisons

* `openai/comparison/`: capability-against-policy matrices, topic counts, version registers and sentence-level diffs for the privacy policies and terms.
* `deepseek/comparison/`: the same for DeepSeek.

Third-party rights are described in `../NOTICE.md`.
