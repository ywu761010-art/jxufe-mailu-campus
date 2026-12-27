"""和庐西端窗墙的可见性推算。只在指定尺度与照片未额外移轴的条件下有意义。"""
from math import *
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
# P21_24，人眼量取。屋缘交点较高、楼板消失点不同，计算跨度容许端点读数误差。
lines=[((0,6),(441,289),(1080,16),(678,289)),
       ((0,190),(442,320),(1080,186),(678,320)),
       ((2,335),(441,348),(1077,346),(678,348)),
       ((1,461),(442,378),(1078,475),(678,378))]
def van(p,q,u,v):
    def coeff(i,j):
        k=(i[1]-j[1])/(i[0]-j[0]);return k,i[1]-k*i[0]
    a,b=coeff(p,q);c,d=coeff(u,v);x=(d-b)/(a-c)
    return round(x,1),round(a*x+b,1)
def scenario(vp=347,eye=129,roof=28.72):
    left,right=442,678
    pix=(right-left)/27.7
    d=eye-33.25
    f=pix*d;y=180
    z=roof-(vp-289.5)/pix
    top=z+(vp-274)*(eye+96)/f
    return dict(eye=[eye,y,z],aim=[33.25,180-20/pix,z+(vp-303.5)/pix],lens=f/30,vp=vp,roof=roof,top_by_photo=top,
         clear_height=z+(vp-289.5)*(eye+96)/f,
         diameter_by_photo=34*(eye+96)/f)
def controls():
    a=33.25;pts=[]
    for u,sign,name in [(442,-1,'南'),(678,1,'北')]:
        for v,z,label in [(290,28.72,'檐'),(463,8.01,'地')]:
            pts.append(('端墙'+name+label,a,180+sign*13.85,z,u,v))
    for i,u in enumerate([489,519,548,578,607]):
        for j,v in enumerate([312,339,365,392,419,446]):
            pts.append(('窗'+str(i+1)+'列'+str(j+1)+'排',a+.12,180+(i-2)*3.48-1.31,26.05-j*3.15,u,v))
    return pts
def calc():
    out=dict(assumptions='由 P21_24 西望和庐南庭，西侧端墙上缘设为 Z 28.72。塔落点保持不动。观察位置与俯仰不详，不作为测量。',vp_estimates=[van(*l)for l in lines],scenarios=[scenario(vp,d)for d in [123,129,132] for vp in [335,347,365]],adopted=scenario())
    print(out['vp_estimates'],out['adopted'])
    print('conditional height and visibility range',*[list(map(lambda v:round(v,1),[min(q[k] for q in out['scenarios']),max(q[k] for q in out['scenarios'])])) for k in ['top_by_photo','clear_height','diameter_by_photo']])
    (root/'05_核对/和庐视线_条件推算.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),'utf8')
if __name__=='__main__':calc()

