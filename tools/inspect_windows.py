import bpy,pathlib,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
R=pathlib.Path(__file__).resolve().parents[1];scene=bpy.context.scene
panes=bpy.data.objects['Cabin glass'];assert len(panes.data.polygons)==86*24
reveals=[o for o in scene.objects if o.name.startswith('Cabin window reveal')]
assert len(reveals)==172
verts=[];tri=[]
for o in reveals:
 o.data.calc_loop_triangles()
 for t in o.data.loop_triangles:
  base=len(verts);verts.extend([o.matrix_world@o.data.vertices[i].co for i in t.vertices]);tri.append((base,base+1,base+2))
bvh=BVHTree.FromPolygons(verts,tri,all_triangles=True);checks=[]
for side in [-1,1]:
 for st in [6.56,15.52,30.08]:
  for dy,dz in [(.14,.20),(-.14,.20),(.14,-.20),(-.14,-.20)]:
   centres=[v.co for v in list(panes.data.vertices)[24::25] if v.co.x*side>0]
   centre=min(centres,key=lambda v:abs(v.y+19.45-st))
   origin=Vector((side*1.4,st+dy-19.45,centre.z+dz));p,n,i,d=bvh.ray_cast(origin,Vector((side,0,0)),.8)
   assert p is not None,(side,st,dy,dz)
   checks.append(d)
assert len([o for o in scene.objects if o.name.startswith('Cabin door inner handle')])==4
assert bpy.data.objects.get('Cockpit bulkhead')
(R/'source/window_geometry_checks.json').write_text(json.dumps({'status':'PASS','oval_window_count':86,'frame_corner_rays':len(checks),'door_inner_handles':4,'cockpit_partition':True,'scope':'Mesh and group checks; no in-game transparency acceptance'},indent=2),encoding='utf8')
for mat in bpy.data.materials:
 mat.use_backface_culling=True
 if mat.use_nodes:
  bs=next((n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None);tex=next((n for n in mat.node_tree.nodes if n.type=='TEX_IMAGE'),None)
  if bs and tex:mat.node_tree.links.new(tex.outputs['Alpha'],bs.inputs['Alpha']);mat.blend_method='HASHED'
cam=scene.camera;cam.data.type='PERSP';cam.data.lens=25;cam.data.clip_start=.03;scene.render.resolution_x=1100;scene.render.resolution_y=750
for name,pos,target in [('window_inside',(1.25,6.56-19.45,4.48),(2.4,6.56-19.45,4.48)),('door_inside',(0,5.15-19.45,4.6),(2,5.15-19.45,4.6)),('cockpit_partition',(0,5.8-19.45,5.35),(0,3.8-19.45,5.35))]:
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.filepath=str(R/'previews'/(name+'.png'));bpy.ops.render.render(write_still=True)
for mat in bpy.data.materials:
 if mat.use_nodes:
  for node in mat.node_tree.nodes:
   if node.type=='TEX_IMAGE':node.image=bpy.data.images.load(str(R/'assets/c919/models/cca.png'),check_existing=False)
cam.data.type='ORTHO';cam.data.ortho_scale=1.8;cam.location=(20,6.2-19.45,5.13);cam.rotation_euler=(Vector((0,6.2-19.45,5.13))-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.filepath=str(R/'previews/flag_corrected.png');bpy.ops.render.render(write_still=True)
print('Window reveal corner rays PASS:',len(checks))
