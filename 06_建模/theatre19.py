"""西湖红灰星纹、两侧石峰、台阶与双排投光灯。"""
from water19 import *
X,Y=C
START=10.511
COUNT=12
WIDTH=.679
RISE=.283
RIDGES=(-18.19,16.5991)
LAMP=[(-195.4867,-174.3946),(-196.632,-153.1467)]
palette.update(dict(star19='923934',starLt19='a34940',worn19='a47668',steel19='646260',dust19='a99c8a',
    bed19='897764',mica19='998571',mist19='807971',soot19='46403c',rose19='c77970',lamp19='4b575e',reflect19='81959a',
    lampshade19='525559',nickel19='bfc7c3',stoneStep19='89827b',shelf19='75706a',paver19='bab5aa',
    peach19='b59982',ash19='6d6764',line19='474649',leaf19='4f672b',leaves19='777633'))
def flooring(u):
    g=Mesh();t=Mesh();p=Mesh();z=4.952
    g.cylinder(*C,4.383,11.08,z-4.383,'peach19',152)
    for a,b,m in ((.02,8.07,'edge19'),(8.07,8.385,'shelf19'),(8.38,10.283,'dust19'),(10.28,10.512,'grip19')):
        g.arcb(*C,a,b,0,360,z-.02,.042,m,150)
    # 内盘浅灰分块和外沿暖色压边。长针抵外圈，短针落在深色环线内侧。
    for i in range(12):
        r=.025+i*.669
        g.arcb(*C,r,r+.018,0,360,z+.021,.006,'shelf19',115)
    for j in range(8):
        a=45*j+1.14
        k=10.238 if j%2==0 else 7.96
        for s in (-1,1):
            q=polar(*C,2.986,a+s*22.5)
            far=polar(*C,k,a)
            mat='steel19'if s<0 else'star19'
            for i in range(6):
                v=i/6;w=(i+1)/6
                def lerp(x,t):return (x[0]*(1-t)+far[0]*t,x[1]*(1-t)+far[1]*t)
                pts=[lerp(C,v),lerp(q,v),lerp(q,w)]+([lerp(C,w)]if i!=5 else [])
                if s>0:mat=('star19','starLt19','starLt19','star19','star19','starLt19')[i]
                t.prism(pts,z+.028,.009,mat)
                if i>0:t.stripe([lerp(C,v),lerp(q,v)],.009,z+.039,'ash19',.003)
    for j in range(72):
        f=Frame(*C,z,j*5)
        f.box(g,5.35,0,.021,5.457,.012,.005,'ash19')
        f.box(g,9.324,0,.021,1.85,.013,.005,'patina19')
    for a in range(0,360,2):
        if a<55 or a>305:continue
        f=Frame(*C,z,a)
        f.box(t,10.637,0,.018,.424,.328,.015,'paver19')
    src='F073 F075 F077 G35_07 G47_07 C08_04'
    piece(u,g,'湖畔小广场','浅灰内盘与暖色压边',0,src)
    piece(u,t,'湖畔小广场','红灰双色八向长短星芒',0,src,'长短各四，方向和铺石缝按相片与俯视估画。')
def banks(u):
    # 台阶的两道窄石脊从旧全景交叉确定，F077 只摄到其中一道。
    g=Mesh();p=Mesh();t=Mesh()
    rng=random.Random(518)
    parts=[(-54.374,RIDGES[0]-.758),(RIDGES[0]+.731,RIDGES[1]-.765),(RIDGES[1]+.776,54.476)]
    for j in range(COUNT):
        r=START+WIDTH*j;h=.207+RISE*(j+1)
        for a,b in parts:
            g.arcb(*C,r,r+WIDTH+.003,a,b,4.58,h+.164,'shelf19',19)
            g.arcb(*C,r-.011,r+WIDTH-.007,a,b,4.8+h-.074,.074,'stoneStep19',24)
            g.arcb(*C,r-.022,r+.072,a,b,4.8+h-.042,.051,'paver19',24)
            for v in range(10):
                f=Frame(*C,4.8+h,a+.12+(b-a-.18)*(.019+v*.102))
                f.box(t,r+.328,0,-.04,.65,.013,.043,'ash19')
                f.box(t,r-.004,0,-RISE,.014,.013,RISE,'ash19')
        for a in RIDGES:
            f=Frame(*C,4.8+h,a)
            f.box(p,r+.352,0,-RISE-.079,.728,.617,RISE+.047,'soot19')
            for n in range(3):
                q=(r+.145+n*.202,rng.uniform(-.087,.087),-.016-n*.086)
                p.ball(*f.pt(*q),.261,r*.015+.077,.139,rng.choice(('rockB19','rock19','salt19','basalt19')),7,4,.08,.193,rng,False)
    high=4.8+.207+COUNT*RISE
    r=START+COUNT*WIDTH
    # 由上往下接草坡，坡脚在小路之内。高差从石阶估得。
    g.arcb(*C,r,r+1.024,-54.373,54.476,4.654,high-4.654,'shelf19',74,'paver19')
    for j in range(86):
        a=-54.373+j*108.849/86;b=a+108.849/86
        def q(a,r,h):return (*polar(*C,r,a),h)
        def radius(a):return 20.61+2.79*abs(sin(radians(a)))
        g.quad(q(a,r+1.012,high),q(a,radius(a),4.789),q(b,radius(b),4.789),q(b,r+1.012,high),'turf19')
        if j==0:g.plane([q(a,r+1.012,4.69),q(a,radius(a),4.789),q(a,r+1.012,high)],'rock19')
        if j==85:g.plane([q(b,r+1.012,4.69),q(b,r+1.012,high),q(b,radius(b),4.789)],'rock19')
    # 两端的石阶侧面接入岩块。按 F075 近侧的石块改为高低错叠。
    for side in (-1,1):
        for j in range(5):
            a=(55.213+1.091*j)*side;r=19.65+.36*j
            spire(p,rng,Frame(*polar(*C,r,a),4.681,a),1.142,.821,max(1.1,3.91-j*.718))
    refs='G35_07 G47_07 F075 F077'
    piece(u,g,'弧形看台','分段弧形石阶、灰色阶面与后侧草坡',0,refs,'按西湖照片取十二阶。进深和级数保留估算，背面地形不作实测。')
    piece(u,t,'弧形看台','台面与立面的分块',0,refs)
    piece(u,p,'弧形看台','座阶之间两道窄石脊',0,refs)
def spire(g,rng,f,w,d,h,n=9):
    # 粗石面以不等宽切面及上下错缝表达，岩纹只取大体走向。
    rings=[]
    angles=[tau*(j+rng.uniform(-.18,.18))/n for j in range(n)]
    width=[rng.uniform(.804,1.137)for i in angles]
    lean=rng.uniform(-.246,.184);grain=random.Random(31+int(13869*f.x)+int(8731*f.y))
    joint=grain.uniform(.418,.673)
    for j,(r,z)in enumerate([(.928,0),(1,.083),(.977,.259),(.943,joint),(.777,joint+.009),(.911,joint+.053),(.897,joint+.116),(.71,.959),(.514,1)]):
        now=[]
        for i,a in enumerate(angles):
            s=width[i]*r*grain.uniform(.891,1.083)
            now.append(f.pt(w*(s*cos(a)+lean*z),d*(s*sin(a)+.076*z),h*(z+rng.uniform(-.018,.018)+.033*cos(a))))
        if not rings:g.plane(now[::-1],'basalt19')
        else:
            prev=rings[-1]
            for i in range(n):
                mat='soot19'if j==4 and i%3 else rng.choice(('bed19','basalt19','rockB19','rock19','patina19')if j<6 else('mica19','patina19','rockB19'))
                g.plane([prev[i-1],prev[i],now[i]],mat)
                g.plane([prev[i-1],now[i],now[i-1]],mat if grain.random()<.777 else 'basalt19')
        rings.append(now)
    g.plane(rings[-1],'rockB19')
    if h>2.14:
        # 细长石棱和分层断面。沿主断面生长，桥正面无规则等高的柱列。
        for k in range(6):
            t=grain.uniform(-1.42,1.42)
            sub=f.sub(w*.886*sin(t),-d*.833*cos(t),-.093,grain.uniform(-30,42))
            spire(g,grain,sub,w*grain.uniform(.133,.37),d*grain.uniform(.174,.431),min(2.116,h*grain.uniform(.323,.737)),6)
def stones(u):
    rng=random.Random(771)
    north=Mesh();south=Mesh()
    for s,g in [(1,north),(-1,south)]:
        for i in range(14):
            a=(54.16+2.844*(i%7))*s
            r=12.372+(i%3)*1.587+1.84*(i//7)
            x,y=polar(*C,r,a)
            f=Frame(x,y,4.522+rng.random()*.457,rng.uniform(-12,15))
            h=(2.371+1.925*(i//7)+rng.uniform(-.594,1.283))*(1.051 if s>0 else .851 if i%7<=3 else .718)
            if s>0 and i%7>2:h*=.695
            spire(g,rng,f,1.156+rng.uniform(.08,.76),1.028+rng.uniform(.22,.98),h)
        for i in range(32):
            a=(53.02+i%12*2.38)*s
            r=rng.uniform(10.783,12.338)
            f=Frame(*polar(*C,r,a),4.737,rng.uniform(-46,48))
            spire(g,rng,f,rng.uniform(.56,1.067),rng.uniform(.32,.949),rng.uniform(.71,2.1),7)
    # 桥边一脉比北石短。沿岸留出绕行的石板地，脚部收束在白柱内侧。
    # 以广场中心的极角为参数，同时限定最外缘与星纹边缘。
    def bend(x,y,z):
        a=degrees(atan2(Y-y,x-X));r=hypot(x-X,y-Y)
        a0=max(0.,min(1.,(a-43.5)/42.37))
        k=1./(1.+math.exp((r-12.073)/1.731))
        end=63.293+11.51*k
        theta=47.854+(end-47.854)*a0
        rr=10.699+.912*(r-10.19)
        scale=.533+max(0.,min(1.,(rr-11.1)/5.9))*.617
        return (*polar(*C,max(rr,10.321),-theta),4.721+(z-4.721)*scale)
    south.v=[bend(*p)for p in south.v]
    def northside(x,y,z):
        a=degrees(atan2(y-Y,x-X));r=hypot(x-X,y-Y)
        k=1./(1.+math.exp((r-12.31)/.717))
        edge=63.16+11.58*k
        ang=46.32+(edge-46.32)*min(1.,max(0.,(a-43.66)/42.835))
        return (*polar(*C,max(10.324,10.634+.929*(r-10.213)),ang),z)
    north.v=[northside(*p)for p in north.v]
    # 北侧高石，面朝桥脚。F077 局部放大可辨两竖字，字体近似。
    f=Frame(-186.7555,-151.9963,4.654,-17.994)
    spire(north,rng,f,2.307,1.322,6.074)
    for x,y,z in [(-1.66,-.35,4.33),(1.81,-.463,5.391),(1.147,-.949,3.538),(-1.492,-1.063,2.933)]:
        spire(north,rng,f.sub(x,y),.873,.898,z,9)
    # 文字处单独取一倾斜石面。
    pts=[(-.857,.406),(-.951,4.22),(-.655,5.697),(.427,5.85),(.654,4.923),(.588,2.9),(.463,.397)]
    def pos(x,z):return f.pt(x,-1.534,z)
    north.plane([pos(x,z)for x,z in pts[::-1]],'basalt19')
    for a,b in zip(pts,pts[1:]+pts[:1]):
        north.quad(pos(*a),pos(*b),f.pt(b[0]*1.082,-.834,b[1]),f.pt(a[0]*1.082,-.834,a[1]),'rockB19')
    for i,txt in enumerate('西湖'):
        letter(u,f,'假山','假山字 '+txt,txt,-.127,-1.581,4.178-i*.824,.636,.696,'rose19','F077 F073','据放大轮廓判读为西湖，笔画与书体近似。',.028,'STKAITI.TTF')
    piece(u,north,'假山','北侧高峰与低处碎石',.012,'F073 F075 F077 G35_07')
    piece(u,south,'假山','桥侧阶石和山体',.009,'F075 F077 G36_07')
def floods(u):
    for side,(x,y) in enumerate(LAMP):
        f=Frame(x,y,4.953,(-17.39 if side==0 else 193.35))
        g=Mesh();t=Mesh();m=Mesh()
        f.cyl(g,0,0,-.102,.231,.234,'guard19',10,.21)
        f.cyl(g,0,0,.104,.143,8.881,'white19',12,.081)
        f.cyl(g,0,0,8.921,.055,2.059,'nickel19',10,.013)
        for j in (0,1):
            z=8.585+.774*j
            f.box(g,0,0,z-.128,3.051,.113,.091,'white19')
            for i in range(4):
                h=(i-1.5)*.759
                # 照向台阶的矩形灯罩相对横担下俯。背肋、玻璃和两侧转轴分开。
                for obj in (t,m):
                    start=len(obj.v)
                    if obj is t:
                        f.box(t,h,.094,z+.112,.529,.141,.336,'lampshade19')
                        f.box(t,h,.177,z+.085,.426,.044,.241,'line19')
                        for jx in range(-3,4):
                            f.box(t,h+.053*jx,.203,z+.094,.023,.031,.21,'ash19')
                        f.box(t,h,-.015,z+.279,.58,.151,.021,'nickel19')
                    else:
                        f.box(m,h,.011,z+.101,.474,.025,.284,'lamp19')
                        f.box(m,h,-.006,z+.052,.427,.012,.033,'reflect19')
                    angle=radians(21.5+12*(1-j)+abs(h)*3.24)
                    for idx in range(start,len(obj.v)):
                        xx,yy=local(f,*obj.v[idx][:2]);yy-=.094
                        zz=obj.v[idx][2]-f.z-z-.112
                        obj.v[idx]=f.pt(xx,.094+yy*cos(angle)-zz*sin(angle),z+.112+yy*sin(angle)+zz*cos(angle))
                for s in (-1,1):
                    f.box(t,h+s*.306,.075,z-.006,.039,.203,.283,'nickel19')
                    f.cyl(t,h+s*.3,.09,z-.178,.046,.077,'dark19',8)
                    f.rod(t,(h+s*.249,.094,z+.106),(h+s*.342,.094,z+.106),.044,'line19',10)
        for q,tag in ((g,'白杆和两根横架'),(t,'两排各四盏架灯'),(m,'八片灯玻璃')):
            piece(u,q,'看台灯架',('桥侧'if not side else '北侧')+tag,.006,'F073 F075 F077 H01_02 G47_07','近杆可数八盏。远杆灯数、倾角及高度估放。')
def build(u):
    flooring(u);banks(u);stones(u);floods(u)
