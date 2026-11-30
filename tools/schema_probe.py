import json,zipfile,pathlib,fitz
z=zipfile.ZipFile(r'E:\MC 1.20.1 联机用\.minecraft\versions\1.20.4-Fabric\mods\[MTR4.0.5]MTR-fabric-4.0.5+1.20.4.jar');r=json.loads(z.read('assets/mtr/mtr_custom_resources.json'))
a=[x for x in r['vehicles'] if x.get('transportMode')=='AIRPLANE'];print([(x['id'],x['name']) for x in a]);print(json.dumps(a[-1],indent=2))
for x in a[-1]['models']:
 for k in ['modelPropertiesResource','positionDefinitionsResource']:
  n='assets/'+x[k].replace(':','/'); print(n);print(z.read(n).decode()[:14000]);pathlib.Path('references/'+k+'.json').write_bytes(z.read(n))
d=fitz.open('references/c919acap_en.pdf')
for i,p in enumerate(d):
 if 'General Aircraft Dimensions (Sheet' in p.get_text():
  print('diagram',i+1);p.get_pixmap(matrix=fitz.Matrix(1.6,1.6)).save('references/dimensions.png')
for i in range(28,40):print('PAGE',i+1,d[i].get_text()[:350])
