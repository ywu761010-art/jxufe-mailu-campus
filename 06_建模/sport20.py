"""v20 体育馆、田径场和西看台。F 号只作为现场参考索引，工程不读取照片。"""
from fieldtools15 import *
import eaves20 as e, gymsouth20 as south, gymrear20 as rear, westfield20 as west, track20 as field
REPLACE={'S4.03','S4.04'}
def photos(a,b):return ' '.join(f'F{i:03d}'for i in range(a,b+1))
def prepare():
    import way20,plan
    plan.grade=way20.level
    import backhall20
    backhall20.prepare()
    u=update('S4.03',20,photos(79,87)+' N08_14 P21_20 P22_24 H01_09 M03_04 I01 A20 SZ20',
        '体育馆三跨起伏檐、百叶、采光带和东面灰白砖墙。南端蓝牌门、双侧外梯下卷帘门与中跨停车入口分开。北面长平台、外梯、小门和三层横带',
        '檐高、窗数、坡道深度、外梯级数与退距按照片估计。蓝牌只取能辨的前三字。西侧与山墙按航拍、局部侧照估计，未推断室内和地下层',
        'W21 W22 W23 W24 W25 W26 W27 W28 W29 W44 W45 W46 W47 W48 W49 W50 W56','现场九个角度，航片约束范围，校方资料辅助')
    u.floors='校方介绍三层，分跨及层高估算'
    for b,h in zip(u.blocks,[23.64,27.716,22.808,10.743]):b.h=h
    v=update('S4.04',20,photos(88,95)+' F100 F101 U08 U17 U27 I01 W91_07 W92_07 W95_09 W81_07 W81_14 H01_09 N93_01 C08_06',
        '中央高台两侧红梯、双排方柱、斜檐与透空网架。器材间外两条通道通到路侧。对着看台，左为南侧2号出口和男厕，右为北侧3号出口和女厕。南端有两台蓝色移动梯，背面窗带设铁栅',
        '座阶与梯级数、门洞净宽、门扇开度与后墙跨数按影像推定。器材、活动梯与箱体位置示意，未复制临时背景板。台下内部只作功能示意',
        'W30 W31 W32 W33 W34 W35 W36 W37 W42 W43 W51 W52 W53 W54 W56 W58 W59 W60 W07','现场前后立面、用户说明与校运会公开照片')
    v.floors='前伸平台、两侧通道、台下器材间和单层遮棚'
    v.blocks.clear()
    v.b('中央平台和两侧上台阶梯',173.02,210,8.644,33.884,5.27,1,0,'stand','stone','roof')
    v.b('南侧阶座',172.258,172.529,7.164,41.058,4.988,1,0,'stand','stone','roof')
    v.b('北侧阶座',172.258,245.471,7.164,37.058,4.988,1,0,'stand','stone','roof')
    v.b('斜包檐与三角网架',172.496,210,11.832,35.39,1.642,0,0,'canopy','metal','metal',8.813)
    spot('S4.T','S4','田径场',(225.,210.),7.8,
         photos(88,100)+' I01 N93_04 P21_23 P20_07 W95_09 H01_09',
         '直道与弯道、东西场边窄草带、内场红弓区和活动球门。对看台的东侧三根旗杆中杆较高，围栏有红底单字牌。看台两端有铁丝网',
         '继承八道和四百米模板，未测量场地。东侧红牌两处字被挡留空。球门可移动，旗杆高度、围网、标线及高杆顶部按远景估算',
         'W30 W31 W37 W38 W39 W40 W41 W51 W55 W56 W60',20,'实景与影像对照，标准尺寸为估计约束','04 田径与足球')
    spot('R02','R0','乐群大道',(161.09,28.55),7.8,
         photos(79,87)+' F101 I01 M01','保留既有道路，体育馆侧补分段树列、沿街灰砖步道、照明、坡脚与门前铺装。看台背侧树列避开两条通道',
         '宽度、高程、树种、灯具与树位估计，非导航或交通资料','W21 W23 W26 W28 W29 W43 W44 W56',20,'现场和已有中心线交叉对照')
    spot('R38','R0','南区东缘步径',(275.5,124),7.8,
         'F096 F097 F098 F099 I01 M01','东侧步道绕到田径场栏外，在树带与旗台之间与原路接合',
         '步径为模型便称，实际端点、走向和宽度待核。接头与草边为估计','W38 W39 W40 W41 W55 W56 W60',20,'校图补绘，现场远景仅供估位')
def build(u):
    if u.key=='S4.03':
        e.upper(u);e.west(u);south.build(u);rear.build(u)
    else:west.build(u)
def planting(trees):
    import alley20
    g=Mesh()
    def white(x,y,o):
        # 结构树根基座，白刷段随每棵树的倾斜和直径变化。
        e.W.cyl(g,x,y,.052,.357,.167,'根20',11,.336)
    reloc={-77.38:-78.184,-62.62:-64.412,-48.11:-42.338,-33.95:-34.491}
    for row in trees.plantlog:
        x,y=row[2:4]
        if 148<x<151 and y in reloc:
            y=reloc[y];x=south.curb(y)-2.484
            slide(row,x,y);ob=bpy.data.objects[row[-1]]
            ob.location.z=7.851;ob.scale*=min(1.,7.538/row[4]);row[4]=round(ob.scale.z*10,2)
            ob.scale.x*=.735;ob.scale.y*=.735
            white(x,y,ob)
        if 168<x<172 and (abs(y-145.88)<.05 or abs(y-268.82)<.05):
            # 避开看台外的围网、端梯和蓝色移动梯。
            slide(row,167.832 if y<200 else 168.116,148.028 if y<200 else 270.155)
            ob=bpy.data.objects[row[-1]];ob.location.z=surface_h(*row[2:4])-.039
            ob.scale.x*=.77;ob.scale.y*=.77
    for j,y in enumerate((-69.492,-59.825,-48.127,-27.836,-20.515,-11.559,-4.216,3.399,10.583,16.798,21.484,
                          32.193,43.359,50.686,57.726,64.213,71.312,78.584,85.64,92.98,101.778,108.114)):
        x=south.curb(y)-2.492
        ob=trees.plant('S4',x,y,7.031+.354*(j%5),'香樟',aspect=.635+(j%4)*.033,z=7.856,sep=1.631)
        if ob:white(x,y,ob)
    for j,y in enumerate((155.43,164.06,170.416,176.047,183.192,189.719,198.481,204.183,210.698,217.592,223.105,231.451,237.807,244.671,250.339,257.434)):
        x=160.038+(y+92.421)*.00866+5.073
        if abs(y-223.105)<.25:y-=.37
        ob=trees.plant('S4',x,y,10.419+.31*(j%3),'香樟',aspect=.569,z=7.883,sep=1.940)
        if ob:white(x,y,ob)
    alley20.adjust(trees)
    # 从南端围栏折向东侧。保留 F096–099 拍到的高低两层树带与杆间空隙。
    import way20
    for row in list(trees.plantlog):
        x,y=row[2:4]
        if not (262<x<289 and 69.<y<320.75):continue
        a=way20.center(y)
        if abs(x-a)<2.295:
            dx=2.373 if x>=a else -2.373
            if a+dx<276.881 and y>118.313:dx=2.355
            if abs(y-113.291)<3 and a+dx<276.44:dx=2.311
            slide(row,a+dx,y)
            bpy.data.objects[row[5]].location.z=surface_h(a+dx,y)-.073
    for i in range(30):
        y=123.119+i*5.944
        x=284.623+(y-123.119)*.038+sin(i*2.363)
        trees.plant('S4',x,y,10.714+2.318*sin(i*1.89),'香樟',aspect=1.163,sep=3.569)
    for i in range(24):
        y=127.713+i*7.274
        x=282.673+(y-124.37)*.047+.966*cos(i*3.37)
        trees.plant('S4',x,y,6.324+.958*sin(i*1.748),'香樟',aspect=1.773,sep=2.817)
    piece(stage.newgroups['R02'],g,'乐群大道树列','体育馆和看台路侧 · 树根与土面',.002,'F079 F081 F083 F085 F087 F101','刷白高度、树种与株距估计')
def finish(sc):
    rear.grade(stage.newgroups['R02'])
    # 红牌字已转网格，清掉本阶段新加载的临时字库，离线打开无需本机字体。
    assert not fontcache
    try:
        field.build(stage.newgroups['S4.T'])
    finally:
        releasefonts()
        fontcache.clear()
    import way20
    g=Mesh()
    for s in (-1,1):
        for a,b in zip(way20.EAST[2:7],way20.EAST[3:8]):
            n=ceil(dist(a,b)/1.527)
            for j in range(n):
                p,q=interp(a,b,(j+.012)/n),interp(a,b,(j+.988)/n)
                if s<0 and 308.331<(p[1]+q[1])*.5<313.322:continue
                def edge(r):
                    x,y=r[0]+s*1.76,r[1]
                    return x,y,height(x,y)+.11
                g.beam(edge(p),edge(q),.122,.106,'edge20')
    piece(stage.newgroups['R38'],g,'场外接头','东缘步道石边',.004,'I01 F096 F099','道牙按轮廓示意')
    e.tilemap()
    sc['20 体育馆与田径场']='F079–101 按本地文件顺序。W21–43 对位，W44–60 补看。路面、网架、座阶和全部尺寸均非实测。'
