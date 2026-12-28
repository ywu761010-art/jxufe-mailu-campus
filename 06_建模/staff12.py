"""教工宿舍。C08_01 与 H01_01 同一航拍，P20_06 仅露出广场一侧的屋顶。
不把典型单元、阳台、屋顶小构件当作可逐栋清点的实物。
"""
from frame12 import *
Z=.231
def pitched(f,w,d,h,t):
    r=Mesh()
    b=d/2+.446
    a=w/2+.48
    u=a-b*.696
    roofhip(r,f,w+.155,d+.092,h,t,'terr12',.696)
    # 两侧金属瓦楞、挂檐天沟、斜脊。把横向分段按屋面宽度排开。
    for q in (-1,1):
        f.box(r,0,b*q,h-.067,2*a+.193,.153,.202,'terrShade12')
        f.box(r,0,b*q,h+.049,2*a+.016,.128,.086,'ridge12')
        f.box(r,0,(b-.163)*q,h-.244,2*a-.131,.451,.168,'jamb12')
        f.box(r,a*q,0,h-.065,.133,2*b,.197,'terrShade12')
        for s in (-1,1):
            f.beam(r,(a*q,b*s,h+.064),(u*q,.135*s,h+t+.067),.186,.143,'ridge12')
        for k in range(-int(u/.676),int(u/.676)+1):
            f.beam(r,(k*.676,b*q,h+.027),(k*.676,.142*q,h+t+.027),.032,.038,'ridge12')
        for i in range(1,8):
            v=i/8
            f.box(r,0,q*(b*(1-v)+.14*v),h+t*v+.012,2*(a*(1-v)+u*v),.044,.029,'terrShade12')
    f.box(r,0,0,h+t+.05,2*u+.364,.465,.114,'ridge12')
    # 靠广场的远照上能辨认沿脊小凸处，轮廓和开窗只按同类推绘。
    for x in [-w*.215,w*.215]:
        f.box(r,x,3.237,h-.018,2.124,3.013,t-.057,'tileW12')
        for i in [-1,1]:
            f.beam(r,(x+i*1.367,3.208,h+t-.09),(x,3.208,h+t+.694),3.326,.142,'terrShade12')
        # 山花两端封板。
        for y in [1.752,4.718]:
            pts=[(x-1.094,y,h+t-.14),(x+1.094,y,h+t-.14),(x,y,h+t+.637)]
            f.quad(r,pts if y<3 else list(reversed(pts)),'tileW12')
        battens(r,f.sub(x,4.765,0,180),0,-.018,h+t-.663,1.142,.832,6,'shale12')
    return r
def flats(u,k,f,w,d,h):
    # 长条楼的航拍投影有五组重复退进，对应的屋顶用窄分缝和短竖墙衔接。
    g=Mesh();roof(g,f,w,d,h,.57,'pale12')
    for i in range(k):
        x=(i+.5-k/2)*w/k
        f.box(g,x,2.163,h+.023,3.363,3.02,.752,'pale12')
        ledge(g,f,x,2.151,h+.769,3.711,3.657,.174,'tileW12','slip12')
        if i:
            f.box(g,x-w/(2*k),.044,h+.02,.162,d-.441,.526,'pale12')
        for j in (-1,1):f.box(g,x+j*5.237,-.04,h+.087,.083,d-.697,.035,'grey12')
    record(u,g,'04 屋面','长楼平顶分缝与低梯间')
def frontbay(g,wide,var):
    # 一组开间由两列阳台及相邻外墙窗组成。只按航拍的凹凸和轮廓处理。
    width=18.2 if wide else 13.35
    p=(19.68-Z)/6
    span=3.671 if wide else 3.04
    x0=4.691 if wide else 3.531
    tone='china12' if not wide else 'tileW12'
    for j in range(6):
        z=Z+p*j
        for q in (-1,1):
            x=x0*q
            window(g,A,x,0,z+.227,span-.243,2.354,3,'glassBlue12'if (j+var)%3 else 'glassA12','pale12',.791,.051)
            if wide:
                window(g,A,7.538*q,-.04,z+.73,1.255,1.733,2,'glassSlate12','pale12',.75)
                g.box(x,-1.148,z,span+.444,2.252,.208,'tileW12')
                g.box(x,-2.247,z+.145,span+.345,.216,.448,'tileW12')
                rails(g,A,x,-2.231,z+.557,span+.214,.619,'iron12',3,5)
                for s in (-1,1):
                    g.box(x+s*(span+.092)*.5,-1.151,z,.293,2.356,p,'slab12')
                g.box(x,-2.157,z+p-.237,span+.459,.475,.272,'north12')
            else:
                g.box(x,-.733,z+.031,span+.121,1.61,.227,'slab12')
                g.box(x,-1.475,z+.221,span+.122,.141,.398,'pale12')
                rails(g,A,x,-1.457,z+.621,span+.096,.642,'iron12',3,5)
                for s in (-1,1):
                    g.box(x+s*(span/2),-.748,z+.211,.148,1.538,.424,tone)
                    g.box(x+s*(span/2),-.772,z+.652,.11,1.557,.523,'glassWhite12')
                    g.box(x+s*(span/2),-.772,z+1.186,.099,1.578,.057,'iron12')
                g.box(x+1.284*q,-1.479,z,.192,.191,p,'jamb12')
                window(g,A,q*5.813,-.014,z+.891,1.032,1.722,2,'glassSlate12','pale12',.71,.042)
        # 槛墙与浅凹窗中部、有限的挂架外机
        window(g,A,0,-.013,z+.812,2.665 if not wide else 3.679,1.772,3,'glassA12' if j%4==0 else 'glassBlue12','pale12',.731)
        if (var+j)%3!=1:fan(g,A,.773 if j%2 else -.765,-.155,z+.173)
    drain(g,A,width/2-.127,-.131,Z,19.633)
def backbay(g,wide,var):
    width=18.2 if wide else 13.35
    # P20_06 广场望西，梯间中轴与两旁白墙上都有小窗。
    for j in range(6):
        p=(19.68-Z)/6;z=Z+p*j
        for s in (-1,1):
            for i in range(2 if not wide else 3):
                x=s*(2.816+i*(2.622 if not wide else 2.527))
                window(g,A,x,-.057,z+.938,1.487 if not i else 1.764,1.615,2 if not i else 3,
                       'glassSlate12' if (var+j+i)%4 else 'glassA12','pale12',.722,.049)
                if i==0 and (j+var+s)%3==1:fan(g,A,x+.442*s,-.062,z+.273,.717)
        if j:
            g.box(0,-.429,z,2.847,1.291,p,'china12')
            window(g,A,0,-1.092,z+.426,1.874,2.115,3,'glassBlue12','pale12',.711)
            g.box(0,-1.294,z+.153,2.815,.664,.115,'pale12')
        else:
            entrance(g,A,0,-.037,Z,2.667,2.587,2,'ink12')
            ledge(g,A,0,-1.43,2.93,3.489,2.917,.246,'tileW12','slip12')
            g.box(0,-1.129,.084,3.167,2.322,.166,'stair12')
            g.box(0,-1.757,2.879,.547,.251,.052,'warmLit12')
            steps(g,A,0,-2.273,.25,3.188,2)
    for q in (-1,1):
        g.box(1.486*q,-.561,Z,.218,1.269,19.55,'jamb12')
        drain(g,A,q*1.694,-.265,.162,19.53,'grey12')
def build(u):
    i=int(u.key[-1]);wide=i==5
    f,w,d,h,n=system(u)
    c=Mesh();g=Mesh();k=5 if wide else 3
    base_slab(u,f,w,d,c,Z)
    f.box(c,0,0,Z,w,d,h-Z,'tileW12' if wide else 'slab12')
    for j in range(6):
        f.box(c,0,0,Z+(j+1)*(h-Z)/6-.167,w+.075,d+.065,.134,'north12')
    for q in (-1,1):
        e=end(f,w,q)
        e.box(g,0,-.085,.178,d,.179,1.104,'slip12')
        e.box(g,0,-.09,h-.373,d+.284,.506,.368,'pale12')
        for s in (-1,1):drain(g,e,s*(d/2-.387),-.171,.167,h-.324)
        if not wide:
            for j in range(6):
                z=Z+(h-Z)*j/6
                window(g,e,-.163,-.063,z+1.336,1.588,1.148,2,'glassSlate12','pale12',None)
                if j%2==0:fan(g,e,1.239,-.026,z+.546)
        else:
            e.box(g,1.104,-.031,.122,.163,.158,h-.224,'pale12')
            for j in range(1,6):
                e.box(g,0,-.04,Z+(h-Z)*j/6,d,.12,.044,'pale12')
        m=side(f,d,q)
        for j in range(k):
            at=(j+(1-k)*.5)*w/k;var=(i+j)%3
            draw=frontbay if q<0 else backbay
            put(u,m.sub(at,0),'02 朝南阳台'if q<0 else '03 入户与梯窗',
               ('南立面' if q<0 else '北立面')+str(j+1)+' 单元',
               ('教工',wide,q,var),lambda m:draw(m,wide,var),(w/k/(18.2 if wide else 13.35),1,1))
    record(u,c,'01 主体','基底与层间分缝')
    record(u,g,'01 主体','东西两端与落水管')
    if wide:flats(u,k,f,w,d,h)
    else:
        mesh=pitched(f,w,d,h,2.311)
        record(u,mesh,'04 屋面','红坡屋面、斜脊、檐沟与小山花')
