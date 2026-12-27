"""汇总已按 -Stage 9 -Verify 复建的试开文件和主工程。
从仓库根目录运行，参数是 工作 下面含 Mailu-v09-source 的解压目录名。
需先分别用 Blender 重开两份文件并运行 同版比对9.py，输出标记 master、copy。
"""
from pathlib import Path
import hashlib,json,sys,csv
root=Path(__file__).resolve().parents[2]
work=root/'工作'
pack=root/'06_建模/核验/v09_建模脚本与检查记录.zip'
def read(p):return json.loads(p.read_text('utf-8-sig'))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def table(p):
    with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def compare(id):
    folder=(work/id/'Mailu-v09-source').resolve()
    assert work in folder.parents
    copy,=list(folder.glob('工作/副本_*/工作/重开检查_v09.json'))
    path=copy.parent
    a=read(root/'05_核对/重开检查_v09.json')
    b=read(copy)
    assert a['pass'] and b['pass'] and digest(path/'draft9.blend')==b['sha256']
    assert a['sha256']==digest(root/a['path'])
    keys='scene units metres_per_unit objects meshObjects meshData visibleMeshes polygons vertices instancePolygons collections groups materials cameras camera lights libraries externalPaths scripts'.split()
    counts={k:a[k]for k in keys}
    assert all(a[k]==b[k]for k in keys),[(k,a[k],b[k])for k in keys if a[k]!=b[k]]
    actual={'主工程SHA256':a['sha256'],'复建文件SHA256':b['sha256'],'复建包SHA256':digest(pack),
            '版本':a['version'],'相同项目':counts,'副本参数重建':'-Stage 9 -Verify',
            '说明':'两份文件均用 Blender 后台重新打开。比较结构、顶点、拓扑、世界矩阵、相机参数，以及材质分配、色卡与节点类型。内存标识、压缩及保存状态会导致文件摘要不同。检查不验证现场准确性。'}
    files=[]
    for f in ('镜头_v09.json','一教西口停车.csv','北区银杏.csv','店招定位.csv','建筑近景.csv','明德植坛分件.csv',
             'v09/八字方向.csv','v09/生肖位置.csv','v09/门区位置.csv','v09/照片对位点.csv'):
        p=root/'05_核对'/(''if f.startswith('v09/') or f.endswith('.json') else 'v09')/f
        loader=table if f.endswith('.csv')else read
        l,r=loader(p),loader(path/f)
        if l!=r:
            print('table mismatch',f,len(l),len(r))
            for i,(x,y)in enumerate(zip(l,r)):
                if x!=y:
                    print(i,[(k,str(x[k])[:80],str(y[k])[:80])for k in x if x[k]!=y[k]][:3]);break
            raise ValueError(f)
        files.append(dict(项目=p.name,条目=len(l)))
    actual['逐行复核']=files
    checks={}
    for name in ['商街与生肖几何检查','近景与方向检查']:
        source=read(root/'05_核对/v09'/(name+'.json'));rep=read(path/'v09'/(name+'.json'))
        assert rep['通过']and source['通过']and [s['检查']for s in source['各项']]==[s['检查']for s in rep['各项']]
        checks[name]=len(rep['各项'])
    actual['副本检查']=checks
    ident=work/'几何指纹'
    x=read(ident/'master.json');y=read(ident/'copy.json')
    assert x['sha256']==a['sha256'] and y['sha256']==b['sha256']
    if x['summary']!=y['summary']:
        for k,s in x['detail'].items():
            v=y['detail'][k]
            diff=[i for i in sorted(set(s)|set(v)) if s.get(i)!=v.get(i)]
            if diff:print('DIFFER',k,len(diff),diff[:4])
        raise ValueError('请检查几何差异')
    actual.update(一致的分组指纹=x['summary'],通过=True)
    (root/'08_便携/v09_复建包重开.json').write_text(json.dumps(actual,ensure_ascii=False,indent=2)+'\n','utf8',newline='\n')
    print('REBUILD_OK',counts['objects'],counts['cameras'],len(files),checks)
if __name__=='__main__':compare(sys.argv[1])
