from pathlib import Path
p=Path('tools/make_textures.py');s=p.read_text(encoding='utf8')
a=s.index('def textfit(');b=s.index('variants=',a)
s=s[:a]+'''def textfit(d,box,t,fill,font=font):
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
''' + s[b:]
s=s.replace('(6.3/38.9*W,off+112,630,36)','(6.4/38.9*W,off+110,600,53)').replace('(12.7/38.9*W,off+115,850,28)','(9.9/38.9*W,off+118,850,40)')
s=s.replace("(29.8/38.9*W,off+390,440,36)","(29.0/38.9*W,off+150,440,45)")
a=s.index(' # Mark lettering');b=s.index(' for i,(n,c)',a);s=s[:a]+s[b:]
p.write_text(s,encoding='utf8')
