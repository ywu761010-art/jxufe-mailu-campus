"""北区从宿舍经过三教到中至与第三食堂。竖向数层依各面观察，位置、标高为配准估计。"""
from fieldtools15 import *
REPLACE={'N1.01','N1.02','N1.03'}
T=Frame(55.,633.,5.55,-9.)
S=T.sub(0,-21.66)
N=T.sub(0,34.62,0,180)
W=T.sub(0,0,0,-90)
SHIFT=(4.036,12.51)
C=Frame(96.036,724.51,5.55,-8.6).sub(-11.6,-15.5)
Z=Frame(97.036,732.51,5.55,-8.6).sub(0,-9.75)
X=43.28;Y=51.61
H=17.36
palette.update(dict(sand16='c9c3b7',ivory16='e5e1d8',frame16='bab5ac',upper16='d2cfc6',
    linen16='ebe4d2',dove16='b1b3ad',fog16='858887',wool16='b38398',shade16='815773',
    purple16='906788',rose16='ab7a8e',graph16='40494b',window16='3d4e59',
    clean16='607780',blue16='204576',silk16='926a84',edge16='333d43',stone16='63666a',
    text16='c18e40',bone16='f3efdf',leaf16='6d8341',brick16='a92f37',bark16='5e483c',
    black16='262b34',deep16='31363f',white16='e3e1d9',chalk16='ddd9cb',cream16='c2bbaf',
    market16='991c21',iron16='adaaa1',drip16='7d7a75',curb16='a3a598',stripe16='947d6b',
    steel16='626e72',reflect16='537089',flag16='ad3430',ocean16='305f96',pool16='224875'))
def prepare():
    import garden16
    garden16.declare()
    u=update('N1.01',16,'F139 F140 F141 F142 F143 F144 F145 F146 F147 F148 F149 U22 M01_06 P21_15 I01 OSM G31_07 G32_07 TA08_08',
          '南侧四层、灰框白窗台、蓝竖带和后退的小门。西侧竖格栅下恢复便利店、玻璃塔和连廊前场。北面五层段与低翼相接，金字正门、台阶及左侧坡道',
          '三面依据各自场景，南侧东端和凹口相对位置经两向估计。内院、东翼、北坡道折点、开间与门深推绘。旧入口 P22_23 不能定位，撤下原有南面假设',
          'B21 B22 B23 B24 B25 B26 B27 B28 B29 B30 B31 B32 B33 B34 B35 B36 B37 B38 B54','三向实拍，背面及内院估算')
    u.floors='近宿舍翼 4 层窗，北向主体可见 5 层，格栅低翼约 3 层'
    b=u.blocks[3];assert b.name=='南楼'
    b.h=H;b.n=4
    b=u.blocks[5];assert b.name=='东楼'
    b.h=H;b.n=4
    u=update('N1.02',16,'F150 F151 F152 U22 I01 M01_06 G28_07 P20_18 G31_07',
           '更新双语门楣与透光钢檐，核对南面入口与东端竖向体量、横向阳台、两层深色裙房。在门前两侧补停车、树池和带缺口的绿篱',
           '裙房按地图轮廓中心往东约4米、往北约12.5米。临时车辆不逐辆仿造。车位数、标线、树种和出入口宽度示意。上层总数按九层推定，北立面和室内未核',
           'B39 B40 B41 B42 B43 B44 B54','南向新旧现场和院方资料')
    # 包络移到 OSM 564110053 四边形中心附近，三楼间距按同一坐标解，不缩短停车前坪。
    for b in u.blocks:
        x,y,*other=b.ab
        b.ab=(x+SHIFT[0],y+SHIFT[1],*other)
        b.h=35.33 if b.form=='business' else 9.64
        b.poly=[(xx+SHIFT[0],yy+SHIFT[1])for xx,yy in b.poly]
    u=update('N1.03',16,'F153 F154 U22 I01 OSM M01_06 K91 L01',
           '外弧看到三层，左端开框、上层短窗檐、二层长窗、首层校园超市，东端第三食堂红牌与外梯，前场两轮车棚及停车',
           '保留地图外弧。后场、内弧、三层深度、开框开间和外梯上端估计。采购口径的约 3200 ㎡不作为总建筑面积，不能据此推断层数',
           'B45 B46 B47 B48 B49 B50 B51 B52 B53 B54','现场双向，后部仅地图轮廓')
    u.blocks[0].n=3;u.blocks[0].h=11.882
    u.floors='外侧三个窗层，后部层数未核'
def build(u):
    if u.key=='N1.01':
        import faculty16,spire16
        faculty16.south(u)
        spire16.north(u)
        spire16.west(u)
    elif u.key=='N1.02':
        import office16
        office16.run(u)
    elif u.key=='N1.03':
        import eatery16
        eatery16.build(u)
def finish(sc):
    import fore16
    import quarter15,garden16
    garden16.links(quarter15.axis)
    fore16.business(units['N1.02'])
    sc['16 北区教学和餐饮']='B21–38 三教，B39–44 中至，B45–53 第三食堂，B54 组团。实测资料缺失，按照片、公开资料和地图估计。'
def planting(trees):
    # 留下有走道或路缘的树列。去掉实体内旧点，给新照片反映的沿楼小树单独留地。
    for a in list(trees.plantlog):
        z,kind,x,y,h,name=a
        if not (26<x<235 and 565<y<751):continue
        u,v=local(T,x,y)
        from quarter15 import axis
        a0,b0=local(axis,x,y)
        if 111<a0<133 and 51<b0<66:
            # F136–138 中间草地和像背后的远景开敞，原示意大树与浓密树冠不保留。
            trees.plantlog.remove(a)
            bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
            continue
        if 16<a0<40 and 57.94<b0<65:
            slide(a,*axis.xy(a0+1.61,55.22))
            continue
        k,l=local(C,x,y)
        w,q=local(Z,x,y)
        hit=(-22.36<k<45.03 and -.617<l<31.625 or -31.75<w<31.75 and -.688<q<20.65)
        if -2.3<u<17 and 31.12<v<49.11:
            if u<5:slide(a,*T.xy(-.616,v))
            elif u>13:slide(a,*T.xy(19.671,v))
            else:hit=True
        if 3.94<u<16.96 and 47.1<v<49.5:hit=True
        if 129.76<x<134.313 and 693<y<706:hit=True
        if 135.39<x<149 and 693<y<701 and kind=='红枫':hit=True
        if -25.32<v<-17 and 43<u<52:hit=True
        if -3.8<u<0 and 5<v<19:hit=True
        if -13.38<u<-12.03 and 5<v<9.37 and kind=='银杏':
            slide(a,*T.xy(-11.854,10.554))
        if -12.03<u<-3.104 and 5<v<18.016 and kind=='银杏':
            if 6.746<v<8.732 and u>-6:slide(a,*T.xy(-7.077,9.1))
        if 22<u<31 and 37<v<49:
            if v>46:slide(a,*T.xy(29.728,48.01))
            else:slide(a,*T.xy(18.092,40.167))
        if 40<u<60 and 47<v<49:
            # 为北侧坡道和三教入口通视留下相邻两株间的自然空档。
            if 47.61<u<49.4:slide(a,*T.xy(45.7,48.43))
        if hit:
            trees.plantlog.remove(a)
            bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
    for x,y,h in [(21.65,40.91,7.973),(31.723,43.73,8.432),(41.24,40.273,7.654),
            (54.269,41.499,8.481),(67.43,40.25,9.07),(74.199,40.115,8.072),
            (89.667,40.416,9.431),(96.648,40.287,8.815),(-1.833,41.3,7.781)]:
        trees.plant('N1',*T.xy(x,y),h,'香樟',aspect=.957)
    trees.plant('N1',*C.xy(12.814,-16.204),8.883,'香樟',aspect=.917)
    for x,y,h in [(182.84,688.86,5.689),(197,691.333,6.703),(204.87,695.82,6.18)]:
        trees.plant('N1',x,y,h,'香樟',aspect=.9)
