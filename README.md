<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

<div align="center">

<img src="assets/research-banner.png" alt="ChatGPT vs. DeepSeek research banner featuring the official Ivy Cyber logo" width="100%">

# ChatGPT vs. DeepSeek

### A Comparative Study of AI Privacy

**An independent, versioned Android privacy and security investigation**  
**Sean O'Brien · Ivy Cyber LLC · Research edition: 30 November 2026**

[Read the reports](#research-reports) · [AI toy study](#related-research-ai-companion-toys) · [Explore the evidence](#where-to-start) · [Compare releases](#android-builds-examined) · [Methods](#verification-and-reproducibility) · [License and citation](#license-attribution-and-citation)

**5 ChatGPT releases · 6 DeepSeek installation samples · January 2025 to November 2026**

</div>

---

## What this study examines

ChatGPT and DeepSeek both grew beyond simple text-chat applications during the study period. This repository compares their **declared Android capabilities, embedded software, documented third-party relationships, historical privacy policies and independently established practices**. It retains the original November 21 research structure, supplemented by later cross-check inventories and designed reports.

**Three evidence layers must remain distinct:**

| Evidence layer | What the material establishes | What it cannot establish on its own |
| --- | --- | --- |
| **Provider disclosures** | What each provider stated, in a specific document, language, jurisdiction and revision | What the Android code did in practice |
| **Static Android analysis** | Permissions, manifest components, SDK classes, native libraries, policy links and candidate hosts present in an examined package | Which capabilities were used or which data was transmitted |
| **Independent observations and official findings** | Particular historical events or investigated processing operations within a documented scope | The behavior of every later version or all devices |

A software identifier is **not a packet capture**, and the presence of an SDK does **not** by itself demonstrate unlawful data sharing. This is not a finding that either provider universally violates POPIA or another law. See the [methodology](docs/METHODOLOGY.md), [evidence levels](docs/EVIDENCE_LEVELS.md) and [limitations](docs/LIMITATIONS.md).

## Research reports

The **19 main comparative and technical reports** have offline-readable **PDF, HTML and Markdown** editions. The four feature reports provide an illustrated introduction. The additional technical reports retain detailed version, SDK, policy and security tables. Six AI-toy PDFs are presented separately below.

| Start with | PDF | Offline HTML | Markdown |
| --- | --- | --- | --- |
| **ChatGPT vs. DeepSeek: Comparative Investigation** | [Read PDF](reports/pdf/comparative-research-2026.pdf) | [Open HTML](reports/html/comparative-research-2026.html) | [Read text](reports/markdown/comparative-research-2026.md) |
| **ChatGPT Android: Privacy and Security** | [Read PDF](reports/pdf/chatgpt-android-privacy-2026.pdf) | [Open HTML](reports/html/chatgpt-android-privacy-2026.html) | [Read text](reports/markdown/chatgpt-android-privacy-2026.md) |
| **DeepSeek Android: Privacy and SDKs** | [Read PDF](reports/pdf/deepseek-android-privacy-2026.pdf) | [Open HTML](reports/html/deepseek-android-privacy-2026.html) | [Read text](reports/markdown/deepseek-android-privacy-2026.md) |
| **Privacy Policies, Terms and Accountability** | [Read PDF](reports/pdf/privacy-policies-accountability-2026.pdf) | [Open HTML](reports/html/privacy-policies-accountability-2026.html) | [Read text](reports/markdown/privacy-policies-accountability-2026.md) |

**[Browse the complete report series, including historical deep dives →](reports/README.md)**

## Related research: AI companion toys

The **[AI companion toys and applications investigation](studies/ai-companion-toys/README.md)** has been restored from the earlier Ivy Cyber research repository. It provides **six original research PDFs**, methodology and source registers for **Zigma, Tuya Smart and Smile World**, plus an overview and media material from the November 2026 AI-toy investigation.

| Investigative report | Original PDF |
| --- | --- |
| AI companion toys and apps: overview | [Read PDF](studies/ai-companion-toys/reports/AI_Companion_Toys_and_Apps_Overview.pdf) |
| AI companion toys and apps: summary | [Read PDF](studies/ai-companion-toys/reports/AI_Companion_Toys_and_Apps_Summary_Report.pdf) |
| AI toys and their apps: media quotations | [Read PDF](studies/ai-companion-toys/reports/AI_Toys_and_Their_Apps_Media_Quotes.pdf) |
| Zigma companion application | [Read PDF](studies/ai-companion-toys/reports/Zigma_App_Privacy_Report.pdf) |
| Tuya Smart companion application | [Read PDF](studies/ai-companion-toys/reports/Tuya_Smart_App_Privacy_Report.pdf) |
| Smile World companion application | [Read PDF](studies/ai-companion-toys/reports/Smile_World_App_Privacy_Report.pdf) |

The AI-toy study is **separate from the ChatGPT and DeepSeek Android measurements**. Its [study-specific licensing note](studies/ai-companion-toys/LICENSE.md) distinguishes original CC0 reports from AGPL supporting material and retained third-party rights. It does not establish that either model provider processed any particular toy conversation. Research documentation distinguishes the author's companion-app analysis, reporting by NBC News, vendor statements and areas requiring further verification. [Study scope and limitations](studies/ai-companion-toys/README.md) · [NBC News source record](sources/journalism/nbc-news-ai-toys-2026-11-17.md)



## Headline findings

- **ChatGPT:** The examined Android manifests increase from **23 to 85 requested permissions** across five releases. Later builds include Health Connect, payment/account-linking and assistant-related capabilities. The static evidence includes Segment, Sentry and other analytics or diagnostic software. [Detailed ChatGPT findings](docs/FINDINGS_CHATGPT.md).
- **DeepSeek:** The six retained installation specimens increase from **7 to 23 requested permissions**, with development of carrier sign-in and real-time media capabilities. The code and the provider's Chinese SDK-sharing disclosures name different service categories, including risk prevention and telemetry. [Detailed DeepSeek findings](docs/FINDINGS_DEEPSEEK.md).
- **Independent regulatory evidence:** South Korea's PIPC reported historical transfers to Volcano Engine and described remediation of user-input transfers in April 2025. That regulator finding is a separate evidence layer from compiled SDK names or endpoint strings. [Regulator source records](policies/regulators/).
- **Legal analysis:** Transparency and accountability questions arise when important processing operations, responsible actors, data recipients and available remedies cannot be linked together. [Policy analysis](docs/COMPARISON.md) and [South African context](docs/legal/south-african-legal-analysis.md).

**Known unresolved count:** One November 2026 ChatGPT extraction report counts **138** manifest component registrations, while a second per-component inventory contains **135** rows. Both are preserved, not silently reconciled. See [DATA_ISSUES.md](data/DATA_ISSUES.md).

## Android builds examined

The version and package-code distinctions matter. In particular, the two DeepSeek **1.4.1** specimens are different installation packages.

| Application | Study period | Version | Code (where recorded) | Supporting data |
| --- | --- | --- | --- | --- |
| ChatGPT | Jan 2025 | 1.2025.007 | See [hash register](data/comparison/PACKAGE_HASHES.csv) | [`data/chatgpt/`](data/chatgpt/) |
| ChatGPT | Feb 2025 | 1.2025.035 | As above | [`data/chatgpt/`](data/chatgpt/) |
| ChatGPT | Aug 2025 | 1.2025.238 | As above | [`data/chatgpt/`](data/chatgpt/) |
| ChatGPT | Apr 2026 | 1.2026.111 | As above | [`data/chatgpt/`](data/chatgpt/) |
| ChatGPT | Nov 2026 | **1.2026.314** | As above | [`data/chatgpt/`](data/chatgpt/) |
| DeepSeek | Jan 2025 | 1.0.7 | 36 | [`data/deepseek/`](data/deepseek/) |
| DeepSeek | Sep 2025 | 1.4.1 | **107** | [Secondary specimen](data/secondary_inventories/) |
| DeepSeek | Sep 2025 | 1.4.1 | **110** | [`data/deepseek/`](data/deepseek/) |
| DeepSeek | Feb 2026 | 1.7.5 | 172 | [`data/deepseek/`](data/deepseek/) |
| DeepSeek | Apr 2026 | 2.0.1 | 206 | [`data/deepseek/`](data/deepseek/) |
| DeepSeek | Nov 2026 | 2.8.0 | 298 | [`data/deepseek/`](data/deepseek/) |

The [package hash register](data/comparison/PACKAGE_HASHES.csv) identifies the retained source specimens. **APK/XAPK installers are intentionally not redistributed.** Machine-readable metadata in this repository cannot replace the privately retained original packages for a fresh binary-level reproduction.

## Where to start

Choose the source that matches your question:

| Research task | Start here | Detail |
| --- | --- | --- |
| Read the findings | [`reports/`](reports/README.md) | Illustrated, fully offline PDF/HTML and plain-text reports |
| Inspect the original Android analysis | [`data/chatgpt/`](data/chatgpt/) and [`data/deepseek/`](data/deepseek/) | Build-specific manifest, SDK and network-candidate inventories |
| Compare versioned results | [`data/comparison/`](data/comparison/) | Package hashes and period comparison tables |
| Trace statements to sources | [`EVIDENCE_INDEX.md`](EVIDENCE_INDEX.md) and [`docs/SOURCES.md`](docs/SOURCES.md) | Evidence classification and original source references |
| Read historical policies and terms | [`policies/README.md`](policies/README.md) | English/Chinese editions, source dates, archive captures, translations and regulator records |
| Inspect external scans | [`scanner_records/`](scanner_records/) | Exodus Privacy and VirusTotal records, labeled as external evidence |
| Read historic observations | [`data/network/deepseek_2025-01-27/`](data/network/deepseek_2025-01-27/) | Dated January 2025 DeepSeek report, not a new capture |
| Cross-check later extraction tables | [`data/secondary_inventories/`](data/secondary_inventories/) | Parallel November 30 derived inventories, not substituted for original data |
| Explore the separate AI-toy investigation | [`studies/ai-companion-toys/`](studies/ai-companion-toys/README.md) | Six original PDFs, companion-app analysis, methodological limitations and source registers |
| Follow the technical method | [`scripts/README.md`](scripts/README.md) and [`tools/README.md`](tools/README.md) | Offline analysis, audit commands and requirements |

### Folder map

```text
chatgpt-deepseek/
├── README.md, FINDINGS.md, EVIDENCE_INDEX.md
├── docs/                    Original study, methods, technical and legal findings
├── data/                    Versioned ChatGPT / DeepSeek results and comparison tables
│   ├── chatgpt/              Five Android releases
│   ├── deepseek/             Five DeepSeek version series
│   ├── comparison/           Package hashes and period comparisons
│   ├── network/              Dated historical DeepSeek observations
│   └── secondary_inventories/  Six-sample independent cross-checks
├── policies/                Original policies, terms, source languages and dated captures
│   ├── openai/
│   ├── deepseek/
│   ├── carriers/
│   └── regulators/
├── scanner_records/         Separately attributable external scanner PDFs
├── reports/                 19 project reports in PDF / HTML / Markdown
├── scripts/                 Original analysis scripts, with portable input paths
├── tools/                   Offline public verification and report-rendering tools
├── methodology/             Evidence and proposed controlled capture protocols
├── capture_protocol/        Original controlled-capture procedure
├── sources/                 Supplemental policy and legal source registers
├── bibliography/            Structured reference list
├── studies/                 AI-companion-toys: six PDF reports, data and source materials
├── ted-rall/                Separate hosted ChatGPT case study (not an Android test)
├── assets/                  Authentic Ivy Cyber logos and clean, chart-free banner
└── LICENSES/, REUSE.toml    AGPL, CC0 and third-party rights mapping
```

The [Ted Rall case study](ted-rall/README.md) concerns behavior of the **hosted ChatGPT service**, not the Android packages. It is retained in its original separate directory and must not be read as proof of Android network behavior.

## Verification and reproducibility

From the extracted repository directory, run:

```sh
python3 tools/verify_repo.py
python3 tools/check_research_data.py
python3 tools/compare_versions.py
```

The first two checks use only the Python standard library, run **offline**, and verify repository integrity, references and fixed research-scope expectations. They do **not** independently re-extract privately held APKs. `scripts/` documents the offline Androguard workflow and which trusted installation files are required. The publication's 2025 network observations must not be confused with any proposed new capture.

The visual reports include locally bundled logos, fonts selected from the host system, and no runtime CDNs or analytics. Optional local rendering instructions are in [tools/README.md](tools/README.md). See the [publication QA record](docs/release-history/RELEASE_AUDIT.md) for the checks and remaining rights decisions.

## License, attribution and citation

**Sean O'Brien** is the sole credited original research author and contributor. **Ivy Cyber LLC** is the publisher. External providers, regulators and publishers are credited only for their own original materials.

| Material | Distribution terms |
| --- | --- |
| Ivy Cyber's original tools, scripts, derived datasets and supporting documentation | **GNU AGPL-3.0-or-later** (subject to the rights actually held by the publisher) |
| Original Ivy Cyber report text, figures and PDF/HTML/Markdown editions in `reports/` | **CC0 1.0 Universal** |
| Third-party policies, terms, regulatory records, scanner reports, screenshots and original third-party translations | **Underlying rights retained**; not AGPL or CC0 by inclusion |
| Ivy Cyber logos and trademarks | **Trademark and logo rights retained** |

See [LICENSING.md](LICENSING.md), [NOTICE.md](NOTICE.md), [REUSE.toml](REUSE.toml), the [AI-toy study license note](studies/ai-companion-toys/LICENSE.md), and the [third-party rights statement](sources/THIRD_PARTY_RIGHTS.md). The README banner uses the **unaltered official** [white](assets/ivy-cyber-logo-white.svg) Ivy Cyber logo; the official [dark variant](assets/ivy-cyber-logo-dark.svg) is also retained. No generated or substituted logo artwork is used. The inclusion of full-text historical policy exhibits for documentary comparison does not assert that their publishers have relicensed them.

**Recommended citation:** Sean O'Brien, *ChatGPT vs. DeepSeek: A Comparative Study of AI Privacy*, Ivy Cyber LLC (30 November 2026), <https://github.com/profdiggity/chatgpt-deepseek>. See [`CITATION.cff`](CITATION.cff).

**Research contact:** [sean@ivycyber.com](mailto:sean@ivycyber.com) · [Ivy Cyber](https://ivycyber.com)  
**GPG fingerprint:** `2E12848899B2F463409B95A82C83959AD748331E`

> This is a dated public research snapshot. It makes no claim to have monitored all later releases, verified all third-party policy permissions, or established a particular provider's universal legal noncompliance. Consult the exact version, document date and evidence category for each claim.
