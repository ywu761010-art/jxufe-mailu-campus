"""环境、相机、视口与保存入口。初始打开即能查看全校，所有外观均为场景几何。"""
from kit import *
from sitebase import base
def empty():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene
    sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=1.0;sc.unit_settings.length_unit='METERS'
    sc.name='麦庐园 · '+['','01 全校白模','02 中轴样板','03 全校外景','04 校核修订','05 全校整合','06 图文楼与生活区','07 商业街与生肖广场','08 商业街东段','09 店招校门与建筑细部'][min(9,STAGE)]
    sc['比例']='1 BU = 1 m ｜ X 东 Y 北 Z 上'
    sc['局部原点']='WGS84 115.81165°E, 28.73051°N ｜ Z 南门相对高程'
    sc['地图署名']='© OpenStreetMap contributors • ODbL 1.0 • https://www.openstreetmap.org/copyright'
    sc['范围说明']='麦庐园南北区。外观建模推定值，不是测绘成果。详见项目 05_核对。'
    sc.render.engine='CYCLES'
    sc.cycles.samples=32;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True
    sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2;sc.cycles.transparent_max_bounces=5
    sc.cycles.sample_clamp_indirect=3;sc.cycles.adaptive_threshold=.04
    sc.cycles.preview_samples=12;sc.cycles.use_preview_denoising=True
    sc.render.resolution_percentage=100;sc.render.resolution_x=2000;sc.render.resolution_y=1500
    sc.render.image_settings.file_format='PNG';sc.render.filepath='//预览_'
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
    sc.view_settings.exposure=-.26 if WHITE else .05
    sc.render.film_transparent=False
    w=bpy.data.worlds.new('天空 · 浅蓝环境漫射')
    w.use_nodes=True
    t=w.node_tree;n=t.nodes;link=t.links.new
    bg=n.get('Background');bg.inputs[0].default_value=(.72,.855,1,1);bg.inputs[1].default_value=.47 if WHITE else .702 if STAGE>=4 else .54
    ray=n.new('ShaderNodeLightPath');ray.location=(-750,-60)
    out=n.get('World Output');out.location=(620,80)
    mix=n.new('ShaderNodeMixShader');mix.location=(420,30)
    link(ray.outputs['Is Camera Ray'],mix.inputs[0]);link(bg.outputs[0],mix.inputs[1])
    sky=n.new('ShaderNodeBackground');sky.location=(190,-120)
    norm=n.new('ShaderNodeTexCoord');norm.location=(-940,-585)
    sep=n.new('ShaderNodeSeparateXYZ');sep.location=(-760,-540)
    rngmap=n.new('ShaderNodeMapRange');rngmap.location=(-560,-480)
    link(norm.outputs['Normal'],sep.inputs[0]);link(sep.outputs[2],rngmap.inputs[0])
    rngmap.inputs[1].default_value=-.63;rngmap.inputs[2].default_value=.08
    ramp=n.new('ShaderNodeValToRGB');ramp.location=(-280,-320)
    e=ramp.color_ramp.elements;e[0].color=(.065,.25,.69,1);e[1].color=(.84,.895,1,1)
    e.new(.73).color=(.37,.671,.99,1)
    link(rngmap.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],sky.inputs[0]);sky.inputs[1].default_value=1.1
    if STAGE>=4:
        import atmosphere
        atmosphere.clouds(t,norm,ramp,sky)
    link(sky.outputs[0],mix.inputs[2]);link(mix.outputs[0],out.inputs[0]);sc.world=w
    sun=bpy.data.lights.new('日光',type='SUN');sun.energy=3.3 if WHITE else 3.71 if STAGE>=4 else 3.9;sun.angle=radians(4.2 if WHITE else 5.2);sun.color=(1.,.91,.78) if not WHITE else (1,.945,.875)
    o=locate(bpy.data.objects.new('SUN · 西南',sun),group('V0','02 采光'),(-500,-450,680))
    o.rotation_euler=Vector((.62,.52,-1)).to_track_quat('-Z','Y').to_euler()
    if STAGE>=5:
        # 模拟北面地面漫反射，便于辨认挑棚内的玻璃门与路桩。
        fill=bpy.data.lights.new('图文楼北面 · 天光补光',type='AREA')
        fill.shape='RECTANGLE';fill.size=34;fill.size_y=24;fill.energy=8650
        fill.color=(.95,.975,1)
        ob=locate(bpy.data.objects.new('AREA · 北面天光',fill),group('V0','02 采光'),(1,123,23.3))
        ob.rotation_euler=Vector((-.04,-1,-.38)).to_track_quat('-Z','Y').to_euler()
        ob.visible_glossy=False
    sc.render.image_settings.color_mode='RGB'
    return sc
def camera(key,label,eye,focus,lens=48,ortho=0,size=(2000,1500),ref='',shift=0):
    if STAGE>=13 and key in cameras:raise ValueError('机位编号重复 '+key)
    data=bpy.data.cameras.new(key+' · '+label);data.clip_start=.15 if ortho==0 else .8;data.clip_end=7800
    data.lens=lens;data.sensor_width=36;data.display_size=3.8;data.shift_y=shift;data.passepartout_alpha=.92
    if ortho:data.type='ORTHO';data.ortho_scale=ortho
    obj=locate(bpy.data.objects.new(key+' · '+label,data),group('V0','01 镜头'),eye)
    obj.rotation_euler=(Vector(focus)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    obj['镜号']=key;obj['建议宽']=size[0];obj['建议高']=size[1];obj['照片依据']=ref or '总览检查'
    cameras[key]=obj
    return obj
def cameraset(sc):
    camera('A01','两区正北俯视',(9,210,1800),(9,210,0),ortho=1390,size=(1800,3000),ref='M01_05+06 / OSM')
    camera('A02','全校西南鸟瞰',(-840,-1370,1340),(0,194,0),ortho=1360,size=(2160,1920))
    camera('A03','南区正北俯视',(-12,21,1500),(-12,21,0),ortho=917,size=(2160,2700),ref='M01_05')
    camera('A04','北区正北俯视',(38,595,1300),(38,595,0),ortho=748,size=(2280,1748),ref='M01_06')
    camera('A05','北向南全校', (570,1510,1120),(8,247,0),ortho=1310,size=(2000,1800))
    camera('A06','南门向北全景',(70,-980,740),(0,78,0),lens=39,size=(2050,2210))
    camera('B01','图文楼与至善', (0,-151.64,54.78),(0,-51.64,36.96),lens=47.952,size=(2048,1536),ref='P21_18')
    camera('B02','图文楼正面',(0,-58,11.61),(0,42,24.69),lens=23.21,size=(2160,1440),ref='G34_07')
    camera('B03','从南门看明德',(0,-299,62),(0,-199,-6.69),lens=25.42,size=(2048,1536),ref='P21_07')
    camera('B04','5号门正面',(0,-374,3.13),(0,-324,4.31),lens=15.58,size=(2160,1220),ref='P21_05')
    camera('B05','南门柱廊',(57,-341,2.15),(9,-305,11.5),lens=20.4,size=(2160,1320),ref='P21_06')
    camera('B06','从图文楼看校园',(0,57.9,43.6),(0,-15,3.8),lens=15.5,size=(2160,1220),ref='P21_08')
    camera('B07','至善垂直俯视',(0,8,500),(0,8,0),ortho=160,size=(2000,2000),ref='P21_09')
    camera('B08','新民广场钟塔',(16,298.5,7.75),(-20,298.5,15.6),lens=25.5,size=(2100,1200),ref='P21_10')
    camera('C01','西湖与学院楼',(-141,-276,94),(-236,-145,6),lens=36,size=(2100,1470),ref='G35 G36')
    camera('C02','田径场与体育馆',(465,18,195),(165,102,11),lens=29,size=(2100,1400))
    camera('C03','生活区与菊圃路',(-365,10,280),(0,304,4),lens=28,size=(2100,1500))
    camera('C04','北区教学与文化园',(-312,371,281),(37,637,9),lens=36,size=(2160,1440))
    camera('C05','北区新楼与宿舍',(550,265,212),(131,532,20),lens=34,size=(2160,1440))
    camera('C06','教学区中轴东南望', (321,-485,292),(-6,-90,8),lens=33,size=(2250,1500))
    camera('C07','学院与东湖',(412,-339,179),(168,-141,7),lens=35,size=(2048,1420))
    camera('D01','商业街 · 水塔 · 大学生活动中心',(-356,106,202),(-88,186,6),lens=33,size=(2176,1580),ref='U01 M01 I01')
    camera('D02','假山与水塔',(-28,78,60),(-100,182,17),lens=53,size=(2100,1470),ref='U01 P21_18')
    camera('D03','西湖石拱桥',(-202.36,-161.58,7.65),(-198.2,-186.4,8.24),lens=12.12,size=(1980,1320),ref='G36_07')
    camera('D04','西湖罗盘',(-175.7,-153.6,10.93),(-201,-159,6.26),lens=22.2,size=(2040,1360),ref='G35_07')
    camera('D05','北区广场与第三教学楼',(-81,558,26),(59,637,13),lens=35,size=(2160,1350),ref='P21_12 C02')
    camera('D06','体育馆东侧',(204.3,132.1,14.95),(119,49,19.8),lens=24.2,size=(2100,1260),ref='N08_14')
    camera('D07','文化园与中至大楼',(-203,606,155),(18,699,6),lens=40,size=(2100,1420),ref='C01 G28')
    camera('D08','北区宿舍与新建组团',(71,233,148),(152,507,6),lens=32,size=(2100,1450),ref='N01 N03')
    camera('D09','数字经济实训大楼西南侧',(183,616,13),(251,678,20),lens=31,size=(2100,1400),ref='N02')
    camera('D10','林间登高看水塔',(-96.1,150,10.17),(-96,180,18.7),lens=27.51,size=(1610,2012),ref='U01')
    camera('D11','罗盘广场向北',(-198.2,-170,9.95),(-190.9,-150.2,7.81),lens=14.86,size=(2040,1360),ref='G35_07')
    camera('D12','问鼎与三教西立面',(-12.8,629.7,9.2),(71.8,632.8,13.77),lens=26.61,size=(2142,1280),ref='P21_12 P21_15')
    camera('D13','西湖向西',(-175,-156,12.35),(-210,-160,8.7),lens=15.6,size=(2352,1330),ref='G47_07')
    camera('D14','网球场边看体育馆',(192,98.1,13.35),(128,40,20.6),lens=21.4,size=(2100,1260),ref='N08_14')
    camera('D15','图文中心北面',(32,190,54),(-6,73,21),lens=29.4,size=(2160,1440),ref='I01')
    camera('D16','问鼎近景',(1.1,639.8,9.16),(8.5,612,10.74),lens=23.34,size=(2160,1212),ref='P21_12')
    camera('D17','三教西广场',(15.3,640.8,8.06),(74.8,632.4,16.34),lens=25.56,size=(2160,1440),ref='P21_15')
    camera('D18','工商管理学院门厅',(91.16,678.32,7.42),(74.91,696.22,17.23),lens=20.49,size=(2100,1400),ref='G28_07')
    if STAGE>=4:
        from views4 import extra
        extra(camera)
        if STAGE>=5:
            from views5 import supplement
            supplement(camera,cameras)
            if STAGE>=6:
                from detail6 import cameras6
                cameras6(camera,cameras)
                if STAGE>=7:
                    from plaza7 import cameras7
                    cameras7(camera,cameras)
    if STAGE>=8:
        from east8 import cameras8
        cameras8(camera,cameras)
    if STAGE>=9:
        from detail9 import cameras9
        cameras9(camera,cameras)
    if STAGE>=10:
        import study10
        study10.views(camera)
    sc.camera=cameras['E24' if STAGE>=4 else 'A02']
    sc.render.resolution_x=sc.camera['建议宽'];sc.render.resolution_y=sc.camera['建议高']
def setup_view(sc):
    cam=sc.camera
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                space=area.spaces.active;r=space.region_3d
                r.view_location=(2,199,8);r.view_distance=1190 if STAGE>=4 else 1090
                r.view_rotation=cam.rotation_euler.to_quaternion();r.view_perspective='ORTHO'
                space.clip_end=10000;space.clip_start=.14
                space.overlay.show_overlays=False
                shade=space.shading
                shade.type='SOLID';shade.color_type='MATERIAL';shade.light='STUDIO'
                shade.show_cavity=True;shade.cavity_type='BOTH' if STAGE>=5 else 'WORLD';shade.curvature_ridge_factor=1.2;shade.curvature_valley_factor=1.4
                shade.show_shadows=True;shade.shadow_intensity=.23 if STAGE>=5 else .33
                shade.background_type='VIEWPORT';shade.background_color=(.69,.72,.74)
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active=None
    bpy.context.preferences.filepaths.save_version=0
def build():
    start=time.time()
    if STAGE>=4:
        import revisions
        revisions.apply()
        if STAGE>=5:revisions.finish5()
    if STAGE>=6:
        units['S1.02'].note=units['S1.02'].note.replace('未做室内','仅参考 P21_19 处理通高中庭，环廊深度估计，其余室内未建')
    if STAGE>=7:
        from plaza7 import describe
        describe(units)
    if STAGE>=8:
        from east8 import describe8
        describe8(units)
    if STAGE>=9:
        import detail9
        detail9.prepare(units)
    if STAGE>=10:
        import study10
        study10.prepare()
    sc=empty()
    if STAGE>=10:sc.name='麦庐园 · '+study10.stage_name()
    base()
    for u in units.values():
        if WHITE or (SAMPLE and u.zone not in ['S1'] and u.key not in ['S2.01','S3.01']):plainmass(u)
        else:
            import architecture
            if STAGE>=10 and study10.replace(u):continue
            architecture.unit_mesh(u)
    if not WHITE:
        import landscape
        landscape.run()
    if STAGE>=9:
        detail9.complete(sc)
        if STAGE>=10:study10.finish(sc)
    cameraset(sc)
    if STAGE>=4:
        import trees
        trees.embellish(cameras)
        if STAGE>=8:
            from east8 import prune_row
            prune_row()
    if STAGE>=5:
        import map_guides
        map_guides.build()
        import eastcourt
        eastcourt.court_sky()
    readme=bpy.data.texts.new('00 · 麦庐园使用说明')
    if STAGE>=10:study10.intro(readme)
    elif STAGE>=9:readme.write('v09 | 三维浏览.html 和 09_实地核对.html 为本阶段入口。打开麦庐园.html 收录早期历史视图。\n')
    readme.write('江西财经大学 麦庐园南北区   /   '+sc.name+'\nE 东 +X  北 +Y  高 +Z    一单位为一米\n数字键盘 7 为上北俯视，选中模型按数字键盘小数点聚焦。V0 > 镜头中选择摄像机，Ctrl+小键盘0 切换。\n每栋楼的父级空物体带资料编号、层数及估算说明。位置和高度属重建估计。各部件为本地网格，可编辑。\n每台相机均有建议宽、高及参考说明，请按相机设置对应出图尺寸。\nS7 → 04 假山与水塔坐落在商街和大学生活动中心之间，位置关系由用户指出，坐标与尺寸为估计。\n设计参考底图，未测绘。详见同目录上一级 打开麦庐园.html 与 05_核对。\n© OpenStreetMap contributors | https://www.openstreetmap.org/copyright | ODbL 1.0\n')
    if STAGE>=5:
        readme.write('Z9 底图校核曲线默认关闭。用数字键盘 7 切到正交俯视，然后点击 Z9 左侧的眼睛。橙色为建筑，蓝色为路，洋红为校界，青色为其他用地。曲线统一放在 Z=65，只作平面核对，默认不会渲染。\n')
        catalog=bpy.data.texts.new('01 · 镜头目录')
        catalog.write('镜头代码 / 名称 / 建议尺寸 / 对照资料 / 出图曝光调整\n')
        for k,c in sorted(cameras.items()):
            catalog.write(f"{c.name}    {c['建议宽']} × {c['建议高']}    {c.get('照片依据','')}     EV {c.get('曝光补偿EV',0):+.2f}\n")
        catalog=bpy.data.texts.new('02 · 建筑目录')
        for k,u in sorted(units.items()):
            catalog.write(f'{k}   {u.label}    {u.floors}\n依据    {u.sources}\n限制    {u.note}\n\n')
    if STAGE>=6:
        from detail6 import layers6,fill6
        fill6(sc);layers6(sc)
        if STAGE>=12:
            import grove12
            grove12.layer(sc)
        if STAGE>=15:
            import season15
            season15.install(sc)
        readme.write(sc['视图层']+'\nJ04 需使用 02 P21 视图层。切换视图层可直接在视口对读，出图时仅勾选对应层。\n')
        readme.write('J01 从图文楼中庭向上看采光顶，J02 观察环廊，J03 核对屋面。只做照片可见局部，层高、柱径和进深估算。\n')
    if STAGE>=7:
        from plaza7 import guide
        guide(sc,readme)
    if STAGE>=8:
        from east8 import guide8
        guide8(sc,readme)
    if STAGE>=9:
        detail9.guide(sc,readme)
    setup_view(sc)
    if STAGE>=10:path=root/'03_全校'/study10.file_name()
    else:path=root/['','01_白模','02_样板','03_全校','03_全校','03_全校','03_全校','03_全校','03_全校','03_全校'][STAGE]/['','麦庐园_v01_两区白模.blend','麦庐园_v02_中轴样板.blend','麦庐园_v03_全校外景.blend','麦庐园_v04_校核修订.blend','麦庐园_v05_全校整合.blend','麦庐园_v06_图文楼与生活区.blend','麦庐园_v07_商业街与生肖广场.blend','麦庐园_v08_商业街东段.blend','麦庐园_v09_店招校门与建筑细部.blend'][STAGE]
    if 'draft' in sys.argv:path=root/'工作'/('draft'+str(STAGE)+'.blend')
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
    print('BUILT',str(path),'time',round(time.time()-start,2),'objects',len(sc.objects),'meshes',len(bpy.data.meshes),'poly',sum(len(m.polygons) for m in bpy.data.meshes),flush=True)

