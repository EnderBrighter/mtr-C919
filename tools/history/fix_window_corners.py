from pathlib import Path
p=Path('tools/build_c919.py');s=p.read_text(encoding='utf-8-sig')
s=s.replace("dy=(.188 if outer else .148)*math.cos(a);dz=(.31 if outer else .255)*math.sin(a)","dy=.188*math.copysign(abs(math.cos(a))**(1/6),math.cos(a)) if outer else .148*math.cos(a);dz=.31*math.copysign(abs(math.sin(a))**(1/6),math.sin(a)) if outer else .255*math.sin(a)")
s=s.replace("mesh('Rounded cabin window bezel',vv,ff,'white',smooth=True)","mesh('Rounded cabin window bezel',vv,ff,uv=lambda v,p:uvbody(v,0 if p.center.x>0 else 1),smooth=True)")
p.write_text(s,encoding='utf8')
