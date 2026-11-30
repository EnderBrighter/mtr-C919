"""Compare source world vertices with the exported OBJ, plus manual dimensions."""
import bpy,json,pathlib,collections,math
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1];bpy.context.view_layer.update()
def canonical(p):return tuple(float('%.6f'%v) for v in p)
source=collections.Counter()
for o in bpy.context.scene.objects:
 if o.type=='MESH' and o.get('mtr_group') not in [None,'interior','cabin_lights']:
  for v in o.data.vertices:
   p=o.matrix_world@v.co;source[canonical((p.x,p.z,-p.y))]+=1
exported=collections.Counter()
for line in (R/'assets/c919/models/c919.obj').open(encoding='utf8'):
 if line.startswith('v '):exported[tuple(map(float,line.split()[1:]))]+=1
assert source==exported,('Source world vertices differ from runtime OBJ',sum((source-exported).values()),sum((exported-source).values()))
tyres=[o for o in bpy.context.scene.objects if o.name.startswith('Tyre')]
assert len(tyres)==6
wheels=[]
for o in tyres:
 pts=[o.matrix_world@v.co for v in o.data.vertices];lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)]
 main=abs(o['gear_axis_x_m'])>1;rad=.5842 if main else .381;width=.4318 if main else .22352
 assert abs(hi[0]-lo[0]-width)<1e-5 and abs(hi[2]-lo[2]-2*rad)<1e-5
 assert abs(lo[2])<1e-5
 centre=(lo[0]+hi[0])/2;spacing=.9271 if main else .5
 assert abs(abs(centre-o['gear_axis_x_m'])-spacing/2)<1e-5
 assert abs((lo[1]+hi[1])/2+19.45-o['gear_station_m'])<1e-5
 wheels.append(dict(name=o.name,centre_x_m=centre,station_m=o['gear_station_m'],width_m=hi[0]-lo[0],diameter_m=hi[2]-lo[2],pair_spacing_m=spacing))
assert abs(max(w['centre_x_m']+w['width_m']/2 for w in wheels)-min(w['centre_x_m']-w['width_m']/2 for w in wheels)-8.9789)<1e-5
engine=[o for o in bpy.context.scene.objects if o.name.startswith('Open nacelle') and 'back face' not in o.name]
clearance=min((o.matrix_world@v.co).z for o in engine for v in o.data.vertices)
assert abs(clearance-.70)<1e-5
roof=max((bpy.data.objects['Fuselage shell'].matrix_world@v.co).z for v in bpy.data.objects['Fuselage shell'].data.vertices)
assert abs(roof-5.966)<.01
for key in ['auto','cabin','collision']:
 config=json.loads((R/'assets/c919/properties'/(key+'.json')).read_text());assert config['modelYOffset']==0
positions=json.loads((R/'assets/c919/properties/positions.json').read_text());assert positions['positionDefinitions']==[{'name':'main','positions':[{}]}]
vehicles=json.loads((R/'assets/mtr/mtr_custom_resources.json').read_text(encoding='utf8'))['vehicles']
assert all(abs(v['bogie1Position']+14.17)<1e-6 and abs(v['bogie2Position']+.7015)<1e-6 for v in vehicles)
report=dict(status='PASS',scope='Source world vertices versus actual runtime OBJ; static nominal planning datum, not in-game acceptance',source_vertices=sum(source.values()),obj_vertices=sum(exported.values()),source_to_obj='(X,Y,Z) -> (X,Z,-Y), metres; no translation',modelYOffset=0,nose_to_nose_gear_m=5.28,wheelbase_m=13.4685,main_strut_track_m=7.62,overall_tyre_width_m=8.9789,engine_clearance_m=clearance,fuselage_roof_m=roof,wheels=wheels)
(R/'source/airframe_coordinate_checks.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(json.dumps(report,ensure_ascii=False))
