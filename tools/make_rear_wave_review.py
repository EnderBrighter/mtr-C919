"""Evidence board for the wave below the pink mascot, with original retained."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',28)
board=Image.new('RGB',(1840,1870),'#edf3f7');d=ImageDraw.Draw(board)
panels=[
 ('实拍参考：粉色娃娃下方浪线抬起，再向白色娃娃下方回落。','references/user/B-658W_Planespotters_1977109_Yaxaii.jpg',(685,435,955,515)),
 ('修改前：宽色带偏平，娃娃下方缺少相应的浪脊起伏。','previews/rear_waves_before.png',(40,300,1220,660)),
 ('修改后：连续深蓝弧面、浅色浪脊和下层色带，均为曲线路径。','previews/mascots_csn_gba.png',(40,300,1220,660))]
y=12
for title,file,box in panels:
 d.text((20,y),title,font=font,fill='#16334a');y+=48
 im=Image.open(R/file).convert('RGB').crop(box)
 im=im.resize((1800,round(im.height*1800/im.width)),Image.Resampling.LANCZOS)
 board.paste(im,(20,y));y+=im.height+25
board.crop((0,0,1840,min(1870,y))).save(R/'previews/rear_wave_revision.png')
