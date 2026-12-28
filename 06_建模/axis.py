"""5 号门前庭、明德与至善两广场。"""
from modules import *
from sitebase import surface
from trees import plant,row,R
if STAGE>=4:import planting
def bed(g,x,y,z,w,d,h,m='hedge',yaw=0,border=True,zone=None):
    f=Frame(x,y,z,yaw)
    if border:
        f.box(g,0,0,0,w+.41,d+.4,.18,'stone')
        f.box(g,0,0,.132,w+.24,d+.23,.065,'earth')
    f.box(g,0,0,.15 if border else 0,w,d,h,m)
    if STAGE>=4:
        if zone is None:
            from grounds import sector
            zone=sector(x,y)
        planting.hedgefuzz(x,y,z+(.15 if border else 0),w,d,h,m,yaw,zone)
def light(g,x,y,z,h=6.5,style='gold',rotat=0):
    g.cylinder(x,y,z,.23,.36,'slate',10,.17)
    g.cylinder(x,y,z+.34,.112,h-.3,'silver' if style=='gold' else 'steel',10,.071)
    if style=='gold':
        for j in range(7):
            a=j*360/7;u,v=polar(x,y,.63,a);p,q=polar(x,y,.34,a)
            g.rod((x,y,z+h-1.44),(u,v,z+h+.13),.039,'gold',6)
            g.rod((u,v,z+h+.13),(p,q,z+h+1.45),.042,'gold',6)
            g.cylinder(p,q,z+h+.48,.096,.83,'led',8,.077)
        g.cylinder(x,y,z+h-.14,.16,2.26,'gold',10,.065)
    elif style=='road':
        f=Frame(x,y,z,rotat)
        for i in (-1,1):
            f.rod(g,(0,0,h-.24),(1.23*i,0,h+.26),.058,'steel',8)
            f.box(g,i*1.64,0,h+.2,1.13,.32,.16,'steel')
            f.box(g,i*1.64,0,h+.16,.89,.28,.06,'led')
    else:
        g.cylinder(x,y,z+h,.31,.72,'frost',9,.095)
        g.cylinder(x,y,z+h+.72,.16,.075,'steel',9)
def chair(g,x,y,z,a):
    f=Frame(x,y,z,a)
    for s in [-1,1]:
        f.box(g,s*.77,0,0,.108,.43,.44,'steel')
        f.box(g,s*.77,.25,.28,.109,.064,.55,'steel')
    for i in range(5):f.box(g,0,-.22+.11*i,.425,2.04,.093,.082,'wood')
    for i in range(3):f.box(g,0,.24,.54+i*.126,2.04,.081,.1,'wood')
def circle(g,x,y,z,r,m,h=.08,n=72):g.cylinder(x,y,z-h,r,h,m,n)
def zhishan():
    z=7.8;cx=0;cy=14
    surf=Mesh();bush=Mesh();furn=Mesh();art=Mesh();garden=Mesh()
    c=group('S1','02 至善广场')
    # 双环铺地和十二区放射铺装。比照 P21_08、09、18。
    palette.update({'至善黄砖':'ddac64','环带灰砖':'7a7069'})
    circle(surf,0,cy,z+.195,46.6,'至善黄砖' if STAGE>=5 else 'sandstone',.245,160)
    surf.arcb(0,cy,43.85,47.42,0,360,z+.19,.036,'环带灰砖' if STAGE>=5 else 'charcoal',160)
    for r0,r1,m in [(0.1,21.3,'marble'),(20.73,21.25,'braid'),(12.23,12.66,'braid'),(30.52,33.48,'charcoal'),(43.21,43.94,'braid')]:
        if m=='charcoal' and STAGE>=5:m='环带灰砖'
        surf.arcb(0,cy,r0,r1,0,360,z+.195 if r0<1 else z+.221,.028 if r0<1 else .032,m,156)
    for j in range(12):
        a=30*j
        f=Frame(*polar(0,cy,0,a),z,a-90)
        if STAGE<5 or j not in (3,9):f.box(surf,0,32.53,.218,2.17,22.66,.041,'环带灰砖' if STAGE>=5 else 'charcoal')
        if STAGE<18 or j!=3:f.box(surf,0,16.6,.231,.45,8.42,.04,'braid')
    # 细分地砖以石缝和嵌条表达，不使用贴图
    for i in range(-14,15):
        a=1.41*i
        w=2*sqrt(20.68**2-a*a)
        surf.box(a,cy,z+.223,.028,w,.006,'stone')
        surf.box(0,cy+a,z+.224,w,.028,.006,'stone')
    for deg in range(0,360,3):
        fr=Frame(0,cy,z,deg-90)
        fr.box(surf,0,32.2,.197,.023,21.9,.009,'terracotta')
    for j in range(22,44):surf.arcb(0,cy,j-.014,j+.014,0,360,z+.198,.01,'terracotta',140)
    # 八个篱字的位置和字号为照片判读，字形为本机黑体替代
    for k,txt in enumerate(('臻于至善','敬业乐群') if STAGE>=5 else ('敬业乐群','臻于至善')):
        for j,ch in enumerate(txt):
            a=(135+30*j if k==0 else 45-30*j)
            x,y=polar(0,cy,25.66,a)
            bush.arcb(0,cy,21.7,29.3,a-9.42,a+9.42,z+.227,.18,'stone2')
            bush.arcb(0,cy,21.88,29.1,a-9.14,a+9.14,z+.4,.17,'grass')
            letter=glyph('至善 · '+ch,ch,(x,y,z+1.07),6.34,5.68,1.04,'bush',c,yaw=a-90+(180 if 5<=STAGE<9 and k==0 else 0),flat=True,font='msyhbd.ttc')
            if STAGE>=9:
                from hedge9 import label_detail
                label_detail(letter,k,j,a,c)
    for j in range(12):
        a=j*30+15
        fr=Frame(0,cy,z,a-90)
        for k in range(2):
            for l in [-1,1]:
                if STAGE>=5:
                    # 俯拍可见左右各四块、南部两束及中间两块深红小篱。
                    if j in [2,3,8,9]:
                        u=2.77*l
                        if (j in [2,8] and l==1) or (j in [3,9] and l==-1):continue
                        uu,vv=fr.xy(u,36.39+4.12*k)
                        if STAGE>=9 and j in (2,3):uu,vv=(12.36+1.41*k)*(1 if j==2 else -1),45.65+4.05*k
                        bed(bush,uu,vv,z+.226,2.73,2.72,.66,'bush',a-90)
                        continue
                    u=(2.83 if j in (0,5,6,11) else 3.02)*l
                    x,y=fr.xy(u,36.04+k*4.05)
                    bed(bush,x,y,z+.211,4.72,2.89,.77 if k else .62,'wine' if j in (0,5) else 'hedge' if (j+k)%2 else 'bush',a-90)
                    continue
                u=3.02*l if j not in (0,5,6,11) else 2.15*l
                v=36.1+4*k
                x,y=fr.xy(u,v)
                if j in (2,3,8,9) and (l==1 if j in (3,9) else l==-1):continue
                m='wine' if j in (0,5,6,11) else ('hedge' if (j+k)%2 else 'bush')
                bed(bush,x,y,z+.211,4.7 if j not in (0,5,6,11) else 3.03,2.82,.74 if k else .62,m,a-90)
        if j in [2,3,8,9]:
            for l in [-1,1]:
                for v in [23.6,27.5]:
                    x,y=fr.xy(l*2.3,v)
                    if STAGE>=18 and j in (2,3):x+=3.397*(1 if j==2 else -1)
                    bed(bush,x,y,z+.22,3.1,2.33,.6,'hedge' if STAGE>=18 and j in (2,3)else'lime',a-90)
    for i in [-1,1]:
        if STAGE>=9 and i>0:continue  # 校核正阶穿插，移除压在中轴踏步上的两块篱
        bed(bush,0,cy+i*36.7,z+.224,3.31 if STAGE>=5 else 5.05,2.61,.65,'hedge' if STAGE<5 else 'wine')
        palette['红梢篱']='615030'
        bed(bush,0,cy+i*41.1,z+.223,3.31 if STAGE>=5 else 5.05,2.83,.8,'红梢篱' if STAGE>=5 and i<0 else 'wine')
    # 旗台、铭石与高灯
    if STAGE>=18:
        # 三面近照和上北航拍可辨的梯口不让草台和栏板互穿。
        for a in range(0,360,90):
            for r0,r1,h0,h1,mat in ((2.39,5.602,.226,.473,'stone'),(2.413,5.179,.463,1.242,'hedge')):
                pts=[Frame(0,cy,z,a).xy(x,y)for x,y in [(1.228,1.228),(1.227,sqrt(r1**2-1.227**2))]]
                bound=math.asin(1.228/r1)
                for i in range(1,24):
                    t=pi/2-bound-i*(pi/2-2*bound)/23
                    pts.append(Frame(0,cy,z,a).xy(r1*cos(t),r1*sin(t)))
                art.prism(pts,z+h0,h1-h0,mat)
    else:
        circle(art,0,cy,z+.47,5.6,'granite',.26,60)
        art.cylinder(0,cy,z+.44,5.19,.83,'hedge',56,4.99)
    art.box(0,cy,z+.47,5.33,5.18,1.12,'stone2')
    for j in [0,90,180,270]:
        stair(art,Frame(0,cy,z+.23,j),2.23,2.92,0,1.38,7,'stair',0,-5.39)
    art.cylinder(0,cy,z+1.57,.28,.42,'metal',16)
    art.cylinder(0,cy,z+1.95,.124,18.6,'silver',14,.069)
    art.ball(0,cy,z+20.66,.15,.15,.15,'gold',10,6)
    if STAGE>=4:planting.flag()
    if STAGE<18:art.ball(0,33.8,z+1.04,3.9,1.08,1.38,'brown',15,7,.4,.103)
    if STAGE>=6:
        from detail6 import lights6
        lights6()
    else:
        for d in [37,143,217,323]:
            x,y=polar(0,cy,19.92,d);light(furn,x,y,z+.25,7.27)
    for a in [] if STAGE>=18 else [5,22,158,175,186,201,219,238,302,321,339,354]:
        x,y=polar(0,cy,48.5,a)
        light(furn,x,y,z+.2,4.2,'park')
        x,y=polar(0,cy,50.7,a);chair(furn,x,y,z+.18,a-90)
    # 南侧弧扇形台地、阶梯与铺装
    if STAGE>=5:
        # P21_09 与 C08_03 同一画面，I01 复核南扇区比双弧踏步稍窄
        surf.arcb(0,cy,47.31,51.3,0,360,z+.035,.156,'环带灰砖',160)
        surf.arcb(0,cy,47.23,47.53,0,360,z+.125,.076,'stone',160)
        surf.arcb(0,cy,50.9,79.3,254.7,285.3,z+.11,.166,'marble',50)
        for i in range(2):
            for j in range(3):
                a=260.5+j*9.5
                x,y=polar(0,cy,58.1+i*14.65,a)
                bed(bush,x,y,z+.274,4.65+i*1.16,8.97,.8 if i else .73,'wine' if (i+j)%2==0 else 'hedge',a-90)
        for j in range(5):surf.arcb(0,cy,79.3+j*.135,79.405+j*.135,254.7,285.3,z+.17,.025,'stone',48)
    else:
        surf.arcb(0,cy,46.5,76.2,249,291,z+.11,.166,'cream',40)
        for i in range(2):
            for j in range(3):
                a=257+13*j
                x,y=polar(0,cy,54.1+i*13.1,a)
                bed(bush,x,y,z+.274,6.2,8.2,.84,'wine' if (i*2+j)%3==0 else 'hedge',a-90)
        for j in range(7):surf.arcb(0,cy,76.2+j*.21,76.3+j*.21,249,291,z+.17,.025,'stone',42)
    if STAGE>=5:
        # 主环路贯通，用色带连接两段人行路，避免一块大板盖住路心。
        surf.box(0,-74.15,z-.012,19,13.86,.21,'stair')
        surf.box(0,-86.69,z+.019,19,6.4,.21,'stair')
        for i in range(8):
            surf.box(0,-72.61-i*.21,z+.203,19,.068,.044,'stone')
            surf.box(0,-85.9-i*.21,z+.243,19,.068,.047,'stone')
        for side in [-1,1]:
            for j in range(6):surf.box(7.91*side,-61.5+2*j,z+.275,1.66,.073,.014,'stone')
    else:surf.box(0,-77,z+.01,19,31.2,.21,'stair')
    # 两侧环园路和种植岛
    for s in [-1,1]:
        for t,route in enumerate([[(s*18,-61),(s*26,-48),(s*38,-36),(s*51,-26),(s*62,-22),(s*71,-23)],[(s*76,-16),(s*62,-15),(s*57,0),(s*54,17),(s*59,35),(s*79,54)],[(s*46,12),(s*88,12)],[(s*32,-19),(s*45,-35),(s*47,-54)],[(s*44,3),(s*76,-5),(s*85,-6)]]):
            if STAGE>=18 and s<0 and t==1:route=route[:4]+[(-56.34,25.68),(-55.516,29.134),(-53.534,31.054),(-50.124,32.32),(-47.54,33.579)]
            garden.stripe(route,3.15 if t!=2 else 7.2,z+.123,'walk',.15)
        if STAGE<18:garden.box(69*s,74,z+.01,35,78,.092,'walk')
        garden.box(0,109,z+.03,114,12,.068,'walk')
        for j in range(11):
            a=R.uniform(-74,17) if s==1 else R.uniform(164,251)
            x,y=polar(0,cy,R.uniform(51.7,70.6),a)
            if abs(x)<25 or abs(y-12)<4:continue
            plant('S1',x,y,R.uniform(5.7,10.8),'香樟',aspect=.84)
        if STAGE>=5:
            seed_state=R.getstate()
            for k in range(11):
                a=(15+11.6*k if k<4 else -7-(k-4)*10)
                x,y=polar(0,cy,52.51+2.02*cos(k),a)
                if abs(x)>20 and y<43:plant('S1',s*x,y,6.3+.55*(k%5),'香樟',aspect=1.36)
            for k in range(6):
                x,y=polar(0,cy,78+sin(2*k)*2.2,-24-8*k)
                plant('S1',s*x,y,6.64+.38*(k%3),'香樟',aspect=1.12)
            for k,a in enumerate([-61,-57,-52,-46,-41,-35,-31,-25,-20,-16,-10,9,14,18,23]):
                x,y=polar(0,cy,49.3+1.5*sin(k),a)
                if k==0 or k in (5,9):continue
                plant('S1',s*x,y,6.36+.59*(k%4),'香樟',aspect=1.28,sep=3.82)
            R.setstate(seed_state)
        for x,y,h in [(49,-4,7.6),(51,5,6.8),(44,-17,6.2),(38,-24,5.3),(30,-35,6.7),(48,24,6.2),(36,43,4.4),(26,46,4.4),(77,31,7),(68,26,7.2),(75,-13,8.1),(59,-28,8.4),(30,-52,7)]:
            plant('S1',x*s,y,h,'红枫' if y==5 else '香樟',aspect=1.1)
        for j in range(18):
            a=R.uniform(-70,25) if s==1 else R.uniform(155,250)
            x,y=polar(0,cy,R.uniform(50,68),a)
            if abs(x)<29 or abs(y-12)<4:continue
            if STAGE>=18 and (hypot(x,y-cy)<53 or y>29):
                x,y=polar(0,cy,60.8+3.8*sin(a),a if y<29 else (197+10*sin(a) if x<0 else -18+10*cos(a)))
            bush.ball(x,y,z+.5,1.65,1.52,.96,R.choice(['bush','hedge','leaf','wine']),9,6,0,.18)
    garden.box(0,54,z+.025,48,22,.125,'pave')
    for s in [-1,1]:
        bed(bush,17*s,52.6,z+.15,6.88,3.98,.88,'hedge')
        bed(bush,24.5*s,50.4,z+.05,4.47,3.44,1.15,'bush',-s*8)
        for i in range(10):
            x,y=polar(0,3,60.2,(53+2.2*i) if s>0 else (127-2.2*i))
            bush.ball(x,y,z+.81,1.68,1.69,1.04,'hedge' if i%3 else 'wine',8,5,0,.14)
    surf.finish('至善 │ 同心铺地与扇区',c);bush.finish('至善 │ 字圃与修剪篱',c,bevel=.138)
    garden.finish('至善 │ 环径及台地',c);art.finish('至善 │ 旗台' if STAGE>=18 else '至善 │ 旗台和铭石',c,bevel=.037);furn.finish('至善 │ 景观灯与长椅',c)
def mingde():
    c=group('S1','03 明德广场')
    g=Mesh();bands=Mesh();pl=Mesh();curbs=Mesh();pools=Mesh();gr=Mesh()
    z=4.8
    # 教学楼之间的广场
    g.box(0,-151,z+.005,53.1,70,.206,'marble')
    for i in range(50):bands.box(i*1.06-25.96,-151,z+.214,.022,69,.014,'joint')
    for j in range(64):bands.box(0,-185.4+j*1.086,z+.214,52.7,.023,.016,'joint')
    for i in range(1,7):bands.arcb(0,-137,i*1.35-.18,i*1.35,0,360,z+.235,.026,'brown',60)
    for s in [-1,1]:
        g.box(s*64,-186.8,z+.02,187,11,.202,'walk')
        for y in [-190,-186,-182]:bands.box(s*74,y,z+.23,166,.25,.028,'stone')
        if STAGE<17:stair(pl,Frame(s*27,-177.8,z),2.8,5.1,0,.57,4,'stone2')
        g.box(s*69,-157,z+.018,84,6.13,.16,'walk')
        if STAGE<17:g.box(s*40,-148,z+.028,5.1,61.2,.156,'walk')
        else:g.box(s*40,-138.845,z+.028,5.1,42.89,.156,'walk')
        g.box(s*148,-148,z+.03,7.7,75,.16,'walk')
        row('S1',(s*32,-174),(s*32,-134.86),8,(6.4,8.7),'香樟',.26,.87)
        row('S1',(s*29,-112),(s*147,-112),8.4,(7.4,10.7),'香樟',.26,1.1)
        for y in ([-139,-121] if STAGE>=17 else [-166,-139,-121]):
            bed(gr,s*28.2,y,z+.07,2.13,6.2,.75,'hedge')
        for j in range(3):
            y=-176.2+j*3.58;x=(59+j*1.7)*s
            pools.box(x,y,z+.05,24-j*8,3.66,.37,'stone2')
            pools.box(x,y,z+.415,23.1-j*8,3.22,.018,'pool')
        for j in range(7):
            x=(49.3+j*3)*s
            pools.cylinder(x,-176,z+.398,.126,.37,'silver',9)
        for i in range(3):
            gr.cylinder(s*(37+21*i),-191,z+.04,1.7,.42,'hedge',12,1.83)
            light(curbs,s*(31+i*41),-186.5,z+.23,7.1,'park')
        row('S1',(s*31,-194),(s*149,-194),12,(4.8,6.7),'香樟',.5,.96)
        row('S1',(s*141,-181),(s*141,-128),9.1,(6,9))
    # 北侧高台，踏步总高估三米
    g.box(0,-114,z+.025,47,5.3,.18,'marble')
    for j in range(3):
        stair(pl,Frame(0,-114+5*j,z+j),26,3.25,.21,1,6,'stair')
        pl.box(0,-109.91+j*5,z+j+.91,26,1.81,.302,'marble')
        for s in [-1,1]:pl.beam((13.4*s,-114+j*5,z+j+.29),(13.4*s,-109+j*5,z+j+1.42),.83,.63,'granite')
    g.box(0,-98,7.81,26,3.4,.21,'stair')
    g.box(0,-92,7.97,19,9.1,.036,'marble')
    # 铭石及入口水平线
    circle(g,0,-168,z+.27,6.04,'stone2',.07)
    pl.box(0,-168,z+.2,10.4,3.65,.41,'granite')
    if STAGE>=4:planting.stone(pl,gr,c)
    else:pl.ball(0,-168,z+1.43,4.7,1.64,1.69,'sand',16,8,.28,.095)
    for i in range(3):bands.arcb(0,-151,34+i*1.04,34.28+i*1.04,236,304,z+.233,.028,'charcoal',49)
    for s in [-1,1]:
        for j in range(0 if STAGE>=17 else 11):
            x=(18.7+j*4.4)*s;y=-179
            if j<5:bands.box(x,y,z+.225,2.2,1.57,.08,'granite',s*(-15 if j==0 else 0))
    # 南面对景：纵向篱字、六组台阶、两外侧深色带
    for i,ch in enumerate('信敏廉毅'):
        y=-205-i*16.77
        if STAGE>=5:
            import seal
            seal.hedge(c,ch,y)
            continue
        glyph('明德 · '+ch,ch,(0,y,height(0,y)+1.12),10.04,11.44,1.19,'bush' if STAGE>=4 else 'hedge',c,flat=True,font='msyhbd.ttc')
        # 使顶面平行于草坡
        obj=c.objects[-1]
        if obj.get('文字')==ch:obj.rotation_euler.x=math.atan(4.8/68)
    surface(g,rect(0,-230,17.5,68),.072,'lawn',4)
    for s in [-1,1]:
        row('S1',(s*8.2,-259),(s*8.2,-201),9.7,(3.8,5.9),'香樟',.14,.75)
        row('S1',(s*25.3,-261),(s*25.3,-201),11.6,(5.8,7.5),'香樟',.19,.78)
        if STAGE>=17:continue
        for j in range(6):
            y=-264+68/6*j;z0=4.8*j/6
            # 以台阶与休息平台构成上坡动线，兼容连续场地
            stair(pl,Frame(14.7*s,y,z0),10.45,2.98,.13,.8,5)
            pl.box(s*14.7,y+7.135,z0+.235,10.43,8.4,.7,'marble')
            pl.box(s*22.0,y+5.668,z0+.11,4.04,11.37,.77,'brown')
            for k in [0,1,2,3]:bands.box(s*22.0,y+.37+k*.79,z0+.865,4.07,.57,.052,'stone2')
            for x in [9.25,20.03,24.14]:
                pl.beam((x*s,y,z0+.32),(x*s,y+11.4,z0+.98),.26,.56,'stone')
        for j in range(6):light(curbs,19*s,-259+j*11.2,height(19*s,-259+j*11.2)+.43,4.7,'park')
        # 近轴的两片草坪与彩叶花纹
        for j in range(0 if STAGE>=4 else 8):
            x=(77+19*cos(j*pi/4))*s;y=-229+15*sin(j*pi/4)
            h=height(x,y)
            gr.ball(x,y,h+.42,9.6,4.7,1.17,'wine' if j%3 else 'bush',12,5,0,.12)
    if STAGE>=4:planting.flanks(gr)
    if STAGE<17:g.box(0,-266,0,50,4,.195,'stair')
    g.box(0,-194,z,50,4,.23,'stair')
    g.finish('明德 │ 教学庭院和铺装',c);pl.finish('明德 │ 六段对阶和铭石',c,bevel=.034);bands.finish('明德 │ 同心嵌石与地缝',c)
    if STAGE<10:pools.finish('明德 │ 两侧阶梯水池',c)
    gr.finish('明德 │ 彩叶绿篱',c,bevel=.064);curbs.finish('明德 │ 园灯',c)
def entrance():
    z=.231
    g=Mesh();yard=Mesh();flowers=Mesh();c=group('S1','04 门前庭院')
    g.arcb(0,-405,61.6,104,27,153,.057,.169,'marble',112)
    g.box(0,-296,.075,53,30,.196,'marble')
    for r in [63,68.3,74.5,81.3,88.46,94.6,101.6]:
        g.arcb(0,-405,r-.24,r+.23,27.1,152.9,z,.035,'stone',112)
    for i in range(43):
        a=27+3*i;fr=Frame(0,-405,z,a-90)
        fr.box(g,0,82,.002,.077,40,.026,'granite')
    for i in range(13):
        x=(i-6)*3.84;g.box(x,-294,.271,.057,24,.029,'stone')
    for s in [-1,1]:
        # 临街草坪。外界仅保留道路及绿色缓冲
        for j in range(4):
            a=37.5+j*10 if s>0 else 142.5-j*10
            x,y=polar(0,-405,85.3,a)
            bed(yard,x,y,.253,9.2,3.15,.97,'hedge',a-90)
            x,y=polar(0,-405,88.85,a)
            bed(yard,x,y,.239,11.1,1.58,.52,'wine',a-90)
            light(yard,*polar(0,-405,104.45,a),.16,6.15,'road',a)
        for j in range(6):
            a=(49+6.7*j if s>0 else 131-6.7*j)
            x,y=polar(0,-405,65,a)
            bed(yard,x,y,z,4.87,2.97,.63,'hedge',a-90)
            if j<5:plant('S1',*polar(0,-405,109,a),R.uniform(7.6,9.8),'香樟',aspect=.89)
        bed(yard,18.2*s,-342,.057,7.42,4.35,1.69,'hedge',-14*s)
        for j in range(5):plant('S1',s*(2.5+j*3.13),-342+.04*j,3.4,'香樟',aspect=1.45)
        for j in range(5):
            if STAGE>=4:continue
            yard.box(s*(3+j*2.2),-348.29,.23,.54,.33,.33,'steel')
            yard.box(s*(3+j*2.2),-348.3,.56,.53,.32,.064,'led')
        for j in range(9 if STAGE<9 else 0):
            yard.cylinder(s*(.91+j*1.36),-311,.26,.16,.75,'granite',12,.15)
            yard.cylinder(s*(.91+j*1.36),-311,.82,.165,.063,'gold',12)
        for i in range(4):
            ax=38*s;ay=-281-i*8
            if i<2:bed(yard,ax,ay,.03,10,4,.94,'hedge')
    if STAGE>=4:planting.threshold(flowers)
    for i in range(0 if STAGE>=4 else 26):
        t=(i-12.5)/12.5
        flowers.ball(t*18,-354.8+2.1*cos(pi*t),.29,1.57,2.53*(1.21-.82*abs(t)),.44,'wine',8,4,0,.1)
    g.finish('南门 │ 弧形前场与石缝',c);yard.finish('南门 │ 花台与灯柱',c,bevel=.073);flowers.finish('南门 │ 校名花境',c)
def run():
    zhishan();mingde();entrance()

