"""两区其余单体。共享细部构件，每个组内分实体、立面、屋顶，保留各自的原点。"""
from modules import *
from architecture import openspan
def foundation(b,g,z):
    x,y,w,d,a=b.ab
    # 台基向下封口，防止估算高差处悬空
    zz=min(height(*p) for p in b.poly)
    g.box(x,y,min(z-.24,zz-.09),w+.16,d+.16,z-min(z-.24,zz-.09)+.36,'granite',a,'stone2')
def dorm(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);kind=b.form;n=b.n;h=b.h;fh=h/n
    isblue=kind=='blueDorm';new=kind=='newDorm';north=kind in ['northDorm','newDorm']
    cold=kind=='heDorm'
    pigment='aqua' if isblue else 'slate' if north else 'silver' if cold else 'stone2'
    panel='greyBlue' if isblue else 'stone2' if cold else 'panel'
    if STAGE>=5 and isblue:panel='jingpink'
    if STAGE>=5 and cold:panel='hepearl'
    foundation(b,g,z)
    f.box(g,0,0,.15,w-1.14,d-3.18,h-.15,panel,'roof')
    f.box(g,0,0,h-.2,w+.23,d+.35,.41,'ivory',b.roof)
    for i,(fr,length) in enumerate(front(x,y,w,d,a,z)):
        if i%2==1:
            if STAGE>=9 and cold and i==1:
                # 和庐面向看台的一端按 P21_23 另做开窗、雨棚和外挑格架。
                fr.box(g,0,.38,0,d-.16,.84,h,'ivory')
                continue
            # 端墙与小型楼梯窗
            fr.box(g,0,.38,0,d-.16,.84,h,'jingpink' if STAGE>=5 and isblue else 'aqua' if isblue else 'ivory' if north else 'stone2')
            for j in range(n):
                if cold or j%3!=2:glazing(t,fr,.0,-.15,j*fh+1.03,1.72 if cold else 2.14,1.13,'glass2',2,1,'metal',.085)
                if not isblue:fr.box(t,0,-.058,j*fh+.27,d,.12,.16,'wall')
            if isblue:
                fr.box(g,d*.34,-.42,0,1.33,1.1,h+.6,'aqua')
                for j in range(n):fr.box(t,d*.34,-1,j*fh+.81,.84,.12,1.81,'glass2')
            if not north and not isblue:
                awning(r,fr,0,-.31,h+.98,d+1.2,3.72,'steel',1.27,.17)
                for j in [-1,1]:fr.box(r,j*(d*.5-.65),.44,h,.33,.37,1.16,'stone2')
            continue
        innerHe=STAGE>=6 and cold and ((u.key!='S6.01' and i==0) or (u.key!='S6.03' and i==2))
        # 真实凹入式阳台，南区做水平连廊；北区用密竖框
        bays=max(9,round((w-1.1)/(3.69 if not new else 3.87)))
        pitch=(w-1.1)/bays
        for j in range(n):
            z0=j*fh
            fr.box(g,0,.86,z0,w,1.9,.25,'ivory','stone2')
            if STAGE>=9 and j==0 and i==0 and not new:
                # 人行入口与静庐一层门面须有净空，避免整排栏杆穿过首层门扇。
                if not (isblue and u.key in ('S5.11','S5.12')):
                    for side in (-1,1):
                        run=w*.5-4.04;px=side*(2.02+w*.25)
                        fr.box(g,px,.032,.18,run,.22,.34,'white')
                        if not north:railing(t,fr,px,0,.42,run-.242,.88,'slate' if cold else 'silver',1.84,3,.054)
                        else:
                            fr.box(t,px,0,.2,run-.16,.12,.84,'glass2')
                            fr.box(t,px,-.06,1.06,run,.14,.061,'slate')
            elif (not north) or i==2:
                fr.box(g,0,.032,z0+.18,w,.22,.34,'white')
                if not (innerHe and j in [2,3,4]):railing(t,fr,0,0,z0+.42,w-.4,.88,'slate' if STAGE>=5 and cold else 'silver' if not isblue else 'blueRail',1.84,3,.054)
            else:
                fr.box(t,0,0,z0+.2,w-.57,.12,.84,'glass2')
                fr.box(t,0,-.06,z0+1.06,w-.51,.14,.061,'slate')
            for k in range(bays):
                xx=(k+.5-bays/2)*pitch
                colr=['glass3','glass2','glass','glass5','frost','glass2','glass'][(k+j*7+i*4+j*k)%7]
                if j==0 and (k==bays//2 or k==bays//2-1):
                    glazing(t,fr,xx,1.54,.23,pitch*.94,2.62,'glass5',2,1,'metal')
                else:
                    # 房门和窗组合
                    fr.box(t,xx-.31,1.525,z0+.35,pitch*.60,.18,2.42,colr)
                    fr.box(t,xx-.49,1.403,z0+.35,.064,.065,2.43,'metal')
                    fr.box(t,xx-.31,1.413,z0+2.45,pitch*.6,.11,.061,'metal')
                    if (k*7+j)%4!=1 and not new and not innerHe:
                        fr.box(t,xx+pitch*.34,1.13,z0+1.52,.77,.59,.51,'silver')
                        fr.box(t,xx+pitch*.34,.825,z0+1.59,.65,.046,.36,'steel')
                if (north or k%2==0) and not (STAGE>=9 and j==0 and i==0 and (abs(xx)<4 or (isblue and u.key in ('S5.11','S5.12')))):
                    fr.box(t,xx,.015,z0+.24,.055,.19,.88,'steel')
                if cold and i==2 and not innerHe:fr.box(t,xx,.038,z0+1.05,pitch,.09,.18,'greyBlue')
        for k in range(bays+1):
            xx=(k-bays/2)*pitch
            if north:
                fr.box(g,xx,.63,.05,.38,2.18,h+.19,'steel' if new else 'stone')
                fr.box(g,xx,-.483,.05,.235,.14,h+.24,'wall' if not new else 'slate')
                if k in [0,bays] or k%5==0:fr.box(g,xx,-.62,0,.53,.43,h+.38,'white')
            elif k%2==0 or k==bays:
                fr.box(g,xx,.71,0,.44,1.86,h+.035,'ivory')
                if isblue and k%6==0:fr.box(g,xx,-.28,0,.67,.22,h+.58,'aqua')
            else:
                fr.box(t,xx,.69,.08,.147,1.72,h-.16,'panel')
        if STAGE>=5 and (cold or isblue):
            import living
            if cold:
                living.helou(g,t,r,fr,w,d,h,bays,pitch,innerHe)
                if innerHe:
                    import life6
                    life6.hecourt(u,fr,w,h,n,bays,pitch,i)
            else:living.jinglou(g,t,r,u,f,w,h,n,fr,i==0)
        if north:
            wallframe(g,fr,0,-.58,.07,w+.36,h+.64,.72,.77,'ivory')
            if new:fr.box(g,0,-.97,h-.13,w+.1,.22,.57,'slate')
        if new and i==0 and STAGE>=4:
            import newplans
            newplans.new_dorm(g,t,r,f,w,d,h,n,bays,pitch)
        elif i==0 and not (STAGE>=5 and isblue):
            awning(t,fr,0,-1.09,3.43,8.4,3.01,'metal',.22)
            fr.box(t,0,-2.47,3.28,6.5,.18,.74,'stone')
        if not north and w>60 and not (STAGE>=5 and (cold or isblue)):
            for k in [-1,1]:
                xx=k*w*.342
                fr.box(g,xx,.33,0,4.23,2.03,h+.61,'aqua' if isblue else 'ivory')
                for j in range(n):glazing(t,fr,xx,-.76,j*fh+1,2.98,1.52,'glass2',3,1,'silver')
    roofedge(r,f,w,d,h+.2,'silver' if north else 'wall',.43)
    for side in [-1,1]:
        tx=side*w*.373
        f.box(r,tx,1.4,h+.2,5.33,5,1.21,'stone2','roofDark')
        if not north:hvac(r,f.sub(tx-side*6.7,-3.55),7,4,h+.23,3)
    if isblue or cold:
        for i in range(int(w/4)):
            u0=1.9+i*4-w/2
            f.box(r,u0,-2.4,h+.29,3.5,1.53,.081,'glass5' if isblue else 'silver')
    if north:
        for j in range(4):f.box(r,0,(j-1.5)*3.65,h+.246,w-3,.095,.12,'concrete')
def staff(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a)
    foundation(b,g,z)
    f.box(g,0,0,0,w,d,b.h,'stone2',b.roof)
    for i,(fr,L) in enumerate(front(x,y,w,d,a,z)):
        modular_windows(t,fr,L,0,b.h,b.n,grid=3.22,style='office' if i%2==0 else 'utility')
        if i%2==0:
            for j in range(b.n):
                fr.box(g,0,-.07,j*b.h/b.n,w,.33,.18,'ivory')
                if i==0:
                    for k in range(round(w/10)):
                        xx=(k+.5)*w/round(w/10)-w/2
                        fr.box(g,xx,-.7,j*b.h/b.n,5.2,1.46,.2,'porcelain')
                        fr.box(t,xx,-1.37,j*b.h/b.n+.19,5.05,.094,.85,'greyBlue')
                        fr.box(t,xx,-1.41,j*b.h/b.n+1,5.12,.11,.064,'metal')
            if i==2:porch(t,fr,5,depth=1.6,h=3.17)
    if b.roof=='tile':
        roofhip(r,f,w,d,b.h,2.06,'tile',.94)
        for k in [-1,1]:f.box(r,k*w*.34,1.2,b.h,2.58,2.44,2.45,'stone','roof')
    else:roofedge(r,f,w,d,b.h,'stone2')
def college(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);h=b.h;n=b.n;fh=h/n
    foundation(b,g,z)
    side=(w>d);hui=u.key=='S2.02';cui=u.key=='S2.03';ying=u.key=='S3.02';qun=u.key=='S3.03'
    f.box(g,0,0,0,w,d,h,b.mat,b.roof)
    for i,(fr,L) in enumerate(front(x,y,w,d,a,z)):
        if STAGE>=18 and u.key=='S4.01' and i==2:continue
        longface=(i%2==0)==side
        if STAGE>=22 and cui and b.name=='北翼' and i==0:
            from gallery22 import graywall
            graywall(fr,L,h,n,g,t)
            continue
        if STAGE>=9 and hui:
            if b.name=='西楼' and i==1:
                from hui9 import west_face
                west_face(g,t,r,fr,L,h);continue
            if b.name=='北楼' and i==0:continue
            if b.name in ('北楼','南楼') and i==1:continue
        if not longface:
            modular_windows(t,fr,L,0,h,n,grid=5.2,style='utility')
            if (hui or ying) and i in [1,3]:
                fr.box(g,0,-.33,0,L*.38,1.36,h+.47,'stone')
                panelgrid(t,fr,0,-1.06,1.17,L*.32,h-1.7,3,n*2,'sky',2,'silver')
            continue
        if STAGE>=5 and ying and i in (0,2):
            import eastcourt
            if i==2:eastcourt.towers(u,b,g,t,r,z,f,fr,L)
            else:eastcourt.ying_inner(b,g,t,fr,L)
            continue
        if STAGE>=5 and qun and ((b.name=='北楼' and i==0) or (b.name=='南楼' and i==2)):
            import eastcourt
            modular_windows(t,fr,L,0,h,n,grid=3.71,style='campus')
            eastcourt.courtyard(b,g,t,fr,L)
            continue
        # 各学院有不同的纵向肋条、挑檐、窗墙比例与外廊
        modular_windows(t,fr,L,0,h,n,grid=4.12 if hui else 3.71,style='ribbon' if ying else 'campus')
        for j in range(n):
            fr.box(g,0,-.085,fh*j+.16,L+.11,.39,.27,'porcelain')
            if hui or cui:fr.box(t,0,-.11,fh*j+.59,L,.252,.104,'silver')
        if i in [0,1] and (cui or qun or u.key=='S4.01'):
            # 学院内的外廊
            for j in range(n):
                fr.box(g,0,-.91,fh*j+.1,L+1.13,2.09,.28,'wall')
                if STAGE<9 or j>0:railing(t,fr,0,-1.89,fh*j+.35,L,1.02,'silver',2.07,4,.05)
            fr.box(g,0,-.85,h-.18,L+1.11,2.68,.63,'white')
        if hui or (ying and i==2) or qun or cui or u.key=='S4.01':
            count=max(3,round(L/(4.08 if hui else 5.32)))
            for k in range(count+1):
                xx=L*(k/count-.5)
                depth=.82 if hui or ying else .62
                fr.box(g,xx,(-1.78 if i in [0,1] and not (hui or ying) else -.42),0,.47 if k%3 else .64,depth,h+.69,'white')
        if hui and i==0:
            fr.box(g,0,-.58,h+.5,L+2.4,2.33,.37,'metal')
            for k in range(round(L/1.48)):fr.box(r,k*1.48-L*.5,-.54,h+.65,.13,4.4,.24,'silver')
    roofedge(r,f,w,d,h,'wall',.59)
    if side and w>32:
        for k in [-1,1]:
            f.box(r,w*.35*k,1,h,5.45,4.19,1.56,'stone2','roofDark')
            hvac(r,f.sub(w*.18*k,-.7),8,4,h+.06,3)
    if b.name in ['南楼','北翼','北楼'] and w>50 and (STAGE<9 or not qun):
        fr=f.sub(0,-d/2-.3)
        porch(t,fr,min(10,w*.24),depth=3.2,h=4.14)
    if ying and STAGE<5:
        fr=f.sub(5,d/2+.33,0,180)
        panelgrid(t,fr,0,-.48,.24,10.6,h-.2,6,2*n,'sky')
        wallframe(g,fr,0,-.86,0,11.31,h+.54,.43,.38,'ivory')
def curved(u,b,g,t,r,z):
    x,y,r0,r1,a,e=b.ab;h=b.h
    if b.form=='gallery':
        for k in range(3):g.arcb(x,y,r0-.1,r1+.1,a,e,z+k*h/2,.43,'ivory',48,'roof' if k==2 else 'stone2')
        t.arcb(x,y,r1-.18,r1+.11,a,e,z+4.62,2.89,'glass3',52)
        t.arcb(x,y,r0-.1,r0+.2,a,e,z+4.67,2.89,'glass3',52)
        for i in range(27):
            phi=a+(e-a)*i/26
            for rad in [r0+.16,r1-.16]:
                px,py=polar(x,y,rad,phi)
                g.box(px,py,z,.54,.51,h+.48,'ivory',phi)
        r.arcb(x,y,r0-.31,r1+.31,a,e,z+h+.35,.48,'metalBlue',52)
        return
    n=b.n
    g.arcb(x,y,r0,r1,a,e,z,h,b.mat,48,b.roof)
    for radius in ([r1,r0] if r0>1 else [r1]):
        outer=radius==r1;fac=1 if outer else -1
        k=max(7,round((e-a)*pi*radius/180/3.63))
        for j in range(n):
            level=z+h*j/n
            t.arcb(x,y,radius-.24,radius+.23,a+.74,e-.74,level+1.13,h/n*.48,'glass3' if j%3==0 else 'glass',60)
            for hh in [1.07,1.63,h/n*.48+1.14]:
                t.arcb(x,y,radius-.31,radius+.3,a+.57,e-.57,level+hh,.077,'metal',64)
            g.arcb(x,y,radius-.55,radius+.55,a,e,level+.03,.34,'white',52)
            if not outer and u.key=='S3.02':
                g.arcb(x,y,r0-2,r0,a,e,level,.26,'ivory',55)
                for v in [.64,.96,1.28]:t.arcb(x,y,r0-1.97,r0-1.9,a,e,level+v,.061,'silver',48)
        for i in range(k+1):
            phi=a+(e-a)*i/k
            g.box(*polar(x,y,radius+.17*fac,phi),z,.43,.35,h+.41,'ivory',phi)
            if i<k:
                ph=phi+.5*(e-a)/k
                t.box(*polar(x,y,radius+.24*fac,ph),z,.106,.074,h,'silver',ph)
        r.arcb(x,y,max(.012,radius-.41),radius+.41,a,e,z+h-.1,.65,'wall',56,'silver')
    if r0<1:
        for j in range(10):
            phi=a+(e-a)*j/9
            px,py=polar(x,y,r1-.48,phi)
            r.cylinder(px,py,z+h,.11,1.38,'metal',8)
        r.arcb(x,y,r1-.81,r1+.5,a,e,z+h+1.38,.37,'silver',48)
    else:
        for i in range(5):
            phi=a+(e-a)*(i+.5)/5
            hvac(r,Frame(*polar(x,y,(r0+r1)*.5,phi),z,phi-90),4,4,h+.05,2)


def shop(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);h=b.h
    if b.form=='clock':return clocktower(u,g,t,r,x,y,z)
    foundation(b,g,z)
    if b.form=='turret':
        if STAGE>=9:
            from signs9 import westtower
            return westtower(f,w,d,h,g,t,r)
        f.box(g,0,0,0,w,d,h,'brick','stone')
        for i,(ff,L) in enumerate(front(x,y,w,d,0,z)):
            for j in [-1,1]:ff.box(g,j*(L/2-.31),-.19,0,.84,.58,h,'stone')
            for j in range(2):glazing(t,ff,0,-.067,j*3.71+.63,3.19,2.44,'glass2',3,2,'metal')
            ff.box(t,0,-.06,8.6,2.35,.19,2.09,'glass5')
            ff.rod(t,(0,-.063,10.65),(0,-.158,10.65),1.19,'glass2',24)
            arch(t,ff,0,-.26,8.56,2.72,3.54,.21,.31,'warm')
            if STAGE>=5:
                for xx in [-.82,-.46,0,.46,.82]:
                    ff.box(t,xx,-.23,8.6,.061,.079,2.06+sqrt(1.19**2-xx**2),'steel')
                ff.box(t,0,-.24,10.54,2.33,.09,.064,'steel')
                ff.box(t,0,-.42,8.42,3.02,.41,.19,'stone2')
                for r1 in range(1,23):
                    for ss in (-1,1):ff.box(t,ss*(L/2-.31),-.489,.53*r1,.83,.023,.02,'joint')
                ff.box(t,0,-.23,12.13,L+.78,.95,.19,'granite')
                ff.box(t,0,-.18,11.95,L+.48,.65,.16,'warm')
                for q in (-1,1):
                    ff.box(t,1.53*q,-.177,4.54,.42,.31,3.18,'stone')
                    ff.box(t,1.53*q,-.21,7.52,.65,.41,.31,'stone2')
                    ff.box(t,1.53*q,-.077,8.52,.31,.21,3.51,'brickred')
        for j in [4.03,8.0,12.4]:f.box(g,0,0,j,w+.83,d+.91,.34,'stone2')
        roofhip(r,f,w+.54,d+.54,h+.27,3.8,'slate',1)
        if STAGE>=5:
            f.box(r,0,0,h+.31,w+.99,d+.94,.22,'slate')
            f.box(r,0,0,h+3.19,2.82,2.33,.174,'slate')
            f.box(r,0,0,h+3.29,2.39,2.04,.34,'granite')
            f.box(r,0,0,h+4.49,1.58,1.4,.24,'slate')
        f.box(r,0,0,h+4,2.49,2.1,.51,'stone2')
        f.cyl(r,0,0,h+4.47,.087,1.23,'steel')
    else:
        # 商铺裙楼、连续券拱与两层窗
        f.box(g,0,0,0,w,d,h,'warm','roofDark')
        for i,(ff,L) in enumerate(front(x,y,w,d,0,z)):
            nc=max(2,round(L/4.13))
            step=L/nc
            for j in range(nc):
                xx=(j+.5)*step-L/2
                glazing(t,ff,xx,-.11,.24,step-.54,3.44,'glass2',2,2,'metal')
                glazing(t,ff,xx,-.09,5.58,step*.72,2.57,'glass',3,2,'stone')
                ff.box(g,xx-step*.5,-.5,.05,.47,1.18,4.52,'stone2')
                arch(t,ff,xx,-.86,.12,step,4.12,.31,.49,'limestone')
                ff.box(t,xx,-.81,4.26,step-.084,.48,.9,['brickred','board','red','slate','bronze','brickred'][(i*3+j)%6])
                ff.box(g,xx-step*.5,-.23,5.13,.3,.76,3.77,'limestone')
            ff.box(g,0,-.43,5.02,L+.45,.93,.31,'wall')
            ff.box(g,0,-.53,8.46,L+.7,1.14,.41,'stone2')
        roofedge(r,f,w,d,h,'granite',.53)
        hvac(r,f,w,d,h+.12,4)
def clocktower(u,g,t,r,x,y,z):
    # 新民广场钟塔。正立面朝东，两层弧廊面向通往二食堂的步街。
    if STAGE>=11:
        import clock11
        clock11.draw(u,x,y,z)
        return plaza_portico(u,g,t,x,y,z)
    f=Frame(x,y,z)
    f.cyl(g,0,0,.14,6.53,.66,'slate',48)
    f.cyl(g,0,0,.79,6.3,.085,'pool',48)
    f.cyl(g,0,0,.86,3.67,.39,'granite',32)
    for i in range(16):
        pt=polar(x,y,4.75,22.5*i)
        t.cylinder(*pt,z+.86,.13,.31,'silver',8)
    start=[len(obj.v) for obj in (g,t,r)]
    for v,w,h,m in [(1.17,4.75,1.08,'slate'),(2.25,4.29,4.16,'granite'),(6.42,4.59,.27,'stone2'),(6.63,3.49,4.74,'limestone'),(11.36,4.04,.34,'granite'),(11.68,2.55,2.71,'slate'),(14.37,4.27,.28,'stone2'),(14.61,4.62,.37,'granite')]:
        f.box(g,0,0,v,w,w,h,m)
    for i in range(4):
        ff=f.sub(0,0,0,i*90)
        for j in range(8):
            ff.box(t,0,-2.16,2.33+j*.51,4.31,.028,.034,'joint')
            for k in range(3):ff.box(t,-1.6+k*1.25+.48*(j%2),-2.17,2.31+j*.51,.024,.03,.51,'joint')
        if STAGE>=5:
            ff.box(t,0,-2.234,3.11,1.26,.17,2.24,'stone')
            ff.box(t,0,-2.242,5.35,.87,.17,.257,'stone')
            for sign in (-1,1):
                ff.box(t,.631*sign,-2.326,3.11,.052,.054,2.24,'joint')
                ff.beam(t,(.631*sign,-2.33,5.35),(.425*sign,-2.33,5.6),.063,.064,'joint')
                ff.box(g,2.19*sign,-2.22,2.3,.225,.33,3.98,'stone2')
            ff.box(t,0,-2.332,5.58,.91,.048,.061,'joint')
            ff.box(t,0,-2.332,3.11,1.29,.06,.071,'joint')
            ff.box(t,0,-2.43,2.33,.25,.21,.33,'slate')
        else:ff.box(t,0,-2.24,3.23,1.26,.17,2.24,'slate')
        ff.box(t,0,-1.76,7.66,1.55,.14,1.89,'glass4')
        ff.rod(t,(0,-1.75,9.55),(0,-1.839,9.55),.77,'glass4',24)
        arch(t,ff,0,-1.84,7.61,1.87,2.9,.17,.23,'stone2')
        ff.box(t,0,-1.9,7.62,.078,.09,2.62,'steel')
        for j in range(4):ff.box(t,0,-1.91,7.63+.51*j,1.55,.08,.068,'steel')
        for s in [-1,1]:ff.cyl(t,s*1.54,-1.47,11.7,.17,2.66,'warm',10)
        ff.rod(t,(0,-1.28,13.04),(0,-1.54,13.04),1.21,'bronze',40)
        ff.rod(t,(0,-1.54,13.04),(0,-1.591,13.04),1.067,'azure' if STAGE>=5 else 'glass5',40)
        for j in range(12):
            a=j*pi/6
            ff.beam(t,(.82*sin(a),-1.63,13.04+.82*cos(a)),(.963*sin(a),-1.63,13.04+.963*cos(a)),.053,.064,'gold')
        ff.beam(t,(0,-1.66,13.04),(-.634,-1.66,13.39),.074,.079,'porcelain')
        ff.beam(t,(0,-1.68,13.04),(.43,-1.68,12.7),.074,.067,'porcelain')
    roofhip(r,f,3.98,3.98,14.98,1.31,'slate',1)
    f.cyl(r,0,0,16.24,.073,1.42,'bronze')
    t.ball(x,y,z+17.65,.15,.15,.15,'gold',10,5)
    if STAGE>=5:
        # B08 与 P21_10 取塔、池和街角塔两种纵深约束；整体取早期值的 78%，不缩钟池。
        for obj,i in zip((g,t,r),start):
            obj.v[i:]=[(x+(u-x)*.78,y+(v-y)*.78,z+.9+(a-z-.9)*.78)for u,v,a in obj.v[i:]]
    plaza_portico(u,g,t,x,y,z)
def plaza_portico(u,g,t,x,y,z):
    for s in [-1,1]:
        a,e=(98,171) if s==1 else (189,262)
        g.arcb(x,y,19.2,23.7,a,e,z+4.74,.64,'stone2',40,'concrete')
        g.arcb(x,y,19,23.9,a,e,z+5.29,.12,'warm',40)
        for j in range(8):
            px,py=polar(x,y,21.5,a+(e-a)*j/7)
            if STAGE<5:
                g.cylinder(px,py,z,.37,4.8,'limestone',14)
                g.cylinder(px,py,z+.08,.49,.52,'stone',14)
                g.cylinder(px,py,z+4.26,.52,.49,'stone2',14)
            else:
                ft=Frame(px,py,z,a+(e-a)*j/7)
                for bot,w,h,m in [(.21,1.23,.18,'stone'),(.39,1.02,.61,'granite'),(.99,1.06,.09,'silver'),(1.07,.735,3.39,'limestone'),(4.45,.91,.19,'stone2'),(4.63,1.12,.14,'warm')]:
                    ft.box(g,0,0,bot,w,w,h,m)
                for v in range(5):ft.box(t,0,0,1.62+v*.59,.749,.749,.025,'stone')
    if STAGE>=9:
        from signs9 import square_portico
        square_portico(u,x,y,z)
        return
    g.arcb(x,y,22.3,27.54,150,210,z+7.26,.66,'stone2')
    for a in [157,164,196,203]:g.cylinder(*polar(x,y,24,a),z,.38,7.33,'stone2')
def unit_mesh(u):
    for b in u.blocks:
        g=Mesh();t=Mesh();r=Mesh();z=u.base+b.z
        k=b.form
        if STAGE>=22 and u.key=='S2.03' and b.form=='entrance':continue
        if STAGE>=19 and u.key=='S2.03' and b.name in ('南翼','环廊'):continue
        if STAGE>=9 and k=="huiDoor":continue
        if STAGE>=4 and k in ['opengallery','dayroof','passhall','oculus','foyer','pergola2']:
            from civic import halls
            halls(u,b,g,t,r,z)
        elif STAGE>=8 and k=='shop' and u.key=='S7.02':
            from east8 import east_shop
            east_shop(u,b,g,t,r,z)
        elif STAGE>=4 and k=='shop':
            from retail import shops
            shops(u,b,g,t,r,z)
        elif k=='hewall':
            import living
            living.hewall(g,t,r,b,z)
        elif k=='bridge':openspan(g,t,b,z)
        elif k in ['northDorm','blueDorm','southDorm','heDorm','newDorm']:dorm(u,b,g,t,r,z)
        elif k=='staff':staff(u,b,g,t,r,z)
        elif k=='college':college(u,b,g,t,r,z)
        elif k in ['rounded','gallery']:curved(u,b,g,t,r,z)
        elif k=='gym':sporthall(u,b,g,t,r,z)
        elif k in ['auditorium','hall']:auditorium(u,b,g,t,r,z)
        elif k in ['teach3','business','podium','digital']:northern(u,b,g,t,r,z)
        elif k in ['stand','canopy']:stand(u,b,g,t,r,z)
        elif k in ['shop','clock','turret']:shop(u,b,g,t,r,z)
        elif k in ['utility','gatehouse','glasshall','canteen','clinic','entrance']:typical(u,b,g,t,r,z)
        else:raise ValueError('No building profile: '+k)
        asset(u,b.name+' · 结构与墙',g,.035 if k not in ['northDorm','blueDorm','southDorm','heDorm','newDorm','bridge'] else 0)
        asset(u,b.name+' · 立面细部',t)
        asset(u,b.name+' · 屋面与设备',r)


def sporthall(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);h=b.h
    foundation(b,g,z)
    f.box(g,0,0,0,w,d,h-2.26,'ivory','wall')
    # 各跨拱顶沿南北弯曲。侧面封边带及上层挑檐。
    def elev(y):return h+1.82-3.85*(y/(.5*d+3.38))**2
    for i in range(36):
        v=-d/2-3.38+(d+6.76)*i/36
        y2=v+(d+6.76)/36
        zi=elev(v);zj=elev(y2)
        X=w/2+2.35
        f.quad(r,[(-X,v,zi),(X,v,zi),(X,y2,zj),(-X,y2,zj)],'metalBlue')
        f.quad(r,[(-X,y2,zj-.53),(X,y2,zj-.53),(X,v,zi-.53),(-X,v,zi-.53)],'concrete')
        for s in [-1,1]:
            f.quad(r,[(s*X,v,zi-.7),(s*X,y2,zj-.7),(s*X,y2,zj),(s*X,v,zi)],'seam')
            if i>1 and i<34:
                f.quad(g,[(s*w/2,v,h-2.3),(s*w/2,y2,h-2.3),(s*w/2,y2,zj-.52),(s*w/2,v,zi-.52)],'ivory')
                if i%6!=0:
                    f.quad(t,[(s*(w/2+.09),v,zi-5.2),(s*(w/2+.09),y2,zj-5.2),(s*(w/2+.09),y2,zj-2.91),(s*(w/2+.09),v,zi-2.91)],'bronze')
            f.beam(r,(s*X,v,zi+.12),(s*X,y2,zj+.12),.18,.37,'metal')
        if i%2==0:f.beam(r,(-X,v,zi+.015),(X,v,zi+.015),.07,.09,'seam')
        if 8<=i<28:
            m=7.4 if b.name!='中馆' else 4.2
            f.quad(r,[(-m,v,zi+.149),(m,v,zi+.149),(m,y2,zj+.149),(-m,y2,zj+.149)],'frost')
            f.beam(r,(-m,v,zi+.21),(m,v,zi+.21),.081,.039,'metal')
    for j,(fr,L) in enumerate(front(x,y,w,d,0,z)):
        if j in [0,2]:
            panelgrid(t,fr,0,-.12,1.3,w-6.3,h-5.1,13,5,'dark',j,'steel',.146)
            for i in [-1,0,1]:fr.box(g,i*w*.245,-.58,0,.91,1.34,h-2.34,'stone2')
            fr.box(g,0,-1.65,h-2.27,w+4.78,3.69,.55,'metalBlue')
            porch(t,fr,11,depth=3.92,h=4.51)
        else:
            for j2 in range(2):
                glazing(t,fr,0,-.092,1.24+3.9*j2,L-4.79,1.65,'glass2' if j2==0 else 'glass',int(L/2),2,'silver',.102)
                fr.box(g,0,-.33,3.44+3.9*j2,L+.34,.81,.31,'white')
            for k in [-1,1]:fr.box(g,k*(L/2-1.27),-.21,0,1.6,.65,h-2.26,'ivory')
def auditorium(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);h=b.h
    foundation(b,g,z)
    f.box(g,0,0,0,w,d,h,b.mat,b.roof)
    if b.form=='auditorium':
        f.box(r,0,2.3,h,w-7,d-8.74,1.5,'roofDark','tile')
        f.box(r,0,-d/2+12,h+1.45,w-7,16.7,.78,'slate','tile')
        for k in range(24):
            v=-w/2+4.65+k*(w-9.3)/23
            f.box(r,v,2.3,h+1.5,.087,d-8.68,.1,'coral')
            f.box(r,v,-d/2+12,h+2.25,.089,16.7,.071,'coral')
        for s in [-1,1]:
            f.box(r,22*s,0,h,3.94,d,.63,'metalBlue')
            f.box(r,0,d/2*s,h,w+2,4.35,.52,'metalBlue')
    elif u.key=='S4.02':
        f.cyl(r,0,0,h,8.26,.45,'metal',40)
        f.cyl(r,0,0,h+.41,7.79,.26,'glass2',40)
        for i in range(12):
            fr=f.sub(0,0,h+.69,i*15)
            fr.box(r,0,0,0,.087,15.81,.09,'silver')
    elif u.key=='S3.04':
        roofedge(r,f,w,d,h,'slate')
        for i in range(5):f.box(r,-11+i*5.5,0,h,.83,14,.38,'glass3')
    else:
        roofedge(r,f,w,d,h,'metal')
    for j,(fr,L) in enumerate(front(x,y,w,d,a,z)):
        if j%2 and b.form=='auditorium':
            for k in range(13):
                xx=L*k/12-L/2
                fr.box(g,xx,-.57,0,.67,1.43,h+.4,'porcelain')
                if k<12:
                    glazing(t,fr,xx+L/24,-.043,1.12,3.09,3.52,'glass2',3,2,'silver')
                    fr.box(t,xx+L/24,-.062,h-4.87,3.66,.17,1.93,'bronze')
            fr.box(g,0,-1.23,h-.17,L+.71,3.14,.55,'white')
        else:
            modular_windows(t,fr,L,0,h,2,grid=5.67,style='office',sill=1.74)
            if j==0 or (u.key.startswith('S4.') and j==1):
                porch(t,fr,min(L-1,14.2),depth=3.35,h=4.62)
            fr.box(g,0,-.3,h-.66,L+.84,.87,.42,'wall')
def northern(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);h=b.h;n=b.n
    foundation(b,g,z)
    if b.form=='digital' and STAGE>=4 and b.name=='南楼':
        import newplans
        newplans.digital(u,b,g,t,r,z)
        return
    if b.form=='digital':
        # N02 玻璃体量，悬挑、弧角和折形中空入口。平面为待核推算。
        isface=b.name=='南楼'
        if isface:
            f.box(g,0,0,9.15,w,d,h-9.15,'glass','roof')
            f.box(g,-7,0,0,w-27,d-4,9.23,'stone','glass3')
            f.box(g,28.6,0,0,10.8,d,h,'glass3')
            f.box(t,0,-d/2-.3,10.1,32,.9,6.1,'steel')
            f.box(t,0,-d/2-.84,10.63,30.7,.43,5.25,'glass5')
            for i in range(5):f.cyl(g,-28.5+i*12,-d/2+1.56,.2,.41,9.5,'granite',18)
            # 入口上方的低挑玻璃盒
            f.box(t,8.2,-d*.5-.76,5.18,23.25,5.4,6.11,'glass3')
            panelgrid(t,f.sub(8.2,-d*.5-3.52),0,0,5.22,23.24,5.86,13,2,'sky')
            f.box(t,8.2,-d*.5-.76,11.21,23.33,5.51,.31,'metal')
            porch(t,f.sub(4,-d*.5),13,.02,'glass',4.46,4.82)
        else:f.box(g,0,0,0,w,d,h,'glass','roof')
        for j,(fr,L) in enumerate(front(x,y,w,d,a,z)):
            num=max(4,int(L/1.74));pitch=L/num
            for k in range(num):
                xx=pitch*(k+.5)-L/2
                low=(16.33 if abs(xx)<16 else 9.28) if isface and j==0 and xx<23 else (9.2 if isface and j==3 else .38)
                fr.box(t,xx,-.054,low,pitch,.17,h-low,['glass','glass3','glass','glass2','glass4'][(k+j)%5])
                fr.box(t,xx-pitch/2,-.3,low,.134,.56,h-low,'metal')
            for k in range(1,n+1):
                if isface and j==0 and k<4:continue
                fr.box(t,0,-.22,h*k/n-.32,L+.34,.47,.24,'silver')
            fr.box(g,0,-.1,h-.13,L+.56,.75,.45,'metal')
        # 弧形转角柱
        if isface:
            for s in [-1,1]:
                f.cyl(g,(w*.5-.6)*s,-d*.5+.63,9.2,1.21,h-9.2,'glass3',26)
    elif b.form=='business':
        f.box(g,0,0,.2,w,d,h-.2,'stone','roof')
        for j,(fr,L) in enumerate(front(x,y,w,d,a,z)):
            if j in [0,2]:
                for k in range(2,n):
                    for s in [-1,1]:
                        ww=16.2 if s<0 else 27.3;px=-18.56 if s<0 else 12.5
                        glazing(t,fr,px,-.15,k*h/n+1.08,ww,1.76,'glass3' if k%2==0 else 'glass',round(ww/1.45),2,'silver',.093)
                        if s>0:fr.box(t,px,-.59,k*h/n+.81,ww+.55,1.25,.39,'limestone')
                    glazing(t,fr,-5.4,-.09,k*h/n+1.16,4.23,1.65,'glass2',3,1,'silver',.09)
                fr.box(g,-5.45,-.38,8.92,6.85,1.1,h-8.62,'wall')
                for k in range(2,n):
                    glazing(t,fr,-5.48,-.99,k*h/n+1.17,4.21,1.58,'glass3',3,1,'steel',.11)
                fr.box(g,7,-1.03,h-.38,42.35,2.17,.81,'stone')
            else:modular_windows(t,fr,L,0,h,n,grid=3.5,style='utility',skip=2)
        if STAGE>=4:
            import northfront
            northfront.office(t,f,w,d,h,n)
        f.box(r,4.11,0,h,36,12,2.7,'stone','roofDark')
        f.box(r,5.37,0,h+2.66,39,13.24,.52,'metal')
    elif b.form=='podium' and STAGE>=4:
        import northfront
        northfront.podium(u,g,t,r,f,w,d,h,a)
    elif b.form=='podium':
        f.box(g,0,0,0,w,d,h,'slate','roof')
        for j,(fr,L) in enumerate(front(x,y,w,d,a,z)):
            modular_windows(t,fr,L,0,h,2,grid=4.09,style='office',sill=.83)
        ff=f.sub(-11.6,-d/2)
        ff.box(g,0,-2.79,0,17.82,6.3,1.04,'granite')
        for s in [-1,1]:ff.box(g,s*8.27,-4.81,.2,.91,.91,5.58,'slate')
        ff.box(g,0,-3.15,5.68,18.4,6.73,1.03,'slate')
        panelgrid(t,ff,0,-.29,1.02,15.87,4.7,10,2,'dark')
        awning(t,ff,0,-3,6.66,18.83,7.1,'steel',.17)
        stair(t,ff,17.41,4,0,1.01,6,y=-9.84)
        glyph('中至大楼 · 院名','工商管理学院',ff.pt(0,-6.61,6.24),10.1,.84,.076,'gold',*unitgroup(u),yaw=a,font='STKAITI.TTF')
    else:
        # 三教从问鼎广场向东望。P21_15 的左部是矮格栅体，中部蓝玻楼梯竖向突出。
        if b.name=='西门厅':
            hh=13.24
            f.box(g,0,0,.19,w,d,hh-.19,'stone2','roof')
            ff=f.sub(-w*.5,0,0,-90)
            # 玻璃后的明暗变化与独立竖格。与外廊留缝
            panelgrid(t,ff,0,-.14,.25,d-.69,hh-.78,13,5,'dark',2,'steel',.081)
            for k in range(45):ff.box(g,-d/2+.34+k*(d-.68)/44,-.54,4.33,.096,.76,hh-4.74,'rust')
            wallframe(g,ff,0,-.26,.08,d+.32,hh+.16,.34,1.74,'stone2')
            porch(t,ff,11.5,depth=2.5,h=3.49,stone='slate')
            ff.box(t,0,-2.82,3.52,11.37,.24,.61,'brick')
            for s in [-1,1]:
                ff.box(g,s*(d*.5-.17),w*.5,.13,.36,w,hh,'stone2')
                for i in range(5):
                    ff.box(t,s*d*.5,3.3+i*3.24,.2,.092,.044,hh-.28,'granite')
            for k in range(4):
                ff.box(t,0,-.99,4.66+k*2.64,d-.93,.031,.046,'brown')
            roofedge(r,f,w,d,hh,'stone',.46)
            return
        f.box(g,0,0,0,w,d,h,'stone2','roof')
        if b.name=='南楼':
            # 西面梯厅和右侧实墙，前后错动
            ff=f.sub(-w*.5,0,0,-90)
            tf=ff.sub(-d*.5-.08,-2.32)
            tf.box(g,0,1.57,0,7.02,5.24,23.59,'stone2','roofDark')
            tf.box(g,0,-1.085,1.38,6.1,.14,21.2,'glass2')
            for k in range(5):
                tf.box(g,-1.82,-1.23,3.22+k*3.82,2.48,.66,.45,'ivory')
                railing(t,tf,-1.82,-1.29,3.71+k*3.82,2.4,.86,'silver',.9,3,.034)
            glazing(t,tf,1.16,-1.72,3.16,3.92,16.8,'azure',4,8,'steel',.072)
            wallframe(g,tf,0,-1.72,.07,7.24,23.94,.49,1.88,'wall')
            ff.box(g,-.92,-1.02,.14,7.52,2.15,h+.63,'wall')
            ff.box(g,5.04,-.19,.14,4.72,1.42,h-.44,'stone2')
            for y0 in range(10):
                ff.box(t,-.88,-2.107,.28+2.24*y0,7.35,.059,.031,'stone')
                ff.box(t,5.04,-.926,.28+2.21*y0,4.61,.057,.039,'granite')
            for j0 in range(3):ff.box(t,-2.93+2.41*j0,-2.108,0,.029,.06,h+.63,'stone')
        if b.name=='中部阶梯厅':
            ff=Frame(73.37,632.14,z,-99)
            ff.box(g,0,3,4,23.2,6.09,11.8,'concrete')
            panelgrid(t,ff,0,-.07,4.31,22.6,11.08,16,4,'dark',2,'steel',.147)
            ff.box(g,0,-.21,4.02,23.7,1.52,.58,'slate')
            ff.box(g,0,-.21,15.54,23.7,1.19,.36,'stone2')
            for j0 in range(6):ff.box(g,-11+4.4*j0,1.14,0,.46,.78,4.16,'granite')
        for j,(fr,L) in enumerate(front(x,y,w,d,a,z)):
            if b.name=='南楼' and j==3:continue
            elif L>26:
                for k in range(n):
                    glazing(t,fr,0,-.05,h*k/n+.86,L-2.52,h/n*.64,'glass2',max(10,int(L/1.64)),1,'steel',.093)
                    fr.box(t,0,-.2,h*(k+1)/n-.39,L+.22,.47,.29,'stone')
                for k in range(1,int(L/3.6)+1):
                    fr.box(g,k*3.6-L/2,-.4,0,.39,.91,h,'ivory')
                if j==0:porch(t,fr,10.8,depth=2.74,h=4.72)
            elif j==3:
                panelgrid(t,fr,0,-.23,1.25,L*.77,h-1.9,7,7,'sky')
                wallframe(g,fr,0,-.9,.18,L-1,h+.34,.83,2.8,'stone2',True)
            else:
                modular_windows(t,fr,L,0,h,n,grid=4.6,style='utility')
        if b.name=='南楼':
            ff=f.sub(-27,-d*.5)
            wallframe(g,ff,0,-1,0,14,h+1.8,1.55,4.1,'stone2')
            panelgrid(t,ff,0,-1.28,.58,11.1,h-1,6,7,'sky')
    roofedge(r,f,w,d,h,'stone',.53)
    if w>32 and b.form!='podium':
        hvac(r,f.sub(w*.18,0),14,5,h+.2,6)
        if b.form!='business':f.box(r,-w*.27,.2,h,6.22,6.21,2.44,'wall','roofDark')
def typical(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);h=b.h
    foundation(b,g,z)
    f.box(g,0,0,0,w,d,h,b.mat,b.roof)
    for j,(fr,L) in enumerate(front(x,y,w,d,a,z)):
        if b.form in ['glasshall','gatehouse']:
            panelgrid(t,fr,0,-.093,.61,L-.31,h-1.13,max(2,int(L/1.63)),max(1,2*b.n),'sky')
            wallframe(g,fr,0,-.19,.03,L+.24,h,.37,.56,'stone2')
        elif b.form=='canteen':
            if STAGE>=9 and u.key=='S5.03' and j==1:continue
            if STAGE>=5 and u.key=='S6.04' and j==3:continue
            for k in range(b.n):
                glazing(t,fr,0,-.088,h*k/b.n+1.09,L-2.32,2.02,'glass2',max(4,int(L/1.82)),2,'silver',.093)
                fr.box(g,0,-.28,h*(k+1)/b.n-.53,L+.59,.91,.38,'ivory')
            for k in range(int(L/5.38)):fr.box(t,(k+.5)*5.38-L/2,-.31,0,.42,.71,h,'stone2')
        else:
            modular_windows(t,fr,L,0,h,b.n,grid=3.5,style='campus' if L>15 else 'utility')
            if j==0 and L>13:porch(t,fr,6.31,depth=1.57,h=3.76)
    if b.form=='canteen':
        if STAGE>=9 and u.key in ('S5.03','N1.03'):
            pass  # 东门改用 P20_08 的非对称入口，北区主入口放在弧形外缘
        elif STAGE>=5 and u.key=='S6.04':
            import living
            living.second(u,g,t,r,f,w,d,h)
        else:
            if u.key=='S6.04':fr=f.sub(-w/2,1,0,-90)
            elif u.key=='S5.03':fr=f.sub(w/2,0,0,90)
            else:fr=f.sub(0,-d/2)
            panelgrid(t,fr,0,-.67,.19,16.34,h-.23,9,6,'sky',5,'metal',.136)
            awning(r,fr,0,-2.2,h+.08,22.8,5.51,'metal',.24,1.14)
            wallframe(g,fr,0,-1.81,.02,18.78,h+.26,.87,4.36,'ivory')
            porch(t,fr,13,depth=4.45,h=4.72)
            if u.key in ['S5.03','S6.04']:
                glyph(u.key+' │ 入口题名',u.label,fr.pt(0,-4.82,4.8),7.4,1.06,.11,'red',*unitgroup(u),yaw=fr.a,font='STKAITI.TTF')
        for side in [-1,1]:
            f.box(r,side*w*.266,0,h,w*.21,d*.44,1.23,'silver','roof')
            hvac(r,f.sub(side*w*.255,0),13,5,h+1.32,4)
    if b.form=='gatehouse':
        f.box(r,0,0,h,w+1.05,d+1.05,.56,'slate')
        f.box(r,0,0,h+.51,w+.26,d+.26,.21,'stone2')
    roofedge(r,f,w,d,h,'wall',.51 if b.form!='gatehouse' else .3)
    if b.form=='entrance':
        panelgrid(t,f.sub(w/2,0,0,90),0,-.16,0,d-.12,h-2,6,3,'normal')
        glyph('萃庐 · 面向东入口','艺术学院',f.pt(w/2+.43,0,h-1.11),6.41,1.05,.095,'gold',*unitgroup(u),yaw=90,font='STKAITI.TTF')
def stand(u,b,g,t,r,z):
    if STAGE>=9:return  # 改由 stand9 分段实体安装
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a)
    if b.form=='canopy':
        f.box(g,0,0,0,w,d,.52,'silver','metalBlue')
        for j in range(6):
            py=(j-2.5)*6.68
            f.box(t,-4.02,py,-4.8,.3,.31,4.83,'steel')
            f.beam(t,(-4,py,-1.93),(4.58,py,0),.17,.23,'steel')
            f.box(t,0,py,-.22,w,.24,.26,'metal')
        return
    for j in range(12):
        xx=(.5-(j+.5)/12)*w
        f.box(g,xx,0,0,w/12+.03,d,(j+1)*.388,'concrete','stone2')
        if 0<j<11:
            for s in [-1,1]:
                f.box(t,xx,s*10.4,(j+1)*.388,.48,17.8,.118,'seating')
                f.box(t,xx,s*29.4,(j+1)*.388,.48,16.2,.108,'stone2')
    for j in range(9):
        f.box(t,4.61,-40+j*10,0,.081,.081,1.13,'steel')
    for h in [.7,1.09]:f.box(t,4.63,0,h,.09,80,.073,'steel')
    for s in [-1,1]:
        ff=f.sub(0,s*38.21,0,-90)
        stair(t,ff,3.1,9.4,.21,4.69,24,y=-4.74)

