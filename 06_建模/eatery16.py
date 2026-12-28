"""北区第三食堂，保持 564110054 的五点外弧。南面和转角据 F153、154。"""
from campus16 import *
from math import radians as rad
import northfront
R=50.378
lo,hi=203.931,317.552
CX,CY=179.116,741.646
B=208.298
step=4.391
h=11.882
# v21 根据西端和中至东角的相对位置收短西弧，东侧台阶及后勤定位沿用原版。
def station(a):return a
if STAGE>=21:
    from datum21 import START as lo,mapped as station
def face(d,r=R):
    return Frame(CX,CY,5.55,d+90).sub(0,-r)
def arc(g,a,b,l,r,z,dh,m,top=None,n=0):
    g.arcb(CX,CY,l,r,a,b,z+5.55,dh,m,n or max(4,round((b-a)*1.39)),top)
def build(u):
    global h
    assert tuple(u.blocks[0].ab)==(CX,CY,33.,R,lo,hi)
    g,d,t,v,r=Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    edge=station(B)
    arc(g,lo,hi,33,R,.023,h-.023,'white16','ntLightRoof10',140)
    arc(r,lo,hi,R-.188,R+.011,h-.041,.143,'upper16',n=140)
    arc(r,lo,hi,33,33.27,h,.323,'frame16',n=100)
    for a,dh,w,m in [(.031,.379,.064,'stone16'),(3.948,.144,.538,'frame16'),(7.737,.113,.688,'upper16'),
                      (7.674,.066,.544,'drip16'),(10.12,.062,.13,'cream16')]:
        arc(d,edge,hi,R-.038,R+w,a,dh,m,n=129)
    # 规定等角节距，只在 F153 与 F154 共同覆盖的西半弧按窗位复查。
    for j in range(24):
        f=face(station(B+step*(j+.5)))
        glazing(v,f,0,-.07,8.356,1.431,1.579,'window16'if j%4 else 'clean16',2,1,'iron16',.057)
        f.box(t,0,-.303,10.017,1.86,.916,.131,'frame16')
        f.box(t,0,-.757,10.094,1.895,.154,.115,'upper16')
        for s in (-1,1):
            f.box(t,.667*s,-.298,9.948,.063,.667,.114,'graph16')
        if j in (2,3,4,6,15,18,20):
            northfront.ac(t,f,-.943,-.012,7.841,.773)
        if j in (3,6,9,14,19):
            x=face(station(B+j*step))
            for i in (-1,1):
                x.cyl(t,.143*i,-.171,.102,.068,11.388,'iron16',9)
                for z in range(2,10,2):x.box(t,.143*i,-.089,z,.169,.269,.039,'drip16')
        if j%2:continue
        q=face(station(B+step*(j+1)))
        glazing(v,q,0,-.099,4.814,5.616,2.115,'window16' if j%4 else 'clean16',7,1,'edge16',.055)
        q.box(d,0,-.205,6.537,5.68,.071,.051,'iron16')
        q.box(d,0,-.113,4.723,5.669,.291,.117,'cream16')
        for x in (-2.071,2.071):
            q.box(t,x,-.323,6.973,1.618,.93,.102,'upper16')
            q.box(t,x,-.723,6.952,1.645,.146,.087,'drip16')
        if j<4:
            for i in (0,1,3,5,6):
                q.box(d,-2.39+.798*i,-.179,4.944,.659,.032,1.473,('leaf16','ocean16','text16','holly15','teal15')[(i+j)%5])
                q.box(d,-2.39+.798*i,-.204,5.989,.436,.022,.119,'bone16')
        if not j:
            for s in range(14):q.box(d,0,-.101,.288+.204*s,6.508 if STAGE>=21 else 6.66,.182,.198,'fog16'if s%2 else'grey15')
            q.box(t,-.105 if STAGE>=21 else -.241,-.312,3.159,6.342 if STAGE>=21 else 6.563,.486,.772,'market16')
            letter(u,q,'03 餐厅低层','校园超市','校园超市',1.176,-.579,3.573,2.68,.445,'bone16','F153','超市主字可读，旁边较小的商标待核，留出色块。',.023)
            q.box(t,-1.784,-.554,3.539,1.971,.017,.064,'paving15')
        else:
            glazing(v,q,0,-.134,.726,5.958,2.574,'glassDark10',7,2,'iron16',.059)
            for z in (2.62,2.841):q.box(t,0,-.222,z,5.954,.077,.067,'iron16')
            if j in (2,4):
                for s in (-1,1):glazing(t,q,.621*s,-.237,.243,1.212,2.774,'window16',1,1,'edge16',.067)
        if j in (0,2,6,8):
            for k in range(2):northfront.ac(t,q,-2.689,-.166,4.238+k*.692,.795)
        if j in (0,4,6,8,14,20):
            for m in (-1,1):
                for k in range(2):northfront.ac(t,q,3.652+.52*m,-.029,.227+k*.73,.855)
    # 西端的方框向后延续。框架上方和中间皆不填平。
    f=face((lo+edge)/2)
    f.box(g,0,.143,.075,3.802,.554,13.031,'white16')
    for j in range(3):
        glazing(v,f,0,-.191,.94+j*3.678,1.448,1.769,'graph16',2,1,'iron16',.069)
        f.box(t,0,-.188,.852+j*3.678,1.57,.225,.143,'curb16')
        f.box(t,0,-.149,.668+j*3.686,3.751,.096,.086,'cream16')
    for s in (-1,1):
        for j in (0,1,2,3,4):
            f.box(r,s*1.744,j*3.82,11.814,.241,.27,2.557,'white16')
            if s==1:f.box(r,0,j*3.82,14.114,3.788,.346,.322,'white16')
        f.box(r,s*1.744,7.638,14.127,.279,15.75,.285,'white16')
    for j in range(3):f.box(d,0,0,13.135+.206*j,3.671,.042,.036,'iron16')
    # 后弧与低凸厅独立建模，未使用前窗或店面推断后勤空间。
    for s,angle in ((-1,lo),(1,hi)):
        a=face(angle,(R+33)/2).sub(0,0,0,90*s)
        for i in range(3):
            for k in range(3):
                glazing(v,a,(k-1)*4.512,-.134,1.167+3.61*i,2.274,1.68,'graph16',3,1,'iron16',.059)
    for i in range(13):
        q=face(lo+(hi-lo)*(i+.5)/13,33).sub(0,0,0,180)
        for j in range(3):
            if 4<=i<=8 and j<2:continue
            glazing(v,q,0,-.1,1.327+3.69*j,3.37,1.619,'window16',3,2,'iron16',.05)
    arc(r,238.41,294.215,33.61,38.572,h-.007,.792,'frame16','fog16',50)
    for j in range(14):
        ff=face(239.54+4.027*j,36.31)
        for k in (-1,1):ff.box(r,0,k*1.057,h+.794,1.494,1.529,.196,'iron16','upper16')
    a=Frame(181.5,716.03,5.55,2.64)
    a.box(g,0,0,0,19.64,16.88,5.08,'cream16','ntLightRoof10')
    roofedge(r,a,19.64,16.88,5.08,'white16',.24,.14)
    for i in (-1,0,1):glazing(v,a.sub(5.112*i,8.47,0,180),0,-.076,1.435,3.514,2.385,'window16',4,2,'edge16',.07)
    for a,n,l in [(g,'三层连续外弧与独立后厅','01 弧墙'),(t,'短窗檐、落水管与外机','02 立面细部'),(v,'一二层横窗、顶层独窗及后侧估计','02 立面细部'),(d,'低层檐口、店招底色和竖贴','03 餐厅低层'),(r,'西端镂空框与后弧屋面','04 屋面')]:
        piece(u,a,l,n,0,'F150 F152 F153 F154 I01 OSM' if STAGE>=21 else 'F153 F154 I01 OSM','外侧窗按共有地标匹配，东背弧、内弧、后厅和屋面设施估计。三层进深暂沿用下层包络。')
    gate(u)
    plaza(u)
def gate(u):
    # F154 门口的外梯在面向弧墙时自右向左上行。二层以上的用途未确定。
    f=face(262.3)
    g,d,t=Mesh(),Mesh(),Mesh()
    for s in (-1,1):
        # 立柱之间透空，能从侧面看见白踏步与黑砖托墙。
        for y in (-4.516,-.313):
            f.box(g,s*5.066,y,.032,.456,.715,4.505,'frame16')
        f.box(g,s*5.066,-2.431,4.162,.456,4.853,.375,'frame16')
        f.box(d,s*5.066,-4.868,.111,.471,.104,4.358,'upper16')
    # 临街横框与短肋，保留梯段上空和梯顶的净高。屋盖被树遮住，暂不推断整片封顶。
    f.box(g,0,-4.719,4.188,10.596,.496,.371,'frame16','white16')
    f.box(g,3.635,-2.275,4.188,2.861,4.494,.371,'frame16','white16')
    f.box(g,-5.08,-2.375,4.188,.451,4.294,.371,'frame16','white16')
    for ii in range(13):f.box(d,ii*.833-5,-4.598,4.566,.136,.867,.223,'iron16')
    f.box(g,0,-4.791,4.756,10.376,.441,.097,'frame16')
    glazing(d,f,-3.913,-.081,4.098,1.78,2.296,'window16',2,1,'edge16',.067)
    for jj in range(6):
        f.cyl(d,-4.8+jj*.359,-3.864,4.092,.029,1.011,'silver',8)
    for z in (4.592,5.102):f.rod(d,(-4.84,-3.864,z),(-2.971,-3.864,z),.041,'silver',8)
    f.box(t,0,-4.909,3.513,10.579,.339,1.144,'market16')
    letter(u,f,'05 外部楼梯','食堂题名','第三食堂',-.416,-5.102,4.107,5.479,.727,'bone16','F154','只取可读主字。',.047,'msyhbd.ttc',1.276)
    f.box(g,-3.955,-2.079,3.683,2.004,3.74,.414,'upper16')
    f.box(g,3.63,-2.199,.043,2.404,3.511,.186,'curb16')
    # 梯宽沿局部 Y。台阶间面朝外，不以实墙代替踏步。
    stairs=f.sub(2.955,-2.041,0,90)
    stair(g,stairs,2.657,5.933,.229,3.868,23,'step15')
    for j in range(23):
        z=.229+(j+1)*3.868/23
        x=2.955-(j+.5)*5.933/23
        f.box(g,x,-2.04,.067,5.933/23,2.641,z-.131,'deep16')
        f.box(d,x,-3.404,z-.109,.272,.132,.107,'bone16')
        for k in range(1,int((z-.128)/.159)+1):
            f.box(d,x,-3.365,.159*k,.259,.019,.012,'steel16')
        if j%2:f.box(d,x-.126,-3.371,.165,.011,.012,z-.289,'steel16')
    for side in (-1,1):
        a=side*1.265
        for j in range(12):
            y=5.933*j/11;z=.251+3.84*j/11
            stairs.cyl(d,a,y,z,.029,.971,'silver',8)
        for z in (.683,1.171):
            stairs.rod(d,(a,0,z),(a,5.933,z+3.868),.041,'silver',8)
    f.box(g,1.861,-.43,.145,4.49,.42,3.184,'edge16')
    glazing(d,f,1.875,-.709,.18,4.322,3.066,'window16',5,2,'edge16',.079)
    # 彩色标识的字形和含义未取得正视，留几何轮廓。
    for j,m in enumerate(['brick16','text16','teal15','ocean16']):
        a=face(260.284+j*1.37)
        a.rod(t,(0,-.102,10.867),(0,-.206,10.867),.335,m,14)
    for mesh,title in ((g,'门廊开框、外梯与转台'),(d,'门片与斜扶手'),(t,'入口红底与高位色块')):
        piece(u,mesh,'05 外部楼梯',title,0,'F154 F153','红牌字数有据。梯级、梯宽和门内衔接看不清，暂估，待核梯顶。')
def plaza(u):
    # 按 R42 留出人行带。稍倾的长铺装穿到两座建筑之间。
    f=Frame(170.255,691.944,5.55,-8.6)
    g,t,b=Mesh(),Mesh(),Mesh()
    slab(g,f,1.541,-5.028,86.319,18.318,.174,'paving15')
    tile(t,f,1.541,-5.028,86.311,18.302,.174,87,19,'grey15',.012)
    slab(g,f,-33.486,9.803,16,24.317,.177,'paving15')
    tile(t,f,-33.48,10.806,15.984,22.201,.177,16,22,'grey15')
    slab(g,f,35.703,9.332,17.851,21.004,.18,'paving15')
    tile(t,f,35.703,9.339,17.848,21,.18,18,22,'grey15')
    if STAGE>=21:
        # 框架后缩后，前场铺装仍在。石板止于原路缘，和低绿篱相接。
        arc(g,203.931,lo,49.04,56.883,-.032,.219,'stone15','paving15')
        slab(g,f,-32.637,20.145,13.537,7.98,.175,'paving15')
    arc(g,lo,hi,50.291,56.883,-.032,.219,'stone15','paving15')
    for k in range(67):
        a=face(lo+(hi-lo)*k/66)
        a.box(t,0,-3.306,.184,.014,6.184,.007,'grey15')
    for k in range(1,7):
        arc(t,lo,hi,R+k-.06,R+k-.044,.183,.009,'grey15')
    for start,end in [(205.61,208.017),(226.62,233.4),(234.8,244.423),(245.92,254.414),(271.26,277.27),(279.61,291.34),(295.12,308.391)]:
        start,end=station(start),station(end)
        arc(g,start,end,R+.891,R+2.724,.159,.229,'curb16','holly15')
        count=max(1,round((end-start)/3.225))
        for i in range(count):
            q=face(start+(end-start)*(i+.5)/count)
            bush(b,q,0,-1.766,.321,.854,1.07,'holly15',i)
            if i%2:continue
            q.cyl(t,0,-1.783,.341,.117,3.43,'trunk15',7,.083)
            for j in range(3):
                b.ball(*q.pt(.631*cos(j*2),-1.784+.624*sin(j*2),3.951+.392*sin(j)),1.238,1.043,1.537,'ball15'if j==1 else 'holly15',9,6,noise=.168,smooth=False)
    # 靠西侧的两轮车棚，沿弧面前坪南北放置。后方旧 NB01 点位留在更北侧。
    if STAGE>=21:
        import forecourt21
        p=forecourt21.shelter(u,t,b,g)
    else:p=Frame(133.606,694.627,5.55,79)
    if STAGE<21:p.box(t,0,0,2.771,13.431,3.084,.123,'iron16','white16')
    for i in range(4 if STAGE<21 else 0):
        x=-6.594+4.393*i
        p.box(t,x,1.241,.17,.113,.126,2.622,'ivory16')
        p.beam(t,(x,1.248,2.073),(x,-.395,2.757),.11,.079,'iron16')
    for j in range(11 if STAGE<21 else 0):
        p.box(t,-6.582+j*1.318,0,2.882,.043,3.048,.027,'upper16')
    for j in range(16):
        if j%6==2:continue
        moto(u,p.sub(-6.39+j*.844,-.271,.191,177-11*sin(j)),j,'F153','06 前场停车')
    for j in range(14):
        moto(u,f.sub(-31.483+1.039*j,-13.11,.191,12*sin(j)),j+2,'F153 F154','06 前场停车')
    for j in (0,2,3):
        car(u,f.sub(-17.106+2.681*j,-10.453,.191,178 if j else 6),j+1,'F154','06 前场停车')
    for i in range(12):
        f.box(t,-5.893+2.68*i,-10.957,.173,.089,5.012,.017,'line15')
        if i not in (0,1,3,6,7,8,10):continue
        car(u,f.sub(-4.552+2.68*i,-10.957,.193,180 if i%3 else 0),i%6,'F153 F154','06 前场停车')
    for x,d in [(-12.019,11.927),(11.85,8.216)]:
        f.box(g,x,-14.095,.093,d,.987,.261,'frame16')
        hedge(b,f,x,-14.091,.194,d,.968,.681,'holly15',342)
    if STAGE>=21:
        from forecourt21 import eastlot
        eastlot(u,f,g,t)
    if STAGE<21:hedge(b,p,0,2.245,.173,14.051,1.036,.844,'wine15',489)
    for mesh,title in [(g,'弧形铺地与方形前坪'),(t,'车棚、石缝和停车线'),(b,'乔灌组合与路缘矮篱')]:
        piece(u,mesh,'06 前场停车',title,0,'F153 F154 I01 L01','前坪宽深、车辆、树列和车棚开间估计，车辆为无牌示意。')
