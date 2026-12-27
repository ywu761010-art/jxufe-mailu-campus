"""在项目根目录用带 Pillow 的 Python 执行。只读检查压缩包，不解压到系统目录。"""
from pathlib import Path
from urllib.parse import unquote
import zipfile, hashlib, re, json, io, csv
from PIL import Image,ImageStat
root=Path(__file__).resolve().parents[2]
p=root/'08_便携/Mailu-v08-3D.zip'
def digest(path):
    with path.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    with zipfile.ZipFile(p)as z:
        prefix='Mailu-v08/'
        names=set(z.namelist())
        assert len(names)==len(z.infolist())==235 and z.testzip() is None
        assert all(k.startswith(prefix) and '..' not in k and '\\' not in k for k in names)
        def get(name):return z.read(prefix+name)
        def data(name,id):
            source=get(name).decode('utf8')
            assert all(a not in source for a in ['00_资料/网页/','00_资料/参考/','file:///','C:\\','E:\\','@@DATA@@','@@STUDY@@'])
            return json.loads(re.search(r'<script [^>]*id="'+id+r'"[^>]*>(.*?)</script>',source,re.S)[1])
        guide=data('打开麦庐园.html','data');study=data('商街与生肖.html','study')
        models=guide['editions'];cams=guide['cams']
        assert len(cams)==142 and len(study)==19 and len(guide['pairs'])==75
        assert len(guide['refs'])==58 and len(guide['photos'])==141 and not any(b['local']for b in guide['photos'].values())
        assert len(models)==8 and models[-1]['id']=='v08'
        for m in models:
            base='https://github.com/ywu761010-art/jxufe-mailu-campus/raw/refs/tags/v08/'
            assert m['path'].startswith(base)
            f=(root/unquote(m['path'][len(base):])).resolve()
            assert root in f.parents and f.suffix=='.blend' and digest(f)==m['sha']
        for k in ('场景.js','页面.css','校区数据.js'):
            assert get('07_三维/'+k)==(root/'07_三维'/k).read_bytes(),k
        for n in ['三维浏览.html','打开麦庐园.html','商街与生肖.html']:
            html=get(n).decode('utf8')
            for v in re.findall(r'https://github.com/ywu761010-art/jxufe-mailu-campus/(?:blob|raw/refs/tags)/v08/([^"<> \n#]+)',html):
                f=(root/unquote(v)).resolve()
                assert root in f.parents and f.is_file(),(n,v)
        images={'views/'+x+'.jpg':None for x in ('L01','L02','L03','L04','solid','white','geo','hill')}
        for k,c in cams.items():
            assert c['thumb']==c['img']=='views/'+k+'.jpg'
            images[c['img']]=(c['w'],c['h'])
            if 'previous'in c:
                e=c['previous']
                assert e['img']=='views/old'+k+'.jpg'
                images[e['img']]=(e['w'],e['h'])
            if 'baseline'in c:
                b=c['baseline']
                assert b['img']=='views/base'+k+'.jpg'
                images[b['img']]=(b['w'],b['h'])
        assert len(images)==228
        allowed={'07_三维/校区数据.js','07_三维/场景.js','07_三维/页面.css','打开麦庐园.html','三维浏览.html','商街与生肖.html','先读我.txt'}
        assert {prefix+n for n in allowed.union(images)}==names
        for k,q in study.items():
            assert all(q[key]in images for key in ['new','old','thumb']) and q['old']!=q['new']
            assert q['pair'] in guide['pairs']
        with (root/'00_资料/逐图索引.csv').open(encoding='utf-8-sig')as f:private={row['SHA256'].lower() for row in csv.DictReader(f)}
        for name,size in images.items():
            buf=get(name)
            assert hashlib.sha256(buf).hexdigest()not in private
            with Image.open(io.BytesIO(buf))as im:
                im.load()
                assert im.format=='JPEG' and (not size or im.size==size)
                assert ImageStat.Stat(im.convert('L').resize((65,65))).stddev[0]>8,name
        audit=dict(版本='v08',文件=p.name,字节=p.stat().st_size,SHA256=digest(p),文件数=len(names),
            压缩包校验='通过',浏览级图像=len(images),机位=len(cams),可切旧版=sum('previous' in v for v in cams.values()),历史基准=sum('baseline' in v for v in cams.values()),补拍=4,
            参考对照=len(guide['pairs']),商街与生肖对照=len(study),三维数据与本地一致=True,
            阶段工程下载路径与本地哈希相符=len(models),说明='只打包模型预览和三维浏览文件，解压后保留目录。阶段工程和外部来源链接需要网络。')
        (root/'08_便携/检查记录.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n','utf8')
        print(json.dumps(audit,ensure_ascii=False))
if __name__=='__main__':main()
