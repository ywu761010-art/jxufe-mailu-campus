"""单独启动 Blender，依次重开每个文件与验证，绝不保存对 .blend 的更改。
例: blender --background --factory-startup --disable-autoexec --python-exit-code 2 -P 06_建模/validate.py -- 1 2 3 4
"""
import sys,json,bpy,math,os,hashlib,time
import numpy as np
from mathutils import Vector
from pathlib import Path
base=Path(__file__).resolve().parent
root=base.parent
sys.path.insert(0,str(base))
paths=['','01_白模/麦庐园_v01_两区白模.blend','02_样板/麦庐园_v02_中轴样板.blend','03_全校/麦庐园_v03_全校外景.blend','03_全校/麦庐园_v04_校核修订.blend','03_全校/麦庐园_v05_全校整合.blend','03_全校/麦庐园_v06_图文楼与生活区.blend','03_全校/麦庐园_v07_商业街与生肖广场.blend','03_全校/麦庐园_v08_商业街东段.blend','03_全校/麦庐园_v09_店招校门与建筑细部.blend','03_全校/麦庐园_v10_教学楼与中至大楼.blend','03_全校/麦庐园_v11_生肖广场与钟楼.blend','03_全校/麦庐园_v12_学生宿舍与教工公寓.blend','03_全校/麦庐园_v13_钟楼围沿与生肖两翼.blend','03_全校/麦庐园_v14_东西商业街与两座食堂.blend','03_全校/麦庐园_v15_北区宿舍与银杏大道.blend','03_全校/麦庐园_v16_北区三教中至与第三食堂.blend','03_全校/麦庐园_v17_一二教与校训中轴.blend','03_全校/麦庐园_v18_服务中心图书馆与至善广场.blend','03_全校/麦庐园_v19_荟庐湖侧与西湖.blend','03_全校/麦庐园_v20_体育馆与田径场西看台.blend','03_全校/麦庐园_v21_实训大楼与全校机位校订.blend','03_全校/麦庐园_v22_萃庐环庭与一二教连廊.blend','03_全校/麦庐园_v23_群庐天井与英庐东湖.blend','03_全校/麦庐园_v24_三教南园与老子像.blend']
from plan import units,zones
oldkeys=sorted(units)
import revisions
revisions.apply()
keys=sorted(units)
def name(f):return f.relative_to(root).as_posix()
def inspect_file(stage):
    code=int(stage.lstrip('d'))
    draft=stage.startswith('d')
    dest=root/'工作' if draft else root/'05_核对'
    f=root/'工作'/('draft'+str(code)+'.blend') if draft else root/paths[code]
    t=time.time()
    assert 'FINISHED' in bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
    sc=bpy.context.scene
    bpy.context.view_layer.update()
    objs=list(sc.objects)
    meshes=[o for o in objs if o.type=='MESH']
    cams={o.get('镜号','?'):o for o in objs if o.type=='CAMERA'}
    ids={o['编号']:o for o in objs if o.type=='EMPTY' and '编号' in o}
    missing=[k for k in (keys if code>=4 else oldkeys) if k not in ids]
    emptygroups=[k for k,o in ids.items() if not any(j.type=='MESH' and len(j.data.polygons)>0 and j.visible_get() and not j.hide_render for j in o.children)]
    broken=[];badcoords=[];absent=[];nopoly=[];badmaterial=[];badcamera=[]
    for m in bpy.data.meshes:
        if not len(m.polygons):nopoly.append(m.name)
        a=np.empty(len(m.vertices)*3,dtype=np.float32)
        m.vertices.foreach_get('co',a)
        if not np.isfinite(a).all():badcoords.append(m.name)
        # validate 可能修复非法面；在复制出的数据块上运行，以免改变加载原件
        check=m.copy()
        if check.validate(verbose=False,clean_customdata=False):broken.append(m.name)
        bpy.data.meshes.remove(check)
    for o in objs:
        if not np.isfinite(np.array(o.matrix_world)).all() or abs(o.matrix_world.determinant())<1.e-10:badcoords.append(o.name)
    for m in bpy.data.materials:
        rgb=m.diffuse_color[:3]
        if rgb[0]>.98 and rgb[1]<.01 and rgb[2]>.98:badmaterial.append(m.name)
    links=sorted(set(p for p in bpy.utils.blend_paths(absolute=True,packed=False,local=False) if p))
    for p in links:
        if not Path(p).exists():absent.append(p)
    if code>=13 and len(cams)!=sum(o.type=='CAMERA' for o in objs):badcamera.append('镜号重复')
    for k,c in cams.items():
        if k=='?' or c.data.lens<1 or c.data.clip_end<100 or not c.get('建议高') or not c.get('建议宽'):badcamera.append(c.name)
    limits=[]
    for o in meshes:
        mat=o.matrix_world
        limits.extend(tuple(mat@Vector(v)) for v in o.bound_box)
    bbox=[np.min(limits,axis=0).round(2).tolist(),np.max(limits,axis=0).round(2).tolist()]
    maincamera=sc.camera.get('镜号','') if sc.camera else ''
    if maincamera not in cams:badcamera.append('无主相机')
    towers=[o for o in meshes if o.name.startswith('S7.T1')]
    tower={}
    if towers:
        o=towers[0]; pts=np.array([tuple(o.matrix_world@Vector(v)) for v in o.bound_box])
        tower=dict(name=o.name,base=list(o.location),box=[pts.min(axis=0).round(3).tolist(),pts.max(axis=0).round(3).tolist()],visible=o.visible_get() and not o.hide_render)
    errors=dict(missing=missing,noModel=emptygroups,meshErrors=broken,nonfinite=badcoords,emptyMeshes=nopoly,brokenLinks=absent,pink=badmaterial,camera=badcamera)
    errors['units']=[] if sc.unit_settings.system=='METRIC' and sc.unit_settings.scale_length==1 else ['比例不符']
    errors['tower']=[] if code<3 or tower.get('visible',False) else ['应有水塔']
    r=dict(path=name(f),version=bpy.app.version_string,scene=sc.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),MB=round(f.stat().st_size/1e6,3),units=sc.unit_settings.system,metres_per_unit=sc.unit_settings.scale_length,
           objects=len(objs),meshObjects=len(meshes),meshData=len(bpy.data.meshes),visibleMeshes=sum(o.visible_get() and not o.hide_render for o in meshes),
           polygons=sum(len(m.polygons) for m in bpy.data.meshes),instancePolygons=sum(len(o.data.polygons) for o in meshes),
           vertices=sum(len(m.vertices) for m in bpy.data.meshes),collections=len(bpy.data.collections),groups=len(ids),
           materials=len(bpy.data.materials),cameras=len(cams),camera=maincamera,lights=len([o for o in objs if o.type=='LIGHT']),bounds=bbox,
           externalPaths=[p.replace(str(root),'项目') for p in links],libraries=len(bpy.data.libraries),scripts=[o.name for o in bpy.data.texts if o.use_module],tower=tower,errors=errors)
    if code>=20:
        errors['external']=list(links)+[lib.name for lib in bpy.data.libraries]
    if code>=5:
        guides=next(c for c in bpy.context.view_layer.layer_collection.children if c.name.startswith('Z9 '))
        gs=guides.collection
        r['guide']=dict(count=len(gs.objects),hidden=guides.hide_viewport,renderOff=gs.hide_render)
        wrong=[o.name for o in gs.objects if o.type!='CURVE' or 'OSM way' not in o or not o.data.splines]
        errors['guides']=wrong if len(gs.objects)==97 and gs.hide_render and guides.hide_viewport else ['校核线数量或默认状态异常']
    if code>=6:
        layers=[]
        for vl in sc.view_layers:
            visible={o.name for o in vl.objects if o.type=='MESH' and not o.hide_render and o.visible_get(view_layer=vl)}
            counts=[]
            for key in (('S1 │ 11 至善 · 装饰灯 G34' if code<18 else 'S1 │ 11 至善 · 现场灯与 G34 北灯'),'S1 │ 12 至善 · 横臂灯 P21','S1.02 │ 校名与钢构 G34','S1 │ 06 旗杆附件'):
                counts.append(sum(o.name in visible for o in bpy.data.collections[key].all_objects))
            layers.append(dict(name=vl.name,render=vl.use,visibleMeshes=len(visible),G34=counts[0],P21=counts[1],sign=counts[2],flag=counts[3]))
        r['layers']=layers
        errors['layers']=[]
        expected=[(4,0,True,True),(0,4,False,False)]+([(4,0,True,True)]*(3 if code>=15 else 2) if code>=12 else [])
        if len(layers)!=len(expected) or [k['render'] for k in layers]!=[i==0 for i in range(len(expected))] or [(k['G34'],k['P21'],bool(k['sign']),bool(k['flag']))for k in layers]!=expected or cams['J04'].get('建议视图层')!=layers[1]['name']:
            errors['layers']=['视图层灯具和构架分组不符']
        if code>=12:
            import grove12,csv
            core=sc.view_layers[0];audit=sc.view_layers.get(grove12.NAME)
            def names(v):return {o.name for o in v.objects if o.type=='MESH' and not o.hide_render and o.visible_get(view_layer=v)}
            trees={r['对象名'] for r in csv.DictReader((root/f'06_建模/数据/树点_v{code:02d}.csv').open(encoding='utf-8-sig'))}
            history=sc.view_layers.get(grove12.HIST)
            new={o.name for key in grove12.new_blocks for o in ids[key].children_recursive if o.type=='MESH'}
            if not audit or names(core)-trees!=names(audit) or any(cams[k].get('建议视图层')!=v for k,v in grove12.compare.items()):
                errors['layers'].append('公寓核对层应只暂隐乔木，且机位一致')
            if not history or not new or names(core)-trees-new!=names(history):
                errors['layers'].append('旧照核对层应只暂隐乔木和新宿舍')
            if code>=15:
                import season15
                winter=sc.view_layers[4]
                autumn={o.name for o in core.objects if o.get('叶相')=='银杏秋'}
                twigs={o.name for o in winter.objects if o.get('叶相')=='银杏冬'}
                if not autumn or len(autumn)!=len(twigs) or (names(core)-autumn-{o.name for o in core.objects if o.get('叶相')=='散叶'})!=(names(winter)-twigs) or winter.name!=season15.NAME:
                    errors['layers'].append('冬叶层有额外差异')
                if any(cams[k].get('建议视图层')!=season15.NAME for k in season15.cold):
                    errors['layers'].append('冬季机位建议图层错误')
                r['冬季切换']=dict(秋季=len(autumn),冬季=len(twigs),核对机位=sorted(season15.cold))
            r['核对层暂隐']=dict(乔木数=len(trees),四栋新楼构件数=len(new))
        eye=cams['J01'].matrix_world.translation
        hits=[]
        deps=bpy.context.evaluated_depsgraph_get()
        for x,y in ((0,0),(2,1),(-2,-1),(1,-5),(-1,5)):
            start=eye+Vector((x,y,0))
            ok,hit,normal,idx,ob,mat=sc.ray_cast(deps,start,Vector((0,0,1)),distance=65)
            hits.append(dict(x=x,y=y,z=round(hit.z,3) if ok else None,name=ob.name if ok else ''))
        r['atrium']=hits
        errors['atrium']=[k for k in hits if k['z']==None or k['z']<43 or k['z']>47]
    r['pass']=not any(errors.values()) and not r['scripts'] and r['visibleMeshes']>0 and len(cams)>1
    (dest/f'重开检查_v{code:02d}.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),'utf8')
    if code>=4:
        cc=[dict(镜号=k,名称=o.name.split(' · ',1)[1],类型=o.data.type,宽=o['建议宽'],高=o['建议高'],参考=o['照片依据'],位置=list(o.location),旋转=list(o.rotation_euler),焦距mm=o.data.lens,正交画幅m=o.data.ortho_scale,偏移X=o.data.shift_x,偏移Y=o.data.shift_y,曝光补偿EV=o.get('曝光补偿EV',0)) for k,o in sorted(cams.items())]
        if code>=6:
            for c in cc:c['视图层']=cams[c['镜号']].get('建议视图层',sc.view_layers[0].name)
        (dest/(f'镜头_v{code:02d}.json' if code>=6 else '镜头.json')).write_text(json.dumps(cc,ensure_ascii=False,indent=1),'utf8',newline='\n' if code>=22 else None)
    print('REOPEN',stage,r['pass'],sc.name,'objs',len(objs),'info',str(errors)[:870],'sec',round(time.time()-t,2),flush=True)
    return r
if __name__=='__main__':
    reports=[inspect_file(x) for x in sys.argv[sys.argv.index('--')+1:]]
    if not all(r['pass'] for r in reports):raise RuntimeError('部分几何需人工复核，请查阅 JSON')
