"""中至大楼南立面及落地门廊。横向阳台、东塔块分开核对。"""
from campus16 import *
import north10 as old
import northfront
def rail(g,f,x,y,z,w):
    n=max(1,round(w/1.328))
    for i in range(n+1):f.box(g,x+w*(i/n-.5),y,z,.037,.046,.876,'silver')
    for i in range(5):f.box(g,x,y,z+.207*i+.076,w,.041,.036 if i<4 else .052,'silver')
def row(g,d,f,x,y,z,w,h,n,seed=0,withshade=True):
    R=random.Random(seed+645)
    f.box(g,x,y,z,w,.106,h,'glassDark10')
    p=w/n
    for i in range(n):
        xc=x-w/2+(i+.5)*p
        mat=R.choice(['clean16','window16','glassBlueGray10','glassDark10'])
        f.box(g,xc,y-.057,z+.026,p-.066,.018,h-.073,mat)
        f.box(d,xc-p/2,y-.088,z,.059,.1,h,'graph16')
        if withshade and R.random()<.55:
            a=R.uniform(.377,.94)*p
            f.box(g,xc-.5*(p-a),y-.071,z+.071,a,.011,h*.758,R.choice(['frame16','cream16','iron16','curb16']))
    f.box(d,x+w/2,y-.088,z,.061,.1,h,'graph16')
    for hh in (0,h*.789,h):f.box(d,x,y-.092,z+hh-.037,w+.038,.086,.062,'edge16')
def tower(u):
    g,d,t,v,e,r=Mesh(),Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    f=Z
    # 南立面大凹框：可见五道连续挑台；下限有裙房遮挡。
    f.box(g,0,9.849,9.279,60,19.338,25.081,'upper16','ntLightRoof10')
    f.box(g,-23.607,-.016,9.36,12.786,.484,24.871,'upper16')
    f.box(g,-12.897,-.48,9.482,8.722,1.509,25.842,'sand16')
    f.box(g,29.894,-.114,9.431,3.21,3.12,27.125,'frame16')
    f.box(g,26.943,1.064,33.044,9.045,5.06,3.504,'frame16','ntLightRoof10')
    f.box(g,8.263,-.54,29.113,40.53,1.927,6.22,'frame16','ntLightRoof10')
    f.box(g,-12.842,2.326,33.007,9.253,7.19,2.327,'sand16','ntLightRoof10')
    for z in (9.634,12.441,15.754,19.068,22.38,25.694,29.008):
        left=z+.58
        row(v,d,f,-25.818,-.272,left,6.758,1.797,7,round(z))
        row(v,d,f,-19.877,-.348,left,4.726,1.86,5,round(z+2))
        row(v,d,f,-13.321,-1.289,left,6.404,1.776,6,round(z+3))
        if 12<=z<29:
            f.box(g,-19.895,-.988,z-.072,5.467,1.761,.371,'upper16')
            rail(t,f,-19.913,-1.847,z+.309,5.431)
        if z>12:
            northfront.ac(e,f,-16.541,-1.427,z+.245,.857)
            northfront.ac(e,f,-9.812,-1.427,z+.245,.799)
    f.box(g,-23.459,-.519,33.214,13.107,.916,.337,'cream16')
    for i in range(8):
        x=-29.36+i*1.725
        f.box(d,x,-.257,9.597,.014,.015,23.614,'frame16')
    for j in range(20):
        z=9.73+1.166*j
        f.box(d,-23.669,-.267,z,12.481,.023,.018,'iron16')
        f.box(d,-12.805,-1.253,z,8.552,.024,.026,'iron16')
        f.box(d,29.87,-1.692,z,3.19,.025,.021,'iron16')
    # 凹入窗带的每一跨按窗组出挑，比原版铺平外表的长窗保留更多明暗层次。
    west,east=-8.457,28.464;wide=east-west
    for j in range(6):
        z=9.62+j*3.313
        f.box(g,(west+east)/2,-.024,z,wide,.51,3.31,'sand16')
        for i,(lo,hi) in enumerate([(-8.46,-.442),(-.442,7.281),(7.281,15.141),(15.141,22.723),(22.723,28.477)]):
            row(v,d,f,(lo+hi)/2,-.315,z+.893,hi-lo-1.147,1.806,7 if i<4 else 5,16*j+i)
            if j and i:
                northfront.ac(e,f,lo-.282,-.347,z+.615,.739)
                northfront.ac(e,f,lo+.502,-.347,z+.612,.744)
        f.box(g,9.994,-1.057,z+.126,wide,1.887,.504,'upper16')
        f.box(g,9.994,-1.887,z+.128,wide,.371,.134,'cream16')
        rail(t,f,10.035,-1.877,z+.619,wide-.055)
        for i in range(22):f.box(d,west+i*wide/22,-2.016,z+.14,.023,.024,.486,'iron16')
    for i in range(5):f.box(g,west+.238+7.756*i,-.826,28.678,.293,1.645,.491,'chalk16')
    for j in range(8):
        z=10.937+j*3.301
        row(v,d,f,29.909,-1.696,z,1.827,1.781,2,j,False)
    # 屋顶东端高出一截，横向长条窗上方是封闭的浅灰面。
    for pos,w,i in [(3.77,21.373,24),(18.321,5.878,7),(24.667,3.799,4)]:
        row(v,d,f,pos,-1.548,30.423,w,1.936,i,661,False)
    for xx in [21.068,23.87]:northfront.ac(e,f,xx,-1.619,29.326,.854)
    for i in range(33):f.box(d,-16.777+i*1.416,-1.533,29.208,.022,.034,6.072,'iron16')
    for j in range(5):f.box(d,8.562,-1.521,29.609+1.191*j,39.788,.024,.019,'iron16')
    for s in (-1,1):
        end=f.sub(s*30,10.361,0,s*90)
        for j in range(7):
            for x in (-6.045,-2.18,2.136,6.044):
                glazing(v,end,x,-.062,10.971+j*3.332,2.865,1.787,'glassBlueGray10',3,2,'silver',.078)
    rear=f.sub(0,19.516,0,180)
    for j in range(7):
        for x in (-23.82,-11.918,0,11.918,23.82):
            glazing(v,rear,x,-.031,10.922+j*3.332,10.673,1.838,'window16',10,2,'iron16',.079)
            rear.box(d,x,-.206,10.769+j*3.332,10.935,.406,.173,'upper16')
    f.box(r,3.976,10.144,34.354,25.321,7.363,1.363,'sand16','ntLightRoof10')
    roofedge(r,f.sub(0,9.855),59.982,19.271,34.354,'frame16',.276,.103)
    for j in range(3):
        f.cyl(r,-23.63+2.781*j,2.496,34.354,.061,3.869,'iron16',8)
        f.box(r,-23.63+2.781*j,2.496,37.263,.276,.246,1.22,'upper16')
    for mesh,name in ((g,'五排凹廊、东侧方塔和短挑台'),(v,'阳台后横窗、短窗和楼梯间方窗'),(t,'挑台五线栏杆'),(d,'深窗框、冷灰板缝'),(e,'空调支座与双机'),(r,'机房与短天线')):
        piece(u,mesh,'01 工商楼高层',name,0,'F150 F151 P20_18 I01','拍摄高度、窗宽、背窗、顶层、空调数量及支座位置均估算。')
def basehouse(u):
    g,d,v,k=Mesh(),Mesh(),Mesh(),Mesh()
    f=C
    f.box(g,11.6,15.5,.011,65,31,9.629,'stone16','ntLightRoof10')
    roofedge(d,f.sub(11.6,15.5),65,31,9.64,'fog16',.143,.119)
    rail(d,f,11.6,.063,9.737,64.76)
    for pos,ww in [(-16.114,6.223),(-9.57,4.762),(8.644,4.152),(14.88,5.457),(21.785,5.618),
                   (28.736,5.529),(35.724,5.498),(41.513,3.627)]:
        for j in range(2):
            bottom=1.056+j*4.616
            row(v,d,f,pos,-.132,bottom,ww,2.893,round(ww),round(pos)+j)
            f.box(d,pos,-.246,bottom+.809,ww,.058,.073,'black16')
            if pos>9:old.grid(d,f,pos,-.057,bottom+.037,ww,.114,1.27,.048,'graph16',.017)
    for i in range(39):
        f.box(d,-20.65+i*1.689,-.015,.126,.012,.034,9.436,'steel16')
    for i in range(12):
        f.box(d,11.6,-.019,.341+i*.763,65,.043,.017,'steel16')
    for j in (-11.012,6.719,8.117,16.039,23.582,26.315,32.626):
        northfront.ac(k,f,j,-.215,.211)
        if j<9 or (17<j<28):
            for i in (0,1):northfront.ac(k,f,j,-.221,4.027+.81*i,.867)
    for x in (-19.485,31.684,42.618):
        f.cyl(d,x,-.27,.21,.082,9.008,'edge16',9)
        for z in range(1,9,2):f.box(d,x,-.107,z,.193,.331,.063,'iron16')
    for x,angle in [(-20.9,-90),(44.1,90)]:
        q=f.sub(x,15.5,0,angle)
        for j in (0,1):
            for i in range(4):glazing(v,q,-11.091+i*7.371,-.113,j*4.614+1.048,5.023,2.822,'window16',6,3,'graph16',.085)
    # 东侧挑出的开框保留洞口，后身只补低窗。
    f.box(g,46.19,.394,4.516,4.389,1.136,.749,'stone16')
    f.box(g,48.061,.394,.077,.607,1.136,4.554,'stone16')
    f.box(g,48.061,4.202,4.537,.608,7.661,.727,'stone16')
    f.box(g,48.061,7.803,.083,.607,1.139,4.601,'stone16')
    for i in range(9):
        for j in (0,1):glazing(v,f.sub(11.6+(i-4)*6.845,31.105,0,180),0,0,1.068+4.611*j,4.712,2.687,'window16',5,3,'graph16',.07)
    for part,name in [(g,'两层低座和东端穿空框'),(d,'面砖、顶栏、落水管与深色窗棂'),(v,'裙房窗墙、东西及背窗'),(k,'裙墙外机')]:
        piece(u,part,'02 中至低座',name,0,'F150 F151 I01','南面开间与东框依图，其余开窗和设备位置估计。')
def door(u):
    f=C;g,t,v,h=Mesh(),Mesh(),Mesh(),Mesh()
    f.box(g,0,-3.127,.091,12.01,6.531,.905,'frame16')
    tile(t,f,0,-3.157,12.002,6.372,.996,10,5,'fog16')
    f.box(g,0,-6.204,4.999,11.859,.546,.913,'stone16')
    for s in (-1,1):
        f.box(g,s*5.216,-5.98,.244,.677,.831,4.867,'stone16')
        f.box(t,s*5.216,-6.403,1.18,.691,.036,.051,'fog16')
        f.box(t,s*5.216,-6.417,2.591,.419,.041,.217,'ocean16')
        for i in range(6):f.box(t,s*5.216,-6.399,.827+i*.644,.675,.018,.018,'fog16')
        f.box(g,s*6.062,-3.21,5.922,.212,6.626,.268,'silver')
    for i in range(11):
        x=-6.07+1.214*i
        f.box(t,x,-3.235,5.763,.108,6.688,.276,'graph16')
        if i==10:continue
        for j in range(5):
            f.box(h,x+.607,-.667-j*1.319,6.046,1.205,1.311,.029,'transparent')
            f.box(t,x+.607,-.038-j*1.321,5.733,1.128,.077,.202,'graph16')
    for i in (0,1):f.box(t,0,-6.568,6.023+.329*i,12.312,.107,.126,'iron16')
    for i in range(13):f.box(t,-6.078+1.013*i,-6.561,6.026,.056,.082,.358,'silver')
    for y in (-1.438,-3.938):
        for i in range(-3,4):f.cyl(t,1.259*i,y,5.531,.111,.173,'ivory16',9)
    panelgrid(v,f,0,-.112,1.04,10.817,4.632,13,3,'dark',7,'edge16',.076)
    glazing(v,f,0,-.235,1.024,5.16,3.994,'glassDark10',6,2,'graph16',.073)
    f.box(t,0,-.342,2.154,5.16,.061,.077,'brick16')
    glazing(v,f,0,-.084,6.251,8.973,2.129,'glassBlueGray10',10,2,'graph16',.073)
    for i in (-1,1):
        f.box(t,.105*i,-.382,1.971,.042,.084,.741,'silver')
        f.box(t,4.082*i,-.764,1.013,1.034,.898,1.941,'steel16')
        f.box(t,4.082*i,-1.234,1.332,.887,.078,1.319,'graph16')
    stair(t,f,11.061,2.496,.182,.813,5,'frame16',0,-8.898)
    # 入口右边保留坡道。外端落到前场，停车行与坡道间留缝。
    f.beam(g,(6,-3.857,.815),(16.039,-3.857,.0),1.895,.366,'curb16')
    for y in (-4.72,-2.991):
        for i in range(9):f.cyl(t,6.031+1.245*i,y,.988-.102*i,.032,1.078,'silver',7)
        for j in (.641,1.031):f.beam(t,(6.01,y,.984+j),(16.028,y,.177+j),.043,.042,'silver')
    letter(u,f,'03 中至入口','工商楼院名','工商管理学院',0,-6.509,5.589,6.361,.506,'text16','F151 G28_07','字形与字距估计。',.059,'STKAITI.TTF',1.319)
    letter(u,f,'03 中至入口','英文','School of Business Administration',0,-6.512,5.223,6.155,.211,'text16','G28_07 F151','字形近似',.039,'times.ttf',1.106)
    for k,n in [(g,'低门框、平台和引坡'),(h,'悬挑分片玻璃'),(t,'钢檐支承、台阶与扶手'),(v,'门片和透光上窗')]:
        piece(u,k,'03 中至入口',n,0,'F151 G28_07 P20_18','兼顾近照与远景，门框净宽、檐片厚度和步高估计。')
def run(u):
    tower(u);basehouse(u);door(u)
