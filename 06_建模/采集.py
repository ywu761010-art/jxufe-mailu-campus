"""只抓取列出的公开参考，保存离线索引；不会由 Blender 自动运行。"""
import re, subprocess as sp,json,sys,os,csv,hashlib,datetime,html
from pathlib import Path
from urllib.parse import urljoin,urlsplit
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from lxml import etree
root=Path(__file__).resolve().parents[1]
os.chdir(root)
base=root/'00_资料'
url={
'C06':'https://news.jxufe.edu.cn/news-show-77942.html',
'C07':'https://m.jxufe.edu.cn/news-list-whbs.html',
'C08':'https://software.jxufe.edu.cn/news-show-2577.html',
'M01': 'https://xyjs.jxufe.edu.cn/news-show-1823.html',
'M02': 'https://xiaoban.jxufe.edu.cn/news-show-39.html',
'P20':'https://www.thepaper.cn/newsDetail_forward_8983738',
'P21':'https://m.thepaper.cn/baijiahao_14362350',
'P22':'https://k.sina.com.cn/article_3286179197_c3df1d7d01901bm1k.html',
'OSM':'https://api.openstreetmap.org/api/0.6/map.json?bbox=115.8068,28.7259,115.8160,28.7400',
}
if (base/'补充.json').is_file():url.update(json.loads((base/'补充.json').read_text('utf8')))
def get(a,p,r=None):
    if p.is_file() and p.stat().st_size>300:return True
    args=['curl.exe','-L','--fail','--max-time','45','--connect-timeout','12','--retry','1','-sS','-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36']
    if r:args+=['-e',r]
    q=sp.run(args+['--output',str(p)+'.part',a],capture_output=True)
    if q.returncode==0:
        Path(str(p)+'.part').replace(p)
        return True
    print(p.name,q.stderr.decode('utf8','replace')[:100],flush=True)
    return False
def doc(k):
    u=url[k]
    p=base/('底图' if k.startswith('OSM') else '网页')/(k+('.json' if k.startswith('OSM') else '.html'))
    if not get(u,p):return
    print(k,p.stat().st_size,flush=True)
    if k.startswith('OSM'):return
    raw=p.read_bytes()
    try:t=raw.decode('utf8')
    except UnicodeDecodeError:t=raw.decode('gb18030','replace')
    dom=etree.HTML(t)
    if dom is None:return
    a=[]
    seq=[]
    for el in dom.iter():
        if el.tag in ('script','style') or not isinstance(el.tag,str):continue
        if el.tag=='img':
            src=next((el.get(n) for n in ['data-original','data-src','data-actualsrc','data-lazy-src','src'] if el.get(n)),'')
            if not src or src.startswith('data:'):continue
            src=urljoin(u,html.unescape(src).strip())
            if src.startswith("http://"):src='https://'+src[7:]
            seq.append('【%s_%02d】'%(k,len(a)))
            a.append(src)
        if el.text and el.text.strip():seq.append(' '.join(el.text.split())[:400])
        if el.tail and el.tail.strip():seq.append(' '.join(el.tail.split())[:400])
    p.with_suffix('.txt').write_text('\n'.join(seq),encoding='utf8')
    p.with_suffix('.json').write_text(json.dumps(a,ensure_ascii=False,indent=1),encoding='utf8')
    print(k,'images:',len(a),flush=True)
def picture(pair):
    k,n=pair
    page=url[k]
    urls=json.loads((base/'网页'/(k+'.json')).read_text('utf8'))
    if n>=len(urls):return
    u=urls[n]
    suf=Path(urlsplit(u).path).suffix.lower()
    p=base/'参考'/('%s_%02d'%(k,n)+(suf if suf in ['.png','.gif','.jpg','.webp','.jpeg'] else '.jpg'))
    if get(u,p,page):
        try:
            im=Image.open(p);print(p.name,im.size,im.format,getattr(im,'n_frames',1),flush=True)
        except Exception:print(p.name,'invalid',flush=True)
if __name__=='__main__':
    docs=[];pics=[]
    for token in sys.argv[1:]:
        name,_,s=token.partition(':')
        if not s:docs.append(name)
        else:
            for v in s.split(','):
                m,_,n=v.partition('-')
                pics.extend((name,i) for i in range(int(m),int(n or m)+1))
    with ThreadPoolExecutor(4) as x:
        list(x.map(doc,docs))
        list(x.map(picture,pics))

