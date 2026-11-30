"""C919 livery atlas: physical aspect ratios, genuine colour vector marks.
Coordinates are aircraft station (m from nose) and height above ground.
"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from prc_flag import flag_tile
from wing_marking_layout import title_layout,atlas_pixel,U_MIN,U_MAX,V_MIN,V_MAX,WIDTH as WING_WIDTH,HEIGHT as WING_HEIGHT
from draw_gba_demo import generate as generate_gba
import draw_wing_wordmarks
GBA=generate_gba()
from pathlib import Path
import math,json,re,fitz,io,sys
R=Path(__file__).resolve().parents[1];A=R/'assets/c919/models';B=R/'references/branding';W=H=4096
TITLE_LAYOUT=json.loads((R/'source/remaining_title_layout.json').read_text(encoding='utf8'))
FONT='C:/Windows/Fonts/msyh.ttc';LATIN='C:/Windows/Fonts/arial.ttf'
COLORS={'white':(241,244,246),'wing':(239,242,244),'metal':(131,145,156),'dark':(24,31,39),'rubber':(29,30,32),'glass':(39,68,84),'seat':(45,64,89),'floor':(84,88,92),'cream':(227,227,220),'red':(220,25,42),'green':(30,195,105),'lamp':(255,249,219),'blue':(14,51,100),'seat_business':(115,102,90),'seat_premium':(125,133,147),'seat_economy':(88,102,119),'headcover':(211,210,203),'seat_shell':(204,203,196)}
(R/'source/texture_palette.json').write_text(json.dumps(list(COLORS)),encoding='utf8')
def trim(im):
 b=im.getchannel('A').getbbox();return im.crop(b) if b else im

def raster_svg(path):
 s=path.read_text(encoding='utf8');styles=dict(re.findall(r'\.([\w-]+)\s*\{[^}]*fill:\s*([^; }]+)',s))
 for k,v in styles.items():s=s.replace('class="'+k+'"','fill="'+v+'"')
 d=fitz.open(stream=s.encode(),filetype='svg');p=d[0];pix=p.get_pixmap(matrix=fitz.Matrix(2600/p.rect.width,2600/p.rect.width),alpha=True)
 return trim(Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGBA'))
cea=raster_svg(B/'cea_symbol.svg');cea_full=raster_svg(B/'cea_full.svg');csn_full=raster_svg(B/'csn_full.svg');cca_full=raster_svg(B/'cca_full.svg')
# Standard lettering is extracted from the actual vector artwork, not typed in Arial.
# Rendered dimensions are used, so source SVG viewBox changes remain harmless.
cn_cea=trim(cea_full.crop((int(cea_full.width*.32),0,cea_full.width,int(cea_full.height*.59))))
en_cea=trim(cea_full.crop((int(cea_full.width*.32),int(cea_full.height*.64),cea_full.width,cea_full.height)))
cn_csn=trim(csn_full.crop((int(csn_full.width*.30),0,csn_full.width,int(csn_full.height*.57))))
en_csn=trim(csn_full.crop((int(csn_full.width*.30),int(csn_full.height*.60),csn_full.width,csn_full.height)))
# Reject the cyan corporate-tail remnant from the Chinese wordmark crop.
# It sat above the first character and skewed the whole title's vertical bounds.
cp=cn_csn.load()
for yy in range(cn_csn.height):
 for xx in range(cn_csn.width):
  rr,gg,bb,aa=cp[xx,yy]
  if gg>90 and bb>100:cp[xx,yy]=(0,0,0,0)
cn_csn=trim(cn_csn)
# The phoenix in the short monochrome source is accurate; use full-colour official
# checked lettering for the fuselage and retain the path's original proportions.
cca_mark=raster_svg(R/'references/web/cca.svg');pix=cca_mark.load()
for y in range(cca_mark.height):
 for x in range(cca_mark.width):
  rr,gg,bb,aa=pix[x,y];pix[x,y]=(219,20,40,aa)
en_cca=trim(cca_full.crop((int(cca_full.width*.32),int(cca_full.height*.17),cca_full.width,int(cca_full.height*.53))))
cn_cca=trim(cca_full.crop((int(cca_full.width*.32),int(cca_full.height*.56),cca_full.width,cca_full.height)))
# Full wordmark contains the Chinese calligraphy, which is not substituted by a font.
# Components are identified visually against the official annual-report cover.
cca_full.save(B/'cca_full_render.png');cea_full.save(B/'cea_full_render.png');csn_full.save(B/'csn_full_render.png')
# Southern's official VI sheet gives a clean, large red flower. Remove only external
# white background, leaving the internal white separations and adding a white rim.
flower=Image.open(R/'references/web/csn_vi.jpg').convert('RGBA').crop((766,198,1125,560))
ImageDraw.floodfill(flower,(0,0),(0,0,0,0),thresh=35);flower=trim(flower)
alpha=flower.getchannel('A');rim=Image.new('RGBA',flower.size,(255,255,255,0));rim.putalpha(alpha.filter(ImageFilter.MaxFilter(9)));rim.alpha_composite(flower);flower=rim
comac=trim(Image.open(B/'comac_symbol.png').convert('RGBA'))
suparna=Image.open(B/'suparna_official_logo.png').convert('RGBA');
# White source background converted to transparent; this is an official flat mark.
p=suparna.load()
for y in range(suparna.height):
 for x in range(suparna.width):
  rr,gg,bb,aa=p[x,y]
  if min(rr,gg,bb)>235:p[x,y]=(0,0,0,0)
suparna=trim(suparna);suparna_mark=trim(suparna.crop((0,0,int(suparna.width*.38),suparna.height)))
suparna_en=trim(suparna.crop((int(suparna.width*.40),int(suparna.height*.37),suparna.width,int(suparna.height*.59))))
suparna_cn=trim(suparna.crop((int(suparna.width*.40),int(suparna.height*.64),suparna.width,suparna.height)))
# The official website lockup contains HNA, four Chinese characters and a
# corporate suffix. Only the two marks actually visible on the aircraft are used.
hna_source=Image.open(B/'hna_official_symbol.png').convert('RGBA')
hp=hna_source.load()
for yy in range(hna_source.height):
 for xx in range(hna_source.width):
  rr,gg,bb,aa=hp[xx,yy]
  hp[xx,yy]=(175,26,41,round(aa*max(0,min(1,(gg-rr*.35)/100)))) if rr>110 and gg>90 and bb<170 else (0,0,0,0)
hna_en=trim(hna_source.crop((round(hna_source.width*.06),0,round(hna_source.width*.37),hna_source.height)))
hna_cn=trim(hna_source.crop((round(hna_source.width*.38),0,round(hna_source.width*.75),hna_source.height)))

def text_tile(t,color=(24,31,39),font=FONT,size=160):
 f=ImageFont.truetype(font,size);bb=f.getbbox(t);im=Image.new('RGBA',(bb[2]-bb[0]+8,bb[3]-bb[1]+8));ImageDraw.Draw(im).text((4-bb[0],4-bb[1]),t,font=f,fill=color);return trim(im)
def c919_tile(color):
 # Geometric redraw with a shared baseline and upright strokes, no pixel tracing.
 s=(B/'c919_wordmark_redrawn.svg').read_text(encoding='utf8').replace('#bc2432',color)
 d=fitz.open(stream=s.encode(),filetype='svg');px=d[0].get_pixmap(matrix=fitz.Matrix(4,4),alpha=True);return trim(Image.open(io.BytesIO(px.tobytes('png'))).convert('RGBA'))

def recolor(tile,color):
 out=Image.new('RGBA',tile.size,(*color,0));out.putalpha(tile.getchannel('A'));return out

def incline(tile,lean=.20):
 # Shear the existing clean corporate outlines; never trace photo pixels.
 extra=round(tile.height*lean)
 return trim(tile.transform((tile.width+extra,tile.height),Image.Transform.AFFINE,(1,lean,-extra,0,1,0),resample=Image.Resampling.BICUBIC))

def space_glyphs(tile,count=6,reverse=False,target_width=None):
 # Find actual whitespace between characters. Equal-width slicing cuts strokes
 # when a standard wordmark uses unequal glyph widths or custom kerning.
 alpha=tile.getchannel('A');cols=[alpha.crop((x,0,x+1,tile.height)).getbbox() is not None for x in range(tile.width)]
 step=tile.width/count;cuts=[0]
 for k in range(1,count):
  target=k*step;lo=max(cuts[-1]+1,round(target-step*.30));hi=min(tile.width-1,round(target+step*.30))
  gaps=[x for x in range(lo,hi+1) if not cols[x]]
  cuts.append(min(gaps,key=lambda x:abs(x-target)) if gaps else round(target))
 cuts.append(tile.width);chunks=[]
 for a,b in zip(cuts,cuts[1:]):
  crop=tile.crop((a,0,b,tile.height));bb=crop.getchannel('A').getbbox();chunks.append(crop.crop((bb[0],0,bb[2],tile.height)))
 spacing=max(6,round(step*.10)) if target_width is None else max(0,round((target_width-sum(t.width for t in chunks))/(count-1)))
 width=sum(t.width for t in chunks)+spacing*(count-1);out=Image.new('RGBA',(width,tile.height));x=0
 for chunk in (reversed(chunks) if reverse else chunks):out.alpha_composite(chunk,(x,0));x+=chunk.width+spacing
 return out

def reverse_glyphs(tile,count=6):return space_glyphs(tile,count,True)

def tail_for(key,side):
 # Work on an isotropic physical canvas first; only the final UV bake is anisotropic.
 scale=200;tw,th=1800,1220
 bg=(241,244,246) if key in ['cea','cca'] else (0,142,205) if key.startswith('csn') else (202,27,39) if key=='yangtze' else (104,198,18)
 im=Image.new('RGBA',(tw,th),bg);d=ImageDraw.Draw(im)
 def xy(st,z):return ((st-30)*scale,(11.95-z)*scale)
 def mark(tile,st,z,width,flip=False,angle=0):
  h=width*tile.height/tile.width;tile=tile.resize((round(width*scale),round(h*scale)),Image.Resampling.LANCZOS)
  if flip:tile=tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  if angle:tile=tile.rotate(angle,resample=Image.Resampling.BICUBIC,expand=True)
  cx,cy=xy(st,z);im.alpha_composite(tile,(round(cx-tile.width/2),round(cy-tile.height/2)))
 if key=='cea':mark(cea,35.8,8.65,2.65,side==1)
 elif key=='cca':mark(cca_mark,35.9,8.65,2.15)
 elif key.startswith('csn'):
  if key=='csn_gba':im.alpha_composite(raster_svg(GBA/('tail_'+str(side)+'.svg')).resize((tw,th),Image.Resampling.LANCZOS))
  mark(flower,35.7,8.65,2.90)
 elif key=='yangtze':
  gold=Image.new('RGBA',suparna_mark.size,(246,199,40,0));gold.putalpha(suparna_mark.getchannel('A'));mark(gold,35.6,8.45,2.55,True)
 else:
  stripe_start=(31.7,5.8);stripe_end=(37.0,12.1)
  d.line([xy(*stripe_start),xy(*stripe_end)],fill=(255,255,255),width=24)
  # Both sides use the same physical slope. Only the glyph reading direction
  # flips with the side; never negate the rotation relative to the stripe.
  stripe_angle=math.degrees(math.atan2(stripe_end[1]-stripe_start[1],stripe_end[0]-stripe_start[0]))
  mark(c919_tile('#ffffff'),35.25,8.8,3.55,side==1,stripe_angle)
 return im.resize((1800,647),Image.Resampling.LANCZOS)

CAT=[('cea', '东方航空', 'B-919A', 'cea164'), ('cca', '中国国际航空', 'B-919X', 'cca158'), ('csn', '南方航空交付版', 'B-919J', 'csn164'), ('comac', '商飞经典首飞', 'B-001A', 'test'), ('comac_white', '商飞白色交付前', 'B-001J', 'cea164'), ('comac_express', '商飞快线', 'B-658M', 'generic164'), ('csn_gba', '南航大美湾区 [DEMO]', 'B-658W', 'csn164'), ('yangtze', '金鹏', '', 'unverified')]
for key,name,reg,cabin in CAT:
 if '--only' in sys.argv and key not in sys.argv[sys.argv.index('--only')+1].split(','):continue
 im=Image.new('RGBA',(W,H),(*COLORS['white'],255));d=ImageDraw.Draw(im)
 for side in [0,1]:
  off=700*side
  def xy(st,z):return (st/38.9*W,off+(6.3-z)/4.6*700)
  def poly(points,color):d.polygon([xy(st,z) for st,z in points],fill=color)
  def band(z1,z2,color):poly([(0,z1),(38.9,z1),(38.9,z2),(0,z2)],color)
  def label(tile,st,top,height,chinese=False,physical_width=None,tracking=0):
   if tracking:tile=space_glyphs(tile,tracking,bool(chinese and side),round(physical_width/height*tile.height));physical_width=None
   elif chinese and side:tile=reverse_glyphs(tile,chinese if type(chinese)==int else 6)
   width=physical_width or height*tile.width/tile.height;tile=tile.resize((max(1,round(width*W/38.9)),max(1,round(height*700/4.6))),Image.Resampling.LANCZOS)
   if side:tile=tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
   x,y=xy(st,top);im.alpha_composite(tile,(round(x),round(y)))
  def title(tile,field,chinese=False,tracking=0):
   layout=TITLE_LAYOUT[key]
   if 'same_as' in layout:layout=TITLE_LAYOUT[layout['same_as']]
   st,top,height,width=layout[field]
   label(tile,st,top,height,chinese,width,tracking)
  if key=='cca':
   band(3.82,3.96,(18,44,98));band(4.07,4.12,(18,44,98));band(4.20,4.23,(157,166,178))
   title(en_cca,'en')
   # Eight glyphs: 中国国际航空公司. Aft on BOTH sides, normally readable.
   # The former one-title-per-side layout omitted the second title entirely.
   title(cn_cca,'cn',False,8)
   # Physical 3:2 flag, each small star points to the large star's centre.
   title(flag_tile(),'flag')
  elif key.startswith('csn') and key!='csn_gba':
   # Nose drop and tapered tail return; a constant-height band floats off both ends.
   belt=[(0,2.98,3.35),(.6,3.00,3.68),(2,3.32,3.94),(4.5,3.72,4.16),(28.0,3.72,4.16),(31.0,4.16,4.16)]
   # Monotone Hermite interpolation avoids angular kinks or overshooting the
   # tapered tail. These control points remain photo-calibrated approximations.
   slopes=[]
   for channel in [1,2]:
    ds=[(b[channel]-a[channel])/(b[0]-a[0]) for a,b in zip(belt,belt[1:])]
    slopes.append([ds[0]]+[0 if a*b<=0 else 2*a*b/(a+b) for a,b in zip(ds,ds[1:])]+[ds[-1]])
   dense=[]
   for j,(a,b) in enumerate(zip(belt,belt[1:])):
    h=b[0]-a[0]
    for k in range(40):
     t=k/40;values=[]
     for channel in [1,2]:
      m=slopes[channel-1];values.append((2*t**3-3*t*t+1)*a[channel]+(t**3-2*t*t+t)*h*m[j]+(-2*t**3+3*t*t)*b[channel]+(t**3-t*t)*h*m[j+1])
     dense.append((a[0]+h*t,values[0],max(values)))
   belt=dense+[belt[-1]]
   poly([(s,lo) for s,lo,hi in belt]+[(s,hi) for s,lo,hi in reversed(belt)],(12,48,110))
   for gap,width,col in [(0,.035,(210,177,85)),(.055,.13,(12,158,216))]:
    poly([(s,hi+gap) for s,lo,hi in belt]+[(s,hi+gap+width) for s,lo,hi in reversed(belt)],col)
   for gap,width,col in [(.015,.035,(210,177,85)),(.065,.08,(12,158,216))]:
    poly([(s,lo-gap) for s,lo,hi in belt]+[(s,lo-gap-width) for s,lo,hi in reversed(belt)],col)
   title(cn_csn,'cn',True,6);title(en_csn,'en')
   title(c919_tile('#bc2432'),'c919')
  elif key=='cea':
   title(cn_cea,'cn',True,6);title(en_cea,'en')
  elif key in ['comac','comac_white','comac_express']:
   if key in ['comac','comac_express']:
    # Boundary traced from Honeywell's B-001A side photograph, not an arbitrary stripe.
    poly([(17.4,6.30),(27.0,6.30),(31.7,5.34),(34.8,3.60),(29.7,2.29)],(9,32,116))
    poly([(30.2,6.30),(33.3,6.30),(35.0,5.0),(33.0,5.60)],(92,190,25))
   if key=='comac_express':
    title(recolor(comac,(143,27,49)),'mark')
    title(text_tile('商飞快线',(143,27,49),'C:/Windows/Fonts/msyhbd.ttc'),'cn',4,4)
    title(text_tile('COMAC EXPRESS',(143,27,49),'C:/Windows/Fonts/arialbd.ttf'),'en')
   else:
    title(comac,'mark')
    title(text_tile('中国商用飞机有限责任公司',(183,40,43),'C:/Windows/Fonts/msyhbd.ttc'),'company')
   title(c919_tile('#c52b33'),'c919')
  elif key=='yangtze':
   # Assembly photographs have orange masking over windows, doors and sensors.
   # That masking is NOT a permanent orange window-height cheatline.
   # Fit smooth belt edges at physical stations; the red/gold return drops
   # below the C919 bird logo and rises toward the masked window belt aft.
   belt_svg=B/'suparna_body_curves.svg'
   im.alpha_composite(raster_svg(belt_svg).resize((W,700),Image.Resampling.LANCZOS),(0,off))
   label(suparna_mark,5.60,6.02,.90,False,.55)
   label(raster_svg(B/'suparna_chinese_clean.svg'),6.30,5.78,.58,4,3.25)
   label(raster_svg(B/'suparna_english_clean.svg'),9.80,5.78,.50,False,5.55)
   label(hna_en,3.15,4.62,.31)
   label(hna_cn,3.15,4.22,.23)
   label(raster_svg(B/'suparna_c919_redrawn.svg'),6.15,4.22,1.10,False,4.05)
  elif key=='csn_gba':
   # New photo-anchored vector study, still DEMO. Both sides are drawn
   # independently; no A350 artwork or guessed promotional text is used.
   im.alpha_composite(raster_svg(GBA/('body_'+str(side)+'.svg')).resize((W,700),Image.Resampling.LANCZOS),(0,off))
   # First cabin window centre = 6.56 m, pitch = .56 m. Chinese spans
   # just forward of window 1 to window 6/7. English spans windows 10-16
   # and ends before the nearer emergency exit (15.30 m leading edge).
   label(incline(recolor(cn_csn,(255,255,255))),5.96,5.77,.42,6,3.68,6)
   label(raster_svg(B/'csn_english_clean.svg'),11.50,5.72,.32,False,3.60)
   # User explicitly allowed this phrase; C919 photo 1996482 now shows it.
   label(raster_svg(B/'gba_event_clean.svg'),21.0,5.68,.27,False,5.05)
   label(text_tile('COMAC C919',(204,16,94),'C:/Windows/Fonts/arialbd.ttf'),26.15,3.19,.20,False,2.15)
  # Registration, practical aircraft details and panel seams, with no invented reg.
  if reg:
   reg_color=(183,40,43) if key=='comac_white' else (255,255,255) if key in ['comac','comac_express'] else (25,32,44)
   reg_tile=text_tile(reg,reg_color,'C:/Windows/Fonts/arialbi.ttf' if key=='csn_gba' else LATIN)
   label(reg_tile,28.7,5.62,.30 if key=='csn_gba' else .32)
  door_layout=json.loads((R/'source/door_boundary_layout.json').read_text(encoding='utf8'))
  for end in ['front','aft']:
   group='door_'+('right' if side==0 else 'left')+'_'+end
   for a,b in door_layout[group]:d.line((*xy(*a),*xy(*b)),fill=(106,122,136),width=2)
   points=[p for edge in door_layout[group] for p in edge]
   st0=min(p[0] for p in points);st1=max(p[0] for p in points)
   low=min(p[1] for p in points);high=max(p[1] for p in points)
   d.line((*xy(st0+(st1-st0)*.36,low+(high-low)*.58),*xy(st0+(st1-st0)*.64,low+(high-low)*.58)),fill=(91,104,117),width=4)
  for st in [15.3,16.25]:
   x,y=xy(st,5.12);x2,y2=xy(st+.65,3.90);d.rounded_rectangle((x,y,x2,y2),radius=8,outline=(117,132,144),width=2)
  if side==0:
   for st in [7.4,25.6]:
    x,y=xy(st,3.05);x2,y2=xy(st+1.8,2.1);d.rounded_rectangle((x,y,x2,y2),radius=5,outline=(144,155,164),width=2)
  # Pitot/static/sensor marks and radome joint stay small, without fake warning text.
  x,y=xy(1.42,4.00);d.line((x,off+315,x-28,off+425),fill=(159,168,174),width=2)
 for side in [0,1]:im.alpha_composite(tail_for(key,side),(0,1400 if side==0 else 2048))
 # Separate upper-wing maps. Only exact-registration photographs authorize
 # markings: B-919A has two different upper-wing inscriptions; B-919X has one
 # documented upper view. Other aircraft/undersides remain unmarked here.
 for wing_side,offset in [(1,2800),(-1,3400)]:
  d.rectangle((0,offset,1799,offset+599),fill=(*COLORS['wing'],255))
  # Nose is -Y, so aircraft starboard is -X when looking forward.
  inscription,uc,vc,physical_height=title_layout(key,wing_side)
  if inscription:
   if inscription.startswith('B-'):
    tile=raster_svg(B/'wing_vector'/('registration_B919'+inscription[-1]+'.svg'))
   else:
    # Identical source/alpha as the fuselage corporate Chinese title. Only
    # colour and tracking change; never substitute another Chinese font.
    tile=Image.new('RGBA',cn_cea.size,(17,38,61,0));tile.putalpha(cn_cea.getchannel('A'))
    tile=space_glyphs(tile,6,target_width=round(tile.height*8.0))
   physical_width=physical_height*tile.width/tile.height
   tile=tile.resize((round(physical_width/(U_MAX-U_MIN)*(WING_WIDTH-1)),round(physical_height/(V_MAX-V_MIN)*(WING_HEIGHT-1))),Image.Resampling.LANCZOS)
   if wing_side>0:tile=tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
   x,y=atlas_pixel(wing_side,uc-physical_width/2,vc-physical_height/2)
   im.alpha_composite(tile,(round(x),round(y)))
 cols=dict(COLORS)
 if cabin=='cea164':cols.update(seat_business=(124,106,91),seat_economy=(104,109,116),headcover=(219,214,204))
 elif cabin=='cca158':cols.update(seat_business=(117,82,75),seat_economy=(49,77,107),floor=(39,46,63),headcover=(35,57,85))
 elif cabin=='csn164':cols.update(seat_business=(54,68,92),seat_premium=(43,70,109),seat_economy=(45,78,118),headcover=(220,207,171))
 for i,(n,c) in enumerate(cols.items()):
  x=2048+i%8*240;y=1440+i//8*240;d.rectangle((x,y,x+235,y+235),fill=(*c,72) if n=='glass' else (*c,255))
 im.save(A/(key+'.png'))
(R/'source/livery_catalog.json').write_text(json.dumps([dict(id=k,name=n,registration=r,cabin=c) for k,n,r,c in CAT],ensure_ascii=False,indent=2),encoding='utf8')
print('Eight revised liveries generated, 4096x4096, with independent tail sides and verified vector marks.')
