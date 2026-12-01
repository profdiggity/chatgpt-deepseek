<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Network endpoint inventory

The endpoint tables represent hosts recovered from DEX strings, resources and native-library indicators. They are evidence of **embedded references**, not an observed session. The source reports distinguish production candidates, development/test URLs, policy pages and vendor documentation.

## Inventory paths

- [ChatGPT August endpoints](../../data/secondary_inventories/2026-11-30/chatgpt/1_2025_238/endpoints_with_provenance.csv)
- [ChatGPT November endpoints](../../data/secondary_inventories/2026-11-30/chatgpt/1_2026_314/endpoints_with_provenance.csv)
- [DeepSeek embedded hosts by version](../../data/secondary_inventories/2026-11-30/deepseek/embedded_host_versions.csv)

ChatGPT service families include first-party login/chat/realtime endpoints and vendor services associated with Segment, Sentry, RevenueCat, Stripe, Plaid, Datadog, Mapbox and other supporting integrations. A domain such as `docs.stripe.com` is documentation and should not be counted as a runtime vendor contact.

DeepSeek service families include first-party DeepSeek addresses, Shumei risk-control infrastructure, Volcengine analytics/performance endpoints, Tencent, MobTech/FlyVerify and carrier authentication services. Literal HTTP references include Shumei tracking and China Mobile verification routes. Presence of a URL does not by itself identify whether the SDK transmits device identifiers or prompts on that route.

## Do not convert static counts into traffic percentages

Percentage by count of *curated embedded hostnames*, percentage by count of *contacted IPs*, percentage by *connection events*, percentage by *transferred bytes*, and percentage by *requests* answer different questions. Corporate operator location differs from the location of hosting infrastructure. For the planned capture, report these denominators separately and retain individual IP and hostname evidence for each result.

The author's January 27, 2025 DeepSeek network report remains a historical observation; it is discussed with its period and method in [Historical network research](../historical-network-research.md). Independent 2025 South Korean regulator findings address other specified transfers.
