"""西湖与两栋楼的实物网格检查。只复算保存后能读取的朝向、通路、踏面和高差。"""
from lenses19 import cases
from mathutils import Vector
import math
def extra(sc,cams,units,ray,ret,sheet,dest,tests):
    import water19 as w,bridge19 as b,theatre19 as t,hall19 as h
    lake=[o for o in sc.objects if '水面高程估计米'in o]
    assert len(lake)==1
    for old in ('西湖 │ 石拱桥及桥台','西湖 │ 护岸花带及山石','西湖 │ 临水阶座','西湖 │ 罗盘星纹'):
        assert all(not o.name.startswith(old)for o in sc.objects)
    assert not any(o.name.startswith('修剪篱 │ 叶片')and math.dist(o.matrix_world.translation.xy,t.C)<13.59 for o in sc.objects)
    assert all(k in units for k in ('S2.L','S2.P','S2.B','S2.03','S2.02'))
    assert math.dist(units['S2.B'].matrix_world.translation,b.B.pt(0,0,0))<.001
    assert math.dist(units['S2.P'].matrix_world.translation.xy,t.C)<.001
    B=b.B;S=b.HIGH
    # 单跨底孔下，沿湖长向看是否被封。两侧桥脚和柱位应为实体。
    for x in (-5.1,-3.6,-1.7,0,1.7,3.6,5.1):
        ray('桥底通孔 '+str(x),B.pt(x,-2.469,-.318),B.pt(x,2.469,-.318))
        z=b.underside(x)
        ray('石券内弧 '+str(x),B.pt(x,0,z-.154),B.pt(x,0,z+.152),True)
    for s in (1,-1):
        ray('实心桥台 '+str(s),B.pt(s*6.943,-2.193,.473),B.pt(s*6.943,-1.665,.473),True)
        ray('平顶栏柱 '+str(s),B.pt(0,1.4*s,S+1.172),B.pt(0,2.311*s,S+1.172),True)
        ray('两岸接坡 '+str(s),B.pt(s*(b.LIMIT+.166),0,.308),B.pt(s*(b.LIMIT+.166),0,-.161),True)
        for j in range(b.COUNT):
            x=s*(b.HALF+(j+.5)*b.PITCH);z=b.step(j)
            ray(f'桥阶踏面 {s} {j}',B.pt(x,0,z+.05),B.pt(x,0,z-.07),True)
            ray(f'桥阶上方 {s} {j}',B.pt(x,0,z+.055),B.pt(x,0,z+1.916))
        ray('上桥连线 '+str(s),B.pt(s*(b.LIMIT+.14),.259,.842),B.pt(s*b.HALF,.259,S+.64))
    for j in range(12):
        for a in (-29.,0.,28.):
            f=w.Frame(*w.C,4.8,a)
            z=.207+t.RISE*(j+1);r=t.START+t.WIDTH*(j+.5)
            ray(f'阶座灰面 {a} {j}',f.pt(r,0,z+.042),f.pt(r,0,z-.072),True)
            ray(f'阶座净空 {a} {j}',f.pt(r,0,z+.097),f.pt(r,0,z+1.229))
    for a in range(0,360,45):
        f=w.Frame(*w.C,4.8,a+1.14)
        ray(f'第 {a} 向星芒面',f.pt(5.52,.079,.236),f.pt(5.52,.079,.182),True)
        ray(f'第 {a} 向星芒上方',f.pt(5.52,.079,.253),f.pt(5.52,.079,1.573))
    # 检查旧草地未遮住水面。取样只涵盖距边缘一米以上、远离桥墩的区域。
    sample=[]
    for x in range(-230,-181,4):
        for y in range(-241,-135,5):
            p=(x+.101,y+.642)
            if not w.inside(p,w.SHORE)or w.pdist(p,w.SHORE+[w.SHORE[0]])<1.455:continue
            a,c=w.local(B,*p)
            if abs(a)<12.44 and abs(c)<2.365:continue
            key=f'西湖水面 {x} {y}'
            ray(key,(*p,5.045),(*p,3.956),True)
            item=tests[key]
            assert item['相交物']==lake[0].name and abs(item['命中坐标'][2]-w.LEVEL)<.004,item
            sample.append([*p,*item['命中坐标'][2:],item['相交物']])
    # 两张实景中的可见白柱。沿实际机位对准每根白柱的上部及柱间三道链。
    for j,p in enumerate(w.EDGE):
        for key in (('H36','H38')if j<6 else ('H36',)):
            label=f'白柱 {j+1} {key}'
            ray(label,cams[key].matrix_world.translation,(*p,5.797),True)
            assert '三垂链' in tests[label]['相交物'],tests[label]
        if j:
            a=w.EDGE[j-1]
            x,y=[(h+l)/2 for h,l in zip(a,p)]
            for k in range(3):
                z=5.29+k*.21-(.076+.015*k)
                label=f'垂链 第 {j} 跨 第 {k+1} 道'
                ray(label,(x,y,z+.044),(x,y,z-.038),True)
                assert '三垂链'in tests[label]['相交物'],tests[label]
            ray(f'栏杆上空 {j}',(x,y,5.887),(x,y,7.665))
    sheet('西湖水面采样.csv','X米 Y米 表面相对标高米 对象',sample)
    assert len(sample)>50
    f=h.F
    for x in (-4.08,4.08):
        for j in range(3):
            y=-1.692+.343*j;z=.202+(.624-.202)*(j+1)/3
            ray('荟庐踏步 %.2f %d'%(x,j),f.pt(x,y,z+.047),f.pt(x,y,z-.048),True)
        ray('两组玻璃门 '+str(x),f.pt(x,-.026,1.869),f.pt(x,.842,1.869),True)
        ray('门上玻璃 '+str(x),f.pt(x,-.716,7.934),f.pt(x,.314,7.934),True)
    for j in range(10):
        x=(j-4.5)*.444
        ray('门前留口 '+str(j),f.pt(x,-2.112,.72),f.pt(x,-18.887,.72))
        ray('后楼高窗 '+str(j),f.pt(x,7.776,16.361),f.pt(x,10.21,16.361),True)
    for j in range(9):
        x,y=(-252.137+j*2.605,-192.41-j*.179)
        ray(f'荟庐门路 {j}',(x,y,5.199),(x,y,4.824),True)
        ray(f'门路视线 {j}',(x,y,5.382),(x,y,7.371))
    for key in ['中柱基地','中柱学院']:
        a=sorted([o for o in sc.objects if key in o.name and '文字'in o],key=lambda o:o.matrix_world.translation.z,reverse=True)
        assert ''.join(o['文字']for o in a)==('全民数字素养与技能培训基地'if key=='中柱基地'else '江西财经大学信息管理与数学学院')
        for n,o in enumerate(a):
            p=o.matrix_world.translation
            ray('院牌外侧 '+str(key)+str(n),p+Vector((.026,0,0)),p+Vector((.196,0,0)))
    for n in range(31,55):
        k=f'H{n}'
        cam=cams[k];eye=cam.matrix_world.translation;forward=-cam.matrix_world.col[2].xyz
        ray('西湖镜位 '+k,eye,eye+forward*.393)
    ret['西湖与荟庐']=dict(桥心=[B.x,B.y],星盘中心=w.C,桥轴逆时针度=B.a,各侧桥阶估计=b.COUNT,岸边石阶估计=t.COUNT,
        本次水面取点=len(sample),常水位估计=w.LEVEL,可见水面估计平方米=round(abs(w.area(w.SHORE)),1),
        说明='数值用于校核模型，弧岸、木台和石桥按照片估算，不用作实测。')
    return dict(cases)
