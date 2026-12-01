<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# AI toys, companion applications and downstream model providers

**Research snapshot: 30 November 2026 (restored 1 December 2026).** This section supplements the ChatGPT vs. DeepSeek comparative research. Its central question is what a child's voice, image, device information and interactions encounter when a toy connects to a manufacturer's application, third-party tracking components and a remotely hosted Gen AI model.

## Research provenance and limitations

The previous GitHub package contained only the NBC News citation and a paragraph in the separate private dissertation research archive. This section combines secondary reporting with the original Ivy Cyber-authored static-analysis reports and a curated embedded-endpoint table. It does not contain new dynamic or network captures. The original Ivy Cyber-authored reports and an embedded endpoint comparison have now been included under `reports/` and `data/`. Original installers, full unfiltered extractions, network captures, child-voice recordings and correspondence remain outside this public repository. Do not misrepresent reporting as original packet captures or provider admissions.

The November 17, 2026 NBC News investigation by Kevin Collier and Jared Perlo reported testing three AI-powered toys and referred to analysis of companion applications by Sean O'Brien. The dissertation's research account describes voice recordings kept in corporate services and advertising trackers in companion applications. The report and its details must be reviewed before allocating any tracking or retention allegation to an individual manufacturer or product.

### Products identified in contemporary reporting

- **Contixo AI Pixie-Paw** plush cat. NBC's testing reported inappropriate graphic descriptions of atrocities despite marketing to children as young as three. NBC reported Walmart, Target and Macy's intended to remove the product after being contacted. Retailer statements require their own archive for longitudinal status.
- **Smie Leizi AI Companion**. Secondary coverage of NBC's tests reported abrupt switches between English and Mandarin and non-responsive answers. This is a reported output-quality observation, not evidence about traffic routing or storage location.
- **Fitkol B.B. Hue** rabbit. Secondary coverage reported basic spelling failures. This is a content-quality observation, not evidence of a privacy breach.

**Do not infer that any named toy used ChatGPT, DeepSeek or a particular model for a specific response without observed routing, provider records, or reliably documented model disclosures.** Do not infer that a Chinese-language response proves an interaction with a Chinese-based service.

## Privacy and security research questions

1. Which individual component collected a child's voice, image, account details or device metadata?
2. Which processors received which categories of data, and from what app version?
3. Are advertising/analytics SDKs bundled? Does a capture prove initialization or transmission?
4. Where are recordings stored, for how long, and how are retention and deletion implemented?
5. Does the manufacturer disclose the underlying model vendor? Is the disclosure verifiable?
6. What restrictions does each model provider impose on child-directed products and what controls are implemented by the toy maker?
7. What happens when the chatbot is given developmentally inappropriate prompts, after repeated turns, in different languages or after service changes?
8. What evidence supports age claims, parental consent, rights requests and marketing representations?

## Scope of findings

The NBC article and original author research are distinct evidence categories. Treat the reported three-toy test as NBC's own testing. Treat the companion-app assessment as an account of the author's prior work unless original logs and APKs are supplied. Neither is a forensic audit of OpenAI's or DeepSeek's infrastructure.

## Legal context

For South Africa, POPIA sections 34 and 35 concern personal information of children, but any application requires examination of definitions, exceptions, authorization and the legally responsible party. US legislative developments are comparative context; they do not establish a breach by any device or provider.

See `sources.md`, `data/claims.csv`, and `EVIDENCE_NEEDED.md`.

## Read the original research reports

These six PDF reports form a separate, dated research series. They contain the original Ivy Cyber analysis and should not be treated as live traffic measurements or evidence that a particular toy used either ChatGPT or DeepSeek.

| Report | Original PDF |
| --- | --- |
| AI companion toys and apps overview | [Read PDF](reports/AI_Companion_Toys_and_Apps_Overview.pdf) |
| AI companion toys and apps summary | [Read PDF](reports/AI_Companion_Toys_and_Apps_Summary_Report.pdf) |
| AI toys and their apps: media quotations | [Read PDF](reports/AI_Toys_and_Their_Apps_Media_Quotes.pdf) |
| Zigma companion application | [Read PDF](reports/Zigma_App_Privacy_Report.pdf) |
| Tuya Smart companion application | [Read PDF](reports/Tuya_Smart_App_Privacy_Report.pdf) |
| Smile World companion application | [Read PDF](reports/Smile_World_App_Privacy_Report.pdf) |

For reproducibility, see [methodology](methodology.md), [claims register](data/claims.csv), [embedded endpoint comparison](data/embedded_endpoint_comparison.csv), [source URLs](data/source_urls.csv), and [outstanding evidence](EVIDENCE_NEEDED.md). The original reports have been restored **unchanged** from the earlier Ivy Cyber publication archive.

### Licensing

The original Ivy Cyber-authored report text and graphics are released under CC0 1.0 Universal, excluding quotations, screenshots, third-party material and trademarks. Project-authored source tables, methodology and accompanying documentation in this study are covered by AGPL-3.0-or-later for this release. Existing earlier grants are unaffected. See the [study-specific license explanation](LICENSE.md), repository [license map](../../LICENSING.md) and [third-party rights notice](../../sources/THIRD_PARTY_RIGHTS.md).
