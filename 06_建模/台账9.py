"""保留 v08 原台账，更新 v09 各类来源、镜头和新增构件，重新核对应有项目。"""
from plan import *
import revisions,footprint9,csv,json,re,collections,hashlib
from shopdata9 import LOOSE
root=Path(__file__).resolve().parent.parent
src=root/'05_核对';dest=src/'v09'
def read(f):
    with f.open(encoding='utf-8-sig') as handle:return list(csv.DictReader(handle))
def save(f,rows):
    with (dest/f).open('w',encoding='utf-8-sig',newline='')as o:
        w=csv.DictWriter(o,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def unique(s):return ' '.join(dict.fromkeys(s.split()))
def newviews(r,s):r['建议镜号']=unique(s+' '+r['建议镜号'])
def add(r,s,refs='',views=''):
    r['已建或已记录']=r['已建或已记录'].rstrip('。')+'。'+s
    r['资料ID']=unique(r['资料ID']+' '+refs)
    if views:newviews(r,views)
def road_index(items):
    """全部中心线按当前基底重新计算。R39、R41 端头与 sitebase.py 及 street.py 同步。"""
    import math
    routes=read(src/'07_道路清单.csv')
    assert len(routes)==len(roads)==62
    for row in routes:
        key=row['编号'];r=items[key]
        assert row['项目名']==r['名称']
        a,w,kind,_=roads[r['名称']]
        if key=='R39':
            assert r['名称']=='北区南大道'
            a=[(2,425.61)]+[q for q in a if q[1]>425.62]
            r['已建或已记录']+=' 门口与七号门场坪衔接。'
        elif key=='R41':
            assert r['名称']=='北区北大道'
            a=[q for q in a if q[1]<782.53]+[(23.87,782.55)]
            add(r,'北端按八号门场坪接合。','U06 U18','G08 A04')
        elif key=='R11':
            add(r,'过街引导线与车行面分层，由独立斑马线贯通过街。','U06 U09','G07 G10 P36')
        assert kind==row['类型'] and float(row['估宽m'])==w
        length=sum(math.dist(v,b)for v,b in zip(a,a[1:]))
        if key in ('R39','R41'):
            x,y=[(min(i)+max(i))*.5 for i in zip(*a)]
            r.update(局部X米=round(x,3),局部Y米=round(y,3),基底或点位地表相对Z米=round(surface_h(x,y),3))
        row.update(折线长m=round(length,2),起X=a[0][0],起Y=a[0][1],止X=a[-1][0],止Y=a[-1][1],
                   依据=unique(r['资料ID']),限制=r['未核与待完成'],中心线XY米=json.dumps([[round(x,3),round(y,3)] for x,y in a],separators=(',',':')))
    save('07_道路清单.csv',routes)

def main():
    revisions.apply();revisions.finish5();footprint9.replace(units['N1.03'])
    items={i['编号']:i for i in read(src/'v08'/'07_分项台账.csv')}
    assert len(items)==178 and set(units)<=set(items)
    details=read(dest/'建筑近景.csv');signs=read(dest/'店招定位.csv')
    cams={r['镜号']for r in json.loads((src/'镜头_v09.json').read_text('utf-8'))}
    views={'S1.02':'R01 R02','S2.01':'P31 P32 P33 R03 R04','S3.01':'R04 R03','S2.02':'H11 H12 H13 H16 H14 H15 R14','S2.03':'R15','S3.02':'R16','S3.03':'R17','S4.01':'R18 R19','S4.02':'R19 R18','S4.03':'R05','S4.04':'W01 W02 W09 W10 W11 W03 W04 W05 W06 W08 W07 R06','S5.03':'R10','S6.04':'R11','N1.03':'R12','S7.03':'R13','N1.01':'R07','N1.02':'R08','N4.01':'R09','S5.02':'R20','S5.11':'R21','S6.01':'R22 W09','S6.02':'W11 R22 W09','S6.03':'W11 R22','S6.11':'R23','S6.12':'R23','S7.14':'R24','N2.01':'R25 R27','N2.02':'R25','N4.05':'R26','N4.06':'R26'}
    for i in details:
        key=i['编号'];r=items[key]
        if key=='N1.03':
            r['局部X米'],r['局部Y米']=[round(k,2)for k in units[key].xy]
            r['层数说明']=units[key].floors
            r['已建或已记录']='按 OSM 564110054 五个外弧点修订主楼和后厅，包络面积按层合计约 3171 ㎡'
            r['未核与待完成']=units[key].note;r['证据限度']='地图及面积有据 · 楼层推算'
        if key=='S5.03':
            r['未核与待完成']='第一食堂有三层的资料，2020 年东入口旧影可辨。改造后商铺及屋面待核。'
            r['层数说明']='三层，K91 列出二楼和三楼';r['证据限度']='立面有旧影 · 现状未核'
        if key=='S7.03':
            r['名称']='校医院 · 麦庐卫生所';r['未核与待完成']='名称与六号门邻近关系有依据，铭牌造型与层数待核。'
        add(r,'09 近景补充 '+i['v09 可编辑构件组']+'。',i['来源索引'],views.get(key,''))
        r['未核与待完成']=r['未核与待完成'].rstrip('。')+'。估算范围还包括'+i['估算及限制'].rstrip('。')+'。'
    add(items['S1.P2'],'西侧“臻于至善”原位逐字转正，东侧“敬业乐群”维持原向。字脚均指向旗杆。去掉压上中轴台阶的篱块。','U07 P21_08 P21_09 P21_18','T01 T02 T05 T06 T03 T04')
    items['S1.P3']['已建或已记录']='弧形门前庭、绿化、校名石与门内车行横杆，清除旧版通道中重复的路桩。'
    for k,n,refs in [('S1.01',5,'J07_07 P21_06 P22_15 M01_05'),('S7.06',6,'J03 M01_05'),('N2.07G',7,'J03 M01_06'),('N1.08',8,'M01_06')]:
        row=items[k]
        add(row,'两侧设独立抬杆，人行分隔位于车杆与门卫之间。',refs+' I01 U06 U18','G0'+str(n)+(' G09 G11 G12'if n==5 else ' G10'if n in (6,7)else ''))
        row['已建或已记录']+=(' 五号门最大，门外黄黑栏按旧影示意。' if n==5 else ' 门楼间距按影像与道路宽度估排。')
        row['未核与待完成']='共同布置根据使用者说明。各门闸机数量、固定栏样式、杆长、门卫造型和车道细节待逐门实拍。'
    add(items['S7.P'],'补看 Z07_02 中弧廊柱头和广场铺地分格。','Z07_02 Z25_02 Z26_07')
    add(items['R54'],'衔接六、七号门开口与人行铺装。','J03 U06','G10')
    for unit,sides,txt,cam in [
        ('S7.01','CDEF','西段按钟楼和中桥定向。向西左侧的麦当劳、天猫校园及二层菜鸟和顺丰同侧。面向第一食堂暂按右侧上行。','S09 S02 S01 S03 S04 S05 S06 S10 S11 S12 S13 S14 S15'),
        ('S7.02','AB','东段保留内街露空。确认沿巷二楼只有窗户。补惠民黄底横招、转角高位牌及独立红雨篷，照中看不清的位置留色。','S07 S08 S16 S17 Q01 Q02 Q07')]:
        row=items[unit]
        refs=' '.join(q['资料ID'] for q in signs if q['牌号'][0]in sides)
        add(row,txt,refs+(' Z25_02 Z25_03 Z26_07 Z26_08 U05 U13' if unit=='S7.01'else ' Z21_03 Z25_05 U14'),cam)
        row['未核与待完成']=row['未核与待完成'].replace('店名与橱窗仅示意。','').replace('门头是业态示意。','')+'逐牌查店招定位表。照片时效、跨格和宽度不同，非在营名录。'
    items['S7.01']['未核与待完成']=items['S7.01']['未核与待完成'].replace('哪一路上行尚未核实。','右侧上行依回忆，需看现场指示。')
    add(items['R39'],'七号门过街后至三教环岛一段，路两侧改为银杏，按秋景表现。','U09 C08 P21 P21_12 P21_15 N91 N92_10','P34 P35 P36 P37 D05')
    add(items['N3.P'],'N91、N92 确认北区问鼎广场的名称，补看组雕与环路背面。','N91 N92 N92_06 N92_10 N92_11','P37 D12 D16')
    items['N3.P']['名称']='问鼎广场与环岛'
    add(items['N3.R'],'红色折线与剪影可参看 2024 年活动照片。','N92_07')
    items['R39']['证据限度']='树种和相对路段依现场说明。P21 配文将北区问鼎广场、沿街银杏和组雕关联，终点暂按该处理解'
    items['R39']['未核与待完成']+='北端名称有歧义，树穴、株数、高度和间距均估放。'
    add(items['S1.P1'],'南坡一教前为中国主题植坛，二教前为世界主题植坛。按历史航拍保留紫色、绿色成片区与草隙。','U12 F91 F91_09 F91_10 F93 F93_03 I01','M11 M12 M13 M14 M15 M16')
    items['S1.P1']['未核与待完成']+='绿篱冠缘为多时相近似，遮挡、稀植和现有修剪待核。'
    items['S4.04'].update(局部X米='172.97',局部Y米='208.0',层数说明='中央平台、双向阶梯与棚盖',证据限度='平台、双梯有照片，台下用途与两侧出口依使用者说明')
    add(items['S4.T'],'按西侧影像补长阶座，取消两根照片无据的临看台场灯。','I01 W81_07 N93_01 P21_23','W09 W11 E09')
    items['S2.02'].update(层数说明='南翼约5层，西楼约3层、北楼约4层，临水圆头3排窗，门厅两层通高',证据限度='旧照和使用者说明，三级踏步为回忆')
    items['S2.01']['已建或已记录']+=' 一层西连廊恢复穿行，临湖侧停车带另见 SB13。'
    items['SB13']=dict(items['TB01'])
    items['SB13'].update(编号='SB13',名称='一教西口 · 靠西湖单侧停车',局部X米='-145.42',局部Y米='-145.54',基底或点位地表相对Z米='4.8',
        已建或已记录='靠路一条带，中间让出穿廊通道，两段合计示意 14 位，6 辆电动车与 6 辆自行车。',
        资料ID='U11 U15',证据限度='使用者说明地点、车种、单侧及能穿行',
        未核与待完成='西湖一边按场地靠西边缘理解，实际排向与长度、车架、铺地和容量待补拍。TB01 是另一处旧记录。',建议镜号='P31 P32 P33 A03')
    road_index(items)
    assert len(items)==179
    assert {i['对象'] for i in read(dest/'北区银杏.csv')}=={i['对象名']for i in read(root/'06_建模/数据/树点_v09.csv')if i['对象名'].startswith('R39 ·')}
    counts=collections.Counter(r['分区']for r in read(root/'06_建模/数据/树点_v09.csv'))
    for zone,n in counts.items():
        row=items[zone+'.V'];row['已建或已记录']=re.sub(r'^\d+ ',str(n)+' ',row['已建或已记录'])
    assert sum(counts.values())==sum(int(r['已建或已记录'].split(' ')[0]) for k,r in items.items()if k.endswith('.V'))
    for key in ['Q02','Q06']:items[key]['名称']+='（待测）'
    outlines=json.loads((dest/'定位轮廓.json').read_text('utf8'))
    assert len(outlines)==56 and set(outlines)==set(units)
    for k,data in outlines.items():
        row=items[k]
        assert all(abs(float(row[f'局部{a}米'])-v)<.1 for a,v in zip('XY',data['米制中心'])),k
        row['体块']=data['体块数']
        row['局部X米'],row['局部Y米']=[round(v,2)for v in data['米制中心']]
    ids={r['ID']for r in read(root/'00_资料/来源表.csv')}|{r['图片ID']for r in read(root/'00_资料/逐图索引.csv')}
    for r in items.values():
        for s in r['资料ID'].split():
            assert s in ids or s in ('校图补绘','估绘') or re.fullmatch(r'\d+(,\d+)*',s),(r['编号'],s)
        assert all(v in cams for v in r['建议镜号'].split()),(r['编号'],r['建议镜号'])
    items['Q03']['已建或已记录']='以室外为主。已纳入地图和航拍可见的主要附房，以及图文楼中庭、荟庐门厅和看台器材间等局部。'
    # 总览、跨区和道路视角补作次级入口，保留最合适的近景排在前面。
    for ids,shots in [('Z0.S Z0.N','A02 A05 E24 X11'),('R01 S2.V','E13'),('S1.P1 S1.P2','E20 X01'),
                      ('S1.01 S1.P3','X14 X01'),('S7.P R58','F15'),('S2.L S2.01','X02'),
                      ('S2.02 S4.04 Z0.S','X09'),('Z0.N N1.01 N2.04','X15')]:
        for key in ids.split():
            row=items[key]
            row['建议镜号']=unique(row['建议镜号']+' '+shots)
    assert {k for r in items.values()for k in r['建议镜号'].split()}==set(cams)
    save('07_分项台账.csv',list(items.values()))
    save('未定位招牌.csv',[dict(读到的店名=t,资料ID=f,未落位原因=s) for t,f,s in LOOSE])
    print('LEDGER',len(items),len(signs),len(details),sum(counts.values()))
if __name__=='__main__':main()
