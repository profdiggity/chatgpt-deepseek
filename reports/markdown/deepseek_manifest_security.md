<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# DeepSeek: Android Manifest and Security Surface Review

Permissions, exported components and transport configuration  |  21 November 2026  |  Ivy Cyber  |  Sean O’Brien

## Five-build manifest inventory

| Build | Min | Target | Perm. | Comp. | Export | No gate | Backup |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.0.7 (Jan 2025) | 21 | 35 | 7 | 17 | 4 | 2 | true |
| 1.4.1 (Sep 2025) | 21 | 36 | 10 | 22 | 5 | 3 | false |
| 1.7.5 (Feb 2026) | 23 | 36 | 11 | 27 | 5 | 3 | false |
| 2.0.1 (Apr 2026) | 23 | 36 | 12 | 27 | 5 | 3 | false |
| 2.8.0 (Nov 2026) | 32 | 36 | 23 | 39 | 10 | 4 | false |

## Permissions across releases

### 1.0.7 (Jan 2025)

INTERNET; ACCESS_NETWORK_STATE; CAMERA; FOREGROUND_SERVICE; com.deepseek.chat.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION; ACCESS_WIFI_STATE; com.asus.msa.SupplementaryDID.ACCESS

### 1.4.1 (Sep 2025)

INTERNET; ACCESS_NETWORK_STATE; ACCESS_WIFI_STATE; CHANGE_NETWORK_STATE; CHANGE_WIFI_STATE; CAMERA; WRITE_EXTERNAL_STORAGE; com.deepseek.chat.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION; com.asus.msa.SupplementaryDID.ACCESS; com.android.vending.CHECK_LICENSE

### 1.7.5 (Feb 2026)

INTERNET; ACCESS_NETWORK_STATE; ACCESS_WIFI_STATE; CHANGE_NETWORK_STATE; CHANGE_WIFI_STATE; CAMERA; WRITE_EXTERNAL_STORAGE; RECORD_AUDIO; com.deepseek.chat.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION; com.asus.msa.SupplementaryDID.ACCESS; com.android.vending.CHECK_LICENSE

### 2.0.1 (Apr 2026)

INTERNET; ACCESS_NETWORK_STATE; ACCESS_WIFI_STATE; CHANGE_NETWORK_STATE; CHANGE_WIFI_STATE; CAMERA; READ_EXTERNAL_STORAGE; WRITE_EXTERNAL_STORAGE; RECORD_AUDIO; com.deepseek.chat.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION; com.asus.msa.SupplementaryDID.ACCESS; com.android.vending.CHECK_LICENSE

### 2.8.0 (Nov 2026)

INTERNET; FOREGROUND_SERVICE_MEDIA_PLAYBACK; POST_NOTIFICATIONS; ACCESS_NETWORK_STATE; ACCESS_WIFI_STATE; CHANGE_NETWORK_STATE; CHANGE_WIFI_STATE; CAMERA; READ_MEDIA_IMAGES; READ_MEDIA_VISUAL_USER_SELECTED; READ_EXTERNAL_STORAGE; WRITE_EXTERNAL_STORAGE; RECORD_AUDIO; MODIFY_AUDIO_SETTINGS; BLUETOOTH; BLUETOOTH_CONNECT; FOREGROUND_SERVICE_MICROPHONE; POST_PROMOTED_NOTIFICATIONS; FOREGROUND_SERVICE; com.deepseek.chat.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION; com.oplus.ocs.permission.third; com.asus.msa.SupplementaryDID.ACCESS; com.android.vending.CHECK_LICENSE

The baseline is not simply a count of sensitive permissions. DeepSeek 1.0.7 has fewer runtime permissions but includes device fingerprinting and telemetry SDKs. Version 1.7.5 adds microphone recording; 2.0.1 also requests reading legacy external storage; 2.8.0 adds Bluetooth, foreground microphone and media access, supporting new voice features.

## Explicitly exported components

### 1.0.7 (Jan 2025)

| Type | Component | Required permission | Intent-filter excerpt |
| --- | --- | --- | --- |
| activity | MainActivity | (none) | actions=android.intent.action.MAIN;data= |
| activity | WXEntryActivity | (none) |  |
| service | RevocationBoundService | com.google.android.gms.auth.api.signin.permission.REVOCATION_NOTIFICATION |  |
| receiver | ProfileInstallReceiver | android.permission.DUMP | actions=androidx.profileinstaller.action.INSTALL_PROFILE;data= \| actions=androidx.profileinstaller.action.SKIP_FILE;data= \| action |

### 1.4.1 (Sep 2025)

| Type | Component | Required permission | Intent-filter excerpt |
| --- | --- | --- | --- |
| receiver | ShareResultReceiver | (none) |  |
| activity | MainActivity | (none) | actions=android.intent.action.MAIN;data= \| actions=android.intent.action.VIEW;data=scheme=com.deepseek.chat;host=authorized_androi |
| activity | WXEntryActivity | (none) |  |
| service | RevocationBoundService | com.google.android.gms.auth.api.signin.permission.REVOCATION_NOTIFICATION |  |
| receiver | ProfileInstallReceiver | android.permission.DUMP | actions=androidx.profileinstaller.action.INSTALL_PROFILE;data= \| actions=androidx.profileinstaller.action.SKIP_FILE;data= \| action |

### 1.7.5 (Feb 2026)

| Type | Component | Required permission | Intent-filter excerpt |
| --- | --- | --- | --- |
| activity | WXEntryActivity | (none) |  |
| receiver | ShareResultReceiver | (none) |  |
| activity | MainActivity | (none) | actions=android.intent.action.MAIN;data= \| actions=android.intent.action.VIEW;data=scheme=com.deepseek.chat;host=authorized_androi |
| service | RevocationBoundService | com.google.android.gms.auth.api.signin.permission.REVOCATION_NOTIFICATION |  |
| receiver | ProfileInstallReceiver | android.permission.DUMP | actions=androidx.profileinstaller.action.INSTALL_PROFILE;data= \| actions=androidx.profileinstaller.action.SKIP_FILE;data= \| action |

### 2.0.1 (Apr 2026)

| Type | Component | Required permission | Intent-filter excerpt |
| --- | --- | --- | --- |
| activity | WXEntryActivity | (none) |  |
| receiver | ShareResultReceiver | (none) |  |
| activity | MainActivity | (none) | actions=android.intent.action.MAIN;data= \| actions=android.intent.action.VIEW;data=scheme=com.deepseek.chat;host=authorized_androi |
| service | RevocationBoundService | com.google.android.gms.auth.api.signin.permission.REVOCATION_NOTIFICATION |  |
| receiver | ProfileInstallReceiver | android.permission.DUMP | actions=androidx.profileinstaller.action.INSTALL_PROFILE;data= \| actions=androidx.profileinstaller.action.SKIP_FILE;data= \| action |

### 2.8.0 (Nov 2026)

| Type | Component | Required permission | Intent-filter excerpt |
| --- | --- | --- | --- |
| activity | WXEntryActivity | (none) |  |
| receiver | ShareResultReceiver | (none) |  |
| activity | MainActivity | (none) | actions=android.intent.action.MAIN;data= \| actions=android.intent.action.VIEW;data=scheme=com.deepseek.chat;host=authorized_androi |
| activity | ShareProxyActivity | (none) | actions=android.intent.action.SEND,android.intent.action.SEND_MULTIPLE;data=mimeType=image/*,mimeType=text/*,mimeType=application/ |
| service | OpenChatTileService | android.permission.BIND_QUICK_SETTINGS_TILE | actions=android.service.quicksettings.action.QS_TILE;data= |
| service | CameraAskTileService | android.permission.BIND_QUICK_SETTINGS_TILE | actions=android.service.quicksettings.action.QS_TILE;data= |
| service | PictureAskTileService | android.permission.BIND_QUICK_SETTINGS_TILE | actions=android.service.quicksettings.action.QS_TILE;data= |
| service | RevocationBoundService | com.google.android.gms.auth.api.signin.permission.REVOCATION_NOTIFICATION |  |
| receiver | TracingReceiver | android.permission.DUMP | actions=androidx.tracing.perfetto.action.ENABLE_TRACING,androidx.tracing.perfetto.action.ENABLE_TRACING_COLD_START,androidx.tracin |
| receiver | ProfileInstallReceiver | android.permission.DUMP | actions=androidx.profileinstaller.action.INSTALL_PROFILE;data= \| actions=androidx.profileinstaller.action.SKIP_FILE;data= \| action |

## Security findings and implications

### DS-02  HTTP tracking route embedded from first APK

http://fp-it-tracker.fengkongcloud.com/v3/tracker appears in APK strings. Evidence: 1.0.7_APK/03_endpoints/http_urls.csv. Research test: Capture whether any plaintext request is made and body fields

### DS-03  Manifest and network-security policy discrepancy

Recent manifests state cleartext false; XML base-config sets true. Evidence: 1.4.1_XAPK to 2.8.0/01_manifest/*network_security_config.xml. Research test: Run Android TLS/HTTP tests with service-specific logging

### DS-09  Early Android backup enabled

1.0.7 application allowBackup=true; later builds false. Evidence: 1.0.7_APK/01_manifest/AndroidManifest.xml. Research test: Test whether sensitive app data are included under platform backup rules

### DS-10  Exported callback activity and share receiver

WXEntryActivity and ShareResultReceiver exported in later builds. Evidence: 01_manifest/exported_components.csv. Research test: Verify caller validation, imported intents and state tokens

### DS-11  Newer exported sharing surface

2.8.0 ShareProxyActivity accepts many MIME types; third-party app shares. Evidence: 2.8.0/01_manifest/AndroidManifest.xml. Research test: Test URI grants, MIME validation and oversized input handling

### DS-12  Custom-scheme authentication link

2.8.0 contains com.deepseek.chat://authorized_android and dpsk://chat routes. Evidence: 2.8.0/01_manifest/AndroidManifest.xml. Research test: Test custom URI interception and CSRF/state binding

### DS-13  SDK client keys in manifest

2.8.0 declares custom-AppKey and custom-AppSecret metadata. Evidence: 2.8.0/01_manifest/metadata_redacted.csv. Research test: Establish intended key type, backend restrictions and rotation policy

### DS-14  User certificates appear only in debug overrides

1.7.5 to 2.8.0 network config has debug-overrides trusting user certificates. Evidence: 01_manifest/xml. Research test: Confirm debuggable=false for production builds

### DS-21  Transport metadata in static endpoints

http://crbt.i139.cn:8181/may/pretoken/V2 present from 1.4.1. Evidence: 1.4.1_XAPK onward URL literal records. Research test: Test HTTP on carrier-auth code path and whether credentials travel

### DS-25  Data collection in native code not reflected in permissions

Shumei, Volcengine and network native libraries appear across builds. Evidence: 02_code/native_libraries.csv. Research test: Inspect JNI entry points and test actual payloads

## File sharing, trust anchors and backup

The older standalone application permits backup in its manifest. In later versions Android backup is disabled. The later FileProvider path configuration limits exported file references to app cache directories, and the provider itself is not exported. The 2.8.0 version adds captured-images, CSV and log-cache paths in its resource configuration; export behavior still depends on URI grants and the calling code.

The debug-overrides trust anchors in later builds mention user-installed certificate authorities, but Android applies that section only when an app is debuggable. The production manifests do not declare debug mode. This is different from an unconditional trust-all TLS configuration.

## Validation sequence

- Confirm manifest-derived exported status with PackageManager on an isolated Android test device.
- Test the broad sharing activity with malformed MIME types, oversized input, content:// URIs and cross-app intent data, using only owned test data.
- Test the custom-scheme authentication callback with matching/nonmatching state and PKCE validation.
- Check device backup behavior by Android API version without assuming source files contain authentication tokens.
- Match plaintext tracker and carrier-auth endpoints to actual socket connections, with protocol-level evidence.
## Publisher and licensing

Ivy Cyber  |  Sean O’Brien  |  ivycyber.com  |  sean@ivycyber.com

GPG: 2E12848899B2F463409B95A82C83959AD748331E

Original Ivy Cyber reporting and analytical compilation: CC0 1.0 Universal. Source applications, third-party scanner reports, and referenced publications retain their respective rights.
