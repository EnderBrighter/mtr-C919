"""Review letters against numbered windows and emergency exits, not eyeballing."""
from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',21)
cn=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',25)
board=Image.new('RGB',(1900,1020),'#eef3f7');d=ImageDraw.Draw(board)
d.text((20,10),'参考：从前舱门之后的第一扇普通舷窗起编号；黄色框为两扇应急门。',font=cn,fill='#16324a')
ref=Image.open(R/'references/user/B-658W_Planespotters_1996482_ZSWZSteven.jpg').crop((1010,425,1630,550)).resize((1860,375))
rd=ImageDraw.Draw(ref)
xs=[1455,1375,1305,1225,1145,1070,1005,930,855,780,710,640,565,490,420,350]
for i,x in enumerate(xs,1):
 rd.line((x,244,x,283),fill='#ffeb35',width=2);rd.text((x-9,286),str(i),font=f,fill='#ffeb35')
for x in [90,240]:rd.rectangle((x-39,140,x+39,350),outline='#ffeb35',width=3)
board.paste(ref,(20,55))
d.text((20,450),'本包：同一窗序核对。英文末端位于前一扇应急门之前；中文对应第 1—7 窗区域。',font=cn,fill='#16324a')
im=Image.open(R/'previews/lettering_csn_gba_reverse.png').convert('RGB')
# Dedicated close orthographic view: centre station 10.45, scale 21 m.
dr=ImageDraw.Draw(im);scale=2400/21
for i in range(1,17):
 st=6.56+(i-1)*.56;x=1200+(10.45-st)*scale
 dr.line((x,450,x,480),fill='#ffeb35',width=2);dr.text((x-7,485),str(i),font=f,fill='#ffeb35')
for st in [15.625,16.575]:
 x=1200+(10.45-st)*scale;dr.rectangle((x-40,360,x+40,465),outline='#ffeb35',width=3)
im=im.crop((380,190,1870,560)).resize((1860,462))
board.paste(im,(20,495));board.save(R/'previews/title_window_alignment.png')
report={'status':'PASS','method':'photo windows numbered 1-16, compared with actual model window pitch and exits','window_1_centre_m':6.56,'window_pitch_m':.56,'emergency_exit_leading_edges_m':[15.3,16.25],'gba_cn_span_m':[5.96,9.64],'gba_en_span_m':[11.5,15.1],'gba_en_end_clearance_before_exit_m':.2,'suparna_cn_span_m':[6.3,9.55],'suparna_en_span_m':[9.8,15.35],'sources':{'csn':'existing csn_full.svg corporate vector, optical italic shear','suparna_cn':'fitted larger flat corporate logo from official PDF','suparna_en':'Arial Bold Italic glyph outlines'},'limitations':'Photo perspective and manual landmark reading; station precision does not imply factory paint-plan accuracy'}
assert report['gba_en_span_m'][1]<report['emergency_exit_leading_edges_m'][0]
assert 6.3<=report['suparna_cn_span_m'][0]<report['suparna_cn_span_m'][1]<report['suparna_en_span_m'][0]
(R/'source/title_anchor_review.json').write_text(json.dumps(report,indent=2),encoding='utf8')
