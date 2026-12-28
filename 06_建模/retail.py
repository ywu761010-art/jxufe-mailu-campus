"""商业街改造后模块。照片 P24、M03_05。只还原店面节奏，不复刻时效性商标。"""
from modules import *
from axis import bed,chair
palette.update({'shopB':'343944','shopTrim':'d08438','shopM':'69564b','shopGlass':'385669','shopStrip':'f6c56b','shopCeil':'745642','shopCherry':'9d263a','shopTile':'a6a4a2','shopT2':'969391','shopT3':'b9b5ae','shopT4':'ada69d','shopDark':'494748'})
labels=['茶饮','面食','烘焙','鲜果','生活服务','书店','便利店','茶饮','餐饮','快递','打印','小吃']
def gr(glass,fr,x,y,z,w):
    pp=max(1,round(w/1.46))
    for j in range(pp):
        xx=(j+.5)*w/pp-w/2+x
        fr.box(glass,xx,y,z+.09,w/pp-.032,.041,1.09,'transparent')
        fr.box(glass,xx-w/pp*.5,y,z,.044,.066,1.19,'silver')
    fr.box(glass,x,y,z+.023,w,.12,.074,'steel')
    fr.box(glass,x,y,z+1.16,w,.089,.058,'silver')
    fr.box(glass,x,y,z+1.21,w,.127,.057,'shopM')
def shops(u,b,g,t,r,z):
    x,y,w,d,a=b.ab
    f=Frame(x,y,z);h=b.h
    # 面向内街的二层悬挑和深色腰线
    south=y<298;inside=f.sub(0,(-1 if not south else 1)*d/2,0,180 if south else 0)
    external=f.sub(0,(-1 if south else 1)*d/2,0,0 if south else 180)
    if STAGE>=9:
        # 改为约 2.7 m 的橱窗进深。两端固定立面挡住剖切线。
        inside.box(g,0,(d+2.71)/2,.12,w,d-2.71,h-.08,'shopB','roofDark')
        inside.box(g,0,1.322,h-.41,w,2.798,.453,'shopB','roofDark')
        inside.box(g,0,1.33,4.09,w,2.84,.421,'shopB','shopTile')
        for s in (-1,1):inside.box(g,s*(w*.5-.061),1.321,.21,.128,2.809,h-.26,'shopB')
    else:g.box(x,y,z+.12,w,d,h-.08,'shopB',top='roofDark')
    g.box(x,y,z+.12,w+.22,d+.29,.24,'concrete')
    for side in [-1,1]:
        ff=f.sub(w*.5*side,0,0,90*side)
        for j in [0,1]:
            glazing(t,ff,-.92,-.17,.46+4.36*j,d*.66,2.76,'glass2',6,2,'slate',.1)
            ff.box(g,0,-.17,3.21+4.36*j,d+.21,.34,1.16,'shopB')
        ff.box(t,0,-.3,h-.46,d+.57,.81,.19,'shopTrim')
    for j in [0,1]:
        level=.33+j*4.21
        glazing(t,external,0,-.06,level+.35,w-1,2.37,'glass',int(w/2.05),2,'steel',.12)
        for k in range(12):
            external.box(g,(k/11-.5)*(w-.77),-.08,level,.57,.32,3.85,'limestone')
        external.box(g,0,-.4,level+3.09,w+.39,.82,.98,'wall')
    roofedge(r,f,w,d,h,'shopB',.69)
    for s in [-1,1]:
        for j in range(4):
            tx=(j-1.5)*w/4.5
            f.box(r,tx,s*3.86,h+.09,5,2.36,.51,'silver','roof')
            for k in range(6):f.box(r,tx-2.15+.86*k,s*3.86,h+.57,.08,2.21,.13,'steel')
    ff=inside
    if b.name.startswith(('D','C')):ff.box(g,0,-1.4,h-.07,w+1.1,3.7,.49,'shopB')
    ff.box(g,0,-1.51,.11,w+.35,3.11,.231,'shopTile')
    ff.box(g,0,-1.49,4.339 if STAGE>=9 else 4.05,w+.51,3.1,.191 if STAGE>=9 else .48,'shopB','shopTile')
    ff.box(g,0,-1.15,8.584 if STAGE>=9 else 8.19,w+.72,3.43,.589 if STAGE>=9 else .98,'shopB')
    for hh,clr in [(3.36,'shopB'),(4.26,'shopB'),(4.39,'shopStrip'),(8.72,'shopTrim'),(9.11,'shopTrim')]:
        ff.box(t,0,-3.02,hh,w+.68,.128,.094,clr)
    if STAGE>=7:
        from plaza7 import shop_roof,storefront
        shop_roof(ff,w,r,b.name)
    else:gr(t,ff,0,-2.99,4.51,w)
    count=round(w/6.12);step=w/count
    if STAGE>=9:
        from signs9 import western
        western(u,b,ff,w,count)
    for k in range(count):
        xx=(k+.5)*step-w/2
        for j in range(2):
            el=.34+4.19*j
            ff.box(g,xx-step/2,-.34,el,.51,.67,4.25,'shopB')
            if STAGE>=7:storefront(t,ff,xx,step,el,j,k+int(abs(y))+int(abs(x)))
            else:
                glazing(t,ff,xx,-.145,el+.046,step-.39,3.19,['glass2','shopGlass','glass5'][(k+j)%3],4,2,'bronze',.097)
                ff.box(t,xx+.18,-.268,el+.57,.061,.134,1.33,'silver')
                ff.box(t,xx-.18,-.268,el+.57,.061,.134,1.33,'silver')
            if STAGE>=9:
                ff.box(t,xx,-1.68 if j==0 else -.44,el+3.88,step-.09,2.92 if j==0 else .89,.13,'shopCeil')
                ff.box(t,xx,-1.47 if j==0 else -.6,el+3.79,step*.81,.15,.08,'led')
                continue
            y0=-3.11 if j==0 else (-1.51 if STAGE>=7 else -1.1)
            sign=['shopCherry','red','board','shopDark','brick','cream','warm','shopB','orange','glass2'][(k+j*4+int(abs(x)))%10]
            ff.box(t,xx,y0+.052,el+3.04,step-.088,.25,.98,sign)
            if STAGE>=7 or (k+j)%2==0 or b.name.startswith(('A','D')):
                # 只用经校方列出的通用业态，排布与现营业户无关
                lab=labels[(k*3+int(abs(x))+j*5+int(y))%len(labels)]
                if lab=='书店':lab='打印'
                glyph(b.name+' │ 示意店面 '+str(k)+str(j),lab,ff.pt(xx,y0-.112,el+3.52),min(step-.4,.58*len(lab)),.54,.052,('商铺白字' if STAGE>=7 else 'white') if sign not in ['warm','cream'] else 'brickred',*unitgroup(u),yaw=ff.a,font='msyhbd.ttc')
            else:ff.box(t,xx,y0-.102,el+3.5,step*.56,.034,.08,'cream')
            ff.box(t,xx,-1.68 if j==0 else -.44,el+3.88,step-.09,2.92 if j==0 else .89,.13,'shopCeil')
            ff.box(t,xx,-1.47 if j==0 else -.6,el+3.79,step*.81,.15,.08,'led')
        ff.box(g,xx-step/2,-2.69,.31,.33,.33,3.78,'shopB')
        ff.box(g,xx-step/2,-2.69,.31,.51,.57,.64,'granite')
        ff.box(g,xx-step/2,-.74,4.38,.33,.33,4.08,'shopB')
    for j in range(int(w/.62)):
        ff.box(t,-w/2+j*.62,-1.51,4.53,.025,3.02,.014,'joint')
def bridges():
    u=units['S7.01'];z=5.55
    palette['aluminum']='989e9e'
    g=Mesh();t=Mesh();a=Mesh()
    if STAGE>=7:
        from plaza7 import connect
        connect(u,gr)
    for xx in (() if STAGE>=7 else (-150.2,-94.63,-46.54)):
        w=3.31
        g.box(xx,298.47,z+4.05,w,14.56,.48,'shopB',top='shopTile')
        for s in (-1,1):
            f=Frame(xx+w/2*s,298.47,z,s*90)
            if not (xx<-149 and s>0 or xx>-47 and s<0):gr(t,f,0,0,4.51,8.6)
            else:
                for ii in (-1,1):gr(t,f,3.06*ii,0,4.51,2.3)
            f.box(t,0,0,4.29,8.62,.32,.061,'shopStrip')
        for j in [-1,1]:
            g.box(xx,298.47+j*5.99,z+.19,.53,.65,3.93,'shopB')
    for xx in ([] if STAGE>=7 else [-94.63]):
        for yy in [286.,311.06]:
            g.box(xx,yy,z+4.05,8.25,11.89,.46,'shopB',top='shopTile')
            gr(t,Frame(xx,yy+.16,z),0,0,4.51,6.2)
    for j in ([] if STAGE>=7 else [-1,1]):
        g.box(44.5+j*15.83,298.53,z+4.03,2.6,14.59,.5,'shopDark',top='shopTile')
        for s in [-1,1]:gr(t,Frame(44.5+j*15.83+s*1.2,298.53,z,90),0,0,4.52,8.72)
    # 反向的自动扶梯组，位置依据空中影像的宽斑估方位
    def escalator(x,y,ang):
        f=Frame(x,y,z,ang)
        stairs=24;run=7.62;hh=4.24
        for side in [-1,1]:
            for i in range(stairs):
                el=hh*(i+1)/stairs+.29;yy=run*(i+.5)/stairs
                f.box(g,.832*side,yy,el-.29,1.19,run/stairs+.006,.287,'steel')
                f.box(t,.832*side,yy-run/stairs*.5+.025,el-.026,1.17,.045,.036,'yellow')
                for j in [-1,1]:f.box(t,.832*side+j*.552,yy,el-.013,.033,run/stairs,.025,'yellow')
            f.beam(g,(.832*side,-.22,-.33),(.832*side,run+.17,hh-.37),1.42,.65,'aluminum')
        for xx in [-1.55,0,1.55]:
            f.beam(g,(xx,-.18,.512),(xx,run+.28,hh+.49),.26,.69,'silver')
            f.beam(t,(xx,-.55,.83),(xx,run+.27,hh+.88),.097,1.04,'transparent')
            f.beam(t,(xx,-.55,1.24),(xx,run+.22,hh+1.28),.14,.15,'rubber')
            for el,pos in [(.3,-.85),(4.56,run+.33)]:
                f.box(t,xx,pos,el,.178,.84,.98,'metal')
                f.box(t,xx,pos,el+.89,.157,.98,.115,'rubber')
        f.box(g,0,-1.37,.235,3.4,2.91,.09,'metal')
    if STAGE==6:
        from life6 import escalator as detailed
        detailed(u,-141.86,298.52,z,90)
        detailed(u,-55.24,298.49,z,-90)
    elif STAGE<6:
        escalator(-141.86,298.52,90);escalator(-55.24,298.49,-90)
    if STAGE>=14:
        from signs14 import bridges as advertising
        advertising(u)
        from plaza14 import stairs,ends
        stairs(u);ends(u)
        return
    # 两色石材错缝，沿中线留深色方格
    R=random.Random(817)
    for x0,x1 in ([(-155,-41)] if STAGE>=8 else [(-155,-41),(27,67)]):
        for j in range(12):
            for i in range(round((x1-x0)/1.18)):
                x=x0+(i+.5)*1.18;y=293.38+j*.927
                cover=R.choice(['shopTile','shopT2','shopT3','shopT4','shopT4','shopTile'])
                if abs(y-298.48)<1.88 and i%16 in range(7,12):cover='shopDark'
                a.box(x,y,z+.22,1.17,.916,.054,cover)
    if STAGE<7:
        asset(u,'商街二层连桥与双扶梯',g,.016);asset(u,'玻璃栏板和金属扶手',t)
    asset(u,'铺地石材',a)
def run():
    bridges()
