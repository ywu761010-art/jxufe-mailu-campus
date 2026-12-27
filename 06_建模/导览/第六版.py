"""在 v05 原始记录上增补 v06。未再次出图的机位保留版本标记，图册可切换同角度旧版。"""
from pathlib import Path
from 生成导览 import collect,read,root,table
import csv,json,struct
out=root/'05_核对/v06'
batches=[
    (120,64,'J01 J02 J03 J04 J05 J06 J07 J08'),
    (120,48,'B01 B02 Y06 D01 D02 E01 E24'),
    (140,42,'A01 A03 A04'),
    (120,40,'E02 E03 E04 E11 E23 B06 B07 D15 Y05 D10 Y11 Y12'),
    (105,36,'Y08 E10 Y09 Y10 C03 C06 F03 F15 X12 X01 X10 B03 B04 B08 A02 A05 A06 X11'),
]
def batch_settings():
    return {k:(p,s) for p,s,m in batches for k in m.split()}
def prepare():
    d=collect()
    # 仅修订变化的细部，不改变首轮记录的名址、建筑概略外轮廓和投影关系。
    rec={r['id']:r for r in d['records']}
    def add(k,v,done,left,refs=''):
        r=rec[k]
        r['views']=' '.join(dict.fromkeys((v+' '+r['views']).split()))
        r['done']=r['done']+'。'+done
        r['left']=r['left'].replace('，未做室内。','。')+left
        r['refs']=' '.join(dict.fromkeys((r['refs']+' '+refs).split()))
    add('S1.02','B01 J01 J02 J03 J04 B02','v06 建成可从中庭仰视的圆形开口、叠层环廊、四柱、栏板与放射肋','仅建照片可见的中庭局部。层高、开口直径、进深和地坪未实测，其余室内未建。','G34_07')
    add('S1.P2','B02 J04 J05 Y05','v06 将装饰灯与横臂灯、屋顶校名架及旗面分为两个视图层','灯珠与横臂结构为估计。照片显示两种布置，时间分界未核。','G34_07 C08_02')
    for i in ('S6.01','S6.02','S6.03'):
        add(i,'Y06 J07 J08 E11' if i!='S6.03' else 'E11 Y06 J07 J08','v06 细化内院窗墙、小窗、灰砖、栏板、立管与外机','J07、J08 以南院为例。北院、外机的型号、数量和分布依同类外观推断。')
    add('S7.01','J06 E02 E03 E04 B08','v06 加入成对扶梯、独立扶手、防滑踏面及中央警示字','扶梯坡度、级数、落点及两侧装修均未实测。','P24_15 P24_16')
    for r in table('06_建模/核验/精修对读_v06.tsv','\t'):
        d['pairs'][r['镜号']]=dict(ref=r['图片ID'],how=r['对照方式'],note=r['核对重点与差异'])
    d['stats']=read('05_核对/v06/05_照片投影汇总.json')
    pts=table('05_核对/v06/05_照片投影点.csv')
    d['marks']={i:[dict(name=r['点位'],tag=r['用途'],u=float(r['原图u']),v=float(r['原图v']),x=float(r['投影u']),y=float(r['投影v']),d=float(r['距离px'])) for r in pts if r['镜号']==i]for i in d['stats']}
    assert (len(d['pairs']),len(pts),len(d['marks']))==(55,191,12)
    r=read('05_核对/重开检查_v06.json')
    assert r['pass']
    d['editions'].append(dict(id='v06',title='图文楼与生活区',path=r['path'],size=r['MB'],objects=r['objects'],meshes=r['meshData'],cams=r['cameras'],sha=r['sha256'],groups=r['groups'],faces=r['polygons']))
    return d
def ledger(d):
    rec={r['id']:r for r in d['records']}
    grid=table('05_核对/07_分项台账.csv')
    assert len(rec)==len(grid)==178
    for row in grid:
        r=rec[row['编号']]
        if r['id'] not in ('S1.02','S1.P2','S6.01','S6.02','S6.03','S7.01'):continue
        row.update(已建或已记录=r['done'],资料ID=r['refs'],未核与待完成=r['left'],建议镜号=r['views'])
    with (out/'07_分项台账.csv').open('w',encoding='utf-8-sig',newline='') as w:
        c=csv.DictWriter(w,fieldnames=list(grid[0]))
        c.writeheader()
        c.writerows(grid)
    print('Ledger',len(grid))
def collect6():
    d=prepare()
    cfg=batch_settings()
    idx=read('05_核对/镜头_v06.json')
    baseline=read('05_核对/镜头.json')
    for r in baseline:
        target=next(t for t in idx if t['镜号']==r['镜号'])
        for k in ['名称','宽','高','类型','位置','旋转','焦距mm','正交画幅m','偏移X','偏移Y']:
            assert r[k]==target[k],(r['镜号'],k)
    assert len(idx)==121
    for r in idx:
        k=r['镜号']
        c=d['cams'].get(k)
        if k not in cfg:
            c.update(edition='v05',thumb='04_预览/导览缩图/'+k+'.jpg',layer='v05 原始视图')
            continue
        p,s=cfg[k]
        path='04_预览/v06/'+k+'_'+r['名称'].replace(' · ','_')+'.png'
        with (root/path).open('rb') as f:
            q=f.read(24)
        w,h=struct.unpack('>II',q[16:24])
        assert q[12:16]==b'IHDR' and (w,h)==(r['宽']*p//100,r['高']*p//100),(k,w,h)
        new=dict(n=r['名称'],img=path,w=w,h=h,lens=r['焦距mm'],projection=r['类型'],source=r['参考'],ev=r['曝光补偿EV'],p=r['位置'],scale=r['正交画幅m'],baseW=r['宽'],baseH=r['高'],pct=p,edition='v06',samples=s,layer=r['视图层'],thumb='04_预览/v06/导览缩图/'+k+'.jpg')
        if c:new['previous']=dict(img=c['img'],w=c['w'],h=c['h'])
        d['cams'][k]=new
    assert set(cfg)=={p.name[:3] for p in (root/'04_预览/v06').glob('*.png')}
    for r in d['records']:
        assert all(k in d['cams'] for k in r['views'].split())
    for k,p in d['pairs'].items():
        assert k in d['cams'] and p['ref'] in d['photos']
        if k in d['stats']:assert d['stats'][k]['photo']==p['ref']
    return d
if __name__=='__main__':
    ledger(prepare())
    print('v06',len(batch_settings()),'views')

