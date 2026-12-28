"""仅根据照片可读字、楼层与相邻关系重建招牌。场景不依赖外链图片或字体。
标识采用题字与近似几何。未核字样仅保留空灯箱，广告、价目、电话、临时横幅不入模。
"""
from modules import *
from shopdata9 import *
import csv
records=[]
palette.update(dict(ebony='191e26',black='24212a',chalk='fff9ea',clay='b2502e',red='c82132',ivory='f4edda',
 pine='12745c',wine='841b28',mist='89a3be',lemon='f9df75',coffee='552822',scarlet='d62d3a',blush='faddca',
 lime='83b734',whitebox='fff8f6',charcoal='383a41',cainiao='254eb7',navy='202c56',sf='302e3e',sun='ffc21b',
 rose='db7c87',burgundy='653335',amber='eab13e',tangerine='e57c16',greenbox='b7d483',
 greyblank='48505b',sageblank='515c56',oxideblank='79544a',creamblank='aaa291',copperblank='83695a',
 walnut9='79533f',chalkbrick9='8d8278',blackbrick9='38363a',entrymat9='852c29',walkframe9='626971',
 signedge9='26232c',gilt9='ecbd65',shade9='c02739',shadeLip9='962938',lamp9='ffdfa3',metal9='aab6b5',
 rubber9='343237',ice9='c1ddd8',shoplight9='fff0dc',honey9='eda852',screen9='223338',
 canopy9='42424f',curb9='97948e',mortar9='655e57',sticker9='dfb777',packet9='bd9161',stamp9='efe1cd',
 ))
def effects():
    for n,a in [('chalk',.58),('whitebox',.43),('shoplight9',2.8),('lamp9',3.8),('sun',.26)]:
        mm=mat(n);p=mm.node_tree.nodes.get('Principled BSDF')
        p.inputs['Emission Color'].default_value=mm.diffuse_color;p.inputs['Emission Strength'].default_value=a
    for n,q,r in [('metal9',.78,.28),('signedge9',.57,.29),('gilt9',.65,.32),('screen9',.36,.15)]:
        p=mat(n).node_tree.nodes.get('Principled BSDF')
        p.inputs['Metallic'].default_value=q;p.inputs['Roughness'].default_value=r
def blank(i):
    return mark('',('greyblank','sageblank','oxideblank','creamblank','copperblank','graphite')[i%6],
                'chalk','','待拍','暂无足够的同侧定位依据，底板、分隔和颜色仅估计')
palette['graphite']='3e424a'
def sign_group(pa,key):
    u=units[pa['编号']]
    collection,_=unitgroup(u)
    return subgroup('S9.'+key,('14 店招 │ ' if STAGE>=14 else '09 店招 │ ')+key,collection)
def sign(f,w,h,key,level,b,pa,group,kind='沿街'):
    """牌面原点在底边背面。透视相机面对 +Y，字面朝局部 -Y。"""
    c=sign_group(pa,group);g=Mesh()
    label=key+' │ '+(b.text if b.text else '无字牌')
    props={'牌号':key,'编号':pa['编号'],'读字':b.text,'来源':b.src or '无对应实景',
           '识读':b.status,'层位':level,'限制':b.note or '按画面相对位置，材质与尺寸估计。'}
    records.append({'牌号':key,'区段':group,'层位':level,'立面':kind,'可读内容':b.text,'识读':b.status,
                    '资料ID':b.src,'说明':props['限制'],'中心X':round(f.x,3),'中心Y':round(f.y,3),
                    '中心Z':round(f.z+h/2,3),'牌宽':round(w,3),'牌高':round(h,3),'朝向角':f.a})
    # 压边、铝框、灯槽、背衬、立体字分别建网格
    f.box(g,0,.008,0,w,.202,h,'signedge9')
    f.box(g,0,-.096,.028,w-.062,.064,h-.056,b.panel)
    for z in (.013,h-.04):
        f.box(g,0,-.118,z,w-.02,.031,.027,'metal9' if b.text else 'walkframe9')
    for x in (-(w-.036)/2,(w-.036)/2):
        f.box(g,x,-.097,.013,.026,.06,h-.025,'signedge9')
    f.box(g,0,-.05,-.018,w-.21,.042,.019,'lamp9' if b.text else 'metal9')
    def textline(txt,x,z,wide,hgt,color=b.ink,font='msyhbd.ttc',spacing=1.04):
        obj=glyph(key+' · '+txt,txt,f.pt(x,-.188,z),wide,hgt,.071,color,c,pa,yaw=f.a,font=font,spacing=spacing)
        for a,v in props.items():obj[a]=v
        obj['部件']='字模'
        return obj
    def disc(x,z,r,col):f.rod(g,(x,-.13,z),(x,-.169,z),r,col,32)
    def frame(x,z,dw,dh,col):
        for s in (-1,1):
            f.box(g,x,-.145,z+s*dh*.5,dw,.027,.019,col)
            f.box(g,x+s*dw*.5,-.145,z-dh*.5,.02,.027,dh,col)
    a=b.accent
    if STAGE>=14:
        from signs14 import special
        if special(f,g,b,w,h,textline,disc,frame):
            g.finish(label,c,pa,.008,prop={**props,'部件':'牌面'})
            return
    if a=='honey':
        # P24_29，图形可辨，右侧字太小。不给商家虚构名称。
        x=-w*.32;z=h*.514
        f.box(g,w*.383,-.137,z,w*.221,.029,h*.919,'tangerine')
        for s in (-1,1):
            disc(x+s*.164,z+.09,.151,'coffee')
            f.rod(g,(x+s*.164,-.173,z+.09),(x+s*.164,-.189,z+.09),.128,'ivory',20)
            f.rod(g,(x,-.19,z+.154),(x+s*.129,-.19,z+.309),.021,'coffee',7)
        f.rod(g,(x,-.196,z),(x,-.211,z),.18,'coffee',20)
        for v in (-1,0,1):f.box(g,x,-.226,z+.084*v-.029,.271,.024,.049,'honey9')
        disc(x,z+.199,.103,'coffee')
        for j in (-1,1):f.rod(g,(w*.29,-.168,z),(w*.443,-.168,z+j*.31),.044,'ivory')
    elif a=='upperband':
        # Z25_05 与 E83_02 对应同一面墙。只还原大色块，保留上部深墙，不将下方广告铺满上墙。
        for j in range(1,6):
            f.box(g,0,-.132,h*j/6,w-.077,.013,.018,'blackbrick9')
        disc(-w*.316,h*.763,h*.143,'red')
        f.box(g,-w*.016,-.152,h*.152,w*.935,.033,h*.242,'mist')
        f.box(g,-w*.016,-.177,h*.389,w*.154,.035,h*.293,'cainiao')
        f.box(g,-w*.016,-.197,h*.318,w*.079,.022,h*.132,'stone2')
    elif not b.text:
        for i in range(1,max(1,round(w/2.9))):
            f.box(g,w*(i/max(1,round(w/2.9))-.5),-.134,.049,.012,.019,h-.099,'signedge9')
    elif a=='cainiao':
        for x in (-w*.246,w*.246):
            f.box(g,x,-.144,.05,w*.318,.042,h*.876,'whitebox')
            textline('CAI',x-w*.091,.65*h,w*.056,.266*h,'navy','arialbd.ttf')
            textline('NIAO',x-w*.084,.33*h,w*.072,.248*h,'navy','arialbd.ttf')
            textline(b.text,x+w*.046,h*.431,w*.152,.385*h,'navy')
    elif a=='tmall':
        # P24_29 与 P24_30。用门柱和橙色接缝定位白底字块，不把字排在整块横板中心。
        for i in range(11):
            top=h*(.717+.118*max(0,1-abs(i-1)*.61)+.097*max(0,1-abs(i-9)*.64))
            bottom=h*(.272+.076*abs((i-5)/5)**3)
            f.box(g,2.445+i*.069,-.153,bottom,.047,.038,top-bottom,'red')
        textline(b.text,5.206,h*.525,4.012,h*.441,'ebony','msyh.ttc',1.007)
        f.box(g,13.35,-.157,.028,.228,.046,h-.046,'signedge9')
        textline('让校园学习生活更美好',15.612,h*.394,3.149,h*.236,'rose','msyh.ttc')
        f.box(g,0,-.139,.041,w-.16,.027,.042,'red')
    elif a=='bobo':
        textline('爱辣',-w*.424,h*.5,w*.082,h*.594)
        textline('啵啵鱼',-w*.335,h*.56,w*.076,h*.35)
        textline('I LOVE BOBO YOU',-w*.076,h*.499,w*.334,h*.548,'lemon','georgiab.ttf',1.01)
        textline('让你的嘴巴会跳舞',w*.281,h*.5,w*.272,h*.489,'lemon')
    elif a=='sf':
        r=h*.339;x=-w*.33;z=h*.51
        disc(x,z,r,'chalk');f.rod(g,(x,-.17,z),(x,-.184,z),r*.892,'sf',36)
        textline('SF',x,z,r*1.29,r*.944,'chalk','arialbd.ttf')
        textline('学校快递服务中心',w*.114,h*.438,w*.58,h*.305)
        f.box(g,.038*w,-.147,h*.184,w*.849,.022,.027,'red')
    elif a=='super':
        for j in range(13):f.box(g,0,-.139,.124+j*(h-.26)/12,w-.16,.019,.018,'honey9')
        textline(b.text,0,h*.507,w*.817,h*.654,'red','simhei.ttf',1.21)
    elif a=='heart':
        x=-3.36;z=h*.54
        textline('果然',x-1.04,z,1.36,.631,'chalk','msyhbd.ttc')
        textline('动',x+.69,z,.702,.648)
        for i in (-1,1):disc(x+i*.137,z+.116,.179,'scarlet')
        f.quad(g,[(x-.305,-.17,z+.05),(x,-.17,z-.29),(x+.305,-.17,z+.05)],'scarlet')
        textline('精品水果',w*.21,h*.48,w*.224,h*.388)
    elif a=='arches':
        arches(f,g,-w*.242,-.197,h*.5,.79*h)
        textline(b.text,.012*w,h*.534,min(3.59,.35*w),.717*h)
        frame(.011*w,h*.507,w*.93,h*.846,'gilt9')
    elif a=='shaxian':
        f.box(g,0,-.148,h*.11,w*.497,.041,h*.77,'red')
        textline(b.text,0,h*.471,w*.385,h*.497)
    elif a=='pool':
        disc(-w*.381,h*.5,.284*h,'chalk');textline('8',-w*.381,h*.5,.214*h,.375*h,'ebony')
        textline(b.text,w*.052,h*.521,w*.714,.58*h)
    elif a=='blade':
        for i,word in enumerate(b.text):
            textline(word,0,h*(.863-.24*i),w*.677,h*.19)
    elif a=='brace':
        textline(b.text,0,h*.55,w*.78,h*.417)
    else:
        shift=0
        if a=='neighbour':
            for s in (-1,1):
                for j,m in enumerate(('red','navy')):f.box(g,s*(w*.456-j*.124),-.15,.14,.098,.036,h-.28,m)
            textline('邻里',-w*.114,h*.509,w*.198,h*.526,'red')
            textline('驿站',w*.112,h*.509,w*.211,h*.526,'navy')
        else:
            if a:
                shift=.327
                x=-w*.339;z=h*.5
                if a in ('seal','dot','redbox','stamp','badge','honey'):
                    disc(x,z,h*.284,{'seal':'red','stamp':'red','honey':'honey9','redbox':'red','badge':'navy'}.get(a,'chalk'))
                    if a=='seal':textline(b.text[0],x,z,.326*h,.334*h,'chalk')
                    elif a=='stamp':textline('张',x,z,.313*h,.327*h,'chalk')
                if a=='pharmacy':
                    disc(x,z,.302*h,'pine');f.box(g,x,-.181,z-.063,.435,.022,.116,'chalk');f.box(g,x,-.181,z-.222,.115,.022,.442,'chalk')
                if a=='apple':
                    disc(x,z,.286*h,'scarlet');f.beam(g,(x,-.16,z+.215),(x+.108,-.16,z+.392),.074,.063,'pine')
                if a=='parcel':f.box(g,0,-.151,h*.109,.28*w,.034,.037,'sun')
            latin=sum(ord(i)<128 for i in b.text)
            length=len(b.text)-.475*latin
            hgt=min(h*(.621 if length<=6 else .493),w*.81/(length*1.016))
            wid=min(w*(.67 if shift else .867),length*hgt*(1.168 if latin<2 else 1.107))
            textline(b.text,shift*w*.277,h*.529,wid,hgt,b.ink,'arialbd.ttf' if latin==len(b.text) else 'msyhbd.ttc')
    g.finish(label,c,pa,.008,prop={**props,'部件':'牌面'})
def arches(f,g,x,y,z,h):
    # 两条连续的拱形灯带，独立于外墙，比例按 E83_04 的塔窗估计。
    for sign0 in (-1,1):
        for i in range(18):
            def pt(k):
                a=pi*k/18
                return (x+h*(.251*sign0+.251*cos(a)),y,z+h*(-.429+.867*sin(a)))
            f.beam(g,pt(i),pt(i+1),h*.086,.081*h,'sun')

def doors9(m,F,w,j,index):
    # P24_17、22、29。门、玻璃贴与合页同时转动。只做看得到的浅橱窗。
    for s in (-1,1):
        left=1.069;right=(w-.269)*.5
        mid=s*(right+left)*.5
        F.box(m,mid,-.385,.144,right-left-.043,.04,2.22,'商铺透明门')
        F.box(m,mid,-.44,1.25,right-left-.092,.026,.076,'商铺灯贴')
        for d in (left,right):F.box(m,s*d,-.409,.081,.053,.117,3.023,'商铺铜框')
        if right-left>1.62:F.box(m,mid,-.43,.15,.038,.079,2.24,'walnut9')
        # 部分首层门向外开，留出入口净宽。楼上门扇小角度打开。
        angle=(0,0,67,0,74,55,0)[index%7] if j==0 else (0,0,12,0,0,0,0)[index%7]
        if s<0 and index%3==0:angle=0
        leaf=F.sub(s*1.059,-.439,.156,s*angle)
        leaf.box(m,-.525*s,0,.04,.969,.036,2.132,'商铺透明门')
        for x in (s*-.025,s*-1.015):
            leaf.box(m,x,0,.02,.052,.056,2.19,'商铺铜框')
        for z in (.018,2.152):
            leaf.box(m,-.521*s,0,z,1.014,.058,.055,'商铺铜框')
        for z in (.15,1.982):
            leaf.cyl(m,0,-.018,z,.027,.13,'metal9',8)
        leaf.rod(m,(-.888*s,-.093,.621),(-.888*s,-.093,1.526),.021,'metal9',8)
        for h0 in (.679,1.47):
            leaf.box(m,-.888*s,-.042,h0,.046,.123,.039,'metal9')
        leaf.box(m,-.521*s,-.023,1.097,.957,.012,.069,'sticker9')
        F.box(m,s*1.074,-.484,.107,.116,.096,.075,'metal9')
    F.box(m,0,-.38,2.402,w-.232,.042,.61,'商铺透明门')
    for i in (-1,0,1):
        F.box(m,i*.892,-.464,2.641,.743,.023,.153,'screen9' if i else 'sticker9')
        F.box(m,i*.892,-.478,2.681,.462,.02,.029,'shoplight9')
    for ht in (.145,2.403,3.011):F.box(m,0,-.418,ht,w-.21,.131,.076,'商铺铜框')
    if index%3:
        F.box(m,0,-1.061,.006,2.195,.909,.012,'entrymat9' if index%2 else 'rubber9')
        for j in (-1,1):F.box(m,0,-1.061+j*.346,.018,2.02,.019,.005,'sticker9')
    # 门楣的暗槽和短灯
    for s in (-1,1):
        F.box(m,s*(w/2-.38),-.751,2.986,.253,.47,.103,'blackbrick9')
        F.box(m,s*(w/2-.38),-.791,2.96,.21,.355,.026,'lamp9')
    for i in (-1,0,1):F.cyl(m,i*w*.297,-1.73 if j==0 else -.97,3.755,.108,.05,'商铺筒灯',14)
    for i in range(8):F.box(m,-.5*w,-.689,.31+i*.341,.484,.052,.028,'商铺亚光')

def western(u,b,F,w,count):
    c,pa=unitgroup(u)
    side=b.name[0]
    step=w/count
    m=Mesh()
    if STAGE>=14:
        from signs14 import western as west14
        west14(u,b,F,w,pa,m)
    for k in range(count):
        for j in (() if STAGE>=14 else (1,2)):
            entry=W.get((side,j,k),(1,blank(k*5+j*2+ord(side))))
            if entry is None:continue
            num,d=entry
            # 照片中天猫长牌、蓝白快递长牌和二楼啵啵鱼的长度均跨多格
            xx=(k+.5*num)*step-w/2
            key=f'{side}-{j}-{k+1:02d}'
            panelWidth=num*step-.067
            if side=='E' and j==2:
                # P24_29 立面。编号作为定位键保留，不把牌宽强行取成门柱间距的整倍数。
                left,right={0:(98.436,116.343),2:(116.41,120.80),3:(120.867,127.413),
                        5:(127.48,133.55),6:(133.617,137.74),7:(137.807,144.72),8:(144.787,151.301)}[k]
                xx=F.x+(left+right)*.5;panelWidth=right-left
            C=F.sub(xx,(-3.099 if j==1 else -1.36),3.355+(j-1)*4.19)
            sign(C,panelWidth,.979,key,str(j)+'F',d,pa,side+' 段 '+str(j)+'F')
            if j==2 and d.accent=='sf':
                blade=F.sub(xx+panelWidth*.424,-2.121,7.16)
                blade.box(m,0,0,.571,.072,.056,.492,'metal9')
                blade.rod(m,(-.083,0,.351),(.083,0,.351),.328,'sf',32)
                for ss in (-1,1):
                    glyph(key+' · 侧牌','SF',blade.pt(ss*.104,0,.352),.447,.29,.043,'chalk',sign_group(pa,side+' 段 2F'),pa,yaw=F.a+ss*90,font='arialbd.ttf')
        # 黑砖柱上的灰缝、黄铜压边和层间滴水线
        for face in (-.277,.277):
            for zz in (.76,2.318,3.061):
                F.box(m,(k+.5)*step-w/2+step*face,-.707,zz,.078,.054,.021,'metal9')
        bx=-w/2+step*k
        for zz in range(16):
            F.box(m,bx,-2.865,1.023+zz*.143,.327,.021,.012,'mortar9')
        F.box(m,bx,-2.64,3.267,.486,.526,.127,'walnut9')
        F.box(m,bx,-2.797,3.229,.18,.181,.07,'lamp9')
        for u0 in (-1,1):
            F.box(m,bx+u0*.167,-2.73,1.04,.028,.281,2.164,'blackbrick9')
        for j in range(5):
            F.box(m,bx+.5*step,-.859-.404*j,4.529,step-.016,.014,.005,'shopDark')
        F.box(m,bx+.5*step,-2.877,4.534,step-.011,.086,.011,'metal9')
    # 顶带砖缝沿铺连续。与店名保持独立。
    for j in range(round(w/.588)):
        for row in range(5):
            F.box(m,-w*.5+.27+.588*j+.281*(row%2),-3.119,8.598+row*.091,.018,.029,.093,'blackbrick9')
    m.finish('S7.01 │ '+b.name+' · 砖柱与灯具',c,pa)
    if side in 'CD':corner_west(u,b,side,pa)

def valance(m,f,w,depth=1.07):
    # 斜布、双侧支撑、前缘下垂与滚轴，Z11_02、Z09_06、Z21_03
    f.rod(m,(-w/2,0,0),(w/2,0,0),.063,'metal9',10)
    n=max(3,round(w/.746))
    for j in range(n):
        left=w*(j/n-.5)
        F=f.sub(left+w/n*.5,0)
        F.beam(m,(0,0,-.041),(0,-depth,-.436),w/n+.004,.035,'shade9')
        F.box(m,0,-depth,-.614,w/n-.01,.043,.195,'shade9')
        F.box(m,0,-depth-.011,-.61,w/n-.012,.048,.027,'shadeLip9')
    for s in (-1,1):
        x=s*(w*.5-.148)
        f.rod(m,(x,0,-.621),(x,-depth+.018,-.437),.026,'black',8)
        f.rod(m,(x,0,0),(x,-depth,-.431),.023,'metal9',8)

def corner_west(u,b,side,pa):
    x,y,w,d,a=b.ab
    c=sign_group(pa,side+' 段 钟楼面')
    m=Mesh();g=Mesh()
    loc=Frame(x+w*.5,y,u.base,90)
    slot=1 if side=='C' else -1
    # 东端塔身向街外凸约四米。塔身与两翼的新窗均向广场独立收边。
    # E83_04、C10_06 的门头在塔内侧和横桥之间，避开两座塔的东墙及角柱。
    f=Frame(loc.x+.55,290.966 if side=='C' else 305.966,u.base,90)
    f.box(g,0,.153,.244,6.589,.594,4.177,'ebony')
    glazing(m,f,0,-.244,.461,6.092,2.78,'商铺透明门',5,1,'blackbrick9',.083)
    for j in range(5):
        px=(j-2)*1.19
        f.box(m,px,-.186,.516,1.079,.047,2.28,'screen9')
        f.box(m,px,-.332,1.454,1.061,.023,.064,'sticker9')
        f.box(m,px,-.397,.41,1.161,.32,.103,'granite')
        f.box(m,px,-.333,2.868,1.033,.026,.229,'shoplight9')
    for j in (-1,1):
        f.box(m,.13*j,-.394,1.093,.036,.095,.992,'metal9')
        f.box(m,j*3.141,-.251,.385,.22,.294,3.2,'walkframe9')
    f.box(m,0,-.311,3.157,6.533,.293,.137,'signedge9')
    if STAGE>=14:
        from signs14 import corner,inscribe
        corner(side,f,m,pa)
        if side=='C':inscribe(pa,f.sub(0,-.428,3.28),6.462,1.109,'C-FRONT','1F','C 段 钟楼面','钟楼面')
    else:sign(f.sub(0,-.428,3.28),6.462,1.109,side+'-FRONT','1F',BEND[side+'-FRONT'],pa,side+' 段 钟楼面','钟楼面')
    if side=='D' and STAGE<14:
        sign(f.sub(0,-.438,4.415),6.448,.84,'D-HIGH','高牌',BEND['D-HIGH'],pa,'D 段 钟楼面','钟楼面')
    elif side=='C':
        # 面向桥下的黑色小灯箱与外挑圆牌（Z02_13），不另计商户。
        low=Frame(-46.267,292.542,u.base+2.909,180)
        low.box(m,0,0,.0,4.828,.222,.541,'ebony')
        glyph('C · 桥下转角字','COTTI COFFEE',low.pt(0,-.152,.274),3.456,.341,.059,'chalk',c,pa,yaw=180,font='arialbd.ttf')
        # M03、E83_04、Z10_06 中的高处导向牌，留出拱廊与行人在桥下的通道。
        if STAGE<14:sign(Frame(-44.428,296.988,u.base+4.556,90),5.22,1.008,'C-UP','高牌',BEND['C-UP'],pa,'C 段 钟楼面','朝广场指示牌')
        if STAGE<14:m.box(-44.615,296.988,u.base+4.533,.183,5.36,1.057,'signedge9')
        for py in (() if STAGE>=14 else (294.834,296.25,297.53,299.141)):
            m.box(-44.779,py,u.base+4.559,.211,.097,.092,'steel')
            m.box(-44.769,py,u.base+5.414,.223,.09,.08,'steel')
        arches(Frame(-38.509,284,u.base+10.196,90),m,0,0,0,3.045)
        for i in (-1,1):
            m.box(-38.719,284+i*.843,u.base+9.036,.51,.061,1.875,'signedge9')
        roundel=Frame(-45.236,292.476,u.base+2.979)
        roundel.box(m,0,0,.221,.05,.091,.424,'metal9')
        roundel.rod(m,(-.078,0,0),(.078,0,0),.296,'scarlet',28)
        for d0 in (-1,1):
            glyph('C · 库迪侧灯','COTTI',roundel.pt(.093*d0,0,0),.421,.126,.029,'chalk',c,pa,yaw=d0*90,font='arialbd.ttf')
    g.finish('S7.01 │ '+side+' 朝钟楼店面',c,pa,.024)
    m.finish('S7.01 │ '+side+' 玻璃门和导向',c,pa,prop={'来源':'E83_04 C10_06 Z10_06 Z02_13','说明':'按立面方向，导向牌宽高估计'})

def eastern(f,c,pa,name,word,x,y,z,w,h,panelColor):
    if STAGE>=14:
        from signs14 import eastern as east14
        return east14(f,c,pa,name,x,y,z,w,h)
    side='B' if 'B 段' in name else 'A'
    q=f.sub(x,y,z)
    key=side+'-'
    group=side+' 段 '
    if abs(y+.264)<.001:
        # 每侧首格是转角，余下七格由街口向二食堂编号。
        j=round((q.x-29.25)/4.5)
        key+=str(j)
        d=BEND.get(key,blank(j+1))
        if j==1:
            # 转角箱体比一般板宽。截短相邻空牌，使两板相接，保留端头压缝。
            q=Frame(q.x+.331,q.y,q.z,q.a);w-=.662
        sign(q,w,h,key,'1F',d,pa,group+'内街')
        if side=='B':
            m=Mesh()
            if j==5:
                # 竖向外挑，两面可辨认。只给西向一面记录店名。
                bracket=q.sub(.724,-.498,1.156,-90)
                sign(bracket,.887,3.016,'B-BLADE','竖招',BEND['B-BLADE'],pa,group+'内街','内街西向')
                for ht in (1.29,3.963):q.box(m,.72,-.312,ht,.128,.716,.111,'metal9')
            if j in (2,3,4,5):valance(m,q.sub(0,-.041,-.021),w-.069,.876)
            m.finish(key+' 店棚与挂架',c,pa)
        return
    if abs(y+.724)<.001:
        # 两格共用一块长牌，按 2026 年遮雨篷与分区牌重新分格。
        if abs(x)>1:return
        if side=='A':
            sign(f.sub(-2.194,y,3.196),8.855,.975,'A-FRONT','1F',BEND['A-FRONT'],pa,group+'广场面','对钟楼')
            aw=Mesh()
            for p in (-1,1):
                valance(aw,f.sub(-2.205+p*2.232,-.867,3.196),4.417,1.403)
            aw.finish('S7.02 │ A · 超市双联红色雨篷',c,pa,.006,prop={'来源':'Z11_02 Z09_06 Z21_03','说明':'颜色与形制可见，伸出距离和开启角估计'})
        else:
            sign(f.sub(2.17,y,3.209),8.874,1.105,'B-FRONT','1F',BEND['B-FRONT'],pa,group+'广场面','对钟楼')
            aw=Mesh();valance(aw,f.sub(2.196,-.833,3.189),8.624,1.181)
            aw.finish('S7.02 │ B · 转角红色雨篷',c,pa,.008)
        return
    if abs(y+.698)<.001:
        sign(q,w,h,side+'-TOWER','1F',blank(1 if side=='A'else 0),pa,group+'广场面','塔下')
    elif abs(y+.717)<.001:
        sign(q,w,h,side+'-BIG','高牌',BEND[side+'-BIG'],pa,group+'广场面','对钟楼')
    elif abs(y+.349)<.0003:
        if side=='B':
            sign(f.sub(x,y,5.506),w,1.169,'B-CROWN','2F 高牌',BEND['B-CROWN'],pa,group+'街角','朝内街')
            sign(f.sub(x,y,4.471),w,1.022,'B-COFFEE','高牌',BEND['B-COFFEE'],pa,group+'街角','朝内街')
            # 转角竖向字模与锯齿形压边
            g=Mesh()
            for j in range(7):
                sx=(j-3)*w/7
                q.quad(g,[(sx-w/14,-.129,2.46),(sx,-.129,2.177),(sx+w/14,-.129,2.46)],'ivory')
                for s in (-1,1):q.beam(g,(sx,-.137,2.175),(sx+s*w/14,-.137,2.46),.032,.022,'gilt9')
            q.box(g,-w*.458,-.127,.031,.462,.135,2.179,'burgundy')
            g.finish('B · 折角招牌压边与转角',c,pa)
            ob=glyph('B · 竖排转角灯字','luckin coffee',q.pt(-w*.457,-.236,1.126),2.015,.235,.04,'chalk',c,pa,yaw=f.a,font='arialbd.ttf')
            ob.rotation_euler.rotate_axis('Z',-pi/2)
        else:sign(q,w,h,'A-SIDE','高牌',BEND['A-SIDE'],pa,group+'街角','朝内街')
    elif abs(y+.348)<.0003:
        sign(q,w,h,'B-SPICE' if side=='B' else 'A-SHOP','1F',BEND['B-SPICE'] if side=='B' else color('ivory','Z11_02'),pa,group+'街角','朝内街')
        g=Mesh()
        valance(g,q.sub(0,-.139,0),w-.1,1.242 if side=='A' else 1.09)
        g.finish(side+' · 内街转角雨篷',c,pa)
    else:raise ValueError((side,y))

def westtower(f,w,d,h,g,t,r):
    # 与东段角楼相近，E83_04、05 的塔墙为深色，窗旁有浅色铜边。
    gate=STAGE>=14 and f.y>300
    if gate:
        # F008 的入口在这一侧。塔基里留转折至上层的空腔。
        f.box(g,0,0,6.848,w,d,h-6.848,'graphite','blackbrick9')
        f.box(g,-2.154,0,.0,w-4.308,d,6.848,'graphite')
        for dy in (-1,1):f.box(g,1.846,dy*(d*.25+.65),0,4.308,d*.5-1.3,6.848,'graphite')
        f.box(g,1.846,0,.0,4.308,2.601,1.731,'blackbrick9')
        f.box(g,3.768,0,4.54,.463,2.601,2.31,'graphite')
    else:f.box(g,0,0,0,w,d,h,'graphite','blackbrick9')
    for i,(ff,L) in enumerate(front(f.x,f.y,w,d,0,f.z)):
        for j in (-1,1):
            ff.box(g,j*(L/2-.315),-.116,0,.795,.453,h,'greyblank')
            for n in range(22):ff.box(t,j*(L/2-.315),-.349,.466+n*.538,.805,.017,.019,'blackbrick9')
            for h0 in (3.946,7.889,11.892):
                ff.box(t,j*(L/2-.315),-.184,h0,.92,.506,.145,'blackbrick9')
            ff.box(t,j*(L/2-.315),-.131,.042,.943,.596,.48,'curb9')
        for j in (0,1):
            if gate and i==1 and j==0:continue
            glazing(t,ff,0,-.098,.564+4.067*j,3.327,2.566,'glass5',4,2,'blackbrick9',.092)
            ff.box(t,0,-.158,3.196+4.067*j,3.927,.341,.176,'gilt9')
            ff.box(t,0,-.191,2.926+4.067*j,.44,.374,.334,'honey9')
        ff.box(t,0,-.06,8.53,2.32,.19,2.11,'glass5')
        ff.rod(t,(0,-.063,10.64),(0,-.165,10.64),1.161,'glass2',30)
        arch(t,ff,0,-.227,8.474,2.573,3.544,.145,.187,'walnut9')
        for xx in (-.85,-.43,0,.43,.85):
            ff.box(t,xx,-.219,8.512,.053,.056,2.102+sqrt(1.16**2-xx**2),'blackbrick9')
        for hh in (9.462,10.584):ff.box(t,0,-.247,hh,2.33,.077,.062,'blackbrick9')
        for z0 in (8.331,11.987):
            ff.box(t,0,-.321,z0,3.464,.344,.139,'gilt9')
        for level in (7.866,12.167):
            ff.box(t,0,-.159,level,L+.782,.673,.173,'blackbrick9')
            ff.box(t,0,-.318,level+.199,L+.724,.364,.057,'gilt9')
        for row in range(22):
            for s in (-1,1):
                hh=L*.5-2.731
                ff.box(t,s*(L*.5-.834-hh*.5),-.019,.345+row*.542,hh,.06,.018,'blackbrick9')
    for z0 in (4.112,8.001,12.413):
        if gate and z0<5:continue
        f.box(g,0,0,z0,w+.876,d+.861,.238,'greyblank')
        f.box(t,0,0,z0+.212,w+.903,d+.891,.039,'blackbrick9')
    roofhip(r,f,w+.64,d+.72,h+.267,3.678,'shopB',1)
    f.box(r,0,0,h+.163,w+.92,d+1.05,.203,'graphite')
    f.box(r,0,0,h+.317,w+1.07,d+1.15,.081,'gilt9')
    for side in (-1,1):
        for j in range(13):
            k=(j+1)/15
            half=(d/2+.36)*(1-k);w2=(w/2+.32)-k*(d/2+.36)
            f.beam(r,(-w2,side*(half+.023),h+.26+3.685*k),(w2,side*(half+.023),h+.26+3.685*k),.045,.068,'greyblank')
            f.beam(r,(w2*side,-half,h+.264+3.687*k),(w2*side,half,h+.264+3.687*k),.085,.069,'greyblank')
        for sign0 in (-1,1):
            f.beam(r,(sign0*(w/2+.351),side*(d/2+.39),h+.342),(sign0*.821,0,h+3.961),.117,.125,'walkframe9')
    f.box(r,0,0,h+3.531,2.439,1.154,.481,'graphite')
    f.box(r,0,0,h+4.009,2.584,1.397,.087,'gilt9')
    f.cyl(r,0,0,h+4.09,.039,.872,'metal9',12)
def bridge_under():
    # Z02_13 中广场口桥下的连续三角支撑。仅这座桥有照片支持，广告不固定入模。
    m=Mesh();f=Frame(-46.54,298.415,5.55,90)
    for offset in (-1.507,1.507):
        for z0 in (3.373,3.976):f.box(m,0,offset,z0,9.37,.176,.117,'blackbrick9')
        for i in range(14):
            x0=-4.624+i*.66
            f.beam(m,(x0,offset,3.442+(i%2)*.543),(x0+.66,offset,3.442+((i+1)%2)*.543),.129,.117,'signedge9')
            if i%2==0:
                f.box(m,x0,offset,3.42,.087,.139,.562,'blackbrick9')
                for j in (-1,1):
                    f.rod(m,(x0,offset,3.458),(x0,offset+j*.105,3.458),.034,'metal9',8)
        for side in (-1,1):
            f.box(m,side*4.81,offset,3.292,.474,.207,.748,'blackbrick9')
            f.box(m,side*4.81,offset,3.228,.574,.332,.101,'curb9')
    for j in range(7):
        f.box(m,(j-3)*1.319,0,3.92,.094,3.134,.153,'signedge9')
    for j in (-1,1):
        f.box(m,j*2.273,0,3.849,.121,1.367,.049,'lamp9')
    c,p=unitgroup(units['S7.01'])
    obj=m.finish('S7.01 │ 广场口横桥下弦与斜撑',subgroup('s9truss','09 广场口桥架',c),p,.009,prop={'来源':'Z02_13','说明':'露出的黑色斜撑为据，数量与净高估计。未建临时广告。'})
    # 首层横截排水格栅、二层玻璃栏底夹座
    g=Mesh()
    for x in (-136.9,-118.411,-75.06,-58.11):
        for y in (295.38,301.682):
            g.box(x,y,5.824,.435,.62,.007,'rubber9')
            for i in range(8):
                g.box(x,y+(i-3.5)*.077,5.831,.422,.028,.014,'metal9')
    for start,end in ((-148.42,-96.46),(-92.849,-48.367)):
        for yy in (294.36,302.47):
            n=round((end-start)/1.466)
            for i in range(n):
                x=start+(i+.5)*(end-start)/n
                g.box(x,yy,10.075,.146,.178,.141,'metal9')
                g.box(x,yy,10.206,.121,.134,.036,'rubber9')
    g.finish('S7.01 │ 排水格栅与栏板夹座',c,p)
def write_data(sc):
    path=root/('工作' if STAGE>=10 or 'draft' in sys.argv else '05_核对/v09')
    if STAGE>=14 and 'draft' not in sys.argv:path=root/f'05_核对/v{STAGE}'
    path.mkdir(parents=True,exist_ok=True)
    keys=[r['牌号'] for r in records]
    assert len(keys)==len(set(keys)),[a for a in keys if keys.count(a)>1]
    with (path/'店招定位.csv').open('w',encoding='utf-8-sig',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=list(records[0]))
        writer.writeheader();writer.writerows(sorted(records,key=lambda r:r['牌号']))
    catalog=bpy.data.texts.new(('14' if STAGE>=14 else '09')+' · 商街店招与出处')
    if STAGE>=14:catalog.write('现场复查 · 格号标识模型中的牌面，非营业户统计。仅留可读主字，宽度、牌序分界及材质近似。\\n'.replace('\\n','\n'))
    else:catalog.write('格号为模型定位，非现场门牌。高处广告不推断营业楼层。先查使用者补充 U05 和校方后期照片，再用 P24 序列补充缺位。\\n'.replace('\\n','\n'))
    for row in sorted(records,key=lambda r:r['牌号']):
        catalog.write(f"{row['牌号']:14}  {row['层位']}  {row['可读内容'] or '无字牌'}  {row['识读']}  {row['资料ID']}  {row['说明']}\n")
    sc['09门头数量']=len(keys)
    print('AUDIT SHOP',len(records),len([r for r in records if r['可读内容']]),'readable')

# 深度只做到店前约 2.7 m。货架、灯带和陈列按业态示意，不推断柜台后或室内布局。
palette.update({'店铺地砖':'c9c2ad','送货纸箱':'b38a60','寄件浅箱':'d4b590','货架铁锈':'715d52','鲜果橙':'e39130',
                '鲜果青':'769455','鲜果红':'be4e42','外带纸杯':'f4ebd4','柜台侧板':'a58162','收银黑':'262635',
                '二层吊顶':'706154','通廊釉砖':'dad6cf','零售冷白':'f5f8f5','快递白签':'ebdfca','入口海报':'ede0bb'})
def storefront9(m,F,w,j,index):
    """沿门内侧保留一个展示进深。门窗横框高程与上一版门洞相容。"""
    side=('D' if F.y>298 else 'C') if F.x>-96 else ('F' if F.y>298 else 'E')
    sign0=side in 'CE'
    centre=-68.5 if side in 'CD' else -124.87
    n=8 if side in 'CD' else 9
    k=round((F.x-centre)*(-1 if sign0 else 1)/w+n/2-.5)
    cell=k
    while cell>0 and (side,j+1,cell) in W and W[(side,j+1,cell)] is None:cell-=1
    mk=W.get((side,j+1,cell),(1,blank(k)))[1]
    typ='parcel' if side=='E' and j else 'shelf' if ('天猫' in mk.text or '药房' in mk.text) else 'fruit' if any(s in mk.text for s in ('果然','瓜果','水果')) else 'cafe' if mk.text else 'stand'
    if STAGE>=14:
        from signs14 import use
        mk,typ=use(side,j+1,k,w,n)
        if typ!='parcel':cell=k
    pick=random.Random(ord(side)*100+index*11+k*19+j)
    tile=pick.choice(('店铺地砖','通廊釉砖','stone2'))
    interior='二层吊顶' if typ=='cafe' and (k+j)%2 else 'walkframe9' if typ=='parcel' else 'curb9'
    F.box(m,0,1.019,-.119,w-.024,3.35,.252,'granite',tile)
    F.box(m,0,2.671,.128,w-.06,.105,3.775,interior)
    F.box(m,0,1.309,3.041,w-.049,3.667,.243,interior)
    for side0 in (-1,1):
        if side0>0 or cell==k:
            F.box(m,side0*(w*.5-.061),1.266,.034,.094,2.966,3.314,interior)
        F.box(m,side0*(w*.5-.239),-.282,.12,.163,.304,2.973,'blackbrick9')
    for row in range(4):
        F.box(m,0,.132+.622*row,.1321,w-.19,.015,.002,'mortar9')
    for i in range(6):
        F.box(m,(i-2.5)*w/6,1.286,.1321,.009,2.657,.003,'mortar9')
    for xx in (-.223,.223):
        for row in range(2):
            y=.439+row*1.621
            F.box(m,xx*w,y,2.996,1.876,.107,.058,'metal9')
            F.box(m,xx*w,y,2.962,1.765,.089,.047,'lamp9' if typ=='cafe' else 'shoplight9')
    if typ in ('shelf','parcel','fruit'):
        parcel=typ=='parcel'; fr=typ=='fruit'
        weights=('寄件浅箱','送货纸箱','ivory','walnut9','metal9','packet9') if parcel else ('whitebox','red','stamp9','clay','mist','pine','ivory','amber')
        for i in range(3 if not fr else 2):
            x=(i-(1 if not fr else .5))*w/(3 if not fr else 2)
            width=w/(3 if not fr else 2)-.157
            depth=1.762 if not fr else .181
            if not fr:
                for sign0 in (-1,1):
                    F.box(m,x+sign0*width*.499,depth,.136,.039,.616,2.184,'货架铁锈' if parcel else 'metal9')
            for level in range(4 if parcel else 5 if not fr else 2):
                h=.237+.529*level if parcel else .23+.466*level if not fr else .696+.346*level
                yy=depth+level*.343 if fr else depth
                F.box(m,x,yy,h,width,.608,.074,'walnut9' if fr else 'metal9' if parcel else 'ivory')
                F.box(m,x,yy-.307,h+.042,width,.037,.083,'walnut9' if fr else 'blueRail' if parcel else 'red')
                if fr:
                    if level==0:F.box(m,x,yy+.14,.141,width-.041,.832,h-.091,'walnut9')
                    for a0 in range(8):
                        for y0 in range(2):
                            px=x+width*((a0+.5)/8-.5);py=yy+.225*(y0-.5)
                            m.ball(*F.pt(px,py,h+.188),.128,.126,.131,('鲜果红','鲜果青','鲜果橙')[(i+a0//3+level)%3],7,4)
                    continue
                r=pick.choice((3,4)) if parcel else pick.choice((5,6))
                for k1 in range(r):
                    width1=(width-.056)/r
                    x1=x+(k1-(r-1)*.5)*width1
                    h1=pick.uniform(.168,.419 if parcel else .376)
                    F.box(m,x1,yy-.012,h+.077,width1-.032,.433,h1,pick.choice(weights))
                    if parcel:
                        F.box(m,x1+.025,yy-.233,h+.109,.076,.01,h1-.039,'packet9')
                        F.box(m,x1-.041,yy-.245,h+.079+h1*.461,.118,.017,.076,'快递白签')
                    else:
                        F.box(m,x1,yy-.234,h+.077+h1*.371,width1*.721,.021,.054,'快递白签')
            if parcel:
                F.box(m,x,depth-.311,2.373,.69,.107,.207,'navy')
                for p in (-1,0,1):F.box(m,x+p*.155,depth-.371,2.401,.074,.022,.13,'chalk')
        if fr:
            for a0 in (-1,0,1):
                F.cyl(m,a0*1.397,.839,2.531,.018,.469,'rubber9')
                F.cyl(m,a0*1.397,.839,2.377,.167,.15,'lamp9',12,.068)
        elif parcel:
            F.box(m,1.805,.608,.141,1.67,.659,.743,'柜台侧板');F.box(m,1.805,.608,.881,1.704,.731,.067,'whitebox')
    else:
        if typ=='stand':
            for side0 in (-1,1):
                F.box(m,side0*w*.296,1.532,.24,w*.263,.183,2.397,'walkframe9')
                F.box(m,side0*w*.296,1.427,.411,w*.215,.067,2.022,'greyblank')
                for j1 in range(3):F.box(m,side0*w*.296,1.373,.821+.34*j1,w*.131,.041,.051,'metal9')
        else:
            F.box(m,0,1.274,.136,w-.873,.704,.945,'柜台侧板' if k%2 else 'blackbrick9')
            F.box(m,0,1.282,1.071,w-.724,.822,.063,tile)
            for k0 in range(23):F.box(m,(k0-11)*(w-1.035)/23,.916,.173,.041,.049,.817,'walnut9')
            F.box(m,0,.884,.997,w-.941,.059,.027,'sticker9')
            F.box(m,1.157,1.251,1.138,.085,.127,.217,'收银黑');F.box(m,1.157,1.241,1.315,.463,.074,.293,'收银黑')
            F.box(m,1.157,1.194,1.36,.421,.024,.204,'mist')
            for i in range(4):
                F.cyl(m,-1.349+.163*i,1.189,1.137,.06,.149,'外带纸杯',10,.074)
                F.cyl(m,-1.349+.163*i,1.189,1.278,.079,.026,'brown' if 'brown' in palette else 'walnut9',10)
            for i in range(4):
                a=w*.188;tx=(i-1.5)*a
                F.box(m,tx,2.49,1.837,a-.029,.17,.756,'screen9')
                F.box(m,tx,2.371,1.883,a-.104,.088,.663,'shoplight9' if k%2 else '入口海报')
                F.rod(m,(tx-.197,2.33,2.205),(tx-.197,2.291,2.205),.191,pick.choice(('clay','honey9','walnut9','鲜果红')),12)
                for q in range(3):F.box(m,tx+.176,2.31,2.083+q*.112,a*.272,.056,.04,'walnut9')
    doors9(m,F,w,j,index)

def square_portico(u,x,y,z):
    """钟楼背后短弧檐，E83_04/05 与 P21_10 均能看到上下两道檐和四柱。细部尺寸估计。"""
    c,p=unitgroup(u)
    group=subgroup('S9.Clock','09 钟楼 │ 广场弧廊',c)
    shell,edge,joints=Mesh(),Mesh(),Mesh()
    if STAGE>=14:
        from plaza14 import short
        short(u,x,y,z)
    else:
        # 上层檐梁与上下退台。中央的短弧位于下层两段长弧廊后方，并不延伸到东街。
        for ri,ro,level,h,material in [
            (22.53,27.46,7.157,.122,'granite'),(22.31,27.52,7.279,.438,'limestone'),
            (22.246,27.591,7.717,.079,'warm'),(22.132,27.64,7.796,.157,'stone2'),
            (22.26,27.57,7.953,.088,'granite'),(22.362,27.515,8.041,.061,'slate')]:
            shell.arcb(x,y,ri,ro,150,210,z+level,h,material,48)
        for a in (150.08,209.92):
            f=Frame(*polar(x,y,24.9,a),z,a)
            for lev,h,w,mat0 in [(7.226,.062,4.88,'granite'),(7.695,.074,5.236,'warm'),(7.961,.065,5.343,'stone')]:
                f.box(edge,0,0,lev,w,.123,h,mat0)
        for a in (157.,168.6,191.4,203.):
            f=Frame(*polar(x,y,24.00,a),z,a)
            for bot,w,h,col in [(.179,1.34,.178,'granite'),(.357,1.179,.604,'stone'),(.961,1.202,.13,'stone2'),
                                (1.091,.784,5.572,'limestone'),(6.663,.867,.091,'warm'),(6.754,.982,.166,'granite'),
                                (6.92,1.087,.149,'stone2'),(7.069,1.244,.133,'stone')]:
                f.box(shell,0,0,bot,w,w,h,col)
            for j in range(1,10):
                f.box(joints,0,0,1.094+j*.548,.794,.794,.019,'stone')
            for sign in (-1,1):
                f.box(edge,-.399,.314*sign,1.123,.021,.051,5.477,'stone2')
        # 短弧下的横楣及两侧暗缝。参考照片中没有可核实题字。
        for ri,ro,bot,h,col in [(23.811,24.227,5.969,1.198,'limestone'),(23.68,24.323,5.915,.133,'stone'),
                                 (23.677,24.35,7.023,.143,'warm'),(23.74,23.809,6.095,.811,'stone2')]:
            shell.arcb(x,y,ri,ro,168.6,191.4,z+bot,h,col,18)
        for a in (169.87,190.13):
            f=Frame(*polar(x,y,23.726,a),z,a);f.box(edge,0,0,6.05,.176,.159,.918,'granite')
    # 两侧弧廊边石、细檐线与排水口。柱间保留开口。
    for a,e in [(98,171),(189,262)]:
        for ri,ro,bot,h,col in [(19.112,19.237,4.966,.265,'limestone'),(19.044,19.24,5.208,.077,'stone'),
                                 (19.231,19.42,4.67,.072,'stone'),(23.52,23.725,4.690,.077,'granite'),
                                 (19.013,23.873,5.396,.053,'granite'),(19.152,19.38,5.448,.062,'stone')]:
            edge.arcb(x,y,ri,ro,a,e,z+bot,h,col,40)
        for j in range(1,40):
            angle=a+(e-a)*j/40
            f=Frame(*polar(x,y,19.11,angle),z,angle)
            f.box(joints,0,0,4.97,.018,.015,.259,'stone')
    for name,m,bevel in [('双层弧廊与方柱',shell,.022),('分层檐口',edge,.006),('柱身分缝',joints,.001)]:
        if STAGE>=11:
            # P21_10 两道檐之间能见较高的柱身。保持下檐和全部店面位置，
            # 只抬高短弧上段，避开横穿商业街的连桥与门楣。
            m.v=[(px,py,h+.62*min(1,max(0,(h-z-5.56)/.33)))for px,py,h in m.v]
        if not m.v:continue
        m.finish('S7.01 │ 钟楼 · '+name,group,p,bevel,prop={'街口立面隐藏':True,'来源':'P21_10 E83_04 E83_05','限制':'上下檐、方柱和横楣依据照片，柱数、曲率、线脚及背面估计。'})
