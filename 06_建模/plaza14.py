"""商街路面、入口和台阶。地面高程相对于校内零点，均按踏步比例暂估。"""
from modules import *
from study10 import piece,collection
from signs14 import inscribe
palette.update(dict(ochre14='c6a268',grit14='8e8882',gran14='999a92',stone14='ada99d',blackStone14='514d4b',mistStone14='b3aca1',
  grey14='737576',slab14='b8b7b2',rail14='787f82',brick14='974638',dust14='aa6955',tar14='7a5247',
  late14='aa7256',edge14='474b52',bronze14='ae7b52',row14='7f272b',lip14='786c61',walnut14='ab6540',
  handle14='43434d',iron14='313539',chair14='aa7952',shrub14='657237',red14='753f35',twig14='57483e',
  twigleaf14='445938',rustle14='6f803a',road14='9d9d9a',concrete14='bdb9af',plinth14='5b5450',
  poster14='4e82b7',ad14='244185',light14='80a5b4'))
Y=298.415
def lattice(g,f,x,y,w,d,nx,ny,z,m='grit14',b=.013):
    for i in range(1,nx):
        x1=x+w*(i/nx-.5)
        f.quad(g,[(x1-b/2,y-d*.5,z),(x1+b/2,y-d*.5,z),(x1+b/2,y+d*.5,z),(x1-b/2,y+d*.5,z)],m)
    for j in range(1,ny):
        y1=y+d*(j/ny-.5)
        f.quad(g,[(x-w*.5,y1-b/2,z+.0005),(x+w*.5,y1-b/2,z+.0005),(x+w*.5,y1+b/2,z+.0005),(x-w*.5,y1+b/2,z+.0005)],m)
def flight(f,m,t,width,length,h,n,solid=True,col='gran14',edges=(-1,1)):
    p=length/n
    for i in range(n):
        y=(i+.5)*p
        z=(i+1)*h/n
        f.box(m,0,y,z-(z+.062 if solid else .066),width,p+.003,z+.062 if solid else .066,col)
        f.box(t,0,y-p/2+.01,z-.033,width,.057,.038,'steel14' if not solid else 'stone14')
        for j in range(3):f.box(t,0,y-p/2+.052+j*.019,z+.001,width-.08,.009,.005,'edge14')
        if not solid:f.box(m,0,i*p,z-h/n-.012,width,.04,h/n-.04,'rail14')
    for s in (-1,1):
        x=s*width/2
        if not solid:
            f.beam(m,(x,0,-.061),(x,length,h-.061),.121,.24,'edge14')
        if s not in edges:continue
        for j in range(4):
            y=.047+(length-.094)*j/3
            z=y*h/length
            f.cyl(t,x,y,z-.085,.029,1.084,'rail14',10)
            f.cyl(t,x,y,z+.952,.043,.072,'silver14',10)
        for ht in (.294,.575,.818,.989):
            f.rod(t,(x,0,ht),(x,length,h+ht),.033 if ht<.98 else .048,'silver14',9)
def stairs(u):
    _,pa=unitgroup(u)
    # 实拍 F008 的北塔外梯，朝北的露天段 → 转弯入内。后半截属估计。
    g,t,m=Mesh(),Mesh(),Mesh()
    f=Frame(-37.79,309.053,5.808)
    flight(f,g,t,1.686,3.096,1.659,10,True,'grey14')
    f.box(g,0,3.975,-.171,2.585,1.788,1.83,'edge14','stone14')
    railing(t,f.sub(.889,3.978,0,90),0,0,1.66,1.758,.976,'silver14',.929,3,.026)
    railing(t,f,-.117,4.868,1.66,2.025,.976,'silver14',1.05,3,.026)
    portal=Frame(-39,313,5.55,90)
    for sign in (-1,1):
        for x,d,dep,c in [(1.206,.14,.359,'bronze14'),(1.103,.081,.318,'gilt9'),(1.004,.081,.265,'iron14')]:
            portal.box(g,x*sign,-dep+.062,1.837,d,.173,2.696,c)
            portal.box(t,0,-dep+.069,4.079+(x-1)*1.479,x*2,.174,d,c)
    portal.box(g,0,-.411,4.213,.448,.162,.633,'gilt9')
    inscribe(pa,portal.sub(-1.909,-.552,1.399),.553,2.541,'D-BARBER','竖招','D 段 钟楼面','塔门旁')
    inscribe(pa,portal.sub(0,-.562,4.93),5.427,.79,'D-HEADER','高牌','D 段 钟楼面','塔门上方')
    for dy in (-1,1):
        portal.box(t,.944*dy,-.48,3.733,.14,.12,.27,'lamp9')
        portal.box(t,.944*dy,-.48,3.953,.175,.175,.078,'edge14')
    portal.box(m,0,.148,1.774,1.827,.403,.143,'slate')
    flight(portal.sub(0,.32,1.917),m,m,1.807,3.302,2.613,14,True,'dark14')
    portal.box(m,0,3.948,4.4,1.861,.682,.13,'slate')
    piece(u,g,'钟楼端楼梯','明旭北侧塔门、门套、外梯与平台',.011,'F008 F007 U20','上到二楼由本人确认，露天段轮廓可见，阶数和转弯深度未测')
    piece(u,t,'钟楼端楼梯','外梯银色扶手与梯口小灯',.002,'F008')
    piece(u,m,'钟楼端楼梯','入塔后至二层 · 推定',.004,'U20','只做到二楼标高，转向、踏步与室内出口均无实景，不把暗厅推成商店')
    # 一食堂端左侧钢架，贴北翼西墙。下部从石平台起步，上部向南回到西口桥。
    a,b,d=Mesh(),Mesh(),Mesh()
    s=Frame(-154.447,304.306,5.424)
    h=(10.08-s.z)*.5
    flight(s,a,b,1.48,4.04,h,14,False,'steel14')
    flight(s.sub(1.64,4.04,h,180),a,b,1.48,4.04,h,14,False,'steel14')
    s.box(a,.822,4.837,h-.215,3.376,1.622,.215,'edge14','steel14')
    s.box(a,1.806,-.933,2*h-.216,2.092,1.916,.216,'edge14','steel14')
    railing(b,s,.819,5.662,h,3.37,.992,'silver14',1.2,4,.033)
    railing(b,s.sub(.734,-.941,0,90),0,0,2*h,1.884,1.054,'silver14',1.17,4,.033)
    for x in (-.806,2.449):
        railing(b,s.sub(x,4.841,0,90),0,0,h,1.629,.99,'silver14',1.08,4,.034)
        for y in (4.114,5.53):
            s.box(a,x,y,-.834,.129,.136,h+.753,'edge14')
            s.box(a,x,y,-.884,.388,.397,.285,'granite')
        if x>0:continue
        s.beam(a,(x,4.048,.43),(x,5.618,h-.243),.075,.067,'rail14')
    for x in (.852,2.463):
        s.box(a,x,-.148,-.751,.173,.177,2*h+.664,'iron14')
        s.box(a,x,-.148,-.544,.264,.278,.199,'rail14')
    s.box(d,1.786,-1.938,2*h+.092,2.017,.121,.733,'scarlet')
    s.box(d,1.786,-1.843,2*h-.094,2.138,.164,.155,'rail14')
    railing(b,s,1.8,-1.864,2*h,2.131,1.065,'silver14',.89,4,.031)
    piece(u,a,'一食堂端楼梯','北侧折返钢梯、方柱和平联',.007,'F033 U20','两跑外梯及朝向由照片判断，立柱数量和踏步数估计')
    piece(u,b,'一食堂端楼梯','四道不锈钢护栏和防滑条',.002,'F033')
    # 临时广告贴在外栏，保留轮廓。
    s.box(d,.653,-.941,2*h+.101,.094,1.732,.914,'red')
    piece(u,d,'一食堂端楼梯','楼梯侧牌 · 字未完全识别',.002,'F033','只保留红色轮廓')
def ends(u):
    _,pa=unitgroup(u)
    # 桥外端楼面按 F033。前景有两面坡瓦檐，远处露出高屋，不从尖角推断新增塔楼。
    for side,cy in [('E',290.15),('F',309.603)]:
        f=Frame(-151.74,cy,5.55,-90)
        g,t=Mesh(),Mesh()
        f.box(g,0,.388,.112,8.024,.85,8.897,'blackbrick9')
        for j in (0,1):
            glazing(t,f,0,-.128,.434+4.23*j,7.551,2.843,'glass5',7,1,'iron14',.077)
            for k in range(3):
                f.box(t,0,-.118,3.358+4.219*j+.394*k,8.204,.403,.374,'blackbrick9')
            f.box(t,0,-.317,4.151+j*4.149,8.239,.088,.128,'bronze14')
        if side=='E':
            inscribe(pa,f.sub(.316,-.271,.674),6.237,2.278,'E-FRONT','1F','E 段 外立面','一食堂面')
            inscribe(pa,f.sub(-3.372,-.294,.743),.803,2.171,'E-PRINT','竖招','E 段 外立面','一食堂面')
            from signs9 import arches
            arches(f,t,-1.959,-.574,7.717,2.713)
            for s in (-1,1):f.box(t,-1.961+s*.732,-.376,6.644,.083,.346,1.727,'edge14')
        # 角牌沿露台短边折回，首层与二楼广告分开。
        inside=Frame(-149.246,293.561 if side=='E' else 303.232,5.55,180 if side=='E' else 0)
        inscribe(pa,inside.sub(0,-.053,7.537),4.981,.981,side+'-HIGH','2F',side+' 段 外立面','内街折角')
        for k in (-1,1):
            f.box(g,k*3.932,-.093,.371,.231,.343,8.471,'graphite')
            f.box(t,k*3.93,-.275,.395,.062,.036,8.545,'bronze14')
        piece(u,g,'一食堂端桥头',side+' · 深灰山墙和转角',.013,'F033 F030 F032')
        piece(u,t,'一食堂端桥头',side+' · 山墙窗、檐带与角部标识',.003,'F033 F030 F032')
def terraces(u,east):
    low=3.764 if east else 4.68
    g,a,m,v=Mesh(),Mesh(),Mesh(),Mesh()
    f=Frame(71.58 if east else -157.56,298.5 if east else Y,low,90 if east else -90)
    # 面向上行方向。两跑用平台分开。石踏面高差估算，边线、分缝单独成组。
    bottom=7 if east else 5
    top=7 if east else 3
    w=14.52 if east else 17.0
    length=8.02 if east else 5.52
    p=.371 if east else .398
    landing=length-p*(bottom+top)
    rise=((5.851 if east else 5.87)-low)/(bottom+top)
    r=bottom*rise
    for j in range(2):
        yy=0 if not j else p*bottom+landing
        ww=w if not j else w-(.31 if east else 1.12)
        for i in range(top if j else bottom):
            z0=j*r+(i+1)*rise
            f.box(g,0,yy+(i+.5)*p,-.201,ww,p+.004,z0+.201,'grey14','stone14')
            f.box(a,0,yy+i*p+.011,z0-.063,ww+.016,.061,.061,'slab14')
            for k in range(1,16):
                x=(k/16-.5)*ww
                f.box(a,x,yy+(i+.5)*p,z0-.001,.011,p-.009,.005,'grey14')
                f.box(a,x,yy+i*p-.003,z0-rise,.011,.015,rise*.941,'dark14')
            for k in range(2):
                f.box(a,0,yy+i*p+.059+k*.028,z0+.001,ww-.006,.008,.006,'dark14')
        for s in (-1,1):
            # 踏步两边斜边石。上行远端留路面开口。
            span=p*(top if j else bottom)
            x=s*(ww*.5+.071)
            f.beam(g,(x,yy,r*j+.046),(x,yy+span,r*j+span/p*rise+.046),.183,.209,'slab14')
            for i in range(7):
                y=yy+span*(i+.5)/7
                h=r*j+(i+1)/7*span/p*rise
                f.box(m,s*(ww*.5+1.159),y,-.214,2.187,span/7+.004,h+.169,'grass')
                if east or s>0:
                    f.box(v,s*(ww*.5+1.202),y,h-.069,2.02,span/7+.031,.483,'row14' if east else 'shrub14')
                    for k in range(6):
                        v.ball(*f.pt(s*(ww*.5+.344+k*.348),y,h+.393),.255,.216,.129,
                            ('red14','row14')[k%2]if east else 'shrub14',6,4,noise=.128,R=random.Random(i*27+k),smooth=False)
    f.box(g,0,p*bottom+.5*landing,-.146,w+.165,landing+.002,r+.145,'stone14')
    lattice(a,f,0,p*bottom+.5*landing,w,landing,21,3,r+.003)
    for s in (-1,1):
        x=s*(w*.5+1.147);yp=p*bottom+.5*landing
        f.box(g,x,yp,-.201,2.14,landing,r+.212,'grass')
        if east or s>0:f.box(v,x,yp,r,2.04,landing+.014,.529,'row14' if east else 'shrub14')
        f.box(a,s*(w*.5+.151),yp,r-.051,.223,landing,.223,'stone')
    f.box(g,0,length+.317,.008,w-.34,.636,(5.851 if east else 5.87)-low-.009,'stone14')
    f.box(g,0,-.343,-.127,w+1,.689,.126,'stone14')
    # F033 中下部路边有一条触感砖，色泽因背光估计。
    if not east:
        f.box(g,0,-.412,-.014,17.41,.294,.016,'ochre14')
        for j in range(5):f.box(a,0,-.527+.051*j,.001,17.354,.018,.007,'amber')
        f.box(g,-10.601,3.014,-.341,4.593,5.187,.377,'stone14')
    if STAGE>=23 and east:
        # F104 靠南侧的红褐绿篱沿踏步上升，遮住下方挡墙的一部分。
        rr=random.Random(23104)
        for j in range(58):
            y=.107+j*.135
            b=min(rise*bottom,rise*y/p)+max(0,y-p*bottom-landing)*rise/p
            slope=w*.5+.243-(.153 if y>p*bottom+landing else 0)
            for k in range(4):
                yy=y+rr.uniform(-.071,.071)
                x=slope+.341*k
                v.ball(*f.pt(-x,yy,b+.496+.044*k),.264,.219,rr.uniform(.202,.256),
                       rr.choice(('red14','row14','row14','wine15')),7,4,noise=.162,R=rr)
        for j in range(29):
            y=.147+j*.267
            b=min(rise*bottom,rise*y/p)+max(0,y-p*bottom-landing)*rise/p
            x=w*.5+.119-(.153 if y>p*bottom+landing else 0)
            v.ball(*f.pt(-x,y,b+.286),.176,.21,.31,'row14',7,5,.07,.184,rr)
    refs='F102 F104 F106' if east else 'F033'
    name='二食堂方向' if east else '一食堂方向'
    for tag,obj,label,bevel in [('石阶',g,'两段宽阶及休息平台',.007),('缝线',a,'踏板出边和铺装分缝',0),('高差',m,'侧坡',0),('植被',v,'阶侧绿篱',.01)]:
        piece(u,obj,name+' · '+tag,label,bevel,refs,'两跑之间有平台，阶数、宽度、高差和石缝按相片暂估')
def chair(f,g,w):
    for x in (-.382*w,.382*w):
        for p in (-.218,.19):
            f.beam(g,(x,p,.016),(x,p*.55,.389),.067,.084,'iron14')
            f.box(g,x,p,.007,.134,.126,.025,'handle14')
        f.box(g,x,0,.346,.052,.571,.077,'iron14')
        f.beam(g,(x,.182,.357),(x,.319,.941),.058,.059,'iron14')
        for j in range(12):
            a=pi*j/12;b=pi*(j+1)/12
            f.rod(g,(x,.222*cos(a),.393+.253*sin(a)),(x,.222*cos(b),.393+.253*sin(b)),.026,'handle14')
    for i in range(6):f.box(g,0,(i-2.5)*.082,.413,w,.069,.053,'chair14')
    for i in range(4):f.box(g,0,.236+i*.021,.586+.096*i,w,.029,.081,'chair14')
def planter(f,g,i):
    R=random.Random(1408+i)
    f.box(g,0,0,-.017,2.458,1.436,.472,'plinth14','twig14')
    for j in (-1,1):
        f.box(g,0,.703*j,.41,2.522,.118,.087,'chair14')
        f.box(g,j*1.198,0,.41,.125,1.335,.087,'chair14')
    for j in range(16):
        g.ball(*f.pt(R.uniform(-1.056,1.056),R.uniform(-.43,.43),.546),.255,.218,.157,R.choice(('shrub14','twigleaf14')),6,4,noise=.099,R=R)
    f.cyl(g,0,0,.412,.106,2.68,'twig14',9,.046)
    for j in range(6):
        a=(j*.17+.037)*tau
        x=cos(a)*.815;y=sin(a)*.815;h=R.uniform(2.561,3.956)
        f.rod(g,(0,0,1.541+j*.156),(x,y,h),.047,'twig14',9,.018)
        for k in (-1,0,1):
            xx=x+.283*k;yy=y-.361*k;zz=h+R.uniform(.231,.84)
            f.rod(g,(x,y,h),(xx,yy,zz),.023,'twig14',7,.006)
            g.ball(*f.pt(xx,yy,zz),.481,.571,.464,R.choice(('twigleaf14','shrub14','rustle14')),7,5,noise=.289,R=R,smooth=False)
    f.rod(g,(0,0,3.07),(.019,.047,4.244),.037,'twig14',8,.014)
    g.ball(*f.pt(.165,.036,4.328),.663,.637,.59,'twigleaf14',8,5,noise=.262,R=R,smooth=False)
def lamp(f,t):
    for z,r,h,c in [(0,.189,.285,'iron14'),(.27,.127,.426,'handle14'),(.656,.074,4.84,'iron14'),(5.421,.108,.164,'handle14')]:
        f.cyl(t,0,0,z,r,h,c,12)
    for s in (-1,1):
        for j in range(14):
            def p(k):return (.453*s*(1-cos(k*pi/14)),0,4.795+.476*sin(k*pi/14))
            f.rod(t,p(j),p(j+1),.042,'iron14',8)
        f.rod(t,(0,0,4.375),(.428*s,0,5.255),.024,'handle14',8)
        g=.905*s
        f.cyl(t,g,0,4.711,.221,.148,'handle14',12,.091)
        t.ball(*f.pt(g,0,4.556),.206,.211,.236,'lamp9',10,6)
        f.cyl(t,g,0,4.322,.096,.086,'iron14',10,.156)
def eastfinish(u,b,f,inside,w,d,s,c,pa):
    g,t=Mesh(),Mesh()
    from east8 import barrel
    side='北翼' if s>0 else '南翼'
    barrel(inside.sub((w*.5-2.413)*s,-.167),side+' · 二食堂侧',c,pa)
    for j in range(7):
        a=inside.sub(s*((j+.5)*4.5-13.5),0)
        assert a.x>31
        for dx in (-.931,.931):
            # F106–110 一对窄高窗共用浅金色套与短檐，上部一枚竖向压顶块。
            x=dx
            for h in (5.031,7.668):a.box(t,x,-.226,h,1.818,.124,.065,'东街亮铜')
            for v in (-1,1):a.box(t,x+v*.858,-.236,5.084,.064,.099,2.587,'东街铜边')
            a.box(g,x,-.243,7.527,.427,.288,.671,'东街亮铜')
            a.box(t,x,-.419,7.523,.483,.116,.053,'东街铜边')
            if s<0 and j in (0,1,2,3):
                a.box(t,x,-.208,5.291,1.457,.061,1.907,'maize14' if j<3 else 'paper14')
                for i in range(4):a.box(t,x,-.242,6.536+.108*i,.72-.085*i,.009,.051,'row14')
            elif s>0 and (j%3==0 or j==4):
                a.box(t,x,-.194,5.204,.619,.104,1.107,'poster14')
                for i in range(3):a.box(t,x,-.254,5.781+.116*i,.466,.014,.041,'ivory')
        for k in range(11):a.box(t,(k-5)*.408,-.237,8.337,.18,.201,.417,'东街炭灰')
        if s>0 and j==4:
            a.box(t,.96,-.46,5.113,1.081,.514,.763,'silver14')
            a.rod(t,(.85,-.714,5.501),(.85,-.747,5.501),.29,'dark14',21)
            for k in range(9):a.box(t,.849,-.751,5.253+k*.061,.56,.014,.014,'silver14')
        if s<0 and j in (4,5):
            for dx in (-1.825,-1.139,1.139,1.825):
                a.box(g,dx,1.401,.373,.185,1.205,2.911,'scarlet')
                a.box(t,dx,1.416,.372,.213,1.201,.17,'fire14')
            a.box(t,0,.825,2.924,3.727,.156,.419,'red')
            for k in (-1,1):a.box(t,.96*k,.734,3.148,.975,.013,.083,'chalk')
        if (s<0 and j==6)or(s>0 and j in (5,6)):
            # 餐铺的门槛微抬，三级踏板落在退进的柱间。
            stair(g,a,3.914,1.168,.32,.393,3,'stone14',0,.132)
            for xk in (-1.742,1.742):a.box(t,xk,1.393,.661,.131,.661,2.386,'iron14')
    # 面向二食堂，南北山墙均有成幅广告，没有编造额外门店。
    end=f.sub(w*.5,0,0,90)
    end.box(g,0,-.031,.171,d+.018,.224,8.708,'东街炭灰')
    for j in (-1,1):
        end.box(g,j*(d*.5-.299),-.044,.175,.571,.483,8.811,'东街柱灰')
        for h in (.318,4.313,8.181,8.787):
            end.box(t,0,-.348,h,d+.218,.253,.153,'东街铜边')
            end.box(t,0,-.315,h+.139,d+.143,.26,.066,'东街暖灰')
    def text(F,name,x,z,ww,hh,col):
        o=glyph('东街 · '+name,name,F.pt(x,-.419,z),ww,hh,.046,col,c,pa,yaw=F.a,font='msyhbd.ttc')
        o['参考']='F102' if s>0 else 'F104'
        o['说明']='临时外墙宣传色带，下次独立更新。画面、人物、号码和小字不录。'
    if s>0:
        end.box(t,0,-.242,4.551,d-1.316,.156,3.421,'poster14')
        end.box(t,0,-.244,.591,d-1.316,.154,3.497,'mist14')
        text(end,'考公 · 考编',-2.47,6.79,5.81,.754,'whitebox')
        text(end,'就要考德上',-2.47,5.416,5.836,.836,'whitebox')
        end.box(t,-2.46,-.352,6.041,5.796,.037,.199,'lemon14')
        for i in range(12):
            for j in range(2):end.box(t,3.861-j*2.32,-.345,5.239+i*.173,2.021,.028,.048,'paper14')
        for i in range(3):
            end.box(t,-3.429+i*3.505,-.346,.914,3.327,.063,2.546,'mistStone14')
            for j in range(4):end.box(t,-3.419+i*3.505,-.386,1.28+j*.439,2.634,.022,.132,('ad14','red','cainiao','poster14')[j])
    else:
        end.box(t,0,-.274,.564,d-1.257,.171,3.501,'paper14')
        end.box(t,3.338,-.274,4.562,5.017,.123,3.47,'poster14')
        end.box(t,-3.343,-.274,4.562,5.052,.123,3.47,'ad14')
        text(end,'新航道',2.889,6.864,2.227,.673,'whitebox')
        text(end,'寒假班',3.532,6.081,2.417,.713,'whitebox')
        text(end,'新赛季',1.246,2.793,3.183,.829,'red')
        end.box(t,0,-.441,4.956,.892,.619,.623,'grey14')
        end.rod(t,(0,-.72,5.294),(0,-.76,5.294),.223,'edge14',18)
        for i in range(4):
            end.box(t,-3.33,-.366,5.559+i*.471,4.107,.032,.227,'paper14')
            end.box(t,1.441,-.366,1.264+i*.154,3.479,.032,.049,'ad14')
    piece(u,g,'街东 · 立面',side+' · 灰砖端墙及窗楣石',.007,'F102 F104 F106 F108')
    piece(u,t,'街东 · 立面',side+' · 细铜框、空调和山墙广告',0,'F102 F104 F106 F108 F109 F110','人物、联系方式与促销资料省略，端墙广告只留可读标题和分色，窗格数估计')
def westpave(u):
    m,t,a=Mesh(),Mesh(),Mesh()
    R=random.Random(811)
    # 路面中心取连桥轴线。
    # F031 显示深色长方块和轴向环座。屋檐下另铺一排灰石。
    for k in range(3):
        x0,x1=((-152.068,-98.405),(-98.405,-93.765),(-93.765,-41.933))[k]
        nx=round((x1-x0)/1.054)
        dx=(x1-x0)/nx
        for i in range(nx):
            x=x0+(i+.5)*dx
            for j in range(10):
                dy=.843*(j-4.5)
                color=R.choice(('gran14','stone14','grit14','mistStone14','gran14','stone14'))
                if abs(dy)<1.816 and any(abs(x-xc)<2.79 for xc in (-141.6,-122.7,-103.66,-82.1,-66.2,-54.122)):
                    color=R.choice(('blackStone14','edge14','blackStone14'))
                m.box(x,Y+dy,5.757,dx-.011,.834,.109,color)
    for k in (-1,1):
        m.box(-96.965,Y+k*4.089,5.834,109.86,.119,.039,'edge14')
        for i in range(119):
            x=-151.512+i*.917
            m.box(x,Y+k*4.089,5.872,.882,.085,.006,'steel14')
    for x in (-131.669,-112.146,-74.739,-59.749):
        f=Frame(x,Y,5.866)
        # 折伞细锥体，环形木条座面下留空。
        for r,z,h,c in [(.236,.002,.114,'iron14'),(.086,.109,.701,'handle14'),(.043,.737,1.88,'steel14')]:
            f.cyl(t,0,0,z,r,h,c,16)
        for j in range(5):
            a0=72*j
            t.arcb(x,Y,.327,1.085,a0+.376,a0+71.625,6.275,.092,'chair14',10,'walnut14')
            t.arcb(x,Y,.872,.947,a0+.417,a0+71.583,6.218,.063,'iron14',10)
            for b in range(4):
                p=polar(0,0,.29,a0+b*18);q=polar(0,0,1.093,a0+b*18)
                f.beam(t,(*p,.501),(*q,.501),.011,.008,'lip14')
            px,py=polar(0,0,.818,a0+36.)
            f.cyl(t,px,py,0,.044,.431,'iron14',8)
            f.rod(t,(px,py,.231),(0,0,.303),.033,'iron14')
        f.cyl(a,0,0,1.114,.286,1.529,'brown',13,.062)
        for j in range(12):
            x1,y1=polar(0,0,.267,j*30)
            f.rod(a,(x1,y1,1.16+(j%3)*.036),(.201*x1,.201*y1,2.629),.062,'handle14' if j%3 else 'blackStone14',5,.021)
        f.cyl(t,0,0,2.635,.08,.092,'iron14')
        f.cyl(a,0,0,1.836,.228,.146,'edge14')
    piece(u,m,'街西 · 路面','错缝灰石与深色方格',0,'F012 F014 F018 F019 F031')
    piece(u,t,'街西 · 家具','环形木椅与伞杆',.004,'F014 F019 F031','圆形座椅与深色地面交替，数量和间距示意')
    piece(u,a,'街西 · 家具','收拢遮阳伞',0,'F014 F019 F031','按冬季照片表现')
def eastpave(u):
    p,t,g,m,a=Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    y=298.5
    f=Frame(0,y,5.85)
    R=random.Random(447)
    p.box(45.082,y,5.696,37.074,15.11,.141,'grey14')
    for j in (-1,1):
        f.box(t,45.109,7.238*j,-.05,36.926,.126,.051,'dark14')
        f.box(t,47.41,2.513*j,-.017,32.192,.186,.019,'grey14')
        for k in range(88):
            f.box(t,31.591+k*.364,2.51*j,-.004,.355,.154,.011,'steel14')
        for i in range(35):
            for k in range(6):
                f.box(p,27.07+i*1.056,j*(2.973+.742*k),-.038,1.045,.734,.035,
                    R.choice(('stone14','stone14','slab14','gran14','gran14')))
        for k in range(21):
            f.box(t,26.934+1.771*k,7.227*j,.002,1.733,.076,.012,'rail14')
    f.box(p,29.131,0,-.029,5.169,5.076,.026,'stone14')
    lattice(t,f,29.13,0,5.169,5.07,6,6,.001)
    f.box(p,47.622,0,-.029,31.873,4.853,.028,'tar14')
    dx,dy=31.836/149,4.827/36
    for i in range(149):
        for j in range(36):
            x=31.702+dx*(i+.5+(j%2)*.5)
            h=dy*(j-17.5)
            f.quad(p,[(x-dx*.476,h-dy*.469,.001),(x+dx*.476,h-dy*.469,.001),
                       (x+dx*.476,h+dy*.469,.001),(x-dx*.476,h+dy*.469,.001)],
                       R.choice(('dust14','brick14','late14','brick14','dust14')))
    for xx in (35.04,52.611):
        for s in (-1,1):
            v=f.sub(xx,s*3.327,.002,0 if s>0 else 180)
            planter(v,g,int(xx)+s)
            chair(v.sub(2.407,0,0),m,1.98)
            chair(v.sub(-2.402,0,0),m,1.946)
    for xx in (31.754,45.85,61.65):
        lamp(f.sub(xx,2.532,.006),a)
    for xx in (32.,49.207,61.622):
        f.cyl(t,xx,-1.604,.002,.343,.012,'iron14',26)
        f.cyl(t,xx,-1.604,.014,.301,.006,'grey14',26)
        for j in range(5):f.box(t,xx,-1.604+(j-2)*.084,.021,.364,.019,.005,'dark14')
    for tag,obj,label,src in [('铺装',p,'中央红色条砖与外侧灰石','F106 F107 F108 F109 F110 F111'),('排水',t,'两侧压缝与井盖','F004 F005 F107 F110'),
         ('树池',g,'矮石花池和成对小乔木','F109 F110 F111'),('座椅',m,'木条靠背椅与弧形扶手','F107 F109 F110'),('小品',a,'深色双臂灯','F005 F107 F112')]:
        piece(u,obj,'街东 · '+tag,label,0,src,'排布、长度、数量和尺寸估计。未推断坐标或实际树种')
def mobiles(u,x,y,z,count,angle,src):
    from streets9 import scooter
    cat,pa=collection(u,'场地 · 两轮停车')
    R=random.Random(round(44*x)+1)
    start=Frame(x,y,z,angle)
    for k in range(count):
        if R.random()<.195:continue
        n=R.choice((0,1,2,3,5))
        mesh=bpy.data.meshes.get('SB13 · 电动车 '+str(n+1))
        if not mesh:mesh=scooter(n)
        ob=locate(bpy.data.objects.new(u.key+' · 场地示意车 '+str(k+1),mesh),cat,start.pt((k-(count-1)/2)*.963,R.uniform(-.149,.149),.016),pa)
        ob.rotation_euler[2]=radians(angle+R.uniform(-14,14))
        ob['参考']=src;ob['说明']='临时近景示意，数量、车型及位置不固定。无人物或牌照。'
def run():
    west=units['S7.01'];east=units['S7.02']
    towerpad(west)
    shelter(east)
    terraces(west,False)
    terraces(east,True)
    eastpave(east)
    westpave(west)
    mobiles(east,43.612,301.489,5.85,3,0,'F107')
    mobiles(east,46.345,295.129,5.85,3,215,'F109 F110')
def short(u,x,y,z):
    """F007 分别比对内外层角点。F008 斜角见双层檐线。接柱落在下层檐顶。"""
    a,m,t=Mesh(),Mesh(),Mesh()
    lo,hi=153.8,206.2
    base=10.997
    for r0,r1,zz,h,c in [(18.748,22.793,12.11,.09,'silver14'),(18.616,22.875,12.2,.406,'limestone'),
       (18.529,22.95,12.606,.067,'granite'),(18.478,23.041,12.673,.193,'stone2'),
       (18.39,23.14,12.866,.076,'grey14'),(18.438,23.08,12.942,.044,'edge14')]:
        a.arcb(x,y,r0,r1,lo,hi,zz,h,c,62)
    for ang in (lo,hi):
        f=Frame(*polar(x,y,20.758,ang),z,ang)
        for ht,mw in [(6.695,4.518),(7.076,4.496),(7.319,4.737)]:
            f.box(t,0,0,ht,mw,.133,.071,'grey14')
    for ang in (156.57,168.651,191.349,203.43):
        f=Frame(*polar(x,y,20.521,ang),base,ang)
        # 上层方柱传力位置只参照外观。未实测梁截面与支承节点。
        for z0,w,h,c in [(-.1,.795,.157,'granite'),(.057,.678,.761,'limestone'),
          (.818,.759,.098,'stone2'),(.916,.874,.079,'warm'),(.995,1.023,.144,'stone')]:
            f.box(m,0,0,z0,w,w,h,c)
        for s in (-1,1):f.box(t,-.359,s*.305,.099,.068,.04,.685,'stone')
    # 檐下浅浮雕位置，题名受遮挡不臆写。
    for r0,r1,h0,h,c in [(20.164,20.809,11.01,1.108,'limestone'),(19.976,20.889,10.877,.14,'warm'),
         (19.843,20.966,10.792,.103,'stone'),(20.067,20.925,11.958,.152,'granite')]:
        m.arcb(x,y,r0,r1,168.65,191.35,h0,h,c,22)
    for i in range(25):
        f=Frame(*polar(x,y,18.609,lo+(i+.5)*(hi-lo)/25),12.2,lo+(i+.5)*(hi-lo)/25)
        f.box(t,0,0,0,.015,.016,.404,'stone')
    for j in (-1,1):
        for i in range(6):
            ang=180+j*(4.5+3.842*i)
            f=Frame(*polar(x,y,19.313,ang),12.068)
            f.cyl(t,0,0,0,.123,.057,'metal9',12)
            f.cyl(t,0,0,-.013,.09,.018,'lamp9',12)
    for obj,name in [(a,'内缘和外缘'),(m,'檐下墙和四根短方柱'),(t,'分缝和灯底')]:
        piece(u,obj,'钟楼 · 上层短檐',name,.003,'F007 F008 F009 P21_10','F007 控制正面宽高，F008 侧视显示仍有视差。进深和遮挡的横楣位置为估计。')
def towerpad(u):
    g,t=Mesh(),Mesh()
    f=Frame(-38.121,298.417,5.808)
    # 石廊、塔门和广场间不中断。补两边原被草地占用的灰石板。
    for k in (-1,1):
        f.box(g,-.471,k*11.57,-.208,11.786,11.241,.203,'gran14')
        lattice(t,f,-.471,k*11.57,11.766,11.237,15,14,-.002,'grey14',.017)
        for j in (1,2):
            f.box(t,-.471,k*(6.065+j*3.576),-.006,11.781,.139,.005,'blackStone14')
        for a in range(15):
            ang=180+k*(9.81+3.523*a);n=Frame(*polar(-16,298.5,21.47,ang),5.8,ang)
            n.box(g,0,0,-.163,5.169,1.554,.151,'gran14')
            n.box(t,0,0,-.011,5.161,.015,.007,'grey14')
    f.box(g,-.596,0,-.226,12.216,12.004,.229,'stone14')
    lattice(t,f,-.597,0,12.216,12.,15,15,.007,'grey14',.021)
    piece(u,g,'钟楼 · 进街口','塔门与石廊的连接铺地',0,'F007 F008 F009 F010')
    piece(u,t,'钟楼 · 进街口','连接铺地石缝',0,'F007 F008 F009 F010')
def shelter(u):
    g,t,a=Mesh(),Mesh(),Mesh()
    f=Frame(74.853,314.542,3.765,-90)
    f.box(g,0,.038,-.129,15.923,7.373,.135,'dfloor14')
    for j in range(6):
        x=(j-2.5)*2.648
        for s in (-1,1):
            f.cyl(g,x,s*1.44,0,.048,2.267,'steel14',9)
            f.cyl(t,x,s*1.44,.005,.083,.161,'rail14',9)
            f.rod(t,(x,s*1.44,1.906),(x,.295*s,2.364),.045,'steel14')
        f.box(g,x,0,2.263,.104,3.698,.103,'rail14')
    for i in range(9):
        a0=-.54+i*.12;a1=a0+.12
        def p(x,a0):return (x,3.846*sin(a0),-1.107+3.846*cos(a0))
        f.quad(a,[p(-6.993,a0),p(6.993,a0),p(6.993,a1),p(-6.993,a1)],'shrub14')
        for j in range(12):
            x=(j-5.5)*1.26
            f.rod(t,p(x,a0),p(x,a1),.039,'rail14')
    for s in (-1,1):
        f.box(t,0,1.961*s,2.159,14.064,.099,.083,'steel14')
        f.box(t,0,1.936*s,.012,13.916,.051,.015,'lemon14')
    for i in range(18):
        f.box(t,(i-8.5)*.812,0,.009,.052,3.901,.012,'whitebox')
    piece(u,g,'二食堂前场','街东车棚和侧坪',.005,'F102 F105','车棚的落点及尺寸估计，车辆不代表现场总数')
    piece(u,t,'二食堂前场','棚架和划线',.003,'F102')
    piece(u,a,'二食堂前场','棚面',0,'F102')
    mobiles(u,74.82,314.537,3.765,14,-90,'F102')
    mobiles(u,76.656,310.423,3.77,5,86,'F102')
