<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# South African legal questions raised by the comparison

The Protection of Personal Information Act 4 of 2013 (POPIA) is the primary domestic legal point of reference for this study. Technical standards and foreign regulations inform an assessment but are not transformed into South African statutory duties by being cited in an audit.

## Connect duties to processing operations

The following is a question map for researchers rather than a legal finding against either service:

| POPIA focus | Evidence question | Relevant research materials |
|---|---|---|
| Accountability and role allocation (s 8) | Which entity determines the purpose and means of this specific operation? | App, consumer policy, SDK controller/processor identity, contracts |
| Lawful processing and minimality (ss 9-12) | Is information needed for the declared purpose, and on which lawful ground is it processed? | Permission and SDK inventories, settings, policy descriptions |
| Purpose specification and further processing (ss 13-15) | Are analytics, model improvement, anti-fraud and feature services distinguished? | Historical terms, SDK disclosures, independent regulator findings |
| Openness and notice (ss 17-18) | Can an affected person identify collectors, purposes, recipients and available choices? | Consumer UI and policies, Chinese third-party list, regional notices |
| Security safeguards (ss 19-22) | Can the responsible party show appropriate safeguards for the operation? | Network-security XML, exported components, supply-chain controls, incident evidence |
| Participation and correction (ss 23-25) | Is access/correction/deletion possible across the records to which the right applies? | Product controls, retention and deletion policies, request-handling tests |
| Automated decisions (s 71, if applicable) | Is a consequential decision solely automated and subject to the section? | Feature and institutional use context |
| International transfers (s 72, if applicable) | Who sends information to which recipient under what transfer condition? | PIPC findings, operators, contracts, documented transfer records |

The application installer establishes software capabilities, not necessarily an actual processing operation. Likewise, data collection or transmission does not automatically establish a POPIA violation without identifying applicable territorial scope, role, legal ground, purpose and safeguards.

## Three analytical lenses

Privacy by Design can help describe data-flow documentation and default settings. The Center for Internet Security Critical Security Controls can identify security inventory and assurance tasks. The Digital Public Goods Standard offers a separate public-interest and digital stewardship perspective. Each framework provides different questions; none substitutes for POPIA's conditions for lawful processing.

## What warrants future investigation

Test whether consent or other user choices affect SDK initialization and subsequent use. Check whether diagnostic payloads contain identifiers, prompts or health information. Verify which entities process bank-linking and tokenized payment records. Examine third-party authentication flow and transfer notices. Preserve dated versions, not just current policy screens, so disclosures are matched to app releases.

## Regulatory record

The [South Korean PIPC examination](regulator-findings.md) documents particular DeepSeek transfers and remediation in 2025. Those findings are valuable independent evidence, but do not alone resolve South African jurisdiction or liability. A South African conclusion would require the relevant actors, operations and POPIA application to be established.
