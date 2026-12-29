"""从已核验的工程生成同版定位轮廓、出片分组、图库与缩图校验表。

先运行 python -X utf8 06_建模/导览/全景.py 布局 24，该清单为 render.py 的 Cycles 预设。
已有对照册与全校核对的主图直接复用，其他镜头取自同一工程的独立工作目录。
v24 按实际出图记录区分 Blender Cycles 与基于工程网格的 OpenGL 取景，不遍历实拍目录。
用“来源 24 补图目录 主图目录 全幅目录 前版目录”在压缩预览后、生成图库前登记。
"""
import csv,sys,json,math,hashlib,re
from pathlib import Path
from collections import defaultdict,Counter
from PIL import Image,ImageStat
base=Path(__file__).resolve().parent
root=base.parents[1]
def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))
def table(p):
    with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def dump(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def outline(v):
    x,y,*p=v['ab']
    def get(u,w,ang):
        a=math.radians(ang)
        return [round(x+u*math.cos(a)-w*math.sin(a),3),round(y+u*math.sin(a)+w*math.cos(a),3)]
    if len(p)==3:
        w,h,ang=p
        return [get(w*s/2,h*t/2,ang)for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    r,t,a,b=p
    n=max(5,math.ceil(abs(b-a)/3))
    return [get(d,0,a+(b-a)*i/n)for d,ids in ((t,range(n+1)),(r,reversed(range(n+1))))for i in ids]
def layout(stage):
    tag='v'+str(stage);ver=root/'05_核对'/tag
    earlier=read(root/'05_核对/v09/定位轮廓.json')
    items=read(ver/f'构件_{tag}.json')
    ledger=table(ver/'07_分项台账.csv')
    out={}
    for r in ledger:
        if r['类别'] not in ('建筑','校门'):continue
        code=r['编号'];src=items.get(code)
        poly=[outline(v)for v in src['blocks']]if src else earlier[code]['定位轮廓']
        assert len(poly)==int(r['体块'])>0,(code,len(poly),r['体块'])
        out[code]=dict(名称=r['名称'],层数=r['层数说明'],米制中心=[float(r['局部'+i+'米'])for i in 'XY'],体块数=len(poly),定位轮廓=poly,
                       依据='本版构件表' if src else '底图沿用 v09，主轮廓未改')
    assert len(out)==56
    (ver/'定位轮廓.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf8')
    meta=read(root/f'05_核对/镜头_{tag}.json')
    assert len(meta)==len({v['镜号']for v in meta})
    model=read(root/f'05_核对/重开检查_{tag}.json')
    assert model['pass'] and model['sha256']==sha(root/model['path'])
    close=[a['镜号']for a in table(base.parent/f'视角{stage}.csv')]
    master='A01 A02 A03 A04 E24 B55 B56 B57 B58 B59 B60'.split()
    master=[k for k in master if k not in close]
    bins=defaultdict(list)
    for v in meta:
        k=v['镜号']
        if k not in close+master:bins[v['视图层']].append(k)
    batches=[('对照册',100,32,close),('校园',100,24,master)]
    for layer in sorted(bins):
        ids=bins[layer]
        for j in range(0,len(ids),30):batches.append(('全景',60,14,ids[j:j+30]))
    rows=[]
    for i,(kind,w,s,ids)in enumerate(batches):
        assert len(ids)==1 or 'J04'not in ids
        rows.append(dict(批号='%02d'%i,图组=kind,分辨率百分比=w,采样上限=s,机位=' '.join(ids)))
    if stage==24:
        for r in rows:r['用途']='Cycles 预设，实际出图见出图方式.csv'
    dump(ver/'出图清单.csv',rows)
    print(tag,len(out),'组建筑与校门',len(meta),'镜头',len(batches),'批次')
def cycle_sample_key(label,info):
    if not label.startswith('cycles.'):return False
    if label.endswith('.samples'):return True
    # 长视图层名写入 PNG 时会截短键名。V37 同前缀的三个计时键也恰好在第 57 个字节截断。
    return (len(label)==57 and label.endswith('.sample')
            and all(label[:-6]+suffix in info for suffix in ('total_','render','synchr')))

def issue(stage,rawDir,mainDir,overheadDir,previousDir):
    """为 v24 记录实际出图。逐份核查原尺寸图、发布 JPEG 和两个版本的来源。"""
    from io import BytesIO
    if stage!=24:raise ValueError('该表只适用于 v24 的机位及渲染设置')
    dirs=[(root/p).resolve()for p in (rawDir,mainDir,overheadDir,previousDir)]
    assert all((root/'工作').resolve() in p.parents and p.is_dir()for p in dirs)
    ver=root/'05_核对/v24'
    cams={v['镜号']:v for v in read(root/'05_核对/镜头_v24.json')}
    version={k:read(root/'05_核对'/k/'三维浏览数据.json')for k in ('v23','v24')}
    modelNames={}
    for k,info in version.items():
        proof=read(root/f'05_核对/重开检查_{k}.json')
        modelNames[k]=Path(proof['path']).name
        assert proof['pass'] and proof['sha256']==info['原件SHA256']==sha(root/proof['path'])
    assert sha(root/'07_三维/校区数据.js')==version['v24']['浏览数据SHA256']
    lens=sha(root/'07_三维/原机位.js')
    plan={k:r for r in table(ver/'出图清单.csv')for k in r['机位'].split()}
    assert len(plan)==625 and cams.keys()==plan.keys()
    checks=table(ver/'校园预览检查.csv')+table(ver/'预览检查.csv')
    hashes={r['文件']:r['SHA256']for r in checks}
    # 公开前清理界面中记住的目录会改变文件散列。仅当源图校验和与旧记录一致时沿用原出图记录。
    ledger=ver/'出图方式.csv'
    prior={r['文件']:r for r in table(ledger)} if ledger.is_file() else {}
    assert len(hashes)==len(checks)==26
    results=[]
    for tag,keys in [('v24',cams),('v23',[r['机位']for r in checks if r.get('模型')=='v23'])]:
        for k in keys:
            batch=plan[k];old=tag=='v23';detail=batch['图组']=='全景'
            big=k in {'E24','B55','B58','B59'}
            i=3 if old else 0 if detail else 2 if big else 1
            pct=81 if old else int(batch['分辨率百分比'])
            src,=dirs[i].glob(k+'_*.png')
            gl=src.name.endswith('_立体检查.png')
            assert not gl or i!=1
            dest='04_预览/v24/'+('前版/' if old else '全景/' if detail else '')+k+'.jpg'
            img=BytesIO()
            with Image.open(src)as pic:
                # Blender 的内部原图带有横纵分辨率、工程和镜头标签，发布时只转存像素。
                assert pic.format=='PNG' and set(pic.getexif())<={282,283},src.name
                if not gl:
                    def field(name):
                        value=pic.info[name]
                        try:return value.encode('latin1').decode('utf8')
                        except UnicodeError:return value
                    assert Path(field('File').replace('\\','/')).name==modelNames[tag],(tag,k)
                    assert field('Camera').startswith(k+' '),(tag,k)
                    seen=[int(v)for label,v in pic.info.items()if cycle_sample_key(label,pic.info)]
                    assert seen==[20 if old else int(batch['采样上限'])],(tag,k,seen)
                w,h=pic.size
                assert all(abs(cams[k][n]*pct/100-z)<1.1 for n,z in zip(('宽','高'),(w,h))),(k,w,h,pct)
                pic.convert('RGB').save(img,format='JPEG',quality=93 if old else 89 if detail else 94,subsampling=0,optimize=True)
            digest=hashlib.sha256(img.getvalue()).hexdigest()
            if not detail:assert sha(root/dest)==hashes[dest]==digest,(dest,'主图与发布记录不符')
            # 以单个输出像素的边长为单位。Cycles 栏记录自适应采样的上限。
            samples=20 if old else int(batch['采样上限'])
            public_sha=version[tag]['原件SHA256']
            source_sha=sha(src)
            former=prior.get(dest,{})
            capture_sha=public_sha
            if former.get('出图PNG校验')==source_sha and former['模型']==tag:
                archived=version[tag].get('发布清理',{}).get('出图工程SHA256')
                if former['工程SHA256']==archived:
                    capture_sha=archived
            results.append(dict(机位=k,模型=tag,机位版本='v24',图组='前版'if old else batch['图组'],渲染方式='OpenGL'if gl else 'Blender Cycles',
                Cycles采样上限=''if gl else samples,每边超采样=(2 if detail else 3)if gl else '',
                图块边长=(1536 if detail else 1710 if old else 1701)if gl else '',
                阴影贴图边长=(2560 if detail else 3000 if old else 3072)if gl else '',
                分辨率百分比=pct,宽=w,高=h,文件=dest,SHA256=digest,出图PNG校验=source_sha,工程SHA256=capture_sha,发布版工程SHA256=public_sha,
                浏览网格SHA256=version[tag]['浏览数据SHA256']if gl else '',原机位脚本SHA256=lens if gl else ''))
            if len(results)%100==0:print('SOURCE',len(results),flush=True)
    assert len(results)==634 and len({r['文件']for r in results})==634
    dump(ver/'出图方式.csv',results)
    print(Counter((r['模型'],r['渲染方式'])for r in results))

def make(stage,src):
    tag='v'+str(stage);ver=root/'05_核对'/tag
    folder=(root/src).resolve()
    assert (root/'工作').resolve() in folder.parents
    model=read(root/f'05_核对/重开检查_{tag}.json')
    assert model['pass'] and sha(root/model['path'])==model['sha256']
    art=root/'04_预览'/tag
    (art/'全景/缩略').mkdir(exist_ok=True,parents=True)
    plan={k:r for r in table(ver/'出图清单.csv')for k in r['机位'].split()}
    meta={c['镜号']:c for c in read(root/f'05_核对/镜头_{tag}.json')}
    assert meta.keys()==plan.keys() and len(meta)==model['cameras']
    actual={r['机位']:r for r in table(ver/'出图方式.csv')if r['模型']==tag}if stage==24 else {}
    if stage==24:assert actual.keys()==meta.keys()
    out=[]
    def path(p):return p.relative_to(root).as_posix()
    for k,v in meta.items():
        assert re.fullmatch('[A-Z][0-9]{2}',k)
        job=plan[k];factor=int(job['分辨率百分比'])/100
        dest=art/'全景' if job['图组']=='全景'else art
        jpg=dest/(k+'.jpg');th=dest/'缩略'/jpg.name
        if job['图组']=='全景':
            raw,=folder.glob(k+'_*.png')
            with Image.open(raw)as image:
                assert image.format=='PNG'
                rgb=image.convert('RGB')
                rgb.save(jpg,quality=89,optimize=True,subsampling=0)
                rgb.thumbnail((408,268),Image.Resampling.LANCZOS)
                rgb.save(th,quality=86,optimize=True)
        with Image.open(jpg)as im,Image.open(th)as preview:
            w,h=im.size
            assert im.format==preview.format=='JPEG' and not im.getexif()and not preview.getexif()
            assert abs(w-v['宽']*factor)<1.1 and abs(h-v['高']*factor)<1.1,(k,w,h,v['宽'],v['高'])
            # 等比缩放后的短边允许一次像素取整，不让超宽店招和竖幅机位采用不同容差。
            short=abs(preview.width*h/w-preview.height)if w>=h else abs(preview.height*w/h-preview.width)
            assert preview.width<=408 and preview.height<=268 and short<=1.01,(k,preview.size)
            pix=ImageStat.Stat(im.convert('L'));mean,sig=pix.mean[0],pix.stddev[0]
            assert 2<mean<253 and sig>2,(k,mean,sig)
            preview.load()
        out.append(dict(机位=k,名称=v['名称'],文件=path(jpg),缩略=path(th),宽=w,高=h,视图层=v['视图层'],批号=job['批号'],
                        分辨率百分比=job['分辨率百分比'],采样上限=job['采样上限'],亮度均值=round(mean,2),标准差=round(sig,2),
                        SHA256=sha(jpg),缩图SHA256=sha(th)))
        if stage==24:
            rec=actual[k]
            assert (rec['文件'],rec['SHA256'])==(path(jpg),out[-1]['SHA256'])
            out[-1].update(渲染方式=rec['渲染方式'],采样上限=rec['Cycles采样上限'],每边超采样=rec['每边超采样'])
        if len(out)%50==0:print('ATLAS',len(out),flush=True)
    dump(ver/'全景镜头.csv',out)
    print('已核对',len(out),'张大图和缩略图')
if __name__=='__main__':
    if sys.argv[1]=='布局':layout(int(sys.argv[2]))
    elif sys.argv[1]=='来源':issue(int(sys.argv[2]),*sys.argv[3:])
    elif sys.argv[1]=='图库':make(int(sys.argv[2]),sys.argv[3])
    else:raise SystemExit('使用 布局 版号 或 图库 版号 工作目录')
