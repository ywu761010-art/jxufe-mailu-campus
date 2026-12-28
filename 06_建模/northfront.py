"""中至大楼南面。参考 G28_07 门厅与 P20_18 全立面，保留估算窗宽及楼层分组。"""
from modules import *
palette.update({'tealpost':'384846','grille':'97998d','sealgrey':'333d3d','nstone':'767771'})
def ac(t,f,u,v,z,scale=1):
    f.box(t,u,v-.209,z,1.1*scale,.5*scale,.78*scale,'warm')
    f.box(t,u,v-.47,z+.07,.94*scale,.022,.62*scale,'stone')
    for i in range(6):f.box(t,u,v-.507,z+.12+.098*i,.836*scale,.022,.028,'joint')
    for i in (-1,1):f.box(t,u+i*.37,v-.27,z-.085,.076,.64,.11,'metal')
    f.rod(t,(u+.55,v-.32,z+.22),(u+.65,v,z+.36),.029,'white',6)
def office(t,f,w,d,h,n):
    q=f.sub(0,-d/2)
    # 竖向分格、挑板和空调外机
    for j in range(4):
        u=-28.3+12.42*j
        q.box(t,u,-.093,9.06,.062,.087,h-9.16,'joint')
    for i in range(2,n):
        z=i*h/n
        if i>=3:
            ac(t,q,-8.135,-.966,z+.11)
            if i%2:ac(t,q,26.72,-.53,z+.04)
        for x in [-23.31,-18.11,-12.74]:
            q.box(t,x,-.34,z+.86,3.92,.83,.164,'wall')
        for j in [-1,0,1]:
            q.box(t,-5.52+2.19*j,-1.032,z+.26,.034,.07,3.96,'stone2')
        q.box(t,-5.44,-1.056,z+.47,6.74,.06,.034,'stone')
    # 檐下分格
    for i in range(14):
        q.box(t,-13.72+i*3.12,-1.05,h+.42,.08,.086,.68,'steel')
    for i in range(2):q.box(t,6.36,-1.065,h+.59+.394*i,41.18,.052,.063,'steel')
def podium(u,g,t,r,f,w,d,h,a):
    f.box(g,0,0,0,w,d,h,'slate','roof')
    for j,(fr,L) in enumerate(front(f.x,f.y,w,d,a,f.z)):
        if j:
            modular_windows(t,fr,L,0,h,2,grid=4.09,style='office',sill=.83)
            continue
        for i in range(2):
            for px,ww,n in [(-26.65,8.22,6),(-11.6,19.68,14),(4.47,9.34,7),(21.06,19.35,14)]:
                panelgrid(t,fr,px,-.225,i*4.21+.937,ww,3.21,n,2,'dark',i,'sealgrey',.11)
                fr.box(t,px,-.357,i*4.21+3.39,ww,.131,.081,'sealgrey')
                fr.box(t,px,-.316,i*4.21+.82,ww+.14,.58,.132,'slate')
            for px in (-21.58,-.671,10.46,31.6):
                ac(t,fr,px,-.41,i*4.04+1.6)
        for j in range(14):fr.box(t,0,-.051,.43+.648*j,w+.011,.072,.011,'steel')
        for j in range(36):fr.box(t,-31.6+1.81*j,-.052,.07,.011,.064,h-.091,'steel')
    ff=f.sub(-11.6,-d/2)
    ff.box(g,0,-3.04,0,18.83,6.47,1.04,'granite')
    ff.box(g,0,-3.305,1.014,18.72,5.9,.073,'warm')
    for s in [-1,1]:
        ff.box(g,s*8.46,-5.701,.2,.81,.88,5.68,'tealpost')
        for i in range(5):ff.box(t,s*8.46,-6.15,1.868+i*.73,.82,.018,.014,'steel')
        ff.box(t,s*8.46,-5.7,1.082,.98,1,.22,'charcoal')
        ff.box(t,s*8.46,-6.176,2.63,.63,.043,.462,'azure')
        ff.box(t,s*8.46,-6.195,3.15,.19,.16,.154,'frost')
        ff.box(t,s*7.46,-3.51,5.39,.223,6.66,.42,'tealpost')
    ff.box(g,0,-6.13,5.56,18.4,.73,1.31,'tealpost')
    for i in range(-5,6):ff.box(t,i*1.64,-3.25,5.56,.166,6.5,.49,'sealgrey')
    for i in range(6):ff.box(t,0,-.57-i*1.058,5.63,18.44,.126,.42,'steel')
    for i in range(-4,5):
        for y in [-4.87,-2.1]:
            ff.cyl(t,i*1.642,y,5.424,.105,.154,'led',8)
    for j in range(2):
        ff.box(t,0,-6.783,6.793+.44*j,19.284,.129,.121,'metal')
    for i in range(16):
        ff.box(t,-9.55+i*1.274,-6.737,6.63,.056,.133,.62,'tealpost')
    panelgrid(t,ff,0,-.391,1.043,7.21,4.69,6,2,'dark',1,'sealgrey',.108)
    ff.box(t,0,-.53,2.24,7.2,.027,.145,'red')
    for i in [-1,1]:
        ff.box(t,i*.148,-.569,1.8,.067,.117,.81,'metal')
        ff.box(t,i*4.36,-.734,1.1,1.16,.27,1.93,'metal')
        ff.box(t,i*4.36,-.89,1.26,.98,.06,1.6,'stone')
        for j in range(6):ff.box(t,i*4.36,-.936,1.64+.17*j,.74,.017,.016,'joint')
    if STAGE<10:awning(t,ff,0,-3.332,6.66,19.144,6.83,'steel',.17)
    stair(t,ff,16.12,3.04,.191,.887,6,y=-9.32)
    # 无障碍坡道与护栏
    ff.beam(g,(9.2,-5.14,.753),(20.1,-5.14,-.14),2.24,.675,'concrete')
    for yy in [-4.19,-6.1]:
        for i in range(8):
            ff.cyl(t,9.21+i*1.547,yy,1.05-.116*i,.04,.956,'silver',8)
        for i in (1.58,1.99):ff.rod(t,(9.19,yy,i),(20.17,yy,i-.864),.053,'silver',9)
    for side in [-1,1]:
        ff.box(g,side*12.14,-7.85,.143,7.5,2.37,.34,'stone2','earth')
        ff.box(t,side*12.14,-7.85,.476,7.11,2.17,.54,'hedge')
        for i in range(11):ff.cyl(t,side*(8.68+i*.688),-7.84,.78,.542,.375,'bush' if i%3 else 'copper',9,.371)
    glyph('中至大楼 · 院名','工商管理学院',ff.pt(0,-6.553,6.36),9.56,.732,.086,'gold',*unitgroup(u),yaw=a,font='STKAITI.TTF',spacing=1.24)
    glyph('中至大楼 · 英文','School of Business Administration',ff.pt(0,-6.559,5.798),9.33,.279,.043,'gold',*unitgroup(u),yaw=a,font='times.ttf',spacing=1.11)
