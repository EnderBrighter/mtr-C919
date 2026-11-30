from pathlib import Path
p=Path('tools/build_c919.py');s=p.read_text(encoding='utf8').replace("doorfaces={'door_left':[],'door_right':[]}","doorfaces={side+'_'+end:[] for side in ['door_left','door_right'] for end in ['front','aft']}")
s=s.replace("doorfaces['door_right' if math.cos(tm)>0 else 'door_left'].append(f)","doorfaces[('door_right' if math.cos(tm)>0 else 'door_left')+('_front' if s<10 else '_aft')].append(f)")
s=s.replace("cam.data.ortho_scale=scale\n scene.render", "cam.data.ortho_scale=scale\n cam.data.type='PERSP' if label=='cabin' else 'ORTHO';cam.data.lens=22;cam.data.clip_start=.05\n scene.render")
s=s.replace("cam.location=(-42,-48,27);", "cam.data.type='ORTHO';cam.location=(-42,-48,27);")
p.write_text(s,encoding='utf8')
p=Path('tools/package_config.py');s=p.read_text(encoding='utf-8-sig').replace("for n,m in [('door_left',6),('door_right',-6)]:parts.append(","for n,m in [(side+'_'+end,m) for side,m in [('door_left',6),('door_right',-6)] for end in ['front','aft']]:parts.append(")
s=s.replace("img.crop((230,120,1300,870)).resize((256,180)).save(R/'pack.png')", "thumb=Image.new('RGB',(256,256),(31,42,59));tile=img.crop((230,120,1300,870));tile.thumbnail((256,256));thumb.paste(tile,((256-tile.width)//2,(256-tile.height)//2));thumb.save(R/'pack.png')")
p.write_text(s,encoding='utf8')
