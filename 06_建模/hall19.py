"""荟庐湖面立面和入口。采用校园统一坐标。相邻机位联合估计，标高与尺寸未实测。
F070、071 和 072 共用同一组灯、镜和远处框柱。F078 只用可见的门框、门厅和接缝。
南楼末端为阶梯形檐口。通高玻璃联系廊与前面稍低的两层门厅分组建模。
"""
from fieldtools15 import *
from facade9 import door
import hui9 as old
F=Frame(old.X,old.Y,4.8,90)
W=Frame(0,0,4.8)
WEST=-285.58
COURT=-201.05
TOP=19.462
LAND=15.439
SS=-234.986
NS=-254.842
LIGHT=(-224.526,-191.308)
MIRROR=(-224.025,-191.757)
BUILT='F070 F071 F072 F074 F078 H01_02 H01_03 P22_29 P20_14 I01'
palette.update(dict(
    huiglass19='243c48',huidoor19='1f3039',huipanel19='dfddda',huiband19='b3b0ac',huigrey19='a59d94',huieave19='bcbcbc',
    huigrille19='e0e0dc',huiplain19='d0c8bf',huiv19='8e9392',huiscreen19='475764',
    huig19='d8d3c9',huiwin19='586d7d',huic19='c6cbc9',huiglaze19='839096',huiblue19='5e737e',
    huif19='555b64',huialu19='c2cacf',huib19='918579',huijoint19='766d65',huishade19='7b786f',
    huir19='b32434',huiplate19='c8b393',huiink19='362c24',huisilver19='aea59b',huino19='2386b2',
    huimirror19='a24641',huiwhite19='efefed',huitread19='9d9a92',huiconcrete19='aea697'))
def revise(u):
    for b in u.blocks:
        if b.name=='西楼':b.h=TOP;b.n=4
        if b.name in ('圆头','北圆头'):b.h=12.368;b.n=3
        if b.name=='北楼':b.h=16.513
        if b.name=='南楼':b.h=20.036
    u.floors='南楼主体5层、向湖退为4层再接三层圆端，北楼约4层，西楼按4排开间、上部连窗，凸出门厅两层'
def framepane(g,f,x,z,width,h,mat,cols=3,vertical=True,trim=.054,sill=True,depth=0.):
    f.box(g,x,depth-.055,z,width,.11,h,mat)
    if sill:f.box(g,x,depth-.129,z-.101,width+.22,.347,.1,'huigrey19')
    for i in range(cols+1):
        f.box(g,x+width*(i/cols-.5),depth-.122,z,trim,.119,h,'huialu19')
    for dh in ((0,h-.536,h-.025)if vertical else(0,h-.031)):
        f.box(g,x,depth-.134,z+dh,width,.128,trim,'huialu19')
def blade(g,f,x,y,z,w,m='huigrille19',rise=.169):
    f.box(g,x,y,z,w,.244,rise,m)
    f.box(g,x,y+.012,z-.043,w,.102,.041,'huiv19')
def gallery(u):
    # 西面主体和顶层封闭玻璃廊桥。前两层中段保留门厅凸出部分。
    src='F070 F071 F072 F078 P22_29 P20_14 H01_03'
    g=Mesh();v=Mesh();t=Mesh();r=Mesh()
    f=Frame(WEST,-184.46,4.8,90)
    w=33.72
    f.box(g,0,9.02,0,w,18.04,LAND-.13,'huig19','stone2')
    f.box(g,0,8.973,LAND-.27,w,18.562,.287,'huipanel19','huieave19')
    for j,z in enumerate((0,5.116,10.095)):
        f.box(g,0,-.188,z+.024,w+.037,.413,.278,'huipanel19')
        for k in range(8):
            x=w*((k+.5)/8-.5)
            if j<2 and x<.15:continue
            if not j:
                for dx in (-.882,.882):
                    framepane(t,f,x+dx,z+1.068,1.014,2.71,'huiblue19',1)
            else:framepane(t,f,x,z+1.113,w/8-.81,2.885,'huiwin19',4)
        for k in range(9):
            f.box(g,w*(k/8-.5),-.264,z,.338,.418,5.162,'huipanel19')
    for nf,dim in [(f.sub(-w/2,9.02,0,-90),18.04),(f.sub(0,18.04,0,180),w),(f.sub(w/2,9.02,0,90),18.04)]:
        for j in range(3):
            n=round(dim/4.29)
            for k in range(n):framepane(t,nf,dim*((k+.5)/n-.5),5.15*j+1.186,dim/n-.853,2.785,'sky15',3)
            nf.box(g,0,-.108,5.15*j+.144,dim,.278,.327,'huipanel19')
    # 深色金属框、四行分格，左端透空处设置双面玻璃，避免一片实墙遮住背光。
    fr=f.sub(0,-.349)
    gw=w/13
    for i in range(13):
        x=gw*(i-6)
        face=fr.sub(x,0,LAND)
        face.box(v,0,0,0,gw-.041,.053,TOP-LAND-.345,'transparent'if i<3 else ('huiblue19','huiwin19','huiscreen19')[i%3])
        if i<3:
            face.box(v,0,3.701,.024,gw-.014,.06,TOP-LAND-.314,'transparent')
            face.box(t,0,3.734,.263,gw,.14,.12,'huif19')
        for k in range(4):
            xx=gw*(k/4-.5)
            face.box(t,xx,-.072,0,.092 if not k else .041,.16 if not k else .063,TOP-LAND-.226,'huialu19'if k else 'huipanel19')
        for h in (.107,1.004,2.81,TOP-LAND-.37):face.box(t,0,-.092,h,gw,.149,.068,'huialu19')
        if i<3:
            for k in range(3):face.box(t,gw*(k/3-.5),3.659,.029,.086,.13,TOP-LAND-.327,'huif19')
    for xx in [-w/2,-w/2+3*gw,w/2]:fr.box(g,xx,.844,LAND,.248,2.014,TOP-LAND-.24,'huipanel19')
    fr.box(g,0,11.179,LAND,w,14.138,TOP-LAND-.247,'huig19')
    fr.box(g,0,8.818,TOP-.313,w+.089,19.077,.329,'huipanel19','roof')
    for j in range(2):
        fr.box(r,0,-.699+j*.15,TOP-.018,w+.53,.144,.101,'huif19')
    fr.box(r,-7.69,2.397,TOP,7.19,1.496,.421,'huif19','roofDark')
    for i in range(4):
        fh=fr.sub(-7.71+4.176*i,18.305,0,180)
        framepane(t,fh,0,LAND+.295,3.446,TOP-LAND-.892,'glass5',4)
    piece(u,g,'西楼与连廊','西楼分层体量、梁柱和顶层横跨屋面',.012,src,'西楼背面开间及总层数按院内和湖侧视图估算。')
    piece(u,v,'西楼与连廊','高位封闭玻璃窗与南段通透内侧',0,src)
    piece(u,t,'西楼与连廊','细银格、竖窗和分行连窗',0,src)
    piece(u,r,'西楼与连廊','顶沿金属收口和灰色短凸起',.005,src,'屋面后方及设备盒形状不可见。')
def external(g,f,x,z,left=1):
    f.box(g,x,-.327,z,.852,.559,.679,'huig19')
    f.box(g,x,-.634,z+.043,.736,.097,.565,'huiv19')
    for h in range(6):f.box(g,x,-.693,z+.108+.076*h,.627,.042,.025,'huiplain19')
    for q in (-1,1):
        f.box(g,x+.29*q,-.345,z-.094,.057,.731,.096,'huif19')
        f.rod(g,(x+.29*q,-.644,z-.098),(x+.29*q,-.05,z-.577),.034,'huif19',5)
    f.rod(g,(x+.367*left,-.338,z+.268),(x+.486*left,-.166,z+.269),.032,'huiband19',6)
def mainwings(u,north=False):
    g=Mesh();fins=Mesh();c=Mesh();v=Mesh();d=Mesh();r=Mesh();ac=Mesh()
    if north:
        end=NS;back=-299.14;d1=14.42;y=-160.78;name='北楼'
        h4=16.513;h5=h4
        fr=Frame((end+WEST)*.5,y-d1*.5,4.8)
        w=end-WEST
    else:
        end=SS;back=-305.7;d1=17.3;y=-209.7;name='南楼'
        h4=16.421;h5=20.036
        fr=Frame((end+old.X)*.5,y+d1*.5,4.8,180)
        w=end-old.X
    src='F070 F071 F072 F074 P22_29 H01_02 H01_03 I01'
    length=end-back
    x0=(end+back)*.5
    W.box(g,x0,y,0,length,d1,h4,'huig19','huieave19')
    W.box(g,x0,y,0,length+.043,d1+.088,.397,'huiband19')
    if not north:
        W.box(g,x0-3.697,y,h4,length-7.394,d1,h5-h4,'huipanel19','roof')
    # 远湖侧的背立面只有部分航拍，给独立分组留出实测修订的可能。
    out=Frame(x0,y+d1*.5*(1 if north else -1),4.8,180 if north else 0)
    n=round(length/4.31)
    for j in range(4):
        side=Frame(back,y,4.8,-90)
        for k in range(3):
            framepane(d,side,d1*((k+.5)/3-.5),j*h4*.25+1.319,d1/3-2.71,1.955,'glass3',2)
        for k in range(n):
            framepane(d,out,length*((k+.5)/n-.5),j*h4*.25+1.073,length/n-1.193,2.517,'glass3',3)
        out.box(g,0,-.067,.164+j*h4/4,length,.385,.273,'huipanel19')
    for k in range(n+1):out.box(g,length*(k/n-.5),-.243,.159,.404,.585,h4+.176,'huipanel19')
    if north:
        # F071 北面并非与南面一样的窗格。保留深柱影、栏杆和廊后门。
        n=7
        for j in range(4):
            z=j*h4/4
            fr.box(g,0,-1.267,z+.055,w,2.554,.214,'huipanel19','walk')
            fr.box(g,0,-2.424,z,w+.192,.285,.39,'huipanel19')
            for k in range(n):
                x=w*((k+.5)/n-.5)
                door(v,fr.sub(x-1.24,-.1,z+.272),1.461,2.835,1,'silver','huiwin19')
                framepane(v,fr,x+.841,z+1.119,2.112,2.165,'huiblue19',2)
                if j:
                    for row in range(3):fr.box(c,x,-2.394,z+.569+.309*row,w/n-.361,.115,.062,'huib19')
                    for a in (-1,1):fr.box(c,x+a*.826,-2.397,z+.252,.055,.082,.97,'huieave19')
                fr.cyl(c,x,-1.225,z+h4/4+.016,.125,.049,'white15',9)
        for k in range(n+1):
            x=w*(k/n-.5)
            fr.box(g,x,-2.349,0,.528,.534,h4+.276,'huipanel19')
            fr.box(c,x,-2.632,.332,.149,.074,h4-.297,'huigrille19')
        # F071、F074 圆头后面的屋顶突起
        W.box(r,end-2.817,y+.418,h4,5.519,9.288,1.582,'huipanel19','huiband19')
    else:
        n=10
        for j in range(4):
            z=h4*j/4
            fr.box(g,0,-.167,z+.012,w+.104,.387,.305,'huipanel19')
            fr.box(g,0,-.111,z+.392,w,.227,.048,'huiband19')
            for k in range(n):
                x=w*((k+.5)/n-.5)
                framepane(v,fr,x+.299,z+.969,w/n-1.338,2.51,('huiwin19','huiglaze19','huiblue19','huiwin19')[(j+3*k)%4],3)
                if k%3==1:fr.box(c,x-.906,-.23,z+1,.063,.123,2.461,'huipanel19')
                if j>0:external(ac,fr,x-1.576,z+1.278)
        for k in range(n+1):
            x=w*(k/n-.5)
            fr.box(g,x,-.234,0,.351 if k%3 else .482,.498,h4+.108,'huipanel19')
            fr.box(c,x,-.52,.234,.062,.089,h4-.051,'huialu19')
        # 首柱后依然有墙。上层玻璃条窗向西收回约两扇窗的宽度。
        W.box(g,(SS-7.394+back)/2,y,h5-.179,length-7.336,d1+.102,.264,'huipanel19','huieave19')
        for s in (-1,1):
            gl=Frame((SS-7.394+back)*.5,y+d1*.5*s,4.8,0 if s<0 else 180)
            glw=length-7.394
            for k in range(16):
                framepane(v,gl,glw*((k+.5)/16-.5),h4+.283,glw/16-.144,h5-h4-.875,'huiglaze19',4)
        for s in [-1,1]:
            of=Frame(back if s==-1 else SS-7.394,y,4.8,90*s)
            for k in (-1,0,1):framepane(v,of,k*5.239,h4+.327,4.574,h5-h4-.967,'huiglaze19',3)
        # 五层檐架在东头和四层檐架之间形成两级高度
        for side in (-1,1):
            x=(back+SS-7.394)/2
            rf=Frame(x,y+d1*.5*side,4.8,0 if side<0 else 180)
            for dy in (-2.134,-.05):blade(r,rf,0,dy,h5+.368,length-6.717)
            for k in range(21):
                xx=(length-6.815)*(k/20-.5)
                rf.box(r,xx,-.56,h5+.372,.148,3.324,.173,'huigrille19')
                rf.box(r,xx,.654,h5,.148,.182,.449,'huipanel19')
    for s in [-1,1]:
        rf=Frame(x0,y+d1*.5*s,4.8,0 if s<0 else 180)
        depth=-3.01 if north and s<0 else -1.572
        blade(r,rf,0,depth,h4+.502,length+1.33)
        blade(r,rf,0,.184,h4+.494,length+1.33)
        cnt=round(length/3.47)
        for k in range(cnt+1):
            xx=(length+.99)*(k/cnt-.5)
            rf.box(r,xx,depth*.5+.547,h4+.497,.214,1.454-depth,.174,'huigrille19')
            rf.box(r,xx,.143,h4,.167,.22,.543,'huipanel19')
        rf.box(fins,0,.07,h4,length,.237,.203,'huipanel19')
    for xe in ((end,end+.481)if north else(end,end+.48,end-7.13)):
        W.box(r,xe,y-(.75 if north else 0),h4+.498,.24,d1+(4.628 if north else 3.51),.182,'huigrille19')
    # 结尾实墙与三层低翼交接
    ff=Frame(end,y,4.8,90)
    for j in range(4):
        ff.box(g,0,-.084,h4*j/4+.145,d1,.218,.268,'huipanel19')
    for j in range(3):ff.box(g,(j-1)*d1*.353,-.11,12.458,.148,.296,h4-12.41,'huipanel19')
    piece(u,g,name+'与框架','主楼 │ '+name+'的层级与分段边柱',.009,src)
    piece(u,v,name+'与框架',('敞廊后门窗与门框' if north else '白框窗、灰玻璃及后退的第五排长窗'),0,src)
    piece(u,c,name+'与框架',('多层通廊与横向金属栏' if north else '柱棱与窗侧收头'),0,src)
    piece(u,fins,name+'与框架','压顶收边',.008,src)
    piece(u,r,name+'与框架','顶端开敞格架和出挑横梁',.006,src)
    if ac.v:piece(u,ac,name+'与框架','面院分体机、承托架与横向短管',.004,'F070 F072 F078 P22_29','数量和具体窗格对应估放。')
    piece(u,d,'待核的背立面',name+'外墙和端窗排布',0,src,'后方外墙主要参照航拍。细分间距、窗型与窗数暂估。')
def rounded(u,north):
    """实墙在弧面分段留白，玻璃退进，两层屋架之间可透光。角度由正东逆时针。"""
    x,y,r,end,dir1=(-251.3,-160.78,7.18,NS,-1)if north else(-226.3,-209.7,8.64,SS,1)
    name='北圆翼' if north else '南圆翼'
    src='F071 F074 G36_07 H01_02 H01_03 P22_29 I01' if north else 'F070 F071 F072 H01_02 H01_03 P22_29 I01'
    h=12.368
    g=Mesh();v=Mesh();d=Mesh();c=Mesh();s=Mesh();a=Mesh()
    g.arcb(x,y,.074,r-.202,-90,90,4.8,h,'huig19',70,'huieave19')
    W.box(g,(x+end)*.5,y,0,x-end,r*2-.027,h,'huig19','huieave19')
    def belt(p,r0,r1,z,dz,m,k=56):
        p.arcb(x,y,r+r0,r+r1,-90,90,4.8+z,dz,m,k)
        for sign in (-1,1):
            W.box(p,(x+end)*.5,y+sign*(r+(r0+r1)*.5),z,x-end,r1-r0,dz,m)
    # 实墙与窗带之间有两道凸边。底层贴灰砖，第三层屋压白。
    belt(g,-.22,.022,.016,1.068,'huiband19')
    for z in (.12,.284,.459,.623,.782,.943):belt(d,-.023,.051,z,.021,'huiv19',48)
    for j in range(3):
        start=1.12+j*h/3
        top=start+2.212
        belt(g,-.222,.147,start-.162,.149,'huigrey19')
        belt(g,-.218,.085,top,(h-top if j==2 else 1.748),'huipanel19')
        if j<2:
            belt(g,-.13,.136,top+.784,.827,'huiband19')
            belt(g,-.156,.408,top+.571,.214,'huipanel19')
            belt(d,.101,.336,top+.484,.109,'huib19')
        # 真实窗带非连续蓝带。每层中断处灰砖墩和外圈转角窄竖窗均为实体。
        intervals=[(-90,-84.2),(-76.811,-40.72),(-14.539,22.83),(35.3,76.911),(84.388,90)]
        if not north:intervals=[(-90,-83.6),(-76.14,-38.182),(-24.674,19.422),(31.74,70.78),(77.532,90)]
        prev=-90
        for n,(lo,hi) in enumerate(intervals):
            if lo>prev:
                g.arcb(x,y,r-.211,r+.029,prev,lo,4.8+start-.046,2.337,'huiband19',7)
                if n==2 and north:
                    for row in range(10):
                        s.arcb(x,y,r+.021,r+.042,prev,lo,4.8+start+.122+row*.217,.013,'huiv19',6)
            count=max(1,round((hi-lo)*radians(1)*r/.826))
            for k in range(count):
                q=lo+(hi-lo)*k/count;p=lo+(hi-lo)*(k+1)/count
                shade=('huiblue19','huiglaze19','huiwin19','huic19','huiblue19')[(j*2+k+n)%5]
                v.arcb(x,y,r-.187,r-.149,q,p,4.8+start-.063,2.308,shade,2)
                f=Frame(*polar(x,y,r-.097,q),4.8,q+90)
                f.box(d,0,0,start-.04,.066 if k%3 else .083,.126,2.291,'huialu19')
                if k==count-1:
                    e=Frame(*polar(x,y,r-.094,p),4.8,p+90)
                    e.box(d,0,0,start-.04,.079,.125,2.27,'huipanel19')
                if k%3!=2:
                    # 浅色帘褶与竖向分框独立。
                    for offset in [.137,.38]if k%3==0 else [.81]:
                        theta=q+(p-q)*offset
                        e=Frame(*polar(x,y,r-.12,theta),4.8,theta+90)
                        e.box(c,0,0,start-.019,.145,.036,1.737,'huic19')
            for off in (.026,1.779,2.161):
                d.arcb(x,y,r-.156,r-.039,lo,hi,4.8+start+off,.056,'huialu19',max(2,count))
            prev=hi
        for sign in (-1,1):
            ff=Frame((x+end)*.5,y+sign*r,4.8,180 if sign>0 else 0)
            count=1 if north else 2
            for k in range(count):
                framepane(v,ff,(x-end)*((k+.5)/count-.5),start,(x-end)/count-.507,2.169,'huiblue19',4)
        if j==0:
            for sign in (-1,1):
                ff=Frame(*polar(x,y,r+.326,sign*67.7),4.8,90+sign*67.7)
                external(d,ff,0,.202)
    # 圆弧挑梁、斜撑、格架与内圈三根栏，按照片高低错开。
    belt(a,-.171,.076,h,.121,'huigrille19')
    for j in range(3):belt(a,-.36,-.266,h+.331+.235*j,.045,'huif19',42)
    for r0,r1 in [(-1.486,-1.147),(.713,1.021)]:
        a.arcb(x,y,r+r0,r+r1,-90,90,4.8+h+1.707,.254,'huigrille19',64)
    for i in range(11):
        ang=-90+18*i
        ff=Frame(*polar(x,y,r-.28,ang),4.8,ang+90)
        ff.box(a,0,.168,h+.019,.211,.218,1.723,'huigrille19')
        ff.box(a,0,.321,h+1.65,.192,3.152,.249,'huigrille19')
        ff.beam(a,(0,1.944,h+.072),(0,-1.031,h+1.728),.175,.236,'huigrille19')
    for sign in (-1,1):
        W.box(a,(end+x)*.5,y+sign*(r+.863),h+1.701,x-end,.311,.267,'huigrille19')
        W.beam(a,(end,y+sign*(r+.86),h+1.82),(end-1.616,y+sign*(r+1.428),16.756),.238,.226,'huigrille19')
        for i in range(2 if north else 3):
            tx=x-(x-end)*(i+1)/(3 if north else 4)
            W.box(a,tx,y+sign*(r-.15),h,.192,.221,1.81,'huigrille19')
            W.box(a,tx,y+sign*(r-.39),h+1.68,.181,2.795,.241,'huigrille19')
    piece(u,g,name,'弧面实墙、断开的窗带和灰砖裙墙',.01,src)
    piece(u,v,name,'三层转角窗及侧边短窗',0,src)
    piece(u,d,name,'弧窗内退、银框和出挑窗台',0,src)
    piece(u,c,name,'散置浅色窗帘',0,src,'不同开闭程度仅示意。')
    if s.v:piece(u,s,name,'门牌后的灰砖分格',0,src)
    piece(u,a,name,'内外两环悬臂、斜撑与敞开顶架',.007,src,'双圈悬臂据实景，受遮挡区转接和根数估计。')
    if north:
        f=Frame(*polar(x,y,r+.047,-27.91),4.8,62.09)
        z=6.122
        g=Mesh();f.box(g,0,0,z-.219,1.008,.106,.439,'huir19')
        piece(u,g,name,'中层红色小牌',.004,'F071 F074','红牌位置可辨，字样按楼名估计。')
        letter(u,f,name,'红牌文字推定','荟庐',0,-.067,z,.716,.269,'huiplate19','F071 F074','按建筑名称推定，照片中细字不够清楚。')
def doorpart(u,g,title):
    """沿用 v9 门厅及室内的主体尺寸，檐下收边与牌匾在这里单独复核。"""
    # 影像中的挑檐上边正好压住玻璃下端，分缝跟随顶边。
    if '门垫'not in title:
        g.v=[(x if x<old.X+.27 or z<old.grade(3.952)+u.base else old.X+.27+(x-old.X-.27)*.615,y,z)for x,y,z in g.v]
    return piece(u,g,'东向入口与门厅',title,0,'F070 F072 F078 P20_14 L91_01 L91_07 U16',
                 '双门框与上窗可见。约三级，门厅深度、窗高与室内非照片面估计。')
def plaque(u,g,x,y,w,text,caption,partial=False):
    F.box(g,x,y+.056,.703,w+.025,.247,3.192,'huib19')
    F.box(g,x,y-.074,.737,w,.021,3.125,'huiplate19')
    for s in (-1,1):
        F.box(g,x+s*(w/2-.036),y-.094,.763,.011,.035,3.06,'huisilver19')
        F.box(g,x,y-.092,2.293+s*1.522,w-.073,.036,.012,'huisilver19')
    if not text:return
    limit='仅做清晰可辨的上段，下段保留素面。' if partial else '实景辨字，竖排字体和刻痕深度示意。'
    step=min(.242,2.84/len(text))
    # 拆为字模，每个字可在 Blender 中单独调整。
    for i,ch in enumerate(text):
        letter(u,F,'入口竖牌',caption+' · %02d'%(i+1),ch,x,y-.112,3.705-step*(i+.5),step*.912,step*.887,'huiink19',
               'F078'if partial else 'F078 SX19 SY19',limit,.021,'simhei.ttf')
def heart(u):
    g=Mesh();src='F078 F070 F071 F072'
    f=F.sub(-3.841,-1.046,.625)
    f.box(g,0,0,-.14,5.662,.467,.137,'huigrey19')
    f.box(g,0,0,-.01,5.531,.377,.115,'huipanel19')
    for k in range(4):f.box(g,-2.55+k*1.68,0,-.206,.171,.22,.137,'huif19')
    shape=[]
    for i in range(38):
        a=tau*i/38
        shape.append((-.916+(16*sin(a)**3)*.04,.835+.04*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))))
    # 深红心形为独立的立体截面，前后两面和围边均建出。
    n=len(g.v);c=len(shape)
    for y in (-.137,.115):g.v.extend(f.pt(x,y,z)for x,z in shape)
    g.face(range(n+c-1,n-1,-1),'huir19')
    g.face(range(n+c,n+2*c),'huir19')
    for j in range(c):
        p=n+j;q=n+(j+1)%c
        g.face((p,q,q+c,p+c),'huir19')
    piece(u,g,'入口陈设','红心、低托板与字座',.011,src,'现场可移动陈设，尺寸为估计。')
    letter(u,f,'入口陈设','白色拉丁立牌左字','I',-2.102,0,.699,.275,1.165,'huiwhite19',src,'现场陈设。',.197,'arialbd.ttf')
    letter(u,f,'入口陈设','白色拉丁立牌校名','JUFE',1.271,0,.699,2.971,1.166,'huiwhite19',src,'现场陈设。',.197,'arialbd.ttf',1.034)
def entrance(u):
    old.portal(u)
    g=Mesh();t=Mesh();s=Mesh()
    # F078 两个白色外框和深色门上天窗。门间两牌，外侧另有被挡立牌。
    for x in (-4.078,4.078):
        for side in (-1,1):
            F.box(g,x+side*2.234,.083,.612,.244,.176,3.087,'huiwhite19')
            F.box(g,x+side*2.245,-.013,.614,.036,.037,3.087,'huigrey19')
        F.box(g,x,.082,3.516,4.711,.188,.217,'huiwhite19')
        F.box(t,x,.101,2.995,4.188,.084,.033,'huigrey19')
        for k in (-1,1):
            for j in (-1,1):
                a=x+k*1.071+j*.096
                F.rod(t,(a,.067,1.464),(a,.067,2.341),.022,'huialu19',8)
        F.box(t,x,0,3.723,5.431,.373,.319,'huif19')
    for x in [-7.96,7.96]:
        F.box(t,x,-.341,4.053,.272,.193,.586,'huif19')
        F.box(t,x,-.442,4.15,.187,.036,.416,'white15')
    piece(u,g,'东向入口与门厅','两组白色方框与细铝压边',.01,'F072 F078')
    piece(u,t,'东向入口与门厅','暗框、壁灯和外拉手',.004,'F078 F072')
    plaque(u,s,-.263,-.323,.487,'江西财经大学信息管理与数学学院','中柱学院')
    plaque(u,s,.263,-.323,.487,'全民数字素养与技能培训基地','中柱基地')
    plaque(u,s,-7.847,-.292,.489,'财经大数据教','左外柱可见上部',True)
    for x in (7.592,8.091):plaque(u,s,x,-.297,.461,'','右外柱素面')
    F.box(s,.01,-.237,.608,1.074,.47,.224,'huieave19')
    piece(u,s,'入口竖牌','中间两块及外侧三块牌匾',.003,'F078 F072','中柱两牌可读，左右柱受遮挡，右外竖牌不填全名。')
    heart(u)
def lamp19(u):
    g=Mesh();t=Mesh()
    f=Frame(*LIGHT,4.8,90)
    f.cyl(g,0,0,.019,.063,3.713,'huiwhite19',14,.044)
    f.cyl(g,0,0,3.703,.079,.047,'huialu19',12)
    g.ball(*f.pt(0,0,3.769),.061,.061,.062,'huif19',9,6)
    f.rod(g,(.177,.0,3.486),(-.821,0,3.834),.029,'huiwhite19',9)
    f.rod(g,(-.018,.0,3.272),(-.508,0,3.725),.021,'huiwhite19',9)
    f.beam(g,(-.772,.0,3.825),(-1.008,.0,3.904),.097,.056,'huif19')
    f.beam(g,(-.796,.0,3.788),(-.998,.0,3.858),.088,.021,'white15')
    # 凸面镜以路口为朝向。红色背罩、连接箍和褐色支架独立于白灯。
    d=Frame(*MIRROR,4.8,166.9)
    d.cyl(t,0,0,.004,.038,1.962,'huijoint19',12)
    d.rod(t,(0,0,1.722),(-.006,.237,1.722),.025,'huif19',9)
    for z in (1.664,1.724):d.cyl(t,0,0,z,.047,.031,'huialu19',12)
    d.rod(t,(0,.151,1.74),(0,.221,1.74),.277,'huir19',20)
    d.rod(t,(0,.181,1.74),(0,.226,1.74),.245,'huimirror19',20)
    d.rod(t,(0,.147,1.74),(0,.113,1.74),.249,'huiglaze19',20,.207)
    t.v=[(x-.211*min(.336,z-6.54),y-.064*min(.336,z-6.54),z) if z>6.24 and hypot(x-d.x,y-d.y)>.1 else (x,y,z)for x,y,z in t.v]
    for j in range(7):d.rod(t,(0,.216,1.74),(.248*sin(j*tau/7),.225,1.74+.248*cos(j*tau/7)),.008,'huir19',5)
    piece(u,g,'入口路口','白色斜臂路灯及灯头',.004,'F070 F071 F072','三视角联合定位，非实测。')
    piece(u,t,'入口路口','红背圆镜和短柱',.005,'F070 F071 F072','镜面朝向与支架几何据斜视估计。')
    g=Mesh()
    f=Frame(-225.582,-191.031,4.822,94)
    f.cyl(g,0,0,0,.029,1.368,'huiband19',8)
    f.box(g,0,0,1.019,.651,.049,.544,'huialu19')
    f.box(g,0,-.026,1.041,.616,.023,.502,'huino19')
    for i in [-1,0,1]:
        for j in range(12):
            def p(n):return (i*.182+.075*cos(tau*n/12),-.044,1.203+.074*sin(tau*n/12))
            f.rod(g,p(j),p(j+1),.004,'white15',5)
        f.rod(g,p(10),p(4),.004,'white15',5)
    piece(u,g,'入口路口','蓝色提示牌和三道圆框',.001,'F070 F071 F072','下部指示图形简化，细字省略。')
    letter(u,f,'入口路口','路边禁停提示','禁止停车',0,-.046,1.436,.548,.098,'huiwhite19','F072','仅上方可见字样。',.009)
def court(u):
    # 保留门前三级灰阶及中央穿行空间。车形均为共享的虚构模型，位置仅作停车类型示意。
    g=Mesh();t=Mesh();v=Mesh();src='F070 F071 F072 F078 I01'
    # 门前旧石板位于 +.202，在其下固定路基。场坪向东接到绕湖弯路。
    slab(g,F,0,-8.987,16.98,14.31,.198,'huiconcrete19',.201)
    F.box(g,0,-18.172,.038,16.748,4.101,.155,'huiconcrete19')
    ps=[(-255.677,-192.431),(-251.011,-192.431),(-245.187,-192.893),(-239.821,-193.625),(-234.497,-194.105)]
    g.stripe(ps,6.502,4.982,'huiconcrete19',.18)
    for sign in (-1,1):
        # F072、078 院口向车道渐收，两边为曲缘。前坪不在泊位边突然截止。
        kerb=[(F.xy(8.374*sign,-20.189))]
        for k in range(1,13):
            a=pi*k/24
            kerb.append(F.xy((8.374-(5.12+sign*.071)*sin(a))*sign,-25.069+4.88*cos(a)))
        kerb.extend([(x,y+sign*3.252) for x,y in ps[1:]])
        rect=kerb[:13]+[F.xy(3.11*sign,-25.069),F.xy(3.11*sign,-20.189)]
        g.prism(rect,4.811,.179,'huiconcrete19')
        for j in range(len(kerb)-1):
            p,q=kerb[j],kerb[j+1]
            W.beam(t,(*p,.196),(*q,.196),.174,.17,'huigrey19')
    # 旧混凝土细分缝，横向分隔和进门中线。
    joints=[(-271.441,-191.724),(-265.607,-191.735),(-260.151,-191.516),(-255.689,-191.693),(-251.05,-191.854),(-245.715,-192.455),(-240.17,-193.136)]
    for i,(a,b) in enumerate(zip(joints,joints[1:])):
        z=.202 if i<2 else .194 if i==2 else .184
        W.beam(t,(*a,z),(*b,z),.0174,.007,'huiv19')
        if i in (1,2,4):
            W.beam(t,(a[0],a[1]-3.662,z),(a[0],a[1]+2.455,z),.014,.006,'huiv19')
    for i in range(7):
        F.box(t,-5.854,-2.713-i*2.677,.201,5.067,.083,.009,'huigrille19')
        F.box(t,-3.367,-2.872-i*2.677,.202,.085,.384,.008,'huigrille19')
    F.box(t,5.928,-3.236,.201,4.833,.081,.009,'huigrille19')
    F.box(t,5.928,-9.019,.201,4.833,.081,.009,'huigrille19')
    piece(u,g,'门前院路','门前铺面及两段缓折车道',.004,src,'道路折点、转弯半径和铺装边界拟合。')
    piece(u,t,'门前院路','南侧白色车位收头和路缘石',.002,'F070 F072 F078','左侧可见白色分隔线。停车数量与地面线段长度估计。')
    for i,n in enumerate((1,4,0,2,3)):
        car(u,F.sub(-5.781,-4.035-i*2.677,.205,90),n,'F078','门前停车示意','南列车辆')
    car(u,F.sub(5.932,-6.167,.203),5,'F078','门前停车示意','北侧车辆')
    # 棕榈沿左墙，灌木在转折处成排。门前不得整块布满树木。
    R=random.Random(127826)
    for i in range(13):
        y=-197.338-.1037*i
        x=-254.046+1.946*i
        bush(v,W,x,y,.0,R.uniform(.98,1.253),R.uniform(1.48,2.),'holly15',i+97)
    for i in range(7):
        bush(v,W,-224.323-1.359*i,-190.277+.164*i,.001,.936,1.127,('ball15','holly15')[i%2],i+512)
    for i in range(4):
        bush(v,W,-255.981+i*.744,-197.925-.472*i,.001,1.014,1.271,'holly15',775+i)
    for i in range(10):
        bush(v,W,-272.212+3.439*i,-180.997+1.721*sin(i*3.7),.015,1.313,1.547,('wine15','holly15','ball15','holly15')[i%4],i+351)
    piece(u,v,'门前绿化','棕榈下的整形球灌和院内散植',0,src,'修剪轮廓、种类和数量为估算。')
def build(u):
    mainwings(u);mainwings(u,True)
    gallery(u)
    rounded(u,False);rounded(u,True)
    entrance(u);court(u);lamp19(u)
