import requests,pathlib,re,json,urllib.parse
root=pathlib.Path('references/web');urls={
'csn_emblem.png':'https://www.csairgroup.cn/uiFramework/commonResource/zip/static/common/images/标志.png',
'csn_vi.jpg':'https://www.csairgroup.cn/cn/imageDir/2024/01/img_pc_site/2024010314395744598.jpg',
'cea.svg':'https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/chinaeasternairlines.svg',
'cca.svg':'https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/airchina.svg'}
t=(root/'gba.html').read_text(encoding='utf8');photos=re.findall(r'src=[\"\'](https://media.nfnews.com/[^\"\']+)',t)
for i,u in enumerate(photos):urls['gba_'+str(i)+'.jpg']=u
for n,u in urls.items():
 try:
  r=requests.get(u,timeout=20);print(n,r.status_code,len(r.content));
  if r.status_code==200:(root/n).write_bytes(r.content)
 except Exception as e:print(n,type(e).__name__)
(root/'downloads.json').write_text(json.dumps(urls,ensure_ascii=False,indent=2),encoding='utf8')
