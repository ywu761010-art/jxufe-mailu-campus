"""从重新打开的 .blend 直接测几何。只检查模型内部，不将结果解释为现场尺寸。"""
from pathlib import Path
from mathutils import Vector
from itertools import pairwise
import bpy,json,math,csv
root=Path(__file__).resolve().parents[1]
file=Path(bpy.data.filepath)
out=root/('工作' if file.stem.startswith('draft') else '05_核对')/'v07'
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
report={'工程':file.name,'场景':sc.name,'说明':'由重开场景的对象顶点、变换与射线检查模型的一致性。位置、朝向和尺寸仍以记录中的证据等级为准。','通过':all(q[1]for q in checks),'各项':[dict(检查=k,通过=b,详情=n)for k,b,n in checks]}
(out/'商街与生肖几何检查.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf8')
print('AUDIT S7',len(checks),report['通过'],flush=True)
if not report['通过']:raise ValueError('请核对具体项目')

