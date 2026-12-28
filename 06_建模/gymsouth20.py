"""南馆。F079–082 双侧外梯、卷帘门和独立的蓝牌入口。"""
from eaves20 import *
DX=-74.30
CX=DX+4.698
RIGHT=15.436
LAND=5.175
V=2.805
A=3.72
B=A+3.607
C=B+1.813
D=C+3.607
BAND=8.988
UP=11.313
def face(u):
    core=Mesh();g=Mesh();t=Mesh();n=Mesh()
    small=[(T+s*12.666,1.257,2.780,1.738)for s in (-1,1)]+[(-32.184,1.206,2.42,1.88),(-26.607,1.17,2.409,1.855)]
    ops=[(DX,1.808,AT,2.094),(CX,1.863,AT,3.248),(T,6.924,.09,3.302),(T,5.868,LAND,2.977)]+small
    wall(core,S,LOW,CUT,-.111,14.681,2.056,ops)
    S.box(core,(LOW+CUT)/2,5.513,.023,CUT-LOW,6.991,14.659,'wall20')
    for x,w,z,h in small:barred(g,S,x,z,w,h)
    wall(core,F,-RIGHT,RIGHT,4.654,UP+.107,.253,[(0,5.868,LAND,2.977)],'wall20',-.238)
    framed(t,F,0,5.868,LAND,2.977,5,-.087,1,'glassGY2_20','joint20',.056,False)
    # 一组银框玻璃门套和拉闸。上方保留透亮气窗。
    for x in (-1.937,0,1.937):F.box(t,x,-.262,LAND,.115,.142,2.427,'edge20')
    F.box(t,0,-.248,LAND+2.357,4.014,.152,.141,'edge20')
    for i in range(23):F.box(t,(i-11)*.158,-.36,LAND+.013,.026,.019,2.278,'steel20')
    for h in (.111,.719,1.397,2.017,2.259):F.box(t,0,-.36,LAND+h,3.561,.037,.023,'steel20')
    for s in (-1,1):
        for j in range(7):
            x=s*(3.87+1.726*j)
            z=5.473 if j!=3 else 5.418
            w=1.532 if j!=3 else .783
            if j==3:continue
            F.box(g,x,-.267,z,w,.096,BAND-z,'green20' if j%2 else 'greenLight20')
            for r in (-1,1):F.box(g,x+r*(w/2-.011),-.324,z,.038,.033,BAND-z,'ledger20')
            for k in range(13):F.box(g,x,-.32,z+(k+1)*.246,w-.047,.009,.012,'ledger20')
        for x,w in ((2.782,5.413),(8.473,5.498),(13.306,3.313)):
            framed(g,F,s*x,w,BAND+.051,UP-BAND-.103,3,-.281,3,'glassGY20','aluminium20',.05,False)
    for z in (4.646,8.908,UP):
        F.box(g,0,-.173,z,2*RIGHT+.11,.410,.124,'wallHigh20')
    for j in range(2):F.box(g,-3.991,-.171,11.494+j*1.355,22.886-j*5.116,.524,.812,'wall20')
    S.box(g,DX+.425,-.118,11.705,7.207,.32,.478,'band20')
    for x in (LOW+.493,CUT-.362):
        S.box(t,x,-.031,.366,.154,.116,14.295,'edge20')
        S.cyl(t,x,-.141,.291,.063,14.612,'concrete20',8)
    piece(u,core,'南馆东墙','凸窗窗台与分层洞口',0,STAIR,'低窗宽、门洞深度和北端墙角按投影推定')
    piece(u,g,'南馆东墙','绿灰竖片、横窗和低窗栅',.005,STAIR,'条数、部分被树木挡住的细窗估算')
    piece(u,t,'南馆东墙','上层深蓝玻璃门、收叠栅与雨水管',.004,'F080 F081','扇数和出水口简化')
def entrance(u):
    a=Mesh();b=Mesh();g=Mesh();f=S.sub(DX,0)
    framed(a,f,0,1.808,AT,2.094,2,.136,1,'glassGY4_20','joint20',.026,False)
    for s in [-1,1]:
        f.box(a,s*.124,.056,1.865,.036,.053,.416,'metal20')
        f.box(a,s*.186,.042,2.224,.25,.023,.217,'page15')
    f.box(b,0,-.129,3.927,5.104,.194,1.191,'gymSign20')
    f.box(b,0,-.113,3.902,5.136,.177,.046,'aluminium20')
    # 仅复现可辨三字，末字被树遮挡。不以相近店名补字。
    letter(u,f,'南端蓝牌','入口招牌 · 可读部分','璞瑜健',.071,-.247,4.523,2.743,.593,'brand20','F079 F080','余字遮挡，字形与字距近似')
    for r in (((-1.981,4.837),(-1.493,4.749),(-1.704,4.498),(-1.958,4.363),(-2.217,4.117)),
              ((-1.859,4.581),(-1.719,4.505),(-1.431,4.504),(-1.639,4.226))):
        for (x,z),(dx,dz) in zip(r,r[1:]):f.rod(b,(x,-.244,z),(dx,-.244,dz),.036,'brand20',8,.053)
    b.ball(*f.pt(-1.388,-.256,4.789),.032,.083,.083,'brand20',8,6)
    f.box(a,4.698,1.486,AT,1.859,.124,3.248,'shadow20')
    f.box(a,4.698,.75,AT-.038,1.865,1.56,.038,'tread20')
    for s in (-1,1):f.box(a,4.698+s*.842,.221,AT,.09,.217,3.124,'base20')
    # 灰石步道由人行道起，先微升再上五级。前方保留开放铺装。
    f.box(g,1.634,-.618,.024,8.978,1.311,AT-.024,'gymstone20','tread20')
    for i in range(5):
        f.box(g,0,-1.281-(i+.5)*.331,.066,3.482,.335,AT-.066-.137*(i+1),'gymstone20','tread20')
        f.box(g,0,-1.281-(i+.94)*.331,AT-.137*(i+1)-.018,3.459,.045,.019,'edge20')
    for s in (-1,1):
        f.beam(g,(1.836*s,-1.245,AT+.062),(1.836*s,-3.03,.322),.166,.264,'flush20')
        f.beam(g,(1.836*s,-3.03,.322),(1.836*s,-10.018,.222),.166,.17,'flush20')
    f.beam(g,(0,-2.936,.191),(0,-10.159,.082),3.581,.254,'gymstone20')
    for j in range(11):
        y=3.017+j*.664
        f.box(g,0,-y,.318-(y-2.936)*.015,3.49,.015,.004,'stone15')
    piece(u,a,'南端蓝牌','玻璃双门与迭入的侧口',.012,'F079 F080','深色门非透视部分，内侧按浅龛收口')
    piece(u,b,'南端蓝牌','青蓝底板与白色运动剪影',.008,'F079 F080','图形简化，末字未补')
    piece(u,g,'南端蓝牌','门前灰石短阶和坡面',.007,'F079','级数、坡度和路侧接头估算')
def stairs(u):
    g=Mesh();p=Mesh();c=Mesh();rails=Mesh();f=F
    f.box(g,0,-V/2,LAND-.338,A*2,V,.338,'wall20','tread20')
    f.box(g,0,-V+.054,LAND-.596,A*2,.233,.594,'wallHigh20')
    f.box(g,0,-V/2,LAND-.492,.204,V,.194,'wallHigh20')
    rest=(AT+LAND)*.5
    for s in (-1,1):
        f.box(g,s*(A-.152),-V/2,.104,.304,V,LAND-.36,'wall20')
        f.box(g,s*(C-.111),-V/2,AT-.421,.232,V,rest-AT+.318,'wall20')
        f.box(g,s*(B+C)*.5,-V/2,rest-.201,C-B+.006,V,.201,'concrete20','tread20')
        f.box(g,s*(D+.692),-V/2,.206,1.391,V+.124,AT-.206,'wall20','tread20')
        for x,x1,z,q in ((D,C,AT,rest),(B,A,rest,LAND)):
            treads(p,f,s*x,s*x1,-V/2,V-.045,z,q,12)
            f.beam(p,(s*x,-V+.087,z-.031),(s*x1,-V+.087,q-.031),.203,.358,'wallHigh20')
        f.box(p,s*(B+C)/2,-V+.087,rest-.188,C-B,.208,.293,'wallHigh20')
        for y in (-V+.118,-.161):
            guard(rails,f,[(s*D,y,AT+.055),(s*C,y,rest+.098),(s*B,y,rest+.098),
                           (s*A,y,LAND),(s*3.449,y,LAND)],.973,'handrail20',1.897,3,.029)
            f.box(rails,s*D,y,AT-.092,.083,.12,.251,'concrete20')
    guard(rails,f,[(-3.449,-V+.118,LAND),(3.449,-V+.118,LAND)],.973,'handrail20',1.585,3,.029)
    # 玻璃顶、钢肋与斜向拉杆
    hz=LAND+3.699
    for i in range(8):
        f.box(c,(i-3.5)*.961,-1.311,hz-.107,.947,2.424,.092,'awning20' if i%2 else 'canopy2_20')
    for j in range(-4,5):
        f.box(c,j*.961,-1.244,hz-.153,.057,2.542,.16,'steel20')
        if j in (-3,-1,1,3):
            pipe(c,f,(j*.961,-.267,hz+1.646),(j*.961,-2.15,hz+.012),'aluminium20',.021)
            f.box(c,j*.961,-.37,hz+1.536,.133,.18,.206,'metal20')
    f.box(c,0,-2.502,hz-.148,7.819,.084,.158,'ledger20')
    piece(u,g,'外梯与卷帘门','上层平台、梯柱和两段休息台',.014,STAIR,GAP)
    piece(u,p,'外梯与卷帘门','两边各两跑上升的石梯与封边梁',.008,STAIR,'按每跑十二级估计')
    piece(u,rails,'外梯与卷帘门','平台与外梯不锈钢护栏',.003,STAIR,'上沿与踏步间距估算')
    piece(u,c,'外梯与卷帘门','蓝灰玻璃雨棚和四道斜拉',.004,'F081','透明度与斜撑锚点估算')
def curb(y):
    return 160.038+(y+92.421)*(1.863/214.846)-4.65
def grid(g,f,x,y,w,d,z,step=1.14):
    # 每根交叉线按实际矩形裁切，防止末端越出黄框。
    for s in (-1,1):
        f.box(g,x+w*s/2,y,z,.082,d+.043,.002,'yellow20')
        f.box(g,x,y+d*s/2,z,w,.082,.002,'yellow20')
        for j in range(-18,19):
            val=step*j
            a=max(-w/2,val-d/2);b=min(w/2,val+d/2)
            if a>=b-.08:continue
            f.beam(g,(x+a,y+s*(a-val),z+.002),(x+b,y+s*(b-val),z+.002),.079,.002,'yellow20')
def ramp(u,f,hw,mouth,src,first=False):
    g=Mesh();t=Mesh();p=Mesh()
    d=curb(f.y)-f.x
    edge=2.751 if first else .045
    bottom=.113 if first else .031;top=.142
    v0=(AT if first else BT)+.023
    ext=.369
    def floor(v):return bottom+(top-bottom)*v/d
    for s in (-1,1):
        def point(t,offset=0):
            return (s*(hw+(mouth-hw)*max(0,(t-edge)/(d-edge))+offset),-t)
        def rect(v):
            mid=v0+(max(.188,v0*.177)-v0)*max(0,(v-edge)/(d-edge-.561))
            corners=[(*point(v),-.048),(*point(v),mid),(*point(v,.203),mid),(*point(v,.203),-.048)]
            return [f.pt(*pt) for pt in (corners if s>0 else corners[::-1])]
        prismrail(g,rect(0),rect(edge),'ramp2_20')
        prismrail(g,rect(edge),rect(d-.561),'ramp2_20')
        pipe(t,f,(*point(edge,.106),v0+.014),(*point(d-.561,.106),max(.188,v0*.177)+.014),'patina20',.052)
        # 两壁底端浅色标边，坡外为灰色日常车道。
        for a,b in [(0,edge),(edge,d-.026)]:
            f.beam(p,(*point(a,-.236),floor(a)+.004),(*point(b,-.236),floor(b)+.004),.118,.01,'line15')
    for a,b in ((0,edge),(edge,d+.013)):
        hw1=hw if b==edge else mouth
        f.quad(g,[(-hw1,-b,floor(b)),(hw1,-b,floor(b)),(hw,-a,floor(a)),(-hw,-a,floor(a))],'ramp20' if b==edge else 'ramp2_20')
    if first:
        # 门外排水缝与黑黄凸条，入口不添车辆。
        f.box(t,0,-6.272,floor(6.272)-.004,6.738,.159,.01,'base20')
        for i in range(20):
            f.box(t,(i-9.5)*.326,-6.131,floor(6.131)+.003,.323,.231,.043,'warning20' if i%2 else 'dark20')
        f.beam(p,(0,-.193,floor(.193)+.006),(0,-d,top+.006),.026,.006,'base20')
    for i in range(6):
        v=1.221+i*(d-2.045)/6
        f.box(p,0,-v,floor(v),hw*2-.864,.039,.007,'ledger20' if first else 'yellow20')
    grid(p,f,0,-d-2.645,8.77 if first else 7.331,4.915,.1298)
    tag='南端卷帘门' if first else '停车场入口'
    piece(u,g,'坡道与铺装',tag+' · 绿坡和斜降挡墙',0,src,'坡度和挡墙退距估计')
    piece(u,t,'坡道与铺装',tag+' · 墙顶和门外接缝',.004,src,'门外接缝和挡墙尺寸推定')
    piece(u,p,'坡道与铺装',tag+' · 减速线及路面斜格',0,src,'地面线形作外观示意')
def gate(u):
    g=Mesh();t=Mesh();f=F
    f.box(g,0,.049,3.224,6.892,.159,1.427,'wall20')
    for s in (-1,1):
        f.box(g,2.368*s,-.049,.031,1.695,.164,3.126,'concrete20')
        f.box(g,1.468*s,-.113,.076,.191,.167,3.139,'base20')
    f.box(g,0,-.084,3.121,6.824,.111,.06,'base20')
    f.box(g,0,-.145,3.136,4.376,.231,.175,'joint20')
    f.box(t,0,-.047,.081,2.938,.088,3.046,'door20')
    for k in range(38):
        f.box(t,0,-.107,.101+k*.079,2.786,.033,.047,'joint20')
        f.box(t,0,-.133,.102+k*.079,2.783,.025,.013,'steel20')
    piece(u,g,'外梯与卷帘门','梯下灰白门套与顶边',.006,'F079 F080 F081','上挂箱和门套宽度拟合')
    piece(u,t,'外梯与卷帘门','灰色卷帘门与横片',.003,'F081','卷片间距估算，未对室内用途作判断')
    ramp(u,f,3.382,3.962,'F079 F080 F081',True)
def build(u):
    face(u);entrance(u);stairs(u);gate(u)
