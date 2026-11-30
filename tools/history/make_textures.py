from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,math
from svg_marks import svg_mark
P=Path('assets/c919/models');P.mkdir(parents=True,exist_ok=True)
W,H=4096,2048
colors={'white':(238,242,245),'wing':(175,186,197),'metal':(117,136,154),'dark':(23,32,44),'rubber':(27,29,33),'glass':(29,60,78),'seat':(31,63,98),'floor':(72,80,91),'cream':(218,221,215),'red':(222,35,51),'green':(37,202,114),'lamp':(255,244,205),'blue':(10,63,126)}
font='C:/Windows/Fonts/msyh.ttc';latin='C:/Windows/Fonts/arialbd.ttf'
def textfit(d,box,t,fill,font=font):
 if not t:return
 x,y,w,h=box;f=ImageFont.truetype(font,128);bounds=d.textbbox((0,0),t,font=f);tw=bounds[2]-bounds[0];th=bounds[3]-bounds[1]
 # Match physical glyph aspect after projected UV mapping, never force-fit width.
 correction=(4096/38.9)/(700/4.6) if y<1400 else (1800/9)/(647/6.1)
 desired_w=tw/max(th,1)*h*correction
 if desired_w>w:h*=w/desired_w;desired_w=w
 tile=Image.new('RGBA',(tw+4,th+4));ImageDraw.Draw(tile).text((2-bounds[0],2-bounds[1]),t,font=f,fill=fill)
 tile=tile.resize((max(1,round(desired_w)),max(1,round(h))),Image.Resampling.LANCZOS)
 # Body -X side runs backwards in the UV map; flip only glyphs, not layout.
 if 700<=y<1400:tile=tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 d._image.alpha_composite(tile,(round(x),round(y)))
variants=[('cea','中国东方航空','CHINA EASTERN','B-919A',(16,51,105)),('cca','中国国际航空','AIR CHINA','B-919X',(190,25,39)),('csn','中国南方航空','CHINA SOUTHERN','B-919J',(18,66,133)),('comac','中国商用飞机有限责任公司','COMAC','B-001F',(42,125,173)),('comac_white','中国商用飞机有限责任公司','COMAC','B-001J',(133,188,34)),('csn_gba','中国南方航空','CHINA SOUTHERN','',(18,66,133)),('yangtze','金鹏航空','YANGTZE RIVER AIRLINES','',(204,83,24))]
for key,cn,en,reg,brand in variants:
 im=Image.new('RGBA',(W,H),colors['white']);d=ImageDraw.Draw(im)
 def xy(s,z,off=0):return (s/38.9*W,off+(6.3-z)/4.6*700)
 for side in range(2):
  off=side*700
  # Belly separation and realistic double cheatline where fitted.
  if key in ['cca','csn']:
   for z1,z2,c in [(3.75,4.01,(13,47,105)),(4.09,4.15,(13,47,105))]:
    a=xy(0,z2,off);b=xy(38.9,z1,off);d.rectangle((a[0],a[1],b[0],b[1]),fill=c)
  if key=='comac':
   d.polygon([xy(25,6.3,off),xy(38.9,6.3,off),xy(38.9,2.5,off),xy(30,4.5,off)],fill=brand)
   d.polygon([xy(29,6.3,off),xy(38.9,6.3,off),xy(38.9,3.6,off)],fill=(133,188,34))
  textfit(d,(6.4/38.9*W,off+110,600,53),cn,brand)
  textfit(d,(9.9/38.9*W,off+118,850,40),en,brand,latin)
  textfit(d,(29.0/38.9*W,off+150,440,45),reg,(32,39,49),latin)
  if key=='cea':
   d.rectangle((470,off+185,560,off+275),fill=(190,30,43));textfit(d,(478,off+200,74,55),'全球首架',(255,255,255))
  if key=='csn':textfit(d,(410,off+160,215,63),'C919',(205,31,42),latin)
  if key=='csn_gba':
   # Hand drawn vector interpretation; kept marked as simplified in game.
   for xx in range(W):
    st=xx/W;wave=40*math.sin(st*9)+35*math.sin(st*17)
    col=(18,168,210) if st<.48 else (231,137,191)
    d.line((xx,off+150+wave,xx,off+700),fill=col)
   for j,c in enumerate([(16,63,119),(45,148,188),(126,220,226)]):
    pts=[(xx,off+510+j*38+40*math.sin(xx/360+j)) for xx in range(0,W,8)];d.line(pts,fill=c,width=28)
   # Suspension bridge at forward fuselage, sea and sunrise.
   for xx in [1100,1430]:
    d.line((xx,off+225,xx,off+540),fill=(255,218,75),width=10)
    for yy in [270,320,370]:d.line((xx-32,off+yy,xx+32,off+yy),fill=(255,218,75),width=6)
    for target in range(xx-250,xx+251,50):d.line((xx,off+245,target,off+520),fill=(255,218,75),width=3)
   d.line((700,off+520,1760,off+520),fill=(255,218,75),width=12)
   d.ellipse((1750,off+400,1910,off+560),fill=(241,79,50))
   textfit(d,(1650,off+110,720,38),'大美湾区  十五运会',(255,255,255))
  for st in [4.65,31.05]:
   x,y=xy(st,5.40,off);x2,y2=xy(st+1,3.45,off);d.rounded_rectangle((x,y,x2,y2),radius=12,outline=(114,130,140),width=3);d.line((x+24,y2-44,x+53,y2-44),fill=(88,100,112),width=5)
  if key=='cca':
   d.rectangle((500,off+95,600,off+157),fill=(216,29,42));textfit(d,(512,off+105,35,30),'★',(255,221,57))
  # Cargo doors only on starboard; servicing hatches below cabin.
  if side==1:
   for s in [7.2,25.8]:
    x,y=xy(s,3.1,off);d.rounded_rectangle((x,y,x+190,y+135),radius=7,outline=(129,141,150),width=3);d.line((x+75,y+15,x+115,y+15),fill=(80,89,99),width=4)
  for s in [15.3,16.25]:
   x,y=xy(s,5.12,off);d.rounded_rectangle((x,y,x+67,y+188),radius=9,outline=(105,117,126),width=3);d.rectangle((x+24,y+160,x+44,y+164),fill=(180,35,35))
  # Small maintenance lines around radome.
  x,y=xy(1.4,3.9,off);d.line((x,off+260,x-45,off+410),fill=(153,164,171),width=2)
 # Vertical tail texture: UV projected into a rectangular panel.
 d.rectangle((0,1400,1800,2047),fill=(241,244,246) if key in ['cea','cca','yangtze'] else (0,142,202) if key.startswith('csn') else (141,196,30))
 if key=='cea':
  logo=svg_mark(Path('references/web/cea.svg'),700,(217,24,43,255))
  # The lower sweeping stroke is the blue part of the contemporary mark.
  px=logo.load()
  for yy in range(360,700):
   for xx in range(700):
    if px[xx,yy][3]:px[xx,yy]=(23,43,104,px[xx,yy][3])
  im.alpha_composite(logo.resize((530,305)),(1030,1590))
 elif key=='cca':
  logo=svg_mark(Path('references/web/cca.svg'),650,(204,28,43,255));im.alpha_composite(logo.resize((470,360)),(1070,1550))
 elif key.startswith('csn'):
  original=Image.open('references/web/csn_emblem.png').convert('RGBA');logo=original.crop((161,151,245,236)).resize((290,330),Image.Resampling.LANCZOS)
  # Source is a transparent official identity construction sheet; crop excludes guides.
  im.alpha_composite(logo,(1140,1580))
  if key=='csn_gba':
   d.polygon([(0,1900),(800,1470),(1800,1400),(1800,1570),(0,2047)],fill=(147,75,162))
   im.alpha_composite(logo,(1140,1580))
 elif key=='yangtze':
  # Swoosh reconstructed from the supplied side view. No unverified registration.
  d.polygon([(720,1520),(1470,1470),(1270,1640),(1080,1840),(780,1960),(940,1760)],fill=(200,78,22))
  d.polygon([(720,1680),(1260,1640),(1150,1750),(760,1870),(1010,1740)],fill=(26,46,103))
 else:
  d.line((400,2040,1470,1400),fill=(255,255,255),width=24)
  textfit(d,(820,1560,700,170),'C919',(255,255,255),latin)
 for i,(n,c) in enumerate(colors.items()):
  x=2048+(i%8)*240;y=1440+(i//8)*240;d.rectangle((x,y,x+235,y+235),fill=(*c,75) if n=='glass' else (*c,255))
 im.save(P/(key+'.png'))
Path('source/texture_palette.json').write_text(json.dumps(list(colors)),encoding='utf8')
print('7 atlases generated')
