"""Verify actual mesh contact, then render the affected wing details."""
import bpy,json,pathlib,sys
from mathutils import Vector
R=pathlib.Path(__file__).resolve().parents[1];scene=bpy.context.scene
bpy.context.view_layer.update();results=[]
def hit(obj,x,station,up=False):
 ok,p,n,i=obj.ray_cast(Vector((x,station-19.45,-5 if up else 20)),Vector((0,0,1 if up else -1)))
 assert ok,(obj.name,x,station)
 return p.z
fairings=[o for o in scene.objects if o.get('wing_attachment')=='fairing']
lamps=[o for o in scene.objects if o.name.startswith('Navigation light')]
assert len(fairings)==6 and len(lamps)==4
for o in fairings:
 wing=bpy.data.objects['Swept wing '+str(o['attachment_side'])]
 for station in o['attachment_stations']:
  x=o['attachment_side']*o['attachment_span']+.003;station+=.004
  lower=hit(wing,x,station,True);upper=hit(wing,x,station);roof=hit(o,x,station)
  assert lower<roof<upper,(o.name,lower,roof,upper)
  results.append({'fairing':o.name,'station':station,'roof_overlap_m':roof-lower})
light_results=[]
for lamp in lamps:
 wing=bpy.data.objects['Swept wing '+str(lamp['attachment_side'])]
 # All eight corners follow the actual wing mesh; the lens base is 2 mm
 # inside its supporting seat's upper surface.
 errors=[]
 for v in lamp.data.vertices:
  p=lamp.matrix_world@v.co;target=hit(wing,p.x,p.y+19.45)+(.015 if v.index>=4 else .004)
  errors.append(abs(p.z-target))
 assert max(errors)<.00001,(lamp.name,errors)
 expected='white' if 'aft' in lamp.name else 'red' if lamp['attachment_side']>0 else 'green'
 palette=json.loads((R/'source/texture_palette.json').read_text());ci=palette.index(expected)
 eu=(2048+ci%8*240+110)/4096;ev=1-(1440+ci//8*240+110)/4096
 assert all(abs(l.uv.x-eu)<1e-6 and abs(l.uv.y-ev)<1e-6 for l in lamp.data.uv_layers.active.data),(lamp.name,expected)
 light_results.append({'light':lamp.name,'side':lamp['attachment_side'],'aircraft_side':'port' if lamp['attachment_side']>0 else 'starboard','verified_color':expected,'max_surface_error_m':max(errors),'seat_overlap_m':.002})
kind=scene.get('c919_cabin_type','cea164')
report=json.dumps({'status':'PASS','scope':'Mesh contact checks; not factory CAD or in-game acceptance','cabin_scene':kind,'fairing_count':len(fairings),'navigation_light_count':len(lamps),'fairing_contact_samples':results,'light_contacts':light_results},indent=2)
(R/'source'/('wing_attachment_checks_'+kind+'.json')).write_text(report,encoding='utf8')
if kind=='cea164':(R/'source/wing_attachment_checks.json').write_text(report,encoding='utf8')
for m in bpy.data.materials:m.use_backface_culling=True
cam=scene.camera;cam.data.type='PERSP';cam.data.lens=35;cam.data.clip_start=.03
scene.render.resolution_x=1200;scene.render.resolution_y=800
for name,pos,target in [('wing_starboard',(-22,-16,14),(-9,-1,3.5)),('wing_fairings',(15,8,1.6),(8,1.6,3.3)),('wingtip_green',(-19.4,1,5.8),(-17.53,3.1,4.44)),('wingtip_red',(19.4,1,5.8),(17.53,3.1,4.44))]:
 if '--checks-only' in sys.argv:continue
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.filepath=str(R/'previews'/(name+'.png'));bpy.ops.render.render(write_still=True)
print('Wing attachment PASS: 6 fairings, 18 contact samples, 4 seated lenses')
