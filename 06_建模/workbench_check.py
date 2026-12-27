"""用 Blender 内置 Workbench 从工程保存的视图姿态重现实体模式。无外部插件依赖。"""
import bpy,sys,json,math
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sc=bpy.context.scene
dest=root/'05_核对'
if any(o.get('镜号')=='J01' for o in sc.objects if o.type=='CAMERA'):
    dest=dest/('v08' if ' · 08 ' in sc.name else 'v07' if any(o.get('镜号')=='K01' for o in sc.objects if o.type=='CAMERA') else 'v06')
    dest.mkdir(exist_ok=True)
area=next(a for a in bpy.context.screen.areas if a.type=='VIEW_3D')
space=area.spaces.active;view=space.region_3d
ss=space.shading
note=dict(workspace=bpy.context.workspace.name,pose=view.view_perspective,centre=list(view.view_location),quaternion=list(view.view_rotation),distance=view.view_distance,mm=space.lens,solid=ss.type,colour=ss.color_type,overlays=space.overlay.show_overlays,clip=space.clip_end)
print('SCREEN',note,flush=True)
(dest/'视口参数.json').write_text(json.dumps(note,indent=1,ensure_ascii=False),'utf8')
sc.render.engine='BLENDER_WORKBENCH'
sc.render.resolution_percentage=100
sc.display.render_aa='8'
sd=sc.display.shading
for k in ('light','color_type','show_shadows','shadow_intensity','show_cavity','cavity_type','curvature_ridge_factor','curvature_valley_factor','background_type','background_color'):
    try:setattr(sd,k,getattr(ss,k))
    except Exception as exc:print(k,exc)
sd.show_object_outline=False
sc.display.shading.background_type='WORLD';sc.world.color=(.612,.642,.673)
sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.view_settings.exposure=.01
tmp=sc.camera.copy();tmp.data=sc.camera.data.copy()
sc.collection.objects.link(tmp)
tmp.data.type='ORTHO'
tmp.data.ortho_scale=(2*view.view_distance*36/space.lens)
tmp.rotation_mode='QUATERNION';tmp.rotation_quaternion=view.view_rotation
tmp.location=view.view_location+view.view_rotation@Vector((0,0,view.view_distance))
tmp.data.clip_end=space.clip_end
sc.camera=tmp
sc.render.resolution_x=2048;sc.render.resolution_y=1220
sc.render.filepath=str(dest/'视口_全校实体模式.png')
bpy.ops.render.render(write_still=True)
print('WB_DONE',sc.render.filepath,flush=True)
# 单独生成带 OSM 的正北几何检查，改变只存在于该后台会话。
if any(c.name.startswith('Z9 ') for c in bpy.data.collections):
    lc=next(c for c in bpy.context.view_layer.layer_collection.children if c.name.startswith('Z9 '))
    lc.hide_viewport=False
    lc.collection.hide_render=False
    sc.camera=next(c for c in sc.objects if c.type=='CAMERA' and c.get('镜号')=='A01')
    sc.render.resolution_x=1980;sc.render.resolution_y=3300
    sc.display.shading.light='FLAT';sc.display.shading.show_shadows=False
    sc.display.shading.show_cavity=False
    sc.render.filepath=str(dest/'底图_轮廓叠加.png')
    bpy.ops.render.render(write_still=True)
    print('GUIDE_DONE',sc.render.filepath,flush=True)

