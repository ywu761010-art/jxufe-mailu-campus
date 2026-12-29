"""麦庐园 v10 起的新阶段共用入口。只替换有明确依据的目标，其他专业组仍由原作者模块装配。"""
from modules import *
import lenses10
import json
from pathlib import Path
from collections import defaultdict

STAGES={10:'教学楼与中至大楼',11:'生肖广场与钟楼',12:'学生宿舍与教工公寓',13:'钟楼围沿与生肖两翼',14:'东西商业街与两座食堂',15:'北区宿舍与银杏大道',16:'北区三教中至与第三食堂',17:'一二教与校训中轴',18:'服务中心图书馆与至善广场',19:'荟庐湖侧与西湖',20:'体育馆与田径场西看台',21:'实训大楼与全校机位校订',22:'萃庐环庭与一二教连廊',23:'群庐天井与英庐东湖',24:'三教南园与老子像'}
def stage_name():return f'{STAGE} {STAGES[STAGE]}'
def file_name():return f'麦庐园_v{STAGE}_{STAGES[STAGE]}.blend'
items={}
parts=defaultdict(list)
newgroups={}
def declare(k,ids,seen,limit,views,version=10,grade='本楼实景与航拍'):
    if k in items:raise ValueError('重复声明 '+k)
    u=units[k];u.sources=' '.join(dict.fromkeys((u.sources+' '+ids).split()))
    u.note=f'v{version} {grade}。{seen}。估计或待核项包括{limit}。'
    items[k]=dict(ver=version,src=ids,obs=seen,est=limit,cams=views,grade=grade)
def collection(u,label):
    k=u.key
    if k in newgroups and hasattr(u,"container"):
        if not u.container:
            c=subgroup((u.zone,'site',k),k+'  '+u.label,group(u.zone,u.cat))
            p=bpy.data.objects.new(k+' · '+u.label,None)
            c.objects.link(p);p.location=(*u.xy,u.base)
            p.empty_display_size=.783;p.empty_display_type='PLAIN_AXES'
            p['编号']=k;p['名称']=u.label;p['资料']=u.sources;p['估算与偏差']=items[k]['est']
            u.container=(c,p)
        col,p=u.container
    else:col,p=unitgroup(u)
    item=items[k];v=item['ver']
    c=subgroup((k,'study',v),f'{k} │ {v} '+STAGES[v],col)
    dest=subgroup((k,'study',v,label),k+' │ '+label,c)
    p['复查阶段']=f'v{v}';p['证据范围']=item['grade'];p['建议镜号']=item['cams']
    return dest,p
def piece(u,g,layer,name,bev=0,src=None,limit=None):
    if not g.v:return None
    k=u.key
    i=items[k];col,p=collection(u,layer)
    prop={'阶段':f"v{i['ver']}",'参考':src or i['src'],'形制依据':i['obs'],'估算':limit or i['est'],'部位':name,'分层':layer}
    o=g.finish(f'{k} │ {name}',col,p,bevel=bev,prop=prop)
    parts[k].append((o.name,layer,prop['参考'],prop['估算'],len(g.v),len(g.f)))
    return o
def prepare():
    import lecture10
    lecture10.declare_all()
    import north10
    north10.declare_all()
    if STAGE>=11:
        import clock11
        clock11.prepare()
    if STAGE>=12:
        import residence12
        residence12.prepare()
    if STAGE>=13:
        import court13
        court13.prepare()
    if STAGE>=14:
        import market14
        market14.prepare()
    if STAGE>=15:
        import quarter15
        quarter15.prepare()
    if STAGE>=16:
        import campus16
        campus16.prepare()
    if STAGE>=17:
        import lecture17
        lecture17.prepare()
    if STAGE>=18:
        import reading18
        reading18.prepare()
    if STAGE>=19:
        import lake19
        lake19.prepare()
    if STAGE>=20:
        import sport20
        sport20.prepare()
    if STAGE>=21:
        import research21
        research21.prepare()
    if STAGE>=22:
        import courts22
        courts22.prepare()
    if STAGE>=23:
        import lakeside23
        lakeside23.prepare()
    if STAGE>=24:
        import garden24
        garden24.plan()
        import northwall24
        northwall24.plan()
def redrawn(key):
    if STAGE>=23 and key in ('S3.02','S3.03'):return True
    if STAGE>=21 and key=='N4.01':return True
    if STAGE>=20:
        import sport20
        if key in sport20.REPLACE:return True
    if STAGE>=19:
        import lake19
        if key in lake19.REPLACE:return True
    if STAGE>=17:
        import lecture17
        if key in lecture17.REPLACE:return True
    if STAGE>=16:
        import campus16
        if key in campus16.REPLACE:return True
    if STAGE>=15:
        import quarter15
        if key in quarter15.REPLACE:return True
    if STAGE>=14 and key in ('S5.03','S6.04'):return True
    return key in ('S2.01','S3.01','N1.01') or (STAGE>=12 and (items.get(key,{}).get('ver')==12 or items.get(key,{}).get('residence')))
def replace(u):
    if STAGE>=23 and u.key in ('S3.02','S3.03'):
        import lakeside23
        lakeside23.build(u)
        return True
    if STAGE>=21 and u.key=='N4.01':
        import research21
        research21.build(u)
        return True
    if STAGE>=20:
        import sport20
        if u.key in sport20.REPLACE:
            sport20.build(u)
            return True
    if STAGE>=19:
        import lake19
        if u.key in lake19.REPLACE:
            lake19.build(u)
            return True
    if STAGE>=17:
        import lecture17
        if u.key in lecture17.REPLACE:
            lecture17.build(u)
            return True
    if STAGE>=16:
        import campus16
        if u.key in campus16.REPLACE:
            campus16.build(u)
            return True
    if STAGE>=15:
        import quarter15
        if u.key in quarter15.REPLACE:
            quarter15.build(u)
            return True
    if STAGE>=14 and u.key in ('S5.03','S6.04'):
        import halls14
        halls14.build(u)
        return True
    if STAGE>=12 and (items.get(u.key,{}).get('ver')==12 or items.get(u.key,{}).get('residence')):
        import residence12
        residence12.build(u)
        return True
    if u.key in ('S2.01','S3.01'):
        import lecture10
        lecture10.build(u)
        return True
    if u.key=='N1.01':
        import north10
        north10.third(u)
        return True
    return False
def plants(trees):
    import lecture10
    lecture10.court_trees(trees)
    import north10
    north10.move_trees(trees)
    if STAGE>=12:
        import grove12
        if STAGE>=14:
            import market14
            market14.planting(trees)
        if STAGE>=15:
            import quarter15
            quarter15.planting(trees)
        if STAGE>=16:
            import campus16
            campus16.planting(trees)
        if STAGE>=17:
            import lecture17
            lecture17.planting(trees)
        if STAGE>=18:
            import reading18
            reading18.planting(trees)
        if STAGE>=19:
            import lake19
            lake19.planting(trees)
        if STAGE>=20:
            import sport20
            sport20.planting(trees)
        if STAGE>=21:
            import research21
            research21.planting(trees)
        if STAGE>=22:
            import courts22
            courts22.planting(trees)
        if STAGE>=23:
            import lakeside23
            lakeside23.planting(trees)
        grove12.scale_trees(trees)
def views(camera):
    lenses10.add(camera)
    if STAGE>=11:
        import lenses11
        lenses11.add(camera,cameras)
    if STAGE>=12:
        import lenses12
        lenses12.add(camera,cameras)
    if STAGE>=13:
        import lenses13
        lenses13.add(camera,cameras)
    if STAGE>=14:
        import lenses14
        lenses14.add(camera,cameras)
    if STAGE>=15:
        import lenses15
        lenses15.add(camera,cameras)
    if STAGE>=16:
        import lenses16
        lenses16.add(camera,cameras)
    if STAGE>=17:
        import lenses17
        lenses17.add(camera,cameras)
    if STAGE>=18:
        import lenses18
        lenses18.add(camera,cameras)
    if STAGE>=19:
        import lenses19
        lenses19.add(camera,cameras)
    if STAGE>=20:
        import lenses20
        lenses20.add(camera,cameras)
    # 旧 R03 视线随一教的近轴连廊平移，避免落入新柱子中。
    cameras['R03'].location.x=-73.16
    if STAGE>=21:
        import lenses21
        lenses21.add(camera,cameras)
    if STAGE>=22:
        import lenses22
        lenses22.add(camera,cameras)
    if STAGE>=23:
        import lenses23
        lenses23.add(camera,cameras)
    if STAGE>=24:
        import lenses24
        lenses24.add(camera,cameras)
def finish(sc):
    import north10
    if STAGE<16:north10.business(units['N1.02'])
    if STAGE>=11:
        import clock11
        clock11.finish()
    if STAGE>=12:
        import residence12
        residence12.finish(sc)
    if STAGE>=13:
        import court13
        court13.finish()
    if STAGE>=14:
        import market14
        market14.finish(sc)
    if STAGE>=15:
        import quarter15
        quarter15.finish(sc)
    if STAGE>=16:
        import campus16
        campus16.finish(sc)
    if STAGE>=17:
        import lecture17
        lecture17.finish(sc)
    if STAGE>=18:
        import reading18
        reading18.finish(sc)
    if STAGE>=19:
        import lake19
        lake19.finish(sc)
    if STAGE>=20:
        import sport20
        sport20.finish(sc)
    if STAGE>=21:
        import research21
        research21.finish(sc)
    if STAGE>=22:
        import courts22
        courts22.finish(sc)
    if STAGE>=23:
        import lakeside23
        lakeside23.finish(sc)
    if STAGE>=24:
        import garden24
        garden24.finish(sc)
    # 只调整新增材质。旧版商街、钟面、植被配色不受此处影响。
    for k,rough in (('floor10',.336),('hall10',.409),('pond10',.16),('post10',.482),('cap10',.367),('glassSky10',.175),('glassReflect10',.168)):
        if k not in materials:continue
        shader=materials[k].node_tree.nodes.get('Principled BSDF')
        shader.inputs['Roughness'].default_value=rough
    for k,strength in [('ntMirror10',.91),('ntMirrorShade10',.68),('glassReflect10',.211),('glassSky10',.178)]:
        if k not in materials:continue
        shader=materials[k].node_tree.nodes.get('Principled BSDF')
        shader.inputs['Emission Color'].default_value=shader.inputs['Base Color'].default_value
        shader.inputs['Emission Strength'].default_value=strength
    data={}
    for k,row in items.items():
        u=newgroups.get(k) or units[k]
        assert len(parts[k]),k
        data[k]=dict(**row,key=k,title=u.label,floors=u.floors,xy=list(u.xy),base=u.base,units=u.sources,parts=parts[k],
                     blocks=[dict(name=b.name,form=b.form,ab=list(b.ab),h=b.h,n=b.n,z=b.z) for b in u.blocks])
    dest=root/'工作' if 'draft'in sys.argv else root/f'05_核对/v{STAGE}'
    dest.mkdir(parents=True,exist_ok=True)
    (dest/f'构件_v{STAGE}.json').write_text(json.dumps(data,indent=1,ensure_ascii=False)+'\n',encoding='utf8')
    sc['逐栋校对']=' | '.join(k+' '+data[k]['title'] for k in items)
    print('T10_PARTS',[(k,len(v),sum(p[-1] for p in v))for k,v in parts.items()],flush=True)
def intro(t):
    t.write(f'v{STAGE} 麦庐园 · {STAGES[STAGE]}\n')
    if STAGE>=24:t.write('B55 由横路看老子像，B56 正对题名，B57 核对二栋转角。D42–D44 复看灰红铺地、路灯和绿篱。近景据 F132–F138 估绘，未作扫描。\n')
    if STAGE>=23:t.write('R17 以栏廊柱列定天井比例，R16 核对湖畔楼翼，Y13 看透空廊桥，Y18 看棕榈和铺地。旧照片无法确定现状，均为米制估绘。\n')
    if STAGE>=22:t.write('K21–K30 复核萃庐的两开间通口、内院、楼梯和环廊。K31–K36 复核两所教学楼的内院。R15、J24、L08 与对应照片取向一致，尺寸仍按照片估计。\n')
    if STAGE>=21:t.write('I21–I30 实训大楼和邻楼对位，B21、B39、B41、B45、B46 核对不同方向的现场远景。I31、I32 为北区新宿舍共厅外的灰砖路。I33、I34 为北区教学路两侧树池和停车带。工程中的高度、楼间距与取景点均属估计。\n')
    if STAGE>=15:t.write('D21–D54 六七号门、银杏大道和宿舍。冬季相机用 05 层，保留 01 秋叶。台账按楼单列，位置按校图。\n')
    if STAGE>=16:t.write('B21–B54 三教南西北面、中至与第三食堂。B55–B60 老子像按圈定位置移到横路内侧，正面朝向 B55 的画面下方。入口、檐口高度与车位数量均为估算。\n')
    if STAGE>=17:t.write('J21–37 一二教，J38–43 中轴，J44–54 俯视与细节。拍摄日二教近池有浅水；一教水量待核。\n')
    if STAGE>=18:t.write('Q31–54　教工五栋和楼前车道、大学生服务中心、图书馆西侧条石路与至善广场。两面题字共用一方石身。\n')
    if STAGE>=19:t.write('H31–39 荟庐和西湖的九组实景视角，H40–54 石拱、星纹阶座、院落入口与立面检查。建筑与水位均未经测量。\n')
    if STAGE>=20:t.write('W21–43 对照 F079–101，W44–60 复看体育馆三跨东面、台下通道与前后墙、旗台和移动球门。W57 白楼归属为推定。梯数、外围门位与标高待核。\n')
    if STAGE>=14:t.write('S21–40 西街两层与楼梯，S41–43 一食堂，S44–52 东街，S53–55 二食堂，S56 后为专项复查。店招逐块查 14 · 商街店招与出处。\\n'.replace('\\n','\n'))
    if STAGE>=12:t.write('V01–12 南区学生宿舍，V13–22 北区学生宿舍，V23–27 教工公寓，V28 起为照片复位和专项镜头。按楼号和部位分组，相同构件共享网格，单独编辑前可单用户化。北区新宿舍遵照方案估绘。\n')
    if STAGE>=13:t.write('N01–08 现场补拍的围沿与塔身，N09 起为两组六尊和街口。N21–32 逐座观察，镜头按座位编排。总球数、背面和尺寸仍有推定。\n')
    elif STAGE>=11:t.write('Z01–07 钟楼及池墙，Z08–10 马蛇龙及半圆，Z11–22 十二尊逐一观察。P25_06 图外的五尊按同组风格估画。旧 K05、B08 调整为新视点。\n')
    t.write('L01、02 为明德广场两侧航拍复位，L03–06、09 一教，L07–08、10 二教，L11–15、19–20 三教，L16–17、21 中至，L18 远观。旧版视角保留。按 02 建筑目录定位。\n')
    t.write('资料时间不等于拍摄时间。楼号、入口、窗格的证据范围逐楼记录。没有测绘标定的尺寸及背面均属重建估计。\n')
    if STAGE>=13:t.write('照片仅作私下核对，目录不含私人图像。以本阶段分项复查为准。\n')
    else:t.write('商街店招沿用第九版，等待新照片。以下历史阶段的说明请结合最新台账使用。\n\n')
