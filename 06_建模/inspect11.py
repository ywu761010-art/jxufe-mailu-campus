"""新民广场交付前检查。只读取已经重新打开的网格和相机。
实体连接检查按网格共边或三角面相交归组。允许不同体块互相咬合。
"""
import math,bmesh
import numpy as np
from mathutils.bvhtree import BVHTree
import arc11 as L
import registration11

def connected(ob,solid):
    data=ob.data
    roots=list(range(len(data.vertices)))
    def root(i):
        while i!=roots[i]:
            roots[i]=roots[roots[i]]
            i=roots[i]
        return i
    def merge(a,b):
        x,y=root(a),root(b)
        if x!=y:roots[max(x,y)]=min(x,y)
    for e in data.edges:merge(*e.vertices)
    before=len(set(root(i)for i in range(len(roots))))
    if solid:
        b=bmesh.new()
        b.from_mesh(data)
        assert before==1 and all(v.is_manifold for v in b.verts)
        assert all(e.is_manifold and e.is_contiguous for e in b.edges)
        assert all(f.calc_area()>1e-10 for f in b.faces)
        volume=b.calc_volume(signed=True)
        assert volume>0,volume
        out=dict(顶点数=len(b.verts),面数=len(b.faces),边数=len(b.edges),连通分量=before,
            闭合且相邻面方向一致=True,体积立方米=round(volume,4),说明='仅指本模型。闭合验证不代表雕塑原件尺寸、材质或内部构造。')
        b.free()
        return 1,out
    verts=[v.co for v in data.vertices]
    polys=[p.vertices[:] for p in data.polygons]
    tree=BVHTree.FromPolygons(verts,polys)
    for i,j in tree.overlap(tree):
        if i<j:merge(polys[i][0],polys[j][0])
    pieces=len(set(root(i) for i in range(len(roots))))
    assert pieces==1,(ob.name,pieces)
    return before,{}

def perspective(sheet,ret):
    # 相比第一轮仅按塔身配准，检验旧照片里能指认的街角和檐口。
    # 仅为两轮方案比较。商业街已翻修，角楼照片年份与模型混合时相不同。
    pts=[('左角塔顶座',-27,-14.5,16.553,252,247),('右角塔顶座',-27,14.5,16.553,814,249),
         ('左角塔出檐',-22.63,-18,12.898,176,324),('右角塔出檐',-22.63,18,12.898,887,320),
         ('短弧檐左转',-19.205,-11.08,8.092,337,362),('短弧檐右转',-19.205,11.08,8.092,736,355),
         ('短弧檐左柱',-22.12,-9.38,7.083,353,382),('短弧檐右柱',-22.12,9.38,7.083,718,377),
         ('长弧檐左端',-18.8,-2.974,5.417,482,430),('长弧檐右端',-18.8,2.974,5.417,606,424)]
    rows=[];stats={}
    for f,dz,label in [(1,0,'仅塔身'),(L.FACTOR,.62,'结合街角')]:
        p=np.array(L.PIVOT)
        eye=p+(np.array([14.0897,298.5065,7.4493])-p)*f
        target=p+(np.array([-13.1791,298.4509,13.8061])-p)*f
        a=(target-eye)/np.linalg.norm(target-eye)
        u=np.cross(a,[0,0,1]);u/=np.linalg.norm(u)
        b=np.cross(u,a);errors=[]
        for title,x,y,z,px,py in pts:
            q=np.array([x-16,y+298.5,5.55+z+(dz if title.startswith('短')else 0)])-eye
            pred=[540,304]+np.array([u.dot(q),-b.dot(q)])*910.4433/a.dot(q)
            e=np.linalg.norm(pred-[px,py]);errors.append(e)
            rows.append([label,'P21_10',title,f,dz,px,py,round(pred[0],2),round(pred[1],2),round(e,2)])
        stats[label]=[round(float(np.mean(errors)),2),round(float(np.median(errors)),2),round(float(np.max(errors)),2)]
    sheet('塔身比例与弧廊.csv','方案 照片 近似特征 塔体相对首轮比例 短弧上檐抬高米 参考u 参考v 估算u 估算v 相差像素',rows)
    ret['背景街角']=dict(来源='P21_10，10 个可辨认的街角特征。按各轮阶段模型参数估算，非外业测量。',顺序='平均、中位、最大像素',轮次=stats)

def plaza(sc,cams,units,ray,ret,sheet,field=False):
    if field:
        import arc13 as layout
    else:
        layout=L
        perspective(sheet,ret)
    pl={o['生肖']:o for o in sc.objects if '生肖' in o}
    assert len(pl)==12 and set(pl)==set(L.FIGURES)
    assert all(f'Z{i:02d}' in cams for i in range(1,23))
    metric=[];span=[];seats=[]
    for i,name,x,y,ang in layout.seats():
        base=pl[name]
        c=base.matrix_world.translation
        assert len(base.children)==1
        ob=base.children[0]
        assert ob['动物']==name and base['序位估计']==i
        assert math.dist(c,(x,y,layout.Z if field else 5.825))<.0001
        assert abs(math.degrees(base.rotation_euler.z)-ang)<.0001
        co=np.empty(len(ob.data.vertices)*3,dtype='f')
        ob.data.vertices.foreach_get('co',co)
        co=co.reshape(-1,3);w,d,h=np.ptp(co,axis=0)
        foot=co[co[:,2]<.001,:]
        assert np.isfinite(co).all() and len(foot)
        top=max(v.co.z for v in base.data.vertices)
        offset=float(co[:,2].min()+ob.location.z-top)
        assert abs(offset+.002)<.0002
        mx,my=np.max(np.abs(foot[:,:2]),axis=0)
        margin=min(layout.TOP[0]/2-mx,layout.TOP[1]/2-my) if field else min(.744*L.W-mx,.686*L.D-my)
        assert margin>=-.0001,(ob.name,mx,my)
        radius=max(math.hypot(v.co.x,v.co.y) for v in base.data.vertices)
        radius=max(radius,float(np.max(np.linalg.norm(co[:,:2],axis=1))))
        for v,r in seats:
            gap=math.dist(c,v)-radius-r
            assert gap>0
            span.append(gap)
        seats.append((c.copy(),radius))
        cam=cams[base['镜号']]
        mat=cam.calc_matrix_camera(sc.view_layers[0].depsgraph,x=cam['建议宽'],y=cam['建议高'])@cam.matrix_world.inverted()
        allpoints=[]
        for mesh in (base,ob):
            coords=np.empty(3*len(mesh.data.vertices),dtype='f')
            mesh.data.vertices.foreach_get('co',coords)
            P=np.array(mat@mesh.matrix_world)
            projected=coords.reshape(-1,3)@P[:,:3].T+P[:,3]
            assert np.all(projected[:,3]>0)
            allpoints.append(projected[:,:2]/projected[:,3:])
        border=(1.-np.max(np.abs(np.vstack(allpoints))))*.5
        assert border>=.03,(name,base['镜号'],border)
        pieces,test=connected(ob,name=='蛇')
        if test:ret['盘蛇拓扑']=test
        metric.append([base['镜号'],i,name,*[round(float(k),4)for k in (x,y,ang,top,w,d,h,offset,margin)],round(float(border*100),2),pieces,1,
                       ob['证据范围'],ob['外观依据']])
    sheet('十二座检查.csv','镜号 推定序号 生肖 中心X米 中心Y米 朝向角度 座高米 像长米 像厚米 像高米 脚底相对座顶米 着地点至板边下限米 近景留边百分比 本体网格连通块数 计入相交后组数 照片范围 仍需确认',metric)
    if field:
        import inspect13
        return inspect13.audit(sc,cams,pl,ray,ret,sheet,span)
    ret['生肖排列']=dict(半径估计米=L.RADIUS,弧心估计米=list(L.CENTER),开口='西，钟楼侧',弧顶='东，商业街东段侧',方座=12,
      方座及像外接圆之间最小间距米=round(min(span),4),结论='十二尊分别接触座顶，座间无相交。除蛇为单一闭合体，其余按体块共边或相交查孤立装饰。')
    print('CHECK_ARC',len(metric),round(min(span),4),ret['盘蛇拓扑'])
    def xy(x,y,h):return L.scale((-16.+x,298.5+y,5.55+h))
    for s,a,b in [('东西',1,0),('南北',0,1)]:
        def local(x,y,z):return xy(x*a-y*b,x*b+y*a,z)
        for y,h,hit in [(0,2.074,False),(.164,2.073,False),(-.29,1.856,True),
                        (.285,1.486,False),(.298,2.42,False),(.82,1.85,True)]:
            ray(f'塔基{s}向工形孔 偏{y}/高{h}',local(-1.865,y,h),local(1.865,y,h),hit)
    for i,(a,b) in enumerate([(1,0),(0,1),(-1,0),(0,-1)]):
        def local(x,y,z):return xy(x*a-y*b,x*b+y*a,z)
        face='东南西北'[(-i)%4]
        for title,x,y,hit in [('外弧',6.371,0,True),('弧外',6.754,0,False),('接角直段',4.51,3.66,True),
                   ('方角',4.471,4.471,True),('折角外',4.873,4.873,False),('转接外侧留空',5.039,3.588,False)]:
            ray(face+'侧围墙 '+title,local(x,y,1.06),local(x,y,.665),hit)
        ray(face+'向球座',local(5.095,0,2.01),local(5.095,0,1.196),True)
        ray(face+'向表盘',local(2.364,0,10.427),local(.74,0,10.427),True)
    return registration11.setup()
