"""Shared metre-based orthographic projection for documented upper-wing paint.

Coordinates: Blender X lateral, -Y nose, Z up. No local-chord normalization.
The two atlas slots use the same physical scale for every vertex/character.
"""
import math

ATLAS=4096;WIDTH=1800;HEIGHT=600
U_MIN=-15.0;U_MAX=8.0;V_MIN=-4.0;V_MAX=4.0
CENTRE_SPAN=12.25
# Mid-chord sweep and dihedral fitted between the existing 6.1 m and 16.8 m
# sections. This is a projection frame, not an asserted factory paint dimension.
SWEEP=(22.1605-17.855)/(16.8-6.1)
DIHEDRAL=(4.547-3.3765)/(16.8-6.1)
CENTRE_STATION=20.3259;CENTRE_HEIGHT=4.0387

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(a):
 length=math.sqrt(dot(a,a));return tuple(x/length for x in a)
def frame(side):
 u=norm((side,SWEEP,DIHEDRAL))
 v=norm(tuple(a-u[1]*b for a,b in zip((0,1,0),u)))
 return (side*CENTRE_SPAN,CENTRE_STATION-19.45,CENTRE_HEIGHT),u,v
def project(side,p):
 origin,u,v=frame(side);delta=tuple(a-b for a,b in zip(p,origin))
 return dot(delta,u),dot(delta,v)
def atlas_uv(side,p):
 u,v=project(side,p);offset=2800 if side>0 else 3400
 return ((u-U_MIN)/(U_MAX-U_MIN)*(WIDTH-1)/ATLAS,
         1-(offset+(v-V_MIN)/(V_MAX-V_MIN)*(HEIGHT-1))/ATLAS)
def atlas_pixel(side,u,v):
 return ((u-U_MIN)/(U_MAX-U_MIN)*(WIDTH-1),
         (2800 if side>0 else 3400)+(v-V_MIN)/(V_MAX-V_MIN)*(HEIGHT-1))

def title_layout(key,side):
 if key=='cea':return ('B-919A' if side<0 else '中國東方航空',0.0,0.0,.80)
 if key=='cca' and side<0:
  # The Air China reference places the number further inboard.
  u,v=project(side,(side*10.1,19.907-19.45,3.806))
  return ('B-919X',u,v,.80)
 return ('',0.0,0.0,.80)
