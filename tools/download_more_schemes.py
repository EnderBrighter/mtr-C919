import requests,pathlib,json
R=pathlib.Path('references/branding');u={'cea_red_photo.jpg':'https://p5.img.cntv.cn/photoworkspace/contentimg/2025/03/30/2025033014474694167.jpg','cea_red_detail.jpg':'https://p1.img.cntv.cn/photoworkspace/contentimg/2025/03/30/2025033014474631007.jpg','gac_photo.jpg':'https://imagepphcloud.thepaper.cn/pph/image/342/402/77.jpg','gac_photo2.jpg':'https://imagepphcloud.thepaper.cn/pph/image/342/402/78.jpg','csn_new_business.jpg':'https://www.zgjtb.com/photo/img/2025-11/17/494031_e5122a79-c579-4d09-ac6b-f37cd9e0a38f.jpg','csn_new_premium.jpg':'https://www.zgjtb.com/photo/img/2025-11/17/494031_4678bdd5-279e-4da1-9fce-74579bec94fe.jpg','csn_new_economy.jpg':'https://www.zgjtb.com/photo/img/2025-11/17/494031_00761d97-2503-4a67-8977-cfd32eae63f1.jpg'}
for n,url in u.items():
 try:
  r=requests.get(url,timeout=25);print(n,r.status_code,len(r.content))
  if r.ok:(R/n).write_bytes(r.content)
 except Exception as e:print(n,type(e).__name__)
(R/'sources_more_schemes.json').write_text(json.dumps(u,indent=2),encoding='utf8')
