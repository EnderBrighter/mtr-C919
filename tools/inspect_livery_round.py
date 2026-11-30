import bpy,pathlib
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1];scene=bpy.context.scene;cam=scene.camera
node=next(n for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE')
scene.render.resolution_x=1300;scene.render.resolution_y=760;cam.data.type='ORTHO'
for key,name,pos,target,scale in [('csn','csn_belt',(50,-1,5),(0,-1,4.2),43),('comac','stencil_tail_right',(25,15.0,9),(0,15.0,8.5),10.5),('comac','stencil_tail_left',(-25,15.0,9),(0,15.0,8.5),10.5)]:
 node.image=bpy.data.images.load(str(R/'assets/c919/models'/(key+'.png')),check_existing=False)
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;scene.render.filepath=str(R/'previews'/(name+'.png'));bpy.ops.render.render(write_still=True)
print('Rendered waistline and both stencil sides')
