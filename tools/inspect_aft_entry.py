import bpy, pathlib, json
R=pathlib.Path(__file__).resolve().parents[1]
for kind in ['cea164','cca158','csn164','test']:
 p=R/'source'/('C919.blend' if kind=='cea164' else 'C919_'+kind+'.blend')
 bpy.ops.wm.open_mainfile(filepath=str(p));bpy.context.view_layer.update()
 rows=[]
 for o in bpy.context.scene.objects:
  if o.type!='MESH':continue
  pts=[o.matrix_world@v.co for v in o.data.vertices]
  lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)]
  if o.name.startswith(('Rear lavatory','Rear galley')) or (o.get('mtr_group')=='interior' and 'R28' in o.name and ('backrest' in o.name or 'pocket' in o.name)):
   rows.append(dict(name=o.name,min=[round(lo[0],4),round(lo[1]+19.45,4),round(lo[2],4)],max=[round(hi[0],4),round(hi[1]+19.45,4),round(hi[2],4)]))
 print('ENTRY_AUDIT',kind,json.dumps(rows))
