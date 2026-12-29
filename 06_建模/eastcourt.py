"""英庐湖侧按 P22_28 与 P21_16，对照 P20_13。群庐庭院按 P22_27。
一张照片看不到的翼部按同区开间估计，柱网与石块均非测绘。
"""
from modules import *
def towers(u,b,g,t,r,z,f,fr,L):
    # 正北面局部横轴指向西；东侧小窗在照片画面左方。
    h=b.h
    fr.box(g,0,-.097,0,L,.28,h+.28,'stone2')
    for s in (-1,1):
        # 接临湖楼梯圆厅的窄腰、石面和壁灯位置的小窗
        fr.box(g,6.1*s,-.176,0,4.92,.56,h+.45,'granite')
        for j in range(5):
            glazing(t,fr,6.92*s,-.516,j*4+1.85,.6,.82,'glass2',1,1,'silver',.04)
            fr.box(g,6.29*s,-.469,j*4+.071,4.15,.31,.192,'ivory')
        fr.box(g,15.392*s,-.41,.03,14.62,.578,h+.51,'stone2')
        for j in range(5):
            # 四组竖窗、灰色腰板和部分格栅，白色立柱通高
            for i in range(4):
                dx=s*(10.176+3.456*i)
                glazing(t,fr,dx,-.79,j*4+.97,2.38,2.49,
                        ('glass3','glass','glass2','glass5')[(j+i)%4],3,3,'silver',.063)
                fr.box(t,dx,-.83,j*4+.19,2.44,.12,.61,'steel')
                for v in range(4):fr.box(t,dx,-.924,j*4+.212+v*.162,2.39,.081,.041,'silver')
                fr.box(g,dx,-.87,j*4+3.61,2.78,.736,.174,'wall')
            for i in range(3):
                for k in (-1,1):
                    dx=(25.02+4.21*i+.814*k)*s
                    glazing(t,fr,dx,-.33,j*4+2.17,.749,.879,
                            'glass2' if (i+j)%3 else 'glass',1,1,'silver',.057,True)
            fr.box(g,29.32*s,-.316,j*4+.071,13.46,.328,.157,'ivory')
        for i in range(5):
            dx=s*(8.46+3.456*i)
            fr.box(g,dx,-1.035,.12,.524,1.63,h+.65,'ivory')
            fr.box(g,dx,-1.84,.078,.247,.145,h+.71,'white')
        fr.box(g,22.68*s,-.59,.04,.54,.88,h+.33,'stone2')
        fr.box(g,29.27*s,-.41,20.28,13.46,.64,.197,'silver')
        # 两翼外端细竖缝
        for i in range(11):
            fr.box(t,(23.37+1.17*i)*s,-.257,.31,.014,.047,19.95,'granite')
    # 玻璃楼梯间随正面球形转角，非简单平面贴片
    x,y=fr.xy(0,-.349)
    g.arcb(x,y,.08,5.03,0,180,z,20.6,'glass2',42,'roof')
    r.arcb(x,y,.08,5.36,0,180,z+20.56,.27,'silver',40,'roof')
    for j in range(5):
        for k in range(12):
            a=k*15
            t.arcb(x,y,4.96,5.12,a,a+15,z+j*4+.43,3.49,['glass','glass3','glass3','glass2'][(k+j//2)%4],4)
        for v in [.397,1.62,3.74]:t.arcb(x,y,4.99,5.177,0,180,z+j*4+v,.081,'metal',44)
        g.arcb(x,y,4.93,5.28,0,180,z+j*4,.411,'silver',46)
    for k in range(13):
        a=k*15
        m=k%4==0
        q=polar(x,y,5.128,a)
        t.box(*q,z+.06,.471 if m else .126,.31 if m else .099,20.64,'metal' if m else 'steel',a)
    g.arcb(x,y,4.97,5.293,0,180,z+19.93,.66,'silver',44)
    r.arcb(x,y,5.16,5.36,0,180,z+20.81,.29,'metal',44)
def ying_inner(b,g,t,fr,L):
    # P20_13 内院纵向格栅，南翼弧廊与跨空联系另建
    for k in range(18):
        x=(k-8.5)*3.925
        for j in range(5):
            glazing(t,fr,x,-.087,.983+j*4,2.46,2.46,['glass3','glass2','glass','glass5'][(j+2*k)%4],3,2,'metal',.075)
            fr.box(t,x,-.17,j*4+.155,2.53,.117,.656,'joint')
            for u in range(3):fr.box(t,x,-.278,j*4+.226+u*.184,2.37,.185,.059,'silver')
        fr.box(g,x+1.639,-.428,.072,.463,1.022,b.h+.45,'white')
    fr.box(g,-35.31,-.41,.04,.635,.95,b.h+.5,'wall')
    for j in range(6):fr.box(g,0,-.122,j*4+.033,L+.19,.411,.17,'porcelain')
def courtyard(b,g,t,fr,L):
    # 群庐向内的两条开放外廊
    w=min(L,40.17);h=b.h
    u0=-4.4 if b.name=='北楼' else 4.4
    fr.box(g,u0,-.061,0,w,.165,h,'ivory')
    for j in range(5):
        z0=.12+4*j
        fr.box(g,u0,-1.09,z0,w+1.26,2.519,.31,'porcelain')
        if j>0:railing(t,fr,u0,-2.233,z0+.318,w,1.111,'silver',1.49,4,.039)
        for i in range(8):
            x=u0+(i-3.5)*w/8
            if (i+j)%3!=0:
                glazing(t,fr,x-.48,-.215,z0+1.32,2.18,1.65,
                        'glass4' if i%2 else 'glass3',3,2,'metal',.063,True)
            else:fr.box(g,x-.51,-.199,z0+1.982,1.839,.172,.397,'frost')
            fr.box(t,x+1.42,-.212,z0+.332,.946,.19,2.497,'wood')
            fr.box(t,x+1.151,-.335,z0+1.32,.071,.111,.206,'metal')
            fr.box(t,x+1.44,-.251,z0+2.892,1.06,.14,.181,'silver')
            fr.box(t,x+2.21,-.238,z0+1.71,.355,.13,.209,'board')
            fr.box(t,x,-1.1,z0+3.993,.99,.271,.047,'led')
    for i in range(9):fr.box(g,u0+(i-4)*w/8,-2.034,.183,.477,.541,h-.012,'white')
    fr.box(g,u0,-1.05,h-.312,w+1.6,2.863,.59,'porcelain')
def garden_detail():
    from trees import plant,R
    from axis import bed
    s=R.getstate()
    g=Mesh();t=Mesh();c=group('S3','04 院落')
    # 庭院石纹与树池。院内净宽按 OSM 外轮廓和照片反推。
    g.box(214,-95.49,7.826,36.31,8.94,.198,'pave')
    for i in range(18):
        g.box(197.16+i*2.01,-95.45,8.025,.027,8.921,.014,'sandstone')
    for j in range(2):
        pts=[(196.19+.481*i,-95.52+(j*2-1)*.49+.56*sin(.31*i+j))for i in range(74)]
        g.stripe(pts,.21,8.046,'goldleaf',.023)
    for j in range(6):
        x=198+j*4.89
        g.box(x,-95,8.023,1.51,1.51,.207,'stone2')
        g.box(x,-95,8.23,1.28,1.28,.034,'mulch')
    for j,(x,y) in enumerate([(199.7,-96.3),(201,-95.99),(214.4,-96.35),(226.4,-94.15),(227.73,-94.45)]):
        t.ball(x,y,8.18,.75,.396,.53+j%2*.395,'washstone',9,6,.113,.316,smooth=False)
    # P22_27：端部走廊横跨院落，四根白柱与栏板。位置沿东侧既有连体。
    for x,ang in [(230.89,-90)]:
        side=Frame(x,-95.39,7.81,ang)
        for j in range(5):
            side.box(g,0,-.844,.12+j*4,9.05,1.976,.28,'ivory')
            if j:railing(t,side,0,-1.72,.41+4*j,5.12,1.11,'steel',1.22,4,.035)
            side.box(g,0,-.187,.38+4*j,2.13,.63,2.47,'glass2')
            side.box(t,0,-.51,.38+4*j,.069,.18,2.49,'silver')
            side.box(t,0,-.536,2.55+4*j,2.13,.188,.063,'silver')
        for dx in (-2.59,0,2.59):side.box(g,dx,-1.62,.02,.36,.41,20.08,'white')
        side.box(g,0,-.844,19.98,9.27,2.33,.36,'white')
    if STAGE<23:
        g.finish('群庐 │ 庭院石地与树池',c,prop={'依据':'P22_27 见浅色铺地、曲线、棕榈和石块。位置估计。'})
        t.finish('群庐 │ 景石',c)
    # 英庐内院增加矮灌和临湖树带，保留西侧通行带
    g=Mesh();R.seed(33145)
    for x,y in [(182,-203.7),(187,-204.85),(199,-204),(214,-215.64),(216.7,-214.66),(202.68,-219.88),(195.37,-219.89),(224.1,-209.66)]:
        plant('S3',x,y,R.uniform(3.92,5.66),'香樟',aspect=1.17,sep=2.07)
        for j in range(7):
            u,v=polar(x,y,1.28,j*360/7)
            g.ball(u,v,5.354,.87,.69,.671,'hedge' if j%3 else 'bush',9,5,.214,.194)
    for x,y in [(193,-171.1),(201.4,-170.24),(211.56,-171.63),(224.43,-170.26),(244.2,-167.1)]:
        plant('S3',x,y,R.uniform(4.65,6.7),'柳',aspect=1.03,sep=2.41)
        g.ball(x,y,5.71,1.73,.83,.78,'leaf',9,6,.175,.199)
    for i in range(10):
        x=177.63+3.51*i
        y=-130.835-(x-176)*.239
        g.box(x,y,5.138,2.809,.76,.337,'porcelain',-13)
        g.box(x,y,5.475,2.57,.596,.138,'leaf',-13)
        for k in range(7):
            g.ball(x-1.11+k*.373,y+.261-k*.086,5.639,.166,.183,.171,'pink' if (k+i)%2 else 'wine',6,4)
    if STAGE<23:
        # P22_28 水面有圆形短桩，数量与落点仅示意
        for x,y in [(182,-142),(190,-139),(188,-147),(182,-154),(196,-151),(200,-160),(205,-140),(202,-145)]:
            if inside((x,y),east):
                g.cylinder(x,y,4.615,.322,.812,'stone',16)
                g.cylinder(x,y,5.41,.352,.101,'granite',18)
    if STAGE>=23:
        R.setstate(s);return  # 保存相邻区域的随机序列。花箱和短桩重做。
    g.finish('英庐 │ 院落绿化、东湖花箱与短桩',c,prop={'依据':'P22_28、P20_13、P21_16。位置估计，设施现状待核。'})
    R.setstate(s)
def court_sky():
    # 窄庭见光面小。让天空漫射照亮柱廊底部，灯具不属于建筑实体。
    for i,p in enumerate(((215,-95.41,21.2),(215,-95.41,13.27))):
        fill=bpy.data.lights.new('内院 · 天光补光',type='AREA')
        fill.shape='RECTANGLE';fill.size=28;fill.size_y=4.26;fill.energy=(3240,723)[i]
        fill.color=(1,.965,.903)
        area=locate(bpy.data.objects.new('AREA · 群庐漫射 '+str(i+1),fill),group('V0','02 采光'),p)
        area.visible_glossy=False

