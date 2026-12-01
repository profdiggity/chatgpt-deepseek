<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Source reconciliation and version choices

The public research record uses the following resolved inputs:

- The canonical November 2026 ChatGPT sample is **1.2026.314**, version code **2631431**; this is the package matched to its Exodus report.
- The comprehensive five-build ChatGPT audit counts **138 manifest component registrations** in this sample, 31 exported. A first-pass individual report counted **135**. Preserve both original reports for traceability; the build register and all comparative tables adopt the later 138 total. The discrepancy appears to concern extraction/counting rules and can be independently retested against the original binary.
- ChatGPT's November sample requests **85 Android permissions**, plus an application-defined permission declaration. It includes **43 Health Connect permission declarations**. It requests `SEND_SMS` but not `READ_SMS`, and does not declare `READ_CALL_LOG`.
- DeepSeek 1.4.1 code **107** and code **110** are different binaries. Code 107 has 9 permission requests and 19 manifest components. Code 110 has 10 and 22, and matches the Exodus report used for the September comparison.
- DeepSeek microphone permission first appears in **1.7.5**, not only in the November 2.8.0 release.
- DeepSeek's four Exodus-scanned releases are labeled **Pangle** by the scanner. A code-namespace review did not confidently locate the usual full advertising-SDK namespace; ByteDance AppLog and APM are separately present. Scanner results and namespace evidence are both retained without forcibly reconciling them.
- A stated privacy-policy effective date and an archive capture date are separate fields. DeepSeek's Chinese agreement dated 5 September 2025 is not a new agreement every time Wayback captures the page.
- DeepSeek's historical 27 January 2025 reported network findings are preserved as contemporary research. The retained contact-count table is not a replacement for a byte-count PCAP; its approximate share is attributed to the original investigation and is not recalculated from host strings.

All original authored reports included here predate this repository packaging. Some use different review stages or classification terms. The CSV build register is the consolidated key for cross-report comparison.
