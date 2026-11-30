"""One-time source patch; no texture or furniture changes."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1]
tracked=list((R/'assets').rglob('*'))
(R/'source/visibility_baseline.json').write_text(json.dumps({str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in tracked if p.is_file()},indent=2),encoding='utf8')
p=R/'tools/build_c919.py';s=p.read_text(encoding='utf-8-sig')
old="iv=[(x*.967,y,(z-4.15)*.967+4.15) for x,y,z in vs];mesh('Cabin sidewalls',iv,[tuple(reversed(f)) for f in fs if 4.2<sum(vs[k][1]+19.45 for k in f)/4<33],'cream',group='interior',smooth=True)"
new="""iv=[(x*.967,y,(z-4.15)*.967+4.15) for x,y,z in vs]
# Continue the inward-facing lining through the nose and tail, not just the cabin.
mesh('Cabin sidewalls',iv,[tuple(reversed(f)) for f in fs],'cream',group='interior',smooth=True)
for name,faces in doorfaces.items():
 # The inner panel shares its outer door's animation group, leaving an open doorway
 # when the door moves. Never close the aperture with a fixed cabin-wall patch.
 mesh(name+' inner panel',iv,[tuple(reversed(f)) for f in faces],'cream',smooth=True,group=name)"""
assert old in s;s=s.replace(old,new)
needle="bpy.context.view_layer.update()\n# Consolidated OBJ groups"
fix="""# Open surfaces have no enclosed volume: generic recalculation can orient them
# inward. Enforce their intended facing explicitly, after the generic pass.
for o in objects:
 mode=''
 if o.name=='Cabin sidewalls' or ' inner panel' in o.name:mode='shell_in'
 elif o.name=='Fuselage shell' or o.name in doorfaces:mode='shell_out'
 elif o.name.startswith('Open nacelle'):mode='nacelle_out'
 elif o.name.startswith('Intake annulus'):mode='duct_in'
 elif o.name.startswith('Swept fan blade'):mode='fan_front'
 if not mode:continue
 bm=bmesh.new();bm.from_mesh(o.data)
 for face in bm.faces:
  c=face.calc_center_median()
  if mode.startswith('shell'):
   rx,rz,cz=shape(c.y+19.45);desired=Vector((c.x/(rx*rx),0,(c.z-cz)/(rz*rz)))
   if mode=='shell_in':desired=-desired
  elif mode=='fan_front':desired=Vector((0,-1,0))
  else:
   cx=6.13 if c.x>0 else -6.13
   desired=Vector((c.x-cx,0,c.z-2.27))
   if mode=='duct_in':desired=-desired
  if face.normal.dot(desired)<0:face.normal_flip()
 bm.to_mesh(o.data);bm.free();o.data.update()
bpy.context.view_layer.update()
# Consolidated OBJ groups"""
assert needle in s;s=s.replace(needle,fix);p.write_text(s,encoding='utf8')
p=R/'tools/package_v3.py';s=p.read_text(encoding='utf8');s=s.replace("for gear in ['auto','down']:","for gear in ['auto']:");s=s.replace('9 combinations, 18 vehicles','9 combinations, 9 vehicles');p.write_text(s,encoding='utf8')
for name in ['validate_pack.py','make_release.py']:
 p=R/'tools'/name;s=p.read_text(encoding='utf8').replace("len(vehicles)==18","len(vehicles)==9").replace("['vehicles'])==18","['vehicles'])==9");p.write_text(s,encoding='utf8')
print('Patched visibility and single vehicle variants; atlases untouched')
