"""小品、折线汀步、水陆接驳及路名示意。道路有底图名称，路牌位置造型尚无近照。"""
from modules import *
from axis import chair
from waterside import ledge,kettle
R=random.Random(958)
def signs():
    c=group('R0','06 路名牌（估放）')
    g=Mesh()
    for i,(name,x,y) in enumerate([('尚仁路',-164,-271.75),('尚义路',-163.7,-91.3),('尚礼路',-162.9,122.4),('尚智路',-162.45,272.54),('尚信路',-162.43,332.98)]):
        for j,(avenue,X,Y,e) in enumerate([('敬业大道',x,y,1),('乐群大道',[158.47,160.03,161.9,163.18,163.71][i],[-273.83,-92.42,122.43,270.44,330.93][i],-1)]):
            x1=X+5.57*e;y1=Y+(5.17 if i in (0,1,2) else -5.21)
            z=height(x1,y1)
            g.cylinder(x1,y1,z+.09,.133,.58,'slate',10,.115)
            g.cylinder(x1,y1,z+.53,.063,2.99,'tealpost',10,.058)
            g.ball(x1,y1,z+3.537,.089,.089,.12,'gold',9,5)
            for value,z2,rot in [(name,z+3.112,0),(avenue,z+2.51,90)]:
                ff=Frame(x1,y1,z2,rot)
                ff.box(g,0,0,-.012,2.198,.114,.484,'metal')
                for sign in [-1,1]:
                    f=ff.sub(0,0,0,90+sign*90)
                    f.box(g,0,-.066,.012,2.131,.032,.432,'board')
                    glyph('路名示意 · '+value,value,f.pt(.006,-.091,.238),len(value)*.261,.259,.018,'white',c,yaw=f.a,font='msyhbd.ttc')
                    for side in [-1,1]:
                        f.box(g,.841*side,-.099,.217,.193,.012,.024,'line')
                        for k in [-1,1]:f.beam(g,(.944*side,-.099,.227),(.872*side,-.099,.227+.068*k),.017,.014,'line')
    g.finish('七条主要道路 │ 双面路名牌',c,prop={'依据':'M01、OSM，路名有出处，立杆和牌面估放，非原样。'})
def walkdeck():
    # 东湖东北至东南的折线浅色桥面见 I01，栏板参考 P21_16
    g=Mesh();t=Mesh()
    path=[(216.39,-145.21),(216.39,-150.26),(212.62,-150.26),(212.62,-156.45),(208.43,-156.45),(208.43,-165.94)]
    g.stripe(path,3.04,5.339,'stone2',.334)
    for j,(a,b) in enumerate(zip(path,path[1:])):
        L=dist(a,b)
        f=Frame(*a,5.339,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])))
        for i in range(max(1,round(L/.77))):
            f.box(t,(i+.5)*L/round(L/.77),0,.001,.018,3,.011,'stone')
    for s in [-1,1]:
        rail=[p[0 if s==1 else 1] for p in strip(path,2.86)]
        for j,(p,q) in enumerate(zip(rail,rail[1:])):
            if dist(p,q)<.061:continue
            n=max(1,round(dist(p,q)/1.88))
            for i in range(n):
                x,y=interp(p,q,i/n)
                g.cylinder(x,y,4.613,.122,.588,'granite',8)
                g.box(x,y,5.32,.236,.249,1.017,'stone2')
                g.box(x,y,6.31,.285,.292,.107,'warm')
                g.ball(x,y,6.47,.139,.139,.146,'stone',10,6)
            for z,w,h in [(5.375,.196,.122),(5.62,.103,.096),(6.153,.149,.141)]:
                g.beam((*p,z),(*q,z),w,h,'limestone')
            for i in range(n):
                x,y=interp(p,q,(i+.5)/n);g.box(x,y,5.65,.104,.106,.446,'warm')
    for j in range(15):
        x=173.9+j*2.19;y=-129.4-.281*(x-173.9)
        if x<190 or x>198:ledge(g,x,y,4.47,1.34,.79,R.uniform(.91,1.63),R.uniform(-41,14))
        kettle(t,x,y+.873,4.813,1.21,.86,.83,['wine','green','leaf','bush'])
    if STAGE>=23:return  # 保持岸边景石的抽样顺序，桥与桥头由 lakeside23 接手
    g.finish('东湖 │ 折线汀桥与栏板',group('S3','03 水景'),prop={'依据':'P21_16、I01，折点、桥面做法和尺寸推定。'})
    t.finish('东湖 │ 岸丛及石缝',group('S3','03 水景'))
def furniture():
    g=Mesh()
    # G31 右侧石凳、G32 三教外景，花坛配植与间距为估计
    for i in range(9 if STAGE<10 else 0):
        f=Frame(45.04+.632*i,609+4.16*i,5.55,-8.87)
        if i not in [4,5]:
            f.box(g,.71,0,.061,.64,2.88,.331,'granite')
            f.box(g,.71,0,.36,.711,3.02,.178,'warm')
        for j in [-1,1]:
            x,y=f.xy(3.33,j*.97)
            kettle(g,x,y,5.622,1.68,1.09,.764,['jade','hedge','bush'])
            if i%3:
                x,y=f.xy(5.8,j*.92)
                kettle(g,x,y,5.622,1.38,1.02,.71,['wine','copper','privet'])
    for i in range(9 if STAGE<15 else 0):
        f=Frame(59.6+i*9.43,587.3-i*1.608,5.55,-9.49)
        if i==4:continue
        f.box(g,0,0,.044,4.2,1.13,.44,'hedge')
        if i%2==0:chair(g,f.x,f.y-1.246,5.679,-8.73)
    g.finish('三教 │ 西侧花坛、石凳与林荫座椅',group('N1','07 室外小品'),prop={'说明':'G31、G32 示意，非逐座定位。'})
    g=Mesh();c=group('N3','04 广场小品')
    # 问鼎外侧补植花带、花坛
    for i in range(32):
        a=11.25*i
        if abs((a+45)%90-45)<13:continue
        f=Frame(3,629,5.55,a)
        g.arcb(3,629,13.2,15.9,a-5.5,a+5.5,6.463,.191,'bush' if i%5 else 'wine',7)
    for i in range(8):
        f=Frame(-74-i*2.74,709.4+i*.27,5.55,-7.8)
        f.box(g,0,0,.134,2.61,1.66,.47,'hedge')
        if i%2==0:chair(g,f.x,f.y-1.22,5.648,-8)
    g.finish('问鼎 │ 花带和长凳',c)
def shoppingsteps():
    c=group('S7','02 商业街广场')
    g=Mesh()
    # 从北侧向南上行，宽踏面共 15 级，估算总落差 2.25 米。
    for j in range(15):
        yy=266-j
        zz=5.55+j*.15
        x=-.55+.0096*j
        g.box(x,yy-.506,zz-.103,7.45,1.014,.392,'stair',top='stone2')
        g.box(x,yy-.043,zz+.279,7.458,.093,.026,'charcoal')
        for side in [-1,1]:
            g.box(x+side*3.841,yy-.503,zz-.133,.35,1.014,.581,'granite')
            if j%2==0:g.cylinder(x+side*3.536,yy-.181,zz+.23,.042,1.037,'silver',7)
    for s in [-1,1]:
        g.rod((-.55+3.53*s,266.18,6.75),(-.41+3.53*s,250.8,9.06),.062,'silver',9)
    g.finish('商街南坡 │ 级差与扶手',c,prop={'参考':'OSM 1171556637，连接级差估计，踏步细节未量测。'})
def run():
    signs();walkdeck();furniture();shoppingsteps()
