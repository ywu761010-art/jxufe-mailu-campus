"""离线总图由本版相机、核对结果、定位轮廓和历次来源生成，沿用 v09 的交互与初始台账。
运行 python -X utf8 06_建模/导览/本版总图.py 24 。不会读取用户照片或修改旧版图册。
"""
import collections,hashlib,json,math,re,sys,statistics
from pathlib import Path
from 全景 import root,base,table,read,sha
sys.path.insert(0,str(base.parent))
from 对照册 import pages
def text(p):return p.read_text(encoding='utf-8-sig')
def cleanURL(u):
    if u.startswith(('http://','https://')):return u
    v=u.lstrip('./')
    return v if v and v.startswith(('00_资料/','01_白模/','05_核对/')) and (root/v).is_file() else ''
def reviewLinks(ver):
    # 条目会同时涉及楼组和景观。先按镜号精确查找，否则回到台账编号下的第一项。
    index=ver/'修订回看.csv'
    if not index.exists():return {}
    byView={};byOwner={}
    for r in table(index):
        slug=r['回看'].split('#')[-1]
        assert re.fullmatch('[a-z-]+',slug),slug
        for o in r['关联台账'].split():byOwner.setdefault(o,slug)
        for k in r['镜头'].split():byView.setdefault(k,slug+'/'+k)
    return dict(views=byView,items=byOwner)

def prior_notes(stage):
    """与对位试片.py 中只作用于旧工程副本的调整一致。"""
    memo={}
    for period in range(10,stage+1):
        for r in table(root/f'05_核对/v{period}/镜头对照说明.csv'):
            code=r['镜号'];why='';shift=False
            if r.get('同位上版')=='随座':
                shift=True
                why='旧镜头跟随旧像座平移。'if period==11 else '旧镜头随旧像座移动，并调整了高度和焦距。'
            elif period==14 and '对照旧地坪时' in r['边界']:
                shift=True
                why='旧模型没有同样的落差。'+r['边界'].split('对照旧地坪时，')[-1]
            elif period==18 and code in ('Q33','Q36')or period==19 and code=='H34':
                why='旧版机位受树冠遮挡，仅此张旧图临时隐去近处树木。'
            elif period==23 and code=='R17':why='旧版楼板挡住了画面下部。'
            if why:memo[(period,code)]=dict(reframed=shift,oldNote=why)
    return memo

def assemble(stage=24,*,draft=False):
    adjusted=prior_notes(stage)
    seed=text(root/'打开麦庐园_v09.html')
    data=json.loads(seed.split('<script id="data" type="application/json">',1)[1].split('</script>',1)[0])
    tag='v'+str(stage);ver=root/'05_核对'/tag
    model=read(root/f'05_核对/重开检查_{tag}.json')
    assert model['pass'] and sha(root/model['path'])==model['sha256']
    data.update(latest=tag,editionTitle=pages[stage][1],file=model['path'])
    editions=data['editions'];photos=data['photos'];refs=data['refs'];prev=data['cams']
    pairs=data['pairs']
    # 旧点位仍可在原图册查阅，不把历史统计套在今天的新画面上。
    for c in pairs.values():
        c['how']='历史构图'
        c['note']='源自 v09 的观察方向。旧版本的逐点偏差保留在历史图册。'
    evidence={};albums={}
    for n in range(10,stage+1):
        prefix=f'v{n}';src=root/'00_资料'/prefix
        checked=read(root/f'05_核对/重开检查_{prefix}.json')
        assert checked['pass']and (root/checked['path']).is_file()
        editions.append(dict(id=prefix,title=pages[n][1],path=checked['path'],size=checked['MB'],
              objects=checked['objects'],meshes=checked['meshData'],cams=checked['cameras'],
              sha=checked['sha256'],groups=checked['groups'],faces=checked['polygons']))
        def code(k):return 'U19' if n==13 and k=='U15' else k
        for r in table(src/'来源表.csv'):
            k=code(r['ID'])
            refs[k]=dict(name=r['来源'],date=r['时间'],region=r['区域'],url=cleanURL(r['URL']),note=r['用途与限制'],retrieved=r['查阅日UTC'])
        for r in table(src/'逐图索引.csv'):
            key=r['图片ID'];u=code(r['出处ID'])
            onsite=bool(re.fullmatch('F[0-9]{3}',key))
            if onsite:assert not any(r[k] for k in ('本地','SHA256','原图','页面'))
            assert u in refs
            photos[key]=dict(label=r['对应区域'],local='',dimensions=r['宽高'],src=u,onsite=onsite)
        for r in table(base.parent/f'视角{n}.csv'):
            k=r['镜号'];evidence[k]=r
            albums[k]=dict(book=f'{n}_{pages[n][0]}.html#{k}',web=r['三维位置'],stage=n,owner=r['对象'],refs=r['对应图'])
    for a in photos.values():a['local']=''
    for r in refs.values():r['url']=cleanURL(r['url'])
    # 版本 13 起，个人拍摄只显示编号与现场观察，不向外站请求照片。
    assert sum(int(v.get('onsite',False))for v in photos.values())==154
    cameraPage=text(root/'07_三维/现场视角.js')
    extra=text(root/'07_三维/场景.js')
    presets=set(json.loads(cameraPage.split('window.MAILU_BOOKS=')[1].strip().rstrip(';')))
    presets.update(re.findall(r"preset\([^,]+,'([A-Z]\d\d)'",extra))
    presets.update(f'V{q:02d}'for q in range(1,53))
    records={q['id']for q in data['records'] if not q['id'].startswith('Q')}
    for k,r in albums.items():
        if r['web'] not in presets|records:r['web']=r['owner'] if r['owner'] in records else ''
    data.update(albums=albums,field=list(albums),marks={},stats={},walk={})
    # 先取区域专题。全校概览仅为尚未安排专题的机位补位。
    if stage>=23:
        data['review']=reviewLinks(ver)
        tours=table(ver/'分区导览.csv')
        for r in sorted(tours,key=lambda v:'/highlights/' in v['入口']):
            data['walk'].setdefault(r['镜号'],[r['入口'],r['分区导览']])
    geo=read(ver/'重开复核.json')
    assert geo['通过']
    fit=collections.defaultdict(list)
    for r in table(ver/'实景对位点.csv'):fit[r['镜号']].append(r)
    for k,r in evidence.items():
        points=fit[k]
        if points:photo=points[0]['照片']
        elif r['对应图'].strip():photo=r['对应图'].split()[0]
        elif k in ('P31','P33'):photo='F049'
        elif k in ('Z18','Z19','Z20','Z21','Z22'):photo='F002'
        else:continue
        assert photo in photos,(k,photo)
        note=r['观察项']+r['边界']
        if photo=='F002'and k.startswith('Z'):note='补拍支持本组在街口一侧的相对位置。个别轮廓受遮挡，背面未核，不能据此确定所有个体的细部。'
        if photo=='F049'and k in ('P31','P33'):note='西口保留集中在一侧的两轮车和通向院内的通路。停车数量和通道宽度按照片估计。'
        if k=='D45' or stage<24 and k in ('D46','D47','D48'):
            note='老子像在东口横路内侧，题名面向路，背向园内。位置按使用者圈选和口述修正，座高与离路距离估计。'
        pairs[k]=dict(ref=photo,how='本版投影' if points else '外观参照',note=note)
        if points:
            assert all(p['照片']==photo for p in points)
            marks=[dict(name=p['手读特征'],tag='参照'if float(p['参考权重'])>0 else '另查',
                        u=round(float(p['参考u']),2),v=round(float(p['参考v']),2),
                        x=round(float(p['渲染u']),2),y=round(float(p['渲染v']),2),d=round(float(p['偏差像素']),2))
                   for p in points]
            rec=geo['取样对位'][k]
            assert rec['点数']==len(points) and photo==rec['原图']
            w,h=rec['宽高']
            main=[m for m in marks if m['tag']=='参照'];others=[m for m in marks if m['tag']=='另查']
            dist=[m['d']for m in main];median=rec['观测点中位及最大像素'][0]
            data['marks'][k]=marks
            data['stats'][k]=dict(photo=photo,w=w,h=h,n=len(main),median=median,
                rms=round(math.sqrt(statistics.mean([x*x for x in dist])),2),
                worst=max(dist),worst_label=max(main,key=lambda m:m['d'])['name'],
                median_perc=round(median*100/w,2),check=others,
                validation=rec['留看点中位及最大像素'][0]if others else None)
    assert set(data['stats'])==set(geo['取样对位'])
    data['pairs']={k:pairs[k]for k in dict.fromkeys([*tablekeys(base.parent/f'视角{stage}.csv'),*reversed(evidence),*pairs])}
    data['editions']=list(reversed(editions))
    # 按册页记录追溯早期同组视角，检查当前相机是否仍与拍摄该组图时一致。
    stages={v:{r['镜号']:r for r in read(root/f'05_核对/镜头_v{v}.json')} for v in range(10,stage+1)}
    cams={};prior={r['镜号']:r for r in read(root/'05_核对/镜头_v09.json')}
    rendered={q['机位']:q for q in table(ver/'全景镜头.csv')}if not draft else {}
    def keyframe(r):return [r[k] for k in ('位置','旋转','焦距mm','正交画幅m','偏移X','偏移Y')]
    for r in read(root/f'05_核对/镜头_{tag}.json'):
        k=r['镜号'];w,h=r['宽'],r['高'];meta=rendered.get(k)
        if draft:
            test=root/f'04_预览/{tag}/{k}.jpg'
            if not test.is_file():test=next((root/f'04_预览/v{m}/{k}.jpg'for m in range(stage-1,8,-1)if(root/f'04_预览/v{m}/{k}.jpg').is_file()),root/'04_预览/v09/A01.jpg')
            f=test.relative_to(root).as_posix()
            meta=dict(文件=f,缩略=f,宽=w,高=h,分辨率百分比=100,采样上限=0)
        assert meta,k
        c=dict(n=r['名称'],img=meta['文件'],thumb=meta['缩略'],w=int(meta['宽']),h=int(meta['高']),
               edition=tag,pct=int(meta['分辨率百分比']),baseW=w,baseH=h,lens=r['焦距mm'],projection=r['类型'],
               source=r['参考'],ev=r['曝光补偿EV'],p=r['位置'],scale=r['正交画幅m'],layer=r['视图层'],samples=int(meta['采样上限']or 0))
        if stage==24 and not draft:
            c['method']=meta['渲染方式']+(' · '+meta['每边超采样']+'×'+meta['每边超采样']if meta['每边超采样']else '')
        pairStage=albums.get(k,{}).get('stage',stage)
        before=root/f'04_预览/v{pairStage}/前版/{k}.jpg'
        if before.exists() and keyframe(r)==keyframe(stages[pairStage][k]):
            from PIL import Image
            with Image.open(before)as im:w0,h0=im.size
            c['previous']=dict(edition='v%02d'%(pairStage-1),img=before.relative_to(root).as_posix(),w=w0,h=h0,
                               n=r['名称'],p=c['p'],moved=False,pct=round(100*w0/w),setYear=pairStage)
            if (pairStage,k)in adjusted:
                note=adjusted[pairStage,k]
                c['previous'].update(note,moved=note['reframed'])
                if note['reframed']:c['previous'].pop('p',None)
        elif k in prev:
            c['previous']={q:b for q,b in prev[k].items()if q not in ('previous','thumb')}
            c['previous']['moved']=keyframe(prior[k])!=keyframe(r)
        cams[k]=c
    assert len(cams)==model['cameras'] and set(pairs)<=set(cams)
    if not draft:assert rendered.keys()==cams.keys()
    data['cams']=cams
    keyed={r['id']:r for r in data['records']}
    outlines=read(ver/'定位轮廓.json')
    ledger=table(ver/'07_分项台账.csv')
    assert set(r['编号']for r in ledger)==keyed.keys()
    for line in ledger:
        k=line['编号'];r=keyed[k];val=lambda t:float(t)if t else ''
        r.update(title=line['名称'],region=line['区域'],kind=line['类别'],
                 xy=[val(line[f'局部{a}米'])for a in 'XY'],z=val(line['基底或点位地表相对Z米']),
                 refs=line['资料ID'],done=line['已建或已记录'],evidence=line['证据限度'],
                 left=line['未核与待完成'],views=line['建议镜号'])
        if line['层数说明']:r['levels']=line['层数说明']
        if k in outlines:
            r.update(parts=int(line['体块']),outline=outlines[k]['定位轮廓'])
            assert r['parts']==len(r['outline'])
        if line['类别']in ('校门','建筑'):assert k in outlines
        assert set(r['views'].split())<=cams.keys(),(k,r['views'])
    if stage>=23:
        correction=read(ver/'重开复核.json')['南园更正']
        assert correction['旧座清空'] and correction['朝截图下方横路'] and correction['实有题名数量']==1
        assert math.dist(keyed['R60']['xy'],correction['座心估放'][:2])<.001
        data['inscription']=correction['从新版金字对象读取法线'][:2]
        # 三教南路先看环岛一端，避免把相邻的雕像全景当作这条路的唯一入口。
        views=keyed['R46']['views'].split()
        keyed['R46']['views']=' '.join(['B58']+[k for k in views if k!='B58'])
    paths=table(ver/'07_道路清单.csv')
    assert len(paths)==62
    for r in paths:
        keyed[r['编号']].update(path=json.loads(r['中心线XY米']),metres=float(r['折线长m']),width=float(r['估宽m']))
    assignViews(data,ver)
    return data
def tablekeys(p):
    return [q['镜号'] for q in table(p)]

def assignViews(d,ver):
    # 旧照、内景与插图分开归类。下表只作区域索引，指向同区外景不代表匹配拍摄点。
    nearby={
        'A01':'C11_08 C11_12 P21_04',
        'A02':'N08_06',
        'A03':'C03_07 M02_02',
        'A04':'C02_09 C02_12 N03_08 N91_06 N91_07 P20_16 P22_20 P20_17_f000',
        'B04':'P20_03','B45':'P22_33',
        'D14':'P21_21 P22_26','D16':'N92_11','E16':'N92_07',
        'F01':'C11_13','H16':'L91_07','H41':'C08_04','H43':'C08_05 P20_11 P22_19',
        'I21':'N12_07','J53':'C08_08','K01':'C09_08 C09_09',
        'K03':'P21_11 P22_17 Z09_06','L18':'C11_14',
        'N09':'E82_08 Z07_02 Z21_03 Z25_05',
        'Q42':'P22_16','S01':'P24_17 P24_18 P24_19 P24_22 P24_23 P24_24 P24_25',
        'S09':'P24_31 P24_32','S12':'Z26_08','S15':'P24_27','S21':'Z10_06',
        'S41':'K92_03 P22_31','S53':'P20_09_f007 P22_32',
        'T01':'L93_03','W21':'C11_15','W30':'H01_10 H02_07 P22_25'}
    other='C08_07 H01_06 N11_07 N11_08 P21_26 P24_13 P24_20 P24_21 P24_28'.split()
    area={v:k for k,labels in nearby.items()for v in labels.split()}
    counted=set()
    field={r['现场编号']:r for r in table(ver/'补拍总索引.csv')}
    for item,q in d['photos'].items():
        direct=[k for k,r in d['pairs'].items()if r['ref']==item]
        mentions=[k for k,v in d['albums'].items()if item in v['refs'].split()]
        included=[k for k,r in d['cams'].items()if any(item in (code,code.split('_f')[0])
                  for code in re.findall(r'[A-Z]\d+(?:_\d+)?(?:_f\d+)?',r['source']))]
        fi=field.get(item,{})
        q['views']=list(dict.fromkeys(fi.get('关联镜号','').split()+direct+mentions+included))
        if not q['views']:
            assert item in area or item in other,item
            q['nearby']=area.get(item,'')
            if q['nearby']:assert q['nearby']in d['cams']
        if fi:q['first']=fi['首选镜号']
        assert set(q['views'])<=d['cams'].keys()
        counted.add(item)
    assert set(area)|set(other)<=counted

def sourceIndex(d,target):
    """汇总跨阶段对应关系。保留来源ID的版本前缀，避免 v13 的 U15 与一教 U15 混淆。"""
    import csv
    def output(name,keys,rows):
        with (target/name).open('w',encoding='utf-8-sig',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(keys.split())
            w.writerows(rows)
    def listed(url):
        return url if url.startswith(('https://','http://'))else ('../../'+url if url else '')
    current=target.name
    fields={t['现场编号']:t for t in table(root/'05_核对'/current/'补拍总索引.csv')}
    photos=d['photos'];refs=d['refs'];cams=d['cams'];pairs=d['pairs']
    assert len(fields)==154 and len(photos)==379 and len(refs)==(125 if d['latest']=='v24' else 121)
    values=[];sources=[]
    groups=collections.defaultdict(list)
    for item,q in photos.items():
        assert not q['local']
        audit=fields.get(item,{})
        info=refs[q['src']]
        groups[q['src']].append(item)
        primary=[k for k,r in pairs.items()if r['ref']==item]
        krefs=q['views']
        assert set(krefs)<=cams.keys(),item
        region=audit.get('区域',info['region'])
        used=audit.get('逐项来源',q['src'])
        note=audit.get('照片所见与限制',info['note'])
        values.append([item,'现场补拍'if audit else'公开参考',q['label'],region,info['date'],info['retrieved'],q['dimensions'],
                       q['src'],used,info['name'],listed(info['url'])if not audit else '',
                       ' '.join(primary),' '.join(krefs),q.get('nearby',''),('直接关联'if krefs else '仅同区，不作对位'if q.get('nearby')else '仅归档，未用于外景定位'),note,audit.get('补充说明','')])
    for key,v in refs.items():
        detail='v13/U15'if key=='U19'else key
        sources.append([key,detail,v['name'],v['date'],v['retrieved'],v['region'],listed(v['url']),len(groups[key]),' '.join(groups[key]),v['note']])
    output('全校图像索引.csv','图号 图源 图像说明 对应区域 资料时间 查阅日UTC 宽高 总索引出处 分期出处 来源 页面或记录 主要对照镜号 全部直接关联镜号 同区示意镜号 对应关系 观察与限制 补充',values)
    output('全校来源.csv','出处 对应原编号 名称 资料时间 查阅日UTC 区域 页面或记录 图像记录数 关联图号 用途与限制',sources)
    print('跨期来源',len(sources),'图像记录',len(values),'其中有直接机位',sum(bool(q[12])for q in values))

def build(data,private=False):
    tag=data['latest'];baseurl='<base href="../../">'if private else ''
    t=text(base/'图册.html');j=text(base/'图册.js')
    def change(f,a,b):
        if a not in f:raise ValueError(a[:75])
        return f.replace(a,b)
    # 保留旧版生成器与归档入口，统一更新新首页上的地图、台账与机位。
    t=t.replace('05_核对/v09/','05_核对/'+tag+'/').replace('04_预览/v09/','04_预览/'+tag+'/')
    for a,b in [
        ('<meta charset="UTF-8">','<meta charset="UTF-8">'+baseurl),
        ('<span>v09</span>','<span>'+tag+'</span>'),
        ('03_全校/麦庐园_v09_店招校门与建筑细部.blend',data['file']),
        ('<a href="09_实地核对.html" id="fieldlink">实地核对</a>','<a href="现场总索引.html" id="fieldlink">现场索引</a>'),
        ('<button data-preset="tower">','<button data-preset="statue">老子像</button><button data-preset="qun">群庐</button><button data-preset="ying">英庐</button><button data-preset="lakeEast">东湖</button><button data-preset="cui">萃庐</button><button data-preset="tower">'),
        ('09_实地核对.html#stores/E','14_商街和食堂实景.html#S45'),
        ('<div class="tabs" id="pairOptions">','<select id="leftMode" aria-label="对照内容"></select><button id="loadLabel">选本机照片</button><input type="file" id="localReference" hidden accept="image/jpeg,image/png,image/gif,image/webp"><div class="tabs" id="pairOptions">'),
        ('<div id="juxtapose"','<p id="compareNote" role="status"></p><div id="juxtapose"'),
        ('本次核对 ↗','分区册 ↗'),('2026.12.27 查阅','2026.12.27–28 查阅'),
        ('J04 使用视图层 02，其他机位用 01。','J04 用视图层 02，V34 和 V36 用 03，V37 用 04。北区落叶期用 05，其他机位用 01。详见全景清单。'),
        ('照片对位点.csv','实景对位点.csv'),('预览检查.csv','全景镜头.csv'),
        ('<a href="打开麦庐园_v08.html">','<a href="打开麦庐园_v09.html">v09 图册 ↗</a><a href="打开麦庐园_v08.html">'),
        ('href="00_资料/逐图索引.csv">逐图清单 ↗</a>',f'href="00_资料/{tag}/全校图像索引.csv">逐图清单 ↗</a><a class="outline" href="00_资料/{tag}/全校来源.csv">来源清单 ↗</a>'),
        ('本次重点','本次修订'),('新增对位','投影核对'),
        ('<button data-theme="全校">','<button data-theme="园路">老子像与园路</button><button data-theme="宿舍">宿舍与公寓</button><button data-theme="全校">'),
        ('<div id="editionList"></div>','<div id="editionList"></div><div class="volumeLinks"><h2>分区核对册</h2><nav id="volumes"></nav></div>'),
        ('<a id="toField"','<a id="toGl" hidden>原机位 ↗</a><a id="toField"')
    ]:t=change(t,a,b)
    t=t.replace('05_核对/'+tag+'/建筑近景.csv','05_核对/'+tag+'/建筑近景.csv'if (root/f'05_核对/{tag}/建筑近景.csv').exists()else '05_核对/'+tag+'/门廊铺地.csv')
    genres=('A 总图与鸟瞰|B 校园中轴与北区|C 片区总览|D 地标与宿舍沿线|E 建筑与街道|F 构件与校园生活|G 校门与门卫|H 荟庐与西湖|I 实训楼与教学路|J 一二教与校园中轴|K 商街、生肖与萃庐|L 教学楼与工商楼|M 明德广场|N 钟楼与生肖两翼|P 停车与银杏|Q 商街、图书馆与公寓|R 楼宇近景|S 商街与食堂|T 至善广场|V 宿舍与教工公寓|W 看台与体育馆|X 高位核查|Y 重点补查|Z 生肖与钟楼').split('|')
    assert set(a[0]for a in genres)==set(k[0]for k in data['cams'])
    t=re.sub('(<select id="camArea".*?>).*?(</select>)',lambda m:m[1]+'<option value="">全部分组</option>'+''.join('<option value="'+k[0]+'">'+k.replace(' ',' · ')+'</option>'for k in genres)+m[2],t)
    t=t.replace('id="volumes"></nav>', 'id="volumes">'+''.join(f'<a href="{i}_{pages[i][0]}.html"><span>{i:02d}</span>{pages[i][1]}</a>'for i in reversed(range(10,int(tag[1:])+1)))+'</nav>')
    script=text(base/'整校导览.js')
    for a,b in [
        ("'05_核对/v09/","'05_核对/"+tag+"/"),("v.id==='v09'","v.id===data.latest"),
        ("let selected='S7.T1', chosen='D02', pair='H12'","let selected='R60', chosen='B55', pair='R15'"),
        ("...Object.keys(photos).filter(pk=>photos[pk].src===k)","...Object.keys(photos).filter(pk=>photos[pk].src===k).map(pk=>[pk,photos[pk].label,...photos[pk].views].join(' '))"),
        ("h(v.note)+'</p>'+(scenes.length?", "h(v.note)+'</p>'+referenceRows(images,q)+(scenes.length?"),
        ("Object.hasOwn(refs,id)?id:'';sourceList();","Object.hasOwn(refs,id)||Object.hasOwn(photos,id)?id:'';sourceList();"),
        ("const quickList={","const quickList={'R60':'statue','S3.03':'qun','S3.02':'ying','S3.L':'lakeEast','S2.03':'cui',"),
        ("const viewsFor=",script+"\nconst viewsFor="),
        ("实训楼方案","实训大楼"),
        ("const choose=i=>{if(!pointOn)","const choose=i=>{revealMarks();if(!pointOn)"),
        ("||ph.local,info=k+","||dropped.get(k)||ph.local,info=k+"),
        ("url=c?.img||(currentPage","url=c?.img||dropped.get(k)||(currentPage"),
        ("const tab=(url,title,cls='')=>","const tab=(url,title,cls='')=>!url?'<span class=\"muted\">本机参考</span>':"),
        ("data.field.includes(k);","data.albums[k]?.stage===Number(data.latest.slice(1));"),
        ("case '对位':return !!stats[k]?.validation;","case '对位':return !!stats[k];\n case '宿舍':return k[0]==='V'||/宿舍|公寓/.test(n);\n case '园路':return ['B55','B56','B57','B58','B59','B60','D42','D43','D44','D45','D46','D47','D48'].includes(k);"),
        ("case '东段':return k.startsWith('Q')","case '东段':return /东段|东街|惠民|街头|二食堂/.test(n)||k==='Q01'"),
        ("case '精修':return k.startsWith('S')||k.startsWith('Q')||k.startsWith('K')","case '精修':return ['N','Z','S'].includes(k[0])||(k[0]==='K'&&+k.slice(1)<=13)||(k[0]==='Q'&&+k.slice(1)<30)"),
        ("'P37'].includes(k)||/北区","'P37','B55','B56','B57','B58','B59','B60'].includes(k)||k.startsWith('I')||/北区"),
        ("match(k+' '+cams[k].n+' '+cams[k].source","match([k,cams[k].n,cams[k].source,albumText(k)].join(' ')"),
        ('href="三维浏览.html#'+"'+h(selected)",'href="三维浏览.html#'+"'+h(glFrame(chosen,selected))"),
        ('href="09_实地核对.html#'+"'+field+'\">实地核对",'href="'+"'+data.albums[field].book+'\">分区核对"),
        ('href="09_实地核对.html#'+"'+pair+'\">选本机照片对照",'href="'+"'+data.albums[pair].book+'\">分区对照册"),
        ('href="09_实地核对.html#stores/'+"'+(selected==='S7.01'?'E':'A')",'href="14_商街和食堂实景.html#'+"'+(selected==='S7.01'?'S21':'S45')"),
        ("if(!fld.hidden)fld.href='09_实地核对.html#'+k;","if(!fld.hidden)fld.href=data.albums[k].book;\n const near=$('#toGl');near.hidden=old||!active;if(!near.hidden)near.href='三维浏览.html#cam/'+k;"),


        ("'本版留点复查':'含历史测点'","'本版留点复查':'本版参照点'"),
        ('+h(q.note)+','+h(q.note)+otherRefs(pair)+'),
    ]:j=change(j,a,b)
    # 使新版左侧可切换同组旧模型、照片点位、现场记录和本机原图。
    hit=j.index('function compareImages(){\n const p=pairs[pair],photo=photos[p.ref],c=cams[pair],src=refs[photo.src];\n const original=tab(')
    j=j[:hit]+j[j.index('function compareShow(k){',hit):]
    assert j.count('function compareImages(){')==1
    j=j.replace('||dropped.get(k)||ph.local,info=k+','||ph.local,info=k+')
    if (root/'05_核对'/tag/'楼组轮廓.html').is_file():
        t=change(t,'全校编号 ↗</a>',f'全校编号 ↗</a><a href="05_核对/{tag}/楼组轮廓.html">楼组轮廓 ↗</a>')
        j=change(j," const acts='<div class=\"inlineActions\">'", """ const outlineJump=r.outline?'<a class="outlineJump" href="05_核对/'+h(data.latest)+'/楼组轮廓.html#'+h(selected)+'">轮廓复核 ↗</a>':'';
 const acts='<div class="inlineActions">'+outlineJump""")
    if data.get('review'):
        t=change(t,'橙 · 建筑　蓝 · 道路　青 · 场地及水域　玫红 · 校界','原始底图 · 橙为建筑，蓝为道路，青为水域和场地，玫红为边界。蓝线保留改动前的路口。')
        j=change(j,'  else if(active.path)hi=',"""  else if(active.id==='R60'&&data.inscription)hi=gardenFocus(active,zoom,kpx);
  else if(active.path)hi=""")
        j=change(j," const context=selected==='S7.T1'?", """ const context=selected==='R60'?'<p class="detailSec">圆点是像座中心。放大后，箭头指向题名正对的横路，青色虚线是空出的园内中径。</p>':selected==='S7.T1'?""")
        j=change(j," const links=selected==='S7.T1'?", """ const links=['R60','R46','R61'].includes(selected)?'<div class="inlineActions">'+[['R60','老子像'],['R46','环岛端砖路'],['R61','东口石路']].filter(([id])=>id!==selected).map(([id,name])=>'<a href="#map/'+id+'">'+name+'</a>').join('')+'</div>':selected==='S7.T1'?""")
        t=change(t,'全校编号 ↗</a>',f'全校编号 ↗</a><a href="05_核对/{tag}/修订回看.html">逐项回看 ↗</a>')
        j=change(j," const acts='<div class=\"inlineActions\">'", """ const revisited=data.review.views[chosen]||data.review.items[selected];
 const reviewJump=revisited?'<a class="reviewJump" href="05_核对/'+h(data.latest)+'/修订回看.html#'+h(revisited)+'">逐项回看 ↗</a>':'';
 const acts='<div class="inlineActions">'+reviewJump""")
    if data.get('walk'):
        j=change(j," const acts='<div class=\"inlineActions\">'", """ const route=data.walk[chosen]||views.map(k=>data.walk[k]).find(Boolean);
 const walkJump=route?'<a class="walkJump" title="'+h(route[1])+'" href="'+h(route[0])+'">分区导览 ↗</a>':'';
 const acts='<div class="inlineActions">'+walkJump""")
    if data.get('walk') and data['latest']=='v24':
        j=change(j,"const acts='<div class=\"inlineActions\">'+walkJump", """const stillJump=route?'<a title="逐张查看，跳过三维加载" href="'+h(route[0].replace('#tour/','#stills/'))+'">静帧导览 ↗</a>':'';
 const acts='<div class="inlineActions">'+walkJump+stillJump""")
    j=change(j,"t('#shotInfo',info);","t('#shotInfo',info+(old&&c?.oldNote?'　'+c.oldNote:''));")
    packed=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    css=text(base/'图册.css')+'\n'+text(base/'整校导览.css')
    return t.replace('@@CSS@@','<style>'+css+'</style>').replace('@@JS@@',j).replace('@@DATA@@',packed)
if __name__=='__main__':
    dev='draft'in sys.argv
    data=assemble(int(sys.argv[1]),draft=dev)
    out=(root/'工作/全册20/图册试用.html')if dev else (root/'打开麦庐园.html')
    if not dev:sourceIndex(data,root/'00_资料'/data['latest'])
    page=build(data,dev)
    assert not any(s in page for s in ('file:///','@@CSS@@','@@JS@@'))
    out.write_text(page,encoding='utf8',newline='\n')
    print(out.name,*(f'{k}={len(data[k])}'for k in ('records','cams','photos','refs','pairs','marks','editions')))
