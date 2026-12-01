<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Findings register

The machine-readable findings register contains 32 items with source types and report paths. See [`data/findings_register.csv`](data/findings_register.csv) for full details.

| ID | App | Finding | Evidence |
|---|---|---|---|
| CG-01 | ChatGPT | Segment code and Exodus signature | independent scanner + static |
| CG-02 | ChatGPT | Sentry code and Exodus signature | independent scanner + static |
| CG-03 | ChatGPT | Growing manifest surface | static manifest |
| CG-04 | ChatGPT | 43 Health Connect declarations | static manifest |
| CG-05 | ChatGPT | Health record-reading code | static method reference |
| CG-06 | ChatGPT | Bitdrift observability and libcapture.so | static SDK + native libraries |
| CG-07 | ChatGPT | Plaid and Stripe integrations | static SDK |
| CG-08 | ChatGPT | VGS domain in network-security configuration | static XML |
| CG-09 | ChatGPT | SMS sending, no SMS-reading permission | static manifest |
| CG-10 | ChatGPT | Android backup setting changed | static manifest |
| CG-11 | ChatGPT | Expanded exported component surface | static manifest |
| CG-12 | ChatGPT | Advertising ID declaration | static manifest |
| CG-13 | ChatGPT | Changed advertising-policy wording | provider documents |
| CG-14 | ChatGPT | Health and Wallet supplemental terms | provider documents |
| DS-01 | DeepSeek | Historical Volcano Engine transfers | regulator |
| DS-02 | DeepSeek | User-input transfer remediation | regulator |
| DS-03 | DeepSeek | Shumei anti-fraud family | static + provider disclosure |
| DS-04 | DeepSeek | Volcengine analytics / APM | static + provider disclosure |
| DS-05 | DeepSeek | Carrier authentication and FlyVerify | static + provider disclosure |
| DS-06 | DeepSeek | Microphone access | static manifest |
| DS-07 | DeepSeek | Tencent real-time communication | static SDK + native libraries |
| DS-08 | DeepSeek | Cleartext base-config vs manifest setting | static XML |
| DS-09 | DeepSeek | HTTP Shumei anti-fraud literal | static endpoint string |
| DS-10 | DeepSeek | HTTP China Mobile pretoken literal | static endpoint string |
| DS-11 | DeepSeek | Exodus Pangle classification | independent scanner |
| DS-12 | DeepSeek | Exported sharing and deep links | static manifest |
| DS-13 | DeepSeek | Author historical network observations | contemporaneous independent research |
| DS-14 | DeepSeek | Chinese disclosures name SDK processors | provider documents |
| DS-15 | DeepSeek | Historical language and training changes | provider documents |
| CMP-01 | Both | Static operators are not traffic geolocation | methodology |
| CMP-02 | Both | Different levels of vendor disclosure detail | comparative analysis |
| CMP-03 | Both | Version, product and jurisdiction specificity | methodology |

## Reading findings

A code signature, permission, network configuration, policy statement, historical research observation, and regulator finding provide different types of evidence. The report references identify the basis of each entry. Follow the source before drawing a conclusion about unlawful conduct or a particular transmission.
