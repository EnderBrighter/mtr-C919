from pathlib import Path
p=Path('tools/make_textures_v3.py');s=p.read_text(encoding='utf-8-sig').replace('int(csn_full.width*.35)','int(csn_full.width*.30)')
pos=s.index('# Full wordmark contains')
s=s[:pos]+"en_cca=trim(cca_full.crop((int(cca_full.width*.32),int(cca_full.height*.17),cca_full.width,int(cca_full.height*.53))))\ncn_cca=trim(cca_full.crop((int(cca_full.width*.32),int(cca_full.height*.56),cca_full.width,cca_full.height)))\n"+s[pos:]
s=s.replace('tile=reverse_glyphs(tile)','tile=reverse_glyphs(tile,chinese if type(chinese)==int else 6)')
s=s.replace("label(text_tile('AIR CHINA',(12,17,22),LATIN),7.2,5.56,.34)","label(en_cca,7.2,5.56,.34)").replace("label(text_tile('中国国际航空公司',(12,17,22)),7.2,5.56,.34,True)","label(cn_cca,7.2,5.56,.34,8)")
s=s.replace("8.0,5.58,.31,True)","8.0,5.58,.31,12)")
p.write_text(s,encoding='utf8')
