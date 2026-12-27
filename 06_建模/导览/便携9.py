"""不含外部照片、网页、个人备注或原始 Blender 文件的离线浏览包。
在实地9/生成.py encode release 与生成导览.py 之后运行。仅压制图片时需要 Pillow。
"""
from pathlib import Path
from urllib.parse import quote,unquote
import posixpath
from html.parser import HTMLParser
from zipfile import ZipFile,ZIP_DEFLATED,ZIP_STORED
import hashlib,json,re
from PIL import Image
from 第九版 import root,base,collect9,cfg,art
work=root/'工作/实地9'
dest=root/'08_便携/Mailu-v09-3D.zip'
repo='https://github.com/ywu761010-art/jxufe-mailu-campus'
pref='Mailu-v09/'
white='01_白模/A01_两区正北俯视.png'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def remote(path):
    return repo+('/raw/refs/tags/v09/' if path.endswith('.blend')else '/blob/v09/')+quote(path)
def patch(page,d):
    # 历史版图册需要相应版图片，跳到仓库查阅完整工程。仅留当前与 43 张旧版同镜头。
    for v in d['editions']:
        page=page.replace('href="'+v['path']+'"','href="'+remote(v['path'])+'"')
    for suffix in ('05','06','07','08'):
        old=f'打开麦庐园_v{suffix}.html'
        page=page.replace('"'+old+'"','"'+remote(old)+'"')
    for doc in ('README.md','05_核对/v08/底图_轮廓叠加.png','05_核对/v08/视口_全校实体模式.png','05_核对/v08/林地_隐去局部树冠检查.png'):
        page=page.replace(doc,remote(doc))
    return page
def path_for(k,old=False):
    if not old and k in ('A01','A03','A04','Y11','B07'):return root/art/(k+'.jpg')
    return work/(('old-' if old else'new-')+k+'.jpg')
def guide(d):
    src=patch((base/'图册.html').read_text('utf8'),d)
    for k,c in d['cams'].items():
        if k not in cfg['旧版']:c.pop('previous',None)
        for old in ([False,True]if 'previous'in c else [False]):
            cam=c['previous']if old else c
            with Image.open(path_for(k,old))as im:
                cam.update(w=im.width,h=im.height,pct=round(im.width/c['baseW']*100,1))
    for rec in d['photos'].values():rec['local']=None
    for v in d['pairs'].values():v.pop('still',None)
    for v in d['editions']:v['path']=remote(v['path'])
    assert sum('previous'in c for c in d['cams'].values())==43
    for key,val in [('@@DATA@@',json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')),
                    ('@@CSS@@','<style>'+(base/'图册.css').read_text('utf8')+'</style>'),
                    ('@@JS@@',(base/'图册.js').read_text('utf8'))]:
        assert src.count(key)==1
        src=src.replace(key,val)
    return src
intro="""麦庐园 3D　·　v09　离线浏览
请先完整解压 Mailu-v09，再打开“三维浏览.html”。使用本机支持 WebGL 2 的浏览器即可，无需安装服务。
鼠标左键旋转，滚轮缩放。通过右侧列表定位建筑与具体牌面。无法使用三维时可打开下面两个文件。

“打开麦庐园.html”可看全校图、白模、230 个镜头、对照点、来源与分项记录。可在地图中点“量距”比较模型平距。
“05_核对/v09/全校定位索引.svg”在正北俯视图上标有 76 处位置，可以用浏览器打开，点编号进入图册。
“09_实地核对.html”可对照 133 个视角中的重点，43 个有旧版同角度滑块。商业街按六排和转角索引 84 块牌。
点牌框可记下照片编号和现状。在补拍清单中导出后保存文字。备注只在当前浏览器与此文件位置保存。
照片通过系统选择器读入，本页无上传功能。换手机、目录或浏览器之前请导出记录。

浏览包使用缩小的模型图片。预览检查.csv 的尺寸和校验值针对仓库大图。
资料页附原文链接与模型对比点。第三方图片及网页均未打包。打开外部来源、说明、历史版及 .blend 下载需要联网。
现场与模型、未核项目和坐标约定见 05_核对/v09/现场与模型.md。校门、台阶、店名和新楼均有估计，不能用于导航或测量。
完整工程与 Blender 文件见 https://github.com/ywu761010-art/jxufe-mailu-campus/tree/v09
底图及派生地理数据 © OpenStreetMap contributors，按 ODbL 1.0 发布。
https://www.openstreetmap.org/copyright
https://opendatacommons.org/licenses/odbl/1-0/
"""
class CheckLinks(HTMLParser):
    def __init__(self):
        super().__init__();self.links=set()
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ('href','src')and v and not v.startswith(('https://','#','data:')):
                self.links.add(v.split('#')[0])
def package():
    d=collect9()
    full={str(n):root/n for n in (white,'07_三维/场景.js','07_三维/校区数据.js','07_三维/页面.css',
                                '00_资料/逐图索引.csv','00_资料/来源表.csv','00_资料/参考资料索引.md')}
    for path in (root/'05_核对/v09').glob('*'):
        if path.suffix in ('.md','.csv','.svg','.json'):full[path.relative_to(root).as_posix()]=path
    for k in list(d['cams'])+['ZA','ZC','ZB']:
        full[art+k+'.jpg']=path_for(k)
    for k in cfg['旧版']:full[art+'对照/'+k+'.jpg']=path_for(k,True)
    pages={'三维浏览.html':patch((root/'三维浏览.html').read_text('utf8'),d),
           '09_实地核对.html':(work/'pack.html').read_text('utf8')}
    for c in d['cams'].values():full[c['thumb']]=root/c['thumb']
    pages['打开麦庐园.html']=guide(d).replace('05_核对/v08/林地_隐去局部树冠检查.png',remote('05_核对/v08/林地_隐去局部树冠检查.png'))
    pages['先读我.txt']=intro
    # 使用与本版镜头同方位的视口图，三张检查图保留原尺寸。
    full.pop(white)
    for path in (white, '05_核对/v09/正北_去树白模.png', '05_核对/v09/底图_轮廓叠加.png', '05_核对/v09/视口_全校实体模式.png'):
        key=path[:-4]
        extra=Path(key).name
        new=key+'.webp'
        pages['打开麦庐园.html']=pages['打开麦庐园.html'].replace(key+'.png',new)
        destination=work/(extra+'.webp')
        with Image.open(root/(key+'.png'))as im:im.convert('RGB').save(destination,'WEBP',quality=91,method=5)
        full[new]=destination
    check=CheckLinks()
    for k,t in pages.items():
        if k.endswith('.html'):check.feed(t)
    for name in check.links-set(pages)-set(full):
        assert re.fullmatch(r'05_核对/[^.]*\.(?:md|csv)',name),name
        full[name]=root/name
    assert check.links<=set(pages)|set(full)
    assert all(p.is_file()and root in p.resolve().parents and not any(x in p.parts for x in ['网页','参考','定帧']) for p in full.values())
    # 将未收进压缩包的旧版插图、工程等引用改指版本页，避免解压后出现断链。
    for name,source in list(full.items()):
        if not name.endswith('.md'):continue
        def route(match):
            uri=match.group(1)
            if uri.startswith(('https://','http://','#','mailto:')):return match[0]
            rel=posixpath.normpath(posixpath.join(posixpath.dirname(name),unquote(uri.split('#')[0])))
            if rel in full or rel in pages or any(p.startswith(rel+'/')for p in full):return match[0]
            if (root/rel).is_dir()and root in (root/rel).resolve().parents:
                return ']('+repo+'/tree/v09/'+quote(rel)+')'
            if rel.endswith('.png') and rel[:-4]+'.webp'in full:return ']('+uri[:-4]+'.webp)'
            assert (root/rel).is_file() and root in (root/rel).resolve().parents, (name,rel)
            return ']('+remote(rel)+')'
        pages[name]=re.sub(r'\]\(([^)]+)\)',route,source.read_text('utf-8-sig'))
        del full[name]
    staging=work/'v09-package.zip'
    with ZipFile(staging,'w',compression=ZIP_DEFLATED,compresslevel=7)as z:
        for k,src in pages.items():z.writestr(pref+k,src.encode('utf8'))
        for k,path in sorted(full.items()):
            z.write(path,pref+k,compress_type=ZIP_STORED if path.suffix in ('.jpg','.png','.webp')else ZIP_DEFLATED)
    with ZipFile(staging)as z:
        assert z.testzip() is None
        assert len(set(z.namelist()))==len(z.namelist())==len(full)+len(pages)
        assert all(name.startswith(pref)and '..'not in name and '参考/'not in name and '网页/'not in name for name in z.namelist())
        assert sum(name.endswith('.jpg')for name in z.namelist())==506
        assert sum(name.endswith('.webp')for name in z.namelist())==4
        for k,src in pages.items():assert z.read(pref+k)==src.encode('utf8')
        for k,path in full.items():assert hashlib.sha256(z.read(pref+k)).hexdigest()==sha(path)
    assert staging.stat().st_size<99_000_000,staging.stat().st_size
    staging.replace(dest)
    print('PACKAGED',dest.name,len(full)+len(pages),dest.stat().st_size,sha(dest))
if __name__=='__main__':package()
