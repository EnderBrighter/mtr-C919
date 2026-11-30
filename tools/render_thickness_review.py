"""Offline review only, with backface culling enabled as in the runtime."""
import bpy,pathlib
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1];scene=bpy.context.scene
for material in bpy.data.materials:
 material.use_backface_culling=True
 if material.use_nodes:
  bs=next((n for n in material.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
  tex=next((n for n in material.node_tree.nodes if n.type=='TEX_IMAGE'),None)
  if bs and tex:
   material.node_tree.links.new(tex.outputs['Alpha'],bs.inputs['Alpha']);material.blend_method='HASHED'
scene.render.resolution_x=1100;scene.render.resolution_y=800;scene.render.resolution_percentage=100
scene.eevee.taa_render_samples=32
cam=scene.camera;cam.data.type='PERSP';cam.data.clip_start=.001;cam.data.lens=40
for obj in scene.objects:
 group=obj.get('mtr_group','')
 if group.startswith('door_'):
  sign=-1 if '_left_' in group else 1
  obj.location.x+=sign*.52;obj.location.y-=.88 if '_front' in group else .98
cam.location=(3.7,-17.3,5.5);target=Vector((2.15,-15.1,4.4))
cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
scene.render.filepath=str(R/'previews/door_edge_thickness_review.png');bpy.ops.render.render(write_still=True)
cam.location=(0,-12.5,4.85);target=Vector((1.8,-14.3,5.1));cam.data.lens=30
cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
scene.render.filepath=str(R/'previews/door_jamb_thickness_review.png');bpy.ops.render.render(write_still=True)
