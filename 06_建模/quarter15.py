"""沿 6/7 号门进北区。F 编号与原附件的顺序相同。"""
from fieldtools15 import *
REPLACE={'S7.06','N2.07G'}
axis=Frame(2.022,541.30,5.55,-9.888)
import redway15
lane=Frame(2,490,5.55,-10.345).sub(0,redway15.delta)
def prepare():
    update('S7.06',15,'F115 F116 F117 F118 U21 M01_05 I01 U18',
           '南区北门，灰石侧带、浅米平顶、金属围栏和菊圃路方向衔接',
           '门两侧受遮挡，按可见白墙、灰棚和旧轮廓估计。石墙校名和具体柱跨待核','D21 D22 D50','现场内外两向')
    update('N2.07G',15,'F115 F116 F119 F120 F121 U21 M01_06 I01 U18',
           '七号门西侧米色校名墙、浅色通廊，东侧圆柱和外挑平檐，跨街对着六号门',
           '退距、室内和背面不详，门前路缘及铺地范围估计','D23 D24 D25 D50 D54','石墙有路名近照')
    for n in (1,2,3,4,7,8):
        k=f'N2.{n:02d}'
        near={
          1:('F129 F130 F131 F132 F133 F135 F138 TB48_08','六层、横条通风格、成组反窗与帘。南面白色门框左六道贯穿竖缝、右两组玻璃门，近东端的小雨棚和门牌','西端、楼梯与背面分格，门廊深度与竖缝实宽','D34 D36 D37 D38 D39 D40 D43 D46','一栋有可辨门牌'),
          2:('F131 F132 F134 F135 F136 F138 TB48_08','与一栋间的西端门、悬挑小雨棚、灰砖条，六层窗格和后面绿地；南侧大门类比一栋','南面主入口未拍全，开间、后窗、竖缝宽度依同组估算','D38 D41 D42 D43 D44 D48','二栋有端部门牌，南门廊借用同型'),
        }
        src,obs,lim,views,grade=near.get(n,('F123 F124 F125 F126 F127 F128 M01_06',
            '六层白楼，灰砖裙脚、双列深色竖带、错进山墙和端部窄窗，东面保留较早资料',
            '拍摄路线推定为3/7栋之间，曾凭记忆指为3/5栋，远处楼号难辨。西端形制同组推绘，门距、窗格和屋面估计',
            'D29 D30 D31 D32 D33 D35 D49 D53',('西端现场，楼号推定'if n in (3,7)else'邻楼西面类比')))
        update(k,15,src+' U21',obs,lim,views,grade,home=True)
    spot('R39','N2','北区南大道',(2,506.805),5.55,'F122 U09 U21 C08 P21_15 M01_06',
         '沿七号门至北区环岛两排行道树，白色树脚、石板与旗灯，另设银杏冬枝层',
         '树种和区段由使用者说明。现场序列暂以 F122 对照。终点按校图问鼎广场，树数、季节色、灯距未实测',
         'D26 D27 D28 D51 D54 P34 P35 P36 P37',15,'现场确认落叶，冬秋位点配对')
    spot('R44','N2','北区东西路',axis.xy(77,0),5.55,'I01 F126 F127 F128 F129 F130 F131 F133 U21',
         '一、三栋间汽车和两轮车分停两侧，一、二栋间单独灰铺通道，住宅门前灰石路接车道',
         '停车段按行进方向及照片复原，位置数量示意。楼前宽度、台阶侧向接缝和支路终点估计',
         'D33 D34 D35 D36 D37 D38 D40 D41 D49',15,'两种停车和相邻支路按现场区分')
    spot('R47','N2','北宿舍中路',lane.xy(74,0),5.55,'F123 F124 F125 F126 U21 I01 M01_06',
         '红砖小路偏北排，参照影像和两侧山墙把西口沿法线向北调约 10.7 米。入口三石球，分支灰石路与草地踏石，左右连接原白楼组团',
         '与3和7栋的对应关系暂定，原回忆3或5栋不确定。门前通路宽度及两排树位置外推',
         'D29 D30 D31 D32 D52 D53',15,'近景与路线配准，门牌仍待确认')
    spot('R46','N2','三教南路',axis.xy(88,48),5.55,'F132 F133 F134 F135 F136 F138 U21 I01',
         '一二栋后灰红拼砖路、红色横条和方框、转角及连续球灌木，与中径相接',
         '沿原有道路点位铺设。方框数、砖长、支路接点及球灌木间距近似','D40 D42 D43 D44 D46 D48',15,'现场对向序列')
    spot('R60','N2','三教南园中径',axis.xy(85.7,58.48),5.55,'F134 F136 F137 F138 U21 I01',
         '老子刻名深色梯座、长袍持手像、矮绿篱和黑色锥头灯，保留南北通路',
         '按两侧楼层判断像暂朝东，横向位置、背部褶皱和指形估计。题名下小字未辨，不补写','D44 D45 D46 D47 D48',15,'正面与回看两向，位置估测')
def build(u):
    import gates15
    gates15.run(u)
def planting(trees):
    # 只清退落在新增通道、雕塑和门前的旧示意点，保留已有路缘树列。
    for r in list(trees.plantlog):
        zone,kind,x,y,h,name=r
        if not (6<x<182 and 423<y<604) or name.startswith('R39'):continue
        u,v=local(axis,x,y)
        a,b=local(lane,x,y)
        if 12<u<146 and abs(v+7)<1.52:
            # 车道向南的一排树已落叶，保留旧树的落点，枝干与主路树种分开。
            obj=bpy.data.objects[name]
            obj['夏冬区别']='F128 南侧已落叶，树种未辨'
            r[1]='落叶乔木'
            slide(r,*axis.xy(u,-5.962))
            continue
        if 12<u<144 and abs(v-7)<1.53 and not(53.3<u<79.41 or 122.8<u<140.6):
            obj=bpy.data.objects[name];obj.scale.x*=.809;obj.scale.y*=.809
            slide(r,*axis.xy(u,5.719))
            continue
        if 42<u<139 and 51<v<67.5:
            if u<50 and v<55:slide(r,*axis.xy(45,61));continue
            if 57<u<62 and v>61:slide(r,*axis.xy(51,63));continue
            if 115<u<120:slide(r,*axis.xy(115,61));continue
            if 129<u<136:slide(r,*axis.xy(130,63));continue
        elif 10<u<145 and -1<v<44.9:
            if not (53.3<u<79.41 or 122.8<u<140.6 or v>40 and u>40):continue
        elif 14<u<145 and -66<v<-33:
            if abs(b)<3.67 or 75.36<u<84.016 or (any(abs(u-t)<3.82 for t in (46.83,112.83)) and v>-53) or (any(abs(u-t)<3.83 for t in (55.48,115.3))and v<-48):pass
            else:continue
        else:continue
        trees.plantlog.remove(r)
        bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
    for gi,(x,y) in enumerate(((-20.1,438.47),(-12.184,437.53),(-22.397,442.914),(16.51,438.714),(-17.788,393.338),(13.09,394.191))):
        trees.plant('N2' if y>401 else 'S7',x,y,9.143+gi%3*.602,'香樟',aspect=1.097)
    for u,v in [(51.112,11.3),(82.49,10),(119,11),(112,10)]:
        trees.plant('N2',*axis.xy(u,v),7.38,'香樟',aspect=.853)
def finish(sc):
    import lanes15,sage15
    fontcache.clear()
    lanes15.run(axis,lane)
    sage15.run(stage.newgroups['R60'],axis)
    releasefonts();fontcache.clear()
    sc['15 北区实景']='D21–25 两门 / D26 与 D27 冬秋 / D29–33 红砖小路 / D34–41 一、二栋与分列停车 / D42–48 楼后和老子像 / D49–54 关系图。'
