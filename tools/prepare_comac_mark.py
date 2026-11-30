import fitz,pathlib
from PIL import Image
R=pathlib.Path('references/branding')
d=fitz.open('references/c919acap_en.pdf');d[34].get_pixmap(matrix=fitz.Matrix(20,20),clip=fitz.Rect(70,43,108,59),alpha=True).save(str(R/'comac_symbol.png'))
im=Image.open(R/'cca_full.png');print('cca',im.size)
