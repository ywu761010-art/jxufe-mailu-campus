"""v05 南区生活区局部。参照 P20_09、P21_24、C08_07，未获建筑立面图。"""
from modules import *
def second(u,g,t,r,f,w,d,h):
    a=f.sub(-w/2,0,0,-90)
    # 面朝西，左为北。入口门斗、较深的高檐、白色门墙与传统直书题名。
    a.box(g,-19.14,-2.5,0,2.58,5.28,12.6,'wall')
    glazing(t,a,-19,-5.27,1,1.14,10.66,'glass2',1,6)
    panelgrid(t,a,-10.35,-.46,.26,14.8,11.64,10,6,'deep',19,'silver',.085)
    for x in [-16.85,-11.5,-5.9]:
        a.box(g,x,-1.21,0,.83,1.61,12.69,'ivory')
        a.box(g,x,-1.97,.05,.43,.37,12.52,'stone2')
    for x in [-15.9,-15.23,-9.8,-9.23]:
        a.cyl(t,x,-3.54,.21,.243,12.02,'silver',14)
        a.cyl(t,x,-3.54,.21,.354,.5,'slate',16)
    awning(r,a,-10.59,-2.22,12.23,17.82,5.8,'ivory',.133,1.1)
    for y in [-4.92,-3,-1]:a.box(r,-10.52,y,12.07,18.22,.28,.36,'metal')
    for x in [-13.29,-8.08]:
        a.box(t,x,-1.52,.25,5.1,2.65,3.3,'glass2')
        glazing(t,a,x,-2.92,.38,4.87,2.43,'glass2',4,1,'bronze',.066)
        a.box(t,x,-2.9,2.92,5.13,.33,.98,'red' if x>-10 else 'limestone')
        a.box(t,x,-3.16,2.91,5.16,.83,.117,'gold')
    a.box(g,4.85,-.56,8.8,16.91,1.55,4.63,'ivory')
    panelgrid(t,a,4.63,-1.4,9.75,16.23,3.03,13,2,'sky',6,'metal',.066)
    a.box(r,4.92,-1.13,12.92,18.31,2.62,.57,'stone2','roof')
    a.box(g,7.34,-2.04,4.37,24.58,4.16,5.15,'ivory')
    a.box(g,-3.26,-2.19,.24,3.43,4.77,9.98,'stone2')
    a.box(g,-3.26,-4.61,.32,3.08,.28,9.96,'ivory')
    for j,ch in enumerate('第二食堂'):
        glyph('二食堂 · '+ch,ch,a.pt(-3.28,-4.814,8.28-j*1.44),1.16,1.14,.075,'bronze',*unitgroup(u),yaw=-90,font='STKAITI.TTF')
    for j in range(8):
        x=-.17+j*2.04+.54*(j//4)
        glazing(t,a,x,-4.21,5.47,1.34,2.59,'glass2',1,1,'silver',.105)
        a.box(t,x,-4.28,7.21,1.47,.1,.102,'metal')
        a.box(t,x,-4.34,5.38,1.64,.34,.107,'stone2')
    panelgrid(t,a,6.94,-1.01,.29,17.8,3.54,12,2,'deep',16,'silver',.085)
    a.box(g,17.79,-2.19,0,4.84,4.88,10.24,'ivory')
    for x in [1.32,11.9]:a.box(g,x,-2.87,.13,.67,.9,4.21,'wall')
    a.box(t,7.14,-4.32,3.97,17.73,.46,1.029,'brickred')
    for zz in [3.97,4.96]:a.box(t,7.14,-4.58,zz,17.74,.053,.05,'bronze')
    # 门店名、布篷和临时条幅未复现
    a.box(g,1.23,-2.43,.03,35.21,5.1,.35,'granite','marble')
    stair(t,a,35.17,.84,.18,.213,2,'stair',1.21,-5.82)
def helou(gr,t,r,f,w,d,h,bays,pitch,is_inner=False):
    # 成排空调之外可辨顶层通风口、立管和最高层的深色隔窗
    for i in range(bays):
        x=(i+.5-bays/2)*pitch
        f.box(gr,x,-.041,h-2.91,pitch*.554,.365,3.03,'greyBlue')
        f.box(t,x,-.239,h-2.35,pitch*.344,.085,1.78,'slate')
        for v in range(13):
            f.box(t,x,-.301,h-2.33+v*.134,pitch*.364,.108,.057,'silver')
        if i%2==1 and not is_inner:
            f.rod(t,(x+.779,-.213,.22),(x+.779,-.213,h-.17),.061,'metal',7)
            for j in range(1,int(h/3.05)):
                f.rod(t,(x+.779,-.215,j*3.05+.4),(x+.779,-.215,j*3.28+.52),.075,'steel',8)
    f.box(r,0,0,h-.14,w+.03,.4,.44,'aqua')
def hewall(g,t,r,b,z):
    # 端墙内侧五列六排横窗可按 P21_24 辨认。外侧门洞依据 P20_10 与总平关系估计。
    x,y,w,d,a=b.ab;f=Frame(x,y,z,a);h=b.h
    light='heAqua'
    f.box(g,0,0,.1,w,d,h-.1,light,'roof')
    for s in [-1,1]:
        q=f.sub(s*w/2,0,0,90*s)
        for i in range(5):
            for j in range(6):
                if s<0 and j==5 and i in [1,2]:continue
                x0=(i-2)*3.48-1.31
                z0=26.05-7.8-j*3.15
                glazing(t,q,x0,-.093,z0-.677,2.16,1.35,'glass5' if (j+2*i)%5 else 'glass',3,1,'greyBlue',.067)
                q.box(t,x0,-.21,z0-.72,2.26,.31,.081,'greyBlue')
        for dy in [-11.8,-8.6,8.8,11.6]:q.box(t,dy,-.027,.08,.036,.06,h-.1,'blueRail')
        for j in range(7):q.box(t,0,-.026,.97+3.15*j,d,.065,.031,'blueRail')
        if s<0:
            glazing(t,q,-3,-.11,.19,5.82,2.7,'glass2',6,1,'silver')
            awning(r,q,-3,-1.31,3.16,7.6,2.78,'metal',.24)
    roofedge(r,f,w,d,h-.021,'blueRail',.14)
def jinglou(g,t,r,u,f,w,h,n,fr,face):
    # 图注为静庐，未确认 A–E 具体栋号。在临外侧放白色塔架及青色水平挑板。
    fh=h/n
    fr.box(g,0,-.23,h-.06,w,.67,.53,'aqua')
    if not face:return
    for s in [-1,1]:
        cx=s*w*.323
        for side in [-1,1]:
            fr.box(g,cx+side*2.75,-.36,.1,1.11,1.93,h+2.11,'white')
            fr.box(g,cx+side*5.53,-.15,.17,4.46,1.62,h-.23,'jingpink')
            for j in range(n):
                glazing(t,fr,cx+side*5.32,-1.033,j*fh+1.12,1.25,1.07,'glass2',2,1,'metal')
        fr.box(g,cx,-.122,.12,4.59,1.27,h+.05,'wall')
        for j in range(n):
            glazing(t,fr,cx,-.833,j*fh+.596,1.54,1.98,'glass5',2,1,'silver')
            fr.box(g,cx,-1.23,(j+1)*fh-.16,4.77,2.17,.192,'blueRail')
        fr.box(r,cx,-.55,h+1.02,5.6,.98,.49,'ivory')
        for j in range(4):fr.box(r,cx+s*6.96,.12+j*.7,h+.98,7.87,.16,.13,'silver')
    if u.key in ['S5.11','S5.12']:
        # A20 提及 AB 一楼创业商铺，保留简洁的玻璃界面和无品牌招牌。
        n0=24 if u.key=='S5.11' else 18
        length=w-.92;pitch=length/n0
        for k in range(n0):
            v=(k+.5-n0*.5)*pitch
            glazing(t,fr,v,-.38,.25,pitch-.14,2.15,'glass2' if k%3 else 'glass3',4,1,'silver',.081)
            fr.box(t,v,-.558,2.51,pitch-.082,.61,.527,['wood','ivory','board','slate'][k%4])
            fr.box(t,v,-.673,3.023,pitch,.94,.1,'silver')
# 花圃、衣杆和小灌丛。和庐南庭按 P21_24，北庭按 M03_03 并作同类外推。
def court(g,t,q,pad,way,y):
    from trees import plant
    from axis import bed
    pad('S6',83,y,100,27.61,0,'walk',.131)
    z=7.8
    for x in ([47.1,75,102,121.8] if y==180 else [47.1,66,85,104,121.8]):
        w=(34.2 if x==75 else 18.4 if x==102 else 17.84) if x!=121.8 else 15.47
        g.box(x,y,z+.126,w,16.64,.18,'stone',top='earth' if y==180 else 'lawn')
        g.box(x,y,z+.291,w-.39,16.24,.046,'dirt' if y==180 else 'grass')
        for s in [-1,1]:
            g.box(x,y+s*8.24,z+.253,w,.16,.11,'granite')
            g.box(x+s*(w-.14)*.5,y,z+.25,.167,16.62,.12,'granite')
        if y==180 and x==75:
            for v,ch in [(-3.75,'和'),(3.75,'庐')]:
                # P21_24 复位，取土面以上 0.939 m 的字顶拟合两个字框。
                pos=(79.83,y+v-.056,z+.802) if STAGE>=12 else (x+2,y+v,z+.827)
                o=glyph('和庐南庭 │ '+ch,ch,pos,4.875 if STAGE>=12 else 4.72,10.69 if STAGE>=12 else 9.74,.939,'hedge',group('S6','06 入口与庭院'),yaw=90,flat=True,font='msyhbd.ttc')
                if STAGE>=12:o['定位依据']='V31 / P21_24 字顶轮廓。按相对高度拟合，修剪边界估计。'
        elif x==47.1:
            for j in range(5):
                plant('S6',43.1,y-6.3+j*3.15,5.63+.58*(j%3),'香樟',aspect=1.54,sep=2.62)
                if j%2==0:t.ball(51.1,y-6+j*3,z+1.018,.91,.96,.98,'hedge',11,7,.24,.08)
        else:
            bed(t,x+2.27,y,z+.33,3.33,12.53,.87,'hedge',0,False)
            for s in [-1,1]:
                t.ball(x-.43,y+4.64*s,z+.89,.94,1.04,.85,'bush',10,6,.22,.14)
                if y==226 or x==121.8:plant('S6',x-4,y+3.5*s,5.46,'香樟')
    for s in [-1,1]:
        for i in range(20):
            x=36.43+i*4.88
            g.cylinder(x,y+11.04*s,z+.124,.4,.037,'slate',18)
            g.box(x,y+s*10.85,z+.136,.039,5.27,.02,'roadedge')
            g.box(x,y+s*10.85,z+.133,4.89,.04,.019,'roadedge')
        for start in [36,81,104]:
            y0=y+8.72*s
            for j in range(6):
                q.cylinder(start+j*3.28,y0,z+.142,.055,2.17,'steel',7)
                q.rod((start+j*3.28,y0-.44,z+2.13),(start+j*3.28,y0+.44,z+2.13),.041,'metal',7)
            for j in [-1,1]:q.box(start+8.2,y0+j*.42,z+2.115,16.5,.068,.071,'silver')
    way('S6',[(2,y),(22,y)],4)
    way('S6',[(141,y),(160,y)],4)

