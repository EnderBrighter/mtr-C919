"""Update release filenames in Blender text blocks without rebuilding meshes."""
import bpy,pathlib,hashlib,array
R=pathlib.Path(__file__).resolve().parents[1]
OLD='C919-MTR4-'+'1.20.4';NEW='C919-MTR4'
bpy.context.preferences.filepaths.save_version=0

def geometry_fingerprint():
    h=hashlib.sha256()
    for obj in sorted(bpy.context.scene.objects,key=lambda o:o.name):
        if obj.type!='MESH':continue
        h.update(obj.name.encode('utf8'));h.update(repr(tuple(tuple(row) for row in obj.matrix_world)).encode())
        vertices=array.array('f',[0])*(len(obj.data.vertices)*3);obj.data.vertices.foreach_get('co',vertices);h.update(vertices.tobytes())
        loops=array.array('i',[0])*len(obj.data.loops);obj.data.loops.foreach_get('vertex_index',loops);h.update(loops.tobytes())
        for layer in obj.data.uv_layers:
            uv=array.array('f',[0])*(len(layer.data)*2);layer.data.foreach_get('uv',uv);h.update(uv.tobytes())
    return h.hexdigest()

for path in sorted((R/'source').glob('C919*.blend*')):
    if path.suffix not in ['.blend','.blend1']:continue
    bpy.ops.wm.open_mainfile(filepath=str(path));before=geometry_fingerprint();count=0
    for text in bpy.data.texts:
        content=text.as_string()
        if OLD in content:text.clear();text.write(content.replace(OLD,NEW));count+=1
    if not count:continue
    assert geometry_fingerprint()==before
    temporary=path.with_name('.refs_'+path.name+'.blend')
    assert temporary.parent.resolve()==(R/'source').resolve() and not temporary.exists()
    bpy.ops.wm.save_as_mainfile(filepath=str(temporary),check_existing=False,relative_remap=False)
    assert geometry_fingerprint()==before
    temporary.replace(path)
    print('UPDATED EMBEDDED REFERENCES; GEOMETRY UNCHANGED',path.name,count)
