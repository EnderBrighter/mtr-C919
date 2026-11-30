import json,pathlib,math,collections
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[1];errors=[]
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def path(r):ns,p=r.split(':',1);return R/'assets'/ns/p
resources=read(R/'assets/mtr/mtr_custom_resources.json');vehicles=resources['vehicles'];assert len(vehicles)==8
ids=[v['id'] for v in vehicles];assert len(ids)==len(set(ids))
cache={};facts={}
for p in (R/'assets/c919/models').glob('*.obj'):
 vertices=[];groups=set();faces=0;uv=[];normals=0
 for line in p.open(encoding='utf8'):
  a=line.split()
  if not a:continue
  if a[0]=='v':vertices.append(tuple(map(float,a[1:])))
  elif a[0]=='vt':uv.append(tuple(map(float,a[1:])))
  elif a[0]=='vn':normals+=1
  elif a[0]=='g':groups.update(a[1:])
  elif a[0]=='f':
   faces+=1;assert len(a)==4
   for x in a[1:]:
    vi,ti,ni=map(int,x.split('/'));assert vi>0 and ti>0 and ni>0
  elif a[0]=='mtllib':assert (p.parent/a[1]).is_file()
 assert vertices and uv and faces
 assert all(math.isfinite(c) for v in vertices+uv for c in v)
 assert all(-.001<=c<=1.001 for v in uv for c in v)
 lo=[min(v[i] for v in vertices) for i in range(3)];hi=[max(v[i] for v in vertices) for i in range(3)];cache[p]=groups
 facts[p.name]={'vertices':len(vertices),'triangles':faces,'groups':sorted(groups),'bounds_obj_y_up':{'min':lo,'max':hi}}
for v in vehicles:
 assert v['transportMode']=='AIRPLANE' and v['length']==38.9 and v['width']==3.96
 for m in v['models']:
  for k in ['modelResource','textureResource','modelPropertiesResource','positionDefinitionsResource']:assert path(m[k]).is_file(),m[k]
  texture=Image.open(path(m['textureResource']));texture.verify();props=read(path(m['modelPropertiesResource']));positions=read(path(m['positionDefinitionsResource']));posnames={p['name'] for p in positions['positionDefinitions']}
  modelpath=path(m['modelResource']);groups=cache.get(modelpath)
  if not groups:
   bm=read(modelpath);groups={o['name'] for o in bm['outliner']}
  for part in props['parts']:
   assert set(part['names'])<=groups,(v['id'],set(part['names'])-groups)
   assert set(part['positionDefinitions'])<=posnames
for k in ['cea','cca','csn','comac','comac_white','comac_express','csn_gba','yangtze']:
 im=Image.open(R/'assets/c919/models'/(k+'.png'));assert im.size==(4096,4096)
mcmeta=read(R/'pack.mcmeta');assert mcmeta['pack']['pack_format']==22
span=facts['c919.obj']['bounds_obj_y_up'];size=[span['max'][i]-span['min'][i] for i in range(3)]
assert abs(size[0]-35.8)<.01 and abs(size[1]-11.95)<.01 and abs(size[2]-38.9)<.01,size
report={'status':'PASS','scope':'Static asset and resource-reference validation; not an in-game test','vehicles':len(vehicles),'external_schemes':8,'cabin_palette_combinations':8,'body_dimensions_measured_m':dict(span=size[0],height=size[1],length=size[2]),'models':facts}
(R/'source/validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps({k:v for k,v in report.items() if k!='models'},ensure_ascii=False))
