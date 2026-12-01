<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Protocol for an instrumented Android network comparison

This is a repeatable plan for future authorized test sessions, not a claim that this repository contains new traffic captures.

## Setup

- Use a fresh nonpersonal Android profile and dedicated test account where required. Avoid private chats or health records.
- Record API level, operating system and emulator/device identity. If versions cannot run on the same OS, document that difference rather than silently treating the sessions as identical.
- Preserve the exact base and split APK hashes, permissions granted and test-time clock. Disable background synchronization from unrelated apps when feasible.
- Capture full-device packets using `tcpdump`, VPN-based capture, or another well-identified packet capture method; preserve raw PCAP/PCAPNG only in a protected location.

## Session schedule

1. Fresh install and start without signing in, record initial connections.
2. Complete sign-in only if necessary for functionality; record the authentication stage separately.
3. Send one innocuous fixed prompt in both apps and record the response.
4. Test audio, file/attachment, and other specialized functions only with synthetic content and consent.
5. Close the app; observe background traffic for a fixed period.
6. Repeat sessions with the same controls and with permissions denied, where supported.

## Data columns

`session_id`, `source_build`, `device_ip`, `timestamp_utc`, `direction`, `transport`, `ip_src`, `ip_dst`, `bytes_frame`, `dst_port`, `tls_sni`, `http_host`, `dns_name`, `operator`, `operator_country`, `server_country`, `attribution_method`, `notes`.

## Reporting

Produce separate denominators for: per-IP contact counts; TCP/UDP connection counts; HTTP requests; TLS and QUIC sessions; total inbound bytes; total outbound bytes; and bytes by destination and country where attribution is supported. Clearly distinguish DNS-only or SNI-only host evidence from contacted sockets. Consider NAT, CDN hosting, certificate pinning, protocol upgrades and multi-tenancy before making geographical assertions.

Never calculate network-byte shares from DEX string occurrences. Do not upload raw captures containing credentials, health data or prompts to the public repository. A reproducible anonymized summary can accompany a private PCAP retained by the investigator.

A small offline summarization script and `tshark` export example appear under [tools](../tools/).
