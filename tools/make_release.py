import pathlib,json,zipfile,hashlib
from PIL import Image,ImageDraw,ImageFont
R=pathlib.Path(__file__).resolve().parents[1];D=R/'dist';D.mkdir(exist_ok=True)
files={'pack.mcmeta','pack.png','assets/mtr/mtr_custom_resources.json'}
resource=json.loads((R/'assets/mtr/mtr_custom_resources.json').read_text(encoding='utf8'))
def resourcepath(s):ns,p=s.split(':',1);return 'assets/'+ns+'/'+p
for v in resource['vehicles']:
 for m in v['models']:
  for field in ['modelResource','textureResource','modelPropertiesResource','positionDefinitionsResource']:files.add(resourcepath(m[field]))
for f in list(files):
 if f.endswith('.obj'):
  for line in (R/f).open(encoding='utf8'):
   if line.startswith('mtllib '):files.add(str(pathlib.PurePosixPath(f).parent/line.split()[1]))
manifest={f:{'bytes':(R/f).stat().st_size,'sha256':hashlib.sha256((R/f).read_bytes()).hexdigest()} for f in sorted(files)}
zipname=D/'C919-MTR4.zip'
with zipfile.ZipFile(zipname,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(files):z.write(R/f,f)
manifest_path=R/'source/release_manifests/C919-MTR4.json';manifest_path.parent.mkdir(parents=True,exist_ok=True)
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
with zipfile.ZipFile(zipname) as z:
 assert z.testzip() is None;assert len(json.loads(z.read('assets/mtr/mtr_custom_resources.json'))['vehicles'])==8
 for f,meta in manifest.items():assert hashlib.sha256(z.read(f)).hexdigest()==meta['sha256']
(D/'SHA256.txt').write_text(hashlib.sha256(zipname.read_bytes()).hexdigest()+'  '+zipname.name+'\n',encoding='utf8')
# A quick overview of the actual final rendered assets.
cat=json.loads((R/'source/livery_catalog.json').read_text(encoding='utf8'));board=Image.new('RGB',(1500,1140),(27,38,55));draw=ImageDraw.Draw(board);font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',21)
for i,v in enumerate(cat):
 im=Image.open(R/'previews'/('c919_'+v['id']+'.png')).convert('RGB');im=im.crop((210,100,1390,900));im.thumbnail((490,330));x=(i%3)*500;y=(i//3)*380;board.paste(im,(x+(500-im.width)//2,y));draw.text((x+15,y+337),v['name'],fill=(237,241,247),font=font)
board.save(R/'previews/livery_overview.jpg',quality=94)
print(json.dumps({'zip':str(zipname),'bytes':zipname.stat().st_size,'entries':len(files),'status':'CRC and external manifest hashes PASS'},ensure_ascii=False))
