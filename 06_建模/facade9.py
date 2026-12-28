"""第九阶段。按楼分组的附加构件，在原有底图米制坐标中完成。
来源说明区分照片能辨识的形制和仅为近景连续性补入的推定细节。
"""
from modules import *
import csv

palette.update({'corridor9':'b29a80','tileJoint9':'806d60','bluePost9':'569cb8',
                'lamp9':'f6ebd3','stoneSkirt9':'303945','redScreen9':'a33c2c',
                'tealGreen9':'017762','wood9':'975732','bronze9':'5e392a'})
detail={}
evidence={}
def ref(k,ids,observed,estimate):
    evidence[k]=(ids,observed,estimate)
def describe(units):
    import footprint9
    footprint9.replace(units['N1.03'])
    u=units['S5.03']
    u.note='按校图与地图定位。K91 确认二、三楼餐饮，入口依据 P20_08 旧影及 K92_02 的局部调整。'
    units['S7.03'].note='校图位于六号门附近，J09 称麦庐卫生所，现况、层级和院前绿化待核。'
    ref('S1.02','C08_02 P21_18 G34_07','图文楼正门三股台阶、柱廊、幕墙和横向窗带','分扇、拉手、收边、灯和窗台进深')
    for k in ['S2.01','S3.01']:
        ref(k,'P22_21 P22_22 P21_13','通透连廊、方柱、蓝栏、金属压顶、地砖和黑色踢脚','同类处理两栋，柱距、灯数、门扇及分格')
    ids,obs,est=evidence['S2.01']
    ref('S2.01',ids+' U11 U15',obs+'。靠西湖的西口在靠湖一侧停电动车和自行车，中央可穿过连廊',est+'。西口铺装、排向、车位数、车辆和车架均为示意')
    other_refs()
    import hui9
    hui9.reshape(units['S2.02'])
    u=units['S4.04']
    u.note='跑道西侧，向东。W01–11 复核中央平台、双梯、台下器材门与两侧通道。I01 估计总长约 113 米，按 112 米建模。'
    u.floors='中央平台、双向阶梯与棚盖'
    u.blocks.clear()
    u.b('中央看台与上台双梯',173.08,210,8.66,32.4,5.31,1,0,'stand','stone','roof')
    u.b('南侧阶座',171.532,172.9,5.564,41.8,4.924,1,0,'stand','stone','roof')
    u.b('北侧阶座',171.532,245.1,5.564,37.8,4.924,1,0,'stand','stone','roof')
    u.b('雨棚',172.97,210,12.05,35.1,.759,0,0,'canopy','metal','metal',9.801)
    for k,(ids,obs,est) in evidence.items():
        u=units[k]
        u.sources=' '.join(dict.fromkeys((u.sources+' '+ids).split()))
        u.note+=' 09 近景补充依据为'+obs+'。估算项包括'+est+'。'
def layer(u):
    c,pa=unitgroup(u)
    return subgroup((u.key,'detail9'),u.key+' │ 09 屋面与近景',c),pa
def finish(u,g,title,bev=0):
    if not g.v:return
    ids,obs,est=evidence[u.key]
    c,p=layer(u)
    o=g.finish(u.key+' │ '+title,c,p,bevel=bev,prop={'参考':ids,'形制依据':obs,'估算':est,'阶段':'v09'})
    detail.setdefault(u.key,[]).append((title,len(o.data.polygons)))
    return o
def door(g,f,w,h=3.23,n=1,trim='silver',glass='glass2',panes=True):
    # 独立门扇、竖框、拉手与上亮，入口基点在门槛中心，负 y 朝室外
    f.box(g,0,0,.03,w,.13,h-.02,glass)
    f.box(g,0,-.12,0,w+.24,.36,.052,'stone')
    lh=min(2.48,h-.39)
    for z in (.08,lh,h-.054):f.box(g,0,-.095,z,w+.08,.09,.081,trim)
    for i in range(n*2+1):
        x=w*(i/(n*2)-.5)
        f.box(g,x,-.119,0,.078 if i%2==0 else .045,.116,h if i%2==0 or panes else lh,trim)
    for i in range(n):
        xc=w*((i+.5)/n-.5)
        for s in (-1,1):
            x=xc+s*.146
            f.rod(g,(x,-.253,.74),(x,-.253,1.79),.023,trim,10)
            for z in (.825,1.7):f.rod(g,(x,-.153,z),(x,-.253,z),.018,trim,8)
            f.box(g,xc+s*w/(n*4),-.154,1.18,w/(2*n)-.131,.016,.052,'frost')
def disc(g,f,x,y,z,r=.165):
    f.cyl(g,x,y,z-.075,r,.065,'steel',14)
    f.cyl(g,x,y,z-.099,r*.84,.03,'lamp9',14)
def pipe(g,f,x,h,base=.16,m='porcelain',r=.075):
    f.cyl(g,x,-.124,base,r,h-base,m,10)
    for j in range(1,int(h/3.5)+1):
        f.cyl(g,x,-.124,j*3.47,r+.015,.075,'steel',10)
        f.box(g,x,-.031,j*3.47,.16,.103,.085,'silver')
    f.rod(g,(x,-.124,base),(x,-.359,base-.091),r,m,10)
def atrium(u):
    # 与 landmarks 的壳体在同一处变换以便对齐门框与平台
    g=Mesh();f=Frame(0,62.15,u.base)
    for x,w in [(0,6.87),(-7,3.06),(7,3.06)]:
        door(g,f.sub(x,0,4.595),w,4.33,3 if x==0 else 1,'metal','glass5')
        f.box(g,x,-.268,7.766,w+.16,.36,.142,'steel')
        f.box(g,x,-.816,4.584,w-.36,.78,.012,'charcoal')
        for i in range(1,7):f.box(g,x,-1.2+i*.117,4.597,w-.38,.026,.006,'steel')
        for j in range(1,30):f.box(g,x,-14.55+j*13/29-.334,4.58*j/29+.003,w-.11,.031,.01,'joint')
    for s in [-1,1]:
        door(g,f.sub(12.11*s,0,1.198),4.29,3.37,2,'steel','glass2')
        f.box(g,12.11*s,0,4.572,4.8,.61,.2,'stone')
        for x in [4.2,9.1,14]:
            r=.421 if x<13 else .79
            f.cyl(g,s*x,-1.82,0,r+.11,.47,'granite',24)
            f.cyl(g,s*x,-1.82,9.26,r+.09,.19,'metal',24)
        f.box(g,19.52*s,-2.68,0,4.99,.24,.6,'charcoal')
        for j in range(1,13):
            f.box(g,17.037*s,3.996,j*2.375,.035,12.98,.044,'joint')
    f.box(g,0,-1.268,9.295,28.56,2.991,.164,'warm')
    for i in range(-8,9):
        f.box(g,i*1.67,-1.281,9.27,.041,2.955,.044,'joint')
        if i%2==0:disc(g,f,i*1.67,-1.29,9.285,.188)
    for j in range(7):
        for x in [-11.65,-8.2,-5.1,-2.35,2.35,5.1,8.2,11.65]:
            w=1.49 if abs(x)==5.1 else 2.27
            f.box(g,x,-2.367,10.985+j*3.16,w+.18,.525,.112,'stone2')
            for s in [-1,1]:f.box(g,x+s*(w*.5+.061),-2.203,11.08+j*3.16,.081,.151,1.767,'panel')
    finish(u,g,'南门窗台、金属门扇和三级门厅',.008)
def teaching(u):
    for b in u.blocks:
        g=Mesh()
        x,y,w,d,a=b.ab
        h=b.h/b.n
        f=Frame(x,y,u.base,a)
        if b.form=='bridge':
            n=round(d/5.55)
            for j in range(b.n):
                t=f.sub(0,0,h*j)
                t.box(g,0,0,.302,w-.14,d,.018,'corridor9')
                for i in range(-2,3):t.box(g,i*.748,0,.321,.015,d,.004,'tileJoint9')
                for i in range(-17,18):t.box(g,0,i*.762,.321,w-.16,.01,.005,'tileJoint9')
                t.box(g,0,0,h-.14,w,d,.14,'ivory')
                for s in [-1,1]:
                    through=x==-125 and j==0
                    spans9=[(-d*.3,d*.4),(d*.3,d*.4)] if through else [(0,d)]
                    for cy,len9 in spans9:
                        t.box(g,s*(w/2-.094),cy,.314,.227,len9,.172,'stoneSkirt9')
                        t.box(g,s*(w/2-.094),cy,.484,.24,len9,.025,'granite')
                        t.rod(g,(s*w/2,cy-len9/2,1.395),(s*w/2,cy+len9/2,1.395),.051,'silver',10)
                    if through:
                        t.box(g,s*2.789,0,.081,.545,4.833,.131,'walk','stone2')
                        t.box(g,s*2.557,0,.19,.087,4.814,.053,'porcelain')
                    t.box(g,s*(w/2-.089),0,h-.322,.23,d,.185,'white')
                    for i in range(n):
                        if through and i==n//2:continue
                        for fx in (1/3,2/3):
                            t.box(g,s*w/2,d*((i+fx)/n-.5),.445,.075,.084,.936,'bluePost9')
                for i in range(n+1):
                    cy=d*(i/n-.5)
                    t.box(g,0,cy,h-.403,w,.423,.272,'white')
                    for s in [-1,1]:
                        t.box(g,s*(w-.33)/2,cy,.31,.438,.444,.204,'stoneSkirt9')
                        t.box(g,s*(w-.33)/2,cy,.516,.458,.451,.045,'slate')
                    if i<n:disc(g,t,0,cy+d/(2*n),h-.138)
                yf=-155 if abs(x)==71 else -159.1
                # 平台一端接封闭梯厅，另一端留在北楼外廊开口
                door(g,Frame(x,yf+.245,u.base+j*h+.305,180),3.604,2.85,2,'porcelain','glass3')
                t.box(g,0,d/2-.015,.285,w-.8,.36,.048,'stone2')
            finish(u,g,b.name+' · 地面、压顶、梁与顶灯')
        elif b.form in ('teachS','teachN'):
            fr=f.sub(0,-d/2)
            nb=round(w/5.05)
            for i in range(nb+1):
                xx=w*(i/nb-.5)
                if i%5==0 and (b.form!='teachN' or min(abs(xx+x-q.ab[0]) for q in u.blocks if q.form=='bridge')>2.5):
                    pipe(g,fr.sub(0,-.32),xx+.084,b.h+.56)
                if i==nb:continue
                for j in range(b.n):
                    z=j*h
                    cx=xx+w/nb*.5
                    fr.box(g,xx,1.247,z+h-.29,.388,2.602,.29,'panel')
                    fr.box(g,cx,2.42,z+3.014,w/nb-.08,.16,.088,'ivory')
                    disc(g,fr,cx,1.29,z+h-.033,.138)
                    if i%3!=1:fr.box(g,cx,2.321,z+.966,w/nb*.676,.281,.105,'porcelain')
                    else:
                        fr.box(g,cx-.46,2.307,z+2.433,1.749,.078,.071,'silver')
                        for s in (-1,1):fr.box(g,cx-.46+s*.112,2.231,z+1.141,.038,.061,.648,'metal')
            if b.form=='teachS':
                xx=(w*.5-11.3+(-4.65))*(1 if x<0 else -1)
                door(g,fr.sub(xx,-1.207,.349),4.38,3.05,2)
            finish(u,g,b.name+' · 廊下横梁、雨水管和教室门窗')

def install(sc):
    for key,u in units.items():
        if STAGE>=10:
            import study10
            if study10.redrawn(key):continue
        if key in ('S2.01','S3.01'):teaching(u)
        install_other(u)
    if STAGE>=10:
        sc['09 建筑近景']=f'沿用 {len(detail)} 组旧近景。新建或替换细部以当前阶段台账为准。'
        return
    path=root/('工作' if 'draft' in sys.argv else '05_核对/v09')
    path.mkdir(parents=True,exist_ok=True)
    with (path/'建筑近景.csv').open('w',encoding='utf-8-sig',newline='') as fd:
        wr=csv.writer(fd)
        wr.writerow(['编号','单体','来源索引','可见形制或资料','估算及限制','v09 可编辑构件组','新增网格面数（不计字模和共享件）'])
        for key,(src,obs,est) in evidence.items():
            objects=detail[key]
            wr.writerow([key,units[key].label,src,obs,est,'、'.join(n for n,_ in objects),sum(v for _,v in objects)])
    sc['09 建筑近景']=f'{len(detail)} 组，按建筑编号展开 09 屋面与近景。各对象记录参考和估算范围。'
    print('FACADE',len(detail),sum(v for vs in detail.values() for _,v in vs))
def views(camera):
    import stand9
    stand9.views(camera)
    import hui9
    hui9.views(camera)
    import streets9
    streets9.views(camera)
    import mapbeds9
    mapbeds9.views(camera)
    for code,name,eye,at,lens,refstr in [
        ('R01','图文楼正南门廊与双翼',(.46,-44.3,13.22),(0,61.3,25.1),30,'C08_02 G34_07 · 南立面，远近与焦距近似'),
        ('R02','图文楼三股正阶与幕墙门扇',(7.67,38.8,11.59),(0,61,13.21),25,'C08_02 P21_18 · 入口推定构件'),
        ('R03','一教二层沿连廊望北楼',(-71,-154.135,10.727),(-71,-132.27,10.4),20,'P22_21 P21_13 · 柱、蓝栏和铺装'),
        ('R04','二教院内仰看外廊',(98.8,-153.34,6.43),(115.8,-135.416,17.5),21.4,'P22_22 P21_13 · 梁架和栏杆'),
        *other_views()
    ]:
        c=camera(code,name,eye,at,lens=lens,size=(2352,1512),ref=refstr)
        if code in ['R15','R18','R19','R23']:c['曝光补偿EV']=.67
def notes(t):
    t.write('R 系列是第九阶段的近景检查。参考照片仅用于核对形制。机位、分格、尺寸和背向立面保留估算。新增构件单列在各建筑 09 屋面与近景 下。\n')
## 运动建筑与北区公建
def gym(u):
    for b in u.blocks:
        if b.form!='gym':continue
        x,y,w,d,a=b.ab
        f=Frame(x,y,u.base,a);g=Mesh()
        def z(v):return b.h+1.82-3.85*(v/(d/2+3.38))**2
        for i in range(36):
            y1=(d+6.76)*(i/36-.5);y2=(d+6.76)*((i+1)/36-.5)
            h1=z(y1);h2=z(y2)
            for s in [-1,1]:
                ex=s*(w*.5+2.335)
                f.beam(g,(ex,y1,h1-.573),(ex,y2,h2-.573),.22,.18,'steel')
                if 1<i<34:
                    if i%6:
                        # 拱顶下的深色通风百叶，随檐线起拱
                        px=s*(w*.5+.172)
                        for j in range(12):
                            dep=2.975+.192*j
                            f.beam(g,(px,y1,h1-dep),(px,y2,h2-dep),.192,.094,'wood9')
                        f.beam(g,(px,y1,h1-5.224),(px,y2,h2-5.224),.315,.118,'porcelain')
                        f.box(g,px,y1,h1-5.22,.218,.109,2.391,'brown')
                    if i%3==0:
                        f.beam(g,(s*(w/2-.04),y1,h1-2.156),(s*(w/2+2.063),y1,h1-.573),.132,.126,'silver')
                        f.box(g,s*(w/2+1.107),y1,h1-.74,2.185,.132,.218,'metal')
                    if i%6==0:
                        for j in [0,1]:f.box(g,s*(w/2+.245),y1,j*3.9+.211,.471,.4,3.206,'ivory')
                        f.box(g,s*(w/2+.154),y1,7.48,.28,.416,h1-8.06,'white')
            if i>1 and i<34 and i%2==1:
                for s in [-1,1]:
                    v=(7.51 if b.name!='中馆' else 4.265)
                    f.beam(g,(s*v,y1,h1+.055),(s*(w/2+2.25),y1,h1+.055),.058,.085,'seam')
        for s in (-1,1):
            e=f.sub(s*w/2,0,0,s*90)
            for j in (1.045,2.935,4.945,6.835):e.box(g,0,-.164,j,d-4.37,.321,.106,'metal')
            for k in [-1,1]:pipe(g,e.sub(0,-.606),k*(d/2-1.318),b.h-2.482,m='metal',r=.098)
        if b.name!='中馆':
            end=f.sub(0,(-1 if b.name=='南馆' else 1)*d/2,0,0 if b.name=='南馆' else 180)
            for i in (-1,1):door(g,end.sub(i*2.573,-.38,.359),3.514,3.6,2,'metal','glass5')
            for i in range(-4,5):disc(g,end,i*1.177,-2.501,4.516,.138)
        finish(u,g,b.name+' · 弧形檐口、通风格栅与采光缝')
def grandstand(u):
    from stand9 import install as build_stand
    build_stand(u)
def north(u):
    for b in u.blocks:
        if len(b.ab)!=5:continue
        x,y,w,d,a=b.ab;h=b.h
        g=Mesh();f=Frame(x,y,u.base,a)
        fs=f.sub(0,-d/2)
        if u.key=='N1.01':
            if b.name=='西门厅':
                e=f.sub(-w/2,0,0,-90)
                door(g,e.sub(0,-.456,.347),8.36,3.111,4,'steel','glass5')
                for i in range(-5,6):disc(g,e,i*1.031,-1.772,3.506,.129)
                for j in range(4):
                    z=4.43+j*2.811
                    e.box(g,0,-.428,z,d-.78,.19,.118,'steel')
                    for i in range(15):
                        xx=-d/2+.34+i*(d-.68)/14
                        e.box(g,xx,-.821,z,.172,.39,.17,'redScreen9')
                for s in [-1,1]:
                    pipe(g,e.sub(0,-1.1),s*(d/2-.42),h-.61,.322,'silver')
                e.box(g,0,-.649,h+.143,d+.498,1.363,.16,'silver')
            elif b.name=='南楼':
                tf=f.sub(-w/2,0,0,-90).sub(-d/2-.08,-2.32)
                for i in range(5):
                    z=3.18+i*3.82
                    tf.box(g,1.121,-1.853,z,3.98,.23,.185,'metalBlue')
                    for j in (-1,1):tf.box(g,1.121+1.377*j,-1.853,z+.038,.095,.219,3.681 if i<4 else 1.64,'metal')
                tf.box(g,0,-1.734,24.014,7.639,2.302,.276,'stone')
                for i in range(20):tf.box(g,-3.216+i*.339,-1.244,20.632,.079,.19,2.054,'steel')
                for j in range(2):tf.box(g,0,-1.16,20.582+j*2.114,6.615,.25,.137,'silver')
                door(g,fs.sub(0,-.932,.361),8.427,3.725,4,'steel')
            elif b.name=='北楼':
                for side in [0,180]:
                    l=f.sub(0,-d/2 if side==0 else d/2,0,side)
                    for i in range(1,6):
                        l.box(g,0,-.238,h*i/5-1.139,w-1.237,.122,.091,'silver')
                    for i in (-1,1):pipe(g,l,i*(w/2-.681),h+.121)
                door(g,fs.sub(0,-.928,.361),8.42,3.68,4,'silver')
            else:continue
        elif u.key=='N1.02' and b.form=='business':
            for j in range(2,9):
                z=j*h/9
                fs.box(g,12.5,-1.208,z+.96,28.042,.102,.182,'warm')
                for i in range(10):
                    xx=-1.215+i*3.038
                    fs.box(g,xx,-.516,z+.538,.117,.987,.273,'stone2')
                    fs.box(g,xx,-.22,z+1.169,.153,.384,1.624,'silver')
                for xx in [-22.64,-16.51,-11.43]:
                    fs.box(g,xx,-.165,z+1.05,.125,.279,1.86,'porcelain')
                for xx in [-27.96,-9.38,27.14]:
                    fs.box(g,xx,-.03,z+.364,1.963,.161,.049,'joint')
            for xx in [-28.453,-2.52,28.886]:pipe(g,fs.sub(0,-.134),xx,h,9.146,'metal')
        elif b.form=='digital' and b.name=='南楼':
            # N02 效果图约束吊顶高度，不能据此认定已建成
            door(g,fs.sub(3.964,2.214,.341),7.424,3.793,3,'silver','dcLobby')
            for i in range(16):
                xx=-5.565+1.805*i
                fs.box(g,xx,1.218,4.53,.127,5.532,.171,'silver')
                if i%2:disc(g,fs,xx,-.807,4.539,.113)
            for i in range(10):
                xx=-30.35+2.084*i
                for z in [9.19,17.105,21.433]:
                    fs.box(g,xx,-.257,z,1.93,.401,.108,'dcMetal')
            for i in range(18):fs.box(g,-9.092+i*1.591,-.29,17.496,.121,.474,.327,'dcMetal')
            railing(g,fs,1.127,.675,h+.016,33,1.122,'coldmetal',1.726,2,.04)
        else:continue
        finish(u,g,b.name+' · 入口与幕墙分格')
def other_refs():
    ref('S4.03','N08_14 P21_20 P22_24','体育馆曲面出檐和高侧窗连续褐色格栅','百叶片距、雨排、檐下挑撑和入口分扇')
    ref('S4.04','U08 U17 I01 W91_07 W92_07 W95_09 N93_01 N93_04 W81_07 W81_12 W81_14 H01_09 C08_06 P20_07 V97_02 H02_08','I01 参照南北长度，中央平台从看台向跑道前伸，前缘南北两跑向中间上台，台下设器材门，南北两个间隔各有通往背面的门，四列柱、网架及有矮背墙的后排阶座','按 W91_07 估檐高、平台深度与标高、台阶级数、柱后距离、座席、台下门扇数量和器材外观，不含活动布景')
    ref('N1.01','P21_15 G31_07','三教西侧红棕竖格、蓝玻璃梯塔和混凝土外框','格栅挂接、开扇、竖梃与背立面')
    ref('N1.02','G28_07','中至南侧悬挑窗带、深灰门厅','支承、窗格、挑板尺寸')
    ref('N4.01','N02_05','仅依据实训楼发布效果图的高架体量和凹口','整栋为方案推演，非建成实测，吊顶、门扇及屋顶均估算')
    more_refs()
def install_other(u):
    if u.key=='S4.03':gym(u)
    elif u.key=='S4.04':grandstand(u)
    elif u.key in ('N1.01','N1.02','N4.01'):north(u)
    else:more(u)
def other_views():
    return [
        ('R05','体育馆三跨檐口与高窗',(206.578,-73.64,16.42),(145.31,-16.9,19.51),27,'N08_14 P22_24 · 球场侧沿长边看拱檐'),
        ('R06','西看台从场内看桁架',(195.3,211,10.02),(173.258,210,13.232),26.45,'V97_02 H02_08 · 不复制运动会横幅'),
        ('R07','问鼎广场望三教西立面',(6.24,650.082,8.47),(60.461,632.94,15.387),30.38,'P21_15 G31_07 · 红格栅、蓝玻璃梯厅'),
        ('R08','中至大楼门前仰看挑窗',(65.781,683.47,7.206),(83.789,700.613,19.541),20.42,'G28_07 · 低角度看雨棚和横窗'),
        ('R09','实训楼西南转角方案',(194.12,606.64,8.782),(252.285,662.548,16.846),34.1,'N02_05 · 设计效果图推演，非实测'),
        *more_views()
    ]
## 食堂与卫生所
def food(u):
    # 先做原图中左右面宽不同的入口，再做两侧可重用细节
    b=u.blocks[-1];x,y,w,d,a=b.ab
    g=Mesh();f=Frame(x,y,u.base,a)
    if u.key=='S5.03':
        e=f.sub(w/2,0,0,90)
        # P20_08 第 67 至 79 帧，从商业街尽端向西。正面左为南。
        e.box(g,-8.286,-2.1,4.103,24.01,4.437,5.37,'ivory')
        e.box(g,-8.307,-1.044,9.393,24.173,2.317,4.301,'glass3')
        panelgrid(g,e,-8.27,-2.229,9.548,23.97,3.971,15,2,'sky',3,'silver',.078)
        e.box(g,-8.446,-2.268,13.52,25.004,6.02,.399,'metal','roof')
        e.box(g,-8.446,-5.188,13.624,25.243,.218,.391,'porcelain')
        for i in range(6):
            xx=-16.52+i*3.353
            e.box(g,xx,-.891,13.846,.837,.925,.544,'stone')
            e.cyl(g,xx,-.894,14.29,.069,2.45+.21*(i%2),'steel',8)
            for s in (-1,1):
                e.rod(g,(xx,-.891,15.526),(xx+.443*s,-.445,13.892),.034,'steel',6)
            e.box(g,xx,-.94,15.976,.118,.274,.566,'silver')
        # 入口局部参考 K92_02，仅保留可辨的出入口功能字
        for xx,zz in [(-1.892,9.96),(-3.612,6.094),(-10.369,9.967),(-15.423,9.967)]:
            dep=-2.627 if zz>9 else -4.816
            e.box(g,xx,dep,zz,1.03,.705,.728,'panel')
            e.rod(g,(xx-.133,dep-.34,zz+.383),(xx-.133,dep-.391,zz+.383),.272,'slate',14)
            for k in range(7):e.box(g,xx-.133,dep-.411,zz+.183+k*.064,.439,.026,.02,'silver')
            for s in (-1,1):e.box(g,xx+s*.389,dep,zz-.134,.067,.838,.156,'steel')
        e.box(g,-8.255,-2.472,9.611,23.629,.136,.121,'metal')
        railing(g,e,-8.26,-2.67,9.565,23.742,1.084,'silver',1.44,3,.035)
        # 店面底色参照 K92_02，未辨全店名和现状，暂不补字
        panelgrid(g,e,-8.731,-1.51,.371,22.682,3.647,15,2,'deep',7,'silver',.071)
        for i in range(8):
            xx=-16.727+2.184*i+.69*(i//4)
            glazing(g,e,xx,-4.383,5.528,1.486,2.524,'glass2',1,1,'metal',.071,True)
            e.box(g,xx,-4.486,7.466,1.503,.1,.096,'white')
        for xx in [-16.448,-10.539,-4.366]:
            e.box(g,xx,-1.851,.37,.651,.989,3.856,'stone2')
        for i in range(4):
            xx=-15.709+4.809*i
            e.box(g,xx,-4.316,3.529,4.732,.168,1.047,['slate','panel','brickred','slate'][i])
            e.box(g,xx,-3.211,3.445,4.78,2.601,.157,'silver')
            door(g,e.sub(xx,-1.773,.36),3.906,2.989,2)
        glyph('S5.03 │ 照片中的出口','出口',e.pt(-10.871,-4.466,4.034),1.381,.631,.078,'ink',*layer(u),yaw=e.a,font='msyhbd.ttc')
        panelgrid(g,e,10.697,-.474,.366,16.441,12.593,11,7,'deep',11,'silver',.108)
        for xx in [4.044,9.821,15.457,19.786]:
            e.box(g,xx,-1.306,.246,.73,2.387,12.682,'stone2')
            e.box(g,xx,-2.555,.281,.382,.199,12.761,'ivory')
        for xx in (6.88,12.56,17.625):
            door(g,e.sub(xx,-.842,.36),3.849 if xx<15 else 3.006,3.397,2,'metal','glass5')
            for s in (-1,1):e.cyl(g,xx+1.953*s,-3.178,.352,.137,12.545,'silver',10)
        awning(g,e,11.935,-2.329,12.944,17.684,5.958,'metal',.193,1.23)
        for yy in [-.5,-2.66,-4.93]:
            e.box(g,11.903,yy,12.738,17.768,.196,.354,'metal')
        e.box(g,19.93,-2.452,.234,1.086,5.269,12.834,'ivory')
        # 靠主门一侧的竖向题名及两根外露雨落管
        e.box(g,2.277,-2.62,.353,3.329,4.041,9.425,'stone2')
        e.box(g,2.277,-4.926,.416,3.286,.719,9.212,'ivory')
        for i in range(5):e.box(g,2.277,-5.286,1.917+i*1.513,3.274,.026,.013,'stone2')
        for i,ch in enumerate('第一食堂'):
            glyph('S5.03 │ 入口题名 '+ch,ch,e.pt(2.279,-5.364,8.554-i*1.33),1.094,1.155,.121,'bronze',*layer(u),yaw=e.a,font='STKAITI.TTF')
        for xx in (-.16,.339):pipe(g,e.sub(0,-4.429),xx,13.877,1.059,'metal',.104)
        e.box(g,.26,-2.656,.05,39.55,5.731,.303,'granite','marble')
        stair(g,e,39.54,1.088,.113,.242,2,y=-6.609,x=.26)
        for i in range(16):
            xx=(i-7.5)*2.19
            disc(g,e,xx,-3.49,4.143 if xx<.5 else 12.962,.15)
        finish(u,g,'东立面 · 左侧高窗、竖题、右侧高门厅与格栅雨篷')
    elif u.key=='S6.04':
        e=f.sub(-w/2,0,0,-90)
        for xx in [-13.29,-8.08]:
            for dx in (-1.443,-1.031,1.031,1.443):
                e.rod(g,(xx+dx,-3.155,1.22),(xx+dx,-3.155,2.038),.027,'metal',8)
            for dx in (-1.218,1.218):
                e.box(g,xx+dx,-3.048,1.532,2.306,.021,.072,'frost')
        for i in range(5):
            xx=.18+i*3.804
            door(g,e.sub(xx,-1.293,.384),3.059,3.274,2,'steel','glass2')
            disc(g,e,xx,-3.503,4.355,.191)
        for i in range(16):
            e.box(g,-18.731+i*1.144,-2.559,12.039,.061,4.849,.144,'steel')
        for s in (-1,1):
            for xx in [-14.185,-8.069]:
                e.rod(g,(xx+s*1.419,-3.562,10.114),(xx+s*1.419,-4.925,12.297),.053,'metal',7)
        for j in range(13):e.box(g,-16.02+2.82*j,-4.369,.389,.023,1.089,.006,'joint')
        finish(u,g,'西门厅 · 玻璃门五金、檐下吊撑和橱窗')
    elif u.key=='N1.03':
        # 弧形餐厅朝南，原图仅足以判断弧线，保留独立调整入口
        b=u.blocks[0]
        x,y,ri,ro,lo,hi=b.ab
        e=Frame(*polar(x,y,ro,270),u.base,0)
        for l,h in [(.18,.246),(4.404,.203),(9.128,.18)]:
            g.arcb(x,y,ro-.362,ro+.725,lo,hi,u.base+l,h,'stone2',68,'silver')
        g.arcb(x,y,ro-.5,ro+4.421,260,280,u.base+4.402,.298,'metal',22,'glass3')
        g.arcb(x,y,ro-.45,ro+4.33,260.5,279.5,u.base+.06,.288,'stone',22,'stair')
        for phi in [261,266,270,274,279]:
            f2=Frame(*polar(x,y,ro+3.636,phi),u.base,phi+90)
            f2.cyl(g,0,0,.348,.192,4.121,'silver',16)
            f2.beam(g,(0,0,3.221),(0,2.929,4.412),.111,.136,'metal')
        for phi in (263.36,267.895,272.105,276.64):
            f2=Frame(*polar(x,y,ro+.52,phi),u.base,phi+90)
            door(g,f2.sub(0,0,.352),3.857,3.36,2)
            disc(g,f2,0,-2.11,4.413,.162)
        for phi in range(221,322,7):
            f2=Frame(*polar(x,y,ro+.41,phi),u.base,phi+90)
            if abs(phi-270)>10:pipe(g,f2,0,9.21,.348,'metal')
        stair(g,e,12.193,1.23,.18,.19,2,y=-5.526)
        finish(u,g,'弧形门廊与入口 · 方案估算')
    else:
        e=f.sub(0,-d/2,0)
        door(g,e.sub(0,-.39,.367),4.558,3.104,2,'silver','glass3')
        e.box(g,0,-1.747,3.614,7.391,.236,.917,'tealGreen9')
        glyph('S7.03 │ 名称已见校医院公告，牌匾推定','麦庐卫生所',e.pt(.404,-1.911,4.073),3.968,.626,.058,'white',*layer(u),yaw=e.a,font='msyhbd.ttc')
        for xx in (-14,14):pipe(g,e,xx,b.h+.265)
        for i in (-1,1):
            e.box(g,i*9.225,-.357,3.886,10.364,.794,.246,'wall')
            e.box(g,i*5.147,-.38,1.187,1.267,.27,1.142,'metal')
            e.box(g,i*5.147,-.527,1.244,1.123,.056,1.037,'glass5')
            for j in range(6):e.box(g,i*5.147,-.563,1.38+.142*j,.855 if j<5 else .626,.02,.032,'metal')
        e.box(g,0,-1.11,.14,6.761,2.318,.22,'stone2')
        for s in (-1,1):
            e.rod(g,(3.635*s,-2.43,1.081),(3.635*s,-.44,1.269),.039,'silver')
        finish(u,g,'卫生所门厅及两侧信息栏 · 推定')
def more_refs():
    ref('S5.03','P20_08 K92_02 K91 L01 M01','第一食堂旧影第 67–79 帧可见左侧蓝玻带、竖题和右侧大挑檐','按 2020 年外观复原，未确认现况。开间数、屋顶设备和牌色估算')
    ref('S6.04','P20_09 M01','第二食堂旧照可见西门厅、竖题及八扇窗','五金、雨棚吊撑、门面分格。未采用广告与临时摊位')
    ref('N1.03','M01 I01 L01 K91 OSM','北区地图和底图中的弧形主体','外观、入口方位、层数、门扇、附属设施待实拍')
    ref('S7.03','J09 M01','校医院公告中的名称与校图位置','入口朝向、牌匾字体、门窗、外墙待实拍')
    halls_refs()
def more(u):
    if u.key in ('S5.03','S6.04','N1.03','S7.03'):food(u)
    else:halls_more(u)
def more_views():
    return [
        ('R10','一食堂从商街西端望向正门',(-170.739,298.31,7.312),(-196.4,299.854,12.976),17.86,'P20_08 · 第 70 帧，2020 年东立面'),
        ('R11','二食堂西侧玻璃门厅与高窗',(68.49,299.27,7.667),(89.14,299.476,11.461),20.92,'P20_09 · 第 0 帧，2020 年西立面'),
        ('R12','第三食堂弧形外廊',(160.417,670.32,15.884),(178.161,696.488,10.098),23.37,'I01 M01 K91 · 入口推定'),
        ('R13','六号门附近卫生所入口',(19.246,351.74,7.66),(26.745,368.453,9.88),24.02,'J09 M01 · 名称和位置有据，造型为估算'),
        *halls_views()
    ]
## 学院和文体建筑
def schools(u):
    if u.key=='S2.02':
        import hui9
        hui9.portal(u);hui9.north_gallery(u)
    for b in u.blocks:
        if b.form=='huiDoor':continue
        if STAGE>=22 and u.key=='S2.03' and b.form=='entrance':continue
        if STAGE>=19 and u.key=='S2.03' and b.name in ('南翼','环廊'):continue
        g=Mesh()
        if b.form in ('gallery','rounded'):
            x,y,ri,ro,lo,hi=b.ab
            if b.form=='gallery':
                # 萃庐弧形架空外廊
                for rr,sgn in [(ri,-1),(ro,1)]:
                    for z in (4.638,5.741,7.431,8.47):
                        g.arcb(x,y,rr-.213,rr+.21,lo,hi,u.base+z,.093,'metal',54)
                    for i in range(26):
                        phi=lo+(hi-lo)*(i+.5)/26
                        f=Frame(*polar(x,y,rr+.127*sgn,phi),u.base,phi+90)
                        f.box(g,0,0,4.764,.085,.129,2.74,'silver')
                        if i%2:disc(g,f,0,sgn*1.942,4.378,.162)
                g.arcb(x,y,ri-.01,ro+.14,lo,hi,u.base+7.506,1.196,'ivory',56)
                for i in range(0,27,3):
                    phi=lo+(hi-lo)*i/26
                    f=Frame(*polar(x,y,ro+.244,phi),u.base,phi+90)
                    pipe(g,f,0,9.146,.224)
            elif u.key=='S2.02':
                # 水边圆头的上层采光带、半圆压顶和细悬檐
                for j in range(b.n):
                    g.arcb(x,y,ro-.1,ro+.516,lo,hi,u.base+j*b.h/b.n+.941,.153,'porcelain',38)
                for i in range(11):
                    phi=lo+(hi-lo)*i/10
                    q=Frame(*polar(x,y,ro+.173,phi),u.base,phi+90)
                    q.box(g,0,0,b.h+.513,.114,1.773,.893,'silver')
                    q.box(g,0,-.101,b.h+1.577,.103,2.032,.148,'metal')
                g.arcb(x,y,ro+.449,ro+1.231,lo,hi,u.base+b.h+1.39,.219,'metal',54)
            elif u.key=='S3.02':
                for j in range(b.n):
                    z=j*4
                    g.arcb(x,y,ri-2.08,ri-1.83,lo,hi,u.base+z+.286,.147,'stone2',55)
                    g.arcb(x,y,ro+.21,ro+.534,lo,hi,u.base+z+1.038,.109,'silver',55)
                    for i in range(18):
                        phi=lo+(hi-lo)*i/17
                        f=Frame(*polar(x,y,ri-1.874,phi),u.base+z,phi-90)
                        f.box(g,0,0,.316,.091,.094,1.01,'silver')
                        if i%3==1:
                            door(g,f.sub(0,1.452,.267),1.953,2.677,1,'silver','glass3')
                            if j<3:disc(g,f,0,.833,4.037,.146)
                for phi in [-122,-91,-58,-22]:
                    pipe(g,Frame(*polar(x,y,ro+.498,phi),u.base,phi+90),0,b.h+.373)
            finish(u,g,b.name+' · 弧窗、竖框与分段收边')
            continue
        x,y,w,d,a=b.ab;h=b.h;n=b.n
        f=Frame(x,y,u.base+b.z,a);fs=f.sub(0,-d/2)
        if b.form=='college':
            hu=u.key=='S2.02'
            for face,(e,L) in enumerate(front(x,y,w,d,a,f.z)):
                if STAGE>=18 and u.key=='S4.01' and face==2:continue
                if (face%2==0)!=(w>d):continue
                if STAGE>=22 and u.key=='S2.03' and b.name=='北翼' and face==0:continue
                if hu and ((b.name=='西楼' and face==1) or (b.name=='北楼' and face==0)):continue
                if u.key=='S3.02':
                    if face==2:
                        for j in range(5):
                            for s in [-1,1]:
                                for a0 in (7.88,13.17,18.49):
                                    e.box(g,a0*s,-1.129,4*j+.56,4.468,1.861,.141,'silver')
                    continue
                if u.key=='S3.03' and ((b.name=='北楼' and face==0) or (b.name=='南楼' and face==2)):
                    center=-4.4 if b.name=='北楼' else 4.4
                    for j in range(n):
                        z=j*h/n
                        e.box(g,center,-.292,z+.403,40.41,.195,.181,'slate')
                        e.box(g,center,-2.164,z+.353,40.841,.337,.083,'marble')
                        for i in range(8):
                            xx=center+(i-3.5)*40.17/8
                            e.box(g,xx+1.425,-.341,z+2.698,1.024,.132,.077,'steel')
                            for s in [-1,1]:e.box(g,xx+1.425+s*.503,-.338,z+.443,.053,.082,2.311,'brown')
                            e.box(g,xx+.962,-.336,z+2.816,1.949,.084,.056,'stone')
                            e.box(g,xx-2.446,-1.09,z+3.913,.31,2.212,.234,'porcelain')
                            if i in (2,5) and j in (1,3,4):
                                e.box(g,xx-.196,-.535,z+.62,1.018,.574,.653,'panel')
                                e.rod(g,(xx-.339,-.782,z+.96),(xx-.339,-.851,z+.96),.237,'steel',12)
                                for r in range(6):e.box(g,xx-.339,-.863,z+.79+.067*r,.371,.034,.018,'silver')
                    for xx in [center-14.797,center+15.277]:pipe(g,e.sub(0,-.425),xx,h-.125,.531)
                    continue
                m=round(L/(4.08 if hu else 5.32))
                for k in range(m):
                    xx=L*((k+.5)/m-.5)
                    for j in range(n):
                        level=j*h/n
                        if hu:
                            e.box(g,xx,-.235,level+.906,L/m-.447,.429,.095,'limestone')
                            e.box(g,xx,-.18,level+3.342,L/m-.423,.315,.123,'wall')
                        elif face in [0,1]:
                            e.box(g,xx-L/m*.5,-1.071,level+h/n-.219,.368,2.043,.279,'ivory')
                            if j: e.box(g,xx,-1.897,level+1.421,L/m,.138,.069,'metal')
                            if k%2==0:disc(g,e,xx,-1.183,level+h/n+.09,.129)
                        else:e.box(g,xx,-.223,level+.713,L/m-.68,.408,.094,'stone')
                if hu and face==0:
                    for j in range(5):
                        e.box(g,0,-.702-.324*j,h+.823,L+1.24,.062,.116,'metal')
                for k in [1,m-1]:
                    if k<m:pipe(g,e.sub(0,-.782 if hu else -.152),L*(k/m-.5)+.438,h+.043)
            if b.name in ('南楼','北楼','北翼') and w>50 and u.key not in ('S3.03','S3.02'):
                door(g,fs.sub(0,-.938,.369),7.514,3.384,3,'metal','glass3')
            if u.key=='S3.03' and b.name=='南楼':
                for xx in [196-x,214-x]:
                    door(g,fs.sub(xx,-.467,.381),4.21,2.836,2)
                    for s in (-1,1):
                        fs.rod(g,(xx+s*4.016,-7.192,-1.638),(xx+s*4.016,-.184,1.23),.043,'silver')
                        for i in range(5):
                            fs.cyl(g,xx+s*4.016,-7.192+1.752*i,-2.698+i*.717,.033,1.06,'metal',8)
            finish(u,g,b.name+' · 廊下支承、窗台、管线与节点')
        elif b.form=='entrance':
            e=f.sub(w/2,0,0,90)
            door(g,e.sub(0,-.426,.208),8.36,3.711,4,'silver','glass2')
            for i in range(6):e.box(g,-5.56+i*2.224,-.41,4.021,.073,.389,2.354,'metal')
            e.box(g,0,-.39,3.931,13.83,.93,.226,'metal')
            for j in (0,1):e.box(g,0,-.288,6.77+1.73*j,d+.21,.605,.19,'stone')
            finish(u,g,'学院门厅 · 玻璃入口与挑檐')
        elif b.form=='hall':
            door(g,fs.sub(0,-.432,.369),8.388,3.517,4)
            for k in range(-5,6):disc(g,fs,1.234*k,-2.325,4.672)
            for xx in (-6.981,6.981):fs.box(g,xx,-1.728,4.418,.141,3.074,.271,'silver')
            for j in range(5):
                xx=(j-2)*5.5
                if u.key=='S3.04':
                    for s in [-1,1]:f.box(g,xx+s*.446,0,h+.236,.138,14.081,.204,'metal')
                    for k in range(8):f.box(g,xx,-7+2*k,h+.383,.947,.067,.076,'silver')
            finish(u,g,'门厅 · 入口分扇、檐下构件与天窗收边')
def shared_hall(u):
    for b in u.blocks:
        if b.form=='college':continue
        x,y,w,d,a=b.ab;g=Mesh()
        f=Frame(x,y,u.base+b.z,a)
        if b.form=='passhall':
            # 首层穿堂保留中间四个开间，原来连成一根的栏杆缩至两端
            for s in (-1,1):
                for yy in [-d/2+.16,d/2-.16]:
                    railing(g,f,15.632*s,yy,.525,8.78,1.092,'metal',1.64,4)
                for j in (-2.5,-1.5,-.5,.5,1.5,2.5):
                    xx=j*w/9
                    f.box(g,xx,s*(d*.5-.253),.37,.687,.681,.363,'slate')
                    f.box(g,xx,s*(d*.5-.26),4.204,.822,.873,.414,'granite')
            for j in range(-2,3):
                f.box(g,j*w/9,0,4.28,.441,d,.278,'wall')
                for q in (-1,1):disc(g,f,j*w/9,q*1.679,4.29,.189)
            stair(g,f,12.67,1.34,.123,.302,2,y=-d/2-1.34)
            stair(g,f.sub(0,0,0,180),12.67,1.34,.123,.302,2,y=-d/2-1.34)
        elif b.form=='opengallery':
            for j in range(b.n):
                level=b.h*(j+1)/b.n
                for i in range(10):
                    yy=d*(i/10-.5)
                    f.box(g,0,yy,level-.239,w,.447,.251,'ivory')
                    disc(g,f,0,yy+d/20,level+.017,.13)
                for s in [-1,1]:f.box(g,w*s/2,0,level-2.23,.115,d,.075,'metal')
            for yy in [-d/2+.37,d/2-.37]:pipe(g,f.sub(0,yy,0,90 if x>-124 else -90).sub(0,-w/2-.03),0,b.h+.61)
        elif b.form=='dayroof':
            for j in range(5):
                y0=(j/4-.5)*d
                f.box(g,0,y0,-.672,w,.103,.146,'steel')
                for k in range(12):
                    x0=w*(k/12-.5)
                    f.rod(g,(x0,y0,-.606 if k%2 else .01),(x0+w/12,y0,.01 if k%2 else -.606),.041,'metal',7)
        elif b.form=='foyer':
            e=f.sub(0,d/2,0,180)
            for i in [-1,0,1]:
                door(g,e.sub(4.832*i,-1.037,.475),3.967,3.959,2,'silver','glass2')
                for s in (-1,1):disc(g,e,i*4.832+1.036*s,-2.454,4.768,.16)
            e.box(g,0,-1.629,.21,16.96,3.219,.266,'stone')
        elif b.form=='oculus':
            for q in range(64):
                a1=q*pi/32;a2=(q+1)*pi/32
                def dot(t,h,k=0):return ((8.48+k)*cos(t),(4.51+k)*sin(t),h)
                for h in (.167,.67,1.12):f.rod(g,dot(a1,h),dot(a2,h),.047,'metal',8)
                if q%2==0:
                    f.rod(g,dot(a1,.143),dot(a1,1.35),.051,'steel',8)
                    f.beam(g,dot(a1,-.083),dot(a1,-.083,1.771),.092,.09,'metal')
                if q%4==0:disc(g,f,10.973*cos(a1),6.992*sin(a1),.014,.228)
        elif b.form=='auditorium':
            for s in [-1,1]:
                e=f.sub(w*.5*s,0,0,s*90)
                for k in range(12):
                    xx=d*((k+.5)/12-.5)
                    for j in range(10):
                        e.box(g,xx,-.23,b.h-4.775+.179*j,3.68,.213,.097,'wood9')
                    e.box(g,xx,-.146,.94,3.37,.512,.171,'metal')
                    if k%4==0:pipe(g,e,xx-2.254,b.h-.111,.225)
                for xx in [-d/2,d/2]:f.box(g,s*21.947,xx,b.h+.336,4.319,.461,.411,'metal')
            for j in range(9):
                f.box(g,0,-18.152+5.631*j,b.h+1.54,w-6.891,.202,.117,'tile')
        else:continue
        finish(u,g,b.name+' · 廊下、接缝和支承')
def halls_refs():
    for k,src,obs,est in [
        ('S2.02','U10 U16 P20_14 P22_29 G36_07 M03_01 L91_01 L91_07 H01_03','东向门厅靠院内南翼，双组门、挑檐与两跨大窗。通高大厅、北翼开敞柱廊、临水端三排弧窗与格架檐。参考 P20_14 第 68 帧调整后楼檐高','入口挑出、三级踏步依回忆、台口高差、玻璃分扇、背面层数、灯具和大厅纵深。内景仅限入口一段'),
        ('S2.03','P22_30','萃庐二层弧形连续玻璃廊及白色立柱','门厅分扇、排水和梁下灯具'),
        ('S3.02','P22_28 P20_13','英庐迎湖玻璃梯塔和弧形院廊','门、栏杆和收口细节'),
        ('S3.03','P22_27','群庐内院白框、门窗、金属栏杆和棕榈','室外机落位、门套、楼梯栏和梁距'),
        ('S3.04','M01 I01 A20','模拟法庭位置及体量线索','立面、门厅与屋顶采光口缺近景依据'),
        ('S4.01','M03_02 H01_01 P20_05','大学生活动中心的架空顶棚与相连外廊','厅下通道、钢桁架与照明位置'),
        ('S4.02','M03_04 H01_01 P21_08','礼堂红色屋盖与上方开孔','孔边构造、门厅和侧墙格栅'),
    ]:ref(k,src,obs,est)
    residential_refs()
def halls_more(u):
    if u.key in ('S2.02','S2.03','S3.02','S3.03','S3.04','S4.01'):schools(u)
    if u.key in ('S4.01','S4.02'):shared_hall(u)
    residential(u)
def halls_views():
    return [
        ('R14','荟庐水边圆窗与挑檐',(-206.86,-172.83,9.422),(-249.22,-199.14,16.67),28.41,'P22_29 G36_07 · 临水两翼'),
        ('R15','萃庐环廊与东门厅',(-174.249,-65.263,10.762),(-190.883,-42.482,13.91),19.78,'P22_30 · 弧线和高窗'),
        ('R16','湖岸望英庐梯塔',(201.314,-140.62,7.72),(215.408,-178.114,15.63),30.2,'P22_28 · 迎湖梯塔和竖肋'),
        ('R17','群庐内院与外廊',(204.663,-96.989,11.571),(218.841,-93.206,14.73),16.5,'P22_27 · 回廊、棕榈与开间'),
        ('R18','活动中心穿堂和院内采光顶',(-123.942,31.241,9.75),(-124.13,53.773,14.135),17.69,'M03_02 P20_05 · 由礼堂侧向北'),
        ('R19','大礼堂门厅与椭圆天井',(-118.221,32.624,9.7),(-124.221,14.963,14.41),20.23,'H01_01 M03_04 · 礼堂北侧门厅推定'),
        *residential_views()
    ]
## 居住组团和附房
def he_east(u,e,d,h,n):
    """田径场一侧的和庐端面。P21_23 有 B、C 及其间的连廊，A 按同族外推。"""
    g=Mesh();frames=Mesh();steel=Mesh();step=h/n
    palette.update({'heGrille9':'53585d','heFascia9':'b1b7b9','heLens9':'91a5a8','heShell9':'ecebe6'})
    # 跨层的实体旁墙、凹口与错开的窄窗，南侧加宽的端板延至机房。
    e.box(g,0,-.07,.08,d-.242,.253,h-.06,'heShell9')
    for a,b,t in [(-9.047,-7.19,.222),(-5.176,-.517,.223),(1.394,3.421,.263),(5.702,9.047,.271)]:
        e.box(g,(a+b)/2,-.239,.091,b-a,t,h-.103,'ivory')
    e.box(g,-3.446,-.472,.014,3.921,.889,h+.412,'heShell9','stone2')
    for j in range(n):
        z=j*step
        for i,(x,width) in enumerate([(-6.182,1.566),(.447,1.379),(4.52,1.625)]):
            # 下半部在绿化或看台后，未见处按上层窗距补齐。
            glazing(frames,e,x,-.256,z+.813,width,1.621,('heLens9','glass3','heLens9')[(j+i)%3],2,1,'white',.063)
            e.box(frames,x,-.332,z+2.422,width+.265,.259,.222,'heFascia9')
            e.box(frames,x,-.412,z+.772,width+.211,.361,.066,'stone2')
            e.box(frames,x,-.335,z+2.301,width,.067,.041,'white')
            for border in (-1,1):
                e.box(frames,x+border*(width/2+.069),-.324,z+.787,.087,.224,1.701,'white')
        for s in (-1,1):
            e.box(g,7.99*s,-.352,z+.186,1.831,.079,.051,'stone2')
        if j:
            for i in range(4):
                e.box(frames,-.232+.446*i,-.361,z+.189,.199,.066,.187,'heFascia9')
    for x in (-8.831,1.481,8.834):
        pipe(frames,e.sub(0,-.371),x,h+.074,.103,'silver',.062)
    # 屋面退入的白色墙盒和竖百叶。框架四面通透，格间不铺整片深色玻璃。
    e.box(g,.584,2.275,h+.191,13.39,4.15,2.431,'heShell9','roof')
    for x in (-3.459,.603,4.735):
        e.box(frames,x,.098,h+.869,1.072,.105,1.049,'heGrille9')
        for i in range(6):
            e.box(frames,x-.514+i*.204,.022,h+.856,.052,.09,1.094,'ivory')
    for s in (-1,1):
        e.box(g,s*8.738,3.762,h-.036,.582,2.427,3.471,'white')
    finish(u,g,'东端 · 退台机房、跨层翼墙和端板')
    finish(u,frames,'东端 · 三列窗、百叶小窗和收水管')
    top=h+3.194
    for x in (-8.427,-5.586,-2.733,.098,2.943,5.77,8.62):
        for y in (-.895,3.917):
            e.box(steel,x,y,h+.16,.147,.163,3.112,'heGrille9')
            e.box(steel,x,y,h+.17,.271,.312,.176,'heFascia9')
        e.box(steel,x,.864,top-.103,.136,7.403,.209,'heGrille9')
        e.beam(steel,(x,-.862,top-1.082),(x,-2.692,top-.029),.081,.083,'steel')
    for i in range(6):
        z=h+.718+i*.438
        e.box(steel,.102,-.881,z,17.11,.083,.077,'heGrille9')
        for x in (-8.425,8.619):
            e.box(steel,x,1.51,z,.086,4.801,.082,'heGrille9')
    for j in range(9):
        e.box(steel,.092,-2.781+j*.913,top+.093,18.482,.111,.102,'heGrille9')
    for j in range(21):
        e.box(steel,.092+(j-10)*.917,.858,top+.207,.073,7.447,.081,'heFascia9')
    for x in (-9.128,9.312):
        e.box(steel,x,.881,top+.011,.122,7.49,.167,'heGrille9')
        railing(steel,e.sub(x,.879,0,90),0,0,top+.163,7.368,.583,'heGrille9',1.205,1,.034)
    railing(steel,e,.091,-2.774,top+.172,18.435,.578,'heGrille9',1.197,1,.038)
    finish(u,steel,'东端 · 透空挑架、斜撑与顶栏')
    for q in u.blocks:
        if q.form!='bridge':continue
        g=Mesh();x,y,wc,dc,a=q.ab
        fr=Frame(x+wc*.5,y,u.base,a+90)
        for s in (-1,1):
            fr.box(g,s*(dc*.5-1.899),-.141,.076,.914,.668,q.h+3.872,'ivory')
            fr.box(g,s*(dc*.5-1.899),-.141,q.h+3.926,.942,.701,.091,'stone2')
            fr.box(g,s*(dc*.5-.329),-.062,.126,.496,.628,q.h+2.978,'ivory')
        fr.box(g,0,-.12,q.h+.279,dc,.551,.923,'heShell9')
        finish(u,g,'东连廊 · 两端梯墙与上层白色框梁')
def dorm_group(u,b):
    form=b.form
    x,y,w,d,a=b.ab;h=b.h;n=b.n;step=h/n;new=form=='newDorm';blue=form=='blueDorm';he=form=='heDorm'
    north=form=='northDorm' or new
    f=Frame(x,y,u.base,a)
    count=max(9,round((w-1.1)/(3.87 if new else 3.69)))
    pitch=(w-1.1)/count
    g=Mesh()
    for face,(e,L) in enumerate(front(x,y,w,d,a,u.base)):
        if face in (1,3):
            if he and face==1:
                he_east(u,e,d,h,n)
                continue
            # 原有端墙梯窗的滴水与压檐
            for j in range(n):
                if not new and (he or j%3!=2):
                    e.box(g,0,-.234,j*step+.945,2.03 if he else 2.482,.451,.089,'ivory')
                if blue:e.box(g,d*.34,-1.092,j*step+.752,1.022,.241,.085,'metal')
            for s in [-1,1]:
                if not blue or s==-1:pipe(g,e.sub(0,-.459 if new else -.062),s*(d/2-.971),h+.375,.249,'metal' if new else 'porcelain')
            if not north and not blue:
                for j in range(5):
                    u0=(j/4-.5)*(d-1)
                    e.box(g,u0,-.579,h+.612,.108,3.529,.158,'slate')
                    e.beam(g,(u0,.609,h+.202),(u0,-1.339,h+.791),.093,.105,'silver')
            continue
        inner=he and ((u.key!='S6.01' and face==0) or (u.key!='S6.03' and face==2))
        # 每层分色背板、窗下防水和栏杆端部；和庐内院中段保留 06 的细化外机
        if not (new and face==0):
            for j in range(n):
                zz=j*step
                if j>0:
                    e.box(g,0,-.098,zz+.059,w-.413,.127,.092,'stone' if not blue else 'metal')
                    e.box(g,0,1.472,zz+.236,w-.731,.196,.224,'stone2')
                    if he or blue:e.box(g,0,-.069,zz+1.281,w-.359,.115,.066,'silver')
                for k in range(count):
                    xx=(k+.5-.5*count)*pitch
                    if j==0 and (abs(xx)<5 or (blue and face==0 and u.key in ('S5.11','S5.12'))):continue
                    if inner and j in (2,3,4):continue
                    e.box(g,xx-.32,1.398,zz+1.056,pitch*.595,.122,.07,'silver')
                    e.box(g,xx-.317+pitch*.294,1.434,zz+.408,.069,.18,2.271,'metal')
                    if north and face==0:
                        e.box(g,xx,-.119,zz+1.132,pitch-.25,.223,.094,'metal')
                        e.box(g,xx,-.118,zz+.292,.061,.189,.831,'metal')
                    elif (k+2*j)%3==0 and not new:
                        e.box(g,xx-.217,1.351,zz+1.11,.298,.104,.032,'silver')
                    if not inner and not new and (k*7+j)%4!=1 and (k+2*j)%3==1:
                        # 对部分原有外机补扇口、支架，数量并非设备普查
                        ux=xx+pitch*.34
                        e.rod(g,(ux-.092,.799,zz+1.776),(ux-.092,.766,zz+1.776),.199,'night',12)
                        for vx in [-.103,.01,.123]:e.box(g,ux-.092,.747,zz+1.771+vx,.349,.028,.023,'silver')
                        for s in (-1,1):e.box(g,ux+s*.264,1.144,zz+1.446,.063,.747,.074,'steel')
        if north:
            for j in range(1,n+1):
                for k in range(count):
                    xx=(k+.5-count*.5)*pitch
                    if face==0:
                        e.box(g,xx,-.596,j*step-.103,pitch-.449,.434,.157,'slate' if new else 'stone2')
                        if k%4==0:e.box(g,xx,-.188,j*step-.473,pitch-.567,.529,.341,'ivory' if not new else 'steel')
            for k in range(1,count,4):
                u0=(k-count*.5)*pitch
                e.box(g,u0,-.793,h+.028,.486,.573,.675,'panel')
        if blue and face==0:
            for s in (-1,1):
                cx=s*w*.323
                for j in range(n):
                    e.box(g,cx,-2.286,(j+1)*step-.175,4.738,.097,.201,'azure')
                    for q in (-1,1):e.box(g,cx+q*.836,-.883,j*step+.593,.109,.194,2.061,'metal')
                    for q in (-1,1):e.box(g,cx+q*5.321,-1.139,j*step+.997,1.51,.386,.113,'white')
                pipe(g,e.sub(0,-1.313),cx+s*3.042,h+1.945,.386,'porcelain',.079)
        if not he:
            for k in range(2,count-1,6):
                xx=(k-count*.5)*pitch
                if abs(xx)>5.02 and not (blue and face==0 and abs(abs(xx)-w*.323)<8):
                    pipe(g,e.sub(0,-.59 if north else -.221),xx-.136,h+.369,.248,'silver',.063)
    finish(u,g,'窗台、栏边、遮阳与雨水管')
    g=Mesh();e=f.sub(0,-d/2)
    if blue and u.key in ('S5.11','S5.12'):
        n0=24 if u.key=='S5.11' else 18
        for k in range(n0):
            xx=(k+.5-.5*n0)*(w-.92)/n0
            if abs(abs(xx)-w*.323)<7.41:continue
            door(g,e.sub(xx,-.575,.231),2.226,2.236,1,'metal','glass2')
            e.box(g,xx,-.73,2.369,3.875,.352,.074,'silver')
            for s in [-1,1]:disc(g,e,xx+s*1.471,-.863,2.431,.092)
    elif not new:
        pos=-1.105 if north else -1.044 if he else -.669
        door(g,e.sub(0,pos,.317),5.153 if not north else 5.498,2.852,2,'metal','glass5')
        if blue:awning(g,e,0,-1.274,3.218,7.2,2.994,'metal',.162,1.424)
        for s in (-1,1):
            e.box(g,3.129*s,pos+.154,.221,.406,1.307,2.911,'stone2')
            e.box(g,3.129*s,pos-.528,.312,.279,.117,2.81,'granite')
            e.box(g,s*3.807,-1.217,3.038,.156,2.45,.138,'silver')
            e.rod(g,(s*3.734,-2.217,3.402),(s*3.734,-.734,4.556),.032,'silver',8)
            disc(g,e,s*1.488,-1.933,3.289 if blue else 3.397,.165)
        e.box(g,0,-1.245,.163,6.968,2.66,.162,'stone2')
        stair(g,e,6.976,.719,.137,.187,2,y=-3.295)
    if new or north:
        f.box(g,0,0,h+.358,w-2.8,.169,.144,'metal')
        for s in [-1,1]:
            for i in range(4):
                f.box(g,s*w*.373,.162+i*.804,h+1.426,4.698,.069,.081,'metal')
            f.box(g,s*w*.373,-1.166,h+.503,3.552,.131,.643,'steel')
            for i in range(4):f.box(g,s*w*.373,-1.25,h+.551+i*.168,3.67,.153,.042,'silver')
    if he:
        for j in range(-4,5):
            f.box(g,10.744*j,2.729,h+.255,8.417,.658,.239,'stone')
            for s in (-1,1):f.box(g,10.744*j+s*3.433,2.73,h+.367,.266,.98,.171,'silver')
    finish(u,g,'入口和屋面金属构件' if not new else '屋面机房与通气口')
    for q in u.blocks:
        if q.form!='glasshall':continue
        g=Mesh();xc,yc,wc,dc,ac=q.ab
        for i,(ef,L) in enumerate(front(xc,yc,wc,dc,ac,u.base)):
            if i in (0,2):
                wid=min(5.25,L-.93)
                door(g,ef.sub(0,-.493,.331),wid,min(3.282,q.h-.77),2)
                awning(g,ef,0,-1.225,3.591,wid+.931,2.7,'metal',.152)
                ef.box(g,0,-1.029,.134,wid+.98,2.252,.207,'stone2')
                stair(g,ef,wid+1,.617,.137,.199,2,y=-2.772)
            ef.box(g,0,-.255,q.h-.28,L+.535,.52,.246,'silver')
        finish(u,g,q.name+' · 双面玻璃门及雨篷')
def apartment(u):
    b=u.blocks[0];x,y,w,d,a=b.ab
    f=Frame(x,y,u.base,a);g=Mesh();h=b.h
    e=f.sub(0,-d/2)
    for j in range(round(w/10)):
        xx=(j+.5)*w/round(w/10)-w/2
        for l in range(b.n):
            z=l*h/b.n
            for s in (-1,1):
                e.box(g,xx+s*2.469,-.742,z+.177,.104,1.328,.834,'greyBlue')
                e.box(g,xx+s*2.473,-.735,z+1.01,.089,1.387,.083,'silver')
            for t in [-2,-1,0,1,2]:
                e.box(g,xx+t*1.179,-1.423,z+.176,.084,.099,.909,'metal')
            if l>0:
                e.box(g,xx,-1.373,z-.134,5.153,.138,.131,'limestone')
                disc(g,e,xx,-.654,z+.016,.125)
    for s in [-1,1]:
        q=f.sub(0,s*d/2,0,180 if s>0 else 0)
        for k in [-1,1]:pipe(g,q,k*(w/2-.782),h+.133,.193,'metal')
        if b.roof=='tile':
            q.box(g,0,-.335,h-.076,w+1.026,.416,.239,'stone2')
            q.box(g,0,-.511,h+.041,w+.928,.137,.138,'bronze')
            for i in range(round(w/.721)):
                xx=i*.721-w/2
                q.beam(g,(xx,-.363,h+.086),(xx*.941,d*.5,h+2.086),.053,.091,'brick')
    q=f.sub(0,d/2,0,180)
    door(g,q.sub(0,-.364,.362),3.799,2.717,2)
    q.box(g,0,-.729,.019,5.01,1.45,.333,'stone')
    finish(u,g,'阳台侧栏、屋面收边与入户门')
def ancillary(u):
    g=Mesh();b=u.blocks[0];x,y,w,d,a=b.ab;f=Frame(x,y,u.base,a)
    if b.form=='utility':
        e=f.sub(0,-d/2)
        door(g,e.sub(0,-.375,.352),min(4.069,w-.924),3.036,2,'steel')
        e.box(g,0,-.761,.126,min(5.981,w-.448),1.693,.225,'stone')
        if w<13:awning(g,e,0,-.701,3.532,w-.62,1.94,'silver',.145)
        for s in (-1,1):pipe(g,e,s*(w/2-.321),b.h+.243,.141)
    else:
        for i in range(12):
            f.box(g,0,(i-5.5)*.933,3.341,w+.182,.093,.147,'steel')
        for s in (-1,1):f.box(g,s*(w*.5+.265),0,b.h+.273,.146,d+.769,.162,'metal')
    finish(u,g,'附属设施 · 收边估算')
def residential_refs():
    profiles={
        'heDorm':('P21_24 M03_03 P21_23 N93_01 N93_04','和庐东面挑架、端墙窗与过廊，院内水平栏带和顶层遮板','东面以 B、C 两栋可见处估排，A 暂按同组建。格数、挑出、低层遮挡部分、外机数量、压顶和门扇位置'),
        'blueDorm':('M03_03','静庐粉墙、白色梯塔与蓝挑板','楼栋对应、梯窗尺寸，创业店面无可核全排文字'),
        'northDorm':('P21_25 H01_05','北区老宿舍的白色竖框、深色栏板','单体分格、遮檐节点、开门位置'),
        'newDorm':('N01_05 N03_11 N03_12','新宿舍效果图和施工阶段影像','整体按方案推演，门厅与窗框并非竣工核对'),
        'staff':('M01 H01_01','教工公寓体量和屋顶关系','楼层、阳台、门窗、雨水管及坡屋顶结构'),
    }
    for k,u in units.items():
        kind=u.blocks[0].form
        if kind=='southDorm':
            ref(k,'P20_08' if k[1]=='5' else 'P20_09','宁庐端部深格架及凹阳台' if k[1]=='5' else '祥庐浅墙、蓝色顶带、玻璃梯厅','年份与栋号对应、机位背面、外机和支架数量')
        elif kind in profiles:ref(k,*profiles[kind])
        elif kind in ('utility','pergola2'):ref(k,'M01 I01','校图和影像中的小型附房或构筑物','用途和造型未核，收边与门窗仅占位')
def residential(u):
    b=u.blocks[0]
    if b.form.endswith('Dorm'):dorm_group(u,b)
    elif b.form=='staff':apartment(u)
    elif b.form in ('utility','pergola2'):ancillary(u)
def residential_views():
    return [
        ('R20','宁庐端部钢架与外廊',(-167.193,276.321,20.384),(-208.218,253.871,20.327),24.031,'P20_08 · 食堂南侧宿舍'),
        ('R21','静庐梯塔和首层门面',(-102.057,329.593,9.672),(-126.297,340.297,15.627),20.429,'M03_03 · 首层留白牌按资料外推'),
        ('R22','和庐内院向西望', (129.147,179.71,19.127),(42.316,179.555,16.262),21.051,'P21_24 · 水平栏与机位'),
        ('R23','祥庐中央梯厅',(96.879,327.611,7.621),(96.6,340.081,13.316),15.49,'P20_09 · 二食堂一侧'),
        ('R24','教工公寓阳台及红瓦屋面',(-23.29,229.241,31.075),(-50.038,252.293,21.337),28.219,'H01_01 M01 · 临广场侧，立面推定'),
        ('R25','北区一二号宿舍间的竖框',(76.318,524.266,13.8),(77.854,551.138,18.671),18.164,'P21_25 H01_05 · 旧宿舍同类形制'),
        ('R26','北区五六号宿舍共用门厅',(221.816,439.687,8.918),(218.148,466.713,14.871),22.347,'N01_05 N03_11 · 方案推演'),
        ('R27','北区一号宿舍门厅',(34.898,544.069,7.627),(42.6,552.436,11.039),22.161,'P21_25 · 首层门洞估算'),
    ]
