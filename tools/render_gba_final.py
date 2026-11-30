import bpy,pathlib
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(R/'source/C919.blend'));scene=bpy.context.scene
node=next(n for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE')
node.image=bpy.data.images.load(str(R/'assets/c919/models/csn_gba.png'),check_existing=False)
cam=scene.camera;cam.data.type='ORTHO';cam.location=(-42,-48,27);cam.rotation_euler=(Vector((0,0,3))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=55
scene.render.resolution_x=1600;scene.render.resolution_y=1050
scene.render.filepath=str(R/'previews/c919_csn_gba.png');bpy.ops.render.render(write_still=True)
