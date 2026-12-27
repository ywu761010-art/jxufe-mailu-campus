"""制作仅含自制三维数据、文字索引和浏览级模型预览的独立包。先运行轻量图.ps1。"""
import json, zipfile, re, shutil, hashlib, struct
from pathlib import Path
from urllib.parse import quote,unquote,urlsplit
from 生成导览 import root,base
from 第八版 import collect8
from 校订 import study
folder=root/'工作/便携包_v08'
output=root/'08_便携/Mailu-v08-3D.zip'
repo='https://github.com/ywu761010-art/jxufe-mailu-campus/'
def github(src):
    if not src or src.startswith(('https:','http:','#','//','mailto:')):return src
    norm=src.replace('\\','/').removeprefix('./')
    assert not norm.startswith(('/','..')) and ':/' not in norm,src
    path,sep,fragment=norm.partition('#')
    assert (root/path).is_file(),path
    link='raw/refs/tags/v08/' if path.endswith('.blend') else 'blob/v08/'
    return repo+link+quote(path,safe='/')+sep+fragment
local={'01_白模/A01_两区正北俯视.png':'views/white.jpg','04_预览/v08/A01_两区正北俯视.png':'views/A01.jpg',
    '05_核对/v08/林地_隐去局部树冠检查.png':'views/hill.jpg',
    '05_核对/v08/视口_全校实体模式.png':'views/solid.jpg','05_核对/v08/底图_轮廓叠加.png':'views/geo.jpg'}
files=set()
def save(name,text):
    for src,here in local.items():text=text.replace(src,here)
    def link(m):
        tag,url=m.groups()
        if url.startswith(('00_','01_','02_','03_','04_','05_','06_','README','打开麦庐园_v0')):url=github(url)
        return tag+url+'"'
    text=re.sub(r'((?:href|src)=")([^"]*)"',link,text)
    for needle in ('@@STUDY@@','@@JS@@','@@DATA@@','@@CSS@@','00_资料/参考/','00_资料/网页/','C:\\','E:\\','file:///'):
        assert needle not in text,(needle,name)
    (folder/name).write_text(text,'utf8');files.add(name)
def jpeg(name):
    q=folder/name
    with q.open('rb')as f:
        assert f.read(2)==b'\xff\xd8',q
        while True:
            lead=f.read(2)
            assert len(lead)==2 and lead[0]==255,q
            n=int.from_bytes(f.read(2),'big')
            if lead[1] in (0xc0,0xc1,0xc2):
                _,h,w=struct.unpack('>BHH',f.read(5));break
            f.seek(n-2,1)
    assert min(w,h)>80
    files.add(name);return w,h
def build():
    d=collect8();assert len(d['cams'])==142
    for c in d['editions']:c['path']=github(c['path'])
    for k,c in d['refs'].items():
        if c.get('url'):c['url']=github(c['url'])
    for c in d['photos'].values():c['local']=''
    for item in d['pairs'].values():item.pop('still',None)
    for k,c in d['cams'].items():
        def use(img,key):
            img['img']='views/'+key+'.jpg'
            img['w'],img['h']=jpeg(img['img'])
        use(c,k);c['thumb']=c['img']
        if c.get('previous'):use(c['previous'],'old'+k)
        if c.get('baseline'):use(c['baseline'],'base'+k)
    for name in ['white','geo','solid','hill','L01','L02','L03','L04']:jpeg('views/'+name+'.jpg')
    (folder/'07_三维').mkdir(exist_ok=True)
    for k in ['校区数据.js','场景.js','页面.css']:
        name='07_三维/'+k;shutil.copyfile(root/name,folder/name);files.add(name)
    save('三维浏览.html',(root/'三维浏览.html').read_text('utf8'))
    save('商街与生肖.html',study(d,True))
    guide=(base/'图册.html').read_text('utf8')
    for key,value in [('@@CSS@@','<style>'+(base/'图册.css').read_text('utf8')+'</style>'),
         ('@@JS@@',(base/'图册.js').read_text('utf8')),('@@DATA@@',json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))]:
        assert guide.count(key)==1;guide=guide.replace(key,value)
    guide=guide.replace('主工程 <span','下载工程 <span').replace('原图 ↗','大图 ↗')
    save('打开麦庐园.html',guide)
    save('先读我.txt','''江西财经大学 · 麦庐园三维校园　v08
先将整个压缩包解压到同一文件夹，保留目录结构。三个页面都可以直接在浏览器内打开。

三维浏览.html　可拖动、缩放、选建筑，点“东段”查看敞开街口，点“扶梯”查看西段中桥，点“生肖广场”或切换正北俯视。
商街与生肖.html　拖动分界线，对照东段八个角度、扶梯和生肖，另有两种材质试色和黄昏补拍。
打开麦庐园.html　包括白模、南北区总图、142 个镜头、75 组参考记录及分项说明。

本包使用浏览级 JPEG，模型与图册可离线使用。若设备不支持 WebGL 2，可查看图册和对照页。
工程下载、核对文件与第三方照片出处需联网。完整 PNG 请在项目主页的 04_预览 查找。包内没有第三方原图，参考页保留测点及来源链接。
项目为外景重建研究。地理数据 © OpenStreetMap contributors，派生地理数据采用 ODbL 1.0。
模型与校方无隶属关系，边界、标高、半径、材质和其他未实测内容参见资料与版本。
https://github.com/ywu761010-art/jxufe-mailu-campus/tree/v08
''')
    for name in ('三维浏览.html','打开麦庐园.html','商街与生肖.html'):
        a=(folder/name).read_text('utf8')
        paths=re.findall(r'(?:src|href)="([^"]+)"',a)
        for src in paths:
            if any(v in src for v in ["'","$","+",'{','}']):continue
            path=urlsplit(src)
            if not path.scheme and path.path:assert unquote(path.path) in files,(name,src)
    output.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
        for f in sorted(files):
            z.write(folder/f,'Mailu-v08/'+f,compress_type=zipfile.ZIP_STORED if f.endswith('.jpg') else zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(output)as z:
        assert len(z.namelist())==len(files) and z.testzip() is None
    assert output.stat().st_size<99*1024**2
    with output.open('rb')as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    print(output.name,len(files),'files',output.stat().st_size,'bytes',sha)
if __name__=='__main__':build()
