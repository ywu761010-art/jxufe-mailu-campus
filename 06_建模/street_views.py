"""从全部机位逆查商业街和组雕是否入画。以分散射线取样，以便选择应重出的预览。
只在检查时调整输出宽高，不保存 .blend。射线不证明完全不可见，玻璃和遮挡也会影响结果。
"""
from pathlib import Path
import bpy,sys,csv,math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
root=Path(__file__).resolve().parents[1]
east='east8' in sys.argv
out=root/('工作' if Path(bpy.data.filepath).stem.startswith('draft') else '05_核对')/('v08' if east else 'v07')
out.mkdir(exist_ok=True)
sc=bpy.context.scene
dg=bpy.context.evaluated_depsgraph_get()
cams={o['镜号']:o for o in sc.objects if o.type=='CAMERA'}
targets=[]
for o in sc.objects:
    if o.type!='MESH' or not o.visible_get() or o.hide_render:continue
    if east and 22<o.location.x<69 and 323<o.location.y<325 and any('乔木' in c.name for c in o.users_collection):
        m=o.matrix_world
        pts=[m@v.co for v in o.data.vertices]
        pts=[p for p in pts if p.y<322.63]
        targets.extend((o,'修枝',p)for p in pts[::max(1,len(pts)//85)])
    if east and o.get('编号') not in ('S7.02','S7.01'):continue
    if o.name.startswith('S7.P') or o.get('扶梯组') or o.get('编号') in ('S7.01','S7.02'):
        m=o.matrix_world
        if o.name.startswith('S7.P'):group='生肖'
        elif o.get('扶梯组'):group='扶梯'
        else:group='商街'
        step=max(1,len(o.data.vertices)//55)
        for ix in range(0,len(o.data.vertices),step):
            p=m@o.data.vertices[ix].co
            if group=='商街' and -37<p.x<26:continue
            if east and not (25.5<p.x<68 and 275.3<p.y<321.7):continue
            targets.append((o,group,p))
import numpy as np
# 对进入相机视锥的候选点，用包围盒和网格本身二次检查。先按对象缓存逆变换。
# object.ray_cast 在本地网格的包围体层级上执行。射线只在照片可见范围内发出。
colliders=[];bb=[]
for o in sc.objects:
    if o.type!='MESH' or o.hide_render or not o.visible_get():continue
    ev=o.evaluated_get(dg)
    M=ev.matrix_world
    vertices=np.array([tuple(M@Vector(pt)) for pt in ev.bound_box])
    bb.append([vertices.min(0)-.002,vertices.max(0)+.002])
    colliders.append((ev,M.inverted(),M.inverted().to_3x3()))
bb=np.asarray(bb);C=(bb[:,0]+bb[:,1])*.5;D=(bb[:,1]-bb[:,0])*.5
def check(p,eye):
    # 从目标向眼点反查。略过起点 4 cm，防止命中所取样的面本身。
    ray=eye-p;length=ray.length
    if length<.07:return False
    v=ray.normalized()
    inv=1./np.where(np.abs(np.array(v))<1e-9,1e-9,np.array(v))
    ctr=(C-np.array(p))*inv
    dif=D*np.abs(inv)
    tmin=(ctr-dif).max(1).clip(.04,length)
    tmax=(ctr+dif).min(1).clip(.04,length)
    ok=np.nonzero(tmin<tmax)[0]
    for idx in ok[np.argsort(tmin[ok])]:
        o,invM,rot=colliders[idx]
        d=rot@v
        yes,loc,n,face=o.ray_cast(invM@(p+.04*v),d.normalized(),distance=(length-.04)*d.length)
        if yes:return False
    return True
ids=[]
groups={name:[p for o,g,p in targets if g==name]for name in (('商街','修枝') if east else ('商街','生肖','扶梯'))}
points={k:np.array([tuple(v.to_4d())for v in vs])for k,vs in groups.items()}
for k,cam in sorted(cams.items()):
    eye=cam.matrix_world.translation;ortho=cam.data.type=='ORTHO'
    if ortho:away=cam.matrix_world.to_quaternion()@Vector((0,0,1))
    matrix=np.array(cam.calc_matrix_camera(dg,x=cam['建议宽'],y=cam['建议高'])@cam.matrix_world.inverted())
    seen=[]
    for key,pts in points.items():
        clip=pts@matrix.T
        inside=np.flatnonzero((np.abs(clip[:,:3])<=clip[:,3:]).all(1))
        # 每类最多均匀取 72 条，命中 8 条即认为需要出图。
        if len(inside)>72:inside=inside[np.linspace(0,len(inside)-1,72,dtype=int)]
        count=0
        for ix in inside:
            p=groups[key][ix]
            if check(p,p+away*2000 if ortho else eye):count+=1
            if count>=8:break
        seen.append(count)
    ids.append((k,cam.name.split(' · ',1)[1],*seen))
    if len(ids)%15==0:print('STREET',k,len(ids),flush=True)
report=('东段机位取样_'+('v07' if ' · 07 ' in sc.name else 'v08')+'.csv') if east else '商街机位取样.csv'
with (out/report).open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['机位','名称','东段取样命中','修枝取样命中'] if east else ['机位','名称','商街取样命中','组雕取样命中','扶梯取样命中']);w.writerows(ids)
print('AUDIT street views',' '.join(q[0]for q in ids if sum(q[2:])),flush=True)

