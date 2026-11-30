"""Blender backface-culling regression checks and interior/engine previews."""
import bpy,json,pathlib,math,ast
from mathutils import Vector
from mathutils.bvhtree import BVHTree
R=pathlib.Path(__file__).resolve().parents[1]
scene=bpy.context.scene
tree=ast.parse((R/'tools/build_c919.py').read_text(encoding='utf8'))
profile=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='profile' for t in n.targets))
def shape(st):
 for a,b in zip(profile,profile[1:]):
  if a[0]<=st<=b[0]:
   t=(st-a[0])/(b[0]-a[0]);return [a[i]+(b[i]-a[i])*t for i in [1,2,3]]
 return profile[-1][1:]
root_checks={};root_inner_checks={}
for o in scene.objects:
 if o.type!='MESH' or not o.name.startswith(('Swept wing','Horizontal stabilizer','Vertical stabilizer')):continue
 ratios=[];inner_ratios=[]
 for vert in list(o.data.vertices)[:52]:
  p=o.matrix_world@vert.co;rx,rz,cz=shape(p.y+19.45);ratios.append((p.x/rx)**2+((p.z-cz)/rz)**2)
  inner_ratios.append((p.x/(rx*.967))**2+(((p.z-4.15)/.967+4.15-cz)/rz)**2)
 root_checks[o.name]=max(ratios)
 root_inner_checks[o.name]=min(inner_ratios)
assert root_checks and max(root_checks.values())<1,root_checks
assert min(root_inner_checks.values())>1,root_inner_checks
envelope=[o for o in scene.objects if o.type=='MESH' and (o.name=='Cabin sidewalls' or ' inner panel' in o.name)]
def front_hit(obs,origin,direction):
 origin=Vector(origin);direction=Vector(direction).normalized();verts=[];tris=[]
 for o in obs:
  m=o.data;m.calc_loop_triangles();M=o.matrix_world
  for t in m.loop_triangles:
   p=[M@m.vertices[i].co for i in t.vertices]
   if (p[1]-p[0]).cross(p[2]-p[0]).dot(direction)>=-1e-10:continue
   start=len(verts);verts.extend(p);tris.append((start,start+1,start+2))
 if not tris:return None
 pos,normal,index,dist=BVHTree.FromPolygons(verts,tris,all_triangles=True).ray_cast(origin,direction,45)
 return None if pos is None else round(dist,5)
results={}
for name,st,d in [('nose',4.4,(0,-1,0)),('tail',32.6,(0,1,0))]:
 results[name]=front_hit(envelope,(0,st-19.45,5.5),d)
for st,label in [(5.15,'front'),(31.55,'aft')]:
 for side in [-1,1]:results[label+'_door_'+str(side)]=front_hit(envelope,(0,st-19.45,4.5),(side,0,0))
for side in [-1,1]:
 obs=[o for o in scene.objects if o.type=='MESH' and o.name.startswith('Open nacelle') and sum(v.co.x for v in o.data.vertices)/len(o.data.vertices)*side>0]
 for k in range(12):
  # Offset the samples from exact mesh edges to avoid a floating-point BVH
  # miss at the shared seam of two triangles.
  t=k*math.tau/12+.137;rad=Vector((math.cos(t),0,math.sin(t)));centre=Vector((side*6.13,14-19.45,2.30))
  results['nacelle_outer_%s_%s'%(side,k)]=front_hit(obs,centre+rad*3,-rad)
  results['nacelle_inner_%s_%s'%(side,k)]=front_hit(obs,centre,rad)
assert all(v is not None for v in results.values()),results
(R/'source/visibility_checks.json').write_text(json.dumps({'status':'PASS','scope':'Front-facing triangle rays and hidden root attachment checks; not an in-game retest','rays':results,'root_envelope_ratio_max':root_checks,'root_inner_shell_ratio_min':root_inner_checks},indent=2),encoding='utf8')
for m in bpy.data.materials:m.use_backface_culling=True
cam=scene.camera;cam.data.type='PERSP';cam.data.lens=23;cam.data.clip_start=.03
scene.render.resolution_x=1000;scene.render.resolution_y=700
views=[('nose',(0,7.3-19.45,5.3),(0,2-19.45,5.2)),('tail',(0,29-19.45,5.3),(0,35-19.45,5.3)),('door',(0,5.15-19.45,4.6),(2,5.15-19.45,4.6)),('engine_front',(9,-12,2.4),(6.13,-5.3,2.27)),('engine_rear',(8.6,1,2.5),(6.13,-5.1,2.27)),('engine_other_side',(-1,-5.5,2.6),(6.13,-5.5,2.3)),('tail_root',(3.4,19.5,6.7),(0,16.5,5.65))]
for name,pos,target in views:
 if name=='engine_other_side':pos=(-3.5,-8.5,1.2);target=(6.13,-5.3,2.27)
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.filepath=str(R/'previews'/('visibility_'+name+'.png'));bpy.ops.render.render(write_still=True)
print('Visibility regression PASS:',len(results),'front-facing rays')
