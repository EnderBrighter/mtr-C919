"""Update just the wing accessory objects in the alternative editable scenes."""
import bpy,pathlib,json
R=pathlib.Path(__file__).resolve().parents[1];main=R/'source/C919.blend'
for kind in ['cca158','csn164','test']:
 path=R/'source'/('C919_'+kind+'.blend');bpy.ops.wm.open_mainfile(filepath=str(path));scene=bpy.context.scene
 mat=bpy.data.objects['Fuselage shell'].data.materials[0]
 for o in list(scene.objects):
  if o.name.startswith(('Flap track canoe','Navigation light','Wingtip light seat')):bpy.data.objects.remove(o,do_unlink=True)
 with bpy.data.libraries.load(str(main),link=False) as (source,target):
  target.objects=[n for n in source.objects if n.startswith(('Flap track canoe','Navigation light','Wingtip light seat'))]
 for o in target.objects:
  collection=bpy.data.collections.get(o['mtr_group'])
  if collection is None:collection=scene.collection
  collection.objects.link(o);o.data.materials.clear();o.data.materials.append(mat)
 note=bpy.data.texts.get('README') or bpy.data.texts.new('README');note.clear();note.write((R/'README.md').read_text(encoding='utf8'))
 bpy.ops.wm.save_as_mainfile(filepath=str(path))
 print('Synchronized only wing attachments:',kind)
