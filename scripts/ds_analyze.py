# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
import sys,os,re,json,zipfile,hashlib,collections,logging
logging.disable(logging.CRITICAL)
from loguru import logger; logger.remove()
from androguard.core.apk import APK
from androguard.core.dex import DEX
from androguard.core.axml import AXMLPrinter
from sdkmap import SDKMAP,DANGEROUS_PREFIX
import pickle
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
URLRE=re.compile(r'(?:https?|wss?)://[A-Za-z0-9._~:/?#\[\]@!$&\'()*+,;=%-]+')
KEYS={
 'google_api_key':re.compile(r'AIza[0-9A-Za-z_\-]{35}'),
 'sentry_dsn':re.compile(r'https://[0-9a-f]{32}@[a-z0-9.\-]+/\d+'),
 'statsig_client_key':re.compile(r'client-[A-Za-z0-9]{30,}'),
 'datadog_client_token':re.compile(r'pub[0-9a-f]{32}'),
 'stripe_publishable':re.compile(r'pk_(?:live|test)_[0-9A-Za-z]{20,}'),
 'revenuecat_key':re.compile(r'goog_[A-Za-z0-9]{20,}'),
 'segment_write_key_ctx':re.compile(r'(?i)writeKey[^A-Za-z0-9]{0,5}([A-Za-z0-9]{20,40})'),
 'firebase_app_id':re.compile(r'1:\d{6,}:android:[0-9a-f]{10,}'),
 'mapbox':re.compile(r'pk\.eyJ[0-9A-Za-z_\-\.]{20,}'),
}
def analyze(d):
    base=os.path.join(d,'com.deepseek.chat.apk') if os.path.exists(os.path.join(d,'com.deepseek.chat.apk')) else d
    splits=[os.path.join(d,f) for f in os.listdir(d) if f.startswith('config.') and f.endswith('.apk')] if os.path.isdir(d) else []
    a=APK(base)
    R={}
    R['file_sha256']={os.path.basename(base):sha(base),**{os.path.basename(s):sha(s) for s in splits}}
    R['package']=a.get_package(); R['version_name']=a.get_androidversion_name(); R['version_code']=a.get_androidversion_code()
    R['min_sdk']=a.get_min_sdk_version(); R['target_sdk']=a.get_target_sdk_version()
    try:
        certs=a.get_certificates()
        R['signing_cert_sha256']=[hashlib.sha256(c.dump()).hexdigest() for c in certs]
        R['signing_subject']=[c.subject.human_friendly for c in certs]
    except Exception as e: R['signing_cert_sha256']=[str(e)]
    perms=sorted(set(a.get_permissions()))
    R['permissions']=perms
    det=a.get_details_permissions()
    R['permission_levels']={p:(det.get(p,['?'])[0] if det.get(p) else '?') for p in perms}
    R['declared_permissions']=sorted(set(a.get_declared_permissions()))
    mx=a.get_android_manifest_xml()
    ns='{http://schemas.android.com/apk/res/android}'
    app=mx.find('application')
    R['app_attrs']={k.replace(ns,''):v for k,v in app.attrib.items()}
    comps=[]
    for tag in ['activity','activity-alias','service','receiver','provider']:
        for el in app.findall(tag):
            name=el.get(ns+'name'); exp=el.get(ns+'exported'); perm=el.get(ns+'permission')
            ifs=el.findall('intent-filter')
            actions=[x.get(ns+'name') for f in ifs for x in f.findall('action')]
            cats=[x.get(ns+'name') for f in ifs for x in f.findall('category')]
            datas=[{k.replace(ns,''):v for k,v in x.attrib.items()} for f in ifs for x in f.findall('data')]
            auth=el.get(ns+'authorities')
            comps.append(dict(type=tag,name=name,exported=exp,permission=perm,actions=actions,categories=cats,data=datas,authorities=auth))
    R['components']=comps
    R['meta_data']=[{k.replace(ns,''):v for k,v in m.attrib.items()} for m in app.iter('meta-data')]
    q=mx.find('queries')
    R['queries']=[]
    if q is not None:
        for el in q:
            R['queries'].append({'tag':el.tag,**{k.replace(ns,''):v for k,v in el.attrib.items()},'children':[{k.replace(ns,''):v for k,v in c.attrib.items()} for c in el.iter() if c is not el]})
    R['uses_features']=[f.get(ns+'name') for f in mx.findall('uses-feature')]
    # network security config
    R['nsc']=None
    nsc=R['app_attrs'].get('networkSecurityConfig')
    for n in a.get_files():
        if 'network_security' in n:
            R['nsc']=AXMLPrinter(a.get_file(n)).get_xml().decode()
    if R['nsc'] is None and nsc:
        try:
            rid=int(nsc.replace('@',''),16)
            for cfg,path in a.get_android_resources().get_resolved_res_configs(rid):
                R['nsc']=AXMLPrinter(a.get_file(path)).get_xml().decode(); break
        except Exception as e: R['nsc']='unresolved '+str(e)
    # classes and strings
    classes=set(); strings=set()
    for n in a.get_dex_names():
        dx=DEX(a.get_file(n))
        for c in dx.get_classes(): classes.add(c.get_name()[1:-1].replace('/','.'))
        for s in dx.get_strings(): strings.add(str(s))
    R['class_count']=len(classes)
    sdk=collections.OrderedDict()
    for pre,name,vendor,ctry,cat in SDKMAP:
        n=sum(1 for c in classes if c.startswith(pre+'.') or c==pre)
        if n:
            k=name
            if k in sdk: sdk[k]['classes']+=n
            else: sdk[k]=dict(vendor=vendor,country=ctry,category=cat,classes=n,prefix=pre)
    R['sdks']=sdk
    skip=('android.','androidx.','kotlin','java.','javax.','dalvik.','org.intellij','org.jetbrains','kotlinx.','j$.','_COROUTINE','sun.','org.w3c','org.xml','com.android.')
    R['namespaces']=collections.Counter('.'.join(c.split('.')[:3]) for c in classes if not c.startswith(skip) and c.count('.')>=2).most_common()
    # resources strings
    rstrings={}
    try:
        arsc=a.get_android_resources()
        for pkg in arsc.get_packages_names():
            xml=arsc.get_string_resources(pkg,'\x00\x00')
            for m in re.finditer(rb'<string name="([^"]+)">(.*?)</string>',xml,re.S):
                rstrings[m.group(1).decode('utf8','ignore')]=m.group(2).decode('utf8','ignore')
    except Exception as e: rstrings['__error__']=str(e)
    R['res_strings_count']=len(rstrings)
    R['res_strings_interesting']={k:v for k,v in rstrings.items() if re.search(r'(?i)(privacy|terms|policy|legal|consent|tracking|analytics|google_app_id|gcm_|project_id|api_key|firebase|default_web_client_id|sentry|datadog|segment|statsig|revenuecat|health|age|minor|13|18)',k) and len(v)<600}
    # assets
    allfiles=[]
    for p in [base]+splits:
        z=zipfile.ZipFile(p)
        for i in z.infolist(): allfiles.append((os.path.basename(p),i.filename,i.file_size))
    R['assets']=[(s,f,sz) for s,f,sz in allfiles if f.startswith('assets/')]
    R['native_libs']=sorted({f.split('/')[-1] for s,f,sz in allfiles if f.startswith('lib/') and f.endswith('.so')})
    # asset text strings (json/html/txt)
    asset_text=''
    z=zipfile.ZipFile(base)
    for i in z.infolist():
        if i.filename.startswith('assets/') and i.file_size<5_000_000 and re.search(r'\.(json|html?|txt|js|xml|properties|conf|yaml|yml)$',i.filename):
            try: asset_text+='\n'+z.read(i).decode('utf8','ignore')
            except: pass
    allstr=list(strings)+list(rstrings.values())+[asset_text]
    urls=collections.Counter()
    for s in allstr:
        for u in URLRE.findall(s): urls[u.rstrip('.,);\'"')]+=1
    R['urls']=sorted(urls)
    R['hosts']=sorted({re.sub(r'^[a-z]+://','',u).split('/')[0].split('?')[0].split(':')[0].lower() for u in urls})
    keys={}
    blob='\n'.join(allstr)
    for k,rx in KEYS.items():
        found=sorted(set(m.group(1) if rx.groups else m.group(0) for m in rx.finditer(blob)))
        if found: keys[k]=found[:20]
    R['keys']=keys
    # policy / terms links
    R['policy_urls']=sorted(u for u in urls if re.search(r'(?i)(privacy|terms|policies|policy|legal|usage-policies|data-controls|cookie|consent)',u))
    R['strings_sample_policy']=sorted(s for s in strings if re.search(r'(?i)(privacy policy|terms of use|data controls|improve the model|train)',s) and len(s)<300)[:200]
    R['classes']=classes
    return R
if __name__=='__main__':
    import argparse
    from pathlib import Path
    parser=argparse.ArgumentParser(description="Offline source extraction of a privately held Android installer")
    parser.add_argument('version',help='Exact build/version label')
    parser.add_argument('apk_or_directory',help='Path to a trusted APK or extracted split-APK directory')
    parser.add_argument('--output-dir',default='.',help='Where to write the local intermediate pickle (default: current directory)')
    args=parser.parse_args()
    v=args.version; d=args.apk_or_directory
    R=analyze(d)
    output=Path(args.output_dir); output.mkdir(parents=True,exist_ok=True)
    # Pickle files are local researcher intermediates. Never deserialize untrusted files.
    with (output/f'DS_R_{v}.pkl').open('wb') as handle: pickle.dump(R,handle)
    print(v,R['version_name'],R['version_code'],'min',R['min_sdk'],'target',R['target_sdk'],'perms',len(R['permissions']),'comps',len(R['components']),'classes',R['class_count'],'sdks',len(R['sdks']),'urls',len(R['urls']),'hosts',len(R['hosts']),'libs',len(R['native_libs']),'nsc',bool(R['nsc']),'keys',list(R['keys']))
