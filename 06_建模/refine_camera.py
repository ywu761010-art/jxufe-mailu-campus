"""v05 重投影的多假设对照。采用 Blender 随附 NumPy。塔顶视线并非独立于已用照片。"""
import numpy as np, math,json
from pathlib import Path
from fit_views import P,project
root=Path(__file__).resolve().parents[1]
# P21_18 内外圈辨认。深色内缘为石材带外沿，外缘为黄砖收口。
p=np.array(P['B01'][-1]+[(-96,180,41.45,153,250)],float)
p[9,1],p[10,1]=-19.48,-29.94
def leastres(q,func,lo,hi):
    q=np.array(q,float);damp=.03
    for i in range(125):
        r=func(q)
        A=np.stack([(func(q+rr)-r)/.0001 for rr in np.eye(len(q))*.0001],axis=1)
        delta=np.linalg.solve(A.T@A+damp*np.eye(len(q)),A.T@r)
        probe=np.clip(q-delta,lo,hi)
        if np.linalg.norm(func(probe))<np.linalg.norm(r):q=probe;damp=max(.00000005,damp*.47)
        else:damp=min(1e7,damp*4)
    return q
def calc(w):
    def proj(q):return project(q[:4],(1080,810),p)+[q[4],0]
    def errors(q):return proj(q)-p[:,3:]
    def res(q):
        e=errors(q);e[-1]*=w
        return np.r_[e.ravel(),q[4]*.27]
    q=leastres([145,44,8,1260,-3],res,[30,25,-10,500,-8],[270,85,30,2500,8])
    er=np.linalg.norm(errors(q),axis=1)
    y,z,pitch,foc,sx=q
    report=dict(w=w,eye=[0,-y,z],aim=[0,100-y,z-math.tan(math.radians(pitch))*100],focal=foc/30,shift=-sx/1080,params=q.tolist(),rms=math.sqrt(np.mean(er[:-1]**2)),median=np.median(er[:-1]),tip=er[-1],proj=proj(q).round(2).tolist())
    print('B01',w,'params',q.round(2),'n=13 rms,median,tower',np.round([report[k] for k in ['rms','median','tip']],2))
    return report
# 为免把未知的广角畸变全部归到近景透视，试用 105 m 以上航高的相机近似。只规定场景拍摄机位，不推断真实航高。
# 板块俯拍，估计近垂直镜头或正交图的平面变换。未知后期旋转与畸变。
aerial=[('旗台中心',0,14,8.8,169,204),('西侧圆心放射端',-21,14,8.02,88,332),('内圈正南',0,-7,8.02,301,280),('内圈正东',21,14,8.02,245,73)]
flower=[]
for i,cs in enumerate([[(508,519),(558,453),(596,380)],[(604,606),(665,523),(714,428)]]):
    for j,(u,v) in enumerate(cs):
        a=math.radians(260.5+9.5*j);r=58.1+i*14.65
        flower.append(('扇面花圃'+str(i*3+j+1),r*math.cos(a),14+r*math.sin(a),9,u,v))
def planfit():
    obs=np.array([v[1:]for v in aerial+flower])
    def proj(q):
        x,y,h,D,ang,f=q
        a=math.radians(ang);b=math.atan2(D,h)
        u,v,z=obs[:,:3].T;u=u-x;v=v-y-D;z=z-8-h
        depth=-v*math.sin(b)-z*math.cos(b)
        A=u*f/depth;B=(v*math.cos(b)-z*math.sin(b))*f/depth
        return np.stack([540+A*math.cos(a)+B*math.sin(a),405+A*math.sin(a)-B*math.cos(a)],axis=1)
    def res(q):return (proj(q)-obs[:,3:]).ravel()
    q=leastres([1,-39,122,29,-59,966],res,[-10,-49,105,-80,-67,405],[10,-30,400,125,-50,3200])
    er=np.linalg.norm(res(q).reshape(-1,2),axis=1)
    print('Y05',q.round(2),er.round(2))
    x,y,h,D,yaw,f=q
    return dict(eye=[x,y+D,h+8],aim=[x,y,8],params=q.tolist(),lens=f/30,proj=proj(q).round(2).tolist(),errors=er.round(2).tolist())
if __name__=='__main__':
    out=dict(B01=[calc(w)for w in [0,.5,1,1.5,2,3]],Y05=planfit())
    (root/'工作/复核相机.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),'utf8')

