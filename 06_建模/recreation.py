"""体育场地采用常用比赛净尺寸作为比例约束。非场馆认证数据。"""
from modules import *
from axis import light
def line_rect(g,f,x,y,w,d,z,m='line',s=.097):
    for sign in [-1,1]:
        f.box(g,x+sign*w*.5,y,z,s,d+s,.018,m)
        f.box(g,x,y+sign*d*.5,z,w,s,.018,m)
def circleline(g,f,x,y,r,z,a=0,b=360,s=.094,m='line'):
    g.arcb(*f.xy(x,y),r-s/2,r+s/2,a+f.a,b+f.a,f.z+z,.022,m,max(12,round((b-a)/5)))
def fence(g,fr,L,h=3.8,spacing=3.21,col='wiregreen',wire=True):
    n=round(L/spacing)
    for j in range(n+1):
        xx=-L/2+j*L/n
        if j%3!=1 or abs(xx)>1:
            fr.cyl(g,xx,0,0,.062,h+.1,col,7)
    for v in [.24,h*.46,h]:fr.box(g,0,0,v,L,.085,.083,col)
    if wire:
        for j in range(round(L/.52)+1):fr.box(g,j*.52-L/2,0,.2,.014,.017,h-.2,col)
        for j in range(int(h/.5)):fr.box(g,0,0,.5*j+.37,L,.016,.016,col)
def hoop(t,f):
    f.box(t,0,15.34,.11,.81,.92,.28,'wiregreen')
    f.rod(t,(0,15.34,.15),(0,15.34,2.25),.126,'wiregreen',8)
    f.beam(t,(0,15.34,2.15),(0,12.91,3.49),.19,.16,'wiregreen')
    f.beam(t,(0,15.34,3.47),(0,12.9,3.45),.14,.15,'wiregreen')
    f.rod(t,(0,15.34,2),(0,15.34,3.48),.088,'wiregreen')
    f.box(t,0,12.85,2.89,1.8,.087,1.05,'frost')
    for v in [2.94,3.89]:f.box(t,0,12.79,v,1.73,.042,.038,'line')
    for s in [-1,1]:f.box(t,s*.86,12.79,2.95,.04,.04,.96,'line')
    f.box(t,0,12.72,3.04,.14,.27,.063,'orange')
    circleline(t,f,0,12.447,.235,3.06,s=.043,m='orange')
    for j in range(7):
        a=tau*j/7
        f.rod(t,(.235*cos(a),12.447+.235*sin(a),3.06),(.134*cos(a+.23),12.447+.134*sin(a+.23),2.67),.012,'line',4)
def basketball(base,t,f,theme):
    f.box(base,0,0,.0,15,28,.055,theme)
    line_rect(t,f,0,0,15,28,.073)
    f.box(t,0,0,.073,15,.088,.022,'line')
    f.cyl(base,0,0,.054,1.8,.016,'clayred',40)
    circleline(t,f,0,0,1.8,.078)
    for a in [0,180]:
        r=f.sub(0,0,0,a)
        r.box(base,0,11.11,.054,4.9,5.8,.016,'clayred')
        line_rect(t,r,0,11.11,4.9,5.8,.077)
        circleline(t,r,0,8.2,1.8,.078)
        circleline(t,r,0,12.425,6.75,.082,192.69,347.31)
        for s in [-1,1]:
            r.box(t,6.59*s,12.48,.083,.093,3.08,.02,'line')
            for j in range(4):r.box(t,s*2.55,9.18+j*.92,.081,.27,.086,.018,'line')
        circleline(t,r,0,12.425,1.25,.074,180,360)
        hoop(t,r)
def tennis(g,t,f):
    f.box(g,0,0,0,10.97,23.77,.052,'tennis')
    line_rect(t,f,0,0,10.97,23.77,.063,s=.084)
    line_rect(t,f,0,0,8.23,23.77,.064,s=.08)
    for sign in [-1,1]:f.box(t,0,sign*6.4,.067,8.23,.08,.022,'line')
    f.box(t,0,0,.068,.085,12.8,.022,'line')
    for sign in [-1,1]:
        f.cyl(t,sign*6.41,0,.08,.08,1.08,'wiregreen',10)
        f.beam(t,(0,0,.98),(sign*6.41,0,1.15),.083,.075,'line')
        for j in range(5):f.beam(t,(0,0,.12+.157*j),(sign*6.41,0,.13+.177*j),.014,.027,'ink')
    for i in range(67):f.box(t,i*.19-6.3,0,.1,.024,.017,.86,'dark')
def courts():
    for name,x,y,w,d,a,n,m in sports:
        z=height(x,y);c=group('N3' if '北' in name else 'S4','03 球场')
        g=Mesh();t=Mesh();h=Mesh();surf=Mesh()
        isT='网' in name;isN='北' in name
        pad=.14
        g.box(x,y,z+.021,w,d,.128,'courtGreen' if isT else 'courtBlue' if isN else 'courtGreen',a)
        for i in range(n):
            for j in range(m):
                u,v=off(x,y,a,(i+.5-n/2)*w/n,(j+.5-m/2)*d/m)
                fr=Frame(u,v,z+.15,a)
                if isT:tennis(surf,t,fr)
                else:basketball(surf,t,fr,'courtGreen' if isN else 'courtBlue')
        for k,(fr,L) in enumerate(front(x,y,w,d,a,z+.155)):
            fence(h,fr,L,4.2 if isT else 3.05,3.22,'wiregreen')
            cnt=5 if L>70 else 2
            for j in range(cnt):
                xx,yy=fr.xy((j+.5-cnt/2)*L/cnt,-.67)
                light(h,xx,yy,z,8.24,'road',fr.a)
        if isT:
            f=Frame(x,y,z+.18,a)
            fence(h,f,w,2.8)
            for i in [1,2,3,4]:
                fence(h,f.sub(-w/2+w*i/5,0,0,90),d,2.65,3.01,wire=False)
            for j in [-1,1]:
                for i in [-1,1]:
                    k=f.sub(i*w*.48,j*d*.25,0,90)
                    k.box(h,0,0,2.98,5.71,1.91,.13,'metal')
                    for a1 in [-1,1]:k.cyl(h,2.55*a1,0,0,.052,3,'steel',8)
                    k.box(h,0,0,.44,4.7,.55,.16,'wood')
        g.finish(name+' │ 底场',c)
        surf.finish(name+' │ 面层 '+str(n*m)+'片',c,prop={'片数':n*m,'说明':'北区估值，南区场数按 A20/M01。'})
        t.finish(name+' │ 线位与器材',c)
        h.finish(name+' │ 围网与灯光杆',c)
def goal(t,fr):
    for s in [-1,1]:
        fr.cyl(t,3.66*s,0,.0,.077,2.51,'white',10)
        fr.beam(t,(3.66*s,0,2.45),(3.66*s,1.5,1.96),.08,.08,'line')
        fr.cyl(t,3.66*s,1.5,.02,.047,1.96,'silver',8)
    fr.box(t,0,0,2.44,7.46,.148,.136,'white')
    fr.box(t,0,1.49,1.93,7.46,.1,.076,'metal')
    for i in range(31):
        fr.box(t,.242*i-3.63,1.52,0,.018,.019,1.93,'line')
        fr.beam(t,(.242*i-3.63,1.49,1.93),(.242*i-3.63,0,2.42),.018,.018,'line')
    for i in range(9):fr.box(t,0,1.54,i*.214,7.29,.018,.017,'line')
def soccer(g,t,x,y,w,d,z):
    f=Frame(x,y,z)
    for j in range(14):f.box(g,0,-d/2+(j+.5)*d/14,0,w,d/14+.004,.046,'pitch' if j%2 else 'pitch2')
    line_rect(t,f,0,0,w,d,.059,s=.163)
    f.box(t,0,0,.065,w,.145,.021,'line')
    circleline(t,f,0,0,9.15,.073,s=.152)
    f.cyl(t,0,0,.076,.238,.024,'line',14)
    for a in [0,180]:
        fr=f.sub(0,d/2 if a==0 else -d/2,0,a)
        goal(t,fr)
        for wid,dep in [(18.32,5.5),(40.32,16.5)]:
            line_rect(t,fr,0,-dep*.5,wid,dep,.064,s=.145)
        circleline(t,fr,0,-11,9.15,.069,217,323,.149)
        fr.cyl(t,0,-11,.063,.195,.024,'line',14)
        for k in [-1,1]:
            circleline(t,fr,w/2*k,0,1,.071,180 if k>0 else 270,270 if k>0 else 360,.125)
            fr.cyl(t,w/2*k,0,.073,.043,1.6,'line',8)
            fr.box(t,w/2*k+.19,0,1.27,.43,.054,.37,'orange')
def athletics():
    c=group('S4','04 田径与足球')
    x,y=track;z=height(x,y)
    g=Mesh();t=Mesh();h=Mesh();p=Mesh()
    g.box(x+2,y,z-.15,101,181,.24,'pitch3')
    g.prism(capsule(x,y,47.85,84.39,72),z+.04,.136,'running')
    g.prism(capsule(x,y,36.5,84.39,72),z+.16,.075,'pitch3')
    # 外加直道延长段
    g.box(x-42.29,y-3,z+.135,11.48,129,.034,'running')
    for i in range(9):
        r0=36.5+i*1.22
        for k in [-1,1]:
            t.box(x+k*r0,y,z+.249,.092,84.39,.018,'line')
            t.arcb(x,y+k*42.195,r0-.045,r0+.045,0 if k==1 else 180,180 if k==1 else 360,z+.25,.016,'line',80)
        t.box(x-r0,y-3,z+.197,.08,129,.018,'line')
        if i<8:
            a=180-i*1.22*360/(r0+.6)
            f=Frame(*polar(x,y+42.195,r0+.61,a),z,a-90)
            f.box(t,0,0,.253,.138,1.22,.026,'line')
    for p0 in [y-55,y-42.2,y+42.2]:t.box(x-41.38,p0,z+.26,9.85,.125,.028,'white')
    t.box(x+41.38,y-42.2,z+.26,9.85,.142,.024,'white')
    g.arcb(x,y+42.195,4,35.88,15,165,z+.221,.017,'running',65)
    g.arcb(x,y-42.195,4,35.88,195,345,z+.222,.017,'running',65)
    soccer(p,t,x,y,66,104,z+.266)
    for s in [-1,1]:
        for j in range(4):light(h,x+s*49.6,y-80.5+j*53.3,z+.15,13.6,'road')
    for j,(fr,L) in enumerate(front(x+2,y,101,181,0,z+.14)):
        if j!=3:fence(h,fr,L,2.67,4.8,'wiregreen',False)
    g.finish('田径 │ 直道与双半圆',c,prop={'半径':36.5,'直段':84.39,'分道':'8 条推定','第1道理论长度_m':2*84.39+2*pi*36.8})
    t.finish('田径 │ 八道分道线及内场标线',c);p.finish('田径 │ 内场草坪',c);h.finish('田径 │ 围挡与高灯',c)
    x,y,w,d=field
    g=Mesh();t=Mesh();h=Mesh()
    g.box(x,y,z+.005,w+10,d+3,.131,'pitch3')
    soccer(g,t,x,y,w,d,z+.149)
    for j,(fr,L) in enumerate(front(x,y,w+10,d+3,0,z+.139)):fence(h,fr,L,3.67,3.51,'wiregreen',j%2==0)
    g.finish('独立足球场 │ 草坪',c)
    t.finish('独立足球场 │ 球门与线位',c);h.finish('独立足球场 │ 围网',c)
def run():
    courts()
    athletics()

