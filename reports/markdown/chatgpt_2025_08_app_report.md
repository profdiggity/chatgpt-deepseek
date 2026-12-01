<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

## ChatGPT 1.2025.238: App Privacy Report

Ivy Cyber | Sean O'Brien | 31 August 2025 Android package | Research date: 21 November 2026

### Package identity

| Field | Verified value |
| --- | --- |
| Package | com.openai.chatgpt |
| Version | 1.2025.238 |
| Version code | 2523809 |
| Minimum Android API | 23 |
| Target Android API | 36 |
| Base APK SHA-256 | ac93cb172e38ee2bf796aef8a606506d8ac76c38792ea54f7ff0d5aaef616624 |
| Manifest declarations | 31 |
| Registered components | 102 |
| Explicitly exported components | 19 |
| Unique DEX class descriptors | 41833 |
| Methods in DEX headers | 257375 |
| Native libraries across APK splits | 10 |
| Exodus tracker matches | Segment; Sentry |

### Technical findings

The supplied Android package was reviewed offline with byte-level manifest parsing, the complete DEX type and string inventories, embedded resources and ELF libraries from the XAPK splits. The independently supplied Exodus scan matches its base APK fingerprint. It recognizes Segment analytics and Sentry crash reporting, while the wider compiled code includes further SDK families.

The August build registers 31 permissions, including approximate and precise location, contacts and calendar reads, microphone and camera, biometric APIs, media-selection capabilities, and screen-capture detection. Its compiled software includes Stripe, RevenueCat, Statsig, Persona, Sentry, Segment and LiveKit components. The native ARM64 split includes Krisp noise-reduction and LiveKit peer-connection libraries. The app manifest sets allowBackup="false", and no custom network-security file is linked from the base application.

OpenAI's applicable company privacy disclosures describe user content, audio, device identifiers, logging, and service providers. These categories can be compared with SDK-specific host strings without assuming each SDK necessarily initialized. [P25, T25]

### SDK and third-party software families

| Detected family | Compiled class IDs | Likely software role |
| --- | --- | --- |
| Segment Analytics | 32 | analytics/profiling |
| Sentry | 559 | crash/error reporting |
| RevenueCat | 1720 | subscriptions and purchase analytics |
| Statsig | 284 | experiment and configuration |
| Datadog | 51 | application observability |
| Persona identity verification | 1647 | identity document and biometric workflows |
| Stripe | 650 | payment processing |
| LiveKit | 28 | real-time audio/video infrastructure |
| LiveKit WebRTC | 448 | real-time media and connection stack |
| Google Firebase | 18 | Google mobile SDK infrastructure |
| Google Play Services | 185 | Google services and identity |
| Auth0 | 25 | identity and OAuth |
| Chromium WebView | 54 | web browser and WebView layer |
| Android CameraX | 86 | camera capture APIs |
| Ktor | 83 | network transport |
| OkHttp | 1 | HTTP stack |
| AndroidX Media3 | 6 | media playback and recording |

### Complete Android permission declarations

| # | Permission name | Manifest tag |
| --- | --- | --- |
| 1 | INTERNET | uses-permission |
| 2 | DETECT_SCREEN_CAPTURE | uses-permission |
| 3 | FOREGROUND_SERVICE_DATA_SYNC | uses-permission |
| 4 | READ_CONTACTS | uses-permission |
| 5 | READ_CALENDAR | uses-permission |
| 6 | com.android.alarm.permission.SET_ALARM | uses-permission |
| 7 | ACCESS_COARSE_LOCATION | uses-permission |
| 8 | CAMERA | uses-permission |
| 9 | READ_EXTERNAL_STORAGE | uses-permission |
| 10 | READ_MEDIA_IMAGES | uses-permission |
| 11 | READ_MEDIA_VISUAL_USER_SELECTED | uses-permission |
| 12 | RECORD_AUDIO | uses-permission |
| 13 | POST_NOTIFICATIONS | uses-permission |
| 14 | FOREGROUND_SERVICE_MICROPHONE | uses-permission |
| 15 | VIBRATE | uses-permission |
| 16 | ACCESS_NETWORK_STATE | uses-permission |
| 17 | com.android.vending.BILLING | uses-permission |
| 18 | ACCESS_FINE_LOCATION | uses-permission |
| 19 | ACCESS_WIFI_STATE | uses-permission |
| 20 | USE_BIOMETRIC | uses-permission |
| 21 | USE_FINGERPRINT | uses-permission |
| 22 | WAKE_LOCK | uses-permission |
| 23 | com.google.android.c2dm.permission.RECEIVE | uses-permission |
| 24 | FOREGROUND_SERVICE | uses-permission |
| 25 | FOREGROUND_SERVICE_MEDIA_PROJECTION | uses-permission |
| 26 | RECEIVE_BOOT_COMPLETED | uses-permission |
| 27 | com.openai.chatgpt.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION | uses-permission |
| 28 | BLUETOOTH | uses-permission |
| 29 | MODIFY_AUDIO_SETTINGS | uses-permission |
| 30 | com.google.android.finsky.permission.BIND_GET_INSTALL_REFERRER_SERVICE | uses-permission |
| 31 | com.android.vending.CHECK_LICENSE | uses-permission |

### Exported component review

| Component | Type | Protection |
| --- | --- | --- |
| com.openai.chatgpt.MainActivity | activity | application checks or none declared |
| com.openai.chatgpt.TextProcessorActivity | activity-alias | application checks or none declared |
| com.auth0.android.provider.RedirectActivity | activity | application checks or none declared |
| com.openai.feature.assistant.impl.AssistantProxyActivity | activity | application checks or none declared |
| com.openai.feature.assistant.impl.AssistantVoiceInteractionService | service | android.permission.BIND_VOICE_INTERACTION |
| com.openai.feature.voice.impl.quicktile.QuickTileService | service | android.permission.BIND_QUICK_SETTINGS_TILE |
| com.openai.voice.assistant.AssistantActivity | activity | application checks or none declared |
| com.openai.feature.widget.WidgetReceiver | receiver | application checks or none declared |
| com.openai.feature.widget.DefaultVoiceWidgetReceiver | receiver | application checks or none declared |
| com.openai.feature.widget.WidgetInstallBroadcastReceiver | receiver | application checks or none declared |
| com.stripe.android.link.LinkRedirectHandlerActivity | activity | application checks or none declared |
| com.stripe.android.payments.StripeBrowserProxyReturnActivity | activity | application checks or none declared |
| com.stripe.android.financialconnections.lite.FinancialConnectionsSheetLiteRedirectActivity | activity | application checks or none declared |
| com.google.firebase.iid.FirebaseInstanceIdReceiver | receiver | com.google.android.c2dm.permission.SEND |
| androidx.glance.appwidget.GlanceRemoteViewsService | service | android.permission.BIND_REMOTEVIEWS |
| com.google.android.gms.auth.api.signin.RevocationBoundService | service | com.google.android.gms.auth.api.signin.permission.REVOCATION_NOTIFICATION |
| androidx.work.impl.background.systemjob.SystemJobService | service | android.permission.BIND_JOB_SERVICE |
| androidx.work.impl.diagnostics.DiagnosticsReceiver | receiver | android.permission.DUMP |
| androidx.profileinstaller.ProfileInstallReceiver | receiver | android.permission.DUMP |

### Reviewed network-service and endpoint candidates

| Host | Operator | Inferred role |
| --- | --- | --- |
| ab.chatgpt.com | OpenAI | experimentation or API control |
| android.chat.openai.com | OpenAI | Android ChatGPT backend |
| api-diagnostics.revenuecat.com | RevenueCat | purchase diagnostic endpoint |
| api-paywalls.revenuecat.com | RevenueCat | paywall configuration |
| api.mapbox.com | Mapbox | maps/tiles |
| api.openai.com | OpenAI | API endpoint |
| api.revenuecat.com | RevenueCat | purchase/entitlements |
| api.stripe.com | Stripe | payment API |
| auth.openai.com | OpenAI | authentication |
| b.stripecdn.com | Stripe | payment frontend static assets |
| cdn.openai.com | OpenAI | static content delivery |
| chatgpt.com | OpenAI | main service |
| cloudflare-dns.com | Cloudflare | DNS-over-HTTPS |
| errors.stripe.com | Stripe | error reporting |
| firebaseinstallations.googleapis.com | Google Firebase | installation ID token service |
| hooks.stripe.com | Stripe | payment authentication callback |
| inquiry-fallback.withpersona.com | Persona | identity check fallback |
| js.stripe.com | Stripe | JavaScript payment library |
| m.stripe.com | Stripe | measurement/payment infrastructure |
| maps.googleapis.com | Google | maps API |
| o33249.ingest.sentry.io | Sentry | errors and crash ingestion |
| persistent.oaistatic.com | OpenAI | static app assets |
| q.stripe.com | Stripe | payments instrumentation |
| r.stripe.com | Stripe | payments instrumentation |
| realtime.chatgpt.com | OpenAI | real-time voice or conversation |
| webrtc-consumer.withpersona.com | Persona | camera/video verification |

### Native application libraries

| Library | Size (bytes) |
| --- | --- |
| libandroidx.graphics.path.so | 10096 |
| libimage_processing_util_jni.so | 29008 |
| libkrisp-audio-sdk.so | 1624064 |
| libkrisp_noise_cancellation.so | 38968 |
| liblkjingle_peerconnection_so.so | 12011856 |
| libpairipcore.so | 476272 |
| librenderscript-toolkit.so | 408896 |
| libsentry-android.so | 16832 |
| libsentry.so | 772336 |
| libsurface_util_jni.so | 4832 |

### Privacy and terms references

Privacy policy (27 June 2025) [P25]; Terms effective 11 December 2024 [T25].

The ZIP contains the underlying decoded manifests, all DEX classes and indexed strings, extended native-library metadata, original scanner reports, and a separate report assessing the dated corporate privacy disclosures against the software inventory.

### Publisher

Ivy Cyber | Sean O'Brien | sean@ivycyber.com | https://ivycyber.com | GPG 2E12848899B2F463409B95A82C83959AD748331E. Original analysis: CC0 1.0 Universal; third-party materials remain independently licensed.
