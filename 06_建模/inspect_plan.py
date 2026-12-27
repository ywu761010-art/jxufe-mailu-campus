"""细化前几何筛查。可在普通 CPython + Pillow 中运行。"""
from plan import *
from PIL import Image,ImageDraw,ImageFont
import itertools
def crosses(p,q,r,s):
    def side(p,q,t):return (q[0]-p[0])*(t[1]-p[1])-(t[0]-p[0])*(q[1]-p[1])
    return side(p,q,r)*side(p,q,s)<-1e-5 and side(r,s,p)*side(r,s,q)<-1e-5
def edges(p):return list(zip(p,p[1:]+p[:1]))
def overlaps(p,q):
    a,b,c,d=bbox(p);e,f,g,h=bbox(q)
    if a>=g or c<=e or b>=h or d<=f:return False
    if any(inside(x,q) for x in p) or any(inside(x,p) for x in q):return True
    return any(crosses(u,v,r,s) for u,v in edges(p) for r,s in edges(q))
def diagnostic():
    out=[]
    for k,u in units.items():
        if not all(inside(p,SOUTH) or inside(p,NORTH) for p in u.shape):out.append('boundary '+k)
        for l,v in units.items():
            if k>=l:continue
            for b,c in itertools.product(u.blocks,v.blocks):
                if overlaps(b.poly,c.poly):out.append(f'block {k}/{b.name} + {l}/{c.name}')
        for name,(pts,w,kind,_) in roads.items():
            q=strip(pts,w);segs=[[a,b,d,c] for (a,b),(c,d) in zip(q,q[1:])]
            if any(overlaps(b.poly,s) for b in u.blocks for s in segs):out.append(f'road {k} + {name}')
        for name,lake in lakes.items():
            if any(overlaps(b.poly,lake) for b in u.blocks):out.append('water '+k+' + '+name)
    print('\n'.join(out))
    return out
def plot():
    sc=2.4
    im=Image.new('RGB',(int(800*sc),int(1350*sc)),'#efeee8')
    d=ImageDraw.Draw(im); f=ImageFont.truetype('msyh.ttc',20)
    def co(pt):return [(round((x+395)*sc),round((888-y)*sc)) for x,y in pt]
    def poly(p,col,ol=None):d.polygon(co(p),col,outline=ol)
    def line(p,col,w):d.line(co(p),col,width=max(1,round(w*sc)),joint='curve')
    for p in [SOUTH,NORTH]:poly(p,'#d9e8d3','#89a38a')
    for n,(p,w,k,_) in roads.items():line(p,'#a8a9a9' if k!='path' else '#fffaf4',w)
    for p in lakes.values():poly(p,'#81b7cb')
    for _,x,y,w,h,a,n,m in sports:poly(rect(x,y,w,h,a),'#bed5ca','#6c9283')
    poly(capsule(*track,46.26),'#df9a88');poly(capsule(*track,36.5),'#7fba8b')
    poly(rect(*field),'#83b689')
    for k in [1171556633,1171556634,564110040]:poly(pt(k),'#f7ebcb')
    for s,x in ways.items():
        if not 564110028<=s<=1171556677 or not x.get('tags',{}).get('building'):continue
        line(pt(s),'#df8e42',.7)
    for k,u in units.items():
        for b in u.blocks:poly(b.poly,'#789ca9' if k[:2]!='N4' else '#a77867','#355166')
        d.text(co([u.xy])[0],k,font=f,anchor='mm',fill='#fff',stroke_width=1,stroke_fill='#384c5b')
    im.resize((1040,1755),Image.Resampling.LANCZOS).save(root/'工作'/'阅图'/'plan.jpg',quality=94)
if __name__=='__main__':
    plot()
    (root/'工作'/'平面筛查.txt').write_text('\n'.join(diagnostic()),'utf8')

