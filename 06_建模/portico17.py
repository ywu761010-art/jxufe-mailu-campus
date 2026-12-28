"""西湖侧从林下步道进入一教。两层敞廊下保留整条横向通路。"""
import random
from fieldtools15 import *
from porch17 import pier
from lecture10 import H,B,finish,grid,hand,disc,border,mullions
def bridge(u,s,a,outer):
    _,_,inner,west,_,ty=a
    X=west if outer else inner;entry=outer and s<0
    S=ty if outer else -155.82;N=-131.32
    f=Frame(X,0,u.base);g,t,r,h=Mesh(),Mesh(),Mesh(),Mesh()
    spans=[S+(N-S)*i/6 for i in range(7)]
    if entry:spans=[-155.60+i*3.845 for i in range(7)]
    Y=(S+N)/2;L=N-S
    layer=('04 靠湖外跨' if outer else '03 近广场内跨')
    src='F049 F050 F051 F052 P22_21 F91_09' if s<0 else 'F059 F060 F91_22 P22_22'
    for j in range(3):
        F=f.sub(0,0,H*j)
        z0=.272 if not entry or j else .615
        F.box(g,0,Y,-.078,4.465,L,.074+z0,'wall10','hall10')
        grid(t,F,0,Y,z0-.002,4.341,L,.802,.808,'tileM10',.007)
        for i,y in enumerate(spans):
            if i in (0,6) and not entry:continue
            for side in [-1,1]:
                x=2.027*side
                if j==0 and entry:
                    pier(g,t,F,x,y,z0-.006,H-z0,.274)
                else:
                    F.box(g,x,y,.124,.442,.403,H-.109,'white')
                    F.box(t,x,y,z0,.46,.44,.19 if j else 1.05,'tileM10')
                    F.box(t,x,y,z0+(.19 if j else 1.05),.47,.448,.035,'stone2')
            F.box(g,0,y,H-.241,4.447,.391,.29,'edge10')
        F.box(g,0,Y,H-.072,4.441,L,.093,'edge10')
        for side in (-1,1):
            F.box(g,side*2.027,Y,H-.343,.443,L,.367,'wall10')
            if j==0:continue
            F.box(t,side*1.65,Y,z0-.001,.171,L,.009,'black10')
            for i,(ya,yb) in enumerate(zip(spans,spans[1:])):
                R=F.sub(side*2.03,(ya+yb)/2,0,side*90)
                lim=(yb-ya)/2-.209
                border(t,R,0,0,z0,lim*2,.215)
                hand(h,R,-lim,lim,0,z0+.133,3)
        for ya,yb in zip(spans,spans[1:]):disc(h,F,0,(ya+yb)/2,H-.074,.168)
    f.box(r,0,Y,3*H,4.483,L,.27,'paper10','floor10')
    grid(t,f,0,Y,3*H+.272,4.4,L,3.33,1.55,'tileM10',.038,True)
    for i in [-1,1]:
        f.box(r,i*2.119,Y,H*3+.132,.259,L,.933,'edge10')
        f.box(r,i*2.119,Y,H*3+1.058,.281,L,.049,'cap10')
    if not outer:
        last=None
        for i in range(13):
            q=i/12;x=-3.971-.174*q-4.045*q*q;y=S+L*q
            f.box(r,(x-2.216)/2,y,H*3-.235,-x-2.193,.171,.302,'white')
            pt=(x,y,H*3-.145)
            if last:f.beam(r,last,pt,.154,.264,'wall10')
            last=pt
    finish(u,g,layer,'上两层敞跨 │ 跨梁、柱和开放底层',.012,src,'一教照片明确两层蓝栏杆及通廊。二教桥背侧开口依航拍与同型参照，底层栏位不详')
    finish(u,t,layer,'柱脚灰砖、踢脚和分缝',0,src)
    finish(u,r,layer,'女儿墙与上部挑廊',.009,src)
    finish(u,h,layer,'敞跨 │ 蓝栏、扶手和灯盘',0,src)
def corner(u,s):
    # F050、F051 的转角蓝玻璃带和浅色高墙。北端上方为杆件，具体设备待核。
    g,t,v=Mesh(),Mesh(),Mesh()
    for i,y in enumerate([-155.95,-131.731]):
        if STAGE>=22 and (i==1 or s>0):continue  # 北端角墙在靠湖外跨，另按实景和俯拍接入。
        a=0 if i==0 else 180
        f=Frame(81.298,y,u.base,a)
        hh=19.705 if i==0 else 20.62
        f.box(g,0,.382,.104,5.131,6.282,hh-.113,'clad17','roofAsh10')
        F=Frame(83.902,y,u.base,90)
        # 面向内院的侧面玻璃带
        dy=2.173 if i==0 else -1.472
        F.box(g,0,0,0,6.324,.128,hh,'clad17')
        for j in range(1,6):F.box(t,0,-.092,j*H,6.344,.067,.143,'white')
        F.box(t,0,-.091,.168,6.353,.062,4.063,'tileM10')
        for j in range(15):F.box(t,0,-.127,.378+j*.247,6.31,.02,.009,'joint17')
        for j in range(15):F.box(t,-3.088+.438*j,-.127,.178,.01,.023,4.051,'joint17')
        G=Frame(84.036,y+dy,u.base,90)
        G.box(t,0,-.024,.11,2.766,.265,hh-.029,'paper10')
        # 玻璃带有色差，近地有白色边脚
        glazing(v,G,0,-.174,.411,2.482,hh-.964,'glassBlue10',3,14,'bridge17',.038)
        G.box(t,0,-.243,.183,2.753,.156,.294,'cap10')
        f.box(g,0,3.522,.144,5.32,.158,hh-.069,'clad17')
        f.box(g,0,0,hh,5.554,7.271,.127,'cap10')
        if i==1 and s<0:
            for x,h in [(-1,2.312),(1.52,1.791)]:
                f.cyl(t,x,0,hh,.043,h,'steel15',9)
                f.cyl(t,x,0,hh+h-.49,.11,.431,'paper10',9)
                f.rod(t,(x-.571,.612,hh+.114),(x,0,hh+h-.317),.021,'steel15')
    src='F050 F051 F052' if s<0 else 'F059 F060 F91_22'
    for a,b,c in [(g,'内院角部 │ 抬高的侧墙与顶部',.011),(t,'角墙分带、灰砖和细杆',0),(v,'角窗 │ 蓝绿竖带',0)]:
        finish(u,a,'07 内院',b,c,src,'两端局部外观借一教内院，角部进深、用途和背面不可见，二教不推断相同设备')
def walk(u):
    import streets9
    from siteextras import bike
    # 平面沿东西直穿，朝教学楼时左侧在北。F049 右侧的坡道及主带均不压车。
    f=Frame(0,0,4.8)
    g,t,h=Mesh(),Mesh(),Mesh()
    src='F047 F048 F049 U11 U15'
    X1=-157.67;X2=-124.34
    Y1=-155.68;Y2=-132.19
    f.box(g,(X1+X2)*.5,(Y1+Y2)*.5,.042,X2-X1,Y2-Y1,.181,'ashlar17','tile15')
    grid(t,f,(X1+X2)/2,(Y1+Y2)/2,.225,X2-X1,Y2-Y1,.839,.815,'joint17',.013)
    for s in (-1,1):
        y=-145.54+2.337*s
        f.box(t,-144.62,y,.226,24.816,.089,.01,'ashlar17')
    # 雨棚支座上接门厅。台阶与右侧轮行坡道分别落地。
    f.box(g,-130.984,-143.4,.14,13.319,22.548,.476,'tileM10','shale17')
    grid(t,f,-130.984,-143.4,.617,13.319,22.547,.786,.777,'brick17',.011)
    for j in range(3):
        xx=-138.93+j*.512
        f.box(g,xx,-142.226,.222,.526,19.975,.129*(j+1),'tread17','brick17')
        f.box(t,xx-.224,-142.223,.347+.129*j,.067,19.974,.011,'shale17')
    f.beam(g,(-144.661,-153.466,.163),(-137.611,-153.466,.555),2.377,.123,'step15')
    for y in (-152.283,-154.649):
        for z in (.125,.645,.97):f.rod(t,(-144.647,y,.223+z),(-137.611,y,.611+z),.028 if z<.95 else .044,'silver')
        for j in range(8):f.cyl(t,-144.647+j*1.004,y,.223+j*.05543,.032,1.011,'silver',10)
    # 到院内缓接，保留通廊中央净宽
    f.beam(g,(-119.872,-145.54,.557),(-114.127,-145.54,.163),5.812,.112,'tile15')
    for x in (-124.59,-130.904):
        f.box(h,x,-143.92,3.708,.194,23.14,.238,'bridge17')
    for j in range(26):
        y=-155.587+.931*j
        f.box(h,-127.788,y,3.776,6.796,.127,.221,'bridge17')
    for j in range(25):
        f.box(h,-127.788,-155.117+.931*j,3.991,6.791,.91,.032,'canopy17'if j%2 else'cool17')
    for j in range(7):
        y=-155.60+j*3.845
        if j in (0,6)or abs(y+145.54)<1.74:continue
        f.cyl(h,-130.82,y,.605,.179,3.141,'collar17',20)
        for k in [-1,1]:f.rod(h,(-130.82,y,3.121),(-130.82,y+.642*k,3.762),.048,'collar17')
    # F049 右侧绿篱、左端箱形灰墙与玻璃。
    hedge(g,f,-141.017,-155.478,.194,14.063,1.12,.974,'holly15',81)
    f.box(g,-130.982,-132.001,.232,8.816,2.43,3.573,'tileM10','pearl17')
    glazing(t,f,-131.642,-133.293,.649,5.19,2.351,'door17',6,2,'collar17',.074)
    for xx in (-131.83,-131.524,-131.217):f.cyl(h,xx,-155.145,.211,.072,.812,'rust15',9)
    lab='01 入口铺装和无障碍坡道'
    for m,tit,b in [(g,'北侧停车坪、直穿平台与南侧缓坡',.009),(t,'两边栏杆、踏步与砖缝',0),(h,'棚顶横肋及前排支柱',.008)]:
        piece(u,m,lab,tit,b,src,'雨棚材质、坡长、台阶级数和侧间用途估算。中央通道可直穿')
    R=random.Random(490)
    scooters=[streets9.scooter(i) for i in range(6)]
    cycles=[bike(i)for i in (1,2,3,5)]
    # 各行只在来向左侧。数量、颜色和姿态是示意。
    for i,y in enumerate((-143.151,-140.714,-138.417)):
        for j in range(20):
            if R.random() < (.068 if i==0 else .141):continue
            x=-156.27+.857*j
            q=i==2 and j%3==0
            ff=f.sub(x+R.uniform(-.05,.05),y+R.uniform(-.113,.127),.233,R.uniform(-8,11)-159)
            mesh=cycles[j%4]if q else scooters[R.choice([0,1,5]) if i>0 and j%3 else 5]
            label='自行车' if q else '电动车'
            o=place(u,ff,mesh,'02 靠湖北侧非机动车',label+' · 示意',src,'两轮车类别与停放侧有据。数量、方向、共享车分布示意')
            o['示意车型']=label
    path(u)
def path(u):
    # 西湖与林下小径。保留敬业大道完整路面，不把石板条画穿车行道。
    src='F047 F048 F049 U15'
    g,t,d=Mesh(),Mesh(),Mesh();R=random.Random(4700)
    # 延至湖畔既有弯路内侧收住
    f=Frame(-168.66,-142.494,4.8,166.988)
    for i in range(32):
        x=.303+i*.614
        f.box(g,x,0,.022,.616,1.811,.12,'brick17','pebbles17')
        f.box(g,x+.122,0,.118,.34,1.756,.055,'tileL10','cool15')
        for j in range(18):
            f.cyl(t,x-.152,-.833+.098*j,.143,.044,.014,'shale17' if j%3 else 'brick17',6)
        for k in (-1,1):f.box(g,x,k*.921,.094,.608,.051,.063,'ashlar17')
    for x in (-156.121,-155.702,-155.261):
        f=Frame(x,-150.79,4.8)
        f.cyl(d,0,0,.19,.073,.641,'white',12)
        for i in (0,1):f.cyl(d,0,0,.421+i*.247,.077,.134,'red15',12)
    piece(u,g,'03 西湖林下','交替灰条石、深卵石与路沿',.008,src,'依拍摄行进顺序定位西湖侧。林下步道起点、方位、小路净宽未测')
    piece(u,t,'03 西湖林下','分带的暗色卵石',0,src,'点状卵石为铺法示例，与图书馆留草石板路区分')
    piece(u,d,'03 西湖林下','路边红白矮柱',0,src,'数量和坐标估放')
