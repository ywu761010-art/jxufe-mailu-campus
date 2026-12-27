"""正对中轴的透视近似拟合。仅用本地量取的像素坐标，不改照片。
由本机 Blender 随附 Python/NumPy 运行。四未知量，针孔模型，未解畸变。
"""
import math,json,sys
import numpy as np
from pathlib import Path
root=Path(__file__).resolve().parents[1]
# 世界 (X,Y,Z) → 图片 (u,v)；原照片均未旋转。在地面视角中允许选择等效焦距。
P={
'B01':[(1080,810),[150,44,8.3,1320],[
(-23.3,59.5,48.05,376,197),(23.3,59.5,48.05,695,197),
(-23.3,59.5,8.15,378,460),(23.3,59.5,8.15,694,460),
(-14.93,60,17.94,431,404),(14.93,60,17.94,641,404),
(0,14,9.7,537,543),(-21,14,8.1,359,545),(21,14,8.1,711,545),
(0,-29.8,8.07,537,666),(0,-33.4,8.05,537,710),
(0,35.1,8,536,499),(0,47.6,8,537,481)]],
'B02':[(960,640),[33,10,-9,471],[
(-23.3,59.5,48.05,353,214),(23.3,59.5,48.05,594,214),
(-23.3,59.5,8.15,354,416),(23.3,59.5,8.15,598,416),
(0,47.6,8,474,427),(0,14,9.7,476,417),
(0,59.38,50.75,475,202),(-14.94,60,18,392,367),(14.94,60,18,561,367)]],
'B03':[(1080,810),[330,58,24,1095],[
(-24,-264,.25,252,777),(24,-264,.25,833,777),
(-24,-196,5.1,398,328),(24,-196,5.1,685,328),
(0,-168,6.51,544,253),(0,-137,5,544,199),
(0,-205,5.58,544,372),(0,-255.3,1.72,544,659),
(-31.7,-130.35,24.8,378,90),(31.7,-130.35,24.8,705,90),
(0,14,9.7,545,45),(-26,-151,5,428,228),(26,-151,5,660,228)]],
'B04':[(1080,609),[374,2.72,-2,501],[
(-13.39,-347.7,3.26,308,314),(13.39,-347.7,3.26,787,314),
(-13.39,-347.7,0,308,365),(13.39,-347.7,0,787,365),
(-19,-315,16,382,228),(19,-315,16,695,228),
(0,59.5,48.05,541,258),(0,59.5,8,541,303)]],
}
def project(cam,size,A):
    w,h=size;y,z,p,f=cam;p=math.radians(p)
    X=A[:,0];Y=A[:,1]+y;Z=A[:,2]-z
    depth=Y*math.cos(p)-Z*math.sin(p)
    return np.array([w/2+f*X/depth,h/2-f*(Y*math.sin(p)+Z*math.cos(p))/depth]).T
def solve(key):
    size,x0,raw=P[key];p=np.array(raw,float);cam=np.array(x0,float)
    lo=np.array([30.,7.,-40.,300.]);hi=np.array([550.,100.,48.,3000.])
    if key=='B02':lo[:2]=[17,9.15];hi[:2]=[58,11.8]
    if key=='B03':lo[:2]=[285,27]
    if key=='B04':lo[:2]=[368,1.7];hi[:2]=[377.,5.]
    def res(cam):return np.ravel(project(cam,size,p)-p[:,3:])
    damp=.1
    for i in range(160):
        r=res(cam)
        J=np.stack([(res(cam+row)-r)/.001 for row in np.eye(4)*.001],axis=1)
        change=np.linalg.solve(J.T@J+damp*np.eye(4),J.T@r)
        probe=np.clip(cam-change,lo,hi)
        if np.linalg.norm(res(probe))<np.linalg.norm(r):
            damp=max(1e-8,damp*.61);cam=probe
        else:damp=min(1e6,damp*4.13)
    y,z,pitch,foc=cam;dy=(100 if key!='B04' else 50)
    target=(0,dy-y,z-dy*math.tan(math.radians(pitch)))
    pixels=np.linalg.norm(res(cam).reshape(-1,2),axis=1)
    print(key,'camera',np.round([0,-y,z],2),'target',np.round(target,2),'lens',round(foc*36/size[0],2),'rms',round(np.sqrt((pixels**2).mean()),2),'max',round(max(pixels),2))
    if key=='B01':
        # 给定粗略深度，反推塔帽位置。独立于卫星图的图像视线仅作检查。
        r=math.radians(pitch);Y=178+y
        v=(405-253)/foc;Z=Y*(v*math.cos(r)-math.sin(r))/(math.cos(r)+v*math.sin(r))
        print('tower_assuming_y178',round((153-540)*(Y*math.cos(r)-Z*math.sin(r))/foc,1),round(z+Z,1),'diam',round(39*(Y*math.cos(r)-Z*math.sin(r))/foc,1))
    return {'size':size,'camera':cam.tolist(),'target':target,'lens':foc*36/size[0],'points':raw,'projections':project(cam,size,p).round(2).tolist(),'pixel_dist':pixels.round(2).tolist()}
if __name__=='__main__':
    data={k:solve(k) for k in P}
    (root/'工作'/'透视拟合.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),'utf8')

