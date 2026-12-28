"""12 月 28 日现场。从街心正视一排时按从左到右分段，宽度为相邻关系约束下估配的米数。
编号随模型排布，独立于营业店号。没有通过看清的牌面不套用旧招牌。
"""
from shopdata9 import mark
from collections import OrderedDict
ROWS=OrderedDict()
CUES={}
def panel(text,ground,ink,refs,kind='实景可读',note='',accent=''):
    src=' '.join('F'+v.zfill(3) if v.isdigit() else v for v in refs.split())
    return mark(text,ground,ink,src,kind,note or '正面可见主要字样。板宽、字号和落点估计。',accent)
def read(text,g,i,refs,accent='',note=''):return panel(text,g,i,refs,'实景可读',note,accent)
def some(text,g,i,refs,note,accent=''):return panel(text,g,i,refs,'部分可读',note,accent)
def empty(g,refs,note):return panel('',g,'chalk',refs,'仅留底板',note)
def line(side,n,entries):
    ROWS[side,n]=entries
    for serial,(w,m) in enumerate(entries,1):CUES[f'{side}-{n}-{serial:02}']=m

# 从钟楼向西往一食堂，左南右北。先经过 C/D，再过中桥接 E/F。
line('C',1,[
 (5.4,read('COTTI COFFEE','ebony','chalk','10 11 7',note='与朝钟楼的同名铺面相连。')),
 (4.88,empty('rust14','10 12','橙色格条门面，大字被裁。删除从旧图推用的名称。')),
 (5.72,empty('timber14','12 10','可见拆字后的深色底板。不能由此判断营业状态。')),
 (4.81,read('一鸣真鲜奶吧','apricot14','chalk','12','drop')),
 (4.37,read('深井烧鹅','scarlet','chalk','12 13')),
 (8.79,read('零食很忙','lemon14','charcoal','13 27','busy')),
 (4.39,read('中国移动','navy','chalk','13 27','mobile')),
 (4.19,read('古茗','black','chalk','27 13','tea')),
 (7.98,read('麦当劳','ebony','chalk','16 27 U05','arches14','扶梯左侧一楼。与桥头红牌和端部 M 导向分开。'))])
line('C',2,[
 (4.99,read('选择  成就未来','rose14','chalk','10 28',note='上沿宣传语，非独立商铺。')),
 (12.85,read('高顿','whitebox','charcoal','12 27 28','class14')),
 (13.61,some('ACCA  CFA  CPA  FRM  CMA  ESG','rose14','chalk','12 13 28','高顿同侧培训课程带，截取可辨缩写。')),
 (4.89,some('二手机','ivory','charcoal','13 27','单字和前缀不稳，仅留能读部分。')),
 (5.62,read('JUHENGDE','mist','charcoal','13 27')),
 (8.57,read('HUAWEI','champagne14','chalk','27 13 10',note='朝街廊的二层字排，与桥上华为授权服务中心广告交叉印证。'))])
line('D',1,[
 (4.82,empty('red','15 14','中桥侧红底牌，远处角度斜，未补全。')),
 (4.99,read('鲜意仕牛肉饭  烤鸭腿饭','scarlet','chalk','15','dot')),
 (4.3,empty('oxideblank','14 15','橘红店招局部，未把旧图上的名称移入。')),
 (4.72,some('益禾堂','pine','chalk','14 P24_26','主体部分过曝，结合旧照的同排相邻关系。','dot')),
 (6.39,read('张亮麻辣烫','ebony','chalk','14 11','stamp')),
 (4.58,empty('lime','11 14','黄绿色底板和圆形图案，字样过曝。')),
 (5.19,some('炸串','red','chalk','11','仅转录可辨品类，首字不确定。')),
 (4.65,read('曹氏鸭脖','wine','chalk','11','seal')),
 (5.69,some('水果','whitebox','pine','11 10','桥底只露部分绿色框和大字，未将旧照“水果先生”全名作为现状。','apple')),
 (5.2,read('明旭眼镜','ivory','charcoal','10 11',note='明旭眼镜的侧向铺面。广告人物不入模。'))])
line('D',2,[
 (7.92,empty('red','26 15','中桥旁连续红底无清楚店名。')),
 (6.21,empty('red','26 14','柜窗上侧大红底，按柱列分缝。')),
 (9.69,read('重庆特色干锅','red','chalk','26 14','seal')),
 (5.44,read('陈记小炒','ivory','red','29 26')),
 (5.71,read('衢州鸭头','scarlet','chalk','29 26 P24_26','dot')),
 (5.52,empty('scarlet','26 29','钟楼方向远端，字样不清。')),
 (4.62,empty('burgundy','29','背光门楣，未使用旧店名。')),
 (5.42,read('3M造型','whitebox','charcoal','10 29',note='钟楼端角牌可读，沿街进深估计。'))])
line('E',1,[
 (5.73,read('武汉黑鸭煲  砂锅煲','wine','chalk','17','seal')),
 (4.58,read('锦程手机电脑维修中心','whitebox','red','17')),
 (4.89,some('南昌壹维积家超市','green14','red','17 33','门口短牌。用西口桥下大字交叉读出中段。')),
 (24.24,read('南昌壹维积家超市  麦庐店','green14','red','17 20 30 31 33','market14','绿色长牌与桥面同名。使用者指的天猫原侧方位保留，无法由照片确认两店经营关系。')),
 (4.93,read('车驾服','whitebox','cainiao','30 20 31','dot')),
 (4.51,read('润泽园淳茶馆','timber14','ivory','22 31 20','wood14')),
 (4.05,read('中国联通','whitebox','red','22 20','dot'))])
line('E',2,[
 (4.71,read('打印社','rust14','chalk','24',note='左端为靠中桥门楣，正面可辨大字。')),
 (5.33,read('好药师大药房','navy','chalk','24 17','pharmacy')),
 (12.44,read('菜鸟驿站','cainiao','navy','24 17 U05','cainiao','连续蓝牌含两组白色文字框，数量不等于店数。')),
 (4.53,read('J&T 极兔速递','rose14','chalk','24',note='靠菜鸟的红色广告，未从旧图使用邻里驿站。')),
 (3.5,empty('creamblank','24 30','反光浅牌，未沿用旧照蜂形图案。')),
 (8.27,read('顺丰','sf','chalk','30 24 20 U05','sf14','黑底 SF 圆标与侧牌可见。')),
 (4.86,read('圆通 韵达1号店','red','chalk','30 22','parcel')),
 (4.06,read('妈妈驿站','ivory','charcoal','30 22','redbox')),
 (5.23,read('尤米造型','mist14','charcoal','30 22',note='靠近一食堂出口一端，浅蓝转角。'))])
line('F',1,[
 (5.19,read('手撕烤鸭','red','chalk','32 21 31',note='用 F032 正面修正 F021 的斜读。')),
 (5.09,read('沙县小吃','sun','chalk','21 31','shaxian')),
 (4.41,some('闽南','clay','ivory','31 21','首两字清楚，后段不依旧照补写。')),
 (4.25,empty('apricot14','31 19','浅底红色小字，远景分辨率不足。')),
 (4.74,some('牛肉面','lemon14','charcoal','19 31 18','品类字可辨，伞挡住店名。')),
 (4.83,read('成都干锅','red','chalk','19 18')),
 (4.92,some('小舟  现烤拌饭','lemon14','navy','19 18','首字为风格化字体，未擅自认作姓氏。')),
 (4.51,read('拌壹桶','wine','chalk','18','seal')),
 (6.83,read('黄焖鸡米饭','wine','chalk','18','seal')),
 (8.16,read('重庆小面','red','lemon','18 25',note='中桥北侧靠桥的大红牌，右沿被画幅截断。'))])
line('F',2,[
 (5.35,read('卤中霸热卤','scarlet','chalk','32 21 19',note='山墙端与内街同一红色角牌。')),
 (5.48,read('爱辣 啵啵鱼','red','chalk','32 21','love14')),
 (6.24,some('银行面试','red','chalk','21 32','只用培训广告品类，不录电话、数额和承诺性文案。')),
 (3.93,some('记小炒','ivory','red','19 25','边缘首字不确定。')),
 (4.12,empty('lemon14','19 25','金黄色店牌逆光。')),
 (11.62,read('东北菜  东北铁锅炖  东北烤肉','ivory','red','19 18 25')),
 (10.23,read('重庆鸡公煲','red','chalk','18 25','dot')),
 (5.96,read('奉天朱家小馆  羊杂面','clay','chalk','25 18',note='朝一食堂看，中桥右手二楼最靠近镜头的伸出牌面。'))])

# A/B 保持 09 版的由西往东编号。投影轴朝 +X，观看者左为北。
CUES.update({
 'A-1':read('申向国卷饼','maize14','red','109 111 112'),
 'A-2':read('上海馄饨','scarlet','ivory','109 110'),
 'A-3':read('幸运咖  现磨咖啡','scarlet','chalk','109 110','cup14'),
 'A-4':read('沙县小吃','persimmon14','chalk','110 108'),
 'A-5':read('蜜雪冰城','scarlet','chalk','108 113','snow14','两个开间共用一个红底门头，按整板建模。'),
 'A-7':read('匠造型','apricot14','charcoal','108 113'),
 'B-1':some('小厨','pine','chalk','5 2','角牌挡住前缀，只留能认出的两个字。'),
 'B-2':read('惠民水果店','jade14','red','107 5','', '从 F107 的反向近照复查绿色牌面。'),
 'B-3':read('塔斯汀  中国汉堡','scarlet','chalk','106 107 5','burger14','两个开间共用一块长牌，与广场面的招牌分别记录。'),
 'B-5':read('匠心卤  热卤拌饭','red','chalk','106 107','cook14'),
 'B-6':read('正新鸡排','red','chalk','106 107','bird14'),
 'B-7':read('多米家水饺·粉面·小吃','scarlet','chalk','106 107'),
 'B-BLADE':read('正新鸡排','ebony','ivory','5 106 107','blade','东端拱顶短墙的竖牌，背板无独立营业含义。'),
 'B-CROWN':read('致远台球俱乐部','tan14','ivory','5 2 Z11_02 E83_03','pool'),
 'B-COFFEE':some('luckin coffee','tan14','chalk','5 2','横向英文及转角竖排可见，避开上方蓝色遮挡。'),
 'B-SPICE':some('麻辣烫拌面','amber','chalk','5 2','保留主排字，角部小字未补。'),
 'B-NOODLE':read('凉皮  凉面','ivory','red','5 2',note='白底折向内街的短招。'),
 'B-BIG':read('塔斯汀  中国汉堡','blackbrick9','chalk','1 2 114','top14','广场上墙广告。下侧蓝标仅用蓝白剪影，未据此推断店铺入口。'),
 'B-BANNER':read('正保AI财会智能学习机','ivory','navy','2 114','study14','暂时的广告，未复制二维码、照片和编号。'),
 'B-FRONT':read('群芳图文','red','chalk','114 2'),
 'B-STEAM':read('蒸食  手工鲜包','persimmon14','chalk','2 114','steam14'),
 'B-MALA':read('麻辣烫  麻辣拌','ivory','red','2 5','double14'),
 'B-TOWER':read('打印  彩印','red','chalk','114 2','double14','小竖窗内的拼板，与群芳图文邻接。'),
 'B-GUIDE':read('台球厅入口','ebony','chalk','114','down14'),
 'A-BIG':read('惠民校园超市','maize14','wine','3 4 1','groove14'),
 'A-GUIDE':read('沙县小吃','ebony','scarlet','3 4','down14','转角处向内街的指示，不作为商户。'),
 'A-SIDE':read('惠民  校园超市','maize14','wine','112 109 3','double14','黄色转角板上、下两排字，板缝可见。'),
 'A-FRONT':read('特价批发  日用百货  休闲食品  请上二楼','ivory','wine','3 4'),
 'A-SHOP':read('酱香饼','whitebox','red','112 6 4'),
 'A-BAO':read('杭州小笼包','mist14','red','112 6 4'),
 'C-FRONT':read('COTTI COFFEE','ebony','chalk','10 7 Z26_08','', '同一商户的临钟楼转角。'),
 'D-FRONT':read('明旭眼镜','steel14','chalk','7 8 10','', 'F007 的横牌，与 F010 的竖向灯字同属一个转角。'),
 'D-BLADE':read('明旭眼镜','ebony','chalk','10 11','down14','钟楼朝内街，北侧竖招。'),
 'D-BARBER':read('3M造型','water14','lemon14','8 10','down14','钟楼端北角楼朝广场的蓝底窄牌。'),
 'D-HEADER':some('港式  饭餐厅','navy','chalk','8','上方牌面局部可辨，店名前缀待核。'),
 'E-FRONT':read('中国电信','cainiao','chalk','33 23'),
 'E-PRINT':read('打印  复印','ivory','ebony','33 23','down14'),
 'E-HIGH':read('尤米造型','mist14','charcoal','33 30'),
 'F-HIGH':read('卤中霸热卤','red','chalk','33 32'),
 'C-UP':read('麦当劳  随心配','scarlet','chalk','10 33','burgerad14','东桥上层两色广告。价格、人物照片略。'),
 'C-LOW':read('华为授权服务中心','ivory','charcoal','10','phone14','下半幅。营业时间、联系电话及人物略。'),
 'C-IN':empty('mist14','27 26','从中桥回看钟楼，强逆光，桥内侧以色块概括。'),
 'E-UP':read('麦当劳  随心配','scarlet','chalk','33 10','burgerad14','西桥朝第一食堂。麦当劳在中桥附近。'),
 'E-LOW':read('南昌壹维积家超市  中国电信','green14','red','33 17','dual14','西桥朝一食堂的下排，两段分色。'),
 'E-IN':read('青春驾校','pine','chalk','23 17 20','driver14','西桥内侧上层。示意重复分色，广告数量不作依据。'),
 'E-NET':some('电信 5G大流量','cainiao','chalk','23 19 31','朝内侧，下排价格与电话号码略。'),
 'M-IN':empty('scarlet','31 33','中桥向一食堂短期宣传条幅过远，保留色块。')
})
