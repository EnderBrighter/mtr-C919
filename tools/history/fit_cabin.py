from pathlib import Path
p=Path('tools/build_c919.py');s=p.read_text(encoding='utf8')
a=s.index('# Recalculate normals')
s=s[:a]+'''# Fit furniture to the pressure-shell envelope, including tapered forward/aft ends.
bpy.context.view_layer.update()
for o in objects:
 if o.get('mtr_group')=='interior' and o.name!='Cabin sidewalls':
  M=o.matrix_world.copy();I=M.inverted()
  for vert in o.data.vertices:
   pt=M@vert.co;station=pt.y+19.45;rx,rz,cz=shape(station);rz-=.055;rx-=.055
   pt.z=max(cz-rz+.002,min(cz+rz-.002,pt.z));limit=rx*math.sqrt(max(0,1-((pt.z-cz)/rz)**2))
   pt.x=max(-limit,min(limit,pt.x));vert.co=I@pt
''' + s[a:]
s=s.replace("for o in objects:\n bm=bmesh.new();", "for o in objects:\n if o.name=='Cabin sidewalls':continue\n bm=bmesh.new();")
s=s.replace("for loc,power,size in [", "for station in [10,14,18,22,26,30]:\n bpy.ops.object.light_add(type='AREA',location=(0,station-19.45,5.60));l=bpy.context.object;l.data.energy=32;l.data.size=1.5\nfor loc,power,size in [")
p.write_text(s,encoding='utf8')
