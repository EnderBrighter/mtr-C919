"""Update the four editable cabins and exported shared body/cabin meshes."""
import bpy,pathlib,ast,json,sys
R=pathlib.Path(__file__).resolve().parents[1];A=R/'assets/c919/models';sys.path.insert(0,str(R/'tools'))
from cabin_floor import replace_floor_and_sills
tree=ast.parse((R/'tools/build_c919.py').read_text(encoding='utf8'))
exporter=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='export_obj')
exec(compile(ast.Module(body=[exporter],type_ignores=[]),'export_obj','exec'))
palette=json.loads((R/'source/texture_palette.json').read_text())
reports=[]
for kind in ['cea164','cca158','csn164','test']:
    path=R/'source'/('C919.blend' if kind=='cea164' else 'C919_'+kind+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(path));scene=bpy.context.scene;bpy.context.view_layer.update()
    material=bpy.data.objects['Fuselage shell'].data.materials[0]
    added=replace_floor_and_sills(scene,palette,material);bpy.context.view_layer.update()
    scene['c919_floor_revision']='Closed deck st 2.40--33.80; fixed lower front sills; aft skin already seals below deck'
    note=bpy.data.texts.get('README')
    if note:note.clear();note.write((R/'README.md').read_text(encoding='utf8'))
    bpy.ops.wm.save_as_mainfile(filepath=str(path))
    objects=[o for o in scene.objects if o.type=='MESH' and o.get('mtr_group')]
    if kind=='cea164':export_obj('c919.obj',[o for o in objects if o['mtr_group'] not in ['interior','cabin_lights']])
    stats=export_obj('cabin_'+kind+'.obj',[o for o in objects if o['mtr_group'] in ['interior','cabin_lights']])
    reports.append(dict(cabin=kind,added=[o.name for o in added],export=stats))
(R/'source/floor_revision.json').write_text(json.dumps(reports,indent=2),encoding='utf8')
print('FLOOR PATCH PASS',reports)
