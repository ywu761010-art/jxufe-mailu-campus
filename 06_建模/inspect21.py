"""v21 打开已存盘文件，查实际空腔、柱脚、屋脊与北区两个端点。"""
from math import dist
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from datum21 import *
from lenses21 import cases
def eaveline(sc,cams,sheet,ret):
    obs={
     'B45':([(1194,448),(1254,435),(1314,423),(1350,417)],[(1201,465),(1324,448)]),
     'B46':([(837,401),(912,388),(1050,359),(1264,316),(1363,295),(1408,287)],[(874,419),(959,405),(1024,392),(1281,345),(1388,322)])
    }
    import statistics
    rows=[];a=[];b=[]
    r=sc.render;r.resolution_percentage=100
    for key,(roof,gl)in obs.items():
        c=cams[key];r.resolution_x=c['建议宽'];r.resolution_y=c['建议高']
        for pts,title,level in [(roof,'白框顶',TOP),(gl,'玻璃带上沿',ROOF)]:
            uv=[]
            for y in (23.15,-22.90):
                q=world_to_camera_view(sc,c,Vector(world(-34.396,y,level)))
                uv.append((q.x*1440,(1.-q.y)*1080))
            (x0,y0),(x1,y1)=uv
            for i,(u,v) in enumerate(pts):
                f=(u-x0)/(x1-x0)
                e=y0+f*(y1-y0)
                mode='留看' if i==len(pts)-1 else '联算'
                if not 0<=f<=1:mode='超出直段，弧角另查'
                else:
                    a.append(abs(e-v))
                    if mode=='留看':b.append(abs(e-v))
                rows.append((key,cases[key][0],title,u,v,round(e,2),round(e-v,2),mode))
    sheet('西面檐线.csv','镜号 现场编号 特征 参考横坐标 参考纵坐标 投影纵坐标 垂直差像素 用途',rows)
    ret['玻璃上沿']=dict(说明='1440×1080 照片与已存机位。在给定横坐标处比较西立面直段所在直线高度，不检验遮挡，照片手读误差未扣。',样本总数=len(rows),直段数=len(a),直段中位像素=round(statistics.median(a),2),最大像素=round(max(a),2),留看数=len(b),留看差=[round(v,2)for v in b])
def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    base=len(tests)
    assert len(cams)==(625 if 'K21' in cams else 609) and len(set(cams))==len(cams)
    assert all(k in cams for k in (set(cases)|{f'I{i}'for i in range(21,35)}))
    assert len([o for o in sc.objects if o.name.startswith('N4.01 │') and o.type=='MESH'])>=15
    def test(name,p,q,want=False):
        ray(name,world(*p),world(*q),want)
    samples=[]
    for part,(a,b,n,bottom)in enumerate(((23.15,-10.50,18,0),(-10.5,-22.90,7,2))):
        for j in range(n):
            i=part*18+j+1
            yc=a+(b-a)*(j+.5)/n
            yp=a+(b-a)*j/n
            # 从外向内穿过白框，检查上下横梁、玻璃和实际净空。
            for zz in (ROOF+.417,(ROOF+TOP)*.5,TOP-.412):
                test(f'顶框留白{i} {zz}',(-34.91,yc,zz),(-33.453,yc,zz))
            for zz in (.61,1.752):
                test(f'顶框立梃{i} {zz}',(-34.914,yp,ROOF+zz),(-33.865,yp,ROOF+zz),True)
            test(f'顶框横梁{i}',(-34.91,yc,TOP-.081),(-33.845,yc,TOP-.081),True)
            for z in range(bottom,6):
                height=LEVELS[z]+1.667
                test(f'西幕墙{i} 第{z+1}层',(-34.626,yc,height),(-34.012,yc,height),True)
            samples.append((i,round(yp,3),round(yc,3),n,round(abs(a-b)/n,3),6-bottom))
    sheet('西面框格.csv','模型列号 立梃局部Y 开口中心局部Y 分区开间数 模型节距米 幕墙层数',samples)
    for k,x in enumerate((-29.093,-21.58,-14.11,-6.51,.895,8.311,15.711)):
        test(f'悬挑柱{k}',(x,-26.317,3.716),(x,-25.14,3.716),True)
    for i,x in enumerate((-21.16,-13.1,2.226,8.,14.812)):
        test(f'檐下间隔{i}',(x,-27.565,2.101),(x,-26.743,2.101))
    for i in range(3):
        y=-30.601+1.353*(i+.5)/3;z=.161+.118*(i+1)
        test(f'南面入口踏面{i}',(7.93,y,z+.064),(7.93,y,z-.074),True)
        test(f'南面入口净高{i}',(7.93,y,z+.054),(7.93,y,z+2.081))
    for i,x in enumerate((-10.221,10.221)):
        test(f'顶面凹院{i}',(x,2,TOP+1),(x,2,14.612))
        test(f'凹院底板{i}',(x,2,14.61),(x,2,13.99),True)
    # 食堂空出的旧弧线不应还留有旧墙。三食堂右侧23级在 inspect16 中逐级核。
    for i in range(5):
        a=204.806+i*1.117
        ray('食堂西端旧点 '+str(i),(*dining(a,50.713),14.382),(*dining(a,49.716),14.382))
    for i in range(12):
        a=mapped(208.298+4.391*(i+.5))
        ray('食堂西端新窗 '+str(i),(*dining(a,50.901),14.686),(*dining(a,50.32),14.686),True)
    ret['实训楼与食堂西端']=dict(镜号=list(cases),实训楼地面中心=[X,Y,5.55],檐口估计米=ROOF,上缘估计米=TOP,
        食堂西端圆心角变化度=ADD,西端模型移动米=round(dist(dining(203.931),dining(START)),3),
        探测数=len(tests)-base,备注='上方透空和分层是几何自检。实际高度、角度、位置和楼体归属不能由自检确认。')
    from inspect15 import frame
    rows=[];counter=len(tests)
    # 用每条路中线的法线与共厅轴线手算出的路缘距离，独立于前坪排砖循环。
    for name,x,y,s,d,road in (('N4.05',218.5,473.4,-1,17.8637,'R47'),('N4.05',218.5,473.4,1,28.1299,'R44'),
                              ('N4.09',209.5,423.4,-1,18.4915,'R49'),('N4.09',209.5,423.4,1,28.6319,'R47')):
        f=frame(x,y,5.55,-9)
        for j in range(8):
            r=10.719+(d-10.786)*j/7
            for w in (-1.55,.017,1.55):
                k=f'{name} 至 {road} · {j+1} · {w}'
                ray(k+'铺装',f(w,s*r,.264),f(w,s*r,.085),True)
                ground=tests[k+'铺装']
                ray(k+'通行',f(w,s*r,.279),f(w,s*r,2.24))
                rows.append((name,road,round(r,3),w,ground['相交物'],ground['结果'],tests[k+'通行']['结果']))
    sheet('共厅前坪.csv','门厅 道路 轴距米 横移米 模型表面 铺地 上方',rows)
    ret['新宿舍前坪']=dict(探测数=len(tests)-counter,位置数=len(rows),说明='共厅四口分别取八个断面各三点。只检验模型的铺面和正上方，门向与路幅未实测。')
    from math import radians
    t=frame(55.,633.,5.55,-9.)
    f=frame(*t(10.63,34.62,0),171)
    counter=len(tests)
    for i,x in enumerate((-37.684,-49.419,-55.531)):
        ray(f'三教北面车身{i}',f(x,-15.54,2.21),f(x,-15.54,.423),True)
        for dx in (-1.395,1.355):
            for dy in (-.771,.771):
                k=f'三教北面车位{i} {dx} {dy}'
                ray(k,f(x+dx,-15.54+dy,.177),f(x+dx,-15.54+dy,.146),True)
                if tests[k]['相交物'] and not tests[k]['相交物'].startswith('N1.01'):
                    tests[k]['结果']='需查'
    for y in (-10.991,-11.628,-12.157):
        ray(f'三教北面沿树池通行 {y}',f(-27.481,y,1.019),f(-58.948,y,1.019))
    for i,x in enumerate((-29.14,-36.96,-47.82,-52.08)):
        ray(f'三教北面树池树干 {i}',f(x,-13.799,.927),f(x,-12.477,.927),True)
    ret['三教路侧']=dict(线段数=len(tests)-counter,说明='抽查三辆尺度车的正下方铺面、树干和邻近通行净空。三辆仅作示意。')
    eaveline(sc,cams,sheet,ret)
    return cases
