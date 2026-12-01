<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# January 2025 DeepSeek traffic research

**Author:** Sean O'Brien, historical research published **27 January 2025**. Original post: https://privacysafe.social/@profdiggity/113903724274775311

The source record describes an early DeepSeek Android network analysis and reported contacts with **ByteDance-related services**, intermediaries such as **fengkongcloud.com** (Shumei Technology), and China-associated infrastructure. The author described roughly **30%** of observed app traffic as going to mainland China and additional routing through Germany-based infrastructure associated in the report with Taobao.

**Critical qualification:** The preserved per-IP list counts contacts rather than bytes and does **not allow independent recalculation of the reported 30% figure**. This is an attributed historical estimate, not a measured finding reproduced by this repository. The exact package, packet captures, sampling window and full captured data must be attached before a new numerical claim is made.

Contemporaneous independent source: Privado's **29 January 2025** DeepSeek app analysis reported ByteDance SDKs. Later PIPC proceedings addressed particular transfers to **Beijing Volcano Engine**. The three sources are related but distinct: (i) dated network observations, (ii) code-level SDK analysis, and (iii) regulator findings for its investigated periods.

The author's original interpretation did **not** treat routine Android permission declarations as automatically alarming. Static SDK detection alone does not prove transmission, and national jurisdiction alone does not prove state access or unlawfulness.

**Evidence still needed:** original dated thread export, raw captures and hostname-resolution records (if held), app package hash, per-IP table, routing methodology, screenshot and contemporaneous test notes. The study's research narrative is included in the private prior-work extracts (not publicly redistributed).
