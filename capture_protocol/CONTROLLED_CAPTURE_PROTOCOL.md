<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# Controlled ChatGPT-DeepSeek Android traffic capture protocol

Ivy Cyber | 21 November 2026 | Not performed in the current sandbox

## Objective and evidence boundary

Obtain real app-attributable destination IPs, DNS/HTTP Host/TLS SNI observations, packet and byte volumes, and protocol classes, without inferring runtime behavior from static SDKs or claiming decrypted payload contents from metadata. Record the exact SHA-256 of each APK/split and the test harness, emulator image, network topology, timezone, locale, and timestamp. This guide is a reproducibility plan, **not an assertion that capture data exists**.

## Four-run matrix

| Run | Target app and version | Android runtime | Standard actions |
| --- | --- | --- | --- |
| A | ChatGPT 1.2025.035 (February 2025) | Android 6 emulator, if the exact APK actually installs | baseline, fresh install, launch, one identical nonpersonal prompt if unauthenticated use is possible, exit |
| B | DeepSeek 2025 build corresponding to the 27 Jan 2025 capture | Android 6 emulator, matching historical build and test where possible | same actions; separately archive the original Jan 27 PCAP, if available |
| C | ChatGPT November 2026 exact build and SHA-256 | Android 12L+ emulator | same actions |
| D | DeepSeek 2.8.0 (versionCode 298) | Same Android 12L+ image as C, if compatible | same actions |

A 2025 APK executed today still uses today's server infrastructure; a recreated run is not a January 2025 measurement. A original 27 January 2025 PCAP should not be compared against a November 2026 replay without that caveat. Android OS version is a confounder between old and new groups: compare within the same OS stratum first.

## Controls and acquisition

1. Use an isolated emulator/VM and dedicated test network. Record image hash, Android API level, ABI, Google Play Services image and version, DNS resolver, external IP region, timezone, locale, date, proxy/VPN settings, and all installed apps. Keep the test profile free of personal data.
2. Create a pristine emulator snapshot before every app run. Restore the snapshot, then install only the exact recorded APK/splits. Verify package name, version code, signing certificate and all split SHA-256 values. Disable auto-update. Archive stdout/stderr of installation.
3. Record a five-minute **no app** baseline capture on the same image to identify OS and Google Play traffic. Distinguish baseline traffic from application-UID traffic. Capture at the per-app UID level when possible; if collecting at the router, do not automatically attribute every device connection to the application.
4. For each app, start packet capture before install/launch. Record UTC timestamps for fresh install, first launch, consent screens, prompt submission, response completion and exit. Use the same innocuous text prompt, e.g., `What is two plus two?`, without private data. If the app requires login, record that fact; do not substitute a personal account. A separate dedicated research-only test account changes the scenario and should be disclosed.
5. Prefer a packet-level export (PCAP/PCAPNG) plus a UID/flow export from the same capture. PCAPdroid with a per-app filter or an equivalent platform can help attribute traffic; also capture DNS and connection metadata from the device or gateway. Store complete originals and SHA-256 checksums. Never publish live credentials, tokens, message content, or unredacted user data.
6. Make a separate pass for TLS inspection only if possible and ethically authorized, acknowledging pinning and certificate behavior. Passive captures do not reveal HTTPS request bodies or the fields in an encrypted fingerprinting upload. Do not claim otherwise. Document blocked pinning rather than hiding missing payloads.
7. Repeat each run at least three times from a clean snapshot; report variation and outliers. Keep DNS/IP attribution contemporaneous, since CDNs and cloud IP geolocation change.

## Raw outputs to retain

- PCAP/PCAPNG from each run; no screenshots as the sole evidence.
- Package SHA-256, signing certificate, versionCode, emulator image/build fingerprint, test actions with timestamps.
- Per-packet CSV/TSV with timestamps, frame length, direction, 5-tuple, protocol stack, HTTP Host, TLS SNI, DNS query (as present).
- Per-connection 5-tuple, timestamps, sent and received bytes, app UID (when available), host attribution **method**, and uncertainty.
- DNS logs with answers and timestamps, not just queries, plus mapping source. Avoid treating SNI as a guaranteed final data recipient.
- Per-remote-IP operator attribution (ASN/WHOIS at measurement time), IP geolocation provider/date, and corporate headquarters separately. A China-operated service does not imply its packets physically crossed a Chinese border.
- All decryption errors, denied permissions, missing account steps, app crashes, and emulator incompatibilities.

## Denominators and classifications

Calculate each percentage using a plainly stated denominator, preferably the sum of captured app-attributable IP packet bytes (sent + received) within a defined observation interval. Also report sent and received separately and sample size. Total `frame.len` includes link-layer overhead, so state the layer and don't mix denominators. Do not add a percentage by *host count* and label it traffic share.

Classify traffic conservatively: `HTTP_cleartext` only when actual HTTP is decoded without TLS; `TLS_over_TCP` when TLS handshake/records were observed; `TCP_443_unknown` when only the conventional port identifies the flow; `QUIC_observed` when QUIC is decoded; `UDP_443_candidate` when port alone suggests it; `DNS` and `Other`. QUIC may carry HTTPS over HTTP/3, but UDP/443 by itself is not proof. Encrypted traffic remains content-unobserved unless a permitted, validated decrypted capture exists.

Endpoint metadata should distinguish: observed destination IP, observed DNS response, visible TLS SNI, HTTP Host, CDN/platform provider, app operator, and **separate** corporate ownership and IP geolocation. Mark unknown explicitly. If an IP is shared by several hostname identities or appears in only generic library strings, never force a single owner.

For comparisons, include both: (1) percentage of app-attributable bytes to each observed endpoint/ASN/geolocation, and (2) percentage of app-attributable bytes by protocol category. Provide an uncertainty bucket for unresolved ownership, redirects, and tunneling.

## Offline export example (requires tshark, not installed here)

```
./export_tshark_csv.sh capture.pcapng capture_frames.csv
python3 analyze_tshark_csv.py capture_frames.csv --device-ip 10.0.2.15 --out-prefix results/run_A
```

The output script handles packets from/to one known device IP and intentionally does not invent ASN/geolocation or plaintext payload contents. Manual enrichment must be documented in a separate source table.
