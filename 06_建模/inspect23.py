"""从重新打开的工程检查两所学院楼、桥、栏杆与铺地。仅针对列出的采样点。"""
from lenses23 import adjust,cases
from math import hypot,ceil
def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    start=len(tests)
    assert all(k in units for k in ('S3.02','S3.03','S3.L','S3.B'))
    E,N,Z=229.146,-89.7,8.025
    W,S=E-8*4.170,N-3*3.356
    # 天井出入线、立柱和两条低层贯通廊。庭院的反射点不作测量控制。
    for i in range(9):
        for j in (N,S):
            x=E-i*4.17
            ray(f'群庐长廊立柱 {i} {j}',(x-.25,j,Z+1.229),(x+.25,j,Z+1.229),True)
    for i in (1,2):
        for j in (E,W):
            y=N-i*3.356
            ray(f'群庐端廊立柱 {i} {j}',(j,y-.23,Z+1.36),(j,y+.23,Z+1.36),True)
    log=[]
    for j,z in enumerate([Z,Z+3.08,Z+6.865,Z+10.65,Z+14.435]):
        for label,y in [('北',N+1.003),('南',S-.994)]:
            for h in (.46,1.6):ray(f'群庐{label}廊通视 {j} {h}',(W-.58,y,z+h),(E+.63,y,z+h))
            for i in range(10):
                x=W+.475+i*3.568
                key=f'群庐{label}廊楼板 {j} {i}'
                ray(key,(x,y,z+.186),(x,y,z-.242),True)
                res=tests[key]
                log.append([label,j+1,i,round(x,3),round(y,3),res['命中坐标'][2] if res['命中坐标'] else '',res['相交物'],res['结果']])
        for label,x in [('东',E+.939),('西',W-.983)]:
            for h in (.46,1.6):ray(f'群庐{label}廊通视 {j} {h}',(x,N+.868,z+h),(x,S-.798,z+h))
        for label,x in [('东',E),('西',W)]:
            if not j:continue
            for i in range(3):
                y=N-(i+.5)*3.356
                ray(f'群庐{label}端廊扶手 {i} {j}',(x-.19,y,z+1.069),(x+.19,y,z+1.069),True)
    sheet('群庐四周廊板.csv','侧向 楼层 取点 X米 Y米 标高模型Z米 对象 结果',log)
    ray('群庐院心开敞',(213.51,-94.397,8.769),(213.51,-94.397,38.76))
    ray('群庐叠石',(227.37,-91.19,10.74),(227.37,-91.19,8.433),True)
    for i in range(15):
        y=-119.45+.31*(i+.5);z=5.012+(i+1)*(8.025-5.012)/15
        ray('群庐南阶 '+str(i),(206,y,z+.091),(206,y,z-.165),True)
    ret['群庐检点数']=len(tests)-start
    a=len(tests)
    for i in range(5):
        x=224.07+3.789*i
        ray('英庐竖肋 '+str(i),(x,-177.32,20.16),(x,-178.329,20.16),True)
    for x in [223.87,229.17,234.608,249.2]:
        ray(f'英庐临湖墙 {x}',(x,-177.325,18.54),(x,-179.266,18.54),True)
    for z in (8.64,14.672,19.614):
        ray(f'英庐朝湖退台 {z}',(221.432,-178.768,z),(221.432,-185.85,z))
        ray(f'英庐退台后壁 {z}',(221.432,-185.85,z),(221.432,-187.015,z),True)
        ray(f'英庐玻璃梯厅 {z}',(215.,-179.108,z),(215.,-181.026,z),True)
    for j in range(4):
        for k in range(3):
            y=-199.9-(k+.5)*14.23/4
            ray(f'英庐东廊侧向透空 {j} {k}',(231.02,y,4.8+j*4+2.21),(239.268,y,4.8+j*4+2.21))
            if j:ray(f'英庐东廊楼板 {j} {k}',(234,y,4.8+j*4+.451),(234,y,4.8+j*4-.25),True)
        ray(f'英庐东廊南北 {j}',(234.51,-200.24,4.8+j*4+1.063),(234.51,-208.955,4.8+j*4+1.063))
    ray('英庐院心无圆池',(206,-212,5.101),(206,-212,8.421))
    ret['英庐检点数']=len(tests)-a
    a=len(tests)
    bridge=[(216.39,-145.21),(216.39,-150.26),(212.62,-150.26),(212.62,-156.45),(208.43,-156.45),(208.43,-165.94)]
    table=[]
    for i,(p,q) in enumerate(zip(bridge,bridge[1:])):
        dx=q[0]-p[0];dy=q[1]-p[1];l=hypot(dx,dy)
        for s in [-.75,0,.75]:
            for j in range(10):
                t=(j+.5)/10
                x=p[0]+t*dx-dy/l*s;y=p[1]+t*dy+dx/l*s
                k=f'折桥桥面 {i} {j} {s}'
                ray(k,(x,y,5.83),(x,y,5.506),True)
                ray(f'折桥净空 {i} {j} {s}',(x,y,5.736),(x,y,7.436))
                v=tests[k]
                table.append([i,j,s,round(x,3),round(y,3),v['命中坐标'][2]if v['命中坐标']else '',v['相交物'],v['结果']])
    sheet('东湖折桥铺地.csv','桥段 序号 横移 X米 Y米 表面模型Z米 构件 结果',table)
    ret['折桥检点数']=len(tests)-a
    for k in sorted(set(cases)|set(adjust)|{'X13','E08','C07'}):
        c=cams[k];eye=c.matrix_world.translation
        ray('v23 近景 '+k,eye,eye-c.matrix_world.col[2].xyz*.535)
    ret['东湖复核']=dict(探测数=len(tests)-start,说明='检验廊板、通视、石栏桥面和机位近端，不能据此推断建筑真实尺寸或无障碍通行状况。')
    return cases
