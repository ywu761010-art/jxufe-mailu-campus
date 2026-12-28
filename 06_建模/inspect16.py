"""三教凹门、前廊、工商楼两列停车间的净空与第三食堂右端梯段。"""
from lenses16 import cases
from inspect15 import frame
import math
def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    t=frame(55,633,5.55,-9)
    s=frame(*t(0,-21.66,0),-9)
    w=frame(55,633,5.55,-99)
    j=frame(*t(10.63,34.62,0),171)
    m=frame(*frame(96.036,724.51,5.55,-8.6)(-11.6,-15.5,0),-8.6)
    for i in range(3):
        for z in (1.413,2.51,6.556,10.881,14.731):
            x=43.28+(i+.5)*8.33/3
            ray(f'三教凹廊退深 {i} {z}',s(x,-1.7,z),s(x,3.858,z))
            ray(f'三教凹廊门窗 {i} {z}',s(x,3.861,z),s(x,4.901,z),True)
    for x in (44.05,44.747,45.39):
        ray(f'三教南门前坪 {x}',s(x,-10.391,1.291),s(x,4.097,1.291))
    for i in range(4):
        z=(2.741,6.61,10.173,14.41)[i]
        ray('三教南翼蓝玻璃 '+str(i),s(94.6,.83,z),s(94.6,2.12,z),True)
    for k in range(3):
        x=2.473+k*3.689-17.7995
        ray('三教商铺 '+str(k),w(x,-1.611,1.732),w(x,-1.004,1.732),True)
    for x in (-3.42,-1.688,0.,1.756,3.397):
        for z in (1.131,2.716):
            ray(f'三教北门廊 {x} {z}',j(x,-7.451,z),j(x,-.373,z))
            ray(f'工商楼入口通道 {x} {z}',m(x,-23.171,z),m(x,-.613,z))
        ray('工商楼玻璃檐 '+str(x),m(x,-4.594,4.562),m(x,-4.594,6.57),True)
    for d in (-1,1):
        ray(f'工商楼框柱 {d}',m(d*5.216,-6.727,2.053),m(d*5.216,-5.138,2.053),True)
        ray(f'三教北面框柱 {d}',j(.244+d*6.43,-3.78,2.053),j(.244+d*6.43,-.251,2.053),True)
        ray(f'工商楼前停车 {d}',m(9.76*d,-10.636,2.81),m(9.76*d,-10.636,.383),True)
    def radial(a):
        return frame(*frame(179.116,741.646,5.55,a+90)(0,-50.378,0),a+90)
    f=radial(262.3)
    for i in range(23):
        x=2.955-(i+.5)*5.933/23;z=.229+(i+1)*3.868/23
        for y in [-2.78,-1.257]:
            ray(f'第三食堂踏步 {i} {y}',f(x,y,z+.06),f(x,y,z-.065),True)
            ray(f'第三食堂梯段头顶 {i} {y}',f(x,y,z+.063),f(x,y,z+2.031))
    import sys
    current=int(sys.argv[sys.argv.index('--')+1])
    for i in range(11):
        a=208.298+4.391*(i+.5)
        if current>=21:
            from datum21 import mapped
            a=mapped(a)
        f=radial(a)
        ray('食堂正弧外墙 '+str(i),f(0,-.821,9.932),f(0,.283,9.932),True)
    f=frame(2.022,541.3,5.55,-9.888)
    from garden16 import U,V
    for z in [.4,1.283,2.114,3.032]:
        ray(f'原座释放 {z}',f(79.107,58.392,z),f(84.13,58.392,z))
        ray(f'新像正前方 {z}',f(U+.914,V,z),f(149.27,V,z))
    # 标线退回路缘，以正上方的短探测线确认路面可见物。
    for j in range(13):
        a=math.radians(-44+j*.895)
        for r in [36.5,39.35,40.68]:
            x=3+r*math.cos(a);y=629+r*math.sin(a)
            ray(f'问鼎环岛外道 {j} {r}',(x,y,5.87),(x,y,5.608),True)
            k=tests[f'问鼎环岛外道 {j} {r}']
            assert k['相交物'].startswith('R40'),k
    for y in [-2.,0.,2.]:
        ray(f'像前横路 {y}',f(135.397+y,49.512,1.251),f(135.397+y,65.597,1.251))
    ret['南园更正']=dict(座心估放=f(U,V,0),题名向横路=f(U+1,V,0),旧座清空=True,来源='U22 F137 F138')
    ret['北区三组']= dict(对位=list(cases),说明='一组旧照、十二组新照。检查建筑开间、门厅和梯段，未据此推断实景净高或室内路线。')
    return {**cases,'D45':cases['B56']}
