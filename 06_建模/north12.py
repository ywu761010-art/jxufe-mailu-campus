"""北区。1/2 采用早期验收照片和建筑高度，3/4/7/8 对照南北长立面与东山墙。
5/6/9/10 仍按建设处效果图表现，尤其不能把幕墙、楼号方向作为已竣工实景。
"""
from frame12 import *
from residence12 import stairs
G=.225
L1='01 主体与楼板'
L2='02 两向窗格'
L3='03 端部与梯间'
L4='04 女儿墙与顶架'
L5='05 门厅与雨篷'
L6='06 组间共用厅'
# 全部为每面视觉模数，首层会跳过门厅所在跨。和实际房间数的统计口径不同。
bays={1:16,2:17,3:15,4:16,7:13,8:14,5:11,6:11,9:11,10:11}
def mullion(g,x,y,z,w,height,color):
    g.box(x,y,z,w,.183,height,color)
    g.box(x,y-.08,z+.134,w+.028,.074,height-.273,'steel12')
def oldbay(g,style,peak,var,first):
    width=3.65;h=peak-2.221
    p=(h-G)/6;front12=style=='验收面';opposite=style=='背面'
    col='darkN12' if front12 else 'northW12' if not opposite else 'north12'
    # 窗面退进；立柱从地面砖裙向上连续到檐边。
    half=width/2
    for j in range(first,6):
        z=G+p*j
        brick=style=='砖裙' and j==0
        tone='stoneN12' if brick else col
        light=('glassSlate12','glassBlue12','glassPC12','glassA12')[(var*2+j)%4]
        if front12:
            g.box(0,.514,z,width,.285,p-.021,'tileN12')
            g.box(0,.055,z-.047,width,.738,.635,'tileN12')
            g.box(0,.287,z+p-.462,width,.475,.47,'darkN12')
            # 大窗亮子、窄侧窗及白色竖扁条。
            window(g,A,-.424,.308,z+.694,2.048,p-1.125,2,light,'ink12',.76,.057,False)
            window(g,A,1.101,.294,z+.694,.523,p-1.125,1,'glassPC12','charN12',.756,.051,False)
            g.box(gapx(var),-.084,z+.372,.127,.641,p-.417,'chalk12')
            # 验收照中窗面带下亮子，浅色竖压条跳出深色水平窗下槛。
            g.box(-.424,.209,z+1.29,2.074,.068,.045,'chalk12')
            g.box(-.424,.256,z+.872,2.009,.038,.32,'glassA12' if var!=1 else 'glassPC12')
            g.box(-.404,.18,z+.711,.045,.071,p-1.21,'slip12')
            g.box(.744,.168,z+.637,.223,.398,p-1.051,'darkN12')
            g.box(-half+.108,.091,z,.278,.677,p,'darkN12')
            g.box(-.045,-.246,z+.629,width-.157,.177,.052,'tileN12')
            g.box(.077,.088,z+p-.422,width-.181,.18,.092,'tileN12')
            if var==2 and j in (2,4):
                g.box(-.102,.189,z+1.071,.908,.036,1.226,'glassA12')
                g.box(-.591,.174,z+1.076,.056,.053,1.251,'ink12')
        else:
            # P21_25 的宽窄相间窗、空调格栅与栏板。底排局部深砖仅外推至同向翼。
            g.box(0,.603,z,width,.303,p,'pale12')
            g.box(0,.165,z,width,.642,.355,tone)
            g.box(0,.137,z+p-.416,width,.661,.417,tone)
            g.box(-half+.063,-.016,z,.322,.727,p,tone)
            g.box(.723,.029,z,.31,.752,p,tone)
            g.box(1.681,.009,z,.326,.785,p,tone)
            window(g,A,-.482,.35,z+.784,1.923,p-1.131,2,light,'charN12',.794,.049)
            window(g,A,1.183,.326,z+.427,.518,p-.883,1,'glassSlate12','iron12',.73,.062,False)
            battens(g,A,-.488,.185,z+.151,1.902,.638,4,'louN12')
            g.box(-.482,.032,z+.774,2.006,.501,.071,'dark12')
            if opposite:
                rails(g,A,-.48,.041,z+.784,1.944,.393,'iron12',2,3)
                if j in (0,3) and var<2:fan(g,A,.952,-.399,z+.164)
            else:
                g.box(-.5,.104,z+p-.328,2.012,.505,.058,'northW12')
                # 明暗两片倾出的通风窗，避免每格都一模一样
                if (var+j)%6==1:
                    g.box(-1.001,.188,z+.887,.853,.032,1.336,'glassA12')
                    g.box(-1.001,.176,z+.881,.921,.071,.066,'steel12')
            if brick:
                for k in range(9):
                    for x in (-1.7,.724,1.681):
                        g.box(x,-.389,z+(k+.38)*.344,.237,.018,.13,'brown12' if k%2 else 'bronzeN12')
                lines(g,A,0,-.213,z+p-.437,width,.449,3,'tileN12')
                lines(g,A,0,-.185,z,width,.347,2,'tileN12')
def gapx(var):
    return 1.532 if var!=2 else 1.467
def eave(g,f,w,d,h,col):
    roof(g,f,w,d,h-.159,.406,col)
    for q in (-1,1):
        e=side(f,d,q)
        e.box(g,0,-.064,h-.576,w,.414,.832,col)
        e.box(g,0,-.193,h+.218,w+.051,.283,.123,'slip12')
        e.box(g,0,-.125,h+.32,w+.084,.431,.068,'steel12')
def entry1(u,f,at,w,p,tone):
    # TB48_08 白色外框与成列窄竖板占据入口一侧。只做底层，以上另保留标准窗。
    g=Mesh();t=Mesh();k=f.sub(at,0)
    h=p+.33
    k.box(g,0,.411,G,w,.585,h-.218,'stoneN12')
    for q in (-1,1):k.box(g,q*w*.475,-.544,G,w*.051,1.986,h,'chalk12')
    k.box(g,0,-.566,h-.316,w+.11,2.024,.536,'chalk12')
    k.box(g,0,-1.526,h-.373,w+.07,.139,.089,'pale12')
    k.box(g,0,-.726,.101,w-.082,2.167,.193,'grey12')
    for j in range(6):
        x=-w*.419+j*w*.064
        k.box(g,x,-.796,G,.376 if j not in(0,5) else .429,1.669,h-G-.124,'chalk12')
        k.box(g,x,-1.631,G,.375,.046,h-G-.291,'jamb12')
    center=w*.238
    entrance(t,k,center,.113,G+.072,w*.313,h-.791,6,'charN12')
    for j in range(5):
        window(t,k,w*(-.415+j*.072),.1,G+.574,w*.062,h-1.444,1,'glassPC12','steel12',.792)
    for x in [-w*.026,w*.044]:
        window(t,k,x,.102,G+.695,w*.058,h-1.309,1,'glassBlue12','ink12')
    steps(t,k,center,-1.735,G+.062,w*.43,2,ground=.078)
    # 侧坡道缓升，竖杆下面各有落点。
    head=w/2-.206
    k.beam(t,(head+2.18,-2.218,.078),(head-1.579,-2.218,.218),1.033,.148,'pale12')
    for j in range(4):
        x=head-1.56+1.24*j
        k.box(t,x,-2.722,.18-j*.043,.043,.04,.941,'steel12')
    k.rod(t,(head-1.56,-2.72,1.12),(head+2.16,-2.72,.989),.029,'iron12',8)
    for j in range(3):
        k.box(t,center+(j-1)*1.617,-.712,h-.383,.417,.294,.068,'warmLit12')
    record(u,g,L5,'入口白框与六片竖墙',.021)
    record(u,t,L5,'退入门扇、台阶和短坡道')
def entry2(u,f,at,w,p,col):
    g=Mesh();k=f.sub(at,0);z=G+p
    k.box(g,0,.687,G,w,.261,p,'pale12')
    for q in (-1,1):
        k.box(g,q*(w/2-.31),-.329,.084,.64,1.789,z-.107,col)
        window(g,k,q*w*.343,.492,G+.508,w*.136,2.012,2)
    k.box(g,0,-.293,z-.453,w+.21,2.29,.492,col)
    k.box(g,0,-1.338,z-.085,w+.362,.433,.145,'steel12')
    k.box(g,0,-.356,.053,w,1.911,G-.046,'stair12')
    entrance(g,k,0,.507,G,w*.486,2.604,6,'iron12')
    for j in (-1,0,1):k.box(g,j*1.445,-.803,z-.504,.29,.174,.051,'warmLit12')
    steps(g,k,0,-1.281,G,w-.848,2)
    record(u,g,L5,'下凹门厅、侧窗与短檐',.013)
def east1(u,f,w,d,h,peak,q):
    # 转角立体玻璃带与侧面白底脚。视图里能看见一条侧返，不用贴图冒充折面。
    e=end(f,w,q);g=Mesh();t=Mesh();z0=G
    p=(h-G)/6
    for s in (-1,1):
        isfront=q*s<0;b=8.21 if isfront else 5.684
        x=s*(d-b)/2
        if STAGE>=24 and not isfront:
            # The solid return reached 1.978 m down the rear wall, passing through
            # the first recessed window. Retain the corner and step the block back.
            e.box(g,x-s*.324,.947,G,b-.648,2.062,h+.251-G,'coolN12')
            e.box(g,s*(d-.648)*.5,.193,G,.648,.554,h+.251-G,'coolN12')
        else:
            e.box(g,x,.947,G,b,2.062,h+.251-G,'slip12' if isfront else 'coolN12')
        for j in range(6):
            z=G+j*p
            if j==0 and q>0:e.box(g,x,-.181,G,b+.017,.333,p+.112,'chalk12')
            if isfront:
                for t0 in (.13,.22):
                    e.box(t,x,-.101,z+t0,b-.038,.042,.036,'pale12' if j else 'grey12')
            else:
                e.box(g,x,-.16,z-.117,b,.317,.241,'slab12')
                e.box(g,x,-.204,z+.116,b,.191,.04,'grey12')
    at=1.263*q;wide=5.129
    e.box(g,at,.441,G,wide+.043,1.064,peak-G-.038,'charN12')
    for j in range(7):
        z=G+j*p;glh=p-.428 if j<6 else peak-h-.168
        e.box(g,at,-.352,z,wide+.149,.652,glh,'ink12')
        window(t,e,at,-.671,z+.052,wide-.049,glh-.059,4,('glassBlue12','glassSlate12','glassA12')[j%3],'charN12',.665,.054,False)
        # 沿立面的窗框分格和窗下腰板，转角两片相接。
        if j<6:
            e.box(t,at,-.785,z+.649,wide,.088,.095,'charN12')
            for n0 in range(4):
                xx=at+(.25*n0-.375)*wide
                e.box(t,xx,-.744,z+.066,.25*wide-.087,.048,.544,'glassPC12' if (j+n0)%3 else 'glassA12')
                e.box(t,xx,-.768,z+.729,.044,.063,glh-.853,'ink12')
                if (j+n0)%3==1:e.box(t,xx+.268,-.765,z+1.03,.41,.044,.787,'glassPane12')
        for a in (-1,1):
            r=e.sub(at+a*(wide/2+.058),-.32,0,a*90)
            window(t,r,0,0,z+.059,.624,glh-.101,1,'glassBlue12','ink12',.676,.045,False,False)
        if j<6:
            ledge(g,e,at,-.335,z+p-.444,wide+.234,.923,.454,'chalk12','slip12')
            e.box(t,at,-.781,z+p-.407,wide+.199,.146,.071,'pale12')
    # 顶层玻璃高出檐线，向内折回屋面的短面也有竖格。
    for a in (-1,1):
        r=e.sub(at+a*(wide/2+.075),1.512,h,a*90)
        window(t,r,0,-.048,.117,3.521,peak-h-.26,4,'glassSlate12','charN12',.624,.069,False)
    e.box(g,at,1.209,h-.124,wide+.132,3.864,peak-h+.029,'coolN12')
    e.box(g,at,1.174,peak-.092,wide+.314,4.049,.092,'charN12')
    for j in range(4):
        e.box(t,at,3.131,peak-.183-j*.412,wide-.247,.069,.146,'grey12')
    record(u,g,L3,('东'if q>0 else '西')+'端实墙、转角玻璃带和反梁',.013)
    record(u,t,L3,('东'if q>0 else '西')+'端转角窗框与压条')
def east2(u,f,w,d,h,peak,q):
    g=Mesh();t=Mesh();e=end(f,w,q);p=(h-G)/6
    # DB18_08、N03_07：楼端不是一块整板，竖塔间是带栏板的内退平台。
    offset=1.917*q
    for s in (-1,1):
        tall=q*s>0
        width=d/2-1.61-s*offset
        x=s*(d/2-width*.5)
        face=-.478 if tall else -.116
        zt=peak if tall else h+.405
        e.box(g,x,1.357+face,G,width,2.746,zt-G-.072,'northW12')
        e.box(g,x,1.358+face,zt-.086,width+.092,2.833,.086,'slip12')
        for j in range(6+int(tall)):
            z=G+p*j
            xx=s*(5.133 if tall else 7.697)
            glh=(peak-z-.633) if j==6 else p-.282
            window(t,e,xx,face-.017,z+.175,.776 if tall else .544,glh,1,'glassSlate12','pale12',.751,.048,False)
            e.box(t,x,face-.048,z,width,.071,.068,'pale12')
            e.box(t,xx,face-.087,z+.396,.818 if tall else .582,.098,.167,'north12')
        e.box(g,x,1.48,h+.058,width-.06,3.533,zt-h-.153,'chalk12')
    e=e.sub(offset,0)
    e.box(g,0,1.891,G,3.413,.31,h-G,'slip12')
    for j in range(6):
        z=G+j*p
        window(t,e,0,1.733,z+.111,2.732,p-.262,3,'glassPC12','steel12',.784,band=False)
        e.box(g,0,.846,z+p-.208,3.381,2.034,.208,'slab12')
        rails(t,e,0,.226,z,3.141,.963,'iron12',3,4)
        e.box(g,0,.082,z-.047,3.338,.256,.497,'pale12')
        e.box(g,0,-.044,z+.439,3.381,.152,.083,'slip12')
    e.box(g,0,.892,h,3.412,1.834,.383,'tileW12')
    for s in (-1,1):drain(t,e,s*1.539,.315,G,h)
    record(u,g,L3,('东' if q>0 else '西')+'端高低双墙与楼层平台',.017)
    record(u,t,L3,('东' if q>0 else '西')+'端窄窗、内栏和排水')
def early(u):
    num=int(u.key[-2:]);f,w,d,peak,n=system(u)
    recent=num<3
    h=peak-2.221;p=(h-G)/6;cnt=bays[num]
    c=Mesh();cap=Mesh()
    base_slab(u,f,w,d,c,G)
    f.box(c,0,0,G,w-4.09,d-1.524,h-G,'slip12')
    # 台基后面和转角塔背面要衔接。
    for s in (-1,1):
        e=end(f,w,s)
        e.box(c,0,2.481,G,d-1.433,.923,h-G,'north12')
        if STAGE>=15 and (recent or s==-1):
            import residence15
            residence15.tip(u,f,w,d,h,peak,s,num)
        elif recent:east1(u,f,w,d,h,peak,s)
        else:east2(u,f,w,d,h,peak,s)
    eave(cap,f,w,d,h,'darkN12' if recent else 'northW12')
    for s in (-1,1):
        edge=side(f,d,s);pitch=(w-.859)/cnt
        has=(s==-1 if recent else (num in (3,4))==(s==-1))
        count=4 if recent else 2
        start=cnt-4 if recent else (cnt-2)//2
        style=('验收面' if s<0 else '背面') if recent else ('砖裙' if (s<0 and num in (3,4)) else '浅灰')
        for i in range(cnt):
            x=(i+.5-cnt/2)*pitch;first=int(has and start<=i<start+count)
            var=(i*11+num)%3
            if STAGE>=15 and recent:
                import residence15
                residence15.bay(u,edge.sub(x,0),i,s,peak,first,pitch,num)
                continue
            put(u,edge.sub(x,0),L2,('南'if s<0 else '北')+f'{i+1:02} '+style+'窗组',
                (style,first,var),lambda g:oldbay(g,style,peak,var,first),(pitch/3.65,1,1))
        for q in (-1,1):
            edge.box(c,q*(w/2-.199),.218,G,.527,1.267,h-G,'darkN12'if recent and s<0 else 'north12')
            if not recent:drain(c,edge,q*(w/2-.274),-.451,G,h-.33,'northW12')
        if has:
            at=(start+count/2-cnt/2)*pitch
            if recent and STAGE>=15:
                import residence15
                residence15.porch(u,edge,at,pitch*count,p,num)
            elif recent:entry1(u,edge,at,pitch*count,p,style)
            else:entry2(u,edge,at,pitch*count,p,'north12' if s<0 else 'stoneN12')
    # 地面实景未示屋顶机房，沿梯间落位给出紧凑的低矮出屋面。
    for j,x in enumerate(stairs[u.key]):
        x0=x+(-1.1 if j else 1.1)
        f.box(cap,x0,2.294,h-.046,3.614,4.116,1.51,'pale12')
        ledge(cap,f,x0,2.286,h+1.431,3.897,4.363,.197,'slab12','slip12')
        battens(cap,f,x0,.16,h+.198,2.678,.961,8,'slip12')
    record(u,c,L1,'台基与两向窗间退墙')
    record(u,cap,L4,'平屋面、窄檐与梯间出口',.014)
def newbay(g,q,var):
    """N01_05 深立框、浅色内框和分段透亮窗；框内保留短阳台及栏杆，非整层镜面。"""
    h=20.614;pitch=(h-G)/6;width=4.22
    back='nSide12' if q<0 else 'north12'
    cobalt='dark12' if q<0 else 'coolN12'
    g.box(-width/2+.026,.454,G,.39,1.897,h-G,cobalt)
    g.box(-width/2+.027,-.487,G,.205,.319,h-G,'charN12')
    g.box(-1.727,.202,G,.361,1.559,h-G,back)
    g.box(-1.728,-.429,G,.274,.326,h-G,'nSide12')
    g.box(1.476,.589,G,.407,1.395,h-G,'new12')
    for j in range(6):
        z=G+j*pitch
        g.box(.042,.644,z-.036,width-.165,1.651,.16,'north12')
        g.box(.038,-.213,z+.021,width-.256,.127,.139,'charN12')
        g.box(.057,.604,z+pitch-.144,width-.225,1.696,.176,'dark12')
        g.box(0,1.201,z+.057,3.893,.247,pitch-.061,back)
        glass=('glassPane12','glassWhite12','glassA12','glassBlue12','glassPane12')[(j+var)%5]
        window(g,A,-.078,1.054,z+.266,2.607,pitch-.401,2,glass,'charN12',.694,.055,False)
        if q<0:
            # 方案以窄的竖向线脚为主，不主张实际落地材质一定是玻璃。
            g.box(-.326,.037,z+.123,.062,.116,pitch-.249,'iron12')
            g.box(-.083,.029,z+pitch*.741,2.787,.126,.089,'charN12')
            g.box(-.101,.081,z+.124,2.677,.085,.71,'glassA12' if var==0 else 'glassPane12')
            rails(g,A,-.08,-.016,z+.111,2.767,.973,'charN12',2,2)
            battens(g,A,1.784,.234,z+.235,.424,.747,5,'loft12')
        else:
            rails(g,A,-.086,.062,z+.153,2.718,1.04,'charN12',3,3)
            if (var+2*j)%4==2:fan(g,A,.752,.784,z+.185,.746)
            g.box(-.118,.14,z+.135,2.859,.298,.455,'new12')
def newend(u,f,w,d,q):
    g=Mesh();t=Mesh();e=end(f,w,q)
    n=6;peak=21.94;h=20.614;p=(h-G)/6
    # N01 端墙浅、深、凹槽组合，朝外侧保留连续垂直暗缝。
    outside=(q>0)==(int(u.key[-2:])%2==0)
    for s in (-1,1):
        s0=q*s
        x=s*(d*.25+1.271);wd=d*.5-2.536
        e.box(g,x,.905,G,wd,3.239,peak-G-.116,'nSide12')
        e.box(g,x,.878,peak-.117,wd+.125,3.396,.117,'loft12')
        e.box(g,x+s*(wd/2-.741),-.714,G,1.478,.259,peak-G-.145,'dark12')
        if s0<0:
            e.box(g,3.721*s,-.736,2.397,2.472,.149,h-3.279,'glassPane12')
            for i in range(7):e.box(t,3.721*s,-.815,2.422+i*2.426,2.472,.011,.024,'glassA12')
        for j in range(n):
            z=G+p*j
            window(t,e,s*(d/2-.643),-.849,z+1.123,.501,1.038,1,'glassPane12','iron12',None,.04,False)
    e.box(g,0,1.289,G,5.137,2.373,h+.596-G,'charN12')
    for j in range(n):
        z=G+p*j
        window(t,e,0,.073,z+.147,4.545,p-.334,3,'glassBlue12' if outside else 'glassPane12','iron12',.644,.087,False)
        e.box(t,0,-.104,z,4.949,.459,.139,'dark12')
        rails(t,e,0,-.233,z+.147,4.496,1.001,'charN12',2,3)
    for x in (-1.589,.513,1.606):e.box(g,x,-.192,G,.209,.537,h+.372-G,'loft12')
    e.box(g,0,.51,h,5.112,1.593,.626,'nSide12')
    if not outside:
        # 上部的透明格窗见于效果图内缝，未在外山墙复制另一座。
        e.box(g,0,1.663,h+.046,5.249,3.822,1.149,'glassSlate12')
        for i in range(-3,4):e.box(t,i*.817,-.277,h,.079,.117,1.241,'dark12')
    record(u,g,L3,('东'if q>0 else '西')+'端分片墙与梯间槽',.015)
    record(u,t,L3,('东'if q>0 else '西')+'端窄窗和竖向遮板')
def common(u):
    g=Mesh();t=Mesh();f,w,d,h,n=system(u,1)
    base_slab(u,f,w,d,g,G)
    roof(g,f,w,d,h-.183,.298,'new12')
    for s in (-1,1):
        e=side(f,d,s)
        # 门厅为一层，以上是高侧窗，不增一层住宿。
        e.box(g,0,1.032,G,w,.286,h-G-.176,'slip12')
        for q in (-1,1):
            e.box(g,q*(w*.5-.434),-.333,G,.869,2.816,h-G,'new12')
            for j in range(2):
                x=q*(2.843+1.33*j)
                window(t,e,x,.837,G+.179,1.225,2.605,2,'glassDoor12','charN12',.77)
        e.box(g,0,-.361,3.294,w+.221,2.8,.937,'new12')
        e.box(g,0,.16,h-.705,w+.333,2.282,.821,'new12')
        for i in range(6):
            x=(i-2.5)*1.711
            window(t,e,x,.298,4.226,1.563,h-4.882,2,'glassSlate12','iron12',None,.065,False)
        entrance(t,e,0,.819,G,4.145,2.921,4,'iron12')
        for x in (-2.17,2.17):e.box(g,x,-.656,G,.3,1.96,3.095,'northW12')
        e.box(g,0,-.738,.047,w-.789,3.312,.182,'stair12')
        steps(t,e,0,-2.39,G,7.425,2)
        for i in range(4):e.box(t,(i-1.5)*1.84,-.978,3.248,.316,.167,.046,'warmLit12')
    # 过厅在两栋之间。向楼内延伸至退墙，避免接缝悬空。
    for q in (-1,1):f.box(g,q*(w/2-.107),0,G,.639,d-.22,h-.532,'new12')
    record(u,g,L6,'单层共厅与双侧白梁',.019)
    record(u,t,L6,'高侧窗与双向入口')
def new(u):
    num=int(u.key[-2:]);f,w,d,peak,n=system(u);h=20.614
    c=Mesh();t=Mesh();p=(h-G)/6
    base_slab(u,f,w,d,c,G)
    f.box(c,0,0,G,w-3.604,d-2.615,h-G,'north12')
    roof(t,f,w,d,h,.563,'new12')
    for s in (-1,1):
        newend(u,f,w,d,s)
        edge=side(f,d,s);count=bays[num];pitch=(w-2.31)/count
        for j in range(count):
            x=(j-(count-1)/2)*pitch
            var=(j+num)%3
            put(u,edge.sub(x,0),L2,('南' if s<0 else '北')+f'{j+1:02} 窗间竖肋',('新',s,var),
                lambda g:newbay(g,s,var),(pitch/4.22,1,1))
        for q in (-1,1):
            edge.box(c,q*(w/2-.368),.189,G,1.406,3.258,h+.537-G,'new12')
            edge.box(c,q*(w/2-1.156),-.586,G,.181,.781,h-G,'dark12')
        edge.box(c,0,.074,h-.374,w+.541,3.234,.982,'new12')
        edge.box(t,0,-1.519,h+.596,w+.542,.251,.146,'ink12')
        edge.box(t,0,-.655,h-.476,w-2.259,1.445,.115,'charN12')
        for i in range(10):edge.box(t,(i-4.5)*w/11,-1.557,h-.337,.016,.065,.912,'soffit12')
    for x in (-.334*w,.334*w):
        f.box(t,x,-1.011,h+.068,4.563,4.839,.854,'nSide12')
        ledge(t,f,x,-1.01,h+.867,4.878,5.021,.147,'north12','slip12')
    record(u,c,L1,'主体、两翼顶框与侧肢')
    record(u,t,L4,'顶盖、檐口分缝和内侧低构架')
    if num%2:common(u)
