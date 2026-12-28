"""明德广场南坡和五号门内横路。保留两幅地图植坛及居中的信敏廉毅字圃。"""
from fieldtools15 import *
from lecture10 import grid
import random
palette.update(dict(drybed17='6a5c54',drywall17='544e4d',jointcap17='95877c',worn17='ada294',
  streak17='574e4c',base17='595a61',flush17='9f968e',concrete17='a59a8d',motif17='e3ddd3',
  planter17='6a7040',g17='a7a33e',base21='6e6d69'))
def standard(t,f,x,y,h=6.32,n=4):
    F=f.sub(x,y,0,45)
    # 四面花纹石座与向外抬起的灯头。
    F.box(t,0,0,0,.71,.71,.157,'base17')
    F.box(t,0,0,.157,.491,.491,.938,'tileM10')
    F.box(t,0,0,1.093,.582,.582,.105,'base17')
    F.cyl(t,0,0,1.198,.196,.169,'cap10',12)
    F.cyl(t,0,0,1.311,.093,h-1.311,'silver',14,.064)
    for i in range(4):
        A=F.sub(0,0,0,i*90)
        A.box(t,0,-.247,.226,.366,.021,.766,'base17')
        last=None
        for j in range(14):
            u=j*pi/6.5
            q=(.104*sin(u),-.269,.619+.294*sin(2*u))
            if last:A.rod(t,last,q,.013,'motif17',5)
            last=q
        for j in (-1,1):A.cyl(t,.203*j,-.24,.227,.012,.775,'motif17',5)
    F.cyl(t,0,0,h-.124,.154,.25,'cap10',16,.105)
    for i in range(n):
        A=F.sub(0,0,0,360*i/n)
        A.rod(t,(0,0,h-.23),(.419,0,h+.188),.045,'silver',9)
        A.rod(t,(.419,0,h+.188),(.966,0,h+.435),.042,'silver',9)
        A.beam(t,(.934,0,h+.405),(1.481,0,h+.55),.289,.117,'soot15')
        A.beam(t,(1.007,0,h+.36),(1.395,0,h+.464),.219,.031,'motif17')
def paving(u):
    src='F064 F065 F068 F069 P21_07 F93_03 U24'
    for s,side in ((-1,'西阶'),(1,'东阶')):
        g,t,b,h,z=Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
        x=s*14.362;cx=22.31*s
        R=random.Random(639)
        dy=68/6
        for j in range(6):
            y=-264+j*dy;z0=.8*j;f=Frame(0,y,z0)
            # 每段等高，级数为比例推断。顶平台比末级平齐，步行面与景观凹池互不连通。
            for i in range(6):
                Z=.197+(i+1)*.8/6
                f.box(g,x,(i+.5)*.519,.056,10.943,.52,Z-.056,'base17','worn17')
                f.box(t,x,i*.519+.017,Z-.032,10.941,.083,.029,'jointcap17')
                for k in range(-5,6):
                    f.box(t,x+k*.992+(i%2)*.396,(i+.5)*.519,Z-.002,.009,.514,.003,'joint17')
            f.box(g,x,(3.115+dy)/2,.077,10.946,dy-3.114,.92,'worn17')
            grid(t,f,x,(3.115+dy)/2,.996,10.942,dy-3.114,.818,.806,'joint17',.009)
            for k in (-1,1):
                xx=x+k*5.459
                f.beam(t,(xx,.012,.343),(xx,3.112,1.12),.137,.196,'step15')
                f.box(g,xx,(3.125+dy)/2,.925,.137,dy-3.125,.291,'step15')
            # 材质为干底。地表在净空范围断开，避免坡地从池底冒出。
            bw=4.84
            f.box(b,cx,dy*.5,-.34,bw,dy+.006,.614,'drywall17','drybed17')
            for k in (-1,1):
                xx=cx+k*(bw/2-.165)
                f.box(b,xx,dy/2,-.24,.329,dy+.009,1.303,'drywall17')
                f.box(t,xx,dy/2,1.061,.368,dy,.118,'base17','worn17')
                for j0 in range(8):
                    f.box(t,xx,(j0+.5)*dy/8,1.177,.372,.011,.003,'joint17')
            f.box(b,cx,.241,-.415,4.369,.466,1.499,'drywall17')
            f.box(t,cx,.234,1.064,4.356,.485,.096,'jointcap17','step15')
            # 临阶有宽跨顶石。末段绿化只占一端，不把池底填满。
            if j==5:
                f.box(b,cx,dy-1.361,.271,bw-.731,2.672,.697,'earth','planter17')
                for k in range(15):bush(z,f,cx+(k%5-2)*.77,dy-.544-(k//5)*.779,.952,.78,.439,'holly15'if k%3 else 'rust15',i=k)
                f.box(b,cx,dy-.124,.234,4.318,.275,.815,'drywall17','worn17')
            for k in range(19):
                a=R.uniform(-1.997,1.997);d=R.uniform(.5,dy-.41)
                f.cyl(t,cx+a,d,.274,R.uniform(.02,.123),.003,'streak17',6)
            for r0 in (.69,2.252,4.271,7.901,10.673):
                f.box(t,cx,r0,.274,4.182,.009,.007,'streak17')
            standard(h,f.sub(0,0,.997),s*19.207,4.576)
            # 校训中央草坪边低石带，不压到字圃。
            f.beam(t,(s*8.794,.013,.276),(s*8.794,dy,.986),.197,.349,'base17')
            f.beam(t,(s*8.794,.007,.475),(s*8.794,dy,1.172),.209,.046,'tileL10')
        for m,title,bev in [(g,'分段宽阶和停步平台',.008),(b,'独立干池与隔墙',.014),(t,'石压顶与踏步细缝',0),(h,'四头路灯及灰白纹座',0),(z,'上端矮植被',0)]:
            piece(u,m,'02 两侧分段下行',side+' │ '+title,bev,src,'两侧对称依现场说明。沿用航拍的六组估算，阶数、灯数、池深、放线与高程未测。干底仅表示拍摄时状态')
    f=Frame(0,0,0)
    g,t=Mesh(),Mesh()
    f.box(g,0,-266.012,.009,50.4,4.019,.189,'worn17')
    grid(t,f,0,-266.012,.2,50.385,4.019,.82,.8,'joint17',.012)
    f.box(g,0,-265.002,.153,17.689,5.399,.322,'ashlar17','planter17')
    for x in range(-8,9):bush(t,f,x,-266.893,.456,1,.572,'holly15',x+8)
    f.box(g,0,-267.655,.142,17.891,.283,.423,'ashlar17','step15')
    # 把路缘灯和指路牌分开，指路牌无虚构地名。
    standard(t,f.sub(0,0,.217),-.32,-268.341,7.128)
    f.box(t,1.271,-267.912,.213,.931,.083,2.657,'white15','ashlar17')
    for j in range(5):f.box(t,1.271,-267.96,.393+j*.481,.832,.021,.396,'slate15' if j!=3 else 'ruby15')
    piece(u,g,'01 中轴与校训','入口横向平台和校训坡脚',.006,src)
    piece(u,t,'01 中轴与校训','校训前灯座、绿篱与指示牌轮廓',0,src,'形状和比例按门内远拍估计，指示牌小字不补写')
def road(u):
    src='F066 F067 F068'
    g,t,h=Mesh(),Mesh(),Mesh()
    for s in (-1,1):
        p,q=((-164.349,-271.746),(-.84,-273.831)) if s<0 else ((-.84,-273.831),(158.477,-273.83))
        a=degrees(atan2(q[1]-p[1],q[0]-p[0]))
        F=Frame(*p,0,a);L=dist(p,q)
        # 露出不划线的混凝土面。分板伸缩缝取低对比。
        for j in range(29):
            x=(j+.5)*L/29
            F.box(g,x,0,.129,L/29-.008,8,.031,'concrete17' if j%3 else 'flush17')
            F.box(t,x-L/58,0,.154,.014,8,.009,'joint17')
            if abs(F.xy(x,0)[0])<27:continue
            for k in [-1,1]:
                F.box(g,x,k*5.245,.059,L/29,2.336,.125,'paving15')
                grid(t,F,x,k*5.245,.184,L/29,2.336,.417,.4,'joint17',.01)
        for j in range(7):
            x=11.51+21.6*j
            for k in (-1,1):
                v=x+(k>0)*4.827
                if abs(F.xy(v,0)[0])<28:continue
                A=F.sub(v,5.92*k,.17)
                A.cyl(h,0,0,0,.172,.512,'white',12)
                A.cyl(h,0,0,.487,.089,7.107,'white',12,.056)
                for l in (1,-1):
                    A.rod(h,(0,0,6.316),(0,.911*l,7.16),.033,'white')
                    A.rod(h,(0,.911*l,7.16),(0,1.473*l,7.301),.035,'white')
                    A.box(h,0,1.523*l,7.261,.209,.572,.067,'white')
    piece(u,g,'01 门内横路','两向素混凝土和石材人行带',0,src,'照片核对门内向左右，处理到第一处路口。板块色差、道路宽度均为估计')
    piece(u,t,'01 门内横路','接缝与人行道拼格',0,src)
    piece(u,h,'01 门内横路','门内横路白灯杆',0,src,'沿路估排，不代表实测数量')
