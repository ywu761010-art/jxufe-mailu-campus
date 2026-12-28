"""田径场西看台。X 随面向跑道方向增加，Y 以看台中线 210 为零，单位 m。
W91_07 看整面与两跑，H01_09、C08_06 排除临时背景板，W92_07 见下弦和立柱。
N93_01、H01_09 与 W81_07、14 交叉确认台面后的高差、浅色背墙、顶部栏和台下内退。
所有数值是按模型现有尺寸与像素比例反推的估计，勿用于工程。
"""
from modules import *
from facade9 import finish,door
if STAGE>=20:
    # 新阶段仍沿用既有台下器材示意和两列台阶。入口与外墙由现场层替换。
    def finish(u,g,title,bev=0):
        import study10
        return study10.piece(u,g,'中央平台与前梯',title,bev)
B=0.206                  # 相对看台地坪，接跑道外沿
H=3.266                  # 中间平台
A=8.65                   # 中间台面半长
L=5.40                   # 台阶沿 Y 方向水平长度
F=177.41                 # 前缘。跑道最西侧白线约在 X178.74
N=18
CS=(-12.15,-4.05,4.05,12.15)
if STAGE>=20:
    # 按 F091–094 中台口、两侧楼梯、前后柱与下部砖缝的相对比例重定。
    H,A,L,F,N=3.193,7.961,4.865,177.342,17
palette.update({'standFace':'d3d1cb','standLip':'eeefec','standEdge':'aaa9ac','standRiser':'ada59c',
                'standSeat':'c7bfb3','standBeam':'706d6a','standLow':'717b80','standJoin':'797875'})
def platform(u,f):
    g=Mesh()
    # 看台下的退墙，平台前缘到首排柱之间留出通道
    undercroft(u,f)
    f.box(g,171.59,0,H-.46,5.68,32.4,.46,'standLip','standSeat')
    for y in [-12.05,12.05]:
        f.box(g,174.288,y,H-.21,.281,8.28,.216,'standLip','walk')
    f.box(g,(174.25+F)*.5,0,H-.43,F-174.25,A*2,.43,'standLip','standSeat')
    for i in range(5):
        x=174.62+i*.63
        f.box(g,x,0,H,.009,2*A,.004,'stone2')
    for j in range(-8,9):
        f.box(g,173.06 if abs(j)<5 else 171.48,j*1.86,H-.0005,8.64 if abs(j)<5 else 5.21,.011,.003,'standEdge')
    for y in (-7.69,-4.15,0,4.15,7.69):
        f.box(g,175.57,y,H-.61,3.37,.334,.195,'standFace')
        # 闭幕式照片中白色挑边的下方通长敞开，支承贴近后排门墙。
        f.box(g,174.302,y,B-.12,.416,.356,H-B-.37,'standLip')
        f.box(g,174.306,y,B-.04,.458,.398,.187,'standEdge')
        f.beam(g,(174.43,y,H-1.061),(175.227,y,H-.499),.266,.212,'standFace')
    f.box(g,F+.029,0,H-.571,.086,2*A,.233,'standLip')
    for i in range(-8,9):
        f.box(g,F+.082,i*1.003,H-.567,.006,.009,.556,'standEdge')
    for y in (-7.903,7.903):
        f.box(g,175.348,y,B-.09,2.42,.206,H-B-.32,'standFace')
    f.box(g,F+.034,0,H-.343,.092,2*A,.361,'standLip','white')
    finish(u,g,'主席台 · 前伸平台、下廊及挑梁')
    g=Mesh()
    f.box(g,175.66,0,B-.25,3.616,28.73,.25,'concrete','walk')
    for d in ([] if STAGE>=20 else [-1,1]):
        f.box(g,175.834,d*16.615,B-.22,3.26,.898,.22,'concrete','walk')
    finish(u,g,'主席台 · 台下前廊铺地')
    # 主席台前沿的低护栏。H01_09 台下没有整面红墙。
    g=Mesh()
    railing(g,f.sub(F-.115,0,0,90),0,0,H+.017,2*A-.097,1.027,'silver',1.466,3,.041)
    for s in (() if STAGE>=20 else (-1,1)):
        railing(g,f.sub(174.33,s*15.097,0,90),0,0,H,1.94,1,'silver',1.4,3,.039)
    finish(u,g,'主席台 · 前沿与两端防护')
def undercroft(u,f):
    """U17。平台正下方为器材间，间隔处另有门和穿出通道。设备布置只做可隐藏示意。"""
    g=Mesh();t=Mesh();m=Mesh()
    # 顶棚剖视和日常门洞共用的环境补光，不计作实物。
    for y in (-15.211,-10.98,-4.,4.,10.98,15.211):
        lamp=bpy.data.lights.new('台下剖视 · 环境补光',type='AREA')
        lamp.shape='RECTANGLE';lamp.size=3.85;lamp.size_y=1.29 if abs(y)>14 else 5.03
        lamp.energy=46 if abs(y)>14 else 248;lamp.color=(1,.945,.862)
        locate(bpy.data.objects.new('S4.04 │ 台下补光',lamp),group('V0','02 采光'),f.pt(171.54,y,2.59))
    # 连续地面、后墙与平台两端的边墙
    f.box(g,171.483,0,B-.314,5.681,32.563,.314,'concrete','walk')
    if STAGE<20:f.box(g,168.86,0,.015,.218,28.211,H-.426,'standFace')
    f.box(g,174.013,0,2.526,.248,28.17,.361,'standLip')
    for y in (-14.078,-7.937,0,7.937,14.078):
        f.box(g,171.46,y,.013,5.41,.163,H-.427,'standFace')
    # 不穿门洞。中间四个门扇和门框可与墙体分开编辑。
    centers=(-5.87,-2.04,2.04,5.87)
    edges=[(-14.135,centers[0]-1.02)]+[(a+1.02,b-1.02)for a,b in zip(centers,centers[1:])]+[(centers[-1]+1.02,14.135)]
    for a,b in edges:
        f.box(g,173.973,(a+b)/2,.06,.226,b-a,2.592,'standFace')
    for y in centers:
        q=f.sub(173.91,y,B,90)
        door(t,q,2.041,2.344,trim='metal',glass='standLow')
        for s in (-1,1):
            q.box(t,s*.507,-.074,.23,.804,.07,1.285,'standBeam')
            q.box(t,s*.507,-.075,1.66,.804,.071,.522,'glass5')
            for j in range(5):q.box(t,s*.507,-.124,.348+.061*j,.643,.041,.027,'silver')
        q.box(t,0,-.051,2.185,1.949,.15,.163,'silver')
        for xx in (-1.05,1.05):q.box(t,xx,-.013,0,.092,.213,2.432,'standEdge')
    for y in (() if STAGE>=20 else (-15.211,15.211)):
        # 最内、外两个立边之间一直通至看台背后。按照片可见的方向，将门扇示意为沿通道打开。
        for ss in (-1,1):
            f.box(g,171.501,y+ss*.956,B,5.581,.147,H-B-.321,'standFace')
            f.box(t,174.198,y+ss*.921,B,.199,.131,2.49,'standLow')
            # 两扇深灰门分别贴边收起
            f.box(t,173.649,y+ss*.857,B+.043,.867,.084,2.288,'standLow')
            for j in range(6):f.box(t,173.65,y+ss*.804,B+.282+.061*j,.629,.027,.029,'silver')
            f.rod(t,(173.329,y+ss*.79,B+.812),(173.329,y+ss*.79,B+1.181),.023,'silver',8)
            f.box(t,174.371,y+ss*.958,B,.176,.197,.247,'standEdge')
        f.box(g,171.608,y,B+2.495,5.607,1.827,.143,'standLip')
        f.box(t,174.271,y,B+2.337,.217,1.977,.158,'standLow')
        for x in (170.387,173.28):f.box(t,x,y,B+2.461,.417,.265,.039,'led')
        f.box(g,166.912,y,B-.146,3.847,2.069,.146,'walk')
        f.box(g,175.84,y,B-.145,3.42,1.931,.145,'walk')
    finish(u,g,'台下 · 中央器材间' if STAGE>=20 else '台下 · 两侧穿行门洞与中央器材间')
    finish(u,t,'台下 · 器材门' if STAGE>=20 else '台下 · 器材门与两侧打开的通道门')
    # 不假定器材库存。简化一组球架、一叠垫和若干跨栏架，独立对象可直接关闭。
    for s in (-1,1):
        q=f.sub(170.017,s*4.435,B,90)
        for x in (-1.817,1.817):
            for y in (-.261,.261):
                q.cyl(m,x,y,.023,.036,1.542,'steel',8)
                q.cyl(m,x,y,.005,.088,.054,'rubber',9)
        for j in range(3):
            for y in (-.165,.165):q.box(m,0,y,.157+j*.468,3.75,.047,.061,'silver')
            if s<0:
                for k in range(7):
                    m.ball(*q.pt((k-3)*.433,0,.289+j*.468),.154,.154,.154,'terracotta' if j!=2 else 'ivory',10,6)
            else:q.box(m,0,0,.205+j*.468,3.388,.574,.302,'blueRail' if j==2 else 'tealGreen9')
        for k in range(4):
            x=171.21+k*.375;y=6.544*s
            for ss in (-1,1):
                f.box(m,x,y+ss*.572,B,.537,.04,.054,'silver')
                f.box(m,x+.14,y+ss*.572,B+.051,.046,.04,.873,'board')
            f.box(m,x+.14,y,B+.91,.057,1.25,.083,'white')
    obj=finish(u,m,'台下 · 体育器材示意（可隐藏）')
    obj['说明']='U17 只确认放置体育器材，门数、架子、球、垫和跨栏架种类及位置均为示意。'

def flights(u,f):
    # 南北两跑均由外往中线升高，前后双栏杆。下方留空。
    for s in (-1,1):
        g=Mesh();t=Mesh()
        top='南' if s<0 else '北'
        x1,x2=(175.161 if STAGE>=20 else 174.427),F
        zstep=(H-B)/N
        walk=L/N
        for i in range(N):
            y=s*(A+L-walk*(i+.5));z=B+(i+1)*zstep
            f.box(g,(x1+x2)/2,y,z-zstep-.095,x2-x1,walk+.002,zstep+.095,'stepRed20' if STAGE>=20 else 'standRiser','redTop20' if STAGE>=20 else 'standSeat')
            f.box(g,(x1+x2)/2,y+s*(walk*.5-.031),z-.032,x2-x1+.009,.062,.034,'redLip20' if STAGE>=20 else 'standLip')
            for j in (.045,.077):f.box(g,(x1+x2)/2,y+s*(walk*.5-j),z+.002,(x2-x1-.135) if STAGE>=20 else 2.862,.011,.004,'stepRed20' if STAGE>=20 else 'standJoin')
        # 梯板底面与两侧白色压边，截面随台阶斜率改变
        for x,w,drop in [((x1+x2)/2,2.92,.268),(x1+.048,.136,.37),(x2-.048,.136,.37)]:
            pos0=(x,s*(A+L),B+.047-drop/2)
            pos1=(x,s*A,H+.047-drop/2)
            f.beam(g,pos0,pos1,w,drop,'standLip' if w<1 else 'standFace')
        for x in (x1+.089,x2-.089):
            for j in range(6):
                a=j/5
                f.cyl(t,x,s*(A+L*(1-a)),B+(H-B)*a-.007,.038,1.116,'silver',10)
                f.cyl(t,x,s*(A+L*(1-a)),B+(H-B)*a-.003,.071,.071,'standEdge',10)
            for dz in (.541,.834,1.111):
                f.rod(t,(x,s*(A+L),B+dz),(x,s*A,H+dz),.039 if dz>1 else .022,'silver',9)
                for y,z,d in [(A+L,B,1),(A,H,-1)]:
                    f.rod(t,(x,s*y,z+dz),(x,s*(y+d*.293),z+dz),.037 if dz>1 else .022,'silver',9)
        finish(u,g,'主席台 · '+top+'侧上台石阶')
        finish(u,t,'主席台 · '+top+'侧双边扶手')
def seats(u,f):
    # C08_06、P20_07：两侧前排有一段白色挡墙，不是落地的一整坡，也没有三座等距玻璃门脸。
    g=Mesh();t=Mesh();z0=1.916;rise=.376
    # I01 西看台南北全长目读约 113 米，端点有树冠遮挡。保留台中心 X、Y，南端取 152，北端取 264。
    for s in (() if STAGE>=20 else (-1,1)):
        end=58 if s<0 else 54
        width=end-16.2
        mid=s*(16.2+width/2)
        piers=14 if s<0 else 13
        f.box(g,171.532,mid,-.14,5.564,width,z0+.14,'standFace','stone2')
        for k in range(piers+1):
            y=s*(16.2+k*width/piers)
            f.box(g,174.41,y,B-.015,.24,.227,z0-B+.04,'standLip')
        f.box(g,174.411,mid,z0-.228,.315,width+.03,.242,'standLip')
        f.box(g,174.356,mid,B,.207,width+.02,.141,'standEdge')
        # 两侧座席各留四道上席窄阶。挡墙开间、窄阶数量与间距为近似。
        route=[17.635+(end-1.335-17.635)*j/3 for j in range(4)]
        ranges=list(zip([16.2]+[a+.786 for a in route],[a-.786 for a in route]+[end]))
        for j in range(8):
            x=173.25-(j+.5)*.568
            z=z0+rise*(j+1)
            for lo,hi in ranges:
                f.box(g,x,s*(lo+hi)/2,z0-.012,.571,hi-lo,z-z0+.012,'standRiser','standSeat')
                f.box(g,x+.255,s*(lo+hi)/2,z-.072,.083,hi-lo,.071,'stone2')
                for m in range(1,int((hi-lo)/1.45)+1):
                    f.box(g,x,s*(lo+m*1.45),z,.555,.011,.003,'standJoin')
            for yy in route:
                w=1.572
                for p in (0,1):
                    f.box(g,x+.142-p*.284,s*yy,z0-.02,.286,w,rise*(j+.5+p*.5)+.02,'stone2','standSeat')
                if j%2==0:f.cyl(t,x,s*(yy+.71),z-.192,.033,1.216,'silver',9)
                for hh in (.474,1.033):
                    f.rod(t,(x+.284,s*(yy+.71),z-rise+hh),(x-.284,s*(yy+.71),z+hh),.035,'silver',8)
        railing(t,f.sub(174.262,mid,0,90),0,0,z0,width-.19,.879,'silver',1.579,3,.036)
        # 端部收边与开敞侧短栏，端墙不额外设置房间。
        for j in range(8):
            x=173.25-(j+.5)*.568
            f.box(g,x,s*(end-.078),z0,.57,.156,rise*(j+1)+.181,'standFace')
            if j%2==0:f.cyl(t,x,s*(end-.078),z0+rise*j+.165,.041,1.317,'silver',9)
            for hh in (.706,1.204):
                f.rod(t,(x+.284,s*(end-.078),z0+rise*j+hh),(x-.284,s*(end-.078),z0+rise*(j+1)+hh),.036,'silver',7)
        f.box(g,168.809,mid,z0+8*rise,.178,width,.864,'standLip')
        f.box(g,168.809,mid,z0+8*rise+.835,.239,width,.061,'standFace')
        # 与主席台顶平接的侧向过渡及通道
        for j in range(8):
            f.box(g,173.81,s*(16.2+(j+.5)*.321),z0,1.153,.322,(H-z0)*(8-j)/8,'standRiser','standSeat')
        f.box(g,171.06,s*16.165,z0,4.61,.142,1.536,'standFace')
        railing(t,f.sub(168.813,mid,0,-90),0,0,z0+8*rise+.896,width,.237,'silver',1.782,1,.039)
    # 从 W81_14 看主席台背后是实墙加一道低栏，H01_09 和 N93_01 可见柱后起级。
    # 级深、数量均作估计。前排柱以东仍为完整平台，东西向走道穿过两道错开的小阶。
    backs=Mesh();edges=Mesh()
    for j in range(4):
        x=172.35-(j+.5)*.633
        rise=.243
        for lo,hi in ((-16.15,-8.926),(-7.457,7.457),(8.926,16.15)):
            top=H+rise*(j+1)
            f.box(backs,x,(lo+hi)/2,H,.634,hi-lo,rise*(j+1),'standRiser','standSeat')
            f.box(edges,x+.281,(lo+hi)/2,top-.032,.071,hi-lo,.033,'standFace')
            for m in range(int((hi-lo)/1.503)):
                f.box(edges,x,lo+(m+1)*1.503,top,.623,.011,.004,'standJoin')
        for y in (-8.1915,8.1915):
            for n in (0,1):
                f.box(backs,x+(.15825 if not n else -.15825),y,H,.3175,1.469,rise*(j+.5+n*.5),'standRiser','standSeat')
    f.box(backs,169.282,0,H,.942,32.3,.972,'standFace','standSeat')
    f.box(backs,168.853,0,H+.972,.189,32.286,1.079,'standFace')
    f.box(edges,168.853,0,H+2.035,.252,32.34,.072,'standEdge','standLip')
    railing(edges,f.sub(168.853,0,0,-90),0,0,H+2.087,32.28,.286,'silver',1.804,1,.031)
    for s in (-1,1):
        for j in range(3):
            f.box(backs,170.008+j*.796,s*16.142,H+.968-j*.239,.802,.152,.89,'standFace')
    b=finish(u,backs,'主席台 · 柱后阶座、两道上席小阶与背墙')
    b['依据']='N93_01 H01_09 W81_07 W81_14'
    b['说明']='影像支持阶座与矮背墙。模型暂取四级，上席小阶、挡边与分缝按遮挡范围估建。'
    finish(u,edges,'主席台 · 背墙压顶、低栏与阶座边缘')
    if STAGE>=20:return
    finish(u,g,'散座 · 白挡墙、混凝土阶座与上席小阶')
    finish(u,t,'散座 · 分段防护与后沿栏杆')
def canopy(u,f):
    g=Mesh();t=Mesh()
    # W91 正面有四列方柱与三跨。W92_07 可见后排平行方柱及底部透空桁架。
    for y in CS:
        for x in (169.567,173.014):
            f.box(t,x,y,H,.482,.493,7.91-H,'standFace')
            f.box(t,x,y,H,.55,.557,.287,'standEdge')
            f.box(t,x,y,7.145,.549,.568,.84,'standLow')
            f.box(t,x,y,7.037,.618,.613,.154,'metal')
            f.box(t,x+.242,y,H+.52,.019,.029,3.317,'standEdge')
            for side in (-1,1):
                f.box(t,x+.235,y+.239*side,H+.289,.018,.013,4.303,'standLip')
        for z in (7.207,8.016):f.box(t,170.921,y,z,8.124,.151,.163,'standBeam')
        for j in range(10):
            x=166.882+j*.805
            f.rod(t,(x,y,7.32 if j%2 else 8.07),(x+.805,y,8.07 if j%2 else 7.32),.047,'silver',8)
    for x in (167.445,169.567,171.292,173.014,174.919):
        for z in (7.222,8.031):f.box(t,x,0,z,.121,34.89,.131,'standLow')
        for i in range(40):
            y=-17.425+i*.87125
            f.rod(t,(x,y,7.279 if i%2 else 8.11),(x,y+.87125,8.11 if i%2 else 7.279),.039,'metal',7)
    # W91_07 中檐角到台面的落差约为檐宽的两成。保留台高和台阶，调整支承柱与上部结构高度。
    t.v=[(x,y,z+(1.75 if z>u.base+5.7 else 0))for x,y,z in t.v]
    for x in (169.567,173.014):
        for y in CS:
            for j in range(1,6):
                f.box(t,x,y,H+.223+j*.988,.492,.501,.018,'standJoin')
    finish(u,t,'主席台 · 三跨柱列与雨棚纵横桁架')
    # 前沿斜包板与屋面分件，柱间不设永久的赛事标牌
    for i in range(28):
        y=(i-13.5)*1.25
        f.box(g,172.97,y,8.148,12.05,1.246,.332,'standFace','metal')
        f.box(g,178.989,y,8.051,.182,1.234,.759,'standFace','standLip')
        f.box(g,172.967,y+.625,8.48,12.023,.043,.083,'silver')
        f.beam(g,(175.022,y,7.264),(178.988,y,8.099),1.241,.156,'standFace')
        f.box(g,166.964,y,7.868,.11,1.248,.779,'standFace','standLip')
    for s in [-1,1]:
        f.box(g,172.959,s*17.491,7.915,11.91,.143,.8,'standFace','standLip')
        f.box(g,172.959,s*17.42,8.529,11.99,.163,.206,'metal')
        f.box(g,166.92,s*12.13,7.845,.3,10.28,.11,'silver')
        f.rod(g,(166.99,s*12.15,7.97),(169.203,s*12.15,7.658),.091,'silver',9)
        f.cyl(g,169.203,s*12.15,H+.06,.091,7.62-H,'silver',10)
    g.v=[(x,y,z+(1.75 if z>u.base+5.7 else 0))for x,y,z in g.v]
    finish(u,g,'主席台 · 浅灰屋面与上扬檐口分板')
def install(u):
    f=Frame(0,210,u.base)
    platform(u,f);flights(u,f);seats(u,f)
    if STAGE<20:canopy(u,f)
def views(camera):
    for k,name,eye,target,kw,size,ref in [
        ('W01','西看台同角度复看',(298.8,202.34,35.3),(173.68,210,12.87),dict(ortho=66.97),(2700,1060),'U08 · 依截图中朝向复核'),
        ('W02','看台正面与两侧上台阶梯',(216.3,210,12.114),(174.42,210,12.06),dict(lens=36.5),(2690,1170),'W91_07 · 运动会布景不入模'),
        ('W03','南端沿跑道看主席台',(185.325,186.655,9.947),(174.967,204.055,11.467),dict(lens=24.1),(2268,1436),'C08_06 P20_07 W95_09 · 柱廊与台下空间'),
        ('W04','主席台北梯与平台连通',(181.643,229.935,14.55),(175.34,220.701,12.033),dict(lens=24.47),(2280,1520),'H01_09 W92_07 · 从场内近看梯段'),
        ('W09','从场内斜看平台和后排阶座',(223.71,181.72,9.381),(174.041,202.732,11.83),dict(lens=30.5),(2320,1704),'N93_01 N93_04 · 空场观察与活动照片被挡区域'),
        ('W10','台面挑檐与器材间门前廊',(195.758,210.076,9.423),(173.014,210,12.866),dict(lens=24.74),(2560,1144),'W81_07 W81_12 W81_14 · 去除横幅音响观察门前空间与棚下背墙'),
        ('W11','在跑道回看和庐东端挑架',(195.45,237.761,10.956),(142.982,226.669,24.66),dict(lens=26.517),(2376,1584),'P21_23 N93_04 · 核对格架、机房和端墙开间'),
        ('W06','平台南侧间隔的通道门',(182.069,194.832,9.617),(171.56,194.777,9.644),dict(lens=27.3),(2148,1352),'U17 H01_09 · 器材间与阶座中间'),
        ('W07','器材间与两条贯通巷道剖视',(171.738,210,72.4),(171.738,210,9.4),dict(ortho=37.58),(1136,2324),'U17 · 正北向，剖到器材间。器材仅示意'),
        ('W08','平台北侧间隔的通道门',(181.927,225.36,9.72),(171.77,225.138,9.315),dict(lens=29.3),(2180,1340),'U17 · 靠和庐一侧，门开度估计'),
        ('W05','看台雨棚下的平面剖视',(173,210,72.4),(173,210,11.11),dict(ortho=39.5),(1170,2400),'U08 W91_07 · 正北朝上，相机近裁只隐藏顶棚及上半柱')]:
        v=camera(k,name,eye,target,size=size,ref=ref,**kw)
        if k=='W07':v.data.clip_start=72.4-10.134
        if k=='W05':v.data.clip_start=72.4-14.7
        v['曝光补偿EV']=.37
