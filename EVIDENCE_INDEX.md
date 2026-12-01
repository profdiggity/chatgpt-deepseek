<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Research evidence index

The November 21 original structure is the starting point for this index.

| Topic | Primary evidence | Interpretations and reports |
| --- | --- | --- |
| ChatGPT Android, five sampled builds | [`data/chatgpt/`](data/chatgpt/), [`scripts/`](scripts/), [`scanner_records/chatgpt/`](scanner_records/chatgpt/) | [`docs/FINDINGS_CHATGPT.md`](docs/FINDINGS_CHATGPT.md), [`reports/`](reports/) |
| DeepSeek Android, six samples across five versions | [`data/deepseek/`](data/deepseek/), [`scanner_records/deepseek/`](scanner_records/deepseek/) | [`docs/FINDINGS_DEEPSEEK.md`](docs/FINDINGS_DEEPSEEK.md) |
| Historical package hashes and comparison | [`data/comparison/PACKAGE_HASHES.csv`](data/comparison/PACKAGE_HASHES.csv), [`data/comparison/comparison_by_period.csv`](data/comparison/comparison_by_period.csv) | [`docs/COMPARISON.md`](docs/COMPARISON.md) |
| January 2025 DeepSeek observational investigation | [`data/network/deepseek_2025-01-27/`](data/network/deepseek_2025-01-27/) | [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md), [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md) |
| OpenAI dated privacy policies and terms | [`policies/openai/`](policies/openai/) | [`docs/POLICIES_OPENAI.md`](docs/POLICIES_OPENAI.md) |
| DeepSeek bilingual policies and disclosure lists | [`policies/deepseek/`](policies/deepseek/) | [`docs/POLICIES_DEEPSEEK.md`](docs/POLICIES_DEEPSEEK.md) |
| Third-party carrier and regulator records | [`policies/carriers/`](policies/carriers/), [`policies/regulators/`](policies/regulators/) | [`reports/`](reports/) |
| Nov 30 second-pass analyses | [`data/secondary_inventories/`](data/secondary_inventories/) | [`data/DATA_ISSUES.md`](data/DATA_ISSUES.md) |
| Separate ChatGPT hosted-service test case | [`ted-rall/`](ted-rall/) | [`ted-rall/README.md`](ted-rall/README.md) |

## How to interpret the data

1. A manifest permission represents a declared capability, not an observed request by the app.
2. SDK namespace and host strings are source-code/artifact evidence, not independent transmission captures.
3. Public privacy and SDK policy documents describe publisher disclosures, which may differ by date, region, audience and language.
4. Historic network reporting and regulator investigations are distinct sources, with separate timeframes and proof thresholds.
5. The original APK and XAPK packages are retained privately and excluded from this publication.
