"""从 V48 的解算相机向留出的教工楼顶像素反投影，以独立地图形心做第三种对照。"""
import csv, json, math
from pathlib import Path

here=Path(__file__).resolve().parent
dest=here.parent/'05_核对/v12'


def diff(a,b):return [x-y for x,y in zip(a,b)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def unit(v):return [x/math.sqrt(dot(v,v)) for x in v]
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def run():
    w,h=1080,613
    eye,target,lens,roll,dx,dy=json.loads((here/'对位12.json').read_text('utf8'))['V48']
    front=unit(diff(target,eye))
    right=unit(cross(front,[0,0,1]))
    up=cross(right,front)
    roll=math.radians(roll)
    c,s=math.cos(roll),math.sin(roll)
    f=w*lens/36
    def plane(u,v,z):
        a=(u-w*.5+w*dx)/f
        b=(h*.5+w*dy-v)/f
        d=[i+(c*a-s*b)*j+(s*a+c*b)*k for i,j,k in zip(front,right,up)]
        return [x+t*(z-eye[2])/d[2] for x,t in zip(eye,d)]
    def err(p,u,v):
        ray=diff(p,eye)
        d=dot(front,ray)
        a,b=dot(right,ray)*f/d,dot(up,ray)*f/d
        return math.hypot(w*.5-w*dx+c*a+s*b-u,h*.5+w*dy+s*a-c*b-v)
    with (dest/'平面叠合.csv').open(encoding='utf-8-sig')as f0:
        dat={r['编号']:r for r in csv.DictReader(f0)}
    with (dest/'教工屋脊交叉核对.csv').open('w',encoding='utf-8-sig',newline='')as out:
        wr=csv.writer(out)
        wr.writerow('楼号,参考,横像素,纵像素,假定高程米,反投影东,反投影北,主楼心东,主楼心北,地图形心东,地图形心北,模型偏差像素,地图偏差像素,高程上下3米对平面最大影响米,判读点偏3像素对平面最大影响米'.split(','))
        for num,x,y,z,u,v in [(1,-44,163,29.81,469,87),(2,-45,193,29.81,469,39),(5,-233,153,27.48,148,90)]:
            k=f'S7.1{num}'
            d=dat[k]
            a=x-float(d['主楼心减地图形心东米'])
            b=y-float(d['主楼心减地图形心北米'])
            p=plane(u,v,z)
            e1=max(math.dist(p[:2],plane(u,v,z+r)[:2])for r in [-3,3])
            e2=max(math.dist(p[:2],plane(u+i,v+j,z)[:2])for i,j in [(-3,0),(3,0),(0,3),(0,-3)])
            row=[k,'C08_01',u,v,z]+[round(t,2)for t in [*p[:2],x,y,a,b,err((x,y,z),u,v),err((a,b,z),u,v),e1,e2]]
            print(*row)
            wr.writerow(row)


if __name__=='__main__':run()
