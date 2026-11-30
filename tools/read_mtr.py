import zipfile,json,pathlib
z=zipfile.ZipFile(r'E:\MC 1.20.1 联机用\.minecraft\versions\1.20.4-Fabric\mods\[MTR4.0.5]MTR-fabric-4.0.5+1.20.4.jar')
r=json.loads(z.read('assets/mtr/mtr_custom_resources.json')); print(type(r),str(r)[:100]);pathlib.Path('references/mtr_builtin_resources.json').write_text(json.dumps(r,indent=2),encoding='utf8')
if isinstance(r,dict):
 print(r.keys())
 for k,v in r.items():
  if isinstance(v,list):
   print(k,len(v)); a=[x for x in v if 'AIRPLANE' in str(x)]; print(json.dumps(a[:1],indent=2))
for n in z.namelist():
 if n.endswith('.json') and any(s in n for s in ['airbus','boeing','cessna']): print(n)
