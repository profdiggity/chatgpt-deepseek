# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
import pickle,csv,json,os,re,collections,sys
# Operates only on locally generated trusted study intermediates, never remotely.
import ast
from pathlib import Path
from classification_maps import HOSTS
from sdkmap import DANGEROUS_PREFIX
EXTRA=ast.literal_eval((Path(__file__).with_name('extra_hosts.py')).read_text('utf-8'))
HOSTS2=EXTRA+HOSTS
def org(h):
    for k,o,c,r in HOSTS2:
        if ('.' in k and (h==k or h.endswith('.'+k))) or ('.' not in k and k in h): return o,c,r
    return ('','','')
noise=('w3.org','apache.org','xml.org','schemas.android.com','ns.adobe.com','json-schema.org','example.','developer.android.com','goo.gl','schema.org','purl.org','xmlpull','unicode.org','mozilla.org','iana.org','.invalid')
V=['1.2025.007','1.2025.035','1.2025.238','1.2026.111','1.2026.314']
DATES={'1.2025.007':'January 2025','1.2025.035':'February 2025','1.2025.238':'31 August 2025','1.2026.111':'April 2026','1.2026.314':'November 2026'}
if len(sys.argv)<3:
    raise SystemExit('Usage: python '+Path(__file__).name+' /path/to/trusted/pickles /path/to/output/directory')
SOURCE=Path(sys.argv[1]).resolve()
OUT=str(Path(sys.argv[2]).resolve())
os.makedirs(OUT,exist_ok=True)
# SECURITY: Pickle deserialization executes code; pass only YOUR OWN trusted, locally generated intermediates.
R={v:pickle.load((SOURCE/f'R_{v}.pkl').open('rb')) for v in V}
def red(k): return k[:10]+'…'+k[-4:] if len(k)>16 else k
for v in V:
    r=R[v]; d=f'{OUT}/chatgpt_{v}'; os.makedirs(d,exist_ok=True)
    json.dump({k:r[k] for k in ['package','version_name','version_code','min_sdk','target_sdk','signing_cert_sha256','signing_subject','file_sha256','class_count','res_strings_count','uses_features','app_attrs']},open(d+'/metadata.json','w'),indent=1)
    w=csv.writer(open(d+'/permissions.csv','w',newline='')); w.writerow(['permission','protection_level','runtime_dangerous'])
    for p in r['permissions']: w.writerow([p,r['permission_levels'].get(p,''),'yes' if any(x in p for x in DANGEROUS_PREFIX) else ''])
    w=csv.writer(open(d+'/components.csv','w',newline='')); w.writerow(['type','name','exported','permission','actions','categories','data','authorities'])
    for c in r['components']: w.writerow([c['type'],c['name'],c['exported'],c['permission'],';'.join(x for x in c['actions'] if x),';'.join(x for x in c['categories'] if x),json.dumps(c['data']) if c['data'] else '',c['authorities'] or ''])
    w=csv.writer(open(d+'/deep_links.csv','w',newline='')); w.writerow(['component','scheme','host','path'])
    for c in r['components']:
        for x in c['data']:
            if x.get('scheme') or x.get('host'): w.writerow([c['name'],x.get('scheme',''),x.get('host',''),x.get('path') or x.get('pathPrefix') or x.get('pathPattern') or ''])
    w=csv.writer(open(d+'/package_visibility_queries.csv','w',newline='')); w.writerow(['tag','package','children'])
    for q in r['queries']: w.writerow([q['tag'],q.get('name',''),json.dumps(q['children'])])
    w=csv.writer(open(d+'/manifest_meta_data.csv','w',newline='')); w.writerow(['name','value_or_resource'])
    for m in r['meta_data']: w.writerow([m.get('name'),m.get('value') or m.get('resource') or ''])
    w=csv.writer(open(d+'/sdks.csv','w',newline='')); w.writerow(['sdk','vendor','country','category','classes','namespace'])
    for s,x in r['sdks'].items(): w.writerow([s,x['vendor'],x['country'],x['category'],x['classes'],x['prefix']])
    w=csv.writer(open(d+'/namespaces.csv','w',newline='')); w.writerow(['namespace','classes'])
    for ns,n in r['namespaces']:
        if n>=2: w.writerow([ns,n])
    urls=[u for u in r['urls'] if not any(x in u for x in noise)]
    open(d+'/urls_in_code.txt','w').write('\n'.join(urls)+'\n')
    w=csv.writer(open(d+'/hosts_classified.csv','w',newline='')); w.writerow(['host','organisation','country','role'])
    for h in r['hosts']:
        if '.' not in h or any(x in h for x in noise): continue
        o,c,ro=org(h); w.writerow([h,o,c,ro])
    w=csv.writer(open(d+'/client_keys_redacted.csv','w',newline='')); w.writerow(['type','value_redacted'])
    for k,vals in r['keys'].items():
        if k=='segment_write_key_ctx': continue
        for x in vals: w.writerow([k,red(x)])
    open(d+'/native_libraries.txt','w').write('\n'.join(r['native_libs'])+'\n')
    if r['nsc']: open(d+'/network_security_config.xml','w').write(r['nsc'])
    w=csv.writer(open(d+'/assets.csv','w',newline='')); w.writerow(['apk','path','bytes'])
    for a in r['assets']: w.writerow(a)
    open(d+'/policy_links_in_app.txt','w').write('\n'.join(r['policy_urls'])+'\n')
# matrices
allp=sorted(set().union(*[set(R[v]['permissions']) for v in V]))
w=csv.writer(open(OUT+'/chatgpt_permissions_matrix.csv','w',newline='')); w.writerow(['permission','protection_level']+[f'{v} ({DATES[v]})' for v in V])
for p in allp:
    lvl=next((R[v]['permission_levels'].get(p) for v in V if p in R[v]['permissions']),'')
    w.writerow([p,lvl]+['yes' if p in R[v]['permissions'] else '' for v in V])
allsdk=[]
for v in V:
    for s in R[v]['sdks']:
        if s not in allsdk: allsdk.append(s)
w=csv.writer(open(OUT+'/chatgpt_sdk_matrix.csv','w',newline='')); w.writerow(['sdk','vendor','country','category']+[f'{v} classes' for v in V])
for s in allsdk:
    x=next(R[v]['sdks'][s] for v in V if s in R[v]['sdks'])
    w.writerow([s,x['vendor'],x['country'],x['category']]+[R[v]['sdks'][s]['classes'] if s in R[v]['sdks'] else '' for v in V])
print('ok')
