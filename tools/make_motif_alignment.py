from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',28)
board=Image.new('RGB',(1840,1390),'#eef3f7');d=ImageDraw.Draw(board)
d.text((20,12),'实拍后段：粉色人物在第32窗下；白色人物在第41—42窗下、后舱门之前。',font=font,fill='#17324a')
ref=Image.open(R/'references/user/B-658W_Planespotters_1977109_Yaxaii.jpg').crop((685,405,1030,515)).resize((1800,574))
rd=ImageDraw.Draw(ref)
for x,t in [(381,'32'),(1140,'41—42')]:
 rd.text((x-30,90),t,font=font,fill='#ffff36');rd.line((x,128,x,197),fill='#ffff36',width=3)
board.paste(ref,(20,60))
d.text((20,659),'本包：按窗序前移、抬高两个人物；COMAC C919 收窄以避开白色人物。',font=font,fill='#17324a')
im=Image.open(R/'previews/mascots_csn_gba.png').convert('RGB');md=ImageDraw.Draw(im)
for st,t in [(23.92,'32'),(29.24,'41—42')]:
 x=900+(st-28.45)*1800/13
 md.text((x-30,150),t,font=font,fill='#ffff36');md.line((x,190,x,270),fill='#ffff36',width=3)
board.paste(im,(20,710));board.save(R/'previews/mascot_position_alignment.png')
