"""用 DA04_10 远景交叉核对 Z01 构图，仅用等比缩放和平移，不调整模型，不修改原图。
直接使用主工程重开取样的投影点，按本批 640×360 的图片坐标记录。
"""
from pathlib import Path
import csv,statistics,math
base=Path(__file__).resolve().parents[1]/'05_核对/v11'
def load(name):
    with (base/name).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def run():
    pts={p['手读特征']:(float(p['渲染u']),float(p['渲染v']))for p in load('实景对位点.csv') if p['镜号']=='Z01'}
    source=[('屋面脊顶',324,125),('钟心',324,155),('压顶中央',324,294),('矮墙底边',324,304)]
    check=[('大檐左外角',299,134),('大檐右外角',348,134),('下檐左',302,169),('下檐右',345,169),
           ('拱顶',323,184),('石身左肩',300,224),('石身右肩',345,224),('方墩左檐',298,263),
           ('方墩右檐',348,263),('南侧球',250,285),('北侧球',397,285),('南侧弧端',224,292),('北侧弧端',420,292)]
    def center(P):
        return tuple(statistics.mean(q[j]for q in P)for j in (0,1))
    old=[pts[n]for n,*_ in source]
    new=[(x,y)for _,x,y in source]
    u=center(old);v=center(new)
    k=sum((a[i]-u[i])*(b[i]-v[i]) for a,b in zip(old,new)for i in (0,1))/sum(math.dist(z,u)**2 for z in old)
    def convert(x,y):return (v[0]+(x-u[0])*k,v[1]+(y-u[1])*k)
    rows=[];metrics={}
    def compare(label,n,model,photo):
        x,y=convert(*model);e=math.dist((x,y),photo)
        rows.append(['DA04_10',label,n,*photo,round(x,2),round(y,2),round(e,2)])
        metrics.setdefault(label,[]).append(e)
    for n,x,y in source+check:
        compare('定图幅' if (n,x,y) in source else '塔身与围沿',n,pts[n],(x,y))
    far=[(176,141),(469,141),(140,181),(501,181),(225,203),(422,203),
         (225,217),(421,217),(289,236),(358,236)]
    for label in ('仅塔身','结合街角'):
        sel=[q for q in load('塔身比例与弧廊.csv')if q['方案']==label]
        assert len(far)==len(sel)
        for q,p in zip(sel,far):
            compare('街角 · '+label,q['近似特征'],[float(q['估算u']),float(q['估算v'])],p)
    with (base/'广场远景交叉复查.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow('来源 范围 特征 手读u 手读v 换算u 换算v 偏差像素'.split());w.writerows(rows)
    print('Z01 × DA04_10',round(k,5),convert(0,0))
    for k,v in metrics.items():print(k,len(v),[round(s(v),2)for s in (statistics.mean,statistics.median,max)])
if __name__=='__main__':run()
