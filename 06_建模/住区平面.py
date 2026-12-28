"""住区平面复核。使用项目已有局部投影，对照选用的 OSM 数据和 v12 主体。
不用未公开地图瓦片。实际占地边界未知，复核仅比较这两套表达。
"""
from pathlib import Path
import csv,json,math,itertools
from geo import pt,area
base=Path(__file__).resolve().parent
home=base.parent
dest=home/'05_核对/v12'
def read(p):return json.loads(p.read_text('utf-8-sig'))
def box(x,y,w,d,angle):
    a=math.radians(angle)
    return [(x+s*w*math.cos(a)/2-t*d*math.sin(a)/2,y+s*w*math.sin(a)/2+t*d*math.cos(a)/2)
            for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
def shapes(key,item):
    parts=[]
    for k,b in enumerate(item['blocks']):
        x,y,w,d,a=b['ab']
        if key=='S5.11' and k==0:
            parts+=[box(x+(r+l)*.5,y+dy,r-l,dep,a)for l,r,dep,dy in
                    ((-w/2,7.03,17.95,.175),(7.03,w/2,11.87,-2.865))]
        else:
            if key=='S6.11' and k==1:w=15.67
            parts.append(box(x,y,w,d,a))
    return parts
def measure(groups):
    """沿东西向在每个顶点与边相交点分片，片内并集纵长线性，取中点积分。"""
    lines=[];xs=set()
    for g,polys in enumerate(groups):
        for k,p in enumerate(polys):
            for (x,y),(u,v)in zip(p,p[1:]+p[:1]):
                xs.add(x)
                if abs(x-u)<1e-9:continue
                a=(v-y)/(u-x)
                lines.append((min(x,u),max(x,u),a,y-a*x,g,k))
    for (x0,x1,a,b,*_),(u0,u1,c,d,*_)in itertools.combinations(lines,2):
        if abs(a-c)<1e-11:continue
        x=(d-b)/(a-c)
        if max(x0,u0)<x<min(x1,u1):xs.add(x)
    cuts=sorted(xs);result=[0.,0.,0.]
    for lo,hi in zip(cuts,cuts[1:]):
        if hi-lo<1e-8:continue
        x=(lo+hi)*.5
        events=sorted((a*x+b,g,k)for x0,x1,a,b,g,k in lines if x0<x<x1)
        active=[set(),set()];prev=0
        for y,g,k in events:
            val=(hi-lo)*(y-prev)
            if active[0]:result[0]+=val
            if active[1]:result[1]+=val
            if all(active):result[2]+=val
            active[g].symmetric_difference_update((k,))
            prev=y
        assert not any(active)
    return result
def centroid(p):
    denom=6*area(p)
    return [sum((a[j]+b[j])*(a[0]*b[1]-b[0]*a[1])for a,b in zip(p,p[1:]+p[:1]))/denom for j in (0,1)]
def build():
    # 检查同一矩形、重叠、凹多边形、中途穿越交点。
    old=[box(0,0,2,2,0)]
    assert measure((old,old))==[4,4,4]
    assert measure((old+[box(1,0,2,2,0)],[box(-1,0,2,2,0)]))==[6,4,2]
    assert abs(measure((old,[box(0,0,2,2,45)]))[2]-8*(math.sqrt(2)-1))<1e-7
    assert measure((old,[[(-1,-1),(1,-1),(1,0),(0,0),(0,1),(-1,1)]]))==[4.,3.,3.]
    with (base/'视角12.csv').open(encoding='utf-8-sig') as f:index=list(csv.DictReader(f))[:27]
    items=read(dest/'构件_v12.json')
    records={r['id']:r for r in read(base/'数据/导览数据.json')['records']}
    data=[];rows=[]
    for r in index:
        k=r['对象'];m=items[k];osm=str(records[k]['osm'])
        blocks=shapes(k,m);orig=pt(int(osm))[:-1] if osm.isdigit() else []
        cur,old,share=measure((blocks,[orig]if orig else []))
        x,y,w,d,a=m['blocks'][0]['ab']
        if orig:
            assert abs(old-abs(area(orig)))<.001
            hit=round(100*share/(cur+old-share),1)
            c=centroid(orig);dx=round(x-c[0],2);dy=round(y-c[1],2)
            caution=('地图与模型对长廊、退台或门厅的分栋方式不同。' if len(blocks)>1 or k=='S6.03' else '不计檐口、阳台突出部分和台阶。')
        else:
            hit=c=dx=dy=None
            caution='所用底图没有这栋楼的对应轮廓。按建设处方案、校图和施工照估位。'
        title=r['短名']
        rows.append([k,title,r['镜号'],osm if orig else '',round(cur,2),round(old,2) if orig else '',round(share,2) if orig else '',hit,dx,dy,caution])
        shape=lambda p:[[round(a,4),round(b,4)] for a,b in p]
        data.append(dict(id=k,n=title,k=r['镜号'],p=[x,y],g=r['组别'],w=w,d=d,h=m['blocks'][0]['n'],a=a,
            osm=osm if orig else '',now=[shape(v)for v in blocks],then=shape(orig),c=c,hit=hit,dx=dx,dy=dy,
            note=caution,source=r['对应图'],ev=r['观察项'],est=r['边界']))
    assert len(rows)==27 and sum(bool(q['then']) for q in data)==23
    with (dest/'平面叠合.csv').open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('编号 楼栋 镜号 OSM_way 模型包络平方米 OSM包络平方米 交集平方米 交并比百分数 主楼心减地图形心东米 主楼心减地图形心北米 注意'.split());w.writerows(rows)
    template=(base/'住区平面.html').read_text('utf8')
    (dest/'宿舍平面对照.html').write_bytes(template.replace('@DWELLINGS@',json.dumps(data,ensure_ascii=False,separators=(',',':'))).encode('utf8'))
    print([(q['n'],q['hit'])for q in data])
if __name__=='__main__':build()
