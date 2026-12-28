"""L01 是 2022 年的非机动车区域指引。车架、车辆和停放数量均为示意。"""
from modules import *
from trees import plant,row,index
from axis import chair,light,bed
R=random.Random(401)
# (组, 代码, 文字定位, X, Y, 排向, 一排车位示意数量)
places=[
 ('N1','NB01','第三食堂西',128.3,702.2,75,9),
 ('N2','NB02','北区宿舍4与8栋之间花坛东侧',130,474,-9.5,9),
 ('S5','SB01','静庐 A 与 C 之间',-76,370,0,15),
 ('S5','SB02','第一食堂东广场北段',-185,321.6,0,13),
 ('S7','SB03','商业街复合餐厅南侧附近',-96,279,90,6),
 ('S7','SB04a','十二生肖广场西侧',-33.7,282.6,84,9),
 ('S7','SB04b','十二生肖广场东侧',22,281.6,90,10),
 ('S6','SB05','第二食堂南侧尚智路旁',124,264.76,0,15),
 ('S5','SB06','宁庐北面',-220,268.6,0,16),
 ('S1','SB07','图文信息大楼北面',15.6,109.38,0,20),
 ('S6','SB08','田径场与和庐B栋之间乐群大道',152,205,90,14),
 ('S2','SB09','萃庐东门与礼堂西侧之间',-174,-39.6,90,12),
 ('S3','SB10','群庐西门偏南',177.62,-113.38,0,9),
 ('S3','SB11','英庐内院南侧',206.1,-216.64,-4,13),
 ('S2','SB12','荟庐东侧入口偏北',-255,-177,0,12),
 ('S2','TB01','临时区 一教北面',-65,-100,0,13),
 ('S3','TB02','临时区 二教北面',65,-100,0,13)]
def bike(n):
    g=Mesh();c=['verm','metal','glass2','board','slate','blueRail','gold','steel'][n%8]
    for y in [-.51,.51]:
        for j in range(12):
            a=j*pi/6;b=a+pi/6
            def wheel(a,r=.324):return (0,y+r*cos(a),.341+r*sin(a))
            g.rod(wheel(a),wheel(b),.026,'rubber',5)
            g.rod(wheel(a,.29),wheel(b,.29),.011,'silver',4)
            if j%2==0:g.beam((0,y,.34),wheel(a,.3),.009,.009,'steel')
        g.rod((-.088,y,.34),(.088,y,.34),.041,'steel',7)
    for a,b in [((-.51,.34),(-.205,.8)),((-.51,.34),(0,.3)),((-.21,.86),(0,.3)),((-.16,.73),(.34,.73)),((0,.3),(.34,.71)),((.51,.34),(.28,1.04))]:
        g.rod((0,*a),(0,*b),.026,c,6)
    g.box(0,-.21,.87,.147,.285,.068,'rubber')
    g.rod((-.33,.28,1.02),(.33,.28,1.02),.024,'steel')
    g.rod((.09,0,.306),(-.09,0,.306),.099,'slate',12)
    for s in [-1,1]:
        g.box(.13*s,.113*s,.28,.12,.096,.027,'steel')
        g.box(.297*s,.261,1.02,.097,.089,.062,'rubber')
    if n%3==1:
        g.box(0,.57,.73,.291,.251,.166,'steel')
        g.box(0,.57,.897,.316,.279,.026,'wire')
    g.rod((0,.07,.34),(.13,.055,.001),.014,'steel',5)
    return buildmesh('停车示意 · 单车 '+str(n),g.v,g.f,g.mi,list(g.keys),g.sm)
def find(x,y,a,k):
    def dist_tree(x,y):
        p,q=int(x//5),int(y//5)
        return any((x-u)**2+(y-v)**2<1.82**2 for i in range(p-1,p+2) for j in range(q-1,q+2) for u,v in index.get((i,j),[]))
    # 剔除地面建筑、行车道、湖面与主干，优先就近旋转调整
    near=[]
    for uu in units.values():
        for b in uu.blocks:
            l,s,r,t=bbox(b.poly)
            if b.z<=2 and l-18<x<r+18 and s-18<y<t+18:near.append(b.poly)
    for p in lakes.values():
        l,s,r,t=bbox(p)
        if l-18<x<r+18 and s-18<y<t+18:near.append(p)
    drive=[]
    for p,w,kind,i in roads.values():
        l,s,r,t=bbox(p)
        if l-21<x<r+21 and s-21<y<t+21 and kind!='path':drive.append((p,w/2+.32))
    def fine(u,v):
        return (not dist_tree(u,v) and not any(inside((u,v),p) or pdist((u,v),p+p[:1])<.55 for p in near) and not any(pdist((u,v),p)<w for p,w in drive))
    offsets=[(i,j) for i in range(-12,13) for j in range(-9,10)]
    for size in [k,round(k*.71),6,4]:
        for i,j in sorted(offsets,key=lambda p:p[0]**2+p[1]**2):
            u,v=off(x,y,a,i,j)
            if not fine(u,v):continue
            if -140<x<-89 and 274<y<280 and v<276.42:continue
            if all(fine(*off(u,v,a,dx*size*.4,dy)) for dy in (-1.02,1.02) for dx in [-1,1,-.5,.5,0]):
                return u,v,a,size
    return None
def park():
    ms=[bike(i) for i in range(8)]
    rec=[]
    for zone,k,n,x,y,a,q in places:
        pos=find(x,y,a,q)
        if pos is None:print('BIKE location pending',k);continue
        x,y,a,q=pos
        c=group(zone,'07 非机动车与小品')
        g=Mesh();t=Mesh();f=Frame(x,y,height(x,y)+.25,a)
        step=.81
        # 逐小段跟随坡度，车架和简化车身可分别隐藏
        count=0
        for i in range(q):
            xx=(i+.5-q/2)*step
            u,v=f.xy(xx,0);z=height(u,v)+.26
            ff=Frame(u,v,z,a)
            ff.box(g,0,0,-.22,step+.005,2.33,.22,'roadedge','walk')
            ff.box(g,-step/2,0,.004,.042,2.27,.016,'line')
            ff.box(g,0,-1.085,.003,step,.065,.019,'line')
            if i%2==0:
                for yy in [.29,.77]:
                    ff.cyl(t,-.397,yy,0,.029,.64,'steel',6)
                ff.box(t,-.397,.53,.62,.058,.54,.061,'steel')
            if R.random()<.74 or i==0:
                o=locate(bpy.data.objects.new(k+' · 单车 '+str(i+1).zfill(2),R.choice(ms)),c,ff.pt(0,R.uniform(-.092,.139),.017))
                o.rotation_euler=(0,R.uniform(-.08,.01),radians(a+R.uniform(-6,6)));count+=1
        g.finish(k+' │ '+n,c,prop={'来源':'L01 · 2022-11-15 示意','说明':'不表示最新停车规定，不按实地车位数量建模。'})
        t.finish(k+' │ 车架',c)
        rec.append([k,zone,n,round(x,2),round(y,2),a,q,count,'L01','方位有出处，落点、车种、数量、排向及现状待核。'])
    with (root/('工作' if STAGE>=10 else '06_建模/数据')/'非机动车示意.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        w=csv.writer(fp);w.writerow(['编号','分区','位置','X','Y','排向','车位示意','车辆示意','来源','说明']);w.writerows(rec)
    print('BIKES',len(rec),'sites',sum(row[7] for row in rec),'instances',flush=True)
def athletics_extra():
    g=Mesh();t=Mesh()
    # 投掷及跳远见 A20。沿训练场西侧、东侧边缘估放，无标准场地认证含义
    z=7.8
    g.box(182.32,-14,z+.11,2.88,64,.12,'running')
    for i in [-1,1]:
        g.box(182.32+.67*i,-14,z+.226,.059,64,.018,'line')
    g.box(182.32,-46,z+.139,3.29,9.12,.21,'earth',top='sand')
    g.box(182.32,-39,z+.218,1.26,.17,.071,'line')
    g.cylinder(250.2,-57.4,z+.13,1.47,.13,'concrete',32)
    g.arcb(250.2,-57.4,1.026,1.13,0,360,z+.26,.051,'line',36)
    for i in range(8):
        a=166+i*21.21;u,v=polar(250.2,-57.4,1.99,a)
        g.cylinder(u,v,z+.18,.05,4.33,'wiregreen',6)
        if i:
            pt=polar(250.2,-57.4,1.99,a-21.21)
            for zz in [0.44,2.61,4.32]:g.rod((*pt,z+zz),(u,v,z+zz),.022,'wiregreen',5)
    if STAGE>=9:
        g.finish('独立足球场 │ 跳远及投掷示意',group('S4','04 田径与足球'),prop={'口径':'A20 仅支持两种设施存在，具体方位、器材和尺寸估计。'})
        return
    # 水泥看台平台口、分段栏杆及中央遮棚下立柱
    for j in range(3):
        y=210+(j-1)*23.31
        t.box(178.63,y,z+.11,1.07,5.76,2.14,'stone2')
        t.box(179.21,y,z+.26,.16,4.9,1.85,'glass5')
        t.box(178.98,y,z+2.2,1.71,6.42,.22,'white')
        for d in [-1,1]:
            t.box(179.43,y+2.43*d,z+.18,.3,.27,2.14,'white')
        for d in [-2,-1,0,1,2]:t.box(179.34,y+d,z+.16,.11,.076,1.87,'silver')
    for j in range(7):
        y=173.7+j*11.92
        t.rod((168.86,y,z+5.63),(177.59,y,z+1.55),.043,'steel',8)
        for p in range(6):
            t.cylinder(168.86+p*1.74,y,z+4.65-p*.815,.042,.97,'steel',8)
    g.finish('独立足球场 │ 跳远及投掷示意',group('S4','04 田径与足球'),prop={'口径':'A20 仅支持两种设施存在，具体方位、器材和尺寸估计。'})
    asset(units['S4.04'],'中央雨棚下平台与阶间扶手',t)
def bamboo():
    # 物业清单只记「静庐西边」。在界内、西楼和车道之间留空补种，非每株实测
    from grounds import okay
    for i in range(10):
        for j in range(30):
            x=-272.55+i*2.77+R.uniform(-.91,.91)
            y=346+j*2.912+R.uniform(-.78,.78)
            if y<362 and x>-265:continue
            if not okay(x,y):continue
            if any(pdist((x,y),p)<w*.5+.71 for p,w,kind,src in roads.values()):continue
            plant('S5',x,y,R.uniform(6.33,9.72),'竹',aspect=1.18,sep=2.36,cat='08 静庐西侧竹林')
def run():
    park()
    bamboo()
    athletics_extra()
