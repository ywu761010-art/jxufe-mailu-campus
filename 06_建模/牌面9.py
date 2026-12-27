"""在重开的 v09 中用 Blender 的相机矩阵逐牌投影。补三张街口正投影，不写回原件。
仅计算牌位时在 -- 后传 data，出补图时传相对目录、分辨率百分比、采样数和 ZA ZC ZB。
"""
from pathlib import Path
import sys,csv,runpy,math
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

base=Path(__file__).resolve().parent
root=base.parent
sc=bpy.context.scene
assert sc.name.startswith('麦庐园 · 09')
audit=root/('工作' if Path(bpy.data.filepath).stem.startswith('draft') else '05_核对/v09')
cams={o['镜号']:o for o in sc.objects if o.type=='CAMERA' and '镜号' in o}
# 正对广场面与内街西向竖招。近裁只去掉遮挡相机的前景，与六排立面使用相同方式。
extra={
 'ZA':('东段广场面',(1.,298.5,10.6),(26.28,298.5,10.6),47.6,(3360,998),22.8),
 'ZC':('西段广场面',(-10.,298.45,10.65),(-42.,298.45,10.65),36.4,(2968,1140),21.5),
 'ZB':('东段内街竖招',(41.0,304.65,10.87),(52.47,304.65,10.87),10.45,(1728,1152),9.18),
}
for k,(name,eye,focus,scale,size,near) in extra.items():
    o=cams['S16'].copy();o.data=cams['S16'].data.copy()
    sc.collection.objects.link(o);o.name=k+' · '+name
    o['镜号']=k;o['建议宽'],o['建议高']=size
    o.location=eye;o.rotation_euler=(Vector(focus)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    o.data.ortho_scale=scale;o.data.clip_start=near
    cams[k]=o
bpy.context.view_layer.update()
with (audit/'店招定位.csv').open(encoding='utf-8-sig',newline='')as f:src=list(csv.DictReader(f))
results=[]
for s in src:
    id=s['牌号'];letter=id[0];theta=int(s['朝向角'])
    k='ZB' if id=='B-BLADE'else 'ZA' if theta==-90 else 'ZC' if theta==90 else 'S'+str(12+'CDEFAB'.index(letter))
    o=cams[k]
    sc.render.resolution_x=o['建议宽'];sc.render.resolution_y=o['建议高']
    center=Vector([float(s['中心'+c]) for c in 'XYZ'])
    v=o.matrix_world.to_quaternion()
    ax=v@Vector((1,0,0));up=v@Vector((0,1,0))
    assert (up-Vector((0,0,1))).length<.001
    t=math.radians(theta)
    assert (ax-Vector((math.cos(t),math.sin(t),0))).length<.001,(id,ax)
    pix=[]
    for i in (-1,1):
        for j in (-1,1):
            pt=center+i*.5*float(s['牌宽'])*ax+j*.5*float(s['牌高'])*up
            x,y,d=world_to_camera_view(sc,o,pt)
            assert 0<x<1 and 0<y<1 and o.data.clip_start<d<o.data.clip_end,(id,x,y,d)
            pix.append((x,1-y))
    l,t=map(min,zip(*pix));r,b=map(max,zip(*pix))
    results.append(dict(牌号=id,立面=k,图宽=o['建议宽'],图高=o['建议高'],左=round(l,7),上=round(t,7),右=round(r,7),下=round(b,7),
                        说明='Blender 正投影，归一化坐标，左上原点。编号对应牌面，不能据此推断店铺宽度。'))
assert len(set(x['牌号']for x in results))==len(results)==84
assert {x['立面'] for x in results}==set(extra)|{f'S{i}'for i in range(12,18)}
for a in results:
    assert all(not (b['左']<.5*(a['左']+a['右'])<b['右'] and b['上']<.5*(a['上']+a['下'])<b['下'])
               for b in results if b is not a and a['立面']==b['立面'])
with (audit/'牌面投影.csv').open('w',encoding='utf-8-sig',newline='')as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]));w.writeheader();w.writerows(results)
print('PROJECTED',len(results),flush=True)
if 'data'not in sys.argv[sys.argv.index('--')+1:]:
    # 朝钟楼的两块角铺从立面图上检查。仅在 ZC 正投影移除钟楼和其弧廊遮挡，确保塔墙与门头可同看。
    if 'ZC' in sys.argv:
        for o in sc.objects:
            if o.name.startswith('S7.01 │ 钟楼 ·') or o.get('街口立面隐藏'):o.hide_render=True
    runpy.run_path(str(base/'render.py'),run_name='__main__')
