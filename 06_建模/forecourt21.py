"""F139 东侧乔木、F152 绿篱和 F153 车棚。北区新宿舍灰砖路按 U21 类推。"""
import random
from math import cos,sin,tau,hypot,radians
from fieldtools15 import *
from kit import buildmesh
def bare(n):
    """东侧树种未知。用低分叉冬枝，与 R39 银杏分开。"""
    g=Mesh()
    r=random.Random(2196+n)
    def pole(a,b,p,q,m='branch15'):
        g.rod(a,b,p,m,6,q)
    pole((0,0,0),(0,0,1.454),.142,.127,'lime15')
    start=(r.uniform(-.096,.096),r.uniform(-.093,.093),2.757)
    pole((0,0,1.451),start,.127,.105,'trunk15')
    for i in range(5):
        a=i*2.412
        d=r.uniform(1.,2.33) if i!=2 else .46
        h=r.uniform(8.7,9.76)
        x,y=d*cos(a),d*sin(a)
        prev=start
        for j in range(6):
            u=(j+1)/6
            p=(x*u**.878+r.uniform(-.167,.167),y*u**.878+r.uniform(-.167,.167),2.757+u*(h-2.757))
            pole(prev,p,.067*(1-.135*j),.058*(1-.149*j))
            if j:
                for s in (-1,1):
                    a1=a+r.uniform(.741,1.661)*s
                    dx,dy=cos(a1),sin(a1)
                    b=(prev[0]+dx*.86,prev[1]+dy*.86,prev[2]+1.096)
                    pole(prev,b,.027,.011)
                    for k in range(4):
                        q=(b[0]+.52*cos(a1+k*1.451),b[1]+.51*sin(a1+k*1.451),b[2]+r.uniform(.38,.98))
                        pole(b,q,.012,.0047)
                        if not k%2:pole(q,(q[0]+.296*dy,q[1]+.208*dx,q[2]+.329),.0061,.0024)
            prev=p
    return buildmesh('三教东侧 · 冬枝 '+str(n),g.v,g.f,g.mi,list(g.keys),g.sm)
def shelter(u,t,b,g):
    # 车棚位于右侧停车区和左侧分段红绿篱之间，留出前方步道。
    p=Frame(138.589,702.287,5.55,88.55)
    r=Mesh()
    for x in (-4.303,.0,4.303):
        p.box(r,x,1.343,.177,.081,.11,2.563,'iron16')
        p.box(r,x,1.343,.176,.186,.199,.221,'stone21')
        p.beam(r,(x,1.354,1.994),(x,.286,2.58),.076,.089,'trim21')
        p.box(r,x,0,2.654,.096,3.266,.1,'fin21')
    for i in range(8):
        a=i*3.324/8-1.662
        end=(i+1)*3.324/8-1.662
        def base(y):return 2.848-.051*y*y
        z=base(a);zz=base(end)
        p.beam(r,(0,a,z),(0,end,zz),8.895,.042,'soffit21')
        for s in (-1,1):p.beam(r,(s*4.432,a,z),(s*4.432,end,zz),.052,.117,'fin21')
    for y in (-1.644,.011,1.644):p.box(r,0,y,2.792-.051*y*y,8.921,.049,.064,'cap21')
    for z in (-6.816,5.278):
        p.box(g,z,2.279,.062,3.212 if z<0 else 6.09,1.126,.256,'curb16')
        clipped(b,p,z,2.282,.287,3.23 if z<0 else 6.084,.945,.784,263 if z<0 else 264,True)
    p.box(g,-1.804,2.279,.06,5.921,1.14,.251,'curb16')
    clipped(b,p,-1.804,2.28,.289,5.811,.929,.769,251,True)
    # 低墙下的压边、车轮止挡和靠外停车口的边线。
    for i in range(13):p.box(t,-6.298+i*.978,-1.393,.177,.037,.923,.018,'cap21')
    p.box(t,.129,1.01,.177,13.319,.113,.144,'stone21')
    piece(u,r,'06 前场停车','弧顶车棚与三组斜撑',src='F153 F152',limit='以招牌和二层窗为背景定位。棚长、柱数、弧度、边道宽度估计。')
    return p
def crossing(yard,side,north):
    a=(7.4+3.139)
    if side==-1 and north or side==1 and not north:
        origin=(145.,465.);end=(275.,444.);width=4.3;code='R47'
    elif not north:
        origin=(137.,414.);end=(267.,393.);width=4.7;code='R49'
    else:
        origin=(153.973,514.813);end=(288.107,495.564);width=7.4;code='R44'
    dx,dy=end[0]-origin[0],end[1]-origin[1]
    v=(-dy/hypot(dx,dy),dx/hypot(dx,dy))
    offset=(yard.x-origin[0])*v[0]+(yard.y-origin[1])*v[1]
    cosine=yard.c*v[1]-yard.s*v[0]
    along=(abs(offset)-width/2)/cosine
    return a,along,code
def entries(k):
    from frame12 import system
    u=units[k]
    f=system(u,1)[0]
    for s in (-1,1):
        g,t,b=Mesh(),Mesh(),Mesh()
        a,d,ref=crossing(f,s,k=='N4.05')
        e=f.sub(0,0,0,0 if s<0 else 180)
        # 预留首级投影。门侧较宽，至路边收窄，两端接实。
        for i,(low,high,w) in enumerate(((a,12.725,9.75),(12.725,d+.044,5.442))):
            n=max(3,round((high-low)/.682))
            nx=14 if not i else 8
            e.box(g,0,-(low+high)*.5,-.098,w,high-low+.014,.229,'pave21')
            for j in range(n):
                e.box(t,0,-low-(high-low)*(j+.5)/n,.126,w,.014,.012,'stone21')
            for j in range(1,nx):
                e.box(t,-w*.5+j*w/nx,-(low+high)*.5,.126,.014,high-low,.013,'stone21')
            for side in [-1,1]:
                e.box(t,side*(w/2+.044),-(low+high)*.5,.066,.136,high-low,.078,'stone21')
                if i and high-low>3:
                    hedge(b,e.sub(side*(w/2+1.12),-(low+high)*.5,0,90),0,0,.043,high-low-1.83,.927,.565,'holly15',i+13*s+side)
                    e.box(t,side*(w/2+.485),-(low+high)*.5,.032,.174,high-low-1.684,.132,'curb16')
        for side in (-1,1):
            e.box(t,side*3.666,-12.639,.135,2.166,.139,.035,'stone21')
            bush(b,e,side*5.877,-11.577,.082,.786,1.116,'olive15',side*s)
        label='南' if s<0 else '北'
        for m,title in [(g,'灰砖前坪'),(t,'条缝和收边'),(b,'侧篱与球灌木')]:
            piece(u,m,'07 共厅外坪',label+'口至 '+ref+' · '+title,src='U21 N01_05 F128 F130',limit='常规入口铺地由用户确认。本组走向、长度、两侧绿带及道路接点按方案与模型类推。')
def add():
    for k in ('N4.05','N4.09'):entries(k)
    from campus16 import C
    u=units['N1.02']
    g,t=Mesh(),Mesh()
    # 绿化贴北路缘，避免伸进 R42 车道。入口开口保留。F152 临时车辆不逐一复制。
    for x,w in [(16.971,6.45),(35.925,4.21),(40.651,4.853)]:
        C.box(t,x,-21.395,.078,w,1.166,.152,'flag21')
        clipped(g,C,x,-21.455,.154,w-.07,.947,.711,131+round(x*3))
    frontage(g,t,C)
    for x in (19.885,33.611,42.591):
        C.box(t,x,-20.38,.097,.486,.456,.31,'curb16')
        C.cyl(t,x,-20.38,.39,.092,4.71,'fin21',10,.047)
        for s in (-1,1):
            C.rod(t,(x,-20.38,5.061),(x+.829*s,-20.38,5.414),.043,'fin21')
            C.box(t,x+.883*s,-20.388,5.358,.541,.223,.116,'trim21','cap21')
    piece(u,g,'04 两列泊车','靠路树池外的低篱',src='F152',limit='形制取现场，位置贴模型北缘。绿带的实际退距与路宽未测。')
    piece(u,t,'04 两列泊车','双头灯和绿带收口',src='F152 F153',limit='双头灯按远景估排，灯数、灯高及准确间距待核。')
def roadside(u,f,g,t):
    # F149 三教北翼。三辆车均为无牌尺度物，整排的车位数未经测量。
    slab(g,f,-43.115,-15.504,31.928,2.79,.17,'slate15')
    slab(g,f,-43.115,-12.602,32.006,2.996,.179,'paving15')
    tile(t,f,-43.115,-12.602,32.006,2.996,.179,42,4,'tile15')
    f.box(t,-43.16,-14.031,.162,31.971,.177,.113,'curb16')
    for j in range(6):
        x=-28.656-j*5.975
        f.box(t,x,-15.56,.171,.088,2.513,.013,'line15')
        if j!=5:f.box(t,x-2.997,-16.791,.171,5.933,.078,.014,'line15')
    for x in (-29.14,-36.96,-47.82,-52.08):
        for s in (-1,1):
            f.box(t,x+s*.628,-13.121,.178,.086,1.487,.083,'curb16')
            f.box(t,x,-13.121+s*.691,.178,1.29,.111,.082,'curb16')
        f.box(t,x,-13.121,.175,1.19,1.346,.019,'ink15')
        for k in range(12):
            for s in (-1,1):
                f.box(t,x-.531+k*.097,-13.121+s*.468,.189,.062,.391,.011,'slate15')
    for j,x in enumerate((-37.684,-49.419,-55.531)):
        car(u,f.sub(x,-15.54,.171,90),2+j,'F149','12 北翼路侧')
def clipped(g,f,x,y,z,w,d,h,seed,red=False):
    rng=random.Random(seed)
    f.box(g,x,y,z+.01,w-.127,d-.136,h-.132,'wine15'if red else'holly15')
    for i in range(round(w/.326)):
        for j in (-1,0,1):
            col=rng.choice(['wine15','wine15','holly15','holly15','holly15','ball15'] if red else ['holly15','holly15','ball15'])
            dx=(i+.5)*w/round(w/.326)-.5*w
            u,y1=x+dx+rng.uniform(-.047,.047),y+(d/2-.194)*j+rng.uniform(-.058,.058)
            g.ball(*f.pt(u,y1,z+h-.154+rng.uniform(-.021,.016)),.279,.27,.157,col,6,4,noise=.23,R=rng,smooth=False)
def frontage(g,t,f):
    # F152 树列东段跨过人行开口。F150 东塔前不另加高树遮蔽檐角。
    f.box(t,52.966,-20.661,.073,10.176,2.68,.191,'curb16')
    for s in (-1,1):
        f.box(t,52.966,-20.661+s*1.284,.219,10.176,.127,.109,'upper16')
    for j in range(2):
        clipped(g,f,52.962,-21.215+j*1.134,.228,9.984,1.114,.814,315+j,True)
    # 乔木在植栽层独立放置，便于在无树层查入口。
    # 三处排水箅按现场可见做法估排。
    for x in (20.359,34.211,41.024):
        f.box(t,x,-21.954,.159,.628,.272,.086,'iron15')
        for j in range(10):f.box(t,x-.266+j*.059,-21.954,.239,.033,.18,.009,'slate15')
def eastlot(u,f,g,t):
    # F153 右前景和 F154 左前景。只估排数，留出入口和场内转弯的间隔。
    for i in range(10):
        f.box(t,-33.769+.911*i,-5.483,.177,.044,2.064,.017,'line15')
        if i in (4,9):continue
        moto(u,f.sub(-33.304+.911*i,-5.417+sin(i*.865)*.11,.184,169+12*sin(i)),1+i,'F153','06 前场停车')
    for i in range(5):
        f.box(t,-22.995+i*2.769,-1.737,.179,.063,4.914,.018,'line15')
        if i==4:continue
        f.box(g,-21.579+i*2.769,.316,.179,1.617,.146,.114,'curb16')
        if i in (0,3):
            car(u,f.sub(-21.579+i*2.769,-1.718,.182,180),i+3,'F153 F154','06 前场停车')
