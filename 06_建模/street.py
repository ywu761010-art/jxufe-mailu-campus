"""路缘、道口、围界和灯杆。弱化周边城市地段，标线及设施均属于推定示意。"""
from modules import *
from axis import light,chair,bed
def shifted(p,gap):
    if not gap:return p
    return [v[0] for v in strip(p,2*gap)]
def cross(g,x,y,a,w,l,city=False):
    # 局部 x 轴沿车流方向，白带长 l，跨越道路总宽约 w
    f=Frame(x,y,0,a)
    n=round(w/.83)
    for i in range(n):
        k=.84*(i-(n-1)/2)
        g.stripe([f.xy(-l/2,k),f.xy(0,k),f.xy(l/2,k)],.39,.065 if city else .21,'line',.016,True)
def at_split(x,y,kind):
    if kind=='city':
        return any(dist((x,y),(u,v))<14 for u,v in [(-344,-346),(279,-410),(-296,465),(331,360),(-271,840),(378,744)]) or abs(x-1)<8 and abs(y-415)<20 or abs(x-24)<11 and y>781
    return any(abs(y-b)<6 and abs(x-a)<6 for a in [-163,160,0,-90,87] for b in [-272,-92,122,271,331]) or abs(x)<14 and y<0
def road():
    m=Mesh();h=Mesh();c=Mesh();uc=Mesh();camp=Mesh()
    for i,(n,(p,w,k,osm)) in enumerate(roads.items()):
        if STAGE>=19 and n=='西湖路':
            import way19
            p=way19.path(n,p)
        city=k=='city';g=uc if city else m
        if k=='path' or n.startswith('南门') or n=='北区环岛':continue
        if STAGE>=9 and n=='北区南大道':p=[(2,425.61)]+p[1:]
        if STAGE>=9 and n=='北区北大道':p=p[:-1]+[(23.87,782.55)]
        z=(.015 if city else .126)+(i%10)*.0026
        # 双边路石
        for s in [-1,1]:
            if n not in ['北区北大道','新民北路','西湖路']:
                for v in along(p,3.46 if city else 2.45):
                    x,y=v.xy(0,s*(w/2+.055))
                    if at_split(x,y,k):continue
                    if STAGE>=18 and n=='宁庐南路':
                        if y>175.75 and -279.1<x<-192.1:continue
                        if any(abs(x-r)<4.2 for r in (-281.56,-243.42,-180.81)):continue
                    if STAGE>=18 and n=='敬业大道' and x<-165 and (abs(y-168.6)<4 or abs(y-174.6)<4):continue
                    if STAGE>=17 and -170<x<-156 and -151<y<-141:continue
                    if STAGE>=15 and n=='北区南大道' and x>2 and (494<y<505 or 532<y<548 or 452<y<464 or 505<y<511 or 554<y<564):continue
                    if STAGE>=15 and n in ('北区宿舍中路','北宿舍中路','北区东西路') and x<154:continue
                    if STAGE>=21 and n=='北区教学路':
                        if s<0 and 98<x<134:continue
                        if s>0 and (78<x<91 or 99<x<114 or 122<x<131):continue
                    if STAGE>=21 and n=='北区东西路' and s<0 and 219.061<x<226.812:continue
                    if STAGE>=20 and n=='乐群大道' and x<160 and (-80.3<y<-68.8 or -60<y<-48 or 21.58<y<32.82):continue
                    if STAGE>=18 and -127.78<x<-120.18 and 117<y<119:continue
                    if STAGE>=14 and -168<x<-156 and 290<y<306:continue
                    a,b=v.xy(-1.72 if city else -1.213,s*(w/2+.074)),v.xy(1.72 if city else 1.213,s*(w/2+.074))
                    c.beam((*a,height(*a)+z+.033),(*b,height(*b)+z+.033),.205,.123,'stone2')
            if city:
                g.stripe(spans(shifted(p,s*.161),3),.135,z+.038,'yellow',.014,True)
                g.stripe(spans(shifted(p,s*(w/2-.46)),3),.154,z+.039,'line',.014,True)
        if city or i<7 or n in ['北区宿舍东路','北区南大道','北区教学路','新民北路','北区东西路','钟楼南路']:
            stripes=([-w*.333,-w*.167,w*.167,w*.333] if w>=20 else [-w*.25,w*.25]) if city else [0]
            for gap in stripes:
                if STAGE>=15 and n in ('北区南大道','北区东西路'):continue
                if STAGE>=17 and n in ('尚仁路','敬业大道'):continue
                for v in along(p,8.3 if city else 7.62):
                    if at_split(v.x,v.y,k):continue
                    if STAGE>=21 and n=='北区教学路' and 56<v.x<190:continue
                    if STAGE>=20 and n=='乐群大道' and -88<v.y<313:continue
                    if not city and abs(v.x)<12 and 249<v.y<332:continue
                    g.stripe([v.xy(-1.39,gap),v.xy(1.39,gap)],.12 if city else .096,z+.037,'line' if city else 'yellow',.016,True)
        if city or w>5.9:
            for j,v in enumerate(along(p,31.4 if city else 25.8)):
                s=(-1)**j
                x,y=v.xy(0,s*(w/2+.96))
                if at_split(x,y,k) or (not city and (abs(x)<26 or n=='北区北大道')):continue
                if city and (abs(y+382)<30 and abs(x)<93 or abs(y-411)<20 and abs(x)<20):continue
                if STAGE>=20 and n=='乐群大道' and x<160 and -88<y<265:continue
                if STAGE>=19 and n=='西湖路' and -203<y<-181:continue
                if STAGE>=18 and -130<x<-117 and 115<y<119:continue
                if STAGE>=15 and n=='北区东西路' and x<155:continue
                if STAGE>=17 and (n=='尚仁路' or -170<x<-156 and -151<y<-141):continue
                if STAGE>=4 and n=='北区教学路' and 65<x<88:continue
                light(h if city else camp,x,y,height(x,y)+z-.15,9.48 if city else 6.93,'road',v.a+90)
    for x in [-164,162]:
        for y in [-272,-92,122,272,332]:
            if STAGE>=20 and x==162 and y==272:continue  # F095、F100 端部道路，无依据的旧斑马纹跨到后墙
            if y<330:cross(m,x+(1 if x<0 else -1),y+11,90,8.43,3.45)
            if y>-260:cross(m,x+(1 if x<0 else -1),y-11,90,8.37,3.35)
            cross(m,x+(11 if x<0 else -11),y,0,7.53,3.54)
    for x,y,a,w in [(-3,-274,1,7.63),(1,122,0,7.7),(2,272,0,7.77),(2,331,0,7.97),(2,380,90,10.34),(2,444,90,10.34),(2,578,90,10.34),(20,539,-10,6.21),(17,488,-9.4,4.02),(143,517,-9,6.01),(52,689,-8.6,7.6),(154,575,8,6.23)]:
        if STAGE>=15 and y in (380,444,578,539,488,517):continue
        if STAGE>=17 and (x,y)==(-3,-274):continue
        if STAGE>=16 and (x,y)==(154,575):continue  # 旧标线落在三教南园的草地和人行接驳上
        cross(m,x,y,a,w,4.1)
    for x,y,a,w in [(2,413.5,-9,17.61),(22,796,-8.3,20),(-317,-349,-5.5,19),(-341,-319,86,21),(-292,488,87,21),(-297,439,87,21),(-276,460,-11,17),(310,363,-9,17.31),(331,379,86,15.44),(329,337,86,15.34),(256,-409,-6.2,19.4),(281,-389,86,15)]:
        cross(uc,x,y,a,w,5.92,True)
    for name,part,cl in [('路缘分段',c,'04 设施与标线'),('步线与街口',m,'04 设施与标线'),('校内照明',camp,'04 设施与标线'),('道路灯',h,'05 周边设施'),('城市外缘标线',uc,'05 周边设施')]:
        part.finish('R0 │ '+name,group('R0',cl),prop={'说明':'道路宽度、标线和灯位均示意，不提供交通信息。'})
def boundary():
    for title,poly in [('南区',SOUTH),('北区',NORTH)]:
        g=Mesh()
        def opening(x,y):
            return (y<-302 and abs(x)<92) or abs(x-2)<17.3 and 366<y<465 or abs(x-20)<21 and y>735
        for a,b in zip(poly,poly[1:]+poly[:1]):
            n=max(2,round(dist(a,b)/3.83))
            for i in range(n):
                s=interp(a,b,i/n);t=interp(a,b,(i+1)/n)
                if opening(*interp(s,t,.5)):continue
                yaw=degrees(atan2(t[1]-s[1],t[0]-s[0]))
                z=height(*s);zz=height(*t)
                g.box(*s,z-.09,.39,.39,2.38,'granite',yaw)
                g.box(*s,z+2.21,.54,.54,.116,'warm',yaw)
                g.beam((*s,z+.24),(*t,zz+.24),.31,.43,'stone')
                for h in [.5,1.78,2.04]:g.beam((*s,z+h),(*t,zz+h),.079,.067,'steel')
                for j in range(1,10):
                    p=interp(s,t,j/10)
                    g.box(*p,height(*p)+.42,.048,.048,1.65,'steel',yaw)
        g.finish(title+' │ 校界栏杆',group('Z0','03 围界'),prop={'依据':'校图围合范围，栏杆高度、样式与开口宽度估算。'})
def run():
    road();boundary()
