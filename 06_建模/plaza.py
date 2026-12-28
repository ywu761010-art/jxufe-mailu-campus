"""新民广场的细部。早期排序为占位，v13 起按补拍布局。"""
from modules import *
def brickcourt(c,z):
    # 形成有高差的灰色嵌条与红色人字砖，用独立平铺网格便于替换。
    palette.update({'红砖一':'b9806d','红砖二':'c59280','红砖三':'ae7765','红砖四':'ba8677','红砖五':'b28771'})
    ms=['红砖一','红砖二','红砖三','红砖四','红砖五']
    rng1=random.Random(2309)
    trim='stone2'
    if STAGE>=13:
        palette.update(dict(zip(ms,('955d50','ac7667','93594a','a5675a','ad8069'))))
        palette.update({'砖下砂浆13':'483f3e','缝石13':'666463'})
        trim='缝石13'
    m=Mesh()
    if STAGE>=13:m.box(-3.5,298.6,z+.25,53.1,46.7,.019,'砖下砂浆13')
    # 跨过嵌条的部分在石面下，避免砖与石表面共面。
    for i in range(-1,354):
        for j in range(-1,312):
            v=(i+j)%4
            if v%2:continue
            x1=-30.05+i*.15;y1=275.25+j*.15
            x2=x1+(.3 if v==0 else .15);y2=y1+(.15 if v==0 else .3)
            x1=max(-30.05,x1)+.005;y1=max(275.25,y1)+.005
            x2=min(23.05,x2)-.005;y2=min(321.95,y2)-.005
            if x1>=x2 or y1>=y2:continue
            m.quad(*[(x1,y1,z+.272),(x2,y1,z+.272),(x2,y2,z+.272),(x1,y2,z+.272)],rng1.choice(ms))
    for i in range(14):
        m.box(-29.5+i*4.02,298.6,z+.268,.194,46.66,.024,trim)
        if i<12:m.box(-3.51,276.09+i*4.094,z+.268,53.08,.199,.026,trim)
    m.finish('新民 │ 砖地与石嵌条',c,prop={'依据':('F008 F009，'if STAGE>=13 else'')+'C10_06、C11_10 与 C12_01。砖的长宽与分格按图估计。'})
def zodiac(c,z):
    # 东侧分两组，主轴留空。不将顺序及材质当作现场事实。
    for k,name in enumerate('鼠牛虎兔龙蛇马羊猴鸡狗猪'):
        x=16.84+1.07*cos(k%6*.44+.07);y=298.6+(-1 if k<6 else 1)*(6.83+2.698*(k%6))
        m=Mesh();z0=z+.265
        m.box(x,y,z0,1.59,1.62,.16,'stone')
        m.box(x,y,z0+.16,1.31,1.33,.5,'granite')
        m.box(x,y,z0+.66,1.4,1.43,.085,'stone2')
        m.box(x-.665,y,z0+.29,.038,.52,.2,'bronze')
        r=[.83,1.1,1.02,.9,1.04,.84,1.11,.95,.87,.93,.91,1.03][k]
        mat0='bronze'
        zz=z0+1.245
        def ball(dx,dy,dz,a,b,c):m.ball(x+dx*r,y+dy*r,zz+dz*r,a*r,b*r,c*r,mat0,9,6,.15,.087,smooth=False)
        def taper(p,q,t,v):m.rod((x+p[0]*r,y+p[1]*r,zz+p[2]*r),(x+q[0]*r,y+q[1]*r,zz+q[2]*r),t*r,mat0,7,v*r)
        if k in [4,5]:
            for a in range(14):
                f=a*42;v=f+42
                def spiral(b):return (.45*cos(radians(b)),.34*sin(radians(b)),b*.00174-.315)
                taper(spiral(f),spiral(v),.16,.146)
            ball(-.31,-.18,.79,.29,.22,.21)
            if k==4:
                for s in (-1,1):taper((-.29,.129*s-.18,.88),(-.12,.18*s-.18,1.24),.071,.014)
        else:
            h=.55 if k not in [3,6,9] else .78
            ball(.062,0,0,.48,.335,.387)
            for s in (-1,1):
                for t in (-1,1):taper((t*.295,s*.19,-.03),(t*.314,s*.226,-.52/r),.106,.071)
            taper((-.23,0,.05),(-.35,0,h),.198,.224)
            ball(-.35,0,h,.251,.251,.258)
            if k!=9:
                ball(-.553,0,h-.07,.17,.178,.147)
                for s in (-1,1):
                    length=.43 if k==3 else .175 if k==0 else .27
                    spread=.38 if k in [1,7] else .17
                    taper((-.31,.13*s,h+.15),(-.227,spread*s,h+length+.095),.079,.062 if k==0 else .009)
            else:
                taper((-.52,0,h),(-.78,0,h-.029),.088,.014)
                for s in range(3):ball(-.206-.106*s,0,h+.24,.082,.051,.083)
            if k in [0,2,8,9,10]:taper((.43,0,.017),(.629,.14,.546 if k!=9 else .91),.081 if k!=9 else .141,.044)
            if k==6:taper((.431,.02,.16),(.63,.093,-.379),.102,.074)
        m.finish('新民 │ 生肖占位 %02d · %s'%(k+1,name),c,prop={'证据':'C11 给出东西侧关系。造型、材质、数量分配与顺序仅作示意，替换时逐尊修改。'})
def add(c,z):
    brickcourt(c,z)
    if STAGE>=7:
        if STAGE>=13:from statues13 import zodiac_arc
        elif STAGE>=11:from carvings11 import zodiac_arc
        else:from zodiac7 import zodiac_arc
        zodiac_arc(c,z)
    else:zodiac(c,z)
    p=Mesh();rng1=random.Random(2097)
    palette.update({'花瓣':'b91d56','青花纹':'326eab','叶竹':'819e4b'})
    if STAGE<11:flowerpots(p,c,z)
    bamboo(c,z,rng1)
def flowerpots(p,c,z):
    # 盆花沿水池压顶排列。C09_07 早于街巷更新。
    p.arcb(-16,298.5,5.99,6.58,0,360,z+.78,.126,'granite',80)
    for i in range(32):
        x,y=polar(-16,298.5,6.31,i*11.25)
        p.cylinder(x,y,z+.91,.113,.237,'porcelain',12,.177)
        for t in range(2):p.cylinder(x,y,z+.955+t*.126,.135+.034*t,.033,'青花纹',12,.143+.034*t)
        p.cylinder(x,y,z+1.119,.19,.061,'porcelain',12)
        p.ball(x,y,z+1.219,.208,.202,.16,'leaf',8,5,.2,.21)
        for k in range(4):
            u,v=polar(x,y,.13,k*90+11*i)
            p.ball(u,v,z+1.43+.06*(k%2),.114,.117,.125,'花瓣' if i%3 else 'pink',6,4,.19,.21)
    for a in (45,135,225,315):
        x,y=polar(-16,298.5,6.97,a)
        p.box(x,y,z+.265,1.16,1.16,.64,'granite',a)
        p.ball(x,y,z+1.22,.31,.31,.31,'led',14,9)
    p.finish('新民 │ 池缘、青花盆与球灯',c,prop={'依据':'C09_07 及 P21_10。花盆间距和花色为示意。'})
def bamboo(c,z,rng1):
    m=Mesh()
    for left in [-150,-94]:
        for a in range(61):
            x=left+48*rng1.random();y=320.92+rng1.uniform(-.36,.36);h=rng1.uniform(1.52,3.3)
            m.cylinder(x,y,z+.07,.028,h,'lime',5,.013)
            for w in range(6):
                u,v=polar(x,y,rng1.uniform(.12,.27),w*136)
                t=z+h*(.5+w*.087)
                m.rod((x,y,t),(u,v,t+.22),.024,'叶竹',4,.012)
                m.ball(u,v,t+.24,.092,.115,.193,'叶竹' if a%2 else 'leaf',5,3,.32,.32,smooth=False)
    m.finish('新民 │ 沿街北侧竹带',c,prop={'依据':'C09_09 改造前照片，保留情况待核。'})

