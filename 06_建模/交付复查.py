"""按已保存的 .blend、重开报告、出处索引和实际渲染复查交付。可从项目内运行。
Pillow 只负责读图，缺少研究用参考原图时仍可检查 Git 副本。"""
from pathlib import Path
from hashlib import sha256
from urllib.parse import quote,unquote
from collections import Counter
import json, csv, sys, statistics, re
from PIL import Image, ImageStat
base=Path(__file__).resolve().parent
root=base.parent
out=root/'05_核对'
sys.path.insert(0,str(base/'导览'))
from 生成导览 import collect,table,read
eight='--v08' in sys.argv
seven=eight or '--v07' in sys.argv
six=seven or '--v06' in sys.argv
stage='v08' if eight else 'v07' if seven else 'v06' if six else 'v05'
if six:
    from 第六版 import collect6,batch_settings
    if eight:
        from 第八版 import collect8,batch_settings
        d=collect8()
    elif seven:
        from 第七版 import collect7,batch_settings
        d=collect7()
    else:d=collect6()
    out=out/stage
else:d=collect()
def checksum(p):
    from hashlib import file_digest
    with p.open('rb') as f:return file_digest(f,'sha256').hexdigest()
def url(p):return quote(p,safe='/:?&=_+-.#%~')
def link(text,p):return '[%s](%s)'%(text.replace('|','／').replace('[','【').replace(']','】'),p.replace(' ','%20').replace('(','%28').replace(')','%29'))
def ref(k):return link(k,d['refs'][k]['url'])
def write(n,s):(out/n).write_text(s.strip()+'\n','utf-8')
def comparison():
    st=d['stats']
    sections=['# 机位对照与偏差记录 · v05',
    '2026-12-27　·　[交互对照](../打开麦庐园_v05.html#compare/B01)　·　[逐点数据](05_照片投影点.csv)　·　[汇总与复核点](05_照片投影汇总.json)　·　[图片出处](../00_资料/逐图索引.csv)',
    '相机坐标为模型局部米制坐标。先在照片上选取跨越前后景的固定特征，再用模型中的对应点调整机位、焦距和视线。保留原画幅，单独记录参考点在模型中的投影。将原图和模型相邻显示，点击“滑动叠看”检查轮廓。校图、不同年份的照片和方案效果图分别标明。其余 38 组为定性检查，不能用叠图直接量距。',
    '## 9 组有测点的视图',
    '原图左上为坐标原点，u 向右、v 向下，单位是原图像素。距离按两坐标差的平方和开方。共 167 点，包含 109 个拟合参照、34 个端墙参照、4 个平面参照，另有 12 个留出检查、6 个轮廓复核、1 个修订复核、1 个视线复核。下表前三项偏差统计仅用前 147 点，各行独立计算。额外 20 点中有些已影响轮廓或高度选择，整组不能当作独立精度试验。',
    '|机位|参考原图|参照＋另查|中位距 px|均方根 px|中位距占图宽|参照中偏差最大的点|另查中最大值|\n|---|---|---:|---:|---:|---:|---|---|']
    for k,v in st.items():
        c=max(v['check'],key=lambda r:r[-1]) if v['check'] else None
        sections[-1]+=f"\n|{k}|{v['photo']} · {v['w']}×{v['h']}|{v['n']}＋{len(v['check'])}|{v['median']:.2f}|{v['rms']:.2f}|{v['median_perc']:.2f}%|{v['worst_label']} {v['worst']:.2f}|"+(f'{c[2]} {c[-1]:.2f}' if c else '—')+'|'
    sections.extend(['## 偏差如何解读',
    '- 图文楼 B01 同时使用楼角、台阶、环带及水塔。塔帽作为拟合点仍相差 11.37 px，E01 中的塔顶中心偏右，和庐 Y06 中只见很小的帽沿。[塔冠视线检查](02_水塔复核.md)记录了不同高度假设。E01 的 H01_01 和 C08_01 是同一照片的不同分辨率。\n- B02 的灯位和环带未参与本轮相机拟合。西灯与东灯分别偏 34.54、33.85 px，方向都是偏外、偏高。近篱可见顶面和左右侧，受视点高度影响，灯具形状也有差异。不能用门架较小的像差概括整个场景。\n- B08 前缘水池的三个检查点相差 0.78–5.86 px，后排转角塔基的差值达到 24 px。Y05 主要用平面参照辅助恢复花圃轮廓，不能推算楼高。Y08 所用 C11_09 是历史图片，暂按图文楼北立面判读。\n- 测点来自人工读图，局部树木遮挡、影像畸变、时间差、楼高和机位的相互补偿均会改变结果。没有地面测量控制点。画幅缩放后的图面偏差不能当作建筑尺寸误差或工程精度。',
    '## 全部 47 组',
    '点镜号打开模型原图，点图片编号查原文。日期沿用发布页或影像时相，查阅日 2026-12-27。研究用照片在本机的 00_资料/参考 下。仅有仓库副本时，可用来源链接与保留的点位检查。',
    '|机位与模型图|参考与日期|方式|核对结果及限制|\n|---|---|---|---|'])
    for k,r in d['pairs'].items():
        c=d['cams'][k];p=r['ref'];v=d['refs'][d['photos'][p]['src']]
        sections[-1]+='\n|'+link(k+' '+c['n'],'../'+c['img'])+'|'+link(p,v['url'])+' · '+v['date']+'|'+r['how']+'|'+r['note']+'|'
    sections.append('[机位参数](镜头.json)　·　[待核分项](07_分项台账.csv)　·　[版本及几何复查](09_几何检查与版本.md)　·　[返回项目](../README.md)')
    write('08_照片对照与偏差.md','\n\n'.join(sections))
def geometry():
    buildings=read('06_建模/数据/建筑.json')
    checks=read('05_核对/地表检测_v05.json')
    areas=table('05_核对/04_修订量级.csv')
    g=read('06_建模/数据/范围与场地.json')
    def area(a):return abs(sum(x*q-y*p for (x,y),(p,q)in zip(a,a[1:]+a[:1]))*.5)
    mu=sum(area(g[k]) for k in ('南区','北区'))*.0015
    blocks=buildings['S4.01']['blocks']
    ax=[area(b['poly'])*b['n'] for b in blocks]
    distances=[abs(float(a['相差%']))for a in areas]
    lines=['# 几何、版本和覆盖范围复查 · v05','[全校整合工程](../03_全校/麦庐园_v05_全校整合.blend)　·　[原始底图叠加](底图_轮廓叠加.png)　·　[实体视口](视口_全校实体模式.png)　·　[机位对照](08_照片对照与偏差.md)',
    '## 分阶段打开及复查',
    '2026-12-27 使用本机 Blender 4.5.18 LTS 在新进程分别打开各文件，禁用自动脚本，检查单位、可见物体、相机、外部引用与几何。下表“网格”为去重后数据块数。面数不重复计算实例，也不代表渲染细分后的三角形数。点击阶段查看重开报告。',
    '|阶段|可编辑工程|MB|对象|网格|基础面数|建筑及门组|相机|重开|\n|---|---|---:|---:|---:|---:|---:|---:|---|']
    for a in d['editions']:
        k=a['id'];r=read('05_核对/重开检查_'+k+'.json')
        assert r['pass'] and checksum(root/a['path'])==a['sha']
        lines[-1]+='\n|'+link(k,'重开检查_'+k+'.json')+'|'+link(a['title'],'../'+a['path'])+f"|{a['size']}|{a['objects']:,}|{a['meshes']}|{a['faces']:,}|{a['groups']}|{a['cams']}|通过|"
    lines+=['最新阶段有 4,457 个可见网格对象、148 个集合、192 种材质和 4 盏灯。实例计入后为 12,538,294 个基础面。无外链模型、纹理文件依赖或自动运行脚本。默认相机 E24。按编号选中对象，查看自定义属性。Z9 存放 97 条比对线，默认隐藏且不参与成图。用小键盘 7 查看正北，再开启该集合的眼睛。','另以[重建副本](../06_建模/重建副本.ps1)在独立工作目录生成 v05 并重新打开。[副本复查](副本重建复查_v05.json)与主文件的对象、网格、面数、相机、分组和范围一致。Blender 内部保存信息会变化，不用二进制哈希判断两次构建是否完全相同。','## 比例、区域和对照',
    f"坐标原点在 115.81165° E、28.73051° N，以 WGS84 在校区附近局部展开。X 向东，Y 向北，Z 向上，1 单位为 1 m。南门相对标高 0 m，明德约 4.8 m、至善约 7.8 m、北区约 5.55 m。地坪和坡面为重建假设，不能与国家高程直接换算。",
    f"{ref('M01')} 供地物认名与区位核对，{ref('OSM')} 供道路和轮廓，{ref('I01')} 为 2025-04-03 的影像，标称分辨率 0.34 m，精度字段 8.47 m。只用于目视复核。南区工作多边形约 {area(g['南区']):,.1f} ㎡、北区约 {area(g['北区']):,.1f} ㎡，共约 {mu:.2f} 亩，较 {ref('M03')} 所列 877.58 亩高 {(mu/877.58-1)*100:.2f}%。北区西南侧缺口留在范围外。临街用地和产权线的统计边界未知，不能按该差值整体缩放。",
    '底图逐项检查 105 条 way，其中建筑 42、道路 41、绿地 7、场地 6、球场 4、水域 2、边界 2、行政线 1。101 条按组对应，2 条结合照片拆分，1 处旧绿地与建设区冲突，1 条行政线不生成实体。Z9 显示其中 97 条位置线，不含 7 条绿地及 1 条行政线。[逐项覆盖表](06_底图逐项覆盖.csv)可查原始标识符。',
    f"[178 条台账](07_分项台账.csv)包括 52 组建筑、4 组校门、62 项道路、17 个停车组、13 项绿化、9 项广场、8 项待核、5 项运动场区、4 项水景、2 项景观和 2 项边界。建筑与门共拆成 {sum(len(b['blocks'])for b in buildings.values())} 个体块。合组、连廊和附房使分组数与楼栋统计口径不同。",
    '• [道路](07_道路清单.csv)按中心线估长。校内车道 30 条约 7.271 km，步道 27 条约 3.831 km，校外参照路段 5 条约 4.470 km。包含分段和重复经过交叉口的路段。\\n• 西篮球场 18 片，东网球场 10 片，北区篮球场 7 片。田径场按 400 m 八道假设，另有独立足球场。场线与器材位置未实测。\\n• [非机动车区域](../06_建模/数据/非机动车示意.csv)含 208 个示意位、163 辆示意车。林木也依分区假设布置，不应用为资产数量。'.replace('\\n','\n').replace('• ','- '),
    '## 占地、层数与面积的差别',
    f"{ref('A20')} 为 2020 年物业项目数据，按建筑、场地和服务范围列数。以模型每层轮廓的并集估量，未按建筑计容办法计算。[修订后 29 项检查](04_修订量级.csv)的绝对相差中位数约 {statistics.median(distances):.1f}%。最大单项为大学生活动中心。原始估量另见[早期表](03_面积量级.csv)。",
    '### 大学生活动中心 S4.01',
    '|模型部分|长宽估计 m|层数假定|分开计算 ㎡|\n|---|---:|---:|---:|']
    for a,b in zip(ax,blocks):
        lines[-1]+=f"\n|{b['name']}|{b['ab'][2]} × {b['ab'][3]}|{b['n']}|{a:,.2f}|"
    lines += [f"各部分相加约 {sum(ax):,.2f} ㎡，逐层合并相交区后约 5,676.5 ㎡，比物业表 3,454 ㎡高 64.3%。只算北楼约 {ax[0]:,.2f} ㎡，接近表内数值。两侧外廊和南过厅的归属及计算方法没有证据，不能仅据接近程度认定统计范围。模型保留航拍可见的整体轮廓和中庭。",
    '礼堂 S4.02 同法约 8,281.4 ㎡，物业表为 9,926 ㎡。两组直接相加约 13,957.9 ㎡，与两条物业记录相加 13,380 ㎡相差约 4.3%。此处只是对分界解释的敏感性检查，不作联合面积的核定。两侧外廊的投影与礼堂雨棚部分重叠。',
    '湖面描绘与物业管理面积也不能等同。模型两湖水面约 2,686 与 1,912 ㎡。物业清单所列水域管理范围为 8,446 ㎡，岸带、其他水体及年代影响未明，保留按岸线重建的模型。',
    '## 地表、树木与连廊',
    '根据[地表检测](地表检测_v05.json)，3,389 个树干中心在所检查的建筑、硬质场地、车行道及水面范围内没有疑点。该检查不包含枝条、树冠及所有地下构件。出现下列 12 处投影相交。前 3 处属于活动中心外廊、礼堂架空雨棚与通道，其余 9 处为宿舍的相连门厅或端部连廊。这些是用于追查的平面相交记录，不能证明全部三维净空符合规范。',
    '\n'.join('- '+a for a in checks['base_hits']),
    '下表列出体块边界顶点中地面高于基准 0.55 m 或低于基准 0.75 m 以上的 9 个体块，差值为地面减去分组基准。可见基础、局部台阶与入口还需带高程的实景核定。假山单独检查，见[山体和塔基](林地_地形复查.json)。',
    '|分组|体块|最低差 m|最高差 m|\n|---|---|---:|---:|'+''.join(f'\n|{k}|{n}|{x:+.2f}|{y:+.2f}|'for k,n,x,y in checks['levels']),
    '## 仍待核实',
    f"北区新宿舍按 {ref('N01')} 和 {ref('N05')} 处理，栋号对应顺序及背面仍有估计。数字经济实训大楼按 {ref('N02')} 方案与施工资料重建，不据此确认竣工状态。校内除下列 8 项外，各个条目也有自己的限制。",
    '|编号|问题|当前处理|还缺什么|\n|---|---|---|---|'+''.join(f"\n|{r['id']}|{r['title']}|{r['done']}|{r['left']}|"for r in d['records']if r['kind']=='待核'),
    '[图面偏差](08_照片对照与偏差.md)　·　[资料目录](../00_资料/参考资料索引.md)　·　[回到项目](../README.md)']
    write('09_几何检查与版本.md','\n\n'.join(lines))
def sightline_review():
    prefix='05_核对/v08/Q05_街口视线'
    raw=table(prefix+'.csv')
    m=read(prefix+'.json')
    page=(out/'街口视线.html').read_text('utf8')
    payload=json.loads(re.search(r'<script type="application/json" id="payload">(.*?)</script>',page,re.S)[1])
    assert '<img src="data:' not in page and 'base64,' not in page
    assert m==payload['info'] and m['机位']=='Q05' and m['资料']=='E83_03'
    assert len(raw)==m['取样数']==len(payload['points'])==2183
    assert m['回投最大计算误差px']<.01
    old=m['v07穿透玻璃后'];middle=m['隐藏近桥后'];latest=m['v08穿透玻璃后']
    for name,item in [('v07首面',m['v07首面']),('v07略过玻璃',old),('仅隐藏近桥',middle),('v08略过玻璃',latest)]:
        assert Counter(q[name]for q in raw)==item
    assert not any('近桥' in k for k in middle)and not any('桥'in k for k in latest)
    assert not any('玻璃' in k for row in [old,middle,latest]for k in row)
    rows=m['平移试算']
    assert len(rows)==13 and len({tuple(r['偏移'])for r in rows})==13
    assert all(q['旧近桥实体']>0 and q['v07净空']<q['隐藏近桥净空']<q['v08净空']for q in rows)
    k=rows[0]
    assert k['偏移']==[0,0]and k['旧近桥实体']==old['近桥板']+old['近桥栏框']
    assert [k['v07净空'],k['隐藏近桥净空'],k['v08净空']]==[old['天空'],middle['天空'],latest['天空']]
    assert len(set((q['u'],q['v'])for q in raw))==len(raw)
    symbols={'天空':'S','近桥板':'D','近桥栏框':'R','近桥玻璃':'G','外廊栏框':'L','外廊玻璃':'E','两翼':'W','食堂':'F','远桥':'B','其他':'O'}
    for (u,v,overlay),r in zip(payload['points'],raw):
        assert (u,v)==(int(r['u']),int(r['v'])) and 0<=u<640 and 0<=v<481
        assert overlay==''.join(symbols[r[col]] for col in ['v07首面','v07略过玻璃','仅隐藏近桥','v08略过玻璃'])
    assert len(payload['images'])==4
    assert payload['photoId']==next(q['SHA256']for q in table('00_资料/逐图索引.csv')if q['图片ID']=='E83_03')
    for i,name in enumerate(payload['images']):
        file=(out/name).resolve()
        assert root in file.parents
        if not i:
            if file.exists():assert checksum(file)==payload['photoId']
            continue
        with Image.open(file)as im:
            im.load()
            assert im.format=='PNG' and abs(im.width/im.height-640/481)<.002
            assert ImageStat.Stat(im.convert('L').resize((68,68))).stddev[0]>8
    return {'来源':m['资料'],'视线':len(raw),'偏移试算次数':len(rows)-1,'中心投影':k,'未合位置':len(raw)-latest['天空'],'范围':m['限制']}

def validate():
    from html.parser import HTMLParser
    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.paths=[]
        def handle_starttag(self,tag,attrs):self.paths.extend(v for k,v in attrs if k in ['href','src']and v and not v.startswith(('#','http')))
    paths=Links()
    archive=root/f'打开麦庐园_{stage}.html'
    html=(archive if not eight and archive.exists() else root/'打开麦庐园.html').read_text('utf8')
    paths.feed(html)
    if six:
        current=eight or not archive.exists()
        if current:paths.feed((root/'三维浏览.html').read_text('utf8'))
        if seven:
            from 校订 import study
            changes=(root/('商街与生肖.html' if eight else '商街与生肖_v07.html')).read_text('utf8')
            if eight:assert changes==study(d)
            paths.feed(changes)
            comparisons=json.loads(re.search(r'<script type="application/json" id="study">(.*?)</script>',changes,re.S)[1])
            assert len(comparisons)==(19 if eight else 11) and sum(k.startswith('K')for k in comparisons)==7
            for k,pair in comparisons.items():
                assert pair['pair'] in d['pairs'] and pair['old']!=pair['new']
                for slot in ('old','new','thumb'):
                    imagePath=root/pair[slot]
                    assert imagePath.resolve().is_relative_to(root) and imagePath.is_file()
                    with Image.open(imagePath)as im:
                        im.load()
                        assert ImageStat.Stat(im.convert('L').resize((55,55))).stddev[0]>8,(k,slot)
                if k.startswith('K'):assert not d['cams'][k]['previous']['moved']
            assert read('05_核对/v07/方向补记前后比对.json')['一致']
            if eight:
                assert read('05_核对/v08/主工程与复建副本比对.json')['一致']
                assert len([k for k in comparisons if k.startswith('Q')])==8
                assert len({q['old']for q in comparisons.values()if q['group']=='东段街口'})==8
        meta=read(f'05_核对/{stage}/三维浏览数据.json')
        if current:assert checksum(root/'07_三维/校区数据.js')==meta['浏览数据SHA256']
        assert meta['原件SHA256']==d['editions'][-1]['sha']
        assert meta['可定位项目']==sum(isinstance(a['xy'][0],(int,float)) and isinstance(a['xy'][1],(int,float))for a in d['records'])
    snapshot=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',html,re.S)[1])
    if not eight: # 历史图册的图题、改造年代及推断说明以当时快照保留。
        for key in ('photos','refs'):
            assert set(d[key])==set(snapshot[key])
            for i,row in snapshot[key].items():
                assert all(row[k]==d[key][i][k] for k in row if k not in ('label','note'))
            d[key]=snapshot[key]
    assert snapshot==d,'图册数据与台账不一致'
    missing=[]
    def lookup(b,s):
        t=s.partition('#')[0]
        if t.startswith(('https:','http:','mailto:'))or not t:return
        p=(b/unquote(t)).resolve()
        if not p.is_relative_to(root)or not p.exists():missing.append(p.relative_to(root).as_posix() if p.is_relative_to(root)else '非项目路径')
    for p in paths.paths:lookup(root,p)
    docs=[root/'README.md',*sorted((root/'05_核对').glob('*.md')),root/'00_资料/参考资料索引.md']
    if six:docs+=sorted(out.glob('*.md'))
    links=0
    for f in docs:
        for rel in re.findall(r'\]\(([^)]+)\)',f.read_text('utf-8-sig')):
            links+=1
            lookup(f.parent,rel)
    # 首次运行时清单及检查结果在结尾写入。只延后检查这两个由本过程生成的文件。
    if six:
        later=[p for p in missing if p in [f'05_核对/{stage}/10_预览清单.csv',f'05_核对/{stage}/11_交付复查.json']]
        missing=[p for p in missing if p not in later]
    assert not missing,missing[:25]
    files={a.stem.split('_')[0]:a for a in (root/'04_预览').glob('*.png')}
    assert len(files)==113
    if six:
        if seven:files.update({a.stem.split('_')[0]:a for a in (root/'04_预览/v06').glob('*.png')})
        if eight:files.update({a.stem.split('_')[0]:a for a in (root/'04_预览/v07').glob('*.png')})
        latest={a.stem.split('_')[0]:a for a in (root/'04_预览'/stage).glob('*.png')}
        assert set(latest)==set(batch_settings())
        for k,v in latest.items():
            ob=d['cams'][k]
            if k in files:assert files[k]==root/ob['previous']['img']
        if seven:
            for k,c in d['cams'].items():
                if 'previous' not in c:continue
                alt=c['previous']
                with Image.open(root/alt['img'])as b:
                    assert b.size==(alt['w'],alt['h']) and ImageStat.Stat(b.convert('L').resize((58,58))).stddev[0]>8,k
        files.update(latest)
    assert set(files)==set(d['cams'])
    for v in d['editions']:
        assert checksum(root/v['path'])==v['sha'],v['id']
    if six:
        assert checksum(root/f'06_建模/数据/树点_{stage}.csv')==checksum(root/'06_建模/数据/树点_v05.csv')
        checks=table(f'05_核对/{stage}/07_分项台账.csv')
        bykey={q['id']:q for q in d['records']}
        for q in checks:
            row=bykey[q['编号']]
            assert q['建议镜号']==row['views'] and q['已建或已记录']==row['done'] and q['未核与待完成']==row['left'],q['编号']
        assert len(checks)==len(bykey)==178
    thumbs=list((root/'04_预览/导览缩图').glob('*.jpg'))
    assert len(thumbs)==113
    if six:thumbs=[root/a['thumb']for a in d['cams'].values()]
    verified=[]
    for code,cam in sorted(d['cams'].items()):
        path=root/cam['img'];th=root/'04_预览/导览缩图'/f'{code}.jpg'
        if six:th=root/cam['thumb']
        assert files[code]==path,(code,files[code],path)
        with Image.open(path)as im:
            assert im.format=='PNG'and im.size==(cam['w'],cam['h']),path
            im.verify()
        with Image.open(path)as im:
            im.load()
            small=im.resize((72,72)).convert('L')
            info=ImageStat.Stat(small)
            v=info.stddev[0]
            assert v>8 and 10<info.mean[0]<244,(code,info.mean,v)
        with Image.open(th)as im:
            assert im.format=='JPEG' and im.width>=180 and abs(im.width/im.height-cam['w']/cam['h'])<.03,(th,im.size)
            im.verify()
        verified.append([code,cam['n'],cam['w'],cam['h'],round(info.mean[0],2),round(v,2),cam['img'],th.relative_to(root).as_posix(),path.stat().st_size,checksum(path),d['pairs'].get(code,{}).get('ref',''),cam['source'],cam['baseW'],cam['baseH'],cam['pct']])
        if six:verified[-1]+=[cam['edition'],cam['layer'],cam.get('samples',''),cam.get('previous',{}).get('img','')]
    assert len({r[9]for r in verified})==len(verified)
    raw=table('00_资料/逐图索引.csv');local=0
    if not eight:raw=[r for r in raw if r['出处ID'] not in ('E81','E82','E83','E94')]
    if not seven:raw=[r for r in raw if r['图片ID']!='P25_06']
    for r in raw:
        assert r['出处ID'] in d['refs']
        p=root/'00_资料'/r['本地']
        if p.exists():
            local+=1;assert checksum(p)==r['SHA256'],p
    assert local in [0,len(raw)],f'研究原图有缺项 {local} / {len(raw)}'
    assert len(d['records'])==len(set(a['id'] for a in d['records']))==178
    assert (len(raw),len(d['refs']))==((141,58) if eight else (132,53) if seven else (131,50))
    assert {i['镜号']for i in table((out/'05_照片投影点.csv').relative_to(root))}==set(d['stats'])
    assert sum(v['n']+len(v['check'])for v in d['stats'].values())==(239 if eight else 203 if seven else 191 if six else 167)
    for k,a in d['marks'].items():
        assert all(0<=p['u']<=d['stats'][k]['w'] and 0<=p['v']<=d['stats'][k]['h'] for p in a)
    counts=Counter(r['kind']for r in d['records'])
    p=read('05_核对/重开检查_v05.json');q=read('05_核对/副本重建复查_v05.json')
    if six:
        p=read(f'05_核对/重开检查_{stage}.json');q=read(f'05_核对/{stage}/副本重建复查_{stage}.json')
        assert p['layers']==q['layers'] and p['atrium']==q['atrium']
    for k in ['objects','meshObjects','meshData','visibleMeshes','polygons','instancePolygons','collections','groups','cameras','bounds','guide','pass']:assert p[k]==q[k],k
    with (out/'10_预览清单.csv').open('w',encoding='utf-8-sig',newline='') as f:
        wr=csv.writer(f);wr.writerow('镜号 名称 宽 高 亮度均值 亮度标准差 正式相对路径 缩图相对路径 字节数 SHA256 对照图 机位参考 相机建议宽 相机建议高 输出倍率%'.split()+(('出图阶段 视图层 采样上限 前一版对照' if seven else '出图阶段 视图层 采样上限_v06 同角度初版').split() if six else []))
        wr.writerows(verified)
    result={'版本':'v05','查阅批次':'2026-12-27','阶段工程与重开哈希相符':len(d['editions']),'副本结构复核一致':True,'主工程':p['path'],'SHA256':p['sha256'],'图册数据与台账相符':True,'模型渲染通过解码与尺寸检查':len(verified),'不同文件哈希':len({r[9]for r in verified}),'全校PNG合计字节':sum(r[8]for r in verified),'导览缩图':len(thumbs),'来源':len(d['refs']),'逐图':len(raw),'本机研究用原图校验通过':local,'对照数':len(d['pairs']),'有点位的视图':len(d['stats']),'点数':sum(map(len,d['marks'].values())),'台账':len(d['records']),'各类条目':counts,'总图原始线':len(d['ghost']),'文档链接检查范围':[v.relative_to(root).as_posix()for v in docs],'Markdown链接总数':links,'图册静态路径':len(paths.paths),'本地失效路径':missing,'限制':'检查文件指向、尺寸、解码、亮度、记录和重开报告。不能据此证明测绘精度。外部网页未包含在离线路径检查中。'}
    assert len(d['ghost'])==97
    if six:
        result.update(版本=stage,本次新出图=len(latest),沿用前版=len(files)-len(latest),精修新增机位=8 if eight else 13 if seven else 8,同角度前后版对比=sum('previous' in c for c in d['cams'].values()),参照数=sum(a['n']for a in d['stats'].values()),另查数=sum(len(a['check'])for a in d['stats'].values()),分层=p['layers'],树点与前版一致=True)
    if six:
        result.update(三维浏览数据校验相符=True,三维定位条目=meta['可定位项目'],三维源网格=meta['网格数'],三维源对象=meta['原始几何对象'])
    if seven:
        a=read(f'05_核对/{stage}/商街与生肖几何检查.json')
        assert a['通过'] and len(a['各项'])==(22 if eight else 13) and len(meta['十二生肖'])==12
        sources=['05_核对/v08/东段机位取样_v07.csv','05_核对/v08/东段机位取样_v08.csv'] if eight else ['05_核对/v07/商街机位取样.csv']
        for source in sources:
            missing_views=[q['机位']for q in table(source) if sum(int(v) for k,v in q.items() if '命中' in k) and q['机位']not in latest]
            assert not missing_views,missing_views
        if eight:
            assert meta['网页材质数']==p['materials']
            result['东段复建全量几何相符']=True
            result['东段原桥位外廊与街心竖向射线']=sum(q['详情']['样本']for q in a['各项'] if '垂直射线' in q['检查'])
            assert result['东段原桥位外廊与街心竖向射线']==402
            result['东段轮廓点']=sum(v['n']for k,v in d['stats'].items()if k.startswith('Q'))
            assert result['东段轮廓点']==36
            result['Q05广场端天空复查']=sightline_review()
        result['商街与组雕几何检查通过']=len(a['各项'])
        result['位置校订页对照组数']=len(comparisons)
        result['另行补拍']=sorted(k for k in comparisons if k.startswith('L'))
        result['方向补充前后几何与机位相符']=True
        result['带前版对照的视图']=result.pop('同角度前后版对比')
        result['同角度前后版对比']=sum('previous' in c and not c['previous'].get('moved') for c in d['cams'].values())
        result['对照中机位变化']=sorted(k for k,c in d['cams'].items()if c.get('previous',{}).get('moved'))
        assert result['同角度前后版对比']+len(result['对照中机位变化'])==result['带前版对照的视图']
    write('11_交付复查.json',json.dumps(result,ensure_ascii=False,indent=2))
    if six:assert all((root/p).is_file() for p in later)
    assert (out/'10_预览清单.csv').is_file() and (out/'11_交付复查.json').is_file()
    print('OK',len(files),'preview images',len(thumbs),'thumbnail images',len(d['records']),'records',links,'links',local,'references kept locally')
if __name__=='__main__':
    if not six:comparison();geometry()
    validate()

