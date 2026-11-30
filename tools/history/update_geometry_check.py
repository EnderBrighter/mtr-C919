from pathlib import Path
p=Path('tools/check_geometry.py');s=p.read_text(encoding='utf-8-sig').replace("source=(R/'tools/build_c919.py').read_text(encoding='utf8')", "source=(R/'tools/build_c919.py').read_text(encoding='utf-8-sig')")
s=s.replace("o.get('mtr_group')!='interior'", "o.get('mtr_group') not in ['interior','cabin_lights']")
s=s.replace("(R/'source/geometry_checks.json').write_text", "kind=bpy.context.scene.get('c919_cabin_type','cea164')\nchecks['cabin']=kind\n(R/('source/geometry_checks_'+kind+'.json')).write_text")
s=s.replace("assert checks['seat_backs']==164 and checks['bins']==26", "assert checks['seat_backs']==(0 if kind=='test' else 158 if kind=='cca158' else 164) and checks['bins']==(0 if kind=='test' else 26)")
p.write_text(s,encoding='utf8')
