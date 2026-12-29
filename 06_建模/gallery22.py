"""萃庐东侧。弧廊下层双开间取自 P20_15 中段，北段内侧取自 P22_30。"""
from fieldtools15 import *
from math import radians,cos,sin,ceil
from courts22 import mass
from facade9 import disc
from cui19 import O,R, TOWER
import math
from math import atan2, degrees, sqrt
import random
SRC='P20_15 P22_30 H01_01 F073 F074 I01'
CENTER=.99
STEP=4.024
FLOOR=8.031
LAWN=(-222.,-57.)
def frontage(u):
    g,w,t,v,d,m=Mesh(),Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    l=TOWER[1];r=37.587;inner=50.955;outer=55.722
    # 上下叠梁共用弧心，首层留空。中柱只在入口轴设置一根，敞口两翼为加深的白色壁柱。
    for z,ri,ro,h,s,top in [(11.792,50.839,55.89,.522,'white22','beam22'),(12.286,51.025,55.622,.238,'beam22','cuiU19'),
            (15.422,50.913,55.834,.248,'white22','beam22'),(15.655,50.964,55.776,.293,'white22','cuiBlue19')]:
        g.arcb(*O,ri,ro,l,r,z,h,s,114,top)
    # 正面白色的弧形压顶比庭院面高。内侧看得见蓝盖。
    g.arcb(*O,55.223,55.885,l,r,15.647,2.034,'white22',112,'cuiW19')
    g.arcb(*O,55.159,55.927,l,r,17.673,.091,'cuiW19',112,'frame22')
    g.arcb(*O,50.817,51.314,l,r,15.632,.539,'white22',112,'frame22')
    g.arcb(*O,50.768,51.412,l,r,16.163,.081,'white22',112,'frame22')
    for ar in [*range(-9,-2),*range(3,9)]:
        t.arcb(*O,55.886,55.895,CENTER+ar*STEP-.008,CENTER+ar*STEP+.012,15.924,1.719,'cuiU19',1)
    # 正面折框与内侧折框各自贴合圆周，窗内与窗外保留两层独立立面。
    cuts=[l]+[CENTER+i*STEP for i in range(-9,10)]+[r]
    for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
        j=i-10
        if b-a<.03:continue
        for insideFace in (0,1):
            rr=51.049 if insideFace else 55.57
            sign=-1 if insideFace else 1
            dark= 'tint22' if insideFace else 'glCool22'
            masked=(j in (-8,-5,-2,1,2,5,8)) if not insideFace else (j in (-9,-5,-4,0,4,6,8))
            def arc(layer,x1,x2,z,height,dx,thickness,color,segments=4):
                radius=rr+sign*dx
                layer.arcb(*O,radius-thickness/2,radius+thickness/2,x1,x2,z,height,color,segments)
            h0=14.91 if masked else 12.571
            if masked:
                arc(w,a,b,12.482,2.458,.134,.251,'cuiW19' if insideFace else 'white22')
                arc(d,a,b,12.462,.052,.13,.279,'beam22')
                for q in range(1,4):
                    theta=a+q*(b-a)/4
                    f=Frame(*polar(*O,rr+sign*.264,theta),0,theta)
                    f.box(d,0,0,12.537,.012,.011,2.358,'haze22')
            else:arc(w,a,b,12.468,.143,.067,.186,'cuiW19')
            for k in range(3):
                s=a+k*(b-a)/3;e=a+(k+1)*(b-a)/3
                tone=('glass22','glassN22','glass22','tint22')[(k+i)%4] if insideFace else ('glassN22','glass22','glDark22','glCool22')[(i//2)%4]
                arc(v,s,e,h0,15.457-h0,0,.066,dark if masked else tone,3)
                ft=Frame(*polar(*O,rr+sign*.054,s),0,s)
                ft.box(t,0,0,h0,.084,.034,15.48-h0,'frame22')
            for z in ([h0,15.428] if masked else [h0,13.553,14.578,15.422]):
                arc(t,a,b,z,.046,.055,.113,'frame22',8)
        for rr in (51.012,55.747):
            F=Frame(*polar(*O,rr,a),0,a)
            F.box(g,0,0,12.269,.425,.374,3.455,'white22')
        if abs(j)==2:
            f=Frame(*polar(*O,53.357,a),0,a)
            f.box(g,0,j*.198,7.617,5.087,.974,4.301,'white22')
            for col in (-2.547,2.547):
                f.box(d,col,j*.198,8.014,.087,1.021,.265,'cuiO19')
                for k in range(1,5):f.box(d,col,j*.198,8.161+k*.688,.046,.984,.015,'beam22')
        elif j==0:
            f=Frame(*polar(*O,55.395,a),0,a)
            f.box(g,0,0,7.75,.604,.457,4.08,'white22')
            f.box(d,0,0,7.873,.721,.55,.423,'stoneC22')
            for k in range(1,6):f.box(d,0,0,8.144+.586*k,.615,.466,.01,'haze22')
            m.box(*polar(*O,53.31,a),11.355,5.07,.354,.511,'white22',a)
        elif abs(j)>2:
            for rr in (51.231,55.426):
                if 21.65<a<26.9 and rr<52:continue
                f=Frame(*polar(*O,rr,a),0,a)
                f.box(g,0,0,7.53,.441,.457,4.411,'white22')
                f.box(d,0,0,7.82,.504,.514,.496,'stoneC22')
        if j not in (-1,1):
            m.box(*polar(*O,53.322,a),11.572,4.902,.385,.317,'white22',a)
        if abs(j)<=2:
            f=Frame(*polar(*O,53.443,(a+b)/2),0,(a+b)/2)
            disc(d,f,0,0,11.783,.146)
    # 两处矮墙、灰砖通路和入口内外的排水。东侧接原园路，两侧避开乔木。
    slab(w,Frame(0,0,0),-184.001,-56.066,26.812,14.438,FLOOR,'step15',.402)
    tile(d,Frame(0,0,0),-184.001,-56.066,26.763,14.412,FLOOR+.002,29,17,'tile15',.012)
    # 入口东侧收至敬业大道的人行缘，路肩与铺地之间渐变，不伸入车道。
    for j in range(17):
        y=-63.276+j*14.419/17
        for i in range(3):
            a=-170.645+i*.716;e=a+.708
            def level(x):return 8.031-.125*(x+170.645)/2.142
            w.quad((a,y,level(a)),(e,y,level(e)),(e,y+.841,level(e)),(a,y+.841,level(a)),'step15' if j%3 else 'aGray22')
    for x in (-181.141,-186.422):
        m.box(x,-56.11,FLOOR+.003,.217,14.381,.011,'paveInk22')
        for j in range(149):m.box(x,-63.23+j*.096,FLOOR+.012,.232,.027,.012,'stoneC22')
    for s in (-1,1):
        yy=-56.099+s*7.643
        w.box(-179.62,yy,7.707,3.398,.567,.594,'paveSide22',0,'aGray22')
        for j in range(4):d.box(-179.62,yy,7.861+.121*j,3.411,.586,.014,'stoneC22')
        z=7.9
        mass(m,-179.66,yy+s*1.26,z,3.445,2.154,1.162,'hedge22',4)
        w.box(-176.96,yy-.024*s,7.61,1.934,.328,.576,'cuiB19',0,'aGray22')
    for obj,label,b in [(g,'架空双跨、窄中柱与双侧壁柱',.008),(w,'开间实板、双侧矮墙和外铺地',.003),
                           (v,'外侧与庭侧的窗带和高窗',0),(t,'分扇与压顶接缝',0),(d,'线脚、墙砖、底部照明和地缝',0),(m,'柱顶、两侧绿篱和排水',0)]:
        piece(u,obj,'东向环廊',label,b,SRC,'东侧双开间以 P20_15 中段为主。白面板和高窗组合参考 P22_30，窗数、层高和柱距未量。')
    landings(u)
def landings(u):
    g,d,t,v=Mesh(),Mesh(),Mesh(),Mesh()
    # 从入口隔着院子能见到两跑上升的外梯。以院心偏北为轴，实际进深待核。
    f=Frame(-253.766,-56.181,FLOOR,90)
    f.box(g,0,.853,-.243,8.781,2.828,10.555,'tower10')
    # 从通口下方看到的暗底横带和白廊柱接到两跑阶梯的上平台。
    for side in (-1,1):
        f.box(g,8.112*side,.624,-.21,8.042,2.197,11.488,'tower10')
        for j in range(3):
            for k in (0,1):
                a=side*(6.089+k*4.069)
                glazing(v,f,a,-.524,.218+3.817*j,3.732,3.104,'glCool22',4,2,'frame22',.05)
                if j:
                    f.box(g,a,-1.302,j*3.817-.209,4.094,1.77,.334,'white22')
                    for h in range(4):f.box(t,a,-2.121,j*3.817+.297+h*.239,4.125,.042,.048,'frame22')
            for xx in [4.059,8.134,12.138]:
                f.box(t,xx*side,-2.103,3.817*j+.027,.311,.384,3.864,'white22')
    f.box(g,0,-1.154,11.325,24.972,2.656,.512,'white22','aGray22')
    for j in range(3):
        glazing(v,f,0,-.665,.127+3.282*j,8.417,3.142,'tint22',8,3,'white22',.077)
    for z in (.04,3.847,7.706):
        f.box(g,0,-.914,z-.299,8.169 if z>4 else 4.188,2.731,.311,'white22','pav22')
    for s in [-1,1]:
        for i in range(22):
            x=s*(8.367-i*.296)
            f.box(g,x,-1.038,-.124,.303,2.327,.132+(i+1)*.174,'pav22','aGray22')
        for y in (-2.143,.069):
            a=(s*8.508,y,.037);b=(s*2.,y,3.871)
            f.beam(g,a,b,.209,.471,'white22')
            f.beam(t,(a[0],y,.899),(b[0],y,4.712),.086,.097,'cap10')
            for p in range(11):
                f.box(t,s*(8.471-p*.642),y,.15+p*.378,.046,.046,.777,'frame22')
    # 东北角浅色矩形立框，接北翼与弧形天桥。
    f=Frame(-197.55,-31.2,FLOOR,25.2)
    f.box(g,0,1.112,-.207,6.777,5.48,11.601,'cui19','cuiB19')
    for i in range(3):
        z=.158+i*3.76
        glazing(v,f,0,-1.706,z,6.659,3.344,'glassN22',6,3,'frame22',.056)
        f.box(g,0,-1.747,z+3.341,6.984,.493,.292,'white22')
        for x in (-3.329,0,3.329):f.box(t,x,-1.855,z,.196,.536,3.597,'white22')
    for z in (3.795,7.555,11.325):
        f.box(g,-4.347,-1.87,z,2.14,4.014,.415,'white22')
    for x in (-5.275,-3.482):f.box(t,x,-3.803,.081,.216,.249,11.556,'white22')
    for a,n,b in [(g,'院内折梯、平台和东北连接体',.008),(v,'内庭浮窗与东北蓝玻璃',0),(t,'转接白框和梯栏',.003)]:
        piece(u,a,'内庭两端',n,b,SRC,'两跑斜边、远廊和东北角框架依据历史照片。遮挡面和连接形式暂估。')
def frond(g,x,y,z,size,seed):
    rnd=random.Random(seed)
    f=Frame(x,y,z)
    f.cyl(g,0,0,-.019,.14*size,.523*size,'trunk15',9,.184*size)
    for k in range(26):
        F=f.sub(0,0,.484*size,k*137.51)
        L=size*rnd.uniform(.672,1.46);H=size*rnd.uniform(.711,1.466)
        for j in range(6):
            a=j/6;b=(j+1)/6
            def p(q,v):return (q*L,v*size*(.014+sin(q*pi)**.6)*.126,H*q*(1.954-q)-q*q*.682*size-abs(v)*.039)
            for sign in (-1,1):
                F.quad(g,[p(a,0),p(min(1.,a+.04),sign),p(b,sign),p(b,0)],['fol22','gpal22','hedge22','ball15'][(k+(sign>0))%4])
def cycad(g,x,y,z,h,seed):
    """P22_30 左边弧形植坛。羽状复叶与弧形叶轴，仅供外形辨认。"""
    rnd=random.Random(10791+seed)
    f=Frame(x,y,z)
    f.cyl(g,0,0,0,.117*h,.454*h,'trunk15',9,.166*h)
    for k in range(32):
        F=f.sub(0,0,(.357+.0031*k)*h,k*137.508)
        q=k/31
        length=h*rnd.uniform(.668,.92)*(1.178-.64*q)
        height=h*(.14+.801*q)*rnd.uniform(.863,1.05)
        curve=(.88-.362*q)*h
        def cord(s,u=0):return (s*length,u,height*s+curve*s*(1-s))
        color=['688329','7b8c25','9c9f36','a2a935','748832','465b23'][rnd.randrange(6)]
        shade=['5a7425','7c962a','7d992e','809439','6c7f24','55622a'][rnd.randrange(6)]
        for j in range(6):F.rod(g,cord(j/6),cord((j+1)/6),.014*h*(1-j*.118),shade,4,.011*h*(1-j*.125))
        for j in range(19):
            t=.08+.04475*j
            xx,yy,zz=cord(t)
            q0=sin(t*pi)**.723
            for side in [-1,1]:
                h1=side*h*.108*q0
                e=xx+.121*h*q0
                ez=zz+(.049+.064*q-.071*t)*h
                F.quad(g,[(xx,0,zz),(e,h1,ez),(e+.032*h,h1*.946,ez+.003),(xx+.023*h,0,zz+.014*h)],color if (side+k+j)%4 else shade)
def yard(u):
    g,t,b,s,l=Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    z=8.057
    # 环路按相邻建筑的旧坐标接回。径向缝在近处可见，八个分区的圆心固定。
    g.cylinder(*LAWN,7.739,25.523,z-7.739,'stoneC22',146,top='pav22')
    for ri,ro,m,delta in ((.023,5.786,'lawn',.101),(5.79,7.677,'white22',.018),(7.681,9.788,'flat22',.021),(9.8,18.641,'gpal22',.079),
                         (18.658,18.848,'edge22',.167),(18.85,19.152,'paveInk22',.018),(19.158,25.44,'flat22',.011)):
        g.arcb(*LAWN,ri,ro,0,360,z-.059,.059+delta,m,141)
    for j in range(24):
        a=15*j
        g.arcb(*LAWN,4.717,5.785,a+.034,a+14.956,z+.104,.149,'hedge22',6,'ball15')
        for rr in (7.658,9.741):t.arcb(*LAWN,rr-.032,rr+.03,a,a+15.02,z+.021,.008,'aJoint22',7)
        if j%3!=1:
            x,y=polar(*LAWN,5.223,a+8)
            s.ball(x,y,z+.397,.76,.68,.417,'hedge22',8,5,noise=.11,smooth=False)
    for j in range(8):
        angle=j*45
        f=Frame(*LAWN,z,angle);phi=angle+22.5
        # 八条径的近端在内圈，留出中央草坪。
        f.box(g,14.226,0,.032,10.426,2.436,.104,'cuiU19','aGray22')
        for sx in [-1,1]:f.box(t,14.226,sx*1.229,.078,10.546,.149,.105,'stoneC22','haze22')
        tile(t,f,14.274,0,10.311,2.311,.138,13,3,'aJoint22',.016)
        for ri,ro in [(10.657,11.344),(17.078,18.428)]:
            bend=degrees(math.asin(1.371/ri))
            g.arcb(*LAWN,ri,ro,angle+bend,angle+45-bend,z+.057,.428,'fol22',14,'hedge22')
        for theta in (angle+7.8,angle+36.75):
            F=Frame(*LAWN,z,theta)
            for k in range(5):
                s.ball(*F.pt(11.723+k*1.26,0,.473),.76,.726,.463,'ball15'if k%3 else'hedge22',7,5,noise=.145,smooth=False)
        for k in (-1,1):
            x,y=polar(*LAWN,16.63,phi+6.435*k)
            frond(s,x,y,z+.135,1.094 if j==0 or j==7 else .824,j*2+k)
        for k in range(13):
            x,y=polar(*LAWN,17.838,angle+5.175+2.895*k)
            s.ball(x,y,z+.506,.639,.529,.349,'hedge22'if k%3 else 'ball15',7,4,noise=.104,smooth=False)
    rnd=random.Random(20261228)
    # 灰石环形路。砖分纵缝，外侧约 1/4 圈为院内照片中断续出现的红棕色地面。
    for k in range(8):
        ri=19.154+.781*k
        ro=ri+.774
        n=130+6*k
        for j in range(n):
            a=(j+(k%2)*.5)*360/n;b0=a+360/n-.032
            tint=rnd.choice(('97928e','a19996','9c9694','a69d99','999392'))
            t.quad((*polar(*LAWN,ri,a),z+.017),(*polar(*LAWN,ro,a),z+.017),
                   (*polar(*LAWN,ro,b0),z+.017),(*polar(*LAWN,ri,b0),z+.017),tint)
    for j in range(471):
        a=j*(360/471)
        t.box(*polar(*LAWN,19.009,a),z+.019,.321,.136,.014,'aJoint22',a)
        t.box(*polar(*LAWN,19.009,a),z+.031,.229,.033,.004,'paveInk22',a)
    for a in (-10.266,10.266):
        # 入口到圆庭之间的开口不布泊位。
        f=Frame(*LAWN,z,a)
        f.box(t,24.376,0,.019,2.213,.109,.021,'haze22')
    for side in (1,-1):
        for j in (range(2) if side>0 else range(4)):
            a,b0=side*(12.508+j*5.067),side*(17.575+j*5.067)
            g.arcb(*LAWN,24.413,29.228,a,b0,z-.321,.349,'paveSide22',6,'906e6a')
            t.arcb(*LAWN,24.413,24.513,a,b0,z+.028,.014,'light22',5)
            f=Frame(*LAWN,z,a)
            f.box(t,26.809,0,.028,4.748,.085,.011,'light22')
            t.arcb(*LAWN,29.15,29.434,a,b0,z-.084,.254,'aGray22',5)
            for r in range(5):
                t.arcb(*LAWN,24.624+r*.956,24.631+r*.956,a,b0,z+.032,.007,'paveSide22',4)
            if j==1:
                X,Y=polar(*LAWN,27.922,a)
                t.box(X,Y,z+.034,.979,.975,.042,'light22',a,'earth')
                s.cylinder(X,Y,z+.043,.038,1.88,'trunk15',7,.016)
                for k in range(4):
                    u0,v0=polar(X,Y,.287,k*96.331)
                    s.rod((X,Y,z+.913),(u0,v0,z+1.397+.161*k),.015,'trunk15',5)
                    s.ball(u0,v0,z+1.575+.139*k,.263,.286,.362,'ball15',7,4,noise=.145,smooth=False)
        t.box(*polar(*LAWN,26.801,b0),z+.026,4.781,.088,.018,'light22',b0)
    # 右方草坡上的台阶。两侧草坡在同一座地坪抬到架空层。
    theta=26.506
    f=Frame(*LAWN,z,theta)
    rise=.151
    slab(b,f,27.627,0,5.909,4.33,.023,'aGray22',.425)
    tile(t,f,27.627,0,5.891,4.316,.027,7,8,'edge22')
    for j in range(9):
        x=30.624+j*.363
        f.box(b,x,0,-.238, .374,4.013,.264+rise*(j+1),'aGray22','light22')
        f.box(t,x-.176,0,.024+rise*(j+1), .037,4.032,.011,'edge22')
    slab(b,f,35.24,0,3.095,4.128,1.387,'flat22',1.697)
    tile(t,f,35.24,0,3.079,4.101,1.39,6,7,'pav22',.02)
    for y in (-2.129,2.129):
        f.beam(l,(30.454,y,.276),(33.722,y,1.661),.264,.357,'aGray22')
        f.box(l,35.247,y,1.327,3.09,.259,.343,'aGray22')
    # 院内靠环路的一排棕榈状植株和细杆路灯见 P22_30。位置根据台阶与转角的相对位置估计。
    if STAGE>=23:
        for n,(a,h,r0)in enumerate([(-10.67,1.906,17.654),(13.868,1.764,17.613),(20.82,1.406,17.916),(28.385,1.148,17.594),(35.614,.881,17.754)]):
            cycad(s,*polar(*LAWN,r0,a),z+.347,h,311+n)
    else:
        for n,(theta,size) in enumerate([(15.611,1.245),(19.88,1.664),(27.681,1.137),(33.429,.812)]):
            frond(s,*polar(*LAWN,17.937,theta),z+.216,size,311+n)
    for theta in (21.872,32.95):
        x,y=polar(*LAWN,30.996,theta)
        f=Frame(x,y,z+.241,theta+90)
        f.cyl(l,0,0,-.48,.141,.587,'aJoint22',9)
        f.cyl(l,0,0,.052,.074,4.791,'paveInk22',9,.052)
        for sg in (-1,1):
            f.beam(l,(0,0,4.584),(.895*sg,0,4.924),.068,.069,'aJoint22')
            f.box(l,.913*sg,0,4.879,.641,.263,.078,'aJoint22')
            f.box(l,.913*sg,0,4.846,.553,.213,.035,'light22')
    # 在阶前和草坡底边之间连续铺垫层，避免环道以外出现裸缝。
    for a,b0 in ((11.98,40.79),(-40.49,-12.07)):
        g.arcb(*LAWN,24.437,30.586,a,b0,z-.51,.517,'aGray22',28,'edge22')
    for a,b0 in [(14.24,22.671),(30.34,40.72),(-40.415,-15.939)]:
        for j in range(14):
            p=a+(b0-a)*j/14;q=a+(b0-a)*(j+1)/14
            top=1.48 if a>0 else .961
            arcpoint=lambda r,theta,h:(*polar(*LAWN,r,theta),z+h)
            b.quad(arcpoint(29.37,p,.013),arcpoint(36.717,p,top),arcpoint(36.717,q,top),arcpoint(29.37,q,.013),'gpal22')
            b.quad(arcpoint(29.37,p,.013),arcpoint(29.37,q,.013),arcpoint(29.37,q,-.353),arcpoint(29.37,p,-.353),'hedge22')
            b.quad(arcpoint(36.717,p,top),arcpoint(36.717,p,-.353),arcpoint(36.717,q,-.353),arcpoint(36.717,q,top),'hedge22')
            if j in (0,13):
                end=p if not j else q
                b.quad(arcpoint(29.37,end,.013),arcpoint(36.717,end,top),arcpoint(36.717,end,-.343),arcpoint(29.37,end,-.343),'hedge22')
            if j%2:
                rr=31.364 if j%3 else 33.348
                s.ball(*polar(*LAWN,rr,p),z+.14+(rr-29.36)*top/7.35,1.018,1.013,.817,'ball15' if j%3 else 'hedge22',12,7,noise=.079,smooth=False)
    # 演艺厅前折接。宽度为通路外观示意。
    slab(l,Frame(-249.972,-56.987,0),0,0,6.822,16.521,z+.007,'flat22',.416)
    for obj,label,bev in [(g,'内外双圈、八条步径与分区草地',.004),(t,'泄水缝、踏面边线与棕砖分格',0),
        (s,'低篱、球灌与苏铁状植栽',0),(b,'东北步阶与弧形绿坡',.001),(l,'压边、转角与院西接坪',.007)]:
        piece(u,obj,'圆庭',label,bev,SRC,'绿地和环形路缘按航拍估形。东北台阶、草坡、棕色车位参考 P22_30，实际数量、种植和铺地限制未核。')
def graywall(f,w,h,n,g,t):
    # P22_30 画面左边为灰色贴面、成组窗及少量青蓝色外挑小檐。
    # 遮挡部分仍保留北翼原有层高，逐层开间是推测。
    f.box(g,0,-.021,0,w,.16,h+.514,'9e9d97')
    count=18;step=w/count
    for i in range(count):
        x=-w*.5+step*(i+.5)
        if i%3==0:f.box(t,x-step*.5,-.132,.177,.089,.106,h+.271,'cuiW19')
        for k in range(n):
            if k==0 and abs(x)<4.16:continue
            z=k*h/n
            glazing(t,f,x,-.175,z+1.095,2.78,1.82,'huiwin19',4,2,'frame22',.064)
            f.box(g,x,-.223,z+.973,2.891,.381,.093,'white22')
            f.box(t,x,-.144,z+.089,step,.074,.052,'cuiB19')
            if (i+2*k)%4==1:
                f.box(g,x-step*.392,-.438,z+1.873,1.011,.707,.165,'42aab7')
                f.box(t,x-step*.392,-.32,z+1.293,.834,.541,.528,'cuiW19')
                for j in range(4):f.box(t,x-step*.392,-.599,z+1.338+.116*j,.636,.041,.021,'beam22')
    f.box(g,0,-.1,h+.35,w+.08,.338,.236,'cuiB19')
