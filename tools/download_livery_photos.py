import requests,pathlib,json
R=pathlib.Path('references/branding');u={'suparna_official_logo.png':'https://www.yzr.com.cn/_next/static/media/logo.Y8.6d1cf33c.png','suparna_c919_photo.jpg':'https://www.airparts.cn/UploadFile/image/20260104/20260104124238_4988.jpg','suparna_c919_photo2.jpg':'https://airparts.cn/ss_uploadfile/771067_2026213.jpg','comac_classic_photo.jpg':'https://www.honeywellaerospace.com/content/dam/aerobt/en/images/learn/about-us/news/horizontal/AeroBT-Comac_C919_2880x1440.jpg'}
for n,url in u.items():
 try:
  r=requests.get(url,timeout=25);print(n,r.status_code,len(r.content))
  if r.ok:(R/n).write_bytes(r.content)
 except Exception as e:print(n,type(e).__name__)
(R/'sources_photos.json').write_text(json.dumps(u,indent=2),encoding='utf8')
