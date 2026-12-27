"""从重新打开的 .blend 直接测几何。只检查模型内部，不将结果解释为现场尺寸。"""
from pathlib import Path
from mathutils import Vector
from itertools import pairwise
import bpy,json,math,csv
root=Path(__file__).resolve().parents[1]
file=Path(bpy.data.filepath)
out=root/('工作' if file.stem.startswith('draft') else '05_核对')/('v08' if ' · 08 ' in bpy.context.scene.name else 'v07')
out.mkdir(exist_ok=True)
sc=bpy.context.scene
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
obs=[o for o in sc.objects if o.type=='MESH' and o.visible_get() and not o.hide_render]
items={o.name:o for o in obs}
def r(p):return [round(k,4) for k in p]
def shoot(start,axis,length):
    ok,hit,n,i,o,m=sc.ray_cast(dg,Vector(start),Vector(axis),distance=length)
    return (o.name,r(hit)) if ok else ('',[])
def result(key,ok,note):
    checks.append([key,bool(ok),note])
    if not ok:print('REVIEW',key,str(note)[:380],flush=True)
checks=[]
seats=sorted([o for o in obs if '生肖' in o],key=lambda o:o['序位估计'])
animals=[o for o in obs if '动物' in o]
result('仅一组十二座，十二个可独立编辑的动物子网格',len(seats)==len(animals)==12 and len(set(o.data.name for o in animals))==12 and all(len(o.children)==1 and o.children[0] in animals for o in seats) and not any('生肖占位' in o.name for o in obs),[o.name for o in seats])
ps=[o.matrix_world.translation for o in seats]
center=(ps[0]+ps[-1])/2
rad=[(p-center).length for p in ps]
theta=[math.degrees(math.atan2(p.y-center.y,p.x-center.x))for p in ps]
span=theta[-1]-theta[0]
result('以端点中点拟合圆心，角跨度 180°',max(rad)-min(rad)<.002 and abs(span-180)<.01 and all(i<j for i,j in pairwise(theta)),dict(中心=r(center),半径米=round(sum(rad)/12,3),跨度度=round(span,4),最大半径差米=round(max(rad)-min(rad),6)))
result('弧线的开口向西侧钟楼，弧顶靠东段',all(p.x>=center.x-.001 for p in ps) and max(p.x for p in ps)<27 and center.x>-16 and abs(center.y-298.5)<.15,dict(钟楼模型XY=[-16,298.5],街东段西缘X=27,弧顶X=round(center.x+rad[0],3),座中心最大X=round(max(p.x for p in ps),3)))
fronts=[(p-center).normalized().dot(o.matrix_world.to_quaternion()@Vector((-1,0,0)))for p,o in zip(ps,seats)]
dist=[(q-p).length for p,q in pairwise(ps)]
corners=lambda o:[o.matrix_world@Vector(v) for v in o.bound_box]
walk=min(p.y for p in corners(seats[6]))-max(p.y for p in corners(seats[5]))
result('各座朝弧内，基座相离，中线可通行',max(fronts)<-.999 and min(dist)>2.3 and walk>1.,dict(最小中心间距米=round(min(dist),3),中线两座包围盒间距米=round(walk,3)))
gaps=[];table=[]
for i,(p,o) in enumerate(zip(ps,seats)):
    block,at=shoot((p.x,p.y,p.z-.0003),(0,0,-1),.17)
    gap=p.z-at[2] if at else 9.
    gaps.append(round(gap,4))
    a=o.children[0];bounds=[a.matrix_world@v.co for v in a.data.vertices]
    table.append([i+1,o['生肖'],*r(p),round(theta[i],4),round(rad[i],4),round(max(v.z for v in bounds)-p.z,3),round(gap,4),a['外观依据']])
result('基座与广场铺地贴合，模型差值小于一厘米',max(gaps)<.01,gaps)
with (out/'生肖位置.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow('暂排序 生肖 座底X米 座底Y米 座底Z米 弧心方位度 圆心距米 含座总高米 底心至下层铺地米 备注'.split());w.writerows(table)
result('保留单一可调材质，默认为照片灰色',any(m.name.startswith('生肖表面') and m.use_nodes and m.node_tree.nodes.get('铜色比例') and m.node_tree.nodes['铜色比例'].outputs[0].default_value==0 for m in bpy.data.materials),'实物材料未做鉴定')
stair=[o for o in obs if o.get('扶梯组')]
tops={tuple(o['上口中心']) for o in stair};feet={tuple(o['下口中心']) for o in stair}
result('西段中间横桥仅一组扶梯',len(tops)==len(feet)==1 and len(stair)==4 and not any(o.name.startswith(('商街东端','商街西端')) for o in obs),[o.name for o in stair])
high,low=Vector(next(iter(tops))),Vector(next(iter(feet)))
axis=Vector((-16.,298.5))
result('U03 从新民广场先遇上行入口，向西升到中桥',high.x<low.x<axis.x and abs(high.y-low.y)<.01 and low.z<high.z and all('上行入口' in o.get('依据','')for o in stair),dict(新民广场钟楼XY=list(axis),入口到钟楼平面距离米=round((axis-low.xy).length,3),上口到钟楼平面距离米=round((axis-high.xy).length,3),标高差米=round(high.z-low.z,3),限制='两路的上行侧尚未确认'))
bridge=next(o for o in obs if '中桥 · 桥面' in o.name)
verts=[bridge.matrix_world@v.co for v in bridge.data.vertices]
edge=max(v.x for v in verts);top=max(v.z for v in verts)
hit,xyz=shoot((high.x-.77,high.y+.87,12.1),(0,0,-1),3.)
result('上口对齐实际桥面东缘，检查平台高差',abs(edge-high.x)<.006 and abs(top-high.z)<.015 and xyz and abs(high.z-xyz[2])<.018,dict(上口=r(high),下口=r(low),桥面东缘=round(edge,4),承接面=hit,交点=xyz))
steps=[]
for sign in (-1,1):
    path=[]
    for i in range(24):
        x=low.x+(high.x-low.x)*(i+.5)/24
        ob,at=shoot((x,high.y+.87*sign,11.77),(0,0,-1),6.)
        path.append([ob,at])
    steps.append(path)
result('两列踏步逐级抬升，无穿越桥板或横栏',all(all('踏板梳齿' in ob for ob,v in pp) and all(.15<q[1][2]-p[1][2]<.211 for p,q in pairwise(pp)) for pp in steps),[[q[1][2] if q[1] else None for q in pp] for pp in steps])
old=[]
for x in [-147.,-144.5,-141.05,-139.9,-55.15,-53.09,-50.2,-48.71]:
    for sign in [-1,1]:old.append(shoot((x,298.48+.87*sign,9.14),(0,0,-1),4.))
result('两处旧落点的十六条竖向射线直达铺地',all(v and v[2]<6.01 for ob,v in old),old)
cross=[];rails=[]
for x in [-150.2,-94.63,-46.54]:
    for side in [-1,1]:
        for offset in [-.87,.87,-2.67,2.67]:
            ob,loc=shoot((x+side*(3.31/2+.41),298.47+offset,10.81),(-side,0,0),.82)
            needed=not (x==-94.63 and side>0 and abs(offset)<2.02)
            rails.append([x,side,offset,needed,ob])
        for along in [-.79,0.,.79]:
            ob,loc=shoot((x+along,298.47+side*3.21,10.87),(0,side,0),2.7)
            cross.append([x,side,along,ob])
result('仅中桥东侧在两道扶梯处断开玻璃护栏',all((bool(o) and '桥栏' in o)==need for x,s,z,need,o in rails),rails)
result('三座横桥各侧均能横穿至店前',not any(o for x,s,z,o in cross),cross)
if out.name=='v08':
    east=[o for o in obs if o.get('编号')=='S7.02']
    west=[o for o in obs if o.get('编号')=='S7.01' and o.name.endswith('桥面')]
    oldnames=[o.name for o in sc.objects if o.name.startswith('S7.02') and any(k in o.name for k in ['桥面','桥栏','走廊','连廊','扶梯'])]
    result('西段三座桥保留，东段无旧桥、护栏及过渡对象',len(west)==3 and not oldnames,dict(西段=[o.name for o in west],局部残留=oldnames))
    # 含倒角的实际场景包围盒。每一件高于街面 0.40 m 的东段建筑网格
    # 必须都落在独立的南翼或北翼，区间之间为空，防止漏删横梁或栏板。
    bands=[]
    for o in east:
        ev=o.evaluated_get(dg)
        p=[ev.matrix_world@Vector(q) for q in ev.bound_box]
        if max(v.z for v in p)<6.23:continue
        bands.append((o.name,min(v.y for v in p),max(v.y for v in p)))
    y1=max(v[2] for v in bands if v[2]<298.5)
    y2=min(v[1] for v in bands if v[1]>298.5)
    middle=[n for n,a,b in bands if a<=298.5<=b]
    result('两翼独立，楼体与附属构件的投影均不横穿街心',not middle and y2-y1>12.3,
           dict(模型上部保守净宽米=round(y2-y1,3),南北最近包络Y=r([y1,y2]),跨中线=middle,检查网格数=len(bands)))
    for desc,xs,ys in [('广场侧原横桥',[27.68,28.67,29.72],[292.5+v for v in range(13)]),
                       ('二食堂侧原横桥',[59.27,60.33,61.42],[292.5+v for v in range(13)]),
                       ('原二层两侧通廊',[27.356+i for i in range(36)],[292.1,293.34,303.52,304.9]),
                       ('内街露天通道',[27.356+i for i in range(36)],[295.2,296.6,298.5,300.,301.8])]:
        test=[(x,y,*shoot((x,y,26.),(0,0,-1),24.)) for x in xs for y in ys]
        heights=[v[2] for x,y,n,v in test if v]
        bad=[(x,y,n,v) for x,y,n,v in test if not v or not 5.21<v[2]<6.11]
        result(desc+'垂直射线均落至地面',not bad,dict(样本=len(test),模型首交高程范围米=[min(heights),max(heights)],异常=bad[:8]))
    def arches(k):
        return [o.name for o in east if k in o.name]
    result('两翼各有独立角塔、拱窗及短筒顶，八个东段镜头可用',
           all(len(arches(w))==2 for w in ['角塔攒尖帽','弧形山墙和短筒顶','角塔拱窗']) and
           len([o for o in sc.objects if o.type=='CAMERA' and o['镜号'].startswith('Q')])==8,
           arches('角塔攒尖帽')+arches('弧形山墙和短筒顶'))
    trees=[o for o in obs if o.get('街北侧修枝')]
    mins={o.name:round(min((o.matrix_world@v.co).y for v in o.data.vertices),3) for o in trees}
    result('北翼一侧树冠与角塔、檐口分开',len(trees)==6 and min(mins.values())>320.79,mins)
    seams=[]
    for left,right in [(26.,27.168),(66.52,68.35)]:
        ys=[]
        for k in range(51):
            ob,p=shoot((left+(right-left)*k/50,298.49,7.4),(0,0,-1),3.)
            if p:ys.append(p[2])
        seams.append(dict(样本=len(ys),最大相邻高差米=round(max(abs(q-p)for p,q in pairwise(ys)),4)))
    result('两端铺装接缝中心线连续，样本相邻高差小于 2.5 cm',all(q['样本']==51 and q['最大相邻高差米']<.025 for q in seams),seams)
report={'工程':file.name,'场景':sc.name,'说明':'由重开场景的对象顶点、变换与射线检查模型的一致性。位置、朝向和尺寸仍以记录中的证据等级为准。','通过':all(q[1]for q in checks),'各项':[dict(检查=k,通过=b,详情=n)for k,b,n in checks]}
(out/'商街与生肖几何检查.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf8')
print('AUDIT S7',len(checks),report['通过'],flush=True)
if not report['通过']:raise ValueError('请核对具体项目')

