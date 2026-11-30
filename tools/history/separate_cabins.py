from pathlib import Path
p=Path('tools/build_c919.py');s=p.read_text(encoding='utf8')
s=s.replace("R=pathlib.Path(__file__).resolve().parents[1]; A=R/'assets/c919/models'", "R=pathlib.Path(__file__).resolve().parents[1]; A=R/'assets/c919/models'\nCABIN=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'cea164'\nTHEME={'cea164':'cea','cca158':'cca','csn164':'csn','test':'comac'}[CABIN]")
s=s.replace("image=bpy.data.images.load(str(A/'cea.png'))", "image=bpy.data.images.load(str(A/(THEME+'.png')))")
s=s.replace('/2048)', '/4096)').replace('/2048)', '/4096)')
s=s.replace("uv=(lambda v,p:((v[1]+19.45-30)/9*1800/4096,1-(1400+(11.95-v[2])/6.1*647)/4096)) if tailuv else None", "uv=(lambda v,p:((v[1]+19.45-30)/9*1800/4096,1-((1400 if p.center.x>0 else 2048)+(11.95-v[2])/6.1*647)/4096)) if tailuv else None")
# Segment the real floor rather than squeezing a single long cuboid at its ends.
s=s.replace("box('Cabin floor',(0,-.65,3.37),(3.73,28.6,.16),'floor','interior')",'''floorv=[];floorf=[]
for j in range(30):
 st=4.65+j*(28.4/29);rx,rz,cz=shape(st);half=rx*math.sqrt(max(0,1-((3.45-cz)/rz)**2))-.065
 floorv.extend([(-half,st-19.45,3.29),(half,st-19.45,3.29),(-half,st-19.45,3.45),(half,st-19.45,3.45)])
 if j:
  a=(j-1)*4;b=j*4;floorf.extend([(a+2,b+2,b+3,a+3),(a,a+1,b+1,b),(a,b,b+2,a+2),(a+1,a+3,b+3,b+1)])
mesh('Segmented cabin floor',floorv,floorf,'floor',group='interior')''')
s=s.replace("for row in range(28):", "for row in range(27 if CABIN=='cca158' else 28):")
s=s.replace("st=6.8+row*1.06 if business else 9.30+(row-2)*.795", "st=6.8+row*1.06 if business else (9.30+(row-2)*.83 if CABIN=='cca158' else (9.30+(row-2)*.8382 if CABIN=='csn164' and row<5 else 11.8146+(row-5)*.785 if CABIN=='csn164' else 9.30+(row-2)*.795))")
s=s.replace("xs=[-1.22,-.55,.55,1.22]", "xs=[-1.34,-.65,.65,1.34]")
s=s.replace("width=.57 if business", "width=.60 if business")
s=s.replace("  # Seat pan, locally", "  seat_color='seat_business' if business else 'seat_premium' if CABIN=='csn164' and row<5 else 'seat_economy'\n  # Seat pan, locally")
s=s.replace("(width,.48,.15),'seat',.045", "(width,.48,.15),seat_color,.045").replace("(width,.14,.83),'seat',.055", "(width,.14,.83),seat_color,.055").replace("(width*.86,.16,.20),'seat',.045", "(width*.86,.16,.20),seat_color,.045").replace("(width*.65,.025,.18),'cream',.015", "(width*.65,.025,.18),'headcover',.015").replace("(width*.92,.04,.65),'metal',.03", "(width*.92,.04,.65),'seat_shell',.03")
# Different-use test aircraft: do not pretend an engineering cabin is a 164-seat cabin.
pos=s.index('# Lights kept separate')
s=s[:pos]+'''if CABIN=='test':
 for o in list(objects):
  if o.get('mtr_group') in ['interior','lights'] and any(q in o.name for q in ['Business','Economy','overhead bin','Bin recessed','Passenger service','Reading lamp','Ceiling indirect','Central ceiling','Galley','galley','lavatory','divider','Cockpit door']):
   objects.remove(o);bpy.data.objects.remove(o,do_unlink=True)
 for side in [-1,1]:
  for j in range(5):
   yy=9+j*2.7-19.45;box('Test instrumentation rack',(side*1.16,yy,4.14),(.72,.90,1.38),'metal','interior')
   for k in range(4):
    box('Test display',(side*1.16,yy-.46,4.58-k*.24),(.54,.025,.18),'dark','interior')
    box('Status LED',(side*1.4,yy-.48,4.58-k*.24),(.025,.025,.025),'green','lights')
 # Indicative test racks only; exact equipment count/layout remains unverified.
''' + s[pos:]
# Cabin fixtures that emit light belong to the cabin model, not the common airframe.
pos=s.index('# Fit furniture')
s=s[:pos]+'''for o in objects:
 if o.get('mtr_group')=='lights' and not o.name.startswith('Navigation light'):o['mtr_group']='cabin_lights'
''' + s[pos:]
# Refactor the OBJ writer so the body and four cabin layouts are independent assets.
a=s.index("out=['# Original COMAC");b=s.index('# Presentation scene.',a)
old=s[a:b];old=old[:old.index("(A/'c919.obj').write_text")] + "(A/filename).write_text('\\n'.join(out),encoding='utf8')\n return {'vertices':vi-1,'triangles':sum(len(o.data.loop_triangles) for o in selected)}\n"
old=old.replace("for group in sorted(set(o['mtr_group'] for o in objects)):","for group in sorted(set(o['mtr_group'] for o in selected)):").replace("[o for o in objects if o['mtr_group']==group]","[o for o in selected if o['mtr_group']==group]")
s=s[:a]+"def export_obj(filename,selected):\n"+'\n'.join(' '+ln for ln in old.splitlines())+'''
body_objects=[o for o in objects if o['mtr_group'] not in ['interior','cabin_lights']]
cabin_objects=[o for o in objects if o['mtr_group'] in ['interior','cabin_lights']]
if CABIN=='cea164':body_stats=export_obj('c919.obj',body_objects)
cabin_stats=export_obj('cabin_'+CABIN+'.obj',cabin_objects)
(A/'c919.mtl').write_text('newmtl atlas\\nKa 1 1 1\\nKd 1 1 1\\nKs 0 0 0\\nd 1\\nillum 1\\nmap_Kd default.png\\n',encoding='utf8')
''' + s[b:]
# Render common external previews once; interior views are layout-specific.
s=s.replace("for key in ['cea','cca','csn','comac','comac_white','csn_gba','yangtze']:", "for key in (['cea','cca','csn','csn_new','comac','comac_white','comac_express','csn_gba','yangtze'] if CABIN=='cea164' else []):")
s=s.replace("for label,loc,target,scale in [('side'", "for label,loc,target,scale in [('side'")
s=s.replace(" scene.render.filepath=str(R/'previews'/('c919_'+label+'.png'));bpy.ops.render.render(write_still=True)"," if CABIN!='cea164' and label!='cabin':continue\n scene.render.filepath=str(R/'previews'/('c919_'+label+('_'+CABIN if label=='cabin' else '')+'.png'));bpy.ops.render.render(write_still=True)")
s=s.replace("filepath=str(R/'source/C919.blend')", "filepath=str(R/'source'/('C919.blend' if CABIN=='cea164' else 'C919_'+CABIN+'.blend'))")
a=s.index("stats={'vertices':");s=s[:a]+'''stats={'cabin':CABIN,'cabin_mesh':cabin_stats,'objects':len(objects),'groups':sorted(set(o['mtr_group'] for o in objects)),'dimensions_m':{'length':38.9,'span':35.8,'height':11.95},'seats':0 if CABIN=='test' else 158 if CABIN=='cca158' else 164}
(R/('source/stats_'+CABIN+'.json')).write_text(json.dumps(stats,indent=2));print(stats)
'''
p.write_text(s,encoding='utf8')
