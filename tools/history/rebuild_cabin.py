from pathlib import Path
p=Path('tools/build_c919.py');s=p.read_text(encoding='utf8')
# Correct pivot for all generated cuboids; rotations now stay at the part centre.
s=s.replace("x,y,z=c;a,b,h=[i/2 for i in s];v=", "x,y,z=(0,0,0);a,b,h=[i/2 for i in s];v=")
s=s.replace(" return mesh(name,v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],color,group=group)"," o=mesh(name,v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],color,group=group);o.location=c;return o")
a=s.index('# Interior:');b=s.index('# Lights kept',a)
s=s[:a]+'''# Interior based on COMAC 02-04 sheet 2 and 02-05 sheet 3.
# Floor 3.45 m, clear aisle 0.4826 m, ceiling 2.25 m above floor.
def softbox(name,c,size,color='seat',bevel=.035):
 o=box(name,c,size,color,'interior');bpy.context.view_layer.objects.active=o;o.select_set(True)
 mod=o.modifiers.new('Upholstery rounded edges','BEVEL');mod.width=bevel;mod.segments=3
 bpy.ops.object.modifier_apply(modifier=mod.name);o.select_set(False)
 for p in o.data.polygons:p.use_smooth=True
 return o
box('Cabin floor',(0,-.65,3.37),(3.73,28.6,.16),'floor','interior')
# Flattened central ceiling and shaped closed overhead bins, not exposed tube roof.
box('Central ceiling',(0,-.45,5.73),(1.38,26,.06),'cream','interior')
for side in [-1,1]:
 for j in range(13):
  yy=6.4+j*1.88-19.45
  vv=[(side*x,yy+dy,z) for dy in [-.925,.925] for x,z in [(1.80,5.00),(1.08,5.12),(.73,5.53),(.82,5.68),(1.37,5.59),(1.72,5.25)]]
  ff=[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(k,(k+1)%6,(k+1)%6+6,k+6) for k in range(6)]
  mesh('Curved overhead bin %d %d'%(side,j),vv,ff,'cream',group='interior',smooth=True)
  box('Bin recessed handle',(side*1.12,yy,5.13),(.08,.22,.025),'metal','interior')
 box('Ceiling indirect light',(side*.70,-.45,5.66),(.055,25,.035),'lamp','lights')
 box('Passenger service unit',(side*1.31,-.45,5.08),(.32,25,.035),'cream','interior')
 for j in range(27):
  yy=8.9+j*.78-19.45
  for xx in [.0,.09,.18]:rod('Reading lamp',(side*(1.20+xx),yy,5.04),(side*(1.20+xx),yy,5.06),.025,'lamp',8,'lights')
for row in range(28):
 business=row<2
 st=6.8+row*1.06 if business else 9.30+(row-2)*.795
 xs=[-1.22,-.55,.55,1.22] if business else [-1.54,-1.01,-.48,.48,1.01,1.54]
 for ix,x in enumerate(xs):
  width=.57 if business else (.492 if ix in [1,4] else .477);yy=st-19.45;tag=('Business' if business else 'Economy')+' R%02d seat %d'%(row+1,ix+1)
  # Seat pan, locally tilted back, adjustable headrest, shell, stowed table.
  softbox(tag+' cushion',(x,yy,3.95),(width,.48,.15),'seat',.045)
  o=softbox(tag+' backrest',(x,yy+.245,4.36),(width,.14,.83),'seat',.055);o.rotation_euler.x=-.10
  softbox(tag+' headrest',(x,yy+.29,4.79),(width*.86,.16,.20),'seat',.045)
  softbox(tag+' antimacassar',(x,yy+.195,4.72),(width*.65,.025,.18),'cream',.015)
  softbox(tag+' rear shell',(x,yy+.332,4.30),(width*.92,.04,.65),'metal',.03)
  softbox(tag+' tray table',(x,yy+.365,4.34),(width*.76,.025,.25),'cream',.018)
  box(tag+' pocket',(x,yy+.38,4.08),(width*.72,.035,.15),'dark','interior')
  for dx in [-width/2,width/2]:softbox(tag+' armrest',(x+dx,yy,4.15),(.042,.46,.065),'metal',.018)
  for dx in [-width*.28,width*.28]:rod(tag+' leg',(x+dx,yy+.05,3.45),(x+dx,yy+.05,3.87),.022,'metal',8,'interior')
  rod(tag+' support',(x-width*.45,yy+.05,3.79),(x+width*.45,yy+.05,3.79),.027,'metal',8,'interior')
# Galley / lavatory arrangement follows the manual's front left lav, front right galley,
# rear twin lavatories and aft transverse galley. Leave the doorway vestibules clear.
for x,st,w,dep,name in [(-1.08,3.6,1.10,1.5,'Forward lavatory'),(1.05,3.5,1.20,1.6,'Forward galley'),(-1.08,30.75,1.10,1.1,'Rear lavatory L'),(1.08,30.75,1.10,1.1,'Rear lavatory R')]:
 box(name,(x,st-19.45,4.32),(w,dep,1.72),'cream','interior')
 box(name+' door seam',(x,st-19.45+dep/2+.012,4.31),(w*.75,.025,1.60),'white','interior')
 box(name+' door handle',(x+.25,st-19.45+dep/2+.03,4.25),(.035,.035,.15),'metal','interior')
box('Rear galley',(0,33.0-19.45,4.30),(2.65,.85,1.7),'cream','interior')
# Aisle bulkhead opening and curtain divider after the two business rows.
for x in [-1.20,1.20]:
 box('Business divider',(x,8.35-19.45,4.50),(1.42,.07,2.08),'cream','interior')
box('Cockpit door',(0,3.9-19.45,4.36),(.70,.06,1.81),'cream','interior')
''' + s[b:]
s=s.replace('# Consolidated OBJ groups', 'bpy.context.view_layer.update()\n# Consolidated OBJ groups')
# A perspective view from mid cabin at a standing eye height, plus a forward view.
s=s.replace("('cabin',(0,10.5,4.82),(0,-10,4.65),4.6)","('cabin',(0,9.7,5.05),(0,-9,4.87),4.6)")
# Store meaningful viewport framing.
s=s.replace("bpy.ops.wm.save_as_mainfile(filepath=", "\nfor screen in bpy.data.screens:\n for area in screen.areas:\n  if area.type=='VIEW_3D':\n   area.spaces.active.region_3d.view_distance=52\n   area.spaces.active.region_3d.view_location=(0,0,3.5)\n\nbpy.ops.wm.save_as_mainfile(filepath=")
p.write_text(s,encoding='utf8')
