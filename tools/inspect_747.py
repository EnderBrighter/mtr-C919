import requests,pathlib,json,zipfile,io
root=pathlib.Path('references/747');root.mkdir(exist_ok=True)
base='https://api.modrinth.com/v2';p=requests.get(base+'/project/mtr-boeing-747-200',timeout=25).json();(root/'project.json').write_text(json.dumps(p,ensure_ascii=False,indent=2),encoding='utf8')
v=requests.get(base+'/project/mtr-boeing-747-200/version',timeout=25).json();(root/'versions.json').write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf8');f=next((f for f in v[0]['files'] if f.get('primary')),v[0]['files'][0]);print('Inspecting',f['filename'],f['url'])
r=requests.get(f['url'],timeout=60);z=zipfile.ZipFile(io.BytesIO(r.content));out={}
for n in z.namelist():
 if n.endswith('.json') and not n.endswith('mtr_custom_resources.json'):
  try:
   j=json.loads(z.read(n))
   if any(x in str(j).lower() for x in ['landing','gear','condition']):out[n]=j
  except Exception:pass
(root/'property_examples.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
for n,j in out.items():
 print(n)
 for part in j.get('parts',[]):
  if any(s in str(part).lower() for s in ['landing','gear']):print(json.dumps(part,ensure_ascii=False))
print('Relevant JSON files',len(out))
