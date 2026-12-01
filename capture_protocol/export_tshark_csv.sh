#!/bin/sh
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
# Extract observed packet headers/metadata only; requires Wireshark tshark.
# No decryption and no inference from embedded URLs.
set -eu
if [ "$#" -ne 2 ]; then
  echo 'Usage: export_tshark_csv.sh input.pcapng output.csv' >&2
  exit 2
fi
if ! command -v tshark >/dev/null 2>&1; then
  echo 'tshark is required but not installed' >&2
  exit 1
fi
tshark -n -r "$1" -Y 'ip or ipv6' -T fields -E header=y -E separator=, -E quote=d -E occurrence=f \
  -e frame.number -e frame.time_epoch -e frame.len -e frame.protocols \
  -e ip.src -e ip.dst -e ipv6.src -e ipv6.dst \
  -e tcp.srcport -e tcp.dstport -e udp.srcport -e udp.dstport \
  -e http.host -e tls.handshake.extensions_server_name -e dns.qry.name > "$2"
