"""v22 南区教学楼院内。原始轴线和临池立面保留，西向取景见 J24，二教屋面参照 F91_22。"""
import math, random
from fieldtools15 import *
from lecture10 import H, B, finish as reflected, grid
from math import cos,sin,radians,degrees,pi,atan2,ceil
from facade9 import disc
palette.update(dict(aGlass22='6fbdc9',aGray22='bebdbc',aJoint22='737373',aGlassB22='81cad2',
    flat22='a09b93',light22='ddd8cc',pav22='83807c',edge22='a19b95',hedge22='395328',
    white22='e1e2df',haze22='b1b6b0',frame22='bcc5c1',glass22='659489',glassN22='669a9c',
    glDark22='45665d',glCool22='537a78',tint22='649091',gpal22='6e8c43',beam22='a9ada9',
    paveSide22='746358',paveInk22='555650',dark22='464844',stoneC22='989998',fol22='455c25'))
def prepare():
    one=update('S2.01',22,'F049 F050 F051 F052 F053 F054 F055 F056 F057 U15 F91_09 F91_22 P22_21',
        '一教五层敞廊在北，四层翼在南。蓝玻角墙分置近广场南角与临湖北角，近湖一端有灰砖墙脚和细杆。保留圆洞、长柱、浅色四碑及蓝砖池',
        '近湖角墙按实景推定，位置参考同型二教顶视。角墙内部、层高、植坛、池内水量和碑文未核',
        'J24 J25 J26 K31 K32 K33 K36','一教连拍与同型对照')
    two=update('S3.01',22,'F058 F059 F060 F061 F062 F063 F91_22 P22_22 P22_21',
        '二教北翼五层、南翼四层，东侧跨廊有顶棚，短形屋面高体在东跨北端。灰色分缝院坪、南北两座长植坛和五处小树池。保留两组深色碑板和近段浅水',
        '平面依正顶航拍，角墙朝院的玻璃外观参考一教。桥上视点楼别、绿化现状、其余池段水位和铭文未核',
        'K34 K35 L08 J32 J33','二教航拍、外部实景和同类建筑照片')
    u=update('S2.03',22,'P20_15 P22_30 H01_01 F073 F074 G35_07 G47_07',
        '萃庐东弧廊下为两个开间，中有窄柱，透过入口能看到内院。上层有大窗、白面板与深色高窗。保留南侧临湖透空横架及蓝玻转角',
        '东门以校方 2020 年连续帧为证，当期招牌和横幅不作为现状。入口弧长、今天的窗型、屋面高度和背面估计',
        'R15 K21 K22 K23 K24 K25 K26 K27 K28 K29 K30 E22 H34 H35','校方两个时相和院内俯视')
    # 采用旧避让轮廓维持植被抽样。模型台账在场景结束时以实际架空入口替换。
    spot('S2.C','S2','萃庐圆庭',(-222.,-57.),7.8,'P20_15 P22_30 H01_01 I01 M01',
         '圆庭、八条放射步径、深色环状排水、院内折阶、东北步阶、弧形草坡与棕色铺地车位',
         '航拍定中心和分区。台阶级数、停车格数、车道宽度、树种、绿篱、矮墙与标高为估计',
         'K24 K25 K26 K27 K28 K29 E22',22,'院内实景和航拍参考','04 院落')
def boxes(s):
    # 列表中 x 按二教写，一教在 reflected() 中翻到西侧。两栋沿用不同的净通路。
    if s<0:
        return [(94.248,-135.491,17.936,6.825,[(89.46,-135.2),(100.359,-135.21)]),
            (94.326,-155.111,17.965,6.719,[(89.236,-155.71),(100.418,-155.176)]),
            (110.674,-141.019,2.123,2.284,[(110.67,-141.02)]),
            (105.21,-149.861,2.827,2.792,[(105.21,-149.86)]),
            (103.47,-142.614,2.145,1.832,[(103.47,-142.61)]),
            (94.653,-142.602,2.021,1.941,[(94.65,-142.60)]),
            (86.99,-142.604,2.157,1.933,[(86.99,-142.60)])]
    return [(94.491,-136.286,19.752,8.942,[(87.217,-135.9),(99.783,-136.68)]),
        (94.491,-155.393,19.752,7.42,[(87.712,-155.932),(99.78,-156.13)]),
        (111.732,-142.818,3.114,3.164,[(111.73,-142.82)]),
        (111.751,-153.711,3.181,3.196,[(111.75,-153.71)]),
        (99.987,-146.946,2.231,2.312,[(99.99,-146.95)]),
        (93.144,-146.948,2.208,2.227,[]),
        (85.451,-146.958,2.631,2.617,[(85.45,-146.96)])]
def north(u,s):
    # F050 中玻璃带在画面右边，转角以北楼外廊为界，内里给临湖跨廊留出通槽。
    g,t,v=Mesh(),Mesh(),Mesh()
    left,right=(110.249,119.873) if s<0 else (111.918,119.878)
    face=-135.746 if s<0 else -135.791
    f=Frame(0,face,u.base)
    h=23.81 if s<0 else 20.99
    mid=(left+right)/2
    f.box(g,mid,2.42,.03,right-left,4.84,h-.03,'clad17','roofAsh10')
    f.box(g,mid+.026,2.372,h,right-left+.351,5.103,.197,'paper10','roofAsh10')
    f.box(t,right-.02,2.313,h+.187,.214,5.015,.247,'cap10')
    for y in (-.104,4.846):f.box(t,mid,y,h+.149,right-left+.279,.193,.258,'edge10')
    f.box(t,left+.011,2.37,h+.154,.213,5.01,.224,'edge10')
    # 南向的一整面。瓷砖灰墙、分缝和暖白色带与青色反射分开。
    f.box(t,mid,-.053,.109,right-left,.129,4.151,'tileM10')
    for j in range(16):
        f.box(t,mid,-.128,.287+j*.251,right-left,.022,.012,'aJoint22')
        for k in range(12):
            f.box(t,left+.29+.751*k+(.371 if j%2 else 0),-.127,.306+j*.25,.012,.022,.237,'aJoint22')
    for j in range(1,6):
        f.box(t,mid,-.057,j*H+.232,right-left,.153,.132,'white')
    f.box(t,left+1.267,-.087,.167,2.591,.279,h-.114,'paper10')
    count=16 if s<0 else 15
    for j in range(count):
        step=(h-.84)/count;z=.402+step*j
        f.box(v,left+1.267,-.245,z,2.349,.084,step-.009,'aGlass22' if j%3 else 'aGlassB22')
        f.box(t,left+1.267,-.297,z,2.359,.026,.028,'frame22')
    for dx in (-1.177,0,1.177):f.box(t,left+1.267+dx,-.297,.34,.041,.071,h-.791,'white22')
    for dx in (.002,2.533):
        f.box(t,left+dx,-.135,.17,.169,.419,h+.048,'white')
    for j in range(5):
        f.box(t,left-.041,2.31,.213+j*H,.177,4.799,.131,'white')
    if s>0:
        south2(g,t,v,u.base)
    if s<0:
        for x,l in [(113.58,3.299),(110.735,3.231)]:
            f.cyl(t,x,.36,h+.18,.047,l,'steel15',7)
            f.box(t,x-.046,.343,h+l-.395,.131,.344,.759,'ivory')
            f.rod(t,(x+1.421,.257,h+.2),(x,.36,h+1.201),.039,'steel15',6)
            f.rod(t,(x-1.159,2.318,h+.2),(x,.36,h+l-.661),.022,'steel15',6)
            for j in range(4):f.box(t,x,.328,h+.631+.238*j,.37,.032,.047,'steel15')
    src='F050 F051 F052 F049 F91_22' if s<0 else 'F91_22 P22_22 F050'
    for a,n,b in [(g,'靠湖跨北端 │ 朝院灰白墙身',.012),(t,'近湖角墙 │ 灰墙脚、横缝、压顶与收口',.002),(v,'近湖角墙 │ 朝向院子的蓝绿竖窗',0)]:
        reflected(u,a,'07 内院',n,b,src,'一教外观据 F050，楼位参考同型俯拍推定。二教角度据 F91_22，玻璃宽度及设备估计。')
def south2(g,t,v,z):
    # 二教近广场跨廊南端。航拍能读到的是屋面和朝院侧的背光竖窗。
    f=Frame(77.365,-158.886,z)
    f.box(g,0,0,0,4.983,8.974,19.606,'clad17','roofAsh10')
    f.box(g,0,0,19.603,5.079,9.056,.126,'tower10','roofAsh10')
    for q in (-1,1):
        f.box(g,q*2.449,0,19.644,.213,9.1,.265,'paper10')
        f.box(g,0,q*4.461,19.644,5.112,.199,.265,'cap10')
    F=f.sub(2.495,0,0,90)
    for k in range(1,5):F.box(t,.047,-.052,k*H,8.942,.107,.113,'white22')
    F.box(t,1.889,-.066,.025,4.938,.162,4.084,'tileM10')
    F.box(t,3.12,-.105,0,2.69,.267,19.669,'white22')
    glazing(v,F,3.098,-.261,.314,2.488,18.748,'glassBlue10',3,14,'frame22',.045)
def mass(g,x,y,z,dx,dy,h,color,n=3):
    """修剪过的长绿篱或不同半径的小灌木，不用单个方盒代替所有树冠。"""
    rng=random.Random(round(x*10+y*130))
    for i in range(n):
        cap=color if i%3 else 'ball15'
        g.ball(x+dx*((i+.5)/n-.5),y,z+.492*h,dx/(n*1.35),dy*.543,h*rng.uniform(.431,.589),
               cap,9,5,noise=.123,R=rng,smooth=False)
def teaching(u,s,a):
    north(u,s)
    f=Frame(0,0,u.base);g,t,v,m=Mesh(),Mesh(),Mesh(),Mesh()
    z0=.218
    # 两条轴向浅色缝与横向石缝，院内嵌 5 × 5 小片。中心留有人行带，旧机位和入口都可检查。
    lat= -145.54 if s<0 else -144.419
    A=75.34;End=a[3]-2.185
    slab(g,f,(End+A)/2,-145.458,End-A+.13,28.23,.212,'pav22')
    cols=12
    Y=[-159.52]+[lat+j*3.534+1.824 for j in range(-4,4)]+[-131.322]
    ar=[A+(End-A)*j/cols for j in range(cols+1)]
    rand=random.Random(2190)
    for i,(x,X)in enumerate(zip(ar,ar[1:])):
        for j,(y,Y1)in enumerate(zip(Y,Y[1:])):
            if Y1-y<.08:continue
            w=X-x;h=Y1-y
            tilec=rand.choice(['beb7ae','b2ada8','bab8b4'])
            f.box(g,(X+x)*.5,(Y1+y)*.5,.208,w-.006,h-.006,.011,tilec)
            n=max(1,round((h-.164)/.717));step=(h-.164)/n
            for ix in range(5):
                for iy in range(n):
                    fx=x+.087+(w-.174)*(ix+.5)/5;fy=y+.082+step*(iy+.5)
                    co=rand.choice(['777572','89847f','807f7a','85817c','807e7b','817f7a','878481'])
                    dw=(w-.174)*.1-.005
                    dy=step*.5-.005
                    f.quad(t,[(fx-dw,fy-dy,.222),(fx+dw,fy-dy,.222),(fx+dw,fy+dy,.222),(fx-dw,fy+dy,.222)],co)
    # 两条排水缝，避开桥下坡道。
    for lane in [(a[3]-2.777,-145.51,25.631),(76.128,-145.479,25.525)]:
        x,y,l=lane
        f.box(m,x,y,.221,.165,l,.007,'flat22')
        for j in range(113):f.box(m,x,y+l*((j+.5)/113-.5),.226,.093,.026,.006,'paveInk22')
    for x,y,dx,dy,ps in boxes(s):
        high=dx>10
        z=.387 if high else .591
        f.box(v,x,y,.219,dx,dy,z-.22,'pav22','edge22')
        f.box(v,x,y,z-.018,dx-.318,dy-.319,.026,'earth')
        for side in [-1,1]:
            f.box(v,x+side*(dx/2-.083),y,z-.011,.164,dy,.049,'edge22')
            f.box(v,x,y+side*(dy/2-.083),z-.012,dx-.326,.164,.051,'edge22')
        if high:
            f.box(m,x,y,z+.027,dx-.423,dy-.43,.25,'hedge22')
            for j in range(5):mass(m,x,y+(j-2)*(dy-.64)*.196,u.base+z+.009,dx-.669,(dy-.538)/4.13,.594,'hedge22',12)
        else:
            f.box(m,x,y,z+.014,dx-.479,dy-.472,.393,'hedge22')
            for j in [-1,0,1]:
                mass(m,x,y+j*(dy-.401)*.283,u.base+z+.012,dx-.772,(dy-.577)*.535,.608,'hedge22',4)
            if not ps:
                for r in (0,.214,-.253):mass(m,x+r,y+r*.642,u.base+z+.229,1.391,1.42,1.91,'ball15',2)
    # 两栋原来各有不同的临湖通路，保留外坪深度和高差。
    if s<0:
        slab(g,f,128.534,-145.54,10.433,4.261,.224,'hall10')
        grid(t,f,128.54,-145.54,.226,10.42,4.231,.794,.831,'tileM10')
    else:
        slab(g,f,134.741,-140.944,21.735,19.37,.192,'hall10')
        grid(t,f,134.741,-140.944,.194,21.725,19.352,1.339,1.336,'tileM10',.015)
        for j in range(3):f.box(g,145.693+j*.361,-140.88,.014,.369,19.354,.167-j*.045,'stone2')
    src='F050 F051 F052 F049 U15 F91_22' if s<0 else 'F91_22 P22_22'
    for a,b,c in [(g,'内院 │ 浅色分格和临湖前坪',.001),(t,'院内方砖分缝与前坪',0),(v,'大小石质树池与压边',.009),(m,'内院绿篱及两道槽盖',0)]:
        reflected(u,a,'07 内院',b,c,src,'一教院内靠照片行进关系和中央通行留空。二教按航拍，树冠、铺地深浅及植坛高度估计。')
def planting(trees):
    for row in trees.plantlog:
        x,y=row[2:4];o=bpy.data.objects[row[-1]]
        if 82<abs(x)<116 and -159.2<y<-131.5:
            hp=4.395 if abs(x)>108 or -146.2<y<-142 else 4.907
            if abs(x-99.99)<.05:hp=3.01
            if x<0 and abs(x+110.67)<.03:hp=6.301
            if x<0 and abs(x+103.47)<.03:hp=4.623
            if x>0 and (y<-153 or y>-138):hp=6.767
            factor=hp/row[4];o.scale.x*=factor*1.088;o.scale.y*=factor*1.063;o.scale.z*=factor
            if x<0 and -144<y<-139:o.scale.x*=1.202;o.scale.y*=1.221
            row[4]=round(hp,2)
        elif abs(math.hypot(x+222,y+57)-13.26)<.024:
            # 八瓣花坛上的灌木与院内照片相符。沿用树型实例，改成低矮内圈。
            factor=1.957/row[4];o.scale.x*=factor*1.31;o.scale.y*=factor*1.31;o.scale.z*=factor
            row[4]=1.957;o.location.z=8.246
        elif (-180<x<-169 and -80<y<-36) or (-196<x<-180 and -80<y<-59):
            new={(-174.26,-51.3):(-177.218,-47.53),(-173.73,-60.69):(-177.61,-66.45),
                 (-190.56,-67.16):(-189.39,-75.12),(-194.93,-68.85):(-192.75,-71.34),
                 (-194.65,-77.11):(-195.245,-79.72),(-179.23,-68.77):(-182.45,-70.91)}
            if (x,y) in new:slide(row,*new[x,y])
            o.scale.x*=.783;o.scale.y*=.766
def finish(sc):
    from gallery22 import frontage,yard
    u=units['S2.03']
    frontage(u)
    yard(stage.newgroups['S2.C'])
    # 与旧版的实体厅分开，导览图在这里采用可穿过门廊的投影。
    for b in u.blocks:
        if b.form=='entrance':
            b.name='东面双跨敞口';b.form='porch22'
            b.ab=(-183.721,-56.122,5.521,15.052,0);b.poly=rect(*b.ab);b.h=9.996
        if b.form=='gallery':
            b.ab=(-237.,-57.,50.922,55.968,-40.723,37.587);b.poly=ring(*b.ab)
    sc['教学楼连廊与萃庐 v22']='靠湖角墙位置按 F050、F051 和二教顶视图推定。萃庐门下通透，后院按历史实拍和俯拍估计。'
