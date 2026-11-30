"""Check closed skin edges and front-facing visibility from inside the wall."""
import bpy,json,pathlib,collections
from mathutils import Vector
from mathutils.bvhtree import BVHTree
R=pathlib.Path(__file__).resolve().parents[1];scene=bpy.context.scene

def coordinate(p):return tuple(round(v,6) for v in p)

def check_closed(objects):
 edges=collections.Counter()
 for obj in objects:
  for face in obj.data.polygons:
   points=[coordinate(obj.matrix_world@obj.data.vertices[i].co) for i in face.vertices]
   for a,b in zip(points,points[1:]+points[:1]):edges[tuple(sorted((a,b)))]+=1
 bad=[edge for edge,count in edges.items() if count!=2]
 assert not bad,([o.name for o in objects],len(bad),bad[:2])
 return len(edges)

def check_back(original):
 back=bpy.data.objects[original.name+' back face']
 assert len(original.data.polygons)==len(back.data.polygons)
 lookup={tuple(sorted(coordinate(original.data.vertices[i].co) for i in face.vertices)):face.normal.copy() for face in original.data.polygons}
 for face in back.data.polygons:
  key=tuple(sorted(coordinate(back.data.vertices[i].co) for i in face.vertices))
  assert face.normal.dot(lookup[key])<-.99,(original.name,face.index)
 return back

def front_hit(objects,origin,direction):
 vertices=[];faces=[]
 for obj in objects:
  obj.data.calc_loop_triangles()
  for tri in obj.data.loop_triangles:
   p=[obj.matrix_world@obj.data.vertices[i].co for i in tri.vertices]
   if (p[1]-p[0]).cross(p[2]-p[0]).dot(direction)>=-1e-12:continue
   first=len(vertices);vertices.extend(p);faces.append((first,first+1,first+2))
 hit,normal,index,distance=BVHTree.FromPolygons(vertices,faces,all_triangles=True).ray_cast(origin,direction,50)
 assert hit is not None,(tuple(origin),tuple(direction))
 return distance

reports=[]
for group in ['door_left_front','door_right_front','door_left_aft','door_right_aft','fuselage']:
 if group=='fuselage':names=['Fuselage shell','Cabin sidewalls','Fuselage opening rims']
 else:names=[group,group+' inner panel','Door thickness '+group]
 original=[bpy.data.objects[name] for name in names]
 edge_count=check_closed(original)
 visible=original+[check_back(obj) for obj in original]
 outer=original[0]
 # Face centres map linearly between these two skins, giving an origin strictly
 # in the thickness rather than on a polygon edge or in the cabin.
 targets=[(1.9,15-19.45,4.0),(-1.9,15-19.45,4.0),(0,15-19.45,6.2)] if group=='fuselage' else [(0,(-14.3 if 'front' in group else 12.1),4.3)]
 distances=[]
 for target in targets:
  face=min(outer.data.polygons,key=lambda f:(f.center-Vector(target)).length)
  p=face.center.copy();inner=Vector((p.x*.967,p.y,(p.z-4.15)*.967+4.15))
  origin=(p+inner)/2
  distances.extend(front_hit(visible,origin,Vector(d)) for d in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
 assert all(d>1e-5 for d in distances)
 reports.append({'part':group,'closed_edges':edge_count,'rays_from_thickness':len(distances),'nearest_hit_m':min(distances)})

kind=scene.get('c919_cabin_type','cea164')
report={'status':'PASS','cabin':kind,'scope':'Geometric edge closure and front-facing rays; in-game retest pending','parts':reports}
(R/('source/shell_thickness_checks_'+kind+'.json')).write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report))
