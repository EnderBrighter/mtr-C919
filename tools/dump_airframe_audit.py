"""Dump authoring coordinates after dependency-graph update for drawing audit."""
import bpy,json,pathlib
R=pathlib.Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(R/'source/C919.blend'))
bpy.context.view_layer.update()
parts=[]
prefixes=('Fuselage shell','Wing body belly','Swept wing','Horizontal stabilizer','Vertical stabilizer','Open nacelle','Tyre','Wheel hub','Oleo','APU outlet')
for o in bpy.context.scene.objects:
 if o.type!='MESH' or not o.name.startswith(prefixes) or 'back face' in o.name:continue
 vs=[list(o.matrix_world@v.co) for v in o.data.vertices]
 parts.append(dict(name=o.name,vertices=vs,faces=[list(p.vertices) for p in o.data.polygons]))
(R/'source/airframe_audit_mesh.json').write_text(json.dumps(parts),encoding='utf8')
print('Dumped',len(parts),'components')
