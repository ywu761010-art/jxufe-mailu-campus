"""从已核验的工程生成同版定位轮廓、出片分组、图库与缩图校验表。

先运行 python -X utf8 06_建模/导览/全景.py 布局 23，按清单使用 render.py。
已有对照册与全校核对的主图直接复用，其他镜头取自同一工程的独立工作目录。
发布数据只收录本项目的 Blender 出图，脚本不遍历实拍目录。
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
    dump(ver/'出图清单.csv',rows)
    print(tag,len(out),'组建筑与校门',len(meta),'镜头',len(batches),'批次')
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
        if len(out)%50==0:print('ATLAS',len(out),flush=True)
    dump(ver/'全景镜头.csv',out)
    print('已核对',len(out),'张大图和缩略图')
if __name__=='__main__':
    if sys.argv[1]=='布局':layout(int(sys.argv[2]))
    elif sys.argv[1]=='图库':make(int(sys.argv[2]),sys.argv[3])
    else:raise SystemExit('使用 布局 版号 或 图库 版号 工作目录')
