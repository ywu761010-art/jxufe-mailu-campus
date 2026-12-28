"""田径场西看台，面向看台左为南。保留可编辑的器材间内部示意，另建外墙和通道。
F088–095、F100–101 与既有同一场地的公开照片分开编号。不同日期的临设不并入建筑。
"""
from eaves20 import *
import stand9 as old
P=Frame(0,210,Z)
H=old.H
B=old.B
FR=175.837
LR=174.707
LEFT=14.272
RIGHT=16.942
TOP=1.814
HEAD=2.422
BACK=168.698
LAST=4.988
SEAT=174.373
WALL=168.838
XCF=172.056
XCB=169.092
C=12.642
DEPTH=8.813
TX=175.943
TY=15.419
RFX=178.379
RBX=166.613
RY=17.695
HIGH=10.455
LOW=9.817
LAYER='西看台两翼'
FRONT='F088 F089 F090 F091 F092 F093 F094 F095 F100 H01_09 N93_01'
CENTRE='F091 F092 F093 F094 F101 W91_07 W92_07 W81_07 W81_14'
COLS=(-C,-C/3,C/3,C)
palette.update(dict(
    westP20='e1e2df',westEdge20='e9e9e4',westA20='d6d7d3',westW20='babbb9',westK20='848685',
    westL20='e2ddd8',westRoof20='a1a8ad',westMetal20='b5b5b2',westTruss20='c0bfbc',westLid20='b1afae',
    westRear20='8b8b86',westStone20='a9a399',westSeat20='aba79c',westTop20='b9b7ad',
    westPit20='76736b',westPole20='434541',westGate20='4d4941',westDark20='29282b',westGrout20='626460',
    westBlue20='217ebb',westBlue2_20='2289c2',westBlue3_20='2356a6',westYellow20='e2c855',
    westRed20='ad3244',westCool20='cadae3',westGreen20='3e5a3d',westGrass20='486339',rearBrick20='bdbbb3'))
def structure(u):
    g=Mesh();b=Mesh();f=P;t=Mesh();s=Mesh()
    # 上下分层的方锥网架，方柱在下弦节点受力。柱脚接平台后方阶座。
    for y in COLS:
        for x in (XCF,XCB):
            start=H+.214 if x==XCF else H+.94
            f.box(g,x,y,start,.474,.486,DEPTH-.273-start,'westP20')
            for j in range(1,6):
                q=DEPTH-.224-j*.994
                if q>start:f.box(g,x,y,q,.479,.493,.023,'westK20')
            f.box(g,x,y,DEPTH-.314,.494,.501,.086,'westK20')
            f.cyl(g,x,y,DEPTH-.236,.176,.245,'westMetal20',9,.074)
            f.box(g,x,y,DEPTH-.457,.483,.498,.147,'westP20')
            g.ball(*f.pt(x,y,DEPTH),.097,.097,.097,'westTruss20',8,5)
    # 以照片可见的侧向 4 组柱和纵向菱形节点为约束。两排柱顶至最近下弦用斜撑衔接。
    nx,ny=4,16
    def jnt(i,j,top=False):return (168.611+(TX-168.611)*i/nx,-TY+2*TY*j/ny,10.047 if top else DEPTH)
    def rod(a,c,r=.032):pipe(b,f,a,c,'westTruss20',r,6)
    for i in range(nx+1):
        for j in range(ny+1):
            a=jnt(i,j)
            if i<nx:rod(a,jnt(i+1,j),.037)
            if j<ny:rod(a,jnt(i,j+1),.034)
            if i==nx or j==ny:continue
            high=jnt(i+.5,j+.5,True)
            for k,l in ((0,0),(1,0),(0,1),(1,1)):rod(jnt(i+k,j+l),high,.028)
            if i<nx-1:rod(high,jnt(i+1.5,j+.5,True),.036)
            if j<ny-1:rod(high,jnt(i+.5,j+1.5,True),.036)
    for y in COLS:
        for x in (XCF,XCB):
            for s0 in (-1,1):
                for s1 in (-1,1):rod((x,y,DEPTH),(x+s0*.711,y+s1*.964,10.028),.039)
    for x in (TX,168.611):f.box(b,x,0,DEPTH-.052,.129,2*TY+.139,.112,'westMetal20')
    # 折板下表面。四角是相交斜切面，按照片留出透空网架。
    front=[(166.546,-RY),(RFX,-RY),(RFX,RY),(166.546,RY)]
    low=[(168.611,-TY),(TX,-TY),(TX,TY),(168.611,TY)]
    f.box(t,(TX+168.611)/2,0,10.071,TX-168.611,2*TY,.109,'westK20')
    for k in range(4):
        p1,p2=front[k],front[(k+1)%4];q1,q2=low[k],low[(k+1)%4]
        count=28 if k%2 else 10
        for j in range(count):
            a=interp(p1,p2,j/count);c=interp(p1,p2,(j+1)/count);d=interp(q1,q2,j/count);e=interp(q1,q2,(j+1)/count)
            f.quad(t,[(*a,LOW),(*d,DEPTH-.044),(*e,DEPTH-.044),(*c,LOW)],'westLid20' if j%5 else 'westMetal20')
            f.beam(t,(*a,(HIGH+LOW)/2),(*c,(HIGH+LOW)/2),.118,HIGH-LOW,'westP20')
            f.beam(t,(*a,HIGH),(*c,HIGH),.177,.074,'westA20')
            f.beam(s,(*a,LOW),(*a,HIGH),.021,.146,'westK20')
            f.beam(s,(*a,LOW-.011),(*d,DEPTH-.052),.016,.016,'westK20')
    for j in range(28):
        y=-RY+2*RY*(j+.5)/28
        f.box(t,(RFX+RBX)/2,y,10.111,RFX-RBX,2*RY/28, .246,'westK20','westRoof20')
        f.box(s,(RFX+RBX)/2,y-RY/28,10.317,RFX-RBX,.049,.09,'westMetal20')
    piece(u,g,'雨棚与柱列','前后两排方柱与分节柱帽',.009,CENTRE,'柱网和截面用前后视角联合估计')
    piece(u,b,'雨棚与柱列','三角网架和上下弦',.001,CENTRE,'网架几何简化，节点密度和截面未测')
    piece(u,t,'雨棚与柱列','四边折角的斜包檐及屋面板',0,CENTRE,'出挑长度、坡度和板块数按投影估算')
    piece(u,s,'雨棚与柱列','挑檐拼缝和屋面立筋',0,CENTRE,'缝宽和板数示意')
    g=Mesh()
    for j,y in enumerate((-10.04,-3.374,3.374,10.04)):
        x=174.827
        f.box(g,x,y,DEPTH-.213,.227,.641,.343,'westDark20')
        f.box(g,x,y,DEPTH+.036,.157,.084,.449,'metal20')
        for a in range(4):
            for k in (0,1):
                y0=y+.131*(a-1.5);z=DEPTH-.146+k*.127
                f.rod(g,(x+.091,y0,z),(x+.141,y0,z-.043),.052,'orb20',9)
    piece(u,g,'雨棚与柱列','棚下成组照明',.003,'F091 F094','可见两排四灯，组数估计')
def gates(u):
    g=Mesh();r=Mesh();p=Mesh();f=P;t=Mesh()
    for s in (-1,1):
        m=s*(LEFT+RIGHT)/2;w=RIGHT-LEFT
        label='2号出口' if s<0 else '3号出口'
        # 主看台端柱与后通道净空，入口侧对台下器材室封闭。
        f.box(g,(LR+BACK)/2,m,H-.438,LR-BACK,w+.03,.43,'westP20','westTop20')
        f.box(g,LR-.113,m,HEAD,.296,w,H-HEAD,'westP20')
        f.box(g,LR+.212,s*(LEFT-.261),B-.092,1.067,.519,H-B+.101,'westEdge20')
        f.box(g,174.828,s*(LEFT-.794),B-.091,.745,.618,H-B+.086,'westEdge20')
        f.box(g,174.824,s*(LEFT/2+old.A/2-.546),H-.457,.796,LEFT-old.A-1.006,.462,'westP20','westTop20')
        f.box(g,174.693,s*(LEFT/2+old.A/2),B,.925,LEFT-old.A,H-B-.427,'westP20')
        for k in (-1,1):f.box(g,(BACK+LR)/2,m+k*(w/2+.064),B-.04,LR-BACK,.135,H-B-.358,'westP20')
        f.box(p,(BACK+FR)/2,m,B-.123,FR-BACK,w,.137,'flush20','tread20')
        tile(p,f,(BACK+FR)/2,m,FR-BACK,w,B+.016,17,7,'stone15',.015)
        # 黄色编号牌位于门洞上缘。各扇独立，门扇开度按现场可见范围示意。
        f.box(g,LR+.044,m,HEAD+.014,.051,.677,.386,'westYellow20')
        letter(u,f.sub(LR+.087,m,0,90),'两侧通道',label+' · 正面字',label,0,0,HEAD+.202,.564,.247,'brand20','F093' if s<0 else 'F094','号牌文字可辨，尺寸估算',.015)
        guard(r,f,[(172.571,s*(LEFT-.166),H+.573),(LR-.052,s*(LEFT-.166),H),
                   (LR-.052,s*(RIGHT-.051),H)],.927,'handrail20',1.154,2)
        guard(r,f,[(LR-.072,s*(RIGHT-.044),H),(169.218,s*(RIGHT-.044),4.246)],.869,'handrail20',1.323,2)
        m0=Mesh()
        # 门洞通到西侧树列。靠园路一端做带横梁的金属格栅。
        for side in (-1,1):
            f.box(m0,BACK+.056,m+side*(w/2-.047),B,.117,.086,2.537,'westGate20')
        f.box(m0,BACK+.046,m,HEAD-.088,.133,w,.101,'westGate20')
        for j in range(14):f.box(m0,BACK+.038,m+w*((j+.5)/14-.5),HEAD,.055,.029,.361,'westGate20')
        f.box(m0,BACK+.042,m,HEAD+.339,.119,w,.071,'westGate20')
        for side in (-1,1):
            # 一片半开，另一片贴内侧，仍能从正面望见后路。
            angle=(11 if side==s else 83)*side
            ff=f.sub(BACK+.118,m+side*(w/2-.096),0,angle)
            length=w/2-.146
            for j in range(10):ff.box(m0,0,-side*length*j/9,B+.043,.055,.031 if j%9 else .051,HEAD-B-.183,'westGate20')
            for z in (B+.044,B+.714,B+1.262,HEAD-.234):
                ff.box(m0,0,-side*length/2,z,.066,length+.026,.061,'westGate20')
        piece(u,m0,'两侧通道',label+' · 金属栅门',.003,'F093 F094 F101 U17','照片间开合程度不同，仅示意一侧开启')
        # 蓝桶在台角。临时杂物、人物和车牌不入景。
        x,y=175.96,s*13.487
        f.cyl(t,x,y,B,.231,.617,'westBlue3_20',15,.303)
        f.cyl(t,x,y,B+.617,.317,.041,'night20',15)
        f.cyl(t,x,y,B+.661,.289,.016,'darkMesh20',15)
    piece(u,g,'两侧通道','器材间两旁的通道墙与过梁',.006,'F092 F093 F094 U17','通道净宽和顶部高度按两侧入口比例反推')
    piece(u,r,'两侧通道','上层短栏与散座连接栏',.003,'F092 F093 F094','横向与斜坡栏杆节距估计')
    piece(u,p,'两侧通道','浅色地砖通至看台后路',0,'F093 F094 F101','图样与砖数简化')
    piece(u,t,'场边可移动物','台角蓝色筒',.003,'F091 F093 F094','临时布置')
def tribunes(u):
    for s,end,tag,nb in ((-1,58,'南',13),(1,54,'北',12)):
        f=P;g=Mesh();t=Mesh();r=Mesh();m=Mesh();p=Mesh()
        length=end-RIGHT;mid=s*(end+RIGHT)/2;rise=(LAST-TOP)/9.
        a=RIGHT+.035
        # 看台在端部的截面独立，底下的小门留出凹槽。
        f.box(g,(BACK+FR)/2-.197,mid-s*1.007,-.161,FR-BACK-.433,length-2.019,TOP+.161,'standTile20','westTop20')
        f.box(g,(BACK+FR)/2-.191,s*(end-1.528),.016,FR-BACK-.379,1.677,TOP-.016,'standTile20','westSeat20')
        for j in range(9):
            x=SEAT-(j+.5)*.624;z=TOP+rise*(j+1)
            # 上下过道只在观众席两头。座面横缝绕开两端的小阶。
            ranges=[(a+.972,end-1.266)]
            for start,stop in ranges:
                center=s*(start+stop)/2
                f.box(t,x,center,TOP-.003,.625,stop-start,z-TOP+.003,'westSeat20' if j%2 else 'westStone20','westTop20')
                f.box(t,x+.296,center,z-.042,.033,stop-start,.04,'westW20')
                cnt=round((stop-start)/1.656)
                for k in range(cnt):
                    v=s*(start+(stop-start)*k/cnt)
                    f.box(t,x,v,z-.002,.618,.012,.005,'westK20')
                    f.box(t,x+.313,v,z-rise,.006,.013,rise,'westK20')
            for center,w in ((a+.487,.975),(end-.983,.563)):
                for side in (-1,1):
                    h=z-(rise/2 if side==1 else 0)
                    f.box(t,x+side*.156,s*center,TOP-.006,.313,w,h-TOP+.006,'westSeat20','tread20')
        f.box(g,BACK+.093,mid,TOP,.231,length,LAST-TOP+.722,'westP20')
        f.box(g,BACK+.092,mid,LAST+.701,.303,length,.098,'westEdge20','westW20')
        guard(r,f,[(WALL,s*RIGHT,LAST+.787),(WALL,s*end,LAST+.787)],.176,'handrail20',2.16,1,.025)
        # 端墙向外露出的三角面，顶部压一道白色斜檐与细扶手。
        dy=s*(end-.076)
        def section(y):
            return [f.pt(x,y,z)for x,z in [(BACK,2.676),(BACK,LAST+.742),(SEAT,TOP+.755),(SEAT,TOP-.04),(171.931,TOP-.04),(171.931,2.676)]]
        prismrail(g,section(dy-.12),section(dy+.12),'standTile20')
        f.beam(g,(WALL,dy,LAST+.44),(SEAT,dy,TOP+.44),.253,.758,'westP20')
        guard(r,f,[(WALL,dy,LAST+.847),(SEAT,dy,TOP+.862)],.143,'westPole20',1.652,1,.023)
        # 正面砌体、通风洞。F100 可见圆孔集中在端部。
        w=length/nb
        for i in range(nb):
            y=s*(RIGHT+w*(i+.5))
            f.box(m,FR-.318,y,B-.097,.182,w-.307,TOP-B-.088,'standTile20')
            if i in (nb-2,nb-3,nb-4):
                x=FR-.194
                f.rod(m,(x-.044,y,1.289),(x+.048,y,1.289),.195,'westK20',15)
                f.rod(m,(x+.048,y,1.289),(x+.077,y,1.289),.143,'westDark20',15)
                for k in (-1,0,1):
                    f.box(m,x+.081,y+k*.063,1.146,.017,.011,.285,'westGrout20')
            f.box(m,FR-.349,y,B,.236,w,.117,'westPit20')
        for j in range(nb+1):
            y=s*(RIGHT+w*j)
            f.box(m,FR-.167,y,B-.076,.341,.308,TOP-B+.033,'westP20')
            if j%2:
                f.box(m,FR-.159,y+s*.533,B-.052,.299,.178,TOP-B-.398,'westP20')
        f.box(m,FR-.168,mid,TOP-.284,.418,length+.372,.278,'westEdge20')
        # 直栏为深色竖杆，棚下平台另用三道浅色横栏。
        ff=FR-.136
        for k in range(2*nb+1):
            v=s*(RIGHT+k*w*.5)
            f.box(r,ff,v,TOP-.024,.061,.055,1.056,'westPole20')
        for z in (.096,.802,1.023):f.box(r,ff,mid,TOP+z,.049,length,.044,'westPole20')
        for j in range(nb*21):
            v=s*(RIGHT+(j+.5)*w/21)
            f.box(r,ff,v,TOP+.106,.014,.016,.716,'westPole20')
        # 两边都给散座留有从侧开口上到前排平台的固定石梯。
        # F088 和 F089 从南端几乎正视整段斜边，梯身沿东西向上升到前栏。
        front=Frame(0,210+s*(end+.477),Z)
        x1,x2=172.892,175.415
        treads(p,front,x1,x2,0,1.004,B,TOP,10,'westTop20')
        front.box(p,x2+.252,0,TOP-.232,.524,1.008,.232,'westP20','westTop20')
        front.box(p,x2+.415,0,B-.055,.215,1.008,TOP-B-.091,'westP20')
        front.beam(p,(x1,s*.451,B+.039),(x2,s*.451,TOP+.047),.149,.291,'westP20')
        guard(r,front,[(x1,s*.451,B+.06),(x2,s*.451,TOP+.108),(x2+.383,s*.451,TOP+.067),
                       (x2+.383,-s*.466,TOP+.053)],.921,'westPole20',1.574,2,.026)
        # 通道侧的斜边沿进深后退，不横穿通路。
        inner=Frame(FR-.352,210+s*(RIGHT-.158),Z)
        inner.beam(p,(0,0,TOP-.096),(-2.22,0,B+.114),.282,.421,'westEdge20')
        guard(r,inner,[(0,0,TOP+.012),(-2.22,0,B+.114)],.891,'handrail20',1.434,2,.023)
        # 连接中央台面和外侧散座的窄上行台阶。上段设独立扶手。
        fr=Frame(SEAT-.678,210+s*RIGHT,Z,90)
        treads(p,fr,s*1.949,-s*.417,0,1.366,TOP,H,8,'westTop20')
        guard(r,fr,[(s*1.949,-.627,TOP+.034),(-s*.417,-.627,H)],.918,'handrail20',1.24,2,.024)
        # 后沿标高略低于两端，补齐过渡端头。
        f.box(g,170.728,s*(RIGHT+16.157)/2,H-.423,3.963,RIGHT-16.157,.436,'westP20','westSeat20')
        f.box(g,WALL,s*(RIGHT+16.157)/2,H,.23,RIGHT-16.157,LAST-H+.728,'westP20')
        for j in range(4):f.box(g,172.16-j*.623,s*(RIGHT+16.157)/2,H,.623,RIGHT-16.157,.238*(j+1),'westP20','westTop20')
        piece(u,g,LAYER,tag+'段 · 侧墙与上沿背墙',.005,FRONT,'端墙外形按端部两张照片估算')
        piece(u,t,LAYER,tag+'段 · 长阶座、侧上席小阶与分缝',.003,FRONT,'九阶按观看高度和露出级数估算，无座位数量推论')
        piece(u,m,LAYER,tag+'段 · 砖墙分格、白框和近端通风孔',.004,FRONT,'端柱间距、部分排气孔数量估计')
        piece(u,p,LAYER,tag+'段 · 固定梯和过渡小阶',.005,FRONT,'踏步数及休息平台推定')
        piece(u,r,LAYER,tag+'段 · 深色栏杆与上沿扶手',.002,FRONT,'高度及间距估计')
def rear(u):
    g=Mesh();m=Mesh();p=Mesh();t=Mesh()
    f=Frame(BACK,210,Z,-90);w=2*LEFT/7
    wins=[((i-3)*w,1.965,1.185,1.204)for i in range(7)]
    # 看台背面与临街树列。窗台下砌砖，顶下补连续砖带。
    wall(g,f,-LEFT,LEFT,.036,5.263,.226,wins,'westP20')
    for i,(x,v,z,h) in enumerate(wins):
        f.box(g,x,-.039,.071,w-.108,.082,1.116,'rearBrick20')
        f.box(g,x,-.051,3.197,w-.047,.113,.869,'rearBrick20')
        f.box(g,x,-.076,3.983,w-.037,.198,.196,'westA20')
        f.box(g,x,-.129,4.123,1.408,.301,.605,'westW20')
        barred(m,f,x,z,v,h,16)
    for i in range(8):
        x=(i-3.5)*w
        for s in (-1,1):
            f.box(g,x+s*.228,-.137,.045,.232,.326,3.93,'westP20')
        f.box(g,x,-.171,3.298,.166,.426,.893,'westA20')
    f.box(g,0,-.047,5.214,LEFT*2,.337,.091,'edge20')
    for i in (-1,1):f.cyl(g,i*7.151,-.426,.177,.073,4.101,'metal20',9)
    bins(p,f,6.246,-.76)
    # 矮墙之间灰石人行道。入口处刚好落到门外。
    for j in range(109):
        y=153.461+1.021*j
        x=160.038+(y+92.421)*.00866+4.656
        w=BACK-x+.029
        W.box(t,(x+BACK)/2,y,.034,w,1.02,.161,'westRear20' if j%4 else 'gymgrey20')
    for s in (-1,1):
        W.box(t,168.183,210+s*(LEFT+RIGHT)/2,.075,1.247,RIGHT-LEFT,.132,'gymstone20')
        W.box(t,167.689,210+s*(LEFT+RIGHT)/2,.128,.404,RIGHT-LEFT,.076,'step15')
    piece(u,g,'西看台背面','面向乐群大道的后墙和白色竖支承',.009,'F101','跨数、压顶及立柱间距按透视推定')
    piece(u,m,'西看台背面','矩形凹窗和深色铁栅',.002,'F101','窗格密度与门内不可见部分待核')
    piece(u,p,'西看台背面','树列间的分类筒',.003,'F101','类别、位置和数量示意')
    piece(u,t,'西看台背面','沿外路灰石步道',0,'F101 I01','车道以原模型线位为基准，颜色和宽度估计')
def endrooms(u):
    for s,end,txt,source in ((-1,58,'男','F089 F090 U27'),(1,54,'女','F095 F100 U27')):
        g=Mesh();p=Mesh();t=Mesh()
        f=Frame(170.112 if s<0 else 170.339,210+s*end,Z,0 if s<0 else 180)
        # 正面向场地可看到门口，朝端面开洞。采用浅门斗，不表现内部布置。
        wall(g,f,-1.641 if s>0 else -1.419,1.596 if s>0 else 1.827,.074,2.677,.711,[(0,1.016,B,2.23)],'standTile20')
        zz=Frame(0,210,Z)
        zz.box(g,173.703,s*(end-.331),B-.041,3.572,.692,TOP-B+.041,'standTile20')
        f.box(g,0,.705,B,1.039,.051,2.242,'westDark20')
        f.box(g,0,.361,B-.061,1.232,.965,.073,'westSeat20')
        for k in (-1,1):f.box(g,k*.501,-.027,B,.066,.112,2.239,'westW20')
        f.box(g,0,-.02,2.417,1.082,.126,.081,'westP20')
        x=-.826
        if s<0:
            # 南侧照片男标位于门前矮墙，北端女标直接在门侧砖墙上。
            f.box(g,-.836,-.588,B,1.174,.502,1.856,'rearBrick20')
            f.box(g,-.836,-.588,B+1.813,1.234,.573,.089,'westW20')
            xx=-.851;y=-.883;z=1.783
        else:xx=x;y=-.069;z=2.096
        f.rod(t,(xx,y+.057,z),(xx,y-.017,z),.224,'westCool20',19)
        f.rod(t,(xx,y-.017,z),(xx,y-.037,z),.207,'brand20',18)
        letter(u,f,'端部与固定梯',txt+'卫生间标志',txt,xx,y-.066,z,.254,.323,'westRed20',source,'字形简化，方位据照片与现场说明')
        # 东端阶梯旁箱体，下方留出可见空隙。
        ff=Frame(175.743,210+s*(end-.748),Z,90)
        ff.box(p,0,-.391,B,1.085,.646,.913,'westGate20')
        for j in (-1,1):
            ff.box(p,j*.254,-.713,B+.728,.411,.026,.119,'westDark20')
            ff.box(p,j*.254,-.726,B+.064,.457,.017,.594,'base20')
        ff.box(p,0,-.368,B+.912,1.125,.709,.056,'metal20')
        piece(u,g,'端部与固定梯',txt+'卫生间 · 端面门洞和侧墙',.006,source,'以端部砖墙、门框和台阶的相对位置估计')
        piece(u,t,'端部与固定梯',txt+'卫生间 · 椭圆牌底',.003,source,'标志尺寸和高度估计')
        piece(u,p,'端部与固定梯',txt+'卫生间侧 · 端部箱体',.005,source,'现场可移动物示意')
def platforms(u):
    # 两台独立移动梯。梯顶近西侧围网，梯脚朝场内。
    for i,y in enumerate((145.202,147.606)):
        f=Frame(171.763+i*.106,y,Z,90-1.784*i)
        g=Mesh();r=Mesh();w=2.036;n=10;z0=B+.167
        for j in range(n):
            h=z0+(j+1)*.251
            f.box(g,0,-1.315+(j+.5)*.265,h-.233,w,.043,.233,'westBlue20')
            f.box(g,0,-1.17+(j+.5)*.265,h-.046,w,.289,.046,'westBlue2_20')
        for s in (-1,1):
            f.beam(g,(s*w/2,-1.3,z0),(s*w/2,1.351,z0+2.496),.083,.232,'westBlue20')
            f.beam(g,(s*w/2,-1.277,z0),(s*w/2,1.71,z0),.078,.084,'westBlue20')
            f.beam(g,(s*w/2,1.473,z0),(s*w/2,.451,z0+1.68),.07,.074,'westBlue20')
            f.box(g,s*w/2,1.698,z0,.078,.078,2.575,'westBlue2_20')
            for v in (-1.167,1.648):
                f.rod(g,(s*w/2-.057,v,B+.109),(s*w/2+.061,v,B+.109),.119,'westDark20',9)
            guard(r,f,[(s*w/2,-1.24,z0+.156),(s*w/2,1.246,z0+2.492),(s*w/2,1.964,z0+2.492)],.635,'westBlue2_20',1.437,1,.027)
        f.box(g,0,1.66,z0+2.361,w+.078,.732,.152,'westBlue20','westBlue2_20')
        pipe(r,f,(-w/2,1.964,z0+3.123),(w/2,1.964,z0+3.123),'westBlue20',.028)
        piece(u,g,'场边可移动物',f'南端蓝色移动梯 {i+1} · 梯板和脚轮',.007,'F088 F089 F090','两台可见，具体摆位不是固定位置')
        piece(u,r,'场边可移动物',f'南端蓝色移动梯 {i+1} · 侧栏',.002,'F088 F089 F090','步高、角度和栏杆详略估算')
def build(u):
    old.install(u)
    structure(u);gates(u);tribunes(u);rear(u);endrooms(u);platforms(u)
