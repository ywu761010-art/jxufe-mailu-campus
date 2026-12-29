"""从保存后重新打开的网格取证。用 -- 9 生成店招比对基准，再用 -- 10 或更高版本复算。
加 draft 将全部结果写入 工作/。线段相交只验证列出的采样，不代表无障碍或施工验收。
"""
from pathlib import Path
import hashlib,math,sys,csv,json,statistics
import numpy as np
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
folder=Path(__file__).resolve().parent;root=folder.parent
sys.path.insert(0,str(folder))
args=sys.argv[sys.argv.index('--')+1:]
stage=int(args[0]);tmp='draft'in args
dest=root/'工作' if tmp or stage==9 else root/f'05_核对/v{stage}'
dest.mkdir(exist_ok=True,parents=True)
def dump(name,data):
    (dest/name).write_text(json.dumps(data,ensure_ascii=False,indent=1,allow_nan=False)+'\n','utf8')
def sheet(name,fields,data):
    with (dest/name).open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.writer(f);w.writerow(fields.split());w.writerows(data)
sc=bpy.context.scene
assert f' · {stage:02} 'in sc.name
bpy.context.view_layer.update()
cams={o['镜号']:o for o in sc.objects if o.type=='CAMERA'and '镜号'in o}
units={o['编号']:o for o in sc.objects if o.type=='EMPTY'and '编号'in o}
graph=bpy.context.evaluated_depsgraph_get()
tests={};ret={}
def snapshot():
    original={}
    panels={};faces=[]
    def raw(collection,key,size,kind='i'):
        a=np.empty(len(collection)*size,dtype='<f4' if kind=='f'else'<i4')
        collection.foreach_get(key,a)
        return a.tobytes()
    for o in sc.objects:
        if o.type!='MESH' or '牌号'not in o:continue
        uid=o['牌号']
        h=hashlib.sha256()
        geo=o.data
        for part in [str(o['读字']).encode('utf8'),str(o.get('部件','')).encode('utf8'),
                     np.array(o.matrix_world,dtype='<f4').tobytes(),raw(geo.vertices,'co',3,'f'),
                     raw(geo.loops,'vertex_index',1),raw(geo.polygons,'loop_start',1),raw(geo.polygons,'material_index',1),
                     ('/'.join(m.name for m in geo.materials)).encode('utf8')]:
            h.update(part)
        panels.setdefault(uid,[]).append(h.hexdigest())
        if o.get('部件','')=='牌面':faces.append(uid)
    assert len(set(faces))==len(faces)==(114 if stage>=14 else 84)==len(panels)
    return {k:hashlib.sha256(''.join(sorted(v)).encode()).hexdigest()for k,v in sorted(panels.items())}
base=root/'工作/店招基准09.json'if stage==9 else root/'06_建模/数据/店招基准_v09.json'
snap=snapshot()
if stage==9:
    dump(base.name,snap)
    print('CHECK_SIGNS BASELINE',len(snap))
elif stage>=14:
    from inspect14 import panels14
    dump('店招指纹.json',snap)
    diff=panels14(sc,snap,dest,ret,sheet)
else:
    before=json.loads(base.read_text('utf8'))
    diff=[k for k in sorted(set(before)|set(snap)) if before.get(k)!=snap.get(k)]
    ret['招牌复核']=dict(基准='v09 原件',范围='有牌号的牌面、字和几何标记，按牌号校对读字、坐标变换、网格点面和材质名',牌数=len(snap),差异=diff,
        摘要=hashlib.sha256(json.dumps(snap,sort_keys=True).encode()).hexdigest())
    print('CHECK_SIGNS',len(snap),'DIFF',len(diff),diff[:4])
def ray(name,a,b,hit=False):
    vec=Vector(b)-Vector(a)
    ok,point,normal,idx,obj,m=sc.ray_cast(graph,Vector(a),vec.normalized(),distance=vec.length)
    tests[name]=dict(起点=[round(t,6)for t in a],终点=[round(t,6)for t in b],预期='有实体' if hit else '无遮挡',
                     结果='通过'if bool(ok)==hit else '需查',相交物=obj.name if obj else '',命中坐标=[round(t,4)for t in point] if ok else [])
    if bool(ok)!=hit:print('CHECK_RAY',name,tests[name])
    return bool(ok)
def project(cases):
    rows=[];summary={}
    r=sc.render;r.resolution_percentage=100
    for key,(ref,(w,h),pts,*_)in cases.items():
        c=cams[key];r.resolution_x=c['建议宽'];r.resolution_y=c['建议高']
        e=[];hold=[];fit=[]
        for label,x,y,z,u,v,weight in pts:
            uv=world_to_camera_view(sc,c,Vector((x,y,z)))
            assert uv.z>0
            a=uv.x*w;b=(1-uv.y)*h;err=math.hypot(a-u,b-v)
            rows.append([key,ref,w,h,label,*[round(q,4)for q in (x,y,z,u,v,a,b,err)],round(err/w*100,3),weight])
            e.append(err)
            if weight:fit.append(err)
            else:hold.append(err)
        stats=lambda q:[round(statistics.median(q),2),round(max(q),2)] if q else []
        summary[key]=dict(原图=ref,宽高=[w,h],点数=len(e),观测点中位及最大像素=stats(fit),留看点中位及最大像素=stats(hold),
                 全部点中位及最大像素=stats(e),全部点中位相对图宽百分比=round(statistics.median(e)*100/w,3))
        print('CHECK_PHOTO',key,len(e),stats(e),stats(hold))
    return rows,summary
def lecture():
    for k,x in [('一教',-72.87),('二教',72.87)]:
        if stage>=17:x=math.copysign(70.96,x)
        cy,cz=(-171.691,16.14) if stage>=17 else (-172.971,15.21)
        for dg in range(0,360,45):
            a=math.radians(dg)
            y=cy+1.06*math.sin(a);z=cz+1.06*math.cos(a)
            ray(f'{k}圆洞{dg}°',(x-1,y,z),(x+1,y,z))
        ray(k+'圆洞中心',(x-1,cy,cz),(x+1,cy,cz))
        ray(k+'洞下实墙',(x-1,cy,cz-2.83),(x+1,cy,cz-2.83),True)
    for x in (-122.12,-121.9,-122.33):
        ray(f'一教廊内穿视 x{x}',(x,-152.734,10.516),(x,-117.75,10.516))
    for y in (-145.54,-144.92,-146.14):
        ray(f'一教西口通行 y{y}',(-147,y,6.51),(-82,y,6.51))
    from registration10 import cases
    return cases
if stage>=10:
    cases=lecture()
    if stage>=11:
        from inspect11 import plaza
        cases.update(plaza(sc,cams,units,ray,ret,sheet,stage>=13))
    if stage>=12:
        from inspect12 import dorms
        cases.update(dorms(sc,cams,units,ray,ret,sheet))
    if stage>=14:
        from inspect14 import visit
        cases.update(visit(dest,ray,tests,ret))
    if stage>=15:
        from inspect15 import extra as check15
        cases.update(check15(sc,cams,units,ray,ret,sheet,dest,tests))
    if stage>=16:
        from inspect16 import extra as check16
        cases.pop('L14',None)  # 旧 P22_23 门厅无确切位置
        cases.update(check16(sc,cams,units,ray,ret,sheet,dest,tests))
    if stage>=17:
        from inspect17 import extra as check17
        cases.update(check17(sc,cams,units,ray,ret,sheet,dest,tests))
    if stage>=18:
        from inspect18 import extra as check18
        cases.update(check18(sc,cams,units,ray,ret,sheet,dest,tests))
    if stage>=19:
        from inspect19 import extra as check19
        cases.update(check19(sc,cams,units,ray,ret,sheet,dest,tests))
    if stage>=20:
        from inspect20 import extra as check20
        cases.update(check20(sc,cams,units,ray,ret,sheet,dest,tests))
    if stage>=21:
        from inspect21 import extra as check21
        cases.update(check21(sc,cams,units,ray,ret,sheet,dest,tests))
    if stage>=22:
        from inspect22 import extra as check22
        cases.update(check22(sc,cams,units,ray,ret,sheet,dest,tests))
    if stage>=23:
        from inspect23 import extra as check23
        cases.update(check23(sc,cams,units,ray,ret,sheet,dest,tests))
    if stage>=24:
        from inspect24 import extra as check24
        cases.update(check24(sc,cams,units,ray,ret,sheet,dest,tests))
    rows,summary=project(cases)
    sheet('实景对位点.csv','镜号 照片 原宽 原高 手读特征 X米 Y米 Z米 参考u 参考v 渲染u 渲染v 偏差像素 偏差占宽百分比 参考权重',rows)
    ret.update(说明='手读点与重开镜头的投影差。卷入了选机位、定比例和估画的误差，非实测精度。权重为零表示未作为调相机的目标，仍可能用于估画。没有检验点的无遮挡性。',
        取样对位=summary,穿视=tests,线段数=len(tests),需查=[k for k,v in tests.items()if v['结果']!='通过'])
    ok=not(diff or ret['需查'] or ret.get('牌前近距被挡待查'))
    ret['通过']=ok
    dump('重开复核.json',ret)
    print('CHECK_RAYS',len(tests),'OK',ok)
    if not tmp:assert ok,ret['需查']
