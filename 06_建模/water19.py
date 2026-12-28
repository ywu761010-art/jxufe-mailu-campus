"""荟庐东侧西湖。上北坐标，以米为单位。岸顶、常水面和曲率均为估算。"""
from fieldtools15 import *
from mathutils.geometry import tessellate_polygon
# I01 正射底图、G35_07 与 F073–077 的方位关系。保留模型道路中心作为约束。
C=(-194.94,-163.85)
B=Frame(-198.533,-194.263,4.8,9.62)
W=Frame(0,0,4.8)
LEVEL=4.027
ZONE=(-237.05,-245.,-173.5,-126.2)
palette.update(dict(grip19='a4a092',guard19='bdb4a5',lake19='4a6b54',slate19='51483e',patina19='6e675b',rock19='544941',rockB19='7d6f61',
    basalt19='615850',salt19='a99782',white19='e3e0d8',chain19='7c8280',cap19='cecbc2',
    sea19='4d6770',turf19='888849',fray19='62663d',edge19='a8a199',brass19='a8996d',bark19='816451',
    dark19='45413b',slip19='999488',river19='58534a',pale19='b1a999',twig19='a28a73',brown19='5f4635',
    seat19='73695c',spot19='d44c26',stalk19='dad5c7'))
def ease(points,n=4):
    out=[];v=[points[0]]+points+[points[-1]]
    for a,b,c,d in zip(v,v[1:],v[2:],v[3:]):
        for k in range(n):
            t=k/n
            out.append(tuple(b[j]+.5*t*((-a[j]+c[j])+t*((2*a[j]-5*b[j]+4*c[j]-d[j])+t*(-a[j]+3*b[j]-3*c[j]+d[j])))for j in [0,1]))
    return out+[points[-1]]
# 东岸内弯至石阶，再沿北湾、荟庐、南湖绕回。沿着轮廓走时水在左，石岸在右。
# 两张桥上照片中第 1–6 柱同名配对。近桥转弯处 7–10 柱只有一张可数。
EDGE=[(-194.4128,-175.5424),(-192.5984,-176.215),(-190.918,-177.2696),(-189.4539,-178.5566),
      (-188.346,-180.0362),(-187.6242,-181.6697),(-187.2451,-183.4025),(-187.2367,-185.1493),
      (-187.6558,-186.801),(-188.5407,-188.2722)]
BRIM=[B.xy(5.944,-.6),B.xy(5.966,1.797),(-191.225,-190.791),(-189.85,-189.623)]
COVE=ease(BRIM+EDGE[::-1]+[polar(*C,12.859,267.85)],5)
ARC=arc(*C,12.859,267.85,96.74,113)
SIDE=ease([ARC[-1],(-193.896,-150.58),(-191.226,-150.316),(-189.914,-149.407),(-189.962,-147.195),
    (-191.962,-143.495),(-195.198,-140.148),(-200.609,-137.426),(-208.387,-136.237),(-216.113,-136.128),
    (-221.038,-138.896),(-226.176,-144.994),(-230.057,-151.386),(-233.352,-160.802),(-233.978,-168.043),
    (-231.947,-175.19),(-228.044,-179.942),(-222.902,-182.523),(-215.747,-184.268),(-211.216,-186.746),
    (-207.579,-190.231),B.xy(-6.357,2.52),B.xy(-6.119,-.26),B.xy(-6.204,-1.945),
    (-204.364,-201.381),(-204.087,-207.669),(-203.811,-214.498),(-202.32,-221.647),
    (-199.544,-229.807),(-196.848,-238.481),(-194.681,-242.401),(-191.847,-243.674),
    (-186.004,-243.36),(-182.917,-241.718),(-182.519,-237.041),(-182.984,-227.449),(-183.403,-216.062),
    (-184.59,-209.695),(-186.969,-204.195),(-189.812,-199.785),(-191.825,-196.436),COVE[0]],5)
SHORE=COVE[:-1]+ARC[:-1]+SIDE[:-1]
# 亲水木条平台低于草地，水面在平台下面多留一圈，在靠内沿处收口。
PIT=COVE+arc(*C,11.062,267.85,96.74,113)+SIDE[:-1]
from way19 import DRIVE,WALK,path
def notch(g):
    # 原网格已在此矩形让出空间。孔内壁和水面分件可编辑，孔外三角网与旧草坪同高。
    x0,y0,x1,y1=ZONE
    op=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    holes=PIT[::-1]if area(PIT)>0 else PIT
    loops=[[Vector((x,y,4.8))for x,y in p]for p in (op,holes)]
    vs=loops[0]+loops[1];count=0.
    for indices in tessellate_polygon(loops):
        tri=[vs[i] for i in indices]
        a=area([(v.x,v.y)for v in tri])
        if abs(a)<1e-8:continue
        count+=abs(a)
        g.plane([tuple(v)for v in (tri if a>0 else tri[::-1])],'grass')
    assert abs(count-(abs(area(op))-abs(area(PIT))))<.111,(count,area(PIT))
def border(g,line,top=4.93):
    # 湖边低石壁按照片逐段排出高低不齐的石块，不把整圈画成平栏杆。
    rng=random.Random(260003)
    g.stripe(line,.416,top-.085,'river19',1.264)
    rs=(.448,.42,.29)
    for j,h in enumerate(rs):
        for k,f in enumerate(along(line,(.884,.691,.872)[j],start=.36 if j!=1 else .161)):
            z=top-1.157+sum(rs[:j]);m=rng.choice(('rock19','basalt19','rockB19','patina19','slate19','brown19'))
            w=(.483,.386,.463)[j];b=.334+rng.uniform(-.091,.071)
            if j==2:
                n=.093 if f.y<-204 else .067
                g.ball(*f.pt(0,.079,z+.138),w*1.16,b,.165+n*rng.random(),m,7,4,.117,rng.uniform(.082,.161),rng,False)
            else:
                x,y=f.xy(0,.12)
                g.ball(x,y,z+.197,w*1.203,b+.06,.236+.038*rng.random(),m,6,4,.118,rng.uniform(.122,.207),rng,False)
def railing(g,line,custom=None):
    # F075 可辨白柱和三道自然下垂的金属链。
    l=pathlen(line)
    posts=[line[0]]+[v.xy(0,0)for v in along(line,l/round(l/1.953),start=l/round(l/1.953),end=.26)]+[line[-1]]
    if custom:posts=custom
    for i,(x,y)in enumerate(posts):
        a,b=posts[max(0,i-1)],posts[min(len(posts)-1,i+1)]
        f=Frame(x,y,4.951,degrees(atan2(b[1]-a[1],b[0]-a[0])))
        f.box(g,0,0,-.09,.194,.186,1.001,'white19')
        f.box(g,0,0,-.026,.222,.216,.127,'cap19')
        for j in range(3):f.cyl(g,0,0,.307+.208*j,.047,.047,'chain19',8)
        if not i:continue
        u,v=posts[i-1];dx=x-u;dy=y-v
        for j in range(3):
            prev=None
            for k in range(16):
                t=k/15
                z=5.29+j*.21-(.076+.015*j)*4*t*(1-t)
                p=(u+t*dx,v+t*dy,z)
                if prev:g.rod(prev,p,.012,'chain19',6)
                prev=p
    return len(posts)
def clipped(g,f,i):
    # 绕木台的花箱是紧密修剪的枝叶，保留深浅变化，不作整块鲜亮纯色。
    rng=random.Random(19341+i)
    m=('claret19','moss19','hedge19','moss19','claret19','honey19','claret19','bud19')[i]
    palette.update(dict(claret19='5d3932',moss19='48541e',hedge19='635136',honey19='868231',bud19='66513b',copper19='774530'))
    f.box(g,10.612,0,1.066,1.334,2.214,.394,m)
    for j in range(4):
        for k in range(7):
            x=10.619+.311*(j-1.5);y=(k-3)*.306
            g.ball(*f.pt(x,y,1.352+rng.uniform(-.038,.003)),.303,.297,.243,
                   m if (j+k)%5 else ('copper19'if i in (0,4,6)else'hedge19'),7,4,noise=.139,R=rng,smooth=False)
def plank(u):
    g=Mesh();p=Mesh();t=Mesh()
    # F073、F075 可见弧形栈台、石球、台阶间隔与花箱。压低木面但不把草地盖在上面。
    for j in range(221):
        a=96.599+.776*j
        g.arcb(*C,11.031,12.879,a,a+.739,4.139,.158,('bark19','brown19','twig19','bark19','bark19')[j%5],1)
    g.arcb(*C,12.802,12.943,96.436,268.01,4.068,.144,'brown19',114)
    g.arcb(*C,10.765,11.359,96.436,268.01,3.9,1.067,'seat19',122)
    for i in range(19):
        ang=101.022+8.967*i
        if i in (6,11,15):continue
        x,y=polar(*C,12.369,ang)
        p.cylinder(x,y,4.289,.192,.099,'seat19',12,.183)
        p.ball(x,y,4.518,.164,.164,.164,'pale19',12,7)
    for i in range(8):
        a=104.72+20.122*i
        f=Frame(*C,4.297,a+6.523)
        g.arcb(*C,9.73,11.455,a,a+13.447,4.296,1.008,'edge19',10)
        g.arcb(*C,9.675,11.509,a-.164,a+13.602,5.281,.071,'pale19',12)
        g.arcb(*C,9.819,11.379,a+.636,a+12.829,5.349,.053,'dark19',10)
        clipped(t,f,i)
    for j in range(4):
        a=10.641+j*.38
        for i in range(8):
            k=118.157+i*20.122
            g.arcb(*C,a,a+.387,k,k+6.635,4.255,.674-j*.157,'slip19',7)
            g.arcb(*C,a+.321,a+.391,k,k+6.635,4.914-j*.157,.022,'pale19',7)
    # F077 灯杆下方的末级落到栈台，靠墙留有石球。
    p.ball(-195.918,-176.264,4.518,.159,.159,.159,'pale19',14,8)
    p.cylinder(-195.918,-176.264,4.285,.134,.11,'seat19',12)
    for j in range(4):
        k=259.102;z=4.966-j*.169
        a=10.761+.406*j
        g.arcb(*C,a,a+.413,k,267.885,4.246,z-4.246,'grip19',8)
        g.arcb(*C,a+.368,a+.423,k,267.885,z-.02,.025,'paver19',8)
    src='F073 F074 F075 F077 G35_07 P21_17 G47_07'
    piece(u,g,'亲水台','顺弧木条、矮花箱和分段临水踏步',.006,src)
    piece(u,p,'亲水台','间隔圆石与小垫座',.003,src,'照中可辨圆石，数目及准确间距未核。')
    piece(u,t,'亲水台','花箱内深红与绿色矮篱',0,src)
def shore(u):
    # 高程从岩岸和白栏在视野中的比例估得。场地挖空后，水面低于路面，无需用贴片遮草坪。
    g=Mesh();t=Mesh();p=Mesh()
    g.prism(PIT,3.772,LEVEL-3.772,'lake19')
    ob=piece(u,g,'湖面与驳岸','西湖 │ 两湾同一水面',0,'F071 F073 F074 F075 F076 F077 I01 G36_07')
    ob['水面高程估计米']=LEVEL;ob['临水台下含水面']=round(abs(area(PIT)),2)
    ob['可见岸线平面估计']=round(abs(area(SHORE)),2)
    border(t,SIDE,4.826)
    border(t,COVE,4.894)
    # 连接岸边与石阶前场，近岸垂链白柱只压在石缘上。
    for k in range(5,len(COVE)-1):
        a,b=COVE[k:k+2]
        dx=b[0]-a[0];dy=b[1]-a[1];v=hypot(dx,dy)
        def strip(pt,d,s=.0):return (pt[0]+(dy*d+dx*s)/v,pt[1]+(-dx*d+dy*s)/v)
        w=min(2.64,max(.488,.992+max(0,k-28)*.11))
        t.prism([strip(a,.27,-.301),strip(b,.27,.294),strip(b,w,.363),strip(a,w,-.378)],4.766,.166+.002*(k%3),'slip19')
        if k%2==1:t.prism([strip(a,.422,-.005),strip(a,.422,.006),strip(a,w-.25,.006),strip(a,w-.25,-.005)],4.85,.089,'river19')
    t.stripe(COVE,.852,4.969,'cap19',.177)
    t.stripe(SIDE[:21],.83,4.963,'cap19',.183)
    for x,y in [COVE[-1],SIDE[0]]:
        t.box(x,y,4.021,.859,.813,.92,'basalt19')
    nb=railing(p,COVE[5:],[BRIM[1],BRIM[2],BRIM[3]]+EDGE[::-1])+railing(p,SIDE[:21])
    piece(u,t,'湖面与驳岸','环湖砌石与东西湾转角压顶',0,'F071 F073 F074 F075 F076 F077 C08_05')
    ob=piece(u,p,'白桩栏','分段方白柱与三垂链',.003,'F073 F075 F077')
    ob['白柱估放数']=nb
    plank(u)
    g=Mesh();t=Mesh();p=Mesh()
    # 南湖东岸 F076。与北侧星纹看台分开，直路留出散步空间。
    for i,(x,y)in enumerate([(-178.351,-209.465),(-176.64,-220.745),(-176.462,-232.184),(-203.054,-223.11)]):
        f=Frame(x,y,4.81,(-86 if i<3 else 71.7))
        for side in (-1,1):f.box(t,.809*side,0,0,.23,.617,.391,'river19')
        for j in range(5):f.box(t,0,.126*(j-2),.39,2.193,.12,.082,'seat19'if j%3 else 'patina19')
    for i in range(21):
        f=Frame(-181.673+.18*sin(i),-216.363-1.092*i,4.81)
        if i%5==4:
            lamp(t,f,1.094,0,.024,3.98)
    for x,y in [(-230.766,-180.01),(-222.39,-184.872),(-207.863,-203.736),(-187.859,-203.286),(-229.892,-145.28),(-200.827,-134.05)]:
        lamp(g,W,x,y,0,4.336)
    # 西南湖口救生圈的外壳与支架，不涉及设备内部。
    for x,y,a in [(-231.226,-187.662,58),(-228.44,-145.223,8)]:
        f=Frame(x,y,4.8,a)
        f.cyl(p,0,0,.011,.043,1.856,'dark19',10)
        for j in range(32):
            def q(n):return .49*cos(pi*n/16),-.114,1.239+.49*sin(pi*n/16)
            f.rod(p,q(j),q(j+1),.103,'white19'if j%8<2 else 'spot19',8)
        f.rod(p,(-.35,-.101,1.814),(.35,-.101,1.814),.032,'chain19',8)
    bg=Mesh()
    rng=random.Random(7425)
    for i,(x,y,a,b,h) in enumerate([(-206.709,-192.21,1.17,.946,3.467),(-207.453,-191.472,1.298,.977,3.866),
            (-208.341,-190.416,1.329,1.104,3.72),(-209.131,-189.58,1.35,1.022,3.338),(-210.338,-188.347,.883,1.128,1.149),
            (-206.697,-199.036,1.348,.914,1.491),(-204.936,-198.241,.816,.674,1.123),(-192.453,-197.573,.584,.881,.931)]):
        for j in range(42):
            v=2.4*j;r=sqrt((j+.5)/42)
            pos=x+cos(v)*a*r,y+sin(v)*b*r,4.762+h*(1-r*r*.654)
            bg.ball(*pos,.503,.407,.568,rng.choice(('holly15','moss19','leaf19','fray19')),7,5,noise=.201,R=rng,smooth=False)
            if j%2:bg.rod((x,y,4.684),pos,.034,'bark19',6)
            if i<4 and j<27:
                for k in range(3):
                    pt=pos[0]+rng.uniform(-.47,.47),pos[1]+rng.uniform(-.372,.372),pos[2]+rng.uniform(.04,.48)
                    bg.ball(*pt,.264,.261,.235,rng.choice(('leaf19','fray19','holly15')),6,4,noise=.329,R=rng,smooth=False)
    piece(u,bg,'临湖小品','桥边低矮成片灌木',0,'F073 F074 F076','靠桥两侧的深色树丛，仅据桥上视线估计位置和高度。')
    piece(u,t,'临湖小品','南湾长凳与路灯',.009,'F076','F076 两岸有灯及长凳。数量、宽度和背侧排列示意。')
    piece(u,g,'临湖小品','岸边分散灯杆',.003,'F073 F074 F076')
    piece(u,p,'临湖小品','救生圈与支座',0,'F070 F071 F073 F074','点位与数量示意。')
def material():
    m=materials['lake19']
    nodes=m.node_tree.nodes;link=m.node_tree.links.new
    surf=nodes.get('Principled BSDF')
    surf.inputs['Metallic'].default_value=.076
    surf.inputs['Roughness'].default_value=.098
    surf.inputs['IOR'].default_value=1.335
    surf.inputs['Specular IOR Level'].default_value=.93
    # 小幅法线起伏。水中倒影由场景光线生成，不引用底图。
    sample=nodes.new('ShaderNodeTexCoord');sample.location=(-780,-45)
    for scale,detail,y in ((3.833,4,-170),(.163,2,235)):
        tex=nodes.new('ShaderNodeTexNoise');tex.location=(-556,y)
        tex.inputs['Scale'].default_value=scale;tex.inputs['Detail'].default_value=detail
        link(sample.outputs['Object'],tex.inputs[0])
        if y<0:
            b=nodes.new('ShaderNodeBump');b.location=(-303,y)
            b.inputs['Strength'].default_value=.193;b.inputs['Distance'].default_value=.011
            link(tex.outputs[0],b.inputs['Height']);link(b.outputs[0],surf.inputs['Normal'])
        else:
            c=nodes.new('ShaderNodeValToRGB');c.location=(-341,y)
            for i,v in enumerate(('204c40','619562')):
                c.color_ramp.elements[i].color=rgbhex(v)
            link(tex.outputs[0],c.inputs[0]);link(c.outputs[0],surf.inputs['Base Color'])
    for name in ('huiglass19','huidoor19'):
        m=materials[name];n=m.node_tree.nodes;L=m.node_tree.links.new
        b=n.get('Principled BSDF');b.inputs['Metallic'].default_value=.256;b.inputs['Roughness'].default_value=.142
        b.location=(-400,233)
        trans=n.new('ShaderNodeBsdfTransparent');trans.location=(-355,-396)
        mix=n.new('ShaderNodeMixShader');mix.location=(83,54)
        mix.inputs[0].default_value=.39 if name=='huiglass19'else .536
        trans.inputs[0].default_value=rgbhex('afc6c3')
        L(b.outputs[0],mix.inputs[1]);L(trans.outputs[0],mix.inputs[2])
        out=next(q for q in n if q.type=='OUTPUT_MATERIAL');out.location=(356,60);L(mix.outputs[0],out.inputs[0])
    for key in ('rock19','rockB19','basalt19','ash19','river19','patina19','slate19','salt19','grip19','guard19','shelf19','line19','stoneStep19','huiconcrete19','bark19','brown19','twig19'):
        if key not in materials:continue
        m=materials[key];n=m.node_tree.nodes;link=m.node_tree.links.new
        sh=n.get('Principled BSDF')
        texture=n.new('ShaderNodeTexCoord');texture.location=(-1101,77)
        sc=n.new('ShaderNodeVectorMath');sc.operation='MULTIPLY';sc.location=(-888,57)
        sc.inputs[1].default_value=(1.,1.134,2.989)
        link(texture.outputs['Object'],sc.inputs[0])
        noise=n.new('ShaderNodeTexNoise');noise.location=(-663,92)
        noise.inputs['Scale'].default_value=3.338;noise.inputs['Detail'].default_value=6.642
        noise.inputs['Roughness'].default_value=.745
        link(sc.outputs[0],noise.inputs[0])
        p=n.new('ShaderNodeValToRGB');p.location=(-378,170)
        bright=rgbhex(palette[key])
        for i,d in enumerate((.431,1.561)if key in ('rock19','rockB19','patina19','slate19','basalt19','ash19','salt19','river19')else (.817,1.117)):
            mark=p.color_ramp.elements[i];mark.position=.25+.5*i
            mark.color=(*[min(1.,c*d)for c in bright[:3]],1.)
        link(noise.outputs['Fac'],p.inputs['Fac']);link(p.outputs[0],sh.inputs['Base Color'])
        b=n.new('ShaderNodeBump');b.location=(-382,-142)
        b.inputs['Strength'].default_value=.311;b.inputs['Distance'].default_value=.025
        link(noise.outputs['Fac'],b.inputs['Height']);link(b.outputs[0],sh.inputs['Normal'])
