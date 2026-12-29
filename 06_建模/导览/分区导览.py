"""按经过核对的机位编排导览。小图仅用本版模型平面，机位切换没有虚构步行路径。"""
from pathlib import Path
import sys, json, csv
base=Path(__file__).resolve().parent
root=base.parents[1]
sys.path.insert(0,str(base.parent))
from plan import SOUTH,NORTH,west,east
from 全景 import read,table,sha,dump
suites=[
('park','老子像与三教南园','从横路看题名，再核对举指与经卷、转角、两片草地和宿舍后路。','B55 B56 D47 B60 B57 B59 B58 D44 D42 B26 B25 B31'),
('lakes','群庐、东湖与英庐','先在天井辨认柱列，出楼看桥，再进英庐内院。两岸以校方旧照复原。','E08 R17 Y18 X13 R16 Y16 F12 Y15 Y17 F13 Y13'),
('highlights','南北两区概览','由南门沿教学区、生活区进入北区，按主题串看。部分机位位于空中。','E24 A03 G11 J42 M14 T01 B02 H54 R17 R16 W56 D01 N01 S27 N09 S51 G10 D26 B56 B31 B40 B45 I21 A04'),
('axis','五号门到至善广场','核对草坪、对称的下行阶梯与干池，再从两面看图书馆前的同一块石头。','G11 G05 G09 J40 J41 J42 M11 M12 M13 J38 J43 J52 J50 T01 Q53 Q42 Q41 Q51 Q48 Q43 Q47 Q40 Q36 Q34'),
('classes','一教、二教与萃庐','一教核对开敞底层和四块石碑，二教看浅池和两组刻板，再看萃庐。','J44 J21 J23 J24 J25 J27 J28 J30 J31 J32 J33 J34 J35 J36 J37 J49 K21 R15 K23 K25 K26 K29'),
('west','西湖与荟庐','按门厅、圆弧翼、驳岸、桥和水边看台的顺序查看。','H54 H11 H35 H39 H46 H48 H44 H34 H36 H43 H40 H41 H38 H50 H53'),
('clock','水塔、钟楼与生肖','从活动中心与商街之间的假山转到广场。十二座雕像分作两翼，马、蛇之间留出街口。','D01 D02 D10 N01 N07 N05 N02 N03 N04 N09 N10 N32 N31 N30 N29 N28 N27 N13 N12 N19 N20 N26 N25 N24 N23 N22 N21 N11 N17'),
('shops','商业街与两座食堂','西段先走首层再看二楼，东段沿红砖路通往二食堂。商户以现场图可辨文字为准。','S62 S21 S24 S27 S28 S29 S30 S34 S35 S37 S38 S39 S58 S40 S41 S44 S45 S46 S49 S51 S52 S53 S54 S55'),
('sports','体育馆与田径场','从体育馆外梯切到跑道边，核对平台、出入口、器材门和两端台阶。','W56 W44 W45 W47 W49 W51 W59 W06 W52 W07 W53 W08 W42 W43 W55 W60'),
('homes','宿舍与教工楼逐栋看','前十二个机位看宁庐、静庐、和庐与祥庐，接着是北区宿舍及教工公寓。分组和楼号沿用台账。',' '.join(f'V{i:02}'for i in range(1,28))+' V34 V36 V37 V38 V43 V44 Q31'),
('avenue','过街、银杏路与北区宿舍','核对隔街相对的六、七号门、同机位季相和宿舍间的两种路面。秋色视图为示意。','G10 D21 D22 D23 D25 D26 D27 D28 D29 D30 D34 D35 D36 D37 D38 D42 D43 D44 B56 D12 D16 D54'),
('north','三教、中至、三食堂与实训楼','沿教学区看门厅、窗带与连廊。实训楼的平面与背面仍有推断。','A04 B54 B21 B23 B25 B27 B28 B31 B32 B39 B40 B42 B43 B53 B45 B46 B47 I21 I23 I24 I31 I32 I33 I34')]
def build(n):
    tag='v'+str(n);loc=root/'05_核对'/tag
    check=read(root/f'05_核对/重开检查_{tag}.json')
    assert check['pass'] and check['sha256']==sha(root/check['path'])
    cams={r['镜号']:r for r in read(root/f'05_核对/镜头_{tag}.json')}
    # 以本版建模时的道路折线为准。保留底图原线供总图叠加，避免把估放的旧线再次画进路口。
    ledger=table(loc/'07_道路清单.csv')
    assert [r['项目名']for r in ledger]==list(read(root/'06_建模/数据/道路.json'))
    roads={r['编号']:[json.loads(r['中心线XY米']),float(r['估宽m'])]for r in ledger}
    assert len(roads)==len(ledger)
    for r in ledger:
        pts,w=roads[r['编号']]
        assert len(pts)>=2 and w>0
        for pt,key in ((pts[0],'起'),(pts[-1],'止')):
            assert max(abs(pt[i]-float(r[key+a]))for i,a in enumerate('XY'))<.002
    if n>=16:
        from garden16 import WEST,EAST
        assert roads['R46'][0][:len(WEST)]==list(map(list,WEST))
        assert roads['R61'][0][-1]==list(EAST)
    footprints=read(loc/'定位轮廓.json')
    fmt=lambda p:[[round(x,2),round(y,2)] for x,y in p]
    city=dict(land=list(map(fmt,[SOUTH,NORTH])),lakes=list(map(fmt,[west,east])),
              roads=[[fmt(q[0]),q[1]]for q in roads.values()],
              blocks=[fmt(b)for f in footprints.values()for b in f['定位轮廓']])
    rows=[];sections={};used=set()
    for alias,title,note,string in suites:
        keys=string.split()
        assert alias not in sections and len(keys)==len(set(keys))
        sections[alias]=dict(title=title,note=note,ids=keys)
        for i,k in enumerate(keys,1):
            q=cams[k];used.add(k)
            rows.append(dict(分区导览=title,顺序=i,镜号=k,镜头=q['名称'],类型=q['类型'],入口=f'三维浏览.html#tour/{alias}/{i}'))
    dump(loc/'分区导览.csv',rows)
    from 本版总图 import reviewLinks
    links=reviewLinks(loc).get('views',{})
    assert links.keys()<=cams.keys()
    data=dict(tag=tag,sections=sections,city=city,review=links)
    if n>=24:
        data['mainViews']=sorted(k for k in cams if (root/'04_预览'/tag/(k+'.jpg')).is_file())
    out=root/'07_三维/导览点.js'
    out.write_text('/* 地理数据 © OpenStreetMap contributors · ODbL 1.0。仅供核对模型。 */\nwindow.MAILU_TOURS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
    print(tag,len(suites),'组',len(rows),'次取景',len(used),'个不同机位',len(city['blocks']),'体块',len(roads),'条道路')
if __name__=='__main__':build(int(sys.argv[1]))
