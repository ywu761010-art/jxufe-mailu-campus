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
if stage==10:lenses10.add(shoot)
elif stage==11:
    import lenses11
    lenses11.add(shoot,{})
    # 逐尊页随座心平移，光轴、俯仰和镜头焦距相同。半圆与马蛇龙同框页保留绝对机位。
    import s7_layout,arc11
    from mathutils import Vector
    for old,new in zip(s7_layout.seats(),arc11.seats()):
        assert old[:2]==new[:2]
        key='Z%02d'%(10+old[0])
        scene.cameras[key].location+=Vector((old[2]-new[2],old[3]-new[3],0))
elif stage==12:
    import lenses12
    lenses12.add(shoot,{})
    import grove12
    grove12.layer(bpy.context.scene)
elif stage==13:
    import lenses13,arc11,arc13
    from mathutils import Vector
    lenses13.add(shoot,{})
    for old,new in zip(arc11.seats(),arc13.seats()):
        assert old[:2]==new[:2]
        key='N%02d'%(20+old[0])
        scene.cameras[key].location+=Vector((old[2]-new[2],old[3]-new[3],.5))
        scene.cameras[key].data.lens*=.761
    for key in ('N19','N20'):
        old=list(arc11.seats())[5];new=list(arc13.seats())[5]
        scene.cameras[key].location+=Vector((old[2]-new[2],old[3]-new[3],.396))
        scene.cameras[key].data.lens*=.811
elif stage==24:
    import lenses24
    lenses24.add(shoot,bykey)
    bpy.context.view_layer.update()
elif stage==23:
    import lenses23
    lenses23.add(shoot,bykey)
    bpy.context.view_layer.update()
elif stage==22:
    import lenses22
    lenses22.add(shoot,bykey)
elif stage==21:
    # v21 沿用 20 版的多处镜号。仅改变内存中旧工程的机位，保留旧场景物体。
    import lenses21
    lenses21.add(shoot,bykey)
    bpy.context.view_layer.update()
elif stage>=14:
    import importlib
    importlib.import_module(f'lenses{stage}').add(shoot,{})
    if stage==19:
        # 桥位重估后旧版 H34 落在一株香樟的树冠里。这株树只在旧图 H34 临时隐藏。
        scene.cameras['H34']['同位暂隐']='S2 · 香樟 003'
    if stage==18:
        # 两台机位进入旧版树冠。仅这两帧在内存中隐去树冠所在对象。
        scene.cameras['Q33']['同位暂隐']='S5 · 香樟 071|S5 · 香樟 204'
        scene.cameras['Q36']['同位暂隐']='S4 · 水杉 066'
    if stage==14:
        # v13 没有街口落差。食堂前的站位保持离地高度及视轴，不把相机埋入旧地坪。
        import grade14,lenses14
        for key in lenses14.positions():
            c=scene.cameras[key]
            c.location.z-=grade14.level(*c.location[:2])
else:raise ValueError(stage)
sys.argv=seq[:k]+seq[k+1:]
runpy.run_path(str(folder/'render.py'),run_name='__main__')
