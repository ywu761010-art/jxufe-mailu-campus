"""三教与中至。以下相对坐标 u 面向三教西立面向右（近南），v 入楼（近东）。
绝对 X 向东、Y 向北。西立面取景与尺寸估算见 05_核对/v10。"""
from modules import *
from study10 import piece,declare
from lecture10 import grid,lite
from facade9 import disc,door,pipe
palette.update({
 'glassSky10':'27578c','glassReflect10':'205c98','glassDark10':'364651',
 'glassNavy10':'355473','glassMist10':'637381','glassBlueGray10':'647482',
 'ntMetal10':'333e42','ntFin10':'804531','ntShade10':'462924','ntAmber10':'8b513a',
 'ntLight10':'d7d2c8','ntPearl10':'c8c3b7','ntStone10':'bbb7ad','ntGap10':'938f85',
 'ntCurb10':'a7a9a5','ntLightRoof10':'85888a','ntPave10':'c5bdb2',
 'ntTop10':'afb4ad','ntScreen10':'324653','ntWire10':'505856',
 'ntGrid10':'7b7b74','ntShadow10':'5a645f','business10':'77766a','indigo10':'29547b',
 'redTape10':'922c25','ntAccent10':'7f413d','ntWindow10':'344b54'})
# 低格栅体、窄连桥与突出的蓝色楼梯间分开。图上包络只控制组团尺度。
def west(z=0):return Frame(55,633,z,-99)
def declare_all():
    k='N1.01';u=units[k]
    declare(k,'A20 M01_06 P21_15 G31_07 G32_07 TA08_08 P22_23 M03_02',
      '调整西面三段进退。红棕竖肋后为蓝玻，底部灰墙与窄窗，旁边是后退的玻璃连桥与通口。蓝塔下部悬出，右侧有两片石材端墙',
      '页内多栋共用图，TA08_08 依石缝、红肋、蓝塔交叉辨认。P22_23 的凹入口只知为三教，暂按南面中部放置。西面配景、背立面、门位、五层及进深均估计',
      'L11 L12 L13 L14 L15 L19 L20')
    u.floors='主翼估 5 层，西面低体与连接段约 3 层'
    u.blocks.clear()
    f=west()
    def box(name,l,r,a,b,n,h,form='teach3'):
        x,y=f.xy((l+r)/2,(a+b)/2)
        u.b(name,x,y,b-a,r-l,h,n,-9,form)
    box('北楼',-34.62,-15.69,31.22,103.39,5,20.27)
    box('北楼窄端',-32.238,-21.313,15.154,31.22,5,20.942)
    box('北楼平台',-21.313,-12.673,21.76,31.223,4,18.49)
    box('南楼',5.235,21.66,12.52,100.18,5,20.55)
    box('格栅厅',-30.363,-5.236,-1.173,12.06,3,12.004)
    box('东楼',-15.7,5.26,85.02,100.13,5,20.55)
    box('西接廊',-15.73,5.369,20.15,26.67,3,15.74,'bridge')
    box('中部阶梯厅',-15.731,-6.23,33.388,75.416,3,14.69)
    box('楼梯塔',3.402,10.263,7.376,12.65,5,23.742)
    declare('N1.02','M01_06 A20 G28_07 P20_18 G31_07',
      '南面近照可见深灰框、透光格顶、红色防撞线及高层外挂空调。长横窗有金属栏边，深色裙房用窄缝分块',
      '上下层框格、挑窗深度、泛水收边、空调支架和植篱估画。竖向分组按照片解释，屋顶和背面未测量',
      'L16 L17 L21 R08',10,'本楼近照与旧影')
def tiled(g,f,w,h,z=.15,pitch=1.41,row=.876,shade='ntGap10',line=.019):
    nx=max(1,round(w/pitch));ny=max(1,round(h/row))
    for i in range(1,nx):f.box(g,w*(i/nx-.5),0,z,line,.024,h,shade)
    for j in range(1,ny):f.box(g,0,-.004,z+h*j/ny,w,.024,line,shade)
def curtain(g,f,w,h,cols,rows,seed=0,mode=0,post=.064,depth=.1):
    mats=[['glassSky10','glassNavy10','glassReflect10','glassSky10','glassNavy10'],
          ['glassMist10','glassBlueGray10','5a6873','5d6d77','5a6f7c'],
          ['glassReflect10','glassSky10','glassSky10','glassReflect10','355d88']][mode]
    for j in range(rows):
        for i in range(cols):
            m=mats[(seed+int(i/2)+j*3+int(i/5)*2)%5]
            f.box(g,w*((i+.5)/cols-.5),0,h*j/rows,w/cols-.004,.094,h/rows,m)
    for i in range(cols+1):f.box(g,w*(i/cols-.5),-.073,0,post,depth,h,'ntMetal10')
    for j in range(rows+1):f.box(g,0,-.067,h*j/rows-post/2,w,depth,post,'ntMetal10')
def screen(u):
    z=u.base;w=25.127;d=13.233;h=12.004
    ff=west(z).sub(-17.7995,-1.173)
    g,t,v,p=Mesh(),Mesh(),Mesh(),Mesh()
    ff.box(g,0,d/2+.348,.057,w,d-.696,h-.057,'ntStone10','ntLightRoof10')
    # G31、G32 红肋下面并非一片玻璃门。石材墙中段有一条高窗，左侧主体已落在楼体后。
    ff.box(g,0,.373,.08,w-.112,.784,2.606,'ntPearl10')
    tiled(t,ff.sub(0,-.028),w-.112,2.53,.164,1.791,.849)
    ff.box(g,0,-.017,2.634,w-.12,.18,.156,'ntLight10')
    ff.box(g,0,.431,2.763,w-.17,.445,.866,'ntScreen10')
    for i in range(10):
        x=(i-4.5)*2.421
        ff.box(v,x,.18,2.816,2.374,.091,.799,('glassBlueGray10','glassMist10','ntMetal10')[i%3])
        ff.box(v,x-1.198,.093,2.763,.078,.089,.855,'ntMetal10')
    ff.box(g,0,.163,3.611,w,.842,.259,'ntStone10')
    curtain(v,ff.sub(0,.545,3.904),w-.39,7.459,28,5,1,0,.043,.067)
    # 按竖肋群的密度估排，格栅与玻璃之间留出进深。金属角码单独可编辑。
    for j in range(4):
        zs=3.936+2.442*j
        ff.box(t,0,.321,zs,w-.442,.079,.069,'ntMetal10')
    for i in range(56):
        x=(i/55-.5)*(w-.678)
        ff.box(p,x,.169,3.86,.069,.263,7.493,'ntFin10')
        ff.box(p,x,.026,3.887,.056,.028,7.438,'ntAmber10')
        for j in range(4):
            ff.box(p,x,.402,3.921+j*2.442,.094,.248,.096,'ntShade10')
    for s in [-1,1]:
        ff.box(g,(w/2-.125)*s,.018,0,.251,1.386,h,'ntLight10')
        side=ff.sub(s*(w/2+.007),d/2+.282,0,90*s)
        tiled(t,side,d-.84,h-.28,.17,1.91,1.085)
    ff.box(g,0,.032,h-.682,w+.141,1.417,.678,'ntPearl10')
    ff.box(t,0,-.583,h-.727,w-.308,.291,.073,'ntShadow10')
    ff.box(t,0,-.034,h,w+.216,1.418,.08,'ntTop10')
    roofedge(t,ff.sub(0,d/2),w,d,h,'ntPearl10',.309)
    grid(t,ff,0,d/2,h+.004,w-.19,d-.21,2.8,2.47,'ntGrid10',.027)
    layer='01 西侧格栅厅'
    piece(u,g,layer,'格栅厅 │ 混凝土边框与下部实墙',.022,'G31_07 G32_07 TA08_08')
    piece(u,t,layer,'格栅厅 │ 侧墙石缝、挂点与屋顶')
    piece(u,v,layer,'格栅厅 │ 反射蓝玻及下沿横窗')
    piece(u,p,layer,'格栅厅 │ 逐片竖肋与双层收边',0,'G32_07 P21_15','按照片密度暂排 56 片，颜色受逆光和季节影响')
def connection(u):
    f=west(u.base)
    g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    l=-15.73;b=5.36;w=b-l;cx=(l+b)/2
    # TA08_08 能看见灰色横梁、下层窄窗、上部跨层玻璃、落地格门及门后明暗。
    for j,(z,h) in enumerate(((0,.243),(3.786,.903),(7.668,.689),(14.98,.768))):
        f.box(g,cx,23.47,z,w,6.591,h,'ntStone10','ntLightRoof10' if j==3 else 'ntLight10')
        f.box(t,cx,20.142,z+.091,w,.081,.117,'ntGap10')
    # 放空桥下中跨。透光门窗只作外观，未据此假定门内交通流线。
    for x,y in ((-5.01,20.725),(-5.01,26.267),(4.994,20.725),(4.994,26.267)):
        f.box(g,x,y,0,.484,.543,4.38,'ntPearl10')
        f.box(t,x,y,.23,.549,.588,.328,'ntStone10')
    f.box(g,-10.37,16.991,.027,10.765,10.1,8.128,'ntPearl10')
    tiled(t,f.sub(-4.976,15.999,0,90),7.987,7.991)
    for y,a in [(20.15,0),(26.88,180)]:
        for j,z,h,rows in [(0,4.699,2.966,3),(1,8.39,6.621,5)]:
            q=f.sub(cx,y,z,a)
            curtain(v,q,w-.062,h,23,rows,7+j,1,.084,.136)
            for i in range(0,24,2):q.box(t,(w-.06)*(i/23-.5),-.167,0,.124,.217,h,'ntMetal10')
        q=f.sub(.025,y+(.21 if not a else -.21),.227,a)
        for x in (-3.356,3.356):
            glazing(v,q,x,0,.044,2.667,3.429,'classGrey10',4,3,'ntMetal10',.073)
        q.box(t,0,0,3.218,4.082,.12,.339,'glassDark10')
        for x in (-1.906,-.963,0,.963,1.906):
            q.box(t,x,0,0,.076,.09,3.341,'ntMetal10')
        for x in (-1.43,-.481,.481,1.43):
            q.box(t,x,0,.026,.916,.018,3.138,'transparent')
            q.box(t,x,-.012,1.115,.918,.055,.061,'cap10')
    roofedge(r,f.sub(cx,23.469),w,6.602,15.742,'ntLight10',.39)
    for y in (21.227,25.722):
        for i in range(6):disc(t,f,-4.152+1.655*i,y,3.779,.103)
    layer='02 通口与挑塔'
    piece(u,g,layer,'中跨 │ 通口、横梁与连桥',.017)
    piece(u,v,layer,'中跨 │ 整层长窗与玻璃分段')
    piece(u,t,layer,'中跨 │ 纵框、落地格门与梁底灯')
    piece(u,r,layer,'中跨 │ 桥顶金属收口')
def tower(u):
    # 玻璃体在二层上部悬挑，首层后退并带一列窄窗。
    f=west(u.base)
    g,t,v,k=Mesh(),Mesh(),Mesh(),Mesh()
    cx=6.8325;w=6.861
    f.box(g,8.035,12.521,-.041,5.556,3.486,8.391,'ntStone10')
    f.box(g,9.185,10.253,8.326,2.144,4.635,15.316,'ntPearl10')
    f.box(g,6.56,12.568,8.271,6.273,2.153,15.292,'ntPearl10')
    q=f.sub(7.14,10.745)
    curtain(v,q.sub(0,-.071,1.8),1.713,5.916,2,6,2,1,.068)
    tiled(t,f.sub(8.024,10.776),5.535,7.93,.272,1.87,.931)
    # 连跨入口后楼梯转台和不锈钢两道横杆
    for i in range(4):
        z=8.34+3.895*i
        f.box(g,cx,9.968 if i else 9.808,z-.271,w,4.866 if i else 5.158,.294,'ntPearl10','ntLight10')
        if i<3:
            railing(t,f,4.599,7.432,z+.044,2.086,1.087,'silver',1.048,4,.036)
        else:f.box(g,4.599,7.519,z-.047,2.157,.34,.985,'ntLight10')
        f.box(g,4.709,11.313,z,2.212,1.432,2.759,'glassDark10')
        for j in range(6):f.box(t,4.733,8.133+j*.412,z-.38,1.819,.074,.064,'ntLight10')
        disc(t,f,4.574,8.752,z-.262,.151)
    curtain(v,f.sub(7.885,7.348,8.366),4.142,12.166,4,8,1,2,.054,.072)
    for s in (-1,1):
        f.box(g,cx+s*(w/2-.184),9.883,8.078,.373,5.674,15.61,'ntLight10')
        f.box(t,cx+s*(w/2-.176),7.023,8.115,.378,.067,15.568,'ntPearl10')
        tiled(t,f.sub(cx+s*w/2,9.943,0,s*90),5.473,15.331,8.24,1.822,.967)
    f.box(g,cx,10.099,23.425,w+.037,6.116,.385,'ntLight10','ntLightRoof10')
    f.box(t,cx,7.02,23.556,w+.113,.151,.219,'ntTop10')
    # 顶部遮阳框留虚，细竖肋在框内后方。
    for i in range(26):
        f.box(k,3.789+i*.237,11.363,20.753,.046,.289,2.639,'ntGrid10')
    for j in range(3):
        f.box(k,6.83,11.514,20.673+j*1.307,6.21,.162,.097,'ntShadow10')
    # 三教南端的两个平行实墙有错落。分缝跟随每片墙的独立标高。
    for l,r,y,h in [(10.236,17.844,9.41,20.867),(18.037,23.797,13.163,19.934)]:
        ff=f.sub((l+r)/2,y)
        ff.box(g,0,2.064,-.035,r-l,4.13,h+.035,'ntPearl10')
        ff.box(g,0,2.053,h,r-l+.071,4.226,.092,'ntTop10')
        tiled(k,ff.sub(0,-.012),r-l,h-.311,.193,1.857,1.062)
        for s in (-1,1):
            tiled(k,ff.sub((r-l+.019)*s/2,2.064,0,s*90),4.121,h-.311,.196,2.082,1.06)
    layer='02 通口与挑塔'
    piece(u,g,layer,'梯塔 │ 错位墙、轮廓框和悬挑底板',.017)
    piece(u,t,layer,'梯塔 │ 休息平台与不锈钢细栏')
    piece(u,v,layer,'梯塔 │ 通高蓝玻及下部窄竖窗',0,'TA08_08 P21_15','蓝玻起始位置据照片估计，背后空间未实测')
    piece(u,k,layer,'梯塔 │ 退进百叶、分墙与贴面')
def wings(u):
    g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    z=u.base;f=west(z)
    for j,(l,b,m,n,h) in enumerate(((-34.62,-15.69,31.22,103.39,20.27),
                              (5.235,21.66,12.52,100.18,20.55),
                              (-15.69,5.235,85.02,100.13,20.36),
                              (-15.69,-6.23,33.388,75.416,14.69))):
        w=n-m;cx=(l+b)/2;cy=(n+m)/2;d=b-l
        F=f.sub(cx,cy,0,90)
        levels=5 if j<3 else 3
        if j==1:
            # 在南楼中部留独立门廊凹口，门、柱、格栅可单独改位置。
            for lo,hi in [(m,42.016),(69.218,n)]:
                f.box(g,cx,(lo+hi)/2,0,d,hi-lo,h,'ntStone10','ntLightRoof10')
            f.box(g,cx-2.173,55.617,0,d-4.345,27.208,h,'ntStone10','ntLightRoof10')
        else:f.box(g,cx,cy,0,d,w,h,'ntStone10','ntLightRoof10')
        for s in (-1,1):
            face=f.sub(b if s>0 else l,cy,0,s*90)
            spans= [(m,n)] if not(j==1 and s>0) else [(m,42.016),(69.218,n)]
            for L,R in spans:
                cols=max(3,round((R-L)/4.027));pitch=(R-L)/cols
                for k in range(cols):
                    pos=L+pitch*(k+.5)
                    if j==1 and s<0 and pos>84 or j==0 and s>0 and (pos>84 or 33<pos<76):continue
                    if j==2 and pos<100:continue
                    x=s*(pos-cy)
                    for i in range(levels):
                        a=h*i/levels
                        lite(v,face,x,-.099,a+.92,pitch-.482,h/levels-.969-.694,j+i+k,4)
                        face.box(t,x,-.175,a+h/levels-.734,pitch,.254,.146,'ntLight10')
                    face.box(g,x-pitch*.5,-.227,0,.323,.659,h,'ntLight10')
            for i in range(levels):
                if j==1 and s>0:continue
                face.box(t,0,-.056,h*i/levels+.234,w,.139,.067,'ntGap10')
        # 北楼向广场的收头：实墙中只有并排的窄窗单元。端窗后为阶梯式中段。
        if j==0:
            # 旧照与 G32_07 共见比背后主体更窄的抬高端墙、右部一组小窗和后退的次高块。
            q=f.sub(-26.7755,15.154)
            q.box(g,0,8.035,0,10.925,16.07,20.942,'ntStone10','ntLightRoof10')
            tiled(t,q.sub(0,-.016),10.914,12.99,7.918,1.48,.998)
            roofedge(r,q.sub(0,8.035),10.92,16.07,20.942,'ntStone10',.64)
            for i in (2,3,4):
                curtain(v,q.sub(2.339,-.078,4.268*i+.686),2.28,2.696,3,3,3,1)
            for i in range(5):
                for side in [-1,1]:
                    curtain(v,q.sub(5.513*side,8.038,4.254*i+.663,90*side),14.399,2.823,12,3,3,1)
            f.box(g,-16.993,26.491,0,8.64,9.462,18.49,'ntPearl10','ntTop10')
            tiled(t,f.sub(-16.993,21.736),8.64,3.764,14.727)
            curtain(v,f.sub(-12.58,26.353,15.847,90),8.611,2.052,6,3,2,1)
            f.box(g,-20.137,13.586,.01,17.901,3.22,11.546,'ntStone10','ntTop10')
            f.box(g,-18.861,18.407,.04,5.056,6.927,15.655,'ntStone10','ntTop10')
        if j<3:
            end=f.sub(cx,n+.086,0,180)
            for i in range(levels):
                for a in (-1,1):
                    lite(v,end,a*d*.243,-.035,i*h/levels+1.047,d*.365,2.066,i,4)
            pipe(t,end,d*.438,h+.256,.18,'ntGap10')
        if j==3:
            curtain(v,f.sub(cx,m-.078,.51),d-.571,h-.887,6,8,1,1)
            curtain(v,f.sub(cx,n+.078,.51,180),d-.571,h-.887,6,8,1,1)
        roofedge(r,F,w+.073,d+.064,h,'ntLight10',.641,.183)
        grid(r,F,0,0,h+.007,w-.327,d-.259,3.2,3.68,'ntGrid10',.062)
        if j<2:
            F.box(r,w*.206,0,h,7.5,5.258,1.85,'ntStone10','ntTop10')
            hvac(r,F.sub(-w*.277,0),10.46,5,h+.146,4)
    layer='03 三教各翼'
    piece(u,g,layer,'分翼 │ 主体与错层交界',.02)
    piece(u,t,layer,'分翼 │ 外墙横缝与排水')
    piece(u,v,layer,'分翼 │ 北楼窄窗、外翼及端窗',0,'P21_15 G32_07 M01_06','只西侧端墙有照片，其余分格、玻璃色及背面窗数为估计')
    piece(u,r,layer,'分翼 │ 平屋面与顶层短核',0,'M01_06 I01','低分辨率地图仅约束屋顶总轮廓，设备种类、位置和数量均未核')
def main_entry(u):
    # 门位推定。P22_23 的信息不外推到其它入口，筒灯排在相邻格栅之间。
    F=west(u.base).sub(21.66,55.617,0,90)
    g,t,v,h=Mesh(),Mesh(),Mesh(),Mesh()
    w=27.202
    F.box(g,0,2.483,7.043,w,4.253,13.438,'ntLight10','ntLightRoof10')
    for s in (-1,1):
        # 入口窄前框、较宽的后部玻璃门厅，前柱和侧壁分离。
        F.box(g,s*4.703,2.321,.087,.831,4.729,6.975,'ntLight10','ntTop10')
        F.box(g,s*3.216,.193,.087,.611,1.065,20.731,'ntLight10','ntTop10')
        for q in (-1,1):tiled(t,F.sub(s*3.216+q*.311,.193,0,q*90),1.018,7.153,.16,1.221,.843)
        tiled(t,F.sub(s*4.281,2.391,0,-s*90),4.677,6.823,.16,1.221,.843)
        F.box(t,s*3.216,-.347,.22,.627,.052,20.583,'ntPearl10')
        tiled(t,F.sub(s*3.216,-.378),.619,20.32,.22,1.37,1.004)
        F.box(g,s*13.257,2.204,.169,.638,5.181,20.493,'ntLight10')
        F.box(g,s*9.085,3.36,.137,7.908,2.17,7.063,'ntStone10')
        curtain(v,F.sub(s*9.078,2.238,.367),7.484,6.591,6,5,4,0,.073)
        for i in range(10):
            F.box(t,s*9.116,-.155+i*.264,6.796,7.491,.086,.166,'ntFin10')
    F.box(g,0,2.109,20.431,w,5.083,.502,'ntPearl10','ntLightRoof10')
    curtain(v,F.sub(0,.086,7.248),w-.65,13.04,27,8,5,0,.061)
    for left,right,n in [(-12.812,-3.612,24),(-2.837,2.837,20),(3.612,12.812,24)]:
        for i in range(n+1):
            x=left+i*(right-left)/n
            F.box(t,x,-.201,6.847,.079,.382,13.616,'ntFin10')
            F.box(t,x,-.403,6.849,.068,.035,13.581,'ntAmber10')
        F.box(t,(left+right)/2,-.165,6.806,right-left+.267,.521,.087,'ntMetal10')
    # 顶棚红褐窄肋顺进深布置，三道横撑和 3 × 6 筒灯在肋间。
    for i in range(20):
        F.box(h,(i-9.5)*.4134,2.009,6.691,.079,4.779,.287,'ntFin10')
    for j in range(4):
        F.box(h,0,.411+1.183*j,6.808,8.683,.083,.166,'ntShade10')
    for i in range(6):
        for j in range(3):
            xx=(i-2.5)*.827;yy=1.307+j*1.229
            F.cyl(h,xx,yy,6.716,.113,.299,'ntMetal10',12)
            F.cyl(h,xx,yy,6.712,.082,.021,'lamp9',12)
    # 门头后退，分格延续到两侧。原照片没有可辨的文字，不加户外招牌。
    curtain(v,F.sub(0,4.209,3.137),8.61,3.81,14,3,2,2,.041)
    F.box(t,0,4.046,4.802,8.593,.102,.154,'ntMetal10')
    # 玻璃反光明暗取中值，入口深灰横楣下方的天光回映。
    palette['ntMirror10']='719bac'
    palette['ntMirrorShade10']='446882'
    for j in range(14):
        for i in range(2):
            F.box(v,(j-6.5)*.615,4.136,3.202+1.263*i,.555,.016,1.17,
                  'ntMirror10' if not i else 'ntMirrorShade10')
    for s in (-1,1):
        for j in range(5):
            for i in range(2):
                F.box(v,2.911*s+(j-2)*.5498,4.135,.319+1.458*i,.482,.018,1.364,
                      'ntMirrorShade10' if i==0 and j%3==0 else 'ntMirror10')
    for s in (-1,1):curtain(v,F.sub(s*2.911,4.193,.278),2.749,2.916,5,2,2,2,.046)
    door(v,F.sub(0,4.092,.256),3.068,2.942,3,'ntMetal10','glassBlueGray10')
    F.box(g,0,2.03,.029,8.582,5.216,.233,'ntLight10','ntPave10')
    F.box(g,0,-3.72,.05,10.021,6.47,.192,'ntPave10')
    grid(t,F,0,-3.721,.246,9.984,6.439,1.354,1.351,'ntGrid10',.02)
    layer='04 南向入口 · 门位待核'
    for m,name in ((g,'挑檐、内退侧柱与凹厅'),(v,'落地玻璃与门扇'),(t,'红棕细格、收边与墙缝'),(h,'纵肋顶棚与三列灯具')):
        piece(u,m,layer,'入口估位 │ '+name,0,'P22_23 A20','只确认三教存在这类入口。暂置南面中段，凹深和柱宽估计。每排灯数按可见部分推定')
def forecourt(u):
    g,t,r,v=Mesh(),Mesh(),Mesh(),Mesh()
    f=west(u.base)
    # 原有中间走道接入后退的横向通口。绿化仅落在两个侧带。
    f.box(g,-.478,2.75,.073,9.163,35.24,.162,'ntPave10')
    grid(t,f,-.478,2.75,.237,9.128,35.238,1.376,1.388,'ntGrid10',.019)
    for x in [-3.276,2.371]:
        f.box(t,x,2.75,.235,.349,35.22,.005,'ntCurb10')
        for j in range(25):
            f.box(t,x,-14.127+j*1.398,.242,.354,.019,.006,'ntGrid10')
    f.box(g,-17.787,-6.285,.032,25.292,9.992,.178,'parkland','grass')
    f.box(g,13.698,-2.136,.034,18.72,15.487,.173,'parkland','grass')
    f.box(g,-17.716,-11.54,.079,24.918,.296,.184,'ntCurb10')
    f.box(g,-5.383,-5.096,.062,.29,11.733,.189,'ntCurb10')
    for cx,cy,w,d in ((-11.582,-6.638,8.239,1.526),(-22.502,-4.102,6.805,1.197),(10.525,4.766,9.41,1.956),(6.491,-3.31,1.76,4.287),
                      (5.164,-.457,1.375,6.624),(-7.823,-10.331,3.117,1.226),(-20.763,-8.907,6.349,1.707)):
        f.box(v,cx,cy,.208,w,d,.446,'hedge')
        rr=random.Random(int(cx*11))
        n=max(3,round(w*d*1.817))
        for j in range(n):
            xx,yy=f.xy(cx+w*rr.uniform(-.5,.5),cy+d*rr.uniform(-.5,.5))
            v.ball(xx,yy,u.base+.63,.554,.475,rr.uniform(.248,.447),rr.choice(('jade','hedge','bush','garden10')),8,4,.1,.126)
    # G32_07 的树下有稀疏小灌木和草丛。相同的草地在不同视点保持可见。
    rr=random.Random(1033)
    for i in range(178):
        u0,v0=rr.uniform(-28,-6),rr.uniform(-11.35,-2.042)
        xx,yy=f.xy(u0,v0)
        sz=rr.uniform(.076,.193)
        v.ball(xx,yy,u.base+.213,sz*.941,sz*.85,sz,rr.choice(('88974b','909b58','837b42','8b9453')),6,3,.23,.165)
    for i in range(5):
        xx,yy=f.xy(-16.353+.798*i,-8.689+sin(i)*.347)
        r.ball(xx,yy,u.base+.39,1.577 if i==1 else .43,.51,.547 if i==1 else .312,'sand' if i==1 else 'ntStone10',8,5,.105,.18)
    for i in range(1):
        q=f.sub(4.84,7.312)
        q.cyl(t,0,0,.063,.066,5.193,'silver',12,.049)
        q.cyl(t,0,0,.166,.155,.34,'ntGrid10',8)
        q.beam(t,(0,0,5.209),(-1.418,0,5.413),.085,.068,'silver')
        q.box(t,-1.232,0,5.258,.656,.318,.127,'ntGrid10')
        q.box(t,-1.232,0,5.221,.551,.274,.044,'lamp9')
    layer='05 三教前场'
    piece(u,g,layer,'前场 │ 窄巷、草带与路缘')
    piece(u,t,layer,'前场 │ 线缝与弯臂灯',0,'TA08_08 G31_07','砖距与灯杆数量、位置估计')
    piece(u,r,layer,'前场 │ 林侧置石',0,'G31_07','仅约束石凳形态，坐标暂估')
    piece(u,v,layer,'前场 │ 低篱与分层灌丛')
def move_trees(trees):
    # 西入口九株调整树位，树冠与三教外墙退开。
    F=west()
    old=[(46.4,635.87),(42.82,647.57),(36.16,657.83),(48.8,612.38),(50.4,620.76),
        (52,629.14),(53.6,637.52),(55.2,645.9),(56.8,654.28)]
    new=[(-6.686,-12.371),(-14.503,-12.453),(-29.629,-12.049),(21.011,-8.117),(15.811,-8.383),
         (11.637,-5.09),(-7.109,-4.72),(-14.379,-4.217),(-24.907,-4.635)]
    matches=[]
    for row in trees.plantlog:
        x,y=row[2:4]
        if (x,y)not in old:continue
        i=old.index((x,y));o=bpy.data.objects[row[5]]
        a,b=F.xy(*new[i]);o.location=(a,b,5.646)
        row[2:4]=[round(a,2),round(b,2)];matches.append(i)
        if i in (1,6,7,8):
            sc={1:.929,6:.492,7:.487,8:.492}[i]
            o.scale*=sc;row[4]=round(row[4]*sc,2)
    assert len(matches)==len(old),matches
    # P21_15 与 G32_07 补一处树列缺口，具体树种、冠幅与间距皆为暂估。
    a,b=F.xy(-22.788,-10.814)
    trees.plant('N1',a,b,8.774,'银杏',5.715,.883,sep=.13)
def third(u):
    screen(u);connection(u);tower(u);wings(u);main_entry(u);forecourt(u)
def business(u):
    """保留旧版有依据的中文英文牌和门斗。重做可透光钢檐、挑廊细栏、冷凝机、板缝。"""
    g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    x,y,w,d,a=u.blocks[0].ab;h=u.blocks[0].h
    f=Frame(x,y,u.base,a).sub(0,-d/2)
    for level in range(2,9):
        low=h*level/9
        for x0,x1 in ((-17.332,-10.893),(-1.15,25.91)):
            L=x1-x0;cx=(x0+x1)/2
            if x0< -3:
                f.box(g,cx,-.709,low+.671,L+.311,1.397,.295,'ntPearl10')
                f.box(g,cx,-.824,low+.636,L+.342,1.23,.076,'ntGap10')
            if level==8:continue
            for j in range(6):f.box(t,cx,-1.267,low+1.223+.156*j,L,.025,.028,'silver')
            for i in range(round(L/1.153)+1):
                xx=x0+i*L/round(L/1.153)
                f.box(t,xx,-1.264,low+.994,.053,.056,1.139,'steel')
            f.box(t,cx,-1.28,low+2.102,L+.133,.095,.063,'silver')
        if level in range(3,9):
            f.box(v,-8.136,-1.414,low+.104,1.143,.053,.789,'edge10')
            f.rod(v,(-8.143,-1.472,low+.514),(-8.143,-1.525,low+.514),.331,'ntGrid10',20)
            for i in range(-4,5):
                a0=i*.069
                f.box(v,-8.143,-1.527,low+.514+a0,sqrt(.342**2-a0*a0)*2,.017,.017,'cap10')
            for i in (-1,1):
                f.beam(v,(-8.132+.423*i,-.944,low-.318),(-8.132+.423*i,-1.431,low+.047),.041,.054,'ntGrid10')
        for xx in (-29.12,-25.237,-21.351,-17.417,-10.894,-9.441,27.273,29.145):
            f.box(g,xx,-.079,low,.019,.048,h/9,'ntGap10')
        f.box(g,-5.388,-1.084,low+.822,6.696,.048,.017,'ntGap10')
        for i in range(6):
            f.box(g,-8.114+i*1.054,-1.07,low,.018,.032,.967,'ntGap10')
            f.box(g,-8.114+i*1.054,-1.07,low+3.125,.018,.032,.895,'ntGap10')
    for k in range(7):
        f.box(r,-26.983+k*4.197,0,h+.59,.058,.057,1.674,'steel')
        if k in (2,4):f.cyl(r,-26.983+k*4.197,0,h+.59,.043,2.617,'steel',8)
    for j in range(2):f.box(r,-14.4,0,h+1.741+j*.484,25.349,.062,.056,'ntWire10')
    piece(u,g,'01 中至高层','中至 │ 外包石材分格与短跨挑台')
    piece(u,t,'01 中至高层','中至 │ 长短挑窗的横向护栏',0,'G28_07 P20_18','横档与立柱节距估计')
    piece(u,v,'01 中至高层','中至 │ 竖列空调风扇与三角托架')
    piece(u,r,'01 中至高层','中至 │ 屋顶栏架',0,'G28_07 G31_07','数量和高度推定')
    x,y,w,d,a=u.blocks[1].ab
    f=Frame(x,y,u.base,a).sub(-11.6,-d/2)
    g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    # 旧门框净宽不变。分片玻璃、钢边和下弦支撑。
    for i in range(11):
        xx=(i-5)*1.7311
        for j in range(5):
            f.box(g,xx,-.667-1.337*j,6.724,1.719,1.314,.044,'transparent')
        f.box(g,xx-.866,-3.346,6.625,.094,6.817,.184,'ntMetal10')
        for j in range(5):
            f.box(t,xx-.833,-.675-j*1.335,6.48,.133,.125,.175,'silver')
    for j in range(6):
        f.box(t,0,-.039-1.337*j,6.567,19.194,.086,.172,'sealgrey')
    for s in (-1,1):
        f.box(t,s*9.538,-3.379,6.491,.133,6.891,.331,'sealgrey')
        f.box(t,s*8.457,-6.232,2.652,.544,.039,.374,'indigo10')
        for i in range(4):
            f.box(t,s*8.446,-6.271,2.721+i*.071,.391,.025,.012,'silver')
        for j in range(5):
            f.box(t,s*8.452,-6.156,1.421+j*.846,.801,.024,.013,'ntGrid10')
        for i in range(4):
            f.box(t,s*(1.067+i*.896),-.572,1.096,.041,.081,4.212,'ntWire10')
        f.box(t,s*1.711,-.628,2.206,3.357,.037,.139,'redTape10')
    for i in range(6):
        f.box(t,0,-9.318+i*3.04/6,.327+i*.14784,16.097,.021,.017,'edge10')
    grid(t,f,0,-3.458,1.09,17.02,5.311,1.226,.876,'ntGrid10',.018)
    for j in (-1,1):
        f.box(v,j*4.329,-5.879,1.096,6.29,.283,.011,'ntGap10')
    R=random.Random(2817)
    for a0 in (-1,1):
        for i in range(64):
            xx,yy=f.xy(a0*R.uniform(8.61,15.69),R.uniform(-8.724,-6.872))
            r.ball(xx,yy,u.base+1.174,R.uniform(.237,.43),.35,R.uniform(.119,.339),R.choice(('bush','hedge','copper','garden10')),7,4,0,.13)
    layer='02 中至南门'
    piece(u,g,layer,'中至 │ 透光入口分片格顶',0,'G28_07','雨棚可见透光分格，玻璃颜色和细肋间距估计')
    piece(u,t,layer,'中至 │ 钢檐、门框、台面与梯级收边')
    piece(u,v,layer,'中至 │ 台阶横带')
    piece(u,r,layer,'中至 │ 前阶双侧绿篱')
