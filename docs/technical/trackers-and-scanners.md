<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Exodus Privacy and VirusTotal evidence

The supplied Exodus reports identify **Segment** and **Sentry** in the ChatGPT releases inspected in the five-build analysis. The November 2026 matching sample is 1.2026.314, version code 2631431; see the [exact build inventory](../../data/builds.csv) and [original authored reports](../../reports/markdown/).

For DeepSeek, the four XAPK-related Exodus reports for version 1.4.1 code 110, 1.7.5, 2.0.1 and 2.8.0 each report one **Pangle** tracker signature. Independent class extraction establishes separate Volcengine AppLog/APM code, but does not identify all conventional advertising namespaces associated with the scanner label. These are different observations and should not be collapsed into an unsupported claim about an active ad SDK.

The external VirusTotal PDF records reported no malicious-vendor detections for the inspected source packages. This is not a privacy certification. Some behavioral analysis labels indicate anti-debugging or fingerprinting-related implementation paths; where present, they should be assessed alongside anti-fraud SDKs and not treated as proof of malware.

## Source documents

The original tracker and antivirus scanner PDFs are referenced in the [private evidence index](../../data/sources/00_PDF_INVENTORY.csv), rather than redistributed or relicensed here. Where possible, readers can consult Exodus directly:

- ChatGPT November 2026: https://reports.exodus-privacy.eu.org/en/reports/799926/
- DeepSeek 1.4.1 (code 110): https://reports.exodus-privacy.eu.org/en/reports/650833/
- Exodus methodology: https://exodus-privacy.eu.org/en/page/faq/

Report dates, package hashes and scanner signatures must be checked together before treating a scan as evidence about an APK. An antivirus result concerns malware-detection heuristics, not whether the app's business practices accord with a privacy notice.
