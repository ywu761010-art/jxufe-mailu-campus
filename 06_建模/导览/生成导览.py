"""编译无需服务器的本地导览。只将模型台账、相对路径、对照记录和图面坐标写入页面。"""
from pathlib import Path
import json,csv
base=Path(__file__).resolve().parent
root=base.parents[1]
def table(p,sep=','):
    with (root/p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=sep))
def read(p):return json.loads((root/p).read_text('utf8'))
def reference_index(data,latest=False):
    data['photos']={r['图片ID']:dict(label=r['对应区域'],local='00_资料/'+r['本地'],dimensions=r['宽高'],src=r['出处ID']) for r in table('00_资料/逐图索引.csv')}
    data['refs']={r['ID']:dict(name=r['来源'],date=r['时间'],region=r['区域'],url=r['URL'].removeprefix('../') if r['ID'].startswith('U') else r['URL'],note=r['用途与限制'],retrieved=r['查阅日UTC'])for r in table('00_资料/来源表.csv')}
    if latest!=8:
        for code in ('E81','E82','E83','E94','U04'):data['refs'].pop(code,None)
        data['photos']={k:p for k,p in data['photos'].items()if p['src'] in data['refs']}
    if not latest:
        for code in ('U02','U03','P25'):data['refs'].pop(code,None)
        data['photos'].pop('P25_06',None)
def collect():
    data=read('06_建模/数据/导览数据.json')
    cams=read('05_核对/镜头.json')
    assert len(cams)==len({c['镜号']for c in cams})==113
    data['cams']={c['镜号']:dict(n=c['名称'],img='04_预览/'+c['镜号']+'_'+c['名称'].replace(' · ','_')+'.png',w=c['宽'],h=c['高'],lens=c['焦距mm'],projection=c['类型'],source=c['参考'],ev=c.get('曝光补偿EV',0),p=c['位置'],scale=c['正交画幅m'])for c in cams}
    # 读取正式 PNG 的实际尺寸，保留相机原建议画幅供复现。
    import struct
    factors={120:'E24 D01 D02 B01 Y06 E01 B02 B03 B04 B08 D10 Y11 Y12 Y05 Y08',140:'A01 A03 A04',105:'Y18 Y17 Y16 Y13 Y14 Y15 Y10 Y09 Y01 Y02 Y03 Y04 Y07 E02 E03 E04 E05 E06 E07 E08 E09 E10 E11'}
    for key,cam in data['cams'].items():
        with (root/cam['img']).open('rb') as file:
            head=file.read(24)
        assert head[:8]==b'\x89PNG\r\n\x1a\n' and head[12:16]==b'IHDR',key
        w,h=struct.unpack('>II',head[16:24])
        pct=next((p for p,names in factors.items() if key in names.split()),100)
        assert (w,h)==(cam['w']*pct//100,cam['h']*pct//100),(key,w,h)
        cam.update(baseW=cam['w'],baseH=cam['h'],pct=pct,w=w,h=h)
    reference_index(data)
    data['pairs']={r['镜号']:dict(ref=r['图片ID'],how=r['对照方式'],note=r['核对重点与差异'])for r in table('06_建模/核验/场景对读.tsv','\t')}
    data['stats']=read('05_核对/05_照片投影汇总.json')
    points=table('05_核对/05_照片投影点.csv')
    data['marks']={i:[dict(name=r['点位'],tag=r['用途'],u=float(r['原图u']),v=float(r['原图v']),x=float(r['投影u']),y=float(r['投影v']),d=float(r['距离px'])) for r in points if r['镜号']==i] for i in data['stats']}
    data['editions']=[]
    for n,text in enumerate(['全校白模','中轴样板','全校外景','校核修订','全校整合'],1):
        r=read('05_核对/重开检查_v0%d.json'%n)
        assert r['pass']
        data['editions'].append(dict(id='v0%d'%n,title=text,path=r['path'],size=r['MB'],objects=r['objects'],meshes=r['meshData'],cams=r['cameras'],sha=r['sha256'],groups=r['groups'],faces=r['polygons']))
    assert len(points)==167 and len(data['pairs'])==47
    for r in data['records']:
        for v in r['views'].split():assert v in data['cams'],(r['id'],v)
    for k,r in data['pairs'].items():
        assert k in data['cams'] and r['ref'] in data['photos'],k
    return data
def main():
    from 第八版 import collect8,ledger
    d=collect8()
    ledger(d)
    values={'@@CSS@@':'<style>'+ (base/'图册.css').read_text('utf8')+'</style>','@@DATA@@':json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'),'@@JS@@':(base/'图册.js').read_text('utf8')}
    s=(base/'图册.html').read_text('utf8')
    for k,v in values.items():
        assert s.count(k)==1
        s=s.replace(k,v)
    path=root/'打开麦庐园.html'
    path.write_text(s,'utf8')
    print(path.name,path.stat().st_size,len(d['cams']),'views',len(d['pairs']),'pairs',len(d['records']),'records',len(d['refs']),'references')
if __name__=='__main__':main()
