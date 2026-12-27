"""在新后台进程中打开已保存的工程、选择机位并渲染。参数为输出相对目录、分辨率百分比、采样数、镜号列表。"""
from pathlib import Path
import sys,os,time,math,json
import bpy
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
argv=sys.argv[sys.argv.index('--')+1:]
folder,factor,samples,*names=argv
path=(root/folder).resolve()
if root not in path.parents:raise ValueError('output path outside project')
path.mkdir(exist_ok=True,parents=True)
sc=bpy.context.scene
dev='CPU'
if 'cpu' not in names:
    try:
        pref=bpy.context.preferences.addons['cycles'].preferences
        for typ in ['OPTIX','CUDA']:
            pref.compute_device_type=typ;pref.refresh_devices()
            if any(d.type==typ for d in pref.devices):
                for d in pref.devices:d.use=(d.type==typ)
                dev=typ
                sc.cycles.device='GPU'
                break
    except Exception as e:print('DEVICE',str(e))
print('REOPENED',bpy.data.filepath,'scene',sc.name,'objects',len(sc.objects),'render',dev,flush=True)
sc.cycles.samples=int(samples)
sc.cycles.use_denoising=True;sc.cycles.denoiser='OPTIX' if dev=='OPTIX' else 'OPENIMAGEDENOISE'
sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.028 if int(samples)>=24 else .045
sc.render.resolution_percentage=int(factor)
sc.render.use_persistent_data=len(sc.view_layers)==1
if len(sc.view_layers)>1:
    # 保留全分辨率，用分块和逐帧释放避免两层共用时的累计显存占用。
    sc.cycles.use_auto_tile=True
    sc.cycles.tile_size=1280
cams={o['镜号']:o for o in sc.objects if o.type=='CAMERA' and '镜号' in o}
if 'all' in names:names=sorted(cams)
exposure=sc.view_settings.exposure
for name in names:
    if name=='cpu':continue
    c=cams[name]
    sc.view_settings.exposure=exposure+c.get("曝光补偿EV",0.)
    if len(sc.view_layers)==2 and '建议视图层' in cams.get('J04',{}):
        which=c.get('建议视图层',sc.view_layers[0].name)
        for vl in sc.view_layers:vl.use=vl.name==which
        if bpy.context.window:bpy.context.window.view_layer=sc.view_layers[which]
    sc.camera=c;sc.render.resolution_x=c['建议宽'];sc.render.resolution_y=c['建议高']
    if len(sc.view_layers)>1:
        pixels=c['建议宽']*c['建议高']*(int(factor)/100)**2
        # 10 MP 以上曾有 OptiX 报完成但返回全黑。保持光线计算在 GPU，仅将大幅图的降噪改为 CPU。
        cpu_denoise=pixels>=1.e7 or dev!='OPTIX'
        sc.cycles.denoiser='OPENIMAGEDENOISE' if cpu_denoise else 'OPTIX'
        if hasattr(sc.cycles,'denoising_use_gpu'):sc.cycles.denoising_use_gpu=False
    fn=c.name.replace(' · ','_')+'.png';sc.render.filepath=str(path/fn)
    t=time.time()
    bpy.ops.render.render(write_still=True)
    print('VIEW_OK',fn,round(time.time()-t,2),flush=True)

