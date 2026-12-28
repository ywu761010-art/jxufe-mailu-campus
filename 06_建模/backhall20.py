"""从北段看台望向二食堂一侧。F095 白楼按方位及 I01 两只屋面亮点推定归属。
不改面向商业街的门头、估高或层数。只单独拟合东翼的沿街上排小窗、两组细窗和后部屋面高差。
"""
from eaves20 import *
import halls14
SRC='F095 I01 F105 P20_09'
NOTE='与看台、场角、后排宿舍和楼顶箱体的方位吻合，白楼归属仍为推定。窗数、檐高、背后进深及被挡的底层估画。'
HIGH=20.89
palette.update(dict(whiteC20='e4e4de',viewC20='293139',blackC20='21272b',casingC20='8c8d87',
                    steelC20='a7a9aa',basinC20='898c8e',tileC20='c7c8c7',shadeC20='aeaeaa',ductC20='c0bdb7'))
def prepare():
    k='S6.04';v=stage.items[k]
    update(k,20,SRC,v['obs']+'。场边视角另补东侧近墙细窗、挑台、屋顶亮色箱体',
           v['est']+'。'+NOTE,'W37 W57 W60','西面有实景。东侧据 F095 相对位置推定，不能据此认定楼名或新增楼层')
def build(u,f):
    core=Mesh();pier=Mesh();win=Mesh();r=Mesh();equipment=Mesh()
    # 窗台和顶亮向内退到较深的玻璃面，上层通风窗不代表一个完整楼层。
    edges=(-14.992,26.166)
    narrow=(-.13,2.902,5.972,9.706,12.836,15.995)
    windows=[]
    for x in (-13.08,-7.427,-2.985,11.799,16.812,21.805):
        windows.append((x,2.591,14.778,2.292))
    windows=[p for p in windows if not -.948<p[0]<9.]
    for x in narrow[:3]:windows.append((x,1.223,14.778,2.292))
    for x in (-13.08,-7.427,-2.985,21.805):windows.append((x,2.591,10.866,2.421))
    for x in narrow:windows.append((x,1.221,10.866,2.421))
    for x,w in ((-13.141,1.67),(-8.379,1.357),(-5.661,2.166),(-2.475,2.171),
                (1.888,1.221),(4.894,1.251),(7.884,1.248),(12.259,2.17),(15.731,2.002),(18.632,1.255)):
        windows.append((x,w,18.162,1.479))
    for x in (-12.718,-7.482,-3.071,2.847,6.558,13.901,18.958,23.408):
        windows.append((x,2.06,2.254,3.207))
    wall(core,f,*edges,.136,HIGH-.203,.448,windows,'whiteC20',-.456)
    for i,(x,w,z,h)in enumerate(windows):
        n=1 if w<1.5 else 2
        framed(win,f,x,w,z,h,n,-.253,1,'blackC20'if i%3 else 'viewC20','casingC20',.054,False)
        f.box(win,x,-.393,z-.093,w+.058,.279,.097,'shadeC20')
        if z<17.22:f.box(win,x,-.301,z+h*.683,w,.087,.051,'casingC20')
        if n>1 and z<17:
            f.box(win,x-.524,-.31,z+1.612,.061,.071,.655,'casingC20')
        elif w>2 and z>=18:f.box(win,x-.328,-.309,z,.053,.078,1.479,'casingC20')
    # 两组三联窄窗和短阳台，靠北一组挑出台面。低层照片被树和围网挡住。
    for x in (-1.445,7.577,18.983):
        f.box(pier,x,-.619,9.861,.661,.438,7.276 if x<9 else 3.992,'whiteC20')
    f.box(pier,3.141,-.596,17.015,9.787,.497,.767,'whiteC20')
    f.box(pier,13.234,-.887,13.385,10.64,1.271,.438,'tileC20')
    guard(equipment,f,[(7.918,-.441,13.83),(7.918,-1.49,13.83),(18.511,-1.49,13.83),(18.511,-.442,13.83)],.914,'steelC20',1.427,2,.026)
    for x in (-1.512,7.748):
        f.cyl(pier,x,-.913,7.688,.069,12.728,'ductC20',9)
        for i in range(6):f.cyl(pier,x,-.913,8.524+2.036*i,.083,.047,'casingC20',8)
    f.box(pier,5.711,-.521,9.316,41.347,.682,.33,'tileC20')
    for x,h in ((-6.039,13.733),(-2.088,13.734),(3.77,13.782),(5.827,10.131)):
        halls14.air(equipment,f,x,-.778,h)
    # 北端与整体玻璃厅翼接合处的窄跨处于树后，按屋面转折收边。
    f.box(pier,29.084,-.138,.126,5.794,.262,16.241,'shadeC20')
    for h in (2.1,6.871,11.795):
        framed(win,f,28.894,3.472,h,2.989,3,-.313,2,'viewC20','ductC20',.067)
    f.box(core,5.584,14.675,16.631,41.122,29.35,HIGH-16.932,'whiteC20','basinC20')
    for s in (-1,1):
        x=-14.954 if s<0 else 26.131
        f.box(r,x,14.271,HIGH-.37,.156,30.372,.326,'tileC20')
    f.box(r,5.637,29.331,HIGH-.334,41.292,.425,.285,'shadeC20')
    f.box(r,5.635,-.119,HIGH-.54,42.428,2.029,.499,'tileC20')
    f.box(r,5.634,-.145,HIGH-.082,42.462,2.11,.116,'casingC20')
    for i in range(21):
        f.box(r,i*1.989-14.224,-1.142,HIGH-.483,.022,.023,.334,'casingC20')
    for i in range(2):
        x=1.172+i*.49
        ff=f.sub(x,2.615+i*3.725)
        ff.box(equipment,0,0,HIGH-.332,3.14,3.165,.539,'casingC20')
        ff.box(equipment,0,0,HIGH+.205,2.931,2.931,2.229,'steelC20')
        for j in range(4):
            ft=ff.sub(0,0,0,j*90)
            for k in range(3):
                for m in range(2):
                    a=(k-1)*.953;z=HIGH+.793+m*1.029
                    ft.rod(equipment,(a,-1.453,z),(a,-1.542,z),.421,'ductC20',12,.344)
                    ft.box(equipment,a-.474,-1.49,HIGH+.211,.029,.046,2.242,'basinC20')
            ft.box(equipment,0,-1.49,HIGH+1.308,2.993,.049,.042,'basinC20')
        ff.box(equipment,0,0,HIGH+2.425,2.985,2.985,.065,'basinC20')
    for mesh,ttl in ((core,'上排窗洞与后部错层'),(win,'深色连窗与两组三联细窗'),(pier,'门窗间壁柱与短挑台'),
                     (r,'后部檐线与分缝'),(equipment,'屋顶箱体、外机和短栏')):
        piece(u,mesh,'场边后墙 · 归属估计',ttl,.004,SRC,NOTE)
