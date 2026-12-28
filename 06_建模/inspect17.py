"""一二教通行、圆洞边界、柱、池底、林道和铺地收边。"""
from lenses17 import cases
import math
def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    result=dict(cases)
    from registration10 import cases as prior
    # L01–02 保持原相机，观察点随建筑新檐线移动。
    for key in ['L01','L02']:
        ref,dims,pts,*_=prior[key]
        shifted={'近池翼西北檐':(54.67,-156.744,21.854),'近池翼西南檐':(54.67,-169.432,21.954),
            '临池翼西南端':(54.67,-169.432,21.954),'西池外缘':(-36.427,-177.745,5.621),'东池外缘':(36.427,-177.745,5.621),'池角':(36.427,-166.272,5.621)}
        result[key]=(ref,dims,[(n,*shifted.get(n,(a,b,c)),*p)for n,a,b,c,*p in pts])
    for sign in (-1,1):
        label='一教'if sign<0 else '二教'
        x=sign*70.96
        for i in range(16):
            for j,rad in enumerate([2.237,2.556]):
                a=math.pi*i/8;y=-171.691+rad*math.cos(a);z=16.14+rad*math.sin(a)
                ray(f'{label}圆墙边界 {i} {j}',(x-.281,y,z),(x+.281,y,z),j==1)
        dx=55.504 if sign<0 else 55.064
        for j in range(4):
            X=(dx+j*3.894)*sign
            for z in (6.15,14.235,20.11):
                ray(f'{label}银柱 {j} {z}',(X,-169.44,z),(X,-168.56,z),True)
        for x0,y in [(40.94,-174.044),(38.721,-169.483)]:
            name=f'{label}水位 {x0}'
            hit=ray(name,(x0*sign,y,5.201),(x0*sign,y,5.095),sign>0)
            if sign>0 and hit:assert '浅水' in tests[name]['相交物']
            ray(f'{label}池底 {x0}',(x0*sign,y,5.073),(x0*sign,y,4.995),True)
        for i in range(6):
            y=-264+(i+.51)*(68/6);z=.8*i
            for j in (-1,1):
                x=(22.31+j*1.02)*sign
                ray(f'凹池 {sign} {i} {j}',(x,y,z+1.241),(x,y,z+.385))
                ray(f'干底 {sign} {i} {j}',(x,y,z+.373),(x,y,z+.108),True)
            ray(f'阶台 {sign} {i}',(14*sign,y,z+1.107),(14*sign,y,z+.811),True)
            ray(f'步行带 {sign} {i}',(14*sign,y-4,z+1.983),(14*sign,y+4,z+1.983))
    for i in range(-3,4):
        y=-145.54+i*.216
        for z in (5.854,6.32,7.081):
            ray(f'西口穿院 {i} {z}',(-157.4,y,z),(-82.544,y,z))
    for j in (-.63,0,.63):
        ray(f'右坡道 {j}',(-144.63,-153.466+j,6.077),(-132.91,-153.466+j,6.391))
    for i in range(4):
        ray(f'一教浅碑 {i}',(-32.55,-171.914+(i-1.5)*2.176,6.208),(-35.,-171.914+(i-1.5)*2.176,6.208),True)
    for x in (-118,-54,44,115):
        y=-273.831-.01275*(x+.84)if x<-.84 else -273.83
        ray(f'门内车道 {x}',(x,y,.187),(x,y,.137),True)
    for key in list(cases)+['J21','J22','J38','J39','J43']:
        camera=cams[key]
        eye=camera.matrix_world.translation;u=camera.matrix_world.col[2].xyz
        ray(f'现场机位 {key}',eye,eye-u*.657)
    for d in (-.52,.52):
        ray(f'林下路 {d}',(-187.227,-138.132+d,6.263),(-168.76,-142.47+d,6.263))
    stalls=[o for o in sc.objects if o.get('编号')=='SB13' and o.get('示意车型')]
    assert len(stalls)>=10 and all(o.matrix_world.translation.y>-143.44 for o in stalls)
    ret['西口']=dict(示意两轮车=len(stalls),序列='从西湖侧朝东看，停放在左侧。中央与右坡道分别检验，数量非普查值。')
    ret['一二教']=dict(现场镜头=list(cases),朝向='近轴与西湖侧均检查。银柱、圆洞和池岸目视估计，水面限于拍摄时二教近段。')
    return result
