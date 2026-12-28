"""菊圃路两侧的浅色门区。只有公开可见外观，不做室内和设备功能。"""
from fieldtools15 import *
import entry9
palette.update(dict(granite15='ceb89d',flax15='d5c5b0',walnut15='3f2e28',sandstone15='d8c2ac',
                    shadeG15='857d73',ash15='b9ab9c',silverG15='c7d1cc',mint15='81a58c',signred15='9d3646'))
def hall(g,t,f,w,d,h,screen=False):
    # 朝街为 -y。远离车道侧实体，临车道侧柱廊或钢窗。
    f.box(g,0,0,-.246,w,d,.344,'ash15','cool15')
    f.box(g,0,0,h-.472,w+(.373 if screen else .895),d+1.14,.532,'flax15')
    f.box(g,0,0,h-.549,w+(.342 if screen else .817),d+1.038,.083,'shadeG15')
    f.box(g,0,0,h+.048,w+(.381 if screen else .899),d+1.157,.043,'ash15')
    for j in [-1,1]:
        f.box(g,j*(w/2+(.124 if screen else .349)),0,h+.071,.11,d+1.068,.136,'ash15')
        f.box(g,0,j*(d/2+.466),h+.071,w+(.261 if screen else .689),.12,.136,'ash15')
    if not screen:
        f.box(g,.318,.641,.048,w-.925,d-1.479,h-.458,'granite15')
    for s in (-1,1):
        if not screen and s<0:f.cyl(g,-w*.431,-d*.415,.044,.219,h-.481,'flax15',24)
        if not screen and s<0:f.cyl(g,w*.078,-d*.414,.044,.208,h-.482,'sandstone15',24)
        face=f.sub(0,(-d/2-.017 if screen else -d/2+1.354)if s==-1 else d*.5,0,0 if s<0 else 180)
        if screen:
            glazing(t,face,0,0,.119,w-.14,h-.797,'sky15',max(4,round(w)),1,'silverG15',.083)
            face.box(t,0,-.143,.964,w-.083,.058,.139,'blue15')
            face.box(t,0,-.141,2.64,w-.102,.047,.054,'iron15')
        else:
            glazing(t,face,s*.73,-.017,.161,2.038,h-.976,'glass15',3,1,'white15',.077)
            face.box(t,.73*s,-.086,2.43,1.927,.097,.067,'pearl15')
            glazing(t,face,-s*1.766,-.009,.844,1.161,h-1.851,'sky15',2,1,'white15',.077,True)
        side=f.sub(s*(w/2+.014 if screen else w*.5-.462+s*.318),.003 if screen else .663,0,s*90)
        if screen:
            glazing(t,side,0,0,.142,d-.15,h-.718,'sky15',max(3,round(d)),1,'silverG15',.092)
            side.box(t,0,-.127,.994,d,.046,.146,'blue15')
        else:glazing(t,side,0,0,.671,d-2.105,h-1.602,'glass15',4,1,'white15',.065,True)
        for j in (-1,1):
            if screen:f.box(g,s*(w/2-.07),j*(d/2-.075),.046,.171,.179,h-.528,'cool15')
    if not screen:
        f.box(t,.259,-d*.5+1.249,2.34,1.821,.121,.095,'white15')
        for j in range(10):
            f.box(t,w*.286,-d*.5+1.216,.921+j*.195,.814,.058,.044,'slate15')
def marker(u,f,n):
    g,t=Mesh(),Mesh()
    # 7 号门铭牌与室外绿化分开。6 号门逆光面只取能辨的校名。
    L=10.812 if n==7 else 8.942
    h=2.571 if n==7 else 2.38
    slab(g,f,0,.08,L+.29,1.012,.227,'slate15',.511)
    f.box(g,0,0,.157,L,.675,h-.168,'shadeG15')
    col=10 if n==7 else 8
    for i in range(col):
        for j in range(3):
            w=L/col;d=(h-.195)/3
            f.box(t,(i-(col-1)*.5)*w,0,.195+j*d,w-.015,.729,d-.017,
                  'sandstone15' if (i+j)%5 else 'granite15')
    f.box(g,0,0,h-.034,L+.059,.76,.063,'flax15')
    slab(g,f,0,-1.705,L+.47,2.621,.145,'turf',.412)
    for s in (-1,1):f.box(g,s*(L*.5+.172),-1.734,-.139,.149,2.72,.378,'shadeG15','step15')
    f.box(g,0,-3.053,-.139,L+.489,.149,.379,'shadeG15','step15')
    src='F119'if n==7 else 'F117 F118'
    note='字距、校园徽记轮廓与石材拼缝按照片估放。'if n==7 else'逆光校名按既有资料暂拟，门名不清不补。'
    if n==7:
        for r,k,z in [(.262,'signred15',-.392),(.209,'flax15',-.41),(.162,'signred15',-.426)]:
            f.rod(t,(-4.615,z,1.961),(-4.615,z-.023,1.961),r,k,28)
        letter(u,f,'02 校名墙','校名','江西财经大学',-3.132,-.401,1.955,2.21,.324,'walnut15',src,note,font='STKAITI.TTF')
        letter(u,f,'02 校名墙','北区南门铭文','麦庐园北区（南门）7号门',.411,-.414,1.258,8.974,.586,'walnut15',src,note,.045,'STKAITI.TTF')
    else:letter(u,f,'02 校名墙','门侧校名 · 暂拟','江西财经大学',0,-.403,1.251,5.21,.741,'walnut15',src,note,font='STKAITI.TTF')
    piece(u,g,'02 校名墙','石墙和草地压边',.017,src,note)
    piece(u,t,'02 校名墙','浅色方板与细缝',.008,src,note)
def streetlight(g,f):
    # 只做道路上方的浅绿交通灯门形外框轮廓。
    f.box(g,0,0,.021,1.091,.389,.163,'stone15')
    for x in (-.491,.491):f.box(g,x,0,.081,.147,.326,7.226,'mint15')
    for z in (.618,2.227,5.26,6.186,7.206):f.box(g,0,0,z,1.105,.285,.131,'mint15')
    f.box(g,0,-.013,2.347,.865,.093,2.861,'blue15')
    for z in (6.18,6.889):f.box(g,-4.388,0,z,7.932,.273,.144,'mint15')
    for i in range(7):f.box(g,-.473-i*1.298,0,6.221,.123,.23,.704,'mint15')
    f.box(g,-7.224,.023,6.206,2.121,.228,.669,'ink15')
    for i in range(3):
        x=-8.005+i*.769
        f.rod(g,(x,-.09,6.549),(x,-.35,6.549),.226,'soot15',18)
        f.rod(g,(x,-.343,6.549),(x,-.392,6.549),.175,'red15' if not i else 'iron15',16)
def run(u):
    a=next(g for g in entry9.GATES if g.code==u.key);n=a.number
    face=a.frame.sub(0,0,0,0 if n==7 else 180)
    g,t,m,w=Mesh(),Mesh(),Mesh(),Mesh()
    # 六号门向北、七号门向南。外立面由街侧看，7 号左面西侧，6 号左面东侧。
    for s in (-1,1):
        wide=n==7
        x=s*(a.clear+(.545 if s<0 else 2.996))
        if s<0:
            hall(g,t,face.sub(x,.551),1.049,8.441 if wide else 6.21,3.672 if wide else 3.31,True)
            if wide:hall(g,t,face.sub(-18.814,1.945),6.514,5.31,3.705)
        else:hall(g,t,face.sub(x,1.12),5.918 if wide else 5.582,6.032 if wide else 5.101,3.73 if wide else 3.313)
        q=face.sub(s*(a.clear-.681),0,0,-90*s)
        entry9.fixed(m,q,-4.9,3.672,0,h=1.129)
        slab(w,face,s*(a.clear+2.249),-1.634,6.88,13.021,.033,'step15',.251)
        tile(w,face,s*(a.clear+2.249),-1.634,6.88,13.021,.039,9,21,'stone15',.015)
        for j in range(2):face.box(w,s*(a.clear+1.171+2.793*j),-5.192,.025,.18,5.885,.026,'slate15')
        if s>0:
            for j in range(4):
                x=a.clear+6.051+1.51*j
                face.cyl(m,x,-5.24,-.135,.321,.251,'grey15',16,.293)
                m.ball(*face.pt(x,-5.24,.284),.315,.315,.319,'step15',16,10)
    # 街墙与行道树间的短栅面，石材步道延伸至斑马线。
    x1=-10.242 if n==7 else -8.71
    x2=-a.clear-1.095
    for q0 in (0,1):
        x=x1 if not q0 else x2
        face.box(t,x,-3.112,.068,.123,.129,2.482,'iron15')
    for z0 in (.277,2.291,2.491):face.box(t,(x1+x2)/2,-3.112,z0,x2-x1,.07,.046,'iron15')
    for i in range(11):face.box(t,x1+(i+.42)*(x2-x1)/11,-3.112,.262,.032,.045,2.193,'soot15')
    marker(u,face.sub(-15.648 if n==7 else -13.181,-3.25),n)
    # 中央小亭，留在行车带内侧的岛上。
    z=face.sub(0,.739)
    z.box(g,0,0,.061,1.333,1.74,.189,'iron15')
    z.box(g,0,0,.216,1.218,1.635,2.24,'sky15')
    z.box(g,0,0,.14,1.224,1.645,.792,'shadeG15')
    z.box(t,0,0,2.408,1.68,2.013,.133,'silverG15')
    for s in (-1,1):
        for j in (-1,1):z.box(t,s*.59,j*.815,.159,.089,.067,2.305,'steel15')
        z.box(t,0,s*.837,.889,1.228,.067,.078,'silverG15')
    streetlight(m,face.sub(a.clear+4.335,-7.324 if n==7 else -10.717))
    piece(u,g,'01 门区体量','平顶、边柱与中央小亭',.017)
    piece(u,t,'01 门区体量','窗框与临街立面',.008)
    piece(u,m,'03 门外环境','外缘栏杆与路口设施',.005)
    piece(u,w,'03 门外环境','灰石步道与分色边带',0)
