<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Android security surface and validation targets

## ChatGPT November 2026

- `1.2026.314` declares 85 permission requests, 43 relating to Health Connect, 138 component registrations and 31 exported components in the later comprehensive inventory.
- The manifest does **not** request `READ_SMS` or `READ_CALL_LOG`. It does request `SEND_SMS`, `CALL_PHONE` and `MANAGE_OWN_CALLS`. The available code includes SMS-sending method references. Investigators should distinguish permission names, user-granted permissions, and actual operations.
- Health Connect record-reading functions and permission rationale handlers are present. Access must be tested using consenting test data and exact feature choices.
- Exported components include authentication and payment callbacks, assistant services, and a WhatsApp sticker provider. A provider protected by an explicit permission is different from an unprotected exported component.
- The network-security resource sets `cleartextTrafficPermitted="false"` in its base policy and includes `verygoodproxy.com` and emulator/local addresses. These are configuration entries, not established network contacts.
- Android backup is disabled from the August 2025 release onward. The earlier January and February samples enabled it.

## DeepSeek November 2026

- `2.8.0` declares 23 permission requests, 39 component registrations and 10 exported components.
- Earlier and later builds contain first-party and SDK HTTP host literals, including `http://fp-it-tracker.fengkongcloud.com/v3/tracker` and a China Mobile carrier pretoken URL under `http://crbt.i139.cn:8181/`.
- In source builds with the relevant setting, `usesCleartextTraffic="false"` appears in the manifest while the referenced XML `base-config` permits cleartext. The XML is relevant to platform network security decisions, and direct capture should resolve the transport used for each feature.
- Version 2.8.0 includes exported sharing and custom-scheme authentication surfaces. Validate caller inputs, MIME handling, content URI grants, callback state and PKCE handling using owned test data.
- Anti-fraud and carrier SDKs often use native interfaces, and native-code evidence should be considered alongside Java/Kotlin manifests.
- Backup was enabled in 1.0.7 and disabled in subsequent examined releases.

## Test suggestions

1. Record application and split-APK checksums for the exact installation under test.
2. Isolate a fresh Android profile; record OS build, permission grants and network configuration.
3. Test exported intents and callback flows with clearly authorized, nonpersonal test inputs.
4. Inspect the treatment of logs, prompt fragments, audio, health entries and payment tokens on a synthetic account, including deletion/opt-out flows.
5. Compare connection and DNS logs against the [static host inventories](../../data/) without assuming every embedded address is contacted.

No exploit should be alleged solely because a component is exported or a cleartext option exists. These findings define testable boundaries.
