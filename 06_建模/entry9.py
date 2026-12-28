"""四个校门。仅相对次序由使用者说明，闸机、道数、角度与材质属表现性估算。
坐标沿各自门区的旧道路中心线。升降杆的网格原点在转轴上，向心的一端沿本地 +X。
"""
from modules import *
from dataclasses import dataclass
import json
@dataclass(frozen=True)
class Gate:
    code: str
    number: int
    x: float
    y: float
    z: float
    a: float
    clear: float
    pole: float
    facing: int
    @property
    def frame(self):return Frame(self.x,self.y,self.z,self.a)
    @property
    def model_lanes(self):
        # 让通行带与门楼间距相配。数量为估放，非现场登记。
        return {5:3,6:1,7:1,8:2}[self.number]
    @property
    def src(self):
        return 'I01 U18 '+{5:'M01_05 J07_07 P21_06 P22_15 U06',6:('M01_05 J03 U06 F115 F116 F117 F118' if STAGE>=15 else 'M01_05 J03 U06'),7:('M01_06 J03 U06 F119 F120 F121' if STAGE>=15 else 'M01_06 J03 U06'),8:'M01_06 U06'}[self.number]
GATES=[
 Gate('S1.01',5,0,-310,.272,0,13.05,5.616,1),
 Gate('S7.06',6,1,390,5.701,-9,6.37,3.68,-1),
 Gate('N2.07G',7,2,435,5.699,-9,7.44,4.041,1),
 Gate('N1.08',8,20,770,5.775,-9,8.379,4.238,-1)]
palette.update({'道闸红':'c73932','道闸白':'ededdf','门卫铁灰':'313b47','门卫喷涂':'4f6271','拉丝亚银':'929ea3',
                '门区反光':'e8b734','门区止滑':'dcc279','机盖黑':'1e2935','通道绿灯':'2ecc99','门区微光':'ffc36f',
                '底座硅灰':'aaa399','岗房灰':'646863','岗亭腰线':'75634d','蓝灰贴':'34577c','门区哑黑':'23282c'})
def describe(units):
    for a in GATES:
        u=units[a.code];u.sources+=' '+a.src
        if a.number!=5:
            w,d,h={6:(4.33,5.311,3.969),7:(6.118,5.739,4.245),8:(6.69,6.837,4.458)}[a.number]
            u.blocks.clear()
            for side in (-1,1):
                xx,yy=a.frame.xy(side*(a.clear+w*.5+.204),0)
                u.b('西侧' if side<0 else '东侧',xx,yy,w,d,h,1,a.a,'gatehouse','stone','roofDark')
        u.note+=' U18 五号门规模最大。其余三个出入口按 I01 图面间距分别收窄。'
        u.note+=' 用户说明多处校门人行分隔在车闸横杆与门卫之间。'+('J07_07 可辨抬杆与分隔，旧照不足以确认当前闸机。'if a.number==5 else '按门区局部坐标配置，未取得该门的清晰近照。')+'结构、通道数、尺寸、色带及开合状态为估计。'
def island(g,F,x,w,y0,y1,z=.0):
    r=w/2
    pts=[(x+r*cos(pi*i/12),y1+r*sin(pi*i/12)) for i in range(13)]
    pts+=[(x+r*cos(pi*(1+i/12)),y0+r*sin(pi*(1+i/12))) for i in range(13)]
    g.prism([F.xy(a,b)for a,b in pts],F.z-.046,.197,'底座硅灰','stone2')
    for side in (-1,1):
        F.box(g,x,y0 if side<0 else y1,.142,w*.648,.069,.018,'门区反光')
    for i in range(10):
        for s in (-1,1):
            F.box(g,x+s*r,(i+.5)*(y1-y0)/10+y0,.021,.014,(y1-y0)/10-.008,.101,'门区反光' if i%2 else '门区哑黑')
def fixed(g,F,x1,x2,y,h=1.026,step=1.38):
    if x1>x2:x2,x1=x1,x2
    w=x2-x1
    if w<.115:return
    n=max(1,round(w/step))
    for j in range(n+1):
        x=x1+j*w/n
        F.box(g,x,y,.01,.154,.164,.066,'门卫铁灰')
        F.cyl(g,x,y,.047,.042,h-.072,'拉丝亚银',10)
        F.cyl(g,x,y,h-.129,.048,.074,'门区反光',10)
    for level in (.197,.794,h):
        F.rod(g,(x1-.03,y,level),(x2+.03,y,level),.032 if level<h else .045,'拉丝亚银',10)
    for j in range(n):
        num=max(2,round(w/n/.147))
        for k in range(1,num):
            F.cyl(g,x1+(j+k/num)*w/n,y,.18,.012,.613,'拉丝亚银',6)
def separator(m,f,x,y0,y1,mid):
    for i in range(3):
        y=y0+i*(y1-y0)/2
        f.box(m,x,y,.023,.151,.153,.039,'门卫铁灰')
        f.cyl(m,x,y,.053,.037,.911,'拉丝亚银',10)
        f.cyl(m,x,y,.772,.041,.077,'门区反光',10)
    for h in (.28,.555,.96):
        f.rod(m,(x,y0,h),(x,y1,h),.039 if h>.94 else .021,'拉丝亚银',10)
    if mid:
        f.box(m,x,(y0+y1)/2,.36,.026,1.06,.401,'蓝灰贴')
        for j in range(3):f.box(m,x,(y0+y1)/2,.44+.099*j,.032,.743-.111*j,.032,'道闸白')
def cabinet(g,f,x,gn):
    # 银灰通道立柱和上部深色机盖，未用设备品牌与屏幕内容。
    f.box(g,x,0,.017,.303,1.671,.052,'门卫铁灰')
    f.box(g,x,0,.066,.258,1.514,.836,'拉丝亚银')
    for j in (-1,1):
        f.cyl(g,x,j*.746,.083,.127,.79,'拉丝亚银',16)
        f.box(g,x+j*.129,0,.183,.018,1.233,.549,'门卫喷涂')
        f.box(g,x+j*.142,0,.209,.014,1.188,.49,'拉丝亚银')
    f.box(g,x,0,.875,.283,1.623,.076,'机盖黑')
    for j in (-1,1):
        f.cyl(g,x,.781*j,.877,.139,.072,'机盖黑',14)
        f.box(g,x,.741*j,.944,.168,.14,.016,'通道绿灯')
        f.box(g,x,.878*j,.637,.13,.017,.072,'通道绿灯')
    if gn:
        f.cyl(g,x,-.4,.945,.045,.361,'门卫铁灰',12)
        f.box(g,x,-.4,1.206,.208,.085,.327,'机盖黑')
        f.box(g,x,-.448,1.234,.164,.018,.214,'门卫喷涂')
        f.rod(g,(x,-.46,1.497),(x,-.478,1.497),.018,'glass5',10)
def frontage(m,f,x,h0=0):
    # 近值班室处的窗台与雨挡。仅在简化岗亭加装。
    F=f.sub(x,0,h0,90 if x<0 else -90)
    F.box(m,0,-.156,.843,3.665,.51,.172,'岗房灰')
    F.box(m,0,-.093,1.043,3.607,.364,1.966,'门卫铁灰')
    glazing(m,F,0,-.293,1.132,3.449,1.748,'glass3',4,2,'拉丝亚银',.047)
    F.box(m,0,-.692,3.145,4.57,1.569,.157,'门卫喷涂')
    F.box(m,0,-1.461,3.23,4.657,.114,.141,'门卫铁灰')
    F.box(m,0,-.737,3.103,1.472,.107,.057,'lamp9')
    for ss in (-1,1):
        F.beam(m,(ss*1.648,-.181,3.86),(ss*1.648,-1.165,3.239),.039,.056,'拉丝亚银')
        F.box(m,ss*1.99,-.143,.081,.29,.462,2.986,'岗亭腰线')
        F.box(m,ss*1.99,-.216,.082,.354,.438,.561,'岗房灰')
def pivot(a,c,pa,F,s,x,tag):
    # 车杆始终由其端部点支承。旋转本地 Y 轴负角度即可抬起。
    pivot=F.pt(s*(x-.137),-.297,1.182)
    m=Mesh();length=x-.137-.571
    m.box(length/2,0,-.069,length,.089,.138,'道闸白')
    m.box(length/2,0,-.089,length,.069,.022,'门卫铁灰')
    for j in range(6):
        pos=(j+.57)*length/6
        m.box(pos,0,-.064,length/13,.097,.128,'道闸红')
        m.box(pos,0,.062,length/13,.101,.01,'道闸红')
    m.box(.169,0,-.102,.42,.154,.222,'门卫喷涂')
    m.rod((0,-.121,0),(0,.118,0),.107,'门卫铁灰',16)
    m.rod((0,-.129,0),(0,.123,0),.059,'拉丝亚银',16)
    for dx in (.072,.305):
        m.rod((dx,-.085,0),(dx,.084,0),.024,'拉丝亚银',8)
    m.box(length-.043,0,-.079,.099,.114,.167,'门区哑黑')
    o=m.finish(tag+' · 升降横杆',c,pa,.007,center=(0,0,0),prop={'部件':'车行横杆','校门':a.number,'来源':a.src,'可编辑':'沿局部 Y 轴负向旋转抬杆，原点为机械转轴。','杆长估计':length,'方向侧':s})
    o.location=Vector(pivot)-pa.location
    o.rotation_euler=(0,0,radians(F.a+(180 if s>0 else 0)))
    return o
def assemble(a):
    u=units[a.code];co,pa=unitgroup(u)
    c=subgroup(('GATE9',a.code),str(a.number)+'号门 │ 车行横杆与人行分流',co)
    F=a.frame;m=Mesh();t=Mesh()
    island(m,F,0,.79,-2.11,2.11)
    for side in (-1,1):
        F.cyl(m,0,side*2.099,.145,.091,.755,'门卫铁灰',12)
        for z in (.422,.708):F.cyl(m,0,side*2.099,z,.095,.114,'门区反光',12)
        F.cyl(m,0,side*2.099,.896,.107,.049,'拉丝亚银')
    base=str(a.number)+'号门'
    for s in (-1,1):
        tag=base+(' · 东' if s>0 else ' · 西')
        g=Mesh();p=Mesh();walk=Mesh();x=a.pole
        island(g,F,s*x,.927,-1.776,1.776)
        F.box(g,s*x,0,.146,.482,.503,1.077,'门卫喷涂')
        F.box(g,s*x,0,.211,.497,.521,.849,'门区反光')
        F.box(g,s*x,0,1.072,.537,.542,.243,'门卫铁灰')
        F.box(g,s*x,0,1.314,.463,.49,.064,'底座硅灰')
        for j in (-1,1):
            F.box(g,s*x,j*.261,.335,.384,.02,.618,'门卫喷涂')
            for k in range(5):
                F.box(g,s*x,j*.276,.445+k*.049,.28,.015,.017,'门卫铁灰')
            F.box(g,s*x,j*.262,.967,.361,.019,.067,'道闸白')
            F.cyl(g,s*x,j*1.53,.14,.091,.701,'门区哑黑',12)
            for z in (.365,.621):F.cyl(g,s*x,j*1.53,z,.095,.112,'门区反光',12)
        pivot(a,c,pa,F,s,x,tag)
        g.finish(tag+' · 横杆机箱及安全岛',c,pa,.014,prop={'部件':'车道机箱','校门':a.number,'方向侧':s,'来源':a.src})
        # 人行铺地在保护岛外缘与既有门卫之间。最大跨距不足时缩短两边固定栏。
        left=x+.485;right=a.clear-.017
        k0=(left+right)/2
        span={5:1.597,6:1.332,7:1.462,8:1.349}[a.number]
        half=span*a.model_lanes/2
        offsets=[k0-half+i*span for i in range(a.model_lanes+1)]
        if a.number in (6,7,8):
            F.box(walk,s*(left+right)/2,0,-.194,right-left,9.77,.221,'底座硅灰','stone2')
            for j in (-1,1):
                for n in range(1,6):
                    el=.026 if a.number==8 else .026-.147*n/5
                    F.box(walk,s*k0,j*(4.887+.16+.32*(n-1)),el-.232,right-left,.33,.231,'底座硅灰')
        else:F.box(walk,s*k0,0,-.039,right-left,9.77,.064,'底座硅灰','stone2')
        for j in range(15):F.box(walk,s*k0,.617*(j-7),.026,right-left,.013,.003,'mortar9')
        for j in range(1,11):F.box(walk,s*(left+j*(right-left)/11),0,.026,.012,9.767,.003,'mortar9')
        strip=half*2+.123
        for j in (-1,1):
            F.box(walk,s*k0,2.989*j,.029,strip,.311,.009,'门区止滑')
            count=round(strip/.13)
            for q in range(count):F.box(walk,s*(k0+(q+.5-count/2)*strip/count),2.989*j,.038,.051,.171,.012,'门区反光')
        for j,cx in enumerate(offsets):
            a0=s*cx
            cabinet(p,F,a0,j!=a.model_lanes)
            for n in (-1,1):
                separator(p,F,a0,n*1.022,n*2.591,j not in (0,a.model_lanes))
                if 0<=j+n<=a.model_lanes:
                    leaf=F.sub(a0+s*n*.145,0,.3,(82*s*n))
                    leaf.box(p,s*n*.256,0,0,.51,.027,.518,'transparent')
                    leaf.box(p,s*n*.256,0,.514,.505,.029,.022,'拉丝亚银')
        for l,r in [(left+.076,offsets[0]-.169),(offsets[-1]+.169,right-(.14 if a.number==5 else .227))]:
            if r-l<.105:continue
            fixed(p,F,s*l,s*r,0)
        if a.number==5:
            # J07_07 中有黄黑分隔。与岗亭、通道分件，横向位置为估计。
            guide=Mesh()
            for lateral in (offsets[0],offsets[-1]):
                q=s*lateral
                for yy in (-2.918,-4.591):
                    for side in (-1,1):
                        F.rod(guide,(q+side*.219,yy,.092),(q,yy,.937),.047,'门区反光',10)
                        F.rod(guide,(q+side*.171,yy,.275),(q+side*.125,yy,.454),.048,'门区哑黑',10)
                    F.box(guide,q,yy,.046,.59,.199,.059,'门区哑黑')
                for j in range(8):
                    for h0 in (.427,.939):
                        F.rod(guide,(q,-4.711+j*.239,h0),(q,-4.711+(j+1)*.239,h0),.042 if h0<.5 else .062,'门区反光' if j%2 else '门区哑黑',10)
            guide.finish(tag+' · 黄黑引导栏（旧影估放）',c,pa,prop={'依据':'J07_07 U18','说明':'以较早照片表示，实际位置、数量和是否保留需补拍。'})
        p.finish(tag+' · 人行闸与固定栏',c,pa,.005,prop={'校门':a.number,'方向侧':s,'部件':'人行通道','位置关系':'车杆和门卫之间','依据':a.src,'说明':'闸机形式、分隔、台数、通道宽度均为估计','车杆局部中心':x,'机柜中心绝对横距':k0,'岗房局部内边':a.clear,'通道中心':[(a1+a2)*.5 for a1,a2 in zip(offsets,offsets[1:])]})
        # 与门外相邻路面平顺接衔。石条出口侧增加足够纵深，盖住原校界下凹口。
        if a.number in (6,7,8):
            F.box(walk,s*k0,0,-.39,right-left,13.09,.226,'底座硅灰')
        walk.finish(tag+' · 铺地与止滑带',c,pa)
        if a.number!=5 and not (STAGE>=15 and a.number in (6,7)):frontage(t,F,s*a.clear,-.139 if a.number in (6,7) else -.204)
    m.finish(base+' · 中央短岛',c,pa,.012)
    if t.v:t.finish(base+' · 岗亭值守窗',c,pa,.013)
def install(sc):
    p=mat('拉丝亚银').node_tree.nodes.get('Principled BSDF')
    p.inputs['Metallic'].default_value=.69;p.inputs['Roughness'].default_value=.312
    for gate in GATES:assemble(gate)
    approaches()
def views(camera):
    for a in GATES:
        f=a.frame
        args=('G0'+str(a.number),str(a.number)+'号门车行与人行分流',f.pt(-a.facing*4,-a.facing*(22.41 if a.number==5 else 21.73),3.57),f.pt(0,0,3.01 if a.number==5 else 1.82))
        cam=camera(*args,lens={5:18.55,6:26.58,7:24.629,8:22.187}[a.number],size=(2380,1360),ref=a.src+' · 车杆、人行分隔、门卫。数量与现况待拍')
        cam['曝光补偿EV']=.28
    camera('G09','五号门从侧前检查人行通道',(3.357,-319.84,2.024),(9.326,-310.07,1.655),lens=28.1,size=(2260,1450),ref='P21_06 J07_07 U06 · 近景横杆与行人闸机位置')
    camera('G11','南门双塔与两翼弧廊',(8.94,-370.5,14.843),(-.61,-309.2,4.316),lens=19.181,size=(2704,1512),ref='U18 P21_05 P21_06 J07_07 · 最大门区')
    camera('G12','五号门前两侧通道俯视',(0,-350.881,29.617),(0,-310.41,2.409),ortho=55.37,size=(2368,1456),ref='U18 J07_07 I01 · 双塔和中央分流，通道数为估计')
    camera('G10','菊圃路两侧校门向北俯视',(1,409.5,99),(1,409.5,.01),ortho=111.96,size=(2340,1610),ref='M01 J03 U06 · 6 号门与 7 号门分列道路两边')
def notes(t):
    t.write('G05–G08 四个校门，G11–12 五号门全景，G09 细看横杆与人行通道，G10 复查南北区之间的门区。每支横杆为独立网格，原点设于转轴，沿本地 Y 负向旋转可抬杆。用户指认人行通道在横杆和门卫之间，设备型号、数量、左右侧细节和尺寸待拍。\n')

def approaches():
    """将重复的步行面换成连续的车行接驳与两侧铺面。校界线、核对曲线均保留。"""
    g=Mesh()
    for x,y,ang,ww,dd in [(2,414,-9.445,186,23),(23,795.7,-8.38,121,24)]:
        # 街外底板与校园有约 1.25 m 的示意高差，用街道带填平门外局部。
        g.box(x,y,4.239,ww,dd*2,1.298,'distant',ang,'distant')
    def surface(a,b,w,color,delta=0):
        # 横向通道保持同宽，端线按市政路方位接入。
        x1,y1,z1,aa=a;x2,y2,z2,ab=b
        c1=Frame(x1,y1,z1+delta,aa);c2=Frame(x2,y2,z2+delta,ab)
        p=[c1.pt(-w/2,0,0),c1.pt(w/2,0,0),c2.pt(w/2,0,0),c2.pt(-w/2,0,0)]
        if y1>y2:p=p[::-1]
        g.plane(p,color)
        for l,r in zip(p,p[1:]+p[:1]):
            g.quad(l,(l[0],l[1],5.487),(r[0],r[1],5.487),r,'底座硅灰')
    for a,b,w,sw in [
        ((2,397.943,5.702,0),(2,405.126,5.578,-9.46),11,24.95),
        ((2,425.688,5.704,0),(2,423.067,5.577,-9.46),11,25.83),
        ((23.838,782.455,5.704,-8.64),(24.33,785.065,5.573,-8.38),16,32.6)]:
        surface(a,b,sw,'walk',-.024)
        surface(a,b,w,'asphalt')
    # 顶面高度比现有草坪微低。步行带沿校门的行进方向延长至街沿。
    for gate in GATES[1:]:
        f=gate.frame
        for s in (-1,1):
            x1=gate.pole+.496;x2=gate.clear-.012
            length={6:8.411,7:5.606,8:9.361}[gate.number]
            dh=.0 if gate.number!=8 else .216
            g.prism([f.xy(a,b)for a,b in ((s*x1,-5.12*gate.facing),(s*x2,-5.12*gate.facing),(s*x2,-gate.facing*(5.12+length)),(s*x1,-gate.facing*(5.12+length)))],
                5.46,.094+dh*.038,'底座硅灰','walk')
        if STAGE>=15 and gate.number in (6,7):continue
        # 人行口两侧保留低矮的种植边缘，沿原有门卫尺度收口。
        for s in (-1,1):
            for j in range(4):
                f.box(g,s*(gate.clear+3+j*4),-5.561*gate.facing,-.269,3.846,1.723,.209,'底座硅灰')
                f.box(g,s*(gate.clear+3+j*4),-5.561*gate.facing,-.064,3.685,1.544,.438,'hedge')
    g.finish('门区 │ 菊圃路与枫林西大街接驳',group('R0','04 设施与标线'),prop={'依据':'M01 I01 J03 U06','说明':'模型内消除断面。铺装、竖向和绿化估计。'})
