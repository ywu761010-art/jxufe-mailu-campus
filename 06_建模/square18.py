"""至善广场外围的分段树列、方树池、条椅和开口。"""
from fieldtools15 import *
from student18 import P1,P2,W
palette.update(dict(cobble18='645d53',oak18='764437',bark18='673c2b',bord18='934f42',
       concrete18='817769',piedra18='85827b',gravel18='655f4d',cast18='3b4140',chalky18='dedbd1'))
SEAT=[(159.13,50.135),(164.522,44.982),(167.362,50.07),(172.248,44.717),
      (-11.112,50.232),(-19.506,50.268),(-11.743,44.972),(-27.615,50.271),
      (-35.567,44.971),(-43.5,50.243)]
PITS=[(q,50.43)for q in [155.217,163.439,171.376,187.53,195.59,203.641,211.4,219.76,
                          228.1,235.72,-55.41,-47.397,-39.48,-31.514,-23.389,-15.47,-7.42,9.41,16.79,24.753]]
PITS+=[(a,44.901)for a in (160.681,168.761,-15.327,-23.21,-39.774,-47.761)]
def loc(a,r=47.52):return polar(0,14,r,a)
def fr(a,r=47.52,z=7.8):return Frame(*loc(a,r),z,a-90)
def bench(g,f,pos):
    # 无靠背，两端各一石支墩，座面留条缝
    for s in (-1,1):
        f.box(g,.856*s,0,.243,.314,.54,.411,'concrete18')
        f.box(g,.856*s,0,.238,.322,.553,.084,'granite18')
        f.box(g,.856*s,0,.611,.335,.544,.043,'grill18')
        for k in (-1,1):f.box(g,0,.176*k,.583,1.968,.041,.084,'ink18')
    for k in range(-2,3):f.box(g,0,k*.111,.652,2.061,.104,.079,'oak18'if(k+pos)%3 else'bark18')
def vintage(g,f):
    f.cyl(g,0,0,.228,.165,.182,'cast18',10,.133)
    f.cyl(g,0,0,.41,.091,2.83,'iron15',12,.046)
    for r,h in ((.076,3.112),(.095,3.225),(.116,.719),(.102,.818)):
        f.cyl(g,0,0,h,r,.077,'cast18',10)
    f.cyl(g,0,0,3.271,.077,.24,'iron15',10,.141)
    f.cyl(g,0,0,3.482,.144,.218,'page15',12,.227)
    f.cyl(g,0,0,3.697,.311,.065,'cast18',12,.235)
    f.cyl(g,0,0,3.762,.235,.158,'iron15',12,.049)
    f.cyl(g,0,0,3.917,.046,.281,'cast18',8,.012)
    for a in range(4):
        t=f.sub(0,0,0,90*a)
        t.rod(g,(.135,0,3.424),(.246,0,3.711),.013,'soot15',8)
def fork(g,f,h=8.821):
    f.box(g,0,0,.268,.646,.639,.178,'stone15')
    f.box(g,0,0,.43,.466,.448,1.072,'granite18')
    for i in range(4):
        t=f.sub(0,0,0,90*i)
        t.box(g,0,-.234,.512,.344,.033,.875,'cast18')
        for s in (-1,1):
            t.box(g,s*.141,-.25,.562,.016,.039,.743,'pearl18')
            t.beam(g,(0,-.251,.719),(s*.095,-.251,.924),.019,.016,'pearl18')
            t.beam(g,(0,-.251,1.177),(s*.095,-.251,.924),.019,.016,'pearl18')
    f.box(g,0,0,1.457,.569,.567,.118,'stone15')
    for s in (-1,1):f.cyl(g,s*.108,0,1.562,.053,h-1.617,'cast18',10,.038)
    for i in range(6):f.box(g,0,0,1.64+i*(h-1.879)/5,.232,.082,.058,'frame18')
    for a in range(4):
        t=f.sub(0,0,0,90*a)
        t.rod(g,(0,0,h-.292),(.511,0,h+.066),.056,'cast18',10,.042)
        t.rod(g,(.499,0,h+.062),(1.499,0,h+.177),.042,'cast18',10,.029)
        t.box(g,1.429,0,h+.146,.715,.256,.076,'frame18')
        t.box(g,1.507,0,h+.118,.519,.201,.032,'page15')
def rim(u):
    g=Mesh();layer='环带与灯座'
    g.arcb(0,14,43.864,51.432,-227.,47.,8.014,.028,'cobble18',302)
    g.arcb(0,14,43.491,43.956,-227.,47.,8.015,.042,'bord18',302)
    g.arcb(0,14,51.426,51.62,-212.,-118.,7.856,.377,'piedra18',128)
    g.arcb(0,14,51.426,51.62,-62.,32.,7.856,.377,'piedra18',128)
    for q0,q1 in [(-224,-211),(-209,-187),(-171,-121),(-55,-8),(7,38)]:
        for i in (0,1):g.arcb(0,14,50.99+i*.215,51.018+i*.215,q0,q1,8.04,.006,'gravel18',38)
    # F041 门前灰色小块铺心，黄砖在两边
    W.box(g,.643,40.797,.195,2.726,11.35,.053,'cobble18')
    # 临近两块绿篱的开阔边与两棵树之间皆留出口。
    for i,(a,r)in enumerate(PITS):
        f=fr(a,r)
        f.box(g,0,0,.231,1.232,1.26,.039,'gravel18')
        for j in range(4):
            m=f.sub(0,0,0,j*90)
            m.box(g,0,.663,.243,1.447,.122,.131,'wash18')
    piece(u,g,layer,'深灰粗石、红砖边线和方树池',.006,'F039 F040 F043 F044 F045 F046 P21_09 U25')
    g=Mesh()
    for a in (156.35,169.728,191.15,214.329,234.752,-53.23,-34.161,-8.455,11.82,29.326):
        vintage(g,fr(a,45.395))
    for s in (-1,1):fork(g,Frame(s*13.616,-35.427,7.8))
    piece(u,g,layer,'树列间黑色小灯与南口分叉高灯',.006,'F040 F041 F043 F044 F045 L93_03 P21_09','高灯落点参考航拍扇面端角。近石后远灯的距离、安装批次与内圈灯具关系待核')
    for ix,(a,r)in enumerate(SEAT):
        g=Mesh();bench(g,fr(a,r),ix)
        piece(u,g,'树下条椅','树列短椅 '+str(ix+1).zfill(2),.01,'F039 F040 U25'if a>0 else 'F043 F044 U25','树列分段及椅数为估计。F045、F046 开阔段不设椅')
def rail(u):
    # 法学院 2026 年升旗仪式的栏柱、横挡、台阶与绿篱。背向部分按四方台的边线延拓。
    g=Mesh()
    for a in range(0,360,90):
        f=Frame(0,14,7.8,a)
        for s in (-1,1):
            for v in (2.59,3.277,4.,4.714,5.383):
                z=1.591-max(0,v-2.62)*.458
                f.box(g,1.188*s,-v,z-.267,.159,.157,1.037,'chalky18')
                f.box(g,1.188*s,-v,z+.693,.204,.195,.156,'wash18')
                f.cyl(g,1.188*s,-v,z+.84,.085,.094,'pearl18',8,.051)
                if v<=2.61:
                    f.box(g,1.871*s,-v,z+.147,1.314,.111,.393,'wash18')
                    f.box(g,1.871*s,-v,z+.714,1.314,.116,.113,'chalky18')
            f.box(g,2.576*s,-2.594,1.441,.179,.178,1.051,'chalky18')
            for h in (.238,.646):
                f.beam(g,(s*1.188,-2.59,1.593+h),(s*1.188,-5.382,.335+h),.094,.104,'chalky18')
    piece(u,g,'旗台石栏','白石方柱、矮板与沿阶两道扶栏',.012,'L93_01 L93_02 P21_09 P21_18 F041 F042','升旗现场可辨南侧踏步和栏板，余侧接续与节点估画')
def plants(trees):
    u=stage.newgroups['S1.P2'];g=Mesh()
    # 在已绘的广场树木内重排，不改变旧随机序列。
    pool=[r for r in trees.plantlog if r[0]=='S1' and 42.<hypot(r[2],r[3]-14)<56. and r[3]<53]
    for i,(a,r) in enumerate(PITS):
        xy=loc(a,r)
        row=min(pool,key=lambda s:dist(xy,s[2:4]));pool.remove(row)
        slide(row,*xy)
        o=bpy.data.objects[row[-1]];ratio=(7.565+(i%4)*.61)/row[4]
        o.scale*=ratio;o.scale.x*=.712;o.scale.y*=.712
        row[4]=round(row[4]*ratio,2)
        g.rod(o.matrix_basis@Vector((.0,.0,.21)),o.matrix_basis@Vector((.017,.012,1.56/o.scale.z)),.281*max(o.scale.x,o.scale.y),'lime15',12,.254*max(o.scale.x,o.scale.y))
    piece(u,g,'环带与灯座','树池内树干下段刷白',0,'F039 F040 F043 F044')
    for row in pool:
        x,y=row[2:4]
        if hypot(x,y-14)<53.82:
            theta=degrees(atan2(y-14,x))
            pos=loc(theta,60.66+1.88*sin(theta))
            if pos[0]<0 and pos[1]>31:pos=(pos[0]-6.706,28.635)
            slide(row,*pos)
    for row in trees.plantlog:
        if row[0]not in ('S1','S4'):continue
        x,y=row[2:4]
        if -150<x<-96 and 94<y<120:
            o=bpy.data.objects[row[-1]]
            o.scale.x*=.622;o.scale.y*=.622
            if row[1]=='水杉':slide(row,-145.03,101.822)
            elif -119.08<x<-117.84 and 113.3<y<114.34:slide(row,-117.512,104.862)
            elif row[1]=='竹':slide(row,-140.174 if x<-120 else -137.014,102.965)
            elif -120.28<x<-117 and y<106:slide(row,-116.936,100.687)
            elif -117.3<x<-115.5 and y<108:slide(row,-111.86,104.322)
            elif abs(x+124)<3.69:slide(row,(-128.876 if x<-124 else -119.142),y)
            elif pdist((x,y),P1)<1.998:slide(row,x,y+3.194)
        if -86.986<x<-50 and 30<y<102:
            o=bpy.data.objects[row[-1]]
            o.scale.x*=.61;o.scale.y*=.61
            if -85<x<-82 and 48.5<y<52:slide(row,-82.803,42.927)
            if abs(x+84.42)<1.71 and 76<y<96:slide(row,-81.562 if y>85 else -76.493,y+1.174)
            a,b=row[2:4]
            if pdist((a,b),P2)<1.727:slide(row,a-2.973,b-.97)
        if -150<x<-72 and 39<y<117 and row[1]=='香樟':
            t=Mesh();ob=bpy.data.objects[row[-1]]
            thick=max(ob.scale.x,ob.scale.y)
            t.rod(ob.matrix_basis@Vector((0,0,.08)),ob.matrix_basis@Vector((.021,.015,1.398/ob.scale.z)),.301*thick,'lime15',12,.263*thick)
            piece(u,t,'间隔石板路树干',row[-1]+' 下段',0,'F035 F037 F038')
    for i,(x,y,h)in enumerate([(-104.067,96.766,7.954),(-102.524,104.449,7.343),(-81.158,78.167,7.206),(-75.83,76.064,7.358),(-65.31,45.793,5.352),(-59.3,35.032,5.341)]):
        o=trees.plant('S4'if x<-90 else'S1',x,y,h,'香樟',aspect=.738,sep=2.779)
        if o:
            o.scale.x*=.742;o.scale.y*=.742
            g=Mesh()
            g.rod(o.matrix_basis@Vector((0,0,.094)),o.matrix_basis@Vector((.023,.01,1.381/o.scale.z)),.314*o.scale.z,'lime15',12,.285*o.scale.z)
            piece(u,g,'环带与灯座','石路树干下段 '+str(i+1),0,'F037 F038 F039 F040')
