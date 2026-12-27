"""v04 校核后对 v01 白模的定点修订。未在历史文件内覆盖旧场景。"""
import plan
from plan import *
def apply():
    if 'S5.04' in units:return
    def ref(k,src,note=''):
        u=units[k];u.sources+=' '+src
        if note:u.note=note
        return u
    def reshape(k,title,*p):
        b=next(b for b in units[k].blocks if b.name==title)
        pars=list(b.ab);pars[:len(p)]=p;b.ab=tuple(pars)
        b.poly=rect(*b.ab) if len(b.ab)==5 else ring(*b.ab)
    ref('S1.02','H01_01 M03_01');ref('S1.01','M03_01')
    for k in ('S2.01','S3.01'):ref(k,'M03_02 L01')
    # H01_01 与 I01 见北屋、窄翼、双挑棚与通透的中央廊厅。
    u=ref('S4.01','M03_02 H01_01 L02','北部四层楼体和两侧窄廊，屋面及入口按航拍和门头照片调整。A20 可能仅计功能房，走道、雨棚与礼堂前场的分界未核。')
    u.blocks=[]
    u.b('北楼',-124,86.4,47.8,17.9,16.45,4,0,'college')
    for s in [-1,1]:
        u.b(('西' if s<0 else '东')+'侧外廊',-124+s*21.46,56.1,4.86,44.8,14.72,4,0,'opengallery','ivory','metalBlue')
    u.b('院内采光棚',-124,62.15,14.16,30.5,.61,0,0,'dayroof','glass3','glass3',12.1)
    u.b('南过厅',-124,38.5,40.85,7.3,10.61,2,0,'passhall','limestone','stone2')
    u=ref('S4.02','H01_01 M03_04','红色高低双坡、蓝边、椭圆采光孔。前厅和大活共享廊下空间，屋顶下柱位、门窗及后场估计。')
    u.blocks=[]
    u.b('架空前场与开孔顶棚',-124,15.1,47.46,39.2,1.38,0,0,'oculus','ivory','roofDark',11.97)
    u.b('门厅',-124,2.81,45.73,15.8,10.96,2,0,'foyer','stone2','roof')
    u.b('观众厅',-124,-42,48,71.2,17.1,2,0,'auditorium','ivory','metalBlue')
    u=ref('S4.03','H01_01 H01_09 M03_04','三段屋盖，檐口和拱顶按体育场看台旁侧照近似。M03 写三层，A20 含地下车库，室内和地下未做。')
    u.floors='校方简介三层，分跨通高未核'
    ref('S4.04','H01_09 H02 M03_04')
    # 西学院：避开把高屋盖全部当作连续楼板。近圆的环梁和蓝顶演艺厅分别建。
    u=ref('S2.02','H01_01 H01_02 H01_03 M03_01 L01','院落内退、湖边双圆端和屋顶挑架参照航拍和湖岸照片。廊深、外挑、计容层数待核。')
    reshape('S2.02','南楼',-266,-209.7,79.4,17.3)
    reshape('S2.02','西楼',-294.6,-184.46,18.04,33.72)
    reshape('S2.02','北楼',-275.22,-160.78,47.84,14.42)
    reshape('S2.02','圆头',-226.3,-209.7,.05,8.64)
    reshape('S2.02','北圆头',-251.3,-160.78,.05,7.18)
    ref('S2.03','H01_01 L01','内圈和蓝盖厅重新分件，圆庭北、东侧开敞，环带补细梁。舞蹈房与舞台未做室内。')
    reshape('S2.03','西翼',-272.6,-45.5,37,27.5)
    reshape('S2.03','北翼',-231.8,-20.85,77.1,18.7)
    reshape('S2.03','南翼',-229.25,-96.5,54.8,18.7)
    reshape('S2.03','演艺厅',-269.18,-81.85,27.6,45.67)
    reshape('S2.03','环廊',-237,-57,51,55.5,-56,47)
    reshape('S2.03','艺术学院门厅',-187.9,-55.6,10.5,14)
    u=units['S2.03']
    u.b('南翼过厅',-255.29,-93.45,8.03,21.01,13.6,3,0,'glasshall','wall')
    u.b('西北连接厅',-261.25,-31.24,14.3,7.8,18.93,5,0,'glasshall')
    ref('S3.02','L01')
    ref('S3.03','L01','群庐院落抬至二级台地，连接法庭处用台阶过渡，法庭另列。')
    # 钟塔两侧，旧校图 E/F 为靠第一食堂的两翼。P24 报道改造 A–D，具体边界不套给 E/F。
    u=ref('S7.01','P24 M03_01 M03_05 L01','钟楼实景与 2023 更新后的双层街巷。校图西段标 E/F，靠钟楼为 C/D。连桥、扶梯、店面与当期实际营业状态均为推定。')
    u.floors='两层及约 17.6 m 钟塔'
    for i,b in enumerate(u.blocks):
        if b.form!='shop':continue
        x,y,w,d,a=b.ab
        b.name=('F' if y>298 else 'E')+' 段' if x<-96 else ('D' if y>298 else 'C')+' 段'
        b.ab=((-124.87 if x<-96 else -68.5), (312.29 if y>298 else 284.54), (52.93 if x<-96 else 50.53),13.66,0)
        b.poly=rect(*b.ab)
    u=ref('S7.02','P24 M03_05','钟楼东部 A、B 段，据校图与影像定位。立面按双层改造实景同类外推。')
    u.floors='2层'
    for i,b in enumerate(u.blocks):b.name=('A' if i==0 else 'B')+' 段'
    for k in ('S5.11','S5.12','S5.13','S5.14','S5.15','S6.01','S6.02','S6.03','S5.03','S6.04'):
        ref(k,'M03 L01')
    ref('N1.01','M03_02 H01_01','按 P21_15 校正西侧低格栅体、突出玻璃梯塔、墙面和银杏列。后翼间距和层数估算。')
    b=units['N1.01'].blocks[2];b.h=13.24;b.n=3
    for k in ('N4.05','N4.06','N4.09','N4.10'):ref(k,'N11')
    ref('N4.01','N12')
    # 两处校图微小轮廓，保留中性名称。不得与文字材料里的水电楼直接划等号。
    u=unit('S5.04','一食堂西侧窄附房','补绘','约1至2层','A20','校图和屋面影像都有窄条。可能是后勤附房，未证实为水电楼。暂取双层体量，编号与功能未定。')
    u.b('长条附房',-274,300.3,7.52,39.4,6.47,2,-.5,'utility','stone2','roofDark')
    u=unit('S7.04','林地西南小型构筑物','补绘','约1层','U01','M01 林地西南有无名小矩形，树冠遮挡，按单层灰色棚亭占位，名称、用途、高度与现状均待核。U01 只说明水塔。')
    u.b('无名棚亭',-152.5,146.35,6.25,11.41,3.41,1,0,'pergola2','stone','roofDark')
    # 追加宅间支线入口，旧中心线水平方向保留。
    route('商街南坡踏步',[(-.41,250),(-.41,253.283),(-.606,271.504)],7.45,'path',1171556637)
    # 场地和看台间的穿行路径
    route('田径场北侧接驳',[(162,301),(173,308.7),(274,308.7),(281,311)],3.6,'path','M01 I01 估绘')
    roads.pop('南看台通道',None)
    pts,w,kind,source=roads['西湖路']
    pts=[(-239 if x==-241 else x,y) for x,y in pts]
    roads['西湖路']=(pts,5.98,kind,source)
    # 圈路 1171556671 实有双排步行带。西端及三条接驳据底图，复核 I01 林荫色带。
    route('三教南路',pt(1171556671),4.65,'path',1171556671)
    for i,k,w in [(1171556672,'三教南园中径',3.61),(1171556673,'三教南园东口',4.43),(1171556675,'北区四八栋花坛东口',3.73)]:
        osroad(i,k,w,'path')
    # 备用屋盖为架空，允许人行通道从其下方正常穿过。
def finish5():
    apply()
    for k in ['S7.11','S7.12','S7.13','S7.14']:
        if 'H01_01' not in units[k].sources:units[k].sources+=' H01_01'
    units['N1.03'].sources='M01 I01 OSM L01 M03'
    units['N1.03'].note='扇弧形主体和后部凸出处按校图及影像。未用餐食照推断外立面，门窗、檐口、层数估算。'
    units['S5.03'].sources='M01 I01 L01 M03 OSM'
    units['S5.03'].note='校图定位，L01 支持东侧广场，入口、挑棚、标识、屋面与层数估计。'
    units['S5.03'].floors='估3层'
    units['S6.04'].sources='M01 I01 L01 P20_09 M03 OSM'
    units['S6.04'].floors='估3层'
    units['S6.04'].note='P20_09 可见入口幕墙、楣梁、八扇高窗及侧向题名。其余开窗、檐高与内部层级估计。'
    for key,u in units.items():
        if key.startswith('S5.1'):
            u.sources='M01 I01 A20 M03_03 L01 OSM'
            u.note='M03_03 标注静庐，采用粉墙、白色梯塔与蓝色挑檐。A、B 按清单七层，余栋六层。照片未标栋号，楼梯塔数量与连厅待核。'
            if key in ['S5.11','S5.12']:u.note+=' A20 描述 42 个创业店面，分摊数 24、18 仅估计。'
        if key in ['S6.01','S6.02','S6.03']:
            u.sources='M01 I01 A20 L01 P20_10 P21_23 P21_24 M03_03 OSM'
            u.note='按 A20 三栋七层两院，负一架空层仅提示。P21_24 可辨和庐篱字与五列六排端窗，据水塔视线将照片归于南庭。立面分色、北庭与东端外推。'
            for b in u.blocks:
                if b.form=='heDorm':b.h=21.35
                elif b.form=='bridge':
                    b.h=21.35
                    if b.ab[0]<40:b.name='西端窗墙与过厅';b.form='hewall';b.h=20.8;b.n=6
    lib=units['S1.02']
    lib.sources='M01 I01 A20 P21_18 P21_19 G34 P22_16 P20_05 H01_01 C08_01 C08_02 C11_09'
    lib.note='中心高楼、双门架、两弧翼。南面按照片，v05 按 M01、I01、P21_18 与 OSM 修正翼端。北面双塔、格栅与入口取自 C11_09 推断，进深、现况、翼后体量和檐高待核，未做室内。'
    if not any(b.form=='rear' for b in lib.blocks):
        for s in (-1,1):lib.b(('东' if s==1 else '西')+'北塔',s*15.95,100.8,14.4,10.2,38.7,10,f='rear',col='slate')
    for b in lib.blocks[1:]:
        s=1 if b.name[0]=='东' else -1
        if b.form=='wing':
            a,e=(47.1,78.1) if s==1 else (101.9,132.9)
            b.ab=(0,-8,75,103,a,e)
            b.poly=ring(*b.ab)
        elif '端塔' in b.name:
            x,y=polar(0,-8,88.2,46.4)
            b.ab=(s*x,y,8.6,25.6,-43.6*s)
            b.poly=rect(*b.ab)
        elif '楼梯' in b.name:
            b.ab=(s*43.4,82.48,10.2,9,-27*s);b.poly=rect(*b.ab)
    units['S3.02'].sources='M01 A20 P20_13 P22_28 P21_16 I01 OSM'
    units['S3.02'].note='北直南弧、内院朝西开口。临湖玻璃圆厅、小窗及竖肋按 P22_28、P21_16 估计。内庭铺地、圆池与景观、弧翼开间未实测。'
    units['S3.03'].sources='M01 A20 P20_12 P22_27 P21_16 I01 OSM'
    units['S3.03'].note='围合庭院，白色外廊、金属栏杆、棕榈树池与景石参考 P22_27。侧向连体、庭院净宽与楼梯位置推断。'
    units['S7.04'].sources='M01 I01'
    units['S7.01'].sources='M01 I01 P21_10 P21_11 P20_06 P20_08 P24 M03_05 L01 C09 C10 C11 C12'
    units['S7.01'].floors='商铺2层，钟塔含尖顶约14.1 m'
    for b in units['S7.01'].blocks:
        if b.form=='turret':
            b.ab=(-43.,b.ab[1],8.,6.38,0);b.poly=rect(*b.ab)
        if b.form=='clock':
            b.ab=(-16,298.5,3.71,3.71,0);b.poly=rect(*b.ab);b.h=14.08
    units['S7.01'].note='钟楼在西，生肖雕塑在东。按较早照片重建钟楼弧廊、铺砖、水池和盆花。商街按 2023 改造后双层街巷，商铺招牌仅示意。'
    units['N1.01'].sources='M01 I01 A20 P21_15 P22_23 G31 G32 M03_02 OSM'
    units['S7.03'].note='约在六号门东侧，校图有位置。层级、建筑用途是否变化、外门及院前绿化待核。'
def run_export():
    import sys
    if '5' in sys.argv:finish5()
    else:apply()
    export()
if __name__=='__main__':run_export()
