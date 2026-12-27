"""使用同一组相机重新拍摄 v08 原件，供读字及建筑差异核对。不写回 Blender。"""
import bpy,sys,runpy
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
sc=bpy.context.scene
assert sc.name.startswith('麦庐园 · 08') or sc.name.startswith('麦庐园 · 09')
argv=sys.argv
sys.argv=[argv[0],'--','9']
from scene import camera as add_cam
from mathutils import Vector
cams={o.get('镜号'):o for o in sc.objects if o.type=='CAMERA'}
def camera(k,label,eye,target,**kw):
    if k not in cams:
        cams[k]=add_cam(k,label,eye,target,**kw);return cams[k]
    o=cams[k];o.location=eye;o.rotation_euler=(Vector(target)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    if 'ortho' in kw:o.data.type='ORTHO';o.data.ortho_scale=kw['ortho']
    if 'lens' in kw:o.data.type='PERSP';o.data.lens=kw['lens']
    if 'size' in kw:o['建议宽'],o['建议高']=kw['size']
    return o
import detail9
detail9.cameras9(camera,cams)
sys.argv=argv
bpy.context.view_layer.update()
runpy.run_path(str(base/'render.py'),run_name='__main__')
