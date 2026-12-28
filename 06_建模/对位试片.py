"""只在内存中装入指定批次的新相机，用已保存的早期模型拍同机位对照，不回写工程。"""
from pathlib import Path
import sys,bpy,runpy
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder))
k=sys.argv.index('--')+1
seq=sys.argv[:];stage=int(sys.argv[k])
sys.argv=seq[:k]+[str(stage)]
import scene
import lenses10
bykey={o['镜号']:o for o in bpy.context.scene.objects if o.type=='CAMERA' and '镜号' in o}
def shoot(key,*a,**kw):
    old=bykey.get(key)
    if old:
        if bpy.context.scene.camera==old:raise RuntimeError('请另选场景默认镜头')
        bpy.data.objects.remove(old,do_unlink=True)
    return scene.camera(key,*a,**kw)
lenses10.add(shoot)
sys.argv=seq[:k]+seq[k+1:]
runpy.run_path(str(folder/'render.py'),run_name='__main__')
