"""照片和模型的稀疏对应点。只拟合取景（视点、水平朝向、俯仰与焦距），不做非刚性图像变形。
照片为公开的非测量图，像素点人工读取。拟合点与未参与拟合的核查点分列。无相机畸变参数，误差不能换算为测量精度。
"""
from pathlib import Path
import math,csv,json
from statistics import mean,median
from math import radians,degrees,sin,cos,atan,pi,sqrt,hypot
root=Path(__file__).resolve().parent.parent
def measures(hh=11.643,west=14.27,canopy=10.56):
    sy=.892;cy=-192.36
    db={}
    def lens(k,id,w,h,start,limit):
        db[k]=dict(photo=id,size=[w,h],start=start,sigma=limit,marks=[])
        def mark(name,uv,xyz,weight=1):
            db[k]['marks'].append([name,uv,xyz,weight])
        return mark
    # 南楼一侧为左。上沿与主石框可见，底部被车辆遮挡，门槛不作量取依据。
    m=lens('H12','P20_14',640,362,[-248.45,-191.72,6.79,91.4,14.64,22.14],[6.95,2.41,.295,8.3,10.8,5.12])
    for s,n,u,px,rx,q in [(-1,'南',204,185,225,243),(1,'北',440,456,416,245)]:
        m(n+'侧门厅顶角',(u,155),(-275.43,cy+9.522*s*sy,4.8+hh))
        m(n+'侧檐端',(px,q),(-274.099,cy+10.23*sy*s,10.412),.87)
        m(n+'侧门框上角',(rx,279),(-276.04,cy+7.083*s*sy,8.324),0)
    m('中柱与檐板',(320,243),(-275.65,cy,10.448))
    m('后楼北檐',(579,154),(-284.92,-170.352,4.8+west),0)
    m('后楼第三层下沿交角',(582,200),(-285.24,-170.352,4.8+west*2/3),0)
    m('门厅窗顶中柱',(320,185),(-275.84,cy,4.8+9.831),0)
    # 站在跑道里看向台上。W91_07 的席区和临时背景板不可用于丈量。
    m=lens('W02','W91_07',640,253,[256.9,210,9.47,90,2.21,58.7],[19,2.82,.71,3.05,5.12,14])
    for s,n,u,v in [(-1,'南',82,137),(1,'北',561,509)]:
        m(n+'侧檐角',(u,10),(179.08,210+17.486*s,7.8+canopy))
        m(n+'外柱轴心',(162 if s<0 else 484,98),(173.22,210+12.15*s,11.066),.46)
        m(n+'梯上端',(202 if s<0 else 435,116.5),(177.42,210+8.65*s,11.066),.74)
        m(n+'檐底外端',(u,20),(179.08,210+17.486*s,7.8+canopy-.759),0)
        m(n+'内柱台面',(269 if s<0 else 375,100),(173.22,210+4.05*s,11.066),0)
    m('台口中心',(320,116),(177.435,210,11.066))
    m('平台南侧台基',(174,154),(175.91,199,8.006),0)
    # 从钟楼向西。玻璃扶手的前端与梯顶是两个不同深度的截面。
    m=lens('S09','P24_16',700,467,[-81.91,298.478,7.18,90,9.1,17.1],[1.13,.22,.303,2.5,7.5,4.8])
    for s,n in [(-1,'左'),(1,'右')]:
        m(n+'外扶手高端',(305 if s<0 else 396,138),(-93.18,298.47+1.579*s,11.05),1)
        m(n+'内扶手低端',(314 if s<0 else 389,245),(-84.519,298.47+.2*s,6.84))
        m(n+'下端外脚',(38 if s<0 else 664,447),(-84.44,298.47+1.638*s,5.91))
        m(n+'上口踏面',(308 if s<0 else 395,165),(-92.961,298.47+1.489*s,10.08),0)
        m(n+'下口踏面',(164 if s<0 else 537,399),(-85.481,298.47+1.49*s,5.88),0)
    # 二楼相邻招牌边线，字的形状不参与拟合。首层牌面位于挑檐下，深度不同。
    m=lens('S02','P24_29',700,467,[-127.5,302.26,11.61,180,-8.35,13.71],[1.25,.101,.127,1.39,5.2,2.84])
    for name,x,u,weight in [('邻里左',-116.41,51,.75),('邻里右',-120.8,173,.88),('顺丰左',-127.48,352,1),('顺丰右',-133.55,517,.8),('圆通右',-137.74,628,0)]:
        m(name+'上',(u,132),(x,292.751,14.074),weight)
        m(name+'下',(u,160),(x,292.751,13.094),0)
    m('天猫右上',(554,258),(-133.658,294.503,9.8835),1)
    m('天猫右下',(553,281),(-133.658,294.503,8.9045),0)
    m('天猫至果然间地面',(563,358),(-133.658,292.86,5.841),.76)
    m('顺丰近侧栏脚',(416,246),(-127.844,294.412,10.082),0)
    m=lens('M14','P21_07',1080,810,[0,-299,62,0,-34.48,25.42],[2.95,15.4,10.6,2.95,8.2,4.76])
    for i,(letter,v) in enumerate(zip('信敏廉毅',(375,447,544,662))):
        yy=-205-i*16.77
        m(letter+'字冠中心',(546,v),(0,yy,(yy+264)*4.8/68+1.041),1 if i in(0,3)else 0)
    for s,n in [(-1,'西'),(1,'东')]:
        m(n+'台阶顶端外缘',(420 if s<0 else 670,332),(20.03*s,-196,5.12),.7)
        m(n+'台阶底端外缘',(285 if s<0 else 816,775),(20.03*s,-264,.35),.84)
        m(n+'侧中间平台',(380 if s<0 else 711,473),(20.03*s,-230,2.85),0)
    m('同心圆纹中心',(543,201),(0,-151,5.05),.92)
    m('一教北楼东端屋角',(383,89),(-33.708,-132.08,25.12),0)
    # 闭幕式照片未挂满整块背景板，可以独立比对棚下的三跨及下方的白色挑檐。
    m=lens('W10','W81_07',640,286,[196.3,209.3,9.58,89.,6.29,25.85],[5.6,2.76,.197,6.4,4.3,7.46])
    for y,px in zip((-12.15,-4.05,4.05,12.15),(86,254,422,591)):
        m('柱与梁交接 '+str(y),(px,77),(173.014,210+y,16.744))
    for s,name,px in [(-1,'南',141),(1,'北',552)]:
        m(name+'挑边',(px,166.5),(177.48,210+s*8.65,11.066))
        m(name+'侧挑边底角',(px,186.5),(177.48,210+s*8.65,10.49),0)
        m(name+'侧前栏顶',(px,145),(177.3,210+s*8.6,12.105),0)
    # 场地内看平台与背景的和庐。人物和临时横幅不取点。
    m=lens('W09','N93_01',640,470,[224,180,9.37,66.1,-4.5,25.83],[12.2,9.15,.53,9.,6.77,6.5])
    m('南面前檐',(266,70),(179.08,192.51,18.36))
    m('北面前檐',(539,105),(179.08,227.49,18.36))
    m('南面后檐',(224,101),(166.92,192.51,18.36),.79)
    m('南梯上端',(356,165),(177.46,201.35,11.066))
    m('北梯上端',(471,167),(177.46,218.65,11.066))
    m('南梯下端',(314,192),(177.46,196.05,8.006),0)
    m('北梯下端',(496,191),(177.46,223.95,8.006),0)
    m('南柱台面',(283,157),(173.01,197.85,11.066),.57)
    m('北柱台面',(470,162),(173.01,222.15,11.066),.57)
    m('和庐 B 端架南缘',(160,9),(146.77,193.872,32.53),0)
    m('和庐 C 端架南缘',(398,54),(146.77,239.872,32.53),0)
    m('南门过梁',(261,171),(174.23,194.79,10.51),0)
    # 终点附近向和庐看。眼点约束在模型直道以东、球场角旗以西。画面上方有裁切，只在可辨位置做人工标点。
    m=lens('W11','P21_23',1080,720,[190.2,255,9.274,120.1,-5.02,23.64],[.735,18.6,.514,15.42,7.44,8.23])
    m('B 南挑架外缘',(115,140),(146.77,193.87,32.53))
    m('B 北挑架外缘',(247,103),(146.77,212.31,32.53))
    m('B 北挑架内缘',(300,124),(139.51,212.31,32.53),.76)
    m('C 南挑架外缘',(533,33),(146.77,239.87,32.53))
    m('C 端墙北角',(795,53),(144.33,258.01,29.15))
    m('C 北侧上窗中心',(760,115),(144.26,253.52,27.73))
    m('C 连廊顶梁',(531,107),(141.15,239.6,30.35),0)
    m('B 端墙北角',(241,169),(144.33,212.01,29.15),0)
    m('B 北侧上窗中心',(220,204),(144.26,207.52,27.73),0)
    m('C 中部上窗中心',(659,134),(144.26,249.447,27.73),0)
    m('C 北侧次窗中心',(765,168),(144.26,253.52,24.68),0)
    return db
def uv(row,a,p):
    x,y,z,ang,tilt,lens=a;w,h=row['size']
    theta,b=map(radians,(ang,tilt));dx,dy,dz=(p[0]-x,p[1]-y,p[2]-z)
    side=cos(theta)*dx+sin(theta)*dy
    ahead=-sin(theta)*dx+cos(theta)*dy
    depth=cos(b)*ahead+sin(b)*dz;up=-sin(b)*ahead+cos(b)*dz
    focal=w*lens/36
    return (.5*w+focal*side/depth,.5*h-focal*up/depth)
def lens_error(row,a):
    out=[]
    for n,obs,p,t in row['marks']:
        if not t:continue
        calc=uv(row,a,p)
        for u,v in zip(calc,obs):out.append(t*(u-v)*640/row['size'][0])
    for v,w,z in zip(a,row['start'],row['sigma']):out.append(4.9*(v-w)/z)
    return out
def solution(M):
    n=len(M)
    for j in range(n):
        k=max(range(j,n),key=lambda i:abs(M[i][j]));M[j],M[k]=M[k],M[j]
        M[j]=[v/M[j][j] for v in M[j]]
        for i in range(n):
            if j!=i:M[i]=[x-M[i][j]*y for x,y in zip(M[i],M[j])]
    return [v[-1]for v in M]
def fit(row):
    a=row['start'][:];n=len(a);rate=.02
    for _ in range(160):
        e=lens_error(row,a);columns=[]
        for j in range(n):
            b=a[:];b[j]+=.00001
            columns.append([(v-q)*1e5 for v,q in zip(lens_error(row,b),e)])
        dot=lambda u,v:sum(i*j for i,j in zip(u,v))
        mat=[[dot(x,y)*(1+rate if i==j else 1)for i,x in enumerate(columns)]+[-dot(y,e)]for j,y in enumerate(columns)]
        inc=solution(mat)
        if max(map(abs,inc))<.00000005:break
        b=[v+dx for v,dx in zip(a,inc)]
        p=lens_error(row,b)
        if dot(p,p)<dot(e,e) and b[5]>2:
            a=b;rate=max(.000001,rate*.33)
        else:rate*=2
    return a
def compare(row,a):
    for name,obs,p,wt in row['marks']:
        u,v=uv(row,a,p)
        yield name,'拟合'if wt else'核查',*obs,round(u,2),round(v,2),round(hypot(u-obs[0],v-obs[1]),2)

def install(cams):
    """投影轴采用世界东、北、上，角度绕 Z，仰角为正。与 Blender 横画幅 36 mm 对应。"""
    for k,row in measures().items():
        o=cams[k];x,y,z,az,pitch,fl=fit(row)
        o.location=(x,y,z);o.rotation_euler=(pi/2+radians(pitch),0,radians(az))
        o.data.lens=fl;o.data.shift_x=0;o.data.shift_y=0
        w,h=row['size']
        scale=2 if w>780 else 4 if w==640 else 3
        o['建议宽']=w*scale;o['建议高']=h*scale
        o['取景限制']='参考图 '+row['photo']+' 的近似取景。按稀疏点拟合，残差见 05_核对/v09/照片对位点.csv。'
        if k=='S02':o.data.clip_start=1.15
        if k=='S09':o.data.clip_start=.086
def verify(dest,scene):
    from mathutils import Vector
    from bpy_extras.object_utils import world_to_camera_view
    cams={o.get('镜号'):o for o in scene.objects if o.type=='CAMERA'}
    rows=[];summary={}
    old=(scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage)
    try:
        for k,r in measures().items():
            cam=cams[k]
            w,h=r['size'];x,y,z,az,pitch,f=fit(r)
            assert math.dist(cam.matrix_world.translation,(x,y,z))<.002 and abs(cam.data.lens-f)<.005
            scene.render.resolution_x=w;scene.render.resolution_y=h;scene.render.resolution_percentage=100
            acc=[]
            for (name,coord,p,weight),(_,how,m,n,pu,pv,d) in zip(r['marks'],compare(r,[x,y,z,az,pitch,f])):
                pt=world_to_camera_view(scene,cam,Vector(p));u=round(w*pt.x,2);v=round(h*(1-pt.y),2)
                assert pt.z>cam.data.clip_start and hypot(u-pu,v-pv)<.052,(k,name,u,v,pu,pv)
                delta=round(hypot(u-m,v-n),2)
                rows.append(dict(镜号=k,原图=r['photo'],点位=name,用途=how,权重=weight,原图宽=w,原图高=h,模型X米=p[0],模型Y米=p[1],模型Z米=p[2],
                                 原图u=m,原图v=n,投影u=u,投影v=v,横差px=round(u-m,2),纵差px=round(v-n,2),距离px=delta))
                if not weight:acc.append(delta)
            summary[k]=dict(原图=r['photo'],图幅=[w,h],拟合点=len(r['marks'])-len(acc),核查点=len(acc),核查点平均差px=round(mean(acc),2),
                    核查点中位差px=round(median(acc),2),最大核查差px=max(acc),核查均差占图宽百分数=round(mean(acc)*100/w,2),模型机位=[round(t,4) for t in (x,y,z)],焦距mm=round(f,4))
    finally:scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage=old
    with (dest/'照片对位点.csv').open('w',newline='',encoding='utf-8-sig')as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (dest/'照片对位汇总.json').write_text(json.dumps(dict(说明='取景为相机近似解。核查点权重为零，未参与这次相机求解。部分几何也参看了同一照片，不能据此当作独立测量或三维误差。H12 取 P20_14 自零起算第 68 帧。',按镜头=summary),ensure_ascii=False,indent=2)+'\n','utf8')
    return len(rows),len(summary)
