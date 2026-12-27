"""比较两份 v07 或 v08 中全部基础网格和对象位置，用于复查对方向记录的修订。
通过 Blender 后台 -P 06_建模/同场景核对.py -- 原版相对路径 复建相对路径。
"""
from pathlib import Path
import bpy, json, hashlib, sys, numpy as np
root=Path(__file__).resolve().parents[1]
args=sys.argv[sys.argv.index('--')+1:]
assert len(args)==2
def fingerprint(name):
    f=(root/name).resolve()
    assert root in f.parents and f.suffix=='.blend'
    bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
    s=bpy.context.scene;bpy.context.view_layer.update()
    assert s.name.startswith(('麦庐园 · 07 ', '麦庐园 · 08 ')),s.name
    keys={k:hashlib.sha256()for k in ('基础网格','对象变换','相机参数','几何材质槽')}
    def field(tag,*obj):
        keys[tag].update((json.dumps(obj,ensure_ascii=False,sort_keys=True)+'\n').encode('utf8'))
    for mesh in sorted(bpy.data.meshes,key=lambda m:m.name):
        field('基础网格',mesh.name)
        for group,key,dtype,n in [(mesh.vertices,'co','<f4',3),(mesh.loops,'vertex_index','<i4',1),(mesh.polygons,'loop_start','<i4',1),(mesh.polygons,'material_index','<i4',1)]:
            a=np.empty(len(group)*n,dtype=dtype)
            if len(a):group.foreach_get(key,a)
            keys['基础网格'].update(a.tobytes())
        field('几何材质槽',mesh.name,[m.name if m else '' for m in mesh.materials])
    for a in sorted(s.objects,key=lambda a:a.name):
        field('对象变换',a.name,a.type,a.parent.name if a.parent else '',a.data.name if a.data else '',[list(k) for k in a.matrix_world],a.hide_render)
        if a.type=='CAMERA':
            c=a.data
            field('相机参数',a.name,c.type,c.lens,c.ortho_scale,c.shift_x,c.shift_y,c.sensor_width,c.sensor_height,a.get('建议宽'),a.get('建议高'),a.get('曝光补偿EV',0))
    return s.name,{k:q.hexdigest()for k,q in keys.items()}
(sa,a),(sb,b)=map(fingerprint,args)
assert sa==sb,(sa,sb)
q=all(a[k]==b[k]for k in a)
d={'用途':'供参数复建和版本复核使用，按对象和网格名称排序。网格核对顶点、面及材质序号，物体核对关系、数据名、世界变换和渲染隐藏标志。材质槽检查名称与次序，不检查节点图。','场景':sa,'一致':q,'前版':a,'本版':b}
p=root/('05_核对/v08/主工程与复建副本比对.json' if sa.startswith('麦庐园 · 08 ') else '05_核对/v07/方向补记前后比对.json')
if not q:p=root/'工作/场景差别.json'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2),'utf8')
print('AUDIT COMPARE',q,[k for k in a if a[k]!=b[k]],flush=True)
assert q

