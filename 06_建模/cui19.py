"""萃庐南向弧架。只替换现场正对的南段及其通往院内的转折。
F073、F074 为桥上北望，P22_30 为内庭，G35_07、G47_07 为座阶斜望。
南部是透空横梁。内院另一段有实体连廊。不能将整圈都封上玻璃。
"""
from fieldtools15 import *
from hall19 import framepane
O=(-237.,-57.)
W=Frame(0,0,7.8)
TOWER=(-56.87,-40.723)
HI=16.967
R=55.682
SRC='F073 F074 P22_30 G35_07 G47_07 H01_01 I01'
palette.update(dict(cui19='c1bcb3',cuiB19='b5b0a7',cuiW19='e3e1dc',cuiO19='8f8882',
    cuiG19='438495',cuiD19='527780',cuiRef19='62a8b7',cuiU19='b5b1ad',cuiBlue19='447597'))
def wing(u):
    # 主体在东端向内院切角，给朝湖的圆弧架留出位置。颜色和窗列据屋顶亮带与照片灰墙。
    g=Mesh();t=Mesh();v=Mesh();r=Mesh()
    f=Frame(-229.25,-105.115,7.8)
    outline=[(-256.65,-105.115),(-219.7,-105.115),(-210.443,-101.247),(-202.339,-95.451),(-201.85,-87.15),(-256.65,-87.15)]
    g.prism(outline,6.422,18.57,'cui19','roof')
    for y,height,w in [(1.046,1.767,9.74),(16.454,1.247,8.76)]:
        f.box(g,-19.746,y,16.974,w,2.41,height*.432,'cuiB19','cui19')
    for a,b in zip(outline,outline[1:]+outline[:1]):
        h=17.205;length=dist(a,b)
        q=Frame((a[0]+b[0])/2,(a[1]+b[1])/2,7.8,degrees(atan2(b[1]-a[1],b[0]-a[0])))
        q.box(r,0,.057,h-.071,length,.188,.258,'cui19')
        q.box(r,0,.072,h+.181,length+.078,.21,.049,'cuiB19')
        if a==outline[-1]:continue
        back=a[1]==-87.15;isfront=a==outline[0]
        nx=max(round(length/(4.18 if back else 4.61)),1)
        for i in range(nx):
            x=length*((i+.5)/nx-.5)
            if i in (1,nx-2) and not back:
                q.box(t,x,.028,.08,1.117,.727,17.324,'cuiW19')
                q.box(t,x,-.368,4.732,.21,.06,11.51,'cuiO19')
                continue
            for j in range(4):
                z=.975+4.323*j
                if back:
                    framepane(v,q,x+.322,z,2.511,2.05,'huiblue19',3)
                    q.box(t,x-1.112,-.277,z-.074,.677,.595,.371,'cuiB19')
                elif i==0 and isfront:continue
                elif j==3 or i%3:
                    for s in (-1,1) if i%2 else (0,):
                        framepane(v,q,x+.599*s,z+.088,.811 if s else 1.017,2.298,'huiwin19',1)
                    if i%3==2:q.box(t,x,-.237,z+2.472,2.35,.512,.104,'cuiW19')
                elif j<3:framepane(v,q,x,z,1.92,2.196,'huiblue19',2)
        if back:
            for j in range(1,4):q.box(t,0,-.018,4.322*j,length,.244,.118,'cuiW19')
    piece(u,g,'南翼临湖面','灰色进深墙、切角和低台基',.011,SRC,'靠湖角部按顶视轮廓收进，内部平面、层高和楼数估计。')
    piece(u,v,'南翼临湖面','窄竖窗、并窗与院内横窗',.003,SRC,'树后及下两排开间不清，按上部规律估排。')
    piece(u,t,'南翼临湖面','浅色挑板与凸面墙',.005,SRC)
    piece(u,r,'南翼临湖面','顶缘石线',.007,SRC)
def ribs(u):
    g=Mesh();t=Mesh();d=Mesh()
    # 靠蓝顶厅的一头逐渐降低。F073–074 可辨漏空缝，不能补成实面窗墙。
    for j in range(4):
        z=7.8+4.749+j*2.643
        begin=-119.557+1.678*j
        g.arcb(*O,R-.213,R+.354,begin,TOWER[0]+.211,z,.339,'cuiW19',72)
        t.arcb(*O,R-.213,R+.366,begin,TOWER[0]+.211,z+.339,.079,'cuiU19',72)
    # 参照底图由东到西估出支撑间隔，最上横向连片向内收。
    for k in range(12):
        a=-119.21+5.657*k
        x,y=polar(*O,R,a)
        f=Frame(x,y,7.8,90+a)
        z0=height(x,y)-7.8-.239;h=4.993+min(k,3)*2.643
        f.box(g,0,.056,z0,.466,.487,h-z0,'cuiW19')
        f.box(t,0,.082,h-.231,.677,.557,.224,'cuiW19')
        if k in [1,4,7,9]:
            f.beam(d,(0,.156,4.706),(0,3.343,h-.08),.416,.387,'cuiB19')
            f.beam(d,(.02,.056,4.526),(1.634,.35,h-.018),.271,.27,'cuiW19')
        for j in range(min(k,3)+1):f.box(d,0,2.566,4.771+j*2.643,.179,5.329,.169,'cuiW19')
    piece(u,g,'湖面弧架','横向四带和稀列白支承',.009,SRC,'不同位置可见三到四道横带。弧度、跨距和支撑数未测。')
    piece(u,t,'湖面弧架','投影边和柱顶收口',.004,SRC)
    piece(u,d,'湖面弧架','径向短梁及内侧斜撑',.005,SRC)
def corner(u):
    a,b=TOWER
    g=Mesh();w=Mesh();v=Mesh();t=Mesh()
    # 与开敞横梁相接的转角最上有一层敞口。两道较亮窗带朝湖，右段为实墙。
    g.arcb(*O,47.486,R-.442,a,b,6.984,13.108,'cui19',24,'cuiB19')
    for h,d,m in ((-.721,.699,'cuiO19'),(4.167,.583,'cuiW19'),(8.213,.466,'cuiW19'),(12.05,.787,'cuiW19'),(15.496,1.128,'cuiW19')):
        g.arcb(*O,47.133,R+.031,a-.141,b+.073,7.8+h,d,m,24,'cuiB19')
    for i in (0,.518,.911,1):
        theta=a+(b-a)*i
        f=Frame(*polar(*O,R-.113,theta),7.8,theta+90)
        f.box(t,0,0,-.763,.325,.419,17.354,'cuiW19')
        f.box(t,0,8.222,11.938,.444,.422,3.717,'cuiW19')
    w.arcb(*O,R-.54,R-.193,a+(b-a)*.52,b,7.8-.341,12.808,'cui19',9)
    for i in range(3):
        theta=a+(b-a)*.52
        start=7.8+[.343,4.981,8.938][i]
        span=[2.934,2.828,2.314][i]
        for k in range(8):
            s=a+(theta-a)*k/8;t0=a+(theta-a)*(k+1)/8
            f=Frame(*polar(*O,R-.303,s),start,s+90)
            v.arcb(*O,R-.46,R-.349,s,t0,start,span,('cuiBlue19','cuiRef19','cuiG19')[k%3],3)
            f.box(t,0,0,0,.042,.055,span,'cuiU19')
        for h in [0,span*.396,span-.07]:t.arcb(*O,R-.392,R-.322,a,theta,start+h,.076,'cuiU19',17)
    for h in (12.851,13.359,13.657):t.arcb(*O,R-.357,R-.261,a+.11,b-.176,7.8+h,.077,'huieave19',21)
    for k in range(20):
        x,y=polar(*O,R-.31,a+.164+(b-a-.29)*k/19)
        t.cylinder(x,y,20.53,.027,1.01,'huialu19',6)
    piece(u,g,'东南转角','圆弧高体与敞口顶层',.008,SRC)
    piece(u,w,'东南转角','窗带旁浅灰实面',.002,SRC)
    piece(u,v,'东南转角','两道显眼的蓝窗与底层玻璃',0,SRC,'高处蓝玻可见，树后首层按同色估计。')
    piece(u,t,'东南转角','银竖框、上栏和白柱',.005,SRC)
def inside_gallery(u):
    # 余段承接 P22_30 院内二层廊。窗间交替有实墙、亮窗，底层为可通行架空。
    a=TOWER[1];b=37.587
    g=Mesh();v=Mesh();t=Mesh()
    for z in (4.104,8.166):g.arcb(*O,50.93,R+.173,a,b,7.8+z,.464,'cuiW19',84,'cuiB19')
    v.arcb(*O,51.065,R+.022,a,b,12.318,3.738,'cui19',90)
    g.arcb(*O,50.924,R+.345,a,b,16.297,.376,'cuiW19',101,'cuiBlue19')
    for i in range(17):
        start=a+i*(b-a)/16
        for rr in [51.133,R-.134]:
            x,y=polar(*O,rr,start)
            g.box(x,y,7.584,.545,.472,8.934,'cuiW19',start)
            if i==16 or i in (2,9,11,14):continue
            lo=start+.402;hi=start+(b-a)/16-.402
            radius=rr+.243 if rr>54 else rr-.212
            v.arcb(*O,radius-.04,radius+.048,lo,hi,12.913,2.484,'cuiRef19',7)
            for h in (12.921,14.561,15.304):
                t.arcb(*O,radius-.061,radius+.062,lo,hi,h,.068,'huialu19',7)
            for k in range(1,5):
                angle=lo+(hi-lo)*k/5
                t.box(*polar(*O,radius,angle),12.914,.136,.046,2.474,'huialu19',angle)
    piece(u,g,'外圈连廊','朝向院内的二层架空弧廊',.008,SRC)
    piece(u,v,'外圈连廊','浅蓝窗带和间断实墙',0,SRC)
    piece(u,t,'外圈连廊','窗扇分隔与水平铝压线',0,SRC)
def south(u):
    wing(u);ribs(u);corner(u)
    if STAGE<22:inside_gallery(u)
