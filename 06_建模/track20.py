"""田径场的直跑区、沿边台座、内场与围挡。跑道长轴向北。"""
from eaves20 import *
from math import asin
import westfield20 as roof
import recreation
EAST=275.811
EDGE=168.656
NORTH=300.292
SOUTH=119.789
POLES=273.098
HEIGHTS=(14.210,15.575,14.210)
D=1.783
YP=209.924
SN='F096 F097 F098 F099'
chars='为祖国健康工  十年'
def ysign(j):return YP+.904+(4-j)*7.51
palette.update(dict(
    flaggrey20='8a8781',fence20='677a72',fence2_20='34453c',mesh20='8d9694',grassedge20='43582f',track20='923a3a',
    flagBar20='c0bfb6',flagWall20='b7b0a3',flagStep20='ad9f90',flagTop20='baaea1',flagRed20='9a3038',
    paint20='efe7d9',b20='4783ad',r20='cd795d',taxi20='c6a45b',pales20='9c9894',standPaver20='737976'))
def arcs(g,t,x,y,z):
    for s in (-1,1):
        # 不再使用与球场相交的两个圆环。弓形区弦线贴球门线外。
        def point(dx):
            a=asin((52.08-42.195)/36.419)+dx*(pi-2*asin((52.08-42.195)/36.419))
            return (x+36.419*cos(a),y+s*(42.195+36.419*sin(a)))
        g.prism([point(i/137)for i in range(138)],z+.184,.016,'track20')
    # 内外圈都留下连续草坪带。向东西端对齐围栏，靠通道处低于地砖。
    g.box(222.369,210,z+.048,106.77,180.287,.081,'westGrass20')
    g.box(173.395,210,z+.046,9.638,179.868,.12,'westGrass20')
    # 做平直道延长线以西草坪，跑道端头以外不截出高低带。
    g.box(222.249,210,z+.093,107.041,180.819,.069,'westGrass20')
    g.box(273.651,210,z+.034,4.061,177.562,.132,'westGrass20')
    for x0,x1,y0,y1 in ((168.871,176.528,139,151.911),(168.913,177.771,264.096,270.414)):
        g.box((x0+x1)/2,(y0+y1)/2,z+.026,x1-x0,y1-y0,.173,'westGrass20')
    # 草坪与直道间窄排边。短标按近照中的彩色走向示意。
    for i in range(8):
        x0=x-46.26+1.22*(i+.5)
        for k,y0 in enumerate((194.476,221.311,223.726)):
            t.box(x0,y0,z+.1771,.247,.109,.003,'b20' if k!=2 else 'taxi20')
def barrier(g,f,w,h=2.99,mesh=False):
    n=ceil(w/(3.354 if mesh else 4.304))
    for j in range(n+1):
        k=w*(j/n-.5)
        if mesh:f.cyl(g,k,0,.011,.061,h+.123,'fence20',8)
        else:f.box(g,k,0,.041,.258,.276,h+.134,'flagWall20')
    for z in (.146,h-.043):
        f.box(g,0,0,z,w,.089,.087,'fence20' if mesh else 'fence2_20')
    if not mesh:
        f.box(g,0,0,.041,w,.332,.244,'flaggrey20')
        for j in range(round(w/.203)):
            k=-w/2+.123+.203*j
            f.box(g,k,0,.234,.023,.026,h-.241,'fence2_20')
        f.box(g,0,0,h-.291,w,.053,.051,'fence2_20')
    else:
        # 菱格斜丝每段截到上下边，防止夹进门洞或侧墙。
        for s in (-1,1):
            i=0
            while True:
                u=i*.297-h
                if u>=w:break
                a=max(.198,-u);b=min(h,w-u)
                if a+.045<b:
                    p=(-w/2+u+a,0,a if s>0 else h+.198-a)
                    q=(-w/2+u+b,0,b if s>0 else h+.198-b)
                    f.beam(g,p,q,.013,.013,'mesh20')
                i+=1
def perimeter(u):
    g=Mesh();p=Mesh()
    barrier(g,Frame(EAST,(SOUTH+NORTH)/2,Z+.091,-90),NORTH-SOUTH,2.917)
    for v in (NORTH,SOUTH):
        barrier(g,Frame((EDGE+EAST)/2,v,Z+.098),EAST-EDGE,2.735)
    for y0,y1 in ((SOUTH,139.),(143.,152.),(264.,281.),(285.39,NORTH)):
        barrier(p,Frame(EDGE,(y0+y1)/2,Z+.147,90),y1-y0,4.518,True)
    piece(u,g,'田径场边界','场东竖栏与两端围栏',.002,SN+' I01 F095','竖杆与柱距估计。南北端遮挡简化')
    piece(u,p,'田径场边界','看台两端的铁丝网',.002,'F088 F090 F095 F100','网眼放大，开口按园路示意')
    g=Mesh();p=Mesh()
    # 保留看台外端的临路高杆。靠主席台一侧不放落地灯柱。
    for i,(x,y,z) in enumerate(((273.874,113.291,16.007),)):
        W.cyl(g,x,y,.093,.191,z,'metal20',12,.088)
        W.cyl(g,x,y,.063,.256,.328,'standPaver20',12)
        fr=Frame(x,y,Z,-134.)
        fr.box(p,0,0,z-4.008,.842,.413,4.008,'joint20')
        for j in range(3):
            fr.box(p,0,-.214,z-.675-1.324*j,.719,.056,1.213,'shadow20')
        fr.cyl(p,0,0,z,.093,1.643,'metal20',10,.055)
        for s in (-1,1):
            fr.rod(p,(0,0,z+.238),(s*.688,0,z+.722),.038,'steel20',7)
            fr.rod(p,(s*.688,0,z+.722),(s*1.075,0,z+.622),.031,'steel20',7)
    piece(u,g,'田径场边界','南端树带外高杆',.003,'F098 F099 P20_07','底部被遮，落点和数量示意')
    piece(u,p,'田径场边界','高杆上部竖件与双侧挑臂',.004,'F099','仅取轮廓，不确定用途')
def poles(u):
    g=Mesh();p=Mesh();t=Mesh()
    f=Frame(POLES,YP,Z,-90)
    for j in range(3):f.box(g,0,-.116*j,.117,7.286-.481*j,2.358-.452*j,.227+j*.133,'flagStep20','flagTop20')
    for j,h in enumerate(HEIGHTS):
        y=(j-1)*D
        f.box(g,y,-.035,.59,.443,.469,.427,'flaggrey20','flagTop20')
        f.cyl(p,y,-.035,.877,.083,h-.877,'metal20',14,.046)
        p.ball(*f.pt(y,-.035,h),.073,.068,.082,'orb20',9,6)
        pipe(p,f,(y+.107,-.046,1.398),(y+.073,-.039,h-.089),'flaggrey20',.008,5)
    piece(u,g,'东侧旗台','低矮石台与杆座',.008,'F096 F097','旗台踏步、颜色与尺寸估计')
    piece(u,p,'东侧旗台','三根旗杆 · 中间较高',.005,'F096 F097','间距及高度估计，保留拍摄时空杆')
    f=Frame(EAST-.184,0,Z,-90)
    for i,c in enumerate(chars):
        title='围栏字牌 '+str(i+1)
        y=-ysign(i)
        f.box(t,y,0,.894,1.981,.072,1.32,'flagRed20')
        for v in (-.637,.637):f.box(t,y,-.049,1.554+v,1.972,.036,.031,'westRed20')
        if c!=' ':
            letter(u,f,'东侧红牌',title,c,y,-.077,1.554,1.168,1.089,'paint20',SN,'手写体改用相近黑体，字距按远景估算',.025,'simhei.ttf')
    piece(u,t,'东侧红牌','东侧红底单字牌 · 第七八块不补全',.007,SN,'两处仅有局部笔画，留红底。旗杆后为康字，板间距与总数估计')
def movable(u):
    for j,(x,y,rot) in enumerate(((255.776,219.066,-88.483),(256.127,178.491,-62.607),(252.481,162.377,-61.052),(193.21,178.739,84.8))):
        f=Frame(x,y,Z+.209,rot);g=Mesh();w=5.088;h=2.064
        f.box(g,0,0,h,w+.107,.104,.102,'line15')
        for k in (-1,1):
            q=k*w/2
            f.box(g,q,0,0,.104,.104,h,'line15')
            f.beam(g,(q,0,h),(q,1.416,.133),.074,.082,'metal20')
            f.box(g,q,.708,.047,.089,1.54,.081,'line15')
            f.rod(g,(q-.069,1.41,.082),(q+.061,1.41,.082),.094,'darkMesh20',9)
        f.box(g,0,1.401,.022,w,.081,.116,'edge20')
        for k in range(1,25):
            q=-w/2+w*k/25
            f.beam(g,(q,0,h),(q,1.416,.13),.013,.015,'edge20')
        for k in range(10):f.box(g,0,(k+.5)*.1416,.139+(h-.135)*(.95-k/10),w,.016,.014,'edge20')
        piece(u,g,'场边可移动物',f'活动小球门 {j+1}',.002,SN+' F092','数量、网眼和位置作场景示意，未固定到比赛线')
def build(u):
    perimeter(u);poles(u);movable(u)
