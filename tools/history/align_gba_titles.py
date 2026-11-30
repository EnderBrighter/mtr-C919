from pathlib import Path
p=Path('tools/make_textures_v3.py');s=p.read_text(encoding='utf8')
pos=s.index('def reverse_glyphs(')
s=s[:pos]+'''def recolor(tile,color):
 out=Image.new('RGBA',tile.size,(*color,0));out.putalpha(tile.getchannel('A'));return out

'''+s[pos:]
s=s.replace("label(cn_csn,7,5.66,.32,True);label(en_csn,10,5.66,.27)","label(recolor(cn_csn,(255,255,255)),7.0,5.65,.40,True);label(recolor(en_csn,(255,255,255)),10.1,5.55,.30)")
p.write_text(s,encoding='utf8')
