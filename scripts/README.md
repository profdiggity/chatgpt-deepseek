<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Original static-analysis scripts

These are the original Ivy Cyber research extractors, refactored to accept **explicit local input and output paths** instead of private machine-specific `/tmp` directories. They do not execute the analyzed Android application. Their output is a researcher-built snapshot and must not be confused with live network measurements.

**License:** AGPL-3.0-or-later for Ivy Cyber's original contributions. Preserve the respective upstream notices and dependency licenses.

## Prerequisites

Python 3.11+ and an already installed, reviewed local Androguard 4.1.x and its dependencies. For security review scripts, `loguru` may also be needed. No remote service is contacted by these tools. The original APKs and split packages are **not included** in this public repository.

## Core offline workflow

1. Obtain the original package from a lawful source and verify its SHA-256 against [`data/comparison/PACKAGE_HASHES.csv`](../data/comparison/PACKAGE_HASHES.csv).
2. Extract its static metadata into a dedicated *private* working directory:

```sh
python3 scripts/deep_static_analysis.py 1.2026.314 /path/to/chatgpt.apk --output-dir /private/trusted-intermediates
python3 scripts/ds_analyze.py 2.8.0 /path/to/deepseek.apk --output-dir /private/trusted-intermediates
```

3. Export the historical per-build CSV files **only after** all five ChatGPT intermediate files or all five main-version DeepSeek intermediate files have been prepared:

```sh
python3 scripts/export.py /private/trusted-intermediates /private/export-chatgpt
python3 scripts/ds_export.py /private/trusted-intermediates /private/export-deepseek
```

4. Run optional targeted reviews with an explicit APK path and local output directory:

```sh
python3 scripts/security_scan.py 1.2026.314 /path/to/chatgpt.apk /private/trusted-intermediates
python3 scripts/ds_security_scan.py 2.8.0 /path/to/deepseek.apk /private/trusted-intermediates
python3 scripts/probe.py 1.2026.314 /path/to/chatgpt.apk /private/trusted-intermediates
python3 scripts/ds_probe.py 2.8.0 /path/to/deepseek.apk /private/trusted-intermediates
```

The two distinct DeepSeek 1.4.1 package codes (107 and 110) must be tracked separately when reproducing the sample-level inventories. Historical `ds_export.py` exports one principal 1.4.1 version entry; the second sample is documented in [`data/secondary_inventories/`](../data/secondary_inventories/). Never overwrite one specimen with the other.

## Input trust and safety

**Do not deserialize an untrusted pickle.** The legacy exporter loads researcher-created Python pickle files. `pickle.load` can execute code and must only receive intermediates generated locally by a trusted research process. Analysis of a third-party APK also merits containment and resource limits even though the app itself is not executed.

- The classifiers in [`classification_maps.py`](classification_maps.py), [`extra_hosts.py`](extra_hosts.py) and [`sdkmap.py`](sdkmap.py) are editable local maps; do not turn inferred provider names or countries into runtime transmission claims.
- Do not redistribute secret strings, user data, unreleased samples, raw captures or private instrumentation files. Public client-key tables have redactions.
- For a **no-dependency audit of this published dataset**, run [`../tools/verify_repo.py`](../tools/verify_repo.py) and [`../tools/check_research_data.py`](../tools/check_research_data.py). These tests verify the package, not the original APK extraction.

The separate [`capture_protocol/`](../capture_protocol/) materials describe future controlled-network testing and do not purport to create new historical observations.
