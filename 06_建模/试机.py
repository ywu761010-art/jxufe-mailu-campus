"""只在已打开草模的临时内存更改视角，不写回模型。"""
from pathlib import Path
import bpy,sys,runpy
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
sc=bpy.context.scene
cams={o['镜号']:o for o in sc.objects if o.type=='CAMERA' and '镜号' in o}
def reuse(k,n,eye,aim,lens=48,**kw):
    from mathutils import Vector
    if k not in cams:
        o=cams['B01'].copy();o.data=cams['B01'].data.copy();o.name=k+' · '+n;sc.collection.objects.link(o)
        o['镜号']=k;o['建议宽'],o['建议高']=kw['size'];o.data.shift_x=o.data.shift_y=0;cams[k]=o
    o=cams[k]
    o.location=eye;o.rotation_euler=(Vector(aim)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    o.data.lens=lens;o.data.type='PERSP'
    return o
if not any(o.name.startswith('AREA · 群庐') for o in sc.objects):
    argv=sys.argv
    sys.argv=[argv[0],'--','5']
    import eastcourt
    eastcourt.court_sky()
    sys.argv=argv
from views5 import supplement
supplement(reuse,cams)
runpy.run_path(str(base/'render.py'),run_name='__main__')

