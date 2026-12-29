"""读取同一局部坐标下的建筑体块定位面、上一版定位面与 OSM 快照。
python -B -X utf8 06_建模/导览/轮廓复核.py 24
仅对具有对应地图建筑面者比较。面积只是模型检查量，不代表实测占地。
"""
import math, sys, json
from itertools import combinations
from pathlib import Path
from 全景 import root, base, table, read, dump
sys.path.insert(0,str(base.parent))
from plan import units
from geo import ways, pt, area, lon0, lat0

def edges(poly):
    """按北坐标从小到大，水平边不与开区间内部的横截线相交。"""
    rows=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        (x,y),(u,v)=(a,b) if a[1]<=b[1] else (b,a)
        if v>y:rows.append((y,v,x,(u-x)/(v-y)))
    return rows

def spans(region,y):
    """先以奇偶法处理单个多边形，再对多个体块取并。"""
    cuts=[]
    for poly in region:
        xs=sorted(x+(y-lo)*m for lo,hi,x,m in poly if lo<=y<hi)
        assert len(xs)%2==0
        cuts.extend(zip(xs[::2],xs[1::2]))
    result=[]
    for a,b in sorted(cuts):
        if result and a<=result[-1][1]:result[-1][1]=max(result[-1][1],b)
        else:result.append([a,b])
    return result

def common(lhs,rhs):
    return sum(max(0,min(b,d)-max(a,c))for a,b in lhs for c,d in rhs)

def measure(now,old,ref):
    """边端点和两边的交点划分层带。层内各段宽度为一次式，两点高斯积分同时求面积和一阶矩。"""
    data=[[edges(poly)for poly in polys]for polys in (now,old,ref)]
    cuts={p[1]for region in (now,old,ref)for poly in region for p in poly}
    segments=set(e for region in data for poly in region for e in poly)
    for (b,t,x,m),(bot,top,u,n) in combinations(segments,2):
        lo,hi=max(b,bot),min(t,top)
        if lo>=hi or m==n:continue
        cross=lo+((u+n*(lo-bot))-(x+m*(lo-b)))/(m-n)
        if lo<cross<hi:cuts.add(cross)
    cuts=sorted(cuts)
    A=[0.0]*3;MX=A.copy();MY=A.copy();ab=ac=bc=0
    for lo,hi in zip(cuts,cuts[1:]):
        h=(hi-lo)/2
        if h<1e-11:continue
        for s in (-1,1):
            y=(lo+hi)/2+s*h/math.sqrt(3)
            bands=[spans(reg,y)for reg in data]
            for j,intervals in enumerate(bands):
                add=h*sum(b-a for a,b in intervals)
                A[j]+=add
                MX[j]+=h*sum((b-a)*(b+a)*.5 for a,b in intervals)
                MY[j]+=y*add
            ab+=h*common(bands[0],bands[1])
            ac+=h*common(bands[0],bands[2])
            bc+=h*common(bands[1],bands[2])
    a,b,c=A
    for x,y,z in [(a,b,ab),(a,c,ac),(b,c,bc)]:
        assert -1e-7<=z<=min(x,y)+1e-7,(x,y,z)
    assert a>0 and b>0
    cent=[[MX[j]/n,MY[j]/n]if n else None for j,n in enumerate(A)]
    for found,polys in zip(A,(now,old,ref)):
        if len(polys)==1:
            assert math.isclose(found,abs(area(polys[0])),abs_tol=1e-6),(found,polys[0])
    return dict(current=a,last=b,source=c,shared=ac,oldShared=bc,added=max(0,a-ab),removed=max(0,b-ab),
                centers=cent,dx=cent[0][0]-cent[2][0]if c else None,dy=cent[0][1]-cent[2][1]if c else None)

def check():
    # 重叠体块、独立体、三角斜切、凹角、带天井、相切和全等。
    square=lambda x,y,w,h:[(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
    cross=measure([square(0,0,4,2),square(1,-1,2,4)],[square(1,-1,2,4)],[square(1,0,2,2)])
    for k,v in [('current',12),('source',4),('shared',4),('last',8),('added',4),('removed',0)]:
        assert abs(cross[k]-v)<1e-8
    assert math.dist(cross['centers'][0],(2,1))<1e-8
    tri=[[(0,0),(3,0),(3,3)]]
    n=measure(tri,tri,[[(0,0),(3,0),(0,3)]])
    assert math.dist(n['centers'][0],(2,1))<1e-8 and abs(n['shared']-2.25)<1e-8
    concave=[[(0,0),(4,0),(4,1),(1,1),(1,4),(0,4)]]
    ring=[square(0,0,4,1),square(0,3,4,1),square(0,1,1,2),square(3,1,1,2)]
    n=measure(ring,concave,[square(1,1,2,2)])
    assert abs(n['current']-12)<1e-8 and abs(n['added']-5)<1e-8 and n['shared']<1e-8
    n=measure([square(0,0,1,1),square(2,0,1,1)],concave,[])
    assert abs(n['current']-2)<1e-9 and n['dx']is None

def build(v):
    check()
    ver=root/'05_核对'/f'v{v}'
    last=read(ver.parent/f'v{v-1}'/'定位轮廓.json')
    this=read(ver/'定位轮廓.json')
    ledger={r['编号']:r for r in table(ver/'07_分项台账.csv')}
    bodies=read(ver/f'构件_v{v}.json')
    frames={e['镜号']for e in read(ver.parent/f'镜头_v{v}.json')}
    assert last.keys()==this.keys()=={k for k,r in ledger.items()if r['类别']in ('校门','建筑')}
    result={};rows=[];used=set()
    for k,rec in this.items():
        if k=='S4.02':continue
        keys=[k]if k!='S4.01'else ['S4.01','S4.02']
        obj=ledger[k]
        oid=str(units[k].osm)if k in units else ''
        way=ways.get(int(oid))if oid.isdecimal()else None
        if way:assert all(str(units[m].osm)==oid for m in keys)
        kind='建筑面';ref=[];ghost=[]
        if obj['类别']=='校门':
            kind='校门';note='门楼和两侧构筑物按导览与照片定位。底图道路或入口点不能代表门楼轮廓。'
        elif k in ('S4.03','S4.04'):
            kind='场地';note='底图标的是'+('体育中心范围'if k=='S4.03'else '整块田径场')+'，灰线仅供判断场地关系，不计算建筑重合。'
            assert way and way.get('tags',{}).get('leisure')
            ghost=[pt(int(oid))[:-1]]
        elif not way:
            kind='无独立面';note='当前底图快照没有与本楼单独对应的建筑面。按校图、照片或相邻楼组估算位置。'
        else:
            ring=pt(int(oid))
            assert way['tags'].get('building') and ring[0]==ring[-1] and oid not in used
            used.add(oid)
            ref=[ring[:-1]]
            note={
              'S3.03':'旧图只画外边四个角，未挖出天井。白廊、庭院和外墙要分开看。新版拓宽了短边的开口，廊板未计入体块。',
              'S3.02':'临湖一侧两翼和内院按旧照调整。南侧弧面用折线近似，地图界线只用来核对外缘。',
              'S4.01':'底图把大学生活动中心和大礼堂画在同一块地面上。两者合并后去重，只计算一次。',
              'S7.01':'地图将西段中巷也包在面内。两排店面分开统计。钟塔独立，灰色小方块只定位，不计入面积。',
              'S7.02':'旧图包住了露天中巷。模型按两排商铺分开，未增加跨街二层外廊。',
              'N1.03':'弧楼西端按工商管理学院方向的视线收短，西端退距仍有偏差。',
              'N4.02':'地图记录的是早期小房。位置吻合也不能据此确认施工后是否保留。'
            }.get(k,'体块与底图面按实际坐标直接叠放，未做旋转、缩放或平移配准。')
        by=lambda items:[p for m in keys for p in items[m]['定位轮廓']]
        now,old=by(this),by(last)
        extra=[]
        if k=='S7.01':
            assert bodies[k]['blocks'][-1]['form']=='clock' and now[-1]==old[-1]
            extra=[now.pop()];old.pop()
        stats=measure(now,old,ref)
        changed=stats['added']+stats['removed']>1e-5
        label='、'.join(this[i]['名称']for i in keys)
        ids=[dict(id=i,title=this[i]['名称'],z=this[i]['层数'],view=ledger[i]['建议镜号'].split()[0],
                  link=ledger[i]['资料ID'],how=this[i]['依据'],todo=ledger[i]['未核与待完成']) for i in keys]
        assert all(u['view']in frames for u in ids)
        stamp=way['timestamp'][:10] if way else ''
        pack=dict(ids=ids,title=label,kind=kind,area=obj['区域'],key=oid if way else '',stamp=stamp,
                  wayVersion=way['version']if way else None,note=note,now=now,old=old if changed else [],
                  ref=ref,venue=ghost,extra=extra,changed=changed,s=stats)
        result[k]=pack
        def val(key,require=False):
            if require and not ref:return ''
            x=round(stats[key],3)
            return x if x else 0
        rows.append({'组号':' / '.join(keys),'名称':label,'参照类型':kind,'OSM_way':pack['key'],'地图版本':pack['wayVersion']or '',
          '元素更新日期':stamp,f'v{v}体块并集㎡':val('current'),f'v{v-1}体块并集㎡':val('last'),
          '新增投影㎡':val('added'),'退出投影㎡':val('removed'),'地图建筑面㎡':val('source',True),
          f'v{v}与地图重合㎡':val('shared',True),f'v{v-1}与地图重合㎡':val('oldShared',True),
          '本版减地图形心东m':val('dx',True),'本版减地图形心北m':val('dy',True),
          '比较范围':note,'模型依据':' / '.join(dict.fromkeys(i['how'] for i in ids))})
    assert sum(len(p['ids'])for p in result.values())==len(this)
    dump(ver/'轮廓面积.csv',rows)
    if v==24:assert not any(e['changed'] for e in result.values())
    if v==23:assert {k for k,e in result.items() if e['changed']}=={'S3.03','S3.02'}
    print('楼组与校门',len(this),'对照组',len(result),'独立可比面',len(used),'本次变动',sum(g['changed']for g in result.values()))
    return result

if __name__=='__main__':
    number=int(sys.argv[1]) if len(sys.argv)>1 else 24
    data=build(number)
    src=(base/'楼组轮廓.html').read_text('utf8')
    values=dict(TAG='v'+str(number),LAST='v'+str(number-1),ORIGIN=f'{lon0}° E，{lat0}° N',
                DATA=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'))
    for name,value in values.items():src=src.replace('@@'+name+'@@',value)
    assert '@@'not in src
    (root/f'05_核对/v{number}/楼组轮廓.html').write_text(src,encoding='utf8',newline='\n')
