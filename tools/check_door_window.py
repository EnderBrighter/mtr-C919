"""Blender geometry checks; never a shader compatibility certification."""
import bpy, json, pathlib, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree

R = pathlib.Path(__file__).resolve().parents[1]
scene = bpy.context.scene
samples_by_end = {end:json.loads((R/('source/door_motion_samples_'+end+'.json')).read_text(encoding='utf-8-sig')) for end in ['front','aft']}

def bvh(objects, delta=Vector((0,0,0))):
    vertices=[];faces=[]
    for obj in objects:
        obj.data.calc_loop_triangles()
        start=len(vertices)
        vertices.extend(obj.matrix_world@v.co+delta for v in obj.data.vertices)
        faces.extend(tuple(start+i for i in t.vertices) for t in obj.data.loop_triangles)
    return BVHTree.FromPolygons(vertices,faces,all_triangles=True)

bins=[o for o in scene.objects if 'overhead bin' in o.name.lower() and o.type=='MESH']
results=[]
if bins:
    obstacles=bvh(bins)
    for side in ['left','right']:
        sign=-1 if side=='left' else 1
        for end in ['front','aft']:
            group='door_'+side+'_'+end
            doors=[o for o in scene.objects if o.get('mtr_group')==group]
            assert doors
            panel=next(o for o in doors if o.name==group+' inner panel')
            surface=bvh([panel])
            seams=[o for o in doors if o.name.startswith('Cabin door inner seam')]
            assert seams
            for seam in seams:
                for vertex in seam.data.vertices:
                    hit,normal,index,distance=surface.find_nearest(seam.matrix_world@vertex.co)
                    assert hit is not None and distance<.009,(group,seam.name,distance)
            samples=samples_by_end[end]
            for time,x,z in samples:
                assert x>=0 and z<=0
                overlaps=bvh(doors,Vector((sign*x,z,0))).overlap(obstacles)
                assert not overlaps,(group,time,len(overlaps))
            results.append({'door':group,'samples':len(samples),'bin_triangle_intersections':0})

vehicles=json.loads((R/'assets/mtr/mtr_custom_resources.json').read_text(encoding='utf8'))['vehicles']
assert len(vehicles)==8
for vehicle in vehicles:
 model=next(m for m in vehicle['models'] if m['modelResource'].endswith('/c919.obj'))
 namespace,path=model['modelPropertiesResource'].split(':',1)
 properties=json.loads((R/'assets'/namespace/path).read_text(encoding='utf8'))
 doors=[p for p in properties['parts'] if p['names'][0].startswith('door_')]
 assert len(doors)==4
 for door in doors:
  assert abs(door['doorXMultiplier']-(-8.27 if '_left_' in door['names'][0] else 8.27))<1e-8
  assert abs(door['doorZMultiplier']-(-14.08 if '_front' in door['names'][0] else -15.68))<1e-8
  assert door['doorAnimationType']=='PLUG_SLOW'

bezels=[o for o in scene.objects if o.name.startswith('Rounded cabin window bezel') and 'back face' not in o.name]
assert len(bezels)==86
for obj in bezels:
    assert len(obj.data.polygons)==24*4*3
    obj.data.calc_loop_triangles()
    for tri in obj.data.loop_triangles:
        p=[obj.matrix_world@obj.data.vertices[i].co for i in tri.vertices]
        normal=(p[1]-p[0]).cross(p[2]-p[0]).normalized()
        assert all(math.isfinite(v) for v in normal)
        assert abs(normal.x)>.5
report={'status':'PASS','scope':'Geometry only; Derivative II Preview Verification 16 in-game retest pending; other shaders unverified',
        'door_sweep':results,'window_bezels':len(bezels),'quads_per_bezel':288,
        'full_aircraft_linkage_simulation':False,'all_shaders_compatible':False}
kind=scene.get('c919_cabin_type','cea164')
report['cabin']=kind
(R/('source/door_window_checks_'+kind+'.json')).write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report))
