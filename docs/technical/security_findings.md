<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# ChatGPT Android: security and privacy engineering review (five builds)

See security_matrix.csv and the per-build security_scan_<version>.json files.

## Signing and build hygiene

* *Signing.* All five builds are signed with the same Play app-signing key: RSA 4,096-bit, SHA-256, valid 2023 to 2053, certificate SHA-256 b24f4bfb….
  * The 2025 builds carry v1, v2 and v3 signatures.
  * The 2026 builds drop v1 (v2 and v3 only), which is appropriate for minimum SDK 32.
* *Build flags.* No build is debuggable or test-only. Native libraries are not extracted.
* *Development leftovers.* Every build lists auth0-dev.openai.com as a deep-link host, and 1.2026.314 adds chatgpt-staging.com. 1.2026.314 also lists development addresses (10.0.2.2, localhost) in its network configuration.

## Backup

* *January and February 2025* (1.2025.007, 1.2025.035): allowBackup="true", with empty full-backup and cloud-backup rules. Nothing is excluded, so app data could be included in the user's Google cloud backup.
* *August 2025 onwards:* allowBackup="false".

## Transport security

* *Cleartext.* No build permits cleartext HTTP. The 2025 and April 2026 builds rely on the platform default. 1.2026.314 states it explicitly, and names Very Good Security's proxy domain.
* *Certificate pinning.* None is configured in any build: no pin-set in the network security configuration, no OkHttp CertificatePinner, and no sha256/ pin strings. Traffic is protected by the system trust store alone.
* *TLS validation.* No custom TrustManager or HostnameVerifier was found to accept all certificates.
  * The JAIN-SIP stack (about 600 classes) bundled in the 2025 builds has TrustManagers that perform checks. The stack is removed in 2026.
  * No WebView SSL-error handler calls proceed(); those found cancel or log the error.

## WebView exposure

* *JavaScript bridges.* Calls to addJavascriptInterface rise from 2 (January 2025) to 5 (November 2026). These native bridges are reachable by page JavaScript.
* *File access.* setAllowFileAccess rises from 0 to 5.
* *Debugging.* setWebContentsDebuggingEnabled is referenced in the 2026 builds.
* *Universal file access.* No build enables universal or file-URL cross-origin access.

## Exported attack surface

* *Growth.* Exported components rise from 11 (4 without permission) to 31 (19 without permission; the WhatsApp sticker provider is protected by WhatsApp's read permission).
* *Unprotected entry points in November 2026* include:
  * the deep-link, OTP and registration activities (App Links with autoVerify)
  * Stripe, Plaid and Financial Connections redirect activities
  * text-processing, image-edit and file-preview aliases
  * the Health Connect rationale activity
  * the Custom Tabs PostMessage service
  * widget receivers
  * *File providers.* Five file providers share cache or files paths. In 2025 the Persona SDK's provider maps the whole external storage root (external-path "."); by August 2025 it maps the whole Persona files directory.

## Device and personal-data access in code

* *Device identifiers.* ANDROID_ID is read from August 2025 onwards (the exact "android_id" key with Settings.Secure.getString); it is absent from the January and February 2025 builds. The SIM operator is read in every build; the network operator name from November 2026.
* *Clipboard.* getPrimaryClip is read in every build.
* *Location.* Last-known location in every build.
* *Microphone and screen.* AudioRecord and MediaRecorder; MediaProjection screen capture in every build.
* *November 2026 additions:*
  * SmsManager.sendTextMessage and sendMultipartTextMessage
  * TelecomManager.placeCall
  * NotificationListenerService.getActiveNotifications
  * BluetoothAdapter.getBondedDevices
  * NfcAdapter.enableReaderMode
* *April 2026 only:* AccessibilityService.getRootInActiveWindow. The service reads "screen text and controls when you use Share Screen"; its configuration has canRetrieveWindowContent and is declared not to be an accessibility tool.
* *November 2026 assistant configuration:* usesAssistData, usesAssistScreenshots and usesAssistStructureScreenContent are all true. When ChatGPT is set as the default assistant, it receives a screenshot and the on-screen structure of whatever app is open.
* *Not found in any build:* reading IMEI, phone number, subscriber ID or serial; enumerating installed packages; dynamic DEX loading.

## Anti-tampering and integrity

* Every build contains root, emulator and hooking-detection strings (Magisk, su, test-keys, goldfish, Frida, Xposed). These are consistent with the identity-verification and integrity SDKs.
* Play licence protection (pairip) is present until April 2026.

## Cryptography strings

ECB, DESede and RC4 strings appear in the 2025 to 2026 builds, and MD5 and SHA-1 strings in all builds. They are most likely in bundled libraries. Their presence does not show weak encryption of user data. Keystore-backed key generation appears from April 2026.
