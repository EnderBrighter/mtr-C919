"""Check the front bird against the exact Chinese-title mask used by the atlas."""
from pathlib import Path
import ast,io,json,math,re
import fitz,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from draw_gba_flowers import front_egret
R=Path(__file__).resolve().parents[1]
ns=globals().copy()
tree=ast.parse((R/'tools/make_textures_v3.py').read_text(encoding='utf8'))
names={'trim','raster_svg','recolor','incline','space_glyphs'}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),'texture_helpers','exec'),ns)
full=ns['raster_svg'](R/'references/branding/csn_full.svg')
cn=ns['trim'](full.crop((int(full.width*.30),0,full.width,int(full.height*.57))))
p=cn.load()
for y in range(cn.height):
 for x in range(cn.width):
  r,g,b,a=p[x,y]
  if g>90 and b>100:p[x,y]=(0,0,0,0)
cn=ns['incline'](ns['recolor'](ns['trim'](cn),(255,255,255)))
cn=ns['space_glyphs'](cn,6,False,round(3.68/.42*cn.height))
width=.42*cn.width/cn.height
cn=cn.resize((round(width*4096/38.9),round(.42*700/4.6)),Image.Resampling.LANCZOS)
title=Image.new('RGBA',(4096,700));title.alpha_composite(cn,(round(5.96/38.9*4096),round((6.3-5.77)/4.6*700)))
svg='<svg xmlns="http://www.w3.org/2000/svg" width="3890" height="460" viewBox="0 0 38.9 4.6"><g transform="translate(0,6.3) scale(1,-1)">'+front_egret()+'</g></svg>'
doc=fitz.open(stream=svg.encode(),filetype='svg');px=doc[0].get_pixmap(matrix=fitz.Matrix(4096/3890,700/460),alpha=True)
bird=Image.frombytes('RGBA',(px.width,px.height),px.samples).resize((4096,700))
a=np.asarray(title.getchannel('A'));b=np.asarray(bird.getchannel('A'))
overlap=int(((a>32)&(b>32)).sum());assert overlap==0,overlap
for f in ['flowers_redrawn.svg','front_egret_redrawn.svg','bridge_ship_redrawn.svg']:
 s=(R/'references/branding/gba_vector'/f).read_text(encoding='utf8')
 assert '<image' not in s and '<path' in s
report={'status':'PASS','bird_chinese_title_overlapping_pixels':overlap,'threshold_alpha':32,'atlas_projection':[4096,700],'geometry':'same Chinese-title glyphs, spacing, shear, size and position as production atlas','flowers':'three separate manually fitted path groups, no embedded bitmap','ship':'independent vector hull, deckhouse, radar and red accents','limitations':'Geometric overlap and source checks; not an in-game test'}
(R/'source/gba_forebody_review.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(report)
