"""离线对照册发布。接收本项目当前与前版模型的出图目录，只发布本项目自制渲染图。
python -X utf8 06_建模/对照册.py 10 工作/楼宇10/正式10 工作/楼宇10/同视角09
不读写参考照片，不在浏览器中主动下载外站文件。
"""
import csv,hashlib,html,json,sys,re
from pathlib import Path
from PIL import Image,ImageStat
base=Path(__file__).resolve().parent
root=base.parent
def text(p):return p.read_text(encoding='utf-8-sig')
def read(p):return json.loads(text(p))
def table(p):return list(csv.DictReader(p.open('r',encoding='utf-8-sig',newline='')))
def emit(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
pages={10:('教学楼核对','教学楼与中至大楼'),11:('生肖与钟楼','生肖广场与钟楼'),12:('宿舍逐栋核对','学生宿舍与教工公寓'),13:('现场钟楼与生肖','钟楼围沿与生肖两翼'),14:('商街和食堂实景','东西商业街与两座食堂'),15:('北区宿舍沿路核对','北区宿舍与银杏大道'),16:('北区教学与餐饮','北区三教中至与第三食堂'),17:('一二教与中轴核对','一二教与校训中轴'),18:('至善广场与校园步道','服务中心图书馆与至善广场'),19:('荟庐西湖实景','荟庐湖侧与西湖'),20:('体育馆与田径场核对','体育馆与田径场西看台'),21:('实训大楼与机位对照','实训大楼与全校机位校订'),22:('教学区院落与连廊','萃庐环庭与一二教连廊'),23:('群庐与英庐东湖','群庐天井与英庐东湖'),24:('老子像和三教南园','三教南园与老子像')}
def run(stage,path1=None,path2=None):
    tag=f'v{stage:02}';prev=f'v{stage-1:02}';book,title=pages[stage]
    loc=root/'05_核对'/tag;directory=root/'04_预览'/tag
    check=read(root/f'05_核对/重开检查_{tag}.json')
    assert check['pass'] and hashlib.sha256((root/check['path']).read_bytes()).hexdigest()==check['sha256']
    raw=read(loc/'重开复核.json');assert raw['通过']
    metrics=raw['取样对位']
    refs=table(root/f'00_资料/{tag}/逐图索引.csv')
    src={r['图片ID']:dict(local='00_资料/参考/'+Path(r['本地']).name,area=r['对应区域'],url=r['页面'],remote=r['原图'],label=r['发布者与标题'],date=r['发布日期或时相'])for r in refs}
    for i,v in src.items():
        if re.fullmatch(r'F\d{3}',i):
            assert not v['url'] and not v['remote']
            v.update(local='',private=True)
        else:assert v['url'].startswith(('https://','http://'))
    cameras={q['镜号']:q for q in read(root/f'05_核对/镜头_{tag}.json')}
    data=[];checks=[]
    directory.mkdir(parents=True,exist_ok=True)
    def frame(k,old):
        path=path2 if old else path1
        d=directory/'前版' if old else directory
        d.mkdir(parents=True,exist_ok=True)
        out=d/f'{k}.jpg'
        if path:
            folder=(root/path).resolve()
            assert (root/'工作') in folder.parents,folder
            matches=list(folder.glob(k+'_*.png'))
            assert len(matches)==1,(k,folder,matches)
            with Image.open(matches[0]) as srcim:
                im=srcim.convert('RGB');im.save(out,quality=93 if old else 94,subsampling=0,optimize=True)
                if not old:
                    t=d/'缩略';t.mkdir(exist_ok=True)
                    im.thumbnail((408,268),Image.Resampling.LANCZOS)
                    im.save(t/f'{k}.jpg',quality=87,optimize=True)
        with Image.open(out)as im:
            w,h=im.size;im.load()
            st=ImageStat.Stat(im.convert('L'))
            assert st.stddev[0]>5 and 9<st.mean[0]<250 and min(w,h)>388,(out,st.mean,st.stddev)
            assert abs(w/h-cameras[k]['宽']/cameras[k]['高'])<.008,(w,h,k)
            rel=out.relative_to(root).as_posix()
            checks.append(dict(机位=k,模型=prev if old else tag,宽=w,高=h,亮度均值=round(st.mean[0],2),标准差=round(st.stddev[0],2),
                文件=rel,SHA256=hashlib.sha256(out.read_bytes()).hexdigest()))
        return rel
    rows=table(base/f'视角{stage}.csv')
    for q in rows:
        k=q['镜号']
        assert k in cameras and k not in {a['id']for a in data}
        refs=q['对应图'].split()
        for r in refs:assert r in src,(r,k)
        comp=q['同位上版'] in ('有','随座')
        m=metrics.get(k);metric=None
        if m:
            assert m['原图'] in refs
            metric=dict(ref=m['原图'],n=m['点数'],mid=m['全部点中位及最大像素'][0],max=m['全部点中位及最大像素'][1])
        data.append(dict(id=k,owner=q['对象'],title=cameras[k]['名称'],short=q['短名'],target=q['三维位置'],refs=refs,group=q['组别'],
                         follow=q['同位上版']=='随座',obs=q['观察项'],est=q['边界'],metric=metric,image=frame(k,False),old=frame(k,True)if comp else None,
                         thumb=f'04_预览/{tag}/缩略/{k}.jpg'))
    assert len(data)==len(set(q['id']for q in data))
    emit(loc/'预览检查.csv',checks);emit(loc/'镜头对照说明.csv',rows)
    past=''.join(f'<a href="{i}_{pages[i][0]}.html">第 {i} 版 · {pages[i][1]}</a>'for i in pages if i<stage)
    bookdata=json.dumps(dict(rows=data,sources=src,tag=tag,prev=prev),ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    contents=text(base/'图册模板.html')
    if stage>=23:
        contents=contents.replace("'三维浏览.html#'+r.target","'三维浏览.html#cam/'+r.id")
    if stage==12:
        contents=contents.replace('<div class="actions">','<div class="actions"><a href="05_核对/v12/宿舍平面对照.html">楼栋平面</a>')
    for key,value in {'TAG':tag,'TITLE':title,'BLEND':check['path'],'PAST':past,'DATA':bookdata}.items():
        contents=contents.replace('@'+key+'@',value)
    assert not re.search(r'@[A-Z]+@',contents)
    (root/f'{stage}_{book}.html').write_text(contents,encoding='utf8')
    print('ALBUM',tag,len(data),'frames',len(checks)-len(data),'pairs',len(src),'sources')
if __name__=='__main__':run(int(sys.argv[1]),*sys.argv[2:])
