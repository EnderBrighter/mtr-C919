"""Numbered-window evidence boards for the remaining fuselage wordmarks."""
from pathlib import Path
import json,zipfile,hashlib
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
layout=json.loads((R/'source/remaining_title_layout.json').read_text(encoding='utf8'))
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',25)
small=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',19)
rows={'cea':145,'cca':263,'csn':423,'comac':843,'comac_white':161,'comac_express':294}
orientation={'cea':1,'cca':1,'csn':-1,'comac':-1,'comac_white':1,'comac_express':1}
report={'status':'PASS','scope':'manual photo landmark alignment plus layout/render checks; not factory paint dimensions','window_1_station_m':6.56,'window_pitch_m':.56,'emergency_exit_leading_edges_m':[15.3,16.25],'schemes':{}}
for key,raw in layout.items():
 data=layout[raw['same_as']] if 'same_as' in raw else raw
 side=orientation[raw.get('same_as',key)];suffix='left' if side==1 else 'right'
 for sf in ['left','right']:assert (R/f'previews/titles_{key}_{sf}.png').is_file()
 b=Image.new('RGB',(2040,1530 if key=='cca' else 1100),'#edf3f7');d=ImageDraw.Draw(b)
 d.text((20,10),key+'｜参考局部：从前舱门后的第一扇普通舷窗起编号（只作窗位比对）。',font=font,fill='#17324a')
 box=data['reference_crop'];ref=Image.open(R/data['reference']).convert('RGB').crop(box)
 scale=min(2000/ref.width,380/ref.height)
 ref=ref.resize((round(ref.width*scale),round(ref.height*scale)),Image.Resampling.LANCZOS);rd=ImageDraw.Draw(ref)
 row=rows[raw.get('same_as',key)]
 for i,x in enumerate(data['reference_windows'],1):
  xx=(x-box[0])*scale;yy=(row-box[1])*scale
  if 0<=xx<ref.width:
   rd.line((xx,yy+12,xx,yy+35),fill='#e8bd00',width=2);rd.text((xx-7,yy+37),str(i),font=small,fill='#a87800')
 b.paste(ref,(20,60));y=max(460,70+ref.height)
 d.text((20,y),'本包新渲染：同一窗序；字号、间距、位置按该方案单独校准。',font=font,fill='#17324a');y+=48
 im=Image.open(R/f'previews/titles_{key}_{suffix}.png').convert('RGB');md=ImageDraw.Draw(im)
 for i in range(1,17):
  st=6.56+(i-1)*.56;xx=1100+side*(st-11.05)*100
  md.line((xx,374,xx,420),fill='#ffe135',width=2);md.text((xx-8,425),str(i),font=small,fill='#ffe135')
 for st in [15.625,16.575]:
  xx=1100+side*(st-11.05)*100;md.rectangle((xx-36,305,xx+36,385),outline='#ffe135',width=2)
 im=im.crop((220,140,2020,510)).resize((2000,411));b.paste(im,(20,y));y+=430
 if key=='cca':
  d.text((20,y),'国航后部：中国国际航空公司，八字置于应急门组之后；两侧均补齐。',font=font,fill='#17324a');y+=48
  im=Image.open(R/'previews/titles_cca_aft_left.png').convert('RGB').crop((170,170,1630,480)).resize((2000,425));b.paste(im,(20,y));y+=445
 b.crop((0,0,2040,y+20)).save(R/f'previews/title_windows_{key}.png')
 fields={k:v for k,v in data.items() if isinstance(v,list) and len(v)==4 and k not in ['reference_crop']}
 for field,values in fields.items():
  st,top,h,width=values;assert 0<st<38.9 and .1<h<1 and st+width<38.9
 if 'cn' in fields and 'en' in fields:
  a=fields['cn'];e=fields['en'];assert a[0]+a[3]<=e[0] or e[0]+e[3]<=a[0]
 report['schemes'][key]={'reference':data['reference'],'placements':fields,'window_positions':{k:[round((v[0]-6.56)/.56+1,2),round((v[0]+v[3]-6.56)/.56+1,2)] for k,v in fields.items()},'notes':data['notes']}
# Preserve the two schemes already refined in the preceding user turns.
with zipfile.ZipFile(R/'dist/C919-MTR4-1.20.4.zip') as z:
 for key in ['csn_gba','yangtze']:
  rel=f'assets/c919/models/{key}.png';equal=z.read(rel)==(R/rel).read_bytes();assert equal,key
  report.setdefault('previously_refined_textures_unchanged',{})[key]=equal
(R/'source/remaining_title_review.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(f'PASS: {len(layout)} layouts, both-side renders, separated titles, and protected GBA/Suparna textures')
