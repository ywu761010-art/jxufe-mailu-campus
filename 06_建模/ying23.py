"""英庐。P22_28 定北面东翼。P21_16 和 P22_18 是同一视角的两个裁切。
P20_13 以院内首帧和转角段为主要依据。各处缺少实测，有意保留东西两侧差异。
"""
import math,random
from fieldtools15 import *
from facade9 import door,disc
from math import cos,sin,radians,degrees,hypot,pi
palette.update(dict(ySilver23='babec3',ySlate23='9b9ea6',yDark23='4e535a',yBand23='c4c3be',yStone23='a9a79f',
 yAsh23='b6b6b1',yGrey23='c5c5c1',yDeep23='565a62',yWhite23='e0dfd9',yBlock23='e0e1da',ySky23='89acbf',
 ySkyL23='9cbbcb',yBlue23='62879e',yBlueD23='577389',yRefl23='72959d',yGrid23='63686b',
 yGlass23='6a7a82',yGlassA23='646f78',yGlassB23='6f7b82',yBrown23='775b55',yF23='c7c5b6',
 yWarm23='b8b3a4',yPav23='a7a395',yPale23='dddcd6',yLed23='999783',yMud23='64584d',yBronze23='70665c',
 yG23='6a7b34',yOlive23='586b3a',yLeaf23='627e3c',yPink23='885150',yRock23='8d8472'))
Y=-178.784
D=7.795
R=4.986
CY=-185.611
STEP=3.789
X=224.07
Z=4.8
FH=3.932
H=FH*5
A=-112.05
B=-41.69
RI=31.82
RO=53.86
def blocks(u):
    u.blocks.clear()
    u.b('北翼',217.0,(-199.91+Y-D)/2,68.,Y-D+199.91,H,5,0,'college')
    for dir,a,b in [('东',X-.96,251.),('西',183.,206.89)]:
        u.b('临湖'+dir+'翼',(a+b)/2,Y-D/2,b-a,D,H,5,0,'college')
    u.arc('玻璃梯厅',215.,CY,0.12,R,0,180,H+.35,5,'rounded')
    u.arc('南翼',202.,-190.,RI,RO,A,B,16.,4,'rounded')
    u.b('转角西翼',184.45,-227.64,15.2,9.74,16.,4,0,'college')
    u.b('南端接头',235.65,-218.914,17.71,9.58,16.,4,0,'college')
    u.b('东连廊',235.15,-206.28,7.62,13.03,16.,4,0,'bridge')
def tile(g,f,x,z,ww,hh,small=False,j=0):
    if small:
        f.box(g,x,-.042,z-.143,ww+.24,.187,hh+.29,'ySlate23')
        glazing(g,f,x,-.113,z,ww,hh,'yDeep23',1,1,'ySilver23',.042,True)
        f.box(g,x,-.222,z+hh-.156,ww,.071,.052,'ySilver23')
    else:
        glazing(g,f,x,-.137,z,ww,hh,('yGlass23','yGlassA23','yGlassB23','yGlass23')[j%4],3,2,'ySilver23',.051)
        for s in [-1,1]:
            f.box(g,x+s*ww*.501,-.164,z-.127,.104,.247,hh+.265,'yWhite23')
        f.box(g,x,-.179,z+.188,ww,.099,.053,'ySilver23')
        f.box(g,x,-.171,z+.627,ww,.117,.058,'ySilver23')
def wing(u,sgn):
    # 局部坐标向外翼递增；东翼四列通高肋窗，西翼靠梯厅端先出现一对小窗。
    title='东' if sgn>0 else '西'
    ref='P22_28' if sgn>0 else 'P21_16 P22_18'
    parts,glass,small,r,lines=[Mesh() for _ in range(5)]
    fr=Frame(215.,Y,Z,180)
    gap=X-215.-.96 if sgn>0 else 8.11
    n=4 if sgn>0 else 5
    start=X-215 if sgn>0 else 12.036
    pitch=STEP if sgn>0 else 3.67
    outer=36. if sgn>0 else 32.
    L=outer-gap
    near=Frame(215.+sgn*gap,Y,Z,-90*sgn)
    for j in range(5):
        z=j*FH
        # 浅灰墙横向缝，侧面返回墙上有单列深色小窗。上沿比墙高。
        fr.box(parts,-sgn*(gap+outer)*.5,-.069,z+.085,L+.092,.227,.16,'yWhite23')
        near.box(parts,sgn*D/2,-.076,z+.085,D+.072,.247,.162,'yWhite23')
        near.box(parts,sgn*(D-.62),-.026,z+.836,1.07,.12,FH-.874,'ySlate23')
        tile(small,near,sgn*1.475,z+1.556,.614,.894,True)
        for k in range(1,6):
            fr.box(lines,-sgn*(gap+outer)*.5,-.015,z+k*FH/6,L,.033,.017,'ySlate23')
        for i in range(n):
            xx=-sgn*(start+(i+.5)*pitch)
            tile(glass,fr,xx,z+.843,pitch-.641,2.824,False,i+2*j)
            fr.box(parts,xx,-.281,z+3.683,pitch-.281,.617,.13,'yWhite23')
            fr.box(glass,xx,-.097,z+.116,pitch-.651,.239,.663,'yDeep23')
            for k in range(5):
                fr.box(glass,xx,-.245,z+.185+k*.125,pitch-.69,.123,.036,'yGrid23')
        if sgn>0:
            for i in range(3):
                for s in (-.84,.84):
                    xx=-(start+4*pitch+i*3.923+2.35+s)
                    tile(small,fr,xx,z+2.016,.661,.823,True)
        else:
            for s in [-.731,.731]:tile(small,fr,gap+1.993+s,z+2.016,.662,.804,True)
    for i in range(n+1):
        dx=-sgn*(start+i*pitch)
        fr.box(parts,dx,-.43,.123,.51,1.058,H+.546,'yWhite23')
        fr.box(parts,dx,-.941,.225,.213,.186,H+.547,'yPale23')
        fr.box(lines,dx+sgn*.222,-.938,.236,.049,.12,H+.493,'yStone23')
    for i in range(1,round(L/.92)):
        fr.box(lines,-sgn*(gap+i*.92),-.019,.213,.014,.045,H-.134,'ySlate23')
    fr.box(r,-sgn*(gap+outer)*.5,-.026,H,L,.231,.42,'yAsh23',top='silver')
    near.box(r,sgn*D/2,0,H,D+.014,.22,.42,'yAsh23',top='silver')
    fr.box(parts,-sgn*(gap+.175),-.052,0,.43,.217,H+.396,'yWhite23')
    for g,txt in [(parts,'竖肋、压檐与水平腰带'),(small,'成对方窗及向内转折的窄窗'),
                 (glass,'落地窗格与层间暗百叶'),(r,'折面檐口'),(lines,'板材分缝')]:
        piece(u,g,'01 北面双翼',title+'段 · '+txt,0,ref,
            '东侧按临湖照片的四组竖格和三对小窗估计。西侧有成对端窗，竖格组数、退台进深及不可见面待核。')
def drum(u):
    wall,frame,t=[Mesh()for i in range(3)]
    wall.arcb(215,CY,.014,R-.173,0,180,Z,H+.521,'yGlassA23',42,'roof')
    wall.box(215.,(CY+Y-D)/2,Z,R*2.04,CY-Y+D,H+.456,'ySlate23',top='roof')
    for j in range(5):
        z=j*FH+Z
        for k in range(12):
            a=k*15
            t.arcb(215,CY,R-.223,R,a+.23,a+14.77,z+.32,FH-.417,
                ['ySky23','ySkyL23','yBlue23','yRefl23','ySky23','yBlueD23'][(k*3+j//2+k//2)%6],3)
        for delta in [1.63,2.998,3.59]:
            frame.arcb(215,CY,R-.094,R+.041,0,180,z+delta,.075,'yGrid23',48)
        frame.arcb(215,CY,R-.089,R+.148,0,180,z,.437,'ySilver23',48)
        frame.arcb(215,CY,R-.04,R+.153,0,180,z+.428,.057,'yWhite23',48)
    for k in range(13):
        x,y=polar(215,CY,R+.032,k*15)
        frame.box(x,y,Z+.06,.167,.129 if k%4 else .489,H+.56,'yGrid23' if k%4 else 'ySilver23',k*15)
    frame.arcb(215,CY,R-.185,R+.168,0,180,Z+H-.44,.96,'ySilver23',52,'roof')
    frame.arcb(215,CY,R+.043,R+.25,0,180,Z+H+.463,.142,'yWhite23',48)
    for g,l in [(wall,'曲面暗衬与后接墙'),(frame,'绕角腰带、分格与弧檐'),(t,'弧形蓝玻璃')]:
        piece(u,g,'02 临湖梯厅',l,0,'P22_28 P21_16')
def mass(u):
    from campusbuild import foundation
    from eastcourt import ying_inner
    g,t,r=[Mesh()for i in range(3)]
    for b in u.blocks:
        if b.form!='college':continue
        foundation(b,g,Z)
        x,y,w,d,a=b.ab
        g.box(x,y,Z,w,d,b.h,'yGrey23',top='roof')
        if b.name=='转角西翼':continue
        if b.name=='南端接头':
            for j in range(4):
                for f in (Frame(x+w*.5,y,Z+4*j,90),Frame(x,y-d*.5,Z+4*j,0)):
                    for dx in (-2.147,2.147):tile(t,f,dx,.992,2.88,2.421,False,j)
                    f.box(g,0,-.042,.083,9.614,.174,.234,'yWhite23')
            roofedge(r,Frame(x,y,Z),w,d,16.,'yWhite23',.628,.181)
            continue
        if b.name=='北翼':
            fr=Frame(x,y-d/2,Z)
            # 内立面通高竖肋与窄格栅；入口雨棚与光面门。
            ying_inner(b,g,t,fr,w)
            e=fr.sub(-21.19,-.47,.123)
            door(t,e,4.38,3.366,2,'ySilver23','yGlass23')
            e.box(g,0,-1.35,3.37,6.92,3.81,.201,'yWhite23')
            for s in [-1,1]:
                e.box(g,2.938*s,-2.793,.0,.378,.387,3.42,'yWhite23')
            for i in range(3):
                e.box(g,0,-2.65+i*.331,.0,6.84,.437,.086*(i+1),'yBand23')
            for s in (-1,1):
                g.box(215+s*6.29,Y-D+.011,Z,4.62,.216,H+.36,'ySlate23')
            g.box(x,y-d*.5,Z+H,w,.261,.522,'yWhite23')
            hvac(r,Frame(x,y,Z),w,d,H,4)
        if b.name=='北翼':continue
        # 端面贯通北翼与突出段，不在二者接壤处叠窗。
        sg=1 if '东'in b.name else -1
        end=Frame(217.+34.*sg,(Y-199.91)*.5,Z,90*sg)
        for j in range(5):
            end.box(g,0,-.095,j*FH+.115,Y+199.91+.11,.216,.157,'yWhite23')
            for i in range(4):tile(t,end,-6.72+i*4.48,j*FH+1.337,1.751,1.882,False,i+j)
        end.box(r,0,-.025,H,Y+199.91,.201,.437,'yWhite23')
    piece(u,g,'03 北翼墙体与庭院侧','灰白板墙、院内肋柱与小雨棚')
    piece(u,t,'03 北翼墙体与庭院侧','院内与转角分格窗、竖排百叶')
    piece(u,r,'03 北翼墙体与庭院侧','压檐及屋顶设备')
def south(u):
    s,g,glass,r,e=[Mesh()for _ in range(5)]
    def ring(m,lo,hi,z,h,mat,n=49):
        m.arcb(202.,-190.,lo,hi,A,B,Z+z,h,mat,n)
    g.arcb(202.,-190.,RI,RO,A,B,Z-.23,16.23,'yGrey23',68,'roof')
    # 窗洞依柱列向内转动，院内没有一条连续玻璃墙。
    for j in range(4):
        z=4*j
        ring(s,RI-.71,RI+.086,z,.37,'yWhite23')
        ring(s,RO-.15,RO+.233,z+.12,.202,'yBlock23')
        ring(s,RI-.34,RI+.086,z+3.664,.22,'yWhite23')
        for radius,n,sgn in [(RI,13,-1),(RO,19,1)]:
            step=(B-A)/n
            L=2*radius*sin(radians(step*.5))
            for k in range(n):
                a=A+(k+.5)*step
                f=Frame(*polar(202,-190,radius+.06*sgn,a),Z+z,a+90*sgn)
                tile(glass,f,0,.929,L*.681,2.48,False,k+2*j)
                f.box(s,0,-.253,.713,L*.754,.54,.176,'yBand23')
                if j==0:
                    f.box(s,L*.5,-.08,.335,.39,.54,15.898,'yWhite23')
    for k in [0,4,8,12]:
        a=A+(k+.5)*(B-A)/13
        f=Frame(*polar(202,-190,RI-.41,a),Z,a-90)
        door(e,f.sub(0,-.185,.161),2.626,3.31,2,'ySilver23','yGlassA23')
        disc(e,f,0,-.673,3.886)
    ring(r,RI-.45,RI+.05,16,.838,'yWhite23')
    ring(r,RO-.15,RO+.211,16,.66,'yWhite23')
    for angle in (A,B):
        rr=(RO+RI)*.5
        f=Frame(*polar(202,-190,rr,angle),Z,angle)
        f.box(r,0,0,16,RO-RI,.233,.733,'yWhite23')
    for i in range(5):
        phi=A+(B-A)*(i+.5)/5
        hvac(r,Frame(*polar(202,-190,(RI+RO)*.5,phi),Z,phi-90),4,4,16,2)
    piece(u,g,'04 曲面南楼','四层弧形主体')
    piece(u,s,'04 曲面南楼','曲面转折窗间柱、挑檐和窗台')
    piece(u,e,'04 曲面南楼','底层侧门与灯')
    piece(u,glass,'04 曲面南楼','两面分段深窗及金属框')
    piece(u,r,'04 曲面南楼','屋面弧形压顶与设备')
    # 靠西一端：凸出的层板、三层横杆、整跨方窗，转角小横窗。
    a,b,c=[Mesh()for i in range(3)]
    m=Frame(184.45,-222.77,Z,180)
    for k in (0.,16.):
        m.box(a,0,4.79,k,15.33,9.89,.296,'yWhite23',top='roof' if k else 'yWarm23')
    m.box(a,-7.05,1.131,.143,2.851,6.533,16.19,'yGrey23')
    m.box(a,-7.05,-2.125,16.19,2.99,.291,.86,'yBlock23')
    for j in range(4):
        z=4*j
        m.box(a,-7.05,-2.156,z+.201,3.019,.24,.181,'yWhite23')
        tile(b,m.sub(0,-2.13),-7.222,z+2.286,1.129,.467,True)
        m.box(a,.72,-.066,z+.08,13.96,.505,.35,'yWhite23')
        m.box(a,-3.131,-1.66,z+.08,5.013,3.376,.327,'yWhite23')
        glazing(b,m,-3.112,-.181,z+.43,4.965,3.574,'yGlass23',4,3,'yGrid23',.068)
        glazing(b,m,3.431,-.223,z+.489,7.81,3.411,'yGlassA23',6,3,'yGrid23',.07)
        if j:
            railing(c,m,-3.117,-3.20,z+.407,4.832,1.086,'ySilver23',1.182,4,.052)
            for s in (-1,1):
                ef=m.sub(-3.131+s*2.42,-1.68,z+.406,90*s)
                railing(c,ef,0,0,0,3.037,1.086,'ySilver23',.993,4,.05)
        for ff in (Frame(176.85,-227.64,Z+z,-90),Frame(184.45,-232.51,Z+z,0)):
            for dx in (-2.25,2.25):tile(b,ff,dx,.862,3.784,2.815,False,j)
    for x in [-.55,7.592]:m.box(a,x,-.183,0,.4,.613,17.095,'yWhite23')
    m.box(a,.73,-.071,16.,13.79,.5,1.053,'yWhite23')
    m.box(a,-3.13,-1.652,16.,5.03,3.39,.306,'yWhite23')
    piece(u,a,'05 院内西端','凸角、侧翼框架与悬挑层板',.021,'P20_13')
    piece(u,b,'05 院内西端','贯层分格与侧面小窗',0,'P20_13')
    piece(u,c,'05 院内西端','三层转角栏杆',0,'P20_13')
def cross(u):
    # 以 OSM 走廊东边界和首帧的三跨作为估计。底部人行通道敞开。
    g,t=Mesh(),Mesh()
    f=Frame(235.14,-199.9,Z,-90)
    L=14.23;w=7.62
    for s in [-1,1]:
        for i in range(5):
            f.box(g,i*L/4,s*(w*.5-.226),0,.436,.446,16.473,'yWhite23')
            f.box(g,i*L/4,s*(w*.5-.226),0,.504,.536,.649,'yBand23')
    for j in range(1,5):
        z=4*j
        f.box(g,L/2,0,z-.257,L+.376,w+.059,.482,'yBlock23',top='roof' if j==4 else 'yPav23')
        for s in [-1,1]:
            f.box(g,L/2,w*.5*s,z-.536,L+.328,.171,.788,'yWhite23')
            if j==4:continue
            f.box(g,L/2,w*.48*s,z+.188,L,.148,.36,'yGrey23')
            for k in range(4):railing(t,f,(k+.5)*L/4,s*(w/2-.155),z+.555,L/4-.33,.752,'ySilver23',1.4,3,.033)
        if j<4:
            for i in range(1,4):f.box(g,L/4*i,0,z-.66,.29,w,.421,'yWhite23')
    piece(u,g,'06 东跨廊','框架、层板和折角接缝',.011,'P20_13 I01')
    piece(u,t,'06 东跨廊','沿廊横杆',0,'P20_13')
def ground(u):
    p,g,f=[Mesh() for _ in range(3)]
    # 不用没有画面依据的圆池。引导线衔接到达段与低阶，院前留穿行带。
    p.box(207.536,-209.424,4.698,61.507,20.12,.276,'yPav23')
    # 西侧来路转入院坪，避免开口露出裸露草地。
    p.box(172.58,-210.972,4.691,9.224,7.401,.291,'yPav23')
    p.box(207.337,-220.096,4.697,16.58,4.77,.274,'yPav23')
    p.box(185.32,-221.12,4.643,17.344,4.767,.319,'yPav23')
    for i in range(27):
        p.box(177.191+2.266*i,-209.224,4.975,.019,19.712,.01,'yLed23')
    for j in range(10):p.box(207.536,-200.70-j*1.925,4.977,61.47,.019,.01,'yLed23')
    for k in range(4):
        x=201.735+k*2.766
        p.box(x,-203.797,4.987,.059,4.93,.008,'yF23')
    # 树池按旧树落点收边，避开中间车行带。
    R=random.Random(2374)
    for i,(x,y) in enumerate([(182,-203.7),(187,-204.85),(199,-204),(214,-215.64),(216.7,-214.66),(202.68,-218.17),(195.37,-216.63),(224.1,-209.66)]):
        r=1.19 if i in [3,4] else 1.664
        g.cylinder(x,y,4.972,r+.129,.17,'yF23',14)
        g.cylinder(x,y,5.117,r,.083,'yG23',14)
        for j in range(6):
            a,b=polar(x,y,r*.744,j*60+22)
            g.ball(a,b,5.514,.628,.619,.69 if j%2 else .537,'yOlive23' if j%3 else 'yLeaf23',8,6,.084,.12,R)
    for x,y in [(179.966,-218.3),(191.52,-219.6),(211.21,-216.14),(224.18,-212.484)]:
        for j in range(4):
            a,b=polar(x,y,1.034,j*90+26)
            g.ball(a,b,5.214,.85,.689,.546,'yRock23' if j%2 else 'yStone23',7,5,.152,.273,R,smooth=False)
    for x,y in [(190.13,-215.11),(207.1,-216.91),(220.4,-214.29)]:
        f.cylinder(x,y,4.953,.087,3.21,'yDark23',10,.05)
        for k in range(3):
            a,b=polar(x,y,.405,120*k)
            f.rod((x,y,7.81),(a,b,8.143),.035,'yDark23',7)
            f.ball(a,b,8.246,.146,.146,.211,'yWhite23',8,5)
        f.ball(x,y,8.335,.196,.196,.241,'yWhite23',8,5)
    piece(u,p,'07 内院','浅色铺场、停车边线和进楼通道',0,'P20_13')
    piece(u,g,'07 内院','低灌、树池与小景石',0,'P20_13')
    piece(u,f,'07 内院','分叉庭院灯',0,'P20_13')
def build(u):
    mass(u)
    wing(u,1);wing(u,-1)
    drum(u);south(u);cross(u);ground(u)
