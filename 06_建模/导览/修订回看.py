"""生成按现场纠正和核查问题组织的回看页。只读编号、台账与项目渲染清单。
python -B -X utf8 06_建模/导览/修订回看.py 24
便携版在打包时复用同一份数据，替换为包内的缩图和主图。
"""
import sys,re,json
from collections import Counter
from pathlib import Path
from 全景 import root,base,table,read,dump
sys.path.insert(0,str(base.parent))
from 对照册 import pages
from 本版总图 import prior_notes

def readshots(v):
    return {q['镜号']:q for q in read(root/'05_核对'/f'镜头_v{v}.json')}

def frame(cam):
    return tuple(cam[r]for r in ('类型','位置','旋转','焦距mm','正交画幅m','偏移X','偏移Y','宽','高'))

def field(s):
    for item in s.split():
        lo,_,hi=item.partition('-')
        assert int(hi or lo)>=int(lo)>=1
        for n in range(int(lo),int(hi or lo)+1):yield f'F{n:03}'

def marks(photos,records):
    # 由模型落点投到俯视、斜视画面。圈注只用于定位，不表示现场误差范围。
    from 同机位 import project
    from garden16 import WEST
    from math import sin,cos,radians
    a=radians(-9.888)
    def point(u,v,z):
        return (2.022+u*cos(a)-v*sin(a),541.3+u*sin(a)+v*cos(a),5.55+z)
    # v15 / v16 的局部座心；标在躯干高度，避免挡住座下文字。
    from garden16 import U,V
    keys={
        'old':('原像位','copper',point(80.593,58.392,1.71)),
        'new':('现像位','pine',point(U,V,1.71)),
        'end':('砖路收口','pine',(53.727,595.109,5.67)),
        'curb':('接至路缘','pine',(*WEST[0],5.67)),
        'spur':('原突出段','copper',(24.881,601.083,5.67))}
    layout={'B55':[('curb','right'),('old','left'),('new','right')],
            'B58':[('spur','up'),('end','down')],
            'B59':[('curb','down'),('old','up'),('new','down')]}
    for k,marks in layout.items():
        shot=photos[k];cam=records[k]
        assert shot.get('before') and not shot.get('reframed')
        w,h=cam['w'],cam['h']
        shot['pins']=[]
        for tag,side in marks:
            name,ink,(x,y,z)=keys[tag]
            u,v=project(cam,dict(X米=x,Y米=y,Z米=z,原宽=w,原高=h))
            assert 0<u<w and 0<v<h
            shot['pins'].append([name,ink,side,round(u/w,6),round(v/h,6)])

def build(v,draft=False):
    tag='v'+str(v)
    ver=root/'05_核对'/tag
    previous=ver.parent/f'v{v-1}'
    source=root/'00_资料'/('v'+str(v-1) if draft else tag)
    srcs={r['出处']:r for r in table(source/'全校来源.csv')}
    imgs={r['图号']:r for r in table(source/'全校图像索引.csv')}
    ledger={r['编号']:r for r in table(ver/'07_分项台账.csv')}
    photos={r['现场编号']:r for r in table(ver/'补拍总索引.csv')}
    lens=readshots(v)
    fits={r['镜号']:r for r in table(ver/'逐镜偏差.csv')}
    outline=read(ver/'定位轮廓.json')
    tours={}
    for row in table(ver/'分区导览.csv'):tours.setdefault(row['镜号'],row['入口'])
    full={r['机位']:r for r in table((previous if draft else ver)/'全景镜头.csv')}
    # 试阅时仅在本机为未出齐的镜头显示明确标出的旧版占位。
    if draft:
        for p in table(ver/'预览检查.csv')+table(ver/'校园预览检查.csv'):
            if '/前版/'not in p['文件']:
                full[Path(p['文件']).stem]=dict(文件=p['文件'],缩略=p['文件'])
    # 采用分区册曾经实际渲染的旧模型。先核定主机位的沿用关系，旧模单独移镜的仅允许切换。
    history={};notes=prior_notes(v)
    for edition in range(10,v+1):
        early=readshots(edition)
        for item in table(ver.parent/f'v{edition}/预览检查.csv'):
            if '/前版/'not in item['文件']:continue
            code=Path(item['文件']).stem
            if code not in lens or code not in early or frame(early[code])!=frame(lens[code]):continue
            if abs(float(item['宽'])/float(item['高'])-lens[code]['宽']/lens[code]['高'])>.009:continue
            history[code]=dict(before=item['文件'],then=item['模型'],book=f'{edition}_{pages[edition][0]}.html#{code}',**notes.get((edition,code),{}))
    items=[];allcoords=[];refs=set();slugs=set();shown={};checks=[]
    for row in table(base/'修订条目.csv'):
        slug=row['短名']
        assert slug not in slugs and re.fullmatch('[a-z-]+',slug)
        slugs.add(slug)
        owners=row['关联编号'].split()
        assert set(owners)<=ledger.keys()
        originals=row['依据'].split()
        assert set(originals)<=srcs.keys()|imgs.keys(),(slug,set(originals)-srcs.keys()-imgs.keys())
        refs.update(originals)
        sample=list(field(row['现场序号']))
        assert set(sample)<=photos.keys()
        allcoords.extend(sample)
        codes=row['镜号'].split()
        assert len(set(codes))==len(codes) and set(codes)<=lens.keys()
        main=[photos[r]['首选镜号'] for r in sample]
        for key in main:
            if key not in codes:codes.append(key)
        for key in codes:
            if key in shown:continue
            p=full[key];e=fits.get(key)
            assert re.fullmatch(r'04_预览/v\d{2}/(?:全景/)?'+key+r'\.jpg',p['文件'])
            if not draft:assert p['文件'].startswith('04_预览/'+tag+'/')
            cam=dict(id=key,title=lens[key]['名称'],picture=p['文件'],thumb=p['缩略'],route=tours.get(key,''),**history.get(key,{}))
            if e:cam['fit']=[e[a]for a in ('参考图','总点数','全部中位px','全部最大px','全部最大点','留看点数','留看中位px','宽','高')]
            shown[key]=cam
        source=[dict(id=q,description=photos[q]['画面'],key=photos[q]['首选镜号'])for q in sample]
        owners=[dict(id=q,name=ledger[q]['名称'],hasPlan=q in outline)for q in owners]
        items.append(dict(slug=slug,area=row['分区'],label=row['题目'],owners=owners,what=row['本版怎么看'],limits=row['仍有不确定之处'],refs=originals,fields=source,views=codes))
        checks.append(dict(序号=len(items),分区=row['分区'],核对事项=row['题目'],关联台账=row['关联编号'],本版处理=row['本版怎么看'],
               估算与待核=row['仍有不确定之处'],补拍图号=' '.join(sample),依据=row['依据'],镜头=' '.join(codes),
               同机位旧模=' '.join(k for k in codes if k in history and not history[k].get('reframed')),
               仅相近构图=' '.join(k for k in codes if history.get(k,{}).get('reframed')),回看='修订回看.html#'+slug))
    assert Counter(allcoords)==Counter(photos.keys())
    assert {r for r in refs if re.fullmatch('U[0-9]+',r)}=={r for r in srcs if re.fullmatch('U[0-9]+',r)}
    if v>=23:
        assert {'B55','B56','B58'}<=history.keys()
        assert {f'V{j:02}'for j in range(1,28)}<=shown.keys()
        assert {f'N{j:02}'for j in range(21,33)}<=shown.keys()
        records=json.loads((root/'07_三维/原机位.js').read_text(encoding='utf-8-sig').split('window.MAILU_LENSES=')[1].strip().rstrip(';'))['frames']
        marks(shown,records)
    for k,c in shown.items():
        for a in ('picture','thumb','before'):
            if a in c:assert (root/c[a]).is_file(),(k,c[a])
    info={}
    for key in sorted(refs):
        if key in srcs:q=srcs[key];info[key]=[q['名称'],q['资料时间']]
        else:q=imgs[key];info[key]=[q['图像说明'],q['资料时间']]
    unknown=[dict(id=q['编号'],name=q['名称'],note=q['未核与待完成'])for q in ledger.values()if q['类别']=='待核']
    entry=dict(tag=tag,items=items,shots=shown,refs=info,pending=unknown,draft=draft)
    dump(ver/'修订回看.csv',checks)
    print(tag,len(items),'项',len(photos),'条实拍索引',len(shown),'个机位',len(set(shown)&history.keys()),'组旧模，其中仅相近',sum(q.get('reframed',False)for q in shown.values()),len(set(shown)&fits.keys()),'组投影',len(unknown),'个待核条目')
    return entry

def page(d):
    s=(base/'修订回看.html').read_text(encoding='utf8')
    return s.replace('@@TAG@@',d['tag']).replace('@@DATA@@',json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'))

if __name__=='__main__':
    n=int(sys.argv[1]);draft='draft'in sys.argv
    entry=build(n,draft)
    if 'check'not in sys.argv:
        store=root/('工作/东湖23/修订试读.html'if draft else f'05_核对/v{n}/修订回看.html')
        store.write_text(page(entry),encoding='utf8',newline='\n')
