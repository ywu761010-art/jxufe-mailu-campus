"""东湖两侧。仅调整有照片、地图和原有体量共同支持的部分。方位、尺寸与岸边构造均未实测。"""
from fieldtools15 import *
import qun23,ying23
from math import atan2,hypot,pi,sin,cos
import copy,random
def prepare():
    update('S3.03',23,'P22_27 P20_12 I01 OSM A20',
        '群庐天井四面白廊，柱脚深色收边、外露横杆和浅色曲线铺地。取景一侧可见三株掌状树和两组景石',
        '柱距、朝向、地面高程、挂板、窗门分配和廊道进深按图推算。未知端的树位、西翼折线和外门估计，宽阶楼别待核',
        'R17 Y18 X13 E08','天井正片和东湖旧照')
    update('S3.02',23,'P22_28 P21_16 P22_18 P20_13 I01 OSM A20',
        '英庐朝湖玻璃梯厅，两翼墙面向外突出，东段四组竖窗、三对小窗和一列侧窗。院内北排纵肋、东侧透空跨廊与南翼弧形窗列，西端玻璃与三层外挑栏杆',
        '楼翼进深、室内、屋面、内廊开间、苗木与停车线推算。P21_16 与 P22_18 按同机位处理',
        'R16 Y13 Y16 Y17 F13 X13 E08','校方临湖与内院照片')
    spot('S3.L','S3','东湖',ctr(east),4.69,'P22_28 P21_16 P22_18 M01 I01 A20 C08',
        '浅色石质短桩、植物、花箱和低石岸，湖岸折点沿用底图',
        '短桩仅按可辨轮廓布置，种类、位置和数量待核。C08 提及亭子但没有独立位置证据，未增建',
        'R16 Y15 Y16 Y17 X13 F12 F13',23,'湖岸照片、地图及航拍','03 水景')
    spot('S3.B','S3','东湖折桥',(212.58,-155.4),5.632,'P21_16 P22_18 P22_28 I01',
        '南北两端与折线桥面、浅色镂空石栏、柱头及下部桩脚',
        '折点沿旧模型，过渡踏步、石材凹槽、栏板和桥板厚度依照图像估画。计数不是现场实测',
        'R16 F12 Y16 Y15 X13',23,'两岸相反方向照片','03 水景')
versions={}
def build(u):
    # 用原避让轮廓稳住其他区域的乔木随机序列，导出前以新体量替换账本。
    b=copy.copy(u);b.blocks=[]
    src=qun23 if u.key=='S3.03' else ying23
    src.blocks(b)
    versions[u.key]=b.blocks
    src.build(b)
bridgepath=[(216.39,-145.21),(216.39,-150.26),(212.62,-150.26),(212.62,-156.45),(208.43,-156.45),(208.43,-165.94)]
def bridge(u):
    g,t,s,p,support=[Mesh()for i in range(5)]
    g.stripe(bridgepath,3.058,5.632,'yStone23',.291)
    g.stripe(bridgepath,3.133,5.479,'yGrey23',.093)
    g.stripe(bridgepath,3.025,5.644,'yF23')
    for a,b in zip(bridgepath,bridgepath[1:]):
        l=hypot(b[1]-a[1],b[0]-a[0])
        f=Frame(*a,5.644,atan2(b[1]-a[1],b[0]-a[0])*180/pi)
        n=round(l/.778)
        for j in range(1,n):
            if min(j,n-j)*l/n<1.485:continue
            f.box(t,j*l/n,0,.001,.016,3.005,.009,'yStone23')
        for dx in [-.672,.672]:f.box(t,l*.5,dx,.001,l,.028,.006,'yStone23')
    for k in [-1,1]:
        edges=[v[0 if k==1 else 1]for v in strip(bridgepath,2.824)]
        for j,(a,b) in enumerate(zip(edges,edges[1:])):
            l=hypot(b[1]-a[1],b[0]-a[0])
            if l<.105:continue
            f=Frame(*a,5.644,atan2(b[1]-a[1],b[0]-a[0])*180/pi)
            n=max(1,round(l/1.97))
            for m in range(n+int(j==len(edges)-2)):
                x=l*m/n
                if m%2==0:
                    f.cyl(support,x,-.016*k,-1.242,.138,1.033,'yStone23',12)
                    f.box(support,x,0,-.518,.385,.412,.209,'yGrey23')
                f.box(p,x,0,.0,.286,.295,.14,'yGrey23')
                f.box(p,x,0,.136,.227,.238,.891,'yF23')
                f.box(p,x,0,.994,.27,.278,.089,'yGrey23')
                f.cyl(p,x,0,1.079,.135,.212,'yF23',16,.15)
                f.cyl(p,x,0,1.291,.147,.058,'yGrey23',16,.118)
                for sign in [-1,1]:
                    # 柱头保留浅凹环纹；纹样无法逐一辨读。
                    for rr in [.04,.071]:
                        for i in range(9):
                            P=[(x+rr*cos(a),sign*.141,1.187+rr*sin(a))for a in (i*2*pi/9,(i+1)*2*pi/9)]
                            f.rod(t,*P,.009,'yStone23',4)
            for z,w,h in [(.058,.212,.122),(.31,.09,.094),(.808,.12,.145)]:
                f.box(s,l*.5,0,z,l,w,h,'yF23')
            for i in range(n):
                f.box(s,(i+.5)*l/n,0,.385,.123,.122,.437,'yF23')
    for (x,y),sign in zip([bridgepath[0],bridgepath[-1]],[1,-1]):
        f=Frame(x,y,0)
        for j in range(4):
            f.box(g,0,sign*(.175+.354*j),4.618,3.056,.363,.905-.121*j,'yGrey23'if j%2 else 'yStone23')
        f.box(g,0,sign*3.364,4.622,3.068,3.929,.397,'yWarm23')
    for a,b in [(g,'折线桥面与两端高差'),(support,'桩脚与墩顶'),(s,'双侧镂空栏板'),(p,'方身圆头栏柱'),(t,'桥面接缝与柱上环纹')]:
        piece(u,a,'01 桥与栏板',b)
def shores(u):
    g,t,detail=[Mesh() for _ in range(3)]
    R=random.Random(532)
    for j in range(15):
        x=173.9+j*2.19;y=-129.4-.281*(x-173.9)
        if x<190 or x>198:
            for f in range(2):
                t.ball(x+.724*f,y,4.915,.761,.71,R.uniform(.543,1.272),'yRock23' if f==1 else 'stone',9,5,.214,R.uniform(.113,.323),R,smooth=False)
        f=Frame(x,y+.81,4.904,-14.77)
        f.box(g,0,0,0,1.942,.739,.345,'yGrey23')
        f.box(g,0,0,.34,2.014,.785,.085,'yF23')
        f.box(g,0,0,.425,1.818,.611,.045,'yMud23')
        for n in range(6):
            f.cyl(t,-.743+n*.303,0,.469,.146,.159,'yOlive23',6,.19)
            for s in (-1,1):t.ball(*f.pt(-.74+n*.302,s*.12,.673),.163,.157,.145,'yPink23' if (n+j)%3 else 'yLeaf23',7,4,.054,.139,R)
    for x,y in [(189,-139),(188,-147),(182,-154),(196,-151),(200,-160),(205.3,-143.5),(207.5,-150.1),(210.20,-143.90),
         (210.8,-147.8),(202,-145),(206,-153.2),(209.9,-146.3),(197,-140.3)]:
        if not inside((x,y),east) or pdist((x,y),bridgepath)<2.:continue
        g.cylinder(x,y,4.416,.308,.784,'yStone23',16)
        g.cylinder(x,y,5.172,.364,.095,'yLed23',18)
        g.cylinder(x,y,5.252,.352,.039,'yBand23',18)
    # 水岸与桥的接点保留开口。去掉此前与照片无对应的长木平台。
    for x,y in [(192,-171),(197.35,-171.65),(211.56,-171.63),(224.43,-170.26),(244.2,-167.1)]:
        for k in range(3):
            a,b=polar(x,y,.742,k*118)
            detail.ball(a,b,5.353,.896,.744,.677,'yLeaf23' if k else 'yG23',9,5,.138,.151,R)
    piece(u,g,'01 湖岸与水面','水中圆短桩与石箱')
    piece(u,t,'01 湖岸与水面','分组石岸与间隔花丛')
    piece(u,detail,'01 湖岸与水面','低矮临湖灌木')
def planting(trees):
    qun23.planting(trees)
    move={(202.68,-219.88):(202.68,-218.17),(195.37,-219.89):(195.37,-216.63),(193.,-171.1):(192.,-171.),
          (185.5,-123.41):(184.56,-123.43),(217.,-169.):(203.39,-170.19),(201.4,-170.24):(197.35,-171.65),(221.,-145.):(213.17,-141.318)}
    for row in trees.plantlog:
        name=row[-1]
        if tuple(row[2:4])in move:
            x,y=move[tuple(row[2:4])]
            slide(row,x,y)
            o=bpy.data.objects[name]
            if (x,y)in ((203.39,-170.19),(213.17,-141.318)):
                ht=15.42 if x<210 else 9.31
                o.scale*=ht/row[4];row[4]=ht
                if x<210:o.scale.y*=.889
            bpy.data.objects[name]['定位依据']='随石岸或院内植坛调整，位置按照片估计。'
def finish(sc):
    for k,v in versions.items():units[k].blocks=v
    bridge(stage.newgroups['S3.B'])
    shores(stage.newgroups['S3.L'])
    bank(stage.newgroups['S3.L'])
def bank(u):
    p,s=Mesh(),Mesh()
    R=random.Random(70042)
    # 画面右岸低石护沿，花箱间可见不规则景石。过桥一段保留出入口。
    for j,(a,b) in enumerate(zip(east,east[1:]+east[:1])):
        dx=b[0]-a[0];dy=b[1]-a[1];L=hypot(dx,dy)
        n=max(1,round(L/.973))
        for k in range(n):
            x=a[0]+dx*(k+.5)/n;y=a[1]+dy*(k+.5)/n
            if pdist((x,y),bridgepath)<2.97 or abs(x-216.39)<1.85 and y>-153 or abs(x-208.43)<2.117 and y<-160:continue
            f=Frame(x,y,4.89,atan2(dy,dx)*180/pi)
            rev=R.uniform(-.037,.033)
            f.box(p,0,-.728,-.162,L/n-.012,.277,.399+rev,'yRock23' if (j+k)%2 else 'yStone23','yStone23')
            if R.random()>.29 and (y>-148 or x<184.1):
                s.ball(*f.pt(0,.032,.185),R.uniform(.46,.718),R.uniform(.6,1.056),R.uniform(.314,.889),
                       R.choice(('yRock23','yStone23','qRockD23')),8,5,.281,.29,R,smooth=False)
            elif R.random()<.62:
                for l in range(3):
                    x0,t0=f.xy(l*.38-.38,.461)
                    s.ball(x0,t0,5.434,.469,.442,.511,'yLeaf23' if l==2 else 'yOlive23',7,4,.143,.187,R)
    for a,m in [(p,'湖岸分缝与深色收边'),(s,'岸线错落景石与灌木')]:
        piece(u,a,'02 护岸与柳丝',m,0,'P21_16 P22_18 P22_28','岸石、柳梢与水中倒影的关系可见，数量、树高、分布和植被季相估计。')
_streamside=None
def willow_mesh():
    """东湖近景共用一株局部网格。枝端先向外伸展，再逐渐下垂，位置和季相估画。"""
    global _streamside
    if _streamside is not None:return _streamside
    g=Mesh()
    rr=random.Random(7042)
    uni=rr.uniform
    def p(a,r,z):return (r*cos(a),r*sin(a),z)
    def twig(a,b,d,e):g.rod(a,b,d,'bark',6,e)
    center=(.162,-.062,2.523)
    twig((0,0,-.21),center,.269,.201)
    twig(center,(-.166,.06,5.19),.201,.139)
    twig((-.166,.06,5.19),(.121,.178,7.783),.14,.04)
    for i in range(13):
        a=2.399963*i+uni(-.3,.38)
        h=2.45+i*.379
        d=uni(2.49,3.34)*(1-i*.057)
        z=h+uni(1.852,2.493)
        root=center if h<4.22 else (-.166,.06,5.19)
        bend=p(a+.219,d*.553,h+1.171)
        twig(root,bend,.126,.067)
        # 多级末梢在树冠周缘形成不等长的帘状叶束。
        for k in (-1,0,1):
            b=a+k*uni(.342,.714)
            r=d+uni(.194,.815);top=z+uni(-.083,.574)
            mid=p(b,r,top)
            twig(bend,mid,.068,.019)
            g.ball(*mid,uni(.84,1.292),uni(.851,1.34),uni(.592,1.064),'叶3'+str(1+(i+k+3)%3),8,5,.13,.24,rr)
            for m in range(9):
                ang=b+uni(-.34,.34)
                r0=r+uni(.07,1.134)
                phase=uni(0,6.28)
                z0=top+uni(-.381,.442)
                dist=min(z0-.89,uni(2.216,4.718)*(.97 if i<10 else .69))
                sway=uni(.041,.309)
                t=mid
                for j in range(12):
                    f=j/11
                    radius=r0+.387*(1-(1-f)**6)-.158*f+.078*sin(5.1*f+phase)
                    alpha=ang+.039*sin(phase+f*5.28)
                    pt=p(alpha,radius,z0-f*dist)
                    ini=(pt[0]+sway*f,pt[1]-.087*f,pt[2])
                    leaf='叶3'+str(max(0,min(4,1+(k+m)%3+rr.choice((0,0,0,1,-1)))))
                    if j<1:g.rod(t,ini,.022,'叶31',4,.014)
                    else:
                        o=a+f*1.13+phase
                        width=(1-.65*f)*uni(.041,.087)
                        qx=cos(o)*width;qy=sin(o)*width
                        g.quad((t[0]-qx,t[1]-qy,t[2]),(t[0]+qx,t[1]+qy,t[2]),
                                (ini[0]+qx*.8,ini[1]+qy*.8,ini[2]),(ini[0]-qx*.8,ini[1]-qy*.8,ini[2]),leaf)
                        for side in (-1,1):
                            theta=side*1.271+phase+f*3
                            w=uni(.072,.198)*side*(1.187-.536*f)
                            x0,y0=cos(theta)*w,sin(theta)*w
                            g.plane([t,(t[0]+x0*.707-y0*.445,t[1]+y0*.707+x0*.445,t[2]-.097),
                                     (ini[0]+x0,ini[1]+y0,ini[2]-uni(.053,.19)),
                                     (t[0]+x0*.35+y0*.256,t[1]+y0*.35-x0*.256,t[2]-.157)],leaf)
                    t=ini
    _streamside=buildmesh('东湖 │ 临水垂柳 · 分叉细叶',g.v,g.f,g.mi,list(g.keys),g.sm)
    return _streamside
