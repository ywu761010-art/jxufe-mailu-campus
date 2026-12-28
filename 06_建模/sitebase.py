"""场地基底、路面、体育与开放空间白模。"""
from kit import *
outer=[(-356,-372),(-372,-354),(-301,851),(-283,867),(382,770),(403,757),(375,674),(300,-430),(284,-440)]
def clip(p,axis,at,sgn):
    out=[]
    for a,b in zip(p,p[1:]+p[:1]):
        la=sgn*(a[axis]-at);lb=sgn*(b[axis]-at)
        if la>=0:out.append(a)
        if la*lb<0:
            out.append(interp(a,b,la/(la-lb)))
    return out
def surface(g,p,z,m,step=20,side=None):
    if area(p)<0:p=p[::-1]
    l,b,r,t=bbox(p)
    # 先三角剖分，切出的路口和转角得以保持；坡道区分段插值。
    def grid(s,t,keys):
        return [s]+sorted(set(u for u in keys if s+.001<u<t-.001))+[t]
    xp=grid(l,r,[-304,-280,-172,-58,-18,-4,0,4,18,58,167,177,281,303,304]+[x for x in range(-170,171,step) if abs(x)>58]) if b<344 and t>-320 else [l,r]
    yp=grid(b,t,[-320,-264,-196,-245,-119,-114,-99,-92,-88,205,251,260,266,270,301,330,344]+list(range(-268,-90,min(step,5)))+list(range(252,270,5)))
    if STAGE>=14 and b<340 and t>265:
        import grade14
        xp,yp=grade14.knots(xp,yp,grid,l,b,r,t)
        if STAGE>=20:xp=grid(l,r,xp+[149.6,156.72,158.145,279.,280.,281.,282.,283.,284.,285.,286.,287.])
    basin=STAGE>=17 and m=='grass' and l<-250 and b<-264 and r>250 and t>300
    if basin:xp=grid(l,r,xp+[-24.55,-20.07,20.07,24.55])
    if basin and STAGE>=19:
        from water19 import ZONE,notch
        wx,wy,ex,ny=ZONE
        xp=grid(l,r,xp+[wx,ex]);yp=grid(b,t,yp+[wy,ny])
        notch(g)
    a=[Vector((x,y,0)) for x,y in p]
    for ids in tessellate_polygon([a]):
        tri=[p[i] for i in ids]
        if area(tri)<0:tri.reverse()
        for xl,xr in zip(xp,xp[1:]):
            v=clip(clip(tri,0,xl,1),0,xr,-1)
            if len(v)<3:continue
            for yb,yt in zip(yp,yp[1:]):
                pp=clip(clip(v,1,yb,1),1,yt,-1)
                if len(pp)<3 or abs(area(pp))<1e-7:continue
                # 在独立混凝土池墙内留空。各段池底另建，避免草坡穿进凹池。
                if basin and -264<=yb and yt<=-196 and 20.07<=abs((xl+xr)/2)<=24.55:continue
                if basin and STAGE>=19 and wx<=xl and xr<=ex and wy<=yb and yt<=ny:continue
                g.plane([(x,y,height(x,y)+z) for x,y in pp],m)
    if side:
        ps=spans(p+[p[0]],3.5)
        for (x,y),(u,v) in zip(ps,ps[1:]):
            g.quad((x,y,height(x,y)+z),(x,y,side[1]),(u,v,side[1]),(u,v,height(u,v)+z),side[0])
def grounds():
    g=Mesh();surface(g,outer,-1.25,'paper' if WHITE else 'distant',12,('clayedge' if WHITE else 'warm',-8))
    g.plane([(x,y,-8) for x,y in outer],'stone')
    g.finish('Z0 · 城市道路底板',group('Z0','01 地表'))
    for k,p in [('南区',SOUTH),('北区',NORTH)]:
        g=Mesh();surface(g,p,0,'claybase' if WHITE else 'grass',12,('clayedge' if WHITE else 'earth',-1.37))
        g.finish('Z0 · '+k+'场地',group('Z0','01 地表'),prop={'几何来源':'© OpenStreetMap contributors · ODbL','高程':'由踏步推定，非实测'})
        g=Mesh();g.stripe(spans(p+p[:1],3),.54,.098,'clayedge' if WHITE else 'stone',.24,True);g.finish('Z0 · '+k+'范围线',group('Z0','02 范围'))
    for name,p in lakes.items():
        if STAGE>=19 and name=='西湖':continue
        g=Mesh();g.stripe(p+p[:1],1.7,4.99,'clayedge' if WHITE else 'stone',.32)
        g.prism(p,4.71,.202,'claypool' if WHITE else 'water')
        g.finish(('S2' if name=='西湖' else 'S3')+' · '+name,group('S2' if name=='西湖' else 'S3','03 水景'),prop={'水岸':'OSM 轮廓按校图稍作光顺，水位示意'})
def paths():
    for i,(name,(p,w,k,ident)) in enumerate(roads.items()):
        if STAGE>=16 and name in ('三教南路','三教南园东口'):
            import garden16
            p=garden16.line(name,p)
        if STAGE>=15 and name=='北宿舍中路':
            import redway15
            p=redway15.road(p)
        if STAGE>=19 and name in ('西湖路','西湖步道'):
            import way19
            p=way19.path(name,p)
        if STAGE>=20 and name in ('南区东缘步径','田径场北侧接驳'):
            import way20
            p=way20.EAST if name=='南区东缘步径' else way20.NORTH
        g=Mesh();a=spans(p,2.5)
        z={'city':.015,'path':.081,'campus':.126}[k]+(i%10)*.0026
        if STAGE>=9 and name=='南北区过街轴线':
            # 菊圃路车行面上已有独立斑马线。旧走道会盖住道路，将路基收到路面之下。
            z=-.052
        m=('claypath' if k=='path' else 'clayroad') if WHITE else ('walk' if k=='path' else 'asphalt')
        if STAGE>=9:
            if name=='北区南大道':a=[(2,425.61)]+[q for q in a if q[1]>425.62]
            if name=='北区北大道':a=[q for q in a if q[1]<782.53]+[(23.87,782.55)]
        if k!='path':
            g.stripe(a,w+(3.8 if k=='city' else 2.75),z-.029,'claypath' if WHITE else 'walk',1.6 if k=='city' else .24,True)
        g.stripe(a,w,z,m,.25,True)
        label='01 周边道路' if k=='city' else '02 校内道路' if k=='campus' else '03 步行'
        g.finish('R'+str(i+1).zfill(2)+' · '+name,group('R0',label),prop={'宽度_估计m':float(w),'依据':ident,'类别':k})
def whitefields():
    g=Mesh()
    for key,x,y,w,d,a,n,m in sports:
        z=height(x,y)
        g.box(x,y,z+.04,w,d,.12,'clayfield',a)
        for i in range(n):
            for j in range(m):
                p,q=off(x,y,a,(i+.5-n/2)*w/n,(j+.5-m/2)*d/m)
                t=rect(p,q,w/n-2.4,d/m-3.2,a);g.stripe(t+t[:1],.38,z+.174,'clay')
    x,y=track;z=height(x,y);g.prism(capsule(x,y,46.3),z,.14,'claytrack')
    g.prism(capsule(x,y,36.5),z+.02,.15,'clayfield')
    x,y,w,d=field;g.box(x,y,z,w,d,.12,'clayfield')
    g.finish('体量 · 足球场、网球场、篮球场与田径场',group('S4','02 运动场'))
def whiteopen():
    g=Mesh()
    g.cylinder(0,14,7.82,46,.18,'clayplaza',96)
    g.arcb(0,14,20,21,0,360,8.01,.07,'clay',110)
    g.cylinder(0,14,8.02,5.5,.55,'clay',32)
    g.cylinder(0,14,8.57,.15,16,'clay',12)
    g.arcb(0,14,46,77,252,288,7.88,.15,'clayplaza')
    surface(g,rect(0,-94,19,42),.25,'clayplaza',3)
    g.box(0,-151,4.82,54,74,.21,'clayplaza')
    g.box(0,-187,4.82,323,9,.2,'clayplaza')
    surface(g,rect(0,-230,51,68),.23,'clayplaza',3)
    g.arcb(0,-405,62,102,28,152,.05,.185,'clayplaza')
    g.box(0,-352,.04,32,2.55,3.2,'clay')
    g.box(-5,299,5.63,59,50,.14,'clayplaza')
    g.cylinder(3,629,5.57,31,.26,'clayplaza',72);g.cylinder(3,629,5.83,17,.38,'clay',54)
    g.box(13,721,5.6,46,113,.17,'clayplaza',-8.8)
    g.cylinder(-58,742,5.58,24,.18,'clayplaza',44)
    g.finish('体量 · 中轴与广场',group('S1','02 广场草模'))
def base():
    grounds();paths()
    if WHITE:whitefields();whiteopen()

