from pathlib import Path
p=Path('tools/make_textures_v3.py');s=p.read_text(encoding='utf8').replace("('csn_new','南方航空新内饰展示版','B-658X','csn164_new')","('csn_new','南航新代际配色参考','','csn164_new')");p.write_text(s,encoding='utf8')
