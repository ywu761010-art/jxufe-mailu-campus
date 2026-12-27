"""v09 现场复核资源。Python 标准库打包，重新压制预览时另需本机已有的 Pillow。
原尺寸图来自 Blender。参考照片只从本地目录读取，发行文件不打包外部图片或网页。
"""
from pathlib import Path
import csv,json,re,sys,hashlib,io,base64,datetime
from 条目 import groups,pair,framegif
here=Path(__file__).resolve().parent;root=here.parents[1]
cfg=json.loads((here/'镜头.json').read_text('utf-8-sig'))
audit=root/'05_核对/v09';art=root/'04_预览/v09';docs=root/'00_资料'
work=root/'工作';scratch=work/'实地9';scratch.mkdir(exist_ok=True,parents=True)
def read(p):return json.loads(p.read_text('utf-8-sig'))
def table(p):
    with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def emit(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def js(a):
    return json.dumps(a,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def file(p,b):p.parent.mkdir(exist_ok=True,parents=True);p.write_text(b,'utf8',newline='\n')
def plates():
    rows=table(audit/'牌面投影.csv')
    assert len(rows)==len({s['牌号']for s in rows})==84
    rects={s['牌号']:[s['立面'],*(float(s[k]) for k in ('左','上','右','下'))]for s in rows}
    extra={s['立面']:{'宽':int(s['图宽']),'高':int(s['图高'])}for s in rows if s['立面'].startswith('Z')}
    assert set(extra)=={'ZA','ZC','ZB'}
    return rects,extra
def encode(draft=False):
    from PIL import Image,ImageStat
    rows=[]
    primary=root/read(root/'05_核对/重开检查_v09.json')['path']
    thumbs=art/'导览缩图';thumbs.mkdir(exist_ok=True,parents=True)
    meta={d['镜号']:d for d in read(root/'05_核对/镜头_v09.json')}
    for old in (False,True):
        keys=cfg['旧版'] if old else cfg['展示']+cfg['补充']
        if not old:
            assert set(keys)==set(meta)and len(keys)==len(meta)
            _,extra=plates()
            meta.update(extra)
            keys=keys+list(extra)
        raw=art/('对照原尺寸'if old else'原尺寸')
        out=art/'对照'if old else art
        out.mkdir(parents=True,exist_ok=True)
        for k in keys:
            files=list(raw.glob(k+'_*.png'))
            if (len(files)!=1 or (not old and files[0].stat().st_mtime<primary.stat().st_mtime)) and draft:continue
            assert len(files)==1,k
            src=files[0];dst=out/(k+'.jpg')
            if not old:assert src.stat().st_mtime>=primary.stat().st_mtime,k
            portable=scratch/(('old-' if old else 'new-')+k+'.jpg')
            with Image.open(src)as im:
                w,h=im.size;scale=(.61 if old else 1)
                assert min(w,h)>=792*scale and all(abs(int(meta[k][field]*scale)-actual)<=1 for field,actual in [('宽',w),('高',h)]),(k,w,h)
                if not dst.is_file()or dst.stat().st_mtime<src.stat().st_mtime or not portable.is_file():
                    pic=im.convert('RGB')
                    pic.save(dst,quality=90 if not old else 85,subsampling=0 if k.startswith(('S','Z'))and not old else 2,optimize=True)
                    size=(1640 if k.startswith('Z')or k.startswith('S')and k[1:].isdigit()and int(k[1:])>=12 else 1280)if not old else 836
                    pic.thumbnail((size,size),Image.Resampling.LANCZOS)
                    pic.save(portable,quality=82 if not old else 75,optimize=True)
            with Image.open(dst)as o:
                o.load();assert o.size==(w,h)
                if not old and k not in extra:
                    thumb=thumbs/(k+'.jpg')
                    if not thumb.exists()or thumb.stat().st_mtime<dst.stat().st_mtime:
                        small=o.copy()
                        small.thumbnail((448,448),Image.Resampling.LANCZOS)
                        small.save(thumb,quality=81,optimize=True)
                o.thumbnail((94,94))
                x=ImageStat.Stat(o.convert('L'))
                assert 10<x.mean[0]<249 and x.stddev[0]>9,(k,x.mean,x.stddev)
            rows.append(dict(版本='v08'if old else'v09',镜号=k,预览=dst.relative_to(root).as_posix(),宽=w,高=h,亮度=round(x.mean[0],2),明暗标准差=round(x.stddev[0],2),SHA256=sha(dst)))
    if not draft:emit(audit/'预览检查.csv',rows)
    print('Validated previews',len(rows))
def frames():
    # 保留画面不作修补。原动图与定帧均仅供本地对读。
    from PIL import Image
    folder=docs/'参考'/'定帧';folder.mkdir(exist_ok=True,parents=True)
    for k,frames in [('P20_14',(68,76,101)),('P20_09',(69,)),('P20_07',(0,))]:
        with Image.open(docs/'参考'/(k+'.gif'))as im:
            for n in frames:
                im.seek(n)
                im.convert('RGB').save(folder/f'{k}_{n:03d}.png')
def viewpoints(cams,ledger,shop):
    """正北正交镜头上标示核对对象。标签偏移仅避让文字，落点使用米制坐标。"""
    xy={r['编号']:[float(r['局部'+a+'米'])for a in 'XY']for r in ledger if r['局部X米'] and r['局部Y米']}
    def plan(key,width,metres,points):
        c=cams[key]
        assert c['类型']=='ORTHO' and max(map(abs,c['旋转']))<.0001 and c['偏移X']==c['偏移Y']==0
        height=width*c['高']/c['宽'];x,y,_=c['位置']
        scale=max(width,height)/c['正交画幅m']
        targets=[]
        for label,site,view,u,v in points:
            px,py=xy[site] if isinstance(site,str)else site
            node=[round(width*.5+(px-x)*scale,2),round(height*.5-(py-y)*scale,2)]
            assert 0<node[0]<width and 0<node[1]<height
            assert view in cfg['展示'] or view.startswith('stores/')
            targets.append([label,view,*node,u,v])
        return dict(key=key,width=width,height=round(height,3),bar=round(scale*metres,3),metres=metres,targets=targets)
    campus=plan('A01',360,100,[
        ('8 号门','N1.08','G08',238,34),('三食堂','N1.03','R12',304,111),
        ('问鼎广场','N3.P','P37',98,112),('银杏路','R39','P34',245,151),
        ('7 号门','N2.07G','G07',93,182),('6 号门','S7.06','G06',238,216),
        ('商业街',(-44,298.5),'K01',76,246),('十二生肖','S7.P','K04',260,258),
        ('西看台','S4.04','W02',314,326),('水塔','S7.T1','D01',80,310),
        ('图文楼','S1.02','R01',112,353),('至善广场','S1.P2','T02',256,387),
        ('一教西口','SB13','P32',61,420),('荟庐入口',(-275.84,-192.36),'H16',48,504),
        ('明德植坛',(0,-225.2),'M11',265,487),('5 号门','S1.01','G05',231,565)])
    positions=[]
    for letter,u,v in [('F',94,34),('D',230,34),('B',517,34),('E',94,187),('C',230,187),('A',517,187)]:
        signs=[s for s in shop if s['牌号'][0]==letter and s['立面']=='沿街']
        centre=[sum(float(s['中心'+a])for s in signs)/len(signs)for a in 'XY']
        positions.append((letter+' 排',centre,'stores/'+letter,u,v))
    positions+=[('扶梯',(-90.4,298.5),'S09',162,145),('广场','S7.P','K08',407,154)]
    return [campus,plan('K01',600,20,positions)]

def letter_window(cams):
    """以旗台到字心的方向统一观察方向。图面点手选，像素位置按左上角为原点。"""
    c=cams['T02']
    assert c['类型']=='ORTHO'and max(map(abs,c['旋转']))<.0001
    assert c['位置'][:2]==[0,14]and c['偏移X']==c['偏移Y']==0
    k=max(c['宽'],c['高'])/c['正交画幅m']
    source={r['图片ID']:r for r in table(docs/'逐图索引.csv')if r['图片ID']in ('P21_08','P21_09')}
    observed={'臻':(718,525),'于':(33,286),'至':(101,329),'善':(176,334),
              '敬':(119,32),'业':(198,36),'乐':(265,75),'群':(302,144)}
    windows=[]
    for r in table(audit/'八字方向.csv'):
        char=r['字'];x,y=observed[char]
        ref,fx,fy,crop=('P21_08',543,421,100) if char=='臻'else ('P21_09',149,181,64)
        u=c['宽']/2+float(r['X'])*k;v=c['高']/2-(float(r['Y'])-14)*k
        windows.append(dict(侧=r['侧'],北起=r['北起'],字=char,镜号='T02',模型图宽=c['宽'],模型图高=c['高'],
                         模型字心X=round(u,3),模型字心Y=round(v,3),模型裁幅px=round(k*10.5,3),
                         参考=ref,参考图幅=source[ref]['宽高'],旗心X=fx,旗心Y=fy,字心X=x,字心Y=y,裁幅px=crop,
                         限制='另取广角图，远近透视明显'if char=='臻'else'人工点选旗心与字心，图边可能缺一角'))
    assert ''.join(w['字']for w in windows)=='臻于至善敬业乐群'
    emit(audit/'至善逐字取景.csv',windows)
    return dict(sites=windows,hashes={i:r['SHA256']for i,r in source.items()})

def data():
    cams={r['镜号']:r for r in read(root/'05_核对/镜头_v09.json')}
    refs={r['ID']:{'date':r['时间'],'title':r['来源'],'region':r['区域'],'text':r['用途与限制'],'url':r['URL']if r['URL'].startswith('https://')else''}for r in table(docs/'来源表.csv')}
    for r in table(docs/'逐图索引.csv'):
        a=refs[r['出处ID']]
        refs[r['图片ID']]={**a,'text':r['对应区域'],'src':'00_资料/'+r['本地']}
    shop=table(audit/'店招定位.csv');loose=table(audit/'未定位招牌.csv')
    extra=table(audit/'建筑近景.csv');ledger=table(audit/'07_分项台账.csv')
    staticKeys=set(re.findall(r"preset\(\w+,'([^']+)'",(root/'07_三维/场景.js').read_text("utf8")))|{'G06','G07','G08','S12','S13','S14','S15','S16','S17'}
    assert len(set(cfg['展示']))==133 and len(cfg['旧版'])==43
    groupset={};views={};correspond=[];used=set()
    measured=read(audit/'照片对位汇总.json')['按镜头']
    points=table(audit/'照片对位点.csv')
    for g,name,user,owner,codes,done,tbd,shoot,sources in groups:
        groupset[g]=dict(name=name,user=user,owner=owner,ids=codes.split(),done=done,tbd=tbd,shoot=shoot)
        for k in codes.split():
            cam=cams[k]
            ids=re.findall(r'\b[A-Z]\d\d(?:_\d\d)?\b|\bOSM\b',cam['参考'].split('·')[0])
            if k in pair:
                key,obs=pair[k]
                assert key in refs,key
                ids.insert(0,key)
            else:
                obs=(cam['参考'].split('·',1)[1].strip()+'。'if'·'in cam['参考'] else '')+tbd
            if k.startswith('R'):
                buildings=[r for r in ledger if k in r['建议镜号'].split() and r['类别']=='建筑']
                if buildings:
                    e=next((r for r in extra if r['编号']==buildings[0]['编号']),None)
                    if e and k not in pair:obs=e['可见形制或资料']+'。仍为估计的部分包括'+e['估算及限制'].rstrip('。')+'。'
            if k in measured:
                info=measured[k]
                worst=max((r for r in points if r['镜号']==k and float(r['权重'])==0),key=lambda r:float(r['距离px']))
                obs+=f" 在原图上另查 {info['核查点']} 点，平均相差 {info['核查点平均差px']} px（图宽的 {info['核查均差占图宽百分数']}%）。差异最大的是{worst['点位']}，约 {worst['距离px']} px。"
            if 'M01' in ids and 'M01_05'not in ids and 'M01_06'not in ids:ids+=['M01_06'if g=='Y'or k in ('R12','D08','D09')else'M01_05']
            # 附图只能说明对照范围内的细节，器材室、车位和各门不得以邻处照片充当实景。
            related=sources.split()
            if k in ('G06','G07','G08','G10'):related=['M01_05','M01_06','J03','U06','U18']
            if g=='R'and not k.startswith('R'):related=[]
            if g=='R'and k.startswith('R'):related=['K91']if k in('R10','R12')else[]
            if k in ('W07','W06','W08'):related=['H01_09','W91_07','U17']
            order=list(dict.fromkeys(s for s in ids+related if s in refs))
            if not order:order=['M01']
            used.update(order)
            view=k if k in staticKeys else owner
            if k.startswith('R')and buildings:view=buildings[0]['编号']
            if k in('K07','K11','J06','K02','K12'):view='S7.R'if k=='K11'else'S7.E'
            if k in('K08','K05','K10'):view='S7.A'if k!='K08'else'S7.P'
            if k in('Q02','Q08'):view='S7.Q2'if k=='Q02'else'S7.Q8'
            if k in ('A03','A04'):view='south'if k=='A03'else'north'
            if k in ('D08','D09','D05','D12','E19'):view='N4.01'if k=='D09'else'north'
            if k in ('D03','D04','B08'):view={'D03':'S2.B','D04':'S2.P','B08':'S7.P'}[k]
            views[k]=dict(title=cam['名称'],g=g,w=cam['宽'],h=cam['高'],mode=cam['类型'],old=k in cfg['旧版'],ids=order,remark=obs,cam=cam['参考'],jump=view)
            correspond.append(dict(镜号=k,场景=cam['名称'],分组=name,原件镜头说明=cam['参考'],取景或定位资料=' '.join(order),旧版同机位='有'if k in cfg['旧版']else'',核对及限制=obs,补拍建议=shoot))
    assert set(views)==set(cfg['展示'])and len(correspond)==133
    assert {f'U{i:02d}'for i in range(1,19)}==set(k for entry in groups for k in entry[2].split())
    for r in shop+loose:
        for x in r['资料ID'].split():assert x in refs,x;used.add(x)
    emit(audit/'同角度复查.csv',correspond)
    rects,extra=plates()
    assert set(rects)=={s['牌号'] for s in shop}
    return dict(words=letter_window(cams),maps=viewpoints(cams,ledger,shop),plates=rects,extra=list(extra),groups=groupset,views=views,ref={k:r for k,r in refs.items()if k in used},order=list(views),shops=shop,loose=loose,gif=framegif)
def inline(p):return 'data:image/jpeg;base64,'+base64.b64encode(p.read_bytes()).decode('ascii')
def build(draft=False,portable=False,package=False):
    model=data();model['portable']=portable;model['pack']=package
    template=(here/'模板.html').read_text('utf-8-sig')
    if portable:
        model['pics']={k:inline(scratch/('new-'+k+'.jpg'))for k in list(model['views'])+model['extra']}
        model['old']={k:inline(scratch/('old-'+k+'.jpg'))for k in cfg['旧版']}
    dest=scratch/'09_实地核对.html'if draft or package else root/('08_便携/Mailu-v09-Field.html'if portable else'09_实地核对.html')
    if package:dest=scratch/'pack.html'
    page=template.replace('/*STYLE*/',(here/'照片.css').read_text('utf-8-sig')).replace('/*APP*/',(here/'复查.js').read_text('utf-8-sig')).replace('/*DATA*/',js(model))
    if draft:page=page.replace('<head>','<head><base href="../../">')
    file(dest,page);print('Saved',dest.name,round(dest.stat().st_size/1e6,3))
if __name__=='__main__':
    if 'frames' in sys.argv:frames()
    if 'encode' in sys.argv:encode('draft'in sys.argv)
    if 'data' in sys.argv:print('FIELD',len(data()['views']))
    if 'draft' in sys.argv and 'encode'not in sys.argv:build(draft=True)
    if 'release' in sys.argv:build();build(portable=True);build(package=True)
