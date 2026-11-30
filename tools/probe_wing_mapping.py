import bpy,json
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='source/C919.blend')
for name in ['Swept wing 1','Swept wing -1']:
 o=bpy.data.objects[name];m=o.data
 for upper in [True,False]:
  ok,p,n,i=o.ray_cast(Vector((12 if name.endswith(' 1') else -12,1.2,20 if upper else -5)),Vector((0,0,-1 if upper else 1)))
  face=m.polygons[i];uv=[tuple(m.uv_layers.active.data[l].uv) for l in face.loop_indices]
  print('PROBE',name,upper,ok,tuple(p),tuple(n),'face',i,'centre',tuple(face.center),'avgz',sum(m.vertices[v].co.z for v in face.vertices)/len(face.vertices),'uv',uv)
