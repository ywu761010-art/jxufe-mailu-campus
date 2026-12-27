"""从只读工程复查塔身和丘顶地面。仅在该次渲染隐藏遮挡视线的乔木和花木配件。"""
from pathlib import Path
import sys,runpy,math,bpy,json
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
sc=bpy.context.scene
d=root/'05_核对'
if any(o.get('镜号')=='J01' for o in sc.objects if o.type=='CAMERA'):
    d=d/('v08' if ' · 08 ' in sc.name else 'v07' if any(o.get('镜号')=='K01' for o in sc.objects if o.type=='CAMERA') else 'v06')
    d.mkdir(exist_ok=True)
if 'preview' in sys.argv:
    d=root/'工作/repair7';d.mkdir(exist_ok=True,parents=True)
objs={o.name[:5]:o for o in sc.objects if o.name.startswith('S7.T')}
tower=objs['S7.T1'];mound=objs['S7.T2']
pts=[tower.matrix_world@v.co for v in tower.data.vertices]
x,y,z=tower.location
t=max(p.z for p in pts)
z0=min(p.z for p in pts)
mx=max(math.hypot(p.x-x,p.y-y)for p in pts)
terrain=[(mound.matrix_world@v.co).z for v in mound.data.vertices]
info={'模型':'S7.T1–T4','基准点':[round(a,3) for a in tower.location],'塔顶Z':round(t,3),'塔基下缘Z':round(z0,3),'山四周最低Z':round(min(terrain),3),'山冠Z':round(max(terrain),3),'山体高差':round(max(terrain)-min(terrain),3),'落地交叠m':round(max(terrain)-z0,3),'外径':round(mx*2,3),'地面至塔顶':round(t-z,3)}
assert 0<info['落地交叠m']<1
assert abs(info['地面至塔顶']-28.)<.02
for k in objs:assert objs[k].visible_get() and not objs[k].hide_render
# 便于看清林下不可见轮廓，不在正式场景写入改动。
trees=[]
for o in sc.objects:
    if o.type!='MESH' or o.hide_render or 'S7.T' in o.name:continue
    if not any('乔木' in c.name or '花木细节' in c.name for c in o.users_collection):continue
    if -132<o.location.x<-66 and 136<o.location.y<209:
        o.hide_render=True;trees.append(o.name)
cam=next(o for o in sc.objects if o.type=='CAMERA' and o.get('镜号')=='D02')
cam.name='林地 · 隐去局部树冠检查'
cam.location=(-64,104,48)
cam.rotation_euler=(Vector((-96,176,20.82))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.lens=44.7;cam.data.shift_x=0;cam.data.shift_y=0
cam['建议宽']=2440;cam['建议高']=1780
info.update({'仅检查图隐藏对象数':len(trees),'说明':'图中临时关闭部分林木，重开工程仍保留。数值都是模型内部尺寸。'})
(d/'林地_地形复查.json').write_text(json.dumps(info,ensure_ascii=False,indent=2),'utf8')
print('MOUND_CHECK',info,flush=True)
sys.argv=[sys.argv[0],'--',d.relative_to(root).as_posix(),'100','36','D02']
runpy.run_path(str(root/'06_建模'/'render.py'),run_name='__main__')

