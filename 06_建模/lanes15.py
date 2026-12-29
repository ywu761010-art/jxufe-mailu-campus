"""北区七号门内。旧 road 中心线保留，路面按地段拆分，不将楼后三条支路误作停车路。"""
from fieldtools15 import *
palette.update(dict(seam15='797979',redbrick15='974f47',brickB15='9d5846',brickC15='b16a56',paveB15='85827c',paveC15='8b8b87',
                    paverK15='717274',verge15='6f7f39',ring15='5e5d56',curb15='aca899',leafB15='466038',stoneB15='b3b3aa'))
def grey(g,f,x,y,w,d,z=.192,seed=15):
    slab(g,f,x,y,w,d,z-.011,'paverK15')
    running(g,f,x,y,w,d,z,.801,.409,('paveB15','paveC15','paving15','grey15','shade15'),seed,.012)
def flags(g,f,s,x,y):
    # 白杆挑灯和一对绛红路旗。旗面在 F122 看不清字。
    b=f.sub(x,y,0,s*90)
    b.cyl(g,0,0,.119,.176,.307,'slate15',10,.135)
    b.cyl(g,0,0,.405,.116,6.761,'silverG15',12,.051)
    b.rod(g,(0,0,6.215),(0,-.971,7.183),.047,'white15',9,.035)
    b.rod(g,(0,0,7.11),(0,-1.573,7.216),.048,'white15',9,.039)
    b.box(g,0,-1.548,7.145,.312,.895,.108,'steel15')
    b.box(g,0,-1.591,7.119,.271,.747,.038,'pearl15')
    for j in (-1,1):
        q=j*.416
        for z in (2.941,4.931):b.rod(g,(0,0,z),(0,j*.873,z),.021,'slate15')
        for i in range(7):
            b.box(g,sin(i*.51)*.042,j*(.133+.097*i),2.964,.027,.101,1.934,'flag15'if i<5 else 'ruby15')
        for z in (3.051,4.778):b.box(g,.026,q,z,.027,.602,.022,'pearl15')
def avenue(u):
    f=Frame(2,0,5.55)
    g,t,m=Mesh(),Mesh(),Mesh()
    for s in (-1,1):
        for a,b in ([(439,587)] if s<0 else [(440,455),(461,496),(501.8,504),(510,533),(547,555),(562,586)]):
            w=3.241
            slab(g,f,s*7.221,(a+b)/2,w,b-a,.182,'paving15')
            tile(g,f,s*7.221,(a+b)/2,w,b-a,.188,6,round((b-a)/.984),'grey15',.017)
            if s<0:
                for h in range(7):
                    hedge(m,f,s*10.021,449+20.8*h,.014,1.149,18.78,.711,'holly15',h)
        for i,y in enumerate([451.18,473.71,492.51,519.074,548.551,573.055]):
            flags(t,f,-s,s*6.442,y+.942*s)
    for row in __import__('trees').plantlog:
        if not row[-1].startswith('R39 · 银杏'):continue
        x,y=row[2],row[3]
        # 树穴沿旧版落点保留，分层另取秋叶。
        for j in (-1,1):
            g.box(x+.838*j,y,5.697,.096,1.771,.096,'curb15')
            g.box(x,y+.838*j,5.697,1.582,.096,.096,'curb15')
        g.box(x,y,5.693,1.582,1.582,.051,'ginkgoSoil')
        t.cylinder(x,y,5.746,.191,1.271,'lime15',11,.142)
    piece(u,g,'01 林荫轴','两侧灰石路、树穴和接驳口',.003)
    piece(u,t,'02 白杆与旗','挑灯、路旗及树脚',.004,'F122 U09 U21','树脚涂白、旗形和灯臂按照片概化，旗面字样未辨')
    piece(u,m,'03 路缘灌木','分段绿篱',0)
def north(u,f):
    g,t,b=Mesh(),Mesh(),Mesh()
    for s in (1,-1):
        # 与原路面接在铺装分色线上。
        slab(g,f,80.57,s*3.381,133.8,2.614,.163,'asphalt15')
        for k in (-1,1):f.box(g,80.571,s*(3.381+k*1.227),.157,133.8,.103,.018,'line15')
        for a,d in ([(14.11,53.8),(79.27,122.34),(140.223,147.36)] if s>0 else [(14.11,41.354),(46.552,78.28),(82.548,112.731),(118,147.36)]):
            f.box(t,(a+d)/2,s*4.775,.016,d-a,.185,.209,'curb15')
    # 只标出停车分段与相对排向，不逐辆描摹。
    count=0
    for a,d in [(14.011,53.766),(79.44,121.584),(140.337,147.363)]:
        seg=round((d-a)/5.894)
        for i in range(seg+1):
            x=a+(d-a)*i/seg
            f.box(g,x,3.381,.157,.132,2.452,.023,'line15')
            if i<seg and count not in (3,10,14):
                car(u,f.sub(x+(d-a)*.5/seg,3.389,.169,-90 if count%4 else 90),[1,2,5,2,3,2,0][count%7],'F127 F129','02 靠一栋 · 汽车')
            count+=1
    r=random.Random(127)
    for i in range(119):
        x=15.112+i*1.104
        if (40.36<x<46.983 or 79.6<x<83.94 or 110.27<x<117.9 or r.random()<.116):continue
        moto(u,f.sub(x+r.uniform(-.073,.084),-3.438+r.uniform(-.202,.208),.166,-6+r.uniform(-8,9)),r.choice([0,1,1,1,2,4,0]),'F127 F128','03 靠三栋 · 两轮车')
    # 石板扇铺直通一栋门，右侧延长到二栋侧门并从一、二栋之间穿过去。
    grey(g,f,66.145,8.932,25.978,13.716,.191)
    grey(g,f,131.426,9.581,17.601,14.882,.19)
    if stage.STAGE>=24:grey(g,f,73.6,30.309,8.101,29.032,.195,19)
    else:grey(g,f,73.6,30.792,8.101,29.998,.195,19)
    if stage.STAGE>=24:
        # F132-133: the lawn meets the corner, with only a short grey spur in front of 1.
        grey(g,f,66.268,39.103,6.632,1.632,.193,37)
        grey(g,f,64.112,39.254,2.633,1.18,.201,37)
        f.box(t,66.22,39.972,.041,6.607,.12,.209,'curb15')
        for i in range(5):
            f.box(t,69.488,40.426+i*.964,.041,.125,.952,.212,'curb15')
    else:grey(g,f,66.218,41.116,6.664,7.637,.198,37)
    if stage.STAGE>=24:grey(g,f,78.679,40.982,2.055,7.562,.195,37)
    else:grey(g,f,78.644,41.065,2.097,7.727,.195,37)
    for x,y,w,d in [(43.889,-8.683,5.186,13.188),(80.468,-17.51,4.514,31.08),(115.501,-8.48,5.714,12.97)]:
        grey(g,f,x,y,w,d,.193,29)
    if stage.STAGE>=24:
        for x,y in [(70.297,36.224),(71.477,36.036),(72.412,41.511)]:
            f.cyl(t,x,y,.19,.438,.016,'ring15',36)
            f.cyl(t,x,y,.205,.388,.011,'iron15',36)
            for l in range(-5,6):
                w=sqrt(.372**2-(l*.065)**2)
                f.box(t,x+l*.065,y,.215,.019,w*2,.003,'slate15')
    for x,y in ([(74.251,12.614),(59.42,7.238)]if stage.STAGE>=24 else [(74.251,12.614),(72.365,38.704),(59.42,7.238)]):
        f.box(t,x,y,.19,.634,.749,.018,'ring15')
        f.box(t,x,y,.204,.579,.697,.012,'step15')
        for j in range(9):f.box(t,x-.238+j*.059,y,.216,.014,.646,.009,'grey15')
    for j in range(9):
        x=62.106+.116*j
        f.box(t,x,-14.533+j*.952,.015,1.332,.679,.103,'shade15','tile15')
    for x in (15.56,22.33,31.312,38.17,44.3,50.048,83.88,94.4,103.129,117.8):
        bush(b,f,x,12.886,.067,1.091,1.54,'holly15'if x<40 or x>80 else 'ball15',round(x))
    for x in (21.4,31.313,51.683,58.667,69.039,89.929,114.261,127.56):
        bush(b,f,x,-10.631,.018,1.032,1.272,'holly15',round(x))
    for z,k,x,y,h,name in __import__('trees').plantlog:
        xx,yy=local(f,x,y)
        if abs(abs(yy)-5.86)<.48 and 12<xx<144:
            o=bpy.data.objects[name]
            t.cylinder(x,y,5.577,.145,1.307,'lime15',10,.135)
    piece(u,g,'01 停车与灰砖通道','两边线、门前灰石路及前坪',0,'F127 F128 F129 F130 F131 F133 U21','图上白线分段和灰砖范围外推。右侧延伸连接楼间支路，车道净宽由旧中心线估放。')
    piece(u,t,'04 路缘细部','边石、树干和井盖',.003)
    piece(u,b,'05 门前绿化','入口两侧球灌木')
def redwalk(u,f,lane):
    g,t,b=Mesh(),Mesh(),Mesh()
    slab(g,lane,67.78,0,123.688,4.401,.167,'paverK15')
    running(g,lane,67.78,0,123.68,4.221,.181,.464,.248,('brickB15','redbrick15','brickC15'),82,.012)
    for s in (-1,1):
        lane.box(g,67.773,s*2.118,.052,123.71,.166,.153,'curb15')
        for i in range(7):
            x=16+i*14.417
            if 29<x<52 or 84<x<119:continue
            hedge(b,lane,x,s*3.75,.058,7.714,1.402,.831,'holly15'if i%3 else 'wine15',i)
        for i in range(8):
            x=23+i*12.88
            if 35<x<51 or 88<x<114:continue
            if s>0:continue
            bush(b,lane,x,s*5.934,.043,1.38,1.99,'leafB15',i)
    # 靠北排圆冠，侧门正前方让空。
    for j in range(18):
        x=12.899+j*6.493
        if any(abs(x-x1)<5.061 for x1 in (36.38,70.27,102.61)):continue
        y=3.357
        r=random.Random(j+213)
        lane.cyl(b,x,y,.038,.114,1.386,'lime15',11,.094)
        lane.cyl(b,x,y,1.42,.094,1.696,'bark15',9,.056)
        b.ball(*lane.pt(x,y,3.527),1.551,1.539,1.663,'leafB15',12,7,noise=.084,R=r,smooth=False)
        for a in range(8):
            dx=.931*cos(a*tau/8);dy=.92*sin(a*tau/8)
            b.ball(*lane.pt(x+dx,y+dy,3.415+r.uniform(-.41,.326)),.88,.828,1.065,
                   'holly15' if a%3 else 'ball15',9,6,noise=.118,R=r,smooth=False)
    for j in [-1,0,1]:
        lane.cyl(t,10.253,j*1.582,.18,.307,.079,'stone15',16,.273)
        t.ball(*lane.pt(10.253,j*1.582,.463),.313,.313,.319,'stoneB15',16,11)
    # 3、4 的门在南面。7、8 对应北面。楼间跨过这条路时不叠铺停车位。
    for i,(num,x,y) in enumerate([(3,46.893,-34.11),(4,112.79,-33.79),(7,55.49,-64.373),(8,115.33,-64.09)]):
        endpoint=-39.87-.0081*(x-8.789)+(2 if num<=4 else -2)
        grey(g,f,x,(endpoint+y)*.5,6.842,abs(y-endpoint),.191+i*.002)
        for s in (-1,1):
            bush(b,f,x+4.861*s,y+(-2.52 if num<7 else 5),.071,1.069,1.694,'ball15',31+i)
    grey(g,f,80.468,-48.811,4.484,31.585,.189,42)
    for j in range(18):
        x=69.961+sin(j*.359)*.774
        f.box(t,x,-43.4-j*1.069,.025,1.117,.839,.173,'step15','paving15')
    for j in range(19):
        f.box(t,35.314+.12*j,-62.11+j*.976,.046,1.851,.668,.122,'step15')
    piece(u,g,'01 砖路与支路','直线红砖与分支石路',0)
    piece(u,t,'02 石球和踏步','入口三个石球、草地踏石',.006,'F124 F126','石球间距与踏步方向估计')
    piece(u,b,'03 侧边灌木','分段树篱与圆灌木')
def masonry(g,f,length,width,h,trim=True,motif=True):
    """横铺的灰砖，边缘双列红砖，约每五米一组红方心和横带。"""
    nx=max(10,round(length/.178));nx+=nx%2
    n=round(width/.299)
    d=width/n
    s=length/nx
    slab(g,f,length*.5,0,length,width,h-.009,'ring15',.159)
    r=random.Random(round(length*314))
    for i in range(nx):
        a=s*i;mid=(i+.5)*s
        t=(mid+.26)%5.088
        for j in range(n+i%2):
            b=-width/2+d*(j-i%2*.5)
            m=max(-width*.5,b+.009);p=min(width*.5,b+d)
            y=abs((m+p)*.5)
            if p<=m:continue
            red=(y>width*.5-.335 or .021<t<.421 or (motif and y<.681 and 2.163<t<3.421))
            col=r.choice(('brickB15','redbrick15','brickC15') if red else ('paveB15','paveC15','slate15','paverK15','grey15'))
            if stage.STAGE>=24:
                col=r.choice(('gardenBrick24','gardenAsh24','gardenRed24') if red else ('gardenA24','gardenB24','gardenC24','gardenD24','gardenE24'))
            f.quad(g,[(a,m,h),(a+s-.009,m,h),(a+s-.009,p,h),(a,p,h)],col)
    if trim:
        for b in [-1,1]:
            for i in range(round(length)):
                d=length/round(length)
                f.box(g,d*(i+.5),b*(width*.5+.054),h-.118,d-.013,.134,.183,'curb15')
def garden(u,f):
    g,b,t=Mesh(),Mesh(),Mesh()
    # 以 R46 的各段端点为准切分，在转角留平面搭接，R60 叉口不横砌路缘。
    for i,(a,v,z,w) in enumerate([(12.251,62.817,41.703,61.892),(41.79,47.284,41.77,68.469),
                                   (41.79,47.284,135.127,46.77),(135.127,46.77,135.71,68.778),
                                   (41.77,68.469,135.71,68.778),(135.42,57.77,154.162,57.89)]):
        if stage.STAGE>=16 and i in (0,5):continue
        d=hypot(z-a,w-v)
        r=f.sub(a,v,0,degrees(atan2(w-v,z-a)))
        if stage.STAGE>=24 and i==3:
            from garden24 import forecourt_pavers
            forecourt_pavers(g,r,d,4.65,.172)
        else:masonry(g,r,d,4.65 if i!=5 else 4.43,.166+.002*i,False)
        for s in (-1,1):
            if i==0 or i==5:cuts=[(1.96,d-2.287)]
            elif i in (1,3):
                if (i==1 and s<0) or (i==3 and s>0):cuts=[(2.349,d-2.351)]
                elif i==1:cuts=[(.02,12.24),(16.95,d-.02)]
                else:cuts=[(.02,8.75),(13.36,d-.02)]
            elif (i==2 and s>0) or (i==4 and s<0):
                x=43.6 if i==2 else 44.53
                cuts=[(2.718,x-2.264),(x+2.315,d-2.776)]
                if stage.STAGE>=24:
                    from garden24 import junctions
                    ends=junctions()
                    cuts=[(2.718,ends[i,-1][0]),(ends[i,1][0],d-2.776)]
            elif i==2:cuts=[(.1,21.09),(37.31,d-.146)]
            else:cuts=[(.06,38.47),(48.39,d-.12)]
            if stage.STAGE>=24 and i==2 and s<0:cuts=[(.1,27.84),(37.912,d-.146)]
            if stage.STAGE>=24 and i==2 and s>0:cuts[-1]=(cuts[-1][0],d-4.42)
            if stage.STAGE>=24 and i==3 and s>0:cuts[0]=(4.42,cuts[0][1])
            for l,h in cuts:
                for j in range(max(1,round(h-l))):
                    m=(h-l)/max(1,round(h-l))
                    r.box(t,l+m*(j+.5),s*2.383,.042,m-.011,.128,.211,'gardenGrey24' if stage.STAGE>=24 else 'curb15')
        if i in (2,4):
            for x in (7,26,49,64,82):
                if stage.STAGE>=24 and i==2 and x==49:
                    # F135. First visible drain before the lamp, fitted to the ground plane.
                    r.box(t,55.132,1.748,.166,.535,.426,.018,'ink15')
                    for j in range(9):
                        r.box(t,55.132,1.554+j*.0485,.182,.546,.015,.013,'gardenIron24')
                    for j in range(4):
                        r.box(t,54.871+j*.174,1.748,.183,.021,.426,.012,'gardenIron24')
                    continue
                r.box(t,x,1.991,.167,.648,.453,.026,'iron15')
                for j in range(9):r.box(t,x-.28+j*.069,1.991,.188,.028,.445,.019,'slate15')
    if stage.STAGE>=16:
        # 四处转角完整铺砌，两条长边的尽头用短边同色砖压住底板。
        for x,y,angle in ((41.79,47.284,89.946),(41.77,68.469,89.946),(135.127,46.77,88.483),(135.71,68.778,88.483)):
            masonry(g,f.sub(x,y,0,angle).sub(-2.329,0),4.658,4.651,.183,False)
    if stage.STAGE>=24:
        import garden24
        garden24.central(g,t,f)
    for s in (() if stage.STAGE>=24 else (-1,1)):
        for a in (-1,1):
            x=85.85+a*.397+s*2.617;y=57.829+a*8.046
            # 弯角绿地石边，避开人行区。
            for i in range(7):
                p=i*pi/14;q=(i+1)*pi/14
                f.beam(t,(x-s*.794*cos(p),y+a*.794*sin(p),.15),
                       (x-s*.794*cos(q),y+a*.794*sin(q),.15),.139,.212,'curb15')
    if stage.STAGE>=24:
        import garden24
        piece(u,g,'01 南园步道','灰砖错缝与红色横带方纹',0)
        piece(u,t,'02 边石与照明','雨箅和石侧缘',.003)
        garden24.bend(u,f)
        garden24.lower_planting(u,f)
        return
    for x in [43,48,53,58,62,82,87,92.4,97.66,103.3,108.2,113.8,119.1,124.4,129.6,134.5]:
        a=int(x*5)
        bush(b,f,x,42.297,.038,1.25+sin(x)*.136,1.39+sin(x*.47)*.189,
             'wine15'if a%4==0 else 'holly15',a)
        bush(b,f,x-.3,39.694,.021,1.195,1.884,'leafB15',a)
        f.cyl(t,x-.3,39.694,.053,.099,.653,'lime15',10,.072)
    for x in (46.124,60.16,74.37,92.226,112.55,130.098):
        lamp(t,f,x,50.418,.174,3.687)
    for x in (50.446,67.367,96.618,114.093,129.453):
        lamp(t,f,x,65.347,.163,3.612)
    for l,r in [(45.4,56.4),(56.58,66.897),(67.051,81.39),(90.16,98.897),(99.1,112.463),(113,124.71),(124.837,131.627)]:
        hedge(b,f,(l+r)/2,50.9,.036,r-l,2.144,.735,'wine15'if l<84 else 'holly15',round(l))
        hedge(b,f,(l+r)/2,64.61,.026,r-l,2.087,.731,'ball15'if r<90 else 'wine15',round(r))
    for x,y in [(49,56.27),(60,60.02),(104,60.531),(116,55.26),(124,59.02),(130,56.14)]:
        if stage.STAGE>=16 and x==130:x,y=77.91,56.293
        if stage.STAGE>=16 and x==124:x,y=122.911,55.37
        bush(b,f,x,y,.04,1.733,2.113,'holly15',round(x))
    for x,y in ((72.692,54.71),(100.262,57.269),(118.51,61.513)):
        f.cyl(b,x,y,0,.219,.601,'trunk15',10,.194)
        for i in range(29):
            a=i*2.392;l=1.351-(i/29)*.53
            base=(x,y,.573)
            for j in range(5):
                t0=j/5;t1=(j+1)/5
                def leaf(t,sgn):
                    sw=sin(t*pi)*.116*sgn
                    return (x+l*t*cos(a)+sw*sin(a),y+l*t*sin(a)-sw*cos(a),.549+sin(t*2.24)*(.52+i*.028))
                f.quad(b,[leaf(t0,-1),leaf(t1,-1),leaf(t1,1),leaf(t0,1)],'holly15'if j<3 else 'ball15')
    piece(u,g,'01 南园步道','分段灰砖和红方纹',0)
    piece(u,t,'02 边石与照明','圆角路石、雨箅、黑色锥灯',.003)
    piece(u,b,'03 绿地','红绿篱、苏铁状植物与球株',0)
def run(axis,lane):
    r=stage.newgroups
    avenue(r['R39'])
    north(r['R44'],axis)
    redwalk(r['R47'],axis,lane)
    garden(r['R46'],axis)
    x=Frame(94.228,572.988,5.55,degrees(atan2(21.091,4.581)))
    g=Mesh();masonry(g,x,hypot(21.091,4.581),3.61,.179,False)
    if stage.STAGE>=24:
        import garden24
        garden24.through(g,x)
    for s in (() if stage.STAGE>=24 else (-1,1)):
        for i in range(16):x.box(g,2.856+1.031*i,s*1.866,.052,1.018,.132,.197,'curb15')
    piece(r['R60'],g,'01 南园步道','石雕前中径')
