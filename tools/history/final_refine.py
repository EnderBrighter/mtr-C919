from pathlib import Path
p=Path('tools/build_c919.py');s=p.read_text(encoding='utf8').replace("0 if p.center.x<0 else 1","0 if p.center.x>0 else 1")
s=s.replace("(side*1.05,-.45,5.37),(.65,27.5,.30)","(side*.97,-.45,5.32),(.60,25.0,.30)")
s=s.replace("for s in [4.0,33.0]:","for s in [6.0,32.0]:").replace("(x,s-19.45,4.39),(1.0,1.2,1.85)","(x,s-19.45,4.20),(.8,1.1,1.50)")
s=s.replace("box('Cockpit bulkhead',(0,4.1-19.45,4.25),(3.05,.10,2.2),'cream','interior')","loft('Cockpit bulkhead',[(4.12-19.45,0,4.08,1.74,1.95),(4.17-19.45,0,4.08,1.74,1.95)],'cream',64,group='interior')")
# Rounded window surrounds conceal square mesh corners, all conformed to fuselage.
pos=s.index('# Cockpit glazing')
s=s[:pos]+'''# Each window has a round-ended bezel; centres and pitch share the shell cuts.
for st in window_starts:
 for side in [-1,1]:
  vv=[];ff=[];N=24
  for outer in [True,False]:
   for k in range(N):
    a=k*math.tau/N;dy=(.188 if outer else .148)*math.cos(a);dz=(.31 if outer else .255)*math.sin(a)
    station=st+.16+dy;rx,rz,cz=shape(station);height=4.74+dz;xx=rx*math.sqrt(max(0,1-((height-cz)/rz)**2))+.014
    vv.append((side*xx,station-19.45,height))
  for k in range(N):ff.append((k,(k+1)%N,(k+1)%N+N,k+N))
  mesh('Rounded cabin window bezel',vv,ff,'white',smooth=True)
''' + s[pos:]
p.write_text(s,encoding='utf8')
p=Path('tools/make_textures.py');s=p.read_text(encoding='utf8').replace("resize((820,460)),(700,1510)","resize((530,305)),(1030,1590)").replace("resize((660,490)),(800,1490)","resize((470,360)),(1070,1550)")
s=s.replace("resize((410,440)","resize((290,330)").replace("(1000,1530)","(1140,1580)")
p.write_text(s,encoding='utf8')
