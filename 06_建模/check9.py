"""在 Blender 中重新打开 v09 后运行。检查实际几何、引用、一致性，不据此声称现场精度。"""
import csv,json,hashlib,math,sys
from collections import Counter
from pathlib import Path
import bpy
from mathutils import Vector,Matrix
base=Path(__file__).resolve().parent;root=base.parent
sys.path.insert(0,str(base))
sc=bpy.context.scene
assert sc.name.startswith('麦庐园 · 09')
data=root/'05_核对';work=root/'工作';file=Path(bpy.data.filepath)
draft=file.stem.startswith('draft')
dest=(work if draft else data)/'v09';dest.mkdir(exist_ok=True)
src=work if draft else dest
argv=sys.argv;sys.argv=[argv[0],'--','9']
from entry9 import GATES
sys.argv=argv
def read(p):
    with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def write(p,rows):
    with (dest/p).open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
checks=[]
def check(label,ok,d):
    checks.append(dict(检查=label,通过=bool(ok),数据=d))
    if not ok:print('MISS',label,str(d)[:550],flush=True)
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
def hit(p,dr,d):
    okay,point,no,fac,o,m=sc.ray_cast(dg,Vector(p),Vector(dr),distance=d)
    return (o.name,point) if okay else ('',None)
oset=[o for o in sc.objects if o.type=='MESH' and o.visible_get() and not o.hide_render]
owners={o['编号']:o for o in sc.objects if o.type=='EMPTY' and o.get('编号')}
cams={o.get('镜号'):o for o in sc.objects if o.type=='CAMERA'}
ids={r['ID'] for r in read(root/'00_资料'/'来源表.csv')}
pics=read(root/'00_资料'/'逐图索引.csv');ids.update(r['图片ID'] for r in pics)
stores=read(src/'店招定位.csv');near=read(src/'建筑近景.csv')
check('50 组近景、两段商业街与四座校门覆盖 56 个建筑组',
    {r['编号'] for r in near}|{'S7.01','S7.02'}|{a.code for a in GATES}==set(owners) and len(owners)==56 and len(near)==50,
    dict(近景=len(near),构件组=len(owners),新增面数=sum(int(list(r.values())[-1]) for r in near)))
miss=[]
for i in near:
    if not any(o.parent==owners[i['编号']] and o.get('阶段')=='v09' for o in oset):miss.append(i['编号'])
check('新增近景实际有父级与网格',not miss,miss)
unknown=sorted({s for i in stores+near for s in i.get('资料ID',i.get('来源索引','')).split() if s not in ids})
check('本次牌面与补充建筑资料均在索引中',not unknown,unknown)
mismatch=[];local=0
for r in pics:
    p=root/'00_资料'/r['本地']
    if p.is_file():
        local+=1
        if hashlib.sha256(p.read_bytes()).hexdigest()!=r['SHA256']:mismatch.append(r['图片ID'])
check('可用的本地参考与索引摘要一致',not mismatch and local in (0,len(pics)),dict(参考数=len(pics),本机已读=local,不符=mismatch))
expected=[f'{key}{n:02d}'for key,lo,hi in [('S',1,17),('G',5,12),('R',1,27),('T',1,6),('W',1,11),('H',11,16),('P',31,37),('M',11,16)]for n in range(lo,hi+1)]
check('新增 88 个机位全部可选',all(n in cams for n in expected) and len(cams)==230,dict(新增=len(expected),全部=len(cams),缺少=sorted(set(expected)-set(cams))))
# 对准实际字模的本地 Y 正向，不以画面左右代替地理方向。
garden=[]
for s,word in [(-1,'臻于至善'),(1,'敬业乐群')]:
    prev=100
    for i,a in enumerate(word):
        o=next(o for o in oset if o.name=='至善 · '+a)
        p=o.matrix_world.translation
        out=Vector((p.x,p.y-14,0));up=(o.matrix_world.to_3x3()@Vector((0,1,0))).normalized()
        angle=math.degrees(math.acos(min(1.,max(-1.,out.normalized().dot(up)))))
        ok=o.get('文字')==a and p.x*s>0 and p.y<prev and angle<.03 and abs(out.length-25.66)<.001 and o.matrix_world.to_3x3().determinant()>0
        garden.append(dict(侧='西' if s<0 else '东',北起=i+1,字=a,X=round(p.x,3),Y=round(p.y,3),字顶方位度=round(math.degrees(math.atan2(up.y,up.x))%360,2),字顶偏离径向度=round(angle,4),方向='字脚朝旗杆' if ok else '检查',依据=o.get('比对依据')))
        prev=p.y
write('八字方向.csv',garden)
check('两侧各自从北到南，字脚均向旗杆，单字无镜像',all(t['方向']=='字脚朝旗杆' for t in garden),garden)
labels={o['牌号']:o for o in oset if o.get('部件')=='牌面'}
letters=[o for o in oset if o.get('部件')=='字模' and o.get('牌号')]
cnt=Counter(r['识读'] for r in stores)
bad=[]
for r in stores:
    o=labels.get(r['牌号'])
    if not o or o.get('读字')!=r['可读内容'] or o.parent not in (owners['S7.01'],owners['S7.02']):bad.append(r['牌号']);continue
    p=o.matrix_world.translation
    if math.dist(tuple(p)[:2],(float(r['中心X']),float(r['中心Y'])))>.34:bad.append((r['牌号'],'平面错位'))
    if not r['可读内容'] and any(q['牌号']==r['牌号'] for q in letters):bad.append((r['牌号'],'未识别却落字'))
check('牌面逐条对应、归属正确、无字牌不增补文字',len(labels)==len(stores)==84 and not bad,dict(面板=len(labels),字模=len(letters),含字面板=sum(bool(i['可读内容']) for i in stores),按辨识状况=dict(cnt),错位=bad))
m,t,c,s=[labels[k].matrix_world.translation for k in ['C-1-06','E-1-01','E-2-01','E-2-06']]
check('U05 向西先麦当劳，过中桥后天猫在左，菜鸟顺丰在楼上',
    min(m.x+94.63,-94.63-max(t.x,c.x,s.x),min(c.z,s.z)-t.z-3,298.47-max(p.y for p in (m,t,c,s)))>0,
    {n:[round(k,3) for k in p]for n,p in zip(('麦当劳','天猫','菜鸟','顺丰'),(m,t,c,s))})
gates=[]
for a in GATES:
    F=a.frame
    for side in (-1,1):
        objs=[o for o in oset if o.get('校门')==a.number and o.get('方向侧')==side]
        bar,cab,ped=[next(o for o in objs if o.get('部件')==t)for t in ('车行横杆','车道机箱','人行通道')]
        def transverse(p):return side*((p.x-a.x)*F.c+(p.y-a.y)*F.s)
        pivot=bar.matrix_world.translation;center=transverse(pivot)
        pt=[transverse(ped.matrix_world@v.co)for v in ped.data.vertices]
        ends=list(ped['通道中心'])
        opened=bar.matrix_world@Matrix.Rotation(math.radians(-79),4,'Y')@Vector((bar['杆长估计'],0,0))
        length=bar['杆长估计']
        closed=bar.matrix_world@Vector((length,0,0))
        # 逐根核对局部轴、闭合端横距和 79 度抬升。杆长随车道净距而变。
        rises=abs(opened.z-pivot.z-length*math.sin(math.radians(79)))<.002 and abs(transverse(opened)-(center-length*math.cos(math.radians(79))))<.002
        spans=abs(transverse(closed)-.571)<.005 and abs(closed.z-pivot.z)<.003
        okay=0<center<a.pole<min(pt)<min(ends)<=max(ends)<max(pt)<a.clear and abs(center-a.pole+.137)<.005 and rises and spans
        blocked=[];samples=[]
        for off in ends:
            for j in (-.22,0,.22):
                x=side*(off+j)
                for h0 in [.26,.84,1.5]:
                    obj,p0=hit(F.pt(x,-3.38,h0),(-F.s,F.c,0),6.76)
                    if obj:blocked.append([obj,off,j,h0])
                for i in range(-9,10):
                    obj,p0=hit(F.pt(x,i*.43,2.159),(0,0,-1),2.78)
                    samples.append(round(p0.z-a.z,4)if p0 is not None else None)
        row=dict(门=a.number,方位='东' if side>0 else '西',横杆转轴横距=round(center,3),估算杆长=round(length,3),模型抬杆垂直增量=round(opened.z-pivot.z,3),人行栏内边=round(min(pt),3),各道中心横距=' / '.join(str(round(v,3))for v in ends),人行栏外边=round(max(pt),3),门卫内边=a.clear,检验位置关系=okay,通行样本受挡数=len(blocked),铺装抽查数=len(samples),未命中或落差异常=sum(1 for v in samples if v is None or abs(v)>.17))
        gates.append(row)
        check(f'{a.number} 号门 {row["方位"]}侧，横杆转轴、人行栏、岗房次序与通路',okay and not blocked and not row['未命中或落差异常'],dict(模型米=row,遮挡=blocked[:3],范围=[min((x for x in samples if x is not None),default=None),max((x for x in samples if x is not None),default=None)]))
write('门区位置.csv',gates)
blocked=[]
for x in (-71,-125,71,125):
    for j in range(4):
        for dx in (-1.45,-.476,.476,1.45):
            for dz in (.67,1.48):
                obj,p0=hit((x+dx,-133.24,4.8+3.9375*j+dz),(0,1,0),2.41)
                if obj:blocked.append([x,j,dx,dz,obj])
check('一二教四道连廊每层接北楼处无遮挡',not blocked,dict(射线=128,受挡=len(blocked),示例=blocked[:8]))
check('校门与建筑分层、单位米，无自动脚本或外链库',sc.unit_settings.system=='METRIC' and sc.unit_settings.scale_length==1 and not bpy.data.libraries and not any(t.use_module for t in bpy.data.texts),dict(集合=len(bpy.data.collections),材质=len(bpy.data.materials)))
# 在保存后重新加载的场景上检查。取样坐标独立于生成过程，距离及高程是模型值。
def trace_route(name,start,direction,distance,lateral,heights):
    samples=[];blocked=[]
    for j in lateral:
        for z in heights:
            pos=(start[0]-direction[1]*j,start[1]+direction[0]*j,z)
            ob,pt=hit(pos,direction,distance)
            samples.append([round(x,3) for x in pos])
            if ob:blocked.append([ob,round(j,3),z,[round(x,3) for x in pt]])
    check(name,not blocked,dict(起点中心=start,方向=direction,距离=distance,抽检射线=len(samples),受挡=blocked[:10]))
def steps_test(label,tracks):
    obs=[]
    for x,y,z in tracks:
        ob,p=hit((x,y,z+.431),(0,0,-1),.8)
        value=round(p.z,4) if ob else None
        obs.append([round(x,3),round(y,3),value,round(z,4),ob])
    check(label,all(j[2]!=None and abs(j[2]-j[3])<.01 for j in obs) and all(a[2]<b[2] for a,b in zip(obs,obs[1:])),dict(自低至高_X_Y_读数_预期_命中=obs))
for side,axis in ((-1,'南'),(1,'北')):
    steps_test('U08 '+axis+'梯逐级升至中央台面',[(175.876,210+side*(8.65+5.40-(i+.5)*.30),7.8+.206+(i+1)*.17) for i in range(18)])
    trace_route('U17 '+axis+'侧开门处可从前场穿到台后',(178,210+side*15.211),(-1,0,0),11.18,(-.42,0,.42),(8.33,9.1,9.68))
platform=[hit((175.561,210+j,11.78),(0,0,-1),1.02)for j in (-8.512,-3.13,0,3.13,8.512)]
check('U08 双梯与台面齐平',all(o and abs(p.z-11.066)<.01 for o,p in platform),[(o,round(p.z,4) if o else None)for o,p in platform])
trace_route('W81 退墙前廊在台下连续贯通',(175.811,202.613),(0,1,0),14.785,(-.44,0,.44),(8.22,9.1,10.037))
steps_test('N93 台面后部逐级升向矮墙',[(172.35-(i+.5)*.633,210,11.066+.243*(i+1))for i in range(4)])
paint=[]
for i in range(1,9):
    for yy in (154.499,187.463,217.317,259.144):
        xx=225-36.5-i*1.22
        a,pa=hit((xx,yy,8.254),(0,0,-1),.42)
        b,pb=hit((xx+.28,yy,8.254),(0,0,-1),.42)
        paint.append([a,b,round(1000*(pa.z-pb.z),3) if a and b else None])
check('西直道含延长段 32 处道线落在面层，线顶与相邻跑道高差小于 5 mm',all('八道分道线' in (a or '') and '直道' in (b or '') and d is not None and 0<d<5 for a,b,d in paint),dict(高差毫米=[v[-1]for v in paint]))
beamObs=[hit((146.77,yy+.092,33.4),(0,0,-1),1.477)for yy in (157,203,249)]
clearObs=[hit((146.337,yy+.53,33.4),(0,0,-1),1.477)for yy in (157,203,249)]
check('和庐东端三处架空挑檐有横梁且格间透空',all('东端 · 透空挑架' in o for o,p in beamObs) and not any(o for o,p in clearObs),dict(外缘=[o for o,p in beamObs],格间=[o for o,p in clearObs]))
ends=[hit((172.361,y,15.53),(0,0,-1),6.33)for y in (151.68,152.46,263.54,264.36)]
check('I01 西看台南北段延伸至影像估读端点',all(('散座' in (n or ''))==bool(i in (1,2)) for i,(n,p)in enumerate(ends)),dict(由南至北=[n for n,p in ends]))
trunks=[o.name for o in oset if o.name.startswith('S4 · ') and 167.24<o.matrix_world.translation.x<175.86 and 151.2<o.matrix_world.translation.y<265.1]
check('端部阶座未穿入旧树点',not trunks,dict(重叠=trunks))
front=[hit((177.846,210+j,9.153),(-1,0,0),5.32)for j in (-5.87,-2.04,2.04,5.87)]
check('U17 台下有器材间门，未将中央误做出口',all('器材门' in ob for ob,p in front) and any('体育器材示意' in o.name for o in oset),[(ob,round(p.x,4)if ob else None)for ob,p in front])
bikes=read(src/'一教西口停车.csv')
veh=[o for o in oset if o.get('示意车型')and o.name.startswith('SB13')]
vnames={o.name:o for o in veh}
occupied=[r for r in bikes if r['车种']!='空位']
check('U11 U15 仅靠西湖侧的一条停车带，保留中央步道',
    len(veh)==len(occupied)==12 and {o['示意车型']for o in veh}=={'自行车','电动车'}
    and all(-145.63<float(r['X'])<-145.24 and abs(float(r['Y'])+145.54)>2 for r in bikes)
    and all(r['对象或示意位置'] in vnames and math.dist(tuple(vnames[r['对象或示意位置']].matrix_world.translation)[:2],(float(r['X']),float(r['Y'])))<.021 for r in occupied),
    dict(示意位=len(bikes),数量=dict(Counter(o['示意车型']for o in veh)),实物=sorted(vnames)[:2]))
trace_route('U15 从西口穿过停车带及首层连廊通向院心',(-151.72,-145.54),(1,0,0),33.68,(-1.02,-.51,0,.51,1.02),(5.23,5.58,6.33))
gink=read(src/'北区银杏.csv')
alleys={o.name:o for o in oset if o.name.startswith('R39 · 银杏')}
check('U09 过街至北区环岛前银杏分列大道两侧',
    len(gink)==len(alleys)==33 and {r['路侧']for r in gink}=={'东','西'} and all(
      r['对象']in alleys and abs(abs(float(r['X'])-2)-8.57)<.38 and 443.5<float(r['Y'])<588
      and math.dist(tuple(alleys[r['对象']].matrix_world.translation)[:2],(float(r['X']),float(r['Y'])))<.021 for r in gink),
    dict(点位=len(gink),对象=len(alleys),模型各侧=dict(Counter(r['路侧']for r in gink)),南端=min(float(r['Y']) for r in gink),北端=max(float(r['Y']) for r in gink)))
steps_test('U16 荟庐东门暂按三级升上门坪',[(-275.84+1.692-j*.343,-192.36+.373,4.8+.202+(.624-.202)*(j+1)/3)for j in range(3)])
hd=[hit((-261.27,-192.36+j,6.421),(-1,0,0),19.59)for j in (-4.077,4.077)]
check('U10 前凸门厅并排两组入口',all('两组门' in o and -277.33<p.x<-274.14 for o,p in hd),[(o,round(p.x,4)if o else None)for o,p in hd])
beds=read(src/'明德植坛分件.csv')
patches={o.name.split()[0]:o for o in oset if o.get('题材') in ('中国地图','世界地图')}
bed_ok=[]
for r in beds:
    obj=patches.get(r['植片'])
    if not obj:continue
    east,west=[fn((obj.matrix_world@Vector(p)).x for p in obj.bound_box)for fn in (max,min)]
    if obj['题材']==r['题材'] and (east<-30 if r['题材']=='中国地图' else west>30):bed_ok.append(r['植片'])
check('U12 明德广场西侧中国、东侧世界，分件独立',len(bed_ok)==len(patches)==len(beds)==32,dict(植片分布=dict(Counter(o['题材']for o in patches.values())),缺少或错位=sorted(set(r['植片']for r in beds)-set(bed_ok))))
tower=next(o for o in oset if o.name.startswith('S7.T1'))
tip=max((tower.matrix_world@Vector(v)).z for v in tower.bound_box)
center=tower.matrix_world.translation
check('U01 假山水塔南北顺序在商街与大活之间',abs(center.x+96)<.3 and abs(center.y-180)<.3 and 41<tip<42 and any(o.name.startswith('S7.T2')for o in oset),dict(底点=[round(k,3)for k in center],塔顶=round(tip,3)))
check('U18 五号门两楼间的净距最大',max(GATES,key=lambda a:a.clear).number==5,dict(模型估距={a.number:round(2*a.clear,2) for a in GATES}))
check('U01–U18 全部可追溯，补充表引证存在',all('U%02d'%k in ids for k in range(1,19)) and all(k in ids for r in beds+bikes+gink for k in r.get('资料ID',r.get('依据','')).split()),dict(现场条目=18,来源与图片=len(ids)))
from photo9 import verify
anchors,matched=verify(dest,sc)
check('取景参数与重开后 Blender 针孔投影一致',matched==8 and anchors==91,dict(机位=matched,点数=anchors))
report=dict(文件=file.name,场景=sc.name,说明='数值仅是本工程中的相对几何。通行检验是模型遮挡检查，不代表现场流线或安全认证。',通过=all(q['通过']for q in checks),各项=checks)
(dest/'近景与方向检查.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('AUDIT DETAIL',len(checks),report['通过'],flush=True)
if not report['通过']:raise ValueError('模型或索引需复核')
