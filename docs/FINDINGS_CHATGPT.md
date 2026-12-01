<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# ChatGPT for Android: findings, January 2025 to November 2026

Data: `data/chatgpt/` (per-build folders and cross-build matrices). Scanner records: `scanner_records/chatgpt/`.

Builds: 1.2025.007 (January 2025), 1.2025.035 (February 2025), 1.2025.238 (31 August 2025), 1.2026.111 (April 2026), 1.2026.314 (November 2026). All are signed with the same Google Play app-signing key (RSA 4,096-bit). VirusTotal reports no vendor flags. Exodus Privacy finds two tracker signatures (Segment, Sentry) in every build, with permission counts matching this analysis (23, 23, 31, 31, 85).

## Findings

**Growth.** Declared permissions rose from 23 (January and February 2025) to 31 (August 2025, April 2026) and 85 (November 2026). Runtime ("dangerous") permissions rose from 6 to 55. Exported components rose from 11 to 31. The code grew from about 29,000 classes to about 95,000 (chatgpt_summary_by_build.csv).

**SDKs** (chatgpt_sdk_matrix.csv). Throughout, the app carries a constant core of United States analytics and monitoring:
* Segment (analytics) and Statsig (experimentation and event logging)
* Sentry (errors and performance, with a session-replay module from January 2025 onwards)
* Datadog real-user monitoring
* Firebase Cloud Messaging and Installations
* RevenueCat (subscriptions) and Persona (identity verification)
* LiveKit (real-time voice)

The additions trace new business lines:
* *31 August 2025:* Stripe payments (including Financial Connections, Link and 3DS2) and the Google Places and Maps SDKs.
* *November 2026:* Plaid bank-account linking, Very Good Security card tokenization, Bitdrift observability with a second session-replay target, and the Health Connect client.

Neither Google's advertising SDK nor any attribution SDK is bundled in any build.

**Capabilities** (chatgpt_special_capabilities.csv; permissions in chatgpt_permissions_matrix.csv):
* *31 August 2025:* ChatGPT can register as the phone's default digital assistant (voice interaction service). It requests precise location and biometrics.
* *April 2026:*
  * an accessibility service (ConversationScreenAccessibilityService)
  * the Google advertising-ID permission
* *November 2026:*
  * 43 Health Connect read permissions, covering 41 types of health data: among them heart rate, sleep, blood glucose, blood pressure, nutrition, menstruation, ovulation tests, cervical mucus and sexual activity, plus history and background access
  * permission to send SMS, to place and manage phone calls (with a telecom connection service), and to read phone state
  * a notification listener service
  * screen-content assist structure, NFC, Bluetooth and calendar write

**Features evidenced by interface text** (chatgpt_feature_timeline.csv):
* *Advertising.* In-app advertising appears in April 2026 and expands by November 2026: sponsored ads, ad history, ad personalization, and "clear all ads history and interests data".
* *Age assurance.* Every build asks users to confirm parental or guardian consent; age verification and parental controls with guardian linking appear in April 2026.
* *Voice training.* Every build offers an opt-in toggle to "include your audio or video recordings from voice mode to train our models"; by default recordings "are saved but not used for training".
* *Precise location (November 2026).* Its text says ChatGPT "may use your approximate or precise location for local answers and share it with trusted providers".
* *SMS (November 2026).* Its text asks the user to "allow SMS access so ChatGPT can find and read the text messages you ask about".
* *Calendar and notifications (November 2026).* There is calendar-reading text, and notification access "to control your media".
* *Shopping and checkout.* These appear from August 2025.

**Endpoints** (chatgpt_<version>/urls_in_code.txt and hosts_classified.csv).
* *Growth.* Hosts named in code rose from 73 (January 2025) to 326 (November 2026). Third-party organizations rose from 12 to 32.
* *Organizations named:* analytics and monitoring vendors; payment and identity providers (Stripe, Plaid, Very Good Security, Persona, Experian, Prove); retailers (Walmart, Best Buy, B&H, Adorama, Afterpay); and, in 2026, national child-safety and crisis helplines.

**Deep links and package visibility** (deep_links.csv, package_visibility_queries.csv).
* *Deep links.* By November 2026 the app registers deep links for bank-linking callbacks (chatgpt.com/wallet/bank/callback; plaid://), QR login, and OpenAI e-mail link domains (click., link., r. and s.openai.com).
* *Visible apps.* It also declares visibility of specific third-party apps.
  * *April 2026:* WhatsApp, Signal, Telegram, Instagram, Facebook, Messenger, TikTok, Snapchat, KakaoTalk, LINE, Gmail and Outlook.
  * *November 2026:* 1Password, Google Contacts, Health Connect, Google Maps, YouTube, LinkedIn, Spotify, Uber, Lyft and Waymo.

**Client keys** (client_keys_redacted.csv). Each build embeds client-side keys for Google APIs, Sentry, Statsig, Datadog, RevenueCat, Firebase and Mapbox. These are recorded in redacted form only.

**Network security.**
* *1.2025.007 to 1.2026.111:* no custom configuration; their target API makes Android disallow cleartext HTTP by default.
* *1.2026.314:* disallows cleartext explicitly. It names Very Good Security's proxy domain and development addresses.

**Policies** (chatgpt_policies_in_force.csv). The rest-of-world Terms of Use and Privacy Policy apply in South Africa. The app links to openai.com/privacy and openai.com/terms throughout. By November 2026 it also links to the usage policies, privacy.openai.com, the data-controls FAQ and a Korean-language Terms of Use. It shows in-app consent text for minors: "you confirm that you have parental or guardian consent to use ChatGPT".


## Security and privacy engineering review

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
* Play license protection (pairip) is present until April 2026.

## Cryptography strings

ECB, DESede and RC4 strings appear in the 2025 to 2026 builds, and MD5 and SHA-1 strings in all builds. They are most likely in bundled libraries. Their presence does not show weak encryption of user data. Keystore-backed key generation appears from April 2026.
