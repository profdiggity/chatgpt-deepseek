<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Privacy policies, terms and disclosure crosswalk

The policy analysis uses the edition available for each study window, and keeps the document's revision date separate from the date an archive captured it. The US, European and rest-of-world OpenAI policies are distinct tracks. DeepSeek's English and Chinese consumer documents are likewise analyzed without silently treating one language as a complete substitute for the other.

Complete dated source URL tables are in [`data/sources/`](../../data/sources/).

## OpenAI consumer policies

| Research period | Principal reference | Main comparison issue |
|---|---|---|
| January / February 2025 | Archived 4 November 2024 policy; 11 December 2024 consumer terms | Prompts and uploaded media, account/device identifiers, providers, model development, data controls |
| August 2025 | [27 June 2025 rest-of-world policy](https://openai.com/policies/row-privacy-policy/revisions/2025-06-27/) and 11 December 2024 terms | Retention, user content/model improvement, service provider categories, rights |
| April 2026 | US [1 April 2026 revision](https://openai.com/policies/us-privacy-policy/revisions/2026-04-01/), with applicable non-US track; January 2026 terms | Device and feature disclosures, cross-context advertising language, consent and user controls |
| November 2026 | US [10 September 2026 edition](https://openai.com/policies/us-privacy-policy/), EU and rest-of-world versions as applicable | Advertising and marketing changes, personalized ads, in-app browser data, connected applications, health and payment information |

The 2026 consumer app also needs its feature-specific materials: [Health Privacy Notice](https://openai.com/policies/health-privacy-policy/), [Health help documentation](https://help.openai.com/en/articles/20001036-health-in-chatgpt), [Wallet Privacy Notice](https://openai.com/policies/chatgpt-wallet-privacy-notice/) and [Wallet Terms](https://openai.com/policies/chatgpt-wallet-terms/). The general privacy notice should not be presented as the entire product disclosure when users invoke those features.

### Changes worth tracing

- The 2025 policy describes personal information in prompts, files, images, audio and account/device records, along with outside service provider categories.
- The US April 2026 edition and later revisions differ in how they describe cross-context behavioral advertising, marketing partners, advertising interactions and opt-outs. The EU policy separately discusses chat-context advertising and jurisdiction-specific legal bases.
- The late-2026 app requests 43 Health Connect permissions and contains record-reading code references. The Health notice describes optional connections and selected data types. Neither the policy nor the permission list alone identifies an actual access event.
- The later app adds financial data workflows and SDKs associated with payment processors, bank linking and tokenization. Wallet-specific notices are therefore more germane to these features than generic vendor categories.
- OpenAI's named [subprocessor list](https://platform.openai.com/subprocessors/) primarily concerns specified business/API products. It cannot be called a complete named-recipient list for the Android consumer service.

## DeepSeek consumer policies

| Research period | English | Chinese |
|---|---|---|
| January 2025 | [5 December 2024 archived privacy policy](https://web.archive.org/web/20241212153808/https://chat.deepseek.com/downloads/DeepSeek%20Privacy%20Policy.html); [20 January 2025 terms](https://web.archive.org/web/20250215163858/https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html) | [December 2024 privacy policy](https://web.archive.org/web/20250305030448/https://cdn.deepseek.com/policies/zh-CN/deepseek-privacy-policy.html); [January 2025 agreement](https://web.archive.org/web/20250305022217/https://cdn.deepseek.com/policies/zh-CN/deepseek-terms-of-use.html) |
| September 2025 | [4 July 2025 privacy policy](https://web.archive.org/web/20250818120331/https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html); [28 April 2025 terms](https://web.archive.org/web/20250513181630/https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html) | [29 May 2025 privacy policy](https://web.archive.org/web/20250907052305/https://cdn.deepseek.com/policies/zh-CN/deepseek-privacy-policy.html); [5 September 2025 agreement](https://web.archive.org/web/20251116154631/https://cdn.deepseek.com/policies/zh-CN/deepseek-terms-of-use.html) |
| November 2026 | [10 February 2026 privacy policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html); [27 March 2026 terms](https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html) | [10 February 2026 privacy policy](https://cdn.deepseek.com/policies/zh-CN/deepseek-privacy-policy.html); [consumer terms](https://cdn.deepseek.com/policies/zh-CN/deepseek-terms-of-use.html) |

The earliest English privacy edition discusses keystroke patterns and advertising/measurement partners. Later revisions modify or remove some of this language, expand model-training choices, and address international user rights and service operations. The September 2025 app should not automatically be assessed against the February 2026 terms.

### Documents that add technical detail

- [Chinese third-party SDK and sharing list](https://cdn.deepseek.com/policies/zh-CN/third-party-info-sharing-list.html): named partners, personal information categories, purposes and application contexts.
- [Chinese personal-information collection list](https://cdn.deepseek.com/policies/zh-CN/collected-personal-information.html): device information, identifiers, sensors, running processes and collection purposes.
- [Chinese Android permission explanation](https://cdn.deepseek.com/policies/zh-CN/app-permissions.html): the consumer-facing permission description, which differs in scope from the full 23-entry 2026 Android manifest.
- [English model-mechanism and training disclosure](https://cdn.deepseek.com/policies/en-US/model-algorithm-disclosure.html) and [Chinese edition](https://cdn.deepseek.com/policies/zh-CN/model-algorithm-disclosure.html).
- [English cookie policy](https://cdn.deepseek.com/policies/en-US/cookies-policy.html): contains website cookie disclosures including Shumei-associated identifiers with stated 400-day periods. Those website disclosures are not measurements of Android cookie storage.

## Practical legal comparison

Both providers describe categories of information and recipients, but the disclosures differ in granularity and placement. A user may need to combine a general privacy policy, a feature-specific policy, a local-language SDK list and third-party vendor agreements to understand which party processes which data for what purpose. The question is whether an affected person in South Africa can identify the relevant actor and operation and exercise an available right under the Protection of Personal Information Act, rather than assuming that bundled code proves any breach.

## Product-scope caution

Do not apply API/business security schedules to the consumer Android app without a direct product link. Do not apply a US privacy notice without checking jurisdiction. Do not use a current SDK disclosure as conclusive proof of the exact SDK behavior in a two-year-old build. The source registers preserve these distinctions with dated URLs and provenance.
