"""从经校验的离线包提取 19 组自制对照图，生成一份不需要相邻文件的 HTML。"""
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile
from base64 import b64encode,b64decode
import hashlib,json,re
root=Path(__file__).resolve().parents[2]
folder=root/'08_便携'
repo='https://github.com/ywu761010-art/jxufe-mailu-campus/'
def sha(b):return hashlib.sha256(b).hexdigest()
def subst(html,x,y):
    assert html.count(x)==1,x
    return html.replace(x,y)
def compact(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def make():
    meta=json.loads((folder/'检查记录.json').read_text('utf8'))
    file=folder/'Mailu-v08-3D.zip'
    with file.open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==meta['SHA256']
    with ZipFile(file) as z:
        def get(path):return z.read('Mailu-v08/'+path)
        guide=get('打开麦庐园.html').decode('utf8')
        page=get('商街与生肖.html').decode('utf8')
        records=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',guide,re.S)[1])
        raw=re.search(r'<script type="application/json" id="study">(.*?)</script>',page,re.S)[1]
        views=json.loads(raw)
        assert len(views)==19 and list(views)[:2]==['Q01','Q07']
        bank={}
        for k,c in views.items():
            pic=records['pairs'][c['pair']]['ref']
            src=records['refs'][records['photos'][pic]['src']]['url']
            assert urlsplit(src).scheme=='https' and urlsplit(src).hostname in {'art.jxufe.edu.cn','xyjs.jxufe.edu.cn','news.jxufe.edu.cn','www.thepaper.cn','k.sina.com.cn','m.thepaper.cn'}
            c['evidence']=src
            for field in ('old','new','thumb'):
                n=c[field]
                assert re.fullmatch(r'views/(?:old|base)?[A-Z][0-9]{2}\.jpg',n),n
                if n not in bank:
                    b=get(n)
                    assert b.startswith(b'\xff\xd8\xff')
                    bank[n]=b64encode(b).decode('ascii')
                    assert b64decode(bank[n])==b
        page=subst(page,raw,compact(views))
    link=records['editions'][-1]['path']
    download=repo+'raw/refs/tags/v08.1/08_便携/Mailu-v08-3D.zip'
    page=subst(page,'href="打开麦庐园.html"','href="'+repo+'" rel="noopener" target="_blank"')
    page=subst(page,'id="orbitView" href="三维浏览.html#S7.02">旋转模型 ↗','href="'+download+'">三维包 ↗')
    page=subst(page,'href="打开麦庐园.html#views">全校图册','href="'+repo+'" target="_blank" rel="noopener">项目主页')
    page=subst(page,'<a id="model">在三维中定位 ↗</a><a id="photo">照片对照 ↗</a>',
               '<a id="model" href="'+link+'">下载模型 ↗</a><a id="photo" target="_blank" rel="noopener">资料出处 ↗</a>')
    page=subst(page,"$('#orbitView').href=$('#model').href='三维浏览.html#'+c.model;$('#photo').href='打开麦庐园.html#compare/'+c.pair;",
               "$('#photo').href=c.evidence;")
    page=subst(page,'南区　/　生活区','生活区　/　离线对照')
    page=subst(page,'所有距离均取自重建模型，未实测','对照图均由模型渲染。下载与资料出处需要联网。')
    page=subst(page,"let mode='reveal'",'''const bank=JSON.parse(document.getElementById('pictures').textContent);
const pictures=new Map();
function localView(key){
 if(!pictures.has(key)){
  const decoded=atob(bank[key]),bytes=new Uint8Array(decoded.length);
  for(let i=0;i<decoded.length;i++)bytes[i]=decoded.charCodeAt(i);
  pictures.set(key,URL.createObjectURL(new Blob([bytes],{type:'image/jpeg'})));
  delete bank[key]
 }
 return pictures.get(key)
}
let mode='reveal' ''')
    page=subst(page,'path=old?c.old:c.new','path=localView(old?c.old:c.new)')
    page=subst(page,'im.src=data[k].thumb','im.src=localView(data[k].thumb)')
    page=subst(page,'<script type="application/json" id="study">',
        '<script type="application/json" id="pictures">'+compact(bank)+'</script>\n<script type="application/json" id="study">')
    assert not any(a in page for a in ('打开麦庐园.html','三维浏览.html','file:///','00_资料/参考/','00_资料/网页/','@@STUDY@@','<script src='))
    assert all(u.startswith('https://')for u in re.findall('href="([^"]+)"',page))
    dst=folder/'Mailu-v08-Compare.html'
    # ZIP 中的网页在 Windows 上可能使用 CRLF。发布单页沿用仓库 HTML 的 LF 约定，按最终下载字节计算校验值。
    page=page.replace('\r\n','\n').replace('\r','\n')
    dst.write_bytes(page.encode('utf8'))
    summary=dict(文件=dst.name,字节=dst.stat().st_size,SHA256=sha(dst.read_bytes()),换行='LF',来源包=meta['文件'],来源校验=meta['SHA256'],对照组数=len(views),内置渲染图=len(bank),
        说明='解压版中相同的模型对照图，可在单页内离线查看。外部链接含三维浏览包、Blender 工程与各机位资料出处。')
    (folder/'单页检查.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n','utf8')
    print(summary)
if __name__=='__main__':make()
