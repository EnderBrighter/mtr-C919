import bpy, json, pathlib, ast, math
R=pathlib.Path(__file__).resolve().parents[1]
source=(R/'tools/build_c919.py').read_text(encoding='utf-8-sig');tree=ast.parse(source)
profile=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='profile' for t in n.targets))
def shape(st):
 for a,b in zip(profile,profile[1:]):
  if a[0]<=st<=b[0]:
   t=(st-a[0])/(b[0]-a[0]);return [a[i]+(b[i]-a[i])*t for i in [1,2,3]]
 return profile[-1][1:]
checks={'furniture_vertices_outside_shell':0,'furniture_samples_outside_shell':0,'bins':0,'seat_backs':0,'max_backrest_height':0,'checked_vertices':0}
for o in bpy.data.objects:
 if o.get('mtr_group') not in ['interior','cabin_lights'] or o.name.startswith(('Cabin sidewalls','Cabin window reveal','Cockpit bulkhead','Fuselage opening rims')):continue
 o.data.calc_loop_triangles();M=o.matrix_world
 if o.name.startswith('Curved overhead bin'):
  checks['bins']+=1
  points=[M@v.co for v in o.data.vertices];lo=min(p.y+19.45 for p in points);hi=max(p.y+19.45 for p in points)
  assert all(hi<=a-.02 or lo>=b+.02 for a,b in [(4.65,5.65),(31.05,32.05)]),('Bin overlaps door station',o.name,lo,hi)
 if 'backrest' in o.name:
  checks['seat_backs']+=1;checks['max_backrest_height']=max(checks['max_backrest_height'],max((M@v.co).z for v in o.data.vertices))
 def outside(p):
  rx,rz,cz=shape(p.y+19.45);return (p.x/rx)**2+((p.z-cz)/rz)**2>1.00001
 for v in o.data.vertices:
  checks['checked_vertices']+=1
  if outside(M@v.co):checks['furniture_vertices_outside_shell']+=1
 for t in o.data.loop_triangles:
  pts=[M@o.data.vertices[i].co for i in t.vertices]
  for p in [(pts[0]+pts[1]+pts[2])/3,(pts[0]+pts[1])/2,(pts[1]+pts[2])/2,(pts[0]+pts[2])/2]:
   if outside(p):checks['furniture_samples_outside_shell']+=1
kind=bpy.context.scene.get('c919_cabin_type','cea164')
checks['cabin']=kind
(R/('source/geometry_checks_'+kind+'.json')).write_text(json.dumps(checks,indent=2),encoding='utf8');print(checks)
assert checks['seat_backs']==(0 if kind=='test' else 158 if kind=='cca158' else 164) and checks['bins']==(0 if kind=='test' else 26)
assert checks['max_backrest_height']<4.9
assert checks['furniture_vertices_outside_shell']==0 and checks['furniture_samples_outside_shell']==0
