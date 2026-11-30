from pathlib import Path
p=Path('tools/build_c919.py');s=p.read_text(encoding='utf-8-sig')
s=s.replace("(side*1.25,-.45,5.53),(1.02,27.5,.48)","(side*1.05,-.45,5.37),(.65,27.5,.30)")
s=s.replace("(1.3,13.2,8.9,2.70,.82),(4.4,14.5,6.4,2.83,.62),(6.1,15.6,4.25,3.0,.40),(11.8,18.7,2.6,3.55,.25),(16.8,21.3,1.25,4.13,.15),(17.55,21.65,.85,4.45,.10),(17.9,22.1,.48,5.13,.06)","(1.3,13.6,6.4,2.70,.82),(4.4,15.0,5.0,2.83,.62),(6.1,15.9,4.0,3.0,.40),(11.8,19.0,2.6,3.55,.25),(16.8,21.7,1.25,4.13,.15),(17.55,22.2,.85,4.45,.10),(17.9,22.55,.48,5.13,.06)")
s=s.replace("[(4.2,19.7,3.0),(8.5,21.3,2.7),(12.2,23.1,1.85)]","[(4.2,18.9,3.0),(8.5,20.5,2.7),(12.2,22.0,1.85)]")
s=s.replace('2.72+x*.055','2.12+x*.055').replace('2.63+x*.055','2.03+x*.055').replace('2.82+x*.055','2.22+x*.055')
start=s.index('for side in [-1,1]:\n for idx,');end=s.index('# Lifting surfaces',start)
s=s[:start]+'''for side in [-1,1]:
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
  mesh('Conforming cockpit glazing',v,f,'glass',smooth=True)
''' + s[end:]
# Extra renders use the same model, for geometry review.
s=s.replace("for key in ['cea','cca','csn','comac']:","for key in ['cea','cca','csn','comac','comac_white','csn_gba','yangtze']:")
s=s.replace('tex.image=image\nfor im', '''tex.image=image
for label,loc,target,scale in [('side',(-65,0,4.9),(0,0,4.9),45),('top',(0,0,80),(0,0,0),45),('front',(0,-70,5.9),(0,0,5.9),43),('cabin',(0,10.5,4.82),(0,-10,4.65),4.6)]:
 cam.location=loc;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale
 scene.render.filepath=str(R/'previews'/('c919_'+label+'.png'));bpy.ops.render.render(write_still=True)
cam.location=(-42,-48,27);cam.rotation_euler=(Vector((0,0,3))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=55
for im''')
p.write_text(s,encoding='utf8')
