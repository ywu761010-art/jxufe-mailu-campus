"""用 Blender 内置 Workbench 从工程保存的视图姿态重现实体模式。无外部插件依赖。"""
import bpy,sys,json,math
from mathutils import Vector
from pathlib import Path
def publish_png(file):
    """去掉 Blender 记录的工程绝对路径和文字元数据，保留原始图像块。"""
    import struct,zlib
    path=Path(file)
    blob=path.read_bytes()
    assert blob[:8]==b'\x89PNG\r\n\x1a\n'
    idx=8
    kept=[blob[:8]]
    kinds=[]
    while idx<len(blob):
        size,kind=struct.unpack_from('>I4s',blob,idx)
        end=idx+12+size
        assert end<=len(blob) and zlib.crc32(blob[idx+4:end-4])==struct.unpack_from('>I',blob,end-4)[0]
        if kind not in (b'eXIf',b'tEXt',b'iTXt',b'zTXt'):
            kept.append(blob[idx:end])
            kinds.append(kind)
        idx=end
    assert kinds[0]==b'IHDR' and kinds[-1]==b'IEND' and b'IDAT'in kinds
    out=b''.join(kept)
    if len(out)!=len(blob):
        # 先在同一个目录写好，避免中途终止留下残缺的 PNG。
        import tempfile
        with tempfile.NamedTemporaryFile(dir=path.parent,delete=False,suffix='.tmp') as f:
            f.write(out)
        Path(f.name).replace(path)


root=Path(__file__).resolve().parents[1]
sc=bpy.context.scene
dest=root/'05_核对'
if any(o.get('镜号')=='J01' for o in sc.objects if o.type=='CAMERA'):
    import re
    stage=re.search(r' · (\d\d) ',sc.name)
    suffix=('v'+stage.group(1)) if stage else ('v07' if any(o.get('镜号')=='K01' for o in sc.objects if o.type=='CAMERA') else 'v06')
    dest=dest/suffix
    dest.mkdir(exist_ok=True)
area=next(a for a in bpy.context.screen.areas if a.type=='VIEW_3D')
space=area.spaces.active;view=space.region_3d
ss=space.shading
note=dict(workspace=bpy.context.workspace.name,pose=view.view_perspective,centre=list(view.view_location),quaternion=list(view.view_rotation),distance=view.view_distance,mm=space.lens,solid=ss.type,colour=ss.color_type,overlays=space.overlay.show_overlays,clip=space.clip_end)
print('SCREEN',note,flush=True)
(dest/'视口参数.json').write_text(json.dumps(note,indent=1,ensure_ascii=False),'utf8')
if dest.name>='v09' and dest.name.startswith('v'):
    assert space.shading.type=='SOLID' and sc.camera.get('镜号')=='E24'
    if dest.name>='v22':
        import hashlib
        info=json.loads((dest.parent/('重开检查_'+dest.name+'.json')).read_text('utf8'))
        assert info['pass'] and (root/info['path']).resolve()==Path(bpy.data.filepath).resolve()
        assert hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest()==info['sha256']
    sc.render.image_settings.file_format='PNG'
    for i,vl in enumerate(sc.view_layers):vl.use=(i==0)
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
publish_png(sc.render.filepath)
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
    publish_png(sc.render.filepath)
    print('GUIDE_DONE',sc.render.filepath,flush=True)
    if dest.name>='v09' and dest.name.startswith('v'):
        import csv
        # 同 A01 正交图框，移除树冠、原始引导线和干扰读图的细碎植栽，只改当前重开会话。
        lc.collection.hide_render=True
        lc.hide_viewport=True
        sc.display.shading.light='FLAT'
        sc.display.shading.color_type='OBJECT'
        sc.display.shading.show_shadows=True
        sc.display.shading.shadow_intensity=.31
        sc.display.shading.show_cavity=True
        sc.display.shading.cavity_type='BOTH'
        sc.display.shading.curvature_ridge_factor=.7
        sc.display.shading.curvature_valley_factor=1.38
        treefile=root/f'06_建模/数据/树点_{dest.name}.csv'
        with treefile.open(encoding='utf-8-sig',newline='')as f:trees={row['对象名'] for row in csv.DictReader(f)}
        units=set(json.loads((dest/'定位轮廓.json').read_text('utf8')))
        count=0;by_building=set();roads=set();water=set()
        for obj in sc.objects:
            if obj.type!='MESH':continue
            name=obj.name
            group=' '.join(c.name for c in obj.users_collection)
            owner=obj.parent.get('编号','') if obj.parent else ''
            if name in trees:
                count+=1;obj.hide_render=True;continue
            if any(t in group for t in ('乔木','花木细节','落叶'))or name.startswith('R39 · 树穴'):
                obj.hide_render=True;continue
            material={m.name.split(' · ')[0]for m in obj.data.materials if m}
            if owner in units:
                shade=(.984,.987,.985,1);by_building.add(owner)
            elif name[:1]=='R'and name[1:3].isdigit()and name[3:6]==' · 'and group.startswith('R0 │ 0'):
                roads.add(name[:3])
                shade=(.228,.271,.30,1) if 'asphalt'in material else(.523,.52,.487,1)
            elif 'water'in material and '湖'in name:
                water.add(name[:2]);shade=(.29,.50,.61,1)
            elif 'distant'in material:shade=(.814,.825,.821,1)
            elif '草坪'in name or '面层'in name or '底场'in name:shade=(.45,.56,.53,1)
            elif '田径 │ 直道'in name:shade=(.40,.425,.45,1)
            elif '分道线'in name or '线位'in name:shade=(1,1,1,1)
            elif '步径'in name or '铺装'in name or '庭院'in name:shade=(.59,.59,.56,1)
            elif any(t in name for t in ('车行','道路','路面','道面','路缘','环路','路网','路肩','人行','步道','斑马线','过街')):
                shade=(.392,.431,.459,1)
            elif '湖面' in name or '水面' in name:
                shade=(.344,.505,.579,1)
            elif any(t in name for t in ('地形','草地','草坪','场地','草皮','缓坡','林地','绿地','植床','土坡','底盘')):
                shade=(.612,.68,.621,1)
            else:shade=(.705,.732,.751,1)
            obj.color=shade
        assert count==len(trees) and by_building==units,(count,len(trees),units-by_building)
        print('AUDIT roads',len(roads),'lakes',sorted(water),flush=True)
        sc.world.color=(.844,.847,.837)
        sc.render.filepath=str(dest/'正北_去树白模.png')
        bpy.ops.render.render(write_still=True)
        note.update(正北镜号='A01',正北像素=[1980,3300],去树株数=count,建筑组=len(by_building),道路着色数=len(roads),湖面数=len(water),说明='视口取已保存的 Layout 姿态。底图线叠加及白模采用同一 A01 相机。白模使用工作台浅色，隐去乔木和花木细节，全部改变只在本次后台运行中生效。')
        (dest/'视口参数.json').write_text(json.dumps(note,indent=1,ensure_ascii=False),'utf8')
        publish_png(sc.render.filepath)
        print('WB_DONE',sc.render.filepath,flush=True)

