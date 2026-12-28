"""麦庐园实景补拍阶段的立面与室外构件。单位为米。"""
from modules import *
import study10 as stage
from study10 import collection,declare,piece
palette.update(dict(
 sand15='c8b4a0',grey15='8a8a84',slate15='54565a',pearl15='e2ded4',cool15='c6cacf',
 soot15='333637',page15='f1ecde',ink15='22282c',tile15='909395',step15='aba69c',
 line15='d9d7cf',blue15='406689',brick15='9f5749',iron15='343737',flag15='af2338',ruby15='761d24',
 white15='f0efea',glass15='38474c',sky15='5b727e',glassB15='264569',steel15='879292',
 paving15='9a9994',rust15='935449',paver15='817f7b',turq15='7e9e7d',stone15='6b6864',
 trunk15='594439',bark15='795e4d',branch15='57443e',lime15='e9eae4',
 ball15='4f6c37',olive15='86934c',holly15='37583d',wine15='773d44',bud15='747d36',
 asphalt15='636567',shade15='777978',dust15='a9a695',red15='aa363d',copper15='7b6142',
 carwhite15='dae0e6',cargray15='a5a9ab',carblack15='262a32',carblue15='364557',carred15='963a31',
 autoGlass15='293e46',auto15='34424c',brake15='932129',autoTire15='292b2d',teal15='388270'))
def update(k,n,src,seen,limit,views,grade,home=False,inherit=True):
    u=units[k]
    if k not in stage.items:
        declare(k,src,seen,limit,views,n,grade)
        return u
    v=stage.items[k]
    def merge(*values):return ' '.join(dict.fromkeys(' '.join(values).split()))
    v.update(ver=n,src=merge(src,v['src'] if inherit else ''),obs=seen,est=limit,cams=merge(views,v['cams']),grade=grade)
    if home:v['residence']=True
    u.sources=merge(src,u.sources)
    u.note=f"v{n} {grade}。{seen}。估算或待核包括{limit}。"
    return u
def tag(u,obj,layer,title,src=None,limit=None):
    i=stage.items[u.key]
    props={'编号':u.key,'阶段':'v'+str(i['ver']),'参考':src or i['src'],'分层':layer,'部位':title,
           '估算':limit or i['est'],'形制依据':i['obs']}
    for k,v in props.items():obj[k]=v
    stage.parts[u.key].append((obj.name,layer,props['参考'],props['估算'],len(obj.data.vertices),len(obj.data.polygons)))
    return obj
def letter(u,f,layer,title,text,x,y,z,w,h,col,src=None,lim=None,thick=.018,font='msyhbd.ttc',space=1.08):
    c,p=collection(u,layer)
    obj=glyph(u.key+' │ '+title,text,f.pt(x,y,z),w,h,thick,col,c,p,yaw=f.a,font=font,spacing=space)
    return tag(u,obj,layer,title,src,lim)
def place(u,f,mesh,layer,title,src,limit):
    c,p=collection(u,layer)
    obj=locate(bpy.data.objects.new(u.key+' │ '+title,mesh),c,(f.x,f.y,f.z),p)
    obj.rotation_euler[2]=radians(f.a)
    return tag(u,obj,layer,title,src,limit)
def slab(g,f,x,y,w,d,z,m='paving15',deep=.22):
    f.box(g,x,y,z-deep,w,d,deep,'stone15',m)
def tile(g,f,x,y,w,d,z,nx,ny,material='tile15',joint=.014):
    for i in range(1,nx):
        a=x+w*(i/nx-.5)
        f.box(g,a,y,z-.005,joint,d,.008,material)
    for j in range(1,ny):
        a=y+d*(j/ny-.5)
        f.box(g,x,a,z-.005,w,joint,.008,material)
def running(g,f,x,y,w,d,z,dx=.747,dy=.385,surface=('step15','tile15','dust15'),seed=63,gap=.006):
    """错缝石砖。按实际边界截砖，无重叠顶面。"""
    R=random.Random(seed)
    nx=max(1,round(w/dx));ny=max(1,round(d/dy));dx=w/nx;dy=d/ny
    for j in range(ny):
        b=y-d*.5+dy*j;h=b+dy-gap
        for i in range(nx+j%2):
            a=x-w*.5+dx*(i-.5*(j%2));m=max(x-w*.5,a);p=min(x+w*.5,a+dx-gap)
            f.quad(g,[(m,b,z),(p,b,z),(p,h,z),(m,h,z)],R.choice(surface))
def bush(g,f,x,y,z,w,h,m='holly15',i=3,ratio=.9):
    r=random.Random(611+i)
    f.cyl(g,x,y,z-.04,.07,.31,'trunk15',7,.042)
    g.ball(*f.pt(x,y,z+h*.55),w,w*ratio,h*.48,m,10,7,noise=.132,R=r,smooth=False)
    for j in range(6):
        phi=j*tau/6
        g.ball(*f.pt(x+w*.651*cos(phi),y+w*.641*ratio*sin(phi),z+h*r.uniform(.412,.615)),
               w*.43,w*ratio*.424,h*.355,m if j%3 or m=='wine15'else 'ball15',7,5,noise=.175,R=r,smooth=False)
def hedge(g,f,x,y,z,w,d,h,col='ball15',seed=16):
    f.box(g,x,y,z+.039,w*.981,d*.914,h*.728,col)
    rng=random.Random(seed)
    for j in range(max(2,round(w*d*2.51))):
        dx=x+rng.uniform(-.446,.446)*w;dy=y+rng.uniform(-.452,.452)*d
        g.ball(*f.pt(dx,dy,z+h*.773),rng.uniform(.313,.521),rng.uniform(.318,.531),h*rng.uniform(.217,.317),
               col if j%6 else ('wine15'if col=='wine15'else 'olive15'),7,4,noise=.193,R=rng,smooth=False)
def lamp(g,f,x,y,z=.17,height=3.46):
    f.cyl(g,x,y,z,.105,.29,'iron15',9,.083)
    f.cyl(g,x,y,z+.28,.068,height-.431,'ink15',10,.043)
    for s in (-1,1):
        f.rod(g,(x,y,z+height-.43),(x+s*.182,y,z+height-.023),.016,'soot15',7)
    f.cyl(g,x,y,z+height-.327,.063,.262,'page15',12,.219)
    f.cyl(g,x,y,z+height-.064,.25,.066,'soot15',14,.24)
    f.cyl(g,x,y,z+height,.242,.053,'ink15',14,.083)
cars={};motorbikes={}
def carmesh(n):
    if n in cars:return cars[n]
    # 虚构车身，使用简化反光面，无车牌文字和乘员。
    g=Mesh();body=['carwhite15','cargray15','carblack15','carblue15','carred15','carwhite15'][n%6]
    wagon=n in (0,3);roof=1.628 if wagon else 1.428
    def loft(layers):
        for j,(z,a,b,r,col) in enumerate(layers):
            k=len(g.v)
            g.v.extend([(x,y,z)for x,y in ((-r*.714,a),(r*.714,a),(r*.965,a+.126),(r,a+.547),(r,b-.43),(r*.972,b-.105),(r*.718,b),(-r*.718,b),(-r*.972,b-.105),(-r,b-.43),(-r,a+.547),(-r*.965,a+.126))])
            if not j:g.face(range(k+11,k-1,-1),col)
            else:
                for i in range(12):
                    b=k+i;l=k+(i+1)%12
                    g.face([b-12,l-12,l,b],col)
            if j==len(layers)-1:g.face(range(k,k+12),col)
    loft([(.177,-2.122,2.081,.822,'autoTire15'),(.288,-2.225,2.206,.863,'iron15'),
         (.527,-2.257,2.191,.874,body),(.722,-2.187,2.161,.899,body),(.835,-1.427,1.921,.881,body),(.913,-1.287,1.943,.867,body)])
    end=1.563 if wagon else 1.071
    loft([(.895,-1.331,1.881,.855,'auto15'),(roof-.074,-.586,end,.719,'autoGlass15'),(roof-.017,-.544,end-.051,.713,'iron15'),(roof,-.493,end-.14,.645,body)])
    for s in (-1,1):
        for j,l in [(0,-1.397),(1,1.351)]:
            g.rod((s*.748,l,.323),(s*.93,l,.323),.324,'autoTire15',16)
            g.rod((s*.93,l,.323),(s*.946,l,.323),.217,'grey15',16)
            g.rod((s*.948,l,.323),(s*.951,l,.323),.158,'ink15',14)
            for i in range(6):
                a=i*tau/6
                g.rod((s*.956,l,.323),(s*.956,l+.183*cos(a),.323+.183*sin(a)),.024,'cool15',5,.015)
        g.box(.515*s,-2.205,.556,.337,.091,.114,'white15')
        g.box(.554*s,2.166,.559,.43,.083,.153,'brake15')
        for i,j in [(-1.011,-.27),(.303,.392),(1.664,end-.216)]:
            g.beam((.862*s,i,.891),(.722*s,j,roof-.048),.048,.074,body if i<0 else 'ink15')
        for y in (.122,1.213):g.box(.891*s,y,.79,.048,.154,.04,'steel15')
        g.beam((.859*s,-.66,.966),(1.014*s,-.669,1.044),.067,.066,'auto15')
        g.ball(.998*s,-.667,1.058,.148,.084,.052,body,7,4)
    for i in range(3):g.box(0,-2.248,.415+i*.072,.611,.037,.043,'ink15')
    g.box(0,2.202,.409,.45,.021,.14,'auto15')
    cars[n]=buildmesh('场地 · 无牌示意车 '+str(n),g.v,g.f,g.mi,list(g.keys),g.sm)
    return cars[n]
def car(u,f,n,src,layer='停车与接驳',label='汽车'):
    return place(u,f,carmesh(n),layer,label+' · 示意',src,'仅表示停车类型和通道，非逐车采样')
def moto(u,f,n,src,layer='停车与接驳',label='两轮车'):
    import streets9
    n%=6
    if n not in motorbikes:motorbikes[n]=streets9.scooter(n)
    return place(u,f,motorbikes[n],layer,label+' · 示意',src,'车型、位置和数量示意，未复制真实号牌')
def spot(k,zone,title,xy,z,src,seen,limit,views,n,grade,cat='04 园路与场地'):
    """使用分项台账已有编号，独立于建筑表。真实场地不增加虚构建筑编号。"""
    from types import SimpleNamespace
    assert k not in stage.items
    u=SimpleNamespace(key=k,zone=zone,label=title,floors='',sources=src,xy=xy,base=z,blocks=[],cat=cat,container=None)
    stage.newgroups[k]=u
    stage.items[k]=dict(ver=n,src=src,obs=seen,est=limit,cams=views,grade=grade)
    return u
def local(f,x,y):
    return ((x-f.x)*f.c+(y-f.y)*f.s,(y-f.y)*f.c-(x-f.x)*f.s)
def slide(r,x,y):
    o=bpy.data.objects[r[-1]]
    o.location.x=r[2]=round(x,2)
    o.location.y=r[3]=round(y,2)
