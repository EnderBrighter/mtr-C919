"""Both-side close views for the six remaining livery/cabin combinations."""
import bpy
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1]
groups={'cea164':['cea','comac_white','comac_express'],'cca158':['cca'],'csn164':['csn'],'test':['comac']}
for kind,keys in groups.items():
 bpy.ops.wm.open_mainfile(filepath=str(R/'source'/('C919.blend' if kind=='cea164' else f'C919_{kind}.blend')))
 s=bpy.context.scene;cam=s.camera
 node=next(n for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE')
 for key in keys:
  node.image=bpy.data.images.load(str(R/f'assets/c919/models/{key}.png'),check_existing=False)
  views=[(f'c919_{key}',(-42,-48,27),(0,0,3),55,1600,1050)]
  if key=='comac_white':views.append(('registration_comac_white',(60,10,5.3),(0,10,5.3),7,1400,550))
  for side in [1,-1]:
   suffix='left' if side==1 else 'right'
   views.append((f'titles_{key}_{suffix}',(side*60,-8.4,5),(0,-8.4,4.9),22,2200,650))
   if key=='cca':views.append((f'titles_cca_aft_{suffix}',(side*60,1,5),(0,1,4.9),14,1800,650))
  for name,loc,target,scale,w,h in views:
   cam.data.type='ORTHO';cam.data.ortho_scale=scale;cam.location=loc
   cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
   s.render.resolution_x=w;s.render.resolution_y=h
   s.render.filepath=str(R/f'previews/{name}.png');bpy.ops.render.render(write_still=True)
