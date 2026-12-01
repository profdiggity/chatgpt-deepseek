<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Methodology

## Scope

The study examines the Android applications of ChatGPT (`com.openai.chatgpt`) and DeepSeek (`com.deepseek.chat`) at sampled points between January 2025 and November 2026. It also examines the privacy policies, terms and related disclosures in force at each point.

**Builds and pairing.** Builds were paired by period: January 2025, August/September 2025, April 2026 and November 2026. Two intermediate builds (ChatGPT 1.2025.035 and DeepSeek 1.7.5) are also analyzed.

**Package sources and identity.** Packages were obtained from public Android package mirrors. Each is identified by SHA-256 (`data/comparison/PACKAGE_HASHES.csv`), and each was checked against the Exodus Privacy fingerprint for the same version where one exists.

## Static analysis

**Tool and handling.** Each base APK and its configuration splits were parsed offline with Androguard 4.1.4. No application code was executed. The scripts are in `scripts/`.

| Script | Purpose |
|---|---|
| `deep_static_analysis.py`, `ds_analyze.py` | Extraction |
| `export.py`, `ds_export.py` | Per-build exports |
| `security_scan.py`, `ds_security_scan.py` | Security review |
| `probe.py`, `ds_probe.py` | Interface-text probes |

The following were extracted for each build:

1. **Manifest.**
   * package, version, minimum and target SDK
   * signing certificate and signature schemes
   * declared permissions with Android protection levels
   * every activity, activity alias, service, receiver and provider, with exported flag, required permission, intent filters and deep links
   * package-visibility queries, manifest metadata and features
   * backup and data-extraction rules
   * the network security configuration, resolved from resources
2. **Code.**
   * every DEX class name, grouped by namespace and matched against a map of more than 140 SDK namespaces (`scripts/sdkmap.py`)
   * method references to security- and privacy-relevant Android APIs (for example `TelephonyManager.getDeviceId`, `SmsManager.sendTextMessage`, `AccessibilityService.getRootInActiveWindow`, `WebView.addJavascriptInterface`)
   * implementations of `X509TrustManager`, `HostnameVerifier` and `WebViewClient.onReceivedSslError`, inspected at bytecode level
3. **Strings.**
   * every DEX string and resource string
   * from these: every URL and hostname, classified by organization and country (`scripts/extra_hosts.py`, `scripts/classification_maps.py`)
   * also: client-side keys (recorded redacted), policy links and user-facing interface text
4. **Resources.** Native libraries, assets, file-provider paths, and accessibility and voice-interaction service configurations.

**Counting conventions.**
* *Third-party service SDKs* count vendor families that provide a data-processing service (analytics, monitoring, session replay, identity, payments, fingerprinting, real-time communication, push, authentication). Open-source utility libraries are excluded.
* *Third-party organizations named in code* count distinct organizations behind the hostnames embedded in the code.

## Independent cross-checks

* **Exodus Privacy** reports for each version (`scanner_records/`). Exodus recognizes only known tracker signatures.
* **VirusTotal** scans of each package.
* **Developer disclosures:** DeepSeek's published third-party SDK list and app-permission tables (Chinese), and the Google Play Data safety declarations of both apps.

## Network evidence

The author's network analysis of DeepSeek 1.0.7 on 27 January 2025 is preserved as screenshots and a transcribed table of the visible connections (`data/network/deepseek_2025-01-27/`). Controlled captures of every build are planned (`capture_protocol/`).

## Policy analysis

**Versions.** For each application, every privacy policy and terms version in force during the period was collected:
* *OpenAI:* rest-of-world, US and European versions
* *DeepSeek:* English versions from Open Terms Archive captures, and Chinese originals with the author's translations

Each version was mapped to the builds it governed.

**Comparison.** Each version was then compared with the capabilities found in the code:
* by topic matrices with the matching passages
* by sentence- and word-level differences between successive versions

The registers record each document's official address.

## Interpretation

Findings describe what each application is built and configured to do. A declared permission, a bundled SDK or an embedded hostname shows capability or configuration, not observed transmission. Android requires runtime consent for dangerous permissions.

Interface text found in an application (for example, permission rationales) is reported verbatim as evidence of a feature's design.
