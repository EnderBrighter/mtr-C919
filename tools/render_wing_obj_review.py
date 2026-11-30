"""Render the exported runtime OBJ with back-face culling, above and below."""
import bpy,pathlib,math,sys
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(R/'source/C919.blend'));scene=bpy.context.scene
for o in list(scene.objects):
 if o.type=='MESH' and o.get('mtr_group') not in ['interior','cabin_lights']:o.hide_render=True
material=next(m for m in bpy.data.materials if m.use_nodes and any(n.type=='TEX_IMAGE' for n in m.node_tree.nodes))
material.use_backface_culling=True;material.blend_method='HASHED'
node=next(n for n in material.node_tree.nodes if n.type=='TEX_IMAGE')
bs=next(n for n in material.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
material.node_tree.links.new(node.outputs['Alpha'],bs.inputs['Alpha'])
verts=[];tex=[];normals=[];polygons=[];looptex=[];loopnormals=[]
for line in (R/'assets/c919/models/c919.obj').open(encoding='utf8'):
 p=line.split()
 if not p:continue
 if p[0]=='v':x,y,z=map(float,p[1:]);verts.append((x,-z,y))
 elif p[0]=='vt':tex.append(tuple(map(float,p[1:])))
 elif p[0]=='vn':x,y,z=map(float,p[1:]);normals.append((x,-z,y))
 elif p[0]=='f':
  inds=[tuple(int(v)-1 for v in q.split('/')) for q in p[1:]]
  polygons.append(tuple(q[0] for q in inds));looptex.extend(tex[q[1]] for q in inds);loopnormals.extend(normals[q[2]] for q in inds)
m=bpy.data.meshes.new('Actual runtime OBJ triangles');m.from_pydata(verts,[],polygons);m.update()
uv=m.uv_layers.new()
for loop,value in zip(uv.data,looptex):loop.uv=value
for p in m.polygons:p.use_smooth=True
m.use_auto_smooth=True;m.normals_split_custom_set(loopnormals)
obj=bpy.data.objects.new('Runtime OBJ, unchanged triangle order and UV',m);scene.collection.objects.link(obj);m.materials.append(material)
bpy.ops.object.light_add(type='AREA',location=(0,0,-12));lamp=bpy.context.object;lamp.data.energy=2500;lamp.data.size=24;lamp.rotation_euler=(Vector((0,0,3))-lamp.location).to_track_quat('-Z','Y').to_euler()
cam=scene.camera;cam.data.type='ORTHO';scene.render.resolution_x=1500;scene.render.resolution_y=1100
for key in ([] if '--gear-only' in sys.argv else ['cea'] if '--only-cea' in sys.argv else ['cea','cca']):
 node.image=bpy.data.images.load(str(R/'assets/c919/models'/(key+'.png')),check_existing=False)
 for name,pos,target,scale,roll in [
  ('wing_markings_'+key,(0,0,70),(0,0,3),42,math.pi),
  ('wing_markings_'+key+'_below',(0,0,-60),(0,0,3),42,0),
  ('wing_markings_'+key+'_detail',((12.25 if key=='cea' else -10.1),1.0,18),((12.25 if key=='cea' else -10.1),1.0,3.6),8.3,math.pi)]:
  cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.rotation_euler.z+=roll;cam.data.ortho_scale=scale
  scene.render.filepath=str(R/'previews'/(name+'.png'));bpy.ops.render.render(write_still=True)
if '--only-cea' not in sys.argv:
 cam.data.type='PERSP';cam.data.lens=40;cam.location=(9,4.5,1.15);cam.rotation_euler=(Vector((3.81,-.7015,1.1))-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.filepath=str(R/'previews/gear_corrected.png');bpy.ops.render.render(write_still=True)
print('Runtime OBJ above/below/detail and corrected gear renders completed with backface culling.')
