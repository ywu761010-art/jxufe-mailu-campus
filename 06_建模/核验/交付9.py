"""麦庐园 v09 交付复核。整仓库执行，需要 Python 3.10+ 与 Pillow。
--base 先检查台账和配对。--local 另核对本机保留的 189 幅参考。默认无须第三方原图。
检查结果放在 08_便携，避免把包自身校验值打包回自身。
"""
from pathlib import Path
import array, base64, csv, gzip, hashlib, html.parser, json, math, re, sys, zipfile
from collections import Counter
from urllib.parse import unquote, urlsplit
from PIL import Image
root=Path(__file__).resolve().parents[2]
q=root/'05_核对/v09'
art=root/'04_预览/v09'
def read(p):return (root/p).read_text('utf-8-sig')
def doc(p):return json.loads(read(p))
def table(p):
    with (root/p).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def index(seq,col,expected):
    a={r[col]:r for r in seq}
    assert len(a)==len(seq)==expected and all(a)
    return a
def sha(p):
    h=hashlib.sha256()
    with (root/p).open('rb')as f:
        for buf in iter(lambda:f.read(2**20),b''):h.update(buf)
    return h.hexdigest()
def resource(p):
    p=p.resolve()
    assert root in p.parents and p.exists(),p
    return p
def pngjpg(path):
    with Image.open(path)as pic:
        pic.load()
        return pic.size
def localLink(p,uri):
    uri=unquote(uri.split('#')[0])
    if not uri or uri.startswith(('http://','https://','data:','mailto:')):return
    return resource(p.parent/uri)
def textLinks(p):
    links=re.findall(r'\]\(([^)]+)\)',read(p))
    for k in links:
        if p.name=='README.md' and k=='08_便携/v09_交付复查.json':continue  # 此检查生成的文件
        localLink(p,k)
    return len(links)
def literal(page,needle):
    return json.JSONDecoder().raw_decode(page.split(needle,1)[1].lstrip())[0]
def base(local):
    global records,views,check,sources,photos,plates,cfg,summary
    summary={'版本':'v09','适用范围':'本项目文件一致性与几何检查。通过不代表校园现状均已核实。'}
    cfg=doc('06_建模/实地9/镜头.json')
    check=doc('05_核对/重开检查_v09.json')
    assert check['pass'] and not any(check['errors'].values())
    assert not check['libraries'] and not check['externalPaths'] and not check['scripts']
    assert sha(check['path'])==check['sha256'] and check['metres_per_unit']==1
    records=index(table(q/'07_分项台账.csv'),'编号',179)
    roads=index(table(q/'07_道路清单.csv'),'编号',62)
    views=index(doc('05_核对/镜头_v09.json'),'镜号',230)
    former=index(doc('05_核对/镜头_v08.json'),'镜号',142)
    assert check['cameras']==len(views) and former.keys()<=views.keys()
    assert set(views)==set(cfg['展示']+cfg['补充'])and len(cfg['旧版'])==43
    for k,c in former.items():
        assert all(c[n]==views[k][n]for n in ('位置','旋转','正交画幅m','偏移X','偏移Y','焦距mm','宽','高','类型') if n in c),(k,c)
    sources=index(table('00_资料/来源表.csv'),'ID',96)
    photos=index(table('00_资料/逐图索引.csv'),'图片ID',189)
    refs=set(sources)|set(photos)
    for k,s in sources.items():
        assert s['时间'] and s['区域'] and s['查阅日UTC'] and s['用途与限制']
        if k.startswith('U'):localLink(root/'00_资料/来源表.csv',s['URL'])
        else:assert urlsplit(s['URL']).scheme=='https'
    for k,r in photos.items():
        assert r['出处ID'] in sources and r['页面']==sources[r['出处ID']]['URL'],k
        assert re.fullmatch('[0-9a-f]{64}',r['SHA256']) and r['对应区域'] and r['发布日期或时相']
        assert not re.search(r'(?i)(authorization|credential|access_token|token|signature)=',r['原图'])
        if local:
            image=root/'00_资料'/r['本地']
            assert sha(image)==r['SHA256'] and '×'.join(map(str,pngjpg(image)))==r['宽高'],k
    summary['来源']={'来源与现场说明':len(sources),'现场说明':sum(k.startswith('U')for k in sources),'索引图片':len(photos)}
    if local:summary['来源']['逐图尺寸及SHA256本地复查']=len(photos)
    for k,r in records.items():
        assert r['已建或已记录'] and r['证据限度'] and r['未核与待完成'],k
        assert set(r['建议镜号'].split())<=views.keys() and (r['建议镜号'] or r['类别']=='待核')
        for ref in r['资料ID'].split():
            assert ref in refs or ref in ('估绘','校图补绘') or re.fullmatch(r'\d+(,\d+)*',ref),(k,ref)
    assert {k for r in records.values()for k in r['建议镜号'].split()}==set(views)
    geo=doc(q/'定位轮廓.json')
    assert {i for i,r in records.items()if r['类别']in ('建筑','校门')}==set(geo)
    assert len(geo)==check['groups']==56
    assert sum(len(g['定位轮廓'])for g in geo.values())==sum(int(r['体块']or'0')for r in records.values())==158
    for i,r in geo.items():
        assert r['体块数']==int(records[i]['体块'])==len(r['定位轮廓'])
    assert Counter(r['类型']for r in roads.values())==dict(campus=30,path=27,city=5)
    for i,r in roads.items():
        line=json.loads(r['中心线XY米'])
        assert len(line)>=2 and records[i]['类别']=='道路'
        assert math.dist(line[0],[float(r['起X']),float(r['起Y'])])<.02
        assert math.dist(line[-1],[float(r['止X']),float(r['止Y'])])<.02
        assert abs(sum(math.dist(a,b)for a,b in zip(line,line[1:]))-float(r['折线长m']))<.15,i
    summary['台账']={'分项':len(records),'类别':dict(Counter(r['类别']for r in records.values())),'定位轮廓':158,'建筑组含校门':56,'道路端点':len(roads)*2}
    for name,n in [('近景与方向检查',40),('商街与生肖几何检查',24)]:
        log=doc(q/(name+'.json'))
        assert log['通过'] and len(log['各项'])==n and all(r['通过']for r in log['各项'])
        summary[name]=n
    assert Counter(r['车种']for r in table(q/'一教西口停车.csv'))=={'电动车':6,'自行车':6,'空位':2}
    assert len(table(q/'北区银杏.csv'))==33 and len(table(q/'生肖位置.csv'))==12
    assert len(table(q/'建筑近景.csv'))==50 and len(table(q/'明德植坛分件.csv'))==32
    assert ''.join(r['字']for r in table(q/'至善逐字取景.csv'))==''.join(r['字']for r in table(q/'八字方向.csv'))=='臻于至善敬业乐群'
    plates=index(table(q/'店招定位.csv'),'牌号',84)
    projected=index(table(q/'牌面投影.csv'),'牌号',84)
    assert set(plates)==set(projected)
    assert len(set(r['立面']for r in projected.values()))==9
    assert sum(bool(s['可读内容'])for s in plates.values())==40
    assert len(table(q/'未定位招牌.csv'))==9
    for k,r in projected.items():
        assert set(plates[k]['资料ID'].split())<=refs
        assert 0<=float(r['左'])<float(r['右'])<=1 and 0<=float(r['上'])<float(r['下'])<=1,k
    sight=doc(q/'牌面遮挡检查.json')
    assert {r['牌号']for r in sight['分牌']}==set(plates)
    summary['商业街']={'牌面':84,'含可辨文字':40,'留底色或边框':44,'未落位线索':9,'立面图':9,
                       '每种距离视线数':84*33,'近看无遮挡':sum(r['正面近看']['通过点']for r in sight['分牌']),
                       '街上无遮挡':sum(r['街上正对']['通过点']for r in sight['分牌'])}
    pts=table(q/'照片对位点.csv')
    pairs=doc(q/'照片对位汇总.json')['按镜头']
    assert len(pairs)==8 and set(pairs)=={r['镜号']for r in pts}
    assert len(pts)==91 and sum(float(r['权重'])==0 for r in pts)==41
    for k,r in pairs.items():
        zero=[float(a['距离px'])for a in pts if k==a['镜号']and float(a['权重'])==0]
        assert len(zero)==r['核查点'] and abs(sum(zero)/len(zero)-r['核查点平均差px'])<.02
    summary['照片对位']={'本次新增机位':8,'拟合点':50,'另查点':41,'核查均差占图宽百分数':{k:v['核查均差占图宽百分数']for k,v in pairs.items()}}
    print('BASE_OK',check['sha256'],len(records),len(views))

def previews(local):
    count=Counter()
    names=[]
    for r in table(q/'预览检查.csv'):
        name,k=r['预览'],r['镜号']
        old=r['版本']=='v08'
        pic=resource(root/name)
        assert sha(pic)==r['SHA256']
        w,h=pngjpg(pic)
        assert (int(r['宽']),int(r['高']))==(w,h)
        assert float(r['明暗标准差'])>9
        if local:
            raw=art/('对照原尺寸' if old else '原尺寸')
            a,=list(raw.glob(k+'_*.png'))
            assert pngjpg(a)==(w,h)
            if not old:assert a.stat().st_mtime>=(root/check['path']).stat().st_mtime
        tag='旧版复拍'if old else'辅助立面'if k.startswith('Z')else'本版相机'
        count[tag]+=1;names.append(name)
        if tag=='本版相机':
            assert (w,h)==(views[k]['宽'],views[k]['高'])
            tw,th=pngjpg(art/'导览缩图'/(k+'.jpg'))
            assert max(tw,th)<=448 and abs(tw/w-th/h)<.002
    assert len(set(names))==len(names)==276
    assert count=={'本版相机':230,'辅助立面':3,'旧版复拍':43}
    summary['预览']={**count,'缩图':230,'沿用上阶段相机参数':142}
    for n in ('视口_全校实体模式','底图_轮廓叠加','正北_去树白模'):
        p=q/(n+'.png');summary['预览'][n]=pngjpg(p)
    assert summary['预览']['正北_去树白模']==summary['预览']['底图_轮廓叠加']
    print('PREVIEWS_OK',count)
def web3(full=True):
    js=root/'07_三维/校区数据.js'
    stats=doc(q/'三维浏览数据.json')
    assert stats['原件SHA256']==check['sha256'] and stats['浏览数据SHA256']==sha(js)
    assert stats['数据文件字节']==js.stat().st_size
    data=literal(read(js),'window.MAILU_PACK=')
    raw=gzip.decompress(b''.join(base64.b64decode(s,validate=True)for s in data))
    del data
    size=int.from_bytes(raw[:4],'little')
    info=json.loads(raw[4:size+4])
    buf=memoryview(raw)[(size+7)//4*4:]
    assert len(buf)==info['bytes']==stats['未压缩几何字节']
    assert info['tag']=='v09' and info['sha']==check['sha256']
    assert info['trees']==3374 and info['instances']==check['meshObjects']
    assert len(info['colors'])==check['materials'] and len(info['meshes'])==check['meshData']
    browser=index(info['shops'],'id',84);assert set(browser)==set(plates)
    for k,r in browser.items():
        s=plates[k]
        assert r['title']==s['可读内容'] and r['ref']==s['资料ID']
        assert r['xy']==[float(s['中心'+a])for a in 'XYZ'] and r['angle']==float(s['朝向角'])
    feats=info['features']
    assert len(feats)==172 and len(info['signs'])==12
    for k,f in feats.items():
        r=records[k]
        if full:assert f['views']==r['建议镜号'].split() and f['title']==r['名称'] and f['note']==r['未核与待完成'],k
        if full:assert f['sources']==r['资料ID'] and f['status']==r['证据限度'] and f['done']==r['已建或已记录'],k
        if full:assert f['x']==float(r['局部X米']) and f['y']==float(r['局部Y米']) and f['kind']==r['类别']
    last=0;triangles=instances=alltri=0;byKey=Counter()
    for vo,n,io,unit,levels,matrices in info['meshes']:
        assert vo==((last+3)//4)*4 and io==vo+8*n and unit in (2,4)
        assert levels==sorted(levels,reverse=True) and levels[0]>0 and matrices
        last=io+unit*3*levels[0];assert last<=len(buf)
        ids=array.array('H'if unit==2 else'I');ids.frombytes(buf[io:last])
        if sys.byteorder=='big':ids.byteswap()
        assert max(ids)<n and len(ids)==3*levels[0]
        mats=array.array('H');mats.frombytes(buf[vo:io])
        if sys.byteorder=='big':mats.byteswap()
        assert max(mats[3::4])<len(info['colors'])
        for mat,pos,r,scale,mask,flag,owner in matrices:
            assert len(mat)==12 and len(pos)==3 and all(math.isfinite(v)for v in mat+pos+[r,scale])
            if owner:assert owner in feats;byKey[owner]+=1
        triangles+=levels[0];instances+=len(matrices);alltri+=levels[0]*len(matrices)
    assert last==len(buf)and triangles==stats['基础三角形'] and alltri==stats['实例三角形总数']
    assert instances==info['instances'] and byKey==stats['各项可直选号']
    app=read('07_三维/场景.js')
    presets=set(re.findall(r"preset\(\w+,'([^']+)'",app))|{'G06','G07','G08','S12','S13','S14','S15','S16','S17'}
    sub=set(re.findall(r"'([^']+)':",app.split('const subviews=')[1].split(';')[0]))
    assert len(presets)==38 and presets<=set(cfg['展示']) and not presets&set(feats)
    summary['三维浏览']={'预设近景':len(presets),'招牌直达':len(browser),'可定位项目':len(feats),'直接点选编号':len(byKey),
        '网格索引通过':len(info['meshes']),'实例数':instances,'基础三角形':triangles,'全部实例三角形':alltri,
        '量化后退化或零面积面已从浏览版省去':stats['零面积或量化后退化三角形'],'浏览数据SHA256':sha(js)}
    print('WEB3_OK',len(feats),instances)
    return set(feats)|presets|sub|{'all','north','south'}

class Check(html.parser.HTMLParser):
    def __init__(self):
        super().__init__();self.links=set();self.occur=Counter()
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k=='id':self.occur[v]+=1
            if k in ('href','src') and v and not v.startswith(('data:','https://','http://','#')):self.links.add(v)
def inspect(page,src):
    h=Check();h.feed(page)
    assert not [k for k,n in h.occur.items()if n>1],(src,h.occur.most_common(2))
    if src:
        for s in h.links:localLink(root/src,s)
    return h.links
def field(keys,local=False):
    file='09_实地核对.html';path='08_便携/Mailu-v09-Field.html'
    text=read(file);single=read(path)
    data=literal(text,'const data=')
    pack=literal(single,'const data=')
    assert not data['portable'] and pack['portable']
    for name,r in data.items():
        if name not in ('portable','pack'):assert r==pack[name],name
    assert len(data['groups'])==14 and len(data['views'])==len(cfg['展示'])==133
    assert set(cfg['展示'])==set(data['views'])
    assert {k for v in data['groups'].values()for k in v['user'].split()}=={f'U{i:02}' for i in range(1,19)}
    assert {k for m in data['groups'].values() for k in m['ids']}==set(data['views'])
    assert all(v['owner']in keys for v in data['groups'].values())
    assert all(v['jump']in keys and all(t in data['ref'] for t in v['ids'])for v in data['views'].values())
    assert set(pack['pics'])==set(data['views'])|{'ZA','ZB','ZC'} and set(pack['old'])==set(cfg['旧版'])
    assert set(data['plates'])==set(plates) and len(data['maps'])==2
    assert sum(len(m['targets'])for m in data['maps'])==24
    for i,site in data['words']['hashes'].items():assert site==photos[i]['SHA256']
    import io
    for group in ('pics','old'):
        for k,url in pack[group].items():
            prefix,s=url.split(',',1);assert prefix=='data:image/jpeg;base64'
            raw=base64.b64decode(s,validate=True)
            if local:assert raw==(root/'工作/实地9'/(('new-'if group=='pics'else'old-')+k+'.jpg')).read_bytes()
            with Image.open(io.BytesIO(raw))as img:
                img.load();assert img.width>385 and img.height>120,(k,img.size)
    summary['实地核对']={'分组':len(data['groups']),'关联机位':len(data['views']),'内置图片':len(pack['pics'])+len(pack['old']),'牌框':len(data['plates']),'定位图落点':24,'逐字位置':len(data['words']['sites'])}
    inspect(text,file);inspect(single,path)
    print('FIELD_OK',len(data['views']))
def guide(local):
    file='打开麦庐园.html'
    text=read(file)
    data=literal(text,'<script id="data" type="application/json">')
    assert len(data['pairs'])==112 and len(data['marks'])==len(data['stats'])==24
    assert set(views)==set(data['cams']) and set(data['photos'])==set(photos)and set(data['refs'])==set(sources)
    assert len(data['editions'])==9
    for ed in data['editions']:
        assert sha(ed['path'])==ed['sha'],ed['id']
    assert set(records)=={i['id']for i in data['records']}
    for i in data['records']:
        r=records[i['id']]
        assert i['title']==r['名称']and i['left']==r['未核与待完成']and i['refs']==r['资料ID']
    for k,c in data['cams'].items():
        assert (root/c['img']).is_file()and(root/c['thumb']).is_file()
        if 'previous'in c:assert (root/c['previous']['img']).is_file()
    for k,r in data['pairs'].items():
        assert k in views and r['ref']in photos
        if local and 'still'in r:assert (root/r['still']).is_file(),r
    inspect(text,file);inspect(read('三维浏览.html'),'三维浏览.html')
    from xml.etree import ElementTree
    sheet=ElementTree.parse(q/'全校定位索引.svg').getroot()
    svg='{http://www.w3.org/2000/svg}';href='{http://www.w3.org/1999/xlink}href'
    links=[x.get(href).split('#map/')[-1]for x in sheet.iter(svg+'a')]
    assert len(links)==len(set(links))==76 and set(links)<=set(records)
    assert set(doc(q/'定位轮廓.json'))<=set(links)
    original=sheet.find(svg+'image').get(href).split(',',1)[1]
    assert base64.b64decode(original)==(art/'A01.jpg').read_bytes()
    assert pngjpg(q/'全校定位索引.png')==(1660,1800)
    summary['正北索引图']={'图中编号':len(links),'建筑与校门':56,'场地与景观':20}
    pages=['README.md','00_资料/参考资料索引.md','05_核对/v09/现场与模型.md']
    summary['图册']={'版本主文件逐一比对':9,'参考对读':len(data['pairs']),'含测点':len(data['marks']),
        '旧图入口':sum('previous'in c for c in data['cams'].values()),'文档链接数含外部链接':sum(textLinks(root/p)for p in pages)}
    print('GUIDE_OK',len(data['pairs']))

def archives():
    compare=doc('08_便携/v09_复建包重开.json')
    assert compare['通过'] and compare['主工程SHA256']==check['sha256']
    files=[check['path'],'08_便携/Mailu-v09-Field.html','08_便携/Mailu-v09-3D.zip','06_建模/核验/v09_建模脚本与检查记录.zip']
    packages={}
    readme=read('README.md')
    for path in files:
        f=root/path
        assert '/raw/refs/tags/v09/'+path in readme
        assert f.stat().st_size<100_000_000
        row=packages[path]={'字节':f.stat().st_size,'SHA256':sha(f)}
        if f.suffix!='.zip':continue
        with zipfile.ZipFile(f)as z:
            assert z.testzip()is None
            names=z.namelist()
            row['条目']=len(names)
            assert len(set(names))==len(names)
            for member in names:
                assert not member.startswith(('/','\\')) and '..' not in member and '\\'not in member
                assert not any(bad in member for bad in ('/工作/','/参考/','/网页/','/个人副本/','.blend','__pycache__'))
            if f.name.startswith('Mailu'):
                pref='Mailu-v09/'
                assert sum(n.endswith('.jpg')for n in names)==506
                assert sum(n.endswith('.webp')for n in names)==4
                assert all(n.startswith(pref)for n in names)
                assert hashlib.sha256(z.read(pref+'07_三维/校区数据.js')).hexdigest()==summary['三维浏览']['浏览数据SHA256']
                for layer in ('07_三维/场景.js','07_三维/页面.css'):
                    assert z.read(pref+layer).replace(b'\r\n',b'\n')==(root/layer).read_bytes().replace(b'\r\n',b'\n'),layer
                htmls=[n for n in names if n.endswith('.html')]
                assert len(htmls)==3
                for n in htmls:
                    content=z.read(n).decode('utf8')
                    for href in inspect(content,None):assert pref+unquote(href.split('#')[0]) in names,(n,href)
                    if n.endswith('/打开麦庐园.html'):
                        data=literal(content,'<script id="data" type="application/json">')
                        assert sum('previous'in c for c in data['cams'].values())==43
                        assert all(p['local']is None for p in data['photos'].values())
                        for c in data['cams'].values():
                            assert pref+c['img']in names and pref+c['thumb']in names
                            if 'previous'in c:assert pref+c['previous']['img']in names
                    if n.endswith('/09_实地核对.html'):assert literal(content,'const data=')['pack']
            else:
                pref='Mailu-v09-source/'
                assert row['SHA256']==compare['复建包SHA256']
                for n in names:
                    assert n.startswith(pref)
                    if n!=pref+'先读我.md':
                        # Git 在不同系统采用不同换行。只统一文本换行后复核。
                        assert z.read(n).replace(b'\r\n',b'\n')==(root/n[len(pref):]).read_bytes().replace(b'\r\n',b'\n'),n
    browser=doc('08_便携/v09_浏览复查.json')
    assert browser['通过'] and browser['便携包SHA256']==packages[files[2]]['SHA256']
    assert len(browser['界面截图'])==10
    for name,wh in browser['界面截图'].items():
        assert list(pngjpg(resource(root/'07_三维/界面/v09'/name)))==wh
    for name,dig in browser['界面SHA256（统一为LF）'].items():
        assert hashlib.sha256((root/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==dig
    summary['公开文件']=packages
    print('ARCHIVES_OK',[(k,v['字节'])for k,v in packages.items()])
def main():
    local='--local'in sys.argv
    base(local)
    if '--base'in sys.argv:return
    previews(local);field(web3(),local);guide(local);archives()
    out=root/'08_便携/v09_交付复查.json'
    summary['通过']=True
    if '--write'in sys.argv:out.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n','utf8',newline='\n')
    print('V09_OK',check['sha256'])
if __name__=='__main__':main()
