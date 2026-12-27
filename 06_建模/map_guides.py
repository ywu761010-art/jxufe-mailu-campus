"""可关闭的平面校核曲线。Z=65 为符号层，不参与地形、测高与默认渲染。"""
from kit import *
NAME='Z9  正北底图校核（点眼睛显示）'
def build():
    raw=json.loads((root/'06_建模/数据/导览数据.json').read_text('utf8'))
    palette.update({'底图建筑':'fc592c','底图道路':'1c70d8','底图边界':'b51d60','底图用地':'00989c'})
    c=bpy.data.collections.new(NAME)
    bpy.context.scene.collection.children.link(c)
    c.hide_render=True
    c['署名']='© OpenStreetMap contributors | https://www.openstreetmap.org/copyright | ODbL 1.0'
    c['使用']='从正上方正交观察，默认隐藏。Z=65 是检查图层，不表示实际标高。'
    for i,a in enumerate(raw['ghost']):
        kind=a['cat']
        col,rad={'边界':('底图边界',1.13),'道路线':('底图道路',.457),'建筑底图':('底图建筑',.674)}.get(kind,('底图用地',.595))
        data=bpy.data.curves.new('OSM '+str(a['id']),'CURVE')
        data.dimensions='3D';data.resolution_u=1;data.bevel_resolution=0;data.bevel_depth=rad
        s=data.splines.new('POLY');p=a['points']
        if p[0]==p[-1]:
            s.use_cyclic_u=True;p=p[:-1]
        s.points.add(len(p)-1)
        for j,(x,y) in enumerate(p):s.points[j].co=(x,y,0.,1.)
        data.materials.append(mat(col))
        name='底图 %s · %s %s'%(str(a['id']),kind,a['name'][:8])
        ob=locate(bpy.data.objects.new(name,data),c,(0,0,65))
        ob['OSM way']=str(a['id']);ob['底图类别']=kind;ob['对应项目']=' '.join(a['ids'])
        ob['来源']='https://www.openstreetmap.org/way/'+str(a['id'])
        ob.visible_shadow=False;ob.hide_select=True
    bpy.context.view_layer.update()
    lc=bpy.context.view_layer.layer_collection.children[NAME]
    lc.hide_viewport=True
    print('GUIDES',len(c.objects),c.hide_render,lc.hide_viewport,flush=True)

