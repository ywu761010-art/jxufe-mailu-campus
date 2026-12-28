"""现场照片修订后，在重开的工程上核对钟楼四边和生肖两翼。"""
import math
from mathutils import Vector
import arc11,arc13 as A

def audit(sc,cams,pl,ray,ret,sheet,span):
    from lenses13 import cases
    row=[]
    for side,names in [('北','猪狗鸡猴羊马'),('南','蛇龙兔虎牛鼠')]:
        points=[pl[n].matrix_world.translation for n in names]
        assert all((p.y-A.CENTER[1])*(1 if side=='北'else -1)>0 for p in points)
        for i,n in enumerate(names):
            p=points[i]
            near=math.dist(points[i-1],p) if i else None
            if near:assert 2.23<near<3.02
            pts=[o.matrix_world@Vector(v)for o in (pl[n],pl[n].children[0])for v in o.bound_box]
            bottom=min(x.z for x in pts);top=max(x.z for x in pts)-A.Z
            assert abs(top-A.CROWNS[n])<.002,(n,top)
            assert bottom<A.Z
            ray('方座脚下检验 '+n,(p.x,p.y,A.Z+.07),(p.x,p.y,A.Z-.022),True)
            ray('铺地向下检验 '+n,(p.x-.73,p.y,A.Z+.079),(p.x-.73,p.y,A.Z-.026),True)
            row.append([side,i+1,n,round(p.x,4),round(p.y,4),round(p.z,4),round(top,4),round(near,4)if near else '',pl[n]['依据']])
    sheet('街口与两翼.csv','侧别 从北向南组内序号 模型名称 中心X 中心Y 座底Z 总高米 同侧前一座心距米 现场及历史',row)
    snake=pl['蛇'];horse=pl['马']
    centers=math.dist(snake.matrix_world.translation,horse.matrix_world.translation)
    def limit(o):
        objects=[o,o.children[0]]
        return min(abs((ob.matrix_world@v.co).y-A.CENTER[1])for ob in objects for v in ob.data.vertices)
    clear=limit(snake)+limit(horse)
    assert clear>4 and centers>4.8
    for h in (.17,.54,1.09,1.63):
        for dy in (-2.,-1.,0.,1.,2.):
            ray(f'街口穿视 {dy} {h}',(7.,A.CENTER[1]+dy,A.Z+h),(32.,A.CENTER[1]+dy,A.Z+h))
    ret['生肖排列']=dict(分组='从塔向东，北六、入口、南六。整体朝塔展开，座心并非一个等距半圆。',方座=12,
        马蛇座心距离米=round(centers,4),马蛇之间最小横向净距米=round(clear,4),方座及像外接圆间距下限米=round(min(span),4),
        结论='按足底、方座和雕像网格测算，未计临时立牌。图中辨识与序位推断分开。')
    for i in range(4):
        a,b=[(1,0),(0,1),(-1,0),(0,-1)][i]
        def local(x,y,z):
            return arc11.scale((-16.+x*a-y*b,298.5+x*b+y*a,5.55+z))
        face='东北西南'[i]
        for title,x,y,hit in [('弧中',6.51,0,True),('弧外',6.77,0,False),('折直段',3.81,3.34,True),
                              ('方角',3.85,3.85,True),('退回旧方角',4.41,4.41,False),('弧外缺口',4.611,3.1,False)]:
            ray(face+title,local(x,y,1.1),local(x,y,.701),hit)
        ray(face+'莲瓣石球',local(A.BALL,0,2.06),local(A.BALL,0,1.195),True)
        ray(face+'钟面',local(2.37,0,10.427),local(.74,0,10.427),True)
        ray(face+'干铺地以上',local(2.85,.642,.737),local(2.85,.642,.349))
        ray(face+'干铺地',local(2.85,.642,.344),local(2.85,.642,.265),True)
        for y,h,hit in [(0,2.076,False),(.077,2.073,False),(-.153,2.164,True),(.161,1.863,False),
                        (.167,2.564,False),(.42,1.862,True),(0,1.279,True)]:
            ray(f'塔基{face}工形孔 偏{y}/高{h}',local(1.823,y,h),local(-1.823,y,h),hit)
    paving=next(o for o in sc.objects if o.name.startswith('新民 │ 砖地与石嵌条'))
    byname={}
    for f in paving.data.polygons:
        k=paving.material_slots[f.material_index].material.name.split(' · ')[0]
        if k not in byname:byname[k]=[]
        if len(byname[k])<16:byname[k].append(round((paving.matrix_world@f.center).z,4))
    heights={k:max(v) for k,v in byname.items()}
    assert heights['砖下砂浆13']<min(heights[k]for k in heights if k.startswith('红砖'))<heights['缝石13'],heights
    ret['砖面高程']=heights
    ret['围沿']=dict(墙顶高出铺地米=round(.8*(A.WALL_TOP-.275),3),转折坐标距中心米=round(.8*A.EDGE,3),
        四弧最大半径米=round(.8*(A.RC+A.R),3),球色='南灰，东白，北浅杏。西侧远球按位置推定，数量未现场清点。',
        铺面='现场无水。反光来自石板着色器，未建水面。')
    return cases
