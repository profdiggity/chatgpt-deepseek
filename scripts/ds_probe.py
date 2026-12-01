# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
import sys,re,logging,pickle
logging.disable(logging.CRITICAL)
from loguru import logger; logger.remove()
from androguard.core.apk import APK
from androguard.core.dex import DEX
from pathlib import Path
if len(sys.argv)<3:
    raise SystemExit('Usage: python SCRIPT.py VERSION /path/to/trusted-installer.apk [output_dir]'.replace('SCRIPT.py',Path(__file__).name))
v=sys.argv[1]
a=APK(sys.argv[2])
S=set()
for n in a.get_dex_names():
    for s in DEX(a.get_file(n)).get_strings(): S.add(str(s))
rs={}
arsc=a.get_android_resources()
xml=arsc.get_string_resources(a.get_package(),'\x00\x00')
for m in re.finditer(rb'<string name="([^"]+)">(.*?)</string>',xml,re.S): rs[m.group(1).decode('utf8','ignore')]=m.group(2).decode('utf8','ignore')
(Path(sys.argv[3]) if len(sys.argv)>3 else Path.cwd()).mkdir(parents=True,exist_ok=True)
pickle.dump((S,rs),open((Path(sys.argv[3]) if len(sys.argv)>3 else Path.cwd())/f'DS_S_{v}.pkl','wb'))
pats={'ads':r'(?i)\b(ad_?personaliz|ads_?(settings|personalization|preferences)|ad[_ ]?id|advertis)','notif_listener':r'(?i)notification.?listener|DeviceNotificationListener','accessibility':r'(?i)accessibility.?service|ConversationScreen','health':r'(?i)health ?connect','contacts':r'(?i)(sync|upload|connect).{0,20}contacts|contacts.{0,20}(sync|upload)','location':r'(?i)precise location|location_permission','age':r'(?i)(age[_ ]?(prediction|verif|assur|estimat)|verify your age|under 18|teen)','memory':r'(?i)\bmemor(y|ies)\b.{0,40}(save|reference)','training':r'(?i)improve the model|model improvement|train(ing)? on','sms':r'(?i)\bsms\b|text message','call':r'(?i)phone call|place a call|calling'}
for k,p in pats.items():
    hits=sorted({x for x in list(S)+list(rs.values()) if re.search(p,x) and 3<len(x)<220})
    rk=sorted(n for n,x in rs.items() if re.search(p,x) or re.search(p,n))[:8]
    print(f'## {k}: {len(hits)} strings; res keys {rk}')
    for h in hits[:8]: print('   ',h.replace('\n',' ')[:200])
