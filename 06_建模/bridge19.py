"""西湖桥。由 G36 的桥跨、平段和侧面分块比例估计，F073 可见柱头和扶手。"""
from water19 import *
R=5.94
RISE=3.618
BASE=LEVEL-W.z-.051
RC=(R*R+RISE*RISE)/(2*RISE)
HIGH=3.924
HALF=3.203
COUNT=25
PITCH=.369
LIMIT=HALF+PITCH*COUNT
RUN=HIGH-.146
SLOPE=RUN/(LIMIT-HALF)
WIDE=1.877
SRC='G36_07 C08_05 H01_02 H01_03 P21_17 F073 F074 F075 F076 I01'
palette.update(dict(chalk19='bbb2a3',dressed19='b2ab9d',shell19='969184',joint19='646052',key19='9a9488',
                    paleStone19='c2bba9',grip19='a4a092',spiral19='847968',guard19='bdb4a5',board19='9aa096'))
def underside(x):
    return BASE+RISE-RC+sqrt(max(0,RC**2-x*x)) if abs(x)<R else BASE
def datum(x):
    return HIGH-max(0.,abs(x)-HALF)*SLOPE
def step(j):return HIGH-(j+1)*RUN/COUNT
def ringwall(g,t):
    x0=-LIMIT
    seq=sorted(set([0]+[s*x for s in (-1,1)for x in [R,HALF,LIMIT,6.921,10.537]]+
                     [R*sin(i*pi/94)for i in range(-46,47)]))
    for x,y in zip(seq,seq[1:]):
        lo=underside(x);hi=underside(y)
        a=datum(x)-.327;b=datum(y)-.327;w=WIDE
        B.quad(g,[(x,-w,lo),(y,-w,hi),(y,-w,b),(x,-w,a)],'dressed19')
        B.quad(g,[(x,w,lo),(x,w,a),(y,w,b),(y,w,hi)],'dressed19')
        B.quad(g,[(x,-w,lo),(x,w,lo),(y,w,hi),(y,-w,hi)],'shell19')
        B.quad(g,[(x,-w,a),(y,-w,b),(y,w,b),(x,w,a)],'dressed19')
    for s in (-1,1):
        B.box(g,s*(LIMIT+R)*.5,0,BASE-.351,LIMIT-R,2*WIDE+.032,.37,'shell19')
        B.box(g,s*(LIMIT-.879),0,-.579,2.14,2*WIDE+.178,.688,'key19')
        for j in range(7):
            z=BASE+.46+j*.674
            inner=sqrt(max(0,RC**2-(z-BASE-RISE+RC)**2)) if z<BASE+RISE else 0
            outer=min(LIMIT,HALF+(HIGH-.313-z)/SLOPE)
            if outer<inner+.01:continue
            for side in (-1,1):
                v=side*(WIDE+.002)
                B.box(t,s*.5*(inner+outer),v,z,outer-inner,.014,.019,'joint19')
                for k in range(7):
                    u=(k+.21+.69*(j%2))*1.343
                    if u>outer-.03 or u<inner+.274:continue
                    top=min(datum(u)-.316,z+.677)
                    if top>z:B.box(t,s*u,v,z,.018,.017,top-z,'joint19')
    # 石拱券内外弧分开建模，留出明暗交替的拱缝。
    ang=math.asin(R/RC)
    for j in range(29):
        a=-ang+2*ang*j/29+.001
        b=-ang+2*ang*(j+1)/29-.001
        def at(v,k,d):return (sin(v)*(RC+d),k,BASE+RISE-RC+cos(v)*(RC+d))
        for sign in (-1,1):
            v=(WIDE+.074)*sign
            panel=[at(a,v,-.025),at(b,v,-.025),at(b,v,.348),at(a,v,.348)]
            B.quad(g,panel if sign<0 else panel[::-1],('slip19','pale19','key19')[j%3])
            for i in range(4):
                m=panel[i];n=panel[(i+1)%4]
                B.quad(g,[m,(m[0],v-.102*sign,m[2]),(n[0],v-.102*sign,n[2]),n],'shell19')
        if j%2==0:
            x,y,z=at(a,0,-.018)
            B.beam(t,(x,-WIDE,z),(x,WIDE,z),.036,.043,'patina19')
    B.box(g,0,WIDE+.123,HIGH-.82,2.141,.171,.506,'paleStone19')
    B.box(t,0,WIDE+.213,HIGH-.779,1.967,.018,.434,'board19')
def treadway(g,t):
    # 中部平台，两侧独立踏面。梯边不叠置整块斜面。
    B.box(g,0,0,HIGH-.391,2*HALF,3.694,.391,'slip19')
    for k in range(9):
        x=(k-4)*2*HALF/9
        B.box(t,x,0,HIGH-.002,2*HALF/9-.011,3.622,.021,'pale19'if k%3 else 'edge19')
        B.box(t,x,.189*(-1)**k,HIGH+.015,2*HALF/9,.011,.008,'patina19')
    for s in (-1,1):
        for j in range(COUNT):
            x=s*(HALF+PITCH*(j+.5));z=step(j)
            B.box(g,x,0,z-.353,PITCH+.002,3.684,.357,'grip19')
            B.box(g,x,0,z-.022,PITCH-.003,3.674,.031,'chalk19')
            for d in (.061,.108):B.box(t,x+s*(.184-d),0,z+.009,.011,3.652,.004,'key19')
            B.box(t,x,.681*(1 if j%2 else -1),z+.007,PITCH,.012,.005,'shell19')
        B.box(g,s*(LIMIT+.57),0,-.126,1.18,3.786,.194,'slip19')
def cloud(g,t,f):
    f.cyl(g,0,0,1.139,.191,.079,'key19',14,.177)
    f.cyl(g,0,0,1.208,.148,.078,'guard19',16,.199)
    f.cyl(g,0,0,1.277,.201,.259,'chalk19',18,.194)
    f.cyl(g,0,0,1.535,.193,.057,'paleStone19',18,.167)
    for i in range(4):
        k=f.sub(0,0,0,90*i)
        p=None
        for j in range(12):
            ang=j*.549;r=.026+j*.0064
            a=r*sin(ang);h=r*cos(ang)
            q=(a,-sqrt(.199**2-a*a)-.001,1.395+h)
            if p:k.rod(t,p,q,.009,'spiral19',5)
            p=q
def surround(g,t):
    stations=[0]+[s*(HALF+j*(LIMIT-HALF)/3)for s in (-1,1)for j in range(4)]
    stations.sort()
    for s in (-1,1):
        for x in stations:
            f=B.sub(x,WIDE*s,datum(x))
            f.box(g,0,0,-.442,.361,.373,1.649,'guard19')
            f.box(g,0,0,-.111,.399,.402,.238,'key19')
            f.box(g,0,0,1.099,.378,.382,.129,'chalk19')
            cloud(g,t,f)
        for x,y in zip(stations,stations[1:]):
            v=WIDE*s
            for z,w,d,m in [(-.239,.348,.362,'grip19'),(.007,.394,.166,'guard19'),
                            (.55,.151,.614,'key19'),(.234,.188,.071,'guard19'),
                            (.859,.182,.071,'guard19'),(1.077,.225,.144,'chalk19')]:
                B.beam(g,(x,v,datum(x)+z),(y,v,datum(y)+z),w,d,m)
            for q in (1/3,2/3):
                p=x+(y-x)*q
                B.box(t,p,v,datum(p)+.81,.249,.193,.266,'guard19')
                for b in (-.088,.082):B.box(t,p,v,datum(p)+.961+b,.296,.212,.06,'chalk19')
            for i in (-1,1):
                q=v+i*.085
                for z in (.364,.74):
                    B.beam(t,(x+.227,q,datum(x+.227)+z),(y-.227,q,datum(y-.227)+z),.026,.026,'guard19')
                for p in (x+.227,y-.227):B.box(t,p,q,datum(p)+.356,.026,.027,.384,'guard19')
def build(u):
    for fn,tag,one,two in [
        (ringwall,'券洞与桥台','石拱、拱腹与石砌桥台','分层砌缝与桥名板留白'),
        (treadway,'平台与两端梯','中部平台和分级踏面','踏面拼缝和边口'),
        (surround,'柱头与栏板','双侧栏板与扶手','柱头纹样与小撑')]:
        g=Mesh();t=Mesh()
        fn(g,t)
        if fn==surround:
            for obj in (g,t):
                def lower(x,y,z):
                    q=datum(local(B,x,y)[0])+B.z
                    return (x,y,z if z<=q else q+(z-q)*.851)
                obj.v=[lower(*p) for p in obj.v]
        piece(u,g,tag,one,.009 if fn!=ringwall else 0,SRC)
        piece(u,t,tag,two,.003 if fn==treadway else 0,SRC)
