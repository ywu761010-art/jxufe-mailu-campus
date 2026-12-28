"""中轴样板构件。依据 P21_05/06/07/09/18/19、G34、P20。"""
from modules import *
def library(u):
    col,pa=unitgroup(u)
    z=u.base
    shell=Mesh();fac=Mesh();cap=Mesh();steps=Mesh();rails=Mesh()
    # 高层主体、空透雨廊、左右门框与中庭。正门朝南。
    if STAGE>=6:
        import detail6
        detail6.shellwing(shell,z)
    else:
        shell.box(0,83.6,z,41.8,33.8,34.5,'stone2',top='roof')
    shell.box(0,64.8,z,34.4,4.6,9.65,'glass2')
    shell.box(0,63.5,z+9.7,28.4,6.9,25,'ivory',top='roof')
    f=Frame(0,60,z)
    for s in [-1,1]:
        shell.box(19.52*s,67.1,z,4.9,15.2,38.3,'granite')
        shell.box(15.62*s,64.15,z,2.85,5.5,34.3,'stone2')
        shell.box(13.1*s,68.3,z+36.4,17.7,17.6,1.94,'granite',top='roofDark')
        shell.box(17.04*s,63.15,z+34.3,.48,4.5,2.2,'dark')
        for j in range(1,16):fac.box(s*19.52,59.47,z+j*2.375,4.91,.055,.032,'joint')
        for i in range(1,4):fac.box(s*(17.06+i*1.23),59.463,z,.038,.045,38.2,'joint')
        for j in range(10):
            glazing(fac,f,s*15.77,1.32,10.8+2.34*j,1.55,.84,'glass2',2,1,'steel',.05)
        for j in range(3):
            if STAGE>=18 and j<2:continue
            shell.cylinder(s*(4.2+j*4.9),60.33,z,.42 if j<2 else .79,9.94,'porcelain',20)
        shell.box(16.8*s,81.7,z+34.5,5.5,20,1.2,'concrete')
    panelgrid(fac,Frame(0,62.47,z),0,0,.18,33.95,9.38,19,4,'dark',4,'steel',.11)
    for s in ([] if STAGE>=9 else [-1,1]):
        glazing(fac,Frame(0,62.27,z),8.88*s,-.08,.23,3.2,3.25,'glass',2,2,'silver',.1)
        for v in [1,2]:fac.box(s*(7.7+v*.78),62.04,z+1.05,.09,.12,.87,'metal')
    # 七排办公外窗，边缘细窗，挑出的小方窗。按照片分列，背面简化。
    for j in range(7):
        for i,x in enumerate([-11.65,-8.2,-5.1,-2.35,2.35,5.1,8.2,11.65]):
            w=1.49 if i in [2,5] else 2.27
            bottom=11.15+j*3.16
            glazing(fac,f,x,-.025,bottom,w,1.63,['glass2','glass','glass5','glass3'][(j+i*2)%4],2,2,'silver',.064)
        for v in range(5):
            f.box(fac,0,-.16,11.1+j*3.16+v*.407,28.1,.217,.056,'metal')
        f.box(fac,0,-.043,10.05+j*3.16,28.1,.07,.04,'stone')
    if STAGE>=5:
        # C08_02 与早期 P21_18 见不规则分布的外机和百叶。点位和数目为远景近似。
        for dx,j in [(-10.7,5),(-6.83,3),(-3.97,6),(-2.51,2),(-.37,3),(.94,1),(4.32,4),(6.48,2),(9.93,6),(10.84,4),(12.11,0),(-11.93,2)]:
            zz=10.42+3.16*j
            f.box(fac,dx,-.37,zz,1.04,.55,.694,'stone2')
            f.rod(fac,(dx-.18,-.652,zz+.36),(dx-.18,-.681,zz+.36),.257,'joint',16)
            for i in range(6):f.box(fac,dx-.18,-.692,zz+.178+.071*i,.354,.023,.016,'silver')
            for i in [-1,1]:f.box(fac,dx+i*.39,-.33,zz-.096,.071,.722,.112,'steel')
        for x1 in (-14.13,-9.71,-6.68,-.18,6.68,9.71,14.13):
            f.box(fac,x1,-.024,10.13,.028,.064,24.43,'granite')
    f.box(fac,-5.49,-1.12,25.94,3.1,2.36,3.16,'porcelain')
    f.box(fac,-5.49,-2.271,25.8,3.22,.28,.16,'stone')
    f.box(fac,0,-.14,9.4,28.64,.47,.67,'warm')
    f.box(fac,0,-.06,34.61,28.55,.4,.27,'metal')
    # 校名见学校官网 G34，P21 的较早航拍中未见
    title=cap if STAGE<6 else Mesh()
    titlecol=col if STAGE<6 else subgroup('S1.02.sign',detail6.SIGN,col)
    for i in range(29):title.box((i-14)*.938,59.72,z+34.7,.066,.095,8.5,'steel')
    for i in range(10):title.box(0,59.72,z+34.75+i*.94,26.36,.095,.066,'steel')
    for i in range(7):title.beam((-12+i*4,59.72,z+42),(-12+i*4,68,z+35),.088,.088,'steel')
    glyph('S1.02 │ 屋顶校名','江西财经大学',(0,59.38,z+40.9),23.5,3.68,.24,'red',titlecol,pa,font='STXINGKA.TTF',spacing=1.17)
    if STAGE>=6:title.finish('S1.02 │ 校名钢架',titlecol,pa,bevel=.016,prop={'参考':'G34_07 · 钢构估计'})
    # 中庭顶棚
    if STAGE>=6:
        detail6.atrium(u)
    else:
        cap.cylinder(0,85,z+34.44,8.55,1.4,'silver',48)
        cap.cylinder(0,85,z+35.83,7.92,.32,'glass3',48)
        for r in [1.1,2.9,4.7,6.45,7.99]:cap.arcb(0,85,r-.087,r+.087,0,360,z+36.16,.16,'metal',64)
        for a in range(0,360,15):cap.beam((0,85,z+36.22),(*polar(0,85,8,a),z+36.22),.12,.12,'silver')
    for s in [-1,1]:
        hvac(cap,Frame(s*11.9,95.7,z),7,4,34.5,4)
        cap.box(s*14,89.9,z+34.45,5.6,7,3.19,'granite',top='roofDark')
    # 背立面与侧立面
    for i,(fr,L) in enumerate(front(0,83.6,41.8,33.8,0,z)):
        if i==0 or (STAGE>=5 and i==2):continue
        modular_windows(fac,fr,L,0,34.5,9,grid=3.9,style='ribbon')
        for j in range(1,10):fr.box(fac,0,-.15,j*3.83-.33,L+.1,.33,.28,'stone2')
    # 三股正阶与绿化分隔，侧面留架空通道
    for x,w in [(0,6.95),(-7,3.1),(7,3.1)]:
        stair(steps,Frame(x,47.6,z),w,13,0,4.58,29)
        steps.box(x,61.8,z,w,2.4,4.58,'stair')
    for s in [-1,1]:
        for x in [3.64,5.22,8.74]:
            steps.beam((x*s,47.48,z+.24),(x*s,60.82,z+4.85),.28,.5,'limestone')
            rails.rod((x*s,47.48,z+1.04),(x*s,60.82,z+5.65),.049,'silver')
            for i in range(7):
                t=i/6;rails.cylinder(x*s,47.48+13.34*t,z+.36+4.61*t,.036,.68,'metal',7)
        for i in range(4):
            y=49.2+i*3.19;h=1.15+i*1.13
            steps.box(s*4.43,y,z,1.43,3.12,h,'stone')
            steps.box(s*4.43,y,z+h,1.38,3.13,.64,'hedge')
        stair(steps,Frame(s*12.2,54.4,z),6.1,6.2,0,1.18,8)
        steps.box(s*12.2,61.4,z,6.16,1.66,1.18,'marble')
    for i in range(0 if STAGE>=9 else 2):
        glazing(fac,Frame(0,62.2,z),0,-i*.14,4.56,7.6,4.36,'glass5',4,2,'metal',.11)
    if STAGE>=9:
        import facade9
        facade9.atrium(u)
    for s in ([] if STAGE>=9 else [-1,1]):fac.box(s*.19,61.89,z+5.41,.08,.08,1.39,'gold')
    steps.box(0,45.9,z,24,3.45,.19,'marble')
    asset(u,'01 中央九层与双门架',shell,.073);asset(u,'02 南窗格 · 横肋 · 幕墙',fac)
    asset(u,'03 天窗 · 屋架 · 设备',cap,.024);asset(u,'04 入口三股台阶',steps,.04);asset(u,'05 入口扶手',rails)
    # 校正主楼和双翼相对比例。相对于白模中央门架东西加宽约 6%，竖向加高 5%。
    for obj in list(col.all_objects if STAGE>=6 else col.objects):
        if obj.parent==pa:
            obj.location.x*=1.06;obj.scale.x*=1.06
            obj.location.z*=1.05;obj.scale.z*=1.05
    if STAGE>=5:
        import libraryrear
        libraryrear.north(u)
    for b in u.blocks[1:]:
        if b.form=='rear':continue
        if b.form=='wing':
            side=Mesh();grid=Mesh();roof=Mesh()
            x,y,r1,r2,a,e=b.ab
            # 曲面内圈（朝向广场）是交替的白色条梁和横向带窗
            side.arcb(x,y,65.8,89,a,e,z,18.48,'wall',42,'roof')
            grid.arcb(x,y,65.53,65.88,a,e,z+.06,4.63,'glass2',44)
            for i in range(12):
                q=a+(e-a)*i/11
                px,py=polar(x,y,64.44,q);side.cylinder(px,py,z,.44,4.85,'porcelain',16)
            for j in range(3):
                base=z+4.2+j*4.11
                side.arcb(x,y,62.92,67,a,e,base,1.53,'porcelain',42)
                grid.arcb(x,y,63.37,66,a+.6,e-.6,base+1.5,2.68,'glass5',42)
                for h in [1.52,2.13,2.94,3.66,4.08]:grid.arcb(x,y,63.05,63.48,a,e,base+h,.085,'silver',42)
                for i in range(33):
                    q=a+(e-a)*i/32
                    px,py=polar(x,y,63.3,q);grid.box(px,py,base+1.51,.27,.068,2.6,'steel',q)
                grid.arcb(x,y,88.92,89.25,a,e,base+1.32,2.44,'glass2',36)
                grid.arcb(x,y,88.6,89.62,a,e,base+3.78,.29,'stone2',36)
            for q in [a+.86,e-.86]:
                side.arcb(x,y,62.61,67.6,q-1,q+1,z+4.1,13.65,'ivory')
            side.arcb(x,y,62.9,90.2,a,e,z+16.51,2.29,'ivory',42,'roof')
            roof.arcb(x,y,62.73,90.28,a,e,z+18.72,.23,'white',42,'roof')
            for r in [62.85,89.9]:roof.arcb(x,y,r,r+.3,a,e,z+18.85,.61,'stone2',42)
            for i in range(16):
                q=a+(e-a)*i/15;px,py=polar(x,y,89.35,q)
                grid.box(px,py,z,.74,.42,18.7,'ivory',q)
                px,py=polar(x,y,66.2,q);roof.box(px,py,z+18.9,.34,.34,3.25,'concrete',q)
            # 局部遮阳格栅与屋顶环廊
            for r in [65.8,74.2]:
                roof.arcb(x,y,r-.19,r+.19,a,e,z+21.91,.39,'slate',44)
            for i in range(50):
                q=a+(e-a)*i/49;px,py=polar(x,y,69.9,q);roof.box(px,py,z+22.02,8.94,.14,.22,'silver',q)
            for i in [0,1,2]:
                q=a+(e-a)*(.23+i*.24);px,py=polar(x,y,81.7,q);hvac(roof,Frame(px,py,z,q-90),8,4,19,3)
            if STAGE>=5:
                # 构件原型以 63 m 为内圈。径向平移到新圆弧，维持窗分格、楼层和结构厚度。
                def wingpoint(pt):
                    xx,yy,zz=pt;u,v=xx-x,yy-y;rr=hypot(u,v)
                    return xx+(r1-63)*u/rr,yy+(r1-63)*v/rr,zz
                for part in [side,grid,roof]:part.v=[wingpoint(p) for p in part.v]
            asset(u,b.name+' │ 弧形框架',side,.034);asset(u,b.name+' │ 横向窗带',grid);asset(u,b.name+' │ 露台构架',roof)
        else:
            x,y,w,d,a=b.ab;f=Frame(x,y,z,a);g=Mesh();t=Mesh()
            f.box(g,0,0,0,w,d,b.h,'stone2','roof')
            for ix,(fr,L) in enumerate(front(x,y,w,d,a,z)):
                if STAGE>=18 and b.name=='西翼端塔' and ix in [2,3]:continue
                if ix%2==0 or (x>0 and ix==1) or (x<0 and ix==3):
                    for j in range(1,b.n):
                        glazing(t,fr,0,-.05,1.1+j*3.9,2.68,1.45,'glass2',2,1,'silver',.086)
                else:
                    for j in range(3):
                        glazing(t,fr,0,-.08,5.73+j*4.11,L*.88,2.55,'glass5',7,3,'silver',.079)
            if '端塔' in b.name and not (STAGE>=18 and b.name=='西翼端塔'):
                # 端部的带窗沿西南、东南侧折返，远端留实墙楼梯。
                ss=1 if x>0 else -1
                ff=f.sub(ss*w/2,0,0,ss*90)
                fx=-ss*3.8
                ff.box(g,fx,-.22,4.12,14.55,.62,14.66,'ivory')
                for i in range(3):
                    glazing(t,ff,fx,-.61,5.7+i*4.11,12.81,2.59,'glass5',7,4,'silver',.086)
                ff.box(g,-ss*10.5,-.39,4.19,1.28,1.03,14.48,'porcelain')
                ff.box(g,fx,-.41,18.42,14.85,.93,.38,'metal')
                # 用石材分缝变化控制端墙的大面积平直感
                for i in range(1,13):ff.box(t,ss*7.76,-.04,i*1.65,6.34,.08,.032,'joint')
            roofedge(g,f,w,d,b.h,'granite',.42)
            asset(u,b.name+' │ 实体',g,.052);asset(u,b.name+' │ 端窗',t)
def gate(u):
    c,pa=unitgroup(u);sills=Mesh();beams=Mesh();caps=Mesh();panes=Mesh();trims=Mesh()
    for s in [1,-1]:
        x=19*s;y=-310
        # 双塔的石材压顶、四角矩柱和成对圆柱
        sills.box(x,y,-.1,11.9,12.8,.85,'stone2')
        sills.box(x,y,.68,10.85,11.5,3.21,'granite')
        sills.box(x,y,3.84,10.6,11.29,7.12,'limestone')
        for j,(w,h,z) in enumerate([(11.1,.25,3.42),(11.85,.52,3.73),(12.25,.36,10.5),(12.88,.34,10.83),(11.94,1.79,11.17),(12.68,.22,12.94),(13.02,.24,13.15),(9.86,2.18,13.39),(10.64,.28,15.53),(10.82,.18,15.81)]):
            caps.box(x,y,z,w,w+.43,h,'ivory' if j%3 else 'stone2',top='roof' if j==9 else None)
        for j,(f,L) in enumerate(front(x,y,10.6,11.34,0,0)):
            for t in [-1,1]:
                f.box(trims,t*(L/2-.49),-.11,4.28,.82,.48,6.22,'stone2')
                if j in [1,3]:
                    f.cyl(trims,t*4.65,-.55,1.05,.5,9.59,'ivory',20)
                    for j2 in [1.02,10.16]:f.cyl(trims,t*4.65,-.55,j2,.7,.42,'warm',20)
                if j!=0:
                    for j2 in range(3):
                        glazing(panes,f,t*1.85,-.144,1.25+3.39*j2,1.51,1.93 if j2!=2 else 1.36,'glass2',2,2,'metal',.075,True)
                else:f.box(trims,t*1.92,-.22,4.41,.25,.24,5.7,'ivory')
            for j2 in range(4):f.box(trims,0,-.14,.85+j2*.78,L+.1,.03,.024,'joint')
        if s<0:
            for j,char in enumerate('江西财经大学'):glyph('门塔 · '+char,char,(x+5.56,y,9.37-.88*j),.74,.76,.1,'bronze',c,pa,90,font='STXINGKA.TTF')
        else:
            for j,char in enumerate('麦庐园'):glyph('门塔 · '+char,char,(x-5.56,y,9.37-1.26*j),.98,1.03,.1,'bronze',c,pa,-90,font='STXINGKA.TTF')
        a,b=(29,75.65) if s>0 else (104.35,151)
        for r0,r1,z,h,m in [(91,102,.18,.22,'stone'),(90.4,92,4.42,.89,'ivory'),(90.22,92.3,5.29,.21,'warm'),(90,92.45,5.49,.22,'ivory'),(100,102,7.31,1.12,'ivory'),(99.75,102.13,8.35,.28,'stone2'),(99.48,102.41,8.62,.31,'ivory'),(99,102.6,8.91,.27,'porcelain'),(99.22,102.57,9.17,.16,'stone2'),(91.2,93.2,7.3,.72,'limestone')]:
            beams.arcb(0,-405,r0,r1,a,b,z,h,m,54)
        for j in range(11):
            q=a+(b-a)*j/10
            px,py=polar(0,-405,100.85,q)
            f=Frame(px,py,0,q-90)
            for k in [-9.46,0]:
                h=4.52 if k!=0 else 7.4
                f.cyl(sills,0,k,.28,.58 if k!=0 else .71,h,'ivory',18)
                f.box(sills,0,k,.18,1.78,1.78,.54,'stone2')
                f.box(sills,0,k,h-.34,1.78,1.78,.71,'limestone')
            f.box(beams,0,-4.0,7.34,1.03,12.52,.77,'ivory')
            f.box(beams,0,-4.0,4.56,.95,12,.54,'limestone')
            if j%2==0:
                f.box(trims,0,-.85,5.58,1.29,.94,1.16,'warm')
        # 通透栅栏，弧廊内列
        for j in range(160):
            q=a+(b-a)*j/159;px,py=polar(0,-405,96.3,q)
            panes.box(px,py,.42,.063,.084,3.08,'ink',q)
        for h in [.6,2.86,3.25]:panes.arcb(0,-405,96.2,96.38,a,b,h,.085,'dark',64)
    asset(u,'双塔与双排柱',sills,.068);asset(u,'挑檐压顶',caps,.04)
    asset(u,'合抱弧廊',beams,.048);asset(u,'栏栅与门窗',panes);asset(u,'角柱线脚',trims,.046)
    # 六块独立校名石和背后树篱
    g=Mesh()
    for j,(char,h) in enumerate(zip('江西财经大学',[3.08,3.21,3.39,3.23,3.37,3.3])):
        x=(j-2.5)*3.47;y=-346-abs(2.5-j)*.24
        g.box(x,y-.1,.08,2.58,1.02,h*.9,'limestone',a=(2.5-j)*1.8)
        g.box(x,y-.13,.04,2.65,1.1,.21,'granite')
        glyph('5号门 · 校名石 '+char,char,(x,y-.72,1.61),1.95,1.98,.11,'red',c,pa,font='STXINGKA.TTF')
    for s in [-1,1]:
        g.box(12.22*s,-347,.06,2.29,1.52,3.25,'stone2')
        g.box(10.24*s,-346.3,.06,1.34,1.2,1.21,'warm')
    g.box(0,-345,.13,24.8,1.51,1.33,'stone2')
    asset(u,'校名石',g,.086)

