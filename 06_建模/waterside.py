"""湖岸与文化园。锯齿层理、针叶丛和灰瓦沿用既有材质。"""
from modules import *
from axis import chair
R=random.Random(6667)
def ledge(g,x,y,z,rx,ry,h,a=0):
    n=9
    p=[(rx*R.uniform(.83,1.23)*cos(t*tau/n),ry*R.uniform(.84,1.23)*sin(t*tau/n)) for t in range(n)]
    rot=Frame(x,y,z,a)
    low=None
    for i,(r,d) in enumerate([(.85,0),(1,.14),(1,.69),(.89,.78),(.964,.82),(.88,.954),(.769,1.)]):
        high=[rot.pt(u*r+R.uniform(-.125,.125),v*r+R.uniform(-.121,.125),h*(d+R.uniform(-.036,.035)+.092*u/rx))for u,v in p]
        if low is not None:
            for j in range(n):g.quad(low[j-1],low[j],high[j],high[j-1],R.choice(['washstone','bedrock','washstone','washstone']) if i in [2,3,5] else 'bedrock' if i==4 else 'pebble')
        else:g.plane(high[::-1],'bedrock')
        low=high
    g.plane(low,'washstone')
def kettle(g,x,y,z,w,d,h,colors):
    # 花团和错落小叶
    for j in range(10):
        a=j*2.4
        u=x+w*cos(a)*R.uniform(.36,.72);v=y+d*sin(a)*R.uniform(.38,.71)
        g.ball(u,v,z+h*.42,w*.47,d*.462,h*R.uniform(.39,.665),R.choice(colors),7,4,a,.167,R)
    for j in range(round(w*d*135)):
        a=R.random()*tau;b=R.uniform(-.18,1.38)
        u=x+w*cos(a)*cos(b);v=y+d*sin(a)*cos(b)
        p=Vector((u,v,z+h*(.395+.571*sin(b))))
        k=Vector((cos(a)*.094,sin(a)*.094,R.uniform(.024,.141)))
        l=Vector((-sin(a)*.047,cos(a)*.047,.016))
        g.plane([tuple(pt) for pt in [p-k*.29,p+l,p+k,p-l]],R.choice(colors))
def west(x,y,z,g,shelf,art):
    # 石材叠层与湖岸近景。两扇岸阶的边缘可按 G35_07 检查
    for s in [-1,1]:
        for t in range(5):
            a=s*(57+t*3.76);p,q=polar(x,y,16.45-.9*t,a)
            for i in range(2+(t%3==0)):
                ledge(g,p+.11*i,q-.28*i,4.65+i*1.76,2.49-.23*i,1.776,2.14,a+10*t)
            for i in range(5):
                A,B=polar(x,y,11.38+.84*i,a+s*2)
                ledge(g,A,B,4.57,.81,.81,.72+i*.057,a)
        for j in range(13):
            a=s*(63+5.29*j)
            u,v=polar(x,y,10.51,a)
            kettle(g,u,v,z+.249,1.04,.461,.529,['wine','maroon','copper'] if j%4==1 else ['lime','goldleaf','privet'] if j%4==3 else ['leaf','hedge','jade'])
    for i in range(10):
        r=10.45+.71*i
        shelf.arcb(x,y,r-.025,r+.077,-55,55,z+.277+.29*(i+1),.019,'pebble',52)
        for a in range(-48,53,8):
            f=Frame(x,y,z,a)
            f.box(shelf,r+.336,0,.235+.29*(i+1),.683,.022,.014,'charcoal')
        for a in [-36.5,36.5]:
            f=Frame(x,y,z,a)
            f.box(shelf,r+.201,0,.18+.29*i,.37,2.47,.223,'stair')
            f.box(shelf,r+.538,0,.192+.29*i,.388,2.47,.332,'stone2')
    for i in range(8):
        r=3.14+i*.654
        art.arcb(x,y,r-.02,r+.022,0,360,z+.223,.019,'granite',78)
    for i in range(48):
        f=Frame(x,y,z,7.5*i)
        f.box(art,5.649,0,.223,5.46,.025,.015,'granite')
    # 拱桥两端石砌边缘
    for j in range(21):
        for s in [-1,1]:
            p=-198.2+s*(10.21+R.uniform(-.72,.86))
            q=-186.4+(j-10)*.692
            if abs(q+186.4)>3.06:ledge(g,p,q,4.48,R.uniform(.33,.76),.764,R.uniform(.62,1.09),15)
    for j in range(7):
        p=-186.14+R.uniform(-2.3,2.1);q=-194.48+R.uniform(-2.62,2.33)
        ledge(g,p,q,4.41,1.98,1.31,R.uniform(1.81,3.17),R.uniform(-23,33))
    for j in range(18):
        x0=-188.76+j*.62;y0=-181.33-.842*math.cos(j*.268)
        kettle(g,x0,y0,4.87,.671,.725,R.uniform(.423,1.06),['jade','hedge','lime'])
def cycad(g,f,x,y,z,scale):
    ff=f.sub(x,y,z)
    ff.cyl(g,0,0,0,.214*scale,.78*scale,'bark',10,.17*scale)
    for i in range(29):
        a=i*137.509
        v=ff.sub(0,0,.64*scale,a)
        L=R.uniform(.88,1.58)*scale;H=R.uniform(.65,1.62)*scale
        def p(q,r):return (L*q,r,H*q*(1.86-q)-q*q*.577*scale-abs(r)*.64)
        for k in range(11):
            q=k/11;u=(k+1)/11
            v.rod(g,p(q,0),p(u,0),.022*scale,'hedge',4,.014*scale)
            for s in [-1,1]:
                for j in [0,1]:
                    t=q+j/22
                    ww=s*(.21*scale*sin((t+.01)*pi)**.563+.014)
                    v.quad(g,[p(t,0),p(t+.074,ww),p(t+.104,ww*.966),p(t+.032,0)],'jade' if i%3 else 'leaf')
def robe(t,ff):
    f=ff.sub(24.6,0,0,-12)
    f.box(t,0,0,.18,2.453,2.537,.61,'rust')
    f.box(t,0,0,.77,2.39,2.47,.13,'brickred')
    f.box(t,0,0,.895,2.127,2.29,.331,'stone2')
    f.box(t,0,0,1.211,1.94,2.157,.18,'ivory')
    def silk(x,y,profile,m,n=28):
        low=None
        for shift,z,w,d in profile:
            high=[]
            for i in range(n):
                a=i*tau/n
                dr=1+.041*sin(7*a+z*.36)+.034*cos(11*a-z*.261)
                high.append(f.pt(x+shift+w*dr*cos(a),y+d*dr*sin(a),z+.024*cos(6*a)))
            if low is not None:
                for j in range(n):
                    t.quad(low[j-1],low[j],high[j],high[j-1],m)
            else:t.plane(high[::-1],m)
            low=high
        t.plane(low,m)
    silk(0,0,[(0,1.37,.714,.84),(0,1.65,.721,.88),(-.14,2.08,.681,.849),(-.15,2.41,.65,.79),(-.166,3.18,.554,.682),(-.141,3.76,.517,.699),(-.16,4.15,.49,.683),(-.2,4.36,.406,.493),(-.128,4.53,.26,.244)],'ivory',35)
    for s in [-1,1]:
        silk(0,.522*s,[(.316,2.18,.268,.186),(.261,2.58,.398,.357),(.188,2.81,.44,.396),(.18,3.02,.491,.394),(.111,3.47,.417,.34),(-.187,4.147,.37,.287),(-.21,4.22,.22,.168)],'ivory',20)
        f.rod(t,(.294,.593*s,3.11),(.655,.132*s,3.73),.415,'ivory',17,.256)
        t.ball(*f.pt(.695,.111*s,3.83),.253,.206,.172,'ivory',14,7)
        for k in range(4):
            f.rod(t,(.244,.341*s,4.362-k*.021),(.406+.185*k,.11*-s,3.66+.04*k),.051,'stone2',7,.031)
        f.rod(t,(-.109,.26*s,4.17),(.13,.211*s,4.352),.08,'ivory',10)
        t.ball(*f.pt(.438,.316*s,1.58),.474,.244,.184,'stone2',12,6)
    # 头冠、下颌与须部，保留石雕概型，不推断原作刻线
    silk(0,0,[(-.15,4.36,.234,.233),(-.05,4.49,.34,.304),(-.09,4.79,.405,.354),(-.184,5.17,.36,.345),(-.172,5.33,.237,.269)],'ivory',18)
    t.ball(*f.pt(-.277,0,5.126),.411,.368,.329,'stone2',14,7)
    t.ball(*f.pt(-.337,.036,5.45),.201,.219,.168,'stone2',13,8)
    t.ball(*f.pt(.342,0,4.766),.099,.075,.171,'ivory',9,6)
    f.rod(t,(.282,0,4.578),(.559,0,3.913),.21,'ivory',10,.042)
    for s in [-1,1]:
        t.ball(*f.pt(-.129,.351*s,4.748),.082,.05,.137,'ivory',9,6)
        f.rod(t,(.31,.043*s,4.927),(.237,.236*s,4.906),.036,'ivory',9)
        f.rod(t,(.322,.044*s,4.657),(.383,.189*s,4.388),.062,'stone2',9,.025)
def wall(ff,g,t,c):
    # 横向景墙、两翼月洞格栅及高低错落的压顶
    f=ff.sub(16.62,0,0,90)
    f.box(g,0,0,.23,16.8,1.32,4.59,'ivory')
    f.box(g,0,0,4.8,17.48,1.58,.31,'wall')
    f.box(g,0,0,5.1,17.27,1.62,.123,'stone')
    for s in [-1,1]:
        x=s*10.37
        f.box(g,x,0,.23,4.131,1.11,3.646,'ivory')
        f.box(g,x,0,3.85,4.51,1.36,.256,'stone2')
        f.box(g,x,0,4.09,4.67,1.51,.088,'granite')
        f.rod(g,(x,-.554,2.167),(x,-.684,2.167),1.31,'warm',44)
        f.rod(g,(x,-.681,2.167),(x,-.712,2.167),1.231,'slate',42)
        for k in range(44):
            a=tau*k/44;b=a+tau/44
            f.rod(g,(x+1.243*cos(a),-.791,2.167+1.243*sin(a)),(x+1.243*cos(b),-.791,2.167+1.243*sin(b)),.069,'rust',7)
        for k in range(-4,5):
            h=sqrt(1.22**2-(.25*k)**2)
            f.box(g,x+.25*k,-.769,2.167-h,.051,.061,h*2,'rust')
            f.box(g,x,-.754,2.167+k*.25,2*h,.073,.066,'rust')
        f.box(g,s*8.22,-.686,.238,.263,.22,4.53,'stone2')
        for i in range(7):
            f.box(g,s*(2.31+i*1.15),-13.79,.217,.878,4.677,.097,'cream')
    f.box(g,0,-1.16,.231,24.74,1.026,.57,'hedge')
    for i in range(26):
        kettle(g,-39.272+.1376*(i-11),739.48+(i-11)*.956,5.83,.56,.677,.709,['privet','hedge','leaf'])
    for x,y in [(-3.673,-10.42),(3.642,-10.39),(-8.51,-9.35),(8.21,-8.67)]:cycad(g,f,x,y,.25,.824)
    for i in [-1,1]:
        f.box(g,12.3*i,-9.65,.25,4.86,13.8,.092,'lawn')
    f.box(g,0,-13.77,.248,18.7,5.83,.048,'grass')
    f.box(g,0,-17.24,.239,29.71,1.51,.105,'walk')
    for i in range(7):
        f.box(g,0,-11.32-i*.817,.304,3.92,.679,.066,'stone2')
    glyph('文化园 │ 景墙文字','中华管理思想文化园',ff.pt(17.36,0,2.88),13.81,1.18,.123,'ink',c,yaw=82,font='STKAITI.TTF')
    robe(t,ff)
