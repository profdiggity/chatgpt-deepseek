<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

<!-- Derived from the Ivy Cyber DOCX report, 21 November 2026. Original editable DOCX retained in source archives; this repository has Markdown and formatted PDF. -->

# DeepSeek: SDK, Native Library and Network Endpoint Audit

Source-traceable five-build comparison  |  21 November 2026  |  Ivy Cyber  |  Sean O’Brien

## Approach

All six supplied installer packages, representing five releases and an additional 1.4.1 sub-build, were unpacked without executing Android code. The offline scanner enumerated DEX class definitions, method references, resource XML, native libraries and literal URLs. It retains a raw list and a separate curated service-host table for each version. Every curated hostname has a source path and inferred service role, and ambiguous strings remain in the rejected/unclassified table for independent review.

## SDK-family class counts

| SDK family | 1.0.7 | 1.4.1 | 1.7.5 | 2.0.1 | 2.8.0 |
| --- | --- | --- | --- | --- | --- |
| ByteDance AppLog | 15 | 15 | 21 | 21 | 21 |
| ByteDance APM | 30 | 30 | 30 | 30 | 30 |
| MobTech / FlyVerify | 0 | 506 | 505 | 505 | 505 |
| Tencent SDK | 292 | 292 | 292 | 292 | 997 |
| Tencent LiteAV/TRTC | 0 | 0 | 0 | 0 | 652 |
| WeChat OpenSDK | 217 | 217 | 217 | 217 | 217 |
| Google Firebase | 0 | 0 | 4 | 4 | 4 |
| Google billing | 0 | 0 | 3 | 3 | 3 |
| Shumei anti-fraud | 188 | 188 | 197 | 198 | 193 |
| hCaptcha | 0 | 4 | 5 | 5 | 5 |

Exodus identifies Pangle in the four scanned XAPK versions. Straightforward com/bytedance/sdk/openadsdk namespace matching does not account for every Exodus signature; the original scanner PDFs and our namespace inventories are therefore both retained. An exact tracker rule match is not equivalent to active advertising traffic.

## Native components and functional categories

1.0.7 (Jan 2025): libEncryptorP.so, libWCDB.so, libandroidx.graphics.path.so, libapminsighta.so, libapminsightb.so, libc++_shared.so, libmmkv.so, librscrypto.so, libsmsdk.so, libvolc_log.so

1.4.1 (Sep 2025): libEncryptorP.so, libWCDB.so, libandroidx.graphics.path.so, libapminsighta.so, libapminsightb.so, libc++_shared.so, libmmkv.so, librscrypto.so, libsmsdk.so, libvolc_log.so

1.7.5 (Feb 2026): libEncryptorP.so, libWCDB.so, libandroidx.graphics.path.so, libapminsighta.so, libapminsightb.so, libc++_shared.so, libflipped.so, libft_native_dump_mgr.so, libft_native_exp_lib.so, libmmkv.so, librscrypto.so, libsmsdk.so, libvolc_log.so

2.0.1 (Apr 2026): libEncryptorP.so, libWCDB.so, libandroidx.graphics.path.so, libapminsighta.so, libapminsightb.so, libc++_shared.so, libflipped.so, libmmkv.so, librscrypto.so, libsmsdk.so, libvolc_log.so

2.8.0 (Nov 2026): libEncryptorP.so, libWCDB.so, libandroidx.graphics.path.so, libapminsighta.so, libapminsightb.so, libc++_shared.so, libflipped.so, libimage_processing_util_jni.so, libliteavsdk.so, libmmkv.so, librscrypto.so, libsmsdk.so, libsurface_util_jni.so, libtxffmpeg.so, libtxsoundtouch.so, libvolc_log.so

The native library archives contain ELF binaries; their hashes and paths are preserved. Some libraries are general utilities (for example WCDB and MMKV), while others support analytics, anti-fraud and media. A library’s inclusion does not establish how it was configured in a given session.

## Network endpoints by organization

### China Mobile

| Embedded host | Versions containing reference |
| --- | --- |
| config2.cmpassport.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| crbt.i139.cn | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| crbt.i139.cn:8181 | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| log2.cmpassport.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| log2.cmpassport.com:9443 | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| rcs.cmpassport.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| wap.cmpassport.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |

### China Telecom

| Embedded host | Versions containing reference |
| --- | --- |
| e.189.cn | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |

### China Unicom

| Embedded host | Versions containing reference |
| --- | --- |
| auth.wosms.cn | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| msv6.wosms.cn | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |

### DeepSeek

| Embedded host | Versions containing reference |
| --- | --- |
| cdn.deepseek.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| chat.deepseek.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| deepseeksvc.com | 2.0.1 |
| download.deepseek.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| files.deepseeksvc.com | 2.8.0 |
| hif-dliq.deepseek.com | 1.7.5, 2.0.1, 2.8.0 |
| hif-leim.deepseek.com | 1.7.5, 2.0.1, 2.8.0 |
| openway.deepseeksvc.com | 1.7.5 |
| platform.deepseek.com | 1.0.7 |
| static.deepseek.com | 1.7.5, 2.0.1, 2.8.0 |

### Google

| Embedded host | Versions containing reference |
| --- | --- |
| 205977709770-d5tq15okhed1frem9bm162csm4ro5rl8.apps.googleusercontent.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| accounts.google.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| issuetracker.google.com | 1.0.7, 2.8.0 |
| www.googleapis.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |

### MobTech / FlyVerify

| Embedded host | Versions containing reference |
| --- | --- |
| api-auth.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| cdn-api-auth.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| cfgc.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| conf-auth.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| devc.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| errc.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| fdl.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| gd.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| log-auth.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| tgc.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| upc.zztfly.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |

### Shumei anti-fraud

| Embedded host | Versions containing reference |
| --- | --- |
| api-device-eur.fengkongcloud.com | 2.8.0 |
| api-fp-retry-bj.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| api-fp-retry-na.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| api-fp-retry-sa.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| captcha-xjp.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| captcha.fengkongcloud.cn | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| captcha.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| castatic-xjp.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| castatic.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| fp-it-tracker.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| fp-it.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| fp-na-it-acc.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| fp-sa-it-acc.fengkongcloud.com | 2.8.0 |
| fp-sa-it.fengkongcloud.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |

### Tencent

| Embedded host | Versions containing reference |
| --- | --- |
| gbn.tim.qq.com | 2.8.0 |
| long.open.weixin.qq.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| mp.weixin.qq.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| open.weixin.qq.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |

### Volcengine / ByteDance

| Embedded host | Versions containing reference |
| --- | --- |
| abtest.volceapplog.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| apm.volccdn.com | 1.7.5, 2.0.1, 2.8.0 |
| apmplus.volces.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| databyterangers.com.cn | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| gator.volces.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| klink.volceapplog.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| mon.snssdk.com | 1.0.7, 1.4.1 |
| tab.volces.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| tobapplog.volceapplog.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |
| toblog.volceapplog.com | 1.0.7, 1.4.1, 1.7.5, 2.0.1, 2.8.0 |

### hCaptcha

| Embedded host | Versions containing reference |
| --- | --- |
| js.hcaptcha.com | 1.4.1, 1.7.5, 2.0.1, 2.8.0 |

## Method-reference indicators

| Build | Telephony/ID | Apps/processes | Location/WiFi | Audio/screen | TLS/WebView |
| --- | --- | --- | --- | --- | --- |
| 1.0.7_APK | 13 | 2 | 6 | 0 | 5 |
| 1.4.1_XAPK | 17 | 2 | 9 | 0 | 6 |
| 1.7.5 | 16 | 2 | 9 | 1 | 8 |
| 2.0.1 | 15 | 2 | 9 | 1 | 8 |
| 2.8.0 | 16 | 4 | 9 | 22 | 6 |

These rows count references in DEX method identifier tables, not observed method executions. Source-level code review and dynamic instrumentation can determine which branches run. For example, an Android class referencing installed-app APIs can be bundled in a third-party library without being called during a user session.

## Transport and the next capture

All versions retain the explicit Shumei HTTP tracker literal. The post-January packages also contain an HTTP pretoken route for carrier authentication. The XML base configuration permits cleartext traffic, so these URLs should be among the first tested during the network phase. Retain DNS/SNI, certificate metadata, IP/ASN and byte counts, then map each contact to a developer, SDK or infrastructure operator.

## Publisher and licensing

Ivy Cyber  |  Sean O’Brien  |  ivycyber.com  |  sean@ivycyber.com

GPG: 2E12848899B2F463409B95A82C83959AD748331E

Original Ivy Cyber reporting and analytical compilation: CC0 1.0 Universal. Source applications, third-party scanner reports, and referenced publications retain their respective rights.
