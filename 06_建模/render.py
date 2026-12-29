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
# 单视图层的定点复核可以保留上一帧加速结构，避免每个机位重新上传全校。
cachecheck='retain' in names
names=[a for a in names if a!='retain']
if cachecheck:
    if 'J04' in names or 'all' in names:raise ValueError('retain 只适用同一视图层的镜组')
    sc.render.use_persistent_data=True
# tiles 只改变大图计算时的分块大小。按相机指定的完整分辨率输出。
tiles='tiles' in names
names=[a for a in names if a!='tiles']
safe='oidn' in names
names=[name for name in names if name!='oidn']
if 'all' in names:names=sorted(cams)
def frame_check(path):
    # 部分显卡在超宽画幅可能在文件写出后仍给出黑帧。抽取三行检查已写入的 PNG。
    image=bpy.data.images.load(str(path),check_existing=False)
    try:
        w,h=image.size[:];n=image.channels
        if w<4 or h<4 or n<3:return False
        vals=[]
        for y in [h//4,h//2,3*h//4]:
            a=y*w*n
            px=image.pixels[a:a+w*n]
            vals.extend(px[1::n*20])
        return max(vals)>.004 and max(vals)-min(vals)>.003
    finally:bpy.data.images.remove(image)
exposure=sc.view_settings.exposure
suns={o:(o.rotation_euler.copy(),o.data.energy,o.data.angle)for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN'}
previous_layer=None
restore={}
for name in names:
    if name=='cpu':continue
    # 长批次可在下一张开始前停下，已写完的预览保留。这不会动到其它工程或已开的 Blender。
    if (root/'工作/暂停批量出图.txt').is_file():
        print('PAUSE_BEFORE_VIEW',name,flush=True)
        raise RuntimeError('出图已暂停，请在移开 工作/暂停批量出图.txt 后继续。')
    c=cams[name]
    for ob,value in restore.items():ob.hide_render=value
    restore.clear()
    if '同位暂隐' in c:
        for label in c['同位暂隐'].split('|'):
            ob=bpy.data.objects[label];restore[ob]=ob.hide_render;ob.hide_render=True
    if '14商街复核' in sc and name in ('S16','S17'):
        # 东段立面检查剖面推至窗前，避开被剖成黑斑的树冠，街景相机仍显示全部植被。
        c.data.clip_start=54.17
    # 现场参考在上午拍摄。同一对比的前后两版采用相同的东南侧日光，未测现场照度。
    for light,(rot,energy,angle)in suns.items():
        if '上午日照近似'in c:
            light.rotation_euler=Vector(c['上午日照近似']).to_track_quat('-Z','Y').to_euler()
            light.data.energy=4.15;light.data.angle=math.radians(2.21)
        else:
            light.rotation_euler=rot;light.data.energy=energy;light.data.angle=angle
    sc.view_settings.exposure=exposure+c.get("曝光补偿EV",0.)
    if len(sc.view_layers)>=2 and '建议视图层' in cams.get('J04',{}):
        which=c.get('建议视图层',sc.view_layers[0].name)
        if not cachecheck or previous_layer!=which:
            for vl in sc.view_layers:
                if vl.use!=(vl.name==which):vl.use=vl.name==which
            if bpy.context.window and bpy.context.window.view_layer.name!=which:
                bpy.context.window.view_layer=sc.view_layers[which]
            previous_layer=which
    sc.camera=c;sc.render.resolution_x=c['建议宽'];sc.render.resolution_y=c['建议高']
    if len(sc.view_layers)>1:
        pixels=c['建议宽']*c['建议高']*(int(factor)/100)**2
        # 10 MP 以上曾有 OptiX 报完成但返回全黑。保持光线计算在 GPU，仅将大幅图的降噪改为 CPU。
        cpu_denoise=safe or pixels>=1.e7 or dev!='OPTIX'
        sc.cycles.use_auto_tile=(not cachecheck and cpu_denoise) or pixels>8.5e6
        if tiles:
            sc.cycles.use_auto_tile=True
            sc.cycles.tile_size=1024
        sc.cycles.denoiser='OPENIMAGEDENOISE' if cpu_denoise else 'OPTIX'
        if hasattr(sc.cycles,'denoising_use_gpu'):sc.cycles.denoising_use_gpu=False
    fn=c.name.replace(' · ','_')+'.png';sc.render.filepath=str(path/fn)
    t=time.time()
    bpy.ops.render.render(write_still=True)
    if not frame_check(sc.render.filepath):
        print('RETRY_FRAME',name,flush=True)
        # 若降噪器曾返回全黑，改为分块直接输出，避免在显存紧张时分配新的全幅缓冲。
        sc.cycles.use_denoising=False
        sc.cycles.use_auto_tile=True
        sc.cycles.adaptive_threshold=.014
        bpy.ops.render.render(write_still=True)
        if not frame_check(sc.render.filepath):raise RuntimeError('渲染图缺失或亮度异常 '+name)
        sc.cycles.use_denoising=True
        sc.cycles.adaptive_threshold=.028 if int(samples)>=24 else .045
    print('VIEW_OK',fn,round(time.time()-t,2),flush=True)

