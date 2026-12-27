"""WGS84 局部切平面，米。焦点设在至善广场附近，地图方位向上为北。"""
import json,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
file=root/'00_资料'/'底图'/'OSM.json'
lon0,lat0=115.81165,28.73051
a=6378137.0;e2=0.00669437999014
def enu(lon,lat):
    def ecef(lo,la):
        lo,la=map(math.radians,(lo,la))
        n=a/math.sqrt(1-e2*math.sin(la)**2)
        return n*math.cos(la)*math.cos(lo),n*math.cos(la)*math.sin(lo),n*(1-e2)*math.sin(la)
    dlx,dly,dlz=[i-j for i,j in zip(ecef(lon,lat),ecef(lon0,lat0))]
    lo,la=map(math.radians,(lon0,lat0))
    return (round(-math.sin(lo)*dlx+math.cos(lo)*dly,3),round(-math.sin(la)*(math.cos(lo)*dlx+math.sin(lo)*dly)+math.cos(la)*dlz,3))
data=json.loads(file.read_text('utf8'))['elements']
nodes={v['id']:enu(v['lon'],v['lat']) for v in data if v['type']=='node'}
ways={v['id']:v for v in data if v['type']=='way'}
def pt(i):
    return [nodes[j] for j in ways[i]['nodes']]
def tag(i):return ways[i].get('tags',{})
def area(v):return .5*sum(x*y2-x2*y for (x,y),(x2,y2) in zip(v,v[1:]+v[:1]))
def bbox(p):
    x,y=zip(*p)
    return min(x),min(y),max(x),max(y)
def ctr(p):
    l,b,r,t=bbox(p)
    return (r+l)/2,(t+b)/2
if __name__=='__main__':
    ret=[]
    for i in ways:
        p=pt(i);x,y=ctr(p)
        t=tag(i)
        if not (-360<x<370 and -500<y<950) and t.get('name') not in ('菊圃路','玉屏西大街','枫林西大街','芙蓉路','海棠南路'):continue
        if not any(k in t for k in ('building','leisure','highway','amenity','natural','landuse','place','name')):continue
        ret.append(str(i)+' '+t.get('name','')+' '+str([t[k] for k in ('building','leisure','highway','amenity','natural','landuse','place','sport') if k in t])+' '+str(round(abs(area(p))) if p[0]==p[-1] else '-')+' '+ ' '.join('%d,%d'%(round(x),round(y)) for x,y in p if abs(x)<610 and abs(y)<1030))
    (root/'工作'/'OSM坐标.txt').write_text('\n'.join(ret),'utf8')
    print(lon0,lat0, 'm per degree', enu(lon0+.001,lat0),enu(lon0,lat0+.001))

