"""在重开的工程里从正前方多点回看每块底板。用于检查模型自身的遮挡，不能证明现实店铺位置。"""
from pathlib import Path
import bpy,csv,sys,math,collections,json
from mathutils import Vector
base=Path(__file__).resolve().parents[1]
scene=bpy.context.scene
assert scene.name.startswith('麦庐园 · 09')
deps=bpy.context.evaluated_depsgraph_get()
arg=sys.argv[sys.argv.index('--')+1:]
folder=base/('工作' if 'draft' in arg else '05_核对/v09')
with (folder/'店招定位.csv').open(encoding='utf-8-sig',newline='')as f:signs=list(csv.DictReader(f))
def test(s):
    c=Vector([float(s['中心'+k])for k in 'XYZ'])
    w,h=float(s['牌宽']),float(s['牌高'])
    theta=math.radians(float(s['朝向角']))
    x=Vector((math.cos(theta),math.sin(theta),0));z=Vector((0,0,1))
    front=x.cross(z)
    def cast(r):
        block=collections.Counter();samples=[]
        for j in range(3):
            for i in range(11):
                p=c+x*(i-5)*w*.089+z*(j-1)*h*.337
                hit,pos,normal,face,obj,mtx=scene.ray_cast(deps,p+front*r,-front,distance=r+.35)
                gap=round((pos-p).dot(front),3) if hit else -r
                if -.112<=gap<=.286:continue
                blocker=obj.name if hit else '未命中'
                block[blocker]+=1
                samples.append([i,j,gap,blocker])
        return dict(通过点=33-len(samples),前方物体=dict(block),差异点=samples)
    return {'牌号':s['牌号'],'正面近看':cast(1.0),'街上正对':cast(5.05)}
result=[test(s)for s in signs]
assert len(result)==84
for s in result:
    a,b=s['正面近看'],s['街上正对']
    if min(a['通过点'],b['通过点'])<33:print('OCCLUSION',s['牌号'],a['通过点'],b['通过点'],list(b['前方物体'])[:2],list(a['前方物体'])[:2],flush=True)
report={'说明':'在各牌面中心前方 1.00 m 及 5.05 m 正投影检查 11×3 个点。容许字厚、边框及遮挡深度 -0.112 至 +0.286 m。射线与玻璃等透明表面也相交，结果仅用于发现模型遮挡。各检查点不代表行人可达性或实测位置。','每牌每距采样':33,'牌数':len(result),'分牌':result}
dest=folder/'牌面遮挡检查.json' if 'release'in arg else base/'工作/实地9/牌面视线试验.json'
dest.write_text(json.dumps(report,ensure_ascii=False,indent=1),'utf8')
print('AUDIT SIGN_VIS',len(result),sum(r['正面近看']['通过点']for r in result),sum(r['街上正对']['通过点']for r in result))
