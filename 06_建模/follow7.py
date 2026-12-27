"""v07 / v08 补拍。模拟 P24_14 黄昏并向弧内重拍 B08，附旧铜试色。
从主工程的只读会话临时转换，保持正式模型的地物、昼景和相机，不保存 .blend。
"""
from pathlib import Path
import bpy,sys,json,csv,math,runpy,statistics
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene;assert s.name.startswith(('麦庐园 · 07','麦庐园 · 08'))
version='v08' if ' · 08 ' in s.name else 'v07'
cams={o['镜号']:o for o in s.objects if o.type=='CAMERA'}
args=sys.argv[sys.argv.index('--')+1:]
draft='draft' in args
def shoot(keys,pct=100,samples=40):
    path='工作/more7' if draft else f'04_预览/{version}/补拍'
    sys.argv=[sys.argv[0],'--',path,str(44 if draft else pct),str(10 if draft else samples)]+keys.split()
    runpy.run_path(str(root/'06_建模/render.py'),run_name='__main__')
def update(k,new,name,p,q,lens,ev):
    o=cams[k]
    o.location=p;o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    o['镜号']=new;o.name=new+' · '+name;o['曝光补偿EV']=ev;o.data.lens=lens
    return o
def study_clock():
    c=update('B08','L01','弧内向西望钟楼',(16.1,298.5,6.91),(-16,298.5,14.502),34.68,.12)
    s.camera=c;s.render.resolution_x=c['建议宽'];s.render.resolution_y=c['建议高'];s.render.resolution_percentage=100
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    with (root/f'05_核对/{version}/05_照片投影点.csv').open(encoding='utf-8-sig')as f:rows=[i for i in csv.DictReader(f)if i['镜号']=='B08']
    data=[]
    for row in rows:
        p=Vector([float(row['模型'+k+'米'])for k in 'XYZ'])
        delta=p-c.location
        ok,_,_,_,ob,_=s.ray_cast(dg,c.location,delta.normalized(),distance=delta.length+.01)
        a,b,_=world_to_camera_view(s,c,p)
        u=a*int(row['原图宽']);v=(1-b)*int(row['原图高'])
        err=math.hypot(u-float(row['原图u']),v-float(row['原图v']))
        data.append([row['点位'],row['用途'],row['原图u'],row['原图v'],row['距离px'],round(u,2),round(v,2),round(err,2),ob.name if ok else '无'])
    assert not any(v[-1].startswith('S7.P') for v in data)
    out=root/('工作/more7' if draft else f'05_核对/{version}')
    out.mkdir(exist_ok=True,parents=True)
    with (out/'钟楼弧内补拍.csv').open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.writer(f);w.writerow('点位 原始用途 原图u 原图v B08距离px L01投影u L01投影v L01距离px L01首个命中网格'.split());w.writerows(data)
    print('AUDIT B08 to L01',statistics.median(float(a[4])for a in data),statistics.median(a[7] for a in data),flush=True)
    shoot('L01',110,46)
def bronze():
    m=next(m for m in bpy.data.materials if m.name.startswith('生肖表面 · '))
    choice=m.node_tree.nodes['铜色比例'].outputs[0]
    choice.default_value=1.
    for old,k,lab in [('K10','L02','马与蛇旧铜试色'),('K08','L03','半圆旧铜试色')]:
        c=cams[old];c.name=k+' · '+lab;c['镜号']=k
    shoot('L02 L03',100,44)
    choice.default_value=0.
def dusk():
    c=update('K06','L04','黄昏沿上层看商街',(-94.01,296.78,11.64),(-54.01,316.27,20.64),33.86,.78)
    # 只以照片确定光感。没有该时刻的实测色温和灯具坐标。
    for o in s.objects:
        if o.type=='LIGHT':o.data.energy*=.026
    n=s.world.node_tree.nodes
    for a in n:
        if a.type=='BACKGROUND':
            if not a.inputs[0].is_linked:
                a.inputs[0].default_value=(.242,.337,.61,1);a.inputs[1].default_value=.239
            else:a.inputs[1].default_value=.73
        if a.type=='VALTORGB' and a.location.y>-490:
            cols=a.color_ramp.elements
            for el,col in zip(cols,[(.006,.019,.055,1),(.032,.073,.183,1),(.615,.243,.169,1)]):el.color=col
            cols[1].position=.606;cols[2].position=.906
        if a.type=='MIX_RGB':a.inputs[2].default_value=(.017,.021,.049,1.)
    for m in bpy.data.materials:
        k=m.name.split(' · ')[0]
        power={'商铺灯罩':2.46,'商铺白字':1.67,'商铺象牙牌':1.26,'商铺冷牌':1.04,'商铺筒灯':8.62,'shopTrim':1.75,'shopStrip':3.04,'商铺灯贴':.93,'檐口琥珀':1.94}.get(k)
        if not power:continue
        b=m.node_tree.nodes.get('Principled BSDF')
        b.inputs['Emission Color'].default_value=m.diffuse_color;b.inputs['Emission Strength'].default_value=power
    for i in range(9):
        x=-91.+i*5.718
        for side in [-1,1]:
            for j in [0,1]:
                l=bpy.data.lights.new('檐下暖灯','AREA');l.shape='RECTANGLE';l.size=4.91;l.size_y=.587;l.energy=85 if j else 78
                l.color=(1,.65,.33) if i%3 else (.88,.93,1)
                ob=bpy.data.objects.new('试照 · 商街檐下',l);s.collection.objects.link(ob)
                ob.location=(x,298.45+side*5.45,9.453+j*4.017);ob.visible_glossy=False
                ob.rotation_euler=Vector((0,.472*side,-1)).to_track_quat('-Z','Y').to_euler()
    shoot('L04',118,64)
if len(args)==0 or 'clock' in args:study_clock()
if len(args)==0 or 'bronze' in args:bronze()
if len(args)==0 or 'dusk' in args:dusk()

