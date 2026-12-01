<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# ChatGPT: Manifest, Permissions and Security Surface

Security-oriented second pass with full exported-component inventory

Sean O’Brien  |  Ivy Cyber  |  21 November 2026

## Manifest timeline

Android permission counts, component exports and backup settings are verified from the five source XAPKs. An exported activity is not automatically a vulnerability; the review focuses on entry points, their expected inputs, and whether the manifest delegates protections to Android or to application code.

| Build | Requests | Health reads | All components | Exported | Backup |
| --- | --- | --- | --- | --- | --- |
| 1.2025.007 | 23 | 0 | 58 | 11 | Enabled |
| 1.2025.035 | 23 | 0 | 57 | 11 | Enabled |
| 1.2025.238 | 31 | 0 | 102 | 19 | Disabled |
| 1.2026.111 | 31 | 0 | 107 | 23 | Disabled |
| 1.2026.314 | 85 | 43 | 138 | 31 | Disabled |

## Permission comparison: August 2025 and November 2026

### 1.2025.238

| Requested permission | Category |
| --- | --- |
| ACCESS_COARSE_LOCATION | Other platform or app ecosystem |
| ACCESS_FINE_LOCATION | Other platform or app ecosystem |
| ACCESS_NETWORK_STATE | Other platform or app ecosystem |
| ACCESS_WIFI_STATE | Other platform or app ecosystem |
| BLUETOOTH | Other platform or app ecosystem |
| CAMERA | Other platform or app ecosystem |
| DETECT_SCREEN_CAPTURE | Other platform or app ecosystem |
| FOREGROUND_SERVICE | Other platform or app ecosystem |
| FOREGROUND_SERVICE_DATA_SYNC | Other platform or app ecosystem |
| FOREGROUND_SERVICE_MEDIA_PROJECTION | Other platform or app ecosystem |
| FOREGROUND_SERVICE_MICROPHONE | Other platform or app ecosystem |
| INTERNET | Other platform or app ecosystem |
| MODIFY_AUDIO_SETTINGS | Other platform or app ecosystem |
| POST_NOTIFICATIONS | Other platform or app ecosystem |
| READ_CALENDAR | Other platform or app ecosystem |
| READ_CONTACTS | Other platform or app ecosystem |
| READ_EXTERNAL_STORAGE | Other platform or app ecosystem |
| READ_MEDIA_IMAGES | Other platform or app ecosystem |
| READ_MEDIA_VISUAL_USER_SELECTED | Other platform or app ecosystem |
| RECEIVE_BOOT_COMPLETED | Other platform or app ecosystem |
| RECORD_AUDIO | Other platform or app ecosystem |
| USE_BIOMETRIC | Other platform or app ecosystem |
| USE_FINGERPRINT | Other platform or app ecosystem |
| VIBRATE | Other platform or app ecosystem |
| WAKE_LOCK | Other platform or app ecosystem |
| com.android.alarm.permission.SET_ALARM | Other platform or app ecosystem |
| com.android.vending.BILLING | Other platform or app ecosystem |
| com.android.vending.CHECK_LICENSE | Other platform or app ecosystem |
| com.google.android.c2dm.permission.RECEIVE | Other platform or app ecosystem |
| com.google.android.finsky.permission.BIND_GET_INSTALL_REFERRER_SERVICE | Other platform or app ecosystem |
| com.openai.chatgpt.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION | Other platform or app ecosystem |

### 1.2026.314

| Requested permission | Category |
| --- | --- |
| ACCESS_COARSE_LOCATION | Other platform or app ecosystem |
| ACCESS_FINE_LOCATION | Other platform or app ecosystem |
| ACCESS_NETWORK_STATE | Other platform or app ecosystem |
| ACCESS_WIFI_STATE | Other platform or app ecosystem |
| BLUETOOTH | Other platform or app ecosystem |
| BLUETOOTH_CONNECT | Other platform or app ecosystem |
| CALL_PHONE | Other platform or app ecosystem |
| CAMERA | Other platform or app ecosystem |
| CHANGE_NETWORK_STATE | Other platform or app ecosystem |
| DETECT_SCREEN_CAPTURE | Other platform or app ecosystem |
| FOREGROUND_SERVICE | Other platform or app ecosystem |
| FOREGROUND_SERVICE_DATA_SYNC | Other platform or app ecosystem |
| FOREGROUND_SERVICE_MEDIA_PLAYBACK | Other platform or app ecosystem |
| FOREGROUND_SERVICE_MEDIA_PROJECTION | Other platform or app ecosystem |
| FOREGROUND_SERVICE_MICROPHONE | Other platform or app ecosystem |
| FOREGROUND_SERVICE_PHONE_CALL | Other platform or app ecosystem |
| INTERNET | Other platform or app ecosystem |
| MANAGE_OWN_CALLS | Other platform or app ecosystem |
| MODIFY_AUDIO_SETTINGS | Other platform or app ecosystem |
| NFC | Other platform or app ecosystem |
| POST_NOTIFICATIONS | Other platform or app ecosystem |
| POST_PROMOTED_NOTIFICATIONS | Other platform or app ecosystem |
| READ_ASSIST_STRUCTURE_SCREEN_CONTENT | Other platform or app ecosystem |
| READ_BASIC_PHONE_STATE | Other platform or app ecosystem |
| READ_CALENDAR | Other platform or app ecosystem |
| READ_CONTACTS | Other platform or app ecosystem |
| READ_PHONE_STATE | Other platform or app ecosystem |
| RECEIVE_BOOT_COMPLETED | Other platform or app ecosystem |
| RECORD_AUDIO | Other platform or app ecosystem |
| SEND_SMS | Other platform or app ecosystem |
| USE_BIOMETRIC | Other platform or app ecosystem |
| USE_FINGERPRINT | Other platform or app ecosystem |
| USE_FULL_SCREEN_INTENT | Other platform or app ecosystem |
| VIBRATE | Other platform or app ecosystem |
| WAKE_LOCK | Other platform or app ecosystem |
| WRITE_CALENDAR | Other platform or app ecosystem |
| health.READ_ACTIVE_CALORIES_BURNED | Health Connect |
| health.READ_ACTIVITY_INTENSITY | Health Connect |
| health.READ_ALCOHOL_CONSUMPTION | Health Connect |
| health.READ_BASAL_BODY_TEMPERATURE | Health Connect |
| health.READ_BASAL_METABOLIC_RATE | Health Connect |
| health.READ_BLOOD_GLUCOSE | Health Connect |
| health.READ_BLOOD_PRESSURE | Health Connect |
| health.READ_BODY_FAT | Health Connect |
| health.READ_BODY_TEMPERATURE | Health Connect |
| health.READ_BODY_WATER_MASS | Health Connect |
| health.READ_BONE_MASS | Health Connect |
| health.READ_CERVICAL_MUCUS | Health Connect |
| health.READ_DISTANCE | Health Connect |
| health.READ_ELEVATION_GAINED | Health Connect |
| health.READ_EXERCISE | Health Connect |
| health.READ_FLOORS_CLIMBED | Health Connect |
| health.READ_HEALTH_DATA_HISTORY | Health Connect |
| health.READ_HEALTH_DATA_IN_BACKGROUND | Health Connect |
| health.READ_HEART_RATE | Health Connect |
| health.READ_HEART_RATE_VARIABILITY | Health Connect |
| health.READ_HEIGHT | Health Connect |
| health.READ_HYDRATION | Health Connect |
| health.READ_INTERMENSTRUAL_BLEEDING | Health Connect |
| health.READ_LEAN_BODY_MASS | Health Connect |
| health.READ_MENSTRUAL_CYCLE_PHASE | Health Connect |
| health.READ_MENSTRUATION | Health Connect |
| health.READ_MINDFULNESS | Health Connect |
| health.READ_NUTRITION | Health Connect |
| health.READ_OVULATION_TEST | Health Connect |
| health.READ_OXYGEN_SATURATION | Health Connect |
| health.READ_PLANNED_EXERCISE | Health Connect |
| health.READ_POWER | Health Connect |
| health.READ_RESPIRATORY_RATE | Health Connect |
| health.READ_RESTING_HEART_RATE | Health Connect |
| health.READ_SEXUAL_ACTIVITY | Health Connect |
| health.READ_SKIN_TEMPERATURE | Health Connect |
| health.READ_SLEEP | Health Connect |
| health.READ_SPEED | Health Connect |
| health.READ_STEPS | Health Connect |
| health.READ_TOTAL_CALORIES_BURNED | Health Connect |
| health.READ_VO2_MAX | Health Connect |
| health.READ_WEIGHT | Health Connect |
| health.READ_WHEELCHAIR_PUSHES | Health Connect |
| com.android.alarm.permission.SET_ALARM | Other platform or app ecosystem |
| com.android.vending.BILLING | Other platform or app ecosystem |
| com.google.android.c2dm.permission.RECEIVE | Other platform or app ecosystem |
| com.google.android.finsky.permission.BIND_GET_INSTALL_REFERRER_SERVICE | Other platform or app ecosystem |
| gms.AD_ID | Other platform or app ecosystem |
| com.openai.chatgpt.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION | Other platform or app ecosystem |

The November APK requests 85 Android/platform permissions and defines one additional app-specific permission. It includes SEND_SMS and call operations, but does not request permission to read the SMS inbox or call history. The 43 Health Connect entries include two scope-oriented declarations for data history and background access.

## Sensitive method references

HealthConnectManager: aggregate, aggregateGroupByDuration, createMatchmakingIntent, getChangeLogToken, getChangeLogs, isMatchmakingPossible, readRecords

SmsManager: createForSubscriptionId, divideMessage, getSmsManagerForSubscriptionId, sendMultipartTextMessage, sendTextMessage

MediaProjection: <init>, createScreenCaptureIntent, createVirtualDisplay, getMediaProjection, registerCallback, stop, unregisterCallback

TelephonyManager: createForSubscriptionId, getCallState, getDataNetworkType, getNetworkCountryIso, getNetworkOperator, getNetworkOperatorName, getNetworkType, getPhoneType, getSignalStrength, getSimCarrierId, getSimCarrierIdName, getSimCountryIso, getSimOperator, getSimSpecificCarrierId, getSimSpecificCarrierIdName, getSimState, getSubscriptionId, isRttSupported, isSmsCapable, isVoiceCapable, registerTelephonyCallback, unregisterTelephonyCallback

LocationManager: getLastKnownLocation, isLocationEnabled, isProviderEnabled

These are method identifiers in compiled code and libraries. They establish that classes and method signatures occur in the package, not that they were invoked in a user session.

## External entry points: exported components

| Kind | Component | Declared protection |
| --- | --- | --- |
| service | androidx.browser.customtabs.PostMessageService | None in manifest |
| activity | com.openai.chatgpt.MainActivity | None in manifest |
| activity-alias | com.openai.chatgpt.ImageEditActivity | None in manifest |
| activity-alias | com.openai.chatgpt.TextProcessorActivity | None in manifest |
| activity | com.openai.chatgpt.ChatGptDeeplinkActivity | None in manifest |
| activity-alias | com.openai.chatgpt.FilePreviewActivity | None in manifest |
| activity | com.openai.feature.assistant.impl.AssistantProxyActivity | None in manifest |
| service | com.openai.feature.assistant.impl.AssistantVoiceInteractionService | android.permission.BIND_VOICE_INTERACTION |
| service | com.openai.feature.voice.impl.quicktile.QuickTileService | android.permission.BIND_QUICK_SETTINGS_TILE |
| service | androidx.health.platform.client.impl.sdkservice.HealthDataSdkService | None in manifest |
| activity | com.openai.feature.health.impl.HealthConnectRationaleActivity | None in manifest |
| activity-alias | com.openai.feature.health.impl.HealthConnectPermissionUsageActivity | android.permission.START_VIEW_PERMISSION_USAGE |
| provider | com.openai.feature.imagedetail.impl.whatsapp.WhatsAppStickerContentProvider | com.whatsapp.sticker.READ |
| activity | com.openai.feature.onboarding.impl.otp.OtpDeepLinkActivity | None in manifest |
| activity | com.openai.feature.onboarding.impl.next.deeplink.ContinueRegistrationActivity | None in manifest |
| activity | com.openai.feature.auth.impl.web.WebRedirectActivity | None in manifest |
| receiver | com.openai.feature.widget.WidgetReceiver | None in manifest |
| receiver | com.openai.feature.widget.WidgetInstallBroadcastReceiver | None in manifest |
| activity | com.stripe.android.link.LinkRedirectHandlerActivity | None in manifest |
| activity | com.stripe.android.payments.StripeBrowserProxyReturnActivity | None in manifest |
| service | com.stripe.android.googlepaylauncher.callback.StripeGooglePayPaymentDataCallbacksService | com.google.android.gms.permission.BIND_PAYMENTS_CALLBACK_SERVICE |
| activity | com.plaid.internal.redirect.LinkRedirectActivity | None in manifest |
| service | com.google.android.gms.auth.api.signin.RevocationBoundService | com.google.android.gms.auth.api.signin.permission.REVOCATION_NOTIFICATION |
| receiver | com.google.firebase.iid.FirebaseInstanceIdReceiver | com.google.android.c2dm.permission.SEND |
| activity | com.stripe.android.financialconnections.lite.FinancialConnectionsSheetLiteRedirectActivity | None in manifest |
| receiver | androidx.core.telecom.internal.MuteStateReceiver | None in manifest |
| service | androidx.core.telecom.internal.JetpackConnectionService | android.permission.BIND_TELECOM_CONNECTION_SERVICE |
| service | androidx.glance.appwidget.GlanceRemoteViewsService | android.permission.BIND_REMOTEVIEWS |
| service | androidx.work.impl.background.systemjob.SystemJobService | android.permission.BIND_JOB_SERVICE |
| receiver | androidx.work.impl.diagnostics.DiagnosticsReceiver | android.permission.DUMP |
| receiver | androidx.profileinstaller.ProfileInstallReceiver | android.permission.DUMP |

The WhatsApp sticker content provider is exported with a com.whatsapp.sticker.READ read permission. The file-sharing providers for ordinary chat files and Persona documents are not exported. The remaining redirect and assistant entry points are useful cases for checking intent validation, URI grants, and verification of external links.

## Configuration and file-sharing review

The November base network configuration disables cleartext. Its domain-config names Very Good Security and local/emulator addresses without overriding the base cleartext setting. The older target-SDK defaults also normally prohibit cleartext, absent special networking behavior. Actual TLS libraries and remote connections can be tested separately.

The decoded FileProvider XML includes cache paths for files and sessions, an external-media pictures path, and a separate Persona document path. Their scope should be evaluated together with the non-exported provider declarations, runtime URI grants, and cleanup of temporary attachments. No public unauthenticated file read is demonstrated by the XML alone.

Backup was enabled in the first two sampled builds, then disabled by August. That change is worthwhile from a local data exposure perspective but is not an audit of database or keystore encryption. Similarly, exported component counts describe attack-surface breadth but do not prove a vulnerability or security control failure.

## Next steps for researchers

• Test OAuth, wallet and Plaid redirect handling with benign synthetic intents and app-link verification checks.

• Exercise Health Connect consent, permission denial, background-read behaviour and disconnection; use synthetic records.

• Assess notification, assistant and media-projection access only with deliberate user permission and non-personal test content.

• Validate the SMS and telecom flows, including prompts and cancellation behaviour; keep the manifest counts distinct from observations.

• Review log and session-capture redaction for SDKs and file-provider URI life cycles.

### Publication and licensing

Published by Ivy Cyber. Author: Sean O’Brien. Contact: sean@ivycyber.com  |  ivycyber.com

GPG: 2E12848899B2F463409B95A82C83959AD748331E

Original Ivy Cyber reporting and analytical tables: CC0 1.0 Universal. Application binaries, external scanner documents, and third-party policy text remain separately licensed.
