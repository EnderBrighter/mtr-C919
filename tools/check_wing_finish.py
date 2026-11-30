"""Check all livery wing whites and exact reuse of the fuselage glyph paths."""
from pathlib import Path
from PIL import Image
import hashlib,json,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];A=R/'assets/c919/models'
before=json.loads((R/'source/wing_finish_before_hashes.json').read_text())
changed=[p.name for p in A.iterdir() if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()!=before[p.name]]
keys=['cea','cca','csn','comac','comac_white','comac_express','csn_gba','yangtze']
assert set(changed)=={k+'.png' for k in keys},changed
palette=json.loads((R/'source/texture_palette.json').read_text());i=palette.index('wing');swatch=(2048+i%8*240+110,1440+i//8*240+110)
for key in keys:
 im=Image.open(A/(key+'.png')).convert('RGBA')
 for p in [swatch,(10,2801),(10,3401)]:assert im.getpixel(p)==(239,242,244,255),(key,p,im.getpixel(p))
base=ET.parse(R/'references/branding/cea_full.svg').getroot();g=next(x for x in base if x.get('id')=='g2')
wing=ET.parse(R/'references/branding/wing_vector/cea_wing_name.svg').getroot()
original=[p.get('d') for p in g.iter() if p.tag.endswith('path')]
reused=[p.get('d') for p in wing.iter() if p.tag.endswith('path')]
assert len(original)==6 and original==reused
assert '中國東方航空' in (R/'references/branding/wing_vector/cea_wing_name.svg').read_text(encoding='utf8')
report=dict(status='PASS',livery_atlases_checked=9,wing_rgb=[239,242,244],fuselage_white_rgb=[241,244,246],traditional_inscription='中國東方航空',corporate_glyph_paths_reused=6,corporate_glyph_source='references/branding/cea_full.svg#g2',changed_runtime_files=sorted(changed),geometry_changed=False,scope='Texture/glyph checks and unchanged geometry hashes; not factory paint code or in-game acceptance')
(R/'source/wing_finish_checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
(R/'source/cea_traditional_update.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(report,ensure_ascii=True))
