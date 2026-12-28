"""对正式网格检查石身、两面刻槽、旗台踏面、座椅分段和两段草坪踏石。"""
import math,bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from lenses18 import cases
def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    import stone18,square18,student18,parking18
    b=[q for q in sc.objects if q.get('北面文字')=='至善']
    assert len(b)==1 and b[0].get('南面文字')=='图文信息中心'
    o=b[0];m=bmesh.new();m.from_mesh(o.data)
    assert all(e.is_manifold and e.is_contiguous for e in m.edges)
    assert all(v.is_manifold for v in m.verts)
    assert all(f.calc_area()>1e-11 for f in m.faces)
    bvh=BVHTree.FromBMesh(m)
    bad=[(a,b)for a,b in bvh.overlap(bvh) if a<b]
    assert not bad,bad[:3]
    data=dict(独立石身数=1,顶点=len(m.verts),面数=len(m.faces),有向体积估算=round(m.calc_volume(signed=True),4),相交数=len(bad),闭合=True)
    f=stone18.F
    for s,label,name in ((1,'北面','至善'),(-1,'南面','图文信息中心')):
        key='pink18' if s<0 else 'ruby18'
        ids=[p for p in o.data.polygons if o.data.materials[p.material_index].name.split(' · ')[0]==key]
        assert len(ids)>92
        face=max(ids,key=lambda p:p.area)
        pos=o.matrix_world@face.center
        n=o.matrix_world.to_3x3()@face.normal
        assert s*n.y>.96
        ray(label+'刻槽外',pos+n*.147,pos+n*.0018)
        ray(label+'刻槽底',pos+n*.004,pos-n*.004,True)
        data[label]=dict(题名=name,内壁着色面数=len(ids),法向=[round(x,5) for x in n])
    ret['图书馆前铭石']=data;m.free()
    for s in (1,-1):
        for i in range(-4,5):
            ray(f'石面 {s} {i}',f.pt(i*.57,1.77*s,1.516),f.pt(i*.57,.31*s,1.516),True)
    for a in range(0,360,90):
        f=square18.Frame(0,14,7.8,a)
        for i in range(7):
            d=-5.39+2.92*(i+.5)/7
            z=.23+1.38*(i+1)/7
            ray(f'旗台踏面 {a} {i}',f.pt(0,d,z+.047),f.pt(0,d,z-.047),True)
            ray(f'旗台梯口 {a} {i}',f.pt(0,d,z+.066),f.pt(0,d,z+1.91))
    seats=[q for q in sc.objects if q.get('分层')=='树下条椅']
    assert len(seats)==len(square18.SEAT)
    locations=[]
    for i,o in enumerate(seats):
        x,y,z=o.matrix_world.translation
        d=math.hypot(x,y-14);a=math.degrees(math.atan2(y-14,x))
        assert 44.4<d<51.24 and not -125<a<-52
        locations.append([o.name,round(x,3),round(y,3),round(a,3),round(d,3)])
        ray('椅座 '+str(i),(x,y,8.64),(x,y,8.334),True)
    sheet('外圈条椅实位.csv','对象 X米 Y米 极角度 距旗心米',locations)
    for a in range(-111,-58,2):
        for r in (44.985,47.312,50.224):
            x,y=square18.loc(a,r)
            ray(f'外环开阔段 {a} {r}',(x,y,8.951),(x,y,8.198))
    for a,b in [(student18.P1,'活动中心'),(student18.P2,'图书馆')]:
        group=list(student18.units_along(a))
        for i,v in group:
            ray(f'{b}踏石 {i}',v.pt(0,.247,.102),v.pt(0,.247,.035),True)
            ray(f'{b}净空 {i}',v.pt(0,0,.12),v.pt(0,0,2.051))
            if i>0:
                u=group[i-1][1]
                x,y=(v.x+u.x)*.5,(v.y+u.y)*.5
                ray(f'{b}间草 {i}',(x,y,7.924),(x,y,7.817))
    for x in (-92.827,-90.,-87.31):
        for y in (87,90,93):ray(f'横路 {x} {y}',(x,y,8.032),(x,y,7.953))
    f=student18.F
    for dx in (-.889,0,.702):
        ray(f'服务大厅正路 {dx}',f.pt(dx,-22.148,.45),f.pt(dx,-3.791,.45))
    f=parking18.A
    for x in (-10.42,52.014,-48.56):
        for d in (-1.144,0,1.144):
            ray(f'横向开口 {x} {d}',f.pt(x+d,13.79,.358),f.pt(x+d,23.327,.357))
    for v in (13.272,14.35,15.438):
        ray(f'楼前近线 {v}',f.pt(-48.2,v,.559),f.pt(47.19,v,.559))
    for v in (21.24,22.81,24.442):
        ray(f'楼前远线 {v}',f.pt(-51.384,v,.488),f.pt(69.839,v,.488))
    for i in range(31,55):
        key='Q%d'%i
        cam=cams[key];eye=cam.matrix_world.translation;forward=-cam.matrix_world.col[2].xyz
        ray('实景镜位 '+key,eye,eye+forward*.596)
    ret['至善广场']=dict(模型条椅=len(locations),说明='椅数仅为示意。检查开阔段、人行横路、踏步和石板草缝。',实景机位=list(cases))
    return dict(cases)
