"""体育馆东立面、田径场、西看台。直接在重开的文件中找实际门洞、踏步、旗杆和文字。"""
from lenses20 import cases
from mathutils import Vector
from math import dist
def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    z=7.8
    assert all(k in units for k in ('S4.03','S4.04','R02','R38','S4.T'))
    assert set(cases)=={f'W{k}' for k in range(21,44)}
    base=len(tests);log=[]
    def sample(label,a,b,hit=False):
        return ray(label,(*a[:2],z+a[2]),(*b[:2],z+b[2]),hit)
    def plate(label,x,y,h,height=1.908):
        sample(label+' 踏面',(x,y,h+.054),(x,y,h-.067),True)
        sample(label+' 上方',(x,y,h+.058),(x,y,h+height))
        q=tests[label+' 踏面']
        log.append([label,round(x,4),round(y,4),round(z+h,4),*q['命中坐标'][2:],q['相交物']])
    def steps(label,x,y0,y1,h0,h1,n,swap=False):
        for i in range(n):
            y=y0+(y1-y0)*(i+.5)/n;h=h0+(h1-h0)*(i+1)/n
            plate(f'{label} {i+1}',*((y,x) if swap else (x,y)),h)
    for i in range(21,61):
        k=f'W{i}';camera=cams[k];eye=camera.matrix_world.translation
        ray(k+' 取景近端',eye,eye-camera.matrix_world.col[2].xyz*.573)
    # 东面南端双梯在地面层卷帘门上方汇合。
    c=-54.059;rest=3.0905
    for s in (-1,1):
        steps(f'南馆外梯下段 {s}',145.081,c+s*12.747,c+s*9.14,1.006,rest,12)
        steps(f'南馆外梯上段 {s}',145.081,c+s*7.327,c+s*3.72,rest,5.175,12)
        plate(f'南馆半层平台 {s}',145.081,c+s*8.2335,rest)
        plate(f'南馆门前平台 {s}',145.081,c+s*1.641,5.175)
        for h in (1.121,2.617):
            y=c+s*.746
            sample(f'南馆车道 {s} {h}',(155.21,y,h),(144.172,y,h))
            sample(f'南馆卷帘 {s} {h}',(144.171,y,h),(143.436,y,h),True)
    for i in range(5):plate(f'蓝牌门前台阶 {i+1}',143.68+1.281+(i+.5)*.331,-74.30,1.006-.137*(i+1))
    # 车口前坡、梁下与里面第一段，分开检测横截面。
    for j in range(-2,3):
        y=27.249+j*1.044
        for h in (.854,2.3,3.912):
            sample(f'车口坡道至内侧 {j} {h}',(155.771,y,h),(141.375,y,h))
        sample(f'车口上梁 {j}',(145.114,y,4.373),(143.996,y,4.373),True)
        sample(f'室内示意止点 {j}',(141.35,y,1.377),(140.586,y,1.377),True)
    for x,y in [(144.917,37.941),(141.867,106.948)]:
        sample('北馆小门前 '+str(y),(x+1.355,y,2.711),(x+.144,y,2.711))
        sample('北馆小门扇 '+str(y),(x+.132,y+.176,2.711),(x-.247,y+.176,2.711),True)
    steps('北馆外梯下段',145.53,80.701,77.103,1.295,3.523,13)
    steps('北馆外梯上段',145.53,75.848,72.166,3.523,5.751,13)
    plate('北馆半层平台',145.53,76.466,3.529)
    for i in range(13):plate(f'北馆走台 {i}',145.53,41.272+2.47*i,5.751)
    # 面西看，左为南，右为北。验证字在对应入口，且正面向外。
    def label(part,txt,p,n):
        q=[o for o in sc.objects if part in o.name and o.get('文字')==txt]
        assert len(q)==1,(part,txt,[o.name for o in q])
        center=q[0].matrix_world.translation
        assert dist(center,(*p[:2],z+p[2]))<.121,(part,txt,center)
        assert q[0].matrix_world.col[2].xyz.normalized().dot(Vector(n))>.999,(txt,n)
        ray(txt+' 字面通视',center+Vector(n)*.048,center+Vector(n)*.213)
    for s in (-1,1):
        end=152 if s<0 else 264
        key='2号出口' if s<0 else '3号出口'
        label(key,key,(174.794,210+s*15.607,2.624),(1,0,0))
        if s<0:label('男卫生间标志','男',(169.261,151.051,1.783),(0,-1,0))
        else:label('女卫生间标志','女',(171.165,264.135,2.096),(0,1,0))
        for h in (.532,1.437,2.105):
            for a in (14.812,15.211,15.557):
                y=210+s*a
                sample(f'{key} 穿视 {a} {h}',(178.13,y,h),(167.116,y,h))
        y=210+s*15.607
        sample(key+' 过梁',(175.631,y,2.715),(174.381,y,2.715),True)
        sample(key+' 栅门横杆',(169.811,y+s*.65,1.488),(168.398,y+s*.65,1.488),True)
        sample(key+' 顶盖',(171.762,y,2.507),(171.762,y,3.303),True)
        steps('上台红梯 '+key,176.214,210+s*12.826,210+s*7.961,.206,3.193,17)
        steps('端部固定梯 '+key,end+s*.477,172.892,175.415,.206,1.814,10,True)
        plate('端梯平台 '+key,175.616,end+s*.477,1.814)
        x=170.112 if s<0 else 170.339
        sample(key+' 同侧门洞',(x,end+s*1.377,1.292),(x,end-s*.444,1.292))
        sample(key+' 同侧门底',(x,end-s*.461,1.292),(x,end-s*.781,1.292),True)
    for x in (169.092,172.056):
        for y in (-12.642,-4.214,4.214,12.642):
            sample(f'棚下支柱 {x} {y}',(x+.761,210+y,7.131),(x-.147,210+y,7.131),True)
    poles=[]
    for j,h in enumerate((14.21,15.575,14.21)):
        y=209.924+(j-1)*1.783
        sample('第%d根旗杆'%j,(273.98,y,h-.283),(272.85,y,h-.283),True)
        sample('第%d根杆顶'%j,(273.063,y,16.78),(273.063,y,h-.233),True)
        q=tests['第%d根杆顶'%j]
        poles.append(q['命中坐标'][2]if q['命中坐标'] else 0)
    assert poles[1]>poles[0]+.9 and abs(poles[2]-poles[0])<.006,poles
    for i,c in enumerate('为祖国健康工  十年'):
        y=210.828+(4-i)*7.51
        sample(f'东侧红牌 {i+1}',(275.31,y,1.488),(275.756,y,1.488),True)
        if c!=' ':label('围栏字牌',c,(275.55,y,1.554),(-1,0,0))
    assert len([o for o in sc.objects if '围栏字牌'in o.name and '文字'in o])==8
    for i in (1,2):
        movable=[o for o in sc.objects if f'南端蓝色移动梯 {i} 'in o.name]
        assert len(movable)==2 and all(any(k in o.name for o in movable) for k in ('侧栏','梯板和脚轮')),[o.name for o in movable]
    for y in (130,140,168,210,252,276,284):
        for x in (178.226,179.365,187.286):
            sample(f'西侧直道 {y} {x}',(x,y,.202),(x,y,.158),True)
            sample(f'西侧跑道上方 {y} {x}',(x,y,.244),(x,y,1.953))
    import way20
    for y in (115.,119.792,137.,162.,184.,212.,240.,266.,282.,299.):
        x=way20.center(y)
        for j in (-1.14,0.,1.14):
            sample(f'场外步道净空 {y} {j}',(x+j,y,.272),(x+j,y,2.084))
            name=f'步道连续 {y} {j}'
            sample(name,(x+j,y,.248),(x+j,y,.022),True)
            assert tests[name]['相交物'].startswith('R38'),tests[name]
    # 北向过渡段随地形下落，读取可见表面，避免陆地插值盖住步道。
    for y in (301.,304.,306.,307.,315.,319.,322.):
        for a in (-1.15,0.,1.15):
            x=way20.center(y)+a;name=f'场外北段 {y} {a}'
            sample(name,(x,y,.379),(x,y,-2.632),True)
            assert tests[name]['相交物'].startswith('R38'),tests[name]
    for x in (170.217,174.377,189.,201.16,231.573,258.,271.624):
        y=308.7 if x>=173. else 305.755+(x-168.426)*2.945/(173.-168.426)
        name=f'北段接驳 {x}'
        sample(name,(x,y,.364),(x,y,-2.637),True)
        assert tests[name]['相交物'].startswith('R59'),tests[name]
    for y in (259.,262.,265.,272.,279.,290.,299.):
        for x in (159.155,163.111,166.827):
            name=f'看台北侧路面 {x} {y}'
            sample(name,(x,y,.305),(x,y,.027),True)
            # x=163.179、y=270.441 为尚智路东端，南北各四米内多出交叉口面层。
            expected='R06' if x<163.17 and abs(y-270.441)<3.95 else 'R02'
            v=tests[name]
            assert v['相交物'].startswith(expected) and abs(v['命中坐标'][2]-(7.939 if expected=='R06'else 7.9286))<.009,v
    for x in (169.915,171.396,173.409,175.102):
        sample(f'散座端梯低处连续 {x}',(x,265.21,.317),(x,265.21,-.037),True)
    # U22 实际金字对象的局部正 Z 就是题面朝向。与像心到横路的向量和相机屏幕方向分别比较。
    from garden16 import U,V
    from inspect15 import frame
    f=frame(2.022,541.3,5.55,-9.888)
    plaques=[o for o in sc.objects if o.get('文字','').replace(' ','')=='老子']
    assert len(plaques)==1,len(plaques)
    plaque=plaques[0]
    front=plaque.matrix_world.col[2].xyz.normalized()
    axis=(Vector(f(135.397,V,0))-Vector(f(U,V,0))).normalized()
    assert front.dot(axis)>.9999 and dist(plaque.matrix_world.translation,f(U+.58,V,.631))<.001
    assert front.dot(-cams['B55'].matrix_world.col[1].xyz.normalized())>.36
    for x in (-.291,0.,.291):
        a=Vector(f(U+.634,V+x,.631));b=Vector(f(135.397,V+x,1.515))
        ray('老子题面朝横路 '+str(x),a,b)
        # 梯座主石深 1.113，题名在向外 0.58 处。从题名与石面之间向后取样。
        name='老子题面后方为石座 '+str(x)
        ray(name,a-front*.074,a-front*.181,True)
        assert '暗色方台和石座' in tests[name]['相交物'],tests[name]
    ret['南园更正'].update(从新版金字对象读取法线=[round(q,6)for q in front],实有题名数量=len(plaques),朝截图下方横路=True)
    sheet('运动区踏面.csv','采样 X米 Y米 预计模型标高米 重开命中标高米 模型构件',log)
    ret['体育馆与田径场']=dict(新增抽查线数=len(tests)-base,取景数=40,现场机位=len(cases),踏面数=len(log),
        面向看台='左侧2号出口与南端男标，右侧3号出口与北端女标',旗杆顶部模型标高米=poles,红牌未辨字序号=[7,8],
        提示='非现场测量。通道仅验证模型中抽样位置的几何关系，门的开度和台下布置为示意。')
    return dict(cases)
