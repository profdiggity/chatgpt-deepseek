#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Summarize tshark's per-packet CSV. NOT a substitute for per-UID attribution.

No packet capture or IP attribution is performed by this program. For a real run,
use frames proven to be attributable to the research device/app; record OS baseline.
"""
import argparse,csv,collections,ipaddress,os

def classify(protocols,srcport,dstport):
    stack=set((protocols or '').lower().replace(',',' ').replace(':',' ').split())
    ports={str(srcport or ''),str(dstport or '')}
    if 'dns' in stack or 'mdns' in stack or '53' in ports: return 'DNS'
    if 'quic' in stack: return 'QUIC_observed'
    if 'http' in stack and not ({'tls','ssl','quic'} & stack): return 'HTTP_cleartext'
    if 'tls' in stack or 'ssl' in stack: return 'TLS_over_TCP'
    if '443' in ports:
        if 'udp' in stack: return 'UDP_443_candidate'
        if 'tcp' in stack: return 'TCP_443_unknown'
    return 'Other'

def main():
    a=argparse.ArgumentParser()
    a.add_argument('input_csv')
    a.add_argument('--device-ip',required=True,help='Exact IPv4/IPv6 address of the isolated test device')
    a.add_argument('--out-prefix',required=True)
    args=a.parse_args()
    ipaddress.ip_address(args.device_ip)
    proto=collections.defaultdict(lambda:[0,0,0,0]) # sent_bytes, recv_bytes, sent_frames, recv_frames
    remote=collections.defaultdict(lambda:[0,0,0,0,set(),set(),set()])
    accepted=0;ignored=0
    with open(args.input_csv,newline='',encoding='utf-8-sig') as fh:
        for row in csv.DictReader(fh):
            src=row.get('ip.src') or row.get('ipv6.src') or ''
            dst=row.get('ip.dst') or row.get('ipv6.dst') or ''
            if src==args.device_ip and dst!=args.device_ip:direction='sent';target=dst
            elif dst==args.device_ip and src!=args.device_ip:direction='received';target=src
            else: ignored+=1;continue
            try: size=int(row.get('frame.len') or 0)
            except ValueError:continue
            typ=classify(row.get('frame.protocols',''),row.get('tcp.srcport') or row.get('udp.srcport'),row.get('tcp.dstport') or row.get('udp.dstport'))
            k=0 if direction=='sent' else 1;f=2 if direction=='sent' else 3
            proto[typ][k]+=size;proto[typ][f]+=1
            remote[target][k]+=size;remote[target][f]+=1; remote[target][4].add(typ)
            for col,pos in [('http.host',5),('tls.handshake.extensions_server_name',5),('dns.qry.name',6)]:
                if row.get(col):remote[target][pos].add(row[col])
            accepted+=1
    os.makedirs(os.path.dirname(os.path.abspath(args.out_prefix)),exist_ok=True)
    total=sum(x[0]+x[1] for x in proto.values())
    with open(args.out_prefix+'_protocol.csv','w',newline='',encoding='utf8') as f:
        w=csv.writer(f);w.writerow(['class','bytes_sent','bytes_received','bytes_total','frames_sent','frames_received','share_of_attributable_bytes_pct'])
        for typ,x in sorted(proto.items(),key=lambda kv:-(kv[1][0]+kv[1][1])):
            w.writerow([typ,x[0],x[1],x[0]+x[1],x[2],x[3],round(100*(x[0]+x[1])/total,3) if total else 'N/A'])
    with open(args.out_prefix+'_remote_ips.csv','w',newline='',encoding='utf8') as f:
        w=csv.writer(f);w.writerow(['remote_ip','bytes_sent','bytes_received','bytes_total','frames_sent','frames_received','protocol_classes','host_or_sni_seen_on_remote_ip','dns_names_seen_in_packets_to_ip','operator','ip_geolocation','corroboration_needed'])
        for ip,x in sorted(remote.items(),key=lambda kv:-(kv[1][0]+kv[1][1])):
            w.writerow([ip,x[0],x[1],x[0]+x[1],x[2],x[3],';'.join(sorted(x[4])),';'.join(sorted(x[5])),';'.join(sorted(x[6])),'UNKNOWN','UNKNOWN','Do not assign ownership/region without dated external evidence'])
    print(f'Accepted frames: {accepted}; ignored frames: {ignored}; total attributable frame bytes: {total}')
    print('This does not identify actual app UID or decrypted payloads; that requires capture-time evidence.')
if __name__=='__main__':main()
