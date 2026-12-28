"""细化南门和中轴花境，参考 P20_04、P20_05、P21_05、07、09、18。
刻纹仅表达深浅与范围。植被运用共享叶簇与独立花坛网格。"""
from modules import *
from trees import plant, index
from mathutils import Vector
F=random.Random(62547)
palette.update({'flagred':'de2910','stargold':'ffde00','chocolate':'502733','privet':'648738','carved':'8f5948','jade':'345326','maroon':'692f2a','capleaf':'819944','sp':'aab657'})
# 旗帜采用三比二平面裁片，用网格逐片弯曲，静态姿态按风向估计。
def flag():
    c=group('S1','06 旗杆附件')
    g=Mesh()
    f=Frame(.071,14,28.123,-21)
    d=.144
    def point(x,y,u=0):
        a=x/30
        v=cos(.525*x-.078*y)*(.11+.27*a)*min(1,a*10)+.19*a*sin(.24*x+.123*y)
        return f.pt(d*x+.02-.105*a,v+u,-y*d-.39*a**2+.127*a*sin(.39*x+.088*y))
    for i in range(60):
        for j in range(20):
            x,y=i/2,j
            g.quad(point(x,y),point(x,y+1),point(x+.5,y+1),point(x+.5,y),'flagred')
    def star(x,y,r,a):
        def p(i):
            b=a+i*pi/5;s=r*(.38196601125 if i%2 else 1)
            return x+cos(b)*s,y+sin(b)*s
        # 细分，保证两面金星跟随布面
        def mid(a,b):return tuple((u+v)*.5 for u,v in zip(a,b))
        def tri(a,b,c,j,sign):
            if j>0:
                m=mid(a,b);n=mid(b,c);t=mid(c,a)
                for p,q,r in [(a,m,t),(m,b,n),(t,n,c),(m,n,t)]:tri(p,q,r,j-1,sign)
            else:g.plane([point(*v,sign*.006) for v in (a,b,c)],'stargold')
        for s in [-1,1]:
            for i in range(10):tri((x,y),p(i),p(i+1),2 if r>1 else 1,s)
    star(5,5,3,-pi/2)
    for x,y in [(10,2),(12,4),(12,7),(10,9)]:star(x,y,1,math.atan2(5-y,5-x))
    g.rod((.04,13.918,10.08),(.04,13.918,28.33),.013,'stone2',5)
    g.finish('至善 │ 国旗与升旗绳',c,center=(0,14,28.123),prop={'依据':'P20_05 约第61帧，非所有照片均悬旗，风向和尺寸估计。'})
# 每个绿篱附一层真实叶片。归一化后共享网格，保留单独可关的集合。
patches={}
def hedgefuzz(x,y,z,w,d,h,m,yaw,zone='S1'):
    token=(m,round(w/2),round(d/2),round(h,1))
    if token not in patches:
        r=random.Random(785+len(patches)*123)
        shades={'bush':('bush','lime','capleaf','privet'),'wine':('chocolate','wine','maroon','copper'),'lime':('sp','lime','privet','bush')}.get(m,('hedge','jade','leaf','privet'))
        if m=='红梢篱':shades=('hedge','jade','copper','leaf','maroon','wine','bush')
        density=5.7 if m=='红梢篱' else 1
        g=Mesh()
        def fleck(p,k):
            ang=r.random()*tau;t=r.uniform(.028,.061)
            a=Vector((cos(ang),sin(ang),r.uniform(-.28,.76)))*t
            b=Vector((-sin(ang),cos(ang),r.uniform(.08,.54)))*t*r.uniform(.37,.75)
            if k:
                a.z=t*.6
                b.z=t*.45
            def unit(pt):return (pt.x/w,pt.y/d,pt.z/h)
            g.plane([unit(p+a),unit(p+b),unit(p-a),unit(p-b)],r.choice(shades))
        for i in range(round(65*w*d*density)):fleck(Vector((r.uniform(-w*.5,w*.5),r.uniform(-d*.5,d*.5),h+r.uniform(-.006,.031))),0)
        for j in [-1,1]:
            for i in range(round(38*w*h*density)):fleck(Vector((r.uniform(-w*.5,w*.5),j*(d*.5+r.uniform(-.017,.04)),r.uniform(.04,h))),1)
            for i in range(round(38*d*h*density)):fleck(Vector((j*(w*.5+r.uniform(-.017,.04)),r.uniform(-d*.5,d*.5),r.uniform(.04,h))),1)
        patches[token]=buildmesh('修剪篱叶片 '+str(token),g.v,g.f,g.mi,list(g.keys),g.sm)
    o=locate(bpy.data.objects.new('修剪篱 │ 叶片',patches[token]),group(zone,'08 花木细节'),(x,y,z))
    o.scale=(w,d,h);o.rotation_euler.z=radians(yaw)
def leafbed(g,x,y,w,d,h,a,m,z=None,density=.32):
    k=F.uniform(-.2,.2)
    # 边缘自然起伏的等高色块
    t=Frame(x,y,0,a)
    def p(u,v,dz):
        X,Y=t.xy(u*w,v*d)
        return (X,Y,(z if z is not None else height(X,Y))+dz)
    count=max(15,round((w+d)*1.1))
    edge=[]
    for i in range(count):
        ang=i*tau/count
        rho=1+sin(3*ang+k)*.118+.046*cos(5*ang)
        edge.append((cos(ang)*rho*.5,sin(ang)*rho*.5))
    for i,(u,v) in enumerate(edge):
        l,n=edge[i-1]
        g.quad(p(l,n,.015),p(u,v,.015),p(u,v,h*.75),p(l,n,h*.75),m)
        g.plane([p(0,0,h*.9),p(l,n,h*.75),p(u,v,h*.75)],m)
    for j in range(max(count,round(w*d*density))):
        ang=j*2.4
        rho=F.uniform(.35,.982) if j>=count else 1
        u,v=(cos(ang)*rho*.482,sin(ang)*rho*.492) if j>=count else edge[j]
        s=F.uniform(.62,1.33)
        g.ball(*p(u,v,h*.67),s*min(.79,w*.27),s*min(.73,d*.36),h*.45+F.uniform(-.068,.133),m if F.random()<.94 else ('maroon' if m in ['wine','chocolate'] else 'privet'),6,4,.26,.18,F)
def flanks(gr):
    # v09 据 F91 和完整俯视影像分件，早期版本仍可复建
    if STAGE>=9:
        import mapbeds9
        mapbeds9.build()
    for s in [-1,1]:
        if STAGE>=9:pass
        elif s<0:
            for x,y,w,d,h,a,m in [(68,-213,19,8,.82,12,'wine'),(62,-211,9,4,.83,-26,'leaf'),(75,-222,33,9,.81,41,'wine'),(82,-226,28,6,.78,40,'hedge'),(86,-237,14,9,.64,2,'chocolate'),(76,-238,8,5,.68,14,'bush'),(73,-234,7,4,.64,14,'lime'),(75,-246,23,7,.76,-35,'wine'),(61,-252,12,4,.57,-21,'lime'),(58,-223,7,4,.72,26,'bush'),(89,-207,17,5,.71,11,'chocolate')]:
                leafbed(gr,x*s,y,w,d,h,a,m)
        else:
            for i in range(15):
                x=56+(i%3)*9.63+F.uniform(-3,3);y=-209-(i//3)*8.78+F.uniform(-2.1,2)
                w=F.uniform(8,18);d=F.uniform(4.31,8.11)
                leafbed(gr,x,y,w,d,.75+F.uniform(-.179,.11),F.uniform(-51,49),['chocolate','lime','wine','wine','bush'][i%5])
        # 对景、路口绿篱及树池
        for j in range(10):
            gr.box(s*(31+j*11.8),-194,4.86,3.13,3.11,.19,'stone',top='earth')
            gr.box(s*(31+j*11.8),-194,5.04,2.86,2.86,.31,'hedge')
        for x,y,r in [(23.25,-198.1,1.32),(20.8,-175.2,1.52),(8.73,-174.2,1.92),(22.26,-260.63,1.43)]:
            if STAGE>=17 and (y<-195 or x>18):continue
            z=height(x,y)
            gr.box(x*s,y,z+.24,4.06,3.86,.42,'hedge')
            gr.ball(x*s,y,z+.93,r,r,.91,'jade',10,6,.5,.18,F)
            for i in range(14):
                a=i*2.4;u,v=polar(x*s,y,r*.66,math.degrees(a))
                gr.rod((x*s,y,z+1.17),(u,v,z+F.uniform(1.45,2.36)),.22,'leaf',5,.024)
def stone(g,gr,c):
    # 参照动图中的折角外轮廓做平坦刻字面，降低圆球感
    z=4.8
    edge=[(-4.3,.77),(-4.23,1.48),(-2.9,2.54),(-1.1,2.91),(.73,3.32),(2.16,3.11),(3.38,2.38),(4.46,1.12),(4.07,.59),(.28,.48)]
    def p(k,j):
        x,h=edge[k]
        if j==1 and STAGE>=5:return (x*.88+.12,-169.544+(.093 if abs(x)>3.1 else 0),z+h*.86+.22)
        if j==1:return (x*.88+.12,-169.39+(.122 if abs(x)>2.1 else 0),z+h*.86+.22)
        if j==2:return (x*1.05,-168.61+F.random()*.34,z+h)
        if j==3:return (x*.93,-167.21+F.random()*.46,z+.093+h*.92)
        return (x*.86,-166.63,z+h*.85)
    rings=[[p(i,j) for i in range(len(edge))] for j in [1,2,3,4]]
    for i in range(len(edge)):
        for j in range(3):
            g.quad(rings[j][i],rings[j][i-1],rings[j+1][i-1],rings[j+1][i],'sand')
        g.plane([rings[0][i],rings[0][i-1],(0,-169.544 if STAGE>=5 else -169.535,6.98)],'sand')
        g.plane([rings[-1][i-1],rings[-1][i],(0,-166.31,6.68)],'sand')
    if STAGE>=5:
        import seal
        seal.stone(c)
    else:
        # 小印面为占位，不将不可辨文字转为确定题字
        t=Mesh()
        for i in range(44):
            a=i*tau/44;b=a+tau/44
            t.rod((.485*cos(a),-169.531,6.846+.542*sin(a)),(.485*cos(b),-169.531,6.846+.542*sin(b)),.017,'carved',4)
        for j in range(2):
            for i in range(4):
                t.box(.106*(i-1.5),-169.545,6.883-j*.344+.014*(i%2),.037,.022,.22+.017*i,'carved')
            for i in range(2):
                t.box(.034,-169.545,6.941-j*.344+.096*i,.393,.023,.035,'carved')
        t.finish('明德 │ 石面刻痕范围（字样待核）',c,prop={'来源':'P20_04 可辨色印，内容不可辨，仅代形'})
    gr.box(0,-168,5.309,12.64,4.38,.67,'wine' if STAGE>=5 else 'hedge')
    gr.box(0,-168,5.042,12.89,4.56,.34,'granite')
    hedgefuzz(0,-168,5.309,12.64,4.38,.67,'wine' if STAGE>=5 else 'hedge',0)
def threshold(g):
    # P21_05 花坛离校名有一定退距，远大近小为视角造成，不拉宽石块作补偿
    for i in range(37):
        x=(i-18)*.417;y=-354.19-.045*x*x
        d=2.76-.023*x*x
        for j in range(3):
            g.ball(x+F.uniform(-.1,.1),y+(j-1)*d*.67,.197,F.uniform(.441,.78),d*.57,.35+F.uniform(-.098,.084),'chocolate' if F.random()<.78 else 'maroon',9,5,.5,.2,F)
    for i in range(64):
        x=(i-31.5)*.632;y=-366.16+sin(x/5.63)*.862
        for j in range(3):
            g.ball(x,y-j*1.15,.083,.85,1.02,F.uniform(.27,.47),['chocolate','privet','bush'][j],8,4,.3,.176,F)
    for i in range(6):
        x=(i-2.5)*3.47
        for k in range(4):
            g.box(x+F.uniform(-.32,.32),-344.46,.18,.107,.105,2.54,'bark')
            g.ball(x+F.uniform(-.87,.87),-344.28,2.93+F.uniform(-.16,.62),1.13,.87,.91,'wine' if k%2 else 'chocolate',10,5,.9,.19,F)
        y=-348.12-abs(2.5-i)*.24
        g.box(x,y,.05,.624,.4,.436,'steel')
        g.box(x,y-.021,.476,.552,.337,.084,'led')
