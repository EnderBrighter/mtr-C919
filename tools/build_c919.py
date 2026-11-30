# Blender 3.0 background authoring. All geometry is original, in metres.
import bpy,bmesh,math,json,pathlib,sys,uuid
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from wing_marking_layout import atlas_uv as wing_atlas_uv
R=pathlib.Path(__file__).resolve().parents[1]; A=R/'assets/c919/models'
CABIN=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'cea164'
THEME={'cea164':'cea','cca158':'cca','csn164':'csn','test':'comac'}[CABIN]
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
image=bpy.data.images.load(str(A/(THEME+'.png')))
mat=bpy.data.materials.new('C919 atlas');mat.use_nodes=True
bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Roughness'].default_value=.38
tex=mat.node_tree.nodes.new('ShaderNodeTexImage');tex.image=image;mat.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
palette=json.loads((R/'source/texture_palette.json').read_text());objects=[]
def sw(n):
 i=palette.index(n);return ((2048+i%8*240+110)/4096,1-(1440+i//8*240+110)/4096)
def datum_correction(station):
 # COMAC 02-02 nominal static drawing datum. The old model mixed its roof
 # height with independently entered gear/wing coordinates.
 stations=[(0,0),(5.8,.27),(24,.27),(26,.22),(28.5,.1265),(30.5,.0405),(32.5,.038),(34.5,.077),(36.5,.128),(38,.231),(38.9,.305)]
 for a,b in zip(stations,stations[1:]):
  if a[0]<=station<=b[0]:return a[1]+(b[1]-a[1])*(station-a[0])/(b[0]-a[0])
 return stations[0][1] if station<0 else stations[-1][1]

def uvbody(v,side):
 # Retain the paint's relationship to the shell/window row when correcting the
 # geometric datum; never stretch the artwork to compensate for a moved mesh.
 height=v[2]+datum_correction(v[1]+19.45)
 return ((v[1]+19.45)/38.9,1-(side*700+(6.3-height)/4.6*700)/4096)
def mesh(name,vs,fs,color='white',uv=None,smooth=False,group='exterior'):
 m=bpy.data.meshes.new(name);m.from_pydata(vs,[],fs);m.update();o=bpy.data.objects.new(name,m);scene.collection.objects.link(o);m.materials.append(mat);o['mtr_group']=group
 layer=m.uv_layers.new()
 for p in m.polygons:
  p.use_smooth=smooth
  for li in p.loop_indices:
   v=m.vertices[m.loops[li].vertex_index].co;layer.data[li].uv=uv(v,p) if uv else sw(color)
 objects.append(o);return o
def box(name,c,s,color='white',group='exterior'):
 x,y,z=(0,0,0);a,b,h=[i/2 for i in s];v=[(x+i*a,y+j*b,z+k*h) for i,j,k in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]]
 o=mesh(name,v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],color,group=group);o.location=c;return o
def rod(name,a,b,r,color='metal',n=12,group='exterior'):
 a,b=Vector(a),Vector(b);d=(b-a).normalized();u=d.cross(Vector((0,0,1)))
 if u.length<.1:u=d.cross(Vector((0,1,0)))
 u.normalize();v=d.cross(u);vs=[tuple(c+r*(u*math.cos(t*math.tau/n)+v*math.sin(t*math.tau/n))) for c in [a,b] for t in range(n)];fs=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)];return mesh(name,vs,fs,color,smooth=True,group=group)
def loft(name,sections,color='white',n=64,uv=None,group='exterior'):
 vs=[(cx+rx*math.cos(t*math.tau/n),y,cz+rz*math.sin(t*math.tau/n)) for y,cx,cz,rx,rz in sections for t in range(n)]
 fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(sections)-1) for i in range(n)]
 fs+=[tuple(range(n-1,-1,-1)),tuple((len(sections)-1)*n+i for i in range(n))];return mesh(name,vs,fs,color,uv,True,group)
# Fuselage cross sections calibrated to COMAC 02-02. Nose is station zero.
profile=[(0,.012,.018,3.15),(.25,.31,.37,3.21836),(.75,.67,.72,3.34509),(1.5,1.03,1.10,3.50017),(2.4,1.37,1.51,3.65828),(3.4,1.66,1.88,3.82172),(4.5,1.88,2.04,3.89052),(5.8,1.98,2.08,3.88),(24.0,1.98,2.08,3.88),(26.0,1.98,2.03,3.93),(28.5,1.98,1.9425,4.0235),(30.5,1.87,1.7475,4.1895),(32.5,1.61,1.482,4.362),(34.5,1.20,1.173,4.553),(36.5,.68,.799,4.762),(38.0,.25,.457,4.889),(38.9,.015,.225,4.945)]
def shape(s):
 for a,b in zip(profile,profile[1:]):
  if a[0]<=s<=b[0]:
   t=(s-a[0])/(b[0]-a[0]);return tuple(a[i]+(b[i]-a[i])*t for i in [1,2,3])
 return profile[-1][1:]
window_starts=[6.4+i*.56 for i in range(43)]
# Include exact cut boundaries for cabin windows and door apertures.
stations=sorted(set([round(i*38.9/150,5) for i in range(151)]+[p[0] for p in profile]+[v for s in window_starts for v in [s,s+.32]]+[4.65,5.65,31.05,32.05]))
angles=sorted(set([i*math.tau/64 for i in range(64)]+[.16,.42,math.pi-.42,math.pi-.16,2*math.pi-.35,math.pi+.35]))
n=len(angles);vs=[]
for s in stations:
 rx,rz,cz=shape(s)
 for t in angles:vs.append((rx*math.cos(t),s-19.45,cz+rz*math.sin(t)))
fs=[];interior=[];glassv=[];glassf=[];doorfaces={side+'_'+end:[] for side in ['door_left','door_right'] for end in ['front','aft']}
for j in range(len(stations)-1):
 s=(stations[j]+stations[j+1])/2
 for i,t in enumerate(angles):
  t2=angles[(i+1)%n] if i+1<n else math.tau;tm=(t+t2)/2
  f=(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n)
  iswindow=any(w<s<w+.32 for w in window_starts) and (.16<tm<.42 or math.pi-.42<tm<math.pi-.16)
  isdoor=(4.65<s<5.65 or 31.05<s<32.05) and (-.35<tm<.72 or math.tau-.35<tm or math.pi-.72<tm<math.pi+.35)
  if isdoor:
   doorfaces[('door_right' if math.cos(tm)>0 else 'door_left')+('_front' if s<10 else '_aft')].append(f)
  elif iswindow:
   # Leave real openings: blue glass is a separate translucent render group.
   glassf.append(tuple(range(len(glassv),len(glassv)+4)));glassv.extend([vs[k] for k in f])
  else:fs.append(f)
body=mesh('Fuselage shell',vs,fs,uv=lambda v,p:uvbody(v,0 if p.center.x>0 else 1),smooth=True)
for name,faces in doorfaces.items():mesh(name,vs,faces,uv=lambda v,p:uvbody(v,0 if p.center.x>0 else 1),smooth=True,group=name)
if CABIN=='cea164':
 layout={}
 for name,faces in doorfaces.items():
  edge_counts={}
  for face in faces:
   for a,b in zip(face,face[1:]+face[:1]):
    key=tuple(sorted((a,b)));edge_counts[key]=edge_counts.get(key,0)+1
  edges=[edge for edge,count in edge_counts.items() if count==1];used={i for edge in edges for i in edge}
  cy=sum([min(vs[i][1] for i in used),max(vs[i][1] for i in used)])/2
  cz=sum([min(vs[i][2] for i in used),max(vs[i][2] for i in used)])/2
  # Painted lines stay just inside the moving mesh's perimeter.
  def paintpoint(i):
   x,y,z=vs[i];y=cy+(y-cy)*.98;z=cz+(z-cz)*.98;st=y+19.45
   return [st,z+datum_correction(st)]
  layout[name]=[[paintpoint(a),paintpoint(b)] for a,b in edges]
 (R/'source/door_boundary_layout.json').write_text(json.dumps(layout,indent=2),encoding='utf8')
glassv=[];glassf=[]
# Inside shell reverses normals and leaves the same openings.
iv=[(x*.967,y,(z-4.15)*.967+4.15) for x,y,z in vs]
def shell_rims(name,faces,group):
 # Join the two skins along every actual boundary: door edges, door jambs,
 # window cutouts, nose and tail. Reversed faces alone do not close an edge.
 edges={}
 for face in faces:
  for a,b in zip(face,face[1:]+face[:1]):
   key=tuple(sorted((a,b)));edges[key]=edges.get(key,0)+1
 rimv=[];rimf=[]
 for (a,b),count in edges.items():
  if count!=1:continue
  first=len(rimv);rimv.extend([vs[a],vs[b],iv[b],iv[a]])
  rimf.append(tuple(range(first,first+4)))
 return mesh(name,rimv,rimf,'cream',group=group)
# Continue the inward-facing lining through the nose and tail, not just the cabin.
mesh('Cabin sidewalls',iv,[tuple(reversed(f)) for f in fs],'cream',group='interior',smooth=True)
shell_rims('Fuselage opening rims',fs,'interior')
for name,faces in doorfaces.items():
 # The inner panel shares its outer door's animation group, leaving an open doorway
 # when the door moves. Never close the aperture with a fixed cabin-wall patch.
 mesh(name+' inner panel',iv,[tuple(reversed(f)) for f in faces],'cream',smooth=True,group=name)
 shell_rims('Door thickness '+name,faces,name)
# Each window has a round-ended bezel; centres and pitch share the shell cuts.
for st in window_starts:
 for side in [-1,1]:
  vv=[];ff=[];N=24
  for outer in [True,False]:
   for k in range(N):
    a=k*math.tau/N;dy=.188*math.copysign(abs(math.cos(a))**(1/6),math.cos(a)) if outer else .148*math.cos(a);dz=.31*math.copysign(abs(math.sin(a))**(1/6),math.sin(a)) if outer else .255*math.sin(a)
    station=st+.16+dy;rx,rz,cz=shape(station);height=4.74-datum_correction(station)+dz;xx=rx*math.sqrt(max(0,1-((height-cz)/rz)**2))+.014
    vv.append((side*xx,station-19.45,height))
  for k in range(N):ff.append((k,(k+1)%N,(k+1)%N+N,k+N))
  # Shaders using derivative normals ignore OBJ smooth normals. Subdivide the
  # wide corner quads and project each new vertex onto the fuselage, so their
  # geometric normals follow the curve instead of forming triangular dents.
  bezelv=[];bezelf=[];steps=4;radial=3;count=N*steps
  for row in range(radial+1):
   blend=row/radial
   for k in range(count):
    i=k//steps;j=(i+1)%N;t=(k%steps)/steps
    outer=Vector(vv[i]).lerp(Vector(vv[j]),t);inside=Vector(vv[N+i]).lerp(Vector(vv[N+j]),t)
    p=outer.lerp(inside,blend);rx,rz,cz=shape(p.y+19.45)
    p.x=side*(rx*math.sqrt(max(0,1-((p.z-cz)/rz)**2))+.014)
    bezelv.append(tuple(p))
  for row in range(radial):
   for k in range(count):
    nxt=(k+1)%count;bezelf.append((row*count+k,row*count+nxt,(row+1)*count+nxt,(row+1)*count+k))
  mesh('Rounded cabin window bezel',bezelv,bezelf,uv=lambda v,p:uvbody(v,0 if p.center.x>0 else 1),smooth=True)
  # Close the entire wall thickness: inner lining ring, then the oval reveal.
  inner=[((x-side*.014)*.967-side*.003,y,(z-4.15)*.967+4.15) for x,y,z in vv]
  reveal=inner+vv[N:];faces=list(ff)+[(N+k,N+(k+1)%N,2*N+(k+1)%N,2*N+k) for k in range(N)]
  mesh('Cabin window reveal',reveal,faces,'cream',smooth=True,group='interior')
  # A single oval pane, with a reversed winding added below for inside viewing.
  pane=list(vv[N:])
  rx,rz,cz=shape(st+.16);window_height=4.74-datum_correction(st+.16);pane.append((side*(rx*math.sqrt(1-((window_height-cz)/rz)**2)+.014),st+.16-19.45,window_height))
  base=len(glassv);glassv.extend(pane)
  glassf.extend([(base+N,base+k,base+(k+1)%N) for k in range(N)])
mesh('Cabin glass',glassv,glassf,'glass',group='glass')
# Cockpit glazing: six panes follow curved nose; no A320 black mask.
for side in [-1,1]:
 for idx,corners in enumerate([[(1.45,1.20),(2.35,.64),(2.65,.85),(1.90,1.30)],[(2.42,.61),(3.27,.46),(3.35,.76),(2.71,.82)],[(3.35,.45),(3.96,.40),(3.96,.68),(3.43,.74)]]):
  v=[];f=[];D=5
  for j in range(D+1):
   for k in range(D+1):
    u=k/D;w=j/D
    a=[corners[0][h]*(1-u)+corners[1][h]*u for h in [0,1]];b=[corners[3][h]*(1-u)+corners[2][h]*u for h in [0,1]]
    st=a[0]*(1-w)+b[0]*w;t=a[1]*(1-w)+b[1]*w;rx,rz,cz=shape(st)
    v.append((side*(rx+.022)*math.cos(t),st-19.45,cz+(rz+.022)*math.sin(t)))
  for j in range(D):
   for k in range(D):
    a=j*(D+1)+k;f.append((a,a+1,a+D+2,a+D+1))
  mesh('Conforming cockpit glazing',v,f,'glass',smooth=True,group='glass')
# Lifting surfaces with airfoil thickness, sweep, taper, dihedral.
def wing(name,sections,color='wing',vertical=False,tailuv=False):
 # sections: span, leading-edge station, chord, height, thickness
 vs=[];N=26
 for span,lead,chord,height,th in sections:
  for k in range(N):
   t=k/(N-1);q=(1-math.cos(t*math.pi))/2;thick=5*th*(.2969*math.sqrt(q)-.126*q-.3516*q*q+.2843*q**3-.1036*q**4)
   for sign in [1,-1]:
    station=lead+q*chord
    if vertical:
     root_height=span
     if len(vs)<N*2:
      rx,rz,cz=shape(station)
      root_height=cz+rz*math.sqrt(max(0,1-(thick/rx)**2))-.015
     vs.append((sign*thick,station-19.45,root_height))
    else:
     xx=span;zz=height+sign*thick
     if len(vs)<N*2:
      # Bury the hidden root inside the tapered fuselage, including the aft
      # portion of the horizontal stabilizer; the exposed wing is unchanged.
      rx,rz,cz=shape(station);zz=min(cz+rz-.02,max(cz-rz+.02,zz))
      outer=rx*math.sqrt(max(0,1-((zz-cz)/rz)**2))
      inner=rx*.967*math.sqrt(max(0,1-(((zz-4.15)/.967+4.15-cz)/rz)**2))
      # Halfway through the real wall thickness, including the very thin aft
      # cone; a fixed 1 cm inset can otherwise poke through its inner lining.
      lim=max(0,(outer+min(outer,inner))/2)
      xx=math.copysign(lim,xx)
     vs.append((xx,station-19.45,zz))
 fs=[]
 for j in range(len(sections)-1):
  for k in range(N-1):
   a=j*N*2+k*2;b=(j+1)*N*2+k*2;fs.extend([(a,a+2,b+2,b),(a+1,b+1,b+3,a+3)])
 for j in [0,len(sections)-1]:
  for k in range(N-1):a=j*N*2+k*2;fs.append((a,a+1,a+3,a+2))
 for j in range(len(sections)-1):
  for k in [0,N-1]:a=j*N*2+k*2;b=(j+1)*N*2+k*2;fs.append((a,b,b+1,a+1))
 uv=(lambda v,p:((v[1]+19.45-30)/9*1800/4096,1-((1400 if p.center.x>0 else 2048)+(11.95-v[2])/6.1*647)/4096)) if tailuv else None
 obj=mesh(name,vs,fs,color,uv,True)
 if name.startswith('Swept wing'):
  # Atlas slots for individually documented upper-wing markings. Underwing
  # surfaces keep the plain swatch; never copy an upper view to an unseen side.
  layer=obj.data.uv_layers.active
  for p in obj.data.polygons:
   # Construction indices identify the upper skin unambiguously, even at a
   # swept section boundary where centre-height interpolation can be misleading.
   if not all(i%2==0 for i in p.vertices):continue
   side=1 if p.center.x>0 else -1
   for li in p.loop_indices:
    v=obj.data.vertices[obj.data.loops[li].vertex_index].co
    uv=wing_atlas_uv(side,v)
    assert 0<=uv[0]<=1800/4096 and (1-4000/4096)<=uv[1]<=1-2800/4096,(name,tuple(v),uv)
    layer.data[li].uv=uv
 return obj
# 02-02 vector outline intersections, one scale per orthographic view. These
# are traced planning contours, not factory airfoil/CAD sections.
WING_SECTIONS=[(1.3,13.6,6.4,2.70,.82),(4.4,14.912,4.870,3.1085,.62),(6.1,15.794,4.122,3.3765,.40),(11.8,18.751,2.668,3.989,.25),(16.8,21.363,1.595,4.547,.18),(17.55,22.349,1.016,4.914,.13),(17.9,23.338,.147,5.40,.04)]
def wing_section(span):
 for a,b in zip(WING_SECTIONS,WING_SECTIONS[1:]):
  if a[0]<=span<=b[0]:
   f=(span-a[0])/(b[0]-a[0]);return tuple(a[i]+(b[i]-a[i])*f for i in range(1,5))
 raise ValueError(span)

def add_wing_attachments(wing_object,side):
 # Read the actual tessellated wing, including its root and dihedral, rather
 # than guessing a separate height for each accessory.
 def surface(span,station,upper=False):
  origin=Vector((side*span,station-19.45,20 if upper else -5))
  hit,p,normal,index=wing_object.ray_cast(origin,Vector((0,0,-1 if upper else 1)))
  assert hit,('Wing surface not found',span,station)
  return p.z
 for index,(span,width,depth,extension) in enumerate([(4.2,.17,.20,1.40),(8.5,.15,.18,1.25),(12.2,.12,.15,.95)],1):
  lead,chord,height,th=wing_section(span);sections=[]
  for q,scale in [(.64,.06),(.74,.70),(.85,1),(.96,.85)]:
   station=lead+chord*q;bottom=surface(span,station);top=surface(span,station,True)
   rz=depth*scale;overlap=min(.008,(top-bottom)*.3)
   sections.append((station-19.45,side*span,bottom+overlap-rz,width*scale,rz))
  # The aft canoe extends beyond the wing trailing edge. It is not a separate
  # floating cone: its forward roof intersects the wing over four stations.
  trailing=surface(span,lead+chord*.985)
  for f,scale in [(.12,.60),(.65,.30),(1,.025)]:
   sections.append((lead+chord+extension*f-19.45,side*span,trailing-depth*.65,width*scale,depth*scale))
  obj=loft('Flap track canoe',sections,'wing',24)
  obj['wing_attachment']='fairing';obj['attachment_side']=side;obj['fairing_index']=index
  obj['attachment_span']=span;obj['attachment_stations']=[lead+chord*q for q in [.74,.85,.96]]
 # Small embedded lenses, not freestanding luminous cubes. The position is
 # sampled from the winglet surface and the lens is seated in a wing-colour rim.
 span=17.53;lead,chord,height,th=wing_section(span)
 for q,color,label in [(.16,'red' if side>0 else 'green','front'),(.87,'white','aft')]:
  station=lead+chord*q;z=surface(span,station,True)
  mount=box('Wingtip light seat',(side*span,station-19.45,z-.010),(.105,.14,.04),'wing')
  lamp=box('Navigation light '+label,(side*span,station-19.45,z+.008),(.075,.10,.018),color,'lights')
  lamp['navigation_color']=color
  for obj in [mount,lamp]:
   for vert in obj.data.vertices:
    sx=abs(obj.location.x+vert.co.x)
    local_lead,local_chord,_,_=wing_section(sx)
    ss=local_lead+local_chord*q+vert.co.y
    vert.co.y=ss-19.45-obj.location.y
    offset=(.015 if vert.co.z>0 else .004) if obj==lamp else (.006 if vert.co.z>0 else -.010)
    vert.co.z=surface(sx,ss,True)+offset-obj.location.z
   obj.data.update()
   obj['wing_attachment']='light';obj['attachment_side']=side;obj['attachment_span']=span;obj['attachment_station']=station

for side in [-1,1]:
 sections=[(side*x,l,c,z,t) for x,l,c,z,t in WING_SECTIONS]
 wing_object=wing('Swept wing '+str(side),sections)
 wing('Horizontal stabilizer '+str(side),[(side*0.5,32.48,5.50,4.75,.39),(side*3.8,34.60,3.38,5.07,.24),(side*6.3,36.70,1.28,5.34,.12)])
 # Flap track canoe fairings and panel seams.
 add_wing_attachments(wing_object,side)
 for frac in [.23,.72]:
  pts=[(sp,le+ch*frac-19.45,h+.045) for sp,le,ch,h,th in sections[:-1]]
  for a,b in zip(pts,pts[1:]):rod('Wing panel seam',a,b,.012,'metal',6)
 # LEAP-1C nacelle: annular intake, visible duct, fan, spinner, core exhaust.
 x=side*6.13;cy=2.00
 outer=[(12.08,x,cy,1.24,1.21),(12.23,x,cy,1.31,1.28),(12.65,x,cy,1.36,1.30),(13.4,x,cy,1.31,1.27),(14.65,x,cy+.08,1.17,1.13),(15.95,x,cy+.13,.91,.88)]
 loft('LEAP outer nacelle',[(s-19.45,x,z,rx,rz) for s,x,z,rx,rz in outer],n=64)
 # Replace front cap with actual hole by removing cap polygons.
 o=objects[-1];m=o.data; cap=m.polygons[-2].index
 # Separate annulus and open duct; remove both loft caps.
 vs2=[tuple(v.co) for v in m.vertices];fs2=[tuple(p.vertices) for p in m.polygons[:-2]];bpy.data.objects.remove(o,do_unlink=True);objects.remove(o);mesh('Open nacelle',vs2,fs2,smooth=True)
 for s0,s1,r0,r1,col in [(12.075,12.35,1.24,1.12,'metal'),(12.35,13.05,1.12,1.00,'dark')]:
  o=loft('Intake ring',[(s0-19.45,x,cy,r0,r0*.976),(s1-19.45,x,cy,r1,r1*.976)],col,64);m=o.data;v=[tuple(v.co) for v in m.vertices];f=[tuple(p.vertices) for p in m.polygons[:-2]];bpy.data.objects.remove(o,do_unlink=True);objects.remove(o);mesh('Intake annulus',v,f,col,smooth=True)
 rod('Fan dark backing',(x,13.10-19.45,cy),(x,13.14-19.45,cy),1.005,'dark',64)
 for k in range(18):
  t=k*math.tau/18;v=[]
  for r,a in [(.30,t),(.98,t+.24),(.99,t+.32),(.33,t+.16)]:v.append((x+r*math.cos(a),13.02-19.45,cy+r*math.sin(a)))
  mesh('Swept fan blade',v,[(0,1,2,3)],'metal')
 loft('Spinner',[(12.45-19.45,x,cy,.025,.025),(13.06-19.45,x,cy,.34,.34)],'metal',32)
 loft('Core exhaust',[(15.2-19.45,x,cy,.63,.63),(16.5-19.45,x,cy,.50,.50),(17.0-19.45,x,cy,.09,.09)],'dark',32)
 mesh('Engine pylon',[(x-.18,13.1-19.45,3.05),(x+.18,13.1-19.45,3.05),(x+.20,16.8-19.45,2.95),(x-.20,16.8-19.45,2.95),(x-.12,14.0-19.45,3.32),(x+.12,14.0-19.45,3.32),(x+.12,16.8-19.45,3.48),(x-.12,16.8-19.45,3.48)],[(0,1,5,4),(3,7,6,2),(0,4,7,3),(1,2,6,5),(4,5,6,7)],'wing')
wing('Vertical stabilizer',[(5.8,30.8,6.0,0,.50),(7.0,32.0,5.05,0,.43),(11.65,36.0,2.21,0,.13),(11.95,36.8,1.49,0,.06)],vertical=True,tailuv=True)
# APU outlet, tail cone and dorsal aerials.
rod('APU outlet',(0,19.13,4.945),(0,19.45,4.945),.105,'dark',20)
for s in [9.0,22.8,27.1]:mesh('Dorsal antenna',[(-.035,s-19.45,5.93),(.035,s-19.45,5.93),(0,s-19.45+.30,6.39),(0,s-19.45+.46,5.94)],[(0,1,2),(0,2,3),(1,3,2)],'white')
# Landing gear: wheelbase 13.47 m, nose station 5.28, main station 18.75.
for x,s,rad,w in [(0,5.28,.381,.22352),(-3.81,18.7485,.5842,.4318),(3.81,18.7485,.5842,.4318)]:
 group='gear';z=rad
 attach=3.08 if rad>.5 else 2.5
 rod('Oleo',(x,s-19.45,z),(x,s-19.45,attach),.09,'metal',16,group)
 rod('Torque strut',(x,s-19.45,1.0),(x*.72,s+1.0-19.45,attach),.065,'metal',12,group)
 spacing=.9271 if rad>.5 else .500
 rim=.254 if rad>.5 else .1905
 rod('Wheel axle',(x-spacing/2,s-19.45,z),(x+spacing/2,s-19.45,z),rim*.36,'metal',20,group)
 for offset in [-spacing/2,spacing/2]:
  # Rounded tyre shoulders, nominal width/diameter from 07-02. No invented
  # tread/bolt pattern: only the visible rim, dish and axle cap are represented.
  points=[];rings=[(-.5,rim*.985),(-.47,rad*.85),(-.34,rad*.98),(0,rad),(.34,rad*.98),(.47,rad*.85),(.5,rim*.985)]
  for fraction,radius in rings:
   points.extend((x+offset+w*fraction,s-19.45+radius*math.sin(i*math.tau/48),z+radius*math.cos(i*math.tau/48)) for i in range(48))
  faces=[(j*48+i,j*48+(i+1)%48,(j+1)*48+(i+1)%48,(j+1)*48+i) for j in range(len(rings)-1) for i in range(48)]
  tyre=mesh('Tyre',points,faces,'rubber',smooth=True,group=group)
  tyre['nominal_width_m']=w;tyre['nominal_diameter_m']=2*rad;tyre['pair_spacing_m']=spacing;tyre['gear_station_m']=s;tyre['gear_axis_x_m']=x
  rod('Wheel hub',(x+offset-w*.505,s-19.45,z),(x+offset+w*.505,s-19.45,z),rim,'metal',40,group)
  for outward in [-1,1]:
   cap=x+offset+outward*w*.51
   rod('Wheel axle cap',(cap-outward*.012,s-19.45,z),(cap+outward*.012,s-19.45,z),rim*.40,'dark',24,group)
 box('Gear door',(x+.22,s-19.45,2.60 if rad>.5 else 1.8),(.06,1.0,1.05 if rad>.5 else .82),'white',group)
# The side/front planning views include a lower wing-body fairing, omitted by
# the former single elliptical pressure shell. This is a traced visual contour,
# not a structural fuselage section or an alternative pressure cabin.
loft('Wing body belly fairing',[(s-19.45,0,z,rx,rz) for s,z,rx,rz in [(10.8,2.17,.06,.08),(13.5,2.04,1.40,.54),(18.7485,1.99,1.48,.54),(22.6,2.04,1.30,.49),(26.0,2.12,.60,.32),(27.0,2.15,.04,.08)]],n=48,uv=lambda v,p:uvbody(v,0 if p.center.x>0 else 1))
# Interior based on COMAC 02-04 sheet 2 and 02-05 sheet 3.
# Floor 3.45 m, clear aisle 0.4826 m, ceiling 2.25 m above floor.
def softbox(name,c,size,color='seat',bevel=.035):
 o=box(name,c,size,color,'interior')
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bevel,segments=3,affect='EDGES');bm.to_mesh(o.data);bm.free()
 for poly in o.data.polygons:poly.use_smooth=True
 return o
floorv=[];floorf=[]
for j in range(30):
 st=4.65+j*(28.4/29);rx,rz,cz=shape(st);half=rx*math.sqrt(max(0,1-((3.45-cz)/rz)**2))-.065
 floorv.extend([(-half,st-19.45,3.29),(half,st-19.45,3.29),(-half,st-19.45,3.45),(half,st-19.45,3.45)])
 if j:
  a=(j-1)*4;b=j*4;floorf.extend([(a+2,b+2,b+3,a+3),(a,a+1,b+1,b),(a,b,b+2,a+2),(a+1,a+3,b+3,b+1)])
mesh('Segmented cabin floor',floorv,floorf,'floor',group='interior')
# Flattened central ceiling and shaped closed overhead bins, not exposed tube roof.
box('Central ceiling',(0,-.45,5.73),(1.38,26,.06),'cream','interior')
for side in [-1,1]:
 for j in range(13):
  yy=6.4+j*1.88-19.45
  # Keep the forward bin end behind the door's aft edge, including its outline.
  bin_start=max(yy-.925,5.92-19.45);bin_end=yy+.925
  vv=[(side*x,pos,z) for pos in [bin_start,bin_end] for x,z in [(1.56,5.03),(1.08,5.12),(.73,5.53),(.82,5.68),(.98,5.58),(1.40,5.25)]]
  ff=[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(k,(k+1)%6,(k+1)%6+6,k+6) for k in range(6)]
  mesh('Curved overhead bin %d %d'%(side,j),vv,ff,'cream',group='interior',smooth=True)
  box('Bin recessed handle',(side*1.12,yy,5.13),(.08,.22,.025),'metal','interior')
 box('Ceiling indirect light',(side*.70,-.45,5.66),(.055,25,.035),'lamp','lights')
 box('Passenger service unit',(side*1.31,(6.5+30.8)/2-19.45,5.08),(.32,30.8-6.5,.035),'cream','interior')
 for j in range(27):
  yy=8.9+j*.78-19.45
  for xx in [.0,.09,.18]:rod('Reading lamp',(side*(1.20+xx),yy,5.04),(side*(1.20+xx),yy,5.06),.025,'lamp',8,'lights')
for row in range(27 if CABIN=='cca158' else 28):
 business=row<2
 st=6.8+row*1.06 if business else (9.30+(row-2)*.83 if CABIN=='cca158' else (9.30+(row-2)*.8382 if CABIN=='csn164' and row<5 else 11.8146+(row-5)*.785 if CABIN=='csn164' else 9.30+(row-2)*.795))
 xs=[-1.34,-.65,.65,1.34] if business else [-1.54,-1.01,-.48,.48,1.01,1.54]
 for ix,x in enumerate(xs):
  width=.60 if business else (.492 if ix in [1,4] else .477);yy=st-19.45;tag=('Business' if business else 'Economy')+' R%02d seat %d'%(row+1,ix+1)
  seat_color='seat_business' if business else 'seat_premium' if CABIN=='csn164' and row<5 else 'seat_economy'
  # Seat pan, locally tilted back, adjustable headrest, shell, stowed table.
  softbox(tag+' cushion',(x,yy,3.95),(width,.48,.15),seat_color,.045)
  o=softbox(tag+' backrest',(x,yy+.245,4.36),(width,.14,.83),seat_color,.055);o.rotation_euler.x=-.10
  softbox(tag+' headrest',(x,yy+.29,4.79),(width*.86,.16,.20),seat_color,.045)
  softbox(tag+' antimacassar',(x,yy+.195,4.72),(width*.65,.025,.18),'headcover',.015)
  softbox(tag+' rear shell',(x,yy+.332,4.30),(width*.92,.04,.65),'seat_shell',.03)
  softbox(tag+' tray table',(x,yy+.365,4.34),(width*.76,.025,.25),'cream',.018)
  box(tag+' pocket',(x,yy+.38,4.08),(width*.72,.035,.15),'dark','interior')
  for dx in [-width/2,width/2]:softbox(tag+' armrest',(x+dx,yy,4.15),(.042,.46,.065),'metal',.018)
  for dx in [-width*.28,width*.28]:rod(tag+' leg',(x+dx,yy+.05,3.45),(x+dx,yy+.05,3.87),.022,'metal',8,'interior')
  rod(tag+' support',(x-width*.45,yy+.05,3.79),(x+width*.45,yy+.05,3.79),.027,'metal',8,'interior')
# Galley / lavatory arrangement follows the manual's front left lav, front right galley,
# rear twin lavatories and aft transverse galley. Leave the doorway vestibules clear.
# The rear door aperture is station 31.05--32.05. Keep the lavatory body,
# door and handle ahead of it, with clearance from the last seat row too.
for x,st,w,dep,name in [(-1.08,3.6,1.10,1.5,'Forward lavatory'),(1.05,3.5,1.20,1.6,'Forward galley'),(-1.08,30.25,1.10,1.1,'Rear lavatory L'),(1.08,30.25,1.10,1.1,'Rear lavatory R')]:
 box(name,(x,st-19.45,4.32),(w,dep,1.72),'cream','interior')
 box(name+' door seam',(x,st-19.45+dep/2+.012,4.31),(w*.75,.025,1.60),'white','interior')
 box(name+' door handle',(x+.25,st-19.45+dep/2+.03,4.25),(.035,.035,.15),'metal','interior')
box('Rear galley',(0,33.0-19.45,4.30),(2.65,.85,1.7),'cream','interior')
# Aisle bulkhead opening and curtain divider after the two business rows.
for x in [-1.20,1.20]:
 box('Business divider',(x,8.35-19.45,4.50),(1.42,.07,2.08),'cream','interior')
box('Cockpit door',(0,3.9-19.45,4.36),(.70,.06,1.81),'cream','interior')
box('Cockpit door handle',(.24,3.95-19.45,4.35),(.035,.035,.15),'metal','interior')
# Full partition around the existing door, not a freestanding door in the nose.
st=3.89;rx,rz,cz=shape(st);top=(cz+rz-4.15)*.967+4.15
rows=sorted(set([3.43,5.265,top]+[3.43+(top-3.43)*i/40 for i in range(41)]))
bv=[];bf=[]
for z0,z1 in zip(rows,rows[1:]):
 def half(z):return rx*.967*math.sqrt(max(0,1-(((z-4.15)/.967+4.15-cz)/rz)**2))
 w0,w1=half(z0),half(z1)
 for side in ([-1,1] if (z0+z1)/2<5.265 else [0]):
  if side==0:pts=[(-w0,z0),(w0,z0),(w1,z1),(-w1,z1)]
  elif side<0:pts=[(-w0,z0),(-.35,z0),(-.35,z1),(-w1,z1)]
  else:pts=[(.35,z0),(w0,z0),(w1,z1),(.35,z1)]
  start=len(bv);bv.extend([(x,st-19.45,z) for x,z in pts]);bf.append(tuple(range(start,start+4)))
mesh('Cockpit bulkhead',bv,bf,'cream',group='interior')
# These visible seams and handles share the door's animation group.
for group in doorfaces:
 side=1 if 'right' in group else -1;start=4.65 if 'front' in group else 31.05
 panel=bpy.data.objects[group+' inner panel'];panel.data.calc_loop_triangles()
 panel_bvh=BVHTree.FromPolygons([v.co for v in panel.data.vertices],[tuple(t.vertices) for t in panel.data.loop_triangles],all_triangles=True)
 # Extract the real panel perimeter rather than drawing an unrelated rectangle.
 edges={}
 for face in panel.data.polygons:
  indices=list(face.vertices)
  for a,b in zip(indices,indices[1:]+indices[:1]):
   key=tuple(sorted((a,b)));edges[key]=edges.get(key,0)+1
 boundary=[edge for edge,count in edges.items() if count==1]
 used={i for edge in boundary for i in edge}
 ymin=min(panel.data.vertices[i].co.y for i in used);ymax=max(panel.data.vertices[i].co.y for i in used)
 zmin=min(panel.data.vertices[i].co.z for i in used);zmax=max(panel.data.vertices[i].co.z for i in used)
 centre=Vector((0,(ymin+ymax)/2,(zmin+zmax)/2))
 def doorpt(st,z):
  hit,normal,index,distance=panel_bvh.ray_cast(Vector((0,st-19.45,z)),Vector((side,0,0)),4)
  assert hit is not None,(group,st,z)
  # Thin seam sits against the actual faceted inner panel, on its cabin side.
  hit.x-=side*.004
  return tuple(hit)
 for ia,ib in boundary:
  a=panel.data.vertices[ia].co.copy();b=panel.data.vertices[ib].co.copy()
  # Slight inset keeps the entire seam on the moving door, including its radius.
  for p in [a,b]:
   p.y=centre.y+(p.y-centre.y)*.96;p.z=centre.z+(p.z-centre.z)*.96
  steps=max(1,math.ceil((b-a).length/.035))
  for j in range(steps):
   p=a.lerp(b,j/steps);q=a.lerp(b,(j+1)/steps)
   rod('Cabin door inner seam',doorpt(p.y+19.45,p.z),doorpt(q.y+19.45,q.z),.003,'metal',6,group)
 rod('Cabin door inner handle',doorpt(start+.36,4.35),doorpt(start+.64,4.35),.019,'metal',12,group)
if CABIN=='test':
 for o in list(objects):
  if o.get('mtr_group') in ['interior','lights'] and any(q in o.name for q in ['Business','Economy','overhead bin','Bin recessed','Passenger service','Reading lamp','Ceiling indirect','Central ceiling','Galley','galley','lavatory','divider']):
   objects.remove(o);bpy.data.objects.remove(o,do_unlink=True)
 for side in [-1,1]:
  for j in range(5):
   yy=9+j*2.7-19.45;box('Test instrumentation rack',(side*1.16,yy,4.14),(.72,.90,1.38),'metal','interior')
   for k in range(4):
    box('Test display',(side*1.16,yy-.46,4.58-k*.24),(.54,.025,.18),'dark','interior')
    box('Status LED',(side*1.4,yy-.48,4.58-k*.24),(.025,.025,.025),'green','lights')
 # Indicative test racks only; exact equipment count/layout remains unverified.
# Lights kept separate for full-bright stage and timed beacon.
box('Upper beacon',(0,14-19.45,6.00),(.17,.17,.12),'red','beacon');box('Lower beacon',(0,18-19.45,1.72),(.15,.16,.1),'red','beacon')
for o in objects:
 if o.get('mtr_group')=='lights' and not o.name.startswith('Navigation light'):o['mtr_group']='cabin_lights'
# Fit furniture to the pressure-shell envelope, including tapered forward/aft ends.
bpy.context.view_layer.update()
for o in objects:
 if o.get('mtr_group')=='interior' and o.name!='Cabin sidewalls' and not o.name.startswith(('Cabin window reveal','Cockpit bulkhead','Fuselage opening rims')):
  M=o.matrix_world.copy();I=M.inverted()
  for vert in o.data.vertices:
   pt=M@vert.co;station=pt.y+19.45;rx,rz,cz=shape(station);rz-=.055;rx-=.055
   pt.z=max(cz-rz+.002,min(cz+rz-.002,pt.z));limit=rx*math.sqrt(max(0,1-((pt.z-cz)/rz)**2))
   pt.x=max(-limit,min(limit,pt.x));vert.co=I@pt
# Replace the provisional deck after fitting furniture, using the actual lining.
# Include cockpit-side flooring, end caps, and fixed below-deck door sills.
from cabin_floor import replace_floor_and_sills
old_floor=bpy.data.objects['Segmented cabin floor'];objects.remove(old_floor)
objects.extend(replace_floor_and_sills(scene,palette,mat))
# Recalculate normals while preserving intentionally two-sided cockpit faces.
for o in objects:
 if o.name=='Cabin sidewalls':continue
 if o.name.startswith(('Segmented cabin floor','Fixed doorway sill')):continue
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(o.data);bm.free()
# Open surfaces have no enclosed volume: generic recalculation can orient them
# inward. Enforce their intended facing explicitly, after the generic pass.
for o in objects:
 mode=''
 if o.name=='Cabin sidewalls' or ' inner panel' in o.name:mode='shell_in'
 elif o.name=='Fuselage shell' or o.name in doorfaces:mode='shell_out'
 elif o.name.startswith('Open nacelle'):mode='nacelle_out'
 elif o.name.startswith('Intake annulus'):mode='duct_in'
 elif o.name.startswith('Swept fan blade'):mode='fan_front'
 elif o.name.startswith('Tyre'):mode='tyre_out'
 if not mode:continue
 bm=bmesh.new();bm.from_mesh(o.data)
 for face in bm.faces:
  c=face.calc_center_median()
  if mode.startswith('shell'):
   rx,rz,cz=shape(c.y+19.45);desired=Vector((c.x/(rx*rx),0,(c.z-cz)/(rz*rz)))
   if mode=='shell_in':desired=-desired
  elif mode=='fan_front':desired=Vector((0,-1,0))
  elif mode=='tyre_out':desired=Vector((0,c.y-(o['gear_station_m']-19.45),c.z-o['nominal_diameter_m']/2))
  else:
   cx=6.13 if c.x>0 else -6.13
   desired=Vector((c.x-cx,0,c.z-2.00))
   if mode=='duct_in':desired=-desired
  if face.normal.dot(desired)<0:face.normal_flip()
 bm.to_mesh(o.data);bm.free();o.data.update()
# Coincident leading/trailing-edge vertices make the generic closed-volume
# orientation ambiguous. Explicitly orient all lifting-surface skins after that
# pass. UVs stay on the physical upper skin, whose front faces must point up.
for o in objects:
 horizontal=o.name.startswith(('Swept wing','Horizontal stabilizer'))
 vertical=o.name.startswith('Vertical stabilizer')
 if not (horizontal or vertical):continue
 bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table()
 last_section=len(bm.verts)//52-1
 side=1 if sum(v.co.x for v in bm.verts)>0 else -1
 for face in bm.faces:
  indices=[v.index for v in face.verts];desired=None
  if all(i%2==0 for i in indices):desired=Vector((0,0,1) if horizontal else (1,0,0))
  elif all(i%2==1 for i in indices):desired=Vector((0,0,-1) if horizontal else (-1,0,0))
  elif all(i//52==0 for i in indices):desired=Vector((-side,0,0) if horizontal else (0,0,-1))
  elif all(i//52==last_section for i in indices):desired=Vector((side,0,0) if horizontal else (0,0,1))
  if desired is not None and face.normal.dot(desired)<0:face.normal_flip()
 bm.to_mesh(o.data);bm.free();o.data.update()
bpy.context.view_layer.update()
# Consolidated OBJ groups, explicit triangle UVs/normals; MTR splits g, not o.
# Thin open surfaces need a back face too: MTR culls the opposite winding.
# Duplicate with reversed winding and preserved loop UVs, never recalculate the
# combined pair (which would cancel normals). Closed solids are left untouched.
thin_prefixes=('Open nacelle','Intake annulus','Swept fan blade','Cabin window reveal','Cockpit bulkhead',
 'Rounded cabin window bezel','Conforming cockpit glazing','Cabin glass',
 'Engine pylon','Dorsal antenna','Fuselage shell','Cabin sidewalls',
 'Fuselage opening rims','Door thickness ')
for original in list(objects):
 # A camera can enter the thickness while boarding. Even a closed mesh's back
 # faces are culled from within its solid layer, so provide inward-facing
 # copies too. Keep copies separate to preserve opposite normals and UVs.
 if not (original.name.startswith(thin_prefixes) or original.name in doorfaces or ' inner panel' in original.name):continue
 back=original.copy();back.data=original.data.copy();back.name=original.name+' back face'
 scene.collection.objects.link(back)
 bm=bmesh.new();bm.from_mesh(back.data)
 bmesh.ops.reverse_faces(bm,faces=list(bm.faces))
 bm.to_mesh(back.data);bm.free();back.data.update();objects.append(back)

def export_obj(filename,selected):
 out=['# Original COMAC C919 model; metre units; Y up, +Z nose','mtllib c919.mtl'];vi=ti=ni=1
 for group in sorted(set(o['mtr_group'] for o in selected)):
  out+=['g '+group,'usemtl atlas']
  for o in [o for o in selected if o['mtr_group']==group]:
   m=o.data;m.calc_loop_triangles();m.calc_normals_split();M=o.matrix_world;N=M.to_3x3().inverted().transposed()
   for v in m.vertices:
    p=M@v.co;out.append('v %.6f %.6f %.6f'%(p.x,p.z,-p.y))
   for loop in m.loops:
    u,v=m.uv_layers.active.data[loop.index].uv;out.append('vt %.7f %.7f'%(u,v));n=N@loop.normal;out.append('vn %.6f %.6f %.6f'%(n.x,n.z,-n.y))
   for t in m.loop_triangles:
    out.append('f '+' '.join('%d/%d/%d'%(vi+m.loops[l].vertex_index,ti+l,ni+l) for l in t.loops))
   vi+=len(m.vertices);ti+=len(m.loops);ni+=len(m.loops)
 (A/filename).write_text('\n'.join(out),encoding='utf8')
 return {'vertices':vi-1,'triangles':sum(len(o.data.loop_triangles) for o in selected)}
body_objects=[o for o in objects if o['mtr_group'] not in ['interior','cabin_lights']]
cabin_objects=[o for o in objects if o['mtr_group'] in ['interior','cabin_lights']]
if CABIN=='cea164':body_stats=export_obj('c919.obj',body_objects)
cabin_stats=export_obj('cabin_'+CABIN+'.obj',cabin_objects)
(A/'c919.mtl').write_text('newmtl atlas\nKa 1 1 1\nKd 1 1 1\nKs 0 0 0\nd 1\nillum 1\nmap_Kd default.png\n',encoding='utf8')
# Presentation scene.
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.02));ground=bpy.context.object;ground.name='Preview ground (not exported)';gmat=bpy.data.materials.new('Ground');gmat.diffuse_color=(.055,.075,.11,1);ground.data.materials.append(gmat)
world=scene.world;world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.28,.36,.48,1);world.node_tree.nodes['Background'].inputs[1].default_value=.6
for station in [10,14,18,22,26,30]:
 bpy.ops.object.light_add(type='AREA',location=(0,station-19.45,5.60));l=bpy.context.object;l.data.energy=32;l.data.size=1.5
for loc,power,size in [((5,-15,40),4500,25),((-30,-5,18),3000,20),((0,30,25),4000,20)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=size;l.rotation_euler=(Vector((0,0,2))-l.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(-42,-48,27));cam=bpy.context.object;cam.rotation_euler=(Vector((0,0,3))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=55;scene.camera=cam
scene.render.engine='BLENDER_EEVEE';scene.eevee.use_gtao=True;scene.eevee.gtao_distance=3;scene.eevee.gtao_factor=1.25;scene.render.resolution_x=1600;scene.render.resolution_y=1050;scene.render.resolution_percentage=100
scene.view_settings.view_transform='Standard';scene.view_settings.look='Medium High Contrast';scene.view_settings.exposure=0;scene.view_settings.gamma=1
# Save editable scene with packed textures.
for key in (['cea','cca','csn','comac','comac_white','comac_express','csn_gba','yangtze'] if CABIN=='cea164' and '--geometry-only' not in sys.argv else []):
 tex.image=bpy.data.images.load(str(A/(key+'.png')),check_existing=True);scene.render.filepath=str(R/'previews'/('c919_'+key+'.png'));bpy.ops.render.render(write_still=True)
tex.image=image
for label,loc,target,scale in [('side',(-65,0,4.9),(0,0,4.9),45),('top',(0,0,80),(0,0,0),66),('front',(0,-70,5.9),(0,0,5.9),43),('cabin',(0,9.7,5.05),(0,-9,4.87),4.6)]:
 if '--geometry-only' in sys.argv:continue
 cam.location=loc;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale
 cam.data.type='PERSP' if label=='cabin' else 'ORTHO';cam.data.lens=22;cam.data.clip_start=.05
 if CABIN!='cea164' and label!='cabin':continue
 scene.render.filepath=str(R/'previews'/('c919_'+label+('_'+CABIN if label=='cabin' else '')+'.png'));bpy.ops.render.render(write_still=True)
cam.data.type='ORTHO';cam.location=(-42,-48,27);cam.rotation_euler=(Vector((0,0,3))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=55
for im in bpy.data.images:
 if im.source=='FILE':im.pack()

for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   area.spaces.active.region_3d.view_distance=52
   area.spaces.active.region_3d.view_location=(0,0,3.5)

bpy.ops.wm.save_as_mainfile(filepath=str(R/'source'/('C919.blend' if CABIN=='cea164' else 'C919_'+CABIN+'.blend')))
stats={'cabin':CABIN,'cabin_mesh':cabin_stats,'objects':len(objects),'groups':sorted(set(o['mtr_group'] for o in objects)),'dimensions_m':{'length':38.9,'span':35.8,'height':11.95},'seats':0 if CABIN=='test' else 158 if CABIN=='cca158' else 164}
(R/('source/stats_'+CABIN+'.json')).write_text(json.dumps(stats,indent=2));print(stats)


