"""v22 只从重开后的场景取样。与照片比对的投影点不是测量控制点。"""
from math import sin,cos,radians
from mathutils import Vector
from lenses22 import cases,positions
def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    begin=len(tests)
    assert len(cams)==625 and not (set(positions())-set(cams))
    assert all(k in units for k in ('S2.03','S2.C','S2.01','S3.01'))
    assert not any(o.name.startswith('萃庐 · 面向东入口')for o in sc.objects)
    log=[]
    # 经过院外地砖、两处开间、内侧排水和圆庭环道。保持中柱位置，门下净空另行核对。
    for lane in [-1,1]:
        for i in range(5):
            side=lane*(1.25+i*.969)
            title='南' if lane<0 else '北'
            y=-56.066+side
            for z in (8.381,9.482,10.875,11.178):
                ray(f'萃庐{title}跨净空 {i} {z}',(-176.312,y,z),(-196.785,y,z))
            for j in range(16):
                x=-169.144-1.995*j
                floor=f'萃庐{title}跨地面 {i} {j}'
                ray(floor,(x,y,8.304),(x,y,7.902),True)
                o=tests[floor]
                log.append([title,i,j,round(x,3),round(y,3),o['命中坐标'][2] if o['命中坐标']else '',o['相交物'],o['结果']])
    sheet('门廊铺地.csv','开间 纵列 测点 X米 Y米 表面模型Z米 构件 结果',log)
    for i in [-2,0,2]:
        a=radians(.99+i*4.024);x=-237+55.397*cos(a);y=-57+55.397*sin(a)
        for z in (8.58,9.76,11.014):
            ray(f'门廊支承 {i} {z}',(x+1.44,y,z),(x-1.399,y,z),True)
    for i in range(-3,4):
        y=-56.046+i*1.73
        ray(f'门廊上部 {i}',(-180.47,y,15.023),(-182.236,y,15.023),True)
    for i in range(8):
        a=radians(i*45)
        for r in (10.79,14.425,17.376,21.415):
            x=-222+r*cos(a);y=-57+r*sin(a)
            ray(f'内庭分径 {i} {r}',(x,y,8.48),(x,y,7.995),True)
            ray(f'径上留空 {i} {r}',(x,y,8.292),(x,y,10.002))
    for j in range(9):
        a=radians(26.506);r=30.624+j*.363
        for s in (-1.201,0.,1.201):
            x=-222+r*cos(a)-s*sin(a);y=-57+r*sin(a)+s*cos(a);z=8.057+.026+.151*(j+1)
            ray(f'东北梯级踏面 {j} {s}',(x,y,z+.032),(x,y,z-.053),True)
            ray(f'东北梯级净高 {j} {s}',(x,y,z+.044),(x,y,z+1.878))
    ret['萃庐入口与圆庭']=dict(探测数=len(tests)-begin,铺地取点=len(log),说明='校方 2020 年动图第 45 帧用作门廊投影依据。照片中可透过开间看到院落，模型检查中柱与两边通道和阶梯，不据此认定现场净尺寸。')
    begin=len(tests)
    for k,s,x,right,z,yy in (('一教',-1,110.249,119.873,23.81,-135.746),('二教',1,111.918,119.878,20.99,-135.791)):
        for j in range(6):
            h=5.16+j*(z-.95)/5
            for dx in (x+1.242,right-1.337):
                ray(f'{k}外跨角墙 {dx} {j}',(s*dx,yy-.68,h),(s*dx,yy+.53,h),True)
        # 旧版在两桥之间北端错误增设角墙。只在高处取样，避开树池与枝叶。
        for j in range(4):
            h=12.13+j*3.327
            ray(f'{k}北侧视线 {j}',(s*91.39,-133.831,h),(s*77.095,-133.831,h))
        for j in range(3):
            x0=122.12 if s<0 else 122.05
            for shift in (-.861,0,.861):
                h=6.874+3.92*j
                ray(f'{k}靠湖跨廊 {j} {shift}',(s*(x0+shift),-149.056,h),(s*(x0+shift),-130.104,h))
    for k in sorted(set(cases)|set(positions())|{'J23','J25','J26','E22','R04'}):
        o=cams[k];eye=o.matrix_world.translation
        ray('v22 近景 '+k,eye,eye-o.matrix_world.col[2].xyz*.689)
    ret['一教二教院内及机位']=dict(探测数=len(tests)-begin,说明='两处近湖角墙和原北端位置分别取样，复核三层跨廊的纵向留空。近景机位只检近端，遮挡另看渲染。')
    return cases
