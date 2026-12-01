<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# DeepSeek: Historical Policy and Terms Evidence

# Source reconciliation | 21 November 2026

Ivy Cyber | Sean O'Brien | sean@ivycyber.com | github.com/profdiggity/chatgpt-deepseek

Supplement to the five-release DeepSeek Android privacy and security investigation. 33 supplied PDFs, with original snapshots preserved unchanged.

## Executive finding

The archive establishes a stronger documentary history of DeepSeek disclosures from December 2024 through July 2026. The earliest English privacy policy, updated December 5, 2024, listed keystroke patterns or rhythms and information from advertising and measurement partners. The February 14, 2025 edition does not repeat those passages in the same form. These are changes in published descriptions, not proof that data collection changed on precisely those dates.

For the January 27, 2025 research period, the December 2024 policy and January 20, 2025 consumer terms form an especially relevant documentary pair. The supplied March 21, 2025 cookie policy also explicitly names Shumei-related identifiers with 400-day durations. This establishes an early published tracking-technology disclosure for DeepSeek web services, separate from the Android binary evidence.

## Historical editions recovered

| Document | Edition dates visible in supplied copies |
| --- | --- |
| Privacy policy | 5 Dec 2024; 14 Feb 2025; 28 Apr 2025; 4 Jul 2025; 22 Dec 2025; 10 Feb 2026 |
| Consumer terms | 20 Jan 2025; 28 Apr 2025; 27 Mar 2026 |
| Cookies/tracking policy | 21 Mar 2025; 22 Dec 2025; 16 Jul 2026 |
| Developer terms | 20 Jan 2025; 27 Mar 2026; effective 29 Apr 2026 |
| Chinese republications | Chinese privacy text dated 29 May 2025; Chinese user agreement dated 5 Sep 2025; mirrored 23 Nov 2025 |

## Material issues for the investigation

1. Early device telemetry disclosures. The December 2024 English policy expressly named device model, operating system, keystroke patterns or rhythms, IP address and system language. The Korean PIPC subsequently reported that DeepSeek said it did not collect keystroke patterns; preserve both statements with their respective dates and sources.

2. Advertising and external information. The December 2024 policy described receiving information from advertising, measurement and other partners, including mobile advertising identifiers, hashed email addresses, phone numbers and cookies. The April 2025 privacy edition states that DeepSeek does not conduct targeted advertising or sell personal data. The distinction should be analyzed as a disclosure revision rather than a verified technical contradiction.

3. Cookie and anti-fraud history. The March 2025 cookie policy identifies Shumei-linked smidV2 and .thumbcache_* at chat.deepseek.com with 400-day durations; it also lists Cloudflare __cf_bm. Later editions should be checked for changes in named infrastructure and cookie duration. These web disclosures should not be projected onto Android as proof of the same cookies being set in the app.

4. Terms and training controls. The January and April 2025 consumer terms, March 2026 consumer terms and three developer-term editions permit a dated comparison of service conditions and opt-out language. Developer terms apply to the open platform and must not be silently treated as consumer application terms.

5. Language and republication. The Chinese privacy and user-agreement texts supplied as China Internet Legal Network PDFs were republished in November 2025 and display May and September 2025 revision dates. Record the stated policy date separately from the later third-party posting date. English copies of those articles should be labeled translations, not independently issued DeepSeek English editions.

## Date-specific source selection

| Study period | Most relevant supplied texts | Caution |
| --- | --- | --- |
| 27 Jan 2025 | 5 Dec 2024 privacy; 20 Jan 2025 consumer terms | The March 2025 cookie policy postdates this study date. |
| Sep 2025 | 4 Jul 2025 English privacy; 29 May 2025 Chinese privacy; 5 Sep 2025 Chinese terms | The Chinese sources here are later third-party republications. |
| Apr 2026 | 10 Feb 2026 privacy; 27 Mar 2026 consumer terms | Developer terms effective 29 Apr 2026 are a separate service scope. |
| Nov 2026 | 10 Feb 2026 privacy; 27 Mar 2026 consumer terms; 16 Jul 2026 cookies | Check for later revisions before asserting these were the latest in force. |

## Provenance and limitations

The provided files include Open Terms Archive-derived PDF renditions, screenshots of its version-history repository, and third-party Chinese legal-site republications. Hashes in the attached register identify the supplied PDFs; long hexadecimal prefixes in filenames may be repository revision identifiers and are not treated as PDF-content hashes. A stated update date is not an independently verified publication timestamp. The archive preserves every original PDF without modification.

The text diff files are automated comparisons of PDF text extraction. They are research aids and may show formatting or encoding changes alongside substantive wording differences. Use each source PDF, especially its tables and footnotes, for final quotations or legal analysis.

## Research repository and contact

Research evidence: github.com/profdiggity/chatgpt-deepseek

Ivy Cyber: ivycyber.com | sean@ivycyber.com | GPG 2E12848899B2F463409B95A82C83959AD748331E
