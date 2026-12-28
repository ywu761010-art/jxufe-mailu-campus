"""重开核查 D21 至 D54 的冬秋、坡口与楼间道路。交点只核模型内可见关系。"""
import bpy, math, json
from lenses15 import cases
def frame(x,y,z,a):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    return lambda u,v,w:(x+u*c-v*s,y+u*s+v*c,z+w)
def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    pairs=[];allobs={o.name:o for o in sc.view_layers[0].objects if o.get('叶相')=='银杏秋'}
    sc.view_layers[4].update()
    for o in sc.view_layers[4].objects:
        if o.get('叶相')!='银杏冬':continue
        a=allobs[o['对应常态']]
        assert not a.parent and not o.parent
        assert (a.location-o.location).length<.0001 and (a.scale-o.scale).length<.0001
        assert all(abs(x-y)<.00001 for x,y in zip(a.rotation_euler,o.rotation_euler))
        pairs.append([a.name,o.name,*[round(v,3)for v in o.location],a.data.name,o.data.name])
    assert len(pairs)==len(allobs)>18
    assert (cams['D26'].location-cams['D27'].location).length<.001
    assert cams['D26'].get('建议视图层')!=cams['D27'].get('建议视图层')
    sheet('银杏冬秋同位.csv','常态 冬季 X米 Y米 Z米 常态模型 冬季模型',sorted(pairs))
    F=frame(2.022,541.30,5.55,-9.888)
    L=frame(*frame(2,490,5.55,-10.345)(0,10.671,0),-10.345)
    r=frame(45,561,5.55,-9.5);w=60.141/4;at=60.141*6/16
    # 前沿六条可穿视竖缝与边界竖墙，取两种高度。
    for k in (1.321,2.584):
        for j in range(13):
            x=at+w*(-.401+.313*j/12)
            ray('一栋竖缝和框柱 '+str((j,k)),r(x,-12.681,k),r(x,-10.896,k),not j%2)
    for i in (-1,1):
        x=at+w*(.148+i*.106)
        ray(f'一栋第{i}组门',r(x,-11.822,1.378),r(x,-8.708,1.378),True)
    for x in (72.997,73.448,74.231):
        for z in (.645,1.45,1.833):
            ray(f'一二栋间通道 {x} {z}',F(x,2.211,z),F(x,46.771,z))
            ray(f'楼间铺装 {x} {z}',F(x,11*z,.609),F(x,11*z,.129),True)
    for j in range(9):
        x,y=62.106+.116*j,-14.533+j*.952
        for dx in (-.526,0,.526):
            ray(f'踏石净空 {j} {dx}',F(x+dx,y,.186),F(x+dx,y,1.853))
        ray(f'踏石铺面 {j}',F(x,y,.177),F(x,y,.067),True)
    for y in (-1.25,.02,1.378):
        for z in (.562,1.498,2.16):
            ray(f'一三栋车道 {y} {z}',F(13,y,z),F(145,y,z))
    for y in [-1.582,0,1.582]:
        ray('路口石球 '+str(y),L(9.336,y,.473),L(11.402,y,.473),True)
    for y in [-.79,.84]:
        ray('石球之间 '+str(y),L(7.42,y,.333),L(123.22,y,.333))
    for d in (-.72,0,.72):
        ray('三教南园中径 '+str(d),F(85.39+d,47.06,1.121),F(86.294+d,68.611,1.121))
    if 'B55' in cams:
        from garden16 import U,V
    else:U,V=80.593,58.392
    for z in [.544,1.228,2.16,3.217]:
        ray('题座和像身 '+str(z),F(U+5.245,V,z),F(U-.543,V,z),True)
    for y in (491.128,515.41,535.541,578.56):
        ray('大道中心 '+str(y),(2,y,8.55),(2,y,5.091),True)
    for x in (-1.,1.5,5.364):
        ray('大道行道树留空 '+str(x),(x,445,7.04),(x,582,7.04))
    ret['北区南段']=dict(银杏同位=len(pairs),石球=3,竖缝=6,照片对位镜头=list(cases),
          说明='检查模型中线、间隙和落点。照片以外数量和尺度未测，不能用于通行指引。')
    return cases
