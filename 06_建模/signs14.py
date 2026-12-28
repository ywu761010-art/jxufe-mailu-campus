"""现场牌面、橱窗和桥侧广告。按画面区分招牌、角牌和导向，不能把一块板当成一户。"""
from modules import *
import signs9 as old
from shopdata14 import ROWS,CUES
from study10 import piece

def init():
    palette.update(dict(rust14='ab3c23',timber14='734536',apricot14='e29143',lemon14='ffcc20',rose14='c74254',
        champagne14='c5ac91',green14='bcce92',mist14='b3d1e1',tan14='a36b4f',maize14='efad4c',jade14='1cbc63',
        persimmon14='ed5625',chalk14='e5e2d9',steel14='576064',black14='38343d',water14='1e479f',
        fire14='c93120',paper14='f0eacf',silver14='c0c6c3',dark14='444544',cream14='ebdfcf'))

def special(f,g,b,w,h,t,d,r):
    from signs9 import arches
    a=b.accent
    if a=='down14':
        s=b.text.replace(' ','')
        for i,ch in enumerate(s):
            t(ch,0,h*(.89-(.77*i/max(len(s)-1,1))),min(.65*w,.743*h/len(s)),.745*h/len(s))
    elif a=='double14':
        if h>2.25:
            for i in range(1,7):f.box(g,w*(i/7-.5),-.135,.057,.022,.012,h-.114,'tan14')
        for i,txt in enumerate(b.text.split()):
            t(txt,0,h*(.712-.442*i),min(w*.828,h*.38*len(txt)),h*.262 if h>2.25 else .357*h)
    elif a=='groove14':
        for i in range(11):f.box(g,0,-.133,.138*h+.074*h*i,w-.09,.012,.016,'tan14')
        t(b.text,0,h*.514,w*.881,h*.598)
    elif a=='burgerad14':
        f.box(g,.198*w,-.134,.032,.594*w,.021,h-.064,'sun')
        arches(f,g,-w*.428,-.185,h*.51,h*.717)
        for i in range(1,8):
            f.box(g,w*(i/8-.5),-.151,.048,.018,.012,h-.096,'wine' if i<4 else 'amber')
        t('麦当劳',-w*.242,.52*h,w*.22,.642*h)
        f.box(g,.087*w,-.161,.091*h,.269*w,.026,.833*h,'fire14')
        t('随心配',.086*w,.423*h,.209*w,.496*h)
        t('McDonald’s',.084*w,.795*h,w*.18,h*.12,'chalk','arialbd.ttf')
        for i in range(2):
            f.box(g,(.302+.127*i)*w,-.168,.205*h,.097*w,.016,.586*h,'scarlet')
            r((.302+.127*i)*w,.497*h,.102*w,.597*h,'chalk')
        t('+',.366*w,.523*h,.027*w,.251*h,'charcoal')
    elif a=='dual14':
        f.box(g,.408*w,-.141,.041,.176*w,.028,h-.083,'cainiao')
        t('中国电信',w*.401,h*.508,w*.146,h*.322,'ivory')
        t('南昌壹维积家超市',-w*.047,h*.527,w*.563,h*.649)
        for i in range(5):f.box(g,-.424*w+i*.18,-.14,h*.33,.075,.02,h*.327,'mist14')
    elif a=='phone14':
        for i in range(4):
            f.box(g,(-.404+i*.056)*w,-.137,.046,w*.048,.017,h*(.537+.122*(i%3)),'mist14' if i%2 else 'cream14')
        t('华为授权服务中心',.014*w,.652*h,.374*w,h*.285,spacing=1.384)
        for i in range(3):f.box(g,.339*w,-.138,(.27+i*.181)*h,.192*w,.017,.018,'silver14')
        d(w*.451,h*.73,h*.119,'red')
    elif a=='driver14':
        for j in range(7):
            x=w*(j-3)/7
            r(x,.526*h,w*.134,h*.812,'greenbox')
            t('青春驾校',x,h*.45,w*.114,h*.277)
            for u in (1,-1):f.beam(g,(x,-.154,.86*h),(x+w*.046*u,-.154,.718*h),.038,.028,'greenbox')
    elif a=='top14':
        for j in range(1,7):f.box(g,0,-.134,h*j/7,w-.081,.011,.021,'ebony')
        d(-w*.366,h*.682,.24*h,'red')
        t('塔斯汀',-w*.048,h*.668,w*.413,.304*h)
        t('中国汉堡',w*.299,h*.672,w*.225,h*.187)
        # 蓝色标记仅表示位置，白色分块概括。
        d(-w*.003,.212*h,.191*h,'water14')
        f.rod(g,(-.035,-.179,h*.178),(-.035,-.196,h*.178),.104*h,'chalk',24)
        for s in (1,-1):
            f.beam(g,(-.017,-.184,h*.232),(s*.081*h,-.184,.312*h),.083,.021,'chalk')
    elif a=='study14':
        t(b.text,-w*.236,h*.541,.398*w,.259*h)
        for i in range(3):
            x=(.039+i*.142)*w
            f.box(g,x,-.145,h*.246,w*.124,.016,h*(.436+i*.109),'navy')
            r(x,h*.46,w*.101,h*.29,'cainiao')
    elif a=='burger14':
        d(0,.524*h,h*.407,'scarlet')
        t('塔斯汀',-w*.262,h*.529,w*.325,.623*h)
        t('中国汉堡',w*.257,h*.659,w*.326,.412*h)
        t('TASTING',w*.262,h*.262,w*.346,h*.174,'ebony','arialbd.ttf',1.22)
        for j in (-1,1):d(.139*j,.607*h,h*.09,'ivory')
        f.box(g,0,-.183,h*.284,.331,.036,.095,'ivory')
    elif a in ('cup14','cook14','steam14'):
        s1,s2=b.text.split()
        t(s1,-w*.156,h*.538,min(h*.703*len(s1),w*.553),h*.606)
        if a=='steam14':
            for j,ch in enumerate(s2):
                x=(.094+.096*j)*w
                d(x,h*.53,.203*h,'rust14')
                t(ch,x,h*.53,h*.277,h*.276)
        else:
            for i,txt in enumerate((s2[:2],s2[2:])):t(txt,w*.26,h*(.671-.312*i),w*.151,h*.252)
    elif a=='market14':
        for i in range(2):
            x=w*(i*.837-.402)
            f.box(g,x,-.138,.154*h,w*.079,.016,.679*h,'ivory')
            for k in range(4):f.box(g,x+(k-1.5)*.23,-.151,.212*h,.171,.015,(.326+.071*k)*h,('scarlet','sun','mist','red')[k])
        t('南昌壹维积家超市',0,.527*h,min(h*6,w*.611),h*.662)
        t('麦庐店',.294*w,h*.53,h*1.562,h*.487)
    elif a=='arches14':
        arches(f,g,-w*.366,-.191,h*.534,h*.839)
        t('麦当劳',-.028*w,.52*h,h*2.345,h*.66)
        t('McDonald’s',.32*w,.519*h,w*.232,h*.281,'chalk','arialbd.ttf')
    elif a=='class14':
        d(-w*.227,.519*h,h*.35,'red')
        t(b.text,-.061*w,h*.53,h*1.589,h*.66)
        for j in range(3):f.box(g,.207*w,-.15,(.276+j*.21)*h,w*(.251-.024*j),.03,h*.063,'mist')
    elif a in ('sf14','busy','mobile','drop','tea','wood14','love14','bird14','snow14'):
        x=-w*.342
        col={'sf14':'ivory','busy':'wine','mobile':'chalk','drop':'red','tea':'scarlet','love14':'chalk','wood14':'gilt9','bird14':'lemon14','snow14':'whitebox'}[a]
        if a=='sf14':
            d(-w*.249,h*.514,h*.393,'ebony');t('SF',-w*.249,h*.512,h*.469,h*.292,'chalk','arialbd.ttf')
            f.box(g,-w*.264,-.175,h*.214,.303,.029,.033,'red')
            t('顺丰',.06*w,h*.522,1.509*h,h*.62)
        else:
            d(x,h*.539,.273*h,col)
            if a in ('mobile','drop','bird14'):
                for k in range(3):f.beam(g,(x+k*.087-.201,-.183,.452*h),(x+k*.087+.029,-.183,.668*h),.052,.019,b.panel)
            elif a=='snow14':
                for s in (-1,1):f.box(g,x+s*.095,-.18,h*.562,.041,.012,.053,'ebony')
                for s in (-1,0,1):f.box(g,x+s*.091,-.181,h*.787,.058,.012,.068+.063*(s==0),'lemon14')
            elif a=='busy':
                t('忙',x,h*.508,h*.318,h*.336,'chalk')
                for j in range(6):f.box(g,w*(-.233+j*.096),-.143,.143,.274,.017,.023,'wine')
            else:t(b.text[0],x,h*.52,h*.297,h*.311,'fire14' if a=='love14' else 'ivory')
            t(b.text,.076*w,.537*h,min(w*.666,len(b.text)*h*.787),h*(.623 if a!='busy' else .687))
    else:return False
    return True

def inscribe(pa,frame,w,h,key,level,group,side='沿街'):
    return old.sign(frame,w,h,key,level,CUES[key],pa,group,side)

def spans14(side,n,w):
    entries=ROWS[side,n];p=-w*.5
    scale=w/sum(dw for dw,b in entries)
    for i,(dw,b) in enumerate(entries,1):
        width=dw*scale
        yield p+width*.5,width,f'{side}-{n}-{i:02}',b
        p+=width

def use(side,n,k,w,count):
    mid=w*(k+.5-count/2)
    for x,ww,key,b in spans14(side,n,count*w):
        if abs(x-mid)<=ww/2+.0001:
            txt=b.text
            typ=('parcel' if any(t in txt for t in ('驿站','顺丰','极兔','圆通')) else
                 'shelf' if any(t in txt for t in ('超市','药房','零食')) else 'fruit' if '水果'in txt else
                 'stand' if (not txt or any(t in txt for t in ('HUAWEI','手机','移动','电话','CPA','高顿'))) else 'cafe')
            return b,typ
    raise ValueError((side,n,k,count,mid))

def western(u,b,F,w,pa,m):
    side=b.name[0]
    for n in (1,2):
        for xx,span,key,d in spans14(side,n,w):
            # F022、F032 中首层牌从桥边起排，桥下净空与楼上连续牌带分开。
            if n==1 and side in 'EF':
                shift=3.347
                xx=xx*(w-shift)/w+(1 if side=='F' else -1)*shift*.5
                span*=(w-shift)/w
            width=span-.048
            level=str(n)+'F'
            C=F.sub(xx,(-3.099 if n==1 else -1.36),3.355+(n-1)*4.19)
            inscribe(pa,C,width,.979,key,level,side+' 段 '+level)
            if d.accent=='sf14':
                blade=C.sub(width*.403,-.729,-.39)
                blade.box(m,0,0,.571,.072,.056,.492,'metal9')
                blade.rod(m,(-.083,0,.351),(.083,0,.351),.328,'sf',32)
                for ss in (-1,1):
                    glyph(key+' · 侧灯','SF',blade.pt(ss*.104,0,.352),.447,.29,.032,'chalk',old.sign_group(pa,side+' 段 2F'),pa,yaw=F.a+ss*90,font='arialbd.ttf')
            # 近侧立柱窄灯带、错缝黑砖和黄铜短压条。
            if n==1:
                C.box(m,-width*.5,.339,-2.97,.225,.395,3.003,'ebony')
                C.box(m,-width*.5,.128,-2.976,.108,.022,2.958,'blackbrick9')
                for i in range(19):C.box(m,-width*.5,.113,-2.914+.151*i,.191,.021,.008,'walkframe9')
            else:
                C.box(m,-width*.5,1.061,-3.02,.184,1.241,3.032,'blackbrick9')
                C.box(m,-width*.5,.308,-3.016,.274,.35,3.034,'blackbrick9')
                for i in range(19):C.box(m,-width*.5,.122,-2.893+.146*i,.272,.033,.008,'mortar9')
            C.box(m,0,.092,1.017,width-.011,.232,.062,'walkframe9')
            for off in (-1,1):
                C.box(m,off*.331*span,-.053,1.046,.123,.282,.053,'walkframe9')
                C.box(m,off*.331*span,-.139,1.032,.095,.111,.023,'shoplight9')
    # 照片 F029 的双色拼花在二层，近店铺一侧另有双深带。
    for i in range(round(w/.548)):
        dx=w/round(w/.548)
        x=dx*(i+.5)-w*.5
        for j in range(5):
            F.box(m,x,-2.726+j*.416,4.529,dx-.012,.407,.016,'curb9' if (i+j)%2==1 else 'paper14')
        for j in (.798,1.024,2.93):
            F.box(m,x,-j,4.545,dx-.004,.097,.006,'ebony')
    for j in (0,1):
        F.box(m,0,-2.984,4.062+j*.312,w-.04,.14,.078,'blackbrick9')

def eastern(f,c,pa,name,x,y,z,w,h):
    side='B' if 'B 段'in name else 'A'
    group=side+' 段 '
    def show(k,F,width,hh,lev='1F',label='广场面',front='对钟楼'):
        inscribe(pa,F,width,hh,side+'-'+k,lev,group+label,front)
    q=f.sub(x,y,z)
    aw=Mesh()
    if abs(y+.264)<.001:
        j=round((q.x-29.25)/4.5)
        if (side,j) in [('A',6),('B',4)]:return
        if (side,j) in [('A',5),('B',3)]:
            q=Frame(q.x+2.25,q.y,q.z,q.a);w+=4.5
        if j==1:
            q=Frame(q.x+.333,q.y,q.z,q.a);w-=.666
        show(str(j),q,w,h,'1F','内街','朝内街')
        if j==7 and side=='B':
            show('BLADE',q.sub(2.187,-.063,1.106,-90),1.131,3.556,'竖招','内街','内街西向')
            for ht in (1.344,4.498):q.box(aw,2.228,.043,ht,.204,1.179,.135,'metal9')
        if side=='B' and j==1:old.valance(aw,q.sub(0,-.069,-.006),w-.071,.798)
        if side=='A' and j in (1,2):old.valance(aw,q.sub(0,-.061,-.026),w-.051,.662)
        for i in range(round(w/.145)):
            dx=w/round(w/.145)
            q.rod(aw,(-w/2+(i+.5)*dx,-.213,h+.039),(-w/2+(i+.5)*dx,.29,h+.138),.049,'blackbrick9',7)
        aw.finish(side+str(j)+' │ 乌瓦门楣与挂件',c,pa)
        return
    if abs(y+.724)<.001:
        if abs(x)>1:return
        if side=='A':
            show('FRONT',f.sub(-2.194,y,3.196),8.855,.975)
            for p in (-1,1):old.valance(aw,f.sub(-2.205+p*2.232,-.867,3.196),4.417,1.403)
        else:
            for k,xx,span in [('FRONT',-.711,3.087),('STEAM',2.864,3.986),('MALA',5.751,1.755)]:
                show(k,f.sub(xx,y,3.169),span,1.103)
                if k!='MALA':old.valance(aw,f.sub(xx,-.833,3.159),span-.037,1.181)
        aw.finish(side+' │ 转角遮雨棚',c,pa,.006)
    elif abs(y+.698)<.001:
        if side=='B':
            show('TOWER',f.sub(x,-.689,1.46),1.336,1.328)
            show('GUIDE',f.sub(x+1.081,-.746,1.041),.521,2.171,'竖招')
        else:
            f.box(aw,x,-.599,3.163,4.481,.421,.116,'东街亮铜')
            aw.finish('南角楼窗帽',c,pa)
    elif abs(y+.717)<.001:
        if side=='B':
            show('BIG',f.sub(1.988,y,5.513),8.573,2.053,'高牌')
            show('BANNER',f.sub(1.976,y,4.312),8.547,1.169,'墙面')
        else:
            show('BIG',f.sub(-1.847,y,4.345),8.707,1.737,'高牌')
            show('GUIDE',f.sub(-6.91,-.911,4.764),.646,1.883,'竖招')
            for a in (-1,1):f.beam(aw,(-7.087,-1.068,4.577),(-6.734,-1.068,4.577+.137*a),.052,.043,'red')
            aw.finish('转角 │ 向街内',c,pa)
    elif abs(y+.349)<.0003:
        if side=='B':
            show('CROWN',f.sub(0,y,6.108),w,1.611,'2F 高牌','街角','朝内街')
            show('COFFEE',f.sub(0,y,4.471),w,1.612,'高牌','街角','朝内街')
            q.box(aw,-w*.453,-.131,.024,.536,.166,3.238,'burgundy')
            ob=glyph('B · 转角灯字','luckin coffee',q.pt(-w*.455,-.249,1.514),2.696,.295,.04,'chalk',c,pa,yaw=q.a,font='arialbd.ttf')
            ob.rotation_euler.rotate_axis('Z',-pi/2)
            aw.finish('B · 竖向折角',c,pa)
        else:show('SIDE',q,w,3.421,'高牌','街角','朝内街')
    elif abs(y+.348)<.0003:
        for k,xx,span in ([('SPICE',.933,3.646),('NOODLE',-1.854,1.786)] if side=='B' else
                          [('SHOP',-.952,3.588),('BAO',1.83,1.882)]):
            show(k,f.sub(xx,y,z),span,h,'1F','街角','朝内街')
        old.valance(aw,q.sub(0,-.139,0),w-.1,1.242 if side=='A' else 1.09)
        aw.finish(side+' · 内街转角红蓬',c,pa)
    else:raise ValueError((side,y))

def corner(side,f,m,pa):
    if side=='D':
        inscribe(pa,f.sub(0,-.431,3.224),6.477,1.145,'D-FRONT','1F','D 段 钟楼面','钟楼面')
        inscribe(pa,f.sub(-3.125,-.568,1.866),.668,1.61,'D-BLADE','竖招','D 段 钟楼面','钟楼面')
        f.box(m,-3.926,-.288,.347,.263,.464,3.267,'blackbrick9')
        f.box(m,-3.926,-.312,.283,.326,.507,.186,'grey14')
        f.box(m,-3.56,.252,1.884,1.194,1.732,1.664,'ebony')
    for ym in (-1,1):
        f.box(m,ym*3.176,-.413,.42,.307,.236,3.312,'blackbrick9')
        f.box(m,ym*3.176,-.417,.432,.333,.258,.453,'granite')
    # 上沿红白对角牌与 C、D 二层街面是同一块，不在门窗上再复制。

def bridges(u):
    c,pa=unitgroup(u)
    g,t,deck=Mesh(),Mesh(),Mesh()
    for i,x in enumerate((-46.54,-150.2,-94.63)):
        facing=(90,-90,-90)[i]
        f=Frame(x,298.415,5.55,facing)
        group=('C 广场口桥','E 西口桥','M 中桥')[i]
        def add(k,y,z,w,h,s=1):
            inscribe(pa,f.sub(0,y,z,0 if s>0 else 180),w,h,k,'桥牌',group,'向钟楼' if facing*s>0 else '向一食堂')
        if i==0:
            add('C-UP',-4.15,4.351,11.643,1.07)
            add('C-LOW',-4.151,3.234,11.645,1.086)
            for v in range(7):
                f.box(g,(v-3)*1.897,-2.893,4.865,.118,2.267,.131,'iron14')
                f.box(g,(v-3)*1.897,-3.92,3.368,.069,.105,1.898,'iron14')
            for ht in (3.304,5.287):f.box(g,0,-3.929,ht,11.503,.176,.089,'iron14')
            add('C-IN',1.846,4.425,8.217,1.057,-1)
        elif i==1:
            add('E-UP',-1.872,4.927,8.531,1.087)
            add('E-LOW',-1.879,3.876,8.543,1.031)
            add('E-IN',1.877,4.941,8.653,1.064,-1)
            add('E-NET',1.881,3.834,8.64,1.089,-1)
        else:
            add('M-IN',-1.828,4.451,8.176,1.147)
            f.box(deck,0,-1.588,4.511,8.211,.186,1.035,'silver14')
            for j in range(13):
                f.box(t,(j-6)*.672,-1.481,4.535,.061,.089,1.015,'walkframe9')
                for k in range(2):
                    f.box(t,(j-6)*.672,-1.421,4.732+.514*k,.098,.045,.073,'metal9')
            continue
        for y in (-1.727,1.733):
            f.box(g,0,y,3.807,7.507,.117,.125,'ebony')
            f.box(g,0,y,5.883,8.416,.119,.087,'walkframe9')
            for j in range(9):f.box(g,(j-4)*1.04,y,3.882,.082,.102,2.003,'blackbrick9')
        if i==1:
            for y in (-1.41,1.453):
                for ht in (3.428,3.989):f.box(g,0,y,ht,7.521,.178,.125,'ebony')
                for j in range(14):
                    p=(j-7)*.535
                    f.beam(g,(p,y,3.47+(j%2)*.574),(p+.535,y,3.47+((j+1)%2)*.574),.154,.157,'ebony')
        for j in range(27):
            f.box(g,0,(j-13)*.12,3.954,7.528,.069,.082,'steel14')
        for k in (-1,1):
            f.box(g,k*2.05,0,3.891,.093,1.731,.064,'lamp9')
    piece(u,g,'桥口 · 实地','两端连桥横撑、横梁与牌架',.005,'F010 F011 F023 F033')
    piece(u,deck,'桥口 · 实地','中桥实体挡板',.012,'F024 F025 F031')
    piece(u,t,'桥口 · 实地','中桥挡板扣件',.002,'F024 F025')
