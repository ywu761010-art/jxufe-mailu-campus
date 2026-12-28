"""U09 北区过街口至环岛的银杏。U11 一教西口电动车和自行车。
在 v08 的定位和树点抽样完成后局部改动，避免影响校内其他区域。
"""
from modules import *
from facade9 import finish,layer
import csv, random
palette.update({'mobBlue':'225572','mobGreen':'81b9b0','mobRed':'9e342a','mobGrey':'b0b6b5',
                'mobWhite':'f1efde','mobYellow':'e4ac4f','mobSaddle':'303034','mobTyre':'28292c',
                'parkGrey':'a6a49d','parkSlab':'c1bfb3','parkDark':'716d63','parkStripe':'e9e6d5',
                'parkLine':'ede6c8','ginkgoSoil':'7c6145','ginkgoCurb':'bbb8aa','ginkgoFall':'f5c34c'})
def record(name,heads,rows):
    folder=root/('工作' if STAGE>=10 or 'draft' in sys.argv else '05_核对/v09');folder.mkdir(exist_ok=True,parents=True)
    with (folder/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as fd:
        w=csv.writer(fd);w.writerow(heads);w.writerows(rows)
def update_trees():
    import trees
    rows=[];remove=[];wells={};fall={};counts={-1:0,1:0}
    leaves=random.Random(9913)
    for v in trees.plantlog:
        zone,kind,x,y,h,n=v
        if 167.24<x<175.86 and 151.2<y<265.1:
            # I01 及 P21_23。移除在延长段阶座以内的既有示意点，保留背侧树带。
            remove.append(v);continue
        if -147.47<x<-129.2 and -151.3<y<-139.67:
            # U11 平整场地，移除原插在步道中线上的一株估栽树，保留外侧行道树。
            remove.append(v);continue
        if not (443.5<y<588 and abs(abs(x-2)-8.57)<.385):continue
        if STAGE>=15 and x>2 and 498<y<503:
            # 红砖路口让开至三石球外侧。
            y=502.85
            bpy.data.objects[n].location.y=y
            v[3]=y
        o=bpy.data.objects[n]
        s=1 if x>2 else -1
        counts[s]+=1;side='东' if s==1 else '西'
        c=group(zone,'05 乔木')
        q=subgroup((zone,'R39'),'R39 │ 银杏主路 · '+zone,c)
        for p in list(o.users_collection):p.objects.unlink(o)
        q.objects.link(o);o.name='R39 · 银杏'+side+f'列 {counts[s]:02d}'
        o.data=trees.tree_model('银杏',(counts[s]+s)%3)
        o.scale.z*=1.11
        o.scale.x*=1.085;o.scale.y*=1.085
        o['来源']='U09 C08 P21_15';o['说明']='北区南大道，树种和路段依现场指正。估排、估高与秋叶季节示意。'
        v[1]='银杏';v[4]=round(o.scale.z*10,2);v[-1]=o.name
        rows.append([o.name,side,x,y,v[4],zone,'U09 C08 P21_15','路段和树种有据，株距、高度、冠形及树穴为示意。'])
        z=height(x,y)
        g=wells.setdefault(zone,Mesh());t=fall.setdefault(zone,Mesh())
        g.box(x,y,z-.092,1.66,1.66,.209,'ginkgoSoil')
        for d in (-1,1):
            g.box(x+.83*d,y,z+.051,.085,1.743,.144,'ginkgoCurb')
            g.box(x,y+.83*d,z+.051,1.588,.082,.144,'ginkgoCurb')
        # 少量金色扇形落叶，颜色取秋季参考，非采集日期或常年叶色。
        for j in range(43):
            a=leaves.uniform(0,tau);r=leaves.uniform(.47,2.37)
            xx=x+r*cos(a);yy=y+r*sin(a)
            zz=height(xx,yy)+(.12 if max(abs(xx-x),abs(yy-y))<.83 else .067)
            b=leaves.uniform(0,tau);size=leaves.uniform(.055,.156)
            def leaf(r,phi):return (xx+r*size*cos(b+phi),yy+r*size*sin(b+phi),zz+.016*abs(phi))
            t.plane([(xx,yy,zz)]+[leaf(z1,v1) for z1,v1 in [(1,-.84),(1,-.39),(.82,0),(1,.34),(1,.79)]],leaves.choice(('ginkgoFall','叶54','叶53','叶52')))
    for v in remove:
        bpy.data.objects.remove(bpy.data.objects[v[-1]],do_unlink=True);trees.plantlog.remove(v)
    for i,xx in enumerate([-270,-265.09,-260.18]):
        trees.plant('S2',xx,-180.998,4.29+.393*i,'棕榈',z=5.34,aspect=1.15,sep=2.7)
    for zone in wells:
        c=group(zone,'05 乔木')
        for g,n in [(wells[zone],'树穴'),(fall[zone],'扇形落叶')]:
            g.finish('R39 │ 银杏主路 · '+n+' · '+zone,subgroup((zone,'R39'),'R39 │ 银杏主路 · '+zone,c),prop={'参考':'U09 C08','说明':'树种和路段由使用者说明，季节、树穴和落叶为表现性补充。'})
    record('北区银杏',['对象','路侧','X','Y','估高m','分区','资料ID','说明'],sorted(rows))
    print('GINKGO R39',len(rows),counts,'S2 S4 REMOVED',len(remove),flush=True)
def scooter(n):
    g=Mesh();c=('mobWhite','mobGrey','mobRed','mobGreen','mobBlue','mobYellow')[n%6]
    # 前后轮、钢圈与盘刹
    for y in (-.536,.561):
        def spoke(phi,r):return (0,y+r*cos(phi),.223+r*sin(phi))
        for j in range(14):
            a=j*tau/14;b=(j+1)*tau/14
            g.rod(spoke(a,.182),spoke(b,.182),.044,'mobTyre',7)
            g.rod(spoke(a,.14),spoke(b,.14),.014,'silver',6)
            if j%2:g.rod((0,y,.223),spoke(a,.14),.009,'silver',4)
        g.rod((-.085,y,.223),(.085,y,.223),.089,'stoneSkirt9',10)
        for s in (-1,1):
            g.rod((s*.078,y,.225),(s*.074,y-.112,.503),.021,'silver',7)
        for j in range(8):
            a=(.14+j*.09)*pi
            g.beam(spoke(a,.251),spoke(a+.09*pi,.251),.146,.033,c)
    g.box(0,-.081,.177,.317,.646,.106,c)
    g.box(0,.067,.272,.304,.409,.041,'mobSaddle')
    g.ball(0,-.342,.449,.201,.317,.224,c,12,7)
    g.box(0,-.306,.411,.327,.586,.246,c)
    g.ball(0,-.296,.676,.208,.387,.076,'mobSaddle',12,7)
    g.box(0,-.316,.632,.371,.632,.066,'mobSaddle')
    g.beam((0,.205,.207),(0,.516,.703),.31,.126,c)
    g.beam((0,.517,.689),(0,.396,1.008),.108,.096,'steel')
    g.ball(0,.409,.968,.222,.121,.084,c,10,5)
    g.ball(0,.521,.971,.121,.039,.056,'led',10,5)
    g.rod((-.322,.367,1.003),(.322,.367,1.003),.023,'steel',8)
    g.box(0,-.677,.596,.184,.043,.046,'mobRed')
    g.rod((0,-.16,.201),(-.135,-.113,.008),.014,'steel',6)
    for s in (-1,1):
        g.rod((s*.218,.367,1.003),(s*.321,.307,1.003),.027,'rubber',8)
        g.rod((s*.174,.389,1.024),(s*.262,.438,1.212),.009,'silver',6)
        g.ball(s*.268,.445,1.209,.051,.022,.038,'stoneSkirt9',8,4)
        g.ball(s*.268,.433,1.214,.042,.019,.031,'silver',8,4)
    if n%2==0:
        g.rod((-.169,-.706,.746),(.169,-.706,.746),.014,'steel',7)
        g.box(0,-.689,.81,.327,.259,.156,c)
        g.box(0,-.689,.966,.331,.263,.051,'mobSaddle')
    else:
        g.box(0,.669,.661,.287,.249,.029,'steel')
        for i in range(7):
            for s in (-1,1):g.rod((s*.14,.558+.039*i,.68),(s*.153,.55+.041*i,.822),.006,'steel',5)
        for z in (.709,.811):
            for s in (-1,1):
                g.box(.146*s,.672,z,.012,.255,.014,'steel')
                g.box(0,.672+.119*s,z,.292,.012,.014,'steel')
    return buildmesh('SB13 · 电动车 '+str(n+1),g.v,g.f,g.mi,list(g.keys),g.sm)
def parking():
    if STAGE>=17:
        from portico17 import walk
        from study10 import newgroups
        return walk(newgroups['SB13'])
    from siteextras import bike
    u=units['S2.01'];_,pa=layer(u)
    group0=group('S2','07 非机动车与小品')
    cat=subgroup(('S2','SB13'),'SB13 │ 一教靠西湖 · 电动车和自行车',group0)
    base=Frame(-139.77,-145.54,4.8)
    g=Mesh();t=Mesh()
    # 连接原先分离的院内步行道与敬业大道东侧入口。中部连续步行带不划车辆线。
    base.box(g,.154,0,.028,16.73,11.046,.186,'parkGrey','parkSlab')
    for i in range(21):
        base.box(g,-7.83+i*.802,0,.213,.009,10.878,.005,'parkGrey')
    for i in range(19):
        base.box(g,.172,-5.117+i*.574,.214,16.661,.008,.005,'parkGrey')
    base.box(g,-.141,0,.215,16.25,3.31,.009,'walk')
    for j in range(-10,11):
        base.box(g,j*.807,0,.224,.012,3.298,.003,'parkGrey')
    for s in (-1,1):
        base.box(g,-.124,1.72*s,.217,16.291,.135,.007,'parkDark')
        # 接人行面的小缓坡
        xx=-8.135 if s<0 else 8.509
        base.beam(g,(xx,0,.191),(xx+1.622*s,0,.069),5.19,.061,'walk')
        base.box(g,0,5.421*s,.21,14.867,.154,.105,'stone2')
        # 粗糙花岗岩收边与短排水篦
        base.box(t,.12,s*5.184,.218,14.513,.151,.009,'parkDark')
        for i in range(99):base.box(t,-7.052+i*.145,5.184*s,.227,.058,.151,.007,'metal')
    # 使用者补充“西湖那边”。同一条西侧停车带中央断开，两头朝西，不能误画成左右相对的两排。
    for sign in [-1,1]:
        base.box(g,-5.579,sign*6.872,.033,4.898,2.789,.18,'parkGrey','parkSlab')
        for j in range(6):
            base.box(g,-7.61+j*.812,sign*6.88,.212,.011,2.696,.004,'parkGrey')
    base.box(g,10.123,0,.066,3.756,3.311,.122,'walk')
    prop={'参考':'U11 U15','说明':'电动车、自行车及所在区域由使用者确认。停车框、坡度、数量、车型、铺装与出入口宽度为示意。'}
    g.finish('SB13 │ 一教西口 · 铺装和通道',cat,pa,prop=prop)
    t.finish('SB13 │ 一教西口 · 边沟与盖板',cat,pa,prop=prop)
    bikes=[bike(i) for i in (1,2,3,5,6,7)]
    electrics=[scooter(i)for i in range(6)]
    g=Mesh();t=Mesh();rnd=random.Random(9937);rows=[];sp=.842
    for s in [-1,1]:
        side='湖侧南段' if s<0 else '湖侧北段'
        f=base.sub(-5.65,5.154*s,.232,90)
        for yy in (1.181,-1.181):f.box(g,0,yy,-.012,7*sp,.062,.01,'parkStripe')
        for i in range(8):
            x=(i-3.5)*sp
            f.box(g,x,0,-.012,.054,2.398,.01,'parkStripe')
            if i in (0,2,5,7):
                for y in (.632,1.035):f.cyl(t,x,y,-.014,.021,.606,'silver',8)
                f.rod(t,(x,.632,.59),(x,1.035,.59),.023,'metal',8)
        for j in range(7):
            pos=(j-3)*sp
            x,y,z=f.pt(pos+rnd.uniform(-.028,.028),rnd.uniform(-.128,.106),.001)
            ty='空位' if (j+2*s)%7==1 else '电动车' if (j+3*s)%5 in (0,1,2) else '自行车'
            ori=f.a+rnd.uniform(-5,5)
            name='SB13 · '+side+f' {j+1:02d} '+ty
            if ty!='空位':
                ob=locate(bpy.data.objects.new(name,rnd.choice(electrics if ty=='电动车' else bikes)),cat,(x,y,z),pa)
                ob.rotation_euler=(0,0,radians(ori));ob['示意车型']=ty;ob['参考']='U11 U15';ob['说明']=prop['说明']
            rows.append([name,side,ty,round(x,2),round(y,2),round(ori,2),'U11 U15','用于表现，非实际车位编号或数量'])
    g.finish('SB13 │ 临湖单侧停车线 · 示意',cat,pa,prop=prop)
    t.finish('SB13 │ 停车架 · 示意',cat,pa,prop=prop)
    record('一教西口停车',['对象或示意位置','行','车种','X','Y','朝向度','资料ID','说明'],rows)
    print('SB13',sum(v[2]=='电动车' for v in rows),'e-bikes',sum(v[2]=='自行车'for v in rows),'bicycles',flush=True)
def views(camera):
    for code,name,eye,target,kw,size,ref in [
        ('P31','一教西口同角度复看',(-270.7,-147.16,110.42),(-103.2,-145.37,14.64),dict(ortho=86.8),(1968,2000),'U11 U15 · 从西向东看向一教，西湖在前方下缘'),
        ('P32','一教电动车与自行车停车区',(-134.25,-146.2,12.2),(-145,-145.54,5.49),dict(lens=18.71),(2336,1548),'U11 U15 · 从楼侧朝西湖看单侧停车带，排向、容量未核'),
        ('P33','穿过停车区走向西侧连廊',(-150.773,-145.565,6.43),(-134.4,-145.353,6.62),dict(lens=22.76),(2304,1380),'U11 U15 · 地面视角，保持中央通道'),
        ('P34','北区主路两列银杏',(.783,444.224,8.531),(2.72,507.41,10.096),dict(lens=26.776),(2320,1484),'U09 C08 P21_15 · 从七号门往问鼎广场'),
        ('P35','北区环岛向南望过街口',(18.925,600.113,58.979),(.508,507.663,10.149),dict(lens=34.24),(1792,2130),'U09 C08 · 秋季银杏范围取过街口与问鼎广场之间'),
        ('P36','北区银杏树冠与三教方向',(-5.06,516.647,7.919),(3.799,537.969,10.851),dict(lens=22.469),(2320,1476),'U09 P21_15 · 树形、树穴和叶色均为表现性估计'),
        ('P37','从问鼎广场朝南看铜色组雕',(-4.31,672.737,7.16),(2.874,628.944,7.96),dict(lens=40.16),(2304,1536),'N92_10 N92_06 N91 · 东侧宿舍与银杏路口，远处场外建筑未补绘')]:
        v=camera(code,name,eye,target,**kw,size=size,ref=ref)
        v['曝光补偿EV']=.47 if code in ('P33','P34','P36') else .21
