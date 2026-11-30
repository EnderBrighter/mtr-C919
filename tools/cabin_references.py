import fitz
from pathlib import Path
d=fitz.open('references/c919acap_en.pdf')
for i,p in enumerate(d):
 t=p.get_text()
 if i<75 and any(s in t for s in ['Interior Arrangements','Interior Arrangement','Cabin Cross','3.73','3.9','Typical Seating']):
  print('PAGE',i+1,t[:1300]);p.get_pixmap(matrix=fitz.Matrix(1.4,1.4)).save('references/cabin_manual_'+str(i+1)+'.png')
