"""将 Q05 检查页和三个自制 JPEG 合成可单独保存的 HTML。先执行 轻量图.ps1 -Sight。"""
from pathlib import Path
import base64,csv,hashlib,json,re
from urllib.parse import quote
from PIL import Image
root=Path(__file__).resolve().parents[2]
folder=root/'08_便携'
src=root/'05_核对/v08/街口视线.html'
doc=src.read_text('utf8')
repo='https://github.com/ywu761010-art/jxufe-mailu-campus/'
def asset(path):
    return repo+'raw/refs/tags/v08.2/08_便携/'+path
def link(path):
    return repo+'blob/v08.2/05_核对/v08/'+quote(path)
def update(fragment,tail):
    global doc
    assert doc.count(fragment)==1,fragment
    doc=doc.replace(fragment,tail)
old=re.search(r'<script type="application/json" id="payload">(.*?)</script>',doc,re.S)[1]
info=json.loads(old)
with (root/'00_资料/逐图索引.csv').open(encoding='utf-8-sig')as f:
    private={r['SHA256'].lower() for r in csv.DictReader(f)}
info['images']=['']
check={}
for name in ['before','near','after']:
    path=root/'工作/视线单页'/(name+'.jpg')
    with Image.open(path)as im:
        assert im.format=='JPEG' and im.width==1560 and abs(im.width/im.height-640/481)<.002
        im.load()
    buf=path.read_bytes()
    tag=hashlib.sha256(buf).hexdigest()
    assert tag not in private
    check[name]=tag
    info['images'].append('data:image/jpeg;base64,'+base64.b64encode(buf).decode('ascii'))
assert len(set(check.values()))==3
update(old,json.dumps(info,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
update('original.src=images[0];','if(images[0])original.src=images[0];else fallback();')
update('对准红色帐篷上方的空隙。切换右图，先比较旧模型和只隐去广场端连桥的效果，再看调整了两翼的 v08。','虚线圈出校方活动照中红色帐篷上方的天空范围。左图是旧模型，切换右图可单独隐去广场端连桥，或查看修订后的两翼。')
update('本副本未附校方照片，左图先显示旧模型。可从','本页内置三幅模型图。查看原照可前往')
update('或<label class="picker">','保存原始 PNG 后，可<label class="picker">')
update('../../打开麦庐园.html#map/S7.02',repo)
update('../../商街与生肖.html#Q05">新旧对照',asset('Mailu-v08-Compare.html')+'">对照下载')
update('../../三维浏览.html#S7.02">三维浏览',asset('Mailu-v08-3D.zip')+'">三维包')
update('../../打开麦庐园.html#compare/Q05',link('05_照片投影点.csv'))
for name in ('Q05_街口视线.csv','Q05_街口视线.json','东段复查.md'):
    update('href="'+name+'"','href="'+link(name)+'"')
assert all(t.startswith('https://')for t in re.findall('href="([^"]+)"',doc))
assert len(info['points'])==2183 and info['photoId']in private
assert not any(x in doc for x in ('../','00_资料/参考/','file:///','C:\\','E:\\','<script src='))
assert doc.count('data:image/jpeg;base64,')==3
dst=folder/'Mailu-v08-Sight.html'
dst.write_bytes(doc.replace('\r\n','\n').encode('utf8'))
metadata={'文件':dst.name,'字节':dst.stat().st_size,'SHA256':hashlib.sha256(dst.read_bytes()).hexdigest(),'样点':len(info['points']),'内置模型图':check,'说明':'左图默认旧版。右图可仅隐去近桥，也可查看 v08。原照需由读者选取，指定文件经本机校验后显示，不上传。'}
(folder/'视线单页检查.json').write_bytes((json.dumps(metadata,ensure_ascii=False,indent=2)+'\n').encode('utf8'))
print(dst.name,metadata['字节'],metadata['SHA256'])
