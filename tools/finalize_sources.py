import bpy,pathlib,sys,json
from mathutils import Vector
def render_preview():
 if '--pack-only' not in sys.argv:bpy.ops.render.render(write_still=True)
R=pathlib.Path(__file__).resolve().parents[1];kind=sys.argv[sys.argv.index('--')+1];src=R/'source'/('C919.blend' if kind=='cea164' else 'C919_'+kind+'.blend');bpy.ops.wm.open_mainfile(filepath=str(src))
scene=bpy.context.scene;node=next(n for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE')
keys=['cea','cca','csn','comac','comac_white','comac_express','csn_gba','yangtze'];imgs={k:bpy.data.images.load(str(R/'assets/c919/models'/(k+'.png')),check_existing=False) for k in keys};theme={'cea164':'cea','cca158':'cca','csn164':'csn','test':'comac'}[kind];node.image=imgs[theme]
# Group the editable scene so exterior, cabin, gear and preview can be inspected separately.
for obj in list(bpy.data.objects):
 group=obj.get('mtr_group','Preview only');col=bpy.data.collections.get(group) or bpy.data.collections.new(group)
 if col.name not in scene.collection.children:scene.collection.children.link(col)
 for old in list(obj.users_collection):old.objects.unlink(obj)
 col.objects.link(obj)
cam=scene.camera;cam.data.type='ORTHO';cam.location=(-42,-48,27);cam.rotation_euler=(Vector((0,0,3))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=55
if kind=='cea164':
 for key in keys:
  node.image=imgs[key];scene.render.filepath=str(R/'previews'/('c919_'+key+'.png'));render_preview()
node.image=imgs[theme]
cabin_cam=bpy.data.objects.get('Cabin inspection camera')
if not cabin_cam:
 cabin_cam=cam.copy();cabin_cam.data=cam.data.copy();cabin_cam.name='Cabin inspection camera';bpy.data.collections['Preview only'].objects.link(cabin_cam)
cabin_cam.data.type='PERSP';cabin_cam.data.lens=22;cabin_cam.data.clip_start=.05;cabin_cam.location=(0,9.7,5.05);cabin_cam.rotation_euler=(Vector((0,-9,4.87))-cabin_cam.location).to_track_quat('-Z','Y').to_euler();scene.camera=cabin_cam
scene.render.filepath=str(R/'previews'/('c919_cabin_'+kind+'.png'));render_preview()
scene.camera=cam
# Remove stale unused image copies; pack the final atlases for a portable authoring file.
for im in list(bpy.data.images):
 if im not in imgs.values():
  im.use_fake_user=False
  if im.users==0:bpy.data.images.remove(im)
for im in imgs.values():im.use_fake_user=True;im.pack()
txt=bpy.data.texts.get('README') or bpy.data.texts.new('README');txt.clear();txt.write((R/'README.md').read_text(encoding='utf8'))
scene['c919_cabin_type']=kind;scene['c919_status']='Authored pack; in-game acceptance pending';bpy.ops.wm.save_as_mainfile(filepath=str(src));print('Finalized',src)
