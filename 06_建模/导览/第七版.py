"""v07 从已有图册增量导出。每个镜号记录出图阶段，照片与模型分开存放。"""
from pathlib import Path
import csv,struct
from 生成导览 import read,table,root,reference_index
from 第六版 import collect6
out=root/'05_核对/v07'
batches=[
    (115,48,'K01 K02 K03 K04 K05 K06 K07 K08 K09 K10 K11 K12 K13'),
    (120,58,'J06 E02 E03 B08 Y10 E04 E15 Y09'),
    (140,42,'A01 A03 A04'),
    (105,34,'A02 A05 A06 C02 C03 C05 C06 D16 E06 F08 X01 X02 X03 X04 X05 X06 X09 X11 X12'),
    (120,44,'E24 D01 D02 Y11 Y12'),
]
match6='K01 K02 K03 K04 K08 K11 K12'.split()
def batch_settings():
    return {k:(p,s)for p,s,names in batches for k in names.split()}
def prepare():
    d=collect6()
    reference_index(d,True)
    for c in d['cams'].values():
        if 'previous'in c:c['previous']['edition']='v05'
    rec={r['id']:r for r in d['records']}
    def fix(k,title,done,evidence,left,refs,views):
        a=rec[k]
        a.update(title=title,done=done,evidence=evidence,left=left,
            refs=' '.join(dict.fromkeys((a['refs']+' '+refs).split())),views=' '.join(dict.fromkeys((views+' '+a['views']).split())))
    fix('S7.01','商业街西段与中桥扶梯',
        '从新民广场向西，先到上行入口，登上商业街西段的中间横桥。两端原梯位已恢复通道和玻璃栏杆。',
        '中桥与上行方向由 U03 确认，构件见 P24_14–16',
        '哪一路上行尚未核实。梯段进深、坡角、级数和栏板尺寸为估计。店名与橱窗仅示意。',
        'U03 P24_14 P24_15 P24_16 P24_29','K02 K11 J06 E02 K06 K07 K12 K13 K01 E03')
    fix('S7.P','十二生肖广场（新民广场）',
        '十二座排成一个半圆，开口朝西侧钟楼，弧顶靠商业街东段。保留钟楼、水池、弧廊和红砖铺地。',
        '开口与形状由 U02 确认，局部外观见 P25_06',
        '半径暂取 13.5 米，中心、间距与完整排序未实测。校方称龙为石像，使用者称铜像。默认按照片浅灰外观，另可试铜色。背面和其余五尊为估计。',
        'U02 P25_06 P24_14','K04 K05 K03 K08 K09 K10 Y10 K01')
    fix('S7.02','商业街东段',
        '钟楼东面的两排商铺、上层通廊、玻璃栏板、店面和两端横桥。广场弧顶在这一侧。',
        '校图与影像定位，细部外推','层数、开间、店面与改造范围未逐店核实。商铺使用通用业态标签。',
        'U02 P24_14 P24_15 P25_06','K03 K01 K08 K09 E04')
    changes={}
    for r in table('06_建模/核验/精修对读_v07.tsv','\t'):
        changes[r['镜号']]=dict(ref=r['图片ID'],how=r['对照方式'],note=r['核对重点与差异'])
    d['pairs']={**changes,**{k:p for k,p in d['pairs'].items() if k not in changes}}
    d['stats']=read('05_核对/v07/05_照片投影汇总.json')
    pts=table('05_核对/v07/05_照片投影点.csv')
    d['marks']={i:[dict(name=r['点位'],tag=r['用途'],u=float(r['原图u']),v=float(r['原图v']),x=float(r['投影u']),y=float(r['投影v']),d=float(r['距离px']))for r in pts if r['镜号']==i]for i in d['stats']}
    assert (len(d['pairs']),len(pts),len(d['marks']))==(66,203,13)
    r=read('05_核对/重开检查_v07.json')
    assert r['pass'] and read('05_核对/v07/商街与生肖几何检查.json')['通过']
    d['editions'].append(dict(id='v07',title='商业街与生肖广场',path=r['path'],size=r['MB'],objects=r['objects'],meshes=r['meshData'],cams=r['cameras'],sha=r['sha256'],groups=r['groups'],faces=r['polygons']))
    return d
def ledger(d):
    grid=table('05_核对/v06/07_分项台账.csv')
    byid={r['id']:r for r in d['records']}
    assert len(byid)==len(grid)==178
    for row in grid:
        if row['编号'] not in ('S7.P','S7.01','S7.02'):continue
        r=byid[row['编号']]
        row.update(名称=r['title'],已建或已记录=r['done'],资料ID=r['refs'],证据限度=r['evidence'],未核与待完成=r['left'],建议镜号=r['views'])
    with (out/'07_分项台账.csv').open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.DictWriter(f,fieldnames=list(grid[0]));w.writeheader();w.writerows(grid)
def size(path):
    with (root/path).open('rb') as f:q=f.read(24)
    assert q[12:16]==b'IHDR'
    return struct.unpack('>II',q[16:24])
def collect7():
    d=prepare();cfg=batch_settings()
    idx=read('05_核对/镜头_v07.json')
    previous={a['镜号']:a for a in read('05_核对/镜头_v06.json')}
    assert len(idx)==134
    for r in idx:
        k=r['镜号']
        c=d['cams'].get(k)
        if k not in cfg:
            assert c and all(r[key]==previous[k][key] for key in ['位置','旋转','类型','名称','焦距mm','正交画幅m','偏移X','偏移Y','宽','高','曝光补偿EV']),(k,r)
            continue
        p,s=cfg[k];path='04_预览/v07/'+k+'_'+r['名称'].replace(' · ','_')+'.png'
        w,h=size(path)
        assert (w,h)==(r['宽']*p//100,r['高']*p//100),(k,w,h)
        a=dict(n=r['名称'],img=path,w=w,h=h,lens=r['焦距mm'],projection=r['类型'],source=r['参考'],ev=r['曝光补偿EV'],p=r['位置'],scale=r['正交画幅m'],baseW=r['宽'],baseH=r['高'],pct=p,edition='v07',samples=s,layer=r['视图层'],thumb='04_预览/v07/导览缩图/'+k+'.jpg')
        if c:
            a['previous']={q:c[q] for q in ('edition','img','w','h','lens','scale','p','n','projection')}
            a['previous']['moved']=any(r[t]!=previous[k][t]for t in ['位置','旋转','焦距mm','偏移X','偏移Y','正交画幅m'])
        elif k in match6:
            old=f'04_预览/v07/旧版同机位/{k}_旧版同机位.png'
            pw,ph=size(old);a['previous']=dict(edition='v06',img=old,w=pw,h=ph,moved=False)
        d['cams'][k]=a
    assert set(cfg)=={p.name[:3] for p in (root/'04_预览/v07').glob('*.png')}
    assert all(k in d['cams']for r in d['records']for k in r['views'].split())
    for k,p in d['pairs'].items():
        assert k in d['cams'] and p['ref'] in d['photos']
        if k in d['stats']:assert d['stats'][k]['photo']==p['ref']
    return d
if __name__=='__main__':
    d=prepare();ledger(d)
    print('v07',len(d['records']),len(d['pairs']),len(d['refs']),len(d['photos']))

