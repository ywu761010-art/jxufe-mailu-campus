"""二栋至三教的实拍小园。以同组的枝叶网格做不同株，近景分别留出泥土和冠下空隙。"""
from fieldtools15 import *
from mathutils import Vector
from garden16 import U,V
palette.update(dict(
    turfLow24='3f4428',vergeDark24='383932',dormGround24='736749',openTurf24='75663e',thatch24='554e39',topsoil24='493d30',twig24='86724d',soil24='695b46',rust24='764746',mulch24='514634',sedge24='676835',verge24='74713e',bent24='898469',
    ash24='4c5534',sprig24='314e36',sprigD24='243929',sprigB24='415a38',sprigC24='53633f',
    green24='3a452a',greenB24='405338',greenC24='48572c',greenD24='2f3d22',
    wine24='432e36',wineB24='4b3138',wineC24='5f3a41',wineD24='35232b',
    shoot24='87373e',shootB24='863739',shootC24='a74951',shootD24='78333a',
    bark24='44372d',bud24='96824b',limb24='5d5343',winter24='685e48',
    gardenA24='757374',gardenB24='706e6e',gardenC24='757370',gardenD24='666361',gardenE24='6f6c6b',
    gardenBrick24='7b5051',gardenAsh24='784b4b',gardenRed24='774747',gardenGrey24='83858a',
    gardenIron24='45433e',gardenPale24='b1afa4',gardenGold24='d4d2bd'
))
series={k:[k+s+'24' for s in ('','B','C','D')] for k in ('sprig','green','wine','shoot')}
cache={}
def tooth(g,p,t,w,c,r):
    # Shallow central leaf ridge. Two triangles on each side allow the edge to turn.
    side=t.cross(Vector((0,0,1)))
    if side.length<1e-6:side=Vector((1,0,0))
    side=side.normalized();rise=side.cross(t).normalized()
    side=side*w+rise*(r.uniform(-.32,.32)*w)
    tip=p+t+rise*(w*.11)
    mid=p+t*.48+rise*(w*.32)
    i=len(g.v)
    g.v.extend(tuple(v)for v in [p,p+t*.35+side*.86,p+t*.64+side,tip,p+t*.65-side,p+t*.39-side,mid])
    for j in range(6):
        g.face((i+j,i+(j+1)%6,i+6),c)
def crown(kind,style,seed):
    k=(kind,style,seed)
    if k in cache:return cache[k]
    r=random.Random(seed);g=Mesh()
    # Use an upright superellipsoid with unequal upper and lower radii; large end shrubs
    # have more visible shoots per square metre than the repeated low hedge along the lane.
    trim=kind=='篱';high=kind=='像侧';cand=series[style]
    top,low=(.925,.138) if high else ((.895,.12) if trim else (.92,.229))
    end=((.29 if trim else .98)if not high else .774)
    def shell(phi,v):
        a=cos(phi);b=sin(phi);s=(1-abs(v)**(4.7 if trim else 3.1))**(.16 if trim else .28)
        s*=1+.05*v
        rho=(abs(a)**(2/end)+abs(b)**(2/end))**(-end/2)
        return Vector((a*rho*s,b*rho*s,low+(top-low)*(.5*v+.5)))
    g.cylinder(0,0,-.016,.044,.44,'bark24',10,.032)
    for i in range(5):
        a=i*2.399
        g.rod((0,0,.08+(.014*i)),(.531*cos(a),.513*sin(a),.386),.021,'limb24',6,.01)
    n=36 if high else 26
    m=17 if high else 11
    for j in range(m+1):
        v=-.993+1.986*j/m
        ix=len(g.v)
        for i in range(n):
            a=tau*(i+r.uniform(-.15,.15))/n
            p=shell(a,v)
            jitter=r.uniform(.967,1.019);p.x*=jitter;p.y*=jitter;p.z+=r.uniform(-.012,.012)
            g.v.append(tuple(p))
        if not j:g.face(range(ix+n-1,ix-1,-1),cand[3])
        else:
            for i in range(n):
                a=ix+i;b=ix+(i+1)%n
                g.face([a-n,b-n,b,a],r.choice((cand[3],cand[0],cand[0],cand[1])))
    g.face(range(ix,ix+n),cand[0])
    for i in range(116 if high else 56):
        a=i*2.398+r.uniform(-.24,.23);v=r.uniform(-.83,.999)
        p=shell(a,v)
        g.ball(p.x*.943,p.y*.935,p.z,.124,.116,.055,r.choice(cand),6,4,noise=.2,R=r,smooth=False)
    # Sample by azimuth, converting the polar ray to a point on the superellipse.
    # With direct powers of sin/cos the leaves accumulated at the four corners.
    for i in range(4180 if high else (1172 if trim else 1672)):
        a=tau*r.random();t=r.random()
        s=1 if t<(.268 if high else .36) else (-1 if t<(.25 if high else .38) else 0)
        v=(r.uniform(.947,1)*s if s else r.uniform(-.985,.993))
        p=shell(a,v)
        if s:
            q=sqrt(r.random())*.895
            p=shell(a,.0)
            p.x*=q;p.y*=q
            p.z=(top if s>0 else low)+r.uniform(-.029,.023)
        new=high and p.z>.795 and r.random()<min(.63,(p.z-.789)*4.125)
        tilt=.53 if high else (.967 if trim else .65)
        if new:
            length=r.uniform(.047,.098);dz=r.uniform(.017,.081)*tilt
        elif s>0:
            length=r.uniform(.052,.118);dz=r.uniform(.031,.081)*tilt
        else:
            length=r.uniform(.068,.133);dz=r.uniform(-.131,.038)*tilt
        mode=a+r.uniform(-1.285,1.285)
        r0=r.uniform(-.011,.039)
        pos=p+Vector((r0*cos(a),r0*sin(a),0))
        tooth(g,pos,Vector((length*cos(mode),length*sin(mode),dz)),r.uniform(.019,.044)if high else r.uniform(.016,.038),
              r.choice(series['shoot'] if new else cand),r)
    mesh=buildmesh('南园 · '+kind+'树冠 '+style+' '+str(seed),g.v,g.f,g.mi,list(g.keys),g.sm)
    cache[k]=mesh
    return mesh
def clump(u,f,kind,style,x,y,z,width,depth,h,seed,tag):
    rng=random.Random(seed);a=(rng.randrange(0,4)*90+rng.uniform(-12,12))if kind=='球'else (seed%2)*180
    node=place(u,f.sub(x,y,z,a),crown(kind,style,(seed%2 if kind!='球'else 0)+61),
         '02 绿化' if kind=='像侧' else '03 绿地',kind+' · '+tag,
         'F137 F138 U22' if kind=='像侧' else 'F132 F134 F135 F136 F138','灌木修剪轮廓、株数、红叶和冠高按照片估绘。')
    node.scale=(width/2,depth/2,h)
    return node
def at_base(u,f):
    # Opening in front of the inscription and a patch of winter ground in F137.
    b=Mesh();rng=random.Random(7113)
    for sign in [-1,1]:
        for j,(x,y,w,d,h) in enumerate(((1.633,-.19,1.935,2.08,2.055),(3.204,-.071,1.81,1.993,2.027),(4.187,-.045,1.468,1.607,1.921))):
            clump(u,f,'像侧','sprig',x*sign,y,.018,w,d,h,rng.randrange(91),'题座两侧 '+str(sign)+' / '+str(j+1))
    # A continuous strip under the hedge. Its long edge sits inside the kerb, with
    # interpolated material changes rather than disjoint patches floating over turf.
    m,n=54,19
    for j in range(n+1):
        for i in range(m+1):
            x=-6.12+12.24*i/m
            y0=-3.85-.0265*x
            y=y0+(1.422-y0)*j/n
            if 0<i<m and 0<j<n:x+=rng.uniform(-.061,.061);y+=rng.uniform(-.061,.061)
            z=.019+rng.uniform(-.002,.002)
            b.v.append(f.pt(x,y,z))
            if i*j:
                k=len(b.v)-1
                c='thatch24' if y<-.965+.154*sin(x*4)else 'topsoil24'
                b.face((k-m-2,k-m-1,k,k-1),c)
    for k in range(3914):
        x=rng.uniform(-6.06,6.06);y=rng.uniform(-3.785-.0265*x,-.653)
        if -.997<x<.997 and y>-.863:continue
        tuft=rng.choice(('bent24','verge24','sedge24','ash24','soil24','bud24'))
        h0=rng.uniform(.011,.046)
        for j in range(4):
            a=tau*rng.random();w=rng.uniform(.0018,.0062)
            dx=rng.uniform(.01,.047)*cos(a);dy=rng.uniform(.013,.046)*sin(a)
            h=.02+h0*rng.uniform(.72,1.25)
            b.plane([f.pt(x-w*sin(a),y+w*cos(a),.017),f.pt(x+w*sin(a),y-w*cos(a),.017),
                     f.pt(x+dx,y+dy,h)],tuft)
    for j in range(641):
        x=rng.uniform(-5.98,5.98);y=rng.uniform(-3.728-.0265*x,-.764)
        a=tau*rng.random();length=rng.uniform(.021,.113)
        tooth(b,Vector(f.pt(x,y,.023)),Vector((cos(a)*length,sin(a)*length,.0039)),
              length*.24,rng.choice(('soil24','ash24','limb24','sedge24','twig24')),rng)
    piece(u,b,'02 绿化','底座前露土、冬草与碎叶',0,'F137','当次草地有枯黄、土色和落叶，草色与修剪状况按季节近似。')

def fixtures(t,f,x,y,height):
    # F136 The lamp sits in the low hedge and has an open dark frame around a shallow diffuser.
    f.cyl(t,x,y,.044,.094,.412,'gardenIron24',12,.08)
    f.cyl(t,x,y,.45,.067,height-.786,'ink15',14,.046)
    f.cyl(t,x,y,height-.35,.05,.077,'gardenIron24',16,.067)
    f.cyl(t,x,y,height-.286,.064,.262,'gardenGold24',20,.248)
    f.cyl(t,x,y,height-.033,.294,.042,'ink15',24,.298)
    f.cyl(t,x,y,height+.009,.298,.036,'gardenIron24',24,.072)
    # F136: sleeve at hedge height with two rings.
    f.cyl(t,x,y,.976,.081,.083,'ink15',16,.071)
    f.cyl(t,x,y,1.047,.091,.021,'gardenIron24',18,.074)
    f.cyl(t,x,y,1.089,.076,.018,'ink15',18)
    for i in range(4):
        s=pi*.22+i*pi*.5
        def p(l,z):return x+cos(s)*l,y+sin(s)*l,height+z
        f.rod(t,p(.046,-.406),p(.139,-.328),.014,'ink15',7)
        f.rod(t,p(.139,-.328),p(.231,-.209),.016,'ink15',7)
        f.rod(t,p(.231,-.209),p(.291,-.017),.014,'ink15',7)
        f.rod(t,p(.291,-.017),p(.25,.043),.013,'ink15',7)
def lower_planting(u,f):
    g=Mesh();rng=random.Random(1380)
    # Thin warm turf on the narrow verge and the plots. Keep the grey spur,
    # the lip of the brick walk and both ends of the middle path uncovered.
    for x0,x1 in ((40.1,69.43),(79.14,136.1)):
        f.quad(g,[(x,y,.018)for x,y in [(x0,39.941),(x1,39.941),
                    (x1,44.891-.0055*(x1-41.79)),(x0,44.891-.0055*(x0-41.79))]],'dormGround24')
    for x0,x1 in ((44.119,83.777),(87.739,133.124)):
        f.quad(g,[(x,y,.012)for x,y in [(x0,49.52),(x1,49.229),
                   (x1,66.312),(x0,66.114)]],'openTurf24')
    for x in [43,48,53,58,62,67.477,82,87,92.4,97.66,103.3,108.2,113.8,119.1,124.4,129.6,134.5]:
        a=int(x*5)
        clump(u,f,'球','wine' if a%8==0 else 'sprig',x,42.297,.028,
              1.886+.24*sin(x),1.818,1.558+sin(.47*x)*.19,a,'宿舍外沿')
        # Lower white trunks and separate tree crowns behind the shrubs.
        h=2.387+rng.uniform(-.22,.31)
        f.cyl(g,x-.3,39.694,.035,.093,1.476,'bark24',11,.058)
        f.cyl(g,x-.3,39.694,.035,.096,.782,'lime15',11,.084)
        clump(u,f,'球','sprig',x-.3,39.69,h-1.401,2.3+.216*cos(a),2.034,2.396,a+137,'楼边小树')
        for i in range(7):
            a0=i*2.398+x
            tx=x-.3+.757*cos(a0);ty=39.694+.72*sin(a0)
            tz=h-.633+rng.uniform(-.132,.276)+i*.077
            f.rod(g,(x-.3,39.694,1.114),(tx,ty,tz-.211),.026,'limb24',6,.013)
            g.ball(*f.pt(tx,ty,tz),.367,.344,.49,series['sprig'][i%4],9,6,noise=.169,R=rng,smooth=False)
    fixtures(g,f,100.525,50.003,3.74)
    for x in (46.124,60.16,74.37,112.55,130.674):
        fixtures(g,f,x,50.418,3.74)
    for x in (50.446,67.367,96.618,114.093,129.453):
        fixtures(g,f,x,65.347,3.72)
    # Cut back at the corner rather than running a box through the curved curb.
    for l,r in [(45.4,56.4),(56.58,66.897),(67.051,81.39),(90.16,98.897),(99.1,112.463),(113,124.71),(124.837,131.627)]:
        for side in (0,1):
            b=r if side or l<120 else r-1.27
            y=50.748 if not side else 64.61
            style='wine' if (l<84)^bool(side) else 'green'
            if not side and l>98:style='wine'
            if not side and 89<l<98:continue
            n=round((b-l)/2.11);dx=(b-l)/n
            for j in range(n):
                x=l+(j+.5)*dx
                shoulder=not side and l>98
                clump(u,f,'篱',style,x,y+.089*shoulder,.027,dx*1.057,2.10+.21*shoulder,rng.uniform(.738,.846)+.256*shoulder,
                      j+round(l)+side,'长边 '+str(round(x,2)))
    for i in range(10):
        clump(u,f,'篱','wine',110.03+i*2.06,52.016,.013,2.24,1.093,1.071+.05*sin(i*.74),31+i,'靠二栋内侧')
    for i in range(2):
        clump(u,f,'篱','green',130.15,50.01+.79*i,.012,1.943,.863,.504,i+9,'内弯短边')
    for x,y,w,h in [(49,56.27,2.85,2.08),(60,60.02,2.58,1.94),(104,60.531,2.65,2.22),
                  (116,60.45,2.67,2.09),(122.911,60.57,2.59,2.16),(77.91,56.293,2.75,2.01),
                  (130.088,51.25,2.147,1.532)]:
        clump(u,f,'球','sprig',x,y,.046,w,w*.912,h,round(x),'草地内')
    for x,y in ((72.692,54.71),(111.455,55.029),(123.54,55.209)):
        f.cyl(g,x,y,0,.219,.601,'trunk15',10,.194)
        for i in range(27):
            a=i*2.392;l=1.351-i/29*.53
            for j in range(6):
                t0=j/6;t1=(j+1)/6
                def leaf(t,s):
                    sw=sin(t*pi)*.068*s
                    return (x+l*t*cos(a)+sw*sin(a),y+l*t*sin(a)-sw*cos(a),.549+sin(t*2.24)*(.52+i*.028))
                f.quad(g,[leaf(t0,-1),leaf(t1,-1),leaf(t1,1),leaf(t0,1)],'holly15'if j<3 else 'green24')
    piece(u,g,'02 边石与照明','四肋锥灯、白树脚与低枝',0,'F132 F134 F135 F136 F138','灯杆沿篱布置。株数、灯距、树种和灯罩背面估放。')

def arc24(n=14):
    # A quadratic fillet tangent to the two inside curb centre lines.
    x,y=135.127,46.77
    a=atan2(46.77-47.284,135.127-41.79)
    b=atan2(68.778-46.77,135.71-135.127)
    A=Vector((x-cos(a)*4.42-sin(a)*2.383,y-sin(a)*4.42+cos(a)*2.383))
    B=Vector((x+cos(b)*4.42-sin(b)*2.383,y+sin(b)*4.42+cos(b)*2.383))
    v=Vector((cos(a),sin(a)));w=Vector((cos(b),sin(b)))
    C=A+v*((B-A).cross(w)/v.cross(w))
    return A,B,C,[(1-t)**2*A+2*(1-t)*t*C+t*t*B for t in (i/n for i in range(n+1))]
def forecourt_pavers(g,f,length,width,h):
    """F137 / F138. Align the long face of each sett with the transverse curb.
    In the 1080-wide reference the double cross stripe starts just right of the name.
    The repeated centres farther afield, row count and staining are estimates.
    """
    r=random.Random(7324)
    slab(g,f,length*.5,0,length,width,h-.011,'vergeDark24',.159)
    pitch=.326
    rows=36
    cross=11.196
    edge=width/2
    for j in range(rows):
        v0=edge-width*j/rows
        v1=v0-width/rows
        def tile(s,t,red):
            s=max(0.,s);t=min(length,t)
            if t-s<.032:return
            m=s+r.uniform(.003,.009);n=t-r.uniform(.003,.009)
            a=v1+r.uniform(.002,.006);b=v0-r.uniform(.002,.006)
            z=h+r.uniform(-.002,.002)
            color=r.choice(('gardenBrick24','gardenAsh24','gardenRed24')if red else
                       ('gardenA24','gardenB24','gardenC24','gardenD24','gardenE24'))
            g.prism([f.xy(m,a),f.xy(n,a),f.xy(n,b),f.xy(m,b)],f.z+h-.009,z-h+.009,color)
        for q in range(-3,3):
            x=cross+16*pitch*q
            if x>length or x+16*pitch<0:continue
            for step in range(2):
                # The red return runs at right angles to the long faces.
                tile(x+step*pitch/2,x+(step+1)*pitch/2,True)
            start=x+pitch;end=x+16*pitch
            for i in range(15+j%2):
                a=start+pitch*(i-.5*(j%2))
                tile(max(start,a),min(end,a+pitch),j in (0,1,34,35)or (13<=j<23 and 5<=i<9))
    # Moss and verge growth close to the pedestal. Low and discontinuous, no
    # built-in lettering, photographs or textures are required.
    for k in range(1663):
        x=cross+r.uniform(-2.56,2.756)
        j=r.choice([0,0,0,1,2,3,4,5,6,7,8,9,10,12])
        v=edge-j*width/rows+r.uniform(-.007,.006)
        if j and (cos(x*3.4+j)+sin(x*4.83-j*.11))<-.11:continue
        col=r.choice(('turfLow24','vergeDark24','sedge24','bark24','limb24'))
        u=r.uniform(.009,.046);w=r.uniform(.003,.012)
        z=h+r.uniform(.0003,.0036)
        f.quad(g,[(x-u,v-w,z),(x+u,v-w*.39,z),(x+u*.6,v+w,z+.0013),(x-u*.92,v+w*.73,z)],col)
        if j in [0,1] and k%3==0:
            for i in range(4):
                dx=r.uniform(-.048,.047)
                f.quad(g,[(x-w,v,z),(x+w,v,z),(x+dx,v+r.uniform(-.04,.025),z+r.uniform(.023,.091))],col)

def junctions():
    """Tangencies of the central walk to both long borders, in local garden metres."""
    local=Frame(2.022,541.3,5.55,-9.888)
    def inv(x,y):
        a=radians(local.a);x-=local.x;y-=local.y
        return Vector((x*cos(a)+y*sin(a),-x*sin(a)+y*cos(a)))
    origin=inv(94.228,572.988)
    thru=(inv(98.809,594.079)-origin).normalized()
    right=Vector((thru.y,-thru.x))
    out={}
    for i,a,b,s in [(2,(41.79,47.284),(135.127,46.77),1),(4,(41.77,68.469),(135.71,68.778),-1)]:
        u=(Vector(b)-Vector(a)).normalized()
        edge=Vector(a)+s*2.383*Vector((-u.y,u.x))
        for t in (-1,1):
            side=origin+t*1.866*right
            k=(side-edge).cross(thru)/u.cross(thru)
            p=edge+k*u
            q=(p-side).dot(thru)
            a1=p+.768*t*u
            b1=p+.768*s*thru
            path=[(1-m)**2*a1+2*(1-m)*m*p+m*m*b1 for m in [j/9 for j in range(10)]]
            out[i,t]=(k+t*.768,q+s*.768,path,p-s*.093*thru-t*.093*u)
    return out

def central(g,t,f):
    # F134 and F138 show the edging family, but not these four corners in full.
    for k,(start,end,path,corner) in junctions().items():
        ring=[corner]+path
        g.prism([f.xy(*p)for p in ring],f.z+.011,.1685,'gardenRed24')
        for p,q in zip(path,path[1:]):
            f.beam(t,(*p,.147),(*q,.147),.132,.212,'gardenGrey24')

def through(g,x):
    cuts=junctions()
    for t in [-1,1]:
        l=cuts[2,t][1];r=cuts[4,t][1]
        assert 2<l<4<r<20
        for j in range(16):
            dx=(r-l)/16
            x.box(g,l+(j+.5)*dx,-t*1.866,.042,dx-.011,.132,.211,'gardenGrey24')

def bend(u,f):
    g=Mesh();t=Mesh();a,b,c,curve=arc24()
    # Close the small triangular margin inside the old squared corner with a continuous red band.
    outer=c+Vector((.376,-.376))
    rim=[outer]+list(reversed(curve))+[a-Vector((0,.39))]
    rim.insert(1,b+Vector((.38,0)))
    v=[f.xy(*p) for p in rim]
    g.prism(v,f.z+.012,.17,'gardenA24')
    dirs=[]
    for i,p in enumerate(curve):
        d=(curve[min(i+1,len(curve)-1)]-curve[max(0,i-1)]).normalized()
        dirs.append(Vector((d.y,-d.x)))
    for i,(p,q)in enumerate(zip(curve,curve[1:])):
        mid=(p+q)*.5
        lo=p.lerp(q,.008);hi=p.lerp(q,.992)
        f.beam(t,(*lo,.147),(*hi,.147),.134,.212,'gardenGrey24')
        for j in range(2):
            d=.069+.153*j
            g.prism([f.xy(*(a+b*c0))for a,b,c0 in [(lo,dirs[i],d),(lo,dirs[i],d+.146),
                (hi,dirs[i+1],d+.146),(hi,dirs[i+1],d)]],f.z+.181,.009,'gardenRed24'if (i+j)%3 else 'gardenBrick24')
    piece(u,g,'01 南园步道','东端弧口与红砖双边',0,'F138 U22','仅近二栋侧有圆弧照片，半径和排砖依据旧路幅内插。')
    piece(u,t,'02 边石与照明','近二栋的弧形侧石',0,'F138 U22','弧形边石分段数与半径估计。')

def plan():
    # The road inventory already contains the U22 correction. Do not restore the old spur.
    for k,ids,title,view,claim,bound in [
       ('R44','I01 M01 F127 F128 F129 F130 F131 F132 F133 F134 U21','北区东西路','D42 D40 D41 D38 D33 D34 D35 D36 D37 D49',
        '维持一三栋车道及一二栋之间的灰石通路。按一栋小门和楼后草坪交角收窄东北角石路，短踏步前留铺地，补井圈和路缘',
        '圆井位置和数量按照片估计，车位、石板接缝及楼后出入宽度未量。停车分向以现场口述为准'),
       ('R60','F134 F136 F137 F138 L24 L25 U21 U22 I01 OSM','老子像与三教南园中径','B55 B56 B57 B59 B60 D44 D45 D46 D47 D48',
        '东端横路内侧，老子像正面朝路。交领、袖口、举指与所托经卷、襟带与须髯按正面重做。左右冠缘收圆，旧座和中径留空',
        '位置关系由使用者指认。经卷据学院报道辨识，卷口与厚度未量。“三教南园”是项目用名，非校方核定园名。石饰与背面、举指角度、树冠高度、地被和退距按照片估计。题名下的细字未辨，不补写'),
       ('R46','F132 F133 F134 F135 F136 F138 U21 U22 I01 OSM','三教南路','B58 B59 B55 B57 B60 D42 D43 D44 D46 D48',
        '灰红砖止于短边，西端以浅色铺装接环岛。二栋侧靠像转角增加弧形侧石，沿楼分离白树脚、灌木与灰石通道。保留中径',
        '按照片近似估计弧半径、红砖方框间距、横路的湿痕与砖缝草、灯位及红绿篱。环岛端仍按路缘线估放，路宽未实测')]:
        unit=stage.newgroups[k];unit.label=title;unit.sources=ids
        note=stage.items[k]
        note.update(ver=24,src=ids,obs=claim,est=bound,cams=view,grade='使用者校订位置、现场正侧面与沿路照片')


def finish(sc):
    # World-space colour and relief only. No bitmap or photo enters the file.
    for key,m in materials.items():
        if not key.endswith('24'):continue
        grass=key in ('dormGround24','openTurf24','thatch24','topsoil24')
        brick=key.startswith('garden') and key not in ('gardenIron24','gardenPale24','gardenGold24')
        stone=key in ('groove24','old24','light24','lint24','rock24','pale24','plinth24','plinthSide24','plinthRim24')
        if not (brick or grass or stone):continue
        tree=m.node_tree;nodes=tree.nodes;link=tree.links.new
        surf=nodes.get('Principled BSDF')
        surf.inputs['Roughness'].default_value=.372 if key.startswith('plinth')else (.735 if stone else .923)
        def node(id,x,y,caption):
            a=nodes.new('ShaderNode'+id);a.location=(x,y);a.label=caption
            return a
        pos=node('NewGeometry',-1180,90,'米制坐标').outputs['Position']
        def noise(size,detail,yy):
            a=node('TexNoise',-962,yy,'自然色差')
            a.inputs['Scale'].default_value=size
            a.inputs['Detail'].default_value=detail
            a.inputs['Roughness'].default_value=.746
            link(pos,a.inputs['Vector'])
            return a.outputs['Fac']
        grain=noise(81 if stone else 47,2.7,-205)
        mass=noise(2.12 if grass else (16.36 if stone else 5.55),3.9,138)
        mix=node('MixRGB',-696,122,'大面与小颗粒')
        mix.inputs[0].default_value=.52 if grass else .687
        link(mass,mix.inputs[1]);link(grain,mix.inputs[2])
        a=node('ValToRGB',-454,210,'风化和材质')
        ramp=a.color_ramp
        ramp.interpolation='EASE'
        if grass:
            tints=['29241d','332f21','625543','425027','778156'] if key=='thatch24' else ['261f1c','352b23','524637','544933','676540']
            if key=='dormGround24':tints=['353327','4d412f','615a42','636439','7a7a4c']
            if key=='openTurf24':tints=['4b412c','56512f','675d3b','6f7347','908e65']
            cols=[rgbhex(c)for c in tints]
        else:
            amounts=(.487,.763,1.,1.233,1.61) if stone else (.274,.552,.8,.962,1.107)
            cols=[tuple(min(1,x*f)for x in m.diffuse_color[:3])+(1.,) for f in amounts]
        for j,(v,c)in enumerate(zip([.298,.432,.498,.561,.686],cols)):
            el=ramp.elements[0 if not j else -1]if j in (0,4)else ramp.elements.new(v)
            el.position=v;el.color=c
        link(mix.outputs[0],a.inputs[0]);link(a.outputs[0],surf.inputs['Base Color'])
        bump=node('Bump',-245,-153,'石面颗粒或泥土')
        bump.inputs['Strength'].default_value=.26 if stone else .357
        bump.inputs['Distance'].default_value=.0038 if stone else (.012 if brick else .024)
        link(grain,bump.inputs['Height']);link(bump.outputs['Normal'],surf.inputs['Normal'])
