#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Summarize outbound frame sizes from a local tshark TSV export."""
import argparse,csv,collections
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('tsv',type=Path);p.add_argument('--device-ip',required=True);p.add_argument('--output',type=Path)
a=p.parse_args()
items=collections.Counter();protocol=collections.Counter();count=0
with a.tsv.open(encoding='utf-8',newline='') as f:
  for row in csv.DictReader(f,delimiter='\t'):
    if row.get('ip.src','') != a.device_ip:continue
    dst=row.get('ip.dst','').strip()
    if not dst:continue
    try:bytes_=int(float(row.get('frame.len','0').strip()))
    except ValueError:continue
    tcp=row.get('tcp.dstport','').strip();udp=row.get('udp.dstport','').strip()
    if tcp=='80':label='HTTP/TCP port 80'
    elif tcp=='443':label='TCP port 443 (usually TLS)'
    elif udp=='443':label='UDP port 443 (usually QUIC)'
    elif tcp:label='Other TCP'
    elif udp:label='Other UDP'
    else:label='Other IP'
    items[(dst,label)]+=bytes_;protocol[label]+=bytes_;count+=1
rows=[{'destination_ip':dst,'transport_class':cl,'outbound_frame_bytes':val,'share_of_outbound_percent':round(val/sum(items.values())*100,4) if sum(items.values()) else 0} for (dst,cl),val in sorted(items.items(),key=lambda kv:-kv[1])]
print('Outbound IP frames:',count,'bytes:',sum(items.values()))
for k,v in protocol.most_common():print(k,v,round(v/sum(items.values())*100,2) if items else 0)
if a.output:
  with a.output.open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=['destination_ip','transport_class','outbound_frame_bytes','share_of_outbound_percent']);w.writeheader();w.writerows(rows)
  print('Wrote',a.output)
else:
  for row in rows[:25]:print(row)
