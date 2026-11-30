"""Render current texture assets, including lettering and mascot close views."""
import bpy
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(R/'source/C919.blend'))
s=bpy.context.scene
node=next(n for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE')
cam=s.camera
for key in ['yangtze','csn_gba']:
 node.image=bpy.data.images.load(str(R/f'assets/c919/models/{key}.png'),check_existing=False)
 views=[('c919_'+key,(-42,-48,27),(0,0,3),55,1600,1050),
        ('lettering_'+key,(60,-9,5.0),(0,-9,4.65),21,1800,600)]
 if key=='csn_gba':
  views.append(('mascots_csn_gba',(60,9,4),(0,9,3.8),13,1800,700))
  views.append(('lettering_csn_gba_reverse',(-60,-9,5),(0,-9,4.65),21,2400,800))
  views.append(('rear_waves_low_csn_gba',(36,8,1.8),(0,8,3.4),16,1800,800))
  views.append(('rear_waves_low_reverse_csn_gba',(-36,8,1.8),(0,8,3.4),16,1800,800))
 for name,loc,target,scale,w,h in views:
  cam.data.type='ORTHO';cam.data.ortho_scale=scale;cam.location=loc
  cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
  s.render.resolution_x=w;s.render.resolution_y=h
  s.render.filepath=str(R/f'previews/{name}.png');bpy.ops.render.render(write_still=True)
