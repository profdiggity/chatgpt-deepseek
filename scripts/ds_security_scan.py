# SPDX-FileCopyrightText: 2026 Ivy Cyber LLC
# SPDX-License-Identifier: AGPL-3.0-or-later
import sys,re,json,logging,pickle,collections,hashlib
logging.disable(logging.CRITICAL)
from loguru import logger; logger.remove()
from androguard.core.apk import APK
from androguard.core.dex import DEX
from androguard.core.axml import AXMLPrinter
from pathlib import Path
if len(sys.argv)<3:
    raise SystemExit('Usage: python SCRIPT.py VERSION /path/to/trusted-installer.apk [output_dir]'.replace('SCRIPT.py',Path(__file__).name))
v=sys.argv[1]
a=APK(sys.argv[2])
ns='{http://schemas.android.com/apk/res/android}'
mx=a.get_android_manifest_xml(); app=mx.find('application')
out={'version':v}
def attr(k): return app.get(ns+k)
out['manifest_flags']={k:attr(k) for k in ['debuggable','allowBackup','fullBackupContent','dataExtractionRules','usesCleartextTraffic','networkSecurityConfig','requestLegacyExternalStorage','extractNativeLibs','testOnly','hasFragileUserData','largeHeap','allowNativeHeapPointerTagging','enableOnBackInvokedCallback','localeConfig','memtagMode']}
out['signing']={'v1':a.is_signed_v1(),'v2':a.is_signed_v2(),'v3':a.is_signed_v3()}
try:
    c=a.get_certificates()[0]
    out['cert']={'sha256':hashlib.sha256(c.dump()).hexdigest(),'subject':c.subject.human_friendly,'issuer':c.issuer.human_friendly,'not_before':str(c['tbs_certificate']['validity']['not_before'].native),'not_after':str(c['tbs_certificate']['validity']['not_after'].native),'key_algo':c.public_key.algorithm,'key_bits':c.public_key.bit_size,'sig_algo':c.signature_algo,'hash_algo':c.hash_algo}
except Exception as e: out['cert']=str(e)
# exported components analysis
exp=[]
for tag in ['activity','activity-alias','service','receiver','provider']:
    for el in app.findall(tag):
        e=el.get(ns+'exported'); p=el.get(ns+'permission'); ifs=el.findall('intent-filter')
        browsable=any(c.get(ns+'name')=='android.intent.category.BROWSABLE' for f in ifs for c in f.findall('category'))
        autov=any(f.get(ns+'autoVerify')=='true' for f in ifs)
        if e=='true' or (e is None and ifs):
            exp.append({'type':tag,'name':el.get(ns+'name'),'permission':p,'browsable':browsable,'autoVerify':autov,'grantUriPermissions':el.get(ns+'grantUriPermissions'),'authorities':el.get(ns+'authorities'),'unprotected':p is None})
out['exported']=exp
# file provider paths
fps={}
for el in app.findall('provider'):
    for m in el.findall('meta-data'):
        if m.get(ns+'name')=='android.support.FILE_PROVIDER_PATHS':
            r=m.get(ns+'resource')
            try:
                rid=int(r.replace('@',''),16)
                for cfg,path in a.get_android_resources().get_resolved_res_configs(rid):
                    fps[el.get(ns+'name')+' ('+str(el.get(ns+'authorities'))+')']=AXMLPrinter(a.get_file(path)).get_xml().decode(); break
            except Exception as ex: fps[el.get(ns+'name')]='unresolved'
out['file_provider_paths']=fps
# backup / extraction rules
for k in ['fullBackupContent','dataExtractionRules']:
    r=attr(k)
    if r and r.startswith('@'):
        try:
            rid=int(r.replace('@',''),16)
            for cfg,path in a.get_android_resources().get_resolved_res_configs(rid):
                out['manifest_flags'][k+'_xml']=AXMLPrinter(a.get_file(path)).get_xml().decode(); break
        except: pass
# accessibility / voice interaction config xml
for m in app.iter('meta-data'):
    n=m.get(ns+'name')
    if n in ('android.accessibilityservice','android.voice_interaction','android.content.APP_RESTRICTIONS'):
        r=m.get(ns+'resource')
        try:
            rid=int(r.replace('@',''),16)
            for cfg,path in a.get_android_resources().get_resolved_res_configs(rid):
                out.setdefault('service_configs',{})[n]=AXMLPrinter(a.get_file(path)).get_xml().decode(); break
        except: pass
# DEX scan
refs=collections.Counter(); strings=set(); impl=collections.defaultdict(list)
for dn in a.get_dex_names():
    d=DEX(a.get_file(dn))
    for m in d.methods.method_id_items:
        refs[(m.get_class_name(),m.get_name())]+=1
    for s in d.get_strings(): strings.add(str(s))
    for c in d.get_classes():
        ifs=c.get_interfaces() or []
        for i in ifs:
            if i in ('Ljavax/net/ssl/X509TrustManager;','Ljavax/net/ssl/HostnameVerifier;'):
                for mm in c.get_methods():
                    if mm.get_name() in ('checkServerTrusted','verify'):
                        code=mm.get_code(); ln=code.get_length() if code else 0
                        ins=[x.get_name() for x in mm.get_instructions()] if code else []
                        impl[i].append({'class':c.get_name(),'method':mm.get_name(),'code_units':ln,'instructions':ins[:12]})
        sc=c.get_superclassname()
        if sc in ('Landroid/webkit/WebViewClient;',):
            for mm in c.get_methods():
                if mm.get_name()=='onReceivedSslError':
                    ins=[x.get_name()+' '+x.get_output() for x in mm.get_instructions()] if mm.get_code() else []
                    impl['onReceivedSslError'].append({'class':c.get_name(),'calls_proceed':any('proceed' in x for x in ins),'instructions':ins[:15]})
def has(cls,name): return refs.get((cls,name),0)
API={
'WebView.addJavascriptInterface':('Landroid/webkit/WebView;','addJavascriptInterface'),
'WebSettings.setJavaScriptEnabled':('Landroid/webkit/WebSettings;','setJavaScriptEnabled'),
'WebView.setWebContentsDebuggingEnabled':('Landroid/webkit/WebView;','setWebContentsDebuggingEnabled'),
'WebSettings.setAllowFileAccess':('Landroid/webkit/WebSettings;','setAllowFileAccess'),
'WebSettings.setAllowUniversalAccessFromFileURLs':('Landroid/webkit/WebSettings;','setAllowUniversalAccessFromFileURLs'),
'WebSettings.setAllowFileAccessFromFileURLs':('Landroid/webkit/WebSettings;','setAllowFileAccessFromFileURLs'),
'SslErrorHandler.proceed':('Landroid/webkit/SslErrorHandler;','proceed'),
'OkHttp CertificatePinner (Builder.add)':('Lokhttp3/CertificatePinner$Builder;','add'),
'Settings.Secure.getString (e.g. ANDROID_ID)':('Landroid/provider/Settings$Secure;','getString'),
'TelephonyManager.getDeviceId':('Landroid/telephony/TelephonyManager;','getDeviceId'),
'TelephonyManager.getImei':('Landroid/telephony/TelephonyManager;','getImei'),
'TelephonyManager.getLine1Number':('Landroid/telephony/TelephonyManager;','getLine1Number'),
'TelephonyManager.getSubscriberId':('Landroid/telephony/TelephonyManager;','getSubscriberId'),
'TelephonyManager.getSimOperator':('Landroid/telephony/TelephonyManager;','getSimOperator'),
'TelephonyManager.getNetworkOperatorName':('Landroid/telephony/TelephonyManager;','getNetworkOperatorName'),
'Build.getSerial':('Landroid/os/Build;','getSerial'),
'AdvertisingIdClient.getAdvertisingIdInfo':('Lcom/google/android/gms/ads/identifier/AdvertisingIdClient;','getAdvertisingIdInfo'),
'ClipboardManager.getPrimaryClip':('Landroid/content/ClipboardManager;','getPrimaryClip'),
'LocationManager.getLastKnownLocation':('Landroid/location/LocationManager;','getLastKnownLocation'),
'LocationManager.requestLocationUpdates':('Landroid/location/LocationManager;','requestLocationUpdates'),
'FusedLocationProviderClient.getCurrentLocation':('Lcom/google/android/gms/location/FusedLocationProviderClient;','getCurrentLocation'),
'SmsManager.sendTextMessage':('Landroid/telephony/SmsManager;','sendTextMessage'),
'SmsManager.sendMultipartTextMessage':('Landroid/telephony/SmsManager;','sendMultipartTextMessage'),
'TelecomManager.placeCall':('Landroid/telecom/TelecomManager;','placeCall'),
'AccessibilityService.getRootInActiveWindow':('Landroid/accessibilityservice/AccessibilityService;','getRootInActiveWindow'),
'NotificationListenerService.getActiveNotifications':('Landroid/service/notification/NotificationListenerService;','getActiveNotifications'),
'MediaProjection.createVirtualDisplay':('Landroid/media/projection/MediaProjection;','createVirtualDisplay'),
'AudioRecord.startRecording':('Landroid/media/AudioRecord;','startRecording'),
'MediaRecorder.start':('Landroid/media/MediaRecorder;','start'),
'Runtime.exec':('Ljava/lang/Runtime;','exec'),
'DexClassLoader.<init> (dynamic code)':('Ldalvik/system/DexClassLoader;','<init>'),
'InMemoryDexClassLoader.<init>':('Ldalvik/system/InMemoryDexClassLoader;','<init>'),
'PackageManager.getInstalledPackages':('Landroid/content/pm/PackageManager;','getInstalledPackages'),
'PackageManager.getInstalledApplications':('Landroid/content/pm/PackageManager;','getInstalledApplications'),
'Window.setFlags (FLAG_SECURE candidate)':('Landroid/view/Window;','setFlags'),
'Window.addFlags':('Landroid/view/Window;','addFlags'),
'Activity.setRecentsScreenshotEnabled':('Landroid/app/Activity;','setRecentsScreenshotEnabled'),
'View.setFilterTouchesWhenObscured (tapjacking)':('Landroid/view/View;','setFilterTouchesWhenObscured'),
'KeyGenParameterSpec.Builder (Android Keystore)':('Landroid/security/keystore/KeyGenParameterSpec$Builder;','<init>'),
'BiometricPrompt.authenticate':('Landroidx/biometric/BiometricPrompt;','authenticate'),
'IntegrityManager.requestIntegrityToken':('Lcom/google/android/play/core/integrity/IntegrityManager;','requestIntegrityToken'),
'StandardIntegrityManager.prepareIntegrityToken':('Lcom/google/android/play/core/integrity/StandardIntegrityManager;','prepareIntegrityToken'),
'InstallReferrerClient.getInstallReferrer':('Lcom/android/installreferrer/api/InstallReferrerClient;','getInstallReferrer'),
'ContentResolver.query':('Landroid/content/ContentResolver;','query'),
'HealthConnectClient.readRecords':('Landroidx/health/connect/client/HealthConnectClient;','readRecords'),
'WifiManager.getConnectionInfo':('Landroid/net/wifi/WifiManager;','getConnectionInfo'),
'BluetoothAdapter.getBondedDevices':('Landroid/bluetooth/BluetoothAdapter;','getBondedDevices'),
'NfcAdapter.enableReaderMode':('Landroid/nfc/NfcAdapter;','enableReaderMode'),
'Log.d':('Landroid/util/Log;','d'),
}
out['api_refs']={k:has(*v) for k,v in API.items()}
# substring checks for interface-level calls when class name matches any implementor (e.g. Settings$Secure.getString)
S='\n'.join(strings)
chk={'android_id string':'android_id','ECB cipher mode string':r'/ECB/','DES/RC4 cipher strings':r'(?i)"?(DESede|RC4|ARCFOUR)\b','MD5 digest string':r'\bMD5\b','SHA-1 digest string':r'\bSHA-?1\b','pin-sha256 / sha256/ pin strings':r'sha256/[A-Za-z0-9+/=]{43,44}','root-detection strings':r'(?i)/system/xbin/su|Superuser\.apk|test-keys|com\.topjohnwu\.magisk|isRooted','emulator-detection strings':r'(?i)goldfish|ranchu|generic_x86|sdk_gphone|isEmulator','Frida/hook detection strings':r'(?i)frida|xposed|substrate','sendDefaultPii (Sentry)':r'(?i)sendDefaultPii|send-default-pii','Sentry screenshot/view-hierarchy attachment':r'(?i)attachScreenshot|attach-screenshot|attachViewHierarchy','Session replay masking options':r'(?i)maskAllText|maskAllImages|mask-all-text|unmask','Datadog site US1':r'datadoghq\.com','Datadog site EU':r'datadoghq\.eu','Segment API host':r'api\.segment\.io|segmentapis\.com|cdn-settings\.segment\.com','Statsig API host':r'statsigapi\.net|featureassets\.org|prodregistryv2\.org','Bitdrift API host':r'bitdrift\.io','chatgpt-staging / dev endpoints':r'staging|auth0-dev|\.dev\.|localhost','http:// third-party URLs':r'http://(?!localhost|127\.|10\.|schemas|ns\.adobe|www\.w3|xmlpull|json-schema)[A-Za-z0-9.-]+\.[a-z]{2,}'}
res={}
for k,p in chk.items():
    hits=sorted({m.group(0) for m in re.finditer(p,S)})
    res[k]={'count':len(hits),'samples':hits[:12]}
out['string_checks']=res
out['trust_impl']=dict(impl)
(Path(sys.argv[3]) if len(sys.argv)>3 else Path.cwd()).mkdir(parents=True,exist_ok=True)
pickle.dump(out,open((Path(sys.argv[3]) if len(sys.argv)>3 else Path.cwd())/f'DS_SEC_{v}.pkl','wb'))
print(v,'done',out['manifest_flags'].get('allowBackup'),out['signing'],len(exp),'unprot',sum(1 for e in exp if e['unprotected']))
