"""H01_01 视角重合检查。以 3D 点集拟合针孔相机，水塔和红屋面不参与求解。"""
import json,math
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]
gcp=[
# 对应点为目读近似，不是单独测量
('至善铺装心',0,14,8.2,321,191),
('至善铺装西缘',-47,14,8,270,191),('至善铺装东缘',47,14,8,369,191),
('扇区南界中点',0,-62,8,321,286),
('体育馆北馆东北',148,115,23.3,472,89),('体育馆北馆西北',98,115,23.3,423,89),
('体育馆南馆东南',148,-81,23,495,299),('体育馆南馆西南',98,-81,23,436,299),
('体育馆中馆中点',129,13,31.6,456,194),
('网球场东北',266.5,110,8,582,101),('网球场西北',173.5,110,8,490,101),
('网球场西南',173.5,36,8,502,175),('网球场东南',266.5,36,8,588,175),
('西篮球场东南',-169,24,8,140,182),('西篮球场东北',-169,120,8,148,91),
('西篮球场西南',-293,24,8,16,183),('西篮球场西北',-293,120,8,37,92),
('田径场外弧南端',225,120,8,541,95),('图文楼采光顶',0,85,45.7,321,106),
('图文楼门架西缘',-23.3,59.5,48.05,296,138),('图文楼门架东缘',23.3,59.5,48.05,347,138),
('图文楼阶前',0,47.6,8,322,158),
('萃庐内庭圆心',-222,-57,8.1,64,271),
('和庐A西南屋面',22,148,31.5,347,69),('和庐A东南屋面',144,148,31.5,467,69),
('礼堂红屋顶西南',-143,-73,26,151,278),('礼堂红屋顶东南',-105,-73,26,194,278),
('大活西北',-147,96,24.2,165,105),('大活东北',-100,96,24.2,213,105),
('礼堂门厅天窗',-124,15,22,178,185),
('一教北楼东缘',-34,-118,24.4,279,351),('二教北楼西缘',34,-118,24.4,362,347)]
test=[('塔顶中心',-96,180,31.9,214,22),('教工1西端',-65,161,29,258,42),('教工2西端',-66,192,29,258,26)]
def proj(q,points):
    x,y,z,pitch,yaw,f=q
    pitch,yaw=np.radians([pitch,yaw])
    u,v,h=points.T[0:3]-np.array([x,y,z])[:,None]
    a=u*np.cos(yaw)+v*np.sin(yaw)
    b=v*np.cos(yaw)-u*np.sin(yaw)
    d=b*np.cos(pitch)-h*np.sin(pitch)
    return np.stack([320+f*a/d,182-f*(h*np.cos(pitch)+b*np.sin(pitch))/d],axis=1)
def fit(items):
    P=np.array([a[1:] for a in items],float)
    state=np.array([0.,-130.,486.,72.,0.,540.])
    def residual(q):return (proj(q,P)-P[:,3:]).reshape(-1)
    lb=np.array([-130,-365,171,50,-12,242.])
    ub=np.array([105,17,990,90,13,1260.])
    damp=.09
    for it in range(155):
        rr=residual(state)
        J=np.stack([(residual(state+vec)-rr)/.0001 for vec in np.eye(6)*.0001],axis=1)
        step=np.linalg.solve(J.T@J+np.eye(6)*damp,J.T@rr)
        new=np.clip(state-step,lb,ub)
        if np.linalg.norm(residual(new))<np.linalg.norm(rr):
            state=new;damp=max(.000000001,damp*.53)
        else:damp=min(1e9,damp*2.7)
    x,y,z,pitch,yaw,f=state
    pp,yy=np.radians([pitch,yaw])
    eye=list(state[:3]);aim=[x-100*np.sin(yy)*np.cos(pp),y+100*np.cos(yy)*np.cos(pp),z-100*np.sin(pp)]
    lens=f*36/640
    uv=proj(state,P)
    return dict(eye=eye,aim=aim,lens=lens,params=state.tolist(),pred=uv.round(1).tolist(),error=np.round(np.linalg.norm(uv-P[:,3:],axis=1),1).tolist(),check=proj(state,np.array([a[1:] for a in test])).round(1).tolist())
if __name__=='__main__':
    out=fit(gcp);out['points']=gcp;out['independent']=test
    print('eye aim lens',np.round([*out['eye'],*out['aim'],out['lens']],3))
    print('median/error stats',np.median(out['error']),max(out['error']))
    print('check',out['check'])
    for p,uv,e in zip(gcp,out['pred'],out['error']):
        if e>6:print(p[0],p[-2:],uv,e)
    (root/'工作'/'航拍拟合.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),'utf8')
