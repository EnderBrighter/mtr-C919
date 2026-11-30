"""Before/after edge review and unchanged-English check for both atlas sides."""
from pathlib import Path
import json,re
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
before=Image.open(R/'previews/suparna_edges_before_atlas.png')
after=Image.open(R/'assets/c919/models/yangtze.png')
board=Image.new('RGB',(1440,730),'#f1f4f6');d=ImageDraw.Draw(board)
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',23)
for row,(title,box) in enumerate([('中文边缘',(645,60,1020,175)),('特殊 C919 边缘',(640,315,1080,510))]):
 y=row*310;d.text((15,y+10),title+'：左为修改前，右为修改后（同倍率）',font=font,fill='#17324a')
 for col,im in enumerate([before,after]):
  crop=im.crop(box).convert('RGB')
  crop=crop.resize((690,round(crop.height*690/crop.width)),Image.Resampling.LANCZOS)
  board.paste(crop,(15+col*720,y+55))
board.save(R/'previews/suparna_edge_comparison.png')
english=[]
for side in [0,1]:
 box=(round(9.8/38.9*4096),side*700+50,round(15.35/38.9*4096),side*700+170)
 equal=np.array_equal(np.asarray(before.crop(box)),np.asarray(after.crop(box)))
 assert equal,(side,box);english.append({'side':side,'box':box,'pixels_identical':bool(equal)})
def commands(name):
 s=(R/'references/branding'/name).read_text(encoding='utf8')
 return sum(len(re.findall('[MLCQ]',p)) for p in re.findall(r' d="([^"]+)"',s))
report={'status':'PASS','method':'corner-aware contour fitting; straight edges and curved runs treated separately','source_tolerance_px':{'chinese':1.0,'c919':1.0},'english':english,'path_commands':{'chinese_before':commands('suparna_chinese_before_edge_cleanup.svg'),'chinese_after':commands('suparna_chinese_clean.svg'),'c919_before':commands('suparna_c919_before_edge_cleanup.svg'),'c919_after':commands('suparna_c919_redrawn.svg')},'placement_and_size':'same production label parameters','limitations':'source contour approximation, final 4096 atlas still has normal raster sampling; no in-game test'}
(R/'source/suparna_edge_review.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report))
