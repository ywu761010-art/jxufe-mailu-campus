"""住区遮挡复查。公寓常态保留全部树木，第三层只用于验收/方案及开工照片。"""
from pathlib import Path
import csv,sys,bpy
from mathutils import Vector
NAME='03 建筑核对 · 暂隐乔木'
HIST='04 旧照核对 · 暂隐乔木及四栋新宿舍'
new_blocks=('N4.05','N4.06','N4.09','N4.10')
compare={'V34':NAME,'V36':NAME,'V37':HIST}
def layer(sc):
    if NAME in sc.view_layers:return
    # R39 地面构件原归入乔木组。将树穴和落叶另列，确保第三层只隐藏逐树台账中的对象。
    old=bpy.data.collections.get('R39 │ 银杏主路 · N2')
    if old:
        col=bpy.data.collections.new('R39 │ 银杏主路 · 贴地构件')
        next(c for c in sc.collection.children if c.name.startswith('N2 ')).children.link(col)
        for o in list(old.objects):
            if o.name.startswith('R39 │ 银杏主路 · '):
                col.objects.link(o)
                old.objects.unlink(o)
    for name in (NAME,HIST):
        other=sc.view_layers.new(name)
        other.use=False
        def choose(lc):
            if (lc.name=='S1 │ 12 至善 · 横臂灯 P21' or lc.name.endswith(('05 乔木','08 静庐西侧竹林'))
                or (name==HIST and lc.name.split(' ')[0] in new_blocks)):
                lc.exclude=True
                return
            if lc.name.startswith('Z9 '):lc.hide_viewport=True
            for child in lc.children:choose(child)
        choose(other.layer_collection)
    for o in sc.objects:
        if o.type=='CAMERA' and o.get('镜号') in compare:
            dest=compare[o['镜号']]
            o['建议视图层']=dest
            o['照片依据']+=' 建议使用 '+dest+'。'
    sc['视图层']+=' V34、36 用 03 层暂隐乔木及竹林。V37 用 04 层另隐 N4.05、06、09、10，便于对照施工时期旧楼。其余场景不回退年份。V14、43、46 可看常态。'
    bpy.context.view_layer.update()
def scale_trees(trees):
    # 不改变树木总数或种类。P20_08 向一食堂转身，多数树梢低于三楼，
    # P20_09 前景有低矮棚和行道小乔木。旧版两侧部分 12–15 m 树冠盖到了二层以上。
    stats=[]
    for zone,kind,x,y,h,name in trees.plantlog:
        o=bpy.data.objects[name];limit=0;aspect=1
        area=''
        if -172.1<x<-153.1 and 279.28<y<324.01:
            area='一食堂前'
            if abs(x+170.17)<.4:
                limit=4.47+abs(y-303)*.051;aspect=.791
                if abs(y-302.5)<1 or abs(y-288.56)<1:limit=2.96;aspect=.74
            else:
                limit=4.55+abs(y-301)*.075;aspect=.744
                if abs(y-309.29)<1:limit=2.622;aspect=.762
        elif -203<x<-171 and 325.9<y<329:
            area='静庐 B 南侧';limit=5.37+int(abs(x))%4*.4;aspect=.93
        elif -170.34<x<-151.3 and 329<y<346:
            area='静庐院口';limit=5.228;aspect=.795
        elif 28<x<110 and 322.1<y<325.04:
            area='二食堂前排';limit=4.188+int(x)%4*.269;aspect=.916
            if 60<x<81:limit=2.668+int(x)%3*.298
        elif 34<x<112 and 336.4<y<338.9:
            area='祥庐南侧';limit=5.946+int(x)%4*.382;aspect=.911
        elif -33<x<-5 and 321.9<y<339.5:
            area='静庐 A 东角';limit=6.566+int(-x)%3*.516;aspect=.882
        if not limit or h<=limit:continue
        ratio=limit/h
        o.scale=Vector((o.scale.x*ratio*aspect,o.scale.y*ratio*aspect,o.scale.z*ratio))
        o['住区参考']='P20_08 及 P20_09 食堂入口，P20_06 广场。树种与高度为景观近似。'
        stats.append([name,x,y,h,round(limit,2),area])
    by={r[0]:r[4] for r in stats}
    for row in trees.plantlog:
        if row[5] in by:row[4]=by[row[5]]
    path=Path(__file__).resolve().parents[1]/('工作' if 'draft' in sys.argv else '05_核对/v'+sys.argv[sys.argv.index('--')+1])
    path.mkdir(parents=True,exist_ok=True)
    with (path/'树高调整.csv').open('w',encoding='utf-8-sig',newline='') as fil:
        writer=csv.writer(fil);writer.writerow(['树名','X','Y','原估高m','调整估高m','区段']);writer.writerows(stats)
    print('V12_TREES',len(stats))
