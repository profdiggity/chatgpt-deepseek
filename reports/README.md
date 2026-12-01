<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->
# Ivy Cyber research reports

Every report in this directory is an **original Ivy Cyber research publication** by Sean O'Brien. The report series combines four illustrated overview reports with fifteen detailed technical and legal research reports. All 19 have a tagged PDF, self-contained HTML edition and Markdown text. No third-party executable scripts, analytics or runtime remote resources are needed to read them.

**Original report text, visualizations and layout are dedicated to CC0 1.0 Universal; external quotations and third-party source material retain their rights.** Supporting datasets and rendering tools outside `reports/` use AGPL-3.0-or-later.

## Illustrated reports

| Report | PDF | HTML | Markdown |
| --- | --- | --- | --- |
| Comparative Android privacy and security study | [PDF](pdf/comparative-research-2026.pdf) | [HTML](html/comparative-research-2026.html) | [Markdown](markdown/comparative-research-2026.md) |
| ChatGPT Android privacy and security | [PDF](pdf/chatgpt-android-privacy-2026.pdf) | [HTML](html/chatgpt-android-privacy-2026.html) | [Markdown](markdown/chatgpt-android-privacy-2026.md) |
| DeepSeek Android privacy and SDKs | [PDF](pdf/deepseek-android-privacy-2026.pdf) | [HTML](html/deepseek-android-privacy-2026.html) | [Markdown](markdown/deepseek-android-privacy-2026.md) |
| Policies, terms and accountability | [PDF](pdf/privacy-policies-accountability-2026.pdf) | [HTML](html/privacy-policies-accountability-2026.html) | [Markdown](markdown/privacy-policies-accountability-2026.md) |

## Detailed source-linked reports

These reports preserve the original analytical content in Markdown. Their PDFs and HTML editions use a consistent Ivy Cyber editorial design, including selectable text, internal bookmarks and source links.

| Topic | Focus | PDF | HTML | Markdown |
| --- | --- | --- | --- | --- |
| ChatGPT | August 2025 app package and manifest | [PDF](pdf/chatgpt_2025_08_app_report.pdf) | [HTML](html/chatgpt_2025_08_app_report.html) | [Text](markdown/chatgpt_2025_08_app_report.md) |
| ChatGPT | Two-release comparative static investigation | [PDF](pdf/chatgpt_2025_2026_static_investigation.pdf) | [HTML](html/chatgpt_2025_2026_static_investigation.html) | [Text](markdown/chatgpt_2025_2026_static_investigation.md) |
| ChatGPT | November 2026 application deep dive | [PDF](pdf/chatgpt_2026_11_app_report.pdf) | [HTML](html/chatgpt_2026_11_app_report.html) | [Text](markdown/chatgpt_2026_11_app_report.md) |
| ChatGPT | Five-build security and privacy review | [PDF](pdf/chatgpt_five_build_security_privacy.pdf) | [HTML](html/chatgpt_five_build_security_privacy.html) | [Text](markdown/chatgpt_five_build_security_privacy.md) |
| ChatGPT | Android implementation against dated policies | [PDF](pdf/chatgpt_integrated_privacy_terms.pdf) | [HTML](html/chatgpt_integrated_privacy_terms.html) | [Text](markdown/chatgpt_integrated_privacy_terms.md) |
| ChatGPT | Manifest, components and security configuration | [PDF](pdf/chatgpt_manifest_security.pdf) | [HTML](html/chatgpt_manifest_security.html) | [Text](markdown/chatgpt_manifest_security.md) |
| ChatGPT | Privacy policy and terms history | [PDF](pdf/chatgpt_privacy_terms_crosswalk.pdf) | [HTML](html/chatgpt_privacy_terms_crosswalk.html) | [Text](markdown/chatgpt_privacy_terms_crosswalk.md) |
| ChatGPT | SDK, native library and endpoint inventory | [PDF](pdf/chatgpt_sdk_native_endpoints.pdf) | [HTML](html/chatgpt_sdk_native_endpoints.html) | [Text](markdown/chatgpt_sdk_native_endpoints.md) |
| DeepSeek | Carrier SDKs and regulatory sources | [PDF](pdf/deepseek_carriers_sdk_regulatory.pdf) | [HTML](html/deepseek_carriers_sdk_regulatory.html) | [Text](markdown/deepseek_carriers_sdk_regulatory.md) |
| DeepSeek | Five version-series study | [PDF](pdf/deepseek_five_release_investigation.pdf) | [HTML](html/deepseek_five_release_investigation.html) | [Text](markdown/deepseek_five_release_investigation.md) |
| DeepSeek | Historical English and Chinese policies | [PDF](pdf/deepseek_historical_english_chinese_policies.pdf) | [HTML](html/deepseek_historical_english_chinese_policies.html) | [Text](markdown/deepseek_historical_english_chinese_policies.md) |
| DeepSeek | Manifest, components and transport settings | [PDF](pdf/deepseek_manifest_security.pdf) | [HTML](html/deepseek_manifest_security.html) | [Text](markdown/deepseek_manifest_security.md) |
| DeepSeek | Open Terms Archive and policy history | [PDF](pdf/deepseek_ota_historical_policy_notes.pdf) | [HTML](html/deepseek_ota_historical_policy_notes.html) | [Text](markdown/deepseek_ota_historical_policy_notes.md) |
| DeepSeek | Privacy terms and regulator crosswalk | [PDF](pdf/deepseek_privacy_terms_regulator.pdf) | [HTML](html/deepseek_privacy_terms_regulator.html) | [Text](markdown/deepseek_privacy_terms_regulator.md) |
| DeepSeek | SDK, native library and endpoint inventory | [PDF](pdf/deepseek_sdk_native_endpoints.pdf) | [HTML](html/deepseek_sdk_native_endpoints.html) | [Text](markdown/deepseek_sdk_native_endpoints.md) |

## Interpretation and provenance

The report PDFs are **typeset versions of the corresponding original Markdown research reports**, not new packet captures. A manifest declaration does not establish runtime use. Source host strings do not establish network contact. The historical Korean PIPC findings and the January 2025 DeepSeek investigation have their own dates and source boundaries.

To reproduce the illustrated PDFs locally, see [`../tools/render_reports.py`](../tools/render_reports.py). To regenerate the technical series from Markdown, see [`../tools/render_technical_reports.py`](../tools/render_technical_reports.py). The rendering process runs offline with locally installed dependencies.

[Back to repository overview](../README.md) · [Evidence index](../EVIDENCE_INDEX.md) · [Licensing](../LICENSING.md)
