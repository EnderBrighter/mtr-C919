"""Closed cabin deck and fixed lower door sills, sampled from the actual skins."""
import bpy,bmesh,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from sill_uv import clean_sill_polygons

def replace_floor_and_sills(scene,palette,material):
    old=bpy.data.objects.get('Segmented cabin floor')
    if old:bpy.data.objects.remove(old,do_unlink=True)
    for o in list(scene.objects):
        if o.name=='Segmented cabin floor back face' or o.name.startswith('Fixed doorway sill '):
            bpy.data.objects.remove(o,do_unlink=True)
    created=[]
    def sw(color):
        i=palette.index(color)
        return ((2048+i%8*240+110)/4096,1-(1440+i//8*240+110)/4096)
    def make(name,vertices,faces,colors,group,uvs=None,outer_normals=None,recalc=True):
        data=bpy.data.meshes.new(name);data.from_pydata(vertices,[],faces);data.update()
        obj=bpy.data.objects.new(name,data)
        col=bpy.data.collections.get(group) or scene.collection;col.objects.link(obj)
        obj['mtr_group']=group;data.materials.append(material);layer=data.uv_layers.new()
        for face in data.polygons:
            for j,li in enumerate(face.loop_indices):layer.data[li].uv=uvs[face.index][j] if uvs and uvs[face.index] else sw(colors[face.index])
        if recalc:
            bm=bmesh.new();bm.from_mesh(data);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(data);bm.free();data.update()
        if outer_normals:
            data.use_auto_smooth=True;custom=[]
            for face in data.polygons:
                outer=all(i in outer_normals for i in face.vertices)
                face.use_smooth=outer
                for li in face.loop_indices:custom.append(tuple(outer_normals[data.loops[li].vertex_index]) if outer else tuple(face.normal))
            data.normals_split_custom_set(custom)
        created.append(obj)
        back=obj.copy();back.data=obj.data.copy();back.name=name+' back face';col.objects.link(back)
        bm=bmesh.new();bm.from_mesh(back.data);bmesh.ops.reverse_faces(bm,faces=list(bm.faces));bm.to_mesh(back.data);bm.free();back.data.update();created.append(back)
        if outer_normals:
            custom=[]
            for face in back.data.polygons:
                outer=all(i in outer_normals for i in face.vertices)
                for li in face.loop_indices:custom.append(tuple(-outer_normals[back.data.loops[li].vertex_index]) if outer else tuple(face.normal))
            back.data.normals_split_custom_set(custom)
        return obj
    # Virtual closed inner skin: use unanimated door panels when sampling widths.
    lining=[bpy.data.objects['Cabin sidewalls']]+[bpy.data.objects['door_'+side+'_'+end+' inner panel'] for side in ['left','right'] for end in ['front','aft']]
    vertices=[];faces=[]
    for obj in lining:
        start=len(vertices);vertices.extend(obj.matrix_world@v.co for v in obj.data.vertices)
        faces.extend(tuple(start+i for i in p.vertices) for p in obj.data.polygons)
    surface=BVHTree.FromPolygons(vertices,faces)
    stations=sorted({2.4,33.8,4.65,5.65,31.05,32.05}|{round(2.4+i*.1,6) for i in range(315) if 2.4+i*.1<33.8}|{round(v.y+19.45,6) for v in vertices if 2.4<v.y+19.45<33.8})
    deck=[];polys=[]
    for st in stations:
        for z in [3.29,3.45]:
            for side in [-1,1]:
                hit,normal,index,distance=surface.ray_cast(Vector((0,st-19.45,z)),Vector((side,0,0)),4)
                assert hit is not None,('No inner lining at floor section',st,z,side)
                # Embed 3 mm in the lining so numerical tolerances leave no slit.
                deck.append((hit.x+side*.003,st-19.45,z))
        if len(deck)>4:
            a=len(deck)-8;b=len(deck)-4
            polys.extend([(a+2,b+2,b+3,a+3),(a,a+1,b+1,b),(a,b,b+2,a+2),(a+1,a+3,b+3,b+1)])
    polys.extend([(0,2,3,1),(len(deck)-4,len(deck)-3,len(deck)-1,len(deck)-2)])
    make('Segmented cabin floor',deck,polys,['floor']*len(polys),'interior')
    for side_name,side in [('left',-1),('right',1)]:
        for end in ['front','aft']:
            original=bpy.data.objects['door_'+side_name+'_'+end]
            original.data.calc_normals_split()
            shell=bpy.data.objects['Fuselage shell'];shell.data.calc_normals_split()
            border_normals={tuple(round(c,6) for c in shell.matrix_world@shell.data.vertices[loop.vertex_index].co):loop.normal.copy() for loop in shell.data.loops}
            verts=[];front=[];front_uv=[];lookup={};normals={};raw_polygons=[]
            def index(point,normal):
                key=tuple(round(c,6) for c in point)
                if key not in lookup:lookup[key]=len(verts);verts.append(tuple(point))
                normals[lookup[key]]=normal.normalized()
                return lookup[key]
            for face in original.data.polygons:
                polygon=[]
                for li in face.loop_indices:
                    point=original.matrix_world@original.data.vertices[original.data.loops[li].vertex_index].co
                    key=tuple(round(c,6) for c in point)
                    polygon.append((point,original.data.uv_layers.active.data[li].uv.copy(),border_normals.get(key,original.data.loops[li].normal).copy()))
                clipped=[]
                for a,b in zip(polygon,polygon[1:]+polygon[:1]):
                    ina=a[0].z<=3.45;inb=b[0].z<=3.45
                    if ina:clipped.append(a)
                    if ina!=inb:
                        t=(3.45-a[0].z)/(b[0].z-a[0].z);clipped.append(tuple(x.lerp(y,t) for x,y in zip(a,b)))
                if len(clipped)<3:continue
                raw_polygons.append(clipped)
                for cell in clean_sill_polygons(clipped,side_name):
                    # Clip planes can retain collinear zero-area cells exactly
                    # on a texel boundary. They must not become duplicate skins.
                    points=[item[0] for item in cell]
                    area=Vector((0,0,0))
                    for a,b in zip(points,points[1:]+points[:1]):area+=a.cross(b)
                    if area.length<1e-9:continue
                    ids=[index(p,n) for p,uv,n in cell]
                    if len(set(ids))<3:continue
                    # Remove repeated clip-plane corners, preserving loop UVs.
                    unique=[]
                    for i,item in zip(ids,cell):
                        if not unique or unique[-1][0]!=i:unique.append((i,item))
                    if len(unique)>1 and unique[0][0]==unique[-1][0]:unique.pop()
                    if len(unique)<3:continue
                    front.append(tuple(i for i,item in unique));front_uv.append([tuple(item[1]) for i,item in unique])
            # The aft apertures already end above the cabin deck, because the
            # fuselage rises toward the tail. Their existing skin seals below it.
            if not front:
                minimum=min((original.matrix_world@original.data.vertices[i].co).z for face in original.data.polygons for i in face.vertices)
                assert minimum>=3.45-1e-5,('Unexpected missing sill',side_name,end,minimum)
                continue
            # The volume uses the original clipped topology. Fine UV cells are
            # an independent paint finish, so their T-junctions cannot open the
            # physical sill or introduce slivers in its side/end caps.
            finish_verts=verts;finish_front=front;finish_uv=front_uv;finish_normals=normals
            verts=[];front=[];front_uv=[];lookup={};normals={}
            for polygon in raw_polygons:
                ids=[index(p,n) for p,uv,n in polygon]
                front.append(tuple(ids));front_uv.append([tuple(uv) for p,uv,n in polygon])
            count=len(verts);outer=[(p[0]-side*.0002,p[1],p[2]) for p in verts];inner=[(p[0]-side*.125,p[1],p[2]) for p in verts]
            allfaces=list(front)+[tuple(i+count for i in reversed(face)) for face in front]
            colors=['cream']*len(allfaces);uvs=front_uv+[None]*len(front)
            edges={}
            for face in front:
                for a,b in zip(face,face[1:]+face[:1]):
                    key=tuple(sorted((a,b)));edges.setdefault(key,[]).append((a,b))
            for key,uses in edges.items():
                if len(uses)!=1:continue
                a,b=uses[0];allfaces.append((a,b,b+count,a+count))
                colors.append('floor' if abs(verts[a][2]-3.45)<1e-5 and abs(verts[b][2]-3.45)<1e-5 else 'cream');uvs.append(None)
            # Lower sill stays fixed when the door moves; inset avoids z-fighting
            # with its closed moving skin, while its inner edge overlaps the deck.
            make('Fixed doorway sill '+side_name+'_'+end,outer+inner,allfaces,colors,'exterior',uvs,normals)
            finish=[(p[0]-side*.00005,p[1],p[2]) for p in finish_verts]
            make('Fixed doorway sill '+side_name+'_'+end+' finish',finish,finish_front,['cream']*len(finish_front),'exterior',finish_uv,finish_normals,False)
    return created
