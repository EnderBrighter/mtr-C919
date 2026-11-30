from pathlib import Path
p=Path('tools/make_textures_v3.py');s=p.read_text(encoding='utf8')
a=s.index('# Standard lettering');b=s.index('# The phoenix',a)
block=s[a:b]
block=block+'''# Reject the cyan corporate-tail remnant from the Chinese wordmark crop.
# It sat above the first character and skewed the whole title's vertical bounds.
cp=cn_csn.load()
for yy in range(cn_csn.height):
 for xx in range(cn_csn.width):
  rr,gg,bb,aa=cp[xx,yy]
  if gg>90 and bb>100:cp[xx,yy]=(0,0,0,0)
cn_csn=trim(cn_csn)
'''
s=s[:a]+block+s[b:]
a=s.index('def reverse_glyphs(');b=s.index('def tail_for(',a)
s=s[:a]+'''def reverse_glyphs(tile,count=6):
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
 spacing=max(6,round(step*.10));width=sum(t.width for t in chunks)+spacing*(count-1);out=Image.new('RGBA',(width,tile.height));x=0
 for chunk in reversed(chunks):out.alpha_composite(chunk,(x,0));x+=chunk.width+spacing
 return out

''' + s[b:]
s=s.replace("label(cn_cea,7.0,5.58,.42,True);label(en_cea,10.3,5.55,.34)","label(cn_cea,7.0,5.62,.44,True);label(en_cea,10.45,5.52,.34)")
s=s.replace("label(cn_csn,7.0,5.58,.40,True);label(en_csn,10.1,5.55,.31)","label(cn_csn,7.0,5.60,.42,True);label(en_csn,10.1,5.50,.32)")
p.write_text(s,encoding='utf8')
