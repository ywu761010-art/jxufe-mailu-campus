"""一、二食堂。两座堂口分别以 OSM 东、西边和正面照片为参照。内部分隔不在本轮推断。"""
from modules import *
from study10 import declare,collection,piece
from plaza14 import lattice,flight,mobiles
palette.update(dict(dhall14='b2b5b2',dfirst14='e8e7df',djoin14='979a99',dseal14='727475',dframe14='c5c8c4',dduct14='8c9195',
    dblue14='2d638d',dsky14='6597b1',dsmoke14='25435b',dshadow14='203343',dinside14='30393c',ddoor14='294744',
    dfloor14='aba79c',dbrass14='b8afa2',dmint14='4c903e',dcrim14='9c2631',dred14='a4262e',dorchid14='782550',dband14='827466'))
H={'S5.03':(-196.416,294.37,88.,28.368,17.05,61.774,6.921,15.868),
   'S6.04':(92.442,291.07,-89.52,29.998,17.01,64.179,5.418,17.738)}
def frame(k,z=0):
    x,y,ang,*_=H[k]
    return Frame(x,y,z,ang)
def prepare():
    for k,(_,_,yaw,w,d,L,offset,h) in H.items():
        u=units[k]
        first=k=='S5.03';s=1 if first else -1
        f=frame(k)
        u.blocks.clear()
        u.b('餐厅主翼',*f.xy(0,L/2),w,L,h,3,yaw,'canteen','ivory','roof')
        u.b('北侧玻璃厅翼',*f.xy(s*(w+d)/2,(L+offset)/2),d,L-offset,h-1.16,3,yaw,'canteen','ivory','roof')
        u.floors='临街主翼约3层，玻璃端通高'
        if first:
            declare(k,'FD01_03 P20_08 K92_02 F023 F031 M01 I01','东墙五字竖题，右侧后退的蓝玻璃厅与成对圆柱，外侧实墙撑和透光顶格架',
                 '较清晰立面为往年，当前店面未辨，后墙、进深、天面与室内状态未核','S41 S42 S43',14,'校方旧照、航拍与新拍远端')
        else:
            declare(k,'F102 F103 F104 F105 P20_09 M01 I01','西立面八高窗、银色竖字、左侧玻璃厅、右侧圆窗与坡道，屋顶外机组和明管，佳旺超市及中乐春天门楣',
                 '各层高度、站位距离、侧墙、小构件，铺位宽度和停车数量','S53 S54 S55',14,'现场正侧两面与旧照')
def letters(u,f,txt,x,y,z,w,h,col='dframe14',font='msyhbd.ttc',src='F105'):
    o=glyph(u.label+' · '+txt,txt,f.pt(x,y,z),w,h,.065,col,*collection(u,'门头和标识'),yaw=f.a,font=font)
    o['参考']=src;o['说明']='可读主字的字形近似，未复制人物、电话、二维码或活动文案。'
    return o
def air(g,f,x,y,z,n=1):
    f.box(g,x,y,z,1.136,.488,.661*n+.113,'dframe14')
    for j in range(n):
        f.rod(g,(x-.158,y-.247,z+.387+j*.66),(x-.158,y-.279,z+.387+j*.66),.268,'dseal14',17)
        for k in range(8):f.box(g,x-.163,y-.292,z+.167+j*.66+k*.061,.473,.018,.013,'djoin14')
        for k in range(6):f.box(g,x+.186+.046*k,y-.263,z+.158+j*.66,.028,.037,.451,'djoin14')
    for sx in (-.386,.386):f.box(g,x+sx,y,z-.096,.093,.684,.107,'dduct14')
    for i in range(2):f.rod(g,(x+.577,y-.08,z+.224+i*.146),(x+.945,y+.329,z+.653+i*.082),.031,'dinside14')
def typical(g,t,f,span,h,n):
    # 侧后面只按公共建筑模数表现，不添加业务名称或临时物品。
    f.box(g,0,-.034,.121,span,.204,1.023,'dseal14')
    for i in range(n):
        x=span*((i+.5)/n-.5)
        for j in range(3):
            bottom=1.665+j*(h-1)/3
            if i%7<6:
                glazing(t,f,x,-.154,bottom,span/n*.645,(h-1)/3*.589,'dsmoke14' if (i+j)%3 else 'dblue14',3,2,'silver14',.072)
                f.box(t,x,-.223,bottom-.134,span/n*.702,.367,.147,'dframe14')
            else:f.box(g,x,-.154,bottom-.36,span/n*.819,.377,(h-1)/3+.003,'djoin14')
            f.box(t,x,-.056,bottom+(h-1)/3*.697,span/n-.023,.173,.092,'djoin14')
        f.box(g,x-span/n*.5,-.083,.31,.39,.316,h-1.037,'djoin14')
    f.box(g,0,-.161,h-.477,span+.163,.643,.464,'dframe14')
def body(u,f,g,t,r,w,d,L,offset,h,s):
    first=s>0
    # 主楼与北玻璃体退进相接。入口从实体中留出 1.1 米深的门区和上层窗带。
    f.box(g,0,(L+1.18)/2,.021,w,L-1.18,h-.159,'dfirst14','stone14')
    f.box(g,s*(w+d)/2,(L+offset)/2,0,d,L-offset,h-1.24,'dhall14','roof')
    typical(g,t,f.sub(-w*s/2,L/2,0,-90*s),L,h,14)
    typical(g,t,f.sub(s*(w/2+d),(L+offset)/2,0,90*s),L-offset,h-1.16,13)
    if not first and STAGE>=20:
        import backhall20
        backhall20.build(u,f.sub(0,L,0,180))
    else:typical(g,t,f.sub(s*d/2,L,0,180),w+d,h,11)
    f.box(g,s*w/2,(offset+1.18)*.5,.11,.311,offset-1.17,h-1,'dhall14')
    for xx,begin,ww,ht in [(0,1.,w,h),(s*(w+d)/2,offset,d,h-1.16)]:
        ff=f.sub(xx,(L+begin)*.5)
        roofedge(r,ff,ww,L-begin,ht-.166,'djoin14',.342,.206)
        for i in range(1,9):
            ff.box(r,0,(L-begin)*(i/9-.5),ht-.134,ww-.426,.074,.057,'djoin14')
        for i in range(4):
            ff.box(r,(i-1.5)*ww/4,0,ht-.135,.094,L-begin-.45,.079,'djoin14')
        if STAGE>=20 and not first:
            hvac(r,ff.sub(0,-14.347),ww,L-begin-29.84,ht-.112,2)
            continue
        hvac(r,ff,ww,L-begin,ht-.112,3)
        ff.box(r,ww*.169,L*.204,ht-.142,4.247,4.08,1.737,'dhall14')
        ff.box(r,ww*.169,L*.204,ht+1.59,4.377,4.291,.255,'djoin14')
    f.box(r,0,-.489,h-.572,w+1.734,3.182,.515,'dframe14','dfloor14')
    f.box(t,0,-1.931,h-.583,w+1.653,.118,.071,'dseal14')
    railing(t,f,0,-.026,h-.081,w,.731,'dduct14',1.64,2,.031)
    # 旧照一食堂各有一组竖向管线，保留高度差，不把店面当作电信标志。
    if first:
        for i in range(6):
            x=-10.14+i*3.716
            f.cyl(r,x,1.624,h,.071,2.43+(i%3)*.412,'dseal14',8)
            f.rod(r,(x-.651,1.624,h),(x,1.624,h+1.486),.029,'dduct14')
            f.rod(r,(x+.651,1.624,h),(x,1.624,h+1.486),.033,'dduct14')
def entry(u,f,h,w,s):
    first=s>0
    g,t,m,a=Mesh(),Mesh(),Mesh(),Mesh()
    wall='dfirst14' if first else 'dhall14'
    cap=10.496 if first else 12.471
    # 二食堂像面约 900 像素横幅，中间的门和两列四窗均稍偏左。按局部比例换算。
    center=-.948 if first else -1.794
    gap=18.469 if first else 17.274
    lo=center-gap/2;hi=center+gap/2
    floor=.902 if first else 1.059
    top=5.726 if first else 5.986
    for r0,r1 in [(-w/2,lo),(hi,w/2)]:
        f.box(g,(r1+r0)/2,.416,.165,r1-r0,1.486,cap-.165,wall)
        f.box(t,(r1+r0)/2,-.361,.17,r1-r0,.228,1.068,'djoin14')
        for i in range(1,6):f.box(t,(r0+r1)/2,-.331,.116+2.163*i,r1-r0-.033,.017,.017,'djoin14')
    f.box(g,center,.415,top,gap,1.489,cap-top,wall)
    f.box(g,center,.512,.119,gap,1.242,floor-.126,'djoin14')
    f.box(g,center,.901,floor,gap,.675,top-floor,'dinside14')
    # 深色玻璃门、中央分隔柱、拉手与绿色识别贴。
    clear=gap-.645
    for side in (-1,1):
        x=center+side*(clear/4+.318)
        ff=f.sub(x,.435,floor)
        width=clear*.5-.11
        glazing(t,ff,0,0,0,width,3.833,'dshadow14' if first else 'ddoor14',6,1,'dduct14',.061)
        for i in range(6):
            px=(i-2.5)*width/6
            ff.box(t,px,-.159,1.52,width/6-.037,.027,.153,'dmint14')
            ff.box(t,px,-.16,.088,width/6-.031,.042,.085,'dbrass14')
            ff.box(t,px,-.137,2.739,width/6,.112,.072,'dframe14')
            if i in (1,2,3,4):
                dx=px+.351*(1 if i%2 else -1)
                ff.cyl(t,dx,-.216,1.064,.031,1.145,'silver14',9)
                for k in (1.138,2.11):ff.rod(t,(dx,-.133,k),(dx,-.236,k),.019,'dframe14')
        ff.box(t,0,-.109,3.747,width,.39,.412,'dseal14')
        ff.box(t,0,-.21,2.842,width*.984,.094,.147,'dinside14')
    f.box(g,center,-.026,.791,.75,1.016,4.432,'dseal14')
    f.box(t,center,-.562,2.937,.576,.034,.533,'dmint14')
    f.box(g,center,-.478,4.946,gap+.15,1.934,.214,'djoin14')
    for i in range(10):
        f.box(t,center+gap*((i+.5)/10-.5),-.851,4.888,.541,.206,.067,'lamp9')
    width=1.397 if not first else 1.514
    for i in range(8):
        x=center+(i-3.5)*(1.927 if not first else 1.842)+(-.405 if i<4 else .405)
        bottom=6.781 if first else 7.056
        wh=2.803 if first else 3.165
        f.box(g,x,-.367,bottom-.064,width+.132,.174,wh+.109,'dseal14')
        glazing(m,f,x,-.488,bottom,width,wh,'dsmoke14' if i%3 else 'dshadow14',1,1,'dframe14',.067)
        for zz in (.579,.841):f.box(m,x,-.573,bottom+wh*zz,width,.061,.066,'dframe14')
        f.box(m,x,-.573,bottom+wh*.61,width-.081,.036,.629,'djoin14')
        f.box(m,x,-.584,bottom,.048,.064,.58*wh,'dframe14')
        f.box(m,x,-.468,bottom+wh+.156,width+.34,.536,.131,'djoin14')
        f.box(m,x,-.514,bottom-.111,width+.147,.367,.121,'dframe14')
    # 银灰竖字；五字均有实物题名近照。
    for i,c in enumerate('麦庐一食堂' if first else '麦庐二食堂'):
        letters(u,f,c,(w/2-1.33)*s,-.482,(9.514 if first else 11.326)-i*1.117,1.005,.717,'dbrass14' if first else 'dframe14','STKAITI.TTF','FD01_03' if first else 'F103 F105')
    if first:
        # K92 的店面已和早期影像有变化，现状不由旧名外推。
        for j in range(4):
            bx=lo+gap/4*(j+.5)
            f.box(g,bx,-.726,4.967,gap/4-.082,.361,1.289,('grey14','dseal14','dcrim14','red')[j])
            if j!=0:
                f.box(g,bx-gap/8,-.113,floor,.34,.816,3.934,'djoin14')
        for x in (10.337,10.804):
            f.cyl(m,x,-.631,.676,.113,15.887,'silver14',12)
            for j in range(10):
                f.cyl(m,x,-.631,1.226+j*1.462,.136,.078,'dduct14',12)
            f.rod(m,(x,-.62,16.344),(x,1.464,16.77),.103,'silver14')
    else:
        # 圆窗在右侧斜肩，与八扇窄窗分开。外墙上缘随顶坡抬高。
        for y,order in ((-.327,1),(1.281,-1)):
            points=[(1.107,y,cap-.014),(9.931,y,cap+2.091),(w/2,y,cap+2.091),(w/2,y,cap-.014)]
            f.quad(g,points[::order],'dhall14')
        for x0,x1,z0,z1 in [(1.107,9.931,cap,cap+2.091),(9.931,w/2,cap+2.091,cap+2.091)]:
            f.quad(g,[(x0,-.327,z0),(x1,-.327,z1),(x1,1.291,z1),(x0,1.291,z0)],'djoin14')
        f.box(g,w/2-.048,.416,cap,.098,1.589,2.091,wall)
        x=11.447;z=11.197
        for rad,y0,c in [(1.521,-.44,'djoin14'),(1.368,-.498,'dframe14'),(1.241,-.54,'ddoor14')]:
            f.rod(t,(x,-.274,z),(x,y0,z),rad,c,42)
        f.box(t,x,-.599,z-1.238,.054,.084,2.479,'silver14')
        f.box(t,x,-.592,z,2.47,.091,.052,'silver14')
        f.box(t,center,-1.277,5.141,gap+.406,.438,2.121,'dfirst14')
        letters(u,f,'中乐春天',center-4.893,-1.552,6.207,4.652,.796,'dorchid14')
        letters(u,f,'种植美味  /  乐在春天',center+2.108,-1.561,6.193,7.902,.597,'dmint14')
        f.box(t,10.435,-.497,2.519,5.371,.108,2.175,'dfirst14')
        f.box(t,10.433,-.59,2.578,5.349,.112,.19,'dred14')
        letters(u,f,'幸福食堂',9.934,-.657,3.896,2.286,.468,'dmint14')
    # 上部退台幕墙和连续压檐。单元格数量估计。
    glazing(t,f,0,.917,cap-.01,w-.186,h-cap-.502,'dblue14',22,3,'dframe14',.069)
    for i in range(22):
        if i%4==0:
            f.box(t,(i+.5-11)*(w-.186)/22,.81,h-3.241,(w-.186)/22,.071,2.629,'dsmoke14')
    if not first:
        letters(u,f,'台球俱乐部',-6.117,.398,16.387,7.762,1.047,'dcrim14')
        f.rod(t,(-10.883,.634,16.337),(-10.883,.439,16.337),.563,'dcrim14',32)
        letters(u,f,'8',-10.883,.381,16.373,.377,.517,'ivory','arialbd.ttf')
        letters(u,f,'利亚健身',-6.865,.292,14.708,8.688,1.517,'dred14','STKAITI.TTF','F103 F105 P20_09')
        for xx in (-13.822,-4.473,-.861,9.761,11.186,12.685):
            air(a,f,xx,.215,cap+(.09 if xx<0 else 2.129),2)
        f.box(a,.663,.226,13.15,.579,.748,4.954,'dduct14')
        f.box(a,.66,.228,18.009,.695,2.947,.541,'djoin14')
        f.beam(a,(.666,.226,13.331),(-.209,.493,12.52),.662,.472,'dduct14')
        for ht in (13.054,14.163,15.225,16.44,17.917):f.box(a,.661,.226,ht,.654,.798,.083,'dseal14')
    else:
        for x in (-11.351,-7.203,5.843):air(a,f,x,-.798,9.842)
    for layer,obj,ttl in [('立面',g,'入口退深与实墙'),('立面',m,'两组窄窗与滴水边'),('入口',t,'玻璃门框和上层玻璃'),('设备',a,'外露机组和管道')]:
        piece(u,obj,layer,ttl,0 if obj==t else .004,'FD01_03 P20_08 K92_02' if first else 'F103 F105')
def lobby(u,f,w,d,h,offset,s):
    first=s>0
    g,t,r,p=Mesh(),Mesh(),Mesh(),Mesh()
    x=(w/2+d/2)*s
    f=f.sub(x,0)
    top=h-1.811
    floor=.902 if first else 1.059
    # 玻璃分格墙、顶部挑出横梁和半透明玻璃顶。带扣成双的通长立柱置于幕墙前。
    glazing(g,f,0,offset-.194,floor,d-.026,top-floor,'dsmoke14',12,9,'dduct14',.068)
    for i in range(12):
        for j in range(2,9):
            xx=(i-5.5)*(d-.026)/12
            z=floor+j*(top-floor)/9+.021
            wh=(top-floor)/9-.045
            if (i+j*3)%7==0:
                f.box(t,xx,offset-.271,z,d/12-.092,.064,wh,'dblue14')
            if first and i%5==2 and j%3==1:
                f.box(t,xx,offset-.492,z+wh*.277,d/12-.113,.43,.077,'silver14')
                f.box(t,xx,offset-.331,z+wh*.672,d/12-.109,.087,.446,'dsky14')
    f.box(g,0,offset*.5-.711,top+.224,d+.419,offset+1.477,.116,'glass3')
    for i in range(13):
        xx=(i/12-.5)*d
        f.box(r,xx,(offset-1.46)/2,top+.156,.114,offset+1.491,.211,'dframe14')
    for i in range(7):
        y=-1.451+i*(offset+1.447)/6
        f.box(r,0,y,top+.047,d+.137,.149,.181,'dduct14')
    f.box(r,0,-1.511,top+.061,d+.361,.231,.316,'dframe14')
    for cy in (offset-.509,-.085):
        f.box(g,0,cy,top-.621,d,.627,.701,'dhall14')
    for j in (-1,1):
        cx=.241*d*j
        f.box(g,cx,(offset-.36)/2,top-.596,.677,offset+.574,.684,'dhall14')
        for t0 in (-1,1):
            xx=cx+t0*.528
            f.cyl(g,xx,-.036,.146,.421,top-.692,'dframe14',24)
            for k in range(6):f.cyl(t,xx,-.036,1.089+2.18*k,.427,.035,'dduct14',24)
            f.cyl(t,xx,-.036,.283,.507,.534,'djoin14',22)
            f.cyl(t,xx,-.036,top-.911,.485,.321,'djoin14',22)
    for j in (0,1):
        sx=s*(d*.5-.673)
        yy=offset*j
        f.box(g,sx,yy,.123,1.224,.887,top+.041,'dfirst14')
    for z in (.999,6.614,10.065,top-.631):
        f.box(g,s*(d*.5-.669),offset/2,z,1.179,offset+.036,.642,'dfirst14')
    for j in (-1,0,1):
        k=4.25*j
        glazing(t,f,k,offset-.438,floor,4.141,3.272,'ddoor14',4,1,'dframe14',.074)
        f.box(t,k,offset-.552,floor+2.621,4.189,.057,.123,'dframe14')
        for j1 in (-1,1):
            f.box(t,k+j1*.185,offset-.668,floor+1.073,.067,.087,.764,'silver14')
    f.box(g,0,offset*.41,floor-.334,d,1.248*offset,.334,'djoin14','dfloor14')
    if not first:
        f.box(p,.021,.291,floor,10.53,2.656,3.362,'dinside14')
        for key,x in [('手工鲜包',-2.463),('佳旺超市',2.671)]:
            f.box(p,x,-1.179,4.168,5.071,.408,1.444,'dmint14')
            letters(u,f,key,x,-1.46,4.927,3.816,.662,'whitebox')
            f.box(p,x,-1.269,3.932,5.296,1.396,.161,'dfirst14')
            f.box(p,x,-1.075,floor,4.541,.783,1.057,'djoin14')
            f.box(p,x,-1.598,1.939,4.908,.137,.115,'dfirst14')
            for i in (-1,0,1):f.box(p,x+i*1.72,-1.169,2.058,.084,.127,1.811,'dframe14')
            for i in (-1,1):f.box(p,x+1.96*i,-1.331,2.134,.51,.086,1.461,'maize14')
        air(t,f,-3.758,.223,5.648)
    for obj,ttl in [(g,'双柱、幕墙与外缘框架'),(t,'小扇、开合窗和入口槛'),(r,'玻璃格顶的纵横龙骨'),(p,'玻璃厅外绿色双铺')]:
        piece(u,obj,'北侧玻璃厅',ttl,.003,'FD01_03 P20_08' if first else 'F103 F105 P20_09','屋架柱跨、开窗与侧入深度估，玻璃不反映室内原貌')
def forecourt(u,f,w,d,s):
    first=s>0
    g,t,a=Mesh(),Mesh(),Mesh()
    floor=.902 if first else 1.059
    c=s*d*.5
    ext=29.9 if first else 19.651
    width=w+d
    f.box(g,c,-ext/2,.029,width+.027,ext+.19,.145,'dfloor14')
    lattice(t,f,c,-ext/2,width,ext,round(width/.793),round(ext/.786),.176,'grey14')
    for j in range(11):
        f.box(t,c+(j-5)*4.08,-ext/2,.177,.175,ext,.012,'blackStone14')
    for j in range(1,round(ext/4)):
        f.box(t,c,-4.07*j,.175,width,.171,.016,'blackStone14')
    # 门厅平台宽阶与二食堂右端外廊坡道相接。
    x1,x2=(-12.604,29.789)if first else(-30.491,7.244)
    f.box(g,(x1+x2)*.5,-.956,.148,x2-x1,2.487,floor-.147,'djoin14','gran14')
    n=5 if first else 6
    p=.371
    flight(f.sub((x1+x2)*.5,-2.201-n*p,.189),g,t,x2-x1,n*p,floor-.189,n,True,'gran14',())
    for j in range(1,37):
        x=x1+(x2-x1)*j/37
        f.box(t,x,-.94,floor,.009,2.472,.003,'dseal14')
        for i in range(n):f.box(t,x,-2.201-n*p+(i+.5)*p,.189+(floor-.189)*(i+1)/n,.009,p-.014,.006,'dseal14')
    if not first:
        start=7.24;end=15.799
        for y in (-2.142,-.526):
            f.quad(g,[(start,y,.155),(end,y,.155),(end,y,.187),(start,y,floor)],'djoin14')
            f.beam(t,(start,y,floor-.078),(end,y,.115),.122,.227,'gran14')
            for i in range(12):
                x=start+(end-start)*i/11
                f.cyl(t,x,y,floor-.047-(floor-.187)*i/11,.029,.943,'rail14',10)
            for ht in (.466,.63,.881):
                f.rod(t,(start,y,floor+ht),(end,y,.191+ht),.037,'rail14',10)
        f.quad(g,[(start,-2.151,floor),(end,-2.151,.192),(end,-.491,.192),(start,-.491,floor)],'stone14')
        for i in range(42):
            f.box(t,start+(end-start)*(i+.5)/42,-1.353,floor-(floor-.191)*(i+.5)/42,.045,1.423,.008,'djoin14')
        for x,y in [(10.546,-12.16),(11.19,-16.675)]:
            f.box(g,x,y,.177,5.522,3.661,.42,'dseal14')
            f.box(g,x,y,.54,5.723,3.726,.141,'gran14')
            f.box(a,x,y,.646,5.448,3.519,.608,'shrub14')
        for xx in (-14.034,12.349):
            x,y=f.xy(xx,-10.65)
            for r,h,z in [(.183,.776,.173),(.096,5.88,.783),(.124,.243,6.657)]:
                f.cyl(a,xx,-10.65,z,r,h,'handle14',12)
            for j in (1,-1):
                f.beam(a,(xx,-10.65,5.42),(xx+.84*j,-10.65,6.092),.073,.085,'handle14')
                f.box(a,xx+.89*j,-10.65,6.079,.862,.492,.088,'handle14')
                f.box(a,xx+.88*j,-10.65,6.043,.655,.384,.061,'lamp9')
    for shift in (-10.1,10.1):
        x,y=f.xy(shift,-7.16 if first else -8.026)
        mobiles(u,x,y,f.z+.188,6 if first else 5,0 if first else 2,'P20_08 K92_02' if first else 'F102 F105')
    for obj,ttl in [(g,'入口前坪、宽阶和平台'),(t,'网格铺装和踏步边条' if first else '铺砖边带与右侧坡道栏杆'),(a,'方植池和双臂灯')]:
        piece(u,obj,'场地',ttl,.003,'P20_08 K92_02' if first else 'F102 F103 F105','停车分布、标高、入口台阶数量和坡度估计')
def build(u):
    k=u.key
    s=1 if k=='S5.03' else -1
    f=frame(k,u.base)
    w,d,L,offset,h=H[k][3:]
    g,t,r=Mesh(),Mesh(),Mesh()
    body(u,f,g,t,r,w,d,L,offset,h,s)
    for mesh,ttl in [(g,'退台轮廓与主屋'),(t,'非主立面 · 估画窗组'),(r,'屋顶设备与伸缩缝 · 估计')]:
        piece(u,mesh,'主体',ttl,.009,'M01 I01 P20_08 FD01_03' if s>0 else 'M01 I01 P20_09 F105','主入口按图对应，两侧和背后为通用分格，未测高')
    entry(u,f,h,w,s)
    lobby(u,f,w,d,h,offset,s)
    forecourt(u,f,w,d,s)
