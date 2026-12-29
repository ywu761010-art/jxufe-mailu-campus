"""三教南园。按重开的几何检查新像、前方横路、圆角边石与树池之间的关系。"""
from inspect15 import frame
from lenses24 import cases

def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    from garden24 import arc24,U,V,junctions
    m=len(tests)
    f=frame(2.022,541.3,5.55,-9.888)
    s=frame(*f(U,V,0),80.112)
    detail=[]
    def probe(k,a,b,part=None,label=None):
        name='南园 · '+k
        assert name not in tests
        ray(name,a,b,part is not None)
        t=tests[name]
        ob=t['相交物']
        if part is not None and (not ob.startswith(part) or (label and label not in ob)):
            t['结果']='需查'
        detail.append(dict(项目=k,目标=(label or part or '无遮挡'),相交物=ob,起点=' '.join(map(str,t['起点'])),
                       终点=' '.join(map(str,t['终点'])),命中坐标=' '.join(map(str,t['命中坐标'])),结果=t['结果']))
    for j,(x,z) in enumerate([(.279,2.936),(.29,2.996),(.303,3.047),(.31,3.071)]):
        probe(f'举指轮廓 {j+1}',s(x,-.831,z),s(x,-.308,z),'R60','上举单指')
        for d in (-.057,.059):
            probe(f'指侧留空 {j+1} {d}',s(x+d,-.571,z+.018),s(x+d,-.258,z+.018))
    for j,x in enumerate([-.11,-.074,.022]):
        probe(f'下手掌 {j+1}',s(x,-.72,2.271),s(x,-.361,2.271),'R60','上举单指')
    # The roll should sit in front of the forearm and touch the hollow of the palm.
    for idx,t in enumerate((.043,.125,.25,.37,.49,.625,.78,.9,.973)):
        x=-.366+.37*t
        z=2.58-.244*t
        probe(f'经卷前缘 {idx+1}',s(x,-.69,z),s(x,-.281,z),'R60','托掌斜卷与卷口')
    for j,z in enumerate([1.531,1.823,2.097]):
        probe(f'垂襟 {j+1}',s(.011,-.512,z),s(.011,-.298,z),'R60','下垂襟带')
    for x in (-.412,-.269,-.107,0,.107,.269,.412):
        for z in (.353,.631,.747):
            probe(f'题座前留空 {x} {z}',s(x,-7.313,z),s(x,-.616,z))
        probe('底座实体 '+str(x),s(x,-.619,.413),s(x,-.371,.413),'R60','暗色方台')
    for d in (-1,1):
        for x,p in [(1.567,-.273),(3.213,-.189),(4.422,-.012)]:
            for z in (.831,1.302,1.697):
                probe(f'两侧冠形 {x*d} {z}',s(x*d,p-2.1,z),s(x*d,p,z),'R60','像侧')
            probe(f'冠顶以上 {x*d}',s(x*d,-1.865,2.58),s(x*d,.837,2.58))
    a,b,c,path=arc24()
    for i,(p,q)in enumerate(zip(path,path[1:])):
        mid=p.lerp(q,.5)
        probe(f'弧石顶 {i+1:02}',f(*mid,.32),f(*mid,.221),'R46','弧形侧石')
        probe(f'弧石上方 {i+1:02}',f(*mid,.318),f(*mid,1.33))
        normal=type(p)(((q-p).y,-(q-p).x)).normalized()
        uv=mid+.145*normal
        probe(f'东弧红砖 {i+1:02}',f(*uv,.254),f(*uv,.1815),'R46','弧口与红砖')
    for mark,(_,_,line,cc) in junctions().items():
        for i,(p,q)in enumerate(zip(line,line[1:])):
            middle=p.lerp(q,.5)
            probe(f'中径弧缘 {mark} / {i+1}',f(*middle,.298),f(*middle,.198),'R46','雨箅和石侧缘')
            fill=middle.lerp(cc,.58)
            probe(f'中径收口 {mark} / {i+1}',f(*fill,.223),f(*fill,.141),'R46','红色横带')
    cross=frame(*f(135.127,46.77,0),80.112-1.5175)
    for i,xx in enumerate([10.34,10.827,11.268,11.424,11.647,12.001]):
        for j,yy in enumerate([2.14,1.727,1.464]):
            probe(f'横路面砖 {i+1}行 {j+1}',cross(xx,yy,.271),cross(xx,yy,.117),'R46','红色横带')
    # F135. Cross the longitudinal bars at the drain near the lamp.
    grate=frame(*f(41.79,47.284,0),-9.888-.31552)
    for j in range(9):
        probe(f'楼后雨箅条 {j+1}',grate(55.132,1.554+j*.0485,.271),grate(55.132,1.554+j*.0485,.18),'R46','雨箅和石侧缘')
    for y,h,xs in [(50.003,3.74,(100.525,)),(50.418,3.74,(46.124,60.16,74.37,112.55,130.674)),(65.347,3.72,(50.446,67.367,96.618,114.093,129.453))]:
        for x in xs:
            probe(f'锥灯立杆 {x}',f(x,y-.186,2.183),f(x,y+.186,2.183),'R46','四肋锥灯')
            probe(f'锥灯顶盖 {x}',f(x+.166,y,h+.101),f(x+.166,y,h-.081),'R46','四肋锥灯')
    for y in (45.9,46.851,47.532,67.792,68.42,69.254):
        for z in (.65,1.125,2.094):
            probe(f'两侧纵路 {y} {z}',f(45.9,y,z),f(133.47,y,z))
    # One sample through each exterior window and projecting white jamb, all six floors.
    for num,cx,cy,width,count in [(1,45.,561.,61.,16),(2,114.,550.,62.,17)]:
        b=frame(cx,cy,5.55,-9.5)
        row=frame(*b(0,9.5,0),170.5)
        pitch=(width-.859)/count
        for i in range(count):
            if (num==1 and i==0)or(num==2 and i==16):continue
            x=(i+.5-count/2)*pitch
            for j in range(6):
                sig=1 if (i+num)%2 else -1
                h=.225+j*(20.729-.225)/6
                wx=x+sig*.257*pitch/3.65
                sx=x-.678*sig*pitch/3.65
                tag=f'{num}栋北侧 {i+1:02}列 {j+1}层 '
                probe(tag+'主窗',row(wx,-.553,h+1.63),row(wx,.311,h+1.63),f'N2.{num:02}','白分隔条')
                if (num==1 and i==15)or(num==2 and i==0):
                    for delta in (.098,.729,1.012,1.344):
                        wx2=x+sig*delta*pitch/3.65
                        probe(tag+'端窗补点 '+str(delta),row(wx2,-.553,h+1.63),row(wx2,.311,h+1.63),f'N2.{num:02}','白分隔条')
                probe(tag+'立条',row(sx,-.538,h+1.3),row(sx,-.377,h+1.3),f'N2.{num:02}','白分隔条')
                lx=x-1.168*sig*pitch/3.65
                probe(tag+'百叶',row(lx,-.368,h+.521),row(lx,-.055,h+.521),f'N2.{num:02}','白分隔条')
    # West glazed bay of No.2 has the older floor-to-ceiling return light.
    b=frame(114.,550.,5.55,-9.5)
    row=frame(*b(0,9.5,0),170.5)
    pitch=(62-.859)/17
    for j in range(6):
        for dx in (-.823,.223,.844,1.226,1.530):
            wx=(8+dx/3.65)*pitch
            z=.225+j*(20.729-.225)/6+1.729
            probe(f'二栋西端玻璃 {j+1}层 '+str(dx),row(wx,-.63,z),row(wx,.162,z),'N2.02','转角窗带')
    for y in [39.13,39.675]:
        probe('一栋门前短路 '+str(y),f(66.354,y,.397),f(66.354,y,.147),'R44')
    for y in (40.374,41.25,42.04,42.94,43.72,44.5):
        probe('一栋侧边铺石 '+str(y),f(69.915,y,.376),f(69.915,y,.139),'R44')
        probe('一栋转角草地 '+str(y),f(68.985,y,.314),f(68.985,y,.129))
    for x in (70.28,72.89,74.352,75.437):
        probe(f'灰石小路向楼后贯通 {x}',f(x,39.12,1.201),f(x,47.615,1.201))
    fields='项目 目标 起点 终点 相交物 命中坐标 结果'
    sheet('南园分项.csv',fields,[[r[k]for k in fields.split()]for r in detail])
    ret['南园近距']=dict(条数=len(detail),相对高度米=3.53,取样范围='举指和掌心、经卷、垂襟、冠缘、题座正面、转角、灯及纵路、两栋北侧开间和灰石小路',
        说明='仅检验重开几何的相交与间隙。举指参与造型订正，不能作独立精度验证。')
    assert len(tests)-m==len(detail)
    return {**cases,'D45':cases['B56']}
