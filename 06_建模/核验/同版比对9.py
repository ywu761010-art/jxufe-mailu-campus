"""用 Blender 后台只读打开 v09 工程后运行，输出供复建比对的几何清单。
参数为 -- 后一个文件标签，例 master 或 copy 。输出在本项目 工作/几何指纹。
"""
import bpy, numpy as np
from pathlib import Path
import hashlib,sys,json,re
root=Path(__file__).resolve().parents[2]
folder=root/'工作/几何指纹'
folder.mkdir(exist_ok=True,parents=True)
label=sys.argv[sys.argv.index('--')+1]
assert re.fullmatch(r'[a-zA-Z0-9_-]{1,48}',label)
scene=bpy.context.scene
assert ' · 09 'in scene.name and scene.unit_settings.scale_length==1
assert not bpy.data.libraries and scene.camera['镜号']=='E24'
def n(obj):return obj.name if obj else ''
def encoded(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf8')
def digest(x):return hashlib.sha256(encoded(x)).hexdigest()
def arr(span,prop,size=1,typ='<i4'):
    b=np.empty(len(span)*size,dtype=typ)
    span.foreach_get(prop,b)
    if b.dtype.kind=='f':assert np.isfinite(b).all()
    return hashlib.sha256(b.tobytes()).hexdigest()
def pack_number(val):
    if isinstance(val,(str,bool)):return val
    if isinstance(val,(float,int)):return round(val,6)
    return [pack_number(t)for t in val]
meshMap={}
for m in bpy.data.meshes:
    meshMap[m.name]=dict(count=[len(m.vertices),len(m.edges),len(m.loops),len(m.polygons)],
        xyz=arr(m.vertices,'co',3,'<f4'),edges=arr(m.edges,'vertices',2),
        loops=arr(m.loops,'vertex_index'),polys=arr(m.polygons,'loop_start'),
        slots=list(map(n,m.materials)),material=arr(m.polygons,'material_index'),
        smooth=arr(m.polygons,'use_smooth',1,'?'))
objects={}
cameras={}
for o in scene.objects:
    objects[o.name]=[o.type,n(o.parent),n(o.data),sorted(c.name for c in o.users_collection),
       pack_number(o.matrix_world),o.hide_render,o.hide_viewport,
       [[mod.type,mod.show_render,mod.show_viewport]+([mod.width,mod.segments]if mod.type=='BEVEL'else[])for mod in o.modifiers]]
    if o.type=='CAMERA':
        c=o.data
        cameras[o['镜号']]=[n(o),c.type,c.ortho_scale,c.lens,c.shift_x,c.shift_y,c.sensor_width,c.clip_start,c.clip_end,pack_number(o.matrix_world)]
mats={m.name:[pack_number(m.diffuse_color),m.metallic,m.roughness,m.use_nodes,
    sorted((nd.name,nd.bl_idname)for nd in m.node_tree.nodes)if m.use_nodes else[]]for m in bpy.data.materials}
collections={c.name:[sorted(v.name for v in c.children),sorted(t.name for t in c.objects),c.hide_viewport,c.hide_render]for c in bpy.data.collections}
details={'meshes':meshMap,'objects':objects,'collections':collections,'materials':mats,'cameras':cameras}
sig={k:{'count':len(v),'sha256':digest(v)}for k,v in details.items()}
rec=dict(version=bpy.app.version_string,sha256=hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest(),
         summary=sig,detail=details)
(folder/(label+'.json')).write_bytes(encoded(rec))
print('AUDIT',label,rec['sha256'],[(k,v['count'],v['sha256'][:10])for k,v in sig.items()])
