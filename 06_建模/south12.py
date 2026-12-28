"""v12 宁、静、祥、和。方位以主楼局部坐标表示，正面向外为 -Y。"""
from frame12 import *
from residence12 import stairs
# 外墙砖、顶层底色、金属扶手、梯间边板、山墙
colorset={
 '宁':('brickN12','pale12','railN12','slip12','grey12'),
 '静':('brickJ12','azureJ12','railB12','tealJ12','azureJ12'),
 '祥':('brickX12','capX12','railN12','az12','pale12'),
 '和':('grey12','heBlue12','railH12','tealJ12','china12')}
GROUND=.235
D=1.85
PITCH=6.76
L1='01 主体与楼板'
L2='02 阳台与窗组'
L3='03 梯塔和端面'
L4='04 屋顶与格架'
L5='05 入口与雨篷'
L6='06 架空连廊'
def pair(g,kind,n,h,first,var):
    """交替的设备实墙、后退生活阳台与顶层双扇百叶。两扇小窗与左右两间的阳台相邻。"""
    skin,band,rail,lip,_=colorset[kind]
    he=kind=='和'
    width=PITCH;solid=3.87 if he else 3.92
    p=(h-GROUND)/n
    screen='tileW12' if kind!='宁' else 'china12'
    # 每组的竖向分隔位于两个阳台的对缝。遇店面则二层起，包括可用的底层开口。
    g.box(-width*.5+.027,.802,GROUND+p*first,.137,2.11,h-GROUND-p*first,'slab12')
    for j in range(first,n-1):
        z=GROUND+j*p
        g.box(0,.91,z,solid,1.785,p-.192,skin)
        g.box(0,1.776,z,solid,.214,p-.021,skin)
        g.box(0,-.018,z,.245,.176,p-.196,'jamb12')
        g.box(0,0,z,solid+.045,.175,.12,'tileW12')
        for s in (-1,1):
            x=s*solid*.252
            window(g,A,x,.023,z+p*.615,.628 if he else .71,.442,2,'glassPC12' if (j+var)%3 else 'glassA12','pale12',None,.037,False)
            # 小窗两侧收口、窄缝与横向细砖
            g.box(s*(solid*.5-.021),-.021,z,.048,.08,p-.2,screen)
            lines(g,A,x,-.001,z+.123,solid*.437,p-.38,11,'slip12' if kind!='宁' else 'grey12')
            tx=s*(width+solid)*.25
            window(g,A,tx,D,z+.083,1.315,p-.593,2,('glassPC12','glassSlate12','glassBlue12')[(j+var+int(s))%3],'steel12',.81,.048,False)
            g.box(tx,D-.143,z+.095,.285,.049,.804,'slip12')
            if (var+j+(s>0))%4==1 and j not in (0,n-2):fan(g,A,tx+s*.028,.694,z+.102)
        if j==0 or (he and j==n-2):
            g.box(0,-.067,z,width,.146,.803 if j else .884,'slab12'if j else 'slip12')
            g.box(0,-.084,z+(.8 if j else .88),width,.185,.074,'pale12')
        elif he:
            if j>0:rails(g,A,0,-.127,z,width,1.003,rail,3,3)
        else:
            for s in (-1,1):rails(g,A,s*(width+solid)*.25,-.089,z,(width-solid)*.5+.084,1.013,rail,3,1)
        if j>first or j>0:g.box(0,-.076,z-.189,width,.175,.246,'slab12')
    # 独立顶层设备箱，与下面的双小窗墙有明显深度差。
    z=h-p
    g.box(0,.699,z,width,1.474,p,band)
    g.box(0,.533,z,3.31,1.571,p-.039,skin)
    g.box(0,-.038,z-.206,width,.216,.235,'slab12')
    battens(g,A,0,-.29,z+.568,1.909,p-1.144,16,'strip12',True)
    for s in (-1,1):
        tx=2.465*s
        window(g,A,tx,-.038,z+.788,1.305,p-1.217,2,'glassBlue12' if var else 'glassSlate12','jamb12',.702)
        if s==-1 or var!=2:fan(g,A,tx,-.061,z+.111)
        g.box(s*1.64,-.28,z+.1,.047,.077,p-.128,'pale12')
    if var==1:drain(g,A,-.021,-.185,GROUND+first*p+.076,z,'pale12')
def body(u,g,f,kind,x0,x1,d,h,n,offset=0,ends=(-1,1)):
    # 凹阳台从前缘到门窗约 1.85 m，实墙退后。各楼真实的正、反向开间独立。
    center=(x0+x1)*.5;w=x1-x0;loc=f.sub(center,offset)
    base_slab(u,loc,w,d,g)
    pitch=(h-GROUND)/n
    loc.box(g,0,0,GROUND,w,d-2*D,h-GROUND,'tileW12')
    for j in range(1,n):
        z=GROUND+pitch*j
        loc.box(g,0,0,z-.207,w,d+.102,.207,'slab12')
    for s in ends:
        k=end(loc,w,s)
        k.box(g,0,.114,GROUND,d,.237,h-GROUND,colorset[kind][-1])
        k.box(g,0,.036,h-.241,d,.093,.224,colorset[kind][-1])
def bayrun(u,f,kind,h,n,x0,x1,first,idx,front,names,layers):
    count=max(1,round((x1-x0)/(6.62 if kind!='和' else 7.12)))
    pitch=(x1-x0)/count
    assert 3.7<pitch<10.7,(u.key,x0,x1,pitch)
    for i in range(count):
        x=x0+(i+.5)*pitch;var=(idx+i+int(u.key[-1])+int(front))%3
        tok=('双窗',kind,n,first,var)
        names[0]+=1
        put(u,f.sub(x,0),L2,('南'if front else '北')+f'{names[0]:02} 实墙与阳台',tok,
            lambda g:pair(g,kind,n,h,first,var),(pitch/PITCH,1,1))
    for x in (x0,x1):
        f.box(layers,x,.685,GROUND+first*(h-GROUND)/n,.15,1.75,h-GROUND-first*(h-GROUND)/n,'slab12')
def secret(g,f,x0,x1,h,n,kind,typ=0,skip=0):
    """端间或与连厅相接的实墙段。一个窗间柱的局部构件，典型平窗。"""
    w=x1-x0;mid=(x0+x1)/2;p=(h-GROUND)/n
    f.box(g,mid,.916,GROUND+skip*p,w,1.917,h-GROUND-skip*p,'brickJ12' if kind=='静'else 'grey12'if kind=='宁' else 'china12')
    for j in range(skip,n):
        z=GROUND+j*p
        if j>skip:f.box(g,mid,-.065,z-.147,w,.074,.057,'pale12')
        if typ==3:continue
        if typ in (1,2):
            for s in (-1,1):
                offset=(.24 if typ==1 else .191)*w
                window(g,f,mid+s*offset,-.051,z+(1.84 if typ==1 else .81),min(w*.266,.76 if typ==1 else 1.869),
                      .41 if typ==1 else 1.74,2 if typ==1 else 3,'glassSlate12','pale12',None if typ==1 else .7,.047,True)
        else:
            window(g,f,mid,-.061,z+.936,min(w*.654,3.34),1.665,3,'glassBlue12','pale12',.74,.065)
            if j%2:fan(g,f,mid+.29*w,-.053,z+.157)
def stair(u,g,f,x,w,h,n,kind,front,i,skip=0,blind=False):
    # 外墙的高白梯间为实柱夹深色落地窗。相反一面保留内侧梯间的窄长窗。
    p=(h-GROUND)/n;k=f.sub(x,0);lip=colorset[kind][3]
    bottom=GROUND+skip*p
    if blind:
        k.box(g,0,.585,bottom,w,2.591,h+.55-bottom,'azureJ12')
        for j in range(skip,n):
            window(g,k,0,-.717,GROUND+j*p+1.27,w*.54,.32,2,'glassSlate12','az12',None,.046,False)
        k.box(g,0,.38,h+.56,w+.109,2.24,.09,'tealJ12')
        return
    if not front:
        k.box(g,0,.793,bottom,w,2.196,h-bottom,'tileW12')
        for j in range(skip,n):
            z=GROUND+j*p
            if j==0:
                entrance(g,k,0,-.307,z,w*.67,2.46)
                ledge(g,k,0,-1.1,z+2.682,w+.49,2.118,.186)
                steps(g,k,0,-.5,z,w*.818,2,ground=.078)
            else:window(g,k,0,-.311,z+.695,w*.652,1.861,3,'glassA12','pale12')
        return
    bw=min(1.46,w*.264)
    hw=w-2*bw
    rise=4.3 if kind=='宁' else (3.48 if kind=='祥' else 2.06)
    k.box(g,0,.787,bottom,w,2.271,h-bottom+.82,'pale12')
    k.box(g,0,.785,h-.197,w+.046,5.002,rise-1.126,'jamb12')
    for s in (-1,1):
        k.box(g,s*(w-bw)*.5,.264,bottom,bw,3.609,h+rise-bottom,'jamb12')
        k.box(g,s*(w-bw)*.5,.206,h+rise,bw+.06,3.858,.081,'pale12')
        k.box(g,s*(hw/2+.058),-1.565,bottom,.093,.063,h+rise-.71-bottom,'tileW12')
    for j in range(skip,n):
        z=GROUND+j*p
        if j==0:
            entrance(g,k,0,-.385,z,hw-.295,2.585,4)
            k.box(g,0,-1.03,.045,hw,1.546,.196,'grey12')
            steps(g,k,0,-1.785,z,hw+.181,2,ground=.085)
        else:
            window(g,k,0,-.352,z+.468,hw-.276,p-.731,3,'glassPC12','steel12',.72)
            rails(g,k,0,-1.216,z,hw+.121,.976,'railN12',3,3)
        ledge(g,k,0,-1.215,z+p-.223,hw+.76,2.015,.215,lip,lip)
        k.box(g,0,-2.202,z+p-.108,hw+.708,.069,.047,'pale12')
    # 雨棚上端与双白柱之间下凹。框下有小灯。
    k.box(g,0,-1.095,GROUND+p*(skip+1)-.267,.553,.177,.061,'warmLit12')
def shops(u,g,f,w,h,n,num):
    # A20 物业只给出两栋总数。无文字门楣，与商业街符号和店名无关。
    p=(h-GROUND)/n;span=(w-.56)/num
    f.box(g,0,.738,GROUND,w-.4,2.341,p-.103,'shale12')
    for i in range(num):
        x=(i-(num-1)*.5)*span;k=f.sub(x,-.433)
        k.box(g,0,-.097,GROUND+p-.921,span-.199,.123,.602,'resStone12')
        k.box(g,0,-.167,GROUND+p-.962,span-.159,.158,.051,'chalk12')
        entrance(g,k,0,-.019,GROUND,span-.419,p-1.062,4,'steel12')
        k.box(g,-span*.5,-.031,GROUND,.261,.442,p-.141,'pale12')
    f.box(g,0,-.714,GROUND+p-.265,w+.087,.913,.204,'stair12')
    f.box(g,0,-.624,GROUND-.13,w-.087,.919,.132,'pale12')
def p0(height,n):return (height-GROUND)/n
def row(u,g,f,w,h,n,kind,s):
    front=(s<0)
    out=front if kind!='宁' else (u.key=='S5.02')!=front
    first=int(front and u.key in ['S5.11','S5.12'])
    starts=[q if front else -q for q in stairs[u.key]]
    widths=5.47 if kind=='宁' else 5.92
    start=-w*.5+.257;limit=-start
    names=[0]
    for idx,center in enumerate(sorted(starts)):
        a=center-widths/2;b=center+widths/2
        if idx==0:
            if kind=='宁':secret(g,f,start,a,h-p0(h,n),n-1,kind,1,first)
            elif kind=='静' and front and u.key=='S5.11':bayrun(u,f,kind,h,n,start,a,first,idx,front,names,g)
            else:secret(g,f,start,a,h,n,kind,2,first)
        else:
            bayrun(u,f,kind,h,n,start,a,first,idx,front,names,g)
        stair(u,g,f,center,widths,h,n,kind,out,idx,first,
              out and ((u.key=='S5.12' and center>0) or (u.key=='S5.11' and center<0)))
        start=b
    if kind=='静' and front and u.key=='S5.12':
        bayrun(u,f,kind,h,n,start,limit,first,9,front,names,g)
    elif kind=='宁':secret(g,f,start,limit,h-p0(h,n),n-1,kind,1,first)
    else:secret(g,f,start,limit,h,n,kind,1 if kind!='祥' else 0,first)
    if first:shops(u,g,f,w,h,n,24 if u.key=='S5.11' else 18)
def rearA(u,g,f,w,h,n):
    # 校图定位 A–C 过厅，OSM 的北面折角仅决定退进方向与大体长度。
    x=7.03
    for a,b,p0,mask in [(-59,x,f.sub((x-59)/2,9.15,0,180),1),(x,59,f.sub((x+59)/2,3.07,0,180),0)]:
        l=b-a
        for q in (-1,1):p0.box(g,q*(l/2-.103),.87,GROUND,.209,2.106,h-GROUND,'azureJ12')
        if mask:
            bayrun(u,p0,'静',h,n,-l/2+.223,14.32,0,2,False,[0],g)
            stair(u,g,p0,17.2,5.76,h,n,'静',False,0)
            bayrun(u,p0,'静',h,n,20.08,l/2-.221,0,4,False,[12],g)
        else:
            # 窄翼不再复制一整排深阳台。沿北侧的过廊与厅前实墙、梯窗分开处理。
            secret(g,p0,-l/2+.223,-14.06,h,n,'静',0)
            start=-14.06
            for j in range(6):
                end0=-14.06+(l/2-.223+14.06)*(j+1)/6
                secret(g,p0,start,end0,h,n,'静',2 if j!=5 else 0)
                start=end0
def gable(u,g,t,e,d,h,n,kind,sign):
    step=(h-GROUND)/n
    if kind=='宁':
        # 一食堂一侧山墙是两片独立的浅灰面，中间有贯通竖槽。
        e.box(g,0,-.094,GROUND,d-.452,.23,h-GROUND+.562,'brown12')
        for q in (-1,1):
            a=(d*.5-.57)
            e.box(g,(d*.25+.285)*q,-.38,GROUND,a,.855,h-GROUND+.616,'grey12')
            e.box(g,(d*.25+.285)*q,-.333,h+.619,a+.063,.99,.1,'pale12')
            for j in range(1,n):
                x=q*(.34*d)
                window(g,e,x,-.816,GROUND+j*step+.946,1.598,1.846,2,'glassBlue12','pale12',.711)
                if j==n-1:
                    e.box(g,x,-.819,GROUND+j*step+.49,2.326,.11,.357,'slip12')
        e.box(g,0,-.22,GROUND,.105,.16,h-GROUND+.442,'shale12')
        for j in range(n):e.box(g,0,-.555,GROUND+j*step,1.242,.393,.111,'strip12')
        for q in (-1,1):drain(g,e,q*(d*.5-.195),-.873,.14,h+.49)
    elif kind=='静' and u.key=='S5.11' and sign>0:
        # P20_06 转至 f032、035，格架下方的灰墙有窄窗。被树遮挡处仅续排。
        e.box(g,0,-.10,GROUND,d+.027,.244,h-GROUND+.665,'grey12')
        for q in (-1,1):drain(g,e,q*.471*d,-.292,.147,h+.412)
        for j in range(n):
            e.box(g,0,-.229,j*step+GROUND,d-.051,.037,.064,'pale12')
            window(g,e,-.176*d,-.233,j*step+GROUND+.802,1.487,1.852,2,'glassSlate12','slip12',.64)
        e.box(g,0,-.124,h+.546,d+.11,.396,.165,'jamb12')
        e.box(g,0,-.224,.088,d,.212,.157,'strip12')
    elif kind=='静':
        e.box(g,0,-.102,GROUND,d+.049,.247,h-GROUND+.695,'azureJ12')
        for j in range(n):
            e.box(g,0,-.227,j*step+GROUND,d-.033,.022,.023,'az12')
        for q in (-1,1):e.box(g,q*.43*d,-.259,.144,.049,.087,h+.522,'tealJ12')
        e.box(g,0,-.088,h+.66,d+.087,.396,.083,'capX12')
        e.box(g,0,-.271,.104,d,.134,2.617,'slip12')
    else:
        for q in (-1,1):
            drain(g,e,.387*d*q,-.093,.15,h+.38)
            for j in range(1,n):
                window(g,e,.21*d*q,-.058,GROUND+j*step+1.015,1.667,1.607,2,'glassA12','jamb12',.738)
        e.box(g,0,-.116,.123,1.17,.346,h-.022,'grey12')
def bridge_ning(u):
    g=Mesh();f,w,d,h,n=system(u,1);pitch=h/n
    f.box(g,0,0,-.26,w,d+.48,.512,'stair12')
    for i in range(1,n+1):
        f.box(g,0,0,i*pitch,w+.265,d+.736,.249,'slab12')
        f.box(g,0,0,i*pitch+.235,w+.333,d+.753,.055,'slip12')
    for q in (-1,1):
        p=end(f,w,q)
        for i in range(5):
            x=(i-2)*5.9
            p.box(g,x,.26,0,.448,.526,h,'tileW12')
        for i in (1,2):rails(g,p,0,.22,i*pitch+.236,d,.99,'railN12',3,12)
        for i in (-1,1):window(g,p,i*8.865,.12,.248,5.483,2.836,6,'glassBlue12')
        p.box(g,0,.137,2.719,11.88,.286,.49,'pale12')
        for i in (-1,1):p.box(g,i*2.76,.193,.213,.161,.155,2.486,'iron12')
        p.box(g,0,.149,.156,11.221,.438,.093,'warm')
    record(u,g,L6,'东侧三层入院廊 · 层数推测',.017)
def joined(u):
    # 静庐 A-C 或祥庐 A-B 共用。与主楼重合处留接缝，不另复制一座厅。
    g=Mesh();t=Mesh();f,w,d,h,n=system(u,1);isAC=u.key=='S5.13'
    if not isAC:
        # 端墙夹缝只有约 1 米。按两座白梯塔之间的距离将共厅外立面加宽。
        w=15.67
    base_slab(u,f,w,d,g)
    f.box(g,0,0,.222,w-.223,d-.25,h-.222,'tileW12')
    roof(g,f,w,d,h,.33)
    for q in [-1,1]:
        e=end(f,w,q) if isAC else side(f,d,q)
        length=d if isAC else w
        col=7 if isAC else 4
        for i in range(col+1):
            x=(i-col/2)*length/col
            e.box(g,x,-.036,.204,.247,.368,h-.18,'jamb12')
        if not isAC:
            e.box(g,0,-.117,.205,length-.06,.208,h-.27,'brickX12')
        for j in range(1,n):
            p=h/n
            for i in range(col):
                x=(i+.5-col/2)*length/col
                window(t,e,x,-.213,j*p+(1.027 if not isAC else .54),length/col*.72,p-(1.842 if not isAC else .976),3,'glassBlue12','pale12',.736)
            if not isAC:
                if j in (1,3):fan(t,e,-3.56,-.226,p*j+.164)
                for s in (-1,1):
                    e.box(t,s*3.555,-.228,j*p+.207,.073,.061,2.623,'grey12')
        entrance(t,e,0,-.31,GROUND,5.151,2.599,6)
        for q2 in (-1,1):
            for i in range(3 if isAC else 1):
                window(t,e,(4.934+i*3.41)*q2,-.233,.547,3.229 if isAC else 3.463,2.211,3,'glassSlate12')
        ledge(t,e,0,-1.438,3.045,6.949,2.85,.234,'pale12','steel12')
        e.box(t,0,-1.387,.146,7.11,2.559,.126,'pale12')
        steps(t,e,0,-2.68,.276,7.284,2,ground=.072)
    if not isAC:
        grating(t,f,0,0,h+.065,w+.4,d+.345,2.582,'steel12',1.575)
    record(u,g,L6,'A、C 两翼间过厅' if isAC else '两栋交接的实墙连厅',.024)
    record(u,t,L5,'连厅门窗和挑板' if isAC else '共厅排窗、挑棚和顶架')
def hewall(u):
    # 由内院向西望，窗阵向画面左侧偏一格以内。P21_24 和 M03_03。
    f,w,d,h,n=system(u,1);g=Mesh();t=Mesh()
    base_slab(u,f,w,d,g)
    f.box(g,0,0,GROUND,w,d,h-GROUND,'heBlue12')
    roof(g,f,w,d,h-.313,.261,'heBlue12')
    for q in (-1,1):
        edge=end(f,w,q)
        for j in range(6):
            z=h-2.666-3.125*j
            edge.box(g,0,-.023,z-1.553,d,.061,.028,'az12')
            for i in range(5):
                if q<0 and j==5 and i in (1,2):continue
                x=(i-2)*3.481-1.31
                window(t,edge,x,-.024,z-.685,2.155,1.349,3,'glassSlate12' if (i+j*3)%5 else 'glassBlue12','steel12',None,.059)
        for x in [-11.75,-8.984,7.419,11.24]:edge.box(g,x,-.018,GROUND,.029,.044,h-GROUND,'az12')
        if q<0:
            entrance(t,edge,-3.026,-.032,GROUND,5.663,2.715,6)
            ledge(t,edge,-3.026,-1.337,3.125,7.542,2.797,.204)
            steps(t,edge,-3.026,-.241,GROUND,6.317)
    record(u,g,L6,'西过厅蓝墙与分缝',.012)
    record(u,t,L2,'面院五列六行窗、西侧门')
def hebridge(u):
    # 运动场西望。廊桥洞口不封板，二至七层是开敞外廊，地面留中间通道。
    f,w,d,h,n=system(u,2);g=Mesh();t=Mesh()
    p=(h-GROUND)/n
    f.box(g,0,0,-.294,w+.04,d,.522,'pale12')
    for j in range(2,n+1):
        z=GROUND+p*j
        f.box(g,0,0,z-.249,w+.141,d+.138,.252,'slab12')
        for s in (-1,1):
            e=end(f,w,s)
            if j==n:e.box(g,0,-.024,z-.028,d,.113,.469,'slab12')
            else:
                e.box(t,0,.056,z-.045,d,.145,.674,'tileW12')
                rails(t,e,0,.051,z+.624,d,.441,'steel12',2,11)
        # 顶梁和楼层都有暗色下表面，短向中肋落在柱位上。
        f.box(g,0,0,z-.503,.413,d,.264,'grey12')
    for s in (-1,1):
        e=end(f,w,s)
        for x in (-13.565,-10.47,-3.576,3.576,10.47,13.565):
            e.box(g,x,.168,.11,.39,.481,h+.317,'jamb12')
        for i in (-1,1):
            # 基座两侧高窗与五条百叶；开口与两边楼梯过道分别保留。
            x=i*6.423
            e.box(g,x,-.041,.128,5.677,.581,5.982,'tileW12')
            window(t,e,x,-.36,.442,2.24,3.202,2,'glassA12','pale12',.664)
            battens(t,e,x,-.394,3.956,2.292,1.293,5,'pale12')
            e.box(g,x,-.229,6.009,5.779,.994,.147,'jamb12')
        e.box(g,0,.08,5.601,7.28,.54,.674,'tileW12')
        e.box(g,0,-.217,5.737,1.105,.049,.39,'914852')
        # 保留底层行人门的门扇收纳侧，不据模糊图像添加可读招牌。
        for i in (-1,1):e.box(t,i*3.343,.026,.217,.103,.689,5.387,'iron12')
    # 柱列在门洞两侧连续落地，通道内不放柱或假门。下方门洞近两层高。
    record(u,g,L6,'东端双层高门洞与五层敞廊',.014)
    record(u,t,L6,'过街双高窗与栏带')
def he(u,f,w,d,h,n):
    t=Mesh();g=Mesh();r=Mesh();p=(h-GROUND)/n
    for s in (-1,1):
        e=side(f,d,s);front=s<0
        inside=(front and u.key!='S6.01') or (not front and u.key!='S6.03')
        a,b=(-49.75,49.856) if front else (-49.856,49.75)
        if inside:
            bayrun(u,e,'和',h,n,a,b,0,3,front,[0],g)
        else:
            cc=[0]
            bayrun(u,e,'和',h,n,a,-2.673,0,3,front,cc,g)
            stair(u,g,e,0,5.346,h,n,'和',False,1)
            bayrun(u,e,'和',h,n,2.673,b,0,17,front,cc,g)
        # 东西两头套接，洞口以外实体与末跨梯间。底层与走廊相交处不复制阳台。
        for side0,x0,x1 in [(-1,-w/2+.129,a),(1,b,w/2-.129)]:
            west=side0<0 if front else side0>0
            sign=1 if front else -1
            if not inside:
                secret(t,e,x0,x1,h,n,'和',2 if west else 1)
                continue
            if west:
                e.box(g,(x0+x1)*.5,.861,GROUND,x1-x0,1.992,h-GROUND,'heBlue12')
                e.box(g,sign*(-60.588),-1.42,.112,.57,3.194,h-.12,'tileW12')
                continue
            xx=sign*50.849
            k=e.sub(xx,0)
            k.box(t,0,.654,.107,2.354,2.766,h+.106,'tileW12')
            for j in range(n):
                z=GROUND+j*p
                window(t,k,0,-.745,z+.404,1.785,p-.65,3,'glassPC12','steel12',.616)
                k.box(t,0,-.865,z-.14,2.414,.887,.423,'az12')
            e.box(g,56.11*sign,.841,.135,8.04,2.101,h-.145,'tileW12')
            drain(t,e,59.567*sign,-.358,.164,h+.335)
    for s in (-1,1):
        e=end(f,w,s)
        if s<0:
            for j in range(n):
                window(t,e,-1.46,-.029,GROUND+j*p+.818,2.188,1.62,3,'glassBlue12','pale12')
                if j%2:fan(t,e,-3.235,-.029,GROUND+j*p+.74)
            e.box(g,4.279,-.148,.143,1.13,.538,h+.337,'heBlue12')
            for q in (-1,1):drain(t,e,7.38*q,-.122,.105,h+.275)
        else:
            # P21_23、N93_04。白实墙、两列偏置端窗，顶部金属挑架下退进一层。
            e.box(g,0,-.048,.147,d,.151,h-.12,'china12')
            for j in range(n-1):
                z=GROUND+j*p
                window(t,e,-3.91,-.134,z+.864,1.585,1.455,2,'glassSlate12','chalk12',.724)
                window(t,e,5.878,-.13,z+1.202,1.363,1.146,2,'glassBlue12','pale12',None)
                if j<4 and j%2==1:fan(t,e,-2.216,-.13,z+.184)
                e.box(t,3.621,-.144,z+2.468,9.962,.041,.037,'grey12')
            e.box(g,0,-.347,h-p-.14,d+.21,.734,.263,'tileW12')
            for i in range(4):window(t,e,(i-1.5)*4.37,-.139,h-p+.339,4.131,p-.695,4,'glassBlue12','pale12',.761)
            for i in range(-2,3):
                x=i*4.37
                e.box(t,x,-.873,h-p+.017,.129,.146,p+1.573,'iron12')
                e.beam(t,(x,-.83,h-.83),(x,-2.63,h+1.528),.093,.103,'iron12')
            for q in (-1,1):drain(t,e,8.247*q,-.245,.075,h-.177)
    # 两侧的外廊转角高于格架。跑道视线可见白色双肢、层层楼板与侧护栏。
    for s in (-1,1):
        e=end(f,w,1).sub(s*9.452,.51)
        for i in (-1,1):
            e.box(g,i*1.066,1.65,.138,.243,3.71,h+2.754,'tileW12')
            e.box(t,i*1.066,1.65,h+2.892,.327,3.825,.088,'pale12')
        for j in range(n):
            z=GROUND+p*j
            e.box(g,0,1.614,z+p-.255,2.225,3.863,.249,'slab12')
            if j:rails(t,e,0,.038,z,1.999,.97,'steel12')
            # 楼梯窗柜退进，底层留小侧门
            if j:window(t,e,0,2.23,z+.331,1.65,p-.73,2,'glassPC12','pale12')
            else:entrance(t,e,0,2.23,z,1.54,2.498,2)
            e.box(t,0,2.34,z,2.066,.201,p-.185,'grey12')
    grating(r,f,w/2-3.72,0,h+.054,13.571,d-1.803,1.672,'iron12',1.11)
    # 清单写明共九梯，内院连续栏不擅自截断，梯位仅在屋顶和端间示意。
    for x in stairs[u.key]:
        f.box(r,x,0,h+.06,4.911,5.56,1.184,'pale12')
        ledge(r,f,x,0,h+1.224,5.336,5.878,.162,'jamb12','slip12')
    record(u,g,L3,'和庐端间与院内交接')
    record(u,t,L3,'东山墙、梯窗和排水')
    record(u,r,L4,'东端出挑钢架与楼梯间',.009)
    if u.key!='S6.03':hewall(u);hebridge(u)
def ordinary(u,f,w,d,h,n,kind):
    g=Mesh();t=Mesh();r=Mesh()
    for s in (-1,1):
        if s>0 and u.key=='S5.11':rearA(u,g,f,w,h,n)
        else:row(u,g,side(f,d,s),w,h,n,kind,s)
        e=end(f,w,s)
        if u.key=='S5.11':
            if s<0:e=e.sub(-.175,0);gd=17.95
            else:e=e.sub(-2.865,0);gd=11.87
        else:gd=d
        if kind=='祥' and ((u.key=='S6.11')==(s<0)):continue
        if kind=='宁':gable(u,g,t,e,gd,h-p0(h,n),n-1,kind,s)
        else:gable(u,g,t,e,gd,h,n,kind,s)
        if kind in ('宁','静') and (kind=='宁' or
                (u.key not in ('S5.12','S5.11') and s<0) or (u.key=='S5.11' and s>0)):
            zh=h+.071-(p0(h,n) if kind=='宁' else 0)
            w0=11.911 if kind=='宁' else 11.097
            grating(r,f,s*(w/2-4.143),-2.86 if gd<13 else 0,zh,w0,gd+1.134,
                    4.081 if kind=='宁' else 3.937 if u.key=='S5.11' else 1.665,
                    'iron12' if kind=='宁' else 'slip12' if u.key=='S5.11' else 'steel12',.962)
            if u.key=='S5.11':
                e.box(r,0,6.342,zh,gd-2.755,5.91,3.37,'grey12')
                for j in range(5):
                    e.box(r,0,-.376,zh+.919+j*.579,gd-.726,.087,.079,'steel12')
                    for q in [-1,1]:e.box(r,(gd/2-.373)*q,4.083,zh+.919+j*.579,.08,9.039,.077,'steel12')
                for x in (-5.57,0,5.57):e.box(r,x,-.374,zh,.139,.133,3.957,'steel12')
            if kind=='宁':
                for i in range(5):
                    e.box(r,0,.161,zh+.826+i*.69,gd-.726,.077,.083,'iron12')
                    for j in (-1,1):e.box(r,(gd*.5-.397)*j,4.566,zh+.826+i*.69,.056,9.038,.084,'iron12')
                e.box(r,0,7.346,zh,gd-3.66,4.882,2.92,'brickN12')
                for x in (-5.26,-1.46,1.46,5.26):window(r,e,x,4.842,zh+.856,1.717,1.493,2)
                for x in (-6.06,0,6.06):e.box(r,x,.161,zh,.113,.149,4.119,'iron12')
        if kind=='祥' and u.key=='S6.12' and s==-1:
            # E81_08 北侧转角塔左后方，可见层叠的横向细杆。
            grating(r,f,-w/2+4.486,.11,h+.076,10.62,gd+1.192,3.728,'slip12',1.056)
            e.box(r,0,6.254,h+.052,11.34,5.342,3.143,'grey12')
            for i in range(5):
                e.box(r,0,.219,h+.789+i*.606,gd-.634,.067,.099,'slip12')
                for q in (-1,1):e.box(r,q*(gd/2-.359),4.582,h+.789+i*.606,.106,8.764,.083,'slip12')
            for x in (-6.12,0,6.12):e.box(r,x,.219,h+.117,.107,.127,3.657,'slip12')
    for i,x in enumerate(stairs[u.key]):
        y=(-3.074 if u.key=='S5.11'and x>7 else 0)
        f.box(r,x,y,h+.06,4.479,4.947,1.277,'tileW12')
        ledge(r,f,x,y,h+1.32,4.893,5.405,.191,'jamb12','slip12')
        battens(r,f,x,y-2.517,h+.364,1.981,.664,6,'steel12')
    record(u,g,L3,'南北梯间、端部实墙和首层')
    record(u,r,L4,'梯间屋盖、百叶和端架')
    if u.key=='S5.01':bridge_ning(u)
    if u.key in ('S5.13','S6.11'):joined(u)
def build(u):
    f,w,d,h,n=system(u)
    g=Mesh();r=Mesh();kind=u.label[0]
    if u.key=='S5.11':
        for lo,hi,dy,c in ((-w/2,7.03,17.95,.175),(7.03,w/2,11.87,-2.865)):
            body(u,g,f,kind,lo,hi,dy,h,n,c)
            roof(r,f.sub((lo+hi)/2,c),hi-lo,dy,h,.639,'azureJ12')
    elif kind=='宁':
        # 两端格架下是退进的低一跨，不把整栋改作五层。
        cut=h-p0(h,n)
        core=38.27
        body(u,g,f,kind,-core,core,d,h,n,ends=(-1,1))
        roof(r,f,2*core,d,h,.661,'grey12')
        for s in (-1,1):
            a,b=sorted((s*core,s*w/2))
            body(u,g,f,kind,a,b,d,cut,n-1,ends=(s,))
            roof(r,f.sub((a+b)/2,0),b-a,d,cut,.546,'grey12')
    else:
        body(u,g,f,kind,-w/2,w/2,d,h,n)
        roof(r,f,w,d,h,.632 if kind!='和' else .309,colorset[kind][1])
    record(u,g,L1,'下埋台基、逐层楼板与退墙')
    record(u,r,L4,'泛水、压顶和女儿墙',.012)
    if kind=='和':he(u,f,w,d,h,n)
    else:ordinary(u,f,w,d,h,n,kind)
