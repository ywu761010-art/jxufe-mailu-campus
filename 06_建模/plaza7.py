"""中间横桥、玻璃栏杆和商铺山墙。只供第七阶段及以后使用。"""
from modules import *
import s7_layout as L

def describe(units):
    u=units['S7.01']
    u.sources+=' P24_14 P24_15 P24_16 P24_29 P25_06 U02 U03'
    u.note+=' U03 确认商街西段中桥双扶梯，从新民广场先遇上行入口。U02 确认十二生肖呈半圆，开口向钟楼、弧顶在商业街东段一侧。左右分工、坡角、确切落脚点、半径、排序和材质未实测。'

def storefront(m,f,x,w,z,j,index):
    # 保留外包络，以玻璃、门框、门贴和浅橱窗构成实景中可辨的层次。
    # 深处的商品与室内平面无图，橱窗中仅用占位几何。
    if '商铺透明门' not in palette:
        palette.update({'商铺透明门':'93afbf','商铺铜框':'554337','商铺深色台':'613e32','商铺暖板':'bf9762',
                        '商铺亚光':'958679','商铺灯罩':'ffe3be','商铺象牙牌':'eddfbf','商铺冷牌':'99bcd1',
                        '商铺灯贴':'e5c690','商铺筒灯':'fff0ca','商铺白字':'fff4df','门把不锈钢':'95908d'})
        for name,amount in [('商铺灯罩',1.45),('商铺象牙牌',.53),('商铺冷牌',.48),('商铺灯贴',.41),('商铺筒灯',5.7),('商铺白字',.93)]:
            mm=mat(name);node=mm.node_tree.nodes.get('Principled BSDF')
            node.inputs['Emission Color'].default_value=mm.diffuse_color;node.inputs['Emission Strength'].default_value=amount
        mm=mat('商铺透明门');tree=mm.node_tree
        node=tree.nodes.get('Principled BSDF');node.inputs['Roughness'].default_value=.22
        tg=tree.nodes.new('ShaderNodeBsdfTransparent');tg.location=(0,-388)
        mix=tree.nodes.new('ShaderNodeMixShader');mix.location=(321,80);mix.inputs[0].default_value=.88
        tree.links.new(node.outputs[0],mix.inputs[1]);tree.links.new(tg.outputs[0],mix.inputs[2])
        tree.links.new(mix.outputs[0],tree.nodes.get('Material Output').inputs[0]);mm.diffuse_color=mm.diffuse_color[:3]+(.25,)
        metal=mat('门把不锈钢').node_tree.nodes.get('Principled BSDF')
        metal.inputs['Metallic'].default_value=.75;metal.inputs['Roughness'].default_value=.31
    F=f.sub(x,0,z)
    if STAGE>=9 and F.x<0:
        from signs9 import storefront9
        return storefront9(m,F,w,j,index)
    C=['商铺象牙牌','商铺暖板','商铺冷牌','商铺灯贴']
    F.box(m,0,-.034,.01,w-.21,.05,3.48,'商铺深色台' if index%3 else '商铺亚光')
    F.box(m,0,-.105,2.69,w-.45,.05,.331,'商铺灯罩')
    F.box(m,0,-.365,.051,w-.38,.557,.134,'granite')
    for sign in (-1,1):
        wide=(w-2.648)/2
        x0=sign*(1.073+wide*.5)
        for h0 in range(3):
            F.box(m,x0,-.191,.33+.635*h0,wide-.056,.276,.134,'商铺暖板')
            for i in range(4):
                c0=x0+(i-1.5)*(wide-.12)/4
                size=.16+.052*((i+h0+index)%5)
                F.box(m,c0,-.193,.473+.635*h0,(wide-.28)/4,.124,size,C[(i+index*h0+j)%4])
        F.box(m,x0,-.158,2.15,wide-.06,.133,.376,C[index%3])
        F.box(m,x0,-.226,2.232,wide*.52,.021,.133,'商铺深色台')
        F.box(m,sign*.558,-.126,.145,.856,.078,2.182,'shopGlass' if index%5 else '商铺冷牌')
        F.box(m,sign*.60,-.263,1.13,.749,.037,.136,C[(index+j)%4])
        F.box(m,sign*.927,-.455,3.033,.471,.647,.098,'商铺筒灯')
    if STAGE>=9:
        from signs9 import doors9
        return doors9(m,F,w,j,index)
    F.box(m,0,-.385,.114,w-.23,.04,2.962,'商铺透明门')
    for shift in (-(w-.269)*.5,-1.069,0,1.069,(w-.269)*.5):
        F.box(m,shift,-.409,.081,.053,.117,3.023,'商铺铜框')
    for h0 in (.145,2.403,3.011):F.box(m,0,-.418,h0,w-.21,.131,.076,'商铺铜框')
    F.box(m,0,-.439,1.208,w-.27,.022,.077,'商铺灯贴')
    for sign in [-1,1]:
        F.box(m,sign*.138,-.523,.73,.041,.068,.994,'门把不锈钢')
        for h0 in [.761,1.652]:F.box(m,sign*.138,-.473,h0,.057,.121,.041,'门把不锈钢')
    # 楼板下暖光灯、立柱浅槽
    for i in (-1,0,1):
        F.cyl(m,i*w*.297,-1.73 if j==0 else -.97,3.755,.108,.05,'商铺筒灯',14)
    for i in range(8):
        F.box(m,-.5*w,-.689,.31+i*.341,.484,.052,.028,'商铺亚光')

def shop_roof(f,w,g,name):
    palette['商铺灯罩']='ffe3be'
    # P24_14、15、16 显示两条深灰色檐带与局部三角山墙。沿内街分段，
    # 拐角、山墙深度及伸出距离依同类外形估计。没有向屋顶添加假定的商标。
    palette.update({'檐带墨灰':'414044','檐瓦':'474952','檐口琥珀':'cf8436','檐托灰':'737168'})
    for z in ([8.604,8.914] if STAGE>=9 else [8.09,8.735]):f.box(g,0,-3.11,z,w+.281,.091,.033,'商铺灯罩')
    for j in range(5 if STAGE>=9 else 7):
        f.box(g,0,-2.98-j*.015,8.604+j*.11 if STAGE>=9 else 8.22+j*.12,w+.23,.081,.028,'檐带墨灰')
    for j in (-1,1):
        if name[0] in 'CD' and (f.xy(j*w*.48,0)[0]>-48):continue
        # 薄封檐、两侧压瓦与脊瓦
        c=f.sub(j*(w/2-2.38),-3.245)
        h0=9.09;hh=10.54
        c.quad(g,[(-2.31,.19,h0),(2.31,.19,h0),(0,.19,hh)],'檐带墨灰')
        c.quad(g,[(0,4.12,hh),(2.31,4.12,h0),(-2.31,4.12,h0)],'檐瓦')
        for s in (-1,1):
            c.beam(g,(s*2.46,1.96,h0-.041),(0,1.96,hh-.041),4.51,.154,'檐带墨灰')
            c.beam(g,(s*2.46,-.299,h0-.049),(0,-.299,hh-.049),.097,.107,'檐口琥珀')
            c.beam(g,(s*2.46,-.31,h0+.046),(0,-.31,hh+.046),.164,.059,'檐瓦')
            for j1 in range(14):
                p=j1/14
                x0=2.46*s*(1-p);z0=h0+(hh-h0)*p+.063
                c.rod(g,(x0,-.353,z0),(x0,4.212,z0),.046,'檐瓦',7)
        c.rod(g,(0,-.448,hh+.096),(0,4.28,hh+.096),.098,'檐瓦',10)
        for h in range(6):
            c.box(g,0,.13,h0+.16+h*.183,3.45-.53*h,.127,.043,'檐托灰')

def connect(u,gr):
    from life6 import escalator
    # 所有栏杆共用同一套桥边位置。在门洞处切断长边栏杆，连接铺地走到店前。
    for unit,xl,xr,y1,y2,brs in [
        (u,-151.335,-43.235,294.36,302.47,[(x,L.WIDTH) for x in L.BRIDGES]),
        (units['S7.02'],27,63,293.99,303.01,[(44.5+i*15.83,2.60) for i in [-1,1]])]:
        if STAGE>=8 and unit.key=='S7.02':continue  # 东段无跨巷桥，连同接驳护栏和立柱一并不生成。
        c,pa=unitgroup(unit)
        c=subgroup(unit.key+'.deck',unit.key+' │ 二层连廊 · 玻璃栏板',c)
        m=Mesh();g=Mesh()
        # 两个外落点距街端少于一米，侧向转角设回栏。
        z=L.BASE
        for sign,yy in ((-1,y1),(1,y2)):
            p=xl
            for xx,w in brs:
                if xx-w/2>p+.05:gr(g,Frame((xx-w/2+p)/2,yy,z),0,0,4.53,xx-w/2-p)
                p=xx+w/2
            if xr>p+.05:gr(g,Frame((p+xr)/2,yy,z),0,0,4.53,xr-p)
            for ex in (min(xl,brs[0][0]-brs[0][1]/2),xr):
                if not (STAGE>=14 and ex<xl and sign>0):gr(g,Frame(ex,yy+sign*1.5,z,90),0,0,4.53,3.)
                if ex<xl:m.box((ex+xl)/2,yy+sign*1.5,z+4.05,xl-ex,3,.48,'shopB',top='shopTile')
            if unit==u:
                # 补齐 E/F 与 C/D 楼之间的两条纵向走廊。构造留独立网格。
                g0,g1=-98.405,-93.765
                m.box((g0+g1)/2,yy+sign*1.58,z+4.05,g1-g0,3.31,.48,'shopB',top='shopTile')
                m.box((g0+g1)/2,yy+sign*8.56,z+4.05,g1-g0,10.92,.48,'shopB',top='shopTile')
                gr(g,Frame((g0+g1)/2,yy+sign*13.96,z),0,0,4.53,g1-g0)
        for ix,(xx,w) in enumerate(brs):
            mid=unit==u and ix==1
            deck=Mesh();rail=Mesh()
            lab=unit.key+' │ '+(('西口','中桥','广场口') if unit==u else ('东街内','东街外'))[ix]
            deck.box(xx,(y1+y2)/2,z+4.05,w,y2-y1+.08,.48,'shopB',top='shopTile')
            for sign,yy in ((-1,y1),(1,y2)):
                deck.box(xx,yy+sign*1.61,z+.191,.52,.57,3.88,'shopB')
                deck.box(xx,yy+sign*1.61,z+.26,.69,.67,.51,'granite')
            for side in (-1,1):
                xf=xx+w/2*side
                intervals=[(y1,y2)]
                if mid and side==1:intervals=[(y1,L.AXIS-2.02),(L.AXIS+2.02,y2)]
                for lo,hi in intervals:
                    gr(rail,Frame(xf,(lo+hi)/2,z,90),0,0,4.53,hi-lo)
                    rail.box(xf,hi,z+4.53,.066,.044,1.19,'silver')
                rail.box(xf,(y1+y2)/2,z+4.293,.32,y2-y1,.062,'shopStrip')
            for j in range(5):
                deck.box(xx+(-2+j)*w/5,(y1+y2)/2,z+4.528,.014,y2-y1,.006,'joint')
            deck.finish(lab+' · 桥面',c,pa,.009,prop={'桥心X':xx,'侧向接通':True,'净宽估计':w})
            rail.finish(lab+' · 桥栏',c,pa,prop={'上口':'东侧对准双扶梯' if mid else '两边连续玻璃护栏'})
        m.finish(unit.key+' │ 走廊过渡与收边',c,pa)
        g.finish(unit.key+' │ 走廊护栏 · 桥口留通道',c,pa)
    escalator(u,L.LOWER,L.AXIS,L.BASE,90,landing=(L.LOWER,L.AXIS,L.RUN))

def cameras7(camera,cams):
    def shift(k,p,q,lens=None,ref=None):
        o=cams[k];o.location=p;o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
        if lens:o.data.lens=lens
        if ref:o['照片依据']=ref
    x,y=L.LOWER,L.AXIS
    shift('J06',(x+3.066,y,6.587),(x-6.934,y,8.763),19.89,ref='P24_16 双扶梯近景 · U03 中桥')
    cams['J06'].data.shift_y=-.03652
    cams['J06'].data.shift_x=-.00143
    cams['J06']['曝光补偿EV']=.93
    shift('E03',(x+6.449,y,7.65),(x-8.951,y,9.58),ref='P24_16 U03 · 正面远景')
    shift('E02',(-148.48,y,11.66),(-62,298.43,3.41),22.3,'P24_15 M03_05 · 西桥往广场，视向估算')
    cams['E03']['曝光补偿EV']=.77
    cams['E02']['曝光补偿EV']=.48
    cams['Y10']['照片依据']='U02 P25_06 C11 P21_10 C10_06'
    # K02、K03 与用户网页截图采用相同的正交投影方向。位置选自三维物体而非状态栏数字。
    def iso(k,name,x0,y0,z0,width,height,ref,az=-52.,el=47.,np=2440):
        th=radians(az);a=radians(el)
        q=Vector((x0,y0,z0))
        p=q+Vector((sin(th)*cos(a),-cos(th)*cos(a),sin(a)))*240
        return camera(k,name,p,q,ortho=width,size=(np,round(np*height/width)),ref=ref)
    camera('K01','商业街全段正北俯视',(-44,298.48,390),(-44,298.48,0),ortho=236,size=(3400,1240),ref='I01 M01_05 U02 U03')
    iso('K02','西段中桥与扶梯定位',-90.6,298.47,10,68,38,'U03 · 红圈同方向复核')
    iso('K03','新民广场与东西两段',-9.,298.5,7.7,121,75,'U02 · 原截图同方向复核')
    camera('K04','十二生肖半圆正北俯视',(-2.85,298.54,180),(-2.85,298.54,0),ortho=64,size=(2580,1756),ref='U02 C11 P25_06 · 开口向钟楼')
    c=camera('K05','从马像沿弧看蛇与龙',(16.812,301.941,6.565),(16.863,291.941,6.280),lens=20.165,shift=.268715,size=(2376,1582),ref='P25_06 · 弧线南半与基座，焦距估计')
    c['曝光补偿EV']=.38;c.data.shift_x=-.01746
    c=camera('K06','商街上层横桥望街角',(-93.64,294.21,11.58),(-52.,304.65,10.51),lens=29.7,size=(2240,1680),ref='P24_14 P24_29 · 檐线与玻璃栏杆')
    c['曝光补偿EV']=.23
    c=camera('K07','扶梯上口与中桥通道',(-96.01,295.45,12.2),(-90.,299.49,8.95),lens=19.4,size=(2160,1440),ref='U03 P24_16 · 高差与上口净空')
    c['曝光补偿EV']=.34
    iso('K08','钟楼望向生肖半圆',1.15,298.54,7.55,60,36,'U02 C11 P25_06 · 向东看弧顶',-101.,34.)
    c=camera('K09','从广场地面望十二生肖',(0.36,298.49,7.54),(15.64,298.52,8.78),lens=13.85,size=(2450,1180),ref='U02 C11 P25_06 · 东街入口与中轴')
    c['曝光补偿EV']=.2
    c=camera('K10','生肖马与蛇的方座和纹饰',(13.22,302.07,7.61),(18.,299.25,7.1),lens=29.1,size=(2400,1536),ref='P25_06 · 浮雕轮廓估计')
    c['曝光补偿EV']=.22
    camera('K11','中桥双扶梯正北俯视',(-90.45,L.AXIS,100),(-90.45,L.AXIS,0),ortho=31.4,size=(2304,1440),ref='U03 P24_16 · 定位检查')
    iso('K12','从广场一侧看中桥和扶梯',-90.68,L.AXIS,8.1,38.8,25.2,'P24_16 U03 · 桥面与下口',66.,54.)
    c=camera('K13','西段自中桥看向西口',(-96.52,298.47,11.67),(-148.96,298.47,6.08),lens=22.3,size=(2250,1500),ref='P24_15 P24_29 · 前半段铺地与店面')
    c['曝光补偿EV']=.45

def guide(sc,readme):
    sc['商街修订']='K01 全段，K02 西段中桥，J06 扶梯迎面，K04 生肖半圆，K05 马蛇龙。'
    readme.write('v07 · '+sc['商街修订']+'\n')
    if STAGE>=9:readme.write('U13 从钟楼往一食堂看，中桥右侧上行、左侧下行，按使用者回忆表示。U14 东段二楼沿街只有窗户。\n')
    readme.write('商街西段只保留中间横桥一处双向扶梯。U03 确认从新民广场走来先遇上行入口，向西升至中桥。标高和落脚点为估计。\n')
    readme.write('S7 → 02 商业街广场 → S7.P 十二生肖。十二座各自带动物子网格，移动方座可连同雕像调整。开口向西钟楼，弧顶靠东段。\n')
    readme.write('共享材质“生肖表面”的节点“铜色比例”取 0 为 P25_06 浅灰外观，取 1 为旧铜试色。主体成分未鉴定。\n')
