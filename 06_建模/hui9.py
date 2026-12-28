"""荟庐东面。以 P20_14 的 68、76、101 帧与 H01_03 互校。
X 向东为朝湖方向，入口局部坐标 x 向北，负 y 向东。各数值均非现场量测。
"""
from modules import *
from facade9 import finish,layer,door,disc
X=-275.84
Y=-192.36
SYM=.892
W=18.78
D=9.74
HH=9.547
FF=.624
OPEN=2.543
palette.update({'huiStone':'b6afa6','huiLedge':'d4d0c9','huiReveal':'756c64','huiTop':'8e979c',
               'huiGlass':'476773','huiReflect':'587c82','huiLine':'825e51','huiDisplay':'246080',
               'huiSmoke':'405759','huiFloor':'e1d6c3','huiGrate':'a6afb1','huiUpright':'55676c'})
def reshape(u):
    # 后楼顶层通窗，北楼朝庭院为外廊。圆端是三排弧窗，非五层通顶。
    for b in u.blocks:
        if b.name in ('圆头','北圆头'):b.n=3;b.h=12.53
        if b.name=='北楼':b.n=4;b.h=16.35
        if b.name=='西楼':b.n=3;b.h=14.27
    if not any(b.form=='huiDoor' for b in u.blocks):
        u.b('东向凸出门厅',X-D/2,Y,D,W*SYM,11.367,2,0,'huiDoor','huiStone','roof')
    u.floors='南翼约5层，西楼约3层、北楼约4层，临水圆头3排窗，门厅两层通高'
    u.note='按 P20_14 院内正面和 P22_29 湖岸斜照重建东向门厅与北翼。两翼、院墙及藏在屋面后的体量按影像拟合。P20_14 第 68 帧的后楼顶线和门厅檐线接近齐高，后楼按三排窗估算。'
def west_face(g,t,r,fr,L,h):
    """区分西侧后楼的连续顶窗、窄下窗、门厅后墙。"""
    for j in range(3):
        z=j*h/3
        fr.box(g,0,-.087,z,L,.44,.255,'white')
        for k in range(8):
            x=L*((k+.5)/8-.5)
            if j<2 and x<-L/2+16.655:continue
            if j==2:glazing(t,fr,x,-.139,z+.562,L/8-.227,3.567,'huiSmoke',4,1,'metal',.078,True)
            elif j==0:
                for dx in (-.881,.881):glazing(t,fr,x+dx,-.128,z+1.117,.944,2.441,'glass5',1,1,'silver',.067,True)
            else:glazing(t,fr,x,-.134,z+1.161,L/8-1.045,2.367,'glass3',3,1,'silver',.081,True)
        for k in range(9):
            fr.box(g,L*(k/8-.5),-.272,z,.333,.393,h/3,'white')
    fr.box(r,0,-.54,h-.185,L+.28,1.537,.261,'metal')
    for k in range(3):fr.box(r,0,-.312-.441*k,h+.154,L+.27,.116,.097,'silver')
def north_gallery(u):
    # P20_14 末帧可见的北翼外廊，从圆头到门厅旁，保留首层通道。
    b=next(q for q in u.blocks if q.name=='北楼')
    g=Mesh();t=Mesh()
    f=Frame(-268.58,-167.99,u.base);w=34.52
    for j in range(4):
        z=j*b.h/4
        f.box(g,0,-1.228,z+.111,w,2.432,.182,'ivory','walk')
        f.box(g,0,-2.361,z+.061,w,.245,.246,'white')
        for k in range(8):
            x=w*((k+.5)/8-.5)
            door(t,f.sub(x-1.145,-.1,z+.298),1.527,2.945,1,'silver','glass3')
            glazing(t,f,x+.77,-.136,z+1.023,1.953,1.952,'glass5',2,1,'metal',.054)
            if j:railing(t,f,x,-2.281,z+.28,w/8-.22,1.04,'silver',1.74,4,.037)
            disc(t,f,x,-1.388,z+b.h/4+.095,.107)
    for k in range(9):
        x=w*(k/8-.5)
        f.box(g,x,-2.264,0,.493,.526,b.h+.32,'white')
        f.box(g,x,-2.535,.328,.157,.074,b.h-.326,'porcelain')
        f.box(t,x,-1.064,b.h+.511,.194,4.657,.217,'metal')
    for yy in (-3.28,-2.364,-.58,.37):f.box(t,0,yy,b.h+.673,w+.51,.139,.163,'silver')
    finish(u,g,'北楼 · 面向院心的四层柱廊');finish(u,t,'北楼 · 银色外栏、廊门与遮阳架')
def grade(h):
    # 以 P20_14 屋顶、窗头、檐口和门框的实景比例分段控制。压低后楼，不改三级台阶高度。
    levels=((3.50,3.50),(4.02,5.254),(4.81,6.045),(8.194,9.831),(9.823,11.643))
    if h<=levels[0][0]:return h
    for (a,z1),(b,z2) in zip(levels,levels[1:]):
        if h<=b:return z1+(h-a)*(z2-z1)/(b-a)
    return h+1.82
def portalpart(u,g,title):
    g.v=[(x,Y+(y-Y)*SYM,u.base+grade(z-u.base))for x,y,z in g.v]
    if STAGE>=19:
        import hall19
        return hall19.doorpart(u,g,title)
    return finish(u,g,title)
def portal(u):
    f=Frame(X,Y,u.base,90)
    g=Mesh();t=Mesh()
    # 双层门厅、两片通高上窗之间是实柱。底层玻璃门退到出挑的檐板后。
    for side in (-1,1):
        g1=f.sub((W/2-.132)*side,D/2,0,90 if side==1 else -90)
        g1.box(g,0,0,.245,D,.277,HH-.34,'huiStone')
        for j in (0,1):
            for k in range(3):
                p=-D*.5+(k+.5)*D/3
                glazing(t,g1,p,-.201,1.477+j*3.708,D/3-.552,2.653,'huiGlass',3,2,'metal',.061,True)
        for xx in (0,D/2,-D/2):g1.box(g,xx,-.05,.23,.352,.444,HH-.257,'huiLedge')
        g1.box(g,0,-.394,4.272,D+.15,.632,.278,'white')
        g1.box(g,0,-.082,HH-.24,D+.31,.737,.327,'metal')
    f.box(g,0,D/2,.018,W,D+.21,FF-.018,'huiStone','huiFloor')
    f.box(g,0,D/2,HH-.272,W+.186,D,.281,'white','stone2')
    for side in (-1,1):f.box(g,(W/2-.173)*side,D/2,HH,.343,D,.226,'huiStone')
    f.box(g,0,D-.086,HH,W,.254,.223,'huiStone')
    f.box(g,0,-.174,HH,W+.264,.449,.276,'huiStone')
    f.box(g,0,.117,8.194,W,.494,HH-8.194,'huiStone')
    f.box(g,0,.223,4.32,W,.358,.528,'huiStone')
    for x,w in [(-W/2+.32,.657),(0,.799),(W/2-.32,.657)]:
        f.box(g,x,.1,4.285,w,.58,HH-4.203,'huiLedge')
        f.box(g,x,.353,.06,w+.119,.786,4.437,'huiStone')
        f.box(t,x,.239,.183,w+.201,.978,.402,'huiReveal')
    for j in range(-9,10):
        x=j*1.007
        f.box(t,x,-.143,8.216,.016,.016,1.343,'huiTop')
    for k in range(3):f.box(t,0,-.15,8.506+k*.426,W,.024,.013,'huiTop')
    # 横向包檐、下部灯及金属滴水
    f.box(g,0,-.275,4.054,W+1.636,2.731,.361,'huiStone','huiTop')
    f.box(t,0,-1.659,4.087,W+1.68,.163,.291,'huiLedge')
    f.box(t,0,-1.537,3.981,W+1.643,.088,.079,'silver')
    for k in range(17):f.box(t,(k-8)*1.214,-1.744,4.096,.014,.017,.279,'huiReveal')
    for k in range(8):disc(t,f,(k-3.5)*2.356,-.864,4.052,.122)
    portalpart(u,g,'东向门厅 · 两层外凸体量、檐下与石柱')
    portalpart(u,t,'东向门厅 · 石材接缝、吊顶与侧面')
    t=Mesh()
    for s in [-1,1]:
        x=s*4.571
        for i in range(8):
            xx=x+(i-3.5)*1.042
            f.box(t,xx,.192,4.811,1.033,.084,2.755,'huiglass19' if STAGE>=19 else 'huiGlass' if i%3 else 'huiSmoke')
            f.box(t,xx,.186,7.603,1.033,.084,.592,'huiReflect')
            for j in range(0 if STAGE>=19 else 3):
                f.box(t,xx,.131,4.967+1.123*j,1.006,.024,.024,'huiUpright')
        for i in range(9):f.box(t,x+(i-4)*1.042,.084,4.799,.024 if STAGE>=19 else .054,.098 if STAGE>=19 else .168,3.429,'huiUpright')
        for z in (4.798,7.535,8.175):f.box(t,x,.09,z,8.351,.168,.073,'metal')
        # 石框内四扇玻璃门，上部亮窗，外侧浅边框。室内从专用机位观察。
        f.box(t,x,.338,3.46,8.397,.523,.633,'huiStone')
        for j in [-1,1]:
            f.box(t,x+j*3.219,.506,FF,2.117,.304,3.269,'huiStone')
        door(t,f.sub(x,.392,FF),4.824,2.852,2,'metal','huidoor19' if STAGE>=19 else 'transparent')
        for hh in (FF+.127,FF+2.352,FF+2.843):
            f.box(t,x,.201,hh,5.226,.239,.112,'white')
        for sign in (-1,1):
            f.box(t,x+2.512*sign,.208,FF,.154,.238,3.136,'white')
        for i in range(4):f.box(t,x+(i-1.5)*1.208,.254,1.52,1.104,.022,.068,'frost')
    portalpart(u,t,'东向门厅 · 两组门、上亮和双开间幕墙')
    # U16 忆及三级。以广场面 +.202 起、三次抬升，最上一级与门槛前平台齐平。
    g=Mesh()
    f.box(g,0,-.412,.078,W+.31,.834,FF-.078,'huiStone','huiLedge')
    for j in range(3):
        z=.202+(FF-.202)*(j+1)/3
        f.box(g,0,-1.692+.343*j,.097,W+.569-j*.084,.346,z-.097,'huiStone','huiLedge')
        f.box(g,0,-1.847+.343*j,z-.046,W+.57-j*.084,.057,.052,'huiLedge')
        for i in range(-7,8):f.box(g,i*1.181,-1.688+.343*j,z-.002,.008,.33,.004,'huiReveal')
        for inset in (.035,.061):f.box(g,0,-1.832+inset+.343*j,z,W+.238,.009,.004,'huiReveal')
    for s in (-1,1):f.box(g,4.571*s,-.316,FF+.001,4.28,.715,.016,'huiReveal')
    for j in range(12):f.box(g,0,-2.463-j*1.207,.144,W-.02,1.207,.058,'walk')
    for xx in (-8.737,8.737):
        for j in range(22):f.box(g,xx,-1.628-.639*j,.197,.153,.624,.019,'huiReveal')
    portalpart(u,g,'东向门厅 · 三级踏步、门垫与前场')
    hall(u,f)
def hall(u,f):
    # 照片中的通高大厅局部，没有向教学办公室或其他空间延伸。
    g=Mesh();t=Mesh()
    for s in (-1,1):
        f.box(g,s*8.931,5.15,4.047,.574,9.375,.287,'ivory')
        for xx in (.451,.798):
            f.box(g,s*xx,D/2,FF-.001,.248 if xx>.5 else .065,D,.012,'huiLine')
        f.box(g,s*6.769,D/2,FF-.001,.107,D,.012,'huiLine')
    for j in range(12):f.box(g,0,j*.794+.429,FF-.001,W-.566,.012,.007,'huiLedge')
    f.box(g,0,8.163,4.018,W,3.154,.313,'porcelain','huiFloor')
    f.box(g,0,6.651,3.296,W,.279,1.069,'ivory')
    for xx in (0,-8.17,8.17):
        f.box(g,xx,6.815,FF,.561,.565,8.947,'ivory')
        f.box(g,xx,6.815,FF,.601,.598,.197,'huiLine')
    for s in (-1,1):
        railing(t,f,4.193*s,6.721,4.331,7.746,1.25,'silver',1.43,3,.043)
        f.box(g,s*4.445,9.036,FF,8.79,.215,8.997,'white')
        glazing(g,f,4.176*s,8.823,5.015,7.567,3.716,'huiReflect',5,3,'white',.084)
        door(t,f.sub(s*3.521,8.676,FF+.024),3.59,2.91,2,'silver','huiGlass')
        for k in (-1,1):
            x=s*(1.197 if k<0 else 6.531)
            f.box(t,x,8.826,1.615,1.135,.162,1.24,'huiDisplay')
            for j in range(4):f.box(t,x,8.734,2.563-.196*j,.869,.034,.098,'porcelain')
    for j in range(9):
        x=(j-4)*2.009
        f.box(t,x,D/2,8.979,.103,D,.218,'silver')
        for y in (1.647,4.154,7.191):
            f.box(t,x+.569,y,9.033,.182,1.249,.128,'led')
    portalpart(u,g,'东向门厅 · 地面嵌带与二层开敞回廊')
    portalpart(u,t,'东向门厅 · 局部室内栏杆、灯带和门扇')
    # 室内补光让二层回廊在玻璃后保持可辨
    lamp=bpy.data.lights.new('荟庐入口 · 透射补光',type='AREA')
    lamp.shape='RECTANGLE';lamp.size=14.14;lamp.size_y=5.53;lamp.energy=146 if STAGE>=19 else 982;lamp.color=(1.,.962,.91)
    ob=locate(bpy.data.objects.new('S2.02 │ 入口天光补偿',lamp),group('V0','02 采光'),f.pt(0,1.346,grade(6.897)))
    ob.rotation_euler=(Vector(f.pt(0,6.994,2.11))-ob.location).to_track_quat('-Z','Y').to_euler()
    # 只使用校方 L91_01、M03_01 可辨识的文字
    for x,txt in [(-4.03,'信敏廉毅'),(4.03,'笃学崇德')]:
        o=glyph('S2.02 │ 门厅内梁 · '+txt,txt,f.pt(x*SYM,6.478,grade(3.821)),5.128*SYM,.513,.049,'redScreen9',*layer(u),yaw=90,font='STKAITI.TTF',spacing=1.67)
        o['参考']='L91_01 M03_01';o['说明']='室内梁面文字，字号和字体近似'
def views(camera):
    for code,title,eye,target,kw,sz,src in [
        ('H11','从西湖望荟庐入口',(-99.08,-161.35,49.37),(-262.039,-184.14,13.76),dict(ortho=85.9),(2516,1360),'U10 · 比对红圈位置，两翼与主入口'),
        ('H12','荟庐双开间玻璃门厅',(-247.81,-190.553,6.79),(-275.62,-191.67,11.54),dict(lens=22.14),(2400,1349),'P20_14 第 68 帧 · 双门和挑檐'),
        ('H13','北翼侧看门厅凸出',(-261.745,-174.203,10.017),(-278.445,-190.669,9.932),dict(lens=25.93),(2260,1412),'P20_14 H01_03 · 院落转角、挑出进深'),
        ('H14','门内通高大厅局部',(-276.821,-191.365,6.83),(-282.523,-191.424,8.114),dict(lens=11.74),(2360,1400),'L91_01 M03_01 · 内梁、开放二层与地面分带'),
        ('H16','荟庐门前三级与两组门',(-270.68,-183.845,6.901),(-275.665,-192.98,6.871),dict(lens=22.574),(2312,1440),'U16 P20_14 · 三级按记忆暂设，高差和材质待拍'),
        ('H15','荟庐北楼外廊和三层弧窗',(-252.482,-190.673,6.963),(-254.77,-169.13,11.739),dict(lens=22.09),(2448,1376),'P20_14 第 101 帧 · 临水圆端和外廊')]:
        c=camera(code,title,eye,target,**kw,size=sz,ref=src)
        c['曝光补偿EV']=.725 if code=='H14' else .414
