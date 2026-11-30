"""Clean wordmarks: font outlines and fitted flat corporate artwork, no photos."""
from pathlib import Path
import cv2,numpy as np
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fit_mark_contours import fitted_path
R=Path(__file__).resolve().parents[1];B=R/'references/branding'

def font_svg(name,text,font,color,slant=0):
 f=TTFont(font);gs=f.getGlyphSet();cm=f.getBestCmap();parts=[];x=0
 for ch in text:
  g=gs[cm[ord(ch)]];p=SVGPathPen(gs);g.draw(p)
  parts.append(f'<path transform="translate({x},0)" d="{p.getCommands()}"/>');x+=g.width
 units=f['head'].unitsPerEm
 # Preserve native font kerning / advance widths; output is actual outlines.
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{x+units*.4}" height="{units*1.3}" viewBox="{-units*.2} {-units*.25} {x+units*.4} {units*1.3}"><g fill="{color}" transform="translate(0,{units}) scale(1,-1) skewX({slant})">'+''.join(parts)+'</g></svg>'
 (B/name).write_text(svg,encoding='utf8')

font_svg('suparna_english_clean.svg','Suparna Airlines','C:/Windows/Fonts/arialbi.ttf','#b00e26')
font_svg('csn_english_clean.svg','CHINA SOUTHERN','C:/Windows/Fonts/arialbi.ttf','#ffffff')
font_svg('gba_event_clean.svg','激情全运会 活力大湾区','C:/Windows/Fonts/simhei.ttf','#40203e',12)

# Larger official flat logo in the airline's own transport-conditions PDF.
# Smooth silhouettes, fitted at native print-art resolution, excluding JPEG noise.
im=Image.open(B/'suparna_terms_logo.png').crop((78,330,424,398))
a=np.asarray(im).astype(float)
mask=((a[:,:,0]>90)&(a[:,:,0]>a[:,:,1]*1.6)&(a[:,:,0]>a[:,:,2]*1.6)).astype('uint8')*255
mask=cv2.resize(mask,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC)
mask=cv2.GaussianBlur(mask,(17,17),3.0)
cs,_=cv2.findContours((mask>127).astype('uint8'),cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
paths=[]
for c in cs:
 if cv2.contourArea(c)<100:continue
 paths.append(fitted_path(c,8.0))
(B/'suparna_chinese_clean.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="2768" height="544" viewBox="0 0 2768 544"><title>Fitted official flat Chinese wordmark; source airline transport-conditions PDF</title><path fill="#b00e26" fill-rule="evenodd" d="'+''.join(paths)+'"/></svg>',encoding='utf8')
