"""Adjust only existing rear lavatory assemblies; preserve all other geometry."""
import bpy,pathlib,ast,json,hashlib
R=pathlib.Path(__file__).resolve().parents[1];A=R/'assets/c919/models'
source=(R/'tools/build_c919.py').read_text(encoding='utf8')
exporter=next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='export_obj')
exec(compile(ast.Module(body=[exporter],type_ignores=[]),str(R/'tools/build_c919.py'),'exec'))

def fingerprint(o):
 return hashlib.sha256(repr((list(o.matrix_world),[tuple(v.co) for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])).encode()).hexdigest()

reports=[]
for kind in ['cea164','cca158','csn164','test']:
 path=R/'source'/('C919.blend' if kind=='cea164' else 'C919_'+kind+'.blend')
 bpy.ops.wm.open_mainfile(filepath=str(path));scene=bpy.context.scene;bpy.context.view_layer.update()
 before={o.name:fingerprint(o) for o in scene.objects if o.type=='MESH'}
 moved=[]
 if kind!='test':
  for side in ['L','R']:
   prefix='Rear lavatory '+side
   delta=30.25-19.45-bpy.data.objects[prefix].location.y
   assembly=[o for o in scene.objects if o.name==prefix or o.name.startswith(prefix+' ')]
   assert len(assembly)==3,(prefix,[o.name for o in assembly])
   for o in assembly:o.location.y+=delta;moved.append(o.name)
 bpy.context.view_layer.update()
 for o in scene.objects:
  if o.type=='MESH' and o.name not in moved:assert fingerprint(o)==before[o.name],o.name
 scene['c919_aft_entry_revision']='Rear lavatory assemblies at station 30.25; rear vestibule clear'
 note=bpy.data.texts.get('README')
 if note:note.clear();note.write((R/'README.md').read_text(encoding='utf8'))
 if moved:
  bpy.ops.wm.save_as_mainfile(filepath=str(path))
  selected=[o for o in scene.objects if o.type=='MESH' and o.get('mtr_group') in ['interior','cabin_lights']]
  stats=export_obj('cabin_'+kind+'.obj',selected)
 else:stats={'note':'Test cabin already clear; source and OBJ retained'}
 exec(compile((R/'tools/check_entry_clearance.py').read_text(encoding='utf8'),'check_entry_clearance.py','exec'))
 reports.append(dict(cabin=kind,moved=moved,export=stats))
(R/'source/aft_entry_revision.json').write_text(json.dumps(reports,indent=2),encoding='utf8')
print('AFT ENTRY FIX PASS',reports)
