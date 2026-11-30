import requests,re,json,pathlib,urllib.parse
sites={'cea':'https://www.ceair.com/','cca':'https://webresource.airchina.com.cn/zh-CN/content/about_us/civilization/logo/','csn':'https://www.csairgroup.cn/cn/gywm3/qywh92/viyy47/index.html','gba':'https://www.gdhmo.gov.cn/xwzx/hzjl/shfz/content/mpost_101609.html'}
root=pathlib.Path('references/web');root.mkdir(exist_ok=True)
for k,url in sites.items():
 try:
  r=requests.get(url,timeout=20);r.encoding=r.apparent_encoding;t=r.text;(root/(k+'.html')).write_text(t,encoding='utf8');imgs=re.findall(r'(?:src|data-src)=[\"\']([^\"\']+)',t);print(k,[(x,urllib.parse.urljoin(url,x)) for x in imgs if any(a in x.lower() for a in ['logo','vi','2025','2021','2024','upload'])][:25])
 except Exception as e:print(k,type(e).__name__)
