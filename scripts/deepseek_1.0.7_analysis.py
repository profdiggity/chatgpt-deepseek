# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
import sys,re,json,zipfile,hashlib,collections,logging
logging.disable(logging.CRITICAL)
from loguru import logger; logger.remove()
from androguard.core.apk import APK
from androguard.core.dex import DEX
def sha(p):
    h=hashlib.sha256(); h.update(open(p,'rb').read()); return h.hexdigest()
def analyze(base, splits=()):
    a=APK(base)
    out={'file':base.split('/')[-1],'sha256':sha(base),'package':a.get_package(),'version_name':a.get_androidversion_name(),'version_code':a.get_androidversion_code(),
         'min_sdk':a.get_min_sdk_version(),'target_sdk':a.get_target_sdk_version(),'permissions':sorted(set(a.get_permissions()))}
    comps={}
    for kind,fn in [('activity',a.get_activities),('service',a.get_services),('receiver',a.get_receivers),('provider',a.get_providers)]:
        comps[kind]=fn()
    out['components']={k:len(v) for k,v in comps.items()}
    out['receivers']=comps['receiver']; out['services']=comps['service']; out['providers']=comps['provider']
    classes=set(); strings=set()
    for name in a.get_dex_names():
        d=DEX(a.get_file(name))
        for c in d.get_classes():
            classes.add(c.get_name()[1:-1].replace('/','.'))
        for s in d.get_strings():
            strings.add(str(s))
    out['class_count']=len(classes)
    pref=collections.Counter('.'.join(c.split('.')[:3]) for c in classes)
    out['prefix3']=pref
    hosts=collections.Counter()
    for s in strings:
        for m in re.finditer(r'https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,})',s): hosts[m.group(1).lower()]+=1
    out['hosts']=sorted(hosts)
    libs=set()
    for p in [base,*splits]:
        z=zipfile.ZipFile(p)
        libs|={n.split('/')[-1] for n in z.namelist() if n.startswith('lib/') and n.endswith('.so')}
    out['native_libs']=sorted(libs)
    out['classes']=classes
    return out
if __name__=='__main__':
    import pickle
    jobs={'deepseek_1_0_7':('com.deepseek.chat_1.0.7-36_minAPI21(arm64-v8a)(nodpi)_apkmirror.com.apk',[]),
          'deepseek_1_0_7_b38':('DeepSeek-1.0.7-build38/com.deepseek.chat.apk',['DeepSeek-1.0.7-build38/config.arm64_v8a.apk']),
          'deepseek_1_0_6':('deepseek.apk',[])}
    res={k:analyze(b,s) for k,(b,s) in jobs.items()}
    pickle.dump(res,open('deepseek_res.pkl','wb'))
