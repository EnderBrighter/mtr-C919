"""Check exported OBJ face culling and physical UV scale, not just source scenes."""
from pathlib import Path
import json,math,sys
from wing_marking_layout import *
R=Path(__file__).resolve().parents[1]
vertices=[];uvs=[];faces=[];group=''
for line in (R/'assets/c919/models/c919.obj').open(encoding='utf8'):
 p=line.split()
 if not p:continue
 if p[0]=='v':vertices.append(tuple(map(float,p[1:])))
 elif p[0]=='vt':uvs.append(tuple(map(float,p[1:])))
 elif p[0]=='g':group=p[1]
 elif p[0]=='f' and group=='exterior':
  pairs=[tuple(int(i)-1 for i in x.split('/')) for x in p[1:]]
  faces.append(([vertices[x[0]] for x in pairs],[uvs[x[1]] for x in pairs]))

def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def length(a):return math.sqrt(dot(a,a))
def normal(points):return cross(sub(points[1],points[0]),sub(points[2],points[0]))
def marked(uv):
 px,py=uv[0]*4096,(1-uv[1])*4096
 return -.01<=px<=1800 and (2799.99<=py<=3400.01 or 3399.99<=py<=4000.01)

def intersects_letter_area(poly):
 # Clip the triangle, rather than testing its bounding box. Long swept
 # triangles at the leading edge can have overlapping bounding boxes while
 # never entering the lettering footprint.
 for axis,bound,greater in [(0,-4,True),(0,3,False),(1,-.42,True),(1,.42,False)]:
  if not poly:return False
  result=[]
  for a,b in zip(poly,poly[1:]+poly[:1]):
   ia=a[axis]>=bound if greater else a[axis]<=bound
   ib=b[axis]>=bound if greater else b[axis]<=bound
   if ia:result.append(a)
   if ia!=ib:
    t=(bound-a[axis])/(b[axis]-a[axis]);result.append(tuple(a[k]+t*(b[k]-a[k]) for k in [0,1]))
  poly=result
 return len(poly)>=3

mapped=[];errors=[];scales=[];hidden_root_fold_triangles=0
for points,tex in faces:
 if not all(marked(u) for u in tex):continue
 n=normal(points)
 if length(n)<1e-10:continue
 # The first section is deliberately buried in the fuselage and follows its
 # curved envelope; triangulating its non-planar quads can fold a hidden corner.
 # No lettering is in that root interval. Exposed upper skins must face up.
 if n[1]<=0:
  assert min(abs(p[0]) for p in points)<4.4,('Exposed upper surface faces down',points,n)
  hidden_root_fold_triangles+=1
 side=1 if sum(p[0] for p in points)>0 else -1
 physical=[(p[0],-p[2],p[1]) for p in points]
 for point,t in zip(physical,tex):
  expected=atlas_uv(side,point);errors.append(max(abs(a-b) for a,b in zip(expected,t)))
  assert errors[-1]<2e-7,(point,expected,t)
 coordinates=[project(side,p) for p in physical]
 # Only inspect scale where the documented inscription footprints fall.
 if intersects_letter_area(coordinates):
  for a,b in [(0,1),(1,2),(2,0)]:
   dist=length(sub(physical[a],physical[b]))
   if dist>.01:scales.append(math.dist(coordinates[a],coordinates[b])/dist)
 mapped.append((points,tex))
assert len(mapped)>300,len(mapped)
assert scales and min(scales)>.98 and max(scales)<1.00001,(min(scales),max(scales))

sections=[(6.1,15.794,4.122,3.3765),(11.8,18.751,2.668,3.989),(16.8,21.363,1.595,4.547)]
def station(span):
 for a,b in zip(sections,sections[1:]):
  if a[0]<=span<=b[0]:
   f=(span-a[0])/(b[0]-a[0]);return a[1]+f*(b[1]-a[1])+(a[2]+f*(b[2]-a[2]))*.50+.004
 raise ValueError(span)
def vertical_hits(x,z):
 hits=[]
 for points,tex in faces:
  a,b,c=points;v0=(b[0]-a[0],b[2]-a[2]);v1=(c[0]-a[0],c[2]-a[2]);v2=(x-a[0],z-a[2]);det=v0[0]*v1[1]-v1[0]*v0[1]
  if abs(det)<1e-12:continue
  u=(v2[0]*v1[1]-v1[0]*v2[1])/det;v=(v0[0]*v2[1]-v2[0]*v0[1])/det
  if min(u,v,1-u-v)<-1e-8:continue
  n=normal(points);hits.append((a[1]+u*(b[1]-a[1])+v*(c[1]-a[1]),n,all(marked(q) for q in tex)))
 return sorted(hits,key=lambda h:h[0])
rays=[]
for side in [-1,1]:
 for span in [9.0,10.1,11.8,12.25,13.5,15.0]:
  span+=.003;hits=vertical_hits(side*span,19.45-station(span));assert len(hits)>=2,(side,span,hits)
  bottom,top=hits[0],hits[-1]
  assert top[1][1]>0 and top[2],('Upper face missing/outward winding wrong',side,span,top)
  assert bottom[1][1]<0 and not bottom[2],('Underside mapped/culling wrong',side,span,bottom)
  rays.append({'side':side,'span_m':span,'top_marking_surface':True,'underside_marking_surface':False,'upper_normal_y':top[1][1]/length(top[1]),'lower_normal_y':bottom[1][1]/length(bottom[1])})
report={'status':'PASS','scope':'Actual exported OBJ: exposed upper/lower front faces and constant metre UV projection; not an in-game retest','upper_triangles':len(mapped),'hidden_root_fold_triangles_without_lettering':hidden_root_fold_triangles,'uv_error_max':max(errors),'physical_projection_scale_min':min(scales),'physical_projection_scale_max':max(scales),'documented_glyph_height_m':.8,'rays':rays,'missing_surfaces':'Unreferenced wing markings remain blank'}
(R/'source/wing_marking_checks.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in report.items() if k!='rays'},ensure_ascii=False))
