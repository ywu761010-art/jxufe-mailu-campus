"""按单体路由到不同的建模部件族。"""
from modules import *
from landmarks import library,gate
def openspan(g,t,b,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);h=b.h/b.n
    for j in range(b.n+1):
        f.box(g,0,0,h*j,w+.28,d+.18,.3,'ivory',top='stone2')
        if j<b.n:
            for s in [-1,1]:
                p=f.sub(s*w/2,0,h*j,90*s)
                if STAGE>=9 and abs(x-137)<.01 and abs(d-28)<.01 and j>0 and s==1:
                    # P21_23、N93_04 的和庐东端走廊，白色栏板与压顶。
                    p.box(g,0,0,.273,d,.219,.759,'ivory')
                    p.box(t,0,0,1.019,d,.256,.089,'stone2')
                    for u in range(1,10):p.box(t,d*(u/10-.5),-.11,.307,.012,.019,.687,'stone')
                elif STAGE>=9 and j==0 and abs(x+125)<.015:
                    # U15 从一教西口可以穿过，单独断开一层中跨的两道栏杆
                    for end in (-1,1):
                        railing(t,p,.3*d*end,0,.28,.4*d,1.06,'metal',2.05,3,.057)
                else:railing(t,p,0,0,.28,d,1.06,'blueRail' if j>0 else 'metal',2.05,3,.057)
    ns=max(2,round(d/5.55))
    for j in range(ns+1):
        for s in [-1,1]:f.box(g,s*(w-.33)/2,d*(j/ns-.5),0,.4,.4,b.h,'ivory')
def teach(u):
    sign=1 if u.key[:2]=='S3' else -1
    z=u.base
    c,pa=unitgroup(u)
    for b in u.blocks:
        g=Mesh();t=Mesh();roof=Mesh();x,y,w,d,a=b.ab
        f=Frame(x,y,z,a);h=b.h;floor=h/b.n
        if b.form=='bridge':openspan(g,t,b,z)
        elif b.form=='stairs':
            # 转角开敞疏散楼梯
            for j in range(b.n+1):
                f.box(g,0,0,j*floor,w,d,.31,'ivory','roof')
                if j==b.n:continue
                for i in [-1,1]:
                    p=f.sub(i*(w/2-1.5),i*1.92,j*floor+(1-i)*floor*.25,0 if i>0 else 180)
                    stair(t,p,2.65,6.6,0,floor*.5,13,x=0,y=-3.3,band=False)
                    p.beam(t,(1.21,-3.3,1.04),(1.21,3.3,1.04+floor*.5),.08,.09,'blueRail')
                    p.beam(t,(-1.2,-3.3,1.04),(-1.2,3.3,1.04+floor*.5),.08,.09,'blueRail')
                    p.box(g,0,3.55,floor*.5-.14,2.7,1,.14,'ivory')
                    r=f.sub(i*w/2,0,j*floor,i*90)
                    railing(t,r,0,0,.22,d,1.1,'blueRail',1.9,4)
            for s in [-1,1]:
                for r in [-1,1]:f.box(g,s*(w/2-.2),r*(d/2-.24),0,.49,.49,h,'ivory')
        elif b.form=='teachE':
            f.box(g,0,0,0,w,d,h,'wall','roof')
            for j in range(4):
                for i in [-1,1]:
                    fr=f.sub(i*w/2,0,j*4.1,i*90)
                    glazing(t,fr,0,-.07,.96,d-1.5,2.38,'glass2',5,2,'silver')
            f.box(g,0,0,h,w+.1,d+.1,.33,'porcelain','roofDark')
        else:
            # 凹入式南面走廊与方柱栏杆，北面为规则白框教室
            f.box(g,0,1.23,0,w-.42,d-2.53,h,'panel','roof')
            fs=f.sub(0,-d/2)
            cuts=[]
            if STAGE>=9 and b.form=='teachN':
                cuts=sorted(q.ab[0]-x for q in u.blocks if q.form=='bridge')
            bays=round(w/5.05);pitch=w/bays
            for i in range(bays+1):
                fx=pitch*(i-.5*bays)
                for cx in cuts:
                    if abs(fx-cx)<1.94:fx=cx+(2.2 if fx>=cx else -2.2)
                fs.box(g,fx,0,0,.44,.49,h+.75,'white')
                if i%4==0:fs.box(g,fx,.04,0,.55,.63,h+.76,'white')
            for j in range(b.n):
                fs.box(g,0,1.24,j*floor-.03,w+.55,3.19,.31,'ivory','stone2')
                # 横向通道遇到连廊时中断矮墙与扶手，顶层无连廊。
                active=cuts if j<4 else []
                edges=[-w/2-.21]+[q+delta for q in active for delta in [-1.98,1.98]]+[w/2+.21]
                for left,right in zip(edges[::2],edges[1::2]):
                    fs.box(g,(left+right)/2,-.04,j*floor+.03,right-left,.48,.65,'white')
                    if STAGE>=9:railing(t,fs,(left+right)/2,.05,j*floor+.52,right-left,1,'blueRail',1.66,4,.055)
                for i in range(bays):
                    xx=(i+.5-.5*bays)*pitch
                    if i%3!=1:glazing(t,fs,xx,2.46,j*floor+1.07,pitch*.66,1.77,'glass3' if (i+j)%4==1 else 'glass2',3,2,'silver')
                    else:
                        glazing(t,fs,xx-.46,2.46,j*floor+.27,1.72,2.68,'glass2',2,2,'steel')
                        glazing(t,fs,xx+1.05,2.46,j*floor+1.24,1,1.52,'glass',1,2,'silver')
                if STAGE<9:railing(t,fs,0,.05,j*floor+.52,w,1,'blueRail',1.66,4,.055)
                f.box(g,0,d/2+.04,j*floor,w+.28,.38,.46,'white')
            modular_windows(t,f.sub(0,d/2,0,180),w,0,h,b.n,grid=4.94,style='office')
            for i in range(bays+1):f.box(g,pitch*(i-.5*bays),d*.5+.1,0,.34,.51,h,'white')
            f.box(g,0,0,h-.08,w+.64,d+.54,.38,'white','roof')
            roofedge(roof,f,w+.45,d+.45,h+.26,'ivory',.62)
            for s in [-1,1]:
                fr=f.sub(w*.5*s,1.2,0,90*s)
                for j in range(b.n):
                    glazing(t,fr,0,-.05,j*floor+1.26,4.67,1.42,'glass3',4,1,'silver',.09)
            if b.form=='teachS':
                # 校方航拍可见圆窗及跨层白墙
                xx=-sign*(w*.5-11.3)
                fs.box(g,xx,-.54,0,5.12,2.19,h+1.36,'ivory')
                fs.rod(t,(xx,-1.59,h*.72),(xx,-1.78,h*.72),1.76,'silver',40)
                fs.rod(t,(xx,-1.78,h*.72),(xx,-1.84,h*.72),1.55,'glass5',40)
                fs.box(t,xx,-1.86,h*.72-.045,3.14,.05,.09,'metal')
                fs.box(t,xx,-1.86,h*.72-1.56,.09,.052,3.12,'metal')
                fs.box(g,xx,.2,h,5.15,5.75,1.48,'stone2','roofDark')
                fs.box(g,xx+sign*4.65,-.28,.35,5.05,1.66,3.23,'glass5')
                fs.box(g,xx+sign*4.65,-1.14,3.51,5.4,1.6,.24,'concrete')
                glyph(u.key+' 教学楼标识','第一教学楼' if sign<0 else '第二教学楼',fs.pt(xx,-1.68,6.3),4.36,.96,.059,'bronze',c,pa)
            else:
                for side in [-1,1]:
                    xp=side*(w/2-7.15)
                    f.box(roof,xp,1.85,h+.2,6.35,5.27,1.9,'wall','roofDark')
                    hvac(roof,f.sub(xp-side*8,2),6,3,h+.29,2)
        asset(u,b.name+' │ 框架',g,.032)
        asset(u,b.name+' │ 窗与走廊',t)
        asset(u,b.name+' │ 屋顶',roof)
def unit_mesh(u):
    if u.key=='S1.02':library(u)
    elif u.key=='S1.01':gate(u)
    elif u.key in ['S2.01','S3.01']:teach(u)
    else:
        import campusbuild
        campusbuild.unit_mesh(u)

