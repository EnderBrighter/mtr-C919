import bpy,pathlib,sys
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1]
groups={'cea164':['cea','comac_white','comac_express','yangtze'],'cca158':['cca'],'csn164':['csn','csn_gba'],'test':['comac']}
selected=set(sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else None
for kind,keys in groups.items():
 if selected:keys=[k for k in keys if k in selected]
 if not keys:continue
 path=R/'source'/('C919.blend' if kind=='cea164' else 'C919_'+kind+'.blend');bpy.ops.wm.open_mainfile(filepath=str(path));scene=bpy.context.scene
 node=next(n for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE')
 for m in bpy.data.materials:
  m.use_backface_culling=True
  if m.use_nodes:
   tex=next((n for n in m.node_tree.nodes if n.type=='TEX_IMAGE'),None);bs=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
   if tex and bs:m.node_tree.links.new(tex.outputs['Alpha'],bs.inputs['Alpha']);m.blend_method='HASHED'
 cam=scene.camera;cam.data.type='ORTHO';cam.data.ortho_scale=43;cam.location=(60,0,4.8);cam.rotation_euler=(Vector((0,0,4.8))-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.resolution_x=1440;scene.render.resolution_y=700
 for key in keys:
  node.image=bpy.data.images.load(str(R/'assets/c919/models'/(key+'.png')),check_existing=False)
  for sign,label in [(1,'side'),(-1,'reverse')]:
   cam.location=(sign*60,0,4.8);cam.rotation_euler=(Vector((0,0,4.8))-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.filepath=str(R/'previews'/('compare_'+label+'_'+key+'.png'));bpy.ops.render.render(write_still=True)
print('Rendered nine combinations with their corresponding cabin scenes')
