"""按 F054–F063 区分池岸、石刻和拍摄时能确定的水面。"""
from fieldtools15 import *
import lecture10 as old
import random
palette.update(dict(liner17='5397b8',grout17='477a98',floor17='90a9ab',rim17='494644',coping17='716662',
 bedrock17='514847',whorl17='73655b',basalt17='434046',chalk17='dacfbe',agate17='c2b4a3',orbit17='857866',
 relief17='ae803d',dull17='90744a',wet17='859ca0',schist17='302f34',dark17='242529',
 inlay17='847a6e',ink17='58535a',dry17='8c9897',poolsoil17='969050',shrub17='76883e'))
def pool(u,s):
    base=u.base
    f=Frame(0,0,base)
    layer='08 临池景观'
    src='F054 F055 F056 F057 F91_09' if s<0 else 'F058 F059 F061 F062 F063 F91_22'
    # 临池草坪在两端步路内，不以蓝色水面填满 L 形池子。
    X,A,T=36.427,50.49,68.49
    Y,M,N=-177.745,-171.985,-166.272
    g,t,k,p=Mesh(),Mesh(),Mesh(),Mesh()
    lawnx=50.432
    f.box(g,lawnx,-172.87,.019,39.97,16.733,.202,'earth','poolsoil17')
    f.box(g,52.798,-161.006,.09,46.606,7.154,.149,'slab17')
    f.box(g,71.22,-178.909,.095,3.581,4.636,.148,'slab17')
    old.grid(t,f,52.798,-161.006,.241,46.606,7.154,.32,.325,'joint17',.012)
    old.grid(t,f,71.22,-178.909,.244,3.581,4.633,.32,.325,'joint17',.012)
    for i in range(16):
        f.box(t,30.31+2.896*i,-161.006,.24,.315,7.136,.002,'warm17')
    # 广场侧拼色方砖留出步行带，北向支路接架空层。
    f.box(g,28.306,-172.038,.036,4.24,18.38,.226,'walk','slab17')
    for i in range(7):f.box(g,28.306,-180.638+2.598*i,.261,4.234,.243,.004,'warm17')
    old.grid(t,f,28.306,-172.038,.265,4.228,18.38,.235,.234,'joint17',.013)
    old.finish(u,g,layer,'景观池畔 │ 草地与方砖路',.008,src,'草面季相取冬日偏黄绿。边界估读，路砖为重复纹样')
    old.finish(u,t,layer,'景观池畔 │ 棕灰格缝',0,src)
    g,t=Mesh(),Mesh()
    # 池内做下凹地砖、立边、分隔墙，横向分区在照片能看到倒影处加一层独立水皮。
    L=.324
    def bottom(x0,x1,y0,y1):
        w=x1-x0;d=y1-y0
        f.box(g,(x0+x1)/2,(y0+y1)/2,.182,w,d,.064,'rim17','floor17')
        old.grid(t,f,(x0+x1)/2,(y0+y1)/2,.247,w,d,.218,.218,'grout17',.005)
    bottom(X,A,Y,N);bottom(A,T,Y,M)
    def wall(a,b,inner=False):
        x0,y0=a;x1,y1=b;ln=hypot(x1-x0,y1-y0)
        F=f.sub((x0+x1)/2,(y0+y1)/2,0,degrees(atan2(y1-y0,x1-x0)))
        h=.733 if inner else .821
        F.box(g,0,0,.187,ln+L,L,h-.237,'liner17' if inner else 'rim17')
        F.box(g,0,0,h-.05,ln+L+.026,L+.028,.054,'rim17','coping17')
        if not inner:F.box(g,0,L/2,.243,ln-L,.023,h-.298,'liner17')
        n=max(1,round(ln/.24))
        for j in range(n):
            xx=(j+.5)*ln/n-ln/2
            F.box(t,xx,L/2+.013,.249,.005,.008,h-.295,'grout17')
            if j%3==1:
                F.box(t,xx,0,h+.003,.009,L+.033,.003,'joint10')
                if not inner:F.box(t,xx,-L/2,.235,.008,.011,h-.239,'joint17')
        for j in (.41,.614):
            F.box(t,0,L/2+.014,j,ln-L,.008,.006,'grout17')
    v=[(X,Y),(T,Y),(T,M),(A,M),(A,N),(X,N)]
    for a,b in zip(v,v[1:]+v[:1]):wall(a,b)
    for a,b in [((44.455,Y),(44.455,N)),((44.455,-174.04),(50.49,-174.04)),((50.49,-174.04),(50.49,M)),((59.167,Y),(59.167,M))]:
        wall(a,b,True)
    R=random.Random(170+s)
    for i,(x,y,scale) in enumerate([(44.38,-174.05,.83),(49.72,-173.96,.69),(53.84,-175.603,.52),
        (59.174,-175.23,.99),(63.74,-174.01,1.16),(66.3,-174.86,.74)]):
        for j in range(5):
            a0=R.uniform(0,tau);dr=(0 if j==4 else R.uniform(.48,1.044))*scale
            z0=R.uniform(.29,.61)
            px=x+dr*cos(a0);py=y+dr*sin(a0)
            k.ball(px,py,base+.605+(j==4)*.449*scale,.768*scale,.566*scale,z0*scale,R.choice(['bedrock17','whorl17','basalt17']),7,4,a0,.193,R,False)
    old.finish(u,g,layer,'蓝砖池 │ 折角池岸、暗色压顶与分隔墙',.007,src,'水深、池高和分段比例估读。两池外轮廓取航拍，内部隔断主要参考二教')
    old.finish(u,t,layer,'蓝砖池 │ 池底分格与壁砖缝',0,src)
    old.finish(u,k,layer,'蓝砖池 │ 不规则景石堆',0,src,'按可见石堆高低建体，数量和石面纹理未核')
    if s>0:
        f.box(p,40.441,-172.008,.266,7.651,11.087,.095,'wet17')
        f.box(p,47.448,-170.158,.264,5.633,7.392,.046,'wet17')
        old.finish(u,p,layer,'二教 │ 拍摄时浅水，远段未满',0,'F062 F063','近段有倒影，清澈度、水位、边缘潮湿范围和远段覆盖率为估算。无全年状态结论')
        leaves=Mesh()
        for j in range(42):
            px=R.uniform(36.78,44.17);py=R.uniform(-177.52,-166.78)
            leaves.ball(px,py,base+.254,.044,.018,.005,R.choice(['dull17','bedrock17','shale17']),5,3,R.random()*pi,0)
        old.finish(u,leaves,layer,'二教 │ 池底零星落叶',0,'F063','落叶为临时季相示意')
    # 地面压边和草尖，避让石刻。
    z=Mesh()
    for j in range(2590):
        xx=R.uniform(30.58,70.25);yy=R.uniform(-181.16,-164.65)
        if (36.19<xx<68.76 and -177.98<yy<-171.77)or (36.19<xx<50.76 and -177.98<yy<-166.072):continue
        if xx>52.32 and yy>-169.31:continue
        z.plane([(xx,yy,base+.215),(xx+.031,yy,base+.215),(xx+.018,yy+.022,base+R.uniform(.235,.296))],R.choice(['shrub17','olive15','poolsoil17','baa166']))
    old.finish(u,z,layer,'池岸 │ 短草',0,src)
def roundel(u,f,i):
    # 圆框和篆形按四面轮廓分别画。借校印笔形补遮挡，不作标准文字转写。
    g,d=Mesh(),Mesh()
    R=random.Random(93+i)
    top=2.385
    f.box(g,0,0,0,1.362,.262,top,'chalk17')
    f.cyl(g,-.647,0,0,.152,top,'chalk17',24)
    f.box(g,.668,.043,.021,.055,.206,top-.027,'agate17')
    z=1.292
    f.rod(g,(0,-.155,z),(0,-.131,z),.535,'orbit17',48)
    f.rod(g,(0,-.157,z),(0,-.155,z),.495,'agate17',48)
    for j in range(50):
        def a(k):return (.508*cos(k*tau/50),-.16,z+.508*sin(k*tau/50))
        f.rod(d,a(j),a(j+1),.011,'chalk17',6)
    import seal
    for seq in seal.strokes['信敏廉毅'[i]]:
        def point(p):return ((p[0]-50)*.0071,-.185,z+(50-p[1])*.0081)
        for a0,b0 in zip(seq,seq[1:]):
            A=point(a0);B=point(b0)
            f.rod(d,A,B,.026,'relief17',9)
        for c in seq:d.ball(*f.pt(*point(c)),.026,.024,.026,'relief17',7,4)
    for j in range(10):
        xx=R.uniform(-.49,.51)
        f.box(g,xx,-.133,R.uniform(.02,.217),R.uniform(.03,.13),.005,.008,'agate17')
    layer='09 一教独立浅石'
    src='F056 F057 C06 C07_05 P21_07'
    lim='圆框内为按照片和校印参照的篆形近似，释字、背面和加工细节待核。独立调整各角度'
    piece(u,g,layer,f'第{i+1}石 │ 卷边与圆龛',.013,src,lim)
    piece(u,d,layer,f'第{i+1}石 │ 金色篆形',0,src,lim)
def tablets(u):
    for i,a in enumerate((142.84,129.60,116.26,87.20)):
        roundel(u,Frame(-34.108,-171.914+(i-1.5)*2.176,u.base+.219,a),i)
def bamboo(u):
    # 面向中轴，低组在左，高组围成弧，顶缘螺带和逐片空隙。文面仅留笔画明暗。
    R=random.Random(587)
    for j in (0,1):
        g,k,t=Mesh(),Mesh(),Mesh()
        layer='09 二教深色刻板'
        h=3.078 if j else 2.298
        num=16 if j else 12
        frame=Frame(34.46 if j else 34.6,-172.98 if j else -170.05,u.base+.211,-90)
        ps=[]
        for i in range(num):
            q=i/(num-1)-.5
            a=(q*1.398 if j else q*.31)
            radius=(2.322 if j else 7.62)
            x=radius*sin(a);y=radius*(1-cos(a))
            F=frame.sub(x,y,0,degrees(a))
            F.box(g,0,0,.19,.186,.123,h-.19,'schist17')
            F.box(g,0,-.068,.273,.152,.018,h-.349,'dark17')
            ps.append(F.pt(0,-.086,h-.128))
            # 只留小段刻痕，无法认读的铭文不用虚构汉字填充。
            for line in range(R.randint(6,12)):
                for p in range(R.randint(3,7)):
                    F.box(t,R.uniform(-.037,.037),-.079,h-.372-.128*line+R.uniform(-.049,.049),R.uniform(.015,.051),.004,R.choice([.009,.029]),R.choice(['inlay17','ink17','ink17']))
        for p,q in zip(ps,ps[1:]):g.rod(p,q,.021,'dark17',7)
        for i in range(num*2):
            x,y=frame.xy(R.uniform(-1.59,1.55),R.uniform(-.691,.586))
            k.ball(x,y,u.base+R.uniform(.322,.57),R.uniform(.222,.548),R.uniform(.244,.452),R.uniform(.153,.427),R.choice(['basalt17','ashlar17','joint17']),7,4,R.random()*tau,.202,R,False)
        lab='高弧组'if j else '矮组'
        lim='板数、弧度与石块排列估计，文字不可逐行辨认，仅表现刻痕分布'
        for m,label,bev in [(g,'竖板与通带',.009),(t,'刻痕范围',0),(k,'垫石',.014)]:
            piece(u,m,layer,lab+' │ '+label,bev,'F058 F059 F061',lim)
