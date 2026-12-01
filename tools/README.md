<!-- SPDX-FileCopyrightText: 2026 Ivy Cyber LLC -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# Offline research tools

The verification and lightweight extraction tools use the Python standard library and local input only. The optional report-generation scripts use already-installed local rendering dependencies. No script requires connection to external vendors, DNS resolution or remote sample submission.

- `python3 tools/verify_repo.py` checks included file checksums and excludes unsafe binary extensions from the public tree.
- `python3 tools/compare_versions.py` prints the build chronology from `data/builds.csv`.
- `python3 tools/read_apk.py /path/to/installer.apk` reports package file members, DEX/native-library counts and candidate embedded URL strings. For XAPK, it inspects each internal APK. This is a lightweight offline survey, **not** a full APKlab/jadx manifest or method analysis.
- `tshark -r capture.pcapng -T fields -E header=y -E separator=/t -e frame.time_epoch -e ip.src -e ip.dst -e frame.len -e tcp.dstport -e udp.dstport -e tls.handshake.extensions_server_name -e http.host -e dns.qry.name > packets.tsv` creates a future-capture frame export on an authorized device.
- `python3 tools/summarize_packets.py packets.tsv --device-ip 10.0.2.15` aggregates outbound bytes by transport and destination IP for the specified device. Use the actual IP and document any NAT or VPN tunnel in the research method.

The separate [capture protocol](../methodology/NETWORK_CAPTURE_PROTOCOL.md) explains how to handle retransmissions, TLS, QUIC, DNS, country attribution, and sensitive payloads. Verify all derived output against the actual capture files before publication.

## Offline report rendering

The repository contains already-rendered PDF/HTML outputs. Regeneration is optional. For illustrated reports, `python3 tools/render_reports.py` uses locally installed `weasyprint`. For the fifteen longer technical reports, `python3 tools/render_technical_reports.py` uses `markdown-it-py`, `beautifulsoup4`, and `weasyprint`. Both renderers use the Ivy Cyber logos bundled in `assets/` and fetch no runtime scripts, fonts or images.

`python3 tools/render_technical_reports.py --html-only` creates HTML editions without requiring the PDF renderer. PDF output uses A4 pages, selectable text, heading bookmarks and tagged PDF structure.

Run `python3 tools/verify_repo.py` only after the published `SHA256SUMS.txt` manifest has been regenerated; re-rendering a report changes its checksum. For local prepublication edits, run the data checker first and regenerate the manifest as the final packaging step.
