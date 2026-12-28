"""新民广场 · 主塔与曲折池墙。保留广场原点，所有分件以原校园米制坐标落位。
主要依据 P21_10、TA28_10、C09_07、P20_06、C10_08。数值是照片比例拟合，无施工图。
"""
from modules import *
from study10 import piece as attach,declare,parts,items,newgroups
import arc11 as plan
import s7_layout as L
from types import SimpleNamespace
from math import tau,acos
palette.update({
 'slate11':'47454a','ink11':'343438','ash11':'565355','well11':'b4aca2','cap11':'827b75','slab11':'aaa39d',
 'lc11':'aea290','coral11':'c8997e','ball11':'e8d6b4','post11':'b9ae98','band11':'d6cfbf',
 'block11':'aaa8a6','silver11':'a8a3a1','half11':'afadaa','light11':'bdbab7','line11':'6c6866',
 'key11':'c3b9ac','damp11':'80766e','ashlar11':'8f8a85','back11':'494543','joint11':'807b73',
 'coat11':'dfd7c9','rim11':'cbc3b6','pier11':'cec0a9','stone11':'c0b3a3','grey11':'918b88','shade11':'645f5d',
 'crown11':'a29684','olive11':'645a51','window11':'819ba9','windowlit11':'aec4d2','lintel11':'595656',
 'dome11':'77695d','roof11':'635952','edge11':'8f8375','metal11':'46423d','edgeDial11':'362e2e',
 'dial11':'174686','dialMid11':'215295','dialShade11':'173a72','dialEdge11':'98876a',
 'hours11':'f7edd6','white11':'f5f1de','shadow11':'0c254a','bronze11':'8c7a5e','steel11':'77716a'})
cx,cy=L.CLOCK
base=5.55
def piece(u,g,layer,name,bev=0,src=None,limit=None):
    if STAGE>=13 and layer.startswith('04'):
        def roof(z):
            dz=z-base
            if dz<11.762:return z
            if dz<12.86:return z+.19*(dz-11.762)/1.098
            return z+.19-.113*(dz-12.86)/1.22
        g.v=[(x,y,roof(z))for x,y,z in g.v]
    g.v=[plan.scale(p)for p in g.v]
    return attach(u,g,layer,name,bev*plan.FACTOR,src,limit)
def prepare():
    u=units['S7.01']
    declare('S7.01','P21_10 P20_06 C09_07 C10_08 C11_10 E94_07 TA28_10 E83_04 E83_05 Z25_03',
        '重建主钟塔、底部贯穿孔、收分石身与双圆端凹框、拱窗、盘面、钟亭及四向曲折矮墙。调整背后短弧廊的上檐标高，保留沿街店铺和中桥双扶梯',
        '钟楼平面与高度、背侧墙形、池内铺面和球座数量参照可见面估画，照片上的时间仅作静态复现。商业街资料沿用前版，等新照片再核招牌',
        'Z01 Z02 Z03 Z04 Z05 Z06 Z07 B08',11,'塔东面、侧面和檐下近照')
    u.floors='商铺2层，主钟楼含顶针高出铺地约11.04米（估）'
    for b in u.blocks:
        if b.form=='clock':
            b.ab=(cx,cy,3.516*plan.FACTOR,3.516*plan.FACTOR,0);b.h=.275+(14.08-.275)*plan.FACTOR;b.poly=rect(*b.ab)
    k='S7.P'
    items[k]=dict(ver=11,src='P25_06 E94_06 E83_02 U02',grade='半圆朝向据现场，三尊局部有近照，四尊只见远景，其余同组推定',
      obs='保留开口朝钟楼、弧顶靠东街的十二座半圆。重塑叠盘抬头的蛇与马、龙等雕像，细分座沿与阴缝，逐件复看。保留人字砖和灰色镶条',
      est='主要照片不含全部十二尊。本版按半径9.55米试排。高度、全序、半径、刻纹与背侧未实测，羊猴鸡狗猪缺可定位近照。浅灰按照片着色，材质未鉴定',
      cams='Z08 Z09 Z10 Z11 Z12 Z13 Z14 Z15 Z16 Z17 Z18 Z19 Z20 Z21 Z22 K04 K05 K08 K10')
    newgroups[k]=SimpleNamespace(label='十二生肖广场（新民广场）',floors='',xy=plan.CENTER,base=5.55,
        sources='M01 P25_06 P21_10 U02 E94_06 E94_07 E83_02 C10_06 C10_08 C12_01',blocks=[])
def edge(inset=0,n=44):
    """东西南北四段外凸圆弧之间停在直墙方折。参数为压顶内缩量和单弧细分。"""
    if STAGE>=13:
        import court13
        return court13.edge(inset,n)
    rc=3.484;rad=3.083-inset;corner=4.636-inset
    angle=acos((corner-rc)/rad)
    points=[]
    for j in range(4):
        x0,y0=((1.,0.),(0.,1.),(-1.,0.),(0.,-1.))[j]
        for i in range(n+1):
            a=angle*(2*i/n-1)
            x=rc+rad*cos(a);y=rad*sin(a)
            points.append((cx+x*x0-y*y0,cy+x*y0+y*x0))
        points.append((cx+corner*(x0-y0),cy+corner*(x0+y0)))
    return points
def belt(g,d1,d2,z,h,m,top=None,split=False):
    A=edge(d1);B=edge(d2)
    n=len(A);offset=len(g.v)
    for (x,y),(u,v) in zip(A,B):
        g.v.extend([(x,y,z),(x,y,z+h),(u,v,z+h),(u,v,z)])
    for j in range(n):
        x=offset+j*4;y=offset+(j+1)%n*4
        for k in range(4):
            v=(k+1)%4
            key=(top or m) if k==1 else m
            if k==0 and split:key=('slate11','slate11','ash11','slate11','4d4a4d','464447','505052')[(j//2)%7]
            g.face((x+k,y+k,y+v,x+v),key)
def square(u,z):
    g,t,b,v,h=Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    # 顶缘非同心圆。C09_07 能见石材压顶和浅色底面，C10_08 未见喷泉或连续球灯。
    g.prism(edge(.162),z+.249,.204,'ashlar11','well11')
    belt(g,.013,.448,z+.268,.072,'ink11')
    belt(g,0,.451,z+.339,.441,'slate11',split=True)
    belt(t,-.052,.492,z+.779,.046,'cap11','slab11')
    belt(t,-.028,.471,z+.825,.014,'slab11','slab11')
    p=edge(-.003);q=edge(.48)
    for i,(a,b0) in enumerate(zip(p,q)):
        if i%46%2 and i%46!=45:continue
        t.cylinder(*a,z+.34,.008,.439,'ink11',6)
        t.rod((*a,z+.84),(*b0,z+.84),.0041,'joint11',6)
        if i%46 in (44,45):
            r=p[(i+1)%len(p)];s=q[(i+1)%len(q)]
            for n in (1,2):
                xx=(r[0]-a[0])*n/3+a[0];yy=(r[1]-a[1])*n/3+a[1]
                t.cylinder(xx,yy,z+.34,.007,.44,'ink11',6)
                t.rod((xx,yy,z+.84),(b0[0]+(s[0]-b0[0])*n/3,b0[1]+(s[1]-b0[1])*n/3,z+.84),.004,'joint11',6)
    # 沿铺地分格，线段只画到内圈。
    outline=edge(.498,64)
    for axis in (0,1):
        for j in range(-7,8):
            a=(cx,cy)[axis]+.791*j
            cuts=[]
            for x0,x1 in zip(outline,outline[1:]+outline[:1]):
                low,high=x0[axis],x1[axis]
                if (low<=a<high)or(high<=a<low):
                    cuts.append(x0[1-axis]+(a-low)*(x1[1-axis]-x0[1-axis])/(high-low))
            for c,d in zip(sorted(cuts)[::2],sorted(cuts)[1::2]):
                p1=(a,c)if not axis else(c,a);p2=(a,d)if not axis else(d,a)
                t.beam((*p1,z+.451),(*p2,z+.451),.009,.008,'ashlar11')
    # 球座在池内，独立于外圈。颜色对照 P21_10 中央浅色、侧面砂岩色。
    for i in range(4):
        f=Frame(cx,cy,z,i*90).sub(0,-5.095)
        for z0,r,h0,r2,m in [(.45,.424,.097,.423,'post11'),(.547,.4,.096,.301,'band11'),(.642,.304,.239,.244,'lc11'),(.881,.246,.035,.321,'lc11'),(.916,.331,.081,.438,'band11'),(.997,.439,.035,.447,'post11'),(1.032,.447,.03,.427,'band11')]:
            f.cyl(b,0,0,z0,r,h0,m,32,r2)
        v.ball(*f.pt(0,0,1.343),.298,.298,.298,'ball11'if i%2 else'coral11',32,18,smooth=True)
        # 独立石质方台、墙脚压条、外层水平缝。
    f=Frame(cx,cy,z)
    for ht,w,dh,key in ((.446,3.907,.057,'shade11'),(.501,3.808,.228,'ashlar11'),(.731,3.803,.178,'block11'),(.908,3.909,.039,'band11'),(.947,3.971,.053,'light11')):
        f.box(h,0,0,ht,w,w,dh,key)
    layer='01 钟楼 · 曲折围沿'
    piece(u,g,layer,'四弧四角 │ 深灰石墙及浅铺地',.009,'C09_07 C10_08 P21_10','东侧及东南转角可见。另两面按对称暂补，室外地面至压顶约0.45米。内侧按可见干铺面处理')
    piece(u,t,layer,'压顶与折角 │ 石缝及内圈铺地',.003)
    piece(u,b,layer,'球座 │ 束腰和碟形承盘',.004)
    piece(u,v,layer,'石球 │ 轴线上四个独立球面',0,'P21_10 C09_07 C10_08','可见三个方向，另一方向据对称假设。材质及是否能发光待核')
    piece(u,h,layer,'钟楼方台 │ 三组石阶与压条',.01)
def tap(f,g,wb,wt,z,h,m,cap=None):
    a=len(g.v)
    for s,c in [(wb*.5,z),(wt*.5,z+h)]:
        g.v.extend(f.pt(x,y,c)for x,y in [(-s,-s),(s,-s),(s,s),(-s,s)])
    g.face((a+3,a+2,a+1,a),m);g.face((a+4,a+5,a+6,a+7),cap or m)
    for j in range(4):
        i=a+j;u=a+(j+1)%4;g.face((i,u,u+4,i+4),m)
def panel(f,g,points,d0,d1,matkey):
    # 局部 XZ 坐标轮廓向后拉伸，d0 是外侧沿 -Y 的距离。
    p=list(points)
    if sum(a*d-b*c for (a,b),(c,d)in zip(p,p[1:]+p[:1]))<0:p.reverse()
    k=len(p);i=len(g.v)
    for d in [d0,d1]:
        g.v.extend([f.pt(x,-d,z)for x,z in p])
    g.face(range(i,i+k),matkey);g.face(range(i+2*k-1,i+k-1,-1),matkey)
    for j in range(k):
        u=i+j;v=i+(j+1)%k;g.face((v,u,u+k,v+k),matkey)
def arcface(f,g,z,rin,rout,depth,thick,matkey,n=32):
    for j in range(n):
        a=pi*j/n;b=pi*(j+1)/n
        pt=lambda r,t:(r*cos(t),z+r*sin(t))
        panel(f,g,[pt(rin,a),pt(rout,a),pt(rout,b),pt(rin,b)],depth,depth-thick,matkey)
def mould(f,g,z,r,rr,key,n=40):
    # 小圆线脚。局部圆柱的水平环。
    start=len(g.v)
    for i in range(n):
        u=tau*i/n
        for j in range(8):
            r1=r+rr*cos(pi*j/4);g.v.append(f.pt(cos(u)*r1,sin(u)*r1,z+rr*sin(pi*j/4)))
    for i in range(n):
        for j in range(8):
            k=start+i*8;t=start+(i+1)%n*8
            g.face((k+j,t+j,t+(j+1)%8,k+(j+1)%8),key,True)
def foot(u,z):
    F=Frame(cx,cy,z)
    g,t,v,b,p=Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    if STAGE>=13:
        import court13
        court13.pedestal(F,u)
    else:
        # C09_07 工字形通口和下方浅刻石；照片并未确认通道内部布置。
        F.box(g,0,0,.994,3.34,3.34,.377,'silver11')
        for j,(bot,up,space) in enumerate([(1.369,1.58,.353),(1.58,1.909,.211),(1.909,2.305,.211),(2.305,2.601,.359)]):
            # 四个象限之间留出十字净洞。单侧轮廓形成工字形。
            a=1.663
            for i in (-1,1):
                for s in (-1,1):
                    F.box(g,i*(a+space)/2,s*(a+space)/2,bot+.003,a-space,a-space,up-bot-.006,('block11','silver11','light11','half11')[(j+i*s)%4])
        F.box(g,0,0,2.602,3.329,3.329,.093,'shade11')
        F.box(g,0,0,2.684,3.52,3.52,.052,'damp11')
        tap(F,g,3.517,3.635,2.736,.07,'light11')
        F.box(g,0,0,2.799,3.713,3.713,.054,'rim11')
    # 石身前后两档水平缝与交错竖缝绕过中央下凹花框。
    def half(h):return 1.681-(h-2.847)*.0707
    arc_r=.229
    steps=[(2.845,0),(3.269,0),(3.311,0)]
    for j in range(1,17):
        a=(j/16-1)*pi/2;steps.append((3.54+arc_r*sin(a),arc_r*cos(a)))
    steps.extend([(3.54,.369),(4.833,.369),(4.833,arc_r)])
    for j in range(1,17):
        a=j*pi/32;steps.append((4.833+arc_r*sin(a),arc_r*cos(a)))
    steps.extend([(5.211,0),(5.376,0)])
    for i in range(4):
        f=F.sub(0,0,0,i*90)
        if STAGE<13:
            for k in range(4):
                y=(1.369,1.58,1.909,2.305)[k]
                dy=(.211,.329,.396,.296)[k]
                for s in (-1,1):
                    f.box(t,s*1.012,-1.665,y,1.285,.014,.011,'joint11')
                    f.box(t,s*(.778+.263*(k%2)),-1.665,y,.011,.014,dy,'joint11')
            f.box(t,0,-1.672,1.035,.557,.067,.461,'key11')
            # 照片只辨识放射刻线，不由此给出铭文、喷嘴或动物种类。
            for j in range(19):
                a=tau*j/19
                f.rod(t,(.08*cos(a),-1.707,1.256+.061*sin(a)),(.238*cos(a),-1.716,1.256+.174*sin(a)),.013,'stone11',6,.006)
            f.rod(t,(0,-1.704,1.256),(0,-1.742,1.256),.075,'ashlar11',14,.042)
            f.rod(t,(0,-1.742,1.256),(0,-1.744,1.256),.024,'shade11',14)
        for s in (-1,1):
            def pt(z,d,inside=0):return (s*d,-half(z)+inside,z)
            for (h0,r0),(h1,r1)in zip(steps,steps[1:]):
                if abs(h0-h1)>.0001:
                    qa=[pt(h0,r0),pt(h0,half(h0)),pt(h1,half(h1)),pt(h1,r1)]
                    f.quad(v,qa if s>0 else qa[::-1],'block11')
                if max(r0,r1)>.00001:
                    qa=[pt(h0,r0),pt(h1,r1),pt(h1,r1,.085),pt(h0,r0,.085)]
                    f.quad(p,qa if s>0 else qa[::-1],'ashlar11')
                    f.rod(p,pt(h0,r0,-.003),pt(h1,r1,-.003),.016,'key11',8)
                    f.rod(p,pt(h0,r0,.072),pt(h1,r1,.072),.019,'damp11',8)
        # 花框背板随塔身收分。只在凹槽内可见。
        f.quad(p,[(-.401,-half(3.264)+.082,3.264),(.401,-half(3.264)+.082,3.264),
                  (.401,-half(5.164)+.082,5.164),(-.401,-half(5.164)+.082,5.164)],'ashlar11')
        for j in range(8):
            z0=2.851+j*.3142
            open_=3.355<z0<5.07
            for s in (-1,1):
                ws=half(z0)
                xx=s*(.382 if open_ else 0)
                f.box(b,(xx+s*ws)/2,-ws-.001,z0,abs(s*ws-xx),.011,.012,'joint11')
                for x in ((.526,1.221)if j%2 else(.873,)):
                    f.rod(b,(s*x,-half(z0)-.003,z0),(s*x,-half(z0+.311)-.003,z0+.311),.006,'joint11',6)
            if j in (0,7):
                f.rod(b,(0,-half(z0)-.003,z0),(0,-half(z0+.311)-.003,z0+.311),.006,'joint11',6)
    F.box(g,0,0,5.363,3.005,3.005,.072,'light11')
    layer='02 塔基 · 通口及石身'
    if STAGE>=13:
        piece(u,g,layer,'上肩 │ 石材与白墙交界',.007)
    else:
        piece(u,g,layer,'方墩 │ 工形孔和出挑檐板',.008,'P21_10 P20_06 C09_07','正面和相邻面孔口可见，内侧按交叉空腔估画，不推定用途')
        piece(u,t,layer,'方墩 │ 石块缝、孔下放射浮雕',.002,'C09_07','无铭文与设施用途判断，背面图案待补')
    piece(u,v,layer,'收分塔身 │ 四面留空花框')
    piece(u,p,layer,'花框 │ 双圆端凹面、窄边线脚',0,'P21_10 C09_07 TA28_10','线脚尺寸和凹槽深度按阴影估计')
    piece(u,b,layer,'塔身石材 │ 分层与错缝')
def windows(u,z):
    F=Frame(cx,cy,z)
    g,t,v,h=Mesh(),Mesh(),Mesh(),Mesh()
    w,r,b0,m,top=1.272,.503,6.527,7.744,8.887
    F.box(g,0,0,5.427,2*w,2*w,b0-5.427,'coat11')
    F.box(g,0,0,b0,1.838,1.838,top-b0,'shade11')
    F.box(g,0,0,m+r,2*w,2*w,top-m-r,'coat11')
    for a in (-1,1):
        for b in (-1,1):F.box(g,a*(w-.174),b*(w-.174),b0,.348,.348,m+r-b0,'coat11')
    for i in range(4):
        f=F.sub(0,0,0,i*90)
        for s in (-1,1):
            f.box(g,s*(w+r-.348)/2,-(w-.174),b0,w-r-.348,.348,m+r-b0,'coat11')
        # 真拱窗。拱顶以上砌体与后缩玻璃分别成形。
        for j in range(32):
            a=pi*j/32;d=pi*(j+1)/32
            x1,y1=r*cos(a),m+r*sin(a)
            x2,y2=r*cos(d),m+r*sin(d)
            face=[(x1,y1),(x1,m+r),(x2,m+r),(x2,y2)]
            if j==15:face=face[:-1]
            if j==16:face=face[1:]
            panel(f,g,face,w,w-.331,'coat11')
        arcface(f,t,m,.461,.503,1.213,.075,'lintel11',32)
        arcface(f,t,m,.501,.536,1.281,.054,'rim11',36)
        panel(f,v,[(.461*cos(a*pi/32),m+.461*sin(a*pi/32))for a in range(33)],1.138,1.108,'window11')
        for s in (-1,1):
            f.box(t,.483*s,-1.18,b0,.042,.085,m-b0,'lintel11')
            f.box(t,.518*s,-1.259,b0,.032,.049,m-b0,'rim11')
            for j in range(3):
                f.box(v,s*.232,-1.117,b0+.027+j*.398,.436,.051,.369,'windowlit11'if j!=0 else 'window11')
        for j in range(4):
            f.box(t,0,-1.184,b0+.005+j*.401,.946,.061,.039,'band11')
            f.box(t,0,-1.17,b0-.006+j*.401,.947,.056,.018,'lintel11')
        f.box(t,0,-1.18,b0+.026,.039,.081,1.654,'band11')
        f.box(t,0,-1.141,b0+.021,.064,.061,1.655,'lintel11')
        f.box(t,0,-1.258,b0-.052,1.136,.235,.058,'rim11')
        f.box(t,0,-1.274,b0-.093,1.077,.114,.041,'stone11')
    for b0,w,dh,key in [(8.874,2.64,.061,'stone11'),(8.935,2.677,.092,'crown11'),(9.027,2.745,.081,'rim11'),(9.108,2.81,.071,'dome11'),(9.179,2.916,.094,'band11'),(9.273,2.958,.061,'rim11')]:
        F.box(h,0,0,b0,w,w,dh,key)
    lay='03 塔身 · 拱窗与挑檐'
    piece(u,g,lay,'粉刷塔身 │ 真拱口、窗垛与四角')
    piece(u,t,lay,'拱窗 │ 圆拱内外框、六格横挺与窗台',.002,'TA28_10 P21_10','正立面可见一中梃、三排矩形格和拱顶，其他三面据侧照及对称补绘')
    ob=piece(u,v,lay,'拱窗 │ 后退玻璃与反光分区')
    piece(u,h,lay,'钟亭承台 │ 出挑叠檐',.005)
def lantern(u,z):
    F=Frame(cx,cy,z)
    c,g,r,t,h,v,d=Mesh(),Mesh(),Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    # 共享四角圆柱，不在相邻面重复立柱。
    for a in (-1,1):
        for b in (-1,1):
            f=F.sub(a*1.003,b*1.003)
            f.box(c,0,0,9.33,.485,.485,.079,'stone11')
            for zp,r1,r2,dh,matname in [(9.405,.234,.21,.067,'pier11'),(9.472,.211,.197,.067,'rim11'),(9.539,.178,.167,.641,'pier11'),(10.18,.185,.224,.062,'stone11'),(10.242,.236,.239,.052,'rim11'),(10.294,.243,.283,.073,'pier11'),(10.367,.298,.298,.047,'rim11')]:
                f.cyl(c,0,0,zp,r1,dh,matname,30,r2)
            for zp,r1 in ((9.463,.211),(9.536,.191),(10.181,.193),(10.254,.231),(10.338,.261),(10.412,.293)):
                mould(f,c,zp,r1,.018,'key11',28)
            f.box(c,0,0,10.414,.621,.621,.051,'band11')
            f.box(g,0,0,10.465,.596,.596,1.101,'stone11')
    zc=10.427
    for i in range(4):
        f=F.sub(0,0,0,i*90)
        # 四表盘各自独立、拱侧留暗缝。P20_06 的相邻盘可见。
        for j in range(32):
            a=pi*j/32;b=pi*(j+1)/32
            x1,h1=.74*cos(a),zc+.74*sin(a);x2,h2=.74*cos(b),zc+.74*sin(b)
            panel(f,g,[(x1,h1),(x1,11.583),(x2,11.583),(x2,h2)],1.295,.967,'stone11')
        arcface(f,g,zc,.721,.772,1.322,.068,'crown11')
        f.box(g,0,-1.121,11.445,2.607,.388,.1,'crown11')
        for q in (-1,1):
            f.box(g,.699*q,-1.102,zc-.152,.098,.304,.426,'stone11')
        f.box(g,0,-.863,9.345,.329,.39,.66,'dome11')
        f.box(g,0,-.81,9.824,.973,.544,.34,'shade11')
        f.box(g,0,-.851,10.984,.487,.467,.506,'metal11')
        for r1,y1,y2,key in [(.687,.966,1.272,'metal11'),(.668,1.272,1.313,'edgeDial11'),(.637,1.313,1.322,'dialEdge11'),
                                (.619,1.322,1.341,'dialShade11'),(.577,1.341,1.354,'dial11'),(.536,1.354,1.357,'dialMid11')]:
            f.rod(r,(0,-y1,zc),(0,-y2,zc),r1,key,72)
        for j in range(12):
            a=pi*j/6
            for side in ([-.025,.025]if j%3==0 else [0]):
                def loc(rad,dx,dep):return (sin(a)*rad+cos(a)*dx,-dep,zc+cos(a)*rad-sin(a)*dx)
                rad=.424 if j%3==0 else .451
                width=.034 if j%3==0 else .037
                # 正面长方体刻度，侧面只显很薄的金属包边。
                def marker(b0,b1,wid,m1,y):
                    path=[(loc(u,v,y)[0],loc(u,v,y)[2])for u,v in [(b0,side-wid/2),(b1,side-wid/2),(b1,side+wid/2),(b0,side+wid/2)]]
                    panel(f,t,path,y,y-.012,m1)
                marker(rad-.006,.543,width+.012,'shadow11',1.364)
                marker(rad,.54,width,'hours11',1.376)
        # 原近照指针约 4:17，F007 则接近 10:00。为保留照片瞬间，所有方向均使用同一静态姿态。
        turns=(299.,354.)if STAGE>=13 else(128.5,102.)
        for a,dist,wid,y in [(radians(turns[0]),.35,.047,1.399),(radians(turns[1]),.49,.033,1.425)]:
            for m1,dy,off in [('shadow11',-.012,-.011),('white11',0,0)]:
                path=[(sin(a)*s+cos(a)*e,zc+cos(a)*s-sin(a)*e+off)for s,e in
                      [(-.087,-wid*.5),(.09,-wid*.86),(dist-.043,-.014),(dist,0),(dist-.043,.014),(.09,wid*.86),(-.087,wid*.5)]]
                panel(f,t,path,y+dy,y+dy-.012,m1)
        f.rod(t,(0,-1.345,zc),(0,-1.447,zc),.05,'white11',24,.033)
        f.rod(t,(0,-1.447,zc),(0,-1.453,zc),.019,'bronze11',16)
    # 四坡浅顶，金属包边、斜脊和顶部矮护栏与顶针。
    for b0,w,dh,k in [(11.526,3.127,.061,'crown11'),(11.587,3.29,.074,'rim11'),(11.661,3.414,.075,'roof11'),(11.736,3.431,.026,'edge11')]:
        F.box(h,0,0,b0,w,w,dh,k)
    tap(F,h,3.362,.308,11.759,1.058,'dome11','edge11')
    for j in range(1,8):
        q=j/8;w=3.362-3.054*q
        tap(F,h,w+.012,w-.043,11.759+1.058*q,.019,'edge11')
    for i in range(4):
        f=F.sub(0,0,0,i*90)
        f.beam(h,(-1.689,-1.689,11.798),(-.151,-.151,12.859),.048,.041,'edge11')
        for j in range(8):
            f.rod(v,(-1.445+j*.413,-1.448,11.849),(-1.445+j*.413,-1.448,12.059),.011,'metal11',7)
        f.rod(v,(-1.469,-1.448,12.055),(1.468,-1.448,12.055),.016,'metal11',8)
    F.box(d,0,0,12.807,.352,.352,.085,'edge11')
    for zp,r1,r2,dh in [(12.89,.079,.067,.138),(13.028,.037,.023,.687),(13.715,.021,.008,.365)]:
        F.cyl(d,0,0,zp,r1,dh,'steel11',12,r2)
    layer='04 钟亭 · 蓝盘与檐顶'
    piece(u,c,layer,'钟亭 │ 四角圆柱与柱头线脚',.003)
    piece(u,g,layer,'钟亭 │ 拱梁和檐下暗部')
    piece(u,r,layer,'钟面 │ 蓝色盘面与深色表圈',.001,'TA28_10 P20_06 P21_10','四个盘面按正面、相邻面和对称关系估计，忽略近照的编辑光圈')
    piece(u,t,layer,'钟面 │ 白色单双刻度、两针与转轴',0,'F007 TA28_10'if STAGE>=13 else 'TA28_10','据现场照片约9时59分，盘面为静态。'if STAGE>=13 else '4 个双刻度与 8 个单刻度，时刻取近照约 4 时 17 分，无时间驱动')
    piece(u,h,layer,'塔顶 │ 浅四坡、斜脊与层缝',.002)
    piece(u,v,layer,'塔顶 │ 周边低栏',0,'TA28_10 P21_10','只确认檐边细杆，数量、杆高与背面按近似比例补绘')
    piece(u,d,layer,'塔顶 │ 顶针及方帽',.002)
def draw(u,x,y,z):
    assert abs(x-cx)+abs(y-cy)+abs(z-base)<.001
    if STAGE>=13:
        import court13
        court13.basin(u,z)
    else:square(u,z)
    foot(u,z);windows(u,z);lantern(u,z)
def finish():
    for k,rough in [('window11',.226),('windowlit11',.172),('slate11',.326),('slab11',.299),('dialMid11',.261),('dial11',.238)]:
        if k in materials:materials[k].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=rough
    for k,power in [('hours11',.66),('white11',.72),('dialMid11',.399),('dial11',.352),('window11',.252),('windowlit11',.339)]:
        shader=materials[k].node_tree.nodes['Principled BSDF']
        shader.inputs['Emission Color'].default_value=shader.inputs['Base Color'].default_value
        shader.inputs['Emission Strength'].default_value=power
    # 节制的石材颗粒与不均匀色斑，每个部件仍可使用相同的原始色卡。
    extra=[]
    if STAGE>=13:
        extra=[('缝石13',.18,8.16),('w13peach',.29,9.72),('w13white',.23,10.72),('w13smoke',.33,9.8),('w13earth',.28,11.2)]
        extra+=[('红砖'+i,.34,16.57)for i in '一二三四五']
    for key,strength,size in extra+[('block11',.23,3.68),('light11',.189,4.384),('silver11',.211,4.77),('slate11',.181,6.36),('slab11',.125,6.33),('coat11',.078,2.88),('w13cool'if STAGE>=13 else'well11',.166,4.35)]:
        m=materials[key]
        n=m.node_tree.nodes;link=m.node_tree.links.new;b=n.get('Principled BSDF')
        tc=n.new('ShaderNodeTexCoord');tc.location=(-1040,25)
        noise=n.new('ShaderNodeTexNoise');noise.location=(-813,28)
        noise.inputs['Scale'].default_value=size;noise.inputs['Detail'].default_value=5.34;noise.inputs['Roughness'].default_value=.731
        link(tc.outputs['Object'],noise.inputs['Vector'])
        mix=n.new('ShaderNodeValToRGB');mix.location=(-556,24);basecolor=b.inputs['Base Color'].default_value[:3]
        for q,v in enumerate((1-strength,1+strength)):
            e=mix.color_ramp.elements[q];e.position=.278+.451*q;e.color=(*[ch*v for ch in basecolor],1)
        link(noise.outputs['Fac'],mix.inputs[0]);link(mix.outputs['Color'],b.inputs['Base Color'])
        fine=n.new('ShaderNodeTexNoise');fine.location=(-806,-283);fine.inputs['Scale'].default_value=184.
        link(tc.outputs['Object'],fine.inputs['Vector'])
        bump=n.new('ShaderNodeBump');bump.location=(-501,-294);bump.inputs['Strength'].default_value=.381 if key.startswith('红砖')else .147;bump.inputs['Distance'].default_value=.0032
        link(fine.outputs['Fac'],bump.inputs['Height']);link(bump.outputs[0],b.inputs['Normal'])
