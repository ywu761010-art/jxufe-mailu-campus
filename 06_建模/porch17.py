"""一二教朝池短翼。用正、侧、斜三个方向约束门廊与透空位置。"""
from fieldtools15 import *
import lecture10 as old
from facade9 import disc
from lecture10 import H, B, hand, grid, room, glazing, lite, mullions, roof, finish
palette.update({'alum17':'b9c1c8','collar17':'8f999f','ashlar17':'68686a',
  'clad17':'a8a7a8','joint17':'6d7072','pearl17':'ecebe8','pebbles17':'57534e',
  'brick17':'827b71','warm17':'b18f76','slab17':'c8b6a8','shale17':'665c57',
  'door17':'30535b','recess17':'455e6a','tread17':'b6aba0','cool17':'a1b3b4',
  'canopy17':'839ba0','enamel17':'5f95b9','bridge17':'7795a7'})
def refs(s):return 'F053 F054 F055 F056 F057'if s<0 else 'F058 F059 F061 F062 F063'
def pier(g,t,f,x,y,z,h,r=.342):
    f.cyl(g,x,y,z,r,h,'alum17',36)
    for dz in (0,h-.063):
        f.cyl(t,x,y,z+dz,r+.024,.061,'collar17',32)
    # 面板竖缝和各层收箍
    for k in range(1,ceil(h/1.964)):
        f.cyl(t,x,y,z+1.961*k,r+.004,.011,'collar17',32)
    if h>10:
        for j in range(4):
            a=tau*j/4
            f.cyl(t,x+r*cos(a),y+r*sin(a),z,.005,h,'collar17',5)
def entrance(u,s,a):
    _,_,iw,ow,_,ty=a
    base=u.base;g,t,v,r=(Mesh() for _ in range(4))
    x=70.96;y=-171.691;cz=11.34;R=2.40
    X=Frame(x,0,base);f=Frame(0,0,base)
    lo=-175.181;hi=-168.213;hh=17.19
    e=old.ringwall(g,t,X,y,cz,R,.414)
    for l,h,z0,z1 in [(lo,hi,.133,cz-e),(lo,hi,cz+e,hh),(lo,y-e,cz-e,cz+e),(y+e,hi,cz-e,cz+e)]:
        X.box(g,0,(l+h)/2,z0,.414,h-l,z1-z0,'pearl17')
    for j in range(48):
        # 透空的内壁有浅色翻边，不能放黑色圆片。
        X.rod(t,(0,y+(R-.006)*cos(tau*j/48),cz+(R-.006)*sin(tau*j/48)),(0,y+(R-.006)*cos(tau*(j+1)/48),cz+(R-.006)*sin(tau*(j+1)/48)),.022,'edge10',5)
    X.box(t,0,(lo+hi)/2,.144,.472,hi-lo+.042,4.221,'ashlar17')
    X.box(t,0,(lo+hi)/2,hh,.445,hi-lo+.054,.061,'cap10')
    for j in range(17):
        zz=.201+.242*j
        X.box(t,0,(lo+hi)/2,zz,.478,hi-lo+.046,.008,'joint10')
        for k in range(12):X.box(t,0,lo+.166+k*.56,zz,.483,.012,.237,'joint10')
    for j in range(3):
        X.box(t,0,y-(j-1)*1.429,4.365,.428,.015,4.2,'cap10')
    for j in range(3):X.box(t,0,y-(j-1)*1.429,14.118,.428,.013,3.04,'cap10')
    layer='05 圆洞门廊'
    finish(u,g,layer,'侧墙 │ 开穿圆洞',.008,refs(s),'以四个侧视角和一教正面综合拟合，洞口中心、厚度与直径均未实测')
    finish(u,t,layer,'侧墙 │ 浅色压边、灰砖墙裙与缝',0,refs(s))
    g,t=Mesh(),Mesh()
    # 近侧门廊三层挑台，有窄空隙望向短翼；挑台上另有顶面平行镂空梁。
    xl=72.927;xr=78.784;w=xr-xl;mx=(xl+xr)/2
    f.box(g,74.949,-171.562,.094,7.325,7.991,.379,'shale17','hall10')
    for j in range(3):
        f.box(g,75.013,-176.432+.346*j,.131,7.19,.357,.116*(j+1),'tread17','slab17')
        f.box(t,75.013,-176.593+.346*j,.221+.116*j,7.21,.051,.016,'shale17')
    f.box(g,71.36,-175.951,.178,.558,2.241,.234,'stone2','garden10')
    f.box(g,78.712,-174.088,.315,.401,3.521,16.53,'clad17')
    ff=Frame(74.45,-173.51,base)
    pier(g,t,ff,0,0,.468,15.54,.295)
    for k in range(1,4):
        F=Frame(mx,-174.086,base+k*H)
        F.box(g,0,1.651,-.101,w,3.986,.351,'edge10','hall10')
        F.box(g,0,-.329,-.197,w,.232,.501,'white')
        hand(t,F,-w/2+.095,w/2-.11,-.355,.29,4)
        hand(t,F.sub(-w/2+.041,1.461,0,-90),-1.762,1.76,0,.262,3)
        F.box(g,0,3.656,.214,w,.344,H-.044,'tower10')
        lite(v,F,-1.22,3.432,1.03,1.975,1.753,k,3)
        F.box(v,1.27,3.403,.22,1.426,.134,2.701,'door17')
        F.box(v,1.27,3.341,1.715,1.054,.031,.911,'classGlass10')
        disc(t,F,0,1.48,H-.164)
        F.box(t,2.55,-.181,.315,.697,.386,.631,'ivory')
        for j in range(5):F.box(t,2.55,-.399,.416+.085*j,.556,.056,.039,'collar17')
    f.box(g,75.83,-171.874,15.948,5.894,7.682,.409,'paper10','roofClay10')
    f.box(g,75.83,-175.61,15.976,5.991,.294,1.22,'edge10')
    for i in range(8):
        f.box(g,72.48,-174.993+i*.889,16.082,3.114,.207,.324,'white')
    f.box(g,71.965,-174.998,16.02,2.19,.264,.514,'edge10')
    # 玻璃转角与内院门厅，桥底的贯通层保持开放
    f.box(g,75.119,-163.756,4.01,6.996,13.741,12.689,'tower10','roofClay10')
    f.box(g,78.288,-163.72,.241,.791,13.977,3.893,'tileM10')
    f.box(g,71.948,-163.72,.241,.578,13.828,3.893,'tileM10')
    mullions(v,Frame(75.12,-156.718,base+.28,180),6.866,16.223,5,9)
    mullions(v,Frame(78.761,-158.224,base+.36,90),3.373,16.189,3,9)
    roof(r,Frame(75.141,-163.759,base),6.934,13.684,16.789,False)
    finish(u,g,layer,'南门厅 │ 三级平台、挑廊与镂空横梁',.012,refs(s),'一教台阶与上部镂空有近景，二教回廊和背面部分同型估放')
    finish(u,t,layer,'南门厅 │ 扶手、柱箍与遮挡处设备',0,refs(s))
    finish(u,v,layer,'内庭 │ 玻璃转角和挑台门窗',0,refs(s)+' F050 F051','转角室内用途未判定')
    finish(u,r,layer,'内庭 │ 梯间屋面')
def wing(u,s,a):
    x=55.11 if s<0 else 54.67
    f=Frame(0,0,u.base);g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    D=3.894;end=70.96;right=end+.48
    w=right-x;xc=x+w/2
    # F056 和 F061：短翼上方端墙是灰色实面加窄窗，底层进深收回，二层有短挑台。
    f.box(g,xc,-161.236,4.091,w,8.985,12.951,'clad17')
    f.box(g,xc,-159.063,.17,w-1.394,4.51,4.113,'tower10')
    f.box(g,xc,-162.899,.08,w+5.37,13.034,.231,'stone2','hall10')
    for j in range(1,5):
        z=H*j+.138
        f.box(t,xc,-161.151,z,w+.031,8.924,.173,'white')
    for j in range(1,4):
        z=H*j
        F=f.sub(x-.015,-159.038,z,-90)
        F.box(v,0,0,2.021-1.148,1.064,.061,2.296,'joint17')
        glazing(v,F,0,-.05,.934,.945,2.123,'classGlass10',2,3,'win10',.042)
        F.box(t,0,-.101,.854,1.142,.216,.075,'edge10')
        for k in range(5):
            lite(v,f.sub(x+1.683+k*2.968,-156.7,z,180),0,0,1.011,2.179,1.904,j+k,3)
    for i in range(4):
        a0=x+.394+i*D
        pier(g,t,f,a0,-168.981,.298,15.67,.337)
        pier(g,t,f,a0,-165.638,.287,3.676,.311)
        pier(g,t,f,a0,-161.66,.279,3.687,.285)
        glazing(v,f,a0+D*.48,-161.432,.315,3.821,3.478,'door17' if i==3 else 'classGlass10',4,2,'win10',.062)
    for j in range(1,4):
        zz=H*j
        F=f.sub(0,-168.211,zz)
        F.box(g,xc,1.296,-.113,w,3.284,.376,'wall10','floor10')
        F.box(t,xc,-.338,.113,w,.11,.121,'tileL10')
        hand(t,F,x+.089,right-.09,-.309,.27,13)
        if j>1:hand(t,F.sub(x+.052,1.07,0,-90),-1.383,1.542,0,.276,3)
        for i in range(4):
            x1=x+.393+(i+.49)*D
            room(v,F.sub(0,2.39),x1,.26,H,D,i+j,i%2==(j%2))
            disc(t,F,x1,1.06,H-.147,.132)
    # 挑台顶缘、二层栏杆与下方圆柱。
    ax=x-2.67
    f.box(g,x-1.314,-167.088,H-.132,2.732,3.821,.427,'wall10','hall10')
    f.box(t,x-1.314,-168.921,H+.16,2.743,.154,.139,'tileM10')
    hand(t,f,ax+.04,x+.112,-168.876,H+.28,3)
    hand(t,f.sub(ax+.02,-167.047,0,-90),-1.823,1.817,0,H+.28,3)
    hand(t,f,ax+.04,x+.103,-165.239,H+.28,3)
    f.box(g,x-1.415,-161.036,3.633,2.861,9.669,.337,'edge10','hall10')
    for j in range(3):pier(g,t,f,x-2.454,-165.594+j*4.164,.248,3.427,.296)
    f.box(r,xc,-162.966,15.964,w+.053,12.918,.373,'pearl17','roofClay10')
    f.box(r,xc,-169.264,15.982,w+.063,.332,1.172,'wall10')
    for sx in (x,right):
        f.box(r,sx,-167.593,16.19,.202,3.676,.964,'white')
        f.box(r,sx,-161.2,16.21,.183,8.864,.856,'clad17')
    f.box(r,xc,-156.745,16.198,w,.182,.856,'clad17')
    f.box(r,xc,-165.78,16.267,w,.169,.664,'cap10')
    layer='06 南楼与临湖端翼'
    finish(u,g,layer,'池侧短翼 │ 四银柱、二层出挑和架空底层',.018,refs(s),'柱径、出挑距离和架空范围依据正侧投影估计')
    finish(u,t,layer,'池侧短翼 │ 蓝白栏杆及面板缝',0,refs(s))
    finish(u,v,layer,'池侧短翼 │ 侧墙窄窗、教室与首层玻璃',0,refs(s),'背面窗格和底层玻璃范围有遮挡，按可见开间延展')
    finish(u,r,layer,'池侧短翼 │ 错层檐口和屋面',.014,refs(s)+' F91_09 F91_22')
