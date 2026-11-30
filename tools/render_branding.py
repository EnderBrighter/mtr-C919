import fitz,pathlib
from PIL import Image
R=pathlib.Path('references/branding')
for n in ['cea_symbol','cea_full','cea_english']:
 d=fitz.open(R/(n+'.svg'));p=d[0];px=p.get_pixmap(matrix=fitz.Matrix(1500/p.rect.width,1500/p.rect.width),alpha=True);px.save(str(R/(n+'.png')));print(n,p.rect)
d=fitz.open(R/'cca_results.pdf');d[0].get_pixmap(matrix=fitz.Matrix(1.4,1.4)).save(str(R/'cca_cover.png'))
