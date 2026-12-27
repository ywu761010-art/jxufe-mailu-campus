"""重新打开工程后，把模型控制位置和水塔顶点投到参考照片的原始像素坐标。
没有直接把实际照片或栅格影像作为模型材质。不假定照片的镜头内参。
"""
import sys, math, json, csv, statistics, bpy
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
base=Path(__file__).resolve().parent
root=base.parent
sys.path.insert(0,str(base))
from fit_views import P
import refine_camera
from overhead import gcp,test
import dormcheck,local_compare
sc=bpy.context.scene
sight=[]
dest=root/('工作' if Path(bpy.data.filepath).name.startswith('draft') else '05_核对')
cams={o['镜号']:o for o in sc.objects if o.type=='CAMERA' and '镜号' in o}
ids={'B01':'P21_18','B02':'G34_07','B03':'P21_07','B04':'P21_05','E01':'H01_01'}
if 'Y08' in cams:ids.update({'Y08':'C11_09','B08':'P21_10'})
if 'Y06' in cams:ids.update({'Y06':'P21_24','Y05':'C08_03'})
v6='J01' in cams
if v6:
    ids.update({'J01':'P21_19','J04':'P21_18','J06':'P24_16'})
    if 'K01' in cams:ids['K05']='P25_06'
    if 'Q01' in cams:
        from east_points8 import east_points
        ids.update({k:v[0] for k,v in east_points.items()})
    dest=dest/('v08' if 'Q01' in cams else 'v07' if 'K01' in cams else 'v06')
    dest.mkdir(exist_ok=True)
labels={
'B01':'门架西上角 门架东上角 门架西脚 门架东脚 西侧门楣 东侧门楣 旗杆基座 内圆西缘 内圆东缘 铺地南内缘 铺地南外缘 铭石中心 门前阶脚',
'B02':'门架西上角 门架东上角 门架西脚 门架东脚 门前阶脚 旗杆基座 校名中心 门楣西角 门楣东角',
'B03':'西阶南 西阶北对侧南端 西阶北 东阶北 明德石 同心圆 信字 毅字 一教内侧 二教内侧 旗杆基座 广场西缘 广场东缘',
'B04':'西端石顶 东端石顶 西端石脚 东端石脚 西门塔顶 东门塔顶 图文楼屋面 图文楼楼脚'}
labels['B03']=labels['B03'].replace('西阶北对侧南端','东阶南')
tower=next(o for o in sc.objects if o.name.startswith('S7.T1'))
top=max((tower.matrix_world@v.co).z for v in tower.data.vertices)
X,Y,Z=tower.location
records=[];stats={}
for view,src in ids.items():
    cam=cams[view]
    sc.camera=cam
    sc.render.resolution_x=cam['建议宽']
    sc.render.resolution_y=cam['建议高']
    sc.render.resolution_percentage=100
    bpy.context.view_layer.update()
    if view in ('Q04','Q05','Q06'):
        _,w,h,pts=east_points[view];checks=[]
    elif view=='J01':
        # 特征为以 (496,670) 为中心的中值亮度环半径。统一在右上 45° 标注，非单像素量取。
        w,h=991,1288
        r=7.56;xyz=r/math.sqrt(2)
        ring=[('环缘半径 %02d'%(i+1),-xyz,85+xyz,7.8+1.05*(34.1-4.07475055*i),round(496+d/math.sqrt(2),3),round(670-d/math.sqrt(2),3)) for i,d in enumerate((153,177,207,248,312,413))]
        pts=ring[:5];checks=ring[5:]
    elif view=='J04':
        w,h=1080,810
        # P21 航拍层与 B01 同机位。灯位经该照片调整，不作独立验证。
        pts=[('横臂西南',-14.08,-.08,15.2,390,516),('横臂东南',14.08,-.08,15.2,672,516),
             ('横臂西北',-13.14,29.04,15.2,435,464),('横臂东北',13.14,29.04,15.2,643,461)]
        checks=[('西南灯脚',-14.08,-.08,8.052,392,586),('东南灯脚',14.08,-.08,8.052,672,586)]
    elif view=='J06':
        w,h=700,467
        from s7_layout import LOWER,AXIS
        ox,oy=(LOWER,AXIS) if 'K01' in cams else (-141.049,298.52)
        def stairpt(name,x,y,z,u,v):return (name,ox-y,oy+x,5.55+z,u,v)
        pts=[stairpt('下端踏步左',-1.489,0,.32,145,397),stairpt('下端踏步右',1.489,0,.32,557,397),
             stairpt('上端踏步左',-1.489,7.496,4.53,307,165),stairpt('上端踏步右',1.489,7.496,4.53,393,165),
             stairpt('上扶手左',-1.579,7.701,5.596,303,138),stairpt('上扶手右',1.579,7.701,5.596,390,138),
             stairpt('内扶手左',-.161,-1.024,1.388,312,249),stairpt('内扶手右',.161,-1.024,1.388,390,249)]
        checks=[stairpt('左中线底座',-.263,-1.143,.323,295,451),stairpt('右中线底座',.263,-1.143,.323,414,451)]
        if 'K01' in cams:
            pts[4:]=[stairpt('上扶手左',-1.579,7.701,5.5,303,138),stairpt('上扶手右',1.579,7.701,5.5,390,138),
                      stairpt('内扶手左',-.2,-.96,1.29,312,249),stairpt('内扶手右',.2,-.96,1.29,390,249)]
            checks=[stairpt('左中线底座',-.263,-1.143,.324,295,451),stairpt('右中线底座',.263,-1.143,.324,414,451)]
    elif view=='K05':
        from s7_layout import seats
        w,h=1080,719;items=list(seats())
        def qp(i,n,u,v,z=0,dy=0,dx=0):
            _,animal,x,y,a=items[i-1];a=math.radians(a)
            return (animal+n,x+math.cos(a)*dx-math.sin(a)*dy,y+math.sin(a)*dx+math.cos(a)*dy,6.671+z,u,v)
        # 这是从照片辨识的近似中心与外轮廓，部分有遮挡。12 点均参与照片构图，不能当成留出样本。
        pts=[qp(7,'前蹄',161,582,0,0,-.27),qp(7,'嘴下缘',251,177,1.046,0,-.55),qp(7,'鼻尖',293,112,1.193,0,-.66),
             qp(7,'方座近角',266,648,-.127,.63,-.741),qp(6,'座面中点',427,614),qp(6,'头部',466,454,1.457,-.06,-.451),
             qp(5,'座面中点',543,618),qp(4,'座面中点',636,620),qp(3,'座面中点',763,621),qp(2,'座面中点',871,623),
             qp(1,'座面中点',994,633),qp(1,'座脚',996,695,-.836)]
        checks=[]
    elif view in ('Y08','B08'):
        (w,h),pts,checks=local_compare.controls(view,.78)
    elif view=='E01':
        w,h=640,364
        pts=list(gcp)
        # 复用 v04 拟合机位。v05 局部尺寸有变化，核对投影用新几何。
        if 'Y06' in cams:
            pts=[(nm,x,-65.3 if nm.startswith('扇区南') else y,29.8 if nm.startswith('和庐A') else z,u,v)for nm,x,y,z,u,v in pts]
        checks=[('塔顶中心',X,Y,top,214,22),*test[1:]]
    elif view=='Y06':
        w,h=1080,607
        pts=dormcheck.controls()
        checks=[('塔顶凸帽',X,Y,top,562,274)]
    elif view=='Y05':
        w,h=1080,810
        pts=[('旗台中心',0,14,8.8,169,204),('西侧圆心放射端',-21,14,8.02,88,332),
             ('内圈正南',0,-7,8.02,301,280),('内圈正东',21,14,8.02,245,73)]
        checks=[]
        for i,cs in enumerate([[(508,519),(558,453),(596,380)],[(604,606),(665,523),(714,428)]]):
            for j,(u,v) in enumerate(cs):
                a=math.radians(260.5+9.5*j);r=58.1+i*14.65
                checks.append(('扇面花圃'+str(i*3+j+1),r*math.cos(a),14+r*math.sin(a),9,u,v))
    else:
        (w,h),_,controls=P[view]
        if view=='B01' and 'Y06' in cams:controls=refine_camera.p[:-1].tolist()
        pts=[(s,*t) for s,t in zip(labels[view].split(),controls,strict=True)]
        checks=[('水塔帽中心',X,Y,top,153,250 if 'Y06' in cams else 253)] if view=='B01' else []
    if view=='B01' and 'Y06' in cams:pts+=checks;checks=[]
    if view=='B02' and 'Y08' in cams:pts+=local_compare.hedges;checks=local_compare.hedge_checks
    if view=='B02' and v6:
        pts.extend([('近篱西侧灯',-13.114,-1.09,12.87,278,365),('近篱东侧灯',13.114,-1.09,12.87,671,365)])
        checks=[checks[0],('远场西灯',-13.114,29.09,12.87,376,388),('远场东灯',13.114,29.09,12.87,580,388)]
    def project(x,y,z):
        a,b,d=world_to_camera_view(sc,cam,Vector((x,y,z)))
        assert d>0
        return a*w,(1-b)*h
    if view in ('B01','E01','Y06'):
        # 平面投影包含遮挡点。另从每一架相机到塔顶盖中部发射射线，核实顶盖在场景中有无遮挡。
        eye=cam.matrix_world.translation
        for dh in (0.06,.9,1.6,2.35,3.43):
            delta=Vector((X,Y,top-dh))-eye;distance=delta.length
            ok,hit,n,i,obj,mat=sc.ray_cast(bpy.context.evaluated_depsgraph_get(),eye,delta.normalized(),distance=distance+2)
            sight.append(dict(view=view,belowTip=dh,clear=bool(ok and obj.name.startswith('S7.T1')),first=obj.name if ok else '',range=round((hit-eye).length,3) if ok else None))
    errors=[];withheld=[]
    for i,(n,x,y,z,u,v) in enumerate(pts+checks):
        a,b=project(x,y,z)
        dx=a-u;dy=b-v
        err=math.hypot(dx,dy)
        reference=(('端墙参照' if view=='Y06' else '平面参照' if view=='Y05' else '拟合参照') if i<len(pts) else ('视线复核' if view=='Y06' else '轮廓复核' if view=='Y05' else '修订复核' if view in ['B01','E01'] and 'Y06' in cams and i==len(pts) else '留出检查'))
        if v6 and view in ('J04','J06') and i>=len(pts):reference='构件复核'
        if view in ('K05','Q04','Q05','Q06'):reference='轮廓参照'
        if v6 and view=='J01':reference='环缘半径参照' if i<len(pts) else '环缘半径复核'
        if v6 and view=='B02' and i>len(pts):reference='构件复核'
        data=[view,src,n,reference,w,h,round(x,3),round(y,3),round(z,3),u,v,round(a,2),round(b,2),round(dx,2),round(dy,2),round(err,2)]
        records.append(data)
        if i<len(pts):errors.append((err,n))
        else:withheld.append(data)
    values=[e for e,j in errors]
    rms=math.sqrt(sum(x*x for x in values)/len(values))
    stats[view]=dict(photo=src,w=w,h=h,n=len(values),median=round(statistics.median(values),2),rms=round(rms,2),worst=round(max(values),2),worst_label=max(errors)[1],median_perc=round(statistics.median(values)*100/w,2),check=withheld)
    print('CONTROL',view,len(values),stats[view]['median'],stats[view]['worst'],max(errors)[1],[(r[2],r[11:13],r[15]) for r in withheld])
head=['镜号','原图','点位','用途','原图宽','原图高','模型X米','模型Y米','模型Z米','原图u','原图v','投影u','投影v','横差px','纵差px','距离px']
with (dest/'05_照片投影点.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(head);w.writerows(records)
(dest/'05_照片投影汇总.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),'utf8')
(dest/'05_塔冠视线.json').write_text(json.dumps(sight,ensure_ascii=False,indent=1),'utf8')
print('FIRST HIT',[(d['view'],d['first']) for d in sight if d['belowTip']==.06])
print('ANCHOR top',tuple(round(a,3) for a in [X,Y,top]),len(records),'points')

