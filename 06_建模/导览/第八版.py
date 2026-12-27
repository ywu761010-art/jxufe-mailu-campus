"""v08。保持早期相机和原始场景可追溯，比较东段两个版本的同机位渲染。"""
import csv
from 生成导览 import read,table,root,reference_index
from 第七版 import collect7,size
out=root/'05_核对/v08'
batches=[
    (120,54,'Q01 Q07 Q08 Q02 Q04 Q05 Q06 Q03'),
    (115,48,'K01 K03 K04 K05 K06 K07 K08 K09 K10'),
    (120,48,'E04 D01 E02'),
    (115,48,'E24'),
    (105,38,'A02 A05 A06 C02 C03 C05 C06 C07 F08 X01 X02 X04 X05 X06 X09 X11'),
    (140,42,'A01 A03 A04'),
]
match7=batches[0][2].split()
def batch_settings():
    return {k:(p,s)for p,s,names in batches for k in names.split()}
def prepare():
    d=collect7()
    reference_index(d,8)
    rec={r['id']:r for r in d['records']}
    r=rec['S7.02']
    r.update(title='商业街东段',done='广场东侧的 A、B 两翼独立。撤掉两端横桥、附柱和二层外挑走道。保留首层退进店铺与柱列，重建角塔、弧形山墙、拱窗和通巷。向东穿过街口可以看到第二食堂。',
        evidence='广场端有 E83_03 现场照，二食堂端综合影像、旧照及 U04 处理',
        left='二食堂端仍缺改造后同角度全景。挑檐、开间、角塔尺寸、屋面与背面均有估计。门头是业态示意。',
        refs='M01 M01_05 I01 U04 E83_02 E83_03 E81_08 E82_08 P20_09 P24 P25_06',
        views='Q01 Q07 Q02 Q08 Q05 Q04 Q06 Q03 K03 K01 K08 K09 E04')
    r=rec['S7.01']
    r['done']+=' 西段保留三座横桥。'
    r['views']+=' Q01'
    r=rec['S7.P']
    r['refs']+=' E83_02 E83_04 E83_05 E94_06 E94_07'
    r['views']+=' Q01 Q02 Q04 Q05 Q08'
    changes={}
    for r in table('06_建模/核验/精修对读_v08.tsv','\t'):
        changes[r['镜号']]=dict(ref=r['图片ID'],how=r['对照方式'],note=r['核对重点与差异'])
    for k in ('Q03','Q08'):changes[k]['still']='00_资料/网页/P20_09-f69.png'
    d['pairs']={**changes,**{k:p for k,p in d['pairs'].items() if k not in changes}}
    d['stats']=read('05_核对/v08/05_照片投影汇总.json')
    pts=table('05_核对/v08/05_照片投影点.csv')
    d['marks']={i:[dict(name=r['点位'],tag=r['用途'],u=float(r['原图u']),v=float(r['原图v']),x=float(r['投影u']),y=float(r['投影v']),d=float(r['距离px']))for r in pts if r['镜号']==i]for i in d['stats']}
    assert (len(pts),len(d['marks']),len(d['photos']),len(d['refs']))==(239,16,141,58)
    r=read('05_核对/重开检查_v08.json')
    assert r['pass'] and read('05_核对/v08/商街与生肖几何检查.json')['通过']
    d['editions'].append(dict(id='v08',title='商业街东段',path=r['path'],size=r['MB'],objects=r['objects'],meshes=r['meshData'],cams=r['cameras'],sha=r['sha256'],groups=r['groups'],faces=r['polygons']))
    return d
def ledger(d):
    grid=table('05_核对/v07/07_分项台账.csv')
    byid={r['id']:r for r in d['records']}
    assert len(byid)==len(grid)==178
    for row in grid:
        if row['编号'] not in ('S7.P','S7.01','S7.02'):continue
        r=byid[row['编号']]
        row.update(名称=r['title'],已建或已记录=r['done'],资料ID=r['refs'],证据限度=r['evidence'],未核与待完成=r['left'],建议镜号=r['views'])
    with (out/'07_分项台账.csv').open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.DictWriter(f,fieldnames=list(grid[0]));w.writeheader();w.writerows(grid)
def collect8():
    d=prepare();cfg=batch_settings()
    idx=read('05_核对/镜头_v08.json')
    previous={a['镜号']:a for a in read('05_核对/镜头_v07.json')}
    assert len(idx)==142
    for r in idx:
        k=r['镜号']
        c=d['cams'].get(k)
        if k not in cfg:
            assert c and all(r[key]==previous[k][key] for key in ['位置','旋转','类型','名称','焦距mm','正交画幅m','偏移X','偏移Y','宽','高','曝光补偿EV']),(k,r)
            continue
        p,s=cfg[k];path='04_预览/v08/'+k+'_'+r['名称'].replace(' · ','_')+'.png'
        w,h=size(path)
        assert (w,h)==(r['宽']*p//100,r['高']*p//100),(k,w,h)
        a=dict(n=r['名称'],img=path,w=w,h=h,lens=r['焦距mm'],projection=r['类型'],source=r['参考'],ev=r['曝光补偿EV'],p=r['位置'],scale=r['正交画幅m'],baseW=r['宽'],baseH=r['高'],pct=p,edition='v08',samples=s,layer=r['视图层'],thumb='04_预览/v08/导览缩图/'+k+'.jpg')
        if c:
            if k in ('K01','K03','K04','K08'):a['baseline']=dict(c['previous'])
            a['previous']={q:c[q] for q in ('edition','img','w','h','lens','scale','p','n','projection')}
            a['previous']['moved']=any(r[t]!=previous[k][t]for t in ['位置','旋转','焦距mm','偏移X','偏移Y','正交画幅m'])
        elif k in match7:
            old=f'04_预览/v08/旧版同机位/{k}_旧版同机位.png'
            pw,ph=size(old);a['previous']=dict(edition='v07',img=old,w=pw,h=ph,moved=False,n='旧模型 · '+('从钟楼上方看东段两座横桥' if k=='Q01' else a['n']))
        d['cams'][k]=a
    assert set(cfg)=={p.name[:3] for p in (root/'04_预览/v08').glob('*.png')}
    assert all(k in d['cams']for r in d['records']for k in r['views'].split())
    for k,p in d['pairs'].items():
        assert k in d['cams'] and p['ref'] in d['photos']
        if k in d['stats']:assert d['stats'][k]['photo']==p['ref']
    return d
if __name__=='__main__':
    d=prepare();ledger(d)
    print('v08',len(d['records']),len(d['pairs']),len(d['refs']),len(d['photos']))


