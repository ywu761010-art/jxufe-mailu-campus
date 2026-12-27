"""从保存的 v08 相机沿照片选区投射视线，在 v07、v08 下分别求首个网格交点。用 Blender 后台打开 v08 后执行。全程不保存工程。"""
import bpy,math,json,csv
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from collections import Counter
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
assert s.name.startswith('麦庐园 · 08 ')
c=next(o for o in s.objects if o.type=='CAMERA' and o.get('镜号')=='Q05')
assert c.data.type=='PERSP'
s.render.resolution_x=c['建议宽']
s.render.resolution_y=c['建议高']
s.render.resolution_percentage=100
bpy.context.view_layer.update()
frame=c.data.view_frame(scene=s)
lo=min(v.x for v in frame);hi=max(v.x for v in frame)
bt=min(v.y for v in frame);tp=max(v.y for v in frame)
ori=c.matrix_world.translation.copy()
W,H=640,481
rays={};errs=[]
edge=[(132,142),(148,142),(164,138),(176,135),(200,126),(215,116),(225,108),(234,100),(241,98),(250,105),(260,115),(270,123),(282,130),(292,135),(306,140),(314,140)]
# 主样区取步长 2 的像素中心。下界按照片中篷顶留量折线插值，剔除路人、摊棚、屋面。
def bottom(x):
    return next(v0+(x-x0)*(v1-v0)/(x1-x0)for (x0,v0),(x1,v1)in zip(edge,edge[1:])if x0<=x<=x1)
# 仅移动投影窗口，同时检查容易受焦距、构图差异影响的上下和左右边缘。偏移不是镜头标定误差。
offsets=[(0,0)]+[(i,j) for t in (10,20) for i,j in ((t,0),(-t,0),(0,t),(0,-t))]+[(i,j) for i in (10,-10) for j in (10,-10)]
grid=[(x,y) for x in range(132,315,2) for y in range(80,math.floor(bottom(x))+1,2)]
all_pixels=sorted({(x+dx,y+dy)for x,y in grid for dx,dy in offsets})
for x,y in all_pixels:
    u,v=(x+.5)/W,1-(y+.5)/H
    d=c.matrix_world.to_3x3() @ Vector((lo+u*(hi-lo),bt+v*(tp-bt),frame[0].z))
    d.normalize()
    xy=world_to_camera_view(s,c,ori+d*20)
    errs.append(math.hypot((xy.x-u)*W,(xy.y-v)*H))
    rays[x,y]=tuple(d)
assert max(errs)<.01,max(errs)
print('AUDIT Q05',len(grid),len(all_pixels),max(errs),flush=True)
deck='S7.02 │ 东街内 · 桥面'
rail='S7.02 │ 东街内 · 桥栏'
def label(name,slot):
    if not name:return '天空'
    if name==deck:return '近桥板'
    if name==rail:return '近桥玻璃' if slot=='transparent' else '近桥栏框'
    if '走廊护栏' in name:return '外廊玻璃' if slot=='transparent' else '外廊栏框'
    if '东街外' in name:return '远桥'
    if name.startswith('S6.04'):return '食堂'
    if name.startswith('S7.02'):return '两翼'
    return '其他'
def check(scene,base=None):
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    result={}
    for key,axis in rays.items():
        # 仅删除近桥两对象时，未穿过这两个对象的光路保持不变。
        if base and all(h[0] not in (deck,rail)for h in base[key]):
            result[key]=base[key];continue
        records=[]
        start=ori.copy()
        for _ in range(24):
            ok,p,n,i,obj,mat=scene.ray_cast(dg,start,Vector(axis),distance=7800)
            if not ok:
                records.append(('','天空','','','',''))
                break
            slot=''
            if 0<=i<len(obj.data.polygons) and not obj.modifiers:
                m=obj.data.polygons[i].material_index
                if m<len(obj.material_slots):slot=obj.material_slots[m].name.split(' · ')[0]
            if obj.name==rail or '走廊护栏' in obj.name:assert slot, (obj.name,i)
            records.append((obj.name,label(obj.name,slot),slot,*[round(a,4)for a in p]))
            if slot!='transparent':break
            # 按直线穿过标作透明的玻璃片。仅量几何，不模拟折射、眩光或反射。
            start=p+Vector(axis)*.001
        else:raise RuntimeError(key)
        result[key]=records
    print('AUDIT',scene.name,'control' if base else 'base',Counter(result[k][-1][1]for k in grid),flush=True)
    return result
now=check(s)
bpy.ops.wm.open_mainfile(filepath=str(root/'03_全校/麦庐园_v07_商业街与生肖广场.blend'),load_ui=False,use_scripts=False)
s=bpy.context.scene
assert s.name.startswith('麦庐园 · 07 ')
was=check(s)
near=[s.objects[n]for n in (deck,rail)]
assert all(not obj.hide_viewport for obj in near)
try:
    for obj in near:obj.hide_viewport=True
    control=check(s,was)
finally:
    for obj in near:obj.hide_viewport=False
    bpy.context.view_layer.update()
assert not any(h[0] in (deck,rail)for records in control.values()for h in records)
assert not any('桥' in h[1]for records in now.values()for h in records)
out=root/'05_核对/v08'
def classes(result,pts,last=-1):
    return dict(Counter(result[k][last][1]for k in pts))
def sample(dx,dy):
    pts=[(x+dx,y+dy)for x,y in grid]
    a,b,c=[classes(f,pts)for f in (was,control,now)]
    return {'偏移':[dx,dy],'旧近桥实体':a.get('近桥板',0)+a.get('近桥栏框',0),'v07净空':a.get('天空',0),'隐藏近桥净空':b.get('天空',0),'v08净空':c.get('天空',0)}
summary={'资料':'E83_03','图面':[W,H],'机位':'Q05','相机位置':list(ori),'下界折线':edge,'上界v':80,'间隔px':2,
    '范围':'原图左上角为原点，像素从零起，取中心。人工圈定两栋楼之间、帐篷顶以上一块天空。只用于广场端的同角度排查。',
    '计算':'两份工程使用同一组视线。首面含玻璃，净空统计沿直线穿过标为 transparent 的玻璃，不计反射折射。对照组仅在内存中隐藏近端桥板和桥栏两对象，其余保留 v07。所有物体采用视口可见几何。',
    '限制':'同一张照片用于取景和检查，样点并不独立。没有统计置信区间或实地精度意义。平移只是检查偏差对判断的影响，不能代替重新标定。二食堂端不能从这个样区判断。',
    '取样数':len(grid),'回投最大计算误差px':round(max(errs),6),'v07首面':classes(was,grid,0),'v07穿透玻璃后':classes(was,grid),'隐藏近桥后':classes(control,grid),'v08穿透玻璃后':classes(now,grid),'平移试算':[sample(*d) for d in offsets]}
(out/'Q05_街口视线.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n','utf8')
with (out/'Q05_街口视线.csv').open('w',encoding='utf-8-sig',newline='')as f:
    writer=csv.writer(f)
    writer.writerow(['u','v','v07首面','v07首面X','v07首面Y','v07首面Z','v07略过玻璃','v07对象','仅隐藏近桥','对照对象','v08略过玻璃','v08对象'])
    for k in grid:
        q=was[k][0]
        writer.writerow([*k,q[1],*q[3:],*[v for r in (was,control,now)for v in (r[k][-1][1],r[k][-1][0])]])
print('AUDIT',summary['平移试算'][0],flush=True)
