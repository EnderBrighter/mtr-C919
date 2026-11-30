"""Show real open-door underfloor and cockpit-side deck geometry."""
import bpy,pathlib,sys
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1];phase=sys.argv[sys.argv.index('--')+1]
for kind in (['csn164'] if '--gba' in sys.argv else ['cea164'] if phase=='before' else ['cea164','cca158','csn164','test']):
    path=R/'source'/('C919.blend' if kind=='cea164' else 'C919_'+kind+'.blend')
    if phase=='before':path=path.with_suffix('.blend1')
    bpy.ops.wm.open_mainfile(filepath=str(path));scene=bpy.context.scene
    if '--gba' in sys.argv:
        atlas=next(im for im in bpy.data.images if pathlib.Path(im.filepath).name=='csn_gba.png')
        for material in bpy.data.materials:
            if material.use_nodes:
                for node in material.node_tree.nodes:
                    if node.type=='TEX_IMAGE':node.image=atlas
    for o in scene.objects:
        group=o.get('mtr_group','')
        if group.startswith('door_'):
            o.location.x+=(-1 if '_left_' in group else 1)*.52;o.location.y-=.98 if '_aft' in group else .88
        if o.type=='MESH':
            for m in o.data.materials:
                if m:m.use_backface_culling=True
    cam=scene.camera;cam.data.type='PERSP';cam.data.clip_start=.03
    scene.render.resolution_x=1000;scene.render.resolution_y=700;scene.render.resolution_percentage=100
    for view,location,target,lens in [('threshold',(5.3,5.15-19.45,3.19),(0,5.15-19.45,3.45),38),('nose_floor',(0,4.15-19.45,5.10),(.5,4.6-19.45,3.3),22)]:
        cam.location=location;cam.data.lens=lens;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
        suffix='_gba' if '--gba' in sys.argv else ''
        scene.render.filepath=str(R/'previews'/('floor_'+kind+'_'+view+'_'+phase+suffix+'.png'));bpy.ops.render.render(write_still=True)
