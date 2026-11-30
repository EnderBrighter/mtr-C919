"""Check closed floors and front sills with backface-culling-aware rays."""
import bpy,pathlib,json,collections,sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
R=pathlib.Path(__file__).resolve().parents[1]

def closed(obj):
    edges=collections.Counter()
    for f in obj.data.polygons:
        for a,b in zip(f.vertices,list(f.vertices[1:])+[f.vertices[0]]):edges[tuple(sorted((a,b)))]+=1
    bad=[e for e,n in edges.items() if n!=2]
    assert not bad,(obj.name,'Open/nonmanifold edges',len(bad))
    return len(edges)

def ray(objects,origin,direction,length=50):
    vertices=[];triangles=[];direction=Vector(direction)
    for obj in objects:
        obj.data.calc_loop_triangles()
        for tri in obj.data.loop_triangles:
            pts=[obj.matrix_world@obj.data.vertices[i].co for i in tri.vertices]
            if (pts[1]-pts[0]).cross(pts[2]-pts[0]).dot(direction)>=-1e-10:continue
            first=len(vertices);vertices.extend(pts);triangles.append((first,first+1,first+2))
    if not triangles:return None
    return BVHTree.FromPolygons(vertices,triangles,all_triangles=True).ray_cast(Vector(origin),direction,length)[0]

before='--before' in sys.argv
reports=[]
for kind in (['cea164'] if before else ['cea164','cca158','csn164','test']):
    path=R/'source'/('C919.blend' if kind=='cea164' else 'C919_'+kind+'.blend')
    if before:path=path.with_suffix('.blend1')
    bpy.ops.wm.open_mainfile(filepath=str(path));bpy.context.view_layer.update()
    floor=[o for o in bpy.context.scene.objects if o.name.startswith('Segmented cabin floor')]
    sills=[o for o in bpy.context.scene.objects if o.name.startswith('Fixed doorway sill ')]
    if before:
        missing=ray(floor,(0,4.1-19.45,4.5),(0,0,-1)) is None
        assert missing,'Expected original cockpit-side floor gap'
        reports.append({'cabin':kind,'original_missing_floor_reproduced':True});continue
    # Paint finishes are surface decals, backed by the closed opaque sill.
    closure={o.name:closed(o) for o in floor+sills if not o.name.endswith(' back face') and ' finish' not in o.name}
    count=0
    for st in [2.5,3,3.8,4.1,4.5,4.7,5.2,6,15,31.5,33.5]:
        for x in [-.5,0,.5]:
            hit=ray(floor,(x,st-19.45,5),(0,0,-1));assert hit is not None and abs(hit.z-3.45)<1e-4,(kind,st,x,hit);count+=1
    for direction in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]:
        assert ray(floor,(0,5.15-19.45,3.37),direction) is not None,(kind,direction);count+=1
    for side in [-1,1]:
        for st in [4.8,5.15,5.5]:
            assert ray(sills,(side*3,st-19.45,3.23),(-side,0,0)) is not None,(kind,st,side);count+=1
    for st,direction in [(2.401,(0,-1,0)),(33.799,(0,1,0))]:
        assert ray(floor,(0,st-19.45,3.37),direction) is not None,(kind,st);count+=1
    reports.append({'cabin':kind,'closed_meshes':closure,'culling_aware_rays':count,'status':'PASS'})
report={'status':'PASS','scope':'Closed edges and front-facing geometric rays; not in-game acceptance','cabins':reports}
(R/'source'/('floor_gap_before.json' if before else 'floor_closure_checks.json')).write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report))
