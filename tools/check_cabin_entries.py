"""Run geometric regression on each saved cabin and its exported OBJ."""
import bpy,pathlib,collections
R=pathlib.Path(__file__).resolve().parents[1]
for kind in ['cea164','cca158','csn164','test']:
 p=R/'source'/('C919.blend' if kind=='cea164' else 'C919_'+kind+'.blend')
 bpy.ops.wm.open_mainfile(filepath=str(p));bpy.context.view_layer.update()
 for check in ['check_geometry.py','check_entry_clearance.py']:
  exec(compile((R/'tools'/check).read_text(encoding='utf8'),check,'exec'))
 expected=collections.Counter()
 for o in bpy.context.scene.objects:
  if o.type=='MESH' and o.get('mtr_group') in ['interior','cabin_lights']:
   for v in o.data.vertices:
    p=o.matrix_world@v.co;expected[tuple(float('%.6f'%a) for a in (p.x,p.z,-p.y))]+=1
 actual=collections.Counter(tuple(map(float,line.split()[1:])) for line in (R/'assets/c919/models'/('cabin_'+kind+'.obj')).open(encoding='utf8') if line.startswith('v '))
 assert actual==expected,('Source/OBJ mismatch',kind)
 print('SOURCE / EXPORTED OBJ VERTEX MATCH PASS',kind,sum(actual.values()))
