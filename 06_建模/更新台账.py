"""从指定版本的构件索引归并本批台账，旧目录不回写。须先用 validate.py 确认保存文件。
运行 python -X utf8 06_建模/更新台账.py 10
"""
from pathlib import Path
from collections import Counter
import csv,sys,json
root=Path(__file__).resolve().parents[1]
def load(p):return json.loads((root/p).read_text('utf-8-sig'))
def read(p):return list(csv.DictReader((root/p).open(encoding='utf-8-sig',newline='')))
def emit(p,rows):
    with (root/p).open('w',encoding='utf-8-sig',newline='')as f:
        wr=csv.DictWriter(f,list(rows[0]));wr.writeheader();wr.writerows(rows)
def union(*s):return ' '.join(dict.fromkeys(z for t in s for z in t.split()))
def run(stage):
    tag='v'+str(stage);out=root/'05_核对'/tag
    previous=root/'05_核对'/f'v{stage-1:02}'
    verify=load(f'05_核对/重开检查_{tag}.json')
    assert verify['pass']
    items=load(out/f'构件_{tag}.json')
    records=read(previous/'07_分项台账.csv')
    allrows={q['编号']:q for q in records}
    assert len(records)==len(allrows)==179
    selected=[];checklist=[]
    for k,a in items.items():
        if a['ver']!=stage:continue
        q=allrows[k]
        q.update(名称=a['title'],局部X米=round(a['xy'][0],3),局部Y米=round(a['xy'][1],3),基底或点位地表相对Z米=round(a['base'],4),
            体块=len(a['blocks']),层数说明=a['floors'],已建或已记录=a['obs'],资料ID=union(a['units'],q['资料ID']),
            证据限度=a['grade']+' · 尺寸估算',未核与待完成=a['est'],建议镜号=union(a['cams'],q['建议镜号']))
        if k.startswith('R') and k[1:].isdigit():q['体块']=''
        if k=='S2.01':q['已建或已记录']+='。西口穿堂通行，湖侧非机动车单边停车见 SB13'
        if k=='S7.01' and stage<=13:
            q['已建或已记录']+='。商铺及招牌保留 v09，待现场更新'
            q['未核与待完成']+='。店面与扶梯的不确定项继承 v09'
        selected.append(dict(编号=k,名称=q['名称'],依据范围=a['grade'],本次依据=a['src'],本次完成=q['已建或已记录'],
            估算及待补=q['未核与待完成'],分组网格数=len(a['parts']),本批构件面数=sum(p[-1] for p in a['parts']),核对镜号=a['cams']))
        for obj,layer,ref,limit,nv,nf in a['parts']:
            checklist.append(dict(编号=k,分组=layer,对象名=obj,依据=ref,估算与缺项=limit,顶点=nv,多边面=nf))
    if stage==10:
        for k in ('N3.P','SB13'):
            q=allrows[k]
            if k=='N3.P':
                q['已建或已记录']+='。下调靠近问鼎装饰片的外圈绿篱，按 P21_15 分区估排红褐与绿色灌木'
                q['资料ID']=union('P21_15',q['资料ID'])
                q['建议镜号']=union('L11',q['建议镜号'])
            else:q['建议镜号']=union('P33 L03',q['建议镜号'])
    for q in records:
        if stage==14 and q['编号']in ('S7.01','S7.P','S7.02'):
            q['资料ID']=union(q['资料ID'].replace('U15','U19'),'U20')
        if any(str(s).startswith(('=','+','@'))for s in q.values()):raise ValueError(q['编号'])
    emit(out/'逐项复查.csv',selected)
    emit(out/'逐件核对.csv',checklist)
    emit(out/'07_分项台账.csv',records)
    assert previous.joinpath('07_道路清单.csv').exists()
    (out/'07_道路清单.csv').write_bytes((previous/'07_道路清单.csv').read_bytes())
    if stage>=15:
        ways=read(previous/'07_道路清单.csv')
        for r in ways:
            bid=r['编号']
            if bid in items and items[bid]['ver']==stage:
                r['依据']=union(r['依据'],items[bid]['src'])
                r['限制']=items[bid]['est']+'。仅复原校园景观，路幅与高程未经测量。'
        if stage==15:
            import redway15,math
            line=next(q for q in ways if q['编号']=='R47')
            p=redway15.road(json.loads(line['中心线XY米']))
            line.update(起Y=round(p[0][1],3),折线长m=round(sum(math.dist(a,b)for a,b in zip(p,p[1:])),2),
                     中心线XY米=json.dumps([[round(x,3),round(y,3)] for x,y in p],separators=(',',':')))
        if stage==16:
            import garden16
            garden16.ledger(ways)
        if stage>=19:
            import way19
            way19.ledger(ways)
        if stage>=20:
            import way20
            way20.ledger(ways)
        emit(out/'07_道路清单.csv',ways)
    plants=read(f'06_建模/数据/树点_{tag}.csv')
    trees=Counter(i['分区'] for i in plants)
    print(tag,len(selected),'条目',len(checklist),'组',len(records),'总表',len(plants),'乔木',sum(trees.values()))
if __name__=='__main__':run(int(sys.argv[1]))
