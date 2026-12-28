"""三教朝宿舍一侧。照片从东头蓝玻窄带向西走，西端与挑塔相连。"""
from campus16 import *
import north10 as old
import northfront
def bay(g,d,v,c,f,w,pair,curt=True,seed=3,height=H):
    """连续柱，二至四层窗扇中间有白带，首层窗不断开。"""
    rnd=random.Random(702+seed)
    for level,(bot,top) in enumerate(((2.113,4.667),(5.815,8.462),(9.867,12.43),(13.842,16.355))):
        # 每层深灰洞口、内收窗和上沿。
        if level:
            f.box(g,0,-.117,bot-.694,w,.272,.698,'ivory16')
            f.box(g,0,-.082,top+.022,w,.263,.178,'ivory16')
        else:
            f.box(g,0,-.073,.025,w,.22,bot-.024,'sand16')
            for i in range(1,3):f.box(d,0,-.188,i*.716,w,.013,.012,'frame16')
            for i in range(1,6):f.box(d,(i/6-.5)*w,-.186,0,.014,.011,bot,'frame16')
        for i in range(2 if pair and level else 1):
            width=(w-.306)/2 if pair and level else w
            p=f.sub((i-.5)*(w*.5+.153) if pair and level else 0,0)
            cols=4 if width<4 else 8
            material=rnd.choice(['window16','graph16','clean16','glassDark10','glassBlueGray10'])
            p.box(v,0,-.062,bot,width,.088,top-bot,material)
            if curt:
                for k in [-1,1]:
                    a=rnd.choice([.074,.118,.187,.342,.431,.472,.498])
                    if rnd.random()<.15:continue
                    col=rnd.choice(['rose16','wool16','silk16','purple16','purple16'])
                    for j in range(6):
                        xa=k*(width*.496-a*width*j/6);xb=k*(width*.496-a*width*(j+1)/6)
                        z1=bot+.031+rnd.uniform(.0,.058);z2=top-.057
                        x0=-.14 if j%2 else -.111;x1=-.111 if j%2 else -.14
                        pts=[(xa,x0,z1),(xb,x1,z1+.042),(xb,x1,z2),(xa,x0,z2)]
                        p.quad(c,pts if k==-1 else pts[::-1],col if j%2 else 'shade16')
            for j in range(cols+1):
                p.box(d,width*(j/cols-.5),-.169,bot,.055,.071,top-bot,'iron16'if j%cols else 'edge16')
            for z in (bot,top-.71,top):p.box(d,0,-.17,z-.028,width+.046,.069,.057,'iron16')
            if pair and level:f.box(g,0,-.115,bot,.276,.285,top-bot,'ivory16')
            if level==0 and seed%4==0:
                for j in range(12):p.box(d,width*((j+.56)/12-.5),-.214,bot,.019,.02,1.563,'iron16')
        f.box(d,0,-.117,top+.184,w,.272,.137,'frame16')
    for z,th in ((4.555,.571),(8.46,.719),(12.437,.712),(16.541,height-16.542)):
        f.box(g,0,-.155,z,w+.08,.437,th,'sand16')
        f.box(d,0,-.376,z+.037,w,.01,.017,'frame16')
def roomline(g,d,v,c,face,a,b,total,seed):
    p=(b-a)/total
    for i in range(int(total+.71)):
        hi=min(b,a+(i+1)*p);lo=a+i*p
        cut=hi-lo
        bay(g,d,v,c,face.sub((hi+lo)/2,0),cut-.537,cut>4,seed=seed+i)
        face.box(g,lo,-.201,.0,.543,.526,H,'sand16')
    face.box(g,b,-.194,0,.544,.526,H,'sand16')
    face.box(d,(a+b)/2,-.208,H-.055,b-a+.57,.596,.075,'upper16')
def entry(u):
    g,d,v,c=Mesh(),Mesh(),Mesh(),Mesh()
    width=Y-X;pitch=width/3
    f=S.sub(X,4.49)
    f.box(g,width/2,.186,3.95,width,.54,13.06,'frame16')
    for i in range(3):
        x=(i+.5)*pitch
        for j in range(3):
            z=5.34+4.076*j
            glazing(v,f,x,-.168,z,pitch-.394,2.608,'window16'if i!=1 else 'glassBlueGray10',4,2,'graph16',.054)
            f.box(d,x,-.274,z+1.754,pitch-.38,.076,.059,'iron16')
            f.box(g,x,-.19,z-.5,pitch-.409,.34,.497,'bone16')
            f.box(g,x,-.209,z+2.615,pitch-.409,.339,.164,'bone16')
        f.box(g,x-.5*pitch,-.18,3.891,.41,.545,13.113,'sand16')
        f.box(g,x-.5*pitch,-.046,0,.364,.486,4.18,'sand16')
        if i>0:
            f.box(g,x,.076,.03,pitch,.308,1.74,'sand16')
            glazing(v,f,x,-.042,1.807,pitch-.347,2.1,'graph16',3,2,'black16',.052)
        else:
            glazing(v,f,x,.113,.226,2.479,3.698,'window16',4,1,'black16',.068)
            f.box(d,x,.063,2.497,2.537,.112,.113,'black16')
            for k in (-1,1):
                f.box(d,x+k*.084,-.055,1.096,.035,.059,.644,'silver')
                for z in (1.13,1.712):f.box(d,x+k*.084,.016,z,.035,.151,.024,'silver')
            f.box(g,x,.028,.118,2.657,.611,.13,'curb16')
    # 左右净距保留。檐下内嵌竖向护面，上部窗后退。
    f.box(g,width/2,-.836,3.94,width,2.222,.77,'sand16','frame16')
    for j in range(3):
        f.box(d,(j+.5)*pitch,-.95,3.918,pitch-.277,1.695,.023,'ivory16')
        for i in (0,1):f.box(d,(j+.5)*pitch,-.46-i*1.126,3.903,.309,.161,.017,'bone16')
    p=S.sub((X+Y)/2,0)
    slab(g,p,0,-1.611,width,12.486,.192,'frame16',.212)
    tile(d,p,0,-1.611,width,12.486,.192,12,16,'fog16')
    for i in (-1,1):
        lo=0 if i<0 else 1.54
        a=S.sub(X if i<0 else Y,0,0,-90*i)
        for m in range(1,18):
            S.box(d,(X+.007 if i<0 else Y-.007),(4.5+lo)/2,.15+.986*m,.021,4.5-lo,.015,'frame16')
        for m in range(1,4):
            S.box(d,(X+.007 if i<0 else Y-.007),lo+m*(4.5-lo)/4,.15,.021,.015,16.98,'frame16')
    for mesh,name in [(g,'错进两侧墙与浅檐'),(v,'三开间窗与靠西玻璃门'),(d,'灰石前坪、吊顶和门把')]:
        piece(u,mesh,'06 南翼入口',name,0,'F143 F144 F140','门宽、凹入距离依两视角近似，室内未复原。')
def south(u):
    g,d,v,c,r=Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    # 凹口处首层退入，不在玻璃门后立刻横置一片通长外墙。
    for i,(l,h,front,height) in enumerate(((12.52,X,0,H),(X,Y,4.836,17.01),(Y,100.18,1.54,H))):
        w=h-l;mx=(l+h)/2;depth=16.425-front
        S.box(g,mx,(front+16.425)/2,0,w,depth,height,'sand16','ntLightRoof10')
        gridface=S.sub(mx,(front+16.425)/2)
        old.grid(r,gridface,0,0,height+.004,w-.154,depth-.158,3.22,3.43,'ntGrid10',.035)
        if i!=1:
            gridface.box(r,0,depth*.5-.07,height,w,.15,.3,'upper16')
            gridface.box(r,0,depth*.5-1.114,height,w,.047,.069,'iron16')
    # 南楼屋面低短核及成组冷凝机的轮廓只取自底图。
    for x in (30.2,67.746):
        hvac(r,S.sub(x,11.583),8.913,3.96,H+.11,5)
    for x in (15.312,87.632):
        S.box(r,x,11.02,H,5.09,6.977,1.235,'sand16','ntLightRoof10')
        roofedge(r,S.sub(x,11.02),5.093,6.974,H+1.234,'frame16',.175,.109)
    roomline(g,d,v,c,S,16.455,X-.267,4,15)
    e=S.sub(0,1.54)
    roomline(g,d,v,c,e,Y+.274,89.72,5.5,23)
    for face,a in ((S,15.017),(e,91.05)):
        for i in range(4):
            z=(1.126,5.275,9.263,13.367)[i]
            for j in (-1,1):
                x=a+.408*j
                glazing(v,face,x,-.097,z,.612,3.094,'graph16',1,2,'edge16',.039)
                face.box(d,x,-.111,z,.637,.214,.529,'ivory16')
            face.box(d,a,-.079,z-.122,1.78,.159,.115,'frame16')
    old.curtain(v,e.sub(94.602,-.108,.941),3.156,15.649,4,13,4,2,.044,.079)
    for i in range(19):e.box(d,96.02,-.005,.156+.931*i,7.96,.02,.014,'frame16')
    for x in (92.495,96.677,98.544):e.box(d,x,-.005,.067,.014,.018,17.265,'frame16')
    e.box(d,92.634,-.044,H-.021,14.93,.379,.074,'upper16')
    # 内院及东端依翼宽补齐，简化点位留在单独分组。
    courtyard=Mesh()
    for i in range(4):
        for k in range(15):
            a=29.6+k*3.719
            glazing(courtyard,S.sub(a,16.425,0,180),0,-.086,1.313+i*4.031,3.11,2.309,'glassBlueGray10',4,2,'iron16',.061)
        for j in range(3):
            glazing(courtyard,S.sub(100.18,4.967+j*3.832,0,90),0,-.086,1.311+i*4.047,3.04,2.39,'glassBlueGray10',4,2,'iron16',.061)
    for a,title in ((g,'四层灰框、竖向分墙和白窗台'),(v,'宽窗和尽端蓝玻竖带'),(d,'窗棂、台沿与板缝'),(c,'错落收放的紫帘')):
        piece(u,a,'07 南翼窗格',title,0,'F139 F140 F141 F142 F143 F144','宽窗扇数、窗帘收放和墙缝节距按可见范围推绘。')
    piece(u,r,'08 屋顶与庭院','南翼屋顶、短核及机组',0,'I01 F142','数量和内院窗墙均估计。')
    piece(u,courtyard,'08 屋顶与庭院','内院与东端重复窗',0,'I01','东面与内院房间无近景，沿用外侧窗高。')
    entry(u)
    outside(u)
def outside(u):
    t,b=Mesh(),Mesh()
    rng=random.Random(1621)
    for j,(x,y) in enumerate([(14.8,-2.3),(24.53,-4.28),(31.33,-4.79),(37.102,-4.28),
            (56.74,-4.4),(65.12,-3.19),(76.84,-4.19),(90.47,-4.27),(97.7,-4.326)]):
        bush(b,S,x,y,.043,rng.uniform(.78,1.18),rng.uniform(1.11,1.687),'holly15',33+j)
    for j,x in enumerate((19.4,23.216,28.373,34.71,41.816,52.89,59.15,66.15,72.88,80.046,87.442,92.97,97.314)):
        z=.031;loc=S.sub(x,-2.196+.32*sin(x))
        h=rng.uniform(4.985,7.112)
        loc.cyl(t,0,0,z,.109,h*.686,'bark16',7,.041)
        loc.cyl(t,0,0,z,.113,h*.221,'lime15',7,.093)
        for j in range(8):
            a=rng.uniform(0,tau);q=rng.uniform(.62,1.442);lo=h*(.357+.043*j)
            p=(q*sin(a),q*cos(a),rng.uniform(.72,1.1)*h)
            loc.rod(t,(0,0,lo),p,.041,'bark16',6,.012)
            for k in range(4):
                m=.36+k*.163;angle=a+(-1)**k*rng.uniform(.342,1.312)
                pt=(p[0]*m,p[1]*m,lo+m*(p[2]-lo))
                end=(pt[0]+.69*sin(angle),pt[1]+.62*cos(angle),pt[2]+rng.uniform(.492,.883))
                loc.rod(t,pt,end,.0151,'bark16',5,.0049)
    for j,x in enumerate([16.57,19.725,21.27,24.613,27.928,29.06,30.24,34.277,37.06,38.11]):
        moto(u,S.sub(x,-7.932,.185,rng.uniform(-38,23)),j,'F143','09 南翼草地和步道')
    piece(u,b,'09 南翼草地和步道','冬季球灌与门侧草地',0,'F139 F140 F141 F143','植株位置相对砖路和门廊估计。')
    piece(u,t,'09 南翼草地和步道','窗前落叶细枝和白刷树干',0,'F141 F142 F143','品种不明。只推绘枝态，不与银杏路混用。')
