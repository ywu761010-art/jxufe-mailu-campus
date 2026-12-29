"""群庐天井 · P22_27 配准的柱网、画面中的三株棕榈与院心石纹。模型尺寸均为估计。
估算位置的外墙、门和反面不作现状保证。北侧长边与偏东短边定义拍摄参照，方位未实测。
"""
from fieldtools15 import *
import math, random
from math import sqrt,pi,sin,cos,radians
from facade9 import door,disc
palette.update(dict(qWhite23='e3e4df',qCorn23='e2ded3',qFace23='c6c5bd',qCap23='b5b1a7',
 qSilver23='8a897f',qRail23='747773',qDark23='676762',qTile23='b39b82',qStep23='898079',qShade23='868277',
 qTileC23='bca68f',qTileL23='b09983',qTileD23='b59b80',qTileWarm23='bca389',qPeb23='8b835c',
 qStone23='968165',qRock23='977b5d',qRockD23='77684f',qProp23='3b3935',qTrim23='6c5b46',
 qStem23='665445',qGlass23='577579',qGlassT23='688b89',qDoor23='55463c',qGrain23='514134',
 qPane23='798c88',qPlaque23='365371',qBronze23='928250',qW23='856d59',qOlive23='435a2f',
 qGreen23='455935',qPale23='576d39',qLime23='638642',qBlade23='354b32',qBud23='80a346',
 qBrown23='77604a',qN23='615147',qGrid23='848176',qDeep23='4b5249',qEdge23='55564b'))
E,N,Z=229.146,-89.7,8.025
DX,DY=4.170,3.356
X,Y=8*DX,3*DY
W,S=E-X,N-Y
FIRST,UNIT=3.080,3.785
levels=[0]+[FIRST+i*UNIT for i in range(5)]
H=levels[-1]
# 每一侧的楼板至成排柱子的中心净距。东端有较深的跨廊。
D=2.034
LEAF=[(-27.43,-7.57,5.14),(-26.16,-2.49,3.76),(-23.46,-8.01,4.85),
      (-7.90,-2.24,7.94),(-5.32,-1.573,6.03),(-7.19,-8.46,5.02)]
def blocks(u):
    u.blocks.clear()
    # 南面台地接模拟法庭，西南端收窄。
    for label,left,right,bottom,top in [('北楼',177.5,256.5,N+D,-75.86),('南楼',183.5,252.5,-112.10,S-D),
                             ('西跨',182.53,W-D,S-D,N+D),('东跨',E+4.82,254.94,S-D,N+D)]:
        u.b(label,(left+right)/2,(bottom+top)/2,right-left,top-bottom,H+.225,5,0,'college')
def panel(g,f,x,z,w,h,k):
    if w<.2:return
    f.box(g,x,-.036,z-.13,w+.22,.16,h+.21,'qShade23')
    glazing(g,f,x,-.122,z,w,h,('qGlass23','qGlassT23','qPane23')[k%3],2,1,'qSilver23',.054)
    f.box(g,x,-.185,z+.68*h,w,.051,.046,'qSilver23')
    f.box(g,x,-.194,z-.081,w+.25,.31,.128,'qCorn23')
def exterior(u):
    from campusbuild import foundation
    g,r=Mesh(),Mesh()
    for b in u.blocks:
        x,y,w,d,a=b.ab
        foundation(b,g,u.base)
        g.box(x,y,u.base+.187,w,d,H+.038,'qFace23',top='roof')
        g.box(x,y,u.base+.033,w+.11,d+.13,.74,'qShade23')
        f=Frame(x,y,Z)
        roofedge(r,f,w,d,H,'qCorn23',.462,.16)
        if b.name in ('北楼','南楼'):hvac(r,f,w-2,d-1.1,H,4)
        m=Mesh()
        for i,(fr,L) in enumerate(front(x,y,w,d,a,Z)):
            if i not in {'北楼':[1,2,3],'南楼':[0,1,3],'西跨':[3],'东跨':[1]}[b.name]:continue
            count=max(2,round((L-2.3)/3.716))
            pitch=(L-2.3)/count
            is_s=b.name=='南楼' and i==0
            for j,z in enumerate(levels[:-1]):
                h=levels[j+1]-z
                fr.box(m,0,-.092,z+.133,L+.055,.218,.155,'qCorn23')
                for k in range(count):
                    cx=(k-(count-1)/2)*pitch
                    if is_s and j==0 and min(abs(cx+x-196),abs(cx+x-214))<3.58:continue
                    if i%2 and (k+j)%4==2 and j!=0:continue
                    ww=min(pitch*.626,2.57) if i%2==0 else min(pitch*.35,1.23)
                    panel(m,fr,cx,z+.991,ww,h-1.50,(j+k*k+(i%2))%3)
                    if j==0 and k%4==2:
                        fr.box(m,cx+pitch*.48,-.15,.25,.31,.48,H+.11,'qWhite23')
                        fr.cyl(m,cx+pitch*.48+.21,-.169,.33,.058,H-.22,'qSilver23',7)
            if is_s:
                for cx in [196.,214.]:
                    door(m,fr.sub(cx-x,-.36,.026),4.62,2.665,2,'qSilver23','qGlassT23')
                    fr.box(m,cx-x,-1.37,2.875,7.56,2.85,.275,'qWhite23',top='roof')
                    for s in (-1,1):
                        fr.box(m,cx-x+3.11*s,-2.145,.026,.412,.41,2.87,'qWhite23')
                        fr.box(m,cx-x+3.11*s,-2.145,0,.446,.446,.36,'qCap23')
                    fr.box(m,cx-x+2.633,-.13,1.588,.52,.17,.388,'wine15')
        piece(u,m,'01 外墙与台阶',b.name+' · 外窗、门和落水管')
    piece(u,g,'01 外墙与台阶','四翼台基与浅灰实体')
    piece(u,r,'02 屋顶','女儿墙、滴水边与机组')
    g,t=Mesh(),Mesh()
    # P20_12 远景只能判断有宽台阶，级数、台地与两扇门的精确关系不详。
    zbottom=5.012
    g.box(205.,-113.475,4.858,29.56,2.95,Z-4.858,'qFace23',top='qStep23')
    for k in range(15):
        d=.31;depth=-119.45+d*k
        z=zbottom+(k+1)*(Z-zbottom)/15
        # 支路在西端斜走，低阶略缩入
        left=190.63+(14-k)*.176
        g.box((219.37+left)/2,depth+d/2,4.87,219.37-left,d+.009,z-4.87,'qStep23')
        t.box((219.37+left)/2,depth,z-.037,219.37-left,.062,.039,'qCap23')
    piece(u,g,'01 外墙与台阶','南向高差与宽阶',.016,'P20_12 I01')
    piece(u,t,'01 外墙与台阶','入口踏步前沿',0,'P20_12 I01')
def insetdoor(t,fr,x,z,double=False):
    w=1.46 if double else .95
    fr.box(t,x,-.062,z,w+.172,.171,2.334,'qGrain23')
    for s in ([-1,1] if double else [0]):
        d=x+w*s*.25
        fr.box(t,d,-.161,z+.068,w/(2 if double else 1)-.031,.073,2.178,'qDoor23')
        if double:
            for sx in [-.168,.168]:
                fr.box(t,d+sx,-.214,z+.239,.239,.041,1.492,'qGrain23')
                fr.box(t,d+sx,-.237,z+.275,.192,.029,1.431,'qDoor23')
        else:fr.box(t,d,-.224,z+1.417,w*.536,.052,.47,'qDeep23')
        fr.box(t,d+(.267 if not double else -.243*s),-.246,z+.902,.037,.113,.292,'qSilver23')
    fr.box(t,x+w*.52+.234,-.162,z+1.927,.388,.056,.147,'qPlaque23')
def corridor(u,name,f,n,pitch,depth):
    # f 原点在最左柱，局部 +Y 自庭院向房间。转角保留通路。
    L=n*pitch;bottom=Frame(*f.pt(0,depth,0),f.a)
    east=name=='东';ref='P22_27'
    post=Mesh()
    for i in range(n+1):
        if name in '东西' and i in (0,n):continue
        f.box(post,i*pitch,0,0,.383,.414,H+.308,'qWhite23')
        f.box(post,i*pitch,0,0,.424,.448,.136,'qEdge23')
    piece(u,post,'03 天井框架',name+'廊 · 通高白柱与石脚',.009,ref)
    # 布置在墙脚，留出东侧底部贯通的开敞部分。
    slab,rails,details,doors=[Mesh()for i in range(4)]
    for j,z in enumerate(levels):
        if j:
            w=L+(D*2 if name in '南北' else 0)+.044
            d=depth+.22
            f.box(slab,L/2,depth/2-.094,z-.405,w,d,.386,'qCorn23',top='qCorn23')
            f.box(slab,L/2,depth/2-.094,z-.02,w+.014,d+.021,.022,'qTileC23' if j<5 else 'roof')
            f.box(slab,L/2,-.205,z-.436,w,.076,.445,'qWhite23')
            if j<5:
                for k in range(n):
                    cx=(k+.5)*pitch
                    railing(rails,f,cx,-.056,z,pitch-.31,1.066,'qRail23',1.25,5,.035)
                    f.box(rails,cx,-.056,z+1.053,pitch-.31,.089,.058,'qRail23')
                    for x in [-.5,.5]:f.box(rails,cx+x*(pitch-.692),-.056,z,.095,.091,.126,'qShade23')
            else:
                f.box(slab,L/2,-.057,z,L+.385,.216,.415,'qWhite23',top='qSilver23')
                continue
        h=levels[j+1]-z
        for k in range(n):
            cx=(k+.5)*pitch
            f.box(details,cx,1.016,z+h-.476,.645,.498,.086,'qCap23')
            f.box(details,cx,1.016,z+h-.489,.562,.394,.023,'white')
            if k:
                f.box(slab,k*pitch,depth*.53,z+h-.615,.221,depth,.223,'qCorn23')
            if east and j<2:
                for y in [2.46,4.57]:
                    f.box(slab,k*pitch,y,z,.381,.395,h,'qWhite23')
                    f.box(details,k*pitch,y,z,.405,.41,.115,'qDeep23')
                if j==0 and k in (0,2):panel(doors,bottom,cx,z+1.083,1.644,1.152,k+1)
                elif j==0:insetdoor(doors,bottom,cx,z,True)
                elif j==1 and k<2:f.box(details,cx,depth-.11,z+1.319,1.666,.19,.944,'qProp23')
                continue
            wall=bottom
            wall.box(details,cx,-.024,z,pitch,.14,.117,'qEdge23')
            if east and j>=2:wall.box(details,cx,-.061,z+.123,pitch,.144,h-.121,'qWhite23')
            if name=='北' and k==5 and j==0:insetdoor(doors,wall,cx-.031,z,True)
            elif (k+j*2)%4==1 and not (name=='北' and k==5):insetdoor(doors,wall,cx,z,False)
            else:
                panel(doors,wall,cx-.286,z+1.098,min(1.63,pitch*.383),min(1.65,h-1.712),k+j)
                if j and k%2==1:insetdoor(doors,wall,cx+1.217,z)
                if k%3==0:
                    wall.box(details,cx+1.299,-.094,z+.387,.50,.095,.776,'qDoor23')
                    wall.box(details,cx+1.299,-.156,z+.476,.406,.033,.504,'wine15')
            if name=='北' and j>=1 and k in (4,5,6,7):
                for h0 in [.19,.28]:wall.box(details,cx,-.371,z+h-.38-h0,pitch,.067,.049,'qSilver23')
                wall.box(details,cx-.807,-.229,z+h-.867,.066,.408,.232,'qShade23')
            if j>=2:wall.box(details,cx,-.087,z+h-.759,pitch,.155,.073,'qCap23')
        if name=='北' and j==1 or east and j==2:
            if east:
                for a in (.147,):
                    f.box(details,L/2,a,z+1.254,L-.023,.095,.043,'qSilver23')
                for k in range(4):
                    f.box(details,k*pitch,.178,z+.061,.044,.062,1.881,'qSilver23')
            for k in range(14 if east else 9):
                pos=.767+k*.715 if east else L-11.9+k*.741
                # 彩色告示只画底板，不补写遮挡的文字。
                if east:
                    plate=f
                    for yy in (1.325,1.656):
                        y0=.176
                        plate.box(details,pos,y0,z+yy,.656,.049,.292,('qPlaque23','qGlassT23','qBronze23','wine15')[k%4])
                        plate.box(details,pos,y0-.027,z+yy+.033,.517,.016,.13,'qCorn23')
                    continue
                bottom.box(details,pos,-.126,z+1.316,.648,.061,.339,'qPlaque23' if k%3 else 'qGlassT23')
                bottom.box(details,pos,-.139,z+1.018,.626,.049,.144,'qBronze23')
    piece(u,slab,'03 天井框架',name+'廊 · 层板、柱梁与檐口',.009,ref)
    piece(u,rails,'04 廊道与门窗',name+'廊 · 分格横杆与窄立柱',0,ref)
    piece(u,doors,'04 廊道与门窗',name+'廊 · 门、纱窗及窄窗格',0,ref)
    piece(u,details,'04 廊道与门窗',name+'廊 · 柱脚、灯具与告示底板',0,ref)
def fronds(num):
    # 扇叶由每叶的共享叶基、折扇瓣、中肋和各自下垂的叶尖组成。低叶下垂，冠顶短而直立。
    g=Mesh();r=random.Random(923+num)
    H=[7.94,6.03,5.02][num]
    h=H-1.56
    g.cylinder(0,0,-.05,.13,h+.08,'qStem23',11,.095)
    for i in range(int(h*3.7)):
        z=h*i/int(h*3.7)
        g.cylinder(0,0,z,.129-.014*z/h,.104,'qN23' if i%3 else 'qBrown23',8,.116-.013*z/h)
    g.cylinder(0,0,h-.97,.128,1.066,'qBrown23',10,.19)
    for j in range(30):
        a=j*2.39996
        s=sin(a);c=cos(a)
        z=h-1.235+j*.04
        g.rod((.072*c,.072*s,z),(.22*c,.22*s,z+.21),.041,'qW23' if j%4==0 else 'qN23',5,.025)
    for j in range(23):
        a=j*2.39996+num*1.74
        s,c=sin(a),cos(a)
        w=(j+.78)/23
        b=radians(-68+152*w+r.uniform(-4.2,4.2))
        start=h-.91*(1-w)**2
        size=1.053-.28*w
        shaft=(.81+.29*sin(pi*w))*size*r.uniform(.95,1.067)
        q0=(c*.078,s*.078,start)
        q=(shaft*cos(b)*c,shaft*cos(b)*s,start+shaft*sin(b))
        g.rod(q0,q,.029,'qLime23' if w>.67 else 'qOlive23',6,.017)
        # 基部的连续扇面在中段分裂为独立的披针形叶片
        n=19 if w<.87 else 13
        beta=b-.25
        spread=1.269-.423*w**4
        shade=['qBlade23','qGreen23','qOlive23','qLime23','qPale23','qBud23'][min(5,int(5.4*w))]
        back='qOlive23' if w<.6 else 'qLime23'
        def blade(phi,t,fold=0):
            L=t*size*(.909+.16*cos(phi*1.79))
            radial=L*cos(phi);across=L*sin(phi)
            across+=.028*t*sin(a)
            horiz=radial*cos(beta)-fold*sin(beta)
            lift=radial*sin(beta)+fold*cos(beta)-.276*t*t*(1.29-w)
            return (q[0]+horiz*c-across*s,q[1]+horiz*s+across*c,q[2]+lift)
        base=len(g.v);g.v.append(q)
        for k in range(n+1):
            phi=(k*2/n-1)*spread
            g.v.append(blade(phi,.396,-.012))
            if k==n:continue
            g.v.append(blade(phi+spread/n,.452,.026))
        for k in range(n):
            i=base+1+k*2
            g.face((base,i,i+1),back)
            g.face((base,i+1,i+2),shade)
            phi=((2*k+1)/n-1)*spread
            m=len(g.v)
            L=r.uniform(.958,1.136)
            g.v.extend((blade(phi-.57*spread/n,.745,-.036),blade(phi,.82,.018),
                      blade(phi+.57*spread/n,.745,-.036),blade(phi+.025*sin(a+k),L,-.052)))
            g.face((i,m,m+1,i+1),back)
            g.face((i+1,m+1,m+2,i+2),shade)
            g.face((m,m+3,m+1),back)
            g.face((m+1,m+3,m+2),shade)
    return buildmesh('群庐 · 折扇叶 '+str(num+1),g.v,g.f,g.mi,list(g.keys),g.sm)
def planting(trees):
    count=0
    for row in trees.plantlog:
        zone,kind,x,y,h,name=row
        if kind!='棕榈' or y!=-95 or not 197.9<=x<=222.5:continue
        i=round((x-198)/4.89)
        xx,yy,ht=LEAF[i]
        o=bpy.data.objects[name];o.location=(E+xx,N+yy,Z+.052)
        if i>=3:
            o.scale=(1.,1.,1.);o.rotation_euler=(0,0,0)
            o.data=fronds(i-3)
            o['取样']='P22_27 · 可见三株，叶形简化，根部从参考图反投至院坪。'
        else:
            o.scale*=ht/h;o['取样']='延续庭院另一端的示意配置，照片未覆盖。'
        o['所属院落']='S3.03 群庐'
        row[2:5]=[round(E+xx,2),round(N+yy,2),ht];count+=1
    assert count==6
def garden(u):
    g,p,stones,lines=[Mesh()for _ in range(4)]
    g.box(E-X*.5,N-Y*.5,5.942,X+2*D,Y+2*D,Z-5.942,'qShade23',top='qTile23')
    for a in (0,X):g.box(E-a,N-Y*.5,Z,.323,Y+.36,.013,'qEdge23')
    for b in (0,Y):g.box(E-X*.5,N-b,Z,X-.327,.334,.013,'qEdge23')
    # 交错的铜灰缝与浅暖色面砖。靠近入画端以参考图的曲线及石块定位。
    R=random.Random(5622)
    for k in range(38):
        for j in range(12):
            w=(X-.37)/38;d=(Y-.368)/12
            p.box(E-.185-(k+.5)*w,N-.184-(j+.5)*d,Z-.022,w-.008,d-.008,.03,
                  R.choice(['qTileC23','qTile23','qTileL23','qTileD23','qTileWarm23']))
    for x,y,h in LEAF:
        size=1.142 if h>7 else .967
        g.box(E+x,N+y,Z+.021,size,size,.121,'qCap23')
        g.box(E+x,N+y,Z+.141,size-.173,size-.173,.029,'qOlive23')
        for k in range(10):
            a=k*2.39996
            r=(.132+.026*k)*size
            p.ball(E+x+r*cos(a),N+y+r*sin(a),Z+.179,.103,.083,.078,'qGreen23' if k%3 else 'qPale23',6,3)
    # 手读透视素描的锚点，采用分段三次插值，避免矩形铺装上突兀的折点。
    paths=[
        [(-.28,-3.98),(-2.72,-4.448),(-4.93,-4.18),(-6.17,-3.01),(-7.13,-3.57),(-7.26,-4.92),(-6.925,-5.82),(-5.55,-6.72),(-4.94,-8.16),(-5.37,-9.88)],
        [(-7.1,-3.55),(-7.994,-3.47),(-9.66,-2.45),(-10.42,-.73),(-12.77,-.47),(-14.12,-1.14),(-15.42,-2.82),(-15.18,-3.97)],
        [(-7.46,-3.48),(-8.51,-3.81),(-9.52,-3.19),(-10.74,-1.97),(-11.85,-1.832),(-12.81,-2.43),(-13.18,-3.57),(-12.61,-5.86),(-13.56,-7.74),(-14.75,-8.88),(-15.26,-9.88)],
        [(-12.89,-2.53),(-15.18,-3.97),(-17.41,-6.68),(-21.56,-5.99),(-25.78,-4.31),(-28.71,-4.45),(-30.11,-6.08),(-30.8,-8.8),(-32.98,-8.97)]]
    for j,P in enumerate(paths):
        coords=[]
        P=[P[0]]+P+[P[-1]]
        for i in range(1,len(P)-2):
            for k in range(9):
                t=k/9
                weights=[-t*(t-1)**2,(2-5*t*t+3*t**3),t+4*t**2-3*t**3,t*t*(t-1)]
                coords.append(tuple(origin+sum(w*pt[dim]*.5 for w,pt in zip(weights,P[i-1:i+3]))for dim,origin in enumerate([E,N])))
        w=[.248,.189,.434,.266][j]
        lines.stripe(coords,w+.052,Z+.015+j*.005,'qRock23')
        lines.stripe(coords,w,Z+.018+j*.005,'qPeb23')
        for a,b in zip(coords,coords[1:]):
            x,y=a;dx=b[0]-x;dy=b[1]-y;norm=max(.004,sqrt(dx*dx+dy*dy))
            for k in range(4):
                q=R.uniform(-.351,.351)*w/norm
                lines.cylinder(x+k*dx*.25+dy*q,y+k*dy*.25-dx*q,Z+.02+j*.005,.021+R.random()*.017,.004,R.choice(['qStone23','qPale23','qCap23']),6)
    for i,(x,y,rx,ry,rh) in enumerate([(-1.578,-1.527,.747,.599,.426),(-1.722,-1.42,.492,.414,.671),(-1,-1.807,.412,.381,.493),
        (-10.74,-3.87,.747,.58,.487),(-9.565,-4.37,.557,.424,.302),(-3.805,-8.93,.41,.308,.28),
        (-22.76,-4.32,.87,.516,.53),(-28.43,-5.811,.42,.394,.35)]):
        stones.ball(E+x,N+y,Z+rh*(1.18 if i==1 else .786),rx,ry,rh,('qRock23','qStone23','qRockD23','qRock23')[i%4],
            12,7,.249*sin(i+3),.236,R,smooth=False)
    for pce,l in [(g,'院坪、边界与方池'),(p,'浅色地砖与池中植被'),(stones,'角部叠石与近景低石'),(lines,'分支曲线与卵石嵌带')]:
        piece(u,pce,'05 庭院景观',l,0,'P22_27','可见端按图中柱列和地面关系估画。西端延伸、铺装纹样、树池尺度与景石造型为估计。')
def build(u):
    exterior(u)
    for name,x,y,a,n,m,d in [('北',W,N,0,8,DX,D),('东',E,N,-90,3,DY,4.82),
                         ('南',E,S,180,8,DX,D),('西',W,S,90,3,DY,D)]:
        corridor(u,name,Frame(x,y,Z,a),n,m,d)
    garden(u)
