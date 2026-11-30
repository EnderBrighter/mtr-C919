import sys,pathlib
sys.path.insert(0,str(pathlib.Path('tools').resolve()))
import make_textures_v3 as m
from PIL import Image,ImageDraw,ImageFont
names=['cn_cea','en_cea','cn_csn','en_csn','en_cca','cn_cca']
out=Image.new('RGB',(1800,900),'white');d=ImageDraw.Draw(out)
for i,n in enumerate(names):
 im=getattr(m,n);im.save(pathlib.Path('previews')/(n+'_decal.png'));tile=im.copy();tile.thumbnail((1400,115));out.paste(tile,(300,i*150+15),tile);d.text((20,i*150+50),n,fill='black',font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',30));print(n,im.size)
out.save('previews/wordmark_inspection.png')
