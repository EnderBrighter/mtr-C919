from pathlib import Path
from urllib.parse import urljoin
import requests,re,json,io,zipfile
R=Path('references/web/site_audit');B=Path('references/branding');records=json.loads((R/'downloads.json').read_text(encoding='utf8'))
s=(R/'csn_delivery.html').read_text(encoding='utf8');urls=list(dict.fromkeys(re.findall(r'(?<![-\w])src="(//static\.bjd\.com\.cn/dams-res/[^" ]+)"',s)))
for i,u in enumerate(urls[:6]):
 u='https:'+u;r=requests.get(u,timeout=30);p=B/('csn_delivery_'+str(i)+Path(u).suffix);records.append({'url':u,'file':str(p),'status':r.status_code})
 if r.ok:p.write_bytes(r.content)
print('csn',[(x['file'],x['status']) for x in records[-6:]])
u='https://liveries.planeslate.com/api/v1/livery-gallery';r=requests.get(u,timeout=30);print('planeslate gallery',r.status_code)
if r.ok:
 data=r.json();(R/'planeslate_gallery.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
 print('top keys',list(data)[:12] if isinstance(data,dict) else len(data));s=json.dumps(data,ensure_ascii=False);print('c919 context',[s[max(0,m.start()-100):m.end()+250] for m in list(re.finditer('C919',s))[:5]])
u='https://cmcp.variflight.com/implementation-cases/painted-aircraft/gallery-recreate.zip';r=requests.get(u,timeout=35);print('variflight snapshot',r.status_code,len(r.content))
if r.ok:
 (R/'variflight_gallery_recreate.zip').write_bytes(r.content);z=zipfile.ZipFile(io.BytesIO(r.content));print('archive entries',z.namelist())
 for n in z.namelist():
  if n.endswith('.html'):
   s=z.read(n).decode('utf8');(R/'variflight_demo.html').write_text(s,encoding='utf8');print('C919 contexts',[s[max(0,m.start()-100):m.end()+220] for m in list(re.finditer('C919',s))[:3]]);print('data hints',re.findall(r'.{0,40}(?:const aircraft|const data|const paintings|fetch\().{0,120}',s)[:4])
(R/'downloads.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
