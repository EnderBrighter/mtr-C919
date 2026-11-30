from pathlib import Path
from urllib.parse import urljoin
import requests,re,json,html,hashlib
R=Path('references/web/site_audit');B=Path('references/branding');records=[]
def get(url,path):
 r=requests.get(url,timeout=35);rec={'url':url,'file':path.as_posix(),'status':r.status_code};records.append(rec)
 if r.ok:path.write_bytes(r.content)
 return r
s=(R/'suparna.html').read_text(encoding='utf8');imgs=[html.unescape(x) for x in re.findall(r'<img[^>]+src=[\"\']([^\"\']+)',s)]
for u in sorted(set(re.findall(r'/_next/static/media/[^\"<> ]+',s))):
 if any(k in u.lower() for k in ['symbol','logo','hna']): print('suparna mark',u[:180])
get('https://www.yzr.com.cn/_next/static/media/symbol.0c80a8e9.png',B/'hna_official_symbol.png')
s=(R/'csn_delivery.html').read_text(encoding='utf8');urls=[]
for u in re.findall(r'<img[^>]+src=[\"\']([^\"\']+)',s):
 u=html.unescape(u).split(',')[0]
 if '/weixinimg_temp/' in u and u not in urls:urls.append(u)
# First six article images are ceremony, arrival exterior and initial cabin refs.
for i,u in enumerate(urls[:6]):get(u,B/('csn_delivery_'+str(i)+Path(u).suffix))
for name,url in [('planeslate_library','https://planeslate.com/liveries.js?v=20261028-preview')]:
 r=get(url,R/(name+'.js'));print(name,len(r.content));print('endpoints',re.findall(r'.{0,60}(?:fetch\(|https://|\.json).{0,130}',r.text)[:12])
s=(R/'variflight.html').read_text(encoding='utf8');print('variflight hints',re.findall(r'.{0,60}(?:\.html|\.zip|painted-aircraft|\.json).{0,100}',s)[:18])
(R/'downloads.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
print('saved',len(records),'public assets')
