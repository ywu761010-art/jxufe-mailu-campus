"""麦庐园分区与米制体量。角度从东向北，单位为度；建筑尺寸为建模估值。
取点依据见 00_资料、05_核对。建筑拆为有独立原点的组和可替换的翼部。
"""
from geo import *
from math import sin,cos,radians,pi,sqrt,atan2,degrees,dist,ceil,hypot
from collections import defaultdict
from dataclasses import dataclass,field
import csv
SOUTH=pt(224703668)[:-1]; NORTH=pt(224709518)[:-1]
# 编号 / 区域，册内顺序也是场景顺序
zones=dict(Z0='校界与周边',S1='南门与中轴',S2='南区西侧教学',S3='南区东侧教学',S4='南区文体',S5='南区生活西',S6='南区生活东',S7='商业街与公园',N1='北区教学',N2='北区生活',N3='北区文化与运动',N4='北区新建',R0='道路系统',V0='观察机位')
def sat(t):return max(0.,min(1.,t))
def rot(x,y,a):a=radians(a);return (x*cos(a)-y*sin(a),x*sin(a)+y*cos(a))
def off(x,y,a,u,v):
    p,q=rot(u,v,a);return (p+x,q+y)
def polar(x,y,r,a):return off(x,y,a,r,0)
def arc(x,y,r,a,b,n=None):
    n=n or max(2,int(abs(a-b)*.4))
    return [polar(x,y,r,a+(b-a)*i/n) for i in range(n+1)]
def rect(x,y,w,d,a=0):return [off(x,y,a,u*w/2,v*d/2) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
def ring(x,y,r1,r2,a,b,n=None):return arc(x,y,r2,a,b,n)+arc(x,y,r1,b,a,n)
def inside(p,poly):
    x,y=p;c=False
    for (u,v),(h,k) in zip(poly,poly[1:]+poly[:1]):
        if (v>y)!=(k>y) and x<(h-u)*(y-v)/(k-v)+u:c=not c
    return c
def segdist(x,y,u,v,h,k):
    t=sat(((x-u)*(h-u)+(y-v)*(k-v))/max(.00001,(h-u)**2+(k-v)**2))
    return hypot(x-(u+t*(h-u)),y-(v+t*(k-v)))
def pdist(p,poly):
    return min(segdist(*p,*a,*b) for a,b in zip(poly,poly[1:]))
grade=None
def height(x,y):
    # 局部高程，仅为还原照片中的两组级差，非海拔。
    f=sat((abs(x)-58)/114)
    low=sat((y+264)/(68-49*f))
    high=sat((y+114+5*f)/(15+5*f))
    axis=sat((abs(x)-4)/14)
    slope=(1-axis)*sat((y-251)/15)+axis*sat((y-260)/6)
    fieldrim=sat((x-167)/10)*sat((303-x)/22)
    slope=(1-fieldrim)*slope+fieldrim*sat((y-301)/29)
    city=sat((abs(x)-280)/24)
    return (4.8*low+3.0*high-2.25*slope)*(1-city)+city*(7.8*sat((y+320)/232)-2.25*sat((y-205)/139))+(grade(x,y) if grade else 0.)
# U01 实地补充，I01 林冠中的圆形屋盖与 P21_18 的远景用于估放。
tower=(-96.,180.)
def hill(x,y):
    dx=x-tower[0];dy=y-tower[1]
    az=atan2(dy,dx)
    rho=hypot(dx/19.7,dy/32.8)/(1+.08*sin(3*az)+.04*cos(5*az))
    t=sat((rho-.16)/.84)
    return 5.65*(1-3*t*t+2*t**3)
def surface_h(x,y):return height(x,y)+hill(x,y)
def interp(p,q,t):return tuple(a+(b-a)*t for a,b in zip(p,q))
def strip(p,w):
    """中心线斜接，宽 w。"""
    h=w/2
    spans=[]
    for (x,y),(u,v) in zip(p,p[1:]):
        z=max(1e-9,hypot(u-x,v-y));spans.append(((y-v)/z,(u-x)/z))
    q=[]
    for i,(x,y) in enumerate(p):
        a,b=spans[max(i-1,0)];c,d=spans[min(i,len(spans)-1)]
        t=h/max(.33,1+a*c+b*d)
        q.append(((x+(a+c)*t,y+(b+d)*t),(x-(a+c)*t,y-(b+d)*t)))
    return q
def spans(p,long=4):
    a=[]
    for s,t in zip(p,p[1:]):
        n=max(1,ceil(dist(s,t)/long))
        a.extend(interp(s,t,i/n) for i in range(n))
    return a+[p[-1]]
@dataclass
class Block:
    name:str
    poly:list
    h:float
    n:int
    form:str
    ab:tuple
    mat:str='ivory'
    roof:str='roof'
    z:float=0
@dataclass
class Unit:
    key:str
    label:str
    osm:str
    floors:str
    sources:str
    note:str
    blocks:list=field(default_factory=list)
    @property
    def zone(self):return self.key[:2]
    @property
    def shape(self):return [p for b in self.blocks for p in b.poly]
    @property
    def xy(self):return ctr(self.shape)
    def add(self,label,poly,h,n,f,ab,col,roof,z):
        if area(poly)<0:poly=poly[::-1]
        self.blocks.append(Block(label,poly,h,n,f,ab,col,roof,z))
    def b(self,label,x,y,w,d,h,n=0,a=0,f='plain',col='ivory',roof='roof',z=0):
        self.add(label,rect(x,y,w,d,a),h,n,f,(x,y,w,d,a),col,roof,z)
    def arc(self,label,x,y,r0,r1,al,be,h,n=0,f='arc',col='ivory',roof='roof',z=0):
        self.add(label,ring(x,y,r0,r1,al,be),h,n,f,(x,y,r0,r1,al,be),col,roof,z)
    def poly(self,label,points,h,n=0,f='poly',col='ivory',roof='roof',z=0):
        self.add(label,points,h,n,f,(),col,roof,z)
    @property
    def base(self):
        if self.key.startswith('S1.0') and self.key=='S1.01':return 0
        if self.key in ['S2.01','S3.01','S2.02','S3.02']:return 4.8
        if self.key=='S3.03' and 'S5.04' in units:return 7.8
        if self.key in ['S3.03','S3.04']:return 5.1
        if self.key.startswith('S5.0') and self.key=='S5.02':return 7.8
        if self.key.startswith('S6.0') and self.key=='S6.03':return 7.8
        return height(*self.xy)
units={}
def unit(k,t,id,n,src,note):
    obj=Unit(k,t,str(id),n,'M01 I01 '+src,note)
    units[k]=obj;return obj
# 南门和图文信息大楼
u=unit('S1.01','麦庐园南区南门 · 5号门',566289190,'门楼约3层','P21_05 P21_06 P20_03 P22_15','双塔、合抱柱廊、独立校名石。依据立面比例推定塔高和进深。')
for s in [-1,1]:
    side='东' if s>0 else '西'
    u.b(side+'门楼',19*s,-310,10.6,11.2,13.7,3,f='gate')
    a,b=((29,72) if s>0 else (108,151))
    u.arc(side+'弧廊',0,-405,92,102,a,b,1.35,f='pergola',z=7.1)
    u.arc(side+'内梁',0,-405,91,93,a,b,.9,f='pergola',z=4.4)
    for j in range(10):
        x,y=polar(0,-405,96.5,a+j*(b-a)/9)
        u.b(side+f'廊柱{j+1:02d}',x,y,1.1,1.1,7.15,f='pilot')
u=unit('S1.02','图文信息大楼',564110048,'主楼9层，翼部约4层及屋面层','A20 P21_18 P21_19 G34 P22_16 P20_05','中心高楼、双门架、两弧翼、通高中庭。门窗排布按南面照片，北侧和弧半径估计。')
u.b('主楼',0,81,42.6,37.8,36.8,9,f='library',col='granite')
for s in [-1,1]:
    side='东' if s>0 else '西'
    a,b=(34,76) if s>0 else (104,146)
    u.arc(side+'翼',0,3,63,91,a,b,18.7,4,'wing')
    x,y=polar(0,3,79,37 if s>0 else 143)
    u.b(side+'翼端塔',x,y,10,22,21.5,5,-53*s,'end','granite')
    u.b(side+'侧楼梯',s*43.4,84,10.2,9,19.7,4,-28*s,'end','granite')
# 第一、第二教学楼：两排主体、螺旋/端梯与架空连廊
for s,id in [(-1,564110043),(1,564110044)]:
    k='S2' if s<0 else 'S3'
    u=unit(k+'.01','第一教学楼' if s<0 else '第二教学楼',id,'北5层、南4层','A20 P21_07 P21_08 P21_13 P21_14 P22_21 P22_22','相向布置。中庭留空，两道连廊，靠广场端部切角及圆窗据照片。')
    u.b('北楼',85*s,-125,100,13.8,19.6,5,0,'teachN')
    u.b('南楼',97*s,-167,67,15.8,15.8,4,0,'teachS')
    u.b('近中轴梯厅',66*s,-160,15,10,16.9,4,0,'teachE')
    for i,x in enumerate((71,125)):
        u.b('院内连廊'+str(i+1),x*s,-145.5,4.8,27.3,15.75,4,0,'bridge',z=.05)
    u.b('北楼转梯',34.2*s,-124.7,6.5,13.2,19.7,5,-22*s,'stairs')
u=unit('S2.02','荟庐',564110042,'5层','A20 P20_14 P22_29 G36','南北两翼与西侧围合，临水圆角及屋顶格棚按照片。')
u.b('南楼',-265,-210,79,19,20.1,5,0,'college')
u.b('西楼',-291,-185,25,31,20.1,5,0,'college')
u.b('北楼',-278,-161.8,48,15.4,19.8,5,0,'college')
u.arc('圆头',-225.5,-210,.05,9.5,-90,90,19.9,5,'rounded')
u.arc('北圆头',-254,-161.8,.05,7.7,-90,90,19.8,5,'rounded')
u=unit('S2.03','萃庐',564110035,'主要5层','A20 P20_15 P22_30','校图与影像共同显示外圆内庭。地理数据的整圆包络改为分翼，东侧弧形连廊高度估计。')
u.b('西翼',-275,-50,38,58,19.9,5,0,'college')
u.b('北翼',-234,-21.2,80,20,19.9,5,0,'college')
u.b('南翼',-237,-97,54,20,19.8,5,0,'college')
u.b('演艺厅',-273,-87,28,43,14.8,2,0,'hall','stone','metalBlue')
u.arc('环廊',-237,-57,49,54,-61,54,8.7,2,'gallery')
u.b('艺术学院门厅',-189,-55,10,15,8.6,2,0,'entrance')
u=unit('S3.02','英庐',564110047,'北5层、南4层','A20 P20_13 P22_28','北直南弧，内院朝西开口；临湖玻璃楼梯。')
u.b('北翼',215,-191,72,21,20,5,0,'college')
u.arc('南翼',202,-190,31,46,-130,-14,16,4,'rounded')
u.b('东连廊',239,-207,5,12,15.9,4,0,'bridge')
u=unit('S3.03','群庐',564110045,'5层','A20 P20_12 P22_27','院式楼，中央留天井；法庭另列。')
u.b('北楼',217,-85,79,11.8,20,5,0,'college')
u.b('南楼',218,-106,69,12.2,20,5,0,'college')
u.b('西侧连体',189,-95,14,14,20,5,18,'college')
u.b('东侧连体',243,-95,24,20,20,5,0,'college')
u=unit('S3.04','群庐 · 模拟法庭',564110046,'附楼约2层','A20 P20_12','单列模拟法庭体量，层高与屋面待核，不重复计算群庐。')
u.b('报告厅',237,-126,31,27,11.8,2,0,'hall','stone','roofDark')
u=unit('S4.01','大学生活动中心',564110041,'4层','A20 P20_05 P21_08 N04','OSM 长包络分成活动中心和礼堂，中部连廊。维修后细部待核。')
u.b('北楼',-124,87,49,14,16.2,4,0,'college')
u.b('西翼',-142,58,12.5,44,16,4,0,'college','ivory','metalBlue')
u.b('东翼',-106,58,12.5,44,16,4,0,'college','ivory','metalBlue')
u.b('中厅',-124,32,47,12,11,2,0,'hall','stone','bronze')
u=unit('S4.02','大礼堂',564110041,'2层','A20 N08 P21_07','与活动中心分栋，主厅屋面色块按影像，架空和后场细节估计。')
u.b('北前厅',-124,5,47,28,11.2,2,0,'hall','ivory','roofDark')
u.b('观众厅',-124,-43,48,68,17.1,2,0,'auditorium','ivory','metalBlue')
u=unit('S4.03','体育馆',564110049,'分厅，层数待核','A20 P21_20 P22_24 N08_14','影像见三段屋盖。檐口外挑、双曲线轮廓据侧照近似。地下车库不建。')
u.b('南馆',123,-46,46,69,17,2,0,'gym','ivory','metalBlue')
u.b('中馆',129,13,39,75,22,3,0,'gym','ivory','metalBlue')
u.b('北馆',123,76.5,46,75,17,2,0,'gym','ivory','metalBlue')
u.b('中部玻璃门厅',104,14,11,55,10.8,2,0,'glasshall','glass','metalBlue')
u=unit('S4.04','田径场西看台',564110050,'阶梯及1层遮棚','A20 P20_07 P21_23','西侧面向跑道，遮棚范围、阶数估计。')
u.b('看台',173.5,210,9.5,80,4.7,1,0,'stand','stone','roof')
u.b('雨棚',177,210,12,35,1,0,0,'canopy','metal','metalBlue',8.2)
# 生活片区
def dorm(k,label,id,xy,w,d,n,a,typ,src,note,h=None,colour='ivory',rf='roof'):
    u=unit(k,label,id,f'{n}层',src,note)
    u.b('主楼',*xy,w,d,h or n*3.28,n,a,typ,colour,rf);return u
for j in range(2):
    u=dorm('S5.0'+str(j+1),'宁庐 '+('AB'[j]),[564110032,1171556659][j],(-230,210+j*43),96,19.6,6,-1,'southDorm','A20 P20_08','体量按校图。六层、两排，栏杆及端部格架按照片族近似。',rf='roofDark')
    if j==0:u.b('端部连廊',-183,231,7,24,9.7,3,0,'bridge')
for j,(id,x,y,w,n,a) in enumerate([(1171556649,-93,349,118,7,0),(564110029,-217,350,91,7,0),(1171556650,-62,392,68,6,-9),(1171556651,-136,404,66,6,-9),(1171556652,-210,417,67,6,-9)]):
    u=dorm('S5.1'+str(j+1),'静庐 '+'ABCDE'[j],id,(x,y),w,17.6,n,a,'blueDorm','A20 P20_08 P21_24','蓝灰外框。A、B 采用采购清单七层，其余六层。OSM 层数如冲突以校方为准。',rf='roofDark')
    if j==2:u.b('通向A栋的门厅',-43,370,11,25,8,2,0,'glasshall')
for j,(x,w,id) in enumerate([(129,65,564110031),(63.5,64,1171556648)]):
    u=dorm('S6.1'+str(j+1),'祥庐 '+'AB'[j],id,(x,350),w,18.2,6,0,'southDorm','A20 P20_09','东 A 西 B，门厅共用，阳台开间估计。',rf='roofDark')
    if not j:u.b('中央门厅',96,350,8,22,16.4,5,0,'glasshall')
for j,(y,id) in enumerate([(157,564110028),(203,1171556646),(249,1171556647)]):
    u=dorm('S6.0'+str(j+1),'和庐 '+'ABC'[j],id,(83,y),122,18.3,7,0,'heDorm','A20 P20_10 P21_23','E 形组团，连廊及两庭。按清单七层，底层架空局部表达，地下未建。',h=23.5)
    if j<2:
        u.b('西部架空连廊',28,y+23,10.5,28,23.4,7,0,'bridge')
        u.b('东门架',137,y+23,8,28,23.4,7,0,'bridge')
for j,(x,y,w,id) in enumerate([(-44,163,40,564110036),(-45,193,42,1171556639),(-47,223,39,1171556640),(-49,253,40,1171556641),(-233,153,91,564110033)]):
    u=dorm('S7.1'+str(j+1),'教工公寓 '+str(j+1)+'栋',id,(x,y),w,13.2,6,4.3 if j<4 else -.6,'staff','OSM','间距、位置按地图，六层为同类外推。前四栋红色坡顶，第五栋颜色另估。',rf='tile' if j<4 else 'roof')
for k,title,x,w,id in [('S5.03','第一食堂',-228,60,564110030),('S6.04','第二食堂',126,65,564110039)]:
    u=unit(k,title,id,'一食堂3层，二食堂约3层','P22_31 P20_08 P20_09','大开间、入口棚架、餐厅高窗。第二食堂入口由照片定位。')
    u.b('餐厅',x,299,w,41,13.5,3,0,'canteen','ivory','roofDark' if x>0 else 'roof')
u=unit('S7.01','新民广场钟塔及商业街西',564110037,'商铺2层，钟塔约15 m','P21_10 P20_06 P20_08','双排拱廊、钟塔和水池。街巷向东西，主视点向西，尖顶比例估计。')
for j,y in enumerate([284,313]):
    for i,x in enumerate([-126,-70.5]):
        u.b(('北' if j else '南')+str(i+1),x,y,49,14.2,9,2,0,'shop','warm','roof')
    u.b('街角塔'+str(j+1),-43,y,8,9,12.5,3,0,'turret','brick','roofDark')
u.b('钟楼',-16,298.5,4,4,14.2,3,0,'clock','stone','bronze')
u=unit('S7.02','商业街东',564110038,'估2层','P20_09 P21_10','小街和广场之间铺面，开间待复测。')
for j,y in enumerate([284,313]):u.b('楼'+str(j+1),45,y,36,14,9,2,0,'shop','warm','roof')
u=unit('S7.03','校医院',1171556653,'估2层','N08','按地图在 6 号门东侧，层数与交通组织待核。')
u.b('主楼',29,373.8,30,12.5,7.7,2,-10,'clinic')
# 北区
u=unit('N1.01','第三教学楼',566289203,'估5层','A20 P21_15 P22_23 G31 G32 OSM','分翼回廊和错动院落，竖肋、蓝玻幕与赭色格栅依据西立面。')
for i,(u0,v,w,d) in enumerate([(4,17,93,16),(3,-18,90,17),(-43,7,22,22),(39,-1,15,20),(-24,-3,9,21),(2,4,43,8)]):
    x,y=off(108,629,-9,u0,v)
    u.b(['北楼','南楼','西门厅','东楼','西接廊','中部阶梯厅'][i],x,y,w,d,22 if i==2 else 20.6 if i<4 else 14.8,5 if i<4 else 3,-9,'teach3' if i!=4 else 'bridge','stone')
u=unit('N1.02','中至大楼 · 工商管理学院',564110053,'推定9层含顶层','A20 C04 G28 P20_18','旧名英孚大楼。主楼与深色裙房分开。9楼会议室有出处，未据此确认总层数。')
u.b('主楼',93,720,60,19.5,35.7,9,-8.6,'business','stone')
u.b('裙楼',92,712,65,31,9.1,2,-8.6,'podium','slate')
u=unit('N1.03','第三食堂',564110054,'估3层','P21 P22_33','扇弧形主体和后勤突出部按地图；门窗、檐口估算。')
u.arc('弧形餐厅',169,748,29,55,218,322,13.1,3,'rounded','warm')
u.b('后厅',171,719,34,8,10,2,-8,'canteen')
for i,x,y,w,id in [(1,45,561,61,1171556662),(2,114,550,62,566289204),(3,44,509,55,1171556664),(4,109,498,58,1171556663),(7,44,459,50,1171556666),(8,103,449,53,1171556665)]:
    dorm(f'N2.{i:02d}',f'北区 {i} 号宿舍',id,(x,y),w,19,6,-9.5,'northDorm','A20 P21_25 P20_17','六层，竖向外框。楼号来自校图，单元数量和阳台进深估计。',rf='roof')
for i,x,y in [(5,189,478),(6,248,469),(9,180,428),(10,239,419)]:
    u=dorm(f'N4.{i:02d}',f'北区 {i} 号新宿舍','新增',(x,y),48,17.6,6,-9,'newDorm','N01 N03 N05 N06 N10','南北组与共用门厅有校方资料。组内西奇东偶为推断，位置和表皮待竣工实景核实。',rf='roof')
    if i%2:u.b('共用门厅',x+29.5,y-4.6,12,15,4.65,1,-9,'glasshall','stone')
u=unit('N4.01','数字经济实训大楼','新增','设计地上6层','N02 N04 N07 N09 N10','东北角在建影像与监理公示互证。按公开设计意图建模，不认定已验收，实际幕墙和背立面待核。')
for j,(dx,dy,w,d) in enumerate([(0,20,68,15.5),(0,-19,68,17),(-24,1,20,23),(25,1,18,23),(0,0,14,22)]):
    x,y=off(261,684,-8,dx,dy)
    u.b(['北楼','南楼','西翼','东翼','过厅'][j],x,y,w,d,26 if j<4 else 12,6 if j<4 else 3,-8,'digital','glass','roof')
u=unit('N3.01','西北角后勤用房',1171556677,'估1层','OSM','校图标为垃圾站，仿坡顶。')
u.b('后勤用房',-215,771,27,14,5.5,1,-8.8,'utility','stone','roofDark')
u=unit('N4.02','东侧小型附房',1171556669,'暂留1层','OSM','早期地图东侧有小型建筑，受施工影响，现状用途和是否保留待核。')
u.b('附房',278,527,14,29,4.5,1,-9,'utility','warm')
for k,name,x,y,a in [('S7.06','南区北门 · 6号门',1,390,-9),('N2.07G','北区南门 · 7号门',2,435,-9),('N1.08','北区北门 · 8号门',20,770,-9)]:
    u=unit(k,name,'导览','估1层','N08','门位由校图定位，值班室和门垛采用简化体量，不能作为现状门型依据。')
    for s in [-1,1]:
        p,q=off(x,y,a,s*(16 if k!='N1.08' else 20),0)
        u.b('东侧' if s>0 else '西侧',p,q,6,6,4.8,1,a,'gatehouse','stone','roofDark')


# 路网：OSM 内部中心线的局部光顺与增补。街道轮廓配合边界延伸一段。
roads={}
def route(name,p,w,kind='campus',osmid='校图补绘'):
    roads[name]=(p,w,kind,str(osmid))
def osroad(i,n,w=7,k='campus'):route(n,pt(i),w,k,i)
for i in [1311074730,566289188,1311074731,566289193,566289194,566289196,1311074728]:
    osroad(i,tag(i)['name'],9.3 if i in (1311074730,566289188) else 8)
route('至善环路',[(-90,122),(-89,18)]+arc(-1,18,88,180,360,44)[1:]+[(86,122)],7.4,'campus',566289195)
route('钟楼南路',[(0,122),(0,252)],8,'campus',1171556636)
route('新民北路',[(2,298),(2,398)],11,'campus',1311074729)
route('南北区过街轴线',[(2,396),(2,429)],9,'path','M01')
route('南门东弧线',arc(0,-405,78,16,90,30),9,'campus',566289190)
route('南门西弧线',arc(0,-405,78,90,172,30),9,'campus','M01 I01')
route('南门主路',[(0,-331),(0,-273)],15,'campus',566289190)
route('西湖路',[(-164,-272),(-188,-273),(-195,-268),(-199,-260),(-208,-222),(-211,-200),(-217,-190),(-235,-185),(-241,-175),(-241,-151),(-225,-121),(-224,-111)],6.4,'campus',566289191)
route('荟庐南路',[(-208,-222),(-301,-225),(-310,-223),(-310,-147),(-303,-87),(-301,5),(-302,134),(-163,132)],5.4,'campus',566289192)
route('群庐支路',[(160,-92),(170,-93),(178,-113),(183,-117),(211,-121),(218,-121)],5.5,'campus',1171556661)
route('东湖东岸',[(260,-73),(260,-144),(255,-169),(258,-199),(247,-219)],3.7,'path')
route('西湖步道',[(-171,-134),(-185,-135),(-201,-124),(-217,-124),(-238,-145),(-239,-177),(-226,-190),(-209,-194),(-207,-222),(-195,-249),(-179,-249),(-174,-230),(-178,-194),(-184,-184),(-176,-167),(-172,-134)],2.55,'path')
route('南看台通道',[(164,309),(269,309),(269,297)],4,'path')
for i,n,w in [(566289197,'宁庐南路',5.6),(1171556656,'一食堂北路',6),(1171556657,'尚智路西段',6),(1171556658,'食堂西路',5.4),(1171556642,'教工宅间路',3.9),(1171556643,'教工巷二',3.3),(1171556644,'教工巷三',3.3),(1171556645,'教工巷东',3.5),(1171556654,'静庐园路',3.4),(1171556655,'静庐入口',3.5),(1171556660,'大学生活动通道',4),(1171556678,'静庐西巷',2.5),(1171556679,'静庐中巷',2.5),(1171556680,'静庐东巷',2.5)]:
    osroad(i,n,w,'campus' if w>5 else 'path')
route('宁庐西侧路',[(-287,276),(-291,177),(-292,134)],5)
route('商街内路',[(-162,298),(-34,298),(-29,304),(-16,306),(-3,303),(4,298),(75,298),(75,271)],7,'path')
route('宁庐园路',[(-289,231),(-189,231)],3.5,'path')
route('和庐南入户',[(0,138),(160,139)],4,'path')
route('南区东缘步径',[(265,-76),(266,33),(271,120),(280,262),(286,324)],3.5,'path')
route('北区南大道',[(2,421),(2,588)],11,'campus',566289199)
route('北区环岛',arc(3,629,36.5,0,360,72),9,'campus',566289200)
route('北区北大道',[(6,661),(10,695),(13,711),(25,790)],16,'campus',566289198)
route('北区教学路',[(10,695),(181,670),(205,657),(302,641)],8,'campus',566289201)
route('北区宿舍东路',[(137,414),(154,515),(164,572),(181,670),(185,688)],7,'campus',1171556667)
osroad(1171556668,'北区东西路',7.4);osroad(1171556670,'文化园南路',6.5)
route('三教南路',[(25,601),(54,586),(145,571),(164,572)],5.2,'campus',1171556671)
route('北宿舍中路',[(2,490),(128,467),(145,465),(275,444)],4.3,'path',1171556674)
route('北区东边路',[(268,393),(288,496),(306,653)],5)
route('北区新宿舍南路',[(137,414),(267,393)],4.7,'path')
route('北区实验路',[(175,636),(207,630),(218,709)],5)
route('北区文化西缘',[(-239,749),(-237,795),(-95,776),(-15,765),(-1,756),(19,752)],3,'path')
route('篮球场北侧步行路',[(-142,618),(-31,597),(1,589)],3.2,'path')
route('玉屏西大街',[(-370,-342),(-340,-346),(-159,-364),(64,-386),(305,-415)],20,'city','217388647,469926298')
route('菊圃路',[(-310,467),(-228,450),(-125,435.5),(2,414),(340,358)],18,'city','1233467780,1233472293')
route('枫林西大街',[(-290,841),(-267,838.5),(10,798),(356,747),(390,742)],22,'city','899731688,1233464284')
route('海棠南路',[(-346,-367),(-341,-281),(-294.5,465),(-272,864)],22,'city','545795520,545795521')
route('芙蓉路',[(278,-435),(331,356),(347,617),(352,661),(361,694),(375,741),(386,768)],16,'city','224361876')
# 湖泊直接读 OSM，局部扩容平滑，避开新建体量。
def smoothpoly(poly,n=2):
    for _ in range(n):poly=[interp(p,q,t) for p,q in zip(poly,poly[1:]+poly[:1]) for t in (.18,.82)]
    return poly
west=smoothpoly([(-218,-133),(-204,-131),(-194,-133),(-189,-138),(-190,-143),(-199,-147),(-205,-153),(-205,-164),(-198,-170),(-190,-169),(-185,-177),(-191,-186),(-183,-200),(-181,-224),(-181,-243),(-194,-244),(-199,-231),(-201,-206),(-203,-192),(-208,-184),(-225,-179),(-233,-169),(-232,-148)])
east=smoothpoly([(174,-130),(188,-130),(211,-136),(211,-144),(222,-148),(237,-146),(249,-149),(251,-155),(244,-162),(208,-164),(200,-169),(180,-169),(173,-162)])
lakes={'西湖':west,'东湖':east}
# 田径场并非南侧的独立足球训练场。跑道长轴沿南北。
def capsule(x,y,r,l=84.39,n=36):return arc(x,y+l/2,r,0,180,n)+arc(x,y-l/2,r,180,360,n)
sports=[('西篮球',-231,72,124,96,0,6,3),('东网球',220,73,93,74,0,5,2),('北篮球',-84,589.5,122,31,-9.6,7,1)]
track=(225,210)
field=(216,-18,63,98)
def export():
    p=root/'06_建模'/'数据'
    def save(name,ob):
        (p/(name+'.json')).write_text(json.dumps(ob,ensure_ascii=False,indent=1,default=lambda o:vars(o)),'utf8')
    save('建筑',units);save('道路',roads);save('范围与场地',{'origin':[lon0,lat0],'南区':SOUTH,'北区':NORTH,'湖':lakes,'球场':sports,'田径':track,'独立足球':field})
    with (p/'建筑参数.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        c=csv.writer(fp);c.writerow(['组号','名称','分区','构件','中心X','中心Y','地坪Z','起始高差','高度估计','层数参数','占地轮廓面积m²(构件间有搭接)','类型','尺寸参数','平面依据','层数口径','其他依据','注意'])
        for key,u in units.items():
            for b in u.blocks:
                c.writerow([key,u.label,zones[u.zone],b.name,*[round(v,2) for v in ctr(b.poly)],round(u.base,2),b.z,b.h,b.n,round(area(b.poly),2),b.form,str(b.ab),u.osm,u.floors,u.sources,u.note])
    print('units',len(units),'masses',sum(len(u.blocks) for u in units.values()),'road items',len(roads),'areas m²',[round(abs(area(p))) for p in [SOUTH,NORTH,west,east]])
if __name__=='__main__':export()

