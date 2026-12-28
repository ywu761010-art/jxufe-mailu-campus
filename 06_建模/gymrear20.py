"""中跨三洞格栅、车行坡道、北跨后走台和两端小门。F082–087。
不假设坡道后面的地下室平面，门后仅用有进深的暗部。"""
from eaves20 import *
from gymsouth20 import curb,ramp,DX
START=-23.568
GRID=11.226
GATES=[(START+i*GRID+5.343,10.686,BT,4.584-BT)for i in range(3)]
PARKW=6.188
SIDE=Y+10.692
TIP=END-2.76
FIRST=40.574
LAST=72.166
EXT=LAST+8.535
DECK=5.751
OUT=1.209
SMALL=.963
MID='F082 F083 F084 F085'
NORTH='F084 F085 F086 F087'
def upperwindows(t,f,x,z):
    framed(t,f,x,4.467,z,2.702,2,.167,4,'glassGY20','aluminium20',.052)
    for j in range(-1,2):
        f.box(t,x+j*1.117,.092,z+.703,.051,.068,.637,'aluminium20')
    f.box(t,x,.064,z+1.313,4.459,.082,.074,'metal20')
def big(u):
    core=Mesh();g=Mesh();a=Mesh();t=Mesh();f=M
    main=[(Y,PARKW,-.021,4.786)]
    wins=[(START+(i+.32)*GRID+2.2335,4.467,5.879,2.702)for i in (0,1)]
    cols=[(Y-.694+(k-1)*1.672-j*11.09,SMALL,16.512-l*4.314-.735,1.47)
          for j in range(4)for k in range(3)for l in range(3) if not(j==3 and l==2)]
    wall(core,f,CUT,CORNER,-.136,18.248,4.383,GATES+main+wins+cols)
    f.box(core,(CUT+CORNER)/2,8.478,-.104,CORNER-CUT,8.613,18.352,'shadow20')
    # 深跨入口与亮灰小方窗侧壁。基座一层不做连续横窗。
    for i,(x,w,z,h) in enumerate(GATES+main):
        if i==3:continue
        f.box(a,x,2.321,z-.056,w,4.751,.082,'concrete20','shadow20')
        f.box(a,x,3.554,z-.068,w,.142,h+.077,'night20')
        f.box(g,x,.516,z+h-.167,w,.188,.158,'amber20')
        for j in range(4):
            mid=x+(j-1.5)*w/4
            for k in range(16):
                u0=mid+(k/15-.5)*w/4
                f.box(g,u0,.073,z+.289,.033 if k%15 else .057,.048,h-.319,'gymgate20' if k%15 else 'base20')
            for k in (.303,h-.494,h-.08):
                f.box(g,mid,.074,z+k,w/4,.069,.048,'gympost20')
            for s in (-1,1):f.box(g,mid+s*w/12,.084,z-.064,.033,.045,.367,'gymgate20')
        for s in (-1,1):f.box(g,x+s*(w/2-.029),.087,z,.063,.124,h,'gympost20')
    for q,w,z,h in wins:upperwindows(t,f,q,z)
    for q,w,z,h in cols:
        framed(t,f,q,w,z,h,1,.222,1,'glassGY4_20','steel20',.047)
        f.box(t,q,.119,z+h*.664,w,.074,.033,'metal20')
        for s in (-1,1):f.box(t,q+s*(w/2-.018),.085,z-.055,.027,.173,h+.116,'sill20')
        f.box(t,q,.085,z+h,w,.175,.081,'sill20')
    f.box(g,START-.831,-.366,1.754,.957,.698,.849,'aluminium20')
    for i in range(6):f.box(g,START-.831,-.725,1.855+i*.103,.849,.038,.041,'base20')
    for x in (START-.831,12.481,19.942,CORNER-.233):
        f.cyl(g,x,-.07,1.029,.065,8.843 if x>11 else 4.163,'edge20',9)
    f.box(t,2.251,-.051,17.963,55.415,.171,.284,'wallHigh20')
    piece(u,core,'中馆东面','高低退台与三个实洞',0,MID,'室内只留外观咬合所需的进深')
    piece(u,a,'中馆东面','栅后暗部和地坪',0,'F082 F083','不可见房间不复原')
    piece(u,g,'中馆东面','三组铁栅、低窗边管线和室外机',.003,'F082 F083','金属扇、栅格根数和管线均为示意')
    piece(u,t,'中馆东面','三联小窗、分格横窗及浅色窗套',.004,MID,'末组局部被树遮住，缺口及开启方式估算')
def parking(u):
    f=M.sub(Y,0);g=Mesh();t=Mesh();p=Mesh()
    f.box(g,0,4.082,-.117,PARKW,.14,4.911,'night20')
    f.box(g,0,2.043,-.075,PARKW,4.113,.113,'ramp3_20')
    f.box(g,0,2.037,4.109,PARKW,4.083,.097,'base20')
    f.box(g,0,.508,4.118,PARKW,.302,.663,'concrete20')
    f.box(g,0,.025,4.712,PARKW+.218,.124,.111,'sill20')
    for s in (-1,1):
        ff=f.sub(s*(PARKW/2-.101),2.139,0,-s*90)
        framed(g,ff,0,3.852,2.6,1.281,4,.044,1,'glassGY4_20','metal20',.044)
        f.box(g,s*(PARKW/2-.066),.568,.066,.188,.249,4.688,'aluminium20')
    sign='停车场蓝牌'
    f.box(t,0,-.061,4.854,3.817,.166,.895,'gymBlue20')
    for s in (-1,1):
        f.box(t,s*1.869,-.152,4.873,.026,.025,.847,'steel20')
        f.box(t,0,-.152,5.301+s*.424,3.763,.026,.023,'steel20')
    f.box(t,1.532,-.166,4.923,.478,.058,.506,'fitness20')
    letter(u,f,sign,'车行入口上牌','体育馆停车场',.671,-.205,5.531,2.201,.219,'brand20',PARK,'可读字，字体和尺寸近似')
    letter(u,f,sign,'蓝牌右下入口','入口',1.528,-.216,5.228,.397,.167,'gymBlue20',PARK,'下行小字不清，留空')
    for j in (1,2,3,4):
        x=-1.531+j*.608
        p.cylinder(*f.pt(x,-.194,5.168),.029,.054,'brand20',9)
        for i in range(15):
            def pt(a):return (x+.198*sin(tau*a/15),-.185,5.174+.198*cos(tau*a/15))
            pipe(p,f,pt(i),pt(i+1),'gymgrey20',.018,6)
        f.rod(p,(x,-.152,5.174),(x,-.189,5.174),.182,'brand20',16)
    f.box(p,-1.511,-.177,4.93,.47,.031,.717,'glassGY2_20')
    letter(u,f,sign,'停车示意','P',-1.5,-.21,5.293,.303,.477,'brand20',PARK,'左侧被树遮挡，仅作停车图标示意')
    piece(u,g,'中馆东面','车行入口 · 内收段、侧高窗与上梁',.004,PARK,'深度与侧窗数量近似，只复原入口外观')
    piece(u,t,sign,'蓝底和银色边缘',.011,PARK,GAP)
    piece(u,p,sign,'入口图标占位',0,PARK,'未复现不清的数值或通行规定')
    ramp(u,f,PARKW/2,3.851,PARK)
def side(u,f,label,src):
    g=Mesh()
    f.box(g,0,.148,BT,1.311,.073,2.176,'base20')
    for s in (-1,1):
        f.box(g,s*.329,.091,BT+.042,.637,.092,2.128,'gymgate20','metal20')
        for z in (BT+.111,BT+1.09):f.box(g,s*.329,.042,z,.548,.017,.911,'patina20')
        pipe(g,f,(s*.083,-.049,BT+.82),(s*.083,-.049,BT+1.139),'aluminium20',.018,6)
        for z in (.82,1.139):pipe(g,f,(s*.083,-.049,BT+z),(s*.083,.054,BT+z),'aluminium20',.017,6)
    f.box(g,0,-.493,BT+2.824,2.228,1.132,.116,'concrete20','edge20')
    for x in (-.855,.855):f.beam(g,(x,-.988,BT+2.812),(x,-.02,BT+2.67),.065,.088,'metal20')
    f.box(g,0,-.193,BT-.071,1.577,.473,.089,'gymstone20')
    piece(u,g,'北馆小门',label+' · 门斗和小檐',.006,src,'深度、门扇材质和雨棚厚度估算')
def balcony(u):
    f=M
    a=Mesh();g=Mesh();t=Mesh();d=Mesh();r=Mesh()
    low=FIRST-9.047
    upperx=SIDE-1.293-4.467/2
    recessed=SIDE-1.254-4.467*.945/2
    windows=[(upperx,4.467,5.879,2.702),(SIDE,1.32,BT,2.199)]
    for j in range(4):
        for k in range(3):
            x=FIRST+1.442+k*1.672+j*8.364
            windows.append((x,1.047,7.315,1.471));windows.append((x,1.047,10.286,1.423))
    for j in range(3):windows.append((FIRST+6.496+j*8.364,1.206,DECK,2.417))
    wall(a,f,CORNER,FIRST,-.078,9.934,4.265,windows[:2])
    wall(a,f,FIRST,STEP,-.071,13.528,4.265,windows[2:])
    wall(a,N,CORNER,39.178,9.934,17.981,2.839,[(recessed,4.221,15.854,1.238),(recessed,4.221,12.251,1.238)])
    wall(a,N,39.178,FIRST,9.934,14.418,2.839)
    wall(a,N,FIRST,STEP,13.525,14.418,2.839)
    wall(a,N,STEP,END,-.085,14.418,3.136,[(TIP,1.311,BT,2.199)])
    N.box(a,(END+CORNER)/2,5.754,-.216,END-CORNER,6.477,14.633,'wall20')
    N.box(a,(39.178+CORNER)/2,5.751,14.414,39.178-CORNER,6.506,3.582,'wall20')
    for z in (15.854,12.251):framed(g,N,recessed,4.221,z,1.238,3,.134,1,'glassGY20','aluminium20',.049)
    upperwindows(g,f,upperx,5.879)
    for x,w,z,h in windows[2:]:
        framed(g,f,x,w,z,h,1,.114,1 if z==DECK else 2,'glassGY2_20','steel20',.048,z!=DECK)
        if z==DECK:f.box(g,x+.398,.038,z+.849,.052,.061,.214,'aluminium20')
    for j in range(3):
        a0=69.136-j*3.896
        h=10.364+1.328*j
        f.box(t,(STEP+a0)/2,-.284,h,STEP-a0,.591,.449,'wall20','sill20')
        f.box(t,(STEP+a0)/2,-.548,h-.044,STEP-a0,.082,.068,'joint20')
    for a0 in (CORNER,FIRST,STEP):
        f.box(t,a0,1.62,9.893 if a0!=STEP else 0,.097,3.33,3.651 if a0!=STEP else 13.535,'wall20')
    f.box(t,(CORNER+FIRST)/2,-.043,9.87,FIRST-CORNER,.251,.134,'sill20')
    for y in (53.339,65.805,91.726):
        f.cyl(g,y,-.068,BT,.053,4.08,'edge20',9)
        for i in range(4):f.box(g,y,-.044,BT+.179+i*1.012,.134,.194,.048,'joint20')
    side(u,f.sub(SIDE,0),'车口旁小门','F084 F085')
    side(u,N.sub(TIP,0),'东北角退台小门','F087')
    f.box(d,(FIRST+LAST)/2,-OUT/2,DECK-.284,LAST-FIRST,OUT,.284,'wall20','tread20')
    f.box(d,(FIRST+LAST)/2,-OUT+.117,DECK-.461,LAST-FIRST,.236,.468,'wallHigh20')
    for i in range(11):
        q=FIRST+.142+(LAST-FIRST-.284)*i/10
        f.box(d,q,-OUT/2,DECK-.488,.186,OUT,.247,'concrete20')
    # 平台在小门之上沿墙延伸，梯段朝东北低处落地。
    treads(d,f,EXT,77.103,-OUT*.5,OUT-.015,BT,(BT+DECK)/2,13)
    treads(d,f,75.848,LAST,-OUT*.5,OUT-.015,(BT+DECK)/2,DECK,13)
    f.box(d,76.4755,-OUT/2,(BT+DECK)/2-.237,1.261,OUT,.243,'concrete20')
    f.box(d,76.757,-OUT+.115,BT-.023,.199,.221,(DECK-BT)/2,'wall20')
    f.box(d,EXT+.654,-OUT/2,.982,1.326,OUT+.178,BT-.982,'gymstone20','tread20')
    guard(r,f,[(FIRST,-.021,DECK),(FIRST,-OUT+.062,DECK),(LAST,-OUT+.062,DECK),
               (75.848,-OUT+.062,(BT+DECK)/2),(77.103,-OUT+.062,(BT+DECK)/2),(EXT,-OUT+.062,BT+.034)],1.023,'handrail20',2.314,2)
    for i in range(5):
        x=FIRST+(LAST-FIRST)*i/4
        f.box(r,x,-OUT+.061,DECK,.073,.117,1.024,'edge20')
    piece(u,a,'北馆后墙','高层内收和东北角退墙',0,NORTH,'退距、开间与上部接口按多角度合估')
    piece(u,g,'北馆后墙','退台横窗、平台上两排小窗与门扇',.007,NORTH,'部分被树遮住，后段门窗数量估计')
    piece(u,t,'北馆后墙','实墙端部三道向外凸带',.009,'F086 F087 N08_14','左端止点和凸出深度估算')
    piece(u,d,'北侧走台','外挑平台和东北侧下楼梯',.009,'F084 F085 F086','踏步级数、休息台与落点估算')
    piece(u,r,'北侧走台','走台正侧面连续栏杆',.003,'F084 F085 F086','栏高和柱距估算')
def build(u):
    big(u);parking(u);balcony(u)
def shelf(y):
    if y<LOW:return max(.14,AT+(AT-.14)*(y-LOW)/3.48)
    if y<CUT-3.:return AT
    if y<CUT+2.:return AT+(BT-AT)*(y-CUT+3.)/5.
    if y<=END:return BT
    return max(.14,BT-(BT-.14)*(y-END)/4.35)
def base(v):
    if v<=CUT:return S.x
    return M.x if v<=STEP else N.x
def path(x,y):
    return (shelf(y)-.027)+(.158-(shelf(y)-.027))*sat((x-base(y)-1.438)/(curb(y)-base(y)-3.489))
def grade(u):
    """两处车道和健身入口均切除草坡。用沿墙的窄平段衔接门槛。"""
    g=Mesh();t=Mesh();a=Mesh();e=Mesh()
    brk=(-80.964,DX-1.903,DX+1.903,T-3.595,T+3.595,Y-3.307,Y+3.307,END+4.35)
    def side(y,x):
        if y==brk[1] or y==brk[2]:return y
        if y in brk[3:5]:
            return y+(.585 if y>T else -.585)*sat((x-S.x-2.751)/(curb(y)-S.x-2.751))
        if y in brk[5:7]:
            return y+(.758 if y>Y else -.758)*sat((x-M.x-.045)/(curb(y)-M.x-.045))
        return y
    for k,(p,q) in enumerate(zip(brk[::2],brk[1::2])):
        ls=[p]+[r for r in (LOW,CUT-3.,CUT,CUT+2.,STEP,END)if p<r<q]+[q]
        for start,end in zip(ls,ls[1:]):
            n=ceil((end-start)/2.637)
            def row(a):
                x=base((start+end)/2.)
                v=[x-.112,x+1.438,x+2.751,curb(a)-2.051]
                return [(b,side(a,b),path(b,a)) for b in v]
            for i in range(n):
                first,second=row(start+(end-start)*i/n),row(start+(end-start)*(i+1)/n)
                for j in range(3):
                    W.quad(g,[first[j],first[j+1],second[j+1],second[j]],'slope20')
                for flag,edge0 in ((i==0,first),(i==n-1,second)):
                    if not flag:continue
                    for j in range(3):
                        p1,p2=edge0[j],edge0[j+1]
                        W.quad(g,[p1,(*p1[:2],-.021),(*p2[:2],-.021),p2],'slope20')
                p1,p2=first[-1],second[-1]
                W.quad(g,[p1,(*p1[:2],-.019),(*p2[:2],-.019),p2],'grass20')
        # 砌块人行道与路缘。车口留出压低的断口。
        L=side(p,curb(p));R=side(q,curb(q))
        for j in range(ceil((R-L)/1.121)):
            q0=L+(R-L)*j/ceil((R-L)/1.121);q1=L+(R-L)*(j+1)/ceil((R-L)/1.121)
            for i in range(3):
                def pos(y,s):return (curb(y)-2.096+(.675*s),y,.213)
                z1=pos(q0+.007,i);z2=pos(q0+.007,i+.994);z3=pos(q1,i+.994);z4=pos(q1,i)
                W.quad(a,[z1,z2,z3,z4],('edge20','gymgrey20','tread20','gymgrey20')[(i+int(q0*3))%4])
            W.beam(a,(curb(q0)-1.082,q0,.071),(curb(q1)-1.082,q1,.071),2.067,.271,'gymstone20')
            W.beam(a,(curb(q0)-2.156,q0,.147),(curb(q1)-2.156,q1,.147),.126,.159,'metal20')
    for start,end in ((-86.581,-80.964),(END+4.35,117.68)):
        W.beam(a,(curb(start)-1.132,start,.083),(curb(end)-1.132,end,.083),2.108,.241,'gymgrey20')
    # 侧门到路边有疏排的踏石，北端门前只散见几块，保留草隙。
    for x0,y0,num,offset in [(M.x,SIDE,13,2.896),(N.x,TIP,7,-1.489)]:
        for j in range(num):
            f=j/(13.0 if y0==SIDE else 9.5)
            x=x0+.759+f*(curb(y0)-2.811-x0);y=y0+offset*f+.181*sin(6.28*f)
            q=path(x,y)
            W.box(t,x,y,q-.103,.459 if y0==SIDE else .391,1.16 if y0==SIDE else .82,.16,'gymstone20','edge20')
    for x,y in ((149.87,-47.617),(151.113,-44.023),(147.413,100.29),(149.537,102.276)):
        W.cyl(t,x,y,path(x,y)-.111,.342,.172,'flush20',18)
        W.cyl(t,x,y,path(x,y)+.061,.247,.016,'patina20',18)
    for y in (-62.111,-46.007,-23.122,-1.118,18.535,43.221,69.449,95.678):
        pole(e,W.sub(curb(y)-1.918,y,0,90),0,0,.183,5.211)
    for y in (-44.838,34.267,92.171):bins(e,W.sub(curb(y)-1.521,y,0,90),0,0)
    piece(u,g,'馆后坡地','草坡与入口留口',0,'F079 F081 F083 F084 F085 F086 F087','沿街相对高差由门槛、挡墙反推，非测绘标高')
    piece(u,a,'馆后坡地','灰色人行道和石缘断口',0,'F079 F081 F083 F084 F086 F087','宽度和长度估计')
    piece(u,t,'馆后坡地','小门踏石和草坡井座',.009,'F085 F087','小门前少量踏石有遮挡，石板形状和数量待核')
    piece(u,e,'馆后坡地','坡脚矮杆灯和分类筒',.004,'F081 F084 F085 F086 F087','路灯、箱体位置局部按间距延续')
