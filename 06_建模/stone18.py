"""广场北缘的一方自然石。两面题字均通过三角剖分把槽口实际刻入石身。"""
from fieldtools15 import *
from carving18 import SOUTH,NORTH
from mathutils.geometry import delaunay_2d_cdt
palette.update(dict(rock18='706460',shade18='665953',ore18='7a6f67',split18='504642',
                    seam18='392f2b',ruby18='984443',pink18='d6a099',stonepad18='746e64',stonefar18='797368',stonecold18='6d675d'))
F=Frame(.03,33.44,8.08,1.86)
def crease(g,f,side,outline,curves):
    # 同一平面上划分石皮、字槽和笔画的留白。轮廓交汇处取并集。
    boundary=[(x,z)for _,x,z in outline]
    co=boundary[:];regions=[list(range(len(co)))];flags=[]
    def curve(path):
        pts=[]
        for (ax,ay),(bx,by)in zip(path,path[1:]+path[:1]):
            pts.extend([((ax*.814+bx*.186)/1000,(ay*.814+by*.186)/1000),
                        ((ax*.186+bx*.814)/1000,(ay*.186+by*.814)/1000)])
        if sum(x*b-y*a for (x,y),(a,b) in zip(pts,pts[1:]+pts[:1]))<0:pts.reverse()
        n=len(co);co.extend(pts)
        regions.append(list(range(n,len(co))))
        return len(regions)-1
    for strokes,blank in curves:
        flags.append((set(map(curve,strokes)),set(map(curve,blank))))
    v,e,faces,iv,ie,ids=delaunay_2d_cdt(list(map(Vector,co)),[],regions,0,.00000043,True)
    outer={i:outline[q][0] for i,xs in enumerate(iv)for q in xs if q<len(outline)}
    ix={};walls={};y=-.682 if side<0 else .651
    def at(i,cut):
        if i in outer:
            assert not cut
            return outer[i]
        if (i,cut)not in ix:
            ix[i,cut]=len(g.v)
            x,z=v[i];g.v.append(f.pt(x,y-side*.0215*cut,z))
        return ix[i,cut]
    for ring,ori in zip(faces,ids):
        group=set(ori)
        if 0 not in group:continue
        cut=any(group&a and not group&b for a,b in flags)
        if side>0:ring=ring[::-1]
        g.face([at(i,cut)for i in ring],('pink18'if side<0 else'ruby18')if cut else 'rock18')
        if cut:
            for a,b in zip(ring,ring[1:]+ring[:1]):
                if (b,a)in walls:del walls[b,a]
                else:walls[a,b]=True
    for a,b in walls:g.face((at(b,True),at(a,True),at(a,False),at(b,False)),'seam18')
    return len(walls)
# 左右剥蚀的程度和底部深色横向层缝来自两个方向的轮廓，厚度和顶部推画。
X=[-3.42,-3.338,-3.19,-3.058,-2.876,-2.753,-2.552,-2.373,-2.051,-1.881,-1.694,-1.421,
   -1.183,-.949,-.711,-.576,-.368,-.172,.046,.218,.423,.66,.889,1.072,1.232,1.434,1.617,
   1.925,2.146,2.347,2.618,2.809,2.928,3.048,3.291,3.42]
# 高度、横向比例、面深、错台
rows=[(-.022,.784,.59,0),(.057,.778,.628,.15),(.162,.768,.69,.31),(.251,.779,.687,.5),
      (.275,.804,.557,.6),(.318,.83,.814,.68),(.385,.848,.933,.78),(.473,.864,.861,.91),
      (.511,.884,.666,1),(.548,.889,.888,1),(.626,.917,1.064,.94),(.698,.937,1.034,.8),
      (.717,.939,.951,.76),(.74,.944,1.058,.68),(.81,.962,1.12,.5),(.872,.983,1.051,.22),
      (.914,1.,1,0),(1.048,1.,1,0),(1.251,1.,1,0),(1.529,1.,1,0),(1.725,1.,1,0),
      (1.91,1.,1,0),(2.051,.996,1,0),(2.144,.982,.974,0),(2.24,.951,.861,0),
      (2.367,.898,.721,0),(2.466,.842,.612,0),(2.548,.766,.454,0)]
def shell():
    R=random.Random(3146);g=Mesh();n=len(X);h=len(rows)
    points={}
    def node(side,i,j):
        t=X[i];z,s,d,gap=rows[j]
        # 两面层缝不齐平，北面凹口向画面右侧上扬
        wave=-.136*sin(t*1.017+.297)-.087*t+.059*sin(t*2.06) if side>0 else .148*sin(.972*t-.271)+.054*sin(t*2.85+1.2)
        edge=abs(t)/3.42
        lo,hi=(6,28)if side<0 else(12,26)
        if lo<i<hi and 16<j<22:return
        flat=lo<=i<=hi and 16<=j<=22
        jitter=0 if flat else R.uniform(-1,1)
        x=t*s+.059*gap*sin(t*.85)*(1-edge**2)+.018*jitter
        z+=gap*wave*.715*(1-edge**2)+gap*(.045*sin(4.307*t-.043*j)+.041*sin(1.65*t+.082*j+side))*(1-edge**2)
        if j>22:
            z+=(j-22)/5*(.042*sin(t*1.714+1.341)+.032*cos(t*5.701)+.036*cos(t*3.017)-.166*edge**2+.038*t-.056)
        if j<16:z+=.0036*jitter if j else 0
        if j>=16 and not flat:z+=jitter*.0101
        if flat:x=t
        if i in (0,n-1):
            z=rows[j][0] if j<=22 else rows[j][0]-.031*(j-22)
            x=t*s
        depth=.682 if side<0 else .651
        if not flat:
            depth=depth*d*(1-.063*edge**2-.521*edge**13)+jitter*.047+.026*sin(3*t+j*.463)
            if j<10:depth+=.089*sin(t*2.234+.41*side)
        if j<16:
            # 北面西侧层理向上扬。局部深浅不同，避免等距水平光带。
            p=.52+.43*sin(.96*t+.97*side+(.016*j if side>0 else .143*j))
            depth=depth*(1.-.116*sin(1.846*t+side*.592)*sin(j*.202))
            depth+=.101*(p-.5)*sin(j*.514)
            if side<0 and 1<=j<=14:
                hf=.43+.28*cos(2.1*t+.091*j-.7)+.22*sin(t*3.2-.09*j)
                depth=hf*depth+(1-hf)*(.67-.305*edge**11+.042*cos(4.53*t))
            if side>0 and 1<=j<=14:
                depth-=.075 if j==8 else 0
                depth=.36*depth+.64*(.621-.307*edge**11) if j!=8 else .72*depth+.28*(.6-.291*edge**11)
        points[side,i,j]=(len(g.v),x,z)
        g.v.append(F.pt(x,side*depth,z))
    for side in [-1,1]:
        for i in range(n):
            for j in range(h):node(side,i,j)
        lo,hi=(6,28)if side<0 else (12,26)
        for i in range(n-1):
            for j in range(h-1):
                if lo<=i<hi and 16<=j<22:continue
                c=[points[side,r,s][0]for r,s in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]]
                if side==1:c=c[::-1]
                if R.random()<.42:c=c[1:]+c[:1]
                for tri in [(0,1,2),(0,2,3)]:
                    m='split18' if j in (3,7) and sin(i*.61+j*.7)>.04 else 'shade18' if j in (4,8,11)else R.choices(['rock18','ore18','shade18'],[.85,.092,.058])[0]
                    g.face([c[q]for q in tri],m)
        border=[points[side,i,16]for i in range(lo,hi)]+[points[side,hi,j]for j in range(16,22)]
        border+=[points[side,i,22]for i in range(hi,lo,-1)]+[points[side,lo,j]for j in range(22,16,-1)]
        assert crease(g,F,side,border,SOUTH if side<0 else NORTH)>118
    path=[(i,0)for i in range(n-1)]+[(n-1,j)for j in range(h-1)]+[(i,h-1)for i in range(n-1,0,-1)]+[(0,j)for j in range(h-1,0,-1)]
    middle=[]
    for i,j in path:
        l,r=[g.v[points[s,i,j][0]]for s in [-1,1]]
        v=list((a+b)/2 for a,b in zip(l,r))
        if j==h-1:v[2]+=R.uniform(-.011,.087)
        if j not in (0,h-1):v[0]+=R.uniform(.041,.085)*(-1 if i==0 else 1)
        middle.append(len(g.v));g.v.append(tuple(v))
    for side in [-1,1]:
        for a,b in zip(range(len(path)),[*range(1,len(path)),0]):
            c=[points[(side,*path[b])][0],points[(side,*path[a])][0],middle[a],middle[b]]
            g.face(c if side<0 else c[::-1],R.choice(['ore18','rock18','rock18']))
    return g
def build(u):
    layer='铭石与石座'
    g=shell()
    obj=piece(u,g,layer,'一方双面铭石 · 北至善与南图文信息中心',0,'F041 F042 U25 P21_08 P21_18')
    obj['北面文字']='至善';obj['南面文字']='图文信息中心';obj['槽深估计米']=.0215
    obj['形状']='两面字槽与岩层共用同一闭合网格'
    p=Mesh();f=Frame(0,33.44,7.8)
    # 南缘朝旗台的灰色拼铺在两条同心砖带之间。弧线接原有分缝。
    p.arcb(0,14,12.672,20.718,72.39,107.61,8.027,.018,'stonecold18',41)
    rng=random.Random(1431)
    for i in range(11):
        lo=12.679+.73*i
        for j in range(13):
            a=72.414+2.705*j
            p.arcb(0,14,lo,lo+.719,a,a+2.662,8.041,.011,rng.choice(('stonecold18','stonepad18','stonefar18')),2)
    slab(p,f,0,0,9.45,2.732,.268,'stone15',.089)
    for i in range(15):
        for j in range(4):
            f.box(p,(i-7)*.63,(j-1.5)*.683,.265,.624,.676,.015,['stonecold18','stonefar18','stonepad18','stonepad18'][(i*7+j*2+i*j)%4])
    piece(u,p,layer,'铭石底部灰色方形铺石',.003,'F041 F042')
