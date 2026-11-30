import bpy,pathlib
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1];bpy.ops.wm.open_mainfile(filepath=str(R/'source/C919.blend'));scene=bpy.context.scene;node=next(n for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE');cam=scene.camera
scene.render.resolution_x=1600;scene.render.resolution_y=540;cam.data.type='ORTHO';cam.data.ortho_scale=10.2
for key in ['csn','csn_gba']:
 node.image=bpy.data.images.load(str(R/'assets/c919/models'/(key+'.png')),check_existing=False)
 for side in [-1,1]:
  cam.location=(side*40,-8.6,5.35);cam.rotation_euler=(Vector((0,-8.6,4.9))-cam.location).to_track_quat('-Z','Y').to_euler();scene.camera=cam;scene.render.filepath=str(R/'previews'/('title_'+key+('_right' if side<0 else '_left')+'.png'));bpy.ops.render.render(write_still=True)
