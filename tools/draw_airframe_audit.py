"""Orthographic outlines over the unwarped COMAC 02-02 drawing, same scale."""
import json,pathlib,sys
import pymupdf as fitz
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
R=pathlib.Path(__file__).resolve().parents[1]
parts=json.loads((R/'source/airframe_audit_mesh.json').read_text())
page=fitz.open(R/'references/c919acap_en.pdf')[34]
S=6;pix=page.get_pixmap(matrix=fitz.Matrix(S,S));base=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
# PDF coordinates read from vector dimension extension lines. Do not fit each
# component separately: one scale, nose datum, centreline and ground per view.
K=(399.19745-214.55748)/38.9
views=[('top',(208,155,408,334),lambda x,y,z:(214.55748+(y+19.45)*K,246.34283+x*K)),
       ('side',(207,335,407,402),lambda x,y,z:(214.55748+(y+19.45)*K,397.20172-z*K)),
       ('front',(208,456,408,535),lambda x,y,z:(305.89218-x*((393.48743-218.29694)/35.8),525.276-z*((393.48743-218.29694)/35.8)))]
out=base.copy()
for name,rect,project in views:
 for part in parts:
  title=part['name'];color=(220,45,60) if title.startswith('Fuselage') else ((0,140,180) if title.startswith('Swept') else ((155,45,205) if 'stabilizer' in title else (15,165,60)))
  # Union of projected faces gives each component's outline, not distracting
  # triangulation diagonals. Windows remain openings in the shell union.
  mask=np.zeros((base.height,base.width),np.uint8)
  points=np.array([[round(q*S) for q in project(*v)] for v in part['vertices']],np.int32)
  for f in part['faces']:cv2.fillPoly(mask,[points[f]],255)
  contours,_=cv2.findContours(mask,cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
  canvas=np.array(out);cv2.drawContours(canvas,contours,-1,color,2);out=Image.fromarray(canvas)
 crop=out.crop(tuple(round(v*S) for v in rect));crop.save(R/'previews/manual_audit'/('overlay_'+name+('_'+sys.argv[1] if len(sys.argv)>1 else '')+'.png'))
print('Drawn orthographic overlays: red fuselage; cyan wing; purple stabilizers; green engines/gear')
