"""北区旧宿舍实拍。1/2 栋使用不同门厅、首层、端墙窗带和朝向。"""
from fieldtools15 import *
from frame12 import window,steps,entrance,put,battens,record,end,ledge,lines
from north12 import G,L2,L3,L5
def bay(u,f,i,s,peak,first,pitch,num):
    if stage.STAGE>=24 and s>0 and not (num==2 and i==16):
        from northwall24 import north_face
        north_face(u,f,i,peak,first,pitch,num)
        return
    near=s<0
    corner=(i==15 and s<0 and num==1 or i==0 and s>0 and num==1 or
            i==0 and s<0 and num==2 or i==16 and s>0 and num==2)
    if corner:
        # 相邻的 1 栋东端和 2 栋西端有玻璃转折开间，白横带在立面延伸。
        right=(num==1)==near
    var=(i*13+num)%4
    name='南' if near else '北'
    def group(g):
        d=(peak-2.221-G)/6
        for j in range(first,6):
            z=G+j*d
            wall='grey15' if near else 'tile15'
            mat0=('glass15','sky15','glassSlate12','glassPC12')[(var+j//2)%4]
            if corner and not near and num==1:
                # F133 近转角一面为实墙，白带越过窄玻璃窗向东北角折返。
                g.box(0,.043,z,3.685,1.024,d,'grey15')
                window(g,Frame(0,0),1.18,-.522,z+.355,1.179,d-.433,2,'sky15','soot15',.521,.055,False)
                g.box(0,-.458,z-.125,3.794,.473,.315,'pearl15')
                g.box(0,-.493,z+.15,3.763,.49,.069,'step15')
                continue
            if corner:
                g.box(0,.463,z,3.68,.644,d,'stone15')
                window(g,Frame(0,0),0,.026,z+.33,3.466,d-.409,3,'glassSlate12','soot15',.612,.074,False)
                g.box(0,-.259,z+.081,3.733,.593,.272,'pearl15')
                g.box(0,-.289,z+.341,3.731,.641,.05,'grey15')
                for h0 in (1.03,1.129):g.box(0,-.069,z+h0,3.468,.103,.055,'iron15')
                continue
            # 读图模数为一组双扇窗加旁边带百叶的窄窗，相邻开间方向交错。
            g.box(0,.607,z,3.667,.414,d,wall)
            g.box(0,.042,z-.088,3.683,.696,.584 if j else .767,wall)
            g.box(0,.111,z+d-.356,3.659,.581,.362,wall)
            for x in (-1.717,1.736):
                g.box(x,-.025,z,.211,.809,d,'slate15'if x>0 and var%2 and j==0 else wall)
                g.box(x,-.439,z+.129,.166,.018,.023,'paver15')
            sig=-1 if var%2 else 1
            # 下槛与扁竖板，窗帘不当成实墙。
            x=.477*sig
            window(g,Frame(0,0),x,.383,z+.805,2.106,d-1.278,2,mat0,'soot15',.763,.061,False)
            g.box(x,.076,z+.701,2.192,.603,.091,'pearl15')
            g.box(x,-.231,z+.697,2.247,.037,.057,'grey15')
            g.box(x,.193,z+.491,2.101,.421,.227,wall)
            g.box(x,.23,z+d-.474,2.15,.215,.119,'grey15')
            narrow=-1.147*sig
            window(g,Frame(0,0),narrow,.31,z+1.013,.745,d-1.516,1,'glassPC12','charN12',.456,.059,False)
            g.box(narrow,.11,z+.541,.751,.17,.499,'ink12')
            for t in range(5):
                g.box(narrow,.013,z+.552+.093*t,.763,.137,.046,'steel15')
            g.box(-.687*sig,.012,z+.119,.113,.778,d-.122,'white15')
            g.box(.019*sig,.211,z+.774,.063,.124,d-1.211,'iron15')
            if (j+var*3)%5==0:
                g.box(x+.277*sig,.22,z+.968,.44,.034,1.258,'glassA12')
                g.box(x+.277*sig,.191,z+2.22,.453,.099,.034,'soot15')
            if j>0:g.box(0,-.312,z+.497,3.611,.041,.026,'stone15')
    style='转角窗带' if corner else '窗与窄百叶'
    put(u,f,L2,name+f'{i+1:02} '+style,('照片15',style,first,var,int(near),int(num==1 and corner)),group,(pitch/3.65,1,1))
def plaque(u,f,num,x,y,z,src,key='端牌'):
    g=Mesh()
    f.box(g,x,y,z-.327,.754,.055,.742,'white15')
    f.box(g,x,y-.036,z-.317,.737,.026,.46,'ruby15')
    f.rod(g,(x-.252,y-.050,z+.255),(x-.252,y-.064,z+.255),.077,'ruby15',21)
    for i in range(2):
        f.box(g,x+.041,y-.044,z+.206+.051*i,.34+i*.13,.043,.022,'grey15')
    record(u,g,L5,key+' · 红白楼牌',.004,src=src,limit='校名字形和徽记不细摹，位置与尺寸估计')
    letter(u,f,L5,key+' · 楼号',str(num)+' 栋',x,y-.058,z-.079,.497,.255,'white15',src)
def porch(u,f,at,w,p,num):
    k=f.sub(at,0)
    g,t,a=Mesh(),Mesh(),Mesh()
    H=p+.583
    # F130 左边六个竖向开口，右边两套黑框玻璃门。开口有进深和白色侧壁。
    k.box(g,0,-1.106,H-.622,w+.266,3.327,.626,'chalk12')
    k.box(g,0,-2.781,H-.634,w+.255,.074,.089,'pearl15')
    k.box(g,0,.542,.117,w,.313,H-.411,'grey15')
    k.box(g,0,-1.115,.167,w,3.207,.435,'tile15','step15')
    k.box(g,0,-2.213,.055,w,.759,.19,'grey15')
    A=-w*.401;B=-w*.088
    for i in range(7):
        x=A+(B-A)*i/6
        k.box(g,x,-2.177,.141,.271 if i else .419,1.157,H-.696,'chalk12')
        k.box(g,x,-2.761,.577,.261,.015,H-1.191,'pearl15')
    k.box(g,-w*.468,-1.167,.124,w*.074,3.191,H-.71,'white15')
    k.box(g,-w*.239,-2.244,.189,w*.374,1.103,.342,'chalk12')
    k.box(g,w*.43,-1.168,.108,w*.141,3.182,H-.592,'chalk12')
    for i in (-1,1):
        x=w*.158+i*w*.117
        entrance(t,k,x,.298,.61,w*.211,2.723,4,'iron15')
        k.box(g,x,0,3.313,w*.209,.835,.101,'grey15')
        k.box(t,x,-1.406,H-.675,.451,.302,.054,'warmLit12')
    k.box(g,w*.147,.073,.587,.319,.589,2.861,'pearl15')
    for i in range(4):
        x=-w*.385+i*.091*w
        window(t,k,x,.334,.822,w*.078,2.192,1,'glass15','grey15',.724,.054,False)
        k.box(g,x,-.352,.601,.428,.866,.484,'slate15')
    for x in (-.046*w,.354*w):
        k.box(g,x,-.244,.595,.485,1.262,H-.917,'pearl15')
    steps(a,k,.174*w,-2.718,.599,.451*w,3,.356,.193)
    for i in range(8):
        x=w*(.14+(i-3.5)*.055)
        for j in range(3):k.box(a,x,-3.601+j*.355,.276+j*.135,.013,.318,.051,'grey15')
    src='F129 F130 F131 TB48_08'if num==1 else 'F131 TB48_08 F130'
    note='一栋左侧六个竖缝，右排双门和阶前灰铺地。门距与厚度未测。' if num==1 else '二栋南面主门按验收照和一栋近景外推，西侧小门另据现场。'
    record(u,g,L5,'门楣和六道竖向开口',.015,src=src,limit=note)
    record(u,t,L5,'两套黑框玻璃扇与前廊窗',.004,src=src,limit=note)
    record(u,a,L5,'三道浅石踏步',.006,src=src,limit=note)
    if num==1:plaque(u,k,1,-w*.466,-2.781,H-.576,src,'南门牌')
def door(u,e,x,y,label,src,width=2.053):
    g,t=Mesh(),Mesh()
    z=.494
    entrance(g,e,x,y-.073,z,width,2.491,2,'charN12')
    for sig in (-1,1):
        e.box(g,x+sig*(width/2+.108),y-.048,.455,.178,.371,2.715,'slip12')
        e.beam(t,(x+sig*.921,y-.209,3.624),(x+sig*.921,y-1.84,3.196),.053,.05,'steel15')
        e.box(t,x+sig*.935,y-.918,3.122,.063,1.883,.114,'iron15')
    e.box(t,x,y-.979,3.165,width+.987,1.947,.104,'glassBlue12')
    for j in range(5):e.box(t,x+(j-2)*.703,y-1.033,3.274,.032,1.953,.037,'soot15')
    e.box(t,x,y-1.977,3.191,width+1.016,.068,.109,'slate15')
    e.box(g,x,y-.507,.145,width+.627,1.051,.347,'grey15','step15')
    steps(t,e,x,y-1.012,.487,width+.637,3,.317,.193)
    record(u,g,L3,label+'玻璃小门',.01,src=src,limit='门扇数量、宽度与退界为估计')
    record(u,t,L3,label+'钢肋雨棚、斜拉与短阶',.005,src=src,limit='门前场地接楼间通路，台阶级数估计')
def tip(u,f,w,d,h,peak,s,num):
    from north12 import east1
    # 两栋各自外端维持验收画面估计。F131、F133 主要覆盖两栋之间。
    if num<=2 and ((num==1 and s<0) or (num==2 and s>0)):
        east1(u,f,w,d,h,peak,s)
        return
    e=end(f,w,s);g=Mesh();t=Mesh()
    p=(h-G)/6
    if num<3:
        # 一栋东侧线脚转折，二栋西侧宽实墙端间夹窄竖窗。
        hall=num==2
        col='grey15' if hall else 'step15'
        if stage.STAGE>=24:
            # Short return strip at the glass corner. Keep clear of the first sash.
            e.box(g,0,1.16,.136,d-1.384,2.341,h-.068,col)
            for s0 in (-1,1):e.box(g,(d-.692)*s0/2,.204,.136,.692,.429,h-.068,col)
        else:e.box(g,0,1.16,.136,d-.017,2.341,h-.068,col)
        for j in range(6):
            dz=G+j*p
            if not hall:
                e.box(t,0,-.175,dz-.119,d+.231,.371,.274,'pearl15')
                e.box(t,0,-.18,dz+.116,d+.213,.474,.059,'grey15')
            for idx,(x,ww)in enumerate(((-7.597,3.177),(-.318,2.683),(6.611,2.917))):
                if not j and idx==1 and hall:continue
                if not hall and idx==2:continue
                window(t,e,x,-.041,dz+.355,ww,p-.458,3,'glass15','ink12',.675,.061,False)
                e.box(t,x,-.131,dz+1.066,ww,.085,.066,'charN12')
            for x in ((-9.22,-5.791,-1.789,1.217,5.037,9.277)if hall else (-1.789,1.217)):
                e.box(t,x,-.196,dz-.079,.258,.388,p+.061,'pearl15'if hall else 'slip12')
            if hall:e.box(g,0,-.186,dz-.206,d+.006,.406,.279,'pale12')
        e.box(g,0,-.219,h-.137,d+.16,.622,.457,'darkN12')
        e.box(g,-.19,1.316,h-.32,4.423,3.338,peak-h+.305,'glassSlate12')
        for i in range(6):e.box(t,-2.165+.784*i,-.432,h-.156,.081,.138,peak-h+.15,'charN12')
        record(u,g,L3,'楼间山墙和横向返檐',.013,src='F131 F133 F138')
        record(u,t,L3,'竖向玻璃和横向窄线脚',.004,src='F130 F131 F133')
        if hall:
            door(u,e,-.256,-.416,'西侧','F131')
            plaque(u,e,2,2.612,-.113,4.864,'F131','西侧牌')
        else:
            # 照片里露出刻有 1 栋的转角和北立面玻璃小门。
            plate=f.sub(0,d*.5,0,180)
            if stage.STAGE>=24:
                # The glass slot above the small door shares its centre line in F133.
                door(u,plate,-w*.5+.4295+(w-.859)/16*(.5+1.07/3.65),-.594,'东北','F133',1.52)
            else:door(u,plate,-w*.5+4.399,-.594,'东北','F133',1.726)
            plaque(u,e,1,8.72,-.287,4.81,'F133','东北牌')
        return
    # F122、125：临银杏路一面两道竖槽，中央高，两端退入，外侧底层有深色砖包角。
    tall=peak-.146
    e.box(g,0,1.157,.071,9.847,3.516,tall-.071,'tileW12')
    for k in (-1,1):
        e.box(g,7.287*k,1.498,.139,4.445,2.874,h+.229,'northW12')
        e.box(t,7.312*k,1.215,h+.274,4.552,2.654,.151,'grey15')
        e.box(g,8.31*k,-.027,.12,2.41,.298,p+.432,'stoneN12')
        for j in range(10):
            e.box(t,8.303*k,-.182,.202+.328*j,2.392,.019,.031,'darkN12')
            for l in range(3):
                e.box(t,(7.313+l*.62+.296*(j%2))*k,-.184,.21+.328*j,.026,.021,.297,'slip12')
        for j in range(6):
            z=G+p*j
            window(t,e,1.06*k,-.619,z+.162,1.016,p-.184,1,'glass15','charN12',.52,.044,False)
            window(t,e,6.517*k,.017,z+.205,.62,p-.353,1,'glass15','stoneN12',.647,.037,False)
            for l in (0,1,2):e.box(t,3.188*k,-.608,z+l*p/3,3.645,.021,.02,'pale12')
        e.box(t,1.075*k,-.668,h-.284,1.131,.108,.251,'stoneN12')
        e.box(g,7.249*k,.056,h-.141,4.35,.212,.381,'north12')
        for a in (-1,1):e.box(t,(1.047+.568*a)*k,-.663,.216,.105,.177,tall-.841,'pale12')
    e.box(t,0,-.659,tall-.099,10.304,.268,.135,'step15')
    e.box(t,0,-.679,.142,9.89,.182,.218,'slate15')
    e.box(g,-.95,-.721,.257,1.386,.091,2.68,'ink15')
    e.box(t,-.95,-.828,.259,1.298,.071,2.547,'glass15')
    steps(t,e,-.951,-.83,.257,1.635,1,.49,.157)
    record(u,g,L3,'西侧高墙与深色包角',.009,src='F122 F123 F124 F125 P21_25',
           limit='3 栋按校图和行进方向推断。7 栋临路实景可见局部，另两栋同型外推，未刻未辨楼号。')
    record(u,t,L3,'两道贯通窗带、侧窗与砖缝',.002,src='F122 F125 DB18_08')
