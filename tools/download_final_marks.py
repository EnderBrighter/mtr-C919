import requests,pathlib,json,re
R=pathlib.Path('references/branding');u={
'cca_full.svg':'https://i.logos-download.com/1590/369-079ec8f8c357294fd84ec4612ee1720c.svg/Air_China_Logo_2005.svg',
'csn_full.svg':'https://i.logos-download.com/1662/388-9ea394b4ec39bd2ecb040cc0e733ee0e.svg/China_Southern_Alrines_Logo_2001.svg',
'c919_wordmark.png':'https://upload.wikimedia.org/wikipedia/commons/c/c6/Logo_Comac_C919.png',
'suparna_photo.html':'https://xzphotos.cn/gallery/image.php?id=197118',
'suparna_official.html':'https://www.yzr.com.cn/'}
for n,url in u.items():
 try:
  r=requests.get(url,timeout=25);print(n,r.status_code,len(r.content))
  if r.ok:(R/n).write_bytes(r.content)
 except Exception as e:print(n,type(e).__name__)
for n in ['suparna_photo.html','suparna_official.html']:
 if (R/n).exists():
  t=(R/n).read_text(encoding='utf8',errors='replace');print(n,re.findall(r'(?:src|content)=[\"\']([^\"\']+(?:jpg|png|svg)[^\"\']*)',t)[:20])
(R/'sources_extra.json').write_text(json.dumps(u,indent=2),encoding='utf8')
