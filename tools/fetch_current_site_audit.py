from pathlib import Path
import requests,re,json
from urllib.parse import urljoin
R=Path('references/web/site_audit');R.mkdir(exist_ok=True)
urls={'variflight':'https://cmcp.variflight.com/cases/painted-aircraft/?style=gallery&from=all','planeslate':'https://planeslate.com/liveries','suparna':'https://www.yzr.com.cn/','csn_delivery':'https://xinwen.bjd.com.cn/content/s66d00ab7e4b0e75a1b90d432.html'}
for name,url in urls.items():
 try:
  r=requests.get(url,timeout=40);r.raise_for_status();r.encoding=r.apparent_encoding if name=='csn_delivery' else 'utf-8';s=r.text;(R/(name+'.html')).write_text(s,encoding='utf8')
  ims=re.findall(r'<img[^>]+src=[\"\']([^\"\']+)',s);scripts=re.findall(r'<script[^>]+src=[\"\']([^\"\']+)',s)
  print(name,'images',ims[:20],'scripts',scripts[:12])
 except Exception as e:print(name,type(e).__name__,str(e)[:120])
