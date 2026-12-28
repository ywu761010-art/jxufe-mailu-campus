"""精修阶段 · 图文楼镂空中庭和至善广场两套灯具。
使用 P21_19 的半径比估算可见层距与机位。未据此推断阅览室平面。
S1.02 主楼原有的校准因子为 (1.06,1,1.05)，此处圆环先逆补偿 X。"""
from kit import *

XFA=1.06
ZFA=1.05
CY=85.
EYE=2.18
LENS=19.10610327
GAP=4.07475055
R=7.56
N=120
def surfmat(k,color,metal,rough,glow=0,clear=0):
    palette[k]=color
    m=mat(k)
    n=m.node_tree.nodes;L=m.node_tree.links.new
    b=n.get('Principled BSDF')
    b.inputs['Metallic'].default_value=metal
    b.inputs['Roughness'].default_value=rough
    if glow:
        b.inputs['Emission Color'].default_value=rgbhex(color)
        b.inputs['Emission Strength'].default_value=glow
    if clear:
        tr=n.new('ShaderNodeBsdfTransparent');tr.location=(60,-350)
        tr.inputs[0].default_value=(.902,.989,.985,1)
        mx=n.new('ShaderNodeMixShader');mx.location=(380,40);mx.inputs[0].default_value=clear
        L(b.outputs[0],mx.inputs[1]);L(tr.outputs[0],mx.inputs[2]);L(mx.outputs[0],n.get('Material Output').inputs[0])
        m.diffuse_color=rgbhex(color)[:3]+(1-clear,)
    return m
def shellwing(g,z):
    # 留真实通高空间，外墙承托区围合成矩形。下方为完整地板。
    h=34.5
    for side in [-1,1]:
        g.box(side*(20.9+10.5)/2,83.6,z,10.4,33.8,h,'stone2',top='roof')
    g.box(0,70.35,z,21,7.3,h,'stone2',top='roof')
    g.box(0,98.25,z,21,4.5,h,'stone2',top='roof')
    g.box(0,CY,z,21.01,22.01,.37,'stone2',top='marble')
def ring_apron(mesh,rad,z0,thickness,ma,top,segments=N):
    # 以内圆、外矩形拼闭合楼板。四角保留非零宽度。
    for j in range(segments):
        a=j*360/segments;b=(j+1)*360/segments
        def corner(ang):
            th=radians(ang);den=max(abs(sin(th)),abs(cos(th)))
            return 11.13*cos(th)/den,CY+11.*sin(th)/den
        mesh.prism([polar(0,CY,rad,a),corner(a),corner(b),polar(0,CY,rad,b)],z0,thickness,ma,top)
def ring_glass(g,rad,z0,height,material,n=60,phase=0):
    for j in range(n):
        a=polar(0,CY,rad,j*360/n+phase);b=polar(0,CY,rad,(j+1)*360/n+phase)
        g.quad((*b,z0),(*a,z0),(*a,z0+height),(*b,z0+height),material)
def atrium(u):
    col,pa=unitgroup(u)
    c=subgroup('S1.02.atrium','S1.02 │ 中庭 · 环廊与天窗',col)
    z=u.base
    meta={'参考':'P21_19 · 中庭仰视','依据':'环廊下缘半径与四柱投影。位置、层高、进深、遮挡面、走道及材质估计。'}
    surfmat('中庭银铝','c7d4d5',.72,.22,.087)
    surfmat('中庭墨边','314144',.54,.32,.063)
    surfmat('中庭清玻','9ed7dc',.34,.16,.29,.53)
    surfmat('中庭墙釉','f1efdF',.08,.41,.34)
    surfmat('中庭内衬','95cacc',.2,.39,.39)
    surfmat('中庭顶光','f3f8ed',.08,.29,3.9,.18)
    surfmat('中庭反射','cce6e2',.11,.43,.52)
    def done(g,name,base=(0,CY,None)):
        g.v=[(a/XFA,b,p) for a,b,p in g.v]
        return g.finish('S1.02 │ '+name,c,pa,center=(base[0]/XFA,base[1],base[2] if base[2]!=None else z),prop=meta)
    pillars=Mesh();base=Mesh();top=Mesh();glass=Mesh()
    # 从下往上看，柱身成十字，横向一对在画面中约斜 12 度。
    angles=(-12,89,168,269)
    for a in angles:
        x,y=polar(0,CY,6.82,a)
        pillars.cylinder(x,y,z+.36,.409,34.14,'中庭银铝',30)
        for j in range(1,24):
            pillars.cylinder(x,y,z+.36+1.417*j,.414,.016,'中庭墨边',30)
        pillars.cylinder(x,y,z+.39,.512,.19,'slate',30)
        pillars.cylinder(x,y,z+.57,.468,.55,'中庭银铝',30,.413)
    for j in range(8):
        # 径向投影只对清楚可辨的六级作图面复查。
        level=Mesh();wall=Mesh();rails=Mesh()
        h=z+34.10-GAP*j
        if j==0:
            ring_apron(level,R+.41,h,.40,'中庭墙釉','roof')
            level.arcb(0,CY,R,R+.43,0,360,h,.397,'中庭墨边',N)
        else:
            ring_apron(level,8.51,h+.029,.34,'中庭内衬','marble')
            ring_glass(rails,R+.195,h+.43,1.27,'中庭清玻',60,3)
            level.arcb(0,CY,R,8.52,0,360,h+.03,.34,'中庭墙釉',N,'marble')
            level.arcb(0,CY,R-.014,R+.17,0,360,h-.065,.445,'中庭墨边',N)
            level.arcb(0,CY,R+.15,R+.25,0,360,h-.045,.082,'中庭银铝',N)
            # 环形临空面有透明护板与上方扶手，后部止于可见环廊进深。
            ring_glass(rails,R+.16,h+.39,1.16,'中庭清玻',60)
            for off in (.47,.67,1.50):
                rails.arcb(0,CY,R+.102,R+.191,0,360,h+off,.044 if off<1 else .084,'中庭银铝',N)
            ring_glass(wall,10.69,h+.374,GAP-.29,'中庭内衬',60)
            for q in range(60):
                th=q*6.;x,y=polar(0,CY,10.54,th)
                wall.box(x,y,h+.36,.29,.058,GAP-.33,'中庭反射',th)
                x,y=polar(0,CY,R+.152,th)
                rails.cylinder(x,y,h+.38,.028,1.178,'中庭墨边',6)
                # 分缝压条、反光肋及线形吊顶
                a=polar(0,CY,R+.21,th);b=polar(0,CY,8.54,th)
                level.beam((*a,h+.024),(*b,h+.024),.022,.026,'中庭墨边')
                if q%2==0:
                    x,y=polar(0,CY,9.61,th)
                    wall.box(x,y,h+GAP-.006,.16,.86,.019,'中庭反射',th)
            for off in (1.28,2.65):
                wall.arcb(0,CY,10.41,10.7,0,360,h+off,.091,'中庭反射',N)
        for a in angles:
            start=polar(0,CY,6.79,a);end=polar(0,CY,8.69,a)
            level.beam((*start,h+.056),(*end,h+.056),.86,.54,'中庭银铝')
            level.beam((*start,h-.086),(*end,h-.086),.881,.183,'中庭墨边')
        for m in [rails,wall]:
            if m:done(m,'环廊 %02d · '%(9-j)+('护板' if m==rails else '背衬'),(0,CY,h))
        done(level,'环廊 %02d · 板底与柱托'%(9-j),(0,CY,h))
    # 增加可见玻璃顶和三层环梁。顶面反射与下向的透光层分别处理。
    top.arcb(0,CY,7.54,8.61,0,360,z+34.49,1.31,'中庭银铝',N,top='silver')
    top.arcb(0,CY,7.21,7.58,0,360,z+35.79,.23,'中庭墨边',N)
    for r,w in [(.39,.072),(1.36,.056),(2.76,.041),(4.22,.053),(4.39,.049),(5.87,.056),(7.26,.079)]:
        top.arcb(0,CY,r-w/2,r+w/2,0,360,z+35.79,.375,'中庭墨边',N)
    for i in range(24):
        angle=360*i/24+6.3
        a=polar(0,CY,.39,angle);b=polar(0,CY,7.53,angle)
        top.beam((*a,z+35.971),(*b,z+35.971),.085,.424,'中庭墨边')
        top.beam((*a,z+36.178),(*b,z+36.178),.084,.075,'silver')
    top.cylinder(0,CY,z+35.72,.398,.56,'中庭墨边',32)
    glass.plane([(*p,z+35.94) for p in arc(0,CY,7.31,0,360,N)[:-1]],'中庭顶光')
    glass.plane([(*p,z+36.11) for p in arc(0,CY,7.33,0,360,N)[:-1]],'glass4')
    base.cylinder(0,CY,z+.369,10.72,.025,'marble',120)
    for r in (2.16,5.93,7.04):base.arcb(0,CY,r,r+.042,0,360,z+.394,.008,'中庭墨边',N)
    ring_glass(base,10.52,z+.34,5.27,'中庭内衬',60)
    done(pillars,'四根通高圆柱')
    done(base,'中庭地坪示意')
    done(top,'采光顶 · 环梁与放射肋')
    done(glass,'采光顶 · 玻璃')
    print('INTERIOR',len(c.objects),'parts',flush=True)

def cameras6(camera,cams):
    c=camera('J01','图文楼圆形天窗仰视',(0,CY,7.8+EYE),(0,CY,50),lens=LENS,size=(1982,2576),ref='P21_19 中庭环廊半径拟合')
    # 摄影机光轴垂直向上，正北朝画面上方。
    c.rotation_euler=(0,math.pi,0)
    c.data.shift_x=-.5/1288;c.data.shift_y=26/1288
    c['曝光补偿EV']=.21
    c=camera('J02','中庭环廊与立柱',(4.27,82.7,19.94),(-2.4,87,24.8),lens=15.2,size=(2160,1620),ref='P21_19 · 布局及地面估计')
    c['曝光补偿EV']=.37
    camera('J03','图文楼屋面与采光顶',(40,33,103),(0,83,44.5),lens=46,size=(2160,1620),ref='P21_18 P21_19 I01')
    ref=cams['B01']
    c=camera('J04','图文楼早期影像对读',ref.location,(0,74,23),lens=ref.data.lens,size=(2048,1536),ref='P21_18 · 请使用视图层 02 P21 航拍')
    c.rotation_euler=ref.rotation_euler
    c.data.shift_x=ref.data.shift_x;c.data.shift_y=ref.data.shift_y
    c['建议视图层']='02 P21 航拍 · 横臂灯'
    if STAGE>=18:camera('J05','至善广场东北侧装饰灯估位',(16.61,19.82,9.74),(12.87,29.172,12.61),lens=29.4,size=(1720,2150),ref='G34_07 北侧灯冠 · 尺度推断')
    else:camera('J05','环形广场东南角装饰灯',(17.1,-9.06,9.6),(11.5,2.6,12.46),lens=27,size=(1720,2150),ref='G34_07 束灯局部 · 尺寸估算')
    c=camera('J06','商业街西段扶梯迎面',(-137.938,298.52,6.636),(-147.938,298.52,8.096),lens=20.12,shift=.005,size=(2100,1401),ref='P24_16 双扶梯 · 透视比对')
    c['曝光补偿EV']=.72
    c=camera('J07','和庐院内阳台立面',(96,175.6,17.89),(102.2,166.07,20.56),lens=29,size=(2160,1620),ref='P21_24 和庐侧墙构件 · 位置数量估计')
    c['曝光补偿EV']=.18
    c=camera('J08','和庐南院字圃与窗墙',(98,187.6,16.5),(64,178,11.71),lens=27,size=(2160,1440),ref='P21_24 字圃与院墙')
    c['曝光补偿EV']=.28
    print('INTERIOR cameras ready',flush=True)
# 同一位置的照片中可以看到不同的灯头样式。依据画面分组，无法确认改造时间。
TODAY='S1 │ 11 至善 · 装饰灯 G34' if STAGE<18 else 'S1 │ 11 至善 · 现场灯与 G34 北灯'
OLDER='S1 │ 12 至善 · 横臂灯 P21'
SIGN='S1.02 │ 校名与钢构 G34'
def lights6():
    g1=subgroup('zs_L1',TODAY,group('S1'))
    g2=subgroup('zs_L2',OLDER,group('S1'))
    surfmat('香槟铜','bda16a',.66,.31,.04)
    surfmat('柱心灯片','e8ebdc',.03,.26,.15)
    for side,lab in [(-1,'西'),(1,'东')]:
        for dy,pos in [(-1,'南'),(1,'北')]:
            xx=side*13.114;yy=14+dy*15.09
            z=8.052
            m=Mesh()
            def shaft(m,x,y,high):
                m.cylinder(x,y,z,.26,.14,'slate',16)
                m.cylinder(x,y,z+.139,.165,high-.07,'steel',14,.077)
                m.cylinder(x,y,z+.16,.206,.37,'中庭银铝',16,.156)
                for i in range(6):
                    a=60*i
                    u,v=polar(x,y,.136,a)
                    p,q=polar(x,y,.188,a)
                    m.rod((u,v,z+.37),(p,q,z+high-.9),.031,'香槟铜',7)
                    m.cylinder(p,q,z+high-1.07,.041,.21,'gold',9)
                    u,v=polar(x,y,.21,a)
                    m.cylinder(u,v,z+.134,.024,.057,'metal',8)
                m.cylinder(x,y,z+high-1.21,.23,.12,'香槟铜',20)
            lamp=12.87
            shaft(m,xx,yy,lamp-z+.35)
            # 装饰灯呈束状，有上下两圈横向金属联结件及灯珠。
            for i in range(8):
                a=i*45+22.5
                pts=[(*polar(xx,yy,r,a),lamp+t)for r,t in ((.2,-1.37),(.73,-.34),(.67,.36),(.21,1.17))]
                for p,q in zip(pts,pts[1:]):m.rod(p,q,.041,'香槟铜',7)
                u,v=polar(xx,yy,.535,a)
                m.cylinder(u,v,lamp-.84,.063,1.52,'香槟铜',8)
                for h in [-.62,.07,.67]:
                    m.cylinder(u,v,lamp+h-.11,.081,.35,'柱心灯片',9,.061)
                    m.cylinder(u,v,lamp+h+.232,.09,.044,'香槟铜',9)
            for h,r in [(-.68,.6),(-.31,.74),(.22,.72),(.69,.545)]:
                m.arcb(xx,yy,r-.029,r+.029,0,360,lamp+h,.056,'香槟铜',24)
            m.cylinder(xx,yy,lamp-.59,.108,1.84,'gold',12,.063)
            if STAGE>=18 and dy<0:
                import square18
                m=Mesh()
                x1=side*14.08
                square18.fork(m,Frame(x1,-.08,7.8),9.669)
                m.finish('现场 │ '+pos+lab+' · 分叉高灯',g1,center=(x1,-.08,z),prop={'参考':'F041 L93_03','说明':'正对铭石见两灯。与旧灯重合关系、灯位、灯臂数和高度估计。','灯冠中心':[x1,-.08,17.469]})
            else:m.finish('新照 │ '+pos+lab+' · 金属束灯',g1,center=(xx,yy,z),prop={'参考':'G34_07','说明':'两盏南侧灯冠用于本次调整，灯叶和灯珠数量为估计。','灯冠中心':[xx,yy,lamp]})
            x=side*14.08 if dy<0 else side*13.14
            y=14+dy*(14.08 if dy<0 else 15.04)
            h=15.20
            m=Mesh()
            m.cylinder(x,y,z,.236,.35,'bronze',12,.183)
            m.cylinder(x,y,z+.34,.116,h-z-.19,'slate',10,.063)
            for j in range(6):m.cylinder(x,y,z+.38+1.06*j,.136-.009*j,.092,'silver',10)
            for i in (-1,1):
                m.beam((x,y,h-.12),(x+.78*i,y,h+.137),.071,.106,'steel')
                m.rod((x+.81*i,y,h+.154),(x+.81*i,y,h+.381),.122,'silver',12,.081)
                m.cylinder(x+.81*i,y,h+.356,.169,.131,'steel',12,.228)
                m.cylinder(x+.81*i,y,h+.47,.231,.058,'柱心灯片',16)
            m.finish('旧照 │ '+pos+lab+' · 双臂灯',g2,center=(x,y,z),prop={'参考':'P21_18 C08_02 C08_03','说明':'细杆和横向灯头估计。年代与换装时间未核。','灯冠中心':[x,y,h]})
def layers6(sc):
    main=sc.view_layers[0]
    main.name='01 综合外景 · G34 装饰灯' if STAGE<18 else '01 综合外景 · 至善现场与北灯'
    early=sc.view_layers.new('02 P21 航拍 · 横臂灯')
    early.use=False
    bpy.context.view_layer.update()
    def find(lc,name):
        if lc.name==name:return lc
        for ch in lc.children:
            t=find(ch,name)
            if t is not None:return t
    find(main.layer_collection,OLDER).exclude=True
    for name in (TODAY,SIGN,'S1 │ 06 旗杆附件'):
        find(early.layer_collection,name).exclude=True
    for elem in early.layer_collection.children:
        if elem.name.startswith('Z9 '):elem.hide_viewport=True
    if STAGE>=18:sc['视图层']='01 综合外景结合 F041、L93 与 G34。南侧分叉灯为照片估位。G34 原南灯详见 v17。02 P21 航拍关闭校名架和旗面，用内圈横臂灯。'
    else:sc['视图层']='01 综合外景按 G34 设装饰灯和屋顶字架。02 P21 航拍关闭校名架与旗面，改用旧照横臂灯。两者为照片对应状态，未核定实际改造时间。'
    bpy.context.view_layer.update()
def fill6(sc):
    # 光源在内廊以内，近似由环形清玻散射的间接日光，不增加室外夜景照明。
    for i,(x,y,z,aim,power,sz,clr) in enumerate([(2.32,81.88,15.7,(-.58,.72,.32),1190,5,(.72,.9,1)),(-3.16,87.15,24.2,(.42,-.55,.41),2100,6.6,(1,.89,.63)),(-1,86.3,39.4,(.1,-.18,-1),1960,7,(.77,.91,1))]):
        lamp=bpy.data.lights.new('中庭漫射 %d'%i,type='AREA')
        lamp.energy=power;lamp.shape='DISK';lamp.size=sz;lamp.color=clr
        o=locate(bpy.data.objects.new('中庭 │ 漫射采光 %d'%i,lamp),group('V0','02 采光'),(x,y,z))
        o.rotation_euler=Vector(aim).to_track_quat('-Z','Y').to_euler()

