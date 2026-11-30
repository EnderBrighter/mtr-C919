"""Photo-derived lettering; keep the actual italic strokes and internal spacing.

White lettering is isolated from the supplied ZSWZSteven photograph, excluding
bridge cables and birds. Front/rear door landmarks determine the atlas placement.
"""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
R=Path(__file__).resolve().parents[1]
photo=Image.open(R/'references/user/B-658W_Planespotters_1996482_ZSWZSteven.jpg')
for name,box in [('cn',(1360,444,1524,468)),('en',(1110,449,1274,471))]:
 crop=photo.crop(box);a=np.asarray(crop).astype(float)
 mask=((a.min(axis=2)>190)&(a.max(axis=2)-a.min(axis=2)<42)).astype('uint8')*255
 # Exclude the separate bird below SOUTHERN and the bridge at the left edge.
 if name=='en':
  for x in range(mask.shape[1]):mask[round(22-x*.03):,x]=0
 else:mask[:,:3]=0
 if name=='cn':mask[:,79:108]=0  # pale blue behind 南 needs a fitted contour
 mask=cv2.resize(mask,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC)
 mask=cv2.GaussianBlur(mask,(11,11),2.0)
 cs,_=cv2.findContours((mask>127).astype('uint8'),cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
 paths=[]
 for c in cs:
  if cv2.contourArea(c)<45:continue
  pts=cv2.approxPolyDP(c,2.0,True)[:,0,:].astype(float)
  d=f'M{pts[0,0]:.2f},{pts[0,1]:.2f}'
  for i in range(len(pts)):
   p0,p1,p2,p3=[pts[j%len(pts)] for j in [i-1,i,i+1,i+2]]
   h1=p1+(p2-p0)/8;h2=p2-(p3-p1)/8
   d+=f'C{h1[0]:.2f},{h1[1]:.2f} {h2[0]:.2f},{h2[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}'
  paths.append(d+'Z')
 fitted=''
 if name=='cn':
  # Fit the strokes obscured by the near-white background separately, rather
  # than retaining a large false foreground blob in the segmented letter.
  fitted='<g transform="translate(684,8) scale(8) skewX(-22)" fill="white"><path d="M9 0H12V3H23V5H12V7H21V21H17V19H19V9H3V21H0V7H9V5H-1V3H9Z"/><path d="M5 10H8L10 13H12L14 10H17L15 13H18V15H12V17H18V19H12V22H9V19H4V17H9V15H4V13H7Z"/></g>'
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{mask.shape[1]}" height="{mask.shape[0]}" viewBox="0 0 {mask.shape[1]} {mask.shape[0]}"><title>GBA {name} actual photo lettering, not a substitute font</title><path fill="#ffffff" fill-rule="evenodd" d="'+''.join(paths)+'"/>'+fitted+'</svg>'
 (R/f'references/branding/gba_title_{name}.svg').write_text(svg,encoding='utf8')
 crop.save(R/f'references/branding/gba_title_{name}_source.png')

# Dark italic event title uses its own crop above the windows.
crop=photo.crop((762,458,941,482));a=np.asarray(crop).astype(float)
mask=((a[:,:,0]<135)&(a[:,:,1]<110)&(a[:,:,2]<135)).astype('uint8')*255
mask=cv2.resize(mask,None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC)
mask=cv2.GaussianBlur(mask,(5,5),.8)
cs,_=cv2.findContours((mask>127).astype('uint8'),cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
paths=[]
for c in cs:
 if cv2.contourArea(c)<6:continue
 pts=cv2.approxPolyDP(c,.7,True)[:,0,:]
 paths.append('M'+' L'.join(f'{x},{y}' for x,y in pts)+'Z')
(R/'references/branding/gba_event_lettering.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1074" height="144" viewBox="0 0 1074 144"><title>Event lettering traced from supplied C919 photograph</title><path fill="#40203e" fill-rule="evenodd" d="'+''.join(paths)+'"/></svg>',encoding='utf8')
