import pathlib,json,re,hashlib
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[1]
data=json.loads((R/'assets/mtr/mtr_custom_resources.json').read_text(encoding='utf8'))
assert 'vehicleScripts' not in data
for v in data['vehicles']:
 assert 'scriptId' not in v
 props=json.loads((R/'assets/c919/properties/auto.json').read_text(encoding='utf8'))
 glass=[p for p in props['parts'] if 'glass' in p['names']]
 assert len(glass)==1 and glass[0]['renderStage']=='ALWAYS_ON_LIGHT'
 assert all(p['renderStage']=='EXTERIOR' for p in props['parts'] if p['names']==['exterior'])
palette=json.loads((R/'source/texture_palette.json').read_text());i=palette.index('glass')
rgba={p.name:Image.open(p).getpixel((2048+i%8*240+110,1440+i//8*240+110)) for p in (R/'assets/c919/models').glob('*.png') if p.name!='invisible.png'}
assert all(tuple(v)==(39,68,84,72) for v in rgba.values())
stage=(R/'references/glass_RenderStage.txt').read_text(encoding='utf-8-sig')
assert re.search(r'String ALWAYS_ON_LIGHT[\s\S]{0,250}Field .*TRANSLUCENT_GLOWING',stage)
switch=(R/'references/glass_MaterialSwitch.txt').read_text(encoding='utf-8-sig')
assert re.search(r'Field .*TRANSLUCENT_GLOWING[\s\S]{0,200}iconst_5',switch)
material=(R/'references/glass_MaterialProperties.txt').read_text(encoding='utf-8-sig')
assert '5: 219' in material and re.search(r'219: aload_0[\s\S]{0,150}iconst_1[\s\S]{0,100}translucent:Z[\s\S]{0,100}iconst_0[\s\S]{0,100}writeDepthBuf:Z',material)
jar=R.parent.parent/'mods/[MTR4.0.5]MTR-fabric-4.0.5+1.20.4.jar'
report={'status':'PASS','scope':'Native resource and local bytecode audit; JCM-present/absent game acceptance pending','glass_stage':'ALWAYS_ON_LIGHT','shader':'TRANSLUCENT_GLOWING','translucent':True,'writeDepthBuf':False,'jcm_api_references':False,'glass_RGBA':rgba,'mtr_jar_sha256':hashlib.sha256(jar.read_bytes()).hexdigest(),'night_and_shader_acceptance':'pending'}
(R/'source/glass_native_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print('Native MTR glass audit PASS; no JCM API required; RGBA retained')
