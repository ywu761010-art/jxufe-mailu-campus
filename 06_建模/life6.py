"""和庐院落详部依 P21_24，商街自动扶梯依 P24_16，现状数量及间距不作实测值。"""
from modules import *

def he_mosaic():
    k='和庐灰蓝饰砖'
    if k in materials:return
    palette[k]='889399'
    mat0=mat(k);nt=mat0.node_tree;n=nt.nodes;L=nt.links.new
    b=n.get('Principled BSDF')
    p=n.new('ShaderNodeNewGeometry');p.location=(-990,70)
    split=n.new('ShaderNodeSeparateXYZ');split.location=(-810,65);L(p.outputs['Position'],split.inputs[0])
    combine=n.new('ShaderNodeCombineXYZ');combine.location=(-670,40)
    for o,v in enumerate((0,2,1)):L(split.outputs[v],combine.inputs[o])
    brick=n.new('ShaderNodeTexBrick');brick.location=(-465,70)
    L(combine.outputs[0],brick.inputs[0])
    for i,color in enumerate(['808b90','9dabae','d5d4cc'],1):brick.inputs[i].default_value=rgbhex(color)
    for a,v in [('Scale',1.),('Brick Width',.164),('Row Height',.059),('Mortar Size',.0032),('Mortar Smooth',.002)]:
        brick.inputs[a].default_value=v
    L(brick.outputs[0],b.inputs['Base Color'])
    bump=n.new('ShaderNodeBump');bump.location=(-228,-120);bump.inputs['Distance'].default_value=.0022;bump.inputs['Strength'].default_value=.24
    L(brick.outputs[1],bump.inputs['Height']);L(bump.outputs[0],b.inputs['Normal'])
_acdata=None
def condenser(col,pa,p,a):
    global _acdata
    if _acdata is None:
        g=Mesh()
        g.box(0,.173,.072,.83,.36,.55,'wall')
        g.box(.294,-.023,.092,.195,.049,.51,'porcelain')
        g.box(.26,-.051,.43,.109,.009,.071,'aqua')
        g.rod((-.104,-.004,.346),(-.104,-.031,.346),.235,'night',20)
        for i in range(3):
            th=radians(120*i+23)
            x=-.104+.118*cos(th);z=.343+.118*sin(th)
            g.rod((-.104,-.044,.346),(x,-.043,z),.032,'slate',7,.068)
        g.rod((-.104,-.034,.346),(-.104,-.07,.346),.048,'steel',12)
        for j in range(-5,6):
            z=j*.038
            g.box(-.104,-.066,.341+z,2*sqrt(.226**2-z*z),.019,.013,'silver')
        for j in (-1,1):
            g.box(.306*j,.281,.018,.078,.639,.058,'steel')
            g.box(.306*j,.584,-.193,.067,.053,.28,'steel')
            g.beam((.306*j,.01,.022),(.306*j,.59,-.17),.037,.032,'steel')
        g.rod((.357,.19,.33),(.479,.42,.31),.035,'stone2',6)
        g.rod((.479,.42,.31),(.464,.67,.19),.033,'limestone',6)
        _acdata=buildmesh('和庐 │ 共享外机与托架',g.v,g.f,g.mi,list(g.keys),g.sm)
    ob=locate(bpy.data.objects.new(pa['编号']+' │ 阳台外机',_acdata),col,p,pa)
    ob.rotation_euler.z=radians(a)
    ob['参考']='P21_24 · 示意数量，不作设备清点'
def hecourt(u,fr,w,h,n,bays,pitch,face):
    # 两道内院里面可见的卫生间小窗、顶层排气格、灰砖、空调和下水管。
    he_mosaic()
    parent,pa=unitgroup(u)
    c=subgroup(u.key+'.court',u.key+' │ 庭院阳台与机组',parent)
    m=Mesh();v=Mesh()
    height=h/n
    side='南' if face==0 else '北'
    for i in range(bays):
        x=(i+.5-bays/2)*pitch
        sign=1 if i%2 else -1
        cx=x+pitch*.24*sign
        edge=x+pitch*.435*sign
        for j in range(1,n-1):
            z0=j*height
            # 靠外部分短实墙，保留门窗凹进。
            fr.box(m,cx,.499,z0+.245,pitch*.369,.826,height-.235,'和庐灰蓝饰砖')
            fr.box(m,cx,.094,z0+.21,pitch*.39,.154,.136,'ivory')
            fr.box(m,cx,.073,z0+height-.08,pitch*.39,.153,.086,'wall')
            glazing(m,fr,cx-.068*sign,.027,z0+1.973,.573,.397,'glass2' if (i+j)%3 else 'frost',2,1,'metal',.033,True)
            fr.box(m,edge,.19,z0+.229,.092,.535,height-.16,'ivory')
        # 顶层深格窗按院内两翼方法处理。
        fr.box(m,x,-.186,h-2.947,pitch*.549,.081,2.936,'和庐灰蓝饰砖')
        for off in (-1,1):
            fr.box(m,x+off*pitch*.184,-.324,h-2.414,.067,.07,1.921,'metal')
        fr.box(m,x,-.33,h-2.365,.035,.053,1.78,'metal')
        if i%2:
            sx=x+.486*pitch
            fr.rod(v,(sx,-.295,.46),(sx,-.295,h-.18),.059,'silver',8)
            for j in range(1,n):
                fr.rod(v,(sx,-.294,j*height+.22),(sx,-.294,j*height+.319),.087,'slate',9)
        if 2<=i<bays-2:
            for j in [n-1,n-2,2,3,4]:
                if (j<n-2 and (j+i*3+face*2)%9>1) or (j==n-2 and i%3):continue
                pos=x-(pitch*.335 if j==n-1 else pitch*.197)*sign
                # 机壳和墙面留缝，托架接入阳台。每台共用可单独替换的网格。
                condenser(c,pa,fr.pt(pos,-.379 if j==n-1 else .169,j*height+.275 if j==n-1 else j*height+.262),fr.a)
    for j in [2,3,4]:
        railing(v,fr,0,-.124,j*height+.417,w-.422,.914,'slate',1.86,3,.07)
    m.finish(u.key+' │ '+side+'内院 · 灰砖窗洞和格栅',c,pa,prop={'资料':'P21_24','限制':'按照片可见段复制，开间和层数近似。'})
    v.finish(u.key+' │ '+side+'内院 · 立管横栏',c,pa)

def escalator(u,x,y,z,a,*,landing=None):
    # 实景缺少精确宽度与总踏步数，按两侧连廊反推。相机在东端向西看。
    gap=6.685 if a>0 else 7.045
    run=7.496;rise=4.21
    if landing is not None:
        x,y,run=landing
        f=Frame(x,y,z,a)
    else:f=Frame(x,y,z,a).sub(0,gap-run,0)
    bottom=.32;top=4.53
    slope=rise/run
    col,pa=unitgroup(u)
    c=subgroup('S7.01.es','S7.01 │ 双向扶梯 · 商街',col)
    g=Mesh();t=Mesh();r=Mesh();w=Mesh()
    palette.update({'梳齿银灰':'898D8D','橡胶扶手':'172230','扶梯沟槽':'495254','金属铝边':'c6cbcb','安全黄':'e8ad38','指示橙':'f88d26','防擦带':'505759','警示红':'b12025'})
    for k,metal,rough in [('金属铝边',.48,.26),('橡胶扶手',.06,.32),('梳齿银灰',.6,.38)]:
        b=mat(k).node_tree.nodes.get('Principled BSDF');b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    f.box(g,0,-.972,bottom-.036,3.938,2.057,.039,'金属铝边')
    f.box(g,0,run+.477,top-.01,3.935,.956,.015,'金属铝边')
    for y0 in [-.19,-.79,-1.4,run+.336]:f.box(g,0,y0,bottom+.003 if y0<0 else top+.006,3.814,.013,.005,'扶梯沟槽')
    for i in range(31):f.box(g,(i-15)*.067,-.398,bottom+.006,.003,1.545,.003,'梳齿银灰')
    f.box(g,0,-.98,bottom+.003,.022,2.01,.009,'防擦带')
    split=STAGE>=9 and landing is not None
    tracks=[]
    for sign in [-1,1]:
        if split:
            t=Mesh()
            tracks.append((t,'踏板梳齿与玻璃 · '+('右上行' if sign>0 else '左下行')))
        xc=.87*sign
        f.beam(g,(xc,-.076,bottom-.34),(xc,run+.094,top-.37),1.64,.632,'aluminum')
        for j in range(24):
            y0=j*run/24
            high=bottom+(j+1)*rise/24
            f.box(t,xc,y0+run/48,high-rise/24-.049,1.239,run/24+.004,rise/24+.049,'梳齿银灰')
            f.box(t,xc,y0+.013,high-.008,1.221,.027,.013,'安全黄')
            for i in range(32):
                xx=xc+(i-15.5)*.037
                f.box(t,xx,y0-.0006,high-rise/24,.011,.007,rise/24-.011,'扶梯沟槽')
                f.box(t,xx,y0+run/48+.01,high-.001,.009,run/24-.024,.005,'扶梯沟槽')
            for k in (-1,1):f.box(t,xc+.591*k,y0+run/48,high-.002,.028,run/24,.006,'安全黄')
        for k in (-1,1):
            xu=xc+k*.709
            newer=landing is not None
            start=bottom+(.97 if newer else 1.068);end=top+(.97 if newer else 1.066)
            tip=-.96 if newer else -1.024
            if newer and abs(xu)<.25:xu=.2*sign
            f.beam(g,(xu,-.26,bottom+.08),(xu,run+.26,top+.14),.218,.42,'金属铝边')
            # 玻璃侧片、嵌条、四条连续橡胶带
            stops=[(tip,start),(-.245,start),(.14,start+.089),(run-.18,end-.092),(run+.205,end),(run+.817,end)]
            for (y1,h1),(y2,h2) in zip(stops,stops[1:]):
                f.beam(r,(xu,y1,h1),(xu,y2,h2),.103,.076,'橡胶扶手')
                f.beam(r,(xu,y1,h1-.034),(xu,y2,h2-.034),.072,.04,'silver')
                f.beam(t,(xu,y1,h1-.49),(xu,y2,h2-.49),.04,.842,'transparent')
                f.beam(r,(xu,y1,h1-.8),(xu,y2,h2-.8),.119,.05,'防擦带')
            for yp,zp in stops:
                f.rod(r,(xu-.052,yp,zp),(xu+.052,yp,zp),.038,'橡胶扶手',12)
            for endsign,dy,ht in [(-1,tip,start),(1,run+.817,end)]:
                pp=[(xu,dy+endsign*.385*sin(j*pi/14),ht-.385+.385*cos(j*pi/14))for j in range(15)]
                for i,(p,q) in enumerate(zip(pp,pp[1:])):
                    f.beam(r,p,q,.105,.077,'橡胶扶手')
                    f.rod(r,(xu-.051,p[1],p[2]),(xu+.051,p[1],p[2]),.038,'橡胶扶手',12)
                    t.plane([f.pt(xu,dy,ht-.385),f.pt(*p),f.pt(*q)],'transparent')
                f.box(r,xu,dy-.078*endsign,ht-(.97 if newer else 1.065),.204,.395,.295 if newer else .319,'橡胶扶手')
                if newer:
                    f.box(g,xu,dy-.103*endsign,ht-.963,.212,.45,.067,'防擦带')
                    for j in range(4):f.box(g,xu,dy-.19*endsign,ht-.77+j*.021,.143,.18,.009,'steel')
                f.box(r,xu,dy-.18*endsign,ht-(.782 if newer else .913),.143,.225,.086,'指示橙')
        # 一侧蓝色几何提示贴，不虚构广告内容
        f.box(w,1.579*sign,-.21,.766,.019,.238,.572,'white')
        for i in range(3):
            f.rod(w,(1.566*sign,-.21,.862+i*.16),(1.598*sign,-.21,.862+i*.16),.069,'board',12)
    f.beam(g,(0,-.236,bottom+.194),(0,run+.106,top+.149),.346,.282,'金属铝边')
    if landing is not None:
        f.box(g,0,-1.02,.279,3.957,2.124,.046,'金属铝边')
        f.box(g,0,run+.473,top+.001,3.958,.948,.006,'金属铝边')
        # 梯身下方合拢，中央红字底板从下机头连续到坡段。
        f.beam(g,(0,.145,bottom-.601),(0,run-.177,top-.756),3.43,.085,'steel')
        f.box(g,0,-.773,bottom+.004,.526,.74,.072,'shopB')
        for s in (-1,1):
            f.box(g,s*1.638,-.736,bottom+.001,.33,.895,.036,'shopB')
            f.box(r,s*1.638,-1.084,bottom+.04,.133,.083,.012,'指示橙')
    # 照片可见中线红色警示，文字按常用警示语近似处理。
    f.box(w,0,-.633,.329,.221,1.36,.119,'金属铝边')
    f.beam(w,(0,-.879,.472),(0,.5,1.182),.231,.131,'porcelain')
    for j,ch in enumerate('禁止攀爬'):
        y0=.026-j*.153
        ob=glyph('扶梯 │ 估计警示 '+ch,ch,f.pt(0,y0,1.006+y0*.515),.129,.129,.009,'警示红',c,pa,yaw=a,flat=True,font='msyhbd.ttc')
        ob.rotation_euler.x=.475
    suffix='中桥' if landing is not None else '西端' if a>0 else '东端'
    for m,name in [(g,'桁架与衔接板'),*(tracks if split else [(t,'踏板梳齿与玻璃')]),(r,'四路扶手与机头'),(w,'警示与面板')]:
        ob=m.finish('商街'+suffix+' │ '+name,c,pa,prop={'依据':'P24_16 · 双向扶梯','限制':'轴向、步数、机械构造与提示字样为估计'})
        if landing is not None:
            ob['依据']='U03 中桥及从广场先遇上行入口，P24_14–16 玻璃栏板与两路扶梯，I01 形态参照'
            ob['限制']='从新民广场一侧起步向西上到中桥。左右分工未核，级数、坡角和进深为估计。两端旧扶梯已撤。'
            if split:
                ob['依据']+='，U13 面向一食堂时右侧暂按上行'
                ob['限制']='左右分工依使用者回忆，现场运行方向可能变化。级数、坡角及进深估放。'
                if '踏板' in name:
                    going_up='右上' in name
                    ob['模型方向']='上行' if going_up else '下行'
                    pair=[list(f.pt(.87,0,bottom)),list(f.pt(.87,run,top))] if going_up else [list(f.pt(-.87,run,top)),list(f.pt(-.87,0,bottom))]
                    ob['入口坐标'],ob['出口坐标']=pair
                    ob['观察方向']='从钟楼往一食堂，右手对应北侧一列'
            ob['扶梯组']='S7.01 · 中桥'
            ob['上口中心']=list(f.pt(0,run,top));ob['下口中心']=list(f.pt(0,0,bottom))

