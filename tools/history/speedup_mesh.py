from pathlib import Path
p=Path('tools/build_c919.py');s=p.read_text(encoding='utf8').replace('import bpy,math,json,pathlib,sys,uuid','import bpy,bmesh,math,json,pathlib,sys,uuid')
a=s.index(" o=box(name,c,size,color,'interior');");b=s.index(' return o',a)
s=s[:a]+''' o=box(name,c,size,color,'interior')
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bevel,segments=3,affect='EDGES');bm.to_mesh(o.data);bm.free()
 for poly in o.data.polygons:poly.use_smooth=True
''' + s[b:]
a=s.index('for o in objects:\n bpy.context.view_layer.objects.active=o;');b=s.index('bpy.context.view_layer.update()',a)
s=s[:a]+'''for o in objects:
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(o.data);bm.free()
''' + s[b:]
p.write_text(s,encoding='utf8')
