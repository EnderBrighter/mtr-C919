"""Extract the special bird-shaped C919 from the user's assembly photograph.

Smooth closed cubic contours retain the feather notches; no font substitution.
The photograph is retained separately and never baked onto the airframe.
"""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from fit_mark_contours import fitted_path

R=Path(__file__).resolve().parents[1]
B=R/'references/branding'
crop=Image.open(R/'references/user/B-002G_Planespotters_1866398_PalpaWang.jpg').crop((279,408,509,487))
a=np.asarray(crop).astype(float)
mask=((a[:,:,0]>65)&(a[:,:,0]>a[:,:,1]*1.5)&(a[:,:,0]>a[:,:,2]*1.45)).astype('uint8')*255
mask=cv2.resize(mask,None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC)
mask=cv2.GaussianBlur(mask,(15,15),2.5)
contours,_=cv2.findContours((mask>110).astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
paths=[]
for c in contours:
 if cv2.contourArea(c)<400:continue
 paths.append(f'<path d="{fitted_path(c,6.0)}"/>')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1380" height="474" viewBox="0 0 1380 474"><title>Photo-derived Suparna bird C919; cubic contour fitting, not official artwork</title><g fill="#ae0921" stroke="#eab727" stroke-width="5" stroke-linejoin="round">'+''.join(paths)+'</g></svg>'
(B/'suparna_c919_redrawn.svg').write_text(svg,encoding='utf8')
crop.save(B/'suparna_c919_trace_source.png')
print('Fitted special C919:',len(paths),'separate silhouettes')
