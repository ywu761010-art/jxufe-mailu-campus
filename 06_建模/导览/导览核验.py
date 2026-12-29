"""在项目根目录运行 python -B -X utf8 06_建模/导览/导览核验.py 24。
按同版本检查题名、路口和总图/回看/三维索引。只读公开材料，不依赖私人照片。
导出结果中的距离仅属于模型。地图中心线和名义路幅无法代表现场施工路缘。
"""
from pathlib import Path
from collections import Counter
import csv, json, math, re, sys
base=Path(__file__).resolve().parent
root=base.parents[1]
sys.path.insert(0,str(base.parent))
from plan import strip

def raw(f):return (root/f).read_text(encoding='utf-8-sig')
def rows(f):return list(csv.DictReader(raw(f).splitlines()))
def payload(f,key):
    s=raw(f)
    start=s.index('>',s.index('id="'+key+'"'))+1
    return json.loads(s[start:s.index('</script>',start)])
def jsfile(f,var):
    return json.loads(raw('07_三维/'+f+'.js').split('window.MAILU_'+var+'=')[1].strip().rstrip(';'))
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def scale(a,t):return a[0]*t,a[1]*t
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def along(p,a,b):
    u=sub(b,a);h=dot(u,u)
    t=max(0,min(1,dot(sub(p,a),u)/h)) if h else 0
    return math.hypot(*sub(sub(p,a),scale(u,t)))
def hits(p,u,a,b):
    # p + t u 与 a + s (b - a) 相交。u 是单位向量时 t 为米。
    v=sub(b,a);d=cross(u,v)
    if abs(d)<1e-10:return None
    w=sub(a,p);t=cross(w,v)/d;s=cross(w,u)/d
    if -1e-9<=s<=1+1e-9 and t>=-1e-9:return t
def gap(a,b,c,d):
    t=hits(a,sub(b,a),c,d)
    if t is not None and t<=1:return 0
    return min(along(a,c,d),along(b,c,d),along(c,a,b),along(d,a,b))
def segments(p):return list(zip(p,p[1:]))

def garden(data,city,ver):
    records={r['id']:r for r in data['records']}
    roads=rows(ver/'07_道路清单.csv')
    assert len(roads)==len(city['roads'])==62
    separation=[]
    for line,(points,width)in zip(roads,city['roads']):
        k=line['编号'];r=records[k]
        assert json.loads(line['中心线XY米'])==r['path']
        assert width==r['width']==float(line['估宽m'])
        assert points==[[round(x,2),round(y,2)]for x,y in r['path']],k
        separation.extend(math.dist(a,b)for a,b in zip(points,r['path']))
    current=records['R46']['path'];inner=records['R60']['path'];opposite=records['R61']['path']
    base_road=json.loads(raw('06_建模/数据/道路.json'))['三教南路'][0]
    assert current[3:]==base_road[1:] and current[0]!=base_road[0]
    assert opposite[0]in current
    annulus=records['R40']
    circle=segments(annulus['path'])
    # 取截断后的横向整边及两条侧边。转角用造模的同一斜接法，范围截至砖路短边。
    cap=strip(current[:4],records['R46']['width'])
    edges=[cap[0],cap[-1]]+segments([s[0]for s in cap])+segments([s[1]for s in cap])
    clearance=min(gap(a,b,p,q)for a,b in edges for p,q in circle)-annulus['width']/2
    oldclear=min(along(base_road[0],p,q)for p,q in circle)-annulus['width']/2
    assert oldclear<0<clearance
    geo=json.loads(raw(ver/'重开复核.json'))
    rec=geo['南园更正']
    assert rec['实有题名数量']==1 and rec['旧座清空'] and rec['朝截图下方横路']
    a=rec['座心估放'][:2];u=rec['从新版金字对象读取法线'][:2]
    assert math.dist(a,records['R60']['xy'])<.001 and u==data['inscription']
    assert abs(math.hypot(*u)-1)<1e-5
    hit=min((t for p,q in segments(current) if (t:=hits(a,u,p,q))is not None),default=None)
    assert hit is not None and hit>records['R46']['width']*.5
    toward=math.hypot(*sub(sub(opposite[0],a),scale(u,hit)))
    assert toward<records['R61']['width']*.5
    assert all(hits(a,u,p,q)is None for p,q in segments(inner))
    assert any(hits(a,scale(u,-1),p,q)is not None for p,q in segments(inner))
    assert min(along(a,p,q)for p,q in segments(inner))>hit
    return dict(道路条数=len(roads),道路折点数=len(separation),小地图取整最大差米=round(max(separation),6),
        题名面向横路=True,像座中心至横路中心线沿题名正向米=round(hit,3),与东口接点的投影距离米=round(toward,3),
        西侧接路四边至环岛估宽外缘最小间距米=round(clearance,3),旧路端点至环岛估宽外缘有向间距米=round(oldclear,3),
        备注='在模型平面内按道路清单的中心线与估宽推算。旧端点为负即落入估计路幅。短箭头仅表示方向。')

def verify(stage,trial=False):
    tag='v'+str(stage)
    ver=Path('05_核对')/tag
    main=payload('工作/全册20/图册试用.html' if trial else '打开麦庐园.html','data')
    review=payload('工作/东湖23/修订试读.html' if trial else ver/'修订回看.html','review')
    index=payload('现场总索引.html','index')
    tours=jsfile('导览点','TOURS')
    lenses=jsfile('原机位','LENSES')['frames']
    assert main['latest']==tours['tag']==review['tag']==tag
    assert review['draft']==trial
    report=garden(main,tours['city'],ver)
    assert set(main['cams'])==set(lenses)=={q['镜号']for q in rows(ver/'网页机位检查.csv')}
    assert not any(x['local']for x in main['photos'].values())
    for k,cam in main['cams'].items():
        assert cam['n']==lenses[k]['n']
        assert [cam['baseW'],cam['baseH']]==[lenses[k]['w'],lenses[k]['h']]
        for file in [cam['img'],cam['thumb']]:
            assert (root/file).is_file(),(k,file)
    if not trial:
        for q in rows(ver/'全景镜头.csv'):
            k=q['机位'];cam=main['cams'][k]
            assert [cam['img'],cam['thumb']]==[q['文件'],q['缩略']]
            assert cam['edition']==tag and cam['img'].startswith(f'04_预览/{tag}/')
            assert cam['w']==int(q['宽']) and cam['h']==int(q['高'])
    if stage>=24 and not trial:
        for k,c in main['cams'].items():
            path='' if k in tours['mainViews'] else '全景/'
            assert c['thumb']==f'04_预览/{tag}/{path}缩略/{k}.jpg'
    items={i['slug']:i for i in review['items']}
    found={r['现场编号']:r for r in rows(ver/'补拍总索引.csv')}
    fields=[q for item in items.values()for q in item['fields']]
    assert Counter(q['id']for q in fields)==Counter(found.keys())
    assert index['records'].keys()==found.keys()
    if stage==24 and not trial:
        assert all(v['edition']==stage and v['path']==main['cams'][k]['img'] for k,v in index['views'].items())
        audit=rows(Path('06_建模/导览/现场复看24.csv'))
        assert len(audit)==len(found)
        for entry in audit:
            f=entry['现场编号']
            v=index['records'][f]
            assert v['shots'][0]==entry['首选镜号']
            for field,name in (('kind','对照范围'),('see','核对内容'),('diff','差异与估算')):
                assert v['check'][field]==found[f][name]==entry[name] and entry[name]
    for q in fields:
        f=q['id'];k=q['key']
        assert k==found[f]['首选镜号']==main['photos'][f]['first']
        assert k in index['records'][f]['shots'] and k in index['views']
    assert not any(c not in main['photos'] and c not in main['refs'] for c in review['refs'])
    assert set(review['shots'])==set(tours['review'])==set(main['review']['views'])
    assert set(q['id']for q in review['pending'])=={r['id']for r in main['records']if r['kind']=='待核'}
    for code,slug in main['review']['items'].items():
        assert any(b['id']==code for b in items[slug]['owners'])
    for k,q in review['shots'].items():
        title,view=tours['review'][k].split('/')
        assert view==k and k in items[title]['views']
        assert tours['review'][k]==main['review']['views'][k]
        c=main['cams'][k]
        if not trial:
            assert (q['picture'],q['thumb'])==(c['img'],c['thumb']),k
        if 'fit'in q:
            assert q['fit'][0]==main['stats'][k]['photo']
            assert int(q['fit'][1])==len(main['marks'][k])
        if 'before' in q:
            prev=c['previous']
            assert (q['before'],q['then'])==(prev['img'],prev['edition']),k
            assert bool(q.get('reframed'))==bool(prev.get('reframed')),k
            if not q.get('reframed'):assert not prev['moved'],k
    labels=review['shots']['B55']['pins']
    pens={q[0]:q[3:]for q in labels}
    assert pens['接至路缘'][1]<pens['原像位'][1]<pens['现像位'][1]
    assert {q[0]for q in review['shots']['B58']['pins']}=={'原突出段','砖路收口'}
    assert {q[0]for q in review['shots']['B59']['pins']}==set(pens)
    assert not any(review['shots'][k].get('reframed')for k in ('B55','B58','B59','S52'))
    assert all(review['shots'][k]['reframed']for k in ('S54','N19'))
    gallery=rows(ver/'分区导览.csv')
    playback=rows(ver/'导览检查.csv')
    assert len(playback)==len(gallery)
    records={}
    for group,g in tours['sections'].items():
        for n,k in enumerate(g['ids'],1):
            records[f'三维浏览.html#tour/{group}/{n}']=k
    assert len(records)==len(gallery)
    for r,status in zip(gallery,playback):
        entry=r['入口']
        assert records[entry]==r['镜号']==status['网页显示机位']==status['目标机位']
        assert status['检查']=='通过' and entry==status['导览入口']
    for k,(entry,title)in main['walk'].items():assert records[entry]==k
    for k,c in review['shots'].items():
        if c.get('route'):assert records[c['route']]==k
    assert set(records.values())==set(main['walk'])
    report.update(版本=tag,机位数=len(lenses),回看事项=len(items),回看机位=len(review['shots']),
        同机位前后图=sum(1 for q in review['shots'].values()if 'before'in q and not q.get('reframed')),
        仅相近角度=sum(int(q.get('reframed',False))for q in review['shots'].values()),
        现场编号=len(found),分区导览=len(tours['sections']),分区取景=len(records),导览不同机位=len(set(records.values())),
        通过=True)
    if not trial:
        (root/ver/'导览核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
    print(report)

if __name__=='__main__':verify(int(sys.argv[1]),'draft' in sys.argv)
