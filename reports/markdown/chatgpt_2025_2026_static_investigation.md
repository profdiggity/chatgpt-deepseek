<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

## ChatGPT Android App Privacy Investigation

Ivy Cyber | Sean O'Brien | 21 November 2026

### Executive summary

ChatGPT runs through a centralized “cloud” model, but the Android app is more than a chat interface. Our inspection of the August 2025 and November 2026 releases found analytics, crash reporting, payment integrations, identity-verification software and real-time media components. The November build adds substantial financial-connection and device-telemetry code, alongside a broad Health Connect permission set.

The two builds request 31 and 85 Android permissions, respectively. The later version contains 43 Health Connect read-related permissions, as well as advertising-ID, microphone, camera, location, phone and calendar capabilities. The presence of those permissions documents the application's reach; individual access depends on Android permission controls and particular features. OpenAI's own Health instructions describe authorization and user selection of information to share.

Exodus Privacy independently found two tracker signatures, Segment and Sentry, in each primary version. The APKs contain additional SDKs that the scanner does not classify as trackers. The research examines these components on the same terms as analogous infrastructure in DeepSeek's Android app, without treating a clean Big Tech app-store listing or antivirus scan as a privacy endorsement.

The November application includes Bitdrift's native libcapture.so logging subsystem, financial integrations associated with Stripe and Plaid, and a network-security configuration listing verygoodproxy.com. The file explicitly disables cleartext traffic in its base configuration. These are substantive technical details for evaluating data flows and service-provider disclosures in the next phase of the investigation.

### The two primary releases

| Measure | 31 Aug 2025 | Nov 2026 |
| --- | --- | --- |
| App version | 1.2025.238 | 1.2026.314 |
| Android version code | 2523809 | 2631431 |
| Minimum Android API | 23 (Android 6) | 32 (Android 12L) |
| Target API | 36 | 37 |
| Permission declarations | 31 | 85 |
| Health Connect declarations | 0 | 43 |
| Manifest components | 102 | 135 |
| Explicitly exported components | 19 | 31 |
| Unique DEX classes | 41,833 | 94,723 |
| Native libraries in installable APKs | 10 | 12 |
| Examined service-address candidates | 28 | 42 |
| Exodus tracker signatures | 2: Segment, Sentry | 2: Segment, Sentry |

All counts above are independently reproducible from the supplied base APKs and split archives. The Exodus reports correspond to the exact base APK fingerprints, not merely the same version label. The full class inventory, DEX string indexes and raw endpoint records are included in the archive.

### What changed in the Android package

| SDK family | Aug 2025 classes | Nov 2026 classes | Primary role |
| --- | --- | --- | --- |
| Segment Analytics | 32 | 63 | analytics/profiling |
| Sentry | 559 | 815 | crash/error reporting |
| RevenueCat | 1720 | 11 | subscriptions and purchase analytics |
| Statsig | 284 | 3 | experiment and configuration |
| Datadog | 51 | 46 | application observability |
| Bitdrift | 0 | 53 | telemetry and device logging |
| Persona identity verification | 1647 | 1496 | identity document and biometric workflows |
| Stripe | 650 | 165 | payment processing |
| Plaid | 0 | 1087 | financial connections |
| LiveKit | 28 | 0 | real-time audio/video infrastructure |
| LiveKit WebRTC | 448 | 176 | real-time media and connection stack |
| Google Firebase | 18 | 25 | Google mobile SDK infrastructure |
| Google Play Services | 185 | 91 | Google services and identity |
| Auth0 | 25 | 0 | identity and OAuth |
| Snap Valdi | 0 | 180 | native rendering UI framework |
| Snapchat modules | 0 | 61 | UI and runtime support libraries |
| Health Connect | 0 | 54 | health-data Android integration |
| Chromium WebView | 54 | 223 | web browser and WebView layer |
| Android CameraX | 86 | 118 | camera capture APIs |
| Ktor | 83 | 37 | network transport |
| OkHttp | 1 | 4 | HTTP stack |
| Retrofit | 0 | 1 | HTTP API client |
| AndroidX Media3 | 6 | 57 | media playback and recording |
| Netty | 0 | 30 | network runtime |

Class-identifier counts reflect code present in the package, not a measure of user records, active transmissions or relative SDK data collection. Build-system and obfuscation changes can shift these numbers substantially. The SDK family register in the evidence folder also identifies first-party OpenAI classes, Google components, network frameworks, media systems and UI libraries.

#### Analytics, diagnostics and session capture

Segment appears in the examined DEX namespaces in both versions, as does Sentry. Statsig and Datadog illustrate the broader analytics and instrumentation environment. The November binary includes 53 Bitdrift class identifiers and the native libcapture.so, whose strings refer to session management, buffers, crash reporting, file handling and upload routines. These native artifacts support identifying a full logging/telemetry library, beyond a superficial class-name hit. The evidence table supplies source-file names and native byte offsets.

#### Payment, financial and identity flows

The August build contains RevenueCat, Stripe and Persona identity-verification components. The November build contains compiled Stripe, Persona and Plaid code, and an Android network-security configuration that names verygoodproxy.com with subdomains. Very Good Security describes its service as a tokenization/proxy platform. The domain entry does not by itself identify which app feature would use that infrastructure, but it belongs in the mapped payment and personal-information protection surface. Persona's possible document and camera paths should also be assessed alongside the broad corporate privacy-policy recipient categories.

#### Voice, WebRTC and native media

The August ARM64 split includes Krisp noise-reduction libraries and a LiveKit peer-connection library. The November split contains a different real-time-media library and additional native exports. Both builds support audio/voice features, and the manifest declares RECORD_AUDIO. The full library filenames, sizes and hashes are included; reporting a microphone capability does not require extrapolating an unrecorded conversation.

#### Health and additional device capabilities

The November package declares 43 Health Connect permissions spanning common wellness metrics and sensitive categories, plus history/background read capabilities. It also declares location, advertising ID, contacts, calendar, phone state, SMS sending and call initiation. It does not declare READ_SMS or READ_CALL_LOG. The report places these capabilities alongside OpenAI's optional Health Connect documentation and preserves the entire permission matrix for both releases.

#### Local attack surfaces and Android component exposure

We counted 19 explicitly exported activities/services/receivers in August and 31 in November. These include deep links and authentication redirects, voice-interaction services, quick-setting and widget entry points, and payment redirects. November also exposes a health permission rationale activity, an image/sticker provider, OTP-related onboarding entry points and a Plaid redirect. Several exported services carry Android binder permissions; other externally accessible components must implement their own validation. The detailed component CSV records the exact class names, exported flags, intent-filter counts and declared protective permissions.

#### Network transport configuration

August does not reference a custom networkSecurityConfig in its base manifest. November defines cleartextTrafficPermitted="false" and names verygoodproxy.com, 10.0.2.2, 10.0.1.1 and localhost inside a domain configuration. The local addresses are appropriate to treat as emulator/development references. The exact decoded XML file accompanies the November evidence, alongside a hostname/URL inventory with source offsets.

### Reviewed static network-service inventory

The reviewed inventory concentrates on plausible APIs and integrated SDK endpoints rather than every literal URL in the compiled code. This is a map of candidate destinations for subsequent traffic measurement, not a statement that every domain was contacted.

#### August 2025: selected hosts

| Host | Operator | Potential role |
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

#### November 2026: selected hosts

| Host | Operator | Potential role |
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

Each corresponding reviewed_service_endpoints.csv file provides one source-anchored record per selected hostname. All URL literals and hostname regex candidates, including SDK documentation and staging values, remain available separately. The dated Google Play Data safety information and OpenAI's policy language are compared in the companion policy report.

### Independent scans and provenance

| Evidence | August 2025 | November 2026 |
| --- | --- | --- |
| Base APK SHA-256 | ac93cb172e38ee2bf796aef8a606506d8ac76c38792ea54f7ff0d5aaef616624 | 42291c2010897f940e1691f357bfffcb8d35ba7c329104240d4b26412d3eae15 |
| XAPK SHA-256 | a349f64bd1464d11810b2591678c139b886e532a361398c0cf3e52861a5281a9 | 89d140db66fe99235f28fd09388f90ac4732b81de9d9a2193d141c0df7ce1eba |
| Exodus report | [EX25] 2 signatures; 31 permissions | [EX26] 2 signatures; 85 permissions |
| VirusTotal | No vendors flagged the supplied XAPK | No vendors flagged the supplied XAPK |

The VirusTotal results are malware-detection reports, not certifications of privacy. Scanner PDFs and the original packages are retained as supplied. The original XLS/CSV and JSON evidence has not been truncated to produce a headline number.

### Historical privacy policy and terms

The company documents closest to the August release are the privacy policy updated 27 June 2025 and the consumer Terms of Use effective 11 December 2024. For the November release, the US privacy policy was updated 10 September 2026 and the consumer Terms effective 1 January 2026. A separate Europe privacy policy applies to relevant regional users. These dated documents discuss what OpenAI says it collects, the outside providers it may involve, and user controls. The companion policy report cross-references these statements against the compiled SDKs. [P25, T25, P26, T26]

### How to read the evidence

The detailed methods are supplied with the evidence archive. APK manifests and DEX/network literals establish declared capabilities and potential communication destinations. Historical observations from the broader DeepSeek research, including the investigator's January 2025 captures and independently reported findings, are recognized as historical evidence even where original packet files are not in this particular archive. The ChatGPT static results here provide the software inventory needed to design the matched runtime investigation.

### References

| ID | Original source | URL |
| --- | --- | --- |
| P25 | OpenAI consumer privacy policy, updated 27 June 2025 | https://openai.com/policies/row-privacy-policy/revisions/2025-06-27/ |
| T25 | OpenAI Terms of Use, effective 11 December 2024 | https://openai.com/policies/row-terms-of-use/revisions/2024-12-11/ |
| P26 | OpenAI US privacy policy, updated 10 September 2026 | https://openai.com/policies/us-privacy-policy/ |
| E26 | OpenAI Europe privacy policy, updated 24 August 2026 | https://openai.com/policies/eu-privacy-policy/ |
| T26 | OpenAI Terms of Use, effective 1 January 2026 | https://openai.com/policies/terms-of-use/ |
| H26 | OpenAI Health in ChatGPT help documentation | https://help.openai.com/en/articles/20001036-health-in-chatgpt |
| SUB | OpenAI named subprocessor register | https://platform.openai.com/subprocessors/ |
| GP | Google Play ChatGPT Data safety | https://play.google.com/store/apps/details?id=com.openai.chatgpt |
| EX25 | Exodus 1.2025.238 independent scanner report | https://reports.exodus-privacy.eu.org/en/reports/645226/ |
| EX26 | Exodus 1.2026.314 independent scanner report | https://reports.exodus-privacy.eu.org/en/reports/799926/ |
| VGS | Very Good Security proxy documentation | https://docs.verygoodsecurity.com/vault/faq |

### Publisher and licensing

Ivy Cyber | https://ivycyber.com | Sean O'Brien, sean@ivycyber.com | GPG: 2E12848899B2F463409B95A82C83959AD748331E. Original reporting and compilations are released under CC0 1.0 Universal. Third-party source packages and scanner materials retain their respective copyrights and licenses.
