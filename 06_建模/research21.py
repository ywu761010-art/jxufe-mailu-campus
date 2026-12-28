"""北区实训大楼和食堂西弧。F139/152/153/154 是私人参考编号，无照片依赖。"""
from fieldtools15 import *
from datum21 import X,Y,ANGLE,HALF,NORTH,SOUTH,RADIUS,ROOF,TOP,LEVELS,layout,CANTEEN
F=Frame(X,Y,5.55,ANGLE)
REF='F139 F152 F153 F154'
OUTLINE='四张照片的远景在实训地块方向。弧形玻璃转角、透空上沿、横向分带和浅色高肋可见。楼名据位置推断。'
HIDDEN='未见背面及屋顶平面。内侧、屋面退距、层高和幕墙分格数按体量估计。'
PROTOTYPE='南面低层按 N02_05 校方效果图推演，开口、楼梯和玻璃门均未在近照中核准。'
palette.update(dict(
  sky21='49759e',north21='597c9c',corner21='5c8cba',shadow21='365478',inset21='29415f',
  base21='5b636c',fog21='93a2b3',haze21='6e96bd',cap21='d0d6da',light21='f1f1e9',
  fin21='e5e8e5',line21='8493a3',joint21='364355',spandrel21='3e5873',jamb21='243346',
  trim21='b1bec9',flag21='9eabad',roof21='a4a9a6',pave21='b3b5b4',low21='465660',
  window21='284357',soffit21='dad8d1',warm21='9a8e79',sink21='74818d',stone21='83817b'))
def prepare():
    import plan
    u=update('N4.01',21,REF+' N02 N02_05 N04 N07 N09 ND21 I01',
        '校方报道实训楼暑期交付。按四个方向远景推定西面形态，重画蓝玻、浅肋、转角和透空顶框。南面悬挑与连续凹口保留设计依据',
        '远景楼体归属、基底、总高、分格和转角半径估计。设计层数非实测，南入口仅用方案。东、北立面、顶面和室内关系未核',
        'I21 I22 I23 I24 I25 I26 I27 I28 I29 I30 B21 B41 B45 B46 D09 F10 R09','施工时相与交付分开，远景交叉比照，局部沿用校方设计')
    u.blocks.clear()
    for name,x,y,w,d,h,n in layout():
        u.b(name,*F.xy(x,y),w,d,h,n,ANGLE,'digital','sky21','roof21',14.17 if name=='上层连体' else 0)
    u.floors='公开设计地上六层，屋面透空框独立'
    o=stage.items['N1.02']
    update('N1.02',21,'F150 F151 F152 G28_07',
        o['obs']+'。重查东角与食堂的视线，在 L16 前留空一格，保留停车线',
        o['est']+'。车辆只作尺度示意，视线与停车位置不代表现场固定状态',
        'F01 D18 L16 B39 B41 I21 I22 I33','南侧实景与校方照片，东角跨楼对照')
    c=update('N1.03',21,'F150 F152 F153 F154 U22 OSM I01',
        '三层弧面、超市、独窗小檐和右侧外梯。西端白框与工商楼东端间可见间隔。保持原圆心、半径和东端，仅收短西弧及重新分配西半窗格',
        '西端按跨楼取景估计，与旧地图节点有偏差。檐高、窗数、屋后及内弧、建筑面积与室内仍未核。东端楼梯保持原版',
        'B39 B41 B45 B46 B47 B48 I21 I22','现场四图互校，地图约束外弧')
    c.blocks[0].ab=CANTEEN
    c.blocks[0].poly=plan.ring(*CANTEEN)
    for k in ('N4.05','N4.09'):
        w=stage.items[k]
        update(k,21,'N01 N01_05 F128 F130 U21',w['obs']+'。补通向道路的共厅灰砖前坪和路缘',
              w['est']+'。灰砖路取同区常规入口做法，前坪轮廓和进深估计，不能以一栋照片确认新楼入口',
              'R26 V47 I31 I32',w['grade']+'，入口路依据使用者说明类推',home=True)
    t=stage.items['N1.01']
    update('N1.01',21,'F139 F140 F148 F149',t['obs']+'。南翼东端与实训楼按同一视角复查，补东侧近树冬枝和北面路侧白线车位',
        t['est']+'。树种不明，远处白框楼的对应关系据方位推断','B21 I30 I34',t['grade'])
def planting(trees):
    # 早期 N4 树点有一株在新挑檐边。以脚下绿带为界，留出挑檐。
    for a in trees.plantlog:
        if a[-1] in ('N1 · 香樟 021','N1 · 香樟 022'):
            obj=bpy.data.objects[a[-1]]
            num=21 if a[-1].endswith('021') else 22
            from forecourt21 import bare
            obj.data=bare(num)
            obj.name=f'N1 · 东侧落叶乔木 {num:03}'
            a[1]='落叶乔木';a[-1]=obj.name
            obj['核冬枝']='F139 东侧枝条可见，种类未知。'
        elif a[-1] in {'N1 · 香樟 '+str(i).zfill(3) for i in (8,9,10,11)}:
            from spire16 import A
            x={8:-29.14,9:-36.96,10:-47.82,11:-52.08}[int(a[-1][-3:])]
            slide(a,*A.xy(x,-13.121))
        if a[0]!='N4':continue
        x,y=local(F,*a[2:4])
        if abs(x)<35.55 and -30<y<28.8:
            slide(a,*F.xy(-36.31,-29.16))
    # 按 F152 见到的树列补三处树冠，户外样本无法确认树种。
    from campus16 import C
    for x,h in [(16.312,7.943),(49.984,8.256),(55.413,7.366)]:
        o=trees.plant('N1',*C.xy(x,-20.038),h,aspect=.835,sep=1.12)
        if o:o['参考']='F152 · 树位、树种、冠幅均按前景估计。'
def finish(sc):
    import forecourt21
    forecourt21.add()
    sc['北区实训楼']='校方提及暑期交付。蓝玻楼身份据地块及四个方向的远景推定。门厅只参考公开方案，楼层及尺度未实测。'
    sc['三食堂西端']='工商楼东缘和食堂端框可同时看到。西端角度按照片估计，OSM 校核线保持原位。'
    for k in ('sky21','north21','corner21','haze21','shadow21','inset21','spandrel21','window21'):
        if k not in materials:continue
        b=mat(k).node_tree.nodes.get('Principled BSDF')
        b.inputs['Roughness'].default_value=.154
        b.inputs['Metallic'].default_value=.28
        b.inputs['Specular IOR Level'].default_value=.436
        b.inputs['Emission Color'].default_value=b.inputs['Base Color'].default_value
        b.inputs['Emission Strength'].default_value=.286 if k not in ('window21','inset21','spandrel21')else .077
def panel(a,b):
    x,y=a;u,v=b
    return F.sub((x+u)/2,(y+v)/2,0,math.degrees(math.atan2(v-y,u-x))),math.dist(a,b)
def section(g,p,z,h,material,top):
    g.prism([F.xy(*a)for a in p],F.z+z,h-z,material,top)
# 西南角玻璃沿实际弧线分成窄板。背面的内退按简化屋面处理。
SW=arc(-29.4,-22.9,RADIUS,180,270,5)
NW=arc(-29.4,23.15,RADIUS,90,180,5)
def volume(u):
    g,r=Mesh(),Mesh()
    # 主体实心墙退在外玻璃内面。门厅上方高差与西南跨挑出部分分开生成。
    west=[(-34,-10.5),*SW,(-9.8,SOUTH),(-9.8,-23.49),(22.55,-23.49),(22.55,-10.5)]
    section(g,west,9.334,ROOF,'shadow21','roof21')
    F.box(g,4.575,-25.495,19.112,28.75,4.01,ROOF-19.112,'inset21','roof21')
    F.box(g,28.275,-19,.073,11.45,17,ROOF-.073,'shadow21','roof21')
    north=[(-34,12.25),(34,12.25),(34,NORTH),*NW]
    section(g,north,.066,ROOF,'shadow21','roof21')
    for x in (-23.75,23.75):F.box(g,x,.875,.072,20.5,22.75,ROOF-.072,'shadow21','roof21')
    F.box(g,0,.875,.086,27,22.75,14.084,'cap21','flag21')
    F.box(g,0,.875,14.17,14,22.75,ROOF-14.17,'shadow21','roof21')
    F.box(g,-6.612,-16.827,.213,50.1,12.654,9.121,'base21','base21')
    # 西端架空的石墙，两面板缝可分别修改。
    F.box(g,-31.069,-15.774,.185,5.73,9.976,9.149,'base21')
    for n in range(1,11):
        t=.21+n*.831
        F.box(r,-33.95,-15.774,t,.038,9.982,.017,'joint21')
        F.box(r,-31.069,-20.786,t,5.746,.036,.017,'joint21')
    for j in range(1,8):F.box(r,-33.951,-20.76+1.247*j,.219,.04,.015,9.08,'joint21')
    for j in range(1,5):F.box(r,-33.949+1.146*j,-20.765,.227,.015,.063,9.05,'joint21')
    piece(u,g,'01 组合体量','六层、南悬挑、西侧弧角和两道内退',src='N02 N02_05 I01 '+REF,limit=HIDDEN+PROTOTYPE)
    piece(u,r,'02 西侧石墙','西端灰墙横缝和转角',src='F152 N02_05',limit='照片树荫下有大块灰色区域，材料、板缝和范围估计。')
def curtain(u):
    # p→q 局部的 -Y 为外侧，法向沿转角连续旋转。钢框收边与下方玻璃分层。
    skin,grid,web,corner,edge,inner,back=(Mesh() for _ in range(7))
    def row(p,q,start,stop,n,seed=0,side='W',last=False):
        f,length=panel(p,q);pitch=length/n
        front=side in ('W','S','C')
        a=corner if side=='C' else skin if front else back
        b=corner if side=='C' else grid if front else back
        c=web if front else back
        isopen=stop==6
        lo,hi=LEVELS[start],LEVELS[stop]
        width=.215 if side=='C' else .291 if front else .204
        depth=.454 if front else .286
        for i in range(n):
            x=pitch*(i+.5)-length*.5
            for j in range(start,stop):
                z=LEVELS[j];h=LEVELS[j+1]-z
                # 相邻几片同色，再用少量嵌窗打断长反射带。
                a0=(seed+i)//4
                colors=('sky21','corner21','sky21','sky21','north21','corner21','sky21','north21')
                tone=colors[(a0+(0 if j<4 else 1))%8]
                if j<=1:tone='window21' if (i+seed)%3 else 'shadow21'
                if not front:tone='north21' if (seed+i+j//2)%5 else 'shadow21'
                f.box(a,x,-.037,z+.025,pitch+.008,.105,h-.044,tone)
                f.box(a,x,-.106,z+.058,pitch+.007,.049,.556,'spandrel21'if j else 'base21')
                f.box(b,x,-.151,z+.636,pitch+.012,.07,.049,'joint21')
                f.box(b,x,-.144,z+h*.601,pitch+.012,.075,.041,'joint21')
                if ((j+seed+i)%11 in (3,4) or (j==5 and i%7==3)) and front and j>=2:
                    window=pitch-width-.083
                    f.box(a,x,-.115,z+h*.603,window,.057,1.246,'haze21'if (j+i)%3 else 'shadow21')
                    for s in [-1,1]:f.box(b,x+s*(window-.043)*.5,-.154,z+h*.596,.052,.063,1.246,'joint21')
                    f.box(b,x,-.181,z+h*.596+1.225,window,.07,.048,'joint21')
            if i%2==0:
                f.box(b,x,-.139,lo,pitch*.99,.147,.134,'trim21')
        for i in range(n+int(last)):
            x=-length*.5+i*pitch
            f.box(b,x,-depth*.408,lo,width,depth,hi-lo,'cap21')
            f.box(b,x,-depth*.928,lo+.056,width+.017,.048,hi-lo-.027,'fin21')
            if isopen:
                # 透空顶框。不开玻璃、不用天空色贴片封孔。
                f.box(c,x,-depth*.408,hi,width,depth,TOP-hi-.076,'cap21')
                f.box(c,x,-depth*.928,hi,width+.017,.048,TOP-hi-.079,'light21')
                if i%3==0:
                    f.box(c,x,.594,hi+.067,width-.046,1.22,.166,'flag21')
        for j in range(start,stop+1):
            z=LEVELS[j]
            f.box(b,0,-.143,z-.092,length+.052,.363,.143 if j not in (0,2,6) else .19,'cap21')
            f.box(b,0,-.33,z-.094,length+.049,.054,.118,'fin21')
            f.box(b,0,-.211,z-.161,length+.038,.20,.064,'joint21')
        if isopen:
            f.box(c,0,-depth*.409,TOP-.164,length+.068,depth+.021,.165,'fin21')
            f.box(c,0,-depth*.386,TOP-.204,length+.052,depth,.041,'line21')
            f.box(c,0,-.062,hi-.04,length+.082,.447,.16,'light21')
    # 西侧由底座、长玻璃带、两处转弯组成。底座前两层的灰墙不重复覆玻璃。
    row((-34,23.15),(-34,-10.5),0,6,18,3)
    row((-34,-10.5),SW[0],2,6,7,21)
    for chain in [SW,NW]:
        for j,(a,b)in enumerate(zip(chain,chain[1:])):row(a,b,2 if chain is SW else 0,6,1,28+j,'C')
    row(SW[-1],(-9.8,SOUTH),2,6,11,33,'S')
    row((-9.8,SOUTH),(18.95,SOUTH),4,6,16,44,'S',True)
    row((18.95,SOUTH),(18.95,-23.49),4,6,2,60,'S',True)
    row((18.95,-23.49),(22.55,-23.49),2,6,2,62,'S')
    row((22.55,-23.49),(22.55,SOUTH),1,6,2,64,'S')
    row((22.55,SOUTH),(34,SOUTH),0,6,6,66,'S')
    row((34,SOUTH),(34,NORTH),0,6,30,70,'E')
    row((34,NORTH),NW[0],0,6,34,93,'N')
    # 门厅背后的玻璃槽与挑出的一层玻璃廊分开。廊下保留连续净空。
    row((-9.8,SOUTH),(-9.8,-23.49),2,4,2,90,'S',True)
    row((-9.8,-23.49),(18.95,-23.49),2,4,16,97,'S',True)
    for s in (-1,1):
        xx=s*10.25
        for j in range(3,6):
            for p,q,n in [((s*13.5,-10.5),(s*13.5,12.25),12),((s*7,12.25),(s*7,-10.5),12),
                          ((s*7,-10.5),(s*13.5,-10.5),4),((s*13.5,12.25),(s*7,12.25),4)]:
                f,length=panel(p,q) if s==-1 else panel(q,p)
                glazing(inner,f,0,-.041,LEVELS[j]+.595,length-.135,3.653,'north21',n,2,'trim21',.078)
                f.box(inner,0,-.077,LEVELS[j]+.491,length-.133,.24,.118,'cap21')
        # 天井地面有水坡的正常收边。未推断内部房间。
        F.box(inner,xx,.875,14.165,6.446,22.638,.074,'sink21')
        for y in (-8.83,10.51):F.box(inner,xx,y,14.229,4.93,.291,.044,'joint21')
    for s in (0,1):
        for x in (-15.3,15.3):
            F.box(edge,x,(-10.57,12.31)[s],LEVELS[6]-.015,3.61,.279,.131,'cap21')
    for g,lay,title,ref,limit in [
        (skin,'03 蓝玻','西侧和南侧玻璃及可开启窗格',REF+' N02_05',OUTLINE+PROTOTYPE),
        (grid,'04 白肋','高肋、分层浅线和深色细横框',REF,'分格间距取自图像中重复节奏。楼层位置估计。'),
        (web,'05 透空檐架','白色框柱和连续顶梁',REF,'顶框高度由邻楼估计，柱数由透视间距估计。'),
        (corner,'06 玻璃角','两端弧形转折',REF+' N02_05','西南角圆弧在照片中可辨，西北转角、半径和拼片数量估计。'),
        (back,'07 估算面','背向校园的外立面和顶框','I01 N02',HIDDEN),
        (inner,'07 估算面','两条凹入顶院的玻璃和基面','N02 I01',HIDDEN),
        (edge,'07 估算面','内退压顶','I01',HIDDEN)]:
        piece(u,g,lay,title,src=ref,limit=limit)

def podium(u):
    g,t,k,r,b,d=(Mesh()for _ in range(6))
    # 效果图中左下角是通高灰空间，右侧次层有蓝玻璃挑廊。
    F.box(g,8.295,-25.775,4.728,28.51,6.052,9.438,'shadow21','roof21')
    for p,q,n in [((-5.96,-28.801),(22.55,-28.801),16),((-5.96,-22.749),(-5.96,-28.801),4),
                  ((22.55,-28.801),(22.55,SOUTH),1)]:
        f,length=panel(p,q)
        w=length/n
        for i in range(n):
            x=(i+.5)*w-length*.5
            glazing(g,f,x,-.02,4.796,w,9.138,'sky21'if i%7 else 'north21',1,4,'joint21',.063)
            f.box(g,x-.5*w,-.141,4.732,.152,.314,9.411,'trim21')
            f.box(g,x,-.12,9.274,w,.115,.41,'spandrel21')
        for z,h in [(4.691,.278),(9.293,.188),(13.86,.338)]:
            f.box(g,0,-.115,z,length+.181,.411,h,'cap21')
            f.box(g,0,-.317,z+.041,length+.185,.102,.044,'joint21')
    for j in (-1,1):
        x=6.4+j*15.915
        F.box(t,x,-23.906,14.23,.262,1.,4.873,'base21')
    F.box(t,5.58,-23.755,14.212,32.959,.634,.181,'base21')
    # 通高柱架 + 悬挑柱帽，底部石材包边。
    for i,x in enumerate((-29.093,-21.58,-14.11,-6.51,.895,8.311,15.711)):
        z=9.335 if i<4 else 4.733
        F.box(t,x,-25.748,.39,.502,.542,z-.386,'trim21')
        F.box(t,x,-25.748,.353,.674,.702,.402,'base21')
        F.box(t,x,-25.748,z-.266,.644,.698,.255,'cap21')
        for dx in (-.194,.194):F.box(t,x+dx,-26.023,.669,.038,.047,z-.891,'line21')
    # 开放端天花倒角、板缝和嵌灯。
    F.box(t,-17.603,-25.631,9.204,23.332,3.733,.133,'soffit21')
    for j in range(13):
        F.box(t,-28.8+j*1.848,-25.636,9.18,.047,3.675,.036,'line21')
        F.cyl(t,-28.27+j*1.821,-26.694,9.165,.11,.051,'led',12)
    F.box(t,-21.133,-23.156,5.795,13.334,.087,3.427,'low21')
    for i in range(25):
        F.box(t,-27.957+.946*i,-23.257,.495,.09,.145,8.709,'jamb21')
    for j in range(2):
        glazing(t,F,-17.109,-23.216,.505+4.233*j,21.98,4.066,'window21',12,2,'line21',.063)
    # 门前平台及两侧大玻璃。没有实拍支持门上校名或标志，保留无字檐口。
    F.box(k,8.193,-24.402,.266,28.06,3.579,4.478,'window21')
    for x,w in ((-1.883,7.901),(17.706,7.548)):
        glazing(k,F,x,-26.278,.523,w,4.014,'window21',5,2,'trim21',.074)
    F.box(k,7.932,-26.557,4.25,13.481,1.873,.195,'cap21')
    F.box(k,7.932,-27.453,4.113,13.427,.231,.184,'low21')
    F.box(k,7.93,-26.289,.46,11.969,.174,3.841,'inset21')
    for i in range(4):
        x=3.414+i*3.003
        glazing(k,F,x,-26.412,.521,2.971,3.612,'window21',2,1,'trim21',.095)
        for s in (-1,1):
            xx=x+s*.227
            F.rod(k,(xx,-26.688,1.254),(xx,-26.688,2.25),.025,'cap21',7)
            for z in (1.275,2.226):F.rod(k,(xx,-26.682,z),(xx,-26.465,z),.024,'cap21',6)
    F.box(b,-3.011,-25.05,.06,51.232,5.693,.461,'pave21')
    F.box(b,7.931,-28.155,.063,16.111,2.19,.452,'pave21')
    stair(b,F,16.122,1.353,.161,.354,3,'pave21',x=7.93,y=-30.601)
    for s in (-1,1):
        F.box(b,7.93+s*8.214,-29.305,.162,.321,2.611,.583,'stone21')
    for j in range(16):F.box(b,.424+j,-28.028,.508,.016,2.369,.014,'stone21')
    # 西侧窄边和门前铺地以 R42、R50 路缘为限。
    slab(d,F,0,-30.048,66.431,5.301,.161,'pave21')
    slab(d,F,-35.643,-.731,3.247,63.85,.164,'pave21')
    for i in range(42):
        F.box(d,-35.483,-31.74+1.51*i,.161,3.159,.027,.011,'stone21')
        F.box(d,-34.241,-31.74+1.51*i,.166,.416,1.483,.016,'stone21')
    for i in range(53):
        F.box(d,-32.761+1.246*i,-30.011,.158,.012,5.268,.012,'stone21')
    for i in range(5):F.box(d,-.193,-32.32+1.064*i,.161,66.112,.018,.011,'stone21')
    for x in (-27.344,-13.12,23.468,30.663):
        F.box(d,x,-29.462,.17,5.681,1.829,.318,'stone21')
        F.box(d,x,-29.44,.488,5.392,1.639,.092,'holly15')
        for j in range(6):bush(d,F,x-2.275+j*.912,-29.422,.518,.612,.61,'olive15'if j%3 else'holly15',j)
    # 正门两侧靠墙的深灰带。
    for side in [-1,1]:
        F.box(b,7.93+side*13.776,-27.217,.502,10.576,1.034,.028,'stone21')
    # 西廊下靠墙窗。设备墙实体与外窗彼此错开。
    for i in range(3):
        q=F.sub(-34,-6.87+i*10.257,0,-90)
        q.box(r,0,-.221,.071,5.578,.574,.281,'base21')
    for a,title,ref in [(g,'挑出窗盒与转角','N02_05'),(t,'通高柱架、灰空间和檐底','N02_05'),
                         (k,'入口玻璃门、把手与上檐','N02_05'),(b,'门厅平台与前阶','N02_05'),
                         (d,'沿路铺地、植槽及石材分缝','I01 F152 N02_05'),(r,'西侧柱脚','F152 N02_05')]:
        piece(u,a,'08 入口与外沿',title,src=ref,limit=PROTOTYPE)
def rooftop(u):
    g,b=Mesh(),Mesh()
    # 以低轮廓估排，屋顶设备不伸到可见的透空带上。
    for x,y,w,d in [(0,19.931,58,12.46),(0,-16.618,58,11.376),(-23.49,.767,18.922,22.91),(23.495,.767,18.917,22.91),(0,.86,13.7,22.71)]:
        F.box(g,x,y,ROOF-.002,w,d,.061,'roof21')
        n=round(w/2.87);m=round(d/3.02)
        for j in range(n+1):F.box(g,x-w/2+j*w/n,y,ROOF+.052,.026,d,.019,'flag21')
        for j in range(m+1):F.box(g,x,y-d/2+j*d/m,ROOF+.056,w,.026,.018,'flag21')
    for s in (-1,1):
        q=F.sub(21.452*s,.239)
        q.box(b,0,0,ROOF+.06,6.926,8.116,1.34,'flag21','cap21')
        roofedge(b,q,6.91,8.126,ROOF+1.398,'fin21',.143,.1)
        for j in range(6):q.box(b,0,-4.114,ROOF+.274+j*.156,4.421,.136,.064,'joint21')
        for j in (-1,1):
            f=F.sub(13.693*s,.23+j*17.87)
            hvac(b,f,7.333,3.814,ROOF+.06,4)
            for i in (-1,1):
                for r in range(6):f.box(b,0,i*2.,ROOF+.213+.189*r,7.572,.088,.067,'trim21')
    for m,label in [(g,'屋面拼缝和天井口'),(b,'两处低短核、设备和屏风')]:
        piece(u,m,'09 屋面估算',label,src='I01 N02 N02_05',limit=HIDDEN+'本组屋面构件的形式与数量均是示意。')
def build(u):
    assert abs(u.base-5.55)<.01
    volume(u);curtain(u);podium(u);rooftop(u)
