"""N02、N01 设计意图的立面修订。轮廓和背墙仍受资料限制，不代表竣工。
所有尺寸在局部框架下以米表示。细部归入单体下的可编辑结构、立面与屋面。
"""
from modules import *
palette.update({'dcMetal':'c6d1d9','coldmetal':'a8b8c3','dcLogo':'f8f3de','dcWarm':'dcc59f','dcGlass':'536e82','dcSky':'7396ac','dcPanel':'3a505e','dcLite':'849bab','dcShade':'415665','dcLobby':'808b88'})
def digital(u,b,g,t,r,z):
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);h=b.h
    def mat0(name):
        m=mat(name)
        bs=m.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Roughness'].default_value=.17
        bs.inputs['Metallic'].default_value=.31
        bs.inputs['Specular IOR Level'].default_value=.42
    for label in ('dcGlass','dcSky','dcLite','dcLobby','dcPanel','dcShade','dcWarm'):mat0(label)
    # 减掉南立面前沿 3.9m 深的层间凹槽，西南角用实弧连续分块，不用圆柱掩盖方角。
    fronty=-d/2
    def edge(p,q,z0,z1,j,count0=1):
        x0,y0=p;x1,y1=q;L=dist(p,q)
        ang=math.degrees(math.atan2(y1-y0,x1-x0))
        fr=f.sub((x0+x1)*.5,(y0+y1)*.5,0,ang)
        n=max(1,round(L/1.451)) if L>2 else count0
        D=L/n
        for k in range(n):
            xx=D*(k+.5)-L/2
            fr.box(t,xx,0,z0,D+.013,.142,z1-z0,['dcGlass','dcSky','dcGlass','dcPanel','dcShade','dcSky','dcGlass'][(k+j)%7])
            fr.box(t,xx-.5*D,-.166,z0,.128,.493,z1-z0+.028,'dcMetal')
            fr.box(t,xx-.5*D,-.402,z0,.148,.046,z1-z0+.034,'metal')
            for val in (9.45,13.52,17.66,21.81,25.94):
                if z0+.45<val<z1-.65:
                    fr.box(t,xx,-.093,val+.159,D+.012,.107,.289,'dcPanel')
                    if (k+j+int(val))%5==0:
                        fr.box(t,xx,-.111,val+.49,D*.91,.12,1.14,'dcLite')
                        fr.box(t,xx,-.175,val+1.64,D-.063,.061,.068,'silver')
        fr.box(t,L/2,-.154,z0,.104,.442,z1-z0,'dcMetal')
        for val in [z0,4.68,9.23,13.37,17.56,21.76,25.95,z1]:
            if z0-.02<=val<=z1+.1:
                fr.box(t,0,-.138,val-.08,L+.024,.382,.168,'dcMetal')
                fr.box(t,0,-.188,val-.133,L+.022,.418,.051,'coldmetal')
    # 外壳，右侧（东端）是从屋顶贯穿地面的独立竖向体量
    arcpts=arc(-29.4,fronty+4.6,4.6,180,270,11)
    outline=[(-34,d/2),*arcpts,(-9.8,fronty),(-9.8,fronty+4.01),(22.59,fronty+4.01),(22.59,d/2)]
    def solid(p,z0,z1,m,top):
        pts=[f.xy(*a) for a in p]
        if area(pts)<0:pts=pts[::-1]
        g.prism(pts,z+z0,z1-z0,m,top)
    solid(outline,9.21,h,'dcGlass','roof')
    high=[(-9.83,fronty),(18.91,fronty),(18.91,fronty+4.08),(-9.83,fronty+4.08)]
    solid(high,17.56,h,'dcGlass','roof')
    f.box(g,28.48,.08,.18,11.46,d-.148,h-.18,'dcGlass','roof')
    f.box(g,20.78,2.07,.25,3.94,d-4.27,h-.24,'dcPanel','roofDark')
    for j,(p,q) in enumerate(zip(arcpts,arcpts[1:])):edge(p,q,9.24,h,j)
    edge((-34,d/2),arcpts[0],9.22,h,3)
    edge(arcpts[-1],(-9.8,fronty),9.21,h,0)
    edge((-9.8,fronty),(18.91,fronty),17.56,h,0)
    edge((22.75,fronty),(34.22,fronty),4.6,h,3)
    edge((34.22,fronty),(34.22,d/2),.27,h,4)
    edge((18.91,fronty),(18.91,fronty+4.11),17.56,h,1)
    edge((22.75,fronty+4.11),(22.75,fronty),9.22,h,2)
    edge((-9.8,fronty),(-9.8,fronty+4.08),9.23,17.56,8)
    edge((34,d/2),(-34,d/2),.31,h,2)
    # 凹口的内幕墙、双层伸出玻璃盒
    f.box(t,6.45,fronty+3.82,9.17,32.19,.079,8.38,'dcWarm')
    for i in range(18):
        f.box(t,-9.31+i*1.877,fronty+3.71,9.2,.109,.156,8.28,'coldmetal')
    for zz in [13.41,15.58]:f.box(t,6.41,fronty+3.71,zz,32.2,.165,.086,'silver')
    f.box(g,8.31,fronty+1.31,4.69,28.57,5.55,8.35,'dcGlass','greyBlue')
    edge((-5.956,fronty-1.48),(22.59,fronty-1.48),4.68,13.13,2)
    edge((-5.956,fronty+4.07),(-5.956,fronty-1.48),4.69,13.13,3)
    edge((22.573,fronty-1.48),(22.573,fronty+.091),4.69,13.13,1)
    # 悬挑与首层灰空间，细分大堂和雨棚
    f.box(g,-5.54,2.97,.216,49.05,d-5.94,8.99,'slate','stone2')
    f.box(g,-30.81,.092,.144,5.71,6.62,9.06,'steel')
    f.box(g,-11.13,-2.29,.155,1.52,6.86,9.12,'tealpost')
    for i in range(8):
        x0=-26.9+i*7.73
        f.box(t,x0,fronty+1.81,.172,.446,.468,4.61 if x0>-6 else 9.07,'dcMetal')
    for i in range(31):
        x0=-28.18+i*2.007
        py=fronty+(5.687 if x0<-8 else 2.47)
        high=4.69 if x0>-6 else 9.21
        f.box(t,x0,py,.217,2.012,.14,high-.217,['dcLobby','dcLite','dcWarm','dcLobby','dcGlass'][(i*3)%5])
        f.box(t,x0-.98,py-.073,.214,.107,.152,high-.213,'steel')
        for zz in [2.89,4.67,7.44]:
            if zz<high:f.box(t,x0,py-.108,zz,2.028,.16,.113,'coldmetal')
    f.box(t,-14.19,fronty+2.06,9.14,18.11,4.2,.166,'ivory')
    for i in range(12):
        f.box(t,-27.6+2.07*i,fronty+1.83,9.027,.983,.175,.132,'led')
    f.box(t,-6.13,fronty+1.57,4.56,9.1,6.94,.25,'dcMetal')
    stair(t,f,13.58,1.74,.121,.233,2,x=-5,y=fronty-2.592)
    # 校方效果图有发光字，字样以校名代形，不复制图形校徽
    glyph('实训大楼 · 校名估字','江西财经大学',f.pt(-21.26,fronty-.513,24.48),11.16,1.117,.116,'dcLogo',*unitgroup(u),yaw=a,font='STXINGKA.TTF')
    f.rod(t,(-28.36,fronty-.43,24.48),(-28.36,fronty-.543,24.48),.89,'dcLogo',32)
    f.rod(t,(-28.36,fronty-.54,24.48),(-28.36,fronty-.549,24.48),.67,'dcSky',32)
    f.box(r,0,.6,h+.026,58.52,10.93,.176,'stone')
    f.box(r,.21,1.61,h+.19,13.6,7.34,1.97,'concrete','roofDark')
    hvac(r,f.sub(-18,.7),14,5,h+.2,7)
def new_dorm(g,t,r,f,w,d,h,n,bays,pitch):
    # N01 南面每跨一组深色外框、竖窗和白色嵌板。共用门厅仍由独立分件表示
    q=f.sub(0,-d*.5)
    for k in range(bays):
        xx=(k+.5-bays/2)*pitch
        q.box(t,xx-pitch*.404,-.619,.08,.111,.176,h+.14,'steel')
        q.box(t,xx+pitch*.404,-.619,.08,.113,.176,h+.14,'steel')
        for j in range(n):
            H=h/n
            z0=H*j
            q.box(t,xx,-.064,z0+.264,.704*pitch,.106,H-.33,'dcLite' if j%2 else 'glass4')
            for s in [-1,1]:
                q.box(t,xx+s*pitch*.212,-.172,z0+.279,.055,.127,H-.307,'steel')
                q.box(t,xx+s*pitch*.352,-.11,z0+.269,.28,.21,H-.372,'stone2')
            q.box(t,xx,-.17,z0+H*.64,pitch*.759,.182,.072,'steel')
            q.box(t,xx,-.362,z0+.067,pitch*.948,.426,.155,'panel')
            q.box(t,xx,-.7,z0+1.047,pitch*.749,.107,.072,'sealgrey')
            for s in [-1,1]:q.box(t,xx+s*.63,-.68,z0+.23,.059,.09,.84,'steel')
    for s in [-1,1]:
        ff=f.sub(w*.5*s,0,0,s*90)
        ff.box(g,0,-.411,.201,5.63,.678,h-.184,'slate')
        panelgrid(t,ff,0,-.842,.42,4.71,h-.825,4,n*2,'dark',3,'coldmetal',.061)
        for i in [-1,1]:
            ff.box(g,i*3.19,-.398,.128,.976,1.33,h+.83,'panel')
            ff.box(g,i*4.08,-.23,.13,.704,.712,h+.41,'steel')
        ff.box(g,0,-.2,h-.813,6.532,1.42,1.21,'slate')
    q.box(g,0,-.875,h-.182,w+.32,.542,.927,'stone2')
    for j in [-1,1]:q.box(g,j*(w/2-.22),-.612,0,1.022,1.091,h+.71,'panel')

