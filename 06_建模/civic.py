"""麦庐园学生活动中心及礼堂。I01、H01_01 屋面，M03_02 大活入口。"""
from modules import *
from axis import light,chair,bed
def halls(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);n=b.n;h=b.h
    if b.form=='opengallery':
        side=1 if x>-124 else -1
        # 外廊单独落柱，顶上蓝色窄条，尽端与北楼相接
        for i in range(11):
            yy=d*i/10-d/2
            for s in [-1,1]:
                f.box(g,s*(w*.5-.33),yy,.12,.46,.52,h+.15,'ivory')
        for j in range(n):
            f.box(g,0,0,h*j/n,w+.04,d,.31,'stone2','pave')
            for s in [-1,1]:
                ff=f.sub(w*.5*s,0,h*j/n,90*s)
                ff.box(g,0,0,.23,d,.29,.51,'ivory')
                railing(t,ff,0,0,.73,d-.35,.7,'silver',1.67,4)
        f.box(g,0,0,h,w+.14,d,.49,'ivory','roof')
        f.box(r,side*.27,0,h+.54,w+.39,d,.202,'metalBlue')
        for j in range(30):
            f.box(r,0,j*d/30-d/2,h+.72,w+.45,.047,.086,'seam')
        f.box(r,side*w*.56,0,h+.26,.27,d,.52,'metal')
    elif b.form=='passhall':
        for j in range(3):
            f.box(g,0,0,.1+j*4.45,w,d,.33,'ivory','stone')
            if j<2 and (STAGE<9 or j>0):
                for y2 in [-d*.5+.16,d*.5-.16]:railing(t,f,0,y2,j*4.45+.42,w,1.19,'metal',1.61,4)
        for j in range(10):
            for s in [-1,1]:f.box(g,w*(j/9-.5),s*(d*.5-.26),.08,.55,.58,h,'limestone')
        f.box(g,0,0,h-.32,w,d,.53,'slate','roof')
        for s in [-1,1]:
            tf=f.sub(s*15.51,0)
            tf.box(g,0,0,0,6.9,6.94,h,'granite','roof')
            panelgrid(t,tf,0,-3.54,.71,5.73,h-1.5,4,6,'sky')
    elif b.form=='dayroof':
        f.box(r,0,0,0,w,d,.21,'glass4')
        for j in range(11):f.box(r,(j*.1-.5)*w,0,.18,.11,d,.25,'silver')
        for j in range(16):f.box(r,0,(j/15-.5)*d,.19,w,.092,.13,'silver')
        for s in [-1,1]:
            for j in range(5):
                yy=(j/4-.5)*d
                f.cyl(g,s*6.84,yy,-12.1,.19,12.2,'metal',10)
                f.beam(t,(6.84*s,yy,-2.3),(4.89*s,yy,0),.11,.17,'steel')
                f.beam(t,(6.84*s,yy,-2.3),(6.84*s,yy-1.28,0),.1,.14,'steel')
        f.box(t,0,0,-12.051,w+16.7,d+2,.18,'pave')
        for s in [-1,1]:
            for j in range(3):
                xx,yy=f.xy(s*11.48,(j-1)*9.5)
                bed(t,xx,yy,z-11.88,3.8,7.85,.72,'hedge')
                chair(t,xx-s*2.35,yy,z-11.87,-s*90)
    elif b.form=='foyer':
        f.box(g,0,0,.14,w,d,h,'wall','roof')
        for i,(fr,L) in enumerate(front(x,y,w,d,a,z)):
            panelgrid(t,fr,0,-.12,.29,L-.81,h-.78,round(L/1.84),5,'dark',1,'silver',.093)
            for i0 in range(0,int(L/4.6)+1):fr.box(g,-L*.49+i0*4.51,-.44,.2,.53,1.06,h,'ivory')
            fr.box(g,0,-.43,4.67,L+.7,.86,.61,'ivory')
        ff=f.sub(0,d/2,0,180)
        porch(t,ff,17,.12,'glass',3.14,4.63,'warm')
        glyph('S4.02 │ 大礼堂','大礼堂',ff.pt(0,-3.53,5.37),6.04,.91,.08,'gold',*unitgroup(u),yaw=180,font='STKAITI.TTF')
    elif b.form=='oculus':
        # 空心板逐边连向对应椭圆内缘
        palette['廊顶']='63565a';palette['廊底']='95877b'
        def rad(q):
            a=radians(q);rr=min(w/2/max(abs(cos(a)),1e-7),d/2/max(abs(sin(a)),1e-7))
            return (rr*cos(a),rr*sin(a)),(8.39*cos(a),4.41*sin(a))
        ca=degrees(atan2(d,w)); angles=sorted(set([i*3 for i in range(121)]+[ca,180-ca,180+ca,360-ca]))
        for u0,u1 in zip(angles,angles[1:]):
            p,e=rad(u0);q,k=rad(u1);z0=0;z1=h
            f.quad(r,[(*p,z1),(*q,z1),(*k,z1),(*e,z1)],'廊顶')
            f.quad(r,[(*p,z0),(*e,z0),(*k,z0),(*q,z0)],'廊底')
            f.quad(g,[(*p,0),(*q,0),(*q,h),(*p,h)],'stone2')
            f.quad(g,[(*k,0),(*e,0),(*e,h),(*k,h)],'granite')
            f.beam(t,(*e,h),(*k,h),.24,.23,'silver')
            if u0%15==0:f.beam(t,(*p,0),(*e,0),.18,.26,'steel')
        for s in [-1,1]:
            ff=f.sub(s*w/2,0,-11.97,90*s)
            for j in [-1,1]:
                ff.box(g,j*13.93,1.1,.02,7.21,3.34,11.98,'granite')
                for m in range(6):ff.box(t,j*13.93,-.576,1.99*m,7.19,.065,.042,'joint')
            for i in range(6):
                yy=-d/2+3.76+i*(d-7.52)/5
                ff.cyl(g,yy,3.13,.15,.41,12.1,'wall',16)
                ff.beam(t,(yy,3.13,9.92),(yy,1.05,11.91),.24,.29,'metal')
            # 入场方向依据校图与穿堂位置估计
            ff.box(g,0,4.61,.12,d-2.79,9.7,.19,'pave')
            ff.box(g,0,-.39,11.86,d+.17,.78,.51,'metal')
            for i in range(15):
                ff.box(t,0,(i+.5)*.74,11.84,d-.24,.087,.12,'steel')
            for i0 in (-1,1):
                ff.box(t,9.83*i0,1.14,.27,.32,.41,11.54,'metal')
                ff.box(t,9.83*i0,1.14,11.63,.32,1.43,.28,'metal')
            if s>0:
                for j,ch in enumerate('大学生活动中心'):
                    glyph('S4.01 │ ' +ch,ch,ff.pt(-13.93,-.64,9.95-j*1.18),.96,.96,.07,'gold',*unitgroup(units['S4.01']),yaw=90,font='STKAITI.TTF')
                # 朝内的门厅框
                panelgrid(t,ff,-2.15,6.83,.32,12.4,11.23,9,6,'sky',4,'silver',.116)
                panelgrid(t,ff,6.25,6.83,4.83,4.22,6.72,3,4,'sky',4,'silver',.116)
                wallframe(g,ff,0,6.78,.16,17.6,11.72,.41,1.69,'stone2')
                for i0 in (-1,1):glazing(t,ff,i0*2.18,6.58,.36,4.24,3.8,'glass2',3,2,'metal')
        f.box(g,0,3,-11.88,w,d*.82,.24,'pave')
        for i in range(29):f.box(t,0,-11.26+i*1.07,-11.634,w,.024,.01,'granite')
    elif b.form=='pergola2':
        f.box(g,0,0,0,w,d,.32,'concrete')
        for s in [-1,1]:
            for j in range(4):f.box(g,s*(w/2-.41),(j/3-.5)*(d-.72),.21,.27,.27,h,'stone')
        f.box(g,0,0,h,w+.69,d+.8,.37,'roofDark','granite')
        f.box(g,0,0,h+.32,w,d,.23,'concrete')
        for s in [-1,1]:f.box(t,s*2.04,0,.31,.5,d-.74,.49,'stone2')
def courts():
    # 西侧艺术院落外圆、东北内阶梯
    u=units['S2.03'];g=Mesh();t=Mesh();z=u.base
    x,y=-237,-57
    for a,b in [(45,105),(105,204),(204,234.961 if STAGE>=19 else 306)]:
        for r in (53.75,55.5):
            g.arcb(x,y,r-.24,r+.23,a,b,z+7.77,.43,'stone2',max(18,int(b-a)))
        for j in range(round((b-a)/5.01)):
            aa=a+j*5.01
            px,py=polar(x,y,54.82,aa)
            if any(inside((px,py),b0.poly) for b0 in u.blocks):continue
            g.box(px,py,z,.41,.48,7.81,'ivory',aa)
            g.box(px,py,z+7.63,2.29,.28,.53,'wall',aa)
    for j in range(6 if STAGE<22 else 0):
        t.arcb(-206.13,-26.2,8.61+j*.75,9.41+j*.75,206,292,z+.03,.19*(j+1),'terracotta',30,'stone2')
    asset(u,'环形外缘与庭内阶座',g,.028);asset(u,'东北角小阶座',t)
    # 荟庐两个圆头对应的上部遮阳和连廊
    u=units['S2.02'];g=Mesh();t=Mesh();z=u.base
    for b in u.blocks:
        if b.form!='rounded':continue
        x,y,a,r,_,_=b.ab;h=b.h
        g.arcb(x,y,r+.39,r+1.09,-92,92,z+h+1.72,.28,'wall',38)
        for i0 in range(9):
            ang=22.5*i0-90
            g.beam((*polar(x,y,r-1.9,ang),z+h+.04),(*polar(x,y,r+.88,ang),z+h+1.84),.22,.18,'metal')
        rows=b.n if STAGE>=9 else 4
        for k in range(rows):g.arcb(x,y,r-.41,r+.71,-90,90,z+.16+k*h/rows,.21,'ivory',48)
    for b in u.blocks[:3]:
        x,y,w,d,a=b.ab;h=b.h
        for j in range(1,b.n):
            for s in [-1,1]:
                if w>d:
                    for n in range(6):
                        xx=x-15+n*5.84
                        t.box(xx,y+(d/2+.33)*s,z+j*h/b.n+.67,.99,.56,.74,'metal')
                        t.box(xx,y+(d/2+.65)*s,z+j*h/b.n+.77,.81,.064,.48,'steel')
    if STAGE<19:
        asset(u,'圆端悬挑架',g,.039);asset(u,'内外机组示意',t)
    if STAGE>=23:return  # 宽阶与落地层改由 lakeside23 构造
    # 群庐西南侧道路较低，前廊补阶
    u=units['S3.03'];g=Mesh()
    for x in [196,214]:
        stair(g,Frame(x,-119.44,4.97),8.88,7.65,.01,2.96,18)

    asset(u,'台地入口踏步',g,.024)
