"""在 v07 的只读会话里复现 v08 相机位姿，出图供同位对照。不保存场景。"""
from pathlib import Path
from mathutils import Vector
import bpy,sys,json,runpy
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
assert s.name.startswith('麦庐园 · 07')
cams={o['镜号']:o for o in s.objects if o.type=='CAMERA'}
control='--control' in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else False
keys=['Q05'] if control else 'Q01 Q02 Q03 Q04 Q05 Q06 Q07 Q08'.split()
if control:
    for n in ('S7.02 │ 东街内 · 桥面','S7.02 │ 东街内 · 桥栏'):
        obj=s.objects[n]
        assert not obj.hide_render
        obj.hide_render=True
data=json.loads((root/'05_核对/镜头_v08.json').read_text('utf8'))
for i in keys:
    assert i not in cams
    d=next(v for v in data if v['镜号']==i)
    m=bpy.data.cameras.new(i);o=bpy.data.objects.new(i+(' · 仅隐去广场端桥' if control else ' · 旧版同机位'),m);s.collection.objects.link(o)
    o.location=Vector(d['位置']);o.rotation_euler=d['旋转']
    m.type=d['类型'];m.ortho_scale=d['正交画幅m'];m.lens=d['焦距mm'];m.clip_start=.8 if m.type=='ORTHO' else .15;m.clip_end=7800
    m.shift_x=d['偏移X'];m.shift_y=d['偏移Y'];m.sensor_width=36
    o['镜号']=i;o['建议宽']=d['宽'];o['建议高']=d['高'];o['曝光补偿EV']=d['曝光补偿EV']
target='05_核对/v08' if control else '04_预览/v08/旧版同机位'
sys.argv=[sys.argv[0],'--',target,'88','36']+keys
runpy.run_path(str(root/'06_建模/render.py'),run_name='__main__')

