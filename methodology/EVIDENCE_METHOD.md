<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Research evidence method

The investigation has four principal evidence classes:

1. **Static application evidence:** precise APK/XAPK version and code, SHA-256 of base/split/outer package where available, extracted manifest permissions, exported components, DEX classes, resource XML, URL strings and native library inventories. These describe packaged capabilities.
2. **Documented network observation:** a dated capture or contemporaneous account that includes test conditions and destination IPs. Host-contact counts, request counts and bytes transferred are kept separate. The January 2025 DeepSeek report is identified as historical evidence.
3. **Provider statements:** consumer privacy policies, terms, Google Play data safety statements, special-product notices, SDK sharing lists, and subsidiary or processor statements. Each is tagged by language, jurisdiction, product and publication date.
4. **External independent findings:** Exodus signatures, VirusTotal results, regulator findings and independent published investigations. The unit of evidence is the exact sample or dated investigation, not the provider in the abstract.

## Collection and normalization

- Parse all APK splits before counting native libraries or compiled classes. Record a distinct hash for the outer XAPK and the base APK.
- Define permission counts as `uses-permission` requests, not custom `permission` definitions; avoid counting SDK-specific duplicate declarations as independent operational grants without checking the manifest.
- Count all registered activity, activity-alias, service, receiver and provider declarations, and separately count explicit exports.
- Store raw string extraction separately from a curated list of likely active service addresses. Retain provenance of each host and permit a rejected/example classification.
- Match an SDK against namespace and native evidence; a class family name alone does not prove initialization or transmission.
- Match Exodus/VirusTotal reports using the specific base APK or outer archive hash supplied to those services. Do not assume scanner coverage is exhaustive.
- Match a policy edition by its stated revision date, jurisdiction and product; archive snapshot date is not itself the document effective date.

## Interpretation and data provenance

A policy is evidence of a company statement. An Android permission is evidence of declared capability. A sandbox transmission is evidence of a runtime event under a defined test. A regulator's finding establishes what that regulator determined under a specified law and period. Avoid converting any one kind into another.

The ZIP from this public repo is built from the available original Ivy Cyber report exports and linked source registers. The source installers and raw DEX files are not included. Regenerating every derived CSV from the binaries requires the original private evidence, listed in [evidence gaps](../docs/EVIDENCE_GAPS.md).

## Quality checks

Compare every human-readable summary against [builds.csv](../data/builds.csv). Keep version-code 110 distinct from 107 for DeepSeek 1.4.1. Use November 2026 ChatGPT version code 2631431. Ensure all URLs are policy or host references rather than credentials. Maintain a record of conflicting source-stage totals in [source-reconciliation.md](../docs/source-reconciliation.md).
