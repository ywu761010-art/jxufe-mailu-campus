"""C11_09 与 P21_10 的正面机位。图面点手工取样，方位近似，不主张 EXIF 或尺寸。"""
from refine_camera import leastres
import numpy as np
import math
from pathlib import Path

def controls(key,clock=1.,pool=1.,taper=1.):
    if key=='Y08':
        return (500,667),[
        ('门槽左上',8.75,105.9,46.51,168,70),('门槽右上',-8.75,105.9,46.51,329,76),
        ('门槽左下',8.75,105.9,8.08,142,495),('门槽右下',-8.75,105.9,8.08,356,494),
        ('中央屋面',0,101.1,44.02,252,128),('顶栏中点',0,100.67,46.10,251,111),
        ('雨棚左角',9.44,106.62,18.01,145,385),('雨棚右角',-9.44,106.62,18.01,354,381),
        ('二层横梁中点',0,102.1,12.45,253,448),('底层台阶中心',0,104.69,8,251,504),
        ('最上排横窗中心',0,101.1,39.47,249,158),('最下排横窗中心',0,101.1,19.13,252,365)],[
        ('西塔顶层左窗',-10.647,105.97,43.37,352,106),('西塔顶层右窗',-21.252,105.97,43.37,473,109),
        ('挑棚下缘中点',0,106.62,17.27,251,391),('西塔窄窗第 3 层',-9.699,105.97,19.52,364,360)]
    def clockpt(n,x,y,z,a,b):return (n,-16+x*clock,298.5+y*clock,5.55+.9+(z-.9)*clock,a,b)
    pts=[clockpt('钟尖',0,0,17.795,543,160),clockpt('表盘中心',1.65,0,13.04,542,251),
         clockpt('拱窗中点',1.86,0,9.06,541,342),clockpt('底层正中',2.4,0,1.17,540,549)]
    for sign,lr in ((-1,'南'),(1,'北')):
        pts+=[clockpt('檐口'+lr,2.32,sign*2.32,14.98,491 if sign<0 else 595,209),
              clockpt('灰檐'+lr,2.295,sign*2.295,6.48,494 if sign<0 else 589,401),
              clockpt('塔脚'+lr,2.375,sign*2.375,1.28,485 if sign<0 else 594,548)]
        pts+=[('街角塔檐'+lr,-39,298.5+sign*14.5,18.35,234 if sign<0 else 840,317 if sign<0 else 327),
              ('街角塔顶'+lr,-43,298.5+sign*14.5,22.55,255 if sign<0 else 822,247 if sign<0 else 254),
              ('街角塔基'+lr,-39,298.5+sign*14.5,5.81,219 if sign<0 else 855,553 if sign<0 else 557)]
    return (1080,608),pts,[
        ('水池南沿',-16,298.5-6.53*pool,6.45,326,554),
        ('水池北沿',-16,298.5+6.53*pool,6.45,748,555),
        ('水池近缘',-16+6.53*pool,298.5,5.84,540,585)]
def run(key,free=False,scale=1):
    lib=key=='Y08'
    w,h=controls(key)[0]
    def proj(q,check=False):
        d,z,pitch,foc,sx=q[:5]
        p=controls(key,q[5] if free else scale)[2 if check else 1]
        x,y,Z,u,v=np.array([row[1:]for row in p]).T
        X,Y=(-x,d-y+105.9) if lib else (y-298.5,d-x-16)
        a=math.radians(pitch);cs=math.cos(a);sn=math.sin(a)
        R=Y*cs+(Z-z)*sn
        U=w*.5+sx+foc*X/R
        V=h*.5-foc*((Z-z)*cs-Y*sn)/R
        return np.stack([U-u,V-v],axis=1)
    def residuals(q):return np.r_[proj(q).ravel(),q[4]*.1]
    if lib:
        init=[38,9.4,14,540,0]
        lo=[20,8.9,3,250,-10];hi=[65,12,37,970,10]
    else:
        init=[38,7.5,11,930,0]
        lo=[22,6.9,1,410,-7];hi=[66,9.7,28,2000,7]
    q=leastres(init+([.89]if free else []),residuals,lo+([.56]if free else []),hi+([1.12]if free else []))
    d,z,pitch,foc,sx=q[:5]
    eye=[0,105.9+d,z]if lib else [d-16,298.5,z]
    aim=[0,105.9,z+math.tan(math.radians(pitch))*d] if lib else [-16,298.5,z+math.tan(math.radians(pitch))*d]
    print(key,'q',q.round(5),'eye',np.round(eye,6),'aim',np.round(aim,6),'lens',round(foc/max(w,h)*36,6),'shift_x',round(-sx/max(w,h),8))
    er=np.linalg.norm(proj(q),axis=1)
    print('MED',round(np.median(er),2),'err',er.round(1).tolist(),'hold',proj(q,True).round(1).tolist())
if __name__=='__main__':
    run('Y08')
    run('B08')
    run('B08',True)
    run('B08',False,.78)
# G34_07 的近篱约束可排除长焦机位在扇形白地上造出近似楼影的情况。
from fit_views import P,project
hedges=[('近篱西上',-1.655,-28.515,8.973,334,495),('近篱东上',1.655,-28.515,8.973,608,495),('近篱西脚',-1.655,-28.515,8.173,334,560),('近篱东脚',1.655,-28.515,8.173,609,560),('近篱北沿',0,-25.685,8.973,472,456)]
hedge_checks=[('红砖环带外缘',0,-29.94,8.05,469,639),('近篱西侧灯',-15.91,2.01,15.32,278,365),('近篱东侧灯',15.91,2.01,15.32,671,365)]
def library_south():
    size,_,pts=P['B02']
    p=np.array(pts+[row[1:] for row in hedges])
    def res(q):return (project(q[:4],size,p)+[q[4],0]-p[:,3:]).ravel()
    q=leastres([34.7,9.8,-12,494,-5.7],res,[31,9.1,-20,340,-12],[42,11.8,-2,725,0])
    print('B02 params',q)
    y,z,pitch,f,s=q
    print('eye',0,-y,z,'aim',0,100-y,z-math.tan(math.radians(pitch))*100,'lens',f/960*36,'shift',-s/960)
    print('controls',np.linalg.norm(res(q).reshape(-1,2),axis=1).round(2).tolist())
    print('checks',project(q[:4],size,np.array([r[1:] for r in hedge_checks]))+[s,0])
if __name__=='__main__':library_south()

