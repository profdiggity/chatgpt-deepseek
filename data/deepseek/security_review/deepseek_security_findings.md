<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# DeepSeek for Android: security review (five builds)

See deepseek_security_matrix.csv and the per-build security_scan_<version>.json files.

| Area | Finding |
|---|---|
| Signing | 1.0.7 is signed with DeepSeek's own RSA 2,048-bit key (v1 and v2). From 1.4.1 every build is signed with the same Google Play app-signing key (RSA 4,096); 2.8.0 drops v1. |
| Build flags | No build is debuggable. |
| Backup | 1.0.7: allowBackup="true" with empty full-backup and cloud-backup rules. 1.4.1 onwards: allowBackup="false". |
| Cleartext | Permitted in every build by the network security configuration. Plain-HTTP Shumei fingerprint and asset URLs are present in every build; a China Mobile plain-HTTP URL is present from 1.4.1. |
| Trust anchors | System only in release builds. 2.8.0 adds debug-only trust of user certificates. |
| Certificate pinning | None in any build. |
| TLS validation | A custom HostnameVerifier performs checks. WebView SSL-error overrides (Shumei captcha, app WebView) call the superclass and log; none proceeds. |
| File provider | 1.0.7 maps root-path "/" (the whole file system) and external files. Later builds use cache paths only. |
| Exported components | 4 (2 unprotected) to 10 (4 unprotected): MainActivity, the WeChat entry activity, a share proxy and a share-result receiver. Quick-settings tiles are permission-protected. |
| Embedded secrets | custom-AppKey and custom-AppSecret in the manifest from 1.4.1 (redacted in the record). |
| Device identifiers | AdvertisingIdClient, Build.getSerial, ANDROID_ID and the network operator in every build. IMEI (getDeviceId) in 1.0.7 and 1.4.1. SIM operator and Wi-Fi connection info from 1.4.1. |
| WebView | One JavaScript interface, JavaScript enabled and file access set, in every build. |
| Anti-tampering | Root, Frida and Xposed strings; Runtime.exec (2 to 4 references). |
| Cryptography strings | ECB, MD5 and SHA-1 strings in all builds; RC4 in 2.8.0. These are likely in bundled libraries. |
