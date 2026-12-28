"""教工公寓五栋前保留一条楼前支路，树带外为 R20。楼号只标在可识别的一面。"""
from fieldtools15 import *
A=Frame(-233,153,7.8,-.6)
SRC='F034 U25'
palette.update(dict(grit18='a7a197',tile18='d4d1cc',sand18='ddbc74',auto18='494a4c',line18='dfdfd6',
       steel18='686a6b',grill18='61656b',leaf18='464d2f',beige18='bbb4a8'))
def apartment(u):
    e=A.sub(45.5,0,0,90)
    g=Mesh();layer='05 近端墙与临路窗'
    e.box(g,0,-.131,.19,13.16,.087,19.15,'grit18')
    e.box(g,0,-.189,.095,13.16,.048,.75,'stone15')
    for j in range(6):
        z=3.326+j*3.237
        e.box(g,0,-.193,z,13.2,.083,.176,'tile18')
        for r in range(3):e.box(g,3.934,-.207,z-.526-.191*r,.639,.085,.108,'steel18')
    e.box(g,.20,-.245,4.561,1.014,.087,.891,'ruby15')
    e.box(g,.2,-.293,5.201,1.,.039,.226,'pearl15')
    e.cyl(g,.502,-.323,4.656,.011,.208,'white15',7)
    piece(u,g,layer,'五栋灰色端面与水平淡色分带',.012,SRC)
    letter(u,e,layer,'五栋端牌数字','5',.126,-.329,4.873,.363,.504,'white15',SRC)
    letter(u,e,layer,'五栋端牌单位','栋',.506,-.344,4.819,.143,.162,'white15',SRC)
    g=Mesh()
    for j in range(6):
        z=.211+(19.68-.231)*j/6
        for k in range(3):
            f=A.sub(36.4-18.2*k,6.6,0,180)
            for i in (-1,1):
                x=i*5.343
                if (j+2*k+i)%5!=2:
                    # 防护格沿窗上下口收边，不推断住户设置。
                    for n in range(11):f.box(g,x+(n-5)*.172,-.356,z+.916,.021,.026,1.71,'steel18')
                    for q in [.916,1.186,2.302,2.583]:f.box(g,x,-.355,z+q,1.777,.035,.035,'grill18')
                    for v in [-.879,.879]:f.box(g,x+v,-.219,z+.917,.034,.311,1.699,'steel18')
            if j and (j+k)%3!=1:
                x=-6.976
                f.box(g,x,-.294,z+.347,1.037,.539,.629,'cool15')
                f.rod(g,(x+.144,-.551,z+.655),(x+.144,-.57,z+.655),.26,'slate15',18)
                for q in range(10):f.box(g,x+.144,-.577,z+.421+q*.05,.491,.02,.017,'steel15')
                for v in [-.445,.445]:f.box(g,x+v,-.311,z+.26,.083,.618,.094,'steel18')
    piece(u,g,layer,'楼间一侧金属窗笼与室外机',0,SRC,'可见近端，窗笼、机位向里延展的数量示意')
def crosshatch(g,f,x,y,w,d,z):
    for sign in (-1,1):
        f.box(g,x+sign*w*.5,y,z,.086,d,.011,'sand18')
        f.box(g,x,y+sign*d*.5,z,w,.093,.011,'sand18')
        for j in range(-3,4):
            c=1.495*j;r=max(-w/2,c-d/2);t=min(w/2,c+d/2)
            if r<t-.12:f.beam(g,(x+r,y+sign*(r-c),z+.004),(x+t,y+sign*(t-c),z+.004),.094,.011,'sand18')
# 平面在 A 坐标中表示。中间的停车带从靠北的车道进入，两个开口留给车道横向衔接。
RANGES=[(-44.1,-14.4,11),(-6.2,10.0,6),(10.,39.7,11)]
def yroad(x):return 22.845-.00828*x
def driveway(u):
    g=Mesh();t=Mesh();q=Mesh()
    lane=A
    slab(g,A,-.31,8.582,91.4,3.994,.161,'paving15',.155)
    tile(t,A,0,9.2,91.,2.445,.162,82,3,'stone15')
    # 沿楼切到东端折弯口。在主干路的路缘对接。
    slab(g,A,-.65,13.324,97.,5.08,.158,'auto18',.142)
    # F034 近处的白边线贴着短弯绿篱，黄格收在车道口。
    ref=[(47.832,10.784,15.857),(51.3,10.79,15.863),(54.126,10.838,15.921),
         (56.354,11.11,16.1),(58.465,11.789,16.347),(60.125,12.562,16.863),
         (61.65,13.21,17.28),(62.941,13.588,17.645),(63.812,13.684,17.95),
         (64.744,13.542,18.547),(65.391,13.208,19.164),(65.698,12.684,19.515)]
    south=[A.xy(x,l)for x,l,h in ref]
    north=[A.xy(x,h)for x,l,h in ref]
    g.prism(south+north[::-1],7.826,.134,'auto18')
    for j,(x,y,z) in enumerate(g.v):
        ax=(x-A.x)*A.c+(y-A.y)*A.s
        if ax>65.15 and z>7.958:g.v[j]=(x,y,z-min(.034,.057*(ax-65.15)))
    g.stripe(south,.139,7.984,'granite18',.133)
    g.stripe(north[3:],.139,7.985,'granite18',.134)
    t.stripe([A.xy(x,y+.211)for x,y,h in ref],.103,7.971,'line18',.012)
    t.stripe([A.xy(x,h-.197)for x,y,h in ref[3:]],.102,7.971,'line18',.012)
    f=A.sub(63.667,15.64,0,3.156)
    crosshatch(t,f,0,0,3.139,3.379,.166)
    # 两条白边均在黄网框外。口部延到敬业大道边，避免路沿凸出。
    A.box(t,65.981,14.812,.129,.635,.126,.006,'line18')
    # 接顺敬业大道入口。路基东缘略低，白边线和箭头均随面降下。
    for i in range(4):
        v=65.231+i*.122
        A.box(t,v,14.812,.163-i*.008,.128,.126,.006,'line18')
    t.prism([A.xy(x,y) for x,y in ((66.225,14.611),(66.881,14.82),(66.225,15.01))],7.927,.008,'line18')
    for i,(x,y,h)in enumerate(ref[4:]):
        xx=x+(.512 if i<6 else .277)
        if i<6:
            bush(q,A,xx,h+.824,.049,.691+.201*sin(x),.473+.092*sin(x*4),'holly15',i)
    A.cyl(t,58.481,17.18,.015,.067,5.812,'white15',12,.038)
    A.rod(t,(58.48,17.18,5.816),(58.563,15.32,6.271),.046,'white15',8)
    A.box(t,58.556,15.496,6.209,.299,.617,.097,'cool15')
    # 楼前行车与临停标线
    for a,b in [(-49.02,-13.2),(-7.42,49.042)]:
        A.box(t,(a+b)/2,15.67,.16,b-a,.09,.013,'line18')
    A.box(t,-.09,10.906,.161,94.58,.081,.009,'line18')
    for a,b in [(-14.87,-11.3),(-6.82,49.058)]:
        A.box(t,(a+b)*.5,16.014,.062,b-a,.181,.19,'stone15')
    for end in (52.014,-10.42,-48.56):
        slab(g,A,end,17.587,5.874,5.711,.152,'auto18',.138)
        for d in (-1,1):
            A.box(t,end+2.748*d,17.618,.162,.084,3.7,.011,'line18')
    for i,x in enumerate((-38.1,-30.24,-17.57,11.62,22.579,34.265,40.24)):
        car(u,A.sub(x,11.969,.161,(-90 if i%3 else 90)+sin(i)*1.05),i+2,SRC,'楼前停车')
    for i,(x,X,m)in enumerate(RANGES):
        pitch=(X-x)/m
        for j in range(m):
            a=x+(j+.5)*pitch;y=yroad(a)+5.288
            slab(g,A,a,y,pitch,5.076,.159,'asphalt15',.148)
            A.box(t,a-pitch/2,y,.161,.072,4.983,.012,'line18')
            A.box(t,a,y+2.396,.161,pitch,.087,.016,'line18')
            if j==m-1:A.box(t,a+pitch/2,y,.161,.077,4.958,.012,'line18')
            if (i,j) in ((0,2),(0,4),(0,9),(1,4),(2,3),(2,6)):continue
            car(u,A.sub(a,y,.16,(180 if (i+j)%3==0 else 0)+sin(i+j*2)*1.651),i*9+j,SRC,'树列北侧停车')
    for index,x in enumerate([-40.627,-32.119,-22.319,-15.735,-5.467,4.782,15.36,22.292,31.585,40.54]):
        if abs(x-round(x/18.2)*18.2)<3.3:continue
        bush(q,A,x,9.72,.151,1.154,1.471,'holly15',index)
    for i in range(11):
        x=46.872+i*1.602
        gap=next((v for v in range(1,len(ref))if ref[v][0]>=x),len(ref)-1)
        x0,y0,_=ref[gap-1];x1,y1,_=ref[gap]
        top=y0+max(0,(x-x0)/(x1-x0))*(y1-y0)
        y=top-4.414
        A.box(q,x,y,.027,1.613,8.346,.143,'granite18')
        A.box(q,x,y,.167,1.611,8.185,.838,'ball15')
        for k in range(11):
            q.ball(*A.pt(x+.202*sin(k*2),y-3.732+k*.724,1),.829,.614,.129,'leaf18' if k%4==0 else 'ball15',8,4,noise=.122,R=random.Random(i*30+k),smooth=False)
    # 东端修剪面以五个截面跟随外侧路石。
    for j,(x,l,unused) in enumerate(ref[8:]):
        w=(.84,.82,.497,.194)[j]
        xx=(63.996,64.793,65.431,65.725)[j]
        y=l-4.349-.116*j
        A.box(q,xx,y,.014,w,8.261,.147,'granite18')
        A.box(q,xx,y,.153,w,8.215,.843,'holly15')
        for n in range(16):q.ball(*A.pt(xx,y-3.913+n*.516,.939),w*.574,.29,.157,'leaf18'if n%3 else'holly15',8,4,noise=.127,R=random.Random(479*j+n),smooth=False)
    for x in (-41.31,-19.412,2.52,24.034,47.572):
        y=17.435
        A.cyl(t,x,y,.069,.092,.572,'stone15',12)
        A.cyl(t,x,y,.426,.052,5.219,'pearl15',10,.047)
        A.rod(t,(x,y,5.55),(x,y-1.615,5.814),.05,'pearl15',8)
        A.box(t,x,y-1.46,5.743,.287,.656,.093,'cool15')
        A.box(t,x,y-1.46,5.74,.226,.44,.018,'white15')
    piece(u,g,'楼前停车','楼前沥青支路与北排泊车面',0,SRC)
    piece(u,t,'楼前停车','两条车道间绿岛开口、白线与入口黄网格',.005,SRC)
    piece(u,q,'楼前停车','公寓东端绿篱与门间球灌木',0,SRC)
def shift(trees):
    # 用树带隔开楼前窄车道和北排停车，预留横向连接。
    near=[];outer=[];far=[]
    for row in trees.plantlog:
        if row[0]!='S5':continue
        x,y=local(A,*row[2:4])
        if -58<x<63 and 9.24<y<31.2:
            if y>22:far.append((x,row))
            elif y<13.25:near.append((x,row))
            else:outer.append((x,row))
    for j,seq in enumerate((near,outer,far)):
        for i,(x,row)in enumerate(sorted(seq)):
            if j==0:
                a=-47.53+(i+.5)*94.12/len(seq)
                # 移离门厅及沿线停车，树列洒在西楼后草地
                b=-13.588+sin(i)*.446
                if i%2:a,b=-43.61+(i+.25)*86.129/len(seq),32.735+cos(i)*.431
            elif j==1:
                a=-44.23+(i+.15)*84.104/len(seq)
                if a>-14.66:a+=7.913
                b=17.512-.0083*a+.146*sin(i)
            else:
                a,b=x,35.454+cos(i)*.456
                for arm in (-36.27,.36,34.081):
                    if abs(a-arm)<1.95:a+=2.194
            slide(row,*A.xy(a,b))
            o=bpy.data.objects[row[-1]]
            limit=8.15+.374*(i%4)
            if row[4]>limit:
                o.scale*=limit/row[4];row[4]=round(limit,2)
            if j==1:
                o.scale.x*=.665;o.scale.y*=.665
    u=stage.newgroups['R20'];g=Mesh()
    for i,(x,row) in enumerate(outer):
        xx,yy=row[2:4]
        o=bpy.data.objects[row[-1]]
        s=max(o.scale.x,o.scale.y)
        g.rod(o.matrix_basis@Vector((.003,.003,.07)),o.matrix_basis@Vector((.023,.02,1.447/o.scale.z)),.285*s,'lime15',10,.258*s)
    piece(u,g,'树带','楼间道刷白树干',0,SRC)
