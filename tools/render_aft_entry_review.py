"""Render the actual cabin mesh from an open rear doorway; never save poses."""
import bpy,pathlib,sys
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1]
phase=sys.argv[sys.argv.index('--')+1]
kinds=['cea164'] if phase=='before' else ['cea164','cca158','csn164','test']
for kind in kinds:
 path=R/'source'/('C919.blend' if kind=='cea164' else 'C919_'+kind+'.blend')
 if phase=='before' and path.with_suffix('.blend1').exists():path=path.with_suffix('.blend1')
 bpy.ops.wm.open_mainfile(filepath=str(path));scene=bpy.context.scene
 for o in scene.objects:
  group=o.get('mtr_group','')
  if group.startswith('door_'):
   side=-1 if '_left_' in group else 1
   o.location.x+=side*.52;o.location.y-=.98 if '_aft' in group else .88
  if o.type=='MESH':
   for material in o.data.materials:
    if material:material.use_backface_culling=True
 cam=scene.camera;cam.data.type='PERSP';cam.data.lens=22;cam.data.clip_start=.03
 cam.location=(-1.70,31.55-19.45,5.02)
 target=Vector((0,31.55-19.45,4.85));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 scene.render.resolution_x=1100;scene.render.resolution_y=800;scene.render.resolution_percentage=100
 scene.render.filepath=str(R/'previews'/('aft_entry_'+kind+'_'+phase+'.png'))
 bpy.ops.render.render(write_still=True)
