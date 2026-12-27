"""外景清单、底图覆盖和原点标记。读 v05 数据，生成台账与离线导览公用记录。"""
from plan import *
import revisions
revisions.finish5()
import collections, json, csv, statistics, math
from pathlib import Path
dest=root/'05_核对'
date='2026-12-27'
def filecsv(name,head,rows):
    with (dest/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(head);w.writerows(rows)
def loadcsv(name):
    with (root/name).open(encoding='utf-8-sig') as f:return list(csv.reader(f))[1:]
def num(v):return round(v,2) if isinstance(v,(int,float)) else v
def length(p):return sum(dist(u,v) for u,v in zip(p,p[1:]))
def qroute(index):return f'R{index:02d}'
def locxy(xy):return [num(i)for i in xy]
def center(poly):return locxy(ctr(poly))
def polythin(p):return [locxy(q) for q in p]
def make():
    rows=[]
    def row(key,zone,category,label,xy,refs,done,confidence,pending,shot,form=None,grade=None):
        data=dict(id=key,zone=zone,region=zones[zone],kind=category,title=label,xy=locxy(xy),z=grade if grade is not None else (num(surface_h(*xy)) if xy[0]!='' else ''),refs=refs,done=done,evidence=confidence,left=pending,views=shot)
        if form:data.update(form)
        rows.append(data)
    # 图号用空格分开。没有独立照片的房屋指定所属片区机位
    defaults={'S1':'B01 A03','S2':'C01 A03','S3':'C07 E08','S4':'E01 C02','S5':'C03 F08','S6':'C03 D01','S7':'D01 C03','N1':'A04 D07','N2':'D08 E19','N3':'A04 E19','N4':'C05 D08'}
    special={
    'S1.01':'B04 B05 A06','S1.02':'B01 B02 Y08 E23 D15 F03',
    'S2.01':'B03 F02 E21 F05','S3.01':'B03 C06 E14','S2.02':'C01 Y14 E07 D03 D13','S2.03':'E22 C01 E01',
    'S3.02':'Y17 Y13 F13 E08 C07','S3.03':'Y18 Y16 E08 F12 C07','S3.04':'X13 F12 E08','S4.01':'E05 E06 D01 E01','S4.02':'E06 E01 C06',
    'S4.03':'D06 E09 D14 C02','S4.04':'E10 C02','S5.01':'Y04 X03 C03 D01','S5.02':'Y04 X03 C03 D01','S5.13':'Y03 X03 C03','S5.11':'Y07 Y03 X03 C03','S5.03':'X03 C03','S5.04':'X03 A03','S6.04':'Y02 X04 C03','S6.11':'X04 C03','S6.12':'X04 C03',
    'S7.01':'E02 E03 E04 E15 B08 Y09 Y10','S7.02':'E04 E15 C03','S7.03':'X05 E25 C03','S7.04':'D01 A03','S7.06':'E25 X05 C03',
    'N1.01':'D17 D12 F14 F07 D05','N1.02':'D18 F01 D07','N1.03':'X07 C04 A04','N4.01':'F10 D09 C05','N4.02':'C05 A04',
    'N1.08':'X06 D07 A04','N2.07G':'E25 E19','N3.01':'A04 C04'}
    donecat={
    'S1.01':'对称双门楼、合抱柱廊、门窗、挑檐、六块题名石与弧庭',
    'S1.02':'中央塔楼、两道框架、叠阶、字架、幕墙窗带、弧翼、圆形采光顶及北侧双塔',
    'S2.01':'高低两翼、回廊、外露梯与圆窗、水池和庭院','S3.01':'双翼、阶梯、开敞连廊与南侧水景',
    'S2.02':'三面院落、临水圆头、幕墙和外架','S2.03':'院落、北楼、演艺空间及弧廊',
    'S3.02':'北翼小窗、竖向窗组、临湖玻璃圆厅、弧形南翼、连接段与小庭院','S3.03':'两排楼体、连体、台地阶梯、庭院外廊及棕榈树池','S3.04':'模拟法庭独立体块、分缝和屋盖',
    'S4.01':'北楼、双侧开放外廊、院内顶棚、入口和铭牌','S4.02':'礼堂长跨顶、前厅与开孔连接屋面',
    'S4.03':'分段弧顶、采光带、檐边、侧窗和临场景观','S4.04':'阶梯、挑棚、栏杆与看台口',
    'S6.04':'大檐架、柱、竖题名、八扇高窗与幕墙入口、屋盖及侧窗',
    'S7.01':'西街四段、上层连桥与双扶梯、改造商铺、钟塔水池','S7.02':'东街双排两层、栏板、门面招牌及屋顶',
    'N1.01':'围合分翼、赭红格栅、挑框、蓝玻楼梯塔和前场','N1.02':'主楼与裙房、雨棚、双语院名、台阶及坡道',
    'N1.03':'扇形立面、后部厨房体量及临街入口','N4.01':'按方案建圆角、悬挑、凹槽、连续幕墙及入口'}
    for key,u in units.items():
        x,y=u.xy
        gates=key in ['S1.01','S7.06','N2.07G','N1.08']
        category='校门' if gates else '建筑'
        refs=u.sources
        if u.osm.isnumeric() and 'OSM' not in refs:refs+=' OSM'
        if key.startswith('S7.1') and key!='S7.15':refs+=' H01_01'
        refs=' '.join(dict.fromkeys(refs.split()))
        shot=special.get(key,defaults[u.zone])
        if key.startswith('S6.0') and key!='S6.04':shot='Y06 E11 E10 D01'
        if key.startswith('S7.1'):shot='X08 D01 A03' if key=='S7.15' else 'D01 X12 D02 E01'
        if key.startswith('N4.') and key not in ('N4.01','N4.02'):shot='E18 F11 D08'
        if key.startswith('N2.') and not gates:shot='E12 E26 F04 D08'
        note=u.note
        if key in ('S5.04','S7.04','N4.02','N3.01'):
            cert='辅助体量 · 用途或现状待核'
        elif key in ('N4.05','N4.06','N4.09','N4.10'):
            cert='校方提及使用 · 单栋次序待核'
            note+=' N05 有使用反馈，外立面仍按方案和施工阶段图估计。'
        elif key.startswith('N4.'):
            cert='公开方案 · 立面与实景待比'
            note+=' 方案及施工信息不能证明每项竣工细节。'
        elif key in donecat and key not in ('S3.04','N1.03'):
            cert='图像与平面对照 · 尺寸估算'
        elif key.startswith(('S5.1','S6.','S5.0','N2.')) and not gates:
            cert='组团有据 · 同类立面外推'
        else:cert='位置有据 · 形体推定'
        if key in donecat:desc=donecat[key]
        elif gates:desc='校门位置、值守房体量与临路开口'
        elif '庐 ' in u.label or '宿舍' in u.label:desc='分层楼板、阳台、栏杆、窗格、门厅与屋面'
        elif '教工公寓' in u.label:desc='公寓分栋、墙体窗格、屋面和近旁步路'
        elif '食堂' in u.label:desc='餐厅主体、透窗、横向挑檐及屋面'
        else:desc='可编辑建筑外壳、开口或檐口'
        extra=dict(osm=u.osm,levels=u.floors,parts=len(u.blocks),outline=[polythin(b.poly)for b in u.blocks])
        if key=='S3.02':extra['outline'].append(polythin(arc(215,-180.151,5.293,0,180)))
        row(key,u.zone,category,u.label,(x,y),refs,desc,cert,note,shot,extra,num(u.base))
    def spot(i,kind,name,x,y,refs,action,confidence,pending,shots,**kw):
        row(i,i.split('.')[0],kind,name,(x,y),refs,action,confidence,pending,shots,kw)
    spot('S1.P1','广场','明德广场',0,-151,'M01 P20_04 P21_07 P21_14 C06 C07_05 C08_08 I01','铭石、弧纹铺装、水景、校训篱字、六段对阶、树阵','形制有据 · 细节估计','校训篱字照俯拍描摹。校印下部借校徽补缺，线宽、修剪轮廓、色块和阶高待核。','B03 E14 Y01 F05')
    spot('S1.P2','广场','至善广场',0,14,'M01 P21_08 P21_09 P21_18 P20_05 G34 C08_03','扇形广场、环铺、字圃、景灯、旗台及旗帜','实景参照 · 尺寸估算','旗面静态估姿，可关闭。旗台级数、字形、铭石及灯具未测。','Y05 B07 B06 B01 B02')
    spot('S1.P3','广场','五号门弧庭',0,-315,'M01 P21_05 P21_06','弧形条带、绿化、路桩和校名石前花境','照片取形','铺地半径、植物、灯位与石材颜色待核。','B04 B05')
    spot('S2.L','水景','西湖',*ctr(west),'M01 I01 OSM P21_17 G35 G36 H01_02 A20','岸线、水面、山石、柳树和岸边花境','按地图岸线概化','水位、水色和石岸高度无实测。两湖面积与旧清单不符。','C01 D03 D04 Y14 E07',outline=[polythin(west)])
    spot('S2.B','水景','西湖拱桥',-198.2,-186.4,'G36 P21_17 H01_02 H01_03','拱腹、拱石、坡面与两侧栏杆','实景参照','拱跨和桥台宽度、扶栏石刻与岸边植被待核。','D03 E07')
    spot('S2.P','广场','罗盘广场',-193,-158,'G35 G47 I01','八角星拼花、环阶及植栽','实景参照','径向台阶数量、拼花角度、石缝与颜色推定。','D04 D11 D13 F09')
    spot('S2.C','广场','萃庐圆庭',-222,-57,'H01_01 I01 M01','内外圈、放射步道及树池','航拍取形','树池及铺地材质推定。','E22 E01')
    spot('S3.L','水景','东湖',*ctr(east),'P21_16 P22_28 M01 I01 OSM A20','湖面、短桩、岸石、平台、园灯及岸边步道','按地图岸线概化','水岸台地高差和蓝绿色季节变化待核。','Y16 Y17 C07 E08 F12 F13 Y15',outline=[polythin(east)])
    spot('S3.B','水景','东湖折桥',212,-155,'P21_16 I01','折线汀桥、石栏、桥面与立柱','卫星与照片推定','折点与桥身、栏杆高度均待实地量取。','F12 F13 Y15 Y16')
    spot('S4.T','运动','田径场',*track,'M01 I01 H01_09 P21_23 A20 H02 D01','内场、环形跑道、道线、场灯与看台','场地有据 · 采用标准模板','按 400 m 和八道假设。未核验实地跑距、道数与色层。','X10 C02 E09 E10',outline=[polythin(capsule(*track,46.3))])
    spot('S4.F','运动','独立足球场',*field[:2],'M01 I01 A20 H01_01','天然草场、球门、场线、跳远和投掷示意','功能有据 · 尺寸估计','附属设施具体落点、净空、标线与状态待核。','C02 E01 D14',outline=[polythin(rect(*field))])
    for (nm,x,y,w,d,a,m,n),k,title,src,views in zip(sports,['S4.W','S4.E','N3.C'],['西篮球场','东网球场','北区篮球场'],['M01 A20 H01_01 I01 D02','M01 A20 H01_01 I01 C03 D03','M01 I01 P20_16 A20 D02'],['X08 E01 A03','D14 D06 E01','D05 E19 A04']):
        spot(k,'运动',title,x,y,src,f'{m}×{n} 片，场区、器械、网架、围网及场线','片数按旧清单' if k[0]=='S' else '七片为影像估计','边距、灯杆和网格估放。'+('网球场改造后需复查。' if k=='S4.E' else '场区面积暂未匹配物业口径。'),views,outline=[polythin(rect(x,y,w,d,a))])
    spot('S7.P','广场','新民广场及生肖组雕',0,299,'P21 P21_10 M01 H01 P24 C09_07 C10 C11 C12','红砖嵌条、东侧十二尊组雕占位、西侧钟楼、弧廊及盆花','主体有照片 · 雕塑概化','依据 C11 文字确定相对方位。组雕形象、序列、间距、旧貌与现状差异待核。','Y10 Y09 B08 E15 E04')
    spot('S7.T1','景观','假山水塔',*tower,'U01 H01_01 C08_01 P21_18 P21_24 I01 M01','塔筒、锥底水箱、塔沿、栏环、顶盖及基座','使用者确认位置关系 · 尺寸估计','底点约 Z 13.45 m，冠径约 9.85 m。塔顶约 Z 41.45 m，和庐与图文楼视线结果有差异，未测。','D01 D02 D10 Y11 Y12 E01 B01 Y06 X12')
    spot('S7.T2','景观','假山与登高踏步',-96,167,'U01 I01 M01','山体、石组、踏步与林内路径','山顶有塔 · 山形推定','坡型、石材、步道与踏步走向均估算。','D10 D02 D01')
    spot('S7.G','绿化','麦庐林地',-121,210,'M01 I01 H01_01','林地、绿荫、树丛、两段曲径和长椅','范围有据','曲径、实际树种、株位和座椅未核。','D01 D02 E01')
    spot('S5.G','绿化','静庐西侧竹林',-261,391,'A20 M01 I01','静庐西侧竹丛、庭院内树木与步道','方位有据','A20 记 2054 ㎡。未按该面积圈占，边界和竹丛数估放。','F08 C03')
    spot('N3.P','广场','问鼎环岛',3,629,'P21_12 P20_16 M01 I01','圆形铺地、花带、铜色组雕与装饰片','旧实景可辨','按旧照保留，雕塑字形和环岛改造后情况待核。','D12 D16 D05 E19')
    spot('N3.R','广场','红色文化广场',-86,649,'M01 C02 C05 I01','弧形台地、红色柱阵 2021 根、四段文字、草坪步道','来源支持柱数与字高','弧长、排数、表面文字布局、通道和植栽估算。','E16 F07 E19')
    spot('N3.M','广场','中华管理思想文化园',-56,742,'C01 M01 I01','景墙、月洞格栅、孔子像概型、弧阶及绿地','照片与校图有据','下沉效果由外围台地模拟，人物细部与纹饰为概化。','E17 F06 D07')
    spot('N4.Y','待核','北区东部开敞地块',224,562,'I01 M01 N03 N04','保留浅土色场地，不放置未经证实的建筑','2025-04 施工时相','需较新的建成区正射影像核实用地、道路和地被。','A04 C05 D08',outline=[[(165,516),(269,500),(273,542),(287,608),(184,624)]])
    for k,(p,w,kind,ref) in roads.items():
        key=qroute(list(roads).index(k)+1)
        ids=[x for x in ref.split(',') if x.isnumeric()]
        have='、'.join(sorted({ways[int(i)].get('tags',{}).get('name','') for i in ids}-{''}))
        desc={'path':'步行线路与接驳','campus':'校内道路及路缘','city':'临街道路及过街标线'}[kind]
        lc='底图名称 '+have if have else '模型便称，非官方命名'
        if k=='商街南坡踏步':desc='商街南坡与踏步扶手'
        row(key,'R0','道路',k,ctr(p),('OSM '+ref if ids else ref)+' M01 I01',desc+f'，估宽 {w:g} m',lc,'路缘、铺装、交通设施及标线估放。高程按坡面推定，不能用于通行指引。','A04' if ctr(p)[1]>450 else 'A03',dict(path=polythin(p),width=w,metres=num(length(p)),function=kind,ways=ids))
    for k,zone,n,x,y,a,q,count,src,note in loadcsv('06_建模/数据/非机动车示意.csv'):
        row(k,zone,'停车',n,(float(x),float(y)),src,f'{q} 个示意车位，{count} 辆简化单车','2022-11 地点指引',note,{'SB07':'F03','NB02':'E26 F04'}.get(k,defaults[zone]))
    for zone in ['S1','S2','S3','S4','S5','S6','S7','N1','N2','N3','N4']:
        trees=[v for v in loadcsv('06_建模/数据/树点_v05.csv') if v[0]==zone]
        if not trees:continue
        row(zone+'.V',zone,'绿化','树群 · '+zones[zone],ctr([(float(t[2]),float(t[3])) for t in trees]),'M01 I01 P20 P21',f'{len(trees)} 株或丛，独立实例，树种共享网格','冠层意象 · 全部点位估放','树种、遮荫、花期、株距及小品非逐株调查。',defaults[zone])
    for n,p,id in [('南区',SOUTH,224703668),('北区',NORTH,224709518)]:
        row('Z0.'+('S' if p is SOUTH else 'N'),'Z0','边界',n+'工作范围',ctr(p),'M01 M03 I01 OSM '+str(id),f'投影面积约 {abs(area(p)):,.0f} ㎡','校图及街界与底图配准','非地籍。北区西南缺口在本工程校界外，四周只保留临街。','A01 A03 A04')
    for uid,zone,name,src,action,pending in [
      ('Q01','Z0','水电楼','A20','只记录清单中的两层、586 ㎡。未另设推测楼。','需可靠的对应门牌或总平图。不得将 S5.04 直接当作水电楼。'),
      ('Q02','Z0','完整地形与实测校界','M01 I01 OSM','局部高差和范围已建。','需竣工总平、测绘或控制点核定方位、坡面及边界。'),
      ('Q03','Z0','零星附房及室内','M01 A20','仅室外。已纳入地图和航拍能分辨的主要附房。','未逐间建室内、地下空间、机房和全部临时棚亭。'),
      ('Q04','N4','新建区落成情况','N01 N02 N04 N05 N11 N12','新宿舍采用可见分组，实训楼保留设计外观。','需同期屋面、全立面和南侧空地照片。'),
      ('Q05','Z0','教学楼和宿舍计数','M03 A20 M01','按具名组团、栋、门厅及可辨翼部归类。','招生介绍统计口径与校图单体不一，未用差额虚增楼栋。'),
      ('Q06','S7','水塔和假山实测','U01 H01_01 I01 P21_18 P21_24','已纳入水塔、山体、林间路径及台阶。','需无树冠遮挡的侧视和高度基准，后续再改塔冠、真实岩阶。'),
      ('Q07','S3','东湖亭','C08','原文写有东湖岸畔凉亭，未据此给出准确点位。','待补带英庐和湖岸相对位置的照片，核定亭子位置和现状。')]:
        row(uid,zone,'待核',name,('',''),src,action,'保留问题',pending,'',grade='')
    return rows
def maps(rows):
    # 以要素的外接矩形中心筛选。覆盖核对按一对多记录，商业街、礼堂、教学翼等不强作一楼一条。
    overlay=[];audit=[];ids={r['id']:r for r in rows};hits=collections.defaultdict(list)
    for r in rows:
        if r.get('osm','').isnumeric():hits[int(r['osm'])].append(r['id'])
        for i in r.get('ways',[]):hits[int(i)].append(r['id'])
    for i,s in [(224703668,'Z0.S'),(224709518,'Z0.N'),(564110034,'S4.W'),(564110040,'S7.P'),(564110050,'S4.T'),(564110051,'S4.E'),(564110052,'S4.F'),(564110055,'S7.G'),(1171556627,'S2.L'),(1171556628,'S3.L'),(1171556633,'S1.P1'),(1171556634,'S1.P2'),(1171556676,'N3.C'),(1171556629,'S1.V'),(1171556630,'S1.V'),(1171556631,'S1.V'),(1171556632,'S1.V'),(1171556638,'S4.V'),(1171556681,'N3.V'),(1171556682,'N4.Y')]:
        if s not in hits[i]:hits[i].append(s)
    for i,w in ways.items():
        tags=w.get('tags',{})
        if not tags:continue
        points=pt(i);xy=ctr(points)
        if not (inside(xy,SOUTH) or inside(xy,NORTH)):continue
        category='建筑底图' if 'building' in tags else '道路线' if 'highway' in tags else '球场' if 'sport' in tags else '边界' if i in (224703668,224709518) else '水域' if 'water' in tags else '绿地' if tags.get('landuse')=='grass' else '行政线' if tags.get('boundary') else '场地'
        parts=hits.get(i,[])
        status='分组对应' if parts else '不属校园实体' if category=='行政线' else '待判'
        if i==1171556682:status='旧绿地与新工地冲突，保留现状待核'
        if i in (564110037,564110038):status='仅作位置依据，按更新照片拆分'
        delta='';ghost=None
        if category in ('建筑底图','球场','场地','水域','边界','道路线'):
            ghost=dict(id=i,cat=category,name=tags.get('name',''),ids=parts,points=polythin(points))
            overlay.append(ghost)
        if parts and category=='建筑底图':
            contour=[p for k in parts for poly in ids[k].get('outline',[]) for p in poly]
            if contour:delta=round(dist(xy,ctr(contour)),2)
        audit.append([category,i,tags.get('name',''),w['timestamp'][:10],*locxy(xy),' / '.join(parts),status,delta,'https://www.openstreetmap.org/way/'+str(i)])
    filecsv('06_底图逐项覆盖.csv',['类型','way','底图名称','OSM最后编辑','底图包络X','底图包络Y','对应组','处理','建筑包络中心偏移m（合组仅作提示）','链接'],sorted(audit))
    print('OSM',len(audit),collections.Counter(a[0] for a in audit),'uncertain',[(a[1],a[2])for a in audit if a[7]=='待判'])
    return overlay
def exportaudit():
    rows=make()
    assert len({r['id'] for r in rows})==len(rows)
    overlay=maps(rows)
    lines=[]
    for i in rows:
        lines.append([i['id'],i['region'],i['kind'],i['title'],*i['xy'],i['z'],i.get('parts',''),i.get('levels',''),i['done'],i['refs'],i['evidence'],i['left'],i['views']])
    filecsv('07_分项台账.csv',['编号','区域','类别','名称','局部X米','局部Y米','基底或点位地表相对Z米','体块','层数说明','已建或已记录','资料ID','证据限度','未核与待完成','建议镜号'],lines)
    ro=[i for i in rows if i['kind']=='道路']
    filecsv('07_道路清单.csv',['编号','项目名','类型','估宽m','折线长m','起X','起Y','止X','止Y','依据','路名性质','限制'],[[i['id'],i['title'],i['function'],i['width'],i['metres'],*i['path'][0],*i['path'][-1],i['refs'],i['evidence'],i['left']]for i in ro])
    summary=dict(records=rows,ghost=overlay,north=polythin(NORTH),south=polythin(SOUTH))
    (root/'06_建模/数据/导览数据.json').write_text(json.dumps(summary,ensure_ascii=False,indent=1),'utf-8')
    print('RECORDS',len(rows),collections.Counter(r['kind'] for r in rows))
    print('ROAD KM',[(k,round(sum(r['metres']for r in ro if r['function']==k)*.001,3))for k in ['city','campus','path']])
    return summary
if __name__=='__main__':exportaudit()

