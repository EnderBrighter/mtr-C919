"""Ensure all editable Blender files contain the final runtime textures."""
import bpy,pathlib,hashlib,json
R=pathlib.Path(__file__).resolve().parents[1]
keys=['cea','cca','csn','comac','comac_white','comac_express','csn_gba','yangtze'];report=[]
for name in ['C919','C919_cca158','C919_csn164','C919_test']:
 bpy.ops.wm.open_mainfile(filepath=str(R/'source'/(name+'.blend')))
 for key in keys:
  matches=[im for im in bpy.data.images if pathlib.Path(im.filepath).name==key+'.png']
  assert len(matches)==1,(name,key,'missing or duplicate final atlas')
  wanted=hashlib.sha256((R/'assets/c919/models'/(key+'.png')).read_bytes()).hexdigest()
  assert any(im.packed_file and hashlib.sha256(bytes(im.packed_file.data)).hexdigest()==wanted for im in matches),(name,key,'stale packed image')
 report.append({'source':name+'.blend','verified_atlases':len(keys)})
(R/'source/packed_atlas_validation.json').write_text(json.dumps({'status':'PASS','sources':report},indent=2),encoding='utf8')
print('All 4 Blender sources contain all 8 final runtime atlas files byte-for-byte.')
