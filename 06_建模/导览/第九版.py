"""汇合建模台账、正式渲染、历史取景和 8 组新对位点。校方图片只链接本地存档和原文。"""
import json,sys,math,statistics,hashlib
from 生成导览 import read,table,root,base,reference_index
sys.path.insert(0,str(base.parent))
from 实地9.条目 import pair, framegif
cfg=read('06_建模/实地9/镜头.json')
folder='05_核对/v09/'
art='04_预览/v09/'
def seed():
    old=(root/'打开麦庐园_v08.html').read_text('utf8')
    return json.loads(old.split('<script id="data" type="application/json">',1)[1].split('</script>',1)[0])
def ledger(d):
    items={r['id']:r for r in d['records']}
    items['SB13']={'id':'SB13','zone':'S2'}
    outlines=read(folder+'定位轮廓.json')
    rows=table(folder+'07_分项台账.csv')
    assert len(items)==len(rows)==179
    for row in rows:
        k=row['编号'];r=items[k]
        val=lambda t:float(t) if t else ''
        r.update(title=row['名称'],region=row['区域'],kind=row['类别'],
                 xy=[val(row[f'局部{a}米']) for a in 'XY'],z=val(row['基底或点位地表相对Z米']),
                 refs=row['资料ID'],done=row['已建或已记录'],evidence=row['证据限度'],
                 left=row['未核与待完成'],views=row['建议镜号'])
        if row['层数说明']:r['levels']=row['层数说明']
        if k in outlines:
            r.update(parts=int(row['体块']),outline=outlines[k]['定位轮廓'])
            assert r['parts']==len(r['outline'])
        assert set(r['views'].split())<=d['cams'].keys()
    assert sum(bool(r.get('outline')) for r in items.values())>=56
    paths=table(folder+'07_道路清单.csv')
    assert len(paths)==62
    for row in paths:
        item=items[row['编号']]
        item.update(path=json.loads(row['中心线XY米']),metres=float(row['折线长m']),width=float(row['估宽m']))
    d['records']=list(items.values())
def camera_index(d,draft):
    previous=d['cams'];cams={}
    plan=cfg['渲染批次']+cfg['补充批次']
    samples={k:n for _,keys,n in plan for k in keys.split()}
    for row in read('05_核对/镜头_v09.json'):
        k=row['镜号'];w=row['宽'];h=row['高']
        cam=dict(n=row['名称'],img=art+k+'.jpg',thumb=art+'导览缩图/'+k+'.jpg',
                 edition='v09',w=w,h=h,pct=100,baseW=w,baseH=h,lens=row['焦距mm'],
                 projection=row['类型'],source=row['参考'],ev=row['曝光补偿EV'],
                 p=row['位置'],scale=row['正交画幅m'],layer=row['视图层'],samples=samples[k])
        if k in cfg['旧版']:
            cam['previous']=dict(edition='v08',img=art+'对照/'+k+'.jpg',w=w*61//100,h=h*61//100,
                                 n='旧模型同机位 · '+cam['n'],moved=False)
        elif k in previous:
            source=previous[k]
            prev={f:source[f]for f in ('edition','img','w','h','lens','scale','p','n','projection')}
            prev['moved']=any(abs(x-y)>.02 for x,y in zip(source['p'],cam['p']))or abs(source['lens']-cam['lens'])>.01
            cam['previous']=prev
        for img in [cam['img'],cam['thumb']]+([cam['previous']['img']]if 'previous'in cam else[]):
            if not draft:assert (root/img).is_file(),img
        cams[k]=cam
    assert len(cams)==len(samples)==230 and set(previous)<=set(cams)
    d['cams']=cams;d['field']=cfg['展示']
def new_pairs(d):
    projection=read(folder+'照片对位汇总.json')['按镜头']
    records={r['镜号']:r for r in table(folder+'同角度复查.csv')}
    pts=table(folder+'照片对位点.csv')
    related={}
    for k,rec in projection.items():
        selected=[r for r in pts if r['镜号']==k]
        marks=[dict(name=r['点位'],tag=r['用途'],u=float(r['原图u']),v=float(r['原图v']),x=float(r['投影u']),y=float(r['投影v']),d=float(r['距离px']))for r in selected]
        main=[m for m,r in zip(marks,selected)if float(r['权重'])>0]
        others=[m for m in marks if m not in main]
        distances=[m['d']for m in main]
        median=statistics.median(distances)
        worst=max(main,key=lambda r:r['d'])
        w,h=rec['图幅']
        assert (len(main),len(others))==(rec['拟合点'],rec['核查点'])
        d['stats'][k]=dict(photo=rec['原图'],w=w,h=h,n=len(main),median=round(median,2),
                             rms=round(math.sqrt(statistics.mean(x*x for x in distances)),2),
                             worst=worst['d'],worst_label=worst['name'],median_perc=round(median/w*100,2),
                             check=others,validation=rec['核查点平均差px'])
        d['marks'][k]=marks
        related[k]=dict(ref=rec['原图'],how='本版逐点对位',note=records[k]['核对及限制'])
    for k,(ref,obs)in pair.items():
        if k not in related and k not in d['pairs']and ref in d['photos']:
            related[k]=dict(ref=ref,how='局部关系'if ref.startswith('M01')else '外观参照',note=obs)
    for k,r in d['pairs'].items():
        if k in d['marks']:r.update(how=r['how']+' · 既有测点',note='沿用历史对位点与照片记录，模型画面为本版。'+r['note'])
    d['pairs']={**related,**d['pairs']}
    for k,r in d['pairs'].items():
        assert k in d['cams']and r['ref']in d['photos'],(k,r)
        if k in framegif and r['ref']==framegif[k][0]:
            ref,i=framegif[k];r.update(still=f'00_资料/参考/定帧/{ref}_{i:03d}.png',frame=i)
        if k in d['stats']:assert d['stats'][k]['photo']==r['ref'],(k,r)
    assert len(d['marks'])==len(d['stats'])==24
def collect9(draft=False):
    d=seed();reference_index(d,9)
    camera_index(d,draft);ledger(d);new_pairs(d)
    r=read('05_核对/重开检查_v09.json')
    assert r['pass']and hashlib.sha256((root/r['path']).read_bytes()).hexdigest()==r['sha256']
    d['editions'].append(dict(id='v09',title='现场补正与楼宇细部',path=r['path'],size=r['MB'],objects=r['objects'],
                              meshes=r['meshData'],cams=r['cameras'],sha=r['sha256'],groups=r['groups'],faces=r['polygons']))
    return d
