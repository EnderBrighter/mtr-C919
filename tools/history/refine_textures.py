from pathlib import Path
p=Path('tools/make_textures.py');s=p.read_text(encoding='utf-8-sig')
s=s.replace('import json,math','import json,math\nfrom svg_marks import svg_mark')
s=s.replace("('comac','中国商飞','COMAC C919','DEMONSTRATOR',(42,125,173))]","('comac','中国商用飞机有限责任公司','COMAC','B-001F',(42,125,173)),('comac_white','中国商用飞机有限责任公司','COMAC','B-001J',(133,188,34)),('csn_gba','中国南方航空','CHINA SOUTHERN','',(18,66,133)),('yangtze','金鹏航空','YANGTZE RIVER AIRLINES','',(204,83,24))]")
s=s.replace("im=Image.new('RGB'","im=Image.new('RGBA'")
s=s.replace("if key in ['cca','csn']:","if key in ['cca','csn']:")
s=s.replace("[(3.55,3.72,brand),(3.80,3.86,brand)]","[(3.75,4.01,(13,47,105)),(4.09,4.15,(13,47,105))]")
s=s.replace("textfit(d,(6.3/38.9*W,off+85,1100,65),cn,brand)","textfit(d,(6.3/38.9*W,off+112,630,36),cn,brand)")
s=s.replace("textfit(d,(7/38.9*W,off+165,950,30),en,brand,latin)","textfit(d,(12.7/38.9*W,off+115,850,28),en,brand,latin)")
s=s.replace("if key=='csn':textfit", "if key=='csn':textfit")
# Draw side art before common outlines.
needle="  # Cargo doors only"
insert='''  if key=='csn_gba':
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
  # Cargo doors only'''
s=s.replace(needle,insert)
start=s.index(" d.rectangle((0,1400,1800,2047)");end=s.index(" for i,(n,c)",start)
s=s[:start]+''' d.rectangle((0,1400,1800,2047),fill=(241,244,246) if key in ['cea','cca','yangtze'] else (0,142,202) if key.startswith('csn') else (141,196,30))
 if key=='cea':
  logo=svg_mark(Path('references/web/cea.svg'),700,(217,24,43,255))
  # The lower sweeping stroke is the blue part of the contemporary mark.
  px=logo.load()
  for yy in range(360,700):
   for xx in range(700):
    if px[xx,yy][3]:px[xx,yy]=(23,43,104,px[xx,yy][3])
  im.alpha_composite(logo.resize((820,460)),(700,1510))
 elif key=='cca':
  logo=svg_mark(Path('references/web/cca.svg'),650,(204,28,43,255));im.alpha_composite(logo.resize((660,490)),(800,1490))
 elif key.startswith('csn'):
  original=Image.open('references/web/csn_emblem.png').convert('RGBA');logo=original.crop((161,151,245,236)).resize((410,440),Image.Resampling.LANCZOS)
  # Source is a transparent official identity construction sheet; crop excludes guides.
  im.alpha_composite(logo,(1000,1530))
  if key=='csn_gba':
   d.polygon([(0,1900),(800,1470),(1800,1400),(1800,1570),(0,2047)],fill=(147,75,162))
   im.alpha_composite(logo,(1000,1530))
 elif key=='yangtze':
  # Swoosh reconstructed from the supplied side view. No unverified registration.
  d.polygon([(720,1520),(1470,1470),(1270,1640),(1080,1840),(780,1960),(940,1760)],fill=(200,78,22))
  d.polygon([(720,1680),(1260,1640),(1150,1750),(760,1870),(1010,1740)],fill=(26,46,103))
 else:
  d.line((400,2040,1470,1400),fill=(255,255,255),width=24)
  textfit(d,(820,1560,700,170),'C919',(255,255,255),latin)
 # Mark lettering on the starboard side is mirrored in the UV drawing so it reads
 # naturally when seen from outside the aircraft; geometry remains symmetric.
 for x,y,w,h in [(6.3/38.9*W,112,630,36),(12.7/38.9*W,115,850,28),(29.8/38.9*W,390,440,36),(478,200,74,55),(410,160,215,63)]:
  box=(int(x),int(700+y),int(x+w),int(700+y+h));tile=im.crop(box).transpose(Image.Transpose.FLIP_LEFT_RIGHT);im.paste(tile,box)
''' + s[end:]
s=s.replace("d.rectangle((x,y,x+235,y+235),fill=c)","d.rectangle((x,y,x+235,y+235),fill=(*c,75) if n=='glass' else (*c,255))")
s=s.replace("print('4 atlases generated')","print('7 atlases generated')")
p.write_text(s,encoding='utf8')
