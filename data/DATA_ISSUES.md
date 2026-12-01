<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Source reconciliation issues

## ChatGPT Android 1.2026.314 component counts

Two supplied Ivy Cyber extraction records use different component-counting rules. The comprehensive five-build investigation reports **138 manifest component registrations** and **31 exported components**, while the version-specific `components_full.csv` contains **135 rows** (68 activities, 29 services, 20 receivers, 13 providers and 5 aliases). Both are retained and neither is silently substituted. `data/builds.csv` retains the comprehensive study’s 138 figure; precise reconciliation requires re-evaluating the original APK with a single declared counting rule. This discrepancy does not affect the documented 31 exported count.

## Data provenance

The historical DeepSeek January contact table is a dated reported observation, not a new network capture or a byte-volume series. `curated_service_hosts.csv` and `vendor_attributed_host_candidates.csv` are strings embedded in application packages, not evidence of actual connections or country-of-destination traffic shares.

Policy and terms registers can include historical archive snapshots and current mutable URLs, which need to be checked against dates before citing. No new external evidence collection took place during consolidation.
