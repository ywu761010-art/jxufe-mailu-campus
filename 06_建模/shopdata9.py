"""门头记录。排列按人站在街心、正对所看店铺时从左到右。
格号是模型定位，非店号。文字只转录可读部分。大牌高度不表示商铺所在楼层。
每条的起格、格数及立面宽度均估计。遇到新照片可在这里更换一项。
"""
from collections import namedtuple
Mark=namedtuple('Mark','text panel ink src status note accent')
def mark(text='',panel='graphite',ink='chalk',src='',status='待拍',note='',accent=''):
    return Mark(text,panel,ink,src,status,note,accent)
def observed(t,p,i,src,note='',accent=''):
    return mark(t,p,i,src,'照片可读',note,accent)
def old(t,p,i,src,note='',accent=''):
    return mark(t,p,i,src,'旧照可读',note or '2024 年同排关系，现名与落格待核',accent)
def part(t,p,i,src,note='',accent=''):
    return mark(t,p,i,src,'局部可读',note,accent)
def color(p,src,note='只留色带，字号及店名待拍'):
    return mark('',p,'chalk',src,'仅见色带',note)
W={}
def add(side,level,first,num,data):
    assert 0<=first and first+num<=(9 if side in 'EF' else 8)
    assert not any((side,level,j) in W for j in range(first,first+num))
    W[side,level,first]=(num,data)
    for j in range(first+1,first+num): W[side,level,j]=None

# 靠新民广场、向西到中桥。C 是南排，面对店铺时左边为东。D 是北排。
add('C',1,0,1,observed('COTTI COFFEE','ebony','chalk','Z02_13 Z10_06 C10_06 P24_17','库迪转角，同一商铺也朝钟楼开窗'))
add('C',1,1,1,part('昌洪中式','clay','chalk','Z02_13','可见“昌洪中式糕…”一段，末尾与改名情况待补拍'))
add('C',2,0,1,color('clay','Z02_13','高处橙红字带像宣传语，未当作营业店名'))
add('C',1,5,3,observed('麦当劳','ebony','chalk','C10_06 Z10_06 M03_05 P24_16 P24_32 U05','2024 年墙布为施工期，仅定位。2026 年照片与使用者确认方向。跨格与起点估计。','arches'))
add('D',1,0,1,old('开胃泡菜','ivory','red','P24_16','上行入口右手，老照片可读，是否仍营业待核'))
add('D',1,1,1,part('零食','red','chalk','P24_26','只读到品类，牌首在照片外'))
add('D',1,2,1,old('益禾堂','pine','chalk','P24_26','','dot'))
add('D',1,3,1,old('张亮麻辣烫','black','chalk','P24_26','','stamp'))
add('D',1,4,1,old('昌盛大药房','ivory','pine','P24_26','','pharmacy'))
add('D',1,5,1,old('瓜果萌','lime','chalk','P24_26','','dot'))
add('D',1,7,1,color('wine','P24_26','只见金色笔画和红底，无法确认全名'))
add('D',1,6,1,observed('水果先生','ivory','pine','Z02_13','从街内向钟楼看，在桥左。铺宽及是否延伸到转角未知','apple'))
add('D',2,0,2,part('韩式料理','lemon','coffee','P24_16 P24_26','旧照品类。黄色牌与下方开胃泡菜相对照，可能有前缀'))
add('D',2,2,2,old('大嘴砂锅鸡','blush','coffee','P24_26','连跨两格，落格估算','seal'))
add('D',2,4,1,old('过桥米线','red','chalk','P24_26','','dot'))
add('D',2,5,1,old('衢州鸭头','scarlet','chalk','P24_26','','dot'))
add('D',2,6,1,part('港式','scarlet','chalk','P24_26','只保留确定的两字，右部被裁切。左侧蓝底小字待补拍','badge'))
# 过中桥后，使用者确认左边为天猫和菜鸟、顺丰。P24_29 为正面标尺。
add('E',1,0,6,old('天猫校园 | 财大麦庐店','whitebox','charcoal','P24_29 P24_30 P24_15 U05','长白底跨多家门宽，右端为红色小字。按相对关系估计宽度','tmall'))
add('E',1,6,2,old('果然心动','lime','chalk','P24_15 P24_29','照片用心形符号代替心字，模型同样处理','heart'))
add('E',2,0,2,old('菜鸟驿站','cainiao','navy','P24_14 P24_15 P24_29 U05','双块蓝底白牌，使用者确认在天猫楼上','cainiao'))
add('E',2,2,1,old('邻里驿站','whitebox','navy','P24_14 P24_29','红蓝配色与蓝白牌相邻','neighbour'))
add('E',2,3,2,mark('','blush','coffee','P24_29','仅见图形','邻里与顺丰之间。照片可辨蜂形标志和橙色侧块，店名小字不补写，待正拍。','honey'))
add('E',2,5,1,old('顺丰','sf','chalk','P24_15 P24_29 U05','黑底 SF 圆标和学校快递服务中心字样，中心全称小字模糊','sf'))
add('E',2,6,1,old('圆通 韵达1号店','red','chalk','P24_15 P24_29','红底白字，底部黄色小字略','parcel'))
add('E',2,7,1,part('妈妈驿站','ivory','charcoal','P24_29','右缘有裁切，名称按可见字形辨读，待本次正拍复核','redbox'))
add('F',1,0,1,old('面夫子','pine','chalk','P24_22 P24_27','夜景右邻与麦香馅饼相接，结合西端开口定向。','dot'))
add('F',1,1,1,old('西安名吃  麦香馅饼','whitebox','wine','P24_27 P24_15'))
add('F',1,2,1,old('沙县小吃','sun','red','P24_27 P24_15','','shaxian'))
add('F',1,3,1,old('闽南轻食','whitebox','wine','P24_27 P24_15','','seal'))
add('F',1,4,1,color('ebony','P24_27','2024 年画面中招牌深色、无可读名称'))
add('F',2,1,1,part('新式热卤自选','mist','chalk','P24_27','品类可见，店名未见全貌'))
add('F',2,2,3,old('爱辣啵啵鱼','scarlet','chalk','P24_27 P24_15','横跨数格的红牌，店名与英文分开','bobo'))
add('F',2,5,1,part('舌尖大','rose','chalk','P24_27 P24_15','只读到左侧部分，右端牌面缺照'))

# 东段。A、B 置于东侧街口。二楼没有外廊。转角上下两块牌与商铺的楼层不能直接画等号。
BEND={
 'B-CROWN':observed('致远台球俱乐部','burgundy','chalk','Z11_02 E83_03 E81_08','内街端墙最高一条，门面入口与营业楼层仍待核','pool'),
 'B-COFFEE':observed('luckin coffee | 瑞幸咖啡','burgundy','chalk','Z11_02 E83_03 E81_08','横排中英文与竖向转角字，位置据相同拱形山墙'),
 'B-SPICE':part('麻辣串','tangerine','chalk','Z11_02 E81_08','橙底，前缀和定价不全'),
 'B-BIG':mark('','graphite','chalk','Z25_05 Z11_02 C10_08 E83_02 E81_08','仅见色带','11 月照片见上方深底、红色圆标和浅字，下面有蓝白标记。4 月照片的浅色带偏下，暂区分为两层。旧照塔斯汀字样清楚，当前完整牌文和营业位置仍须正面近照。','upperband'),
 'B-FRONT':part('麻辣烫','clay','chalk','Z11_02 C10_08','保留能辨认的品类，邻铺边界估计'),
 'A-BIG':observed('惠民校园超市','amber','red','Z11_02 E83_03 Z02_13','超市大横牌，红色立体字与黄底纵框','super'),
 'A-SIDE':observed('惠民','amber','red','E83_02 Z11_02','侧转角同一店的牌面，完整内容未核'),
 'A-FRONT':part('日用百货   休闲食品','ivory','red','Z11_02 Z09_06','门上分类条，顶部店名同一商铺'),
 'B-1':color('graphite','Z11_02'),
 'B-2':color('pine','Z11_02'),
 'B-3':color('scarlet','Z11_02'),
 'B-4':color('wine','Z11_02'),
 'B-5':color('scarlet','Z11_02'),
 'B-6':color('rose','Z11_02'),
 'B-7':color('lemon','Z11_02'),
 'B-BLADE':part('正新鸡排','wine','chalk','Z11_02','深处竖招能见四字，位置采用透视估算，须近照确认','blade'),
 'C-FRONT':observed('COTTI COFFEE','ebony','chalk','Z26_08 Z02_13 C10_06 Z10_06 E83_04 P24_17','转角与 C-1-01 为同一店，不计为两家'),
 'C-UP':observed('麦当劳','scarlet','chalk','Z25_03 C10_06 Z10_06 E83_04','弧廊之后的红色导向横牌，不代表另开一店','arches'),
 'D-FRONT':observed('明旭眼镜','mist','chalk','C10_06 E83_04 E83_05','镜字被立柱遮掉一部分，结合相邻竖牌判断'),
 'D-HIGH':color('greenbox','C10_06','门上方浅绿色宣传带，价格和广告文字随时间变化，略')
}
# 不能和具体格号一一对应的特写。保留名称，避免捏造定位。
LOOSE=[
 ('古茗','P24_18','黑底灯箱，未见相邻牌或远处定位物'),
 ('洪都大拇指','P24_19','白底红字，原照只见本店'),
 ('老成都冒烤鸭','P24_23','红底白字，邻铺不全'),
 ('小木屋烧烤','P24_24','黄底白字，右侧无定位参照'),
 ('浩师傅螺蛳粉','P24_25','绿底橙边，可见财大麦庐店，具体铺位未知'),
 ('紫燕百味鸡','M03','2026 年校方招生介绍提及，楼层、门牌和招牌颜色待拍'),
 ('曹氏鸭脖','M03','2026 年校方招生介绍提及，不能与老照片的衢州鸭头混作一店'),
 ('塔斯汀 中国汉堡','E83_02 E81_08 Z11_02 Z25_05 M03','B 翼旧高牌能读。11 月远照轮廓相似而文字太小，下部广告有变，需确认高牌现文和商铺实际入口'),
 ('手机快修','E83_02 E81_08 Z11_02','B 翼旧广告，是否仍在及对应入口待核')]
