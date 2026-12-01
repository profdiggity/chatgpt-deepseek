<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# DeepSeek for Android: findings, January 2025 to November 2026

Data: `data/deepseek/` (per-build folders and cross-build matrices). Network evidence: `data/network/deepseek_2025-01-27/`. Scanner records: `scanner_records/deepseek/`.

## Builds analyzed

| Build | Period | Version code | Signing | Exodus | VirusTotal |
|---|---|---|---|---|---|
| 1.0.7 | 27 January 2025 | 36 | DeepSeek's own key (RSA 2,048; v1 and v2) | January 2025 page: 8 permissions (build 38) | no flags |
| 1.4.1 | September 2025 | 110 | Google Play app-signing key (RSA 4,096) | 16 September 2025: 1 signature, 10 permissions | no flags |
| 1.7.5 | February 2026 | 172 | same Play key | 17 February 2026: 1 signature, 11 permissions | no flags |
| 2.0.1 | April 2026 | 206 | same Play key | 25 April 2026: 1 signature, 12 permissions | no flags |
| 2.8.0 | November 2026 | 298 | same Play key (v2 and v3 only) | 16 November 2026: 1 signature, 23 permissions | no flags |

Exodus's single signature is labelled "Pangle" in every report. It matches com.bytedance code; no Pangle advertising packages are present. The permission counts match this analysis. Between January and September 2025, the app moved from DeepSeek's own signing key to Google Play app signing.

The method is the same as for ChatGPT (Androguard; the scripts in scripts/). Per-build evidence is in deepseek_<version>/. Cross-build tables: deepseek_summary_by_build.csv, deepseek_permissions_matrix.csv, deepseek_sdk_matrix.csv, deepseek_special_capabilities_and_device_access.csv, deepseek_feature_timeline.csv, deepseek_policy_links_by_build.csv. The security review is in security_review/.

## Findings

**1. Permissions.**
* *Growth:* 7 → 10 → 11 → 12 → 23. Runtime permissions: 1 → 8.
* *Every build:* camera, plus access to the OAID advertising identifier through the Mobile Security Alliance permission (com.asus.msa.SupplementaryDID.ACCESS).
* *February 2026:* adds the microphone.
* *November 2026:* adds Bluetooth, notifications, photos, foreground microphone and media playback, and a permission for OPPO's capability service.
* *Never declared:* location, contacts, SMS, calls or health data.

**2. Third-party SDKs.** Constant across all builds:
* *ByteDance's AppLog analytics and APM performance monitoring,* served from Volcano Engine domains (volceapplog.com, volces.com, databyterangers.com.cn), with ByteDance's encryptor and log libraries (libEncryptorP, libvolc_log)
* *Shumei's SmAntiFraud device-fingerprinting SDK,* with regional fingerprint and captcha endpoints: Beijing, North America, Singapore, a "sa" region, and from November 2026 a European endpoint (api-device-eur)
* *Tencent's WeChat OpenSDK*

Additions:
* *September 2025:* MobTech's FlyVerify carrier one-tap login, with China Mobile (cmpassport.com, i139.cn), China Telecom (e.189.cn) and China Unicom (wosms.cn) endpoints; hCaptcha; Google Play license protection.
* *February 2026:* Google Play Billing.
* *November 2026:* Tencent TRTC real-time audio and video (about 650 classes), used for voice calls, and CameraX.

No Western analytics, advertising or attribution SDK is bundled.

**3. Device identifiers and device data in code.**
* *Every build:*
  * Google's advertising ID (AdvertisingIdClient, without the AD_ID permission)
  * the hardware serial number (Build.getSerial)
  * ANDROID_ID
  * the network operator name
  * the clipboard
  * last-known location (with no location permission declared)
* *January and September 2025 only:* the IMEI (TelephonyManager.getDeviceId).
* *From September 2025:* the SIM operator and Wi-Fi connection information.
* *November 2026:* screen capture (MediaProjection, in the TRTC SDK) is referenced.
* *DeepSeek's own disclosure* says the Shumei SDK collects device identifiers, including Android ID and OAID, and installed-application information.
* *For comparison,* no ChatGPT build references the IMEI, the serial number or the advertising-ID client.

**4. Network and transport.**
* *Cleartext.* Every build's network security configuration permits cleartext HTTP. Every build contains plain-HTTP addresses for Shumei's fingerprint tracker (http://fp-it-tracker.fengkongcloud.com/v3/tracker) and asset server. Builds from September 2025 add http://crbt.i139.cn (China Mobile).
* *Debug override.* 2.8.0 adds a debug-only override that trusts user certificates.
* *Pinning.* No build pins certificates.
* *TLS validation.* The custom hostname verifier performs checks, and the WebView SSL-error handlers do not proceed.

**5. Other security points.**
* *Backup.* 1.0.7 allows backup with empty rules; backup is off from September 2025.
* *File provider.* 1.0.7's provider maps root-path "/", the whole device file system, in addition to external files. This is narrowed to cache paths later.
* *Embedded secret.* From September 2025 the manifest carries a hard-coded SDK AppKey and AppSecret (custom-AppKey, custom-AppSecret), consistent with MobTech's configuration. Recorded here in redacted form.
* *Anti-tampering.* Root, Frida and Xposed detection strings and Runtime.exec calls appear in every build, consistent with the Shumei SDK.

**6. User-facing features** (deepseek_feature_timeline.csv).
* *September 2025:* the model-training opt-out ("Improve the model for everyone", "Allow your content to be used to train our models") and a "Collected Personal Information" page. 1.0.7 has no in-app training control.
* *November 2026:*
  * "Minor Mode", set by birth month and year and completed with a guardian's phone number
  * text requiring "a valid mainland China phone number" for phone login
  * voice calls ("Call DeepSeek")
  * Photo-to-Ask quick-settings tiles
  * data export
  * login-device management
  * read-aloud

**7. Policy links in the app** (deepseek_policy_links_by_build.csv).
* *1.0.7* links to the English and Chinese privacy policy and terms on platform.deepseek.com and chat.deepseek.com. It also links to an app-permissions page and a third-party information-sharing list.
* *From September 2025* the links move to cdn.deepseek.com/policies. The privacy policy and terms are offered in en-US and zh-CN. The app-permissions page, the third-party information-sharing list and the collected-personal-information page are linked only in zh-CN.

**8. Observed traffic, January 2025.** The author's network analysis of 1.0.7 found:
* about 30 per cent of traffic went to servers in mainland China
* more was routed through Taobao-owned servers in Germany
* there were connections to TikTok, Tencent and ByteDance
* a device-profile upload went to Shumei (fp-it.fengkongcloud.com/deviceprofile/v4)

See deepseek_observed_network_2025-01-27.csv.

## Security review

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
