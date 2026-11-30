"""Remap only painted door-outline texels on a fixed sill; do not edit atlases."""
import json,math,pathlib
from mathutils import Vector

def clean_sill_polygons(polygon,side_name):
    layout=json.loads((pathlib.Path(__file__).resolve().parents[1]/'source/door_boundary_layout.json').read_text(encoding='utf8'))
    side=0 if side_name=='right' else 1
    lines=[]
    for a,b in layout['door_'+side_name+'_front']:
        lines.append((Vector((a[0]/38.9*4096,side*700+(6.3-a[1])/4.6*700)),Vector((b[0]/38.9*4096,side*700+(6.3-b[1])/4.6*700))))
    def distance(p):
        best=1e10
        for a,b in lines:
            delta=b-a;t=max(0,min(1,(p-a).dot(delta)/max(delta.length_squared,1e-12)))
            best=min(best,(p-(a+delta*t)).length)
        return best
    def clip(poly,axis,bound,keep_low):
        out=[]
        for a,b in zip(poly,poly[1:]+poly[:1]):
            ina=a[1][axis]<=bound+1e-12 if keep_low else a[1][axis]>=bound-1e-12
            inb=b[1][axis]<=bound+1e-12 if keep_low else b[1][axis]>=bound-1e-12
            if ina:out.append(a)
            if ina!=inb:
                t=(bound-a[1][axis])/(b[1][axis]-a[1][axis]);out.append(tuple(x.lerp(y,t) for x,y in zip(a,b)))
        return out
    # Use the original UVs away from the two-pixel painted perimeter. Tiny cells
    # covering that perimeter sample the closest clean texel instead. This also
    # preserves the GBA multicolour livery, which cannot use a white swatch.
    lo=[math.floor(min(v[1][i] for v in polygon)*4096) for i in range(2)]
    hi=[math.floor(max(v[1][i] for v in polygon)*4096) for i in range(2)]
    for x in range(lo[0],hi[0]+1):
        for y in range(lo[1],hi[1]+1):
            poly=polygon
            for axis,bound,low in [(0,x/4096,False),(0,(x+1)/4096,True),(1,y/4096,False),(1,(y+1)/4096,True)]:
                poly=clip(poly,axis,bound,low)
                if len(poly)<3:break
            if len(poly)<3:continue
            centre=Vector((x+.5,4096-y-.5))
            if distance(centre)<3:
                candidates=[Vector((centre.x+dx,centre.y+dy)) for dx in range(-6,7) for dy in range(-6,7) if distance(Vector((centre.x+dx,centre.y+dy)))>=3.5]
                assert candidates,('No clean UV neighbour',tuple(centre))
                clean=min(candidates,key=lambda p:(p-centre).length_squared)
                uv=Vector((clean.x/4096,1-clean.y/4096));poly=[(p,uv,n) for p,u,n in poly]
            yield poly
