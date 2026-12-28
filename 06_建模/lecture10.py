"""明德广场两翼。沿 X 镜像基本构架，分别按各自的端廊和校园边界定位。
坐标为北向米制。任何尺寸均是模型参数，原图及限制见逐栋证据表。"""
from modules import *
from study10 import piece,declare
from facade9 import disc,pipe
import random

palette.update({'classGlass10':'526973','classGrey10':'899699','classMist10':'a0aca9',
    'glassTeal10':'699fa8','glassBlue10':'75aeb4','glassLake10':'53909d',
    'rail10':'518fb2','post10':'398bb7','cap10':'cad0cc','edge10':'e9e9e5',
    'floor10':'bcb2a9','hall10':'c8c1b6','slab10':'ada396','joint10':'776e67',
    'black10':'3d4247','win10':'606562','green10':'315752','paper10':'edece6',
    'roofClay10':'8f827c','roofTile10':'a79a8d','roofAsh10':'766d69',
    'tileM10':'858487','tileL10':'a9a4a1','pond10':'5b9da9','pondR10':'676365',
    'courtTile10':'969592','wall10':'ecebeb','tower10':'adb1b3','garden10':'729856'})
H=3.92
B=.245
def declare_all():
    both='A20 M01_05 P21_07 F91_09 F93_03 M03_02'
    for s in (-1,1):
        k='S2.01' if s<0 else 'S3.01';u=units[k]
        ab=values(s)
        if s<0:
            declare(k,both+' P21_13 P22_21 TA08_07 TA08_11 H01_04 U11 U15',
                    '北五南四。轴侧转梯、凹入门廊、侧向圆洞与折角水池，连廊黑踢脚、浅蓝栏及灰砖。西侧非机动车保留一排且可横穿',
                    '俯拍未完全覆盖西端。外跨位置综合地图和开口，内庭铺格借鉴二教。转梯尺寸、门号、外廊开间、管线、后墙和植栽未实测',
                    'L02 L03 L04 L05 L06 L09 L18 P31 P32 P33')
        else:
            declare(k,both+' F91_22 P21_14 P22_22 TA08_07 TA08_11 H01_04',
                    '北五南四。按俯拍配错动的两端、长短连廊、格庭树池、外挑格架、折角水池与侧墙圆洞。端梯可见两层转折与空调',
                    'F91_22 依左下池角、路向和翼部判断为二教。H01_04 仅作同型参照。孔径、坡度、格栅间距、内外窗扇与树位未测量',
                    'L01 L02 L07 L08 L10 L18')
        x0,x1,xw,xo,tip,ty=ab
        u.blocks.clear()
        def box(name,l,r,a,b,n,t,form='teachS'):
            u.b(name,s*(l+r)*.5,(a+b)*.5,r-l,b-a,t,n,0,form)
        box('北楼',x0,x1,-131.5,-117.9,5,H*5,'teachN')
        box('端部折返梯',31.25,x0,-131.35,-120.52,5,H*5,'stairs')
        box('南楼',78.55,xo-.6,-176.06,-159.33,4,H*4)
        box('水池侧短翼',tip,73.05,-168.5,-155.8,4,H*4)
        box('开敞门厅与侧墙',72.6,78.55,-176.81,-155.98,4,H*4,'teachE')
        box('临湖端翼',xo-.82,xo+10.55,-170.91,ty,4,H*4)
        box('近轴连廊',xw-2.24,xw+2.24,-155.82,-131.46,3,H*3,'bridge')
        box('湖侧连廊',xo-2.22,xo+2.22,ty,-131.45,3,H*3,'bridge')
def values(s):
    # 一教西连廊保持在西口人行带，二教外侧短跨在航拍可辨。
    return (38.3,136.44,73.16,122.12,54.16,-155.68) if s<0 else (38.69,136.67,73.48,122.05,53.72,-150.65)
def finish(u,g,layer,name,bev=0,src=None,limit=None):
    if u.key=='S2.01':
        g.v=[(-x,y,z)for x,y,z in g.v];g.f=[f[::-1] for f in g.f]
    return piece(u,g,layer,name,bev,src,limit)
def hand(g,f,l,r,y,z,posts=2,blue=True):
    """P22_21 可见的宽扁立柱、五道细栏及金属压顶，无遮挡实心胸墙。"""
    if r-l<.08:return
    n=max(1,posts)
    for i in range(n+1):
        x=l+(r-l)*i/n
        f.box(g,x,y,z,.103,.086,1.10,'post10' if blue else 'cap10')
        f.box(g,x,y,z,.142,.145,.068,'silver')
    for i in range(5):
        f.box(g,(l+r)/2,y,z+.167+.177*i,r-l,.033,.032,'rail10' if blue else 'cap10')
    f.box(g,(l+r)/2,y,z+1.071,r-l+.1,.106,.061,'cap10')
def border(g,f,x,y,z,w,d=.17):
    f.box(g,x,y,z,w,d,.144,'black10')
    f.box(g,x,y,z+.144,w+.01,d+.018,.026,'win10')
def grid(g,f,x,y,z,w,d,u=.8,v=.8,clr='joint10',thick=.012,diagonal=False):
    # 接缝按实际铺地宽度等分，平齐于表面上方 2 mm。
    if not diagonal:
        a=max(1,round(w/u));b=max(1,round(d/v))
        for i in range(1,a):f.box(g,x+w*(i/a-.5),y,z,thick,d,.004,clr)
        for i in range(1,b):f.box(g,x,y+d*(i/b-.5),z,w,thick,.004,clr)
    else:
        for s in (-1,1):
            for i in range(-ceil((d+w)/(2*u)),ceil((d+w)/(2*u))+1):
                m=i*u
                l=max(-w/2,-d/2-m);r=min(w/2,d/2-m)
                if r-l>.06:f.beam(g,(x+s*l,y+l+m,z),(x+s*r,y+r+m,z),thick,.012,clr)
def roof(g,f,w,d,z,sep=True,band=0):
    f.box(g,0,0,z,w,d,.27,'white','roofClay10')
    nx=max(1,round(w/3.8));ny=max(1,round(d/3.8))
    for i in range(nx):
        for j in range(ny):
            f.box(g,(i+.5-nx/2)*w/nx,(j+.5-ny/2)*d/ny,z+.268,w/nx-.024,d/ny-.024,.008,'roofClay10',('roofTile10','roofClay10','roofClay10','95887f','9c9188')[(i*7+j*2+i*j)%5])
    grid(g,f,0,0,z+.277,w-.08,d-.08,.895,.895,'roofAsh10',.022)
    if band:
        f.box(g,0,-d/2+band/2,z+.285,w-.22,band,.032,'roofAsh10')
        f.box(g,0,-d/2+band,z+.31,w-.32,.14,.234,'stone')
    if sep and w>13:
        f.box(g,-w*.076 if w>66 else -w*.49,0,z+.291,.73,d+.055,.081,'stone2','edge10')
        for j in (-1,1):f.box(g,(-w*.076 if w>66 else -w*.49)+j*.365,0,z+.329,.076,d+.08,.074,'silver')
    roofedge(g,f,w,d,z+.29,'wall10',.71,.17)
def lite(g,f,x,y,z,w,h,seed=0,split=3):
    m=('classGrey10','classGlass10','classMist10','classGrey10','classGlass10')
    f.box(g,x,y+.057,z,w+.19,.09,h+.17,'edge10')
    f.box(g,x,y,z+.058,w,.068,h,m[seed%5])
    for i in range(split+1):
        f.box(g,x+w*(i/split-.5),y-.048,z+.058,.047,.069,h,'win10')
    for v in (0,h):
        f.box(g,x,y-.05,z+.033+v,w+.064,.081,.057,'win10')
    if h>1.34:f.box(g,x,y-.052,z+.04+h-.433,w,.067,.046,'win10')
    f.box(g,x,y-.058,z-.045,w+.175,.246,.081,'white')
def room(g,f,x,z,h,w,seed,door=False):
    if door:
        xx=x-.605
        f.box(g,xx,.006,z,1.24,.168,2.54,'edge10')
        f.box(g,xx,-.056,z+.024,1.073,.098,2.365,'green10')
        for k in (-1,1):
            f.box(g,xx+k*.527,-.071,z,.068,.126,2.414,'win10')
        f.box(g,xx,-.089,z+2.365,1.114,.123,.052,'win10')
        f.box(g,xx,-.121,z+1.6,.371,.03,.491,'classGlass10')
        f.box(g,xx+.402,-.137,z+.932,.055,.084,.17,'silver')
        f.box(g,xx+.325,-.185,z+1.032,.197,.046,.042,'steel')
        f.box(g,xx,-.104,z+2.538,.409,.072,.137,'brick')
        lite(g,f,x+.933,0,z+1.642,w*.312,.801,seed,2)
    else:
        for sign in (-1,1):
            lite(g,f,x+w*.211*sign,0,z+1.596,w*.319,.863,seed+(sign>0),2)
    f.box(g,x,-.058,z,w-.06,.117,.18,'black10') if not door else None
    if door:
        f.box(g,x+.925,-.056,z,w/2-.057,.111,.18,'black10')
        f.box(g,x-1.667,-.056,z,w/2-1.259,.111,.18,'black10')
    disc(g,f,x,-1.445,z+h-.45,.114)
    for y in (-.31,-.789):f.box(g,x,y,z+h-.727,w,.182,.142,'edge10')
    f.box(g,x,-.556,z+h-.78,.05,.791,.075,'win10')
    f.box(g,x,-.211,z+h-.828,.042,.049,.48,'silver')
def mullions(g,f,w,h,cols,rows,shade=0):
    for i in range(cols):
        for j in range(rows):
            m=('glassBlue10','glassTeal10','glassLake10','glassTeal10','glassBlue10')[(i*7+j*3+shade)%5]
            f.box(g,w*((i+.5)/cols-.5),0,h*j/rows,w/cols-.01,.132,h/rows-.012,m)
    for i in range(cols+1):f.box(g,w*(i/cols-.5),-.077,0,.039,.061,h,'win10')
    for j in range(rows+1):f.box(g,0,-.077,h*j/rows,w,.061,.032,'win10')
def hall(u,s,a):
    x0,x1,iw,ow,tip,ty=a
    g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    z=u.base;w=x1-x0
    # 北楼按桥心断开，桥跨柱与外廊柱共轴
    xs=[]
    for l,q,n in ((x0,iw-2.23,8),(iw-2.23,iw+2.23,1),(iw+2.23,ow-2.23,11),(ow-2.23,ow+2.23,1),(ow+2.23,x1,3)):
        xs.extend(l+(q-l)*i/n for i in range(n))
    xs.append(x1)
    face=Frame(0,-131.32,z)
    # P22_21 最后仍能看到明亮的出口。仅在桥轴条件允许的低层留窄通口。
    for left,right in ((x0,ow-1.698),(ow+1.698,x1)):
        face.box(g,(left+right)/2,8.028,0,right-left,10.72,H*5+.01,'paper10')
    face.box(g,ow,8.028,3*H,3.397,10.72,2*H+.01,'paper10')
    for j in range(3):
        ff=face.sub(ow,0,j*H)
        ff.box(g,0,8.028,-.073,3.394,10.727,B+.064,'edge10','floor10')
        ff.box(g,0,8.028,H-.219,3.394,10.722,.211,'wall10')
        for k in (-1,1):
            ff.box(t,k*1.666,8.028,B,.072,10.721,.163,'black10')
            ff.box(t,k*1.511,8.028,H-.324,.224,10.721,.151,'wall10')
        for y1 in (4.346,7.94,11.533):disc(v,ff,0,y1,H-.226,.113)
        if j:
            hand(t,ff,-1.697,1.697,13.326,B+.131,4)
            border(t,ff,0,13.315,B-.009,3.395)
            ff.box(t,0,13.37,H-.421,3.401,.308,.293,'wall10')
    for i,xx in enumerate(xs):
        face.box(g,xx,0,.021,.45,.524,H*5+.24,'white')
        face.box(g,xx,13.36,.02,.329,.378,H*5+.35,'edge10')
        if i in (2,6,14,17,23):pipe(t,face.sub(0,-.217),xx-.031,H*5+.342,.16,'edge10',.064)
        for j in range(5):
            face.box(t,xx,0,B+H*j,.484,.548,.17,'black10')
        if i==len(xs)-1:continue
        right=xs[i+1]
        span=right-xx;x=(xx+right)*.5
        for j in range(5):
            ff=face.sub(0,0,H*j)
            # 跨桥接口和教室高窗不冲突
            join=abs(x-iw)<.6 or abs(x-ow)<.6
            if not (join and j<3):
                hand(t,ff,xx+.181,right-.181,-.085,B+.103,3)
                border(t,ff,x,-.05,B,span-.36,.255)
            ff.box(g,xx,1.307,H-.322,.393,2.86,.355,'wall10')
            ff.box(g,x,-.057,H-.356,span,.416,.365,'white')
            for off in [-.19,1.68]:ff.box(t,x,off,B-.006,span,.057,.009,'joint10')
            if j<3 and abs(x-ow)<.6:
                ff.box(t,ow,2.63,H-.389,3.539,.217,.453,'wall10')
                for k in [-1,1]:
                    ff.box(g,ow+k*1.883,2.608,.215,.396,.237,H-.198,'edge10')
                    ff.box(v,ow+k*1.685,2.549,.228,.085,.086,3.399,'win10')
            elif join and j<3:
                glazing(v,ff,x,2.62,B+.083,span-.52,2.86,'classGlass10',3,2,'win10',.062)
                for k in [-1,1]:ff.box(v,x+k*.096,2.465,B+.88,.046,.06,.587,'silver')
            else:room(v,ff.sub(0,2.631),x,B,H,span,i+3*j,i%3==1 or i in (5,16,21))
            rear=ff.sub(x,13.446,0,180)
            if j<3 and abs(x-ow)<.6:continue
            lite(v,rear,0,0,B+.881,span-.76,1.904,i*3+j,4)
            if (j+i*2)%9==1:
                rear.box(t,.12,-.32,.26,1.142,.61,.68,'tower10')
                rear.rod(t,(.34,-.618,.57),(.34,-.651,.57),.261,'steel',14)
                for k in range(6):rear.box(t,.34,-.663,.36+k*.083,.392,.029,.031,'silver')
    for j in range(5):
        zz=j*H
        face.box(g,(x1+x0)/2,1.181,zz-.082,w+.329,3.104,B+.073,'white','floor10')
        face.box(g,(x1+x0)/2,13.261,zz,w+.13,.381,.32,'edge10')
        grid(t,face,(x0+x1)/2,1.289,zz+B-.009,w-.1,2.532,.849,.738)
        for fy in (.245,2.345):
            face.box(t,(x1+x0)/2,fy,zz+B-.005,w,.094,.008,'black10')
    end=Frame(x1+.012,-124.31,z,90)
    for j in range(5):
        lite(v,end,1.083,-.021,j*H+1.4,3.888,1.72,2*j,4)
        end.box(t,0,0,j*H,12.08,.26,.158,'white')
        hand(t,end,-6.91,-4.411,-.032,B+j*H,2)
    roof(r,Frame((x0+x1)/2,-124.79,z),w+.46,13.922,H*5,True,2.46)
    # F91_22 北屋面高差缝位于近中跨偏外，没有支持旧版两端大机房的依据。
    layer='01 北楼五层'
    finish(u,g,layer,'北楼 │ 主体、方柱与廊板',.019)
    finish(u,t,layer,'北楼 │ 分跨栏杆、踢脚与缝线')
    finish(u,v,layer,'北楼 │ 门窗、灯具及顶侧管线',0,'P21_14 H01_04 P22_21 TA08_07 TA08_11')
    finish(u,r,layer,'北楼 │ 砖面、排水沟与檐口',0,'F91_09 F91_22','屋顶灰褐色和横向亮带可辨，铺砖尺寸与做法估计')
def stair_flight(g,t,f,width,dz,run,count,rail='cap10'):
    # 端部楼梯在两侧平台之间升高半层，底板留空，不使用实心大楔。
    for i in range(count):
        h=dz*(i+1)/count;cy=(i+.5)*run/count
        f.box(g,0,cy,h-.245,width,run/count+.008,.245,'wall10','hall10')
        f.box(t,0,i*run/count,h-.043,width+.018,.049,.044,'white')
    f.beam(g,(0,0,-.105),(0,run,dz-.105),width,.216,'wall10')
    for k in (-1,1):
        x=k*(width-.083)/2
        for i in range(count+1):
            y=run*i/count;h=i*dz/count
            f.box(t,x,y,h,.043,.049,.986,rail)
        for h in (.47,.979):f.beam(t,(x,0,h),(x,run,dz+h),.062,.065,rail)
def steps(u,s,a):
    x0=a[0]
    g,t,r=Mesh(),Mesh(),Mesh();z=u.base
    f=Frame(0,0,z)
    # 朝轴线伸出，南面截角。P21_14 的灰色后墙、细青玻边与室外机。
    pts=[(x0+.2,-131.51),(32.15,-129.914),(31.24,-128.927),(31.24,-124.272),(x0+.2,-124.272)]
    f.box(g,(31.25+x0)/2,-122.54,0,x0-31.25,3.66,H*5+.69,'tower10')
    mullions(t,f.sub(31.19,-121.63,.27,-90),2.371,H*5+.234,2,10,1)
    for level in range(6):
        zz=level*H
        if level==5:
            g.prism(pts,z+zz,.338,'white','roofClay10')
            for q,b in zip(pts,pts[1:]+pts[:1]):
                f.beam(r,(*q,zz+.65),(*b,zz+.65),.22,.77,'white')
                f.beam(r,(*q,zz+1.063),(*b,zz+1.063),.302,.079,'cap10')
            roof(r,f.sub((31.25+x0)/2,-122.54),x0-31.25,3.49,H*5,False)
            break
        f.box(g,x0-1.04,-128.07,zz-.019,2.55,6.37,.266,'edge10','hall10')
        f.box(g,32.34,-127.24,zz+H/2-.033,2.2,5.26,.281,'edge10','hall10')
        run=x0-2.273-33.437
        # 每跑 12 级分两跑的折返形态，深度和步数为推定。
        stair_flight(g,t,f.sub(x0-2.269,-126.472,zz+B,90),1.99,H/2,run,12)
        stair_flight(g,t,f.sub(33.431,-128.587,zz+H/2+B,-90),1.837,H/2,run,12)
        hand(t,f.sub(31.26,-127.25,zz,-90),-2.46,2.46,0,H/2+B,4,False)
        f.beam(g,(32.12,-129.914,zz+2.05),(x0,-131.36,zz+.093),.434,.491,'wall10')
        for j in range(3):
            dz=.425+.24*j;f.beam(t,(32.12,-129.914,zz+2.11+dz),(x0,-131.36,zz+.156+dz),.058,.048,'cap10')
        for j in range(10):
            q=(j+.5)/10
            f.box(t,32.12+(x0-32.12)*q,-129.914-1.446*q,zz+2.11-1.954*q,.044,.044,.912,'cap10')
        for q in (-1,1):
            middle=-123.53+q*.287
            f.box(t,30.985,middle,zz+1.11+q*.637,.519,.922,.597,'ivory')
            f.rod(t,(30.75,middle,zz+1.402+q*.637),(30.692,middle,zz+1.402+q*.637),.218,'stone',12)
    for x,y in [(31.39,-128.91),(31.39,-124.43),(32.21,-129.96),(x0,-124.42)]:
        f.box(g,x,y,0,.354,.387,H*5+.381,'white')
    layer='02 端部折返梯'
    finish(u,g,layer,'端梯 │ 双跑、平台、斜梁与方柱',.016)
    finish(u,t,layer,'端梯 │ 细栏、青玻与空调箱',0,'P21_14 M03_02 F91_09','二教可辨空调与竖向玻璃，一教采用同类做法，室外机数、栏杆及转折尺度待核')
    finish(u,r,layer,'端梯 │ 斜切檐与凹屋顶')
def walk(u,s,a,outer=False):
    _,_,iw,ow,_,ty=a
    x=ow if outer else iw
    south=ty if outer else -155.82
    north=-131.32
    cy=(south+north)/2
    d=north-south;w=4.46
    n=5 if outer and s>0 else 6
    layer='04 湖侧西廊' if s<0 and outer else '04 湖侧东廊' if outer else '03 近广场连廊'
    name=layer.split()[-1]
    g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    f=Frame(x,cy,u.base)
    # 西口中间保持开放，柱子不立在原有通道上。以通行带为中间一跨。
    spans=[-d/2+d*i/n for i in range(n+1)]
    if outer and s<0:
        cut=-145.54-cy
        spans=[-d/2,-d/2+3.42,cut-2.51,cut+2.51,cut+6.46,cut+10.41,d/2]
    width=w-.411
    for j in range(3):
        F=f.sub(0,0,j*H)
        F.box(g,0,0,-.071,w+.069,d+.011,B+.067,'edge10','floor10')
        grid(t,F,0,0,B-.003,w-.18,d,.814,.792,'joint10',.011)
        if j:
            for k in (-1,1):
                F.box(t,k*(width/2-.285),0,B-.002,.155,d,.004,'black10')
        for i,yy in enumerate(spans):
            if i not in (0,len(spans)-1):
                for k in (-1,1):
                    F.box(g,k*width/2,yy,0,.431,.446,H,'white')
                    F.box(t,k*width/2,yy,B-.008,.45,.457,.16,'black10')
                    F.box(t,k*width/2,yy,B+.15,.458,.464,.033,'win10')
            F.box(g,0,yy,H-.383,w-.045,.397,.331,'edge10')
            if i==len(spans)-1:continue
            hi=spans[i+1]
            d0=hi-yy;yc=(hi+yy)*.5
            disc(v,F,0,yc,H-.073,.137)
            for k in (-1,1):
                R=F.sub(k*width/2,yc,0,k*90)
                R.box(g,0,0,H-.344,d0,.414,.339,'wall10')
                R.box(t,0,-.232,H-.086,d0-.014,.038,.022,'stone')
                R.box(t,0,.258,H-.176,d0,.072,.062,'stone2')
                if j==0 and outer and ((s<0 and i==2)or(s>0 and i==1)):
                    R.box(t,0,-.33,B-.055,d0-.444,.611,.056,'hall10')
                    R.box(t,0,-.74,.111,d0-.448,.278,.054,'granite')
                    continue
                border(t,R,0,.017,B-.009,d0-.296,.242)
                hand(v,R,-d0/2+.219,d0/2-.219,.02,B+.145,3)
        for k in (-1,1):
            F.box(v,k*.935,-d/2+.284,.226,1.768,.068,.032,'silver')
        F.box(g,0,0,H-.076,w,d,.079,'wall10')
    f.box(r,0,0,H*3,w+.03,d,.229,'white','hall10')
    grid(r,f,0,0,H*3+.234,w-.24,d,3.36,1.5,'tileM10',.053,True)
    for k in (-1,1):
        f.box(r,k*(w/2-.086),0,H*3+.167,.209,d,.698,'white')
        f.box(r,k*(w/2-.086),0,H*3+.865,.257,d+.05,.058,'cap10')
        f.box(r,k*(w/2-.117),0,H*3+.941,.083,d,.089,'silver')
        for yy in spans:f.box(r,k*(w/2-.117),yy,H*3+.889,.073,.066,.112,'silver')
    if not outer:
        # 航拍里靠广场外缘为渐收的一列挑梁，桥面主体仍为直线。
        p=[]
        for i in range(13):
            q=i/12
            xx=-w/2-1.72-.17*q-4.03*q*q
            yy=-d/2+d*q
            p.append((xx,yy))
            f.box(r,(xx-w/2)/2,yy,H*3-.223,-xx-w/2+.06,.174,.296,'white')
        for l,h in zip(p,p[1:]):f.beam(r,(*l,H*3-.122),(*h,H*3-.122),.149,.25,'wall10')
    finish(u,g,layer,name+' │ 立柱、梁与薄板',.019)
    finish(u,t,layer,name+' │ 横缝、石材墙脚与收边')
    finish(u,v,layer,name+' │ 蓝栏与吸顶灯',0,'P22_21 P22_22 H01_04')
    finish(u,r,layer,name+' │ 檐顶、菱形分缝与挑梁',0,'F91_22 F91_09 P21_13 H01_04','按 H01_04 推定三层通行，屋面菱格和外挑宽度估计')
def ringwall(g,t,f,cy,cz,r,thk):
    """x 向贯通圆洞。四角和弧边同一拓扑，避免以深色圆片冒充洞。"""
    L=r+.51
    layers=[]
    for order in range(2):
        pts=[]
        for i in range(48):
            ang=math.tau*(i/48)
            v=cos(ang);h=sin(ang)
            scale=L/max(abs(v),abs(h)) if order else r
            pts.append((cy+scale*v,cz+scale*h))
        layers.append(pts)
    inner,outer=layers
    def pt(s,p):return f.pt(thk*s/2,*p)
    for i in range(48):
        j=(i+1)%48
        # 正面 x 正向，内缘面朝圆心。
        a,b,c,d=pt(1,inner[i]),pt(1,outer[i]),pt(1,outer[j]),pt(1,inner[j])
        e,h,l,m=pt(-1,inner[i]),pt(-1,outer[i]),pt(-1,outer[j]),pt(-1,inner[j])
        g.quad(a,b,c,d,'white');g.quad(e,m,l,h,'white')
        g.quad(d,m,e,a,'black10');g.quad(b,h,l,c,'white')
        for s in [-1,1]:
            t.rod(pt(s,inner[i]),pt(s,inner[j]),.047,'silver',7)
    return L
def opening(u,s,a):
    _,_,iw,xo,tip,ty=a
    z=u.base;g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    F=Frame(72.87,0,z)
    l=-176.87;h=-168.289;cy=-172.971;cz=10.41;H0=H*4+1.072
    q=ringwall(g,t,F,cy,cz,1.949,.483)
    for y1,y2,z1,z2 in [(l,h,.042,cz-q),(l,h,cz+q,H0),(l,cy-q,cz-q,cz+q),(cy+q,h,cz-q,cz+q)]:
        F.box(g,0,(y1+y2)*.5,z1,.483,y2-y1,z2-z1,'white')
    F.box(t,0,(l+h)/2,.097,.531,h-l+.036,3.158,'tileM10')
    for j in range(5):F.box(t,0,(l+h)/2,.563+j*.582,.545,h-l+.042,.023,'tower10')
    F.box(g,0,(l+h)/2,H0,.59,h-l+.15,.089,'cap10')
    # 平台是后置的开放外廊，能够从地面看穿；每层栏杆与翼楼相接。
    x=75.778;w=5.283
    g.box(x,-172.55,z+.06,w,8.854,.168,'stone',top='hall10')
    for j in range(1,4):
        fr=Frame(x,-174.994,z+j*H)
        fr.box(g,0,1.842,-.136,w,4.127,.371,'wall10','floor10')
        fr.box(g,0,-.091,-.188,w,.218,.498,'white')
        hand(t,fr,-w/2,w/2,-.044,.256,5,False)
        fr.box(g,0,3.912,.054,w,.199,H-.054,'tower10')
        lite(v,fr,1.319,3.763,1.139,1.835,1.697,j)
        fr.box(v,-.718,3.713,.25,1.3,.192,2.662,'green10')
        disc(v,fr,0,1.33,H-.166)
    for i in range(7):
        g.box(x,-176.364+i*1.086,z+H0-.437,w+.094,.24,.387,'wall10')
    g.box(78.73,-166.4,z+.22,.566,20.228,H0-.26,'tileM10')
    g.box(78.748,-166.4,z+H0-.04,.733,20.331,.13,'white')
    for j in range(26):t.box(78.761,-176.534,z+.468+j*.613,.59,.052,.015,'edge10')
    # 后接玻璃楼梯间与屋顶短核，留出门洞
    back=Frame(75.97,-156.121,z,180)
    g.box(75.845,-163.451,z+3.973,5.353,14.807,H0-2.88,'tower10',top='roofClay10')
    g.box(78.096,-163.445,z+.085,.748,14.662,4.065,'tileM10')
    for side in (-1,1):
        F.box(g,2.329+side*2.05,-156.072,0,.324,.374,4.12,'white')
    mullions(v,back.sub(.127,-.224,3.787),5.455,H0-3.107,4,9)
    mullions(v,Frame(78.533,-158.442,z+4.007,90),4.711,H0-3.333,4,9)
    roof(r,Frame(75.821,-160.792,z),5.6,9.234,H0+.046,False)
    for j in range(4):
        y=-156.395;ff=Frame(iw,y,z+j*H,180)
        if j==0:continue
        ff.box(t,0,0,.047,4.067,.408,3.134,'edge10')
        glazing(t,ff,0,-.243,.283,3.741,2.727,'classGlass10',4,2,'win10',.049)
        for off in [-1,1]:ff.box(t,off*.085,-.386,1.11,.045,.065,.487,'silver')
    layer='05 圆洞门廊'
    finish(u,g,layer,'南入口 │ 贯通侧墙与三层挑台',.012,'P21_07 F91_09 F93_03','圆洞按透视推断为侧向洞口，孔径与洞后是否有二次构造未实测')
    finish(u,t,layer,'南入口 │ 洞边、平台细栏与石面勒脚')
    finish(u,v,layer,'南入口 │ 内庭蓝绿玻璃梯厅')
    finish(u,r,layer,'南入口 │ 出屋面梯间与顶边')
def low_wings(u,s,a):
    x0,x1,iw,ow,tip,ty=a
    z=u.base;g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    # F91_22 与 F91_09 中短翼朝水一侧为 4 开间，下层向内收，圆洞贴门廊侧面
    w=72.78-tip;xc=tip+w/2
    f=Frame(xc,-168.278,z)
    f.box(g,0,7.763,H+.031,w,9.486,H*3,'paper10')
    f.box(g,0,9.546,0,w,5.907,H+1.33,'tower10')
    f.box(g,0,2.853,.005,w+.31,7.297,.208,'hall10')
    for i in range(5):
        xx=(i-2)*w/4
        f.box(g,xx,0,0,.425,.524,4*H+.135,'white')
        f.box(g,xx,5.827,0,.41,.437,4*H-.1,'wall10')
        f.box(t,xx,0,.21,.468,.552,.417,'tileM10')
        if i==4:continue
        xt=xx+w/8
        glazing(v,f,xt,6.566,.269,w/4-.23,3.292,'classGlass10',4,2,'win10',.066)
        for j in range(1,4):
            F=f.sub(0,0,j*H)
            F.box(g,xt,1.429,0,w/4,3.564,.269,'edge10','hall10')
            F.box(g,xt,.064,.096,w/4,.183,.872,'wall10')
            F.box(t,xt,.057,.967,w/4,.26,.078,'white')
            F.box(g,xt,.018,H-.823,w/4,.348,.86,'wall10')
            F.box(g,xt,.042,H-1.11,w/4-.17,.253,.305,'edge10')
            F.box(t,xt,-.08,1.216,w/4-.256,.064,.064,'silver')
            room(v,F.sub(0,2.994),xt,.263,H,w/4,i+j,(i+j*2)%4==2)
    for j in range(4):
        for i in range(3):
            F=f.sub(-w/2-.029,5.912+i*2.514,j*H,-90)
            lite(v,F,0,0,.981,1.75,1.648,i+j,2)
        for i in range(3):
            F=f.sub(-w/2+2.684+i*(w-3.15)/3,12.562,j*H,180)
            lite(v,F,0,0,1.175,3.329,1.531,i+j,4)
    f.box(g,-w/2-.026,1.511,H,.324,3.729,H*3,'wall10')
    f.box(g,0,2.183,.073,w+.393,8.814,.15,'hall10')
    f.box(g,w*.42,9.879,.086,3.68,13.904,.118,'hall10')
    # 近中轴两道窄肋、北面灰白端墙
    for q in (1.14,2.39):f.box(t,-w/2-.238,q,H+.096,.142,.133,H*3,'white')
    roof(r,f.sub(0,6.036),w+.55,13.062,H*4,False,2.166)
    layer='06 南楼与临湖端翼'
    finish(u,g,layer,'临水短翼 │ 四跨架空、廊柱与挡板',.013)
    finish(u,t,layer,'临水短翼 │ 压顶与端肋')
    finish(u,v,layer,'临水短翼 │ 高位横窗和低层玻璃')
    finish(u,r,layer,'临水短翼 │ 陶砖屋面和收边')
    long_wing(u,s,a)
def long_wing(u,s,a):
    x0,x1,iw,ow,tip,ty=a
    z=u.base;layer='06 南楼与临湖端翼'
    # 南楼长段。朝院的一面是外廊，朝南为分格窗。
    g,t,v,r=Mesh(),Mesh(),Mesh(),Mesh()
    x0=78.85;x1=ow-.47;w=x1-x0
    front=Frame(0,-175.981,z)
    back=Frame(0,-159.634,z,180)
    front.box(g,(x0+x1)/2,6.893,0,w,13.75,H*4,'wall10')
    n=10
    for i in range(n+1):
        xx=x0+w*i/n
        front.box(g,xx,-.228,0,.387,.536,H*4+.382,'edge10')
        back.box(g,-xx,.016,0,.383,.447,H*4+.34,'white')
        if i==n:continue
        xp=xx+w/(2*n)
        for j in range(4):
            z0=H*j
            lite(v,front,xp,-.061,z0+1.091,w/n-.528,2.084,i+j,4)
            F=back.sub(-xp,0,z0)
            room(v,F.sub(0,2.553),0,B,H,w/n,i+j,i%3==0)
            F.box(g,0,1.24,H-.266,w/n,2.96,.267,'edge10')
            F.box(g,0,1.267,-.046,w/n,3.09,.28,'white','hall10')
            border(t,F,0,.043,B,w/n-.266,.21)
            hand(t,F,-w/(2*n)+.18,w/(2*n)-.18,-.011,B+.144,3)
        if i%4==3:pipe(t,front.sub(0,-.418),xx+.04,H*4+.39)
    for j in range(5):
        front.box(g,(x1+x0)/2,-.126,H*j,w,.396,.301,'edge10')
    roof(r,Frame((x1+x0)/2,-167.678,z),w+.176,17.302,H*4,True)
    r.box((x1+x0)/2,-160.698,z+H*4+.319,w-.23,2.792,.039,'roofAsh10')
    finish(u,g,layer,'南楼 │ 内外立面与回廊',.014)
    finish(u,t,layer,'南楼 │ 廊边铝栏与排水管')
    finish(u,v,layer,'南楼 │ 窗墙与教室门')
    finish(u,r,layer,'南楼 │ 屋面和压缝')
    g,t,r=Mesh(),Mesh(),Mesh()
    x=ow+4.939;len0=ty+170.91;cy=(ty-170.91)/2
    f=Frame(x,cy,z)
    f.box(g,0,0,0,11.1,len0,H*4,'wall10')
    for j in range(4):
        ff=f.sub(0,0,H*j)
        # 临湖踏廊接入点和长翼接入点保持开放
        for side in (-1,1):
            F=ff.sub(side*5.584,0,0,90*side)
            for i in range(4):
                if side<0 and i<3:continue
                if STAGE>=17 and s<0 and side>0 and i>=2:continue
                lite(t,F,len0*((i+.5)/4-.5),0,.981,2.123,1.786,j+i,3)
            F.box(g,0,0,.08,len0+.218,.189,.18,'ivory')
        if j>0:lite(t,ff.sub(0,-len0/2-.053),.098,0,1.336,5.318,1.382,j,5)
        else:glazing(t,ff.sub(0,-len0/2-.053),.218,0,.297,4.42,2.919,'classGlass10',4,2,'silver')
        F=ff.sub(-4.724,len0/2+.071,0,180)
        glazing(t,F,0,0,.273,3.632,2.92,'classGlass10',4,2,'win10')
        F.box(g,0,.431,.086,4.441,.677,3.826,'tower10')
        for i in range(2):
            lite(t,F,-4.166-3.206*i,0,1.032,2.294,1.657,i+j,3)
        ff.box(g,0,-len0/2-.023,.244,11.3,.264,.182,'white')
    if STAGE>=17 and s<0:
        F=f.sub(5.61,len0/2-3.89,0,90)
        F.box(g,0,0,.05,7.771,.258,16.116,'clad17')
        F.box(t,0,-.157,.061,7.773,.094,4.016,'ashlar17')
        for j in range(16):F.box(t,0,-.209,.39+.221*j,7.777,.014,.011,'joint17')
        for j in range(4):F.box(t,0,-.142,3.84+j*H,7.777,.107,.139,'edge10')
    roof(r,f,11.5,len0+.26,H*4,False)
    if s>0:
        # F91_22 北侧的外廊接房见 v22 角墙。
        if STAGE<22:
            roof_stub10(r,g,f,len0)
        # F91_22 外廊接房与屋顶的小方间
        g.box(ow+3.687,(ty-131.338)*.5,z+3.651,3.018,-131.339-ty,.174,'glassBlue10')
        for i in range(15):g.box(ow+3.687,ty+.154+i*(-131.62-ty)/14,z+3.846,3.026,.069,.071,'silver')
    finish(u,g,layer,'临湖端翼 │ 退台与北侧接口',.012)
    finish(u,t,layer,'临湖端翼 │ 湖侧窗带与过厅')
    finish(u,r,layer,'临湖端翼 │ 端屋顶高差与女儿墙')
def roof_stub10(r,g,f,len0):
    f.box(r,-6.446,len0/2-1.736,H*4+.046,10.32,4.741,1.462,'tower10','roofAsh10')
    roofedge(r,f.sub(-6.446,len0/2-1.736),10.31,4.75,H*4+1.506,'edge10',.209)
    f.box(g,-6.447,len0/2-1.836,H*3,10.312,4.695,H+.23,'tower10')
    f.box(g,-4.871,len0/2-1.933,H*2,6.684,4.536,H+.079,'wall10')
def waterside(u,s,a):
    g,t,v=Mesh(),Mesh(),Mesh()
    # F91_09 池沿为折角 L，长臂延至短翼下方。顶面留缝，角部内外石缘独立。
    f=Frame(0,0,u.base)
    p=[(36.54,-178.482),(68.489,-178.482),(68.489,-172.7),(49.954,-172.7),
       (49.954,-166.119),(36.54,-166.119)]
    q=[(37.14,-177.882),(67.889,-177.882),(67.889,-173.3),(49.354,-173.3),
       (49.354,-166.719),(37.14,-166.719)]
    g.prism(p,u.base+.016,.463,'tileM10','granite')
    g.prism(q,u.base+.476,.058,'pond10','pond10')
    for j,(x,y) in enumerate(p):
        i=(j+1)%len(p)
        g.prism([p[j],p[i],q[i],q[j]],u.base+.465,.156,'pondR10','tileL10')
        b=(p[i][0],p[i][1])
        for k in range(1,round(dist((x,y),b)/1.642)):
            a0=k/round(dist((x,y),b)/1.642)
            y1=y+(b[1]-y)*a0;x1=x+(b[0]-x)*a0
            f.box(t,x1,y1,.62,.014 if y1==y else .638,.638 if y1==y else .014,.007,'joint10')
    for i,(x,y) in enumerate(((41.12,-174.68),(42.77,-169.701),(47,-175.32),(54.17,-175.12),(60.49,-175.41),(63.445,-175.669))):
        f.cyl(v,x,y,.536,.982,.102,'tileM10',10)
        for j in (0,1,2):
            x0,y0=f.xy(x+.413*cos(j*2.114+i),y+.404*sin(j*2.114+i))
            v.ball(x0,y0,u.base+.684,.517,.375,.449+.27*((i+j)%2),'pondR10',7,5,.47*j,.096)
    for x in (30.461,32.328,34.231):f.box(g,x,-171.23,.16,.82,2.33,.199,'granite')
    f.box(g,53.421,-173.16,.017,40.361,16.171,.206,'walk','hall10')
    grid(t,f,53.421,-173.16,.225,40.36,16.17,1.545,1.573,'tileM10',.024)
    # 方块收边与两棵树之间的步路
    f.box(g,45.335,-161.099,.019,20.102,8.261,.201,'walk','hall10')
    grid(t,f,45.335,-161.099,.222,20.102,8.261,1.55,1.551,'tileM10',.022)
    layer='07 水池与内院'
    finish(u,g,layer,'明德 │ L 形池岸、低池壁与周边方砖',.008,'F91_09 F91_22 P21_07','池深、局部铺地与供水现况不明')
    finish(u,t,layer,'明德 │ 分石与砖缝')
    finish(u,v,layer,'明德 │ 池内暗色点景',0,'F91_09 P21_07','仅按深色轮廓建低矮组合，未判定题材、设备或材质')
def beds(s):
    if STAGE>=22:
        from courts22 import boxes
        return boxes(s)
    # 留出 U15 的中央东西通道。两棵居中的小树分列通道南北，不在轴线上补一堵绿篱。
    if s>0:
        return [(89.74,-135.12,18.32,5.43,[(86.57,-135.53),(94.48,-135.12)]),
                (90.61,-155.215,18.97,5.742,[(86.41,-155.3),(94.4,-155.51)]),
                (101.55,-141.213,3.07,3.13,[(101.55,-141.21)]),
                (107.116,-151.751,3.49,3.47,[(107.12,-151.73)]),
                (113.231,-142.12,3.43,3.44,[(113.2,-142.138)]),
                (86.015,-146.24,3.543,3.47,[(86.02,-146.268)])]
    return [(89.6,-135.527,18.46,5.72,[(86.64,-135.672),(94.28,-135.48)]),
            (89.83,-154.979,18.394,5.621,[(86.74,-155.13),(94.12,-154.732)]),
            (102.11,-142.886,2.38,2.45,[(102.114,-142.916)]) if STAGE>=17 else (103.244,-140.669,3.465,3.568,[(103.219,-140.661)]),
            (108.275,-149.18,3.167,3.24,[(108.279,-149.18)]) if STAGE>=17 else (108.275,-151.48,3.418,3.465,[(108.279,-151.48)]),
            (114.218,-140.77,3.455,3.449,[(114.22,-140.77)])]+([(91.738,-143.17,2.54,2.314,[(91.731,-143.15)]),(94.113,-150.47,3.25,3.196,[(94.11,-150.47)])] if STAGE>=17 else [])
def court(u,s,a):
    if STAGE>=22:
        from courts22 import teaching
        return teaching(u,s,a)
    g,t,v=Mesh(),Mesh(),Mesh()
    f=Frame(0,0,u.base)
    w=44.57;d=27.911
    f.box(g,97.836,-145.492,.01,w,d,.201,'tileL10')
    R=random.Random(132)
    for i in range(12):
        for j in range(8):
            x=97.836+w*((i+.5)/12-.5);y=-145.492+d*((j+.5)/8-.5)
            m=R.choice(('858485','919191','838283','969393','918d8b'))
            f.box(g,x,y,.202,w/12-.177,d/8-.168,.019,m)
            grid(t,f,x,y,.222,w/12-.178,d/8-.169,.85,.85,'joint17' if STAGE>=17 else 'tileM10',.016)
    for x,y,dx,dy,ps in beds(s):
        f.box(v,x,y,.214,dx,dy,.131,'tileL10')
        f.box(v,x,y,.325,dx-.366,dy-.37,.038,'earth')
        if dx>10:
            f.box(v,x,y,.348,dx-.42,dy-.41,.244,'hedge')
            for i in range(14):
                for j in range(3):
                    v.ball(x+(i-6.5)*1.273,y+(j-1)*1.519,u.base+.596,.86,.783,R.uniform(.158,.36),R.choice(('garden10','bush','hedge')),6,4,0,.064)
        else:
            f.box(v,x,y,.356,dx-.362,dy-.383,.032,'garden10')
            for k in (-1,1):
                f.box(v,x+k*(dx/2-.078),y,.318,.137,dy,.099,'stone')
                f.box(v,x,y+k*(dy/2-.078),.318,dx,.137,.099,'stone')
    for j in range(11):
        for k in (-1,1):
            f.box(v,79.3+3.709*j,-145.476+k*13.462,.214,3.588,.21,.013,'win10')
    # F91_22 靠东侧为铺地；U15 一教西口一直能走进庭院。
    if s<0:
        f.box(g,128.534,-145.54,.037,10.422,4.234,.187,'walk','hall10')
        grid(t,f,128.54,-145.54,.224,10.42,4.231,.794,.831,'tileM10')
    else:
        f.box(g,134.741,-140.944,.025,21.735,19.37,.167,'walk','hall10')
        grid(t,f,134.741,-140.944,.193,21.725,19.352,1.339,1.336,'tileM10',.015)
        for j in range(3):f.box(g,145.693+j*.361,-140.88,.014,.369,19.354,.167-j*.045,'stone2')
    layer='07 水池与内院'
    if STAGE>=17:
        # 实景矩形石穴、行列式方砖和树下矮篱。
        for x,y,dx,dy,ps in beds(s):
            if dx>10:continue
            for k in (-1,1):
                f.box(v,x+k*(dx/2-.107),y,.315,.221,dy,.431,'tileM10','tileL10')
                f.box(v,x,y+k*(dy/2-.114),.315,dx,.223,.428,'tileM10','tileL10')
            if abs(y+145.54)>2.1:
                f.box(v,x,y,.431,dx-.488,dy-.49,.445,'garden10','hedge')
    finish(u,g,layer,'庭院 │ 深灰分格、通道与外坪')
    finish(u,t,layer,'庭院 │ 铺装细缝')
    finish(u,v,layer,'庭院 │ 长树池、独立方穴与排水收边',.013,'F050 F051 F052 F91_22 F91_09 U15'if STAGE>=17 else 'F91_22 F91_09 U15','矩形石穴与矮篱按一教内院。二教平面依俯拍，树种和尺寸估计'if STAGE>=17 else '二教按照片判断格长、树距，一教类推且保留横向通道，树数与品种为示意')
def court_trees(trees):
    for s,zone in [(-1,'S2'),(1,'S3')]:
        existing=[k for k in trees.plantlog if k[0]==zone and abs(k[2])in (84,108) and k[3] in (-153,-140)]
        assert len(existing)==4,(zone,existing)
        pts=[(s*xx,yy)for x,y,w,d,ps in beds(s)for xx,yy in ps]
        for log,(x,y) in zip(existing,pts):
            o=bpy.data.objects[log[5]]
            o.location=(x,y,5.06)
            log[2:4]=[round(x,2),round(y,2)]
        for i,(x,y) in enumerate(pts[4:]):
            trees.plant(zone,x,y,5.42+.421*(i%3),'香樟',5.06,.806,sep=.1)
        for i,(x,y)in enumerate([(48.7,-139.22),(57.54,-150.04),(63.7,-134.82),(51.023,-151.81)]):
            trees.plant(zone,x*s,y,5.736+.311*i,'香樟',4.73,.831,sep=3.45)
def build(u):
    s=-1 if u.key=='S2.01' else 1
    a=values(s)
    hall(u,s,a);steps(u,s,a)
    walk(u,s,a,False);walk(u,s,a,True)
    opening(u,s,a);low_wings(u,s,a)
    waterside(u,s,a);court(u,s,a)
