import zipfile,pathlib,fitz
p=pathlib.Path(r'E:\MC 1.20.1 联机用\.minecraft\versions\1.20.4-Fabric\mods')
z=zipfile.ZipFile(p/'[MTR4.0.5]MTR-fabric-4.0.5+1.20.4.jar')
names=[n for n in z.namelist() if any(s in n.lower() for s in ['airplane','vehicle','modelresource','custom_resources'])]
pathlib.Path('references/jar_inventory.txt').write_text('\n'.join(names),encoding='utf8')
for n in z.namelist():
 if n.endswith('.json') and ('resource' in n.lower() or 'airplane' in n.lower()):
  print(n)
  if 'assets/mtr' in n and len(z.read(n))<20000: print(z.read(n).decode()[:1200])
d=fitz.open('references/c919acap_en.pdf'); print('PDF pages',len(d))
with open('references/manual_text.txt','w',encoding='utf8') as f:
 for i,p in enumerate(d):
  t=p.get_text();f.write(f'\n=== PDF PAGE {i+1} ===\n'+t)
  if any(k in t.lower() for k in ['three-view','three view','general dimensions','overall dimensions']): print('dimension page',i+1,t[:300])
