"""程序化植栽。共享本地网格；每株树保留独立位置和尺度，林木点位为估布。"""
from modules import *
import random
R=random.Random(61118)
index=defaultdict(list);models={};counts=defaultdict(int);plantlog=[];exclusions=[]
# 色调按树种而非随机 RGB 配色。自然色来自几套冠层调色板。
tones=[
 ['304d2c','436532','527639','6c883c','809a49'],
 ['385b32','527634','69923e','7e9e47','91ad59'],
 ['284d3b','386243','4d7a46','55864c','82a64d'],
 ['3e552c','536f38','708646','889e51','93ab59'],
 ['475c30','677f32','82963e','a6ab41','b3b74e'],
 ['655326','958134','b89530','cfac42','e5c764'],
 ['472b2c','653334','843d35','9e4d3e','914132']]
for i,t in enumerate(tones):
    for j,col in enumerate(t):palette[f'叶{i}{j}']=col
def tree_model(kind,num,fidelity=0):
    if (kind,num,fidelity) in models:return models[kind,num,fidelity]
    leaf_rng=random.Random(1238+num*527)
    randomizer=random.Random(41+num+sum(ord(k) for k in kind))
    uni=randomizer.uniform;pick=randomizer.choice
    g=Mesh()
    i={'银杏':5,'红枫':6,'柳':3,'水杉':2,'棕榈':2,'竹':1}.get(kind,num%5)
    col=lambda v:'叶'+str(i)+str(max(0,min(4,v)))
    # 单位树高十米，冠径约七至九米
    def trunk(a,b,r,r2):g.rod(a,b,r,'bark',7,r2)
    def crown(x,y,z,s,q,l,k,fine=False):
        if fidelity:
            g.ball(x,y,z,s*.879,q*.87,l*.884,col(k),10 if fine else 8,7 if fine else 5,leaf_rng.uniform(-3,3),.207,leaf_rng,True)
        else:g.ball(x,y,z,s,q,l,col(k),8 if fine else 7,6 if fine else 4,uni(-3,3),.247 if STAGE>=4 else .286,randomizer,True)
        # 新梢和小叶片让树冠边缘不呈规则球形
        for m in range(55 if fine else 24):
            a=uni(0,tau);d=uni(-1,1.13)
            p=(x+s*cos(a)*cos(d),y+q*sin(a)*cos(d),z+l*sin(d))
            vec=Vector((cos(a),sin(a),d*.5));v=Vector(p)
            u=Vector((-sin(a),cos(a),uni(-.44,.44)))*uni(.085,.21)
            w=vec*uni(.13,.4)
            if fidelity:
                for j in range(6 if fine else 5):
                    a1=a+j*2.41+leaf_rng.uniform(-.34,.34)
                    base=v+w*leaf_rng.uniform(-.74,.18)
                    L=leaf_rng.uniform(.117,.298)
                    tip=Vector((cos(a1),sin(a1),leaf_rng.uniform(-.45,.82)))*L
                    cross=Vector((-sin(a1),cos(a1),leaf_rng.uniform(-.33,.33)))*L*.336
                    mid=base+tip*.49
                    p,p1,p2,p3=base,mid+cross,base+tip,mid-cross
                    if STAGE>=9 and kind=='银杏':
                        fan=(base,base+tip*.65+cross*1.28,base+tip*.914+cross,base+tip+cross*.26,base+tip*.807,base+tip-cross*.23,base+tip*.914-cross,base+tip*.65-cross*1.291)
                        g.plane([tuple(obj) for obj in fan],col(k+leaf_rng.choice([-1,0,0,1,1])))
                    else:
                        g.plane([tuple(obj) for obj in (p,p1,p2,p3)],col(k+leaf_rng.choice([-1,0,0,1,1])))
            else:
                g.plane([tuple(v-u*.632),tuple(v+w*.77),tuple(v+u*.632),tuple(v-w*.595)],col(k+pick([0,0,1,-1])))
    if kind=='棕榈':
        trunk((0,0,0),(0,0,6.8),.28,.19)
        for j in range(9):g.cylinder(0,0,5.1+j*.19,.25,.16,'wood',8,.29)
        for j in range(23):
            a=j*tau/23;L=uni(2.6,4.12);dh=uni(.75,2.3);q=uni(1.4,3.5)
            def p(t,s):return (cos(a)*L*t-sin(a)*s,sin(a)*L*t+cos(a)*s,6.7+4*dh*t*(1-t)+t*(dh-q)-abs(s)*.33)
            for k in range(8):
                t=k/8;r=(k+1)/8
                wid=.38*sin(pi*(t+.04))**.5
                for l in [-1,1]:g.quad(p(t,0),p(r,0),p(r,l*wid*.83),p(t,l*wid),col(1+j%3))
    elif kind=='水杉':
        trunk((0,0,-.15),(0,0,9.4),.225,.04)
        for j in range(10):
            z=2.1+.79*j;v=2.1*(1-j*.089)
            crown(0,0,z,v,v,1.09,1+j//4,True)
            for t in range(4):
                a=t*pi/2+j*1.43
                crown(cos(a)*v*.67,sin(a)*v*.67,z+.02,.55*v,.57*v,.79,1+randomizer.randrange(3))
    elif kind=='竹':
        for j in range(7):
            u=uni(-1.12,1.12);v=uni(-1.12,1.12);h=uni(6.3,10)
            g.rod((u*.57,v*.57,0),(u,v,h),.057,'hedge',5,.027)
            for k in range(3):crown(u,v,h-1.3*k,.56,.52,1.18,1+randomizer.randrange(3))
    else:
        trunk((0,0,-.1),(.05,.04,2.67),.255,.186)
        trunk((.05,.04,2.67),(.21,-.03,7.3),.186,.065)
        narrow=.6 if kind=='银杏' else 1
        for j in range(8):
            a=j*2.4+uni(-.4,.4)
            z=2.29+j*.47+uni(0,.33);d=(2.9-.145*j)*narrow*uni(.76,1.19)
            u=cos(a)*d;v=sin(a)*d
            p=(.48*u,.48*v,z+.76);q=(u,v,z+2.52)
            trunk((.03,.04,z),p,.108,.076);trunk(p,q,.072,.029)
            trunk(p,(u+.68*v,v-.7*u,z+1.89),.06,.017)
            if kind=='柳':
                crown(u,v,z+2.77,1.86,1.7,1.17,2+j%2)
                for jj in [-1,0,1]:
                    ax=u+cos(a+jj*.97)*1.6;ay=v+sin(a+jj*.97)*1.6
                    crown(ax,ay,z+1.1,.61,.59,2.28,2+j%3)
                    for _ in range(5):
                        mx=ax+uni(-.57,.57);my=ay+uni(-.57,.57)
                        g.rod((mx,my,z+3),(mx+.14,my+.22,z+uni(-2.1,-.4)),.049,col(3),4,.013)
            else:
                sz=uni(1.36,2.21)
                crown(u*.83,v*.83,z+2.91,narrow*sz,narrow*sz*.9,sz*.98,1+(j+1)//3,True)
                crown(u+v*.33,v-u*.33,z+2.16,narrow*sz*.75,narrow*sz*.71,1.03,1+j%3)
                for k in range(3):
                    a2=a+(k-1)*1.77
                    crown(u+cos(a2)*sz*.75*narrow,v+sin(a2)*sz*.75*narrow,z+uni(2.1,3.66),sz*.46*narrow,sz*.52*narrow,sz*.5,1+randomizer.randrange(3))
        crown(.1,0,8.58,2*narrow,1.86*narrow,1.74,3,True)
    name='树种 '+kind+' '+str(num+1)
    if fidelity:name+=' · 近景'
    mesh=buildmesh(name,g.v,g.f,g.mi,list(g.keys),g.sm);models[(kind,num,fidelity)]=mesh
    return mesh
def plant(zone,x,y,h=9,kind='香樟',z=None,aspect=1,sep=2.65,cat='05 乔木'):
    if STAGE>=9 and abs(x-1.5)<13.44 and (382<y<401 or 421<y<443.5):
        # 6、7 号门只清出已有示意树与进出通道重叠的窄带。保持其余树的随机序列。
        R.randrange(10 if kind=='香樟' else 3)
        for _ in range(5):R.random()
        return
    if STAGE>=5 and 111<y<118 and abs(x)<9:
        # C11_09 北门中间可见整幅玻璃，停放区两侧保留树木。
        R.randrange(10 if kind=='香樟' else 3)
        for _ in range(5):R.random()
        return
    if STAGE>=5 and 104<y<120 and abs(x)<20:aspect*=.84
    # N08_14 可见体育馆下侧的一排低树和完整的挑檐，限制遮挡。
    if 146<x<176 and -70<y<120:
        h=min(h,5.96+(round(y)%4)*.54);aspect=min(1.11,aspect)
    if -106<x<-87 and 142<y<174 and abs(x+96)<4.22:return
    if STAGE>=4 and 18<x<168 and 555<y<606:
        if any(pdist((x,y),roads[k][0])<roads[k][1]/2+.381 for k in ('三教南路','三教南园中径','三教南园东口')):return
    if STAGE>=4 and 666<y<681.85 and 67<x<85:
        # 门厅前场开放，G28_07、P20_18 入口及坡道处没有一字排开的树带
        R.randrange(10 if kind=='香樟' else 3)
        for _ in range(5):R.random()
        return
    ix,iy=int(x//5),int(y//5)
    for u in range(ix-2,ix+3):
        for v in range(iy-2,iy+3):
            if any((a-x)**2+(b-y)**2<sep**2 for a,b in index.get((u,v),[])):return
    index[ix,iy].append((x,y));counts[zone,kind]+=1
    num=R.randrange(10 if kind=='香樟' else 3)
    name=zone+' · '+kind+' '+str(counts[zone,kind]).zfill(3)
    mesh=tree_model(kind,num)
    o=locate(bpy.data.objects.new(name,mesh),group(zone,cat),(x,y,surface_h(x,y)-.09 if z is None else z))
    # 商业街西口一株示意树的枝端贴到 E 排上层，保留树干位置，略收树冠。
    if STAGE>=9 and zone=='S7' and abs(x+154.59)<.05 and abs(y-288.87)<.05:aspect*=.73
    scale=h/10
    o.scale=(scale*aspect*R.uniform(.85,1.05),scale*aspect*R.uniform(.91,1.11),scale)
    o.rotation_euler=(R.uniform(-.042,.042),R.uniform(-.042,.042),R.uniform(-pi,pi))
    plantlog.append([zone,kind,round(x,2),round(y,2),round(h,2),name])
    return o
def row(zone,p,q,pitch=8,h=(8,11),kind='香樟',jitter=.2,asp=1,sep=2.65,guard=None):
    ns=max(1,round(dist(p,q)/pitch))
    for i in range(ns+1):
        x,y=interp(p,q,i/ns);x+=R.uniform(-jitter,jitter);y+=R.uniform(-jitter,jitter)
        if guard and not guard(x,y):continue
        plant(zone,x,y,R.uniform(*h),kind,aspect=asp,sep=sep)
def export_plants():
    dd=root/'06_建模'/'数据'
    with (dd/f'树点_v{STAGE:02d}.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        c=csv.writer(fp);c.writerow(['分区','示意树种','X','Y','估高m','对象名']);c.writerows(plantlog)
    print('PLANTS',len(plantlog),'variants',len(models),flush=True)
def embellish(cameras):
    # 低视点附近采用小叶片网格，其余树保持轻量。坐标、树高与树种不变。
    positions=[o.location for o in cameras.values() if o.location.z < 19.8]
    idx={m:(kind,num) for (kind,num,_),m in models.items()}
    n=0
    for zone,kind,x,y,h,name in plantlog:
        if kind in ['棕榈','竹']:continue
        if not any((u-x)**2+(v-y)**2<21**2 for u,v,_ in positions):continue
        o=bpy.data.objects[name]
        if STAGE>=20 and '乐群树列'in o:continue
        if STAGE>=21 and '核冬枝'in o:continue
        if STAGE>=23 and zone=='S3' and kind=='柳' and 190<x<226 and -173<y<-140:
            from lakeside23 import willow_mesh
            o.data=willow_mesh();o['依据']='P22_28 P21_16，近景细枝和垂叶估画，树位沿用东湖树表。'
            n+=1
            continue
        typ,num=idx[o.data]
        o.data=tree_model(typ,num,1);n+=1
    print('NEAR_PLANTS',n,flush=True)

