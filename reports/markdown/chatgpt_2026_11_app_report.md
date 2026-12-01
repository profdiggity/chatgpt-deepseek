<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

## ChatGPT 1.2026.314: App Privacy Report

Ivy Cyber | Sean O'Brien | November 2026 Android package | Research date: 21 November 2026

### Package identity

| Field | Verified value |
| --- | --- |
| Package | com.openai.chatgpt |
| Version | 1.2026.314 |
| Version code | 2631431 |
| Minimum Android API | 32 |
| Target Android API | 37 |
| Base APK SHA-256 | 42291c2010897f940e1691f357bfffcb8d35ba7c329104240d4b26412d3eae15 |
| Manifest declarations | 85 |
| Registered components | 135 |
| Explicitly exported components | 31 |
| Unique DEX class descriptors | 94723 |
| Methods in DEX headers | 531791 |
| Native libraries across APK splits | 12 |
| Exodus tracker matches | Segment; Sentry |

### Technical findings

The supplied Android package was reviewed offline with byte-level manifest parsing, the complete DEX type and string inventories, embedded resources and ELF libraries from the XAPK splits. The independently supplied Exodus scan matches its base APK fingerprint. It recognizes Segment analytics and Sentry crash reporting, while the wider compiled code includes further SDK families.

The November build requests 85 permissions, of which 43 are Health Connect read-related declarations. It also includes advertising ID, precise location, microphone, camera, contacts and calendar integration, SEND_SMS, CALL_PHONE and READ_PHONE_STATE. This manifest does not request READ_SMS or READ_CALL_LOG. Its expanded SDKs include Bitdrift, Plaid, Stripe and Persona, alongside Segment and Sentry. Native libcapture.so includes logging, buffering, crash and upload-related code references.

The network-security configuration specifies cleartextTrafficPermitted="false" and includes domain entries for verygoodproxy.com and three local/emulator addresses. The manifest declares allowBackup="false". The provider and activity exports include onboarding, payment and health-related surfaces. OpenAI's September 2026 policy and Health Connect instructions provide the most relevant company explanations of the affected data categories. [P26, H26, T26]

### SDK and third-party software families

| Detected family | Compiled class IDs | Likely software role |
| --- | --- | --- |
| Segment Analytics | 63 | analytics/profiling |
| Sentry | 815 | crash/error reporting |
| RevenueCat | 11 | subscriptions and purchase analytics |
| Statsig | 3 | experiment and configuration |
| Datadog | 46 | application observability |
| Bitdrift | 53 | telemetry and device logging |
| Persona identity verification | 1496 | identity document and biometric workflows |
| Stripe | 165 | payment processing |
| Plaid | 1087 | financial connections |
| LiveKit WebRTC | 176 | real-time media and connection stack |
| Google Firebase | 25 | Google mobile SDK infrastructure |
| Google Play Services | 91 | Google services and identity |
| Snap Valdi | 180 | native rendering UI framework |
| Snapchat modules | 61 | UI and runtime support libraries |
| Health Connect | 54 | health-data Android integration |
| Chromium WebView | 223 | web browser and WebView layer |
| Android CameraX | 118 | camera capture APIs |
| Ktor | 37 | network transport |
| OkHttp | 4 | HTTP stack |
| Retrofit | 1 | HTTP API client |
| AndroidX Media3 | 57 | media playback and recording |
| Netty | 30 | network runtime |
| Kotlin Coroutines | 11 | async runtime |

### Complete Android permission declarations

| # | Permission name | Manifest tag |
| --- | --- | --- |
| 1 | INTERNET | uses-permission |
| 2 | com.google.android.gms.permission.AD_ID | uses-permission |
| 3 | READ_ASSIST_STRUCTURE_SCREEN_CONTENT | uses-permission |
| 4 | ACCESS_NETWORK_STATE | uses-permission |
| 5 | ACCESS_WIFI_STATE | uses-permission |
| 6 | CHANGE_NETWORK_STATE | uses-permission |
| 7 | BLUETOOTH | uses-permission |
| 8 | MODIFY_AUDIO_SETTINGS | uses-permission |
| 9 | POST_NOTIFICATIONS | uses-permission |
| 10 | FOREGROUND_SERVICE | uses-permission |
| 11 | FOREGROUND_SERVICE_DATA_SYNC | uses-permission |
| 12 | FOREGROUND_SERVICE_MEDIA_PLAYBACK | uses-permission |
| 13 | POST_PROMOTED_NOTIFICATIONS | uses-permission |
| 14 | FOREGROUND_SERVICE_MICROPHONE | uses-permission |
| 15 | health.READ_HEALTH_DATA_HISTORY | uses-permission |
| 16 | health.READ_HEALTH_DATA_IN_BACKGROUND | uses-permission |
| 17 | health.READ_WEIGHT | uses-permission |
| 18 | health.READ_HEIGHT | uses-permission |
| 19 | health.READ_BODY_FAT | uses-permission |
| 20 | health.READ_BODY_WATER_MASS | uses-permission |
| 21 | health.READ_BONE_MASS | uses-permission |
| 22 | health.READ_LEAN_BODY_MASS | uses-permission |
| 23 | health.READ_BASAL_METABOLIC_RATE | uses-permission |
| 24 | health.READ_BLOOD_GLUCOSE | uses-permission |
| 25 | health.READ_BLOOD_PRESSURE | uses-permission |
| 26 | health.READ_BODY_TEMPERATURE | uses-permission |
| 27 | health.READ_OXYGEN_SATURATION | uses-permission |
| 28 | health.READ_RESTING_HEART_RATE | uses-permission |
| 29 | health.READ_RESPIRATORY_RATE | uses-permission |
| 30 | health.READ_HEART_RATE_VARIABILITY | uses-permission |
| 31 | health.READ_VO2_MAX | uses-permission |
| 32 | health.READ_ACTIVE_CALORIES_BURNED | uses-permission |
| 33 | health.READ_TOTAL_CALORIES_BURNED | uses-permission |
| 34 | health.READ_DISTANCE | uses-permission |
| 35 | health.READ_ELEVATION_GAINED | uses-permission |
| 36 | health.READ_FLOORS_CLIMBED | uses-permission |
| 37 | health.READ_STEPS | uses-permission |
| 38 | health.READ_WHEELCHAIR_PUSHES | uses-permission |
| 39 | health.READ_ACTIVITY_INTENSITY | uses-permission |
| 40 | health.READ_NUTRITION | uses-permission |
| 41 | health.READ_HYDRATION | uses-permission |
| 42 | health.READ_ALCOHOL_CONSUMPTION | uses-permission |
| 43 | health.READ_BASAL_BODY_TEMPERATURE | uses-permission |
| 44 | health.READ_CERVICAL_MUCUS | uses-permission |
| 45 | health.READ_INTERMENSTRUAL_BLEEDING | uses-permission |
| 46 | health.READ_MENSTRUAL_CYCLE_PHASE | uses-permission |
| 47 | health.READ_MENSTRUATION | uses-permission |
| 48 | health.READ_OVULATION_TEST | uses-permission |
| 49 | health.READ_SEXUAL_ACTIVITY | uses-permission |
| 50 | health.READ_HEART_RATE | uses-permission |
| 51 | health.READ_POWER | uses-permission |
| 52 | health.READ_SPEED | uses-permission |
| 53 | health.READ_EXERCISE | uses-permission |
| 54 | health.READ_SKIN_TEMPERATURE | uses-permission |
| 55 | health.READ_SLEEP | uses-permission |
| 56 | health.READ_MINDFULNESS | uses-permission |
| 57 | health.READ_PLANNED_EXERCISE | uses-permission |
| 58 | ACCESS_COARSE_LOCATION | uses-permission |
| 59 | CAMERA | uses-permission |
| 60 | RECORD_AUDIO | uses-permission |
| 61 | USE_FULL_SCREEN_INTENT | uses-permission |
| 62 | FOREGROUND_SERVICE_PHONE_CALL | uses-permission |
| 63 | com.android.alarm.permission.SET_ALARM | uses-permission |
| 64 | CALL_PHONE | uses-permission |
| 65 | READ_CONTACTS | uses-permission |
| 66 | READ_CALENDAR | uses-permission |
| 67 | WRITE_CALENDAR | uses-permission |
| 68 | SEND_SMS | uses-permission |
| 69 | DETECT_SCREEN_CAPTURE | uses-permission |
| 70 | FOREGROUND_SERVICE_MEDIA_PROJECTION | uses-permission |
| 71 | VIBRATE | uses-permission |
| 72 | ACCESS_FINE_LOCATION | uses-permission |
| 73 | MANAGE_OWN_CALLS | uses-permission |
| 74 | NFC | uses-permission |
| 75 | READ_BASIC_PHONE_STATE | uses-permission |
| 76 | WAKE_LOCK | uses-permission |
| 77 | com.google.android.c2dm.permission.RECEIVE | uses-permission |
| 78 | READ_PHONE_STATE | uses-permission |
| 79 | USE_BIOMETRIC | uses-permission |
| 80 | USE_FINGERPRINT | uses-permission |
| 81 | com.android.vending.BILLING | uses-permission |
| 82 | BLUETOOTH_CONNECT | uses-permission |
| 83 | RECEIVE_BOOT_COMPLETED | uses-permission |
| 84 | com.openai.chatgpt.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION | uses-permission |
| 85 | com.google.android.finsky.permission.BIND_GET_INSTALL_REFERRER_SERVICE | uses-permission |

### Exported component review

| Component | Type | Protection |
| --- | --- | --- |
| androidx.browser.customtabs.PostMessageService | service | application checks or none declared |
| com.openai.chatgpt.MainActivity | activity | application checks or none declared |
| com.openai.chatgpt.ImageEditActivity | activity-alias | application checks or none declared |
| com.openai.chatgpt.TextProcessorActivity | activity-alias | application checks or none declared |
| com.openai.chatgpt.ChatGptDeeplinkActivity | activity | application checks or none declared |
| com.openai.chatgpt.FilePreviewActivity | activity-alias | application checks or none declared |
| com.openai.feature.assistant.impl.AssistantProxyActivity | activity | application checks or none declared |
| com.openai.feature.assistant.impl.AssistantVoiceInteractionService | service | android.permission.BIND_VOICE_INTERACTION |
| com.openai.feature.voice.impl.quicktile.QuickTileService | service | android.permission.BIND_QUICK_SETTINGS_TILE |
| androidx.health.platform.client.impl.sdkservice.HealthDataSdkService | service | application checks or none declared |
| com.openai.feature.health.impl.HealthConnectRationaleActivity | activity | application checks or none declared |
| com.openai.feature.health.impl.HealthConnectPermissionUsageActivity | activity-alias | android.permission.START_VIEW_PERMISSION_USAGE |
| com.openai.feature.imagedetail.impl.whatsapp.WhatsAppStickerContentProvider | provider | application checks or none declared |
| com.openai.feature.onboarding.impl.otp.OtpDeepLinkActivity | activity | application checks or none declared |
| com.openai.feature.onboarding.impl.next.deeplink.ContinueRegistrationActivity | activity | application checks or none declared |
| com.openai.feature.auth.impl.web.WebRedirectActivity | activity | application checks or none declared |
| com.openai.feature.widget.WidgetReceiver | receiver | application checks or none declared |
| com.openai.feature.widget.WidgetInstallBroadcastReceiver | receiver | application checks or none declared |
| com.stripe.android.link.LinkRedirectHandlerActivity | activity | application checks or none declared |
| com.stripe.android.payments.StripeBrowserProxyReturnActivity | activity | application checks or none declared |
| com.stripe.android.googlepaylauncher.callback.StripeGooglePayPaymentDataCallbacksService | service | com.google.android.gms.permission.BIND_PAYMENTS_CALLBACK_SERVICE |
| com.plaid.internal.redirect.LinkRedirectActivity | activity | application checks or none declared |
| com.google.android.gms.auth.api.signin.RevocationBoundService | service | com.google.android.gms.auth.api.signin.permission.REVOCATION_NOTIFICATION |
| com.google.firebase.iid.FirebaseInstanceIdReceiver | receiver | com.google.android.c2dm.permission.SEND |
| com.stripe.android.financialconnections.lite.FinancialConnectionsSheetLiteRedirectActivity | activity | application checks or none declared |
| androidx.core.telecom.internal.MuteStateReceiver | receiver | application checks or none declared |
| androidx.core.telecom.internal.JetpackConnectionService | service | android.permission.BIND_TELECOM_CONNECTION_SERVICE |
| androidx.glance.appwidget.GlanceRemoteViewsService | service | android.permission.BIND_REMOTEVIEWS |
| androidx.work.impl.background.systemjob.SystemJobService | service | android.permission.BIND_JOB_SERVICE |
| androidx.work.impl.diagnostics.DiagnosticsReceiver | receiver | android.permission.DUMP |
| androidx.profileinstaller.ProfileInstallReceiver | receiver | android.permission.DUMP |

### Reviewed network-service and endpoint candidates

| Host | Operator | Inferred role |
| --- | --- | --- |
| ab.chatgpt.com | OpenAI | experimentation or API control |
| analytics.plaid.com | Plaid | analytics/error collection |
| android.chat.openai.com | OpenAI | Android ChatGPT backend |
| api-diagnostics.revenuecat.com | RevenueCat | purchase diagnostic endpoint |
| api-paywalls.revenuecat.com | RevenueCat | paywall configuration |
| api.mapbox.com | Mapbox | maps/tiles |
| api.openai.com | OpenAI | API endpoint |
| api.revenuecat.com | RevenueCat | purchase/entitlements |
| api.stripe.com | Stripe | payment API |
| auth.api.openai.org | OpenAI | authentication candidate |
| auth.openai.com | OpenAI | authentication |
| aw.api.openai.com | OpenAI | rum/instrumentation API |
| b.stripecdn.com | Stripe | payment frontend static assets |
| bzr.openai.com | OpenAI | events endpoint |
| cdn.openai.com | OpenAI | static content delivery |
| chatgpt.com | OpenAI | main service |
| cloudflare-dns.com | Cloudflare | DNS-over-HTTPS |
| codex-cloud-backend.chatgpt.com | OpenAI | WebSocket service |
| codex-cloud-environments.chatgpt.com | OpenAI | Codex environments |
| errors.stripe.com | Stripe | error reporting |
| firebaseinstallations.googleapis.com | Google Firebase | installation ID token service |
| hooks.stripe.com | Stripe | payment authentication callback |
| inquiry-fallback.withpersona.com | Persona | identity check fallback |
| m.stripe.com | Stripe | measurement/payment infrastructure |
| mfe.prod.us-exp-api.experiancs.com | Experiancs service, ownership not independently established | financial/identity integration |
| o33249.ingest.sentry.io | Sentry | errors and crash ingestion |
| ogimg.chatgpt.com | OpenAI | image previews |
| persistent.oaistatic.com | OpenAI | static app assets |
| production.plaid.com | Plaid | financial connections |
| q.stripe.com | Stripe | payments instrumentation |
| r.stripe.com | Stripe | payments instrumentation |
| tg.withpersona.com | Persona | identity integration |
| webrtc-consumer.withpersona.com | Persona | camera/video verification |

### Native application libraries

| Library | Size (bytes) |
| --- | --- |
| libandroidx.graphics.path.so | 10096 |
| libcapture.so | 1710104 |
| libdatastore_shared_counter.so | 10376 |
| libimage_processing_util_jni.so | 32528 |
| liblkjingle_peerconnection_so.so | 6005568 |
| libopenai_xplat_export.so | 8599736 |
| liborbit_characters_jni.so | 3252096 |
| libpl_droidsonroids_gif.so | 42416 |
| librenderscript-toolkit.so | 394112 |
| libsentry-android.so | 19928 |
| libsentry.so | 884416 |
| libsurface_util_jni.so | 4896 |

### Privacy and terms references

US privacy policy (10 September 2026) [P26]; European privacy policy (24 August 2026) [E26]; Terms effective 1 January 2026 [T26]; Health Connect documentation [H26].

The ZIP contains the underlying decoded manifests, all DEX classes and indexed strings, extended native-library metadata, original scanner reports, and a separate report assessing the dated corporate privacy disclosures against the software inventory.

### Publisher

Ivy Cyber | Sean O'Brien | sean@ivycyber.com | https://ivycyber.com | GPG 2E12848899B2F463409B95A82C83959AD748331E. Original analysis: CC0 1.0 Universal; third-party materials remain independently licensed.
