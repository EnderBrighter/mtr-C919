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
scene.render.resolution_x=1200;scene.render.resolution_y=800;scene.render.resolution_percentage=100
cam=scene.camera;cam.data.type='PERSP';cam.data.lens=52
# Flat shading intentionally exposes geometry as derivative-normal shaders do.
for obj in scene.objects:
 if obj.type=='MESH':
  for polygon in obj.data.polygons:polygon.use_smooth=False
cam.location=(9,-16,5.8);target=Vector((1.8,-11,4.5));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
scene.render.filepath=str(R/'previews/window_flat_geometry_review.png');bpy.ops.render.render(write_still=True)
cam.location=(0,-12.5,4.8);target=Vector((1.8,-14.3,4.65));cam.data.lens=24
cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
scene.render.filepath=str(R/'previews/door_closed_alignment_review.png');bpy.ops.render.render(write_still=True)
for obj in scene.objects:
 group=obj.get('mtr_group','')
 if group.startswith('door_'):
  sign=-1 if '_left_' in group else 1
  obj.location.x+=sign*.52;obj.location.y-=.88 if '_front' in group else .98
cam.location=(0,-12.5,4.8);target=Vector((1.8,-14.3,4.65));cam.data.lens=24
cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
scene.render.filepath=str(R/'previews/door_outward_review.png');bpy.ops.render.render(write_still=True)
