import requests,pathlib,json,re
R=pathlib.Path('references/branding');R.mkdir(exist_ok=True)
urls={
'cea_symbol.svg':'https://www.companieslogo.com/img/orig/600115.SS-78453292.svg',
'cea_full.svg':'https://i.logos-download.com/1668/389-41399a7f334d967db2a92a810cc54792.svg/China_Eastern_Airlines_Logo_2020.svg',
'cea_english.svg':'https://i.logos-download.com/1668/30833-485079b0908113016658f6cbaa2ec6c6.svg/China_Eastern_Airlines_Logo_2020_english.svg',
'cca_results.pdf':'https://et.airchina.com.cn/cn/images/investor_relations/2023/03/31/93826551237FE2EB2CDE930ACE4C749B.pdf',
'csn_mark.svg':'https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/chinasouthernairlines.svg'}
for n,u in urls.items():
 try:
  r=requests.get(u,timeout=30);print(n,r.status_code,len(r.content))
  if r.ok:(R/n).write_bytes(r.content)
 except Exception as e:print(n,type(e).__name__)
(R/'sources.json').write_text(json.dumps(urls,ensure_ascii=False,indent=2),encoding='utf8')
