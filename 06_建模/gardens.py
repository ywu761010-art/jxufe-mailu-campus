"""湖岸、罗盘广场、北区纪念与校史景观；雕塑仅保留大轮廓。"""
from modules import *
from trees import plant,row,R
from axis import chair,light,bed,circle
def bridge(g,l):
    # 西湖石拱桥，桥台与护栏按 G36 正视比例估计
    f=Frame(-198.2,-186.4,4.87,-8)
    def lower(u):return .03+3.14*sqrt(max(0,1-(u/6.42)**2))
    def top(u):return 3.91-max(0,abs(u)-3.18)*.388
    for i in range(40):
        x0=-12.4+.62*i;x1=x0+.62
        def side(y):return [(x0,y,lower(x0)),(x1,y,lower(x1)),(x1,y,top(x1)),(x0,y,top(x0))]
        f.quad(g,side(-1.79),'stone');f.quad(g,side(1.79)[::-1],'stone')
        f.quad(g,[(x0,-1.79,top(x0)),(x1,-1.79,top(x1)),(x1,1.79,top(x1)),(x0,1.79,top(x0))],'stone2')
        f.quad(g,[(x0,1.79,lower(x0)),(x1,1.79,lower(x1)),(x1,-1.79,lower(x1)),(x0,-1.79,lower(x0))],'granite')
        if abs(x0)>3.1:f.box(g,(x0+x1)*.5,0,top((x0+x1)*.5)-.11,.63,3.39,.27,'stone2')
        for s in [-1,1]:
            if abs(x0)<6.72:
                f.beam(l,(x0,1.83*s,lower(x0)+.074),(x1,1.83*s,lower(x1)+.074),.22,.22,'granite')
            f.beam(l,(x0,1.84*s,top(x0)),(x1,1.84*s,top(x1)),.29,.32,'stone2')
            f.beam(l,(x0,1.84*s,top(x0)+.55),(x1,1.84*s,top(x1)+.55),.17,.62,'stone')
            f.beam(l,(x0,1.84*s,top(x0)+1.05),(x1,1.84*s,top(x1)+1.05),.22,.16,'warm')
            if i%4==0:
                f.box(l,x0,1.84*s,top(x0)-.06,.31,.34,1.53,'granite')
                f.cyl(l,x0,1.84*s,top(x0)+1.44,.22,.21,'stone2',8,.142)
    for s in [-1,1]:
        f.box(g,s*11.52,0,-.22,2.19,3.67,.6,'granite')
        for j in range(1):f.box(l,12.39,1.84*s,top(12.39),.34,.34,1.48,'stone2')
def westlake():
    c=group('S2','03 水景')
    g=Mesh();l=Mesh();garden=Mesh();art=Mesh();shelf=Mesh()
    if STAGE<19:
        bridge(g,l)
        g.finish('西湖 │ 石拱桥及桥台',c);l.finish('西湖 │ 拱石与栏板',c,bevel=.022)
    x,y=-193,-158;z=5.01
    circle(art,x,y,z+.14,10.6,'cream',.38)
    circle(art,x,y,z+.198,8.77,'bronze')
    circle(art,x,y,z+.223,8.43,'stone2')
    for j in range(8):
        a=45*j
        p=polar(x,y,10.08 if j%2==0 else 8,a)
        for sign,m in [(-1,'brickred'),(1,'charcoal')]:
            q=polar(x,y,2.92,a+22.5*sign)
            tri=[(x,y),q,p]
            art.prism(tri,z+.224,.045,m)
    for j in range(10):
        shelf.arcb(x,y,10.41+j*.71,11.17+j*.71,-55,56,z-.204,.44+.29*(j+1),'stone',40,'stone2')
        shelf.arcb(x,y,10.37+j*.71,10.46+j*.71,-55,56,z+.218+.29*(j+1),.042,'granite',40)
    for j in range(14 if STAGE<19 else 0):
        a=68+j*16.9
        px,py=polar(x,y,10.48,a)
        bed(garden,px,py,z+.1,2.6,.75,.42,['bush','wine','hedge','goldleaf'][j%4],a-90)
    if STAGE>=4:
        import waterside
        waterside.west(x,y,z,garden,shelf,art)
    for j in range(27):
        k=R.choice([1,-1]);a=R.uniform(48,74)*k
        v=R.uniform(12.7,18.9)
        px,py=polar(x,y,v,a)
        if STAGE>=4:
            for _ in range(3):R.random()
            continue
        garden.ball(px,py,5.4,R.uniform(.83,2.7),R.uniform(.76,1.88),R.uniform(1.1,4.42),'brown' if j%3 else 'stone',6,5,.22,.22,smooth=False)
    for k in [-1,1]:
        light(garden,*polar(x,y,11.25,k*90),z,5.56,'road',10)
    for j,(u,v) in enumerate([(-202,-129),(-221,-132),(-235,-154),(-235,-167),(-217,-183),(-205.81,-195.58),(-204,-216),(-201,-232),(-187,-247),(-177,-222),(-180,-201),(-176,-187),(-177,-145)]):
        plant('S2',u,v,R.uniform(5,9.7),'柳' if j in [1,2,4,7,8,10] else '香樟',aspect=.72)
    for j in range(9):
        x=R.uniform(-201,-189);y=R.uniform(-240,-212)
        if inside((x,y),west):garden.cylinder(x,y,4.918,R.uniform(.25,.64),.042,'leaf',8)
    if STAGE<19:art.finish('西湖 │ 罗盘星纹',c);shelf.finish('西湖 │ 临水阶座',c);garden.finish('西湖 │ 护岸花带及山石',c)
    # 萃庐圆庭
    g=Mesh();t=Mesh()
    x,y=-222,-57
    circle(g,x,y,8.015,25.4,'walk',.25)
    circle(g,x,y,8.048,19.48,'brick',.09)
    circle(g,x,y,8.061,18.86,'stone2',.08)
    circle(g,x,y,8.076,15.73,'lawn',.057)
    circle(g,x,y,8.087,10.1,'walk',.07)
    circle(g,x,y,8.114,7.44,'grass',.046)
    for j in range(8):
        a=j*45
        p=Frame(x,y,8.09,a)
        p.box(g,13.6,0,0,22.8,2.6,.046,'walk')
        k=a+22.5
        plant('S2',*polar(x,y,13.26,k),R.uniform(4.7,6.7),'香樟' if j%3 else '红枫',aspect=.76)
        chair(t,*polar(x,y,17.7,k),8.1,k-90)
    g.box(-176,-56,7.81,28,7.14,.246,'pave')
    for j in range(7):
        t.box(-186+j*1.34,-56,8.047,.18,7,.026,'slate')
    if STAGE>=22:return  # 保留小树原始落点和随机数顺序。铺地与植坛由 courts22 细分。
    g.finish('萃庐 │ 圆庭',group('S2','04 院落'));t.finish('萃庐 │ 庭院座椅',group('S2','04 院落'))
def eastlake():
    c=group('S3','03 水景');g=Mesh();h=Mesh()
    for j in range(16):
        x,y=R.choice(east)
        g.ball(x,y,4.97,R.uniform(.5,1.74),R.uniform(.47,1.13),R.uniform(.52,1.94),'brown' if j%2==0 else 'stone',7,4,.14,.17,smooth=False)
    if STAGE<23:
        g.box(212,-167,4.88,35.7,4.21,.44,'warm')
        for j in range(51):g.box(194.6+j*.696,-167,5.31,.039,4.18,.022,'joint')
        for i in range(13):
            g.box(194.36+2.94*i,-164.88,5.3,.22,.24,1.2,'stone2')
            if i%2==0:g.cylinder(194.36+2.94*i,-164.88,4.79,.28,.58,'granite',10)
        for v in [6.34,5.85,5.61]:g.box(212,-164.88,v,35.4,.14,.122,'limestone')
    h.stripe([(163,-161),(177,-172),(201,-173),(230,-172),(256,-166)],3.68,5.02,'walk',.27)
    h.stripe([(166,-119),(181,-126),(201,-131),(214,-136)],3.17,5.045,'walk',.31)
    for j,(x,y) in enumerate([(172,-154),(172,-139),(182,-127),(196,-130),(221,-145),(232,-143),(252,-151),(238,-166),(186,-171),(217,-169)]):
        plant('S3',x,y,R.uniform(5.88,9.1),'柳' if j%2==0 else '香樟',aspect=.89)
    for i in [0,1,2,3]:
        chair(h,180+i*6,-171,5.1,180)
        light(h,181+i*10,-126-i*3.7,4.95,4.36,'park')
    h.finish('东湖 │ 亲水步道与园灯',c);g.finish('东湖 │ 临水平台和景石',c)
    # 两处院落
    g=Mesh()
    circle(g,206,-212,5,5.6,'granite',.16)
    circle(g,206,-212,5.06,4.53,'water',.1)
    circle(g,206,-212,5.31,1.22,'bush',.25)
    g.box(199,-207,4.81,41,5.15,.16,'walk')
    for i in range(6):
        plant('S3',198+i*4.89,-95,4.73,'棕榈',aspect=.73,sep=2.2)
    if STAGE>=23:return  # 留下旧树木的抽样位置，庭院按照片重排
    for k in range(4):g.box(211+k*4.9,-95,7.82,2.42,5.24,.19,'grass')
    g.finish('东侧学院 │ 英庐与群庐内院',group('S3','04 院落'))
parkpaths=[]
def westpark():
    c=group('S7','03 麦庐公园')
    g=Mesh();h=Mesh()
    # 校图中的麦庐林地。U01 确认水塔位于该片的假山上。
    for u,v,r1,r2 in [(-120,215,26,30.5),(-122,159,17.7,23.8)]:
        path=[(u+r1*cos(k*pi/24),v+r2*sin(k*pi/24)) for k in range(49)]
        parkpaths.append(path);g.stripe(spans(path,1.14),2.3,.147,'walk',.24,surface_h)
        for j in range(5):
            a=j*72
            px=u+(r1-2)*cos(radians(a));py=v+(r2-2)*sin(radians(a))
            if hill(px,py)<.14:chair(h,px,py,surface_h(px,py)+.05,a-90)
    for path in [[(-162,150),(-118,148),(-103,169),(-116,183),(-112,213),(-139,238),(-149,254)],[(-162,231),(-143,220),(-111,213),(-103,194),(-103,177),(-110,156),(-106,145),(-69,151)],[(-151,123),(-136,135),(-102,147),(-86,149),(-83,173),(-72,179)]]:
        parkpaths.append(path);g.stripe(spans(path,1.18),2.55,.17,'walk',.25,surface_h)
    # 位置关系据 U01，点位由圆形塔顶与 P21_18 像方视线估放。v05 按和庐视线将塔高从约 18.6 m 调至 28.0 m。
    x,y=tower;z=surface_h(x,y)
    water=Mesh()
    water.cylinder(x,y,z,2.23,22.1,'stone',22,1.88)
    water.cylinder(x,y,z+21.7,2.11,5.4,'stone2',28,7.55)
    water.cylinder(x,y,z+27,7.6,1.43,'concrete',32,7.8)
    water.cylinder(x,y,z+28.4,7.88,.81,'towerGrey' if STAGE>=5 else 'silver',32,5.2)
    water.cylinder(x,y,z+29.2,1.97,1.37,'granite',20)
    for i in range(18):
        a=i*20
        water.rod((*polar(x,y,2.1,a),z+22),(*polar(x,y,7.6,a),z+27.21),.098,'granite')
    for i in range(3):
        water.cylinder(x,y,z+20.4+3.43*i,2.2+i*2.81,.32,'granite',32)
    water.cylinder(x,y,z-.42,4.42,1.08,'granite',32,4.26)
    if STAGE>=5:
        for i in range(1,11):
            r0=2.23-i/11*.35
            water.cylinder(x,y,z+i*1.966,r0+.031,.045,'granite',32)
        for i in range(2):water.cylinder(x,y,z+27.7+.51*i,7.85,.135,'joint',40)
        water.cylinder(x,y,z+29.19,3.37,.261,'slate',40,3.02)
    for i in range(26):
        px,py=polar(x,y,7.69,i*360/26)
        water.cylinder(px,py,z+28.39,.055,1.32,'steel',6)
    for h1 in [28.82,29.63]:water.arcb(x,y,7.63,7.79,0,360,z+h1,.105,'steel',54)
    tc=group('S7','04 假山与水塔')
    scaleZ=28.0/30.57 if STAGE>=5 else .608
    water.v=[(x+(u-x)*.625,y+(v-y)*.625,z+(k-z)*scaleZ) for u,v,k in water.v]
    water.finish('S7.T1 │ 假山水塔',tc,center=(x,y,z),prop={'依据':'U01 确认位于商业街与大学生活动中心之间假山上，P21_18、I01、C08_01、P21_24。','估算':'落点与塔冠直径约 9.8 m 为估计。塔高受和庐端墙视线、针孔拟合与树冠遮挡影响，见水塔复核。','落点':[x,y,z]})
    mound=Mesh();rocks=Mesh();steps=Mesh()
    for i in range(76):
        a=tau*i/76
        def coord(j,angle):
            rho=j/22*(1+.08*sin(3*angle)+.04*cos(5*angle))
            v=(x+rho*19.7*cos(angle),y+rho*32.8*sin(angle))
            return (*v,surface_h(*v)-.035)
        for j in range(22):
            p0,q0=coord(j,a),coord(j+1,a)
            p1,q1=coord(j,a+tau/76),coord(j+1,a+tau/76)
            if j==0:mound.plane([p0,q0,q1],'parkland')
            else:mound.quad(p0,q0,q1,p1,'parkland')
    for i in range(96):
        a=R.uniform(0,tau);rho=R.uniform(.23,.94)
        u=x+19.63*rho*cos(a);v=y+31.42*rho*sin(a)
        if (abs(u-x)<2.1 and v<y) or any(pdist((u,v),road)<2.44 for road in parkpaths):continue
        rocks.ball(u,v,surface_h(u,v)-.12,R.uniform(.51,2.24),R.uniform(.67,2.41),R.uniform(.48,1.61),R.choice(['concrete','earth','brown','stone']),7,4,.33,.22,smooth=False)
    for i in range(42):
        v=y-32+i*.694;zz=surface_h(x,v)
        steps.box(x,v,zz-.37,2.62,.724,.55,'stone2')
    steps.cylinder(x,y,z-.18,3.94,.23,'concrete',36)
    # 缓坡碎石与矮灌，台阶中央留净
    for k in range(94):
        xx=x+R.choice([-1,1])*R.uniform(1.97,8.83);yy=R.uniform(147,176)
        if any(pdist((xx,yy),path)<1.68 for path in parkpaths):continue
        rocks.ball(xx,yy,surface_h(xx,yy)+.13,R.uniform(.59,1.56),R.uniform(.6,1.83),R.uniform(.41,1.31),R.choice(['hedge','bush','leaf','bush','wine']),8,5,.21,.25)
    mound.finish('S7.T2 │ 林间假山',tc,prop={'依据':'U01，起伏与树石布局为估算。','相对高差':5.65})
    rocks.finish('S7.T3 │ 山石',tc)
    steps.finish('S7.T4 │ 登山踏步 · 示意',tc)
    for j in range(22):
        a=j*2.387;rho=.45+.43*R.random()
        xx=x+17.6*rho*cos(a);yy=y+30.4*rho*sin(a)
        if (abs(xx-x)>4.2 or yy>y) and all(pdist((xx,yy),road)>1.68 for road in parkpaths):plant('S7',xx,yy,R.uniform(6.8,10.6),'香樟',aspect=.96,sep=3.14)
    g.finish('麦庐 │ 林下环路',c);h.finish('麦庐 │ 林间座椅',c)
def xinmin():
    g=Mesh();t=Mesh();z=5.55;c=group('S7','02 商业街广场')
    g.box(-3.5,298.6,z+.058,61.4,51.6,.193,'pavePink')
    g.box(-3.5,298.6,z+.232,53.1,46.7,.036,'terracotta')
    if STAGE>=14:
        g.box(-88.68,298.6,z+.092,126.57,12.61,.124,'walk')
        g.box(39.578,298.6,z+.11,47.838,11.9,.114,'walk')
    else:
        g.box(-95,298.6,z+.092,139,12.61,.124,'walk')
        g.box(53,298.6,z+.11,73,11.9,.114,'walk')
    for side in [-1,1]:
        for k in range(0 if STAGE>=14 else 2):
            g.box(-95,298.6+side*(4.26+k*.47),z+.22,135,.11,.038,'brown')
        if STAGE<14:g.box(79,298.6,z+.09,21.1,56,.13,'walk')
        if STAGE<7:
            for i in range(5):
                bed(t,12.6,298.6+side*(9.73+i*3.46),z+.25,5.05,2.04,.61,'bush')
        for i in range(4):
            if STAGE<7:light(t,-140+34*i,298.6+side*4.5,z+.23,4.49,'park')
    if STAGE>=5:
        import plaza
        plaza.add(c,z)
    else:
        for i in range(26):
            g.box(-29.5+i*2.08,298.6,z+.268,.055,46.98,.018,'braid')
            if i<23:g.box(-3.4,275.82+i*2.04,z+.269,53.19,.063,.02,'braid')
        for k in range(12):
            # 小尺度基座表达十二生肖组雕的节奏，不虚构具体形象
            xx=-13.6+k*2.76;yy=320.1
            t.box(xx,yy,z+.21,1.48,1.63,.7,'granite')
            t.ball(xx,yy,z+1.36,.54,.44,.65,'bronze',7,5,.4,.31,smooth=False)
            t.ball(xx-.18,yy-.06,z+1.99,.36,.37,.41,'bronze',7,4,.22,.25,smooth=False)
    for side in [-1,1]:
        for i in range(5):
            chair(t,-17.77+4.52*i,298.6+20.1*side,z+.32,0 if side>0 else 180)
    g.finish('新民 │ 钟楼广场与商业街铺地',c)
    t.finish('新民 │ 座椅、路灯及绿化',c,prop={'说明':'小品排布及方向估计。'})
def northculture():
    c=group('N3','02 文化广场')
    z=5.55;g=Mesh();h=Mesh();t=Mesh()
    # 旧问鼎广场圆岛、道路和西侧红色文化广场
    x,y=3,629
    circle(g,x,y,z+.176,33,'asphalt',.148,100)
    circle(g,x,y,z+.22,19.5,'walk',.086,96)
    circle(g,x,y,z+.39,17.9,'stone2',.194)
    g.arcb(x,y,12.4,17.4,0,360,z+.384,.56,'hedge',96)
    for a in range(0,360,90):
        fr=Frame(x,y,z,a)
        fr.box(g,0,15.3,.41,4.78,7,.56,'stone2')
        fr.box(g,0,13,.91,3.68,6,.078,'walk')
        ladder=fr.sub(0,20,0,180)
        stair(g,ladder,4.96,2.74,.24,.72,4)
    circle(g,x,y,z+.61,11.9,'pave',.32)
    circle(g,x,y,z+1.23,2.17,'stone',.641)
    # P21_12 可见多片镂空竖向件及卷纹。用实体组合保留正负形和轮廓，不猜认小篆内容。
    palette['鼎铜']='492f27'
    for rot0 in (0,90,180,270):
        f=Frame(x,y,z+1.23,rot0)
        for s in [-1,1]:
            f.box(t,1.22*s,0,.02,.68,.49,.18,'鼎铜')
            f.box(t,1.22*s,0,.15,.54,.32,1.28,'鼎铜')
            f.beam(t,(1.33*s,0,1.05),(1.54*s,0,5.64),.29,.27,'鼎铜')
            f.beam(t,(.84*s,0,1.07),(1.13*s,0,5.59),.14,.24,'鼎铜')
            for i in range(4):
                u=(1.18+.08*i)*s;v=2.31+.94*i
                f.box(t,u,-.026,v,.51,.37,.76,'鼎铜')
                # 单片金饰的节奏，避免补写不清晰的字
                f.box(t,u-.058,-.237,v+.19,.23,.056,.034,'gold')
                f.box(t,u+.038,-.237,v+.51,.24,.056,.045,'gold')
                f.box(t,u+.023,-.241,v+.15,.037,.062,.47,'gold')
                f.box(t,u-.083,-.24,v+.43,.046,.053,.15,'gold')
            f.box(t,1.31*s,0,1.59,1.19,.33,.29,'鼎铜')
            f.box(t,1.48*s,0,5.82,.62,.36,.14,'鼎铜')
            pt=None
            for k in range(24):
                a=-2.9+k*.322;rr=.67-.023*k
                now=((2.11+rr*cos(a))*s,-.141,2.06+rr*sin(a))
                if pt:f.beam(t,pt,now,.164,.196,'gold')
                pt=now
            f.beam(t,(1.44*s,-.09,1.12),(1.96*s,-.09,1.67),.2,.218,'gold')
        for h0 in (1.2,1.66,2.07):
            f.box(t,0,0,h0,2.93,.23,.13,'鼎铜')
    # 外圈绿化参照 P21_12 与 P21_15
    for i in range(30):
        a=i*12+1.5
        if abs((a+45)%90-45)<11:continue
        xx,yy=polar(3,629,14.4+(i%3)*.63,a)
        if STAGE<10:
            t.ball(xx,yy,z+1.36,1.77,1.59,.82,['wine','hedge','bush'][i%3],10,5,.28,.18)
        else:
            # P21_15 可见齐腰以下的红褐、斑叶与绿色灌丛。高度和株位均估计。
            import random as garden_random
            rnd=garden_random.Random(1072+i)
            colors=(('8c4a3e','834837','994d37'),('868941','a39c5e','b2a853'),('64833f','78904d','859954'))[i%3]
            for j in range(42):
                x1,y1=polar(xx,yy,rnd.random()**.5*1.433,rnd.random()*360)
                hh=rnd.uniform(.157,.284)
                t.ball(x1,y1,z+.952+rnd.uniform(-.021,.198),.383,.341,hh,rnd.choice(colors),7,4,.231,.213)
    for k in range(12):
        a=9+k*16
        if 72<a<110:continue
        xx,yy=polar(3,629,43.94,a)
        plant('N1' if xx>3 else 'N3',xx,yy,8.3+.45*(k%3),'银杏',aspect=1.14,sep=4.91)
    for k in range(13):
        xx=47.2+.8*k;yy=604+4.19*k
        plant('N1',xx,yy,8.64+.63*(k%4),'银杏',aspect=.84,sep=4.44)
    for k in range(13):
        xx=25+7.61*k;yy=583-1.24*k
        if STAGE>=4 and k>=4:
            yy+=7.56
            if k==4:xx+=3.84
            if k==9:xx-=3.55
        plant('N1',xx,yy,8.42+.55*(k%4),'银杏',aspect=1.12,sep=4.1)
    g.box(14,718,z+.021,47,114,.183,'marble',-8.7)
    for i in range(7):
        f=Frame(14,718,z,-8.7)
        f.box(g,(i-3)*5.81,0,.206,.16,113,.016,'granite')
    # 西侧红色柱阵弧线，2021 根来自 C05。弧半径、截面、排数与波动高度均为估计。
    cx=6;cy=633
    g.arcb(cx,cy,93,111,139,196,z+.015,.212,'marble',66)
    g.arcb(cx,cy,92,96,139,196,z+.195,.077,'stone2',66)
    for j in [0,1,2,3,4]:
        g.arcb(cx,cy,90-j*.47,90.52-j*.47,139,196,z+.07,.169-j*.031,'stair',64)
    for i in range(2021):
        # 43 × 47 = 2021，压成十五列，沿弧长递增
        k=i%15;u=i//15
        theta=139.8+55.4*u/134+.051*(k%2)
        radius=102.5+.37*k
        xx,yy=polar(cx,cy,radius,theta)
        h.box(xx,yy,z+.23,.32,.31,1.28+1.87*k/14+.44*(1+cos(u*.151)),'red' if (k+u)%5 else 'verm',theta)
    # 成组雕塑字为可替换概型，朝广场
    for i,txt in enumerate(['坚持真理坚守理想','践行初心担当使命','不怕牺牲英勇斗争','对党忠诚不负人民']):
        a=187.88-i*13.61;px,py=polar(cx,cy,101.52,a)
        glyph('红色广场 · 雕塑文字 '+str(i+1),txt,(px,py,z+1.49),20.56,1.921,.18,'gold',c,yaw=a-90,font='simhei.ttf')
    for path in [[(-26,604),(-43,644),(-59,673),(-69,690),(-58,720)],[(-98,626),(-75,633),(-44,644)],[(-71,686),(-47,675),(-18,662)],[(-26,604),(-57,605),(-93,617)]]:
        g.stripe(path,4.77,z+.162,'walk',.19)
    g.finish('北区 │ 问鼎环岛与弧形广场',c)
    t.finish('北区 │ 问鼎雕塑概型',c,prop={'参考':'P21_12。旧广场照片，现状饰面不确定。'})
    h.finish('北区 │ 红色柱阵',c,prop={'数量':2021,'依据':'C02 C05，柱数有依据，行列与尺寸估计'})
    # 中华管理思想文化园
    c=group('N3','03 中华管理思想文化园')
    g=Mesh();h=Mesh();t=Mesh()
    x,y=-56,742
    ff=Frame(x,y,z,-8)
    # 由外向内逐级降低，以抬高的外台模拟下沉观众席
    for k in range(6):
        rad=13.2+k*1.96
        g.arcb(x,y,rad,rad+1.98,43,298,z+.02,.49+k*.278,'brick' if k%2 else 'coral',80,top='terracotta')
        g.arcb(x,y,rad,rad+.18,43,298,z+.492+k*.278,.116,'limestone',76)
    g.cylinder(x,y,z+.02,13.29,.22,'pavePink',64)
    g.arcb(x,y,3.53,6.81,0,360,z+.246,.042,'terracotta',60)
    ff.box(g,12,0,.09,6.85,16.7,.89,'stone2')
    ff.box(g,24.52,0,.07,18,27,.204,'walk')
    if STAGE>=4:
        import waterside
        waterside.wall(ff,g,t,c)
        for s in [-1,1]:plant('N3',*ff.xy(21,10*s),3.6,'棕榈')
    else:
        ff.box(g,16.62,0,.23,1.32,23.65,3.85,'limestone')
        ff.box(g,16.62,0,4.07,1.59,24.32,.42,'wall')
        ff.box(g,16.62,0,4.47,1.51,16.04,.54,'ivory')
        glyph('文化园 │ 景墙文字','中华管理思想文化园',ff.pt(17.36,0,2.88),13.81,1.18,.123,'ink',c,yaw=82,font='STKAITI.TTF')
        ff.box(t,24.6,0,.18,2.45,2.53,1.24,'bronze')
        ff.box(t,24.6,0,1.38,2.17,2.21,.31,'wall')
        ff.cyl(t,24.6,0,1.6,.99,3.06,'limestone',12,.7)
        t.ball(*ff.pt(24.6,0,5.1),.48,.49,.66,'limestone',12,7)
        t.ball(*ff.pt(24.6,0,5.61),.33,.32,.23,'stone2',10,5)
        for s in [-1,1]:
            ff.rod(t,(24.6,.58*s,4.19),(25.31,.61*s,3.48),.29,'limestone',9,.48)
            plant('N3',*ff.xy(21,10*s),3.6,'棕榈')
    g.finish('文化园 │ 景墙与弧形阶座',c)
    t.finish('文化园 │ 孔子像体量',c,prop={'说明':'C01_06 只作轮廓。石衣褶、五官、发冠为几何概化，未复原刻文。'})
def run():
    westlake();eastlake();westpark();xinmin();northculture()

