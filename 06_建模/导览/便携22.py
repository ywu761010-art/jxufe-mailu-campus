"""构造麦庐园 当前阶段的可离线浏览的轻量副本。只从校验过的 Blender 画面与公开索引取材。
在项目根目录运行 python -X utf8 06_建模/导览/便携22.py 24
工作目录中生成的 WebP 缓存可复用，改变原画或质量参数会更新缓存。
"""
import csv,json,re,sys,math,hashlib,os,io,time
from pathlib import Path
from collections import Counter
from urllib.parse import quote,unquote
from html.parser import HTMLParser
from zipfile import ZipFile,ZIP_DEFLATED,ZIP_STORED,ZipInfo
from PIL import Image
from 全景 import root,base,read,table,sha
from 本版总图 import assemble,build,text
from 对照册 import pages
rev=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdecimal() else 24
assert rev in (22,23,24)
tag='v'+str(rev);audit=root/'05_核对'/tag;art=root/'04_预览'/tag
scratch=root/'工作'/('便携'+str(rev))
scratch.mkdir(exist_ok=True,parents=True)
bundle='Mailu-'+tag
dest=root/'08_便携'/f'{bundle}-3D.zip'
repo='https://github.com/ywu761010-art/jxufe-mailu-campus'
def remote(v):
    return repo+(f'/raw/refs/tags/{tag}/' if v.endswith('.blend')else f'/blob/{tag}/')+quote(v)
def public(path):
    file=root/path
    if file.is_file():return file
    raise FileNotFoundError(path)
def code(im,limit,quality):
    im=im.convert('RGB')
    im.thumbnail((limit,limit),Image.Resampling.LANCZOS)
    stream=io.BytesIO()
    im.save(stream,'WEBP',quality=quality,method=3)
    return stream.getvalue(),im.size
def cache(file,limit,quality):
    digest=sha(file)
    name=f'{digest}_{limit}_{quality}'
    path=scratch/(name+'.webp')
    if path.is_file():
        with Image.open(path)as im:
            assert im.format=='WEBP'
            return path,im.size
    with Image.open(file)as im:
        data,sz=code(im,limit,quality)
    tmp=path.with_suffix('.part')
    tmp.write_bytes(data)
    tmp.replace(path)
    return path,sz
def serialize(o):
    return json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
def catalog(n):
    name=f'{n}_{pages[n][0]}.html'
    template=text(public(name))
    hit=re.search(r'<script[^>]+id="catalog"[^>]*>(.*?)</script>',template,re.S)
    assert hit,name
    return name,template,hit,json.loads(hit[1])
def authorized(n):
    s=root/f'05_核对/v{n}/预览检查.csv'
    items=table(s)
    if n==rev:items+=table(audit/'校园预览检查.csv')
    return {e['文件']:e['SHA256'].lower()for e in items}
HISTORIC=(496,61) if rev==24 else (528,62)
def pictureSettings(key,regular,older):
    # B55、B58、B59 的旧图在 v16 图册。拉杆两边使用相同的长边上限。
    if rev==24 and re.fullmatch(r'04_预览/(?:v24/(?:前版/)?(?:B55|B56|B58|B59|B60|D47)|v16/前版/(?:B55|B58|B59))\.jpg',key):
        return (1344,80)
    if not key.startswith(f'04_预览/{tag}/'):return older
    if key.split('/')[-1]in ('A01.jpg','A03.jpg','A04.jpg','E24.jpg'):return (2220,85)
    return regular if '/全景/'in key else (872,75)
def historical(prefetch=False):
    seen=set()
    for n in range(10,rev+1):
        _,_,_,book=catalog(n)
        allowed=authorized(n)
        for row in book['rows']:
            for key in ('image','old'):
                path=row[key]
                if not path or path in seen:continue
                assert path in allowed and sha(public(path))==allowed[path],(n,path)
                seen.add(path)
                if prefetch:
                    cache(public(path),*pictureSettings(path,(776,68),HISTORIC))
        if prefetch:print('已校验并缩放',n,len(seen),flush=True)
    return seen
def imageset():
    a={r['文件']:r['SHA256'].lower() for r in table(audit/'全景镜头.csv')}
    a.update({t:sha(public(t)) for t in historical(False)})
    assert all(re.fullmatch('04_预览/v[12][0-9]/(?:(?:前版|全景)/)?[A-Z][0-9]{2}\\.jpg',s)for s in a)
    return a
def prefetchOld():
    historical(True)
    fs=list(scratch.glob("*.webp"))
    print('缓存',len(fs),sum(f.stat().st_size for f in fs),flush=True)
if __name__=='__main__' and '准备'in sys.argv:
    prefetchOld();raise SystemExit(0)
class Pack:
    def __init__(self,width=794,quality=69,oldsize=528,oldquality=62):
        self.opts=(width,quality);self.hist=(oldsize,oldquality);self.files={};self.names={}
        self.authorized=imageset()
        for n in range(10,rev+1):
            for row in table(root/f'05_核对/v{n}/预览检查.csv'):
                assert self.authorized[row['文件']]==row['SHA256'].lower()
    def put(self,name,v):
        assert not name.startswith(('/','工作'))and '..' not in name.split('/') and name not in self.files,name
        if isinstance(v,str):v=v.encode('utf8')
        self.files[name]=v
    def add(self,name):self.put(name,public(name))
    def cover(self,key,mode='view'):
        if not key:return '',(0,0)
        if (key,mode)in self.names:return self.names[key,mode]
        if re.fullmatch('04_预览/v09/[A-Z][0-9]{2}\\.jpg',key):
            settings=(414,55)
        elif key.startswith(f'05_核对/{tag}/')and key.endswith('.png'):
            assert Path(key).name in ('视口_全校实体模式.png','底图_轮廓叠加.png','正北_去树白模.png')
            settings=(2140,83)
        else:
            assert key in self.authorized,key
            assert sha(public(key))==self.authorized[key],key
            settings=pictureSettings(key,self.opts,self.hist)
        target=key[:-4]+'.webp'
        if mode=='thumb':
            target=f'04_预览/{tag}/缩略/'+Path(target).name
            settings=(221,56)
        cached,dim=cache(public(key),*settings)
        if target not in self.files:self.put(target,cached)
        self.names[key,mode]=target,dim
        return target,dim
    def atlas(self):
        d=assemble(rev)
        for v in d['editions']:v['path']=remote(v['path'])
        d['file']=remote(d['file'])
        for pk,v in d['refs'].items():
            if v['url'] and not v['url'].startswith('http'):v['url']=remote(v['url'])
        for i,(id,c)in enumerate(d['cams'].items()):
            old=c.get('previous')
            if old:
                old['img'],(old['w'],old['h'])=self.cover(old['img'])
            c['thumb']=self.cover(c['img'],'thumb')[0]
            c['img'],(c['w'],c['h'])=self.cover(c['img'])
            c['pct']=round(100*c['w']/c['baseW'],1)
            if i%100==0:print('总图',i,flush=True)
        content=build(d)
        content=content.replace('江西财经大学 · 校园三维图册','江西财经大学 · 便携图册')
        content=content.replace('主工程 <span','下载工程 <span')
        content=content.replace(f'04_预览/{tag}/A01.jpg',f'04_预览/{tag}/A01.webp')
        for key in ('正北_去树白模','底图_轮廓叠加','视口_全校实体模式'):
            path=f'05_核对/{tag}/'+key+'.png'
            content=content.replace(path,self.cover(path)[0])
        for f in ('05_核对/v08/林地_隐去局部树冠检查.png','05_核对/v08/底图_轮廓叠加.png','05_核对/v08/视口_全校实体模式.png','01_白模/A01_两区正北俯视.png','README.md'):
            content=content.replace('href="'+f+'"','href="'+remote(f)+'"')
        for v in range(5,10):
            old=f'打开麦庐园_v0{v}.html'
            content=content.replace('href="'+old+'"','href="'+remote(old)+'"')
        self.put('打开麦庐园.html',content)
    def plates(self):
        for n in range(10,rev+1):
            name,template,match,data=catalog(n)
            for p in data['sources'].values():p['local']=''
            for r in data['rows']:
                r['image']=self.cover(r['image'])[0]
                r['thumb']=r['image']
                r['old']=self.cover(r['old'])[0]
            template=template[:match.start(1)]+serialize(data)+template[match.end(1):]
            self.put(name,re.sub('href="(03_全校/[^"]+\\.blend)"',lambda m:'href="'+remote(m[1])+'"',template))
            for loc in ('来源表.csv','逐图索引.csv'):
                self.add(f'00_资料/v{n}/'+loc)
            for loc in ('现场与模型.md','逐项复查.csv','实景对位点.csv'):
                fn=f'05_核对/v{n}/'+loc
                if (root/fn).is_file():self.add(fn)
        print('已打包分区图册',flush=True)
        site=text(root/'现场总索引.html')
        match=re.search(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>',site,re.S)
        assert match
        data=json.loads(match[1])
        assert not data.get('photos') and data['version']==rev
        for k,v in data['views'].items():
            v['path']=self.cover(v['path'])[0]
            v['prev']=self.cover(v['prev'])[0]
        self.put('现场总索引.html',site[:match.start(1)]+serialize(data)+site[match.end(1):])
        if rev>=23:
            review=f'05_核对/{tag}/修订回看.html'
            html=text(root/review)
            shots=extractJSON(html,'review')
            assert not shots['draft'] and shots['tag']==tag
            for q in shots['shots'].values():
                for key in ('picture','thumb','before'):
                    if key not in q:continue
                    # 总图将全景与分区图的缩略图统一放在本版缩略目录。
                    target=self.cover(q['picture'],'thumb')[0] if key=='thumb' else self.cover(q[key])[0]
                    assert target in self.files,target
                    html=html.replace(q[key],target)
            self.put(review,html)
            self.add(f'05_核对/{tag}/修订回看.csv')
        for pin in ['05_核对/v12/宿舍平面对照.html','05_核对/v14/店招逐牌.html']:
            doc=text(root/pin).replace("v12/缩略/","v12/").replace("+'.jpg'","+'.webp'")
            self.put(pin,doc)
        for item in [f'00_资料/{tag}/全校图像索引.csv',f'00_资料/{tag}/全校来源.csv',
                     '05_核对/v12/平面叠合.csv','05_核对/v12/投影面积抽查.csv','05_核对/v14/店招定位.csv','05_核对/v14/店招网格复核.csv','05_核对/v12/逐栋尺寸复核.csv',
                     f'05_核对/{tag}/补拍总索引.csv',f'05_核对/{tag}/07_分项台账.csv',f'05_核对/{tag}/07_道路清单.csv',
                     f'05_核对/{tag}/店招定位.csv',f'05_核对/{tag}/门廊铺地.csv',f'05_核对/{tag}/全景镜头.csv',
                     f'05_核对/{tag}/导览检查.csv',f'05_核对/{tag}/楼组轮廓.html',f'05_核对/{tag}/轮廓面积.csv',
                     f'05_核对/{tag}/分区导览.csv',f'05_核对/{tag}/群庐四周廊板.csv',f'05_核对/{tag}/东湖折桥铺地.csv',
                     f'05_核对/{tag}/南园分项.csv',f'05_核对/{tag}/出图方式.csv',f'05_核对/{tag}/出图清单.csv',
                     f'05_核对/{tag}/逐镜偏差.csv',f'05_核对/{tag}/网页机位检查.csv']:
            if (root/item).exists():self.add(item)
        # 便携版的浏览入口不依赖早期整本图册。
        for p in ['01_白模检查.md','02_水塔复核.md','04_修订量级.csv','06_底图逐项覆盖.csv','09_几何检查与版本.md','v09/现场与模型.md','v08/05_照片投影点.csv','v08/东段复查.md','v07/商街与生肖复查.md']:
            if (root/'05_核对'/p).is_file():self.add('05_核对/'+p)
        # 原始 SVG 的嵌入图较大，改用 A01 的便携图，投影尺寸不动。
        path=f'05_核对/{tag}/全校定位索引.svg'
        self.put(path,re.sub('data:image/jpeg;base64,[a-zA-Z0-9+/=]+',f'../../04_预览/{tag}/A01.webp',text(root/path)))
    def scene(self):
        d=read(root/f'05_核对/重开检查_{tag}.json')
        assert read(audit/'三维浏览数据.json')['原件SHA256'].lower()==d['sha256']
        for fn in ('校区数据.js','公寓视角.js','现场视角.js','原机位.js','页面.css','分区导览.js','导览点.js'):self.add('07_三维/'+fn)
        s=text(root/'07_三维/场景.js')
        s=s.replace('09_实地核对.html#','打开麦庐园.html#views/').replace('v09 对照 ↗','对应大图 ↗')
        self.put('07_三维/场景.js',s)
        t=text(root/'三维浏览.html')
        t=t.replace(d['path'],remote(d['path'])).replace('>主工程 ↗','>下载主工程 ↗')
        if rev>=24:
            assert all(f'04_预览/{tag}/缩略/{k}.webp' in self.files for k in [q['机位'] for q in table(audit/'全景镜头.csv')])
            t=t.replace('data-ext="jpg"','data-ext="webp"')
        self.put('三维浏览.html',t)
    def notes(self):
        """便携版的本地图像用 WebP。只在整库提供的内容指向对应版本，不自动加载外部图片。"""
        import posixpath
        fixes=Counter()
        for f in sorted(self.files):
            if not f.endswith('.md'):continue
            base=posixpath.dirname(f)
            def rewrite(m):
                img,label,link=m.groups()
                if link.startswith(('http:', 'https:', '#', 'mailto:')):return m.group()
                path,mark,part=link.partition('#')
                key=posixpath.normpath(posixpath.join(base,unquote(path)))
                assert key and not key.startswith(('/', '../','工作/','00_资料/参考/'))and '\\'not in key and ':'not in key,(f,link)
                webp=posixpath.splitext(key)[0]+'.webp'
                if key==dest.relative_to(root).as_posix():
                    # 构建时压缩包可能尚未生成。解压后对应本地说明，避免链接到自身或再次下载。
                    assert not img and not mark
                    loc=posixpath.relpath('先读我.txt',base);label='离线包说明';fixes['本地说明']+=1
                elif key in self.files:
                    loc=path;fixes['本地']+=1
                elif key.endswith(('.png','.jpg'))and webp in self.files:
                    loc=posixpath.relpath(webp,base);fixes['本地预览']+=1
                else:
                    assert (root/key).is_file() or (root/key).is_dir(),(f,key)
                    loc=remote(key) if (root/key).is_file() else repo+f'/tree/{tag}/'+quote(key)
                    fixes['完整仓库']+=1
                    img='';label+=' ↗' if '↗'not in label else ''
                return f'{img}[{label}]({loc}{mark}{part})'
            s=text(public(f))
            # 旧版的缩略图与原图组成嵌套链接。便携版只保留每处的一张预览。
            s=re.sub(r'\[!\[([^\[\]\n]*)\]\([^)\r\n]+\)\]\(([^)\r\n]+)\)',r'![\1](\2)',s)
            s=re.sub(r'(!?)\[([^\[\]\n]*?)\]\(([^)\r\n]+)\)',rewrite,s)
            self.files[f]=s.encode('utf8')
        print('便携说明链接',dict(fixes),flush=True)
    def save(self,profile):
        if rev>=24:self.notes()
        self.put('先读我.txt','\ufeff'+INFO)
        output=scratch/f'Mailu-{profile}.zip'
        with ZipFile(output,'w',compression=ZIP_DEFLATED,compresslevel=6)as z:
            for key,src in sorted(self.files.items()):
                buf=src.read_bytes() if isinstance(src,Path) else src
                item=ZipInfo(bundle+'/'+key,(2026,12,29,0,0,0))
                item.external_attr=0o100644<<16
                z.writestr(item,buf,compress_type=ZIP_STORED if key.endswith('webp')else ZIP_DEFLATED,compresslevel=6)
        print('size',profile,output.stat().st_size,'members',len(self.files),flush=True)
        return output
INFO=f"""江西财经大学 · 麦庐园南北区外景   {tag}
请先完整解压，再进入 Mailu-{tag} 目录。保留子目录和文件名。
「三维浏览.html」  选择分区导览可依次查看各处。点地图图标核对朝向，绿点可切换同组近景。输入老子像、群庐、英庐或其他地名，左键旋转，滚轮缩放。B55 看像座落点，B56 看朝向横路的题名，B58 看园路收口。点「原机位」可按图册构图看周围，在透视机位中用 W A S D 移动，Q 降 E 升，R 复位。
「05_核对/{tag}/修订回看.html」  按事项查看已修正和待核的部分。B55 看老子像前后变化，B58 看砖路收口。可以查镜号或输入 F137 等现场编号。
「打开麦庐园.html」  正北总图、建筑和道路查询、楼组轮廓叠合、625 个本版机位、分区对照册及版本索引。地表和楼高为估算。
「现场总索引.html」  根据 154 个补拍编号检索模型与照片描述。仅含本项目自制模型图，个人照片不在包内。
不需要安装插件或启动服务。用支持 WebGL 2 的浏览器打开。在「场景显示」勾选「节省显存」可降低显示分辨率。不支持三维显示时可直接打开图册中的同一机位。点总图中的「静帧导览」可逐张看图，不加载三维网格。
便携版为缩略预览。全部 625 个机位保留原比例，另含 v10–{tag} 的分区对照和历史记录。清单中的文件名和像素指完整仓库。05_核对/{tag}/现场与模型.md 可查修订依据、图片与估算，其中带 ↗ 的链接需要联网。
打开外部来源、下载可编辑工程和查阅较早历史图册需要网络。地图仅供外景模型核查，不能用于定位导航或施工。
地理数据 © OpenStreetMap contributors · ODbL 1.0   https://www.openstreetmap.org/copyright
公开项目 https://github.com/ywu761010-art/jxufe-mailu-campus/tree/{tag}
"""
def extractJSON(s,element):
    hit=re.search(r'<script[^>]*id="'+element+r'"[^>]*>(.*?)</script>',s,re.S)
    assert hit,element
    return json.loads(hit[1])
def verify(pkg):
    # 压缩包为白名单。确认没有把本机的实拍、原始下载或图册路径写入。
    import posixpath
    count=0
    with ZipFile(pkg)as archive:
        assert archive.testzip()is None
        names={s[len(bundle)+1:]for s in archive.namelist()}
        assert len(names)==len(archive.infolist())
        def get(f):return archive.read(bundle+'/'+f)
        class Links(HTMLParser):
            def handle_starttag(self,k,attrs):
                for a,v in attrs:
                    if a not in ('href','src')or not v or v.startswith(('http://','https://','#','data:','blob:','./#')):continue
                    if v=='./':continue
                    key=posixpath.normpath(posixpath.join(str(Path(f).parent).replace('\\','/'),unquote(v.split('#')[0])))
                    assert key in names,(f,key)
        exts=Counter()
        for f in sorted(names):
            ext=Path(f).suffix
            assert ext in ('.txt','.csv','.md','.svg','.js','.css','.html','.webp') and not re.search(r'(^/|\.\.|^工作|^00_资料/参考)',f),f
            exts[ext]+=1
            if ext=='.webp':
                assert f.startswith(('04_预览/',f'05_核对/{tag}/'))
                with Image.open(io.BytesIO(get(f)))as im:
                    im.load()
                    assert im.format=='WEBP' and not im.getexif()
                continue
            if f=='07_三维/校区数据.js':
                assert hashlib.sha256(get(f)).hexdigest()==sha(public(f))
                continue
            s=get(f).decode('utf-8-sig')
            assert not re.search(r'file:/{2,}|[a-zA-Z]:[\\/]Users[\\/]',s),f
            if ext=='.md' and rev>=24:
                for href in re.findall(r'\]\(([^)\r\n]+)\)',s):
                    if href.startswith(('https:','http:','#','mailto:')):continue
                    key=posixpath.normpath(posixpath.join(posixpath.dirname(f),unquote(href.split('#')[0])))
                    assert key in names,(f,href,key)
            if ext!='.html':continue
            if f=='打开麦庐园.html':
                d=extractJSON(s,'data')
                assert len(d['cams'])==625 and len(d['editions'])==rev
                assert all(not v['local']for v in d['photos'].values())
                for cam in d['cams'].values():
                    assert cam['img'] in names and cam['thumb']in names
                    with Image.open(io.BytesIO(get(cam['img'])))as im:assert im.size==(cam['w'],cam['h'])
                    if 'previous'in cam:assert cam['previous']['img']in names
            elif f==f'05_核对/{tag}/修订回看.html':
                d=extractJSON(s,'review')
                assert not d['draft'] and set(d['shots'])==set(k for item in d['items']for k in item['views'])
                for k,q in d['shots'].items():
                    assert q['picture']in names and q['thumb']in names
                    if 'before'in q:assert q['before']in names and q['book'].split('#')[0]in names
                assert len({q['id']for item in d['items']for q in item['fields']})==154
            elif f=='现场总索引.html':
                d=extractJSON(s,'index')
                assert 'photos'not in d and len(d['records'])==154
                for v in d['views'].values():assert v['path']in names and v['prev']in names
            elif '/'not in f and re.match(r'^\d\d_',f):
                d=extractJSON(s,'catalog')
                assert all(not v.get('local')for v in d['sources'].values())
                for v in d['rows']:
                    assert v['image']in names and v['thumb']in names and (not v['old']or v['old']in names)
                    count+=1
            Links().feed(s)
    print('离线引用与解码通过',count,exts,flush=True)
    return dict(分区镜头条目=count,文件分类=dict(exts),成员数=len(names))
def create():
    profiles=[(776,68,*HISTORIC)]
    if rev==24:profiles.append((750,67,482,61))
    profiles.extend([(693,65,*HISTORIC),(666,64,442,57),(568,60,398,56)])
    for params in profiles:
        out=Pack(*params)
        out.atlas();out.plates();out.scene()
        pkg=out.save(params[0])
        if pkg.stat().st_size<=(103800000 if rev==24 else 102400000):break
    else:raise RuntimeError('压缩后体积仍偏大，请检查清单。')
    report=verify(pkg)
    report.update(文件=dest.relative_to(root).as_posix(),字节=pkg.stat().st_size,SHA256=sha(pkg),三维数据SHA256=sha(root/'07_三维/校区数据.js'),
        本版镜头=625,现场索引=154,分区册=f'v10–{tag}',常规图长边上限=out.opts[0],历史画面长边上限=out.hist[0],
        说明='离线副本保留三维数据原件。预览图转为 WebP 并缩小，完整图片在仓库。查阅校方原文、下载 Blender 工程和历史归档需要网络。')
    dest.parent.mkdir(exist_ok=True)
    pkg.replace(dest)
    (audit/'离线包.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(dest,report['字节'],report['SHA256'])
if __name__=='__main__':create()
